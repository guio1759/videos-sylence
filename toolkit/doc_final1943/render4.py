"""Monta o longo FINAL DE 1943 (engine doc_psg, identidade Sylence v1): python3 render.py plan | prev <i...> | cenas [k K] | final
- plan: monta a linha do tempo (timeline.json) a partir do roteiro + durações das falas
- cenas k K: renderiza as cenas k, k+K, k+2K... (paralelo) em /home/claude/psg/seg/NNN.mp4
- final: concatena + áudio (voz, ambiente dos clipes, trilhas por capítulo com ducking, efeitos) + loudnorm"""
import sys, os, json, math, subprocess, hashlib, functools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/doc_psg"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import cenas4 as CN
from sylence_brand import *
from PIL import Image, ImageDraw
from roteiro import CAPS, HUD
R = []
for _k, (_cid, _mus, _ss) in enumerate(CAPS):
    R.append(("CAP", _k, _cid, _mus))
    for _s in _ss: R.append((_s[0], _s[3], _s[4]))
    if _k == 0: R.append((None, 0, ("vinheta",)))

OUT = "/home/claude/f43/out"; SEG = f"{OUT}/seg"; CLIPS = "/home/claude/videos-sylence/assets/clips_originais/2026-12_longo_psg"
W, H, FPS = 1920, 1080, 30
os.makedirs(SEG, exist_ok=True)
ETQ = {}
VI = json.load(open("/home/claude/f43/voz/index.json")) if os.path.exists("/home/claude/f43/voz/index.json") else {}


def plan():
    tl, T, cap, mus = [], 0.0, 0, None
    for it in R:
        if it[0] == "CAP": cap, mus = it[1], it[3]; continue
        if it[0] is None: d = 2.2; txt = None; wav = None
        else: v = VI[it[0]]; wav = v["wav"]; d = v["dur"] + it[1]; txt = it[0]
        if it[2][0] == "clip" and all(len(p) > 2 for p in it[2][1]): d = max(d, sum(p[2] for p in it[2][1]))
        tl.append({"i": len(tl), "t0": round(T, 3), "dur": round(d, 3), "txt": txt, "wav": wav, "vis": it[2], "cap": cap, "mus": mus, "pausa": False})
        T += d
    json.dump(tl, open(f"{OUT}/timeline.json", "w"), ensure_ascii=False, indent=0)
    print(len(tl), "cenas", round(T, 1), "s =", f"{int(T // 60)}:{int(T % 60):02d}")


BGS = {}
TINT = {0: (VERDE, 0.24), 1: (CN.RUBRO, 0.34), 2: (VERDE, 0.24), 3: (AMARELO, 0.17), 4: (CN.RUBRO, 0.34), 5: ((60, 120, 255), 0.3), 6: (AMARELO, 0.2), 7: (VERDE, 0.24)}  # cor de fundo por capítulo
def bgimg(sc):
    k = sc["i"] % 6; kk = (sc["cap"], k)
    if kk not in BGS:
        c, st = TINT[sc["cap"]]; BGS[kk] = bg(W + 120, H + 80, k * 1.7, (0.3 + 0.08 * k, 0.4 + 0.03 * k), c, st)
    return BGS[kk]


def gfx_frame(sc, t):
    b = bgimg(sc); ox = int(60 + 50 * math.sin((sc["t0"] + t) * 0.15)); oy = int(40 + 30 * math.cos((sc["t0"] + t) * 0.12))
    img = b.crop((ox, oy, ox + W, oy + H)).copy()
    _, name, args = sc["vis"]; CN.EVENTS.clear(); CN.SCENES[name](img, t, sc["dur"], **args)
    z = 1.0 + 0.03 * min(1, t / max(1, sc["dur"]))  # câmera sempre andando
    if z > 1.001:
        cw, ch = W / z, H / z; img = img.crop((int((W - cw) / 2), int((H - ch) / 2), int((W + cw) / 2), int((H + ch) / 2))).resize((W, H), Image.BILINEAR)
    if sc["cap"] == 6 and sc["txt"] in ("cap6", "g1", "g2", "g3", "g4", "g4b", "g5", "g6", "g7", "g8"):
        k = 1.0
        if sc["txt"] == "g8": k = max(0.0, 1 - max(0, t - sc["dur"] * 0.05) / 1.2)
        if k > 0:
            g = np.asarray(img.convert("L"), np.float32)[..., None] / 255; sep = np.clip(g * np.array([255, 222, 170]) * 1.02 + np.array([10, 6, 2]), 0, 255)
            a = np.asarray(img.convert("RGB"), np.float32); img = Image.fromarray((a * (1 - k) + sep * k).astype(np.uint8)).convert("RGBA")
    overlay_common(img, sc, t)
    return img


def cap_chunks(sc):
    """blocos de até 6 palavras (quebra em pontuação); devolve [(t0, t1, [(palavra, t0, t1)])]"""
    if not sc["txt"]: return []
    ws = VI[sc["txt"]]["words"]; out, cur = [], []
    for k, w in enumerate(ws):
        cur.append(w)
        if len(cur) >= 6 or w["w"][-1:] in ".,!?:;…": out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for k, ch in enumerate(out):
        a = ch[0]["t0"] - 0.05; b = (out[k + 1][0]["t0"] - 0.05) if k + 1 < len(out) else sc["dur"]
        res.append((max(0, a) if k else 0.0, b, [(w["w"], w["t0"], w["t1"]) for w in ch]))
    return res


@functools.lru_cache(512)
def cap_img(words, hot):
    f = I(48, "Black"); sp = f.getlength(" "); ws = [w.upper() for w in words]
    tw = sum(f.getlength(w) for w in ws) + sp * (len(ws) - 1); w = int(tw) + 60; h = 84
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(6, 9, 13, 215))
    x = 30
    for k, wd in enumerate(ws):
        d.text((x, h / 2), wd, font=f, fill=VERDE if k == hot else CREME, anchor="lm"); x += f.getlength(wd) + sp
    return im


def cap_at(sc, t):
    for a, b, ch in cap_chunks(sc):
        if a <= t < b:
            hot = 0
            for k, (_, w0, _) in enumerate(ch):
                if t >= w0 - 0.04: hot = k
            return cap_img(tuple(w for w, _, _ in ch), hot)
    return None


def draw_caption(img, sc, t):
    c = cap_at(sc, t)
    if c: img.alpha_composite(c, (int(W / 2 - c.width / 2), H - c.height - 30))


REVEAL = None
def reveal_t():
    global REVEAL
    if REVEAL is None:
        tl = json.load(open(f"{OUT}/timeline.json")); REVEAL = next(s["t0"] for s in tl if s["txt"] == "g7")
    return REVEAL


def badge_for(sc, t=0.0):
    if sc["cap"] == 7 or (sc["cap"] == 6 and sc["t0"] + t > reveal_t()): return wordmark(46, sub=False)
    return promise_badge("REVELAÇÃO NO FIM", min(1, (sc["t0"] + t) / reveal_t()))


def hud_at(sc):
    cur = None
    for s in tl_all():
        if s["i"] >= sc["i"]: break
        if s["txt"] in HUD: cur = HUD[s["txt"]]
    return cur


@functools.lru_cache(1)
def tl_all(): return json.load(open(f"{OUT}/timeline.json"))


def overlay_common(img, sc, t):
    nm = sc["vis"][1] if sc["vis"][0] == "gfx" else ""
    if nm not in ("capitulo", "fim", "finais", "cta") and sc["cap"] >= 1:
        h = hud_at(sc)
        if h: img.alpha_composite(CN._hud(*h), (40, 26))
    if nm not in ("capitulo", "fim", "gancho"):
        b = badge_for(sc, t); img.alpha_composite(b, (W - b.width - 24, 22))
    if nm not in ("capitulo", "fim"): draw_caption(img, sc, t)


def ffpipe(out):
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)


def render_gfx(sc, out):
    n = max(1, round(sc["dur"] * FPS)); p = ffpipe(out)
    for k in range(n): p.stdin.write(gfx_frame(sc, k / FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait()


def render_vinheta(sc, out):
    subprocess.run(f"python3 /home/claude/videos-sylence/toolkit/identidade/vinheta.py 1920 1080 /tmp/vinb.mp4 >/dev/null && ffmpeg -loglevel error -y -i /tmp/vinb.mp4 -an -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 {out}", shell=True, check=True)


def part_durs(sc):
    parts = sc["vis"][1]; fx = [p[2] if len(p) > 2 else None for p in parts]
    if all(f is None for f in fx): return [sc["dur"] / len(parts)] * len(parts)
    tot = sum(f or 2.0 for f in fx); k = sc["dur"] / tot
    return [(f or 2.0) * k for f in fx]


def render_clip(sc, out):
    parts = sc["vis"][1]; segs = []; DS = part_durs(sc)
    for k, pp in enumerate(parts):
        nm, off = pp[0], pp[1]; d = DS[k]
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lab = ETQ.get(nm, "")
        lt = lower_third(lab, "LANCE"); ov.alpha_composite(lt, (40, 34))
        b = badge_for(sc); ov.alpha_composite(b, (W - b.width - 24, 22))
        if nm[:2] in ("35", "36", "37"):  # cobre a marca d'água da compilação (canto sup. direito, abaixo do selo)
            wm = wordmark(44, sub=False); plate = Image.new("RGBA", (wm.width + 40, wm.height + 24), (0, 0, 0, 0))
            ImageDraw.Draw(plate).rounded_rectangle((0, 0, plate.width - 1, plate.height - 1), 16, fill=NOITE + (235,)); plate.alpha_composite(wm, (20, 12))
            ov.alpha_composite(plate, (W - plate.width - 22, 132))
        pass
        op = f"/tmp/ov_{sc['i']}_{k}.png"; ov.save(op)
        src = f"{CLIPS}/{nm}.mp4"; L = float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {src}", shell=True))
        off = max(0, min(off, L - 0.08 - d)); sp = f"/tmp/cs_{sc['i']}_{k}.mp4"
        pad = max(0, d - (L - off)) + 0.2
        zw, zh = (2180, 1226) if nm[:2] in ("35", "36", "37") else (1980, 1114)  # 35-37: zoom maior esconde a marca d'água da compilação
        cx0, cy0 = (zw - 1920) // 2, (zh - 1080) // 2
        subprocess.run(f"ffmpeg -loglevel error -y -ss {off} -i {src} -i {op} -filter_complex \"[0:v]tpad=stop_mode=clone:stop_duration={pad:.2f},scale={zw}:{zh},crop=1920:1080:'{cx0}+20*sin(t/3)':'{cy0}',setsar=1,fps=30[v];[v][1:v]overlay=0:0:format=auto[o]\" -map \"[o]\" -t {d:.3f} -an -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p {sp}", shell=True, check=True)
        segs.append(sp)
    lst = f"/tmp/cl_{sc['i']}.txt"; open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    raw = f"/tmp/cr_{sc['i']}.mp4"
    subprocess.run(f"ffmpeg -loglevel error -y -f concat -safe 0 -i {lst} -c copy {raw}", shell=True, check=True)
    ch = cap_chunks(sc)
    if not ch: os.replace(raw, out); return
    ins, fl, last, n = "", "", "0:v", 0
    for a, b, words in ch:
        for k in range(len(words)):
            ta = a if k == 0 else words[k][1] - 0.04; tb = (words[k + 1][1] - 0.04) if k + 1 < len(words) else b
            c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ci = cap_img(tuple(w for w, _, _ in words), k); c.alpha_composite(ci, (int(W / 2 - ci.width / 2), H - ci.height - 30))
            cp = f"/tmp/m2cap_{sc['i']}_{n}.png"; c.save(cp); ins += f" -i {cp}"
            fl += f"[{last}][{n + 1}:v]overlay=0:0:enable='between(t,{ta:.3f},{tb:.3f})'[o{n}];"; last = f"o{n}"; n += 1
    subprocess.run(f"ffmpeg -loglevel error -y -i {raw}{ins} -filter_complex \"{fl[:-1]}\" -map \"[{last}]\" -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p {out}", shell=True, check=True)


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
            parts = sc["vis"][1]; DS = part_durs(sc); acc = 0.0
            for k, pp in enumerate(parts):
                nm, off = pp[0], pp[1]; d = DS[k]; st = acc; acc += d
                Lc = float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {CLIPS}/{nm}.mp4", shell=True)); off = max(0, min(off, Lc - 0.08 - d))
                subprocess.run(f"ffmpeg -loglevel error -y -ss {off} -t {d:.3f} -i {CLIPS}/{nm}.mp4 -vn -ac 1 -ar {SR} /tmp/c.wav", shell=True)
                try:
                    a, _ = sf.read("/tmp/c.wav", dtype="float32"); fi = min(len(a), int(0.15 * SR)); a[:fi] *= np.linspace(0, 1, fi); a[-fi:] *= np.linspace(1, 0, fi)
                    g = np.full(len(a), 0.6 if sc["pausa"] else 0.12, np.float32)
                    if len(pp) > 3:  # momento-chave (gol/defesa): som da torcida sobe e entra o efeito
                        tm = pp[3] - off
                        if 0 <= tm < d:
                            env_ = np.clip(1 - np.abs(np.arange(len(a)) / SR - (tm + 1.0)) / 1.6, 0, 1); g = np.maximum(g, 0.75 * env_)
                            add(fx, sfxlib.load("bass_hit"), sc["t0"] + st + tm - 0.05, 0.25)
                    add(amb, a * g, sc["t0"] + st, 1.0)
                except Exception: pass
        nm = ("whoosh_1", "whoosh_2", "whoosh_3")[sc["i"] % 3]
        if sc["i"]: add(fx, sfxlib.load(nm), sc["t0"] - SE.pico(nm), 0.24)
        if sc["vis"][0] == "clip":
            DS = part_durs(sc); acc = 0.0
            for k in range(1, len(DS)):
                acc += DS[k - 1]; w2 = ("whoosh_2", "whoosh_3", "whoosh_1")[k % 3]; add(fx, sfxlib.load(w2), sc["t0"] + acc - SE.pico(w2), 0.2)
        evs, lastt = [], -9
        for t0, snd in scene_events(sc):
            if t0 - lastt >= 0.25 and len(evs) < 5: evs.append((t0, snd)); lastt = t0
        for t0, snd in evs:
            try: add(fx, sfxlib.load(snd), sc["t0"] + t0, {"pop_1": 0.22, "carimbo": 0.5, "tecla": 0.3, "obturador": 0.3, "swipe_rapido": 0.3, "bass_hit": 0.4, "coracao_batida": 0.45, "tambor_impacto": 0.42, "whoosh_boom": 0.38, "riser": 0.14, "digitando": 0.24, "buzzer": 0.18, "ding": 0.2, "torcida_grita_gol": 0.4, "torcida_comemora": 0.35}.get(snd, 0.18))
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
    act = np.convolve((env > 0.02).astype(np.float32), np.ones(13230) / 13230, "same")  # fala ativa (suavizado)
    duck = 1.0 - 0.6 * act
    mix = voz + amb * (1.0 - 0.72 * act) + mus * duck + fx * (1.0 - 0.3 * act)
    mix /= max(1.0, np.abs(mix).max() / 0.98); sf.write(f"{OUT}/mix.wav", mix[:int(total * SR)], SR)
    subprocess.run(f"ffmpeg -loglevel error -y -i {OUT}/mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 {OUT}/mixn.wav", shell=True, check=True)
    open(f"{OUT}/l.txt", "w").write("".join(f"file '{SEG}/{sc['i']:03d}.mp4'\n" for sc in tl))
    subprocess.run(f"ffmpeg -loglevel error -y -f concat -safe 0 -i {OUT}/l.txt -c copy {OUT}/v.mp4 && ffmpeg -loglevel error -y -i {OUT}/v.mp4 -i {OUT}/mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest {OUT}/final.mp4", shell=True, check=True)
    print("final", total)


def prev(ids, ts=(0.3, 0.5, 0.9)):
    tl = json.load(open(f"{OUT}/timeline.json")); ims = []
    for i in ids:
        sc = tl[i]; print(i, sc["txt"], sc["vis"][1] if sc["vis"][0] == "gfx" else "clip")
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
