"""Shorts 9:16 NATIVOS do Espelho: as cenas são redesenhadas em 1080x1920 (não é recorte). python3 shorts.py sheet N.. | N.."""
import sys, re, subprocess, difflib, json, os, numpy as np, soundfile as sf
import film as Fm, sscript as SS, mix as MX
from eng import *
from PIL import Image, ImageDraw
SR = 44100; W, H = 1080, 1920; WM = None
def clean(s): return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", s)).strip()
def squeeze(x, maxgap=.5, keep=.36, thr=.006):
    w = int(.02 * SR); env = np.sqrt(np.convolve(x * x, np.ones(w) / w, "same")); q = env < thr; nz = np.where(~q)[0]; x = x[max(0, nz[0] - 900):nz[-1] + 5000]; q = q[max(0, nz[0] - 900):nz[-1] + 5000]; out = []; i = 0
    while i < len(x):
        j = i
        while j < len(x) and q[j] == q[i]: j += 1
        out += [x[i:i + int(keep * SR / 2)], x[j - int(keep * SR / 2):j]] if q[i] and j - i > maxgap * SR else [x[i:j]]
        i = j
    return np.concatenate(out)
def words_of(clip, text, key):
    global WM; ca = D + f"svox/{key}.json"
    if os.path.exists(ca): return json.load(open(ca))
    if WM is None: from faster_whisper import WhisperModel; WM = WhisperModel("small", device="cpu", compute_type="int8")
    x16 = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-f", "f32le", "-ar", "16000", "-"], input=clip.astype(np.float32).tobytes(), capture_output=True).stdout
    sg, _ = WM.transcribe(np.frombuffer(x16, np.float32), language="pt", word_timestamps=True, initial_prompt=clean(text)); wh = [(norm(w.word), w.start, w.end) for s in sg for w in s.words]; sw = clean(text).split(); A = [norm(x) for x in sw]; tm = [None] * len(sw)
    for bl in difflib.SequenceMatcher(None, A, [w[0] for w in wh], autojunk=False).get_matching_blocks():
        for i in range(bl.size): tm[bl.a + i] = (wh[bl.b + i][1], wh[bl.b + i][2])
    DD = len(clip) / SR
    for i in range(len(sw)):
        if tm[i] is None: p = next((tm[j][1] for j in range(i - 1, -1, -1) if tm[j]), 0); n = next((tm[j][0] for j in range(i + 1, len(sw)) if tm[j]), DD); tm[i] = (p, max(p + .1, min(n, p + .4)))
    o = [{"w": w, "t0": float(t[0]), "t1": float(t[1])} for w, t in zip(sw, tm)]; json.dump(o, open(ca, "w"), ensure_ascii=False); return o
# clima de som por cena: s = tempestade, n = noite, d = dia; e efeitos (nome, fração da batida, volume)
AMB = {**{k: "s" for k in "JUMP JUMP0 FALSE c1 d3 d6 d10 d12 d13 d14 e5 PULL SWAP SWAP2 OUT WIPE COVERV g9".split()}, **{k: "n" for k in "TOCH a10 KNOCK a4n DOORUP FACE b10 b11 b12 b13 SMILE MIRV".split()}}
FXS = {"JUMP": [("trovao", 0, .65), ("tambor_impacto", 0, .8), ("stinger_3", 0, .6), ("vidro", .12, .7), ("vidro2", .24, .7), ("vidro", .38, .7), ("vidro2", .52, .6), ("vidro", .68, .6), ("vidro2", .84, .6)], "JUMP0": [("trovao", 0, 1.0), ("grito", 0, .45), ("tambor_impacto", 0, .9)], "FALSE": [("trovao", 0, .9), ("tambor_impacto", 0, .8), ("stinger_3", 0, .7)], "FACE": [("pano", 0, .8), ("stinger_3", 0, .6), ("vidro", .2, .8), ("vidro2", .5, .8)], "COVER": [("pano", .1, 1.4), ("whoosh_grave", .2, .6)], "DOORUP": [("rangido", 0, .5), ("coracao", .1, .45), ("stinger_3", 0, .4)], "c1": [("trovao", 0, .9), ("vidro", .08, .7), ("vidro2", .18, .7), ("vidro", .3, .7), ("vidro2", .44, .6), ("vidro", .58, .7), ("vidro2", .74, .6), ("vidro", .88, .6)], "TOCH": [("stinger_3", 0, .6), ("pano", 0, 1.0)], "d6": [("pano", .1, .8), ("stinger", .58, .5), ("stinger_3", .82, .6)], "PULL": [("pano", .1, 1.4), ("whoosh_3", .1, .5)],
       "d10": [("trovao", 0, 1.0), ("tambor_impacto", 0, .9), ("stinger_3", 0, .6), ("vidro", .15, .7), ("vidro2", .28, .7), ("vidro", .42, .7), ("vidro2", .58, .6), ("vidro", .75, .6)], "d12": [("pano", .15, .5), ("trovao", .37, .9), ("zumbido", .4, .5), ("stinger", .78, .5)], "d13": [("coracao_rapido", 0, .5), ("stinger_3", .55, .6)],
       "d3": [("trovao", .3, .9), ("glitch_1", .55, .3)], "b1": [("passos", 0, .2)], "PRINT": [("pano", .1, .8), ("stinger_3", .62, .5)], "EYE": [("tambor_impacto", 0, .6), ("gelo", .4, .9)], "b3": [("digitando", 0, .0)], "b4": [("gelo", .6, .7)], "b5": [("pop_1", .13, .3), ("pop_1", .5, .3), ("stinger", .5, .4)], "MIRV": [("stinger_3", .5, .6), ("vidro", .55, .5)],
       "b11": [("rangido", 0, .5), ("coracao", .2, .4)], "b13": [("pano", .05, .6), ("respiracao", .2, .4)], "SMILE": [("tambor_impacto", 0, .9), ("stinger_3", 0, .7)], "SWAP": [("pano", .1, .5), ("trovao", .55, 1.1), ("tambor_impacto", .56, .8), ("zumbido", .6, .5)], "WIPE": [("pano", .1, .7), ("pano", .5, .7)], "SWAP2": [("zumbido", 0, .8), ("vidro", .75, .7)], "OUT": [("gelo", .1, .8), ("stinger_3", .75, .7)],
       "COVERV": [("pano", .3, 1.3), ("whoosh_grave", .5, .6)], "a4n": [("vidro", .25, .7), ("vidro2", .4, .7), ("vidro", .62, .8), ("vidro2", .78, .6)], "g10": [("vidro", .03, .8), ("vidro2", .12, .8), ("vidro", .22, .8), ("vidro2", .33, .7), ("vidro", .43, .7)], "e5": [("whoosh_boom", .05, .7), ("vidro", .12, 1.0), ("tambor_impacto", .12, .8), ("trovao", .6, .8), ("vidro2", .45, .9)],
       "g2": [("hum", .05, .35)], "g3": [], "g7": [("passos", 0, .3), ("stinger", .75, .5)], "g9": [("trovao_longe", 0, .7), ("stinger", .6, .5)], "g11": [("passos", 0, .4), ("pano", .66, .8), ("stinger_3", .86, .6)], "a10": [("passos", .1, .3)], "a4": [("whoosh_grave", 0, .3)], "a3": [("stinger", .35, .3)]}
MUS = {1: ("Myst_on_the_Moor", 0), 2: ("Long_Note_Four", 4), 3: ("Comfortable_Mystery_4", 0), 4: ("Long_Note_Three", 4), 5: ("Deep_Haze", 0), 6: ("Lost_Frontier", 0)}
def shadow_span(k, d):
    """tempo da cena do longo esticado/cortado pra caber na frase nova"""
    s0, s1 = Fm.a(k), Fm.nxt(k); return s0, s1
SPAN = {"JUMP": (.22, None), "d12": (1.2, None), "g7": (0, None), "a3": (0, 11.8), "b5": (0, None), "g10": (0, 3.8), "d13": (0, 2.1), "c1": (0, 4.5), "d6": (1.4, None), "e5": (0, None), "d10": (0, 5.6), "g2": (0, 6.2), "b11": (.8, None), "d3": (1.0, None), "a10": (0, None)}
def scene(v, s, tl):
    k = s["k"]
    if s["kind"] == "L": Fm.SC[k](v, v.T, tl, s["d"]); return
    if k in SEG:
        a0 = Fm.a(k)
        if s.get("anch"): T = a0 + float(np.interp(tl, *zip(*s["anch"]))); v.T = T; Fm.SC[k](v, T, T - a0, Fm.nxt(k) - a0); return
        sp = s.get("span") or SPAN.get(k, (0, None)); s0 = a0 + sp[0]; s1 = a0 + sp[1] if sp[1] else Fm.nxt(k) - .02; T = s0 + (s1 - s0) * cl(tl / s["d"]); v.T = T; Fm.SC[k](v, T, T - a0, Fm.nxt(k) - a0)
    else: v.T = 50 + s["t"] + tl; Fm.SC[k](v, v.T, tl, s["d"])
Fm_tag = None
def endcard(v, cfg, t):
    v.cam(960, 960, 1.0, free=True); v.c.set_source_rgb(.10, .01, .03); v.c.paint(); v.glow(960, 700, 900, (190, 20, 20), .30); Fm.false_face(v, v.T, t, "evil1", 960, 720, 2.35 + .05 * t, evil=1, glow=1, na=.16, blink=False); v.vig(.55)
    v.tx(cfg["end"], 128, W / 2, 1270, WHITE, 12, sc=back(t / .3), maxw=W * .92); s = back((t - .45) / .3); c = v.px()
    if s > 0: c.save(); c.translate(W / 2, 1450); c.rotate(-.03); c.scale(s, s); c.rectangle(-490, -78, 980, 156); c.set_source_rgb(.84, .11, .14); c.fill(); c.restore(); v.tx("HISTÓRIA COMPLETA NO CANAL", 82, W / 2, 1450, WHITE, 0, sc=s, rot=-.03, maxw=930)
    v.tx("história fictícia inspirada em crendice popular · narração por IA", 27, W / 2, 1600, (225, 205, 180), 0, "inter", a=(t - .8) / .4); v.tx("Música: Kevin MacLeod (incompetech.com) — CC BY 4.0", 24, W / 2, 1650, (180, 165, 150), 0, "inter", a=(t - .8) / .4)
NARR = MX.rd(D + "narr.wav")
def build(n):
    cfg = SS.SH[n]; segs = []; t = 0.0; voc = []
    i = -1
    for b in cfg["beats"]:
        i += b[0] != "p"
        if b[0] == "L":
            k = b[1]; t0, t1 = SEG[k]; y = NARR[int(t0 * SR):int((t1 + .35) * SR)]; d = len(y) / SR; segs.append(dict(kind="L", k=k, t=t, d=d, t0=t0, words=chunk([{"w": c["w"], "t0": c["t0"] - t0, "t1": c["t1"] - t0} for c in CAPS if c["k"] == k], 4), hot=LABEL[SPK[k]]))
        elif b[0] == "p": d = b[2]; y = np.zeros(int(d * SR), np.float32); segs.append(dict(kind="p", k=b[1], t=t, d=d, words=[], hot=YEL))
        else:
            key = f"s{n}_{i}" if b[0] == "v" else "END"; x = squeeze(MX.rd(D + f"svox/{key}.wav")); x = x / (np.abs(x).max() + 1e-9) * .85; d = len(x) / SR + (.22 if b[0] == "v" else 1.5); y = np.zeros(int(d * SR), np.float32); y[:len(x)] = x[:len(y)]
            segs.append(dict(kind=b[0], k=b[1] if b[0] == "v" else None, t=t, d=d, words=chunk(words_of(x, b[2] if b[0] == "v" else SS.END, key), 4), hot=YEL))
            o = b[3] if b[0] == "v" and len(b) > 3 else {}; segs[-1]["span"] = o.get("span")
            if o.get("anch"):
                W_ = words_of(x, b[2], key); A = []; j = 0
                for w, ts in o["anch"]:
                    while j < len(W_) and norm(W_[j]["w"]) != w: j += 1
                    if j >= len(W_): raise SystemExit(f"ancora {key} {w}")
                    A.append((W_[j]["t0"], ts)); j += 1
                k_ = b[1]; full = Fm.nxt(k_) - Fm.a(k_) - .05
                if A[0][0] > .05: A = [(0, max(0, A[0][1] - A[0][0]))] + A
                A.append((d, min(full, A[-1][1] + (d - A[-1][0])))); segs[-1]["anch"] = A
        voc.append(y); t += d
    v = np.concatenate(voc); L = len(v); B = MX.Bus(L)
    i = 0
    while i < len(segs):   # ambientes contínuos
        m = AMB.get(segs[i]["k"], "d" if segs[i]["kind"] != "E" else "s"); j = i
        while j + 1 < len(segs) and AMB.get(segs[j + 1]["k"], "d" if segs[j + 1]["kind"] != "E" else "s") == m: j += 1
        t0, t1 = segs[i]["t"], segs[j]["t"] + segs[j]["d"]
        if m == "s": B.rain(t0, t1, .10)
        if m == "n": B.loop("noite_grilos", t0, t1, .05)
        if m != "d": B.drone(t0, t1, .045, 48)
        i = j + 1
    for q, s in enumerate(segs):
        if q: B.add(("whoosh_1", "whoosh_2", "whoosh_3")[q % 3], s["t"] - .06, .62)
        for (nm, fr, g) in FXS.get(s["k"], []) if s["kind"] != "E" else [("tambor_impacto", 0, .8), ("stinger_3", 0, .5), ("trovao", 0, .5)]: B.add(nm, s["t"] + fr * s["d"], g, md=max(1.2, s["d"] * (1 - fr) + .4))
        if s["k"] == "TOCH": [B.add("toc", 1.5 + j * .8, 1.3) for j in range(3)]
        if s["k"] == "KNOCK": [B.add("toc", s["t"] + s["d"] * .66 + .06 + j * .42, .9) for j in range(3)]
    cf = D + f"cuts{n}.json"
    for q, c in enumerate(json.load(open(cf)) if os.path.exists(cf) else []):
        if not any(abs(c - s["t"]) < .3 for s in segs): B.add(("whoosh_2", "whoosh_1", "whoosh_3")[q % 3], c - .06, .5)
    mn, off = MUS[n]; mu = MX.mus(L, [(mn, 0, L / SR, off, .85, 1.0)]); x = np.tanh((v + B.x + mu * MX.duck(v)) * .95); return segs, x.astype(np.float32), t
Fm_NOTAG = True
def frame(cfg, segs, t):
    s = [x for x in segs if x["t"] <= t + 1e-6][-1]; tl = t - s["t"]
    Fm.CANDLE = cfg is SS.SH[1]
    v = V(s["t0"] + tl if s["kind"] == "L" else 50 + t, W, H)
    if s["kind"] == "E": endcard(v, cfg, tl)
    else: scene(v, s, tl)
    if tl < .12 and s is not segs[0]: v.wash((255, 255, 255), .10 * (1 - tl / .12))
    caption(v, s["words"], tl, s["hot"], 1760 if s["kind"] == "E" else 1470); return v
# sem etiquetas (DIA 1, 03:00) nos shorts
_tx = V.tx
def tx(s, t, *a_, **k_):
    if t in ("DIA 1", "DIA 2", "DIA 3", "03:00", "23:00", "TRÊS DIAS ANTES"): return
    _tx(s, t, *a_, **k_)
V.tx = tx
def make(n, sheet=False):
    cfg = SS.SH[n]; segs, au, tot = build(n)
    if sheet:
        ts = np.arange(0, tot, 1.6); C_ = Image.new("RGB", (216 * 9, 384 * ((len(ts) + 8) // 9)))
        for i, t in enumerate(ts): im = Image.fromarray(frame(cfg, segs, t).out().copy()).resize((216, 384), Image.BILINEAR); ImageDraw.Draw(im).text((4, 2), f"{t:.1f} {[x['k'] for x in segs if x['t'] <= t][-1]}", fill=(255, 255, 0)); C_.paste(im, ((i % 9) * 216, (i // 9) * 384))
        C_.save(f"/tmp/claude-0/s_{n}.jpg", quality=82); print(n, round(tot, 1), [(s["k"], round(s["d"], 1)) for s in segs]); return
    sf.write(f"/tmp/claude-0/s_{n}.wav", au, SR); out = D + f"short{n}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"/tmp/claude-0/s_{n}.wav", "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-af", "loudnorm=I=-14:TP=-1.5", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    for i in range(int(tot * FPS)): p.stdin.write(frame(cfg, segs, i / FPS).out().tobytes())
    p.stdin.close(); p.wait(); print(n, out, round(tot, 1))
def reaudio(n):
    o = subprocess.run(f"ffmpeg -nostdin -i {D}short{n}.mp4 -vf \"scale=180:-1,select='gt(scene,0.16)',showinfo\" -f null - 2>&1 | grep -o 'pts_time:[0-9.]*' | cut -d: -f2", shell=True, capture_output=True, text=True).stdout.split(); C = []
    for x in map(float, o):
        if not C or x - C[-1] > .6: C.append(x)
    json.dump(C, open(D + f"cuts{n}.json", "w")); segs, au, tot = build(n); sf.write(f"/tmp/claude-0/s_{n}.wav", au, SR)
    subprocess.run(f"ffmpeg -nostdin -loglevel error -y -i {D}short{n}.mp4 -i /tmp/claude-0/s_{n}.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 44100 -af loudnorm=I=-14:TP=-1.5 -movflags +faststart -shortest /home/claude/vs/contos/2026-12/Espelho_short{n}.mp4", shell=True, check=True); print(n, len(C), round(tot, 1))
if __name__ == "__main__" and sys.argv[1] == "audio": [reaudio(int(n)) for n in sys.argv[2:]]; sys.exit()
if __name__ == "__main__":
    if sys.argv[1] == "sheet": [make(int(n), True) for n in sys.argv[2:]]
    else: [make(int(n)) for n in sys.argv[1:]]
