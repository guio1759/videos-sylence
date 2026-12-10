"""Monta linha do tempo, renderiza vídeo (2 processos) e mixa o áudio.
Uso: python3 render.py timeline | video A B | audio | mux"""
import sys, os, json, subprocess, math
sys.path.insert(0, "/home/claude/em")
import numpy as np, soundfile as sf
from roteiro import CAPS
import roteiro as RT
OUT = "/home/claude/em/out"; FPS = 30
CHNAME = RT.CHNAME
BGPH = RT.BGPH
MUSIC = RT.MUSIC


def timeline():
    tl, off, k = [], 0.0, 0
    chaps = []
    for cid, mus, moff, sents in CAPS:
        sj = json.load(open(f"{OUT}/{cid}/segs.json")); segs = sj["segs"]; tot = sj["total"]
        if cid == "c5": tot += 6.0  # tela final
        chaps.append({"cid": cid, "t0": off, "dur": tot, "music": mus, "moff": moff})
        for i, (spec, txt) in enumerate(sents):
            a = 0 if i == 0 else segs[i]["t0"] - 0.15
            b = tot if i == len(sents) - 1 else segs[i + 1]["t0"] - 0.15
            bgp = None
            SB = getattr(RT, "SCENE_BG", None)
            if SB is not None:
                if spec[0] == "big": bgp = SB.get(spec[1])
                elif spec[0] == "count": bgp = SB.get(spec[5])
            elif spec[0] in ("big", "count") and cid in ("c0", "c1", "c3", "c5"):
                bgp = BGPH[k % len(BGPH)]; k += 1
            tl.append({"spec": spec, "t0": off + a, "t1": off + b, "chap": CHNAME[cid], "bg": bgp, "cid": cid, "seg": segs[i], "segoff": off})
        if cid == "c5":  # tela final depois da última frase
            last = tl[-1]; endt = off + segs[-1]["t1"] + 0.6
            last["t1"] = endt; tl.append({"spec": ("end",), "t0": endt, "t1": off + tot, "chap": "", "bg": None, "cid": cid, "seg": None, "segoff": off})
        off += tot
    json.dump({"tl": tl, "chaps": chaps, "total": off}, open(f"{OUT}/timeline.json", "w"), indent=0, default=list)
    print("total", round(off, 1), "scenes", len(tl))


def video(fa, fb_, outp):
    import engine as E
    from PIL import Image
    E.PH.update(RT.PHOTOS); E.END_Q = getattr(RT, "END_Q", E.END_Q)
    T = json.load(open(f"{OUT}/timeline.json")); tl = T["tl"]
    titles = ", ".join(dict.fromkeys(MUSIC[c["music"]] for c in T["chaps"]))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{E.W}x{E.H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", outp], stdin=subprocess.PIPE)
    j = 0
    for f in range(fa, fb_):
        tt = f / FPS
        while j < len(tl) - 1 and tt >= tl[j]["t1"]: j += 1
        while j > 0 and tt < tl[j]["t0"]: j -= 1
        sc = tl[j]; spec = tuple(sc["spec"]); dur = sc["t1"] - sc["t0"]; t = tt - sc["t0"]
        img = E.frame(spec, t, dur, tt, sc["chap"], sc["bg"], titles)
        if tt < tl[0]["t1"] - 0.3 and getattr(RT, "HOOK0", None): img = E.hook0(img, RT.HOOK0)
        if spec[0] not in ("plane", "photo", "end", "chap"):  # empurrão lento
            z = 1 + 0.045 * min(1, t / max(dur, 1))
            w2, h2 = E.W / z, E.H / z; x0, y0 = (E.W - w2) / 2, (E.H - h2) / 2
            img = img.crop((int(x0), int(y0), int(x0 + w2), int(y0 + h2))).resize((E.W, E.H), Image.BILINEAR)
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()


SR = 44100
SFX = "/home/claude/work/sfx/"


def load(path, sr=SR):
    subprocess.run(f"ffmpeg -loglevel error -y -i '{path}' -ac 1 -ar {sr} /tmp/_l.wav", shell=True, check=True)
    a, _ = sf.read("/tmp/_l.wav", dtype="float32"); return a


def peak(a):
    w = int(0.01 * SR); env = np.convolve(np.abs(a), np.ones(w) / w, "same"); return int(np.argmax(env))


def audio(prefix=OUT):
    T = json.load(open(f"{OUT}/timeline.json")); N = int((T["total"] + 0.5) * SR)
    voice = np.zeros(N, np.float32); mus = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
    for c in T["chaps"]:
        a = load(f"{OUT}/{c['cid']}/narr.wav"); s = int(c["t0"] * SR); voice[s:s + len(a)] += a[:N - s]
        m = load(f"/home/claude/em/music/{c['music']}.mp3"); m = m[int(c["moff"] * SR):]
        L = int((c["dur"] + 1.0) * SR)
        while len(m) < L: m = np.concatenate([m, m])
        m = m[:L].copy(); fi_ = int(0.8 * SR); m[:fi_] *= np.linspace(0, 1, fi_); m[-fi_:] *= np.linspace(1, 0, fi_)
        e = min(N, s + L); mus[s:e] += m[:e - s]
    mus /= (np.abs(mus).max() + 1e-6)
    # ducking pela envoltória da voz
    w = int(0.25 * SR); env = np.sqrt(np.convolve(voice ** 2, np.ones(w) / w, "same")); on = (env > 0.02).astype(np.float32)
    on = np.convolve(on, np.ones(int(0.4 * SR)) / int(0.4 * SR), "same")
    g = 10 ** ((-23 * on + -15 * (1 - on)) / 20); mus *= g
    # efeitos
    rot = ["whoosh_1", "whoosh_2", "whoosh_3", "whoosh_1"]; k = 0
    def put(name, t, gain_db):
        if t < 0: return
        a = load(SFX + name + ".wav"); s = int(t * SR) - peak(a)
        if s < 0: a = a[-s:]; s = 0
        a = a / (np.abs(a).max() + 1e-6) * 10 ** (gain_db / 20); e = min(N, s + len(a)); fx[s:e] += a[:e - s]
    for i, sc in enumerate(T["tl"]):
        sp = sc["spec"]; t0 = sc["t0"]; kind = sp[0]
        if i > 0:
            if kind == "chap": put("whoosh_grave", t0 + 0.05, -14)
            elif kind == "big" and (str(sp[1]).startswith("-") or sp[1] in getattr(RT, "NEG", ("NO", "BUT"))): put("whoosh_boom", t0 + 0.1, -13)
            else: put(rot[k % 4], t0 + 0.05, -17); k += 1
        if kind == "count": put("tambor_impacto", t0 + min(1.8, (sc["t1"] - t0) * 0.6), -15)
        if kind == "stock": put("glitch_1", t0 + 1.45, -16)
        if kind == "receipt":
            dur = sc["t1"] - t0; per = max(0.5, (dur - 1.2) / 5)
            for j in range(4): put("pop_1", t0 + 0.6 + j * per + 0.05, -16)
        if kind == "fleet": put("riser", t0 + 2.6, -20)
        if kind == "end": put("ding", t0 + 0.3, -16)
        if kind == "gcard":
            if sp[2] != sp[3]: put("tambor_impacto", t0 + min(1.8, (sc["t1"] - t0) * 0.6), -16)
            if len(sp) > 5 and sp[5]: put("whoosh_boom", t0 + (sc["t1"] - t0) * 0.45 + 0.3, -15)
        if kind == "people": put("riser", t0 + 0.6, -21); put("pop_1", t0 + 2.0, -15)
        if kind == "receipt2":
            n = len(sp[2]); per = max(0.5, (sc["t1"] - t0 - 1.6) / n)
            for j in range(n): put("pop_1", t0 + 0.6 + j * per + 0.05, -16)
        if kind == "bars2":
            n = len(sp[2]); per = max(0.35, ((sc["t1"] - t0) * 0.7) / n)
            for j in range(n): put("swish_1", t0 + j * per + 0.1, -22)
        if kind == "ledger" and sp[4]: put("swish_1", t0 + 0.9, -17); put("ding", t0 + 0.8 + max(0.8, (sc["t1"] - t0) * 0.45), -19)
        if kind == "dollar": put("glitch_1", t0 + 1.35, -18)
        if kind == "quote": put("digitando", t0 + 0.4, -26)
    mix = voice * 0.95 + mus * 0.55 + fx
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    sf.write(f"{prefix}/mix_raw.wav", mix, SR)
    subprocess.run(f"ffmpeg -loglevel error -y -i {prefix}/mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a pcm_s16le {prefix}/mix.wav", shell=True, check=True)
    print("audio ok")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "timeline": timeline()
    elif c == "video": video(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif c == "audio": audio()
