"""Monta o longo PSG: python3 render.py plan | prev <i...> | cenas [k K] | final
- plan: monta a linha do tempo (timeline.json) a partir do roteiro + durações das falas
- cenas k K: renderiza as cenas k, k+K, k+2K... (paralelo) em /home/claude/psg/seg/NNN.mp4
- final: concatena + áudio (voz, ambiente dos clipes, trilhas por capítulo com ducking, efeitos) + loudnorm"""
import sys, os, json, math, subprocess, hashlib
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import cenas as CN
from sylence_brand import *
from PIL import Image, ImageDraw
from roteiro import R

OUT = "/home/claude/psg"; SEG = f"{OUT}/seg"; CLIPS = "/home/claude/videos-sylence/assets/clips_originais/2026-12_longo_psg"
W, H, FPS = 1920, 1080, 30
os.makedirs(SEG, exist_ok=True)
ETQ = json.load(open(f"{CLIPS}/etiquetas.json"))
VI = json.load(open(f"{OUT}/voz/index.json"))


def plan():
    tl, T, cap, mus = [], 0.0, 0, None
    for it in R:
        if it[0] == "CAP": cap, mus = it[1], it[3]; continue
        if it[0] == "MAMELODI": continue  # entra no sábado, depois do jogo
        if it[0] is None and it[3][0] == "vinheta": d = 2.2; txt = None; wav = None
        elif it[0] == "__PAUSA__": d = it[1]; txt = None; wav = None
        else: wav, dv = VI[it[0]]; d = dv + it[2]; txt = it[0]
        tl.append({"i": len(tl), "t0": round(T, 3), "dur": round(d, 3), "txt": txt, "wav": wav, "vis": it[3], "cap": cap, "mus": mus, "pausa": it[0] == "__PAUSA__"})
        T += d
    json.dump(tl, open(f"{OUT}/timeline.json", "w"), ensure_ascii=False, indent=0)
    print(len(tl), "cenas", round(T, 1), "s =", f"{int(T // 60)}:{int(T % 60):02d}")


BGS = {}
def bgimg(sc):
    k = sc["i"] % 6
    if k not in BGS: BGS[k] = bg(W + 120, H + 80, k * 1.7, (0.3 + 0.08 * k, 0.4 + 0.03 * k))
    return BGS[k]


def gfx_frame(sc, t):
    b = bgimg(sc); ox = int(60 + 50 * math.sin((sc["t0"] + t) * 0.15)); oy = int(40 + 30 * math.cos((sc["t0"] + t) * 0.12))
    img = b.crop((ox, oy, ox + W, oy + H)).copy()
    _, name, args = sc["vis"]; CN.EVENTS.clear(); CN.SCENES[name](img, t, sc["dur"], **args)
    z = 1.0 + 0.03 * min(1, t / max(1, sc["dur"]))  # câmera sempre andando
    if z > 1.001:
        cw, ch = W / z, H / z; img = img.crop((int((W - cw) / 2), int((H - ch) / 2), int((W + cw) / 2), int((H + ch) / 2))).resize((W, H), Image.BILINEAR)
    overlay_common(img, sc, t)
    return img


def badge_for(sc):
    if sc["cap"] in (5, 6): return wordmark(46, sub=False)
    return promise_badge("O MAIS PERIGOSO • NO FIM", min(1, sc["t0"] / 420)).resize((560, 108), Image.LANCZOS)


def overlay_common(img, sc, t):
    if sc["cap"] == 0 and sc["i"] < 2: return
    b = badge_for(sc); b = b.resize((int(b.width * 0.72), int(b.height * 0.72)), Image.LANCZOS); img.alpha_composite(b, (W - b.width - 22, 18))
    if t < 0.12 and sc["i"]: img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(90 * (1 - t / 0.12)))))


def ffpipe(out):
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)


def render_gfx(sc, out):
    n = max(1, round(sc["dur"] * FPS)); p = ffpipe(out)
    for k in range(n): p.stdin.write(gfx_frame(sc, k / FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait()


def render_vinheta(sc, out):
    subprocess.run(f"python3 /home/claude/videos-sylence/toolkit/identidade/vinheta.py 1920 1080 /tmp/vin.mp4 >/dev/null && ffmpeg -loglevel error -y -i /tmp/vin.mp4 -an -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 {out}", shell=True, check=True)


def render_clip(sc, out):
    parts = sc["vis"][1]; d = sc["dur"] / len(parts); segs = []
    for k, (nm, off) in enumerate(parts):
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lab = ETQ.get(nm, "")
        lt = lower_third(lab, "LANCE"); ov.alpha_composite(lt, (48, H - 120))
        if not (sc["cap"] == 0 and sc["i"] < 2) or True:
            b = badge_for(sc); ov.alpha_composite(b, (W - b.width - 22, 18))
        if nm[:2] in ("35", "36", "37"):  # cobre a marca d'água da compilação (canto sup. direito, abaixo do selo)
            wm = wordmark(44, sub=False); plate = Image.new("RGBA", (wm.width + 40, wm.height + 24), (0, 0, 0, 0))
            ImageDraw.Draw(plate).rounded_rectangle((0, 0, plate.width - 1, plate.height - 1), 16, fill=NOITE + (235,)); plate.alpha_composite(wm, (20, 12))
            ov.alpha_composite(plate, (W - plate.width - 22, 132))
        op = f"/tmp/ov_{sc['i']}_{k}.png"; ov.save(op)
        src = f"{CLIPS}/{nm}.mp4"; L = float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {src}", shell=True))
        off = min(off, max(0, L - 0.5)); sp = f"/tmp/cs_{sc['i']}_{k}.mp4"
        pad = max(0, d - (L - off)) + 0.2
        zw, zh = (2180, 1226) if nm[:2] in ("35", "36", "37") else (1980, 1114)  # 35-37: zoom maior esconde a marca d'água da compilação
        cx0, cy0 = (zw - 1920) // 2, (zh - 1080) // 2
        subprocess.run(f"ffmpeg -loglevel error -y -ss {off} -i {src} -i {op} -filter_complex \"[0:v]tpad=stop_mode=clone:stop_duration={pad:.2f},scale={zw}:{zh},crop=1920:1080:'{cx0}+20*sin(t/3)':'{cy0}',setsar=1,fps=30[v];[v][1:v]overlay=0:0:format=auto[o]\" -map \"[o]\" -t {d:.3f} -an -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p {sp}", shell=True, check=True)
        segs.append(sp)
    lst = f"/tmp/cl_{sc['i']}.txt"; open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    subprocess.run(f"ffmpeg -loglevel error -y -f concat -safe 0 -i {lst} -c copy {out}", shell=True, check=True)


def scene_events(sc):
    if sc["vis"][0] != "gfx": return []
    ev = set(); n = max(1, round(sc["dur"] * FPS))
    for k in range(0, n, 3):
        img = Image.new("RGBA", (W, H)); CN.EVENTS.clear(); _, name, args = sc["vis"]
        try: CN.SCENES[name](img, k / FPS, sc["dur"], **args)
        except Exception: pass
        ev |= set(CN.EVENTS)
    return sorted(ev)


def cenas(k, K):
    tl = json.load(open(f"{OUT}/timeline.json"))
    for sc in tl[k::K]:
        out = f"{SEG}/{sc['i']:03d}.mp4"
        key = hashlib.md5(json.dumps([sc["vis"], sc["dur"], sc["cap"], sc["i"]], ensure_ascii=False).encode()).hexdigest()[:10]
        if os.path.exists(out) and os.path.exists(out + "." + key): continue
        kind = sc["vis"][0]
        if kind == "gfx": render_gfx(sc, out)
        elif kind == "clip": render_clip(sc, out)
        elif kind == "vinheta": render_vinheta(sc, out)
        for f in os.listdir(SEG):
            if f.startswith(f"{sc['i']:03d}.mp4."): os.remove(f"{SEG}/{f}")
        open(out + "." + key, "w").close(); print("ok", sc["i"], kind, flush=True)


def final():
    sys.path.insert(0, "/home/claude/work/sfx"); import sfxlib, soundfile as sf
    sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import sfx_encaixe as SE
    tl = json.load(open(f"{OUT}/timeline.json")); SR = 44100
    total = tl[-1]["t0"] + tl[-1]["dur"]; N = int(total * SR) + SR
    voz = np.zeros(N, np.float32); amb = np.zeros(N, np.float32); fx = np.zeros(N, np.float32); mus = np.zeros(N, np.float32)
    def add(buf, a, t, g=1.0):
        k = int(max(0, t) * SR); e = min(N, k + len(a)); buf[k:e] += a[:e - k] * g
    def load(p):
        subprocess.run(f"ffmpeg -loglevel error -y -i {p} -ac 1 -ar {SR} /tmp/a.wav", shell=True, check=True); a, _ = sf.read("/tmp/a.wav", dtype="float32"); return a
    for sc in tl:
        if sc["wav"]: add(voz, load(sc["wav"]), sc["t0"] + 0.05)
        if sc["vis"][0] == "clip":
            parts = sc["vis"][1]; d = sc["dur"] / len(parts)
            for k, (nm, off) in enumerate(parts):
                subprocess.run(f"ffmpeg -loglevel error -y -ss {off} -t {d:.3f} -i {CLIPS}/{nm}.mp4 -vn -ac 1 -ar {SR} /tmp/c.wav", shell=True)
                try:
                    a, _ = sf.read("/tmp/c.wav", dtype="float32"); fi = min(len(a), int(0.15 * SR)); a[:fi] *= np.linspace(0, 1, fi); a[-fi:] *= np.linspace(1, 0, fi)
                    add(amb, a, sc["t0"] + k * d, 0.55 if sc["pausa"] else 0.16)
                except Exception: pass
        nm = ("whoosh_1", "whoosh_2", "whoosh_3")[sc["i"] % 3]
        if sc["i"]: add(fx, sfxlib.load(nm), sc["t0"] - SE.pico(nm), 0.32); add(fx, sfxlib.load("swish_1"), sc["t0"] - SE.pico("swish_1"), 0.3)
        if sc["vis"][0] == "clip":
            n = len(sc["vis"][1])
            for k in range(1, n):
                w2 = ("whoosh_2", "whoosh_3", "whoosh_1")[k % 3]; add(fx, sfxlib.load(w2), sc["t0"] + k * sc["dur"] / n - SE.pico(w2), 0.26); add(fx, sfxlib.load("swish_1"), sc["t0"] + k * sc["dur"] / n - SE.pico("swish_1"), 0.28)
        for t0, snd in scene_events(sc):
            try: add(fx, sfxlib.load(snd), sc["t0"] + t0, {"pop_1": 0.22, "tambor_impacto": 0.42, "whoosh_boom": 0.38, "riser": 0.14, "digitando": 0.24, "buzzer": 0.18, "ding": 0.2}.get(snd, 0.18))
            except Exception as e: print("sfx", snd, e)
    # trilhas por capítulo (trecho contínuo de cada faixa, fade entre capítulos)
    caps = []
    for sc in tl:
        if not caps or caps[-1][0] != sc["mus"]: caps.append([sc["mus"], sc["t0"], sc["t0"] + sc["dur"]])
        else: caps[-1][2] = sc["t0"] + sc["dur"]
    for m, a, b in caps:
        if not m: continue
        a2 = load(f"/home/claude/ep1/music/{m}.mp3"); L = int((b - a + 1.0) * SR)
        if len(a2) < L: a2 = np.tile(a2, L // len(a2) + 1)
        a2 = a2[:L] / (np.sqrt((a2[:L] ** 2).mean()) + 1e-9) * 0.05
        fi = int(0.8 * SR); a2[:fi] *= np.linspace(0, 1, fi); a2[-fi:] *= np.linspace(1, 0, fi)
        add(mus, a2, a - 0.3)
    env = np.sqrt(np.convolve(voz ** 2, np.ones(4410) / 4410, "same"))
    duck = np.convolve(np.where(env > 0.02, 0.5, 1.0).astype(np.float32), np.ones(8820) / 8820, "same")
    mix = voz + amb * np.where(env > 0.02, 0.6, 1.0) + mus * duck + fx
    mix /= max(1.0, np.abs(mix).max() / 0.98); sf.write(f"{OUT}/mix.wav", mix[:int(total * SR)], SR)
    subprocess.run(f"ffmpeg -loglevel error -y -i {OUT}/mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 {OUT}/mixn.wav", shell=True, check=True)
    open(f"{OUT}/l.txt", "w").write("".join(f"file '{SEG}/{sc['i']:03d}.mp4'\n" for sc in tl))
    subprocess.run(f"ffmpeg -loglevel error -y -f concat -safe 0 -i {OUT}/l.txt -c copy {OUT}/v.mp4 && ffmpeg -loglevel error -y -i {OUT}/v.mp4 -i {OUT}/mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest {OUT}/final.mp4", shell=True, check=True)
    print("final", total)


def prev(ids, ts=(0.3, 0.5, 0.9)):
    tl = json.load(open(f"{OUT}/timeline.json")); ims = []
    for i in ids:
        sc = tl[i]
        if sc["vis"][0] != "gfx": continue
        for f in ts: ims.append(gfx_frame(sc, sc["dur"] * f).convert("RGB").resize((480, 270)))
    c = Image.new("RGB", (480 * 3, 270 * ((len(ims) + 2) // 3)))
    for k, im in enumerate(ims): c.paste(im, ((k % 3) * 480, (k // 3) * 270))
    c.save(f"{OUT}/prev.jpg", quality=85)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "plan": plan()
    elif c == "cenas": cenas(int(sys.argv[2]), int(sys.argv[3]))
    elif c == "final": final()
    elif c == "prev": prev([int(x) for x in sys.argv[2:]])
