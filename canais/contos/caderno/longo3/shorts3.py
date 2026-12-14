"""Shorts v3 da Página 2: narração PRÓPRIA por short (sscript.py) sobre as cenas do longo.
v = frase nova + cena do longo (tempo da cena esticado para caber na frase) + ambiente do longo sem voz (bed.wav)
L = trecho do longo inteiro (voz de personagem, jogo, susto) · E = frase final sobre a cartela."""
import sys, re, subprocess, difflib, unicodedata, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
sys.path.insert(0, "/home/claude/longo3")
import shorts2 as S2, sscript as SS
from faster_whisper import WhisperModel
R = S2.R; W, H, FPS, SR = 1080, 1920, 30, 44100; a = lambda k: R.SEG[k][0]; nx = S2.nx
_cap = S2.caption_v
def norm(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
def clean(s): return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", s)).strip()
def rd(p):
    x = subprocess.run(f"ffmpeg -loglevel error -i '{p}' -f f32le -ac 1 -ar {SR} -", shell=True, capture_output=True).stdout; return np.frombuffer(x, np.float32).copy()
def squeeze(a, maxgap=0.5, keep=0.36, thr=0.006):
    win = int(0.02 * SR); env = np.sqrt(np.convolve(a * a, np.ones(win) / win, "same")); q = env < thr
    nz = np.where(~q)[0]; s0 = max(0, nz[0] - int(0.03 * SR)); s1 = nz[-1] + int(0.12 * SR); a = a[s0:s1]; q = q[s0:s1]; out = []; i = 0; n = len(a)
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        if q[i] and j - i > maxgap * SR: out += [a[i:i + int(keep * SR / 2)], a[j - int(keep * SR / 2):j]]
        else: out.append(a[i:j])
        i = j
    return np.concatenate(out)
MX = rd("/home/claude/longo3/mixn.wav"); BED = rd("/home/claude/longo3/bed.wav")
def S(n): return rd(f"/home/claude/vs/assets/sfx/{n}.wav") if not n.startswith("c:") else rd(f"/home/claude/vs/contos/2026-12/sfx/{n[2:]}.wav")
WM = None
def words_of(clip, text):
    global WM
    if WM is None: WM = WhisperModel("small", device="cpu", compute_type="int8")
    x16 = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-f", "f32le", "-ar", "16000", "-"], input=clip.tobytes(), capture_output=True).stdout
    sg, _ = WM.transcribe(np.frombuffer(x16, np.float32), language="pt", word_timestamps=True, initial_prompt=clean(text))
    wh = [(norm(w.word), w.start, w.end) for s in sg for w in s.words]; sw = clean(text).split(); A = [norm(x) for x in sw]; tm = [None] * len(sw)
    for bl in difflib.SequenceMatcher(None, A, [w[0] for w in wh], autojunk=False).get_matching_blocks():
        for i in range(bl.size): tm[bl.a + i] = (wh[bl.b + i][1], wh[bl.b + i][2])
    D = len(clip) / SR; L = [max(1, len(norm(x))) for x in sw]; tot = sum(L); acc = 0
    for i in range(len(sw)):
        if tm[i] is None: s0 = D * acc / tot; tm[i] = (s0, s0 + D * L[i] / tot)
        acc += L[i]
    return [{"w": w, "t0": t[0], "t1": t[1]} for w, t in zip(sw, tm)]
def chunks(ws):
    out = []; cur = []
    for i, w in enumerate(ws):
        cur.append(w)
        if len(cur) >= 4 or re.search(r"[.!?…:]$", w["w"]) or (len(cur) >= 3 and w["w"].endswith(",")) or i == len(ws) - 1: out.append(cur); cur = []
    return out
def cap_local(img, ch, t, y):
    cur = None
    for c in ch:
        if c[0]["t0"] - .05 <= t < c[-1]["t1"] + .25: cur = c
    if not cur: return
    words = [re.sub(r"[.,!?…:]+$", "", w["w"]).upper() for w in cur]; ci = max([i for i, w in enumerate(cur) if w["t0"] - .03 <= t] or [0])
    rows = [list(enumerate(words))] if len(words) <= 2 else [list(enumerate(words))[:(len(words) + 1) // 2], list(enumerate(words))[(len(words) + 1) // 2:]]
    for r, row in enumerate(rows):
        size = 76; f = R.fI(size); ws = [f.getlength(w) for _, w in row]; tot = sum(ws) + 18 * (len(ws) - 1)
        if tot > W - 110: size = int(76 * (W - 110) / tot); f = R.fI(size); ws = [f.getlength(w) for _, w in row]; tot = sum(ws) + 18 * (len(ws) - 1)
        x = W / 2 - tot / 2
        for (i, w), wl in zip(row, ws): R.paste(img, R.text_el(w, "inter", size, R.YEL if i == ci else R.WHITE, 10), x + wl / 2, y + r * 90 - (45 if len(rows) == 2 else 0)); x += wl + 18
def build(n):
    cfg = SS.SH[n]; segs = []; audio = []; t = 0.0; vi = 0; texts = [b[2] if b[0] == "v" else b[1] for b in cfg["beats"] if b[0] in "vE"]
    keys = [f"s{n}_{i}" for i, b in enumerate(cfg["beats"]) if b[0] in "vE"]
    for i, b in enumerate(cfg["beats"]):
        if b[0] == "L":
            k = b[1]; t0, t1 = a(k), nx(k); seg = MX[int(t0 * SR):int(t1 * SR)].copy(); f = int(.04 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f * 3:] *= np.linspace(1, 0, f * 3)
            segs.append(dict(kind="L", k=k, t=t, d=t1 - t0, t0=t0)); audio.append(seg); t += t1 - t0
        else:
            key = f"s{n}_{i}"; txt = b[2] if b[0] == "v" else b[1]
            v = squeeze(rd(f"/home/claude/longo3/svox/{key}.wav")); v = v / (np.abs(v).max() + 1e-9) * .8
            gap = .35 if b[0] == "v" else 2.2; d = len(v) / SR + gap; L = int(d * SR)
            k = b[1] if b[0] == "v" else None; bed = np.zeros(L, np.float32)
            if k:
                s0 = int(span(k)[0] * SR); bb = BED[s0:s0 + L]; bed[:len(bb)] = bb * .9
            seg = bed.copy(); seg[:len(v)] += v
            f = int(.04 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f * 3:] *= np.linspace(1, 0, f * 3)
            segs.append(dict(kind=b[0], k=k, t=t, d=d, words=chunks(words_of(v, txt)))); audio.append(seg); t += d
    au = np.concatenate(audio)
    wh = S("whoosh_2"); hit = S("stinger_3")
    for s in segs[1:]:
        k0 = int(max(0, s["t"] - .06) * SR); w = wh[:len(au) - k0] * .35; au[k0:k0 + len(w)] += w
    k0 = int(segs[-1]["t"] * SR); h = hit[:len(au) - k0] * .45; au[k0:k0 + len(h)] += h
    au /= max(1.0, np.abs(au).max() / .98); return segs, au, t
wt = R.wt
SPAN = {"c4": lambda: (wt("c4", "celular", 2.5), nx("c4")), "g5": lambda: (wt("g5", "outra", 3) - .2, nx("g5")), "f2": lambda: (wt("f2", "romaozinho", 1.8), nx("f2")),
        "f3": lambda: (wt("f3", "roca", 3.5), nx("f3")), "f8": lambda: (wt("f8", "se", 6), wt("f8", "voce", 13) - .2), "g10": lambda: (wt("g10", "corredor", 4) - .1, nx("g10")),
        "a5": lambda: (a("a5"), nx("a5")), "d11": lambda: (a("d11"), nx("d11")), "b2": lambda: (a("b2"), nx("b2"))}
def span(k): return SPAN[k]() if k in SPAN else (a(k), nx(k))
def frame(cfg, s, tl, tt):
    T = 0
    if s["kind"] == "E":
        im = S2.endcard(cfg, tl)
    else:
        if s["kind"] == "L": T = s["t0"] + tl; S2.caption_v = _cap
        else:
            k = s["k"]; s0, s1 = span(k); T = s0 + min(s1 - s0 - 1 / FPS, tl * (s1 - s0) / s["d"]); S2.caption_v = lambda *x, **y: None
        im = S2.compose(T, tt)
        if tl < .3:   # punch-in no corte
            sc = 1 + .06 * (1 - tl / .3); big = im.resize((int(W * sc), int(H * sc))); im = big.crop(((big.width - W) // 2, (big.height - H) // 2, (big.width - W) // 2 + W, (big.height - H) // 2 + H))
        S2.rulecard(im, cfg, tt)
    if s["kind"] != "L":
        k = s["k"]; m = S2.mode(k, (T if s["kind"] == "v" else span(k)[0] + .05)) if k else ("s",); y = 1500 if m[0] == "s" else (1450 if m[0] in ("w", "f") else (1580 if m[0] == "p" else 1850))
        cap_local(im, s["words"], tl, 1380 if s["kind"] == "E" else y)
    return im
def make(n, sheet=False):
    cfg = SS.SH[n]; segs, au, total = build(n); out = f"/home/claude/longo3/P3_short{n}.mp4"; sf.write(f"/tmp/s3_{n}.wav", au, SR)
    if sheet:
        ims = []; tt = 0.0
        while tt < total:
            s = [x for x in segs if x["t"] <= tt][-1]; ims.append(frame(cfg, s, tt - s["t"], tt).convert("RGB").resize((216, 384))); tt += 2.0
        c = Image.new("RGB", (216 * 10, 384 * ((len(ims) + 9) // 10)))
        for i, im in enumerate(ims): c.paste(im, ((i % 10) * 216, (i // 10) * 384))
        c.save(f"/tmp/s3_{n}.jpg", quality=75); print(n, round(total, 1)); return
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"/tmp/s3_{n}.wav",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-14:TP=-1.5", "-shortest", out], stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        tt = i / FPS; s = [x for x in segs if x["t"] <= tt + 1e-6][-1]; p.stdin.write(frame(cfg, s, tt - s["t"], tt).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print(n, out, round(total, 1))
if __name__ == "__main__":
    if sys.argv[1] == "sheet":
        for n in sys.argv[2:]: make(int(n), True)
    else:
        for n in sys.argv[1:]: make(int(n))
