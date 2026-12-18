"""Render v4: transições que abrem uma cena na outra, 2ª voz, design de som com pausas antes das viradas.
Uso: python3 render4.py voz [c0 ...] | timeline | video A B saida.mp4 | audio | prev t1 t2 ..."""
import sys, os, json, subprocess, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, soundfile as sf
import v4
E = v4.E
import roteiro as RT
from PIL import Image
OUT = os.path.join(HERE, "out"); FPS = 30; T_OFF = 0.13
SR = 44100; SFX = "/home/claude/work/sfx/"
V2 = getattr(RT, "VOICE2", "Kore")


# ---------------- voz (frases com "[V2] " usam a segunda voz)
def voz(ids):
    import voz as VZ
    for cid, mus, off, sents in RT.CAPS:
        if ids and cid not in ids: continue
        d = f"{OUT}/{cid}"; os.makedirs(d, exist_ok=True); parts, segs, t = [], [], 0.0
        for spec, txt in sents:
            voice, rate, s = "Orus", 0.95, txt
            if txt.startswith("[V2] "): voice, rate, s = V2, 0.97, txt[5:]
            a = VZ.squeeze(VZ.trim(VZ.synth(s, voice, rate)))
            seg = {"t0": round(t, 3), "t1": round(t + len(a) / VZ.SR, 3), "text": s, "voice": voice}
            seg["words"] = VZ.words_est(s, seg["t0"], seg["t1"], a); segs.append(seg)
            g = 0.36 + (0.35 if s.endswith("?") else 0) + (0.25 if voice != "Orus" else 0)
            parts += [a, np.zeros(int(g * VZ.SR), np.float32)]; t += len(a) / VZ.SR + g
        a = np.concatenate(parts); sf.write(f"{d}/raw.wav", a / np.abs(a).max() * 0.9, VZ.SR)
        subprocess.run(f"ffmpeg -loglevel error -y -i {d}/raw.wav -af 'highpass=f=70,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-18dB:ratio=2.5:attack=5:release=80' -ar 44100 {d}/narr.wav", shell=True, check=True)
        json.dump({"segs": segs, "total": round(t + 0.4, 2)}, open(f"{d}/segs.json", "w"), indent=0)
        print(cid, round(t, 1))


# ---------------- linha do tempo
def timeline():
    tl, off, chaps = [], 0.0, []
    last = RT.CAPS[-1][0]
    for cid, mus, moff, sents in RT.CAPS:
        sj = json.load(open(f"{OUT}/{cid}/segs.json")); segs = sj["segs"]; tot = sj["total"] + (6.0 if cid == last and getattr(RT, "END", True) else 0)
        chaps.append({"cid": cid, "t0": off, "dur": tot, "music": mus, "moff": moff})
        for i, (spec, txt) in enumerate(sents):
            a = 0 if i == 0 else segs[i]["t0"] - 0.15
            b = tot if i == len(sents) - 1 else segs[i + 1]["t0"] - 0.15
            SB = getattr(RT, "SCENE_BG", {}); bgp = SB.get(spec[1]) if spec[0] == "big" else (SB.get(spec[5]) if spec[0] == "count" else None)
            tl.append({"spec": spec, "t0": off + a, "t1": off + b, "chap": RT.CHNAME[cid], "bg": bgp, "cid": cid, "voice": segs[i].get("voice", "Orus")})
        if cid == last and getattr(RT, "END", True):
            endt = off + segs[-1]["t1"] + 0.6; tl[-1]["t1"] = endt
            tl.append({"spec": ("end",), "t0": endt, "t1": off + tot, "chap": "", "bg": None, "cid": cid, "voice": ""})
        off += tot
    for k in range(1, len(tl)): tl[k]["tr"] = v4.pick_tr(tl[k - 1], tl[k])
    json.dump({"tl": tl, "chaps": chaps, "total": off}, open(f"{OUT}/timeline.json", "w"), indent=0, default=list)
    print("total", round(off, 1), "cenas", len(tl), "transições", {k: sum(1 for s in tl[1:] if s["tr"] == k) for k in v4.TR_SFX})


def render_one(sc, tt, titles, first_t1):
    spec = tuple(sc["spec"]); dur = sc["t1"] - sc["t0"]; t = tt - sc["t0"] + T_OFF
    img = E.frame(spec, t, dur, tt, sc["chap"], sc["bg"], titles)
    if tt < first_t1 - 0.3 and getattr(RT, "HOOK0", None): img = E.hook0(img, RT.HOOK0)
    if spec[0] not in ("plane", "photo", "end", "chap", "scene"):
        img = v4._zoom(img, 1 + 0.045 * min(1, t / max(dur, 1)))
    return img


def video(fa, fb_, outp):
    E.PH.update(RT.PHOTOS); E.END_Q = getattr(RT, "END_Q", E.END_Q)
    T = json.load(open(f"{OUT}/timeline.json")); tl = T["tl"]
    titles = ", ".join(dict.fromkeys(RT.MUSIC[c["music"]] for c in T["chaps"]))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{E.W}x{E.H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", outp], stdin=subprocess.PIPE)
    j = 0; h = v4.TR_DUR / 2; f1 = tl[0]["t1"]
    for f in range(fa, fb_):
        tt = f / FPS
        while j < len(tl) - 1 and tt >= tl[j]["t1"]: j += 1
        while j > 0 and tt < tl[j]["t0"]: j -= 1
        img = None
        for k in (j, j + 1):  # perto de uma fronteira? (fronteira k = início da cena k)
            if 0 < k < len(tl) and abs(tt - tl[k]["t0"]) < h:
                u = (tt - (tl[k]["t0"] - h)) / v4.TR_DUR
                A = render_one(tl[k - 1], tt, titles, f1); B = render_one(tl[k], max(tt, tl[k]["t0"]), titles, f1)
                img = v4.blend_tr(A, B, u, tl[k]["tr"]); break
        if img is None: img = render_one(tl[j], tt, titles, f1)
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()


# ---------------- áudio
def load(path):
    subprocess.run(f"ffmpeg -loglevel error -y -i '{path}' -ac 1 -ar {SR} /tmp/_l4.wav", shell=True, check=True)
    a, _ = sf.read("/tmp/_l4.wav", dtype="float32"); return a


def audio():
    T = json.load(open(f"{OUT}/timeline.json")); N = int((T["total"] + 0.5) * SR); tl = T["tl"]
    voice = np.zeros(N, np.float32); mus = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
    for c in T["chaps"]:
        a = load(f"{OUT}/{c['cid']}/narr.wav"); s = int(c["t0"] * SR); voice[s:s + len(a)] += a[:N - s]
        m = load(f"{HERE}/music/{c['music']}.mp3")[int(c["moff"] * SR):]; L = int((c["dur"] + 1.0) * SR)
        while len(m) < L: m = np.concatenate([m, m])
        m = m[:L].copy(); fi_ = int(0.8 * SR); m[:fi_] *= np.linspace(0, 1, fi_); m[-fi_:] *= np.linspace(1, 0, fi_)
        e = min(N, s + L); mus[s:e] += m[:e - s]
    mus /= (np.abs(mus).max() + 1e-6)
    w = int(0.25 * SR); env = np.sqrt(np.convolve(voice ** 2, np.ones(w) / w, "same")); on = (env > 0.02).astype(np.float32)
    on = np.convolve(on, np.ones(int(0.4 * SR)) / int(0.4 * SR), "same")
    gdb = -23 * on + -15 * (1 - on)
    # música "às vezes": abertura só com voz até o fim da 1ª cena; e um vão de silêncio musical antes de cada virada (flash)
    gdb[: int(tl[0]["t1"] * SR)] = -60
    for sc in tl[1:]:
        if sc.get("tr") == "flash":
            a = int(max(0, sc["t0"] - 1.3) * SR); b = int(sc["t0"] * SR); gdb[a:b] = np.minimum(gdb[a:b], np.linspace(-23, -48, b - a))
    g = 10 ** (np.convolve(gdb, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same") / 20); mus *= g
    cache = {}

    def put(name, t, gain_db):
        if t < 0 or not os.path.exists(SFX + name + ".wav"): return
        if name not in cache: cache[name] = load(SFX + name + ".wav")
        a = cache[name]; w_ = int(0.01 * SR); pk = int(np.argmax(np.convolve(np.abs(a), np.ones(w_) / w_, "same")))
        s = int(t * SR) - pk
        if s < 0: a = a[-s:]; s = 0
        a = a / (np.abs(a).max() + 1e-6) * 10 ** (gain_db / 20); e = min(N, s + len(a)); fx[s:e] += a[:e - s]
    for i, sc in enumerate(tl):
        sp = sc["spec"]; t0 = sc["t0"]; t1 = sc["t1"]; kind = sp[0]
        if i > 0:
            nm, gd = v4.TR_SFX[sc["tr"]]; put(nm, t0, gd)
            if sc["tr"] == "flash": put("riser", t0 - 0.05, -19)
        if kind == "count": put("tambor_impacto", t0 + min(1.8, (t1 - t0) * 0.6), -15)
        if kind == "receipt2":
            n = len(sp[2]); per = max(0.5, (t1 - t0 - 1.6) / n)
            for q in range(n): put("pop_1", t0 + 0.6 + q * per, -16)
        if kind == "bars2":
            n = len(sp[2]); per = max(0.35, ((t1 - t0) * 0.6) / n)
            for q in range(n): put("swish_1", t0 + q * per + 0.1, -22)
        if kind == "doc":
            n = len(sp[2]); per = max(0.35, ((t1 - t0) * 0.5) / max(1, n))
            for q in range(n): put("digitando", t0 + 0.4 + q * per, -22)
            if sp[3]: put("carimbo", t0 + 0.5 + n * per + 0.2 - T_OFF + 0.2, -11); put("bass_hit", t0 + 0.5 + n * per + 0.4 - T_OFF, -16)
        if kind == "scene": put("obturador", t0 + 0.1, -24)
        if kind == "vs": put("pop_1", t0 + 0.5, -18); put("pop_1", t0 + 0.9, -18)
        if kind == "chain":
            for q in range(len(sp[1])): put("pop_1", t0 + 0.35 + q * 0.42, -19)
        if kind == "end": put("ding", t0 + 0.3, -16)
    mix = voice * 0.95 + mus * 0.55 + fx
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    sf.write(f"{OUT}/mix_raw.wav", mix, SR)
    subprocess.run(f"ffmpeg -loglevel error -y -i {OUT}/mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a pcm_s16le {OUT}/mix.wav", shell=True, check=True)
    print("audio ok")


def prev(ts):
    E.PH.update(RT.PHOTOS)
    T = json.load(open(f"{OUT}/timeline.json")); tl = T["tl"]; ims = []
    for tt in ts:
        j = max(i for i, s in enumerate(tl) if s["t0"] <= tt) if tt >= tl[0]["t0"] else 0
        img = None; h = v4.TR_DUR / 2
        for k in (j, j + 1):
            if 0 < k < len(tl) and abs(tt - tl[k]["t0"]) < h:
                u = (tt - (tl[k]["t0"] - h)) / v4.TR_DUR
                img = v4.blend_tr(render_one(tl[k - 1], tt, "", tl[0]["t1"]), render_one(tl[k], max(tt, tl[k]["t0"]), "", tl[0]["t1"]), u, tl[k]["tr"]); break
        if img is None: img = render_one(tl[j], tt, "", tl[0]["t1"])
        ims.append(img.resize((480, 270)))
    c = Image.new("RGB", (480 * 4, 270 * ((len(ims) + 3) // 4)))
    for k, im in enumerate(ims): c.paste(im, ((k % 4) * 480, (k // 4) * 270))
    c.save(f"{OUT}/sheet.jpg", quality=82); print("ok")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "voz": voz(sys.argv[2:])
    elif c == "timeline": timeline()
    elif c == "video": video(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif c == "audio": audio()
    elif c == "prev": prev([float(x) for x in sys.argv[2:]])
