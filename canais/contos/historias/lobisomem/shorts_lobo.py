"""Shorts 9:16 do Lobisomem (tela cheia de verdade: o quadro 16:9 ampliado até a altura toda, recorte de 1080 no ponto de interesse).
L = trecho do longo (imagem+som), v = narração nova sobre a cena do longo (cena esticada + ambiente sem voz), E = cartela final."""
import sys, re, subprocess, difflib, unicodedata, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, "/home/claude/lobi")
import film_lobo as R, sscript_lobo as SS, wolf as WF
R.hour = lambda *a, **k: None
from faster_whisper import WhisperModel
W, H, FPS, SR = 1080, 1920, 30, 44100
KEYS = [s[0] for s in R.SEGS]; a = lambda k: R.SEG[k][0]
def nx(k):
    i = KEYS.index(k); return R.SEGS[i + 1][2] if i + 1 < len(R.SEGS) else R.TOTAL
def norm(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
def clean(s): return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", s)).strip()
def rd(p):
    x = subprocess.run(f"ffmpeg -loglevel error -i '{p}' -f f32le -ac 1 -ar {SR} -", shell=True, capture_output=True).stdout; return np.frombuffer(x, np.float32).copy()
MX = rd("/home/claude/lobi/mixn.wav"); BED = rd("/home/claude/lobi/bed.wav")
def S(n): return rd(f"/home/claude/vs/assets/sfx/{n}.wav")
def squeeze(x, maxgap=0.5, keep=0.36, thr=0.006):
    win = int(0.02 * SR); env = np.sqrt(np.convolve(x * x, np.ones(win) / win, "same")); q = env < thr
    nz = np.where(~q)[0]; s0 = max(0, nz[0] - int(0.03 * SR)); s1 = nz[-1] + int(0.12 * SR); x = x[s0:s1]; q = q[s0:s1]; out = []; i = 0; n = len(x)
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        if q[i] and j - i > maxgap * SR: out += [x[i:i + int(keep * SR / 2)], x[j - int(keep * SR / 2):j]]
        else: out.append(x[i:j])
        i = j
    return np.concatenate(out)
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
def longo_words(k):
    return [{"w": c["w"], "t0": c["t0"] - a(k), "t1": c["t1"] - a(k)} for c in R.CAPS if c["k"] == k]
def chunks(ws):
    out = []; cur = []
    for i, w in enumerate(ws):
        cur.append(w)
        if len(cur) >= 4 or re.search(r"[.!?…:]$", w["w"]) or (len(cur) >= 3 and w["w"].endswith(",")) or i == len(ws) - 1: out.append(cur); cur = []
    return out
def cap_local(img, ch, t, y, hot=R.YEL):
    cur = None
    for c in ch:
        if c[0]["t0"] - .05 <= t < c[-1]["t1"] + .25: cur = c
    if not cur: return
    words = [re.sub(r"[.,!?…:]+$", "", w["w"]).upper() for w in cur]; ci = max([i for i, w in enumerate(cur) if w["t0"] - .03 <= t] or [0])
    rows = [list(enumerate(words))] if len(words) <= 2 else [list(enumerate(words))[:(len(words) + 1) // 2], list(enumerate(words))[(len(words) + 1) // 2:]]
    for r, row in enumerate(rows):
        size = 80; f = R.fI(size); ws = [f.getlength(w) for _, w in row]; tot = sum(ws) + 18 * (len(ws) - 1)
        if tot > W - 110: size = int(80 * (W - 110) / tot); f = R.fI(size); ws = [f.getlength(w) for _, w in row]; tot = sum(ws) + 18 * (len(ws) - 1)
        x = W / 2 - tot / 2
        for (i, w), wl in zip(row, ws): R.paste(img, R.text_el(w, "inter", size, hot if i == ci else R.WHITE, 10), x + wl / 2, y + r * 94 - (47 if len(rows) == 2 else 0)); x += wl + 18
# ponto de interesse (x no quadro 16:9) por cena; FIT = cenas com texto largo (mostra o quadro inteiro sobre o fundo desfocado do próprio quadro)
FX = {"a3b": 1000, "a8": 1000, "a4": 1200, "a5": 1260, "a7": 1260, "a9": 1260, "a10": 1260, "d6": 1260, "d7": 1260, "d8": 1260, "b3": 1200, "b4": 1200, "a1": 520, "e2": 1150,
      "e9": 560, "e10": 560, "f3": 1250, "HAND": 1100, "f4": 1000, "f2": 1050, "b1": 1350, "HOWL": 650, "e6": 1450, "f5": 960, "g5": 960, "c4": 960, "e3": 340, "a11": 1100}
FIT = {"r1", "a6", "g4", "g7", "TITLE", "h1", "CH1", "CH2", "CH3", "CH4", "REAL", "END"}
def raw(T):
    i = max([n for n, s in enumerate(R.SEGS) if T >= s[2]] or [0]); k, sp, a0, b0 = R.SEGS[i]; n1 = R.SEGS[i + 1][2] if i + 1 < len(R.SEGS) else R.TOTAL
    R.FOCUS_SX = None; F_ = R.Fr(T); R.SC[k](F_, T, T - a0, n1 - a0); F_.flush(); return k, F_.img.convert("RGB")
def fx_of(k, T):
    if k == "f4" and T > R.wt("f4", "pegou", 4) - .1 and T < R.wt("f4", "desceu", 6) - .2: return 730
    if k == "f5" and T > R.wt("f5", "passou", 5) - .1: return 700
    if k == "e4" and T < R.wt("e4", "mesma", 2): return 560
    if k == "a11" and T >= R.wt("a11", "ferida", 6) - .2: return 960
    return FX.get(k, 960)
def native(k, T):
    t = T - a(k); im = Image.new("RGBA", (W, H), (12, 8, 8, 255))
    if k == "r1":
        ta = R.wt("r1", "argentina", 9); arg = T >= ta - .2; t0 = ta if arg else a(k)
        L = (["O LOBISOMEM", "VEIO COM OS", "PORTUGUESES.", "", "O 7º FILHO HOMEM", "VIRA LOBISOMEM", "SE O IRMÃO MAIS", "VELHO NÃO FOR", "O PADRINHO."] if not arg else
             ["NA ARGENTINA,", "O PRESIDENTE", "VIRA PADRINHO", "DO 7º FILHO.", "", "É LEI DESDE", "1974."])
        for i, l in enumerate(L):
            if l: R.paste(im, R.Tx(l, 92, R.YEL if (i < 3 and not arg) or (arg and i >= 5) else R.WHITE, 8), W / 2, 260 + i * 112, min(1, max(0, (T - t0 - i * .35) / .4)))
        return im, 1500
    n = 7.0; hl = True; q = False
    if k == "a6": n = 1 + (t / max(.5, nx(k) - a(k) - 1.5)) * 6.2; hl = t > nx(k) - a(k) - 1.2
    if k == "g4": q = True
    s = R.cairo.ImageSurface(R.cairo.FORMAT_ARGB32, W, H); c = R.cairo.Context(s)
    for i in range(7):
        u = max(0, min(1, n - i))
        if u <= 0: continue
        row = 0 if i < 4 else 1; col = i if i < 4 else i - 4; x = 190 + col * 233 + (116 if row else 0); y = 760 + row * 420
        c.save(); c.translate(x, y + 30 * (1 - R.ease(u))); c.scale(1.05, 1.05); R.C_sil(c, (.75, .1, .1) if (hl and i == 6) else (.85, .8, .72), u); c.restore()
    arr = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); im.alpha_composite(Image.fromarray(np.dstack([arr[:, :, [2, 1, 0]], arr[:, :, 3]]), "RGBA"))
    for i in range(7):
        if n - i > .3:
            row = 0 if i < 4 else 1; col = i if i < 4 else i - 4; R.paste(im, R.Tx(str(i + 1), 70, R.RED if (hl and i == 6) else (230, 220, 200), 6), 190 + col * 233 + (116 if row else 0), 760 + row * 420 + 210)
    if q: R.paste(im, R.Tx("?", 220, R.RED, 10), 190 + 2 * 233 + 116, 760 + 420 - 330, 1, R.back((t - 6) / .3))
    pass
    return im, 1560
def compose(T):
    k, fr = raw(T)
    if k in ("r1", "a6") or (k == "g4" and T >= R.wt("g4", "entao", 6) - .1) or (k == "g7" and T < R.wt("g7", "e", 2) - .1): return native(k, T)
    if k in FIT or (k in ("g4", "g7") ):
        bg = fr.resize((3413, 1920), Image.BILINEAR).crop((1166, 0, 2246, 1920)).filter(ImageFilter.GaussianBlur(30)); bg = Image.blend(bg, Image.new("RGB", (W, H)), .55)
        s = fr.resize((1080, 608), Image.LANCZOS); bg.paste(s, (0, 600)); return bg.convert("RGBA"), 1420
    fx = min(max((R.FOCUS_SX if R.FOCUS_SX is not None else fx_of(k, T)) * 1.7778, 540), 3413 - 540); big = fr.resize((3413, 1920), Image.BILINEAR)
    return big.crop((int(fx - 540), 0, int(fx + 540), 1920)).convert("RGBA"), 1480
def endcard(cfg, t):
    im = Image.new("RGBA", (W, H), (14, 4, 6, 255)); R.glow(im, 540, 700, 900, (200, 30, 20), .25)
    R.scr_draw_v = None
    s = R.cairo.ImageSurface(R.cairo.FORMAT_ARGB32, W, H); c = R.cairo.Context(s); WF.head(c, 540, 560, 1.15, .25 + .1 * np.sin(t * 3), 1.0, t)
    arr = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); im.alpha_composite(Image.fromarray(np.dstack([arr[:, :, [2, 1, 0]], arr[:, :, 3]]), "RGBA")); R.dark(im, .0)
    el = R.Tx(cfg["end"], 104, R.WHITE, 10); R.paste(im, el, W / 2, 1150, 1, min(1, (W - 80) / el.width) * R.back(t / .3))
    bx = Image.new("RGBA", (960, 150), R.RED + (255,)); ImageDraw.Draw(bx).text((480, 70), "A HISTÓRIA COMPLETA TÁ NO CANAL", font=R.F("anton", 62), fill=R.WHITE, anchor="mm"); R.paste(im, bx, W / 2, 1360, 1, R.back((t - .5) / .3), -2)
    R.paste(im, R.text_el("Contos Sombrosos · história fictícia inspirada no folclore", "inter", 32, (220, 200, 170), 0), W / 2, 1520, min(1, max(0, (t - .8) / .4)))
    R.paste(im, R.text_el("Música: Kevin MacLeod (incompetech.com) — CC BY 4.0", "inter", 22, (150, 150, 150), 0), W / 2, 1840); return im
def build(n):
    cfg = SS.SH[n]; segs = []; audio = []; t = 0.0
    for i, b in enumerate(cfg["beats"]):
        if b[0] == "L":
            k = b[1]; t0, t1 = a(k), nx(k); seg = MX[int(t0 * SR):int(t1 * SR)].copy(); f = int(.04 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f * 3:] *= np.linspace(1, 0, f * 3)
            hot = R.YEL if R.SPK[k] in ("N", "S") else (R.BB.LBL_K.get(k) or R.BB.LABEL.get(R.SPK[k]))[1]
            segs.append(dict(kind="L", k=k, t=t, d=t1 - t0, t0=t0, words=chunks(longo_words(k)), hot=hot)); audio.append(seg); t += t1 - t0
        else:
            key = f"s{n}_{i}" if b[0] == "v" else "END"; txt = b[2] if b[0] == "v" else SS.END
            v = squeeze(rd(f"/home/claude/lobi/svox/{key}.wav")); v = v / (np.abs(v).max() + 1e-9) * .8
            gap = .35 if b[0] == "v" else 1.6; d = len(v) / SR + gap; L = int(d * SR); k = b[1] if b[0] == "v" else None; bed = np.zeros(L, np.float32)
            if k: s0 = int(a(k) * SR); bb = BED[s0:s0 + L]; bed[:len(bb)] = bb * .9
            seg = bed.copy(); seg[:len(v)] += v; f = int(.04 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f * 3:] *= np.linspace(1, 0, f * 3)
            segs.append(dict(kind=b[0], k=k, t=t, d=d, words=chunks(words_of(v, txt)), hot=R.YEL)); audio.append(seg); t += d
    au = np.concatenate(audio); wh = S("whoosh_2"); hit = S("stinger_3")
    for s in segs[1:]:
        k0 = int(max(0, s["t"] - .06) * SR); w = wh[:len(au) - k0] * .3; au[k0:k0 + len(w)] += w
    k0 = int(segs[-1]["t"] * SR); h = hit[:len(au) - k0] * .4; au[k0:k0 + len(h)] += h
    au /= max(1.0, np.abs(au).max() / .98); return segs, au, t
def frame(cfg, s, tl):
    if s["kind"] == "E":
        im = endcard(cfg, tl); cap_local(im, s["words"], tl, 1700); return im
    if s["kind"] == "L": T = s["t0"] + tl
    else: k = s["k"]; s0, s1 = a(k), nx(k); T = s0 + min(s1 - s0 - 1 / FPS, tl * (s1 - s0) / s["d"])
    im, capy = compose(T)
    if tl < .3:
        sc = 1 + .06 * (1 - tl / .3); big = im.resize((int(W * sc), int(H * sc))); im = big.crop(((big.width - W) // 2, (big.height - H) // 2, (big.width - W) // 2 + W, (big.height - H) // 2 + H))
    if (s["k"] or "") not in R.NOCAP or s["kind"] == "v": cap_local(im, s["words"], tl, capy, s["hot"])
    return im
def make(n, sheet=False):
    cfg = SS.SH[n]; segs, au, total = build(n); out = f"/home/claude/lobi/short{n}.mp4"; sf.write(f"/tmp/claude-0/s_{n}.wav", au, SR)
    if sheet:
        ims = []; tt = 0.0
        while tt < total:
            s = [x for x in segs if x["t"] <= tt][-1]; ims.append(frame(cfg, s, tt - s["t"]).convert("RGB").resize((216, 384))); tt += 2.0
        c = Image.new("RGB", (216 * 10, 384 * ((len(ims) + 9) // 10)))
        for i, im in enumerate(ims): ImageDraw.Draw(im).text((4, 2), f"{i * 2}", fill=(255, 255, 0)); c.paste(im, ((i % 10) * 216, (i // 10) * 384))
        c.save(f"/tmp/claude-0/s_{n}.jpg", quality=75); print(n, round(total, 1)); return
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"/tmp/claude-0/s_{n}.wav",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-14:TP=-1.5", "-shortest", out], stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        tt = i / FPS; s = [x for x in segs if x["t"] <= tt + 1e-6][-1]; p.stdin.write(frame(cfg, s, tt - s["t"]).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print(n, out, round(total, 1))
if __name__ == "__main__":
    if sys.argv[1] == "sheet":
        for n in sys.argv[2:]: make(int(n), True)
    else:
        for n in sys.argv[1:]: make(int(n))
