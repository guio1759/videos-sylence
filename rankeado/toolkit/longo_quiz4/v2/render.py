import json, os, sys, math, random, subprocess, wave, numpy as np, skia
from dados import P, FASES, NQ, MAXP
from roteiro import S
W, H, FPS = 1920, 1080, 30
DUR = json.load(open("durs.json")); VD = json.load(open("vdur.json")); WD = json.load(open("words.json"))
ST = [0]
for d in DUR: ST.append(ST[-1] + d)
BPM = 81.0; VOFF = 0.12
def C(h, a=255): h = h.lstrip("#"); return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16), int(max(0, min(255, a))))
INK, CREAM, OK, NO, SUN, SKY = "#21123B", "#FFF6E3", "#14B866", "#F0413A", "#FFC629", "#46BEE8"
FA = {0: ("#FF8A3D", "#FF9D59"), 1: ("#FF8A3D", "#FF9D59"), 2: ("#0E9F92", "#22B3A5"), 3: ("#7D2F92", "#9140A6"), 4: ("#FFBE1A", "#FFCD4A")}
TF = {k: skia.Typeface.MakeFromFile(f"fonts/{f}") for k, f in {"b": "BowlbyOne.ttf", "t": "Bricolage-ExtraBold.ttf"}.items()}
_f = {}
def F(k, s):
    s = round(max(6, s) * 2) / 2
    if (k, s) not in _f: f = skia.Font(TF[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); _f[(k, s)] = f
    return _f[(k, s)]
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ez(x): x = cl(x); return 1 - (1 - x) ** 3
def io(x): x = cl(x); return x * x * (3 - 2 * x)
def bk(x, k=1.9): x = cl(x); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
def pt(col, a=255, st=None, w=0):
    p = skia.Paint(AntiAlias=True, Color=C(col, a))
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def tw(s, k, sz): return F(k, sz).measureText(s)
def text(c, s, x, y, k="t", sz=60, col=INK, al="c", out=None, ow=0, a=255):
    f = F(k, sz); w = f.measureText(s); x = x - w / 2 if al == "c" else (x - w if al == "r" else x)
    y = y + (0.36 if k == "t" else 0.37) * sz
    if out: c.drawString(s, x, y, f, pt(out, a, True, ow * 2))
    c.drawString(s, x, y, f, pt(col, a)); return w
def fitsz(s, k, sz, mw):
    w = tw(s, k, sz); return sz if w <= mw else sz * mw / w
def rr(c, x, y, w, h, r, col, a=255, ow=0, oc=INK, sh=0):
    R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    if sh: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + sh * .4, y + sh, w, h), r, r), pt(INK, a))
    c.drawRRect(R, pt(col, a))
    if ow: c.drawRRect(R, pt(oc, a, True, ow))
def poly(c, ps, p):
    q = skia.Path(); q.moveTo(*ps[0]); [q.lineTo(*z) for z in ps[1:]]; q.close(); c.drawPath(q, p)
class At:
    def __init__(s, c, x, y, sc=1., rot=0., sy=None): s.a = (c, x, y, sc, rot, sy)
    def __enter__(s): c, x, y, sc, r, sy = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(max(sc, 1e-3), max(sy if sy is not None else sc, 1e-3)); return c
    def __exit__(s, *e): s.a[0].restore()

# ---------- mídia ----------
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
_img = {}
def img(k):
    if k not in _img: _img[k] = skia.Image.open(f"fotos/{k}.jpg")
    return _img[k]
class Vid:
    """lê o vídeo em sequência (1 quadro por quadro do filme), em laço, cobrindo 16:9"""
    def __init__(s, vid, t0=0., w=W, h=H, key=False, pre="", rev=False):
        s.w, s.h, s.key, s.n, s.im = w, h, key, -1, None
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"vid/{vid}.mp4"]))
        vf = f"fps=30,scale={w}:{h}:force_original_aspect_ratio=increase:flags=bicubic,crop={w}:{h}" + pre
        if key: vf += ",chromakey=0x00b400:0.20:0.06,despill=green,format=rgba"
        s.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", *(["-stream_loop", "6"] if key else []), "-ss", str(min(float(t0), max(0, dur - 1))), "-i", f"vid/{vid}.mp4", "-an", "-vf", vf, "-pix_fmt", "rgba", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, bufsize=w * h * 8)
    def frame(s, n):
        while s.n < n:
            b = s.p.stdout.read(s.w * s.h * 4); s.n += 1
            if len(b) == s.w * s.h * 4: s.im = skia.Image.fromarray(np.frombuffer(b, np.uint8).reshape(s.h, s.w, 4).copy(), skia.ColorType.kRGBA_8888_ColorType)
        return s.im      # vídeo mais curto que a cena: segura o último quadro (o zoom continua)
def rays(c, t, cols, cx=W / 2, cy=H * .55, n=16, sp=7):
    c.drawColor(C(cols[0])); a0 = t * sp
    for i in range(n):
        a = math.radians(a0 + i * 360 / n); b = math.radians(a0 + (i + .5) * 360 / n); R = 2400
        poly(c, [(cx, cy), (cx + R * math.cos(a), cy + R * math.sin(a)), (cx + R * math.cos(b), cy + R * math.sin(b))], pt(cols[1]))
def dots(c, t, col, a=60, y0=0):
    p = pt(col, a)      # retícula de impressão, subindo devagar
    for j in range(12):
        r = 3 + 1.9 * j; y = H - 40 * (11 - j) - (t * 10) % 40 + 20
        for i in range(50): c.drawCircle(i * 40 + (20 if j % 2 else 0), y, max(1, r), p)
FULLK = {"ever", "baleia", "saara", "mara", "modi", "polo", "vostok", "japao", "cacha", "olimpo", "tubarao", "ibira", "muralha", "tart", "raio"}
CENY = {"baleia": .5, "mara": .45, "ibira": .5, "olimpo": .5, "tubarao": .5}
def draw_photo(c, k, t, fase, lado=False):
    im = img(k); iw, ih = im.width(), im.height()
    if k in FULLK:
        z = 1.05 + .014 * t; s = max(W / iw, H / ih) * z; dx = math.sin(t * .35) * 18
        c.drawImageRect(im, skia.Rect.MakeXYWH(W / 2 - iw * s / 2 + dx, H * CENY.get(k, .5) - ih * s * CENY.get(k, .5), iw * s, ih * s), SMP)
    else:               # foto em pé: INTEIRA, colada no cenário (nada de fundo desfocado)
        rays(c, t, FA[fase], 1180, 420); dots(c, t, INK, 26)
        s = min((560 if lado else 1150) / iw, 590 / ih); w, h = iw * s, ih * s; e = bk(t / .5)
        with At(c, 790 if lado else 1180, 450, .7 + .3 * e + .006 * t, -2.5 + math.sin(t * .8) * .8):
            rr(c, -w / 2 - 18, -h / 2 - 18, w + 36, h + 36, 6, "#FFFFFF", ow=5, sh=14)
            c.drawImageRect(im, skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), SMP)
            for sx in (-1, 1):
                with At(c, sx * w * .42, -h / 2 - 16, 1, sx * 24): rr(c, -70, -18, 140, 36, 3, SUN, 215)
def shade(c, a=150):
    g = skia.GradientShader.MakeLinear([(0, H * .45), (0, H)], [C(INK, 0), C(INK, a)]); c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=g))
    g = skia.GradientShader.MakeLinear([(0, 0), (0, 190)], [C(INK, 130), C(INK, 0)]); c.drawRect(skia.Rect.MakeWH(W, 190), skia.Paint(Shader=g))

# ---------- LOROTA ----------
def limb(c, pts, w, col):
    q = skia.Path(); q.moveTo(*pts[0]); q.quadTo(*pts[1], *pts[2]); c.drawPath(q, pt(INK, 255, True, w + 10)); c.drawPath(q, pt(col, 255, True, w))
def robot(c, x, y, sc, t, mood="feliz", mouth=0., nose=0., look=(0, 0), arms="idle", lamp=None, tg=None, rot=0.):
    """origem = chão entre os pés. mood: feliz, pensa, festa, culpado, sapeca, tenso"""
    tg = t if tg is None else tg; beat = tg * BPM / 60; b = abs(math.sin(math.pi * beat)); bob = -b * 9
    sq = 1 + .02 * (1 - b); jump = 0
    if mood == "festa": jump = -abs(math.sin(t * 7)) * 46 * max(0, 1 - t / 2.2)
    shake = math.sin(t * 60) * 3 if mood == "tenso" else 0
    c.drawOval(skia.Rect.MakeXYWH(x - 130 * sc, y - 16 * sc, 260 * sc, 34 * sc), pt(INK, 90))
    with At(c, x + shake * sc, y + jump * sc, sc, rot + math.sin(math.pi * beat) * 1.6, sc * sq):
        for s in (-1, 1):     # pernas e botas
            limb(c, [(s * 46, -110), (s * 56, -60), (s * 52, -22)], 20, "#5A6B8C")
            q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(s * 58 - 46, -34, 92, 40), 20, 20); c.drawPath(q, pt(NO)); c.drawPath(q, pt(INK, 255, True, 7))
        with At(c, 0, bob, 1):
            # braços
            wv = math.sin(t * 9) * 22
            A = {"idle": [(-150, -120), (150, -120)], "alto": [(-190, -350 + wv), (190, -350 - wv)], "aponta": [(-150, -120), (205, -265 + wv * .3)],
                 "queixo": [(-150, -120), (70, -232)], "tchau": [(-150, -120), (185, -360 + wv)], "culpa": [(-78, -205), (78, -205)], "abre": [(-215, -230 + wv * .3), (215, -230 - wv * .3)]}[arms]
            front = arms in ("queixo", "culpa")
            def braco(i):
                s = -1 if i == 0 else 1; hx, hy = A[i]; el = (s * 165, -170) if arms in ("idle", "queixo", "culpa") else (s * 160, -190)
                limb(c, [(s * 82, -205), el, (hx, hy)], 20, "#5A6B8C"); c.drawCircle(hx, hy, 27, pt(CREAM)); c.drawCircle(hx, hy, 27, pt(INK, 255, True, 7))
            if not front: braco(0); braco(1)
            else: braco(0) if arms == "queixo" else None
            # corpo
            q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-92, -248, 184, 152), 44, 44); c.drawPath(q, pt(SKY)); c.save(); c.clipPath(q, True); c.drawRect(skia.Rect.MakeXYWH(52, -260, 60, 200), pt("#2B9CC9")); c.restore(); c.drawPath(q, pt(INK, 255, True, 8))
            c.drawCircle(0, -166, 43, pt(CREAM)); c.drawCircle(0, -166, 43, pt(INK, 255, True, 7))     # mostrador na barriga
            ang = {"festa": -55, "culpado": 55}.get(mood, math.sin(t * (13 if mood == "tenso" else 3.1)) * 42)
            c.drawArc(skia.Rect.MakeXYWH(-30, -194, 60, 60), 190, 75, False, pt(OK, 255, True, 9)); c.drawArc(skia.Rect.MakeXYWH(-30, -194, 60, 60), 275, 75, False, pt(NO, 255, True, 9))
            r = math.radians(ang - 90); c.drawLine(0, -160, 27 * math.cos(r), -160 + 27 * math.sin(r), pt(INK, 255, True, 7)); c.drawCircle(0, -160, 7, pt(INK))
            # cabeça: televisãozinha
            tilt = {"pensa": -6, "sapeca": 7, "culpado": -4}.get(mood, 0) + math.sin(beat * math.pi / 2) * 2
            with At(c, 0, -262, 1, tilt):
                lc = lamp or (SUN if math.sin(t * 6) > 0 else "#FFE79A")
                c.drawLine(0, -210, 0, -262, pt(INK, 255, True, 16)); c.drawLine(0, -210, 0, -262, pt("#5A6B8C", 255, True, 6))
                if lamp: c.drawCircle(0, -280, 44, pt(lamp, 90))
                c.drawCircle(0, -280, 24, pt(lc)); c.drawCircle(0, -280, 24, pt(INK, 255, True, 7)); c.drawCircle(-7, -287, 6, pt("#FFFFFF", 220))
                for s in (-1, 1): rr(c, s * 152 - 17, -142, 34, 74, 12, SUN, ow=7)
                q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-146, -214, 292, 210), 62, 62); c.drawPath(q, pt(SKY)); c.save(); c.clipPath(q, True); c.drawRect(skia.Rect.MakeXYWH(-160, -34, 320, 50), pt("#2B9CC9")); c.drawOval(skia.Rect.MakeXYWH(-120, -212, 150, 34), pt("#FFFFFF", 110)); c.restore(); c.drawPath(q, pt(INK, 255, True, 9))
                rr(c, -118, -184, 236, 148, 42, "#1D2B4F", ow=7)
                bl = (t * .37) % 1 > .965 and mood not in ("festa",)
                for s in (-1, 1):
                    ex, ey = s * 58, -124
                    if mood == "festa": c.drawArc(skia.Rect.MakeXYWH(ex - 27, ey - 20, 54, 50), 200, 140, False, pt(CREAM, 255, True, 13))
                    elif bl: c.drawLine(ex - 24, ey, ex + 24, ey, pt(CREAM, 255, True, 10))
                    else:
                        hh = {"tenso": 74, "culpado": 60}.get(mood, 66); c.drawOval(skia.Rect.MakeXYWH(ex - 29, ey - hh / 2, 58, hh), pt(CREAM))
                        px, py = ex + cl(look[0], -1, 1) * 13, ey + cl(look[1], -1, 1) * 14; pr = 11 if mood == "tenso" else 15
                        c.drawCircle(px, py, pr, pt(INK)); c.drawCircle(px - 5, py - 5, 5, pt("#FFFFFF"))
                        if mood == "sapeca" and s == 1: c.drawRect(skia.Rect.MakeXYWH(ex - 32, ey - 36, 64, 30), pt("#1D2B4F"))
                        if mood in ("culpado", "pensa"): c.drawLine(ex - 26, ey - 42 + (-s * 9 if mood == "culpado" else s * 6), ex + 26, ey - 42 + (s * 9 if mood == "culpado" else -s * 6), pt(CREAM, 255, True, 9))
                for s in (-1, 1): c.drawCircle(s * 92, -84, 13, pt("#FF7A8A", 200))
                mo = cl(mouth); mw = 34 + 10 * (1 - mo)
                if mo > .12: rrh = 8 + 34 * mo; rr(c, -mw / 2 - 6, -66 - 4, mw + 12, rrh, min(16, rrh / 2), "#FF5A5F", ow=5, oc=CREAM)
                elif mood == "culpado": c.drawArc(skia.Rect.MakeXYWH(-26, -62, 52, 30), 200, 140, False, pt(CREAM, 255, True, 8))
                else: c.drawArc(skia.Rect.MakeXYWH(-28, -82, 56, 34), 20, 140, False, pt(CREAM, 255, True, 8))
                # nariz: antena telescópica
                L = nose; seg = 4; x0, y0 = 0, -88
                with At(c, x0, y0, 1, -tilt * .9 - 3 + math.sin(t * 24) * min(4, nose / 120)):
                    for i in range(seg if L > 12 else 0):
                        a, b2 = L * i / seg, L * (i + 1) / seg; th = 26 - i * 4
                        rr(c, a, -th / 2, b2 - a + 3, th, 5, "#FFB03A" if i % 2 == 0 else "#FF9320", ow=6)
                    c.drawCircle(L, 0, 20, pt(NO)); c.drawCircle(L, 0, 20, pt(INK, 255, True, 7)); c.drawCircle(L - 6, -7, 5.5, pt("#FFFFFF", 200))
            if front: braco(1); (braco(0) if arms == "culpa" else None)
            if mood == "tenso":
                for i in range(3): u = (t * 1.3 + i / 3) % 1; c.drawCircle(150 + 26 * u * (i - .5), -430 + 120 * u * u - 30 * u, 9 * (1 - u) + 2, pt("#BDEBFF", 235))

_env = {}
def mouth(k, t):
    if k not in _env:
        w = wave.open(f"v/v_{k:02d}.wav"); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; n = 44100 // 30
        e = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, max(1, len(a) - n), n)]); _env[k] = e / (np.percentile(e, 92) + 1e-6)
    i = int((t - VOFF) * 30); e = _env[k]
    if i < 0 or i >= len(e) or e[i] < .13: return 0.
    return cl(e[i] * .85) * (.75 + .25 * math.sin(t * 38))

# ---------- interface ----------
def hud(c, i, fase, t, done=None):
    done = i if done is None else done
    with At(c, 36, 34):
        rr(c, 0, 0, 268, 66, 18, CREAM, ow=6, sh=7); text(c, "RANKEADO", 134, 34, "b", 34, INK)
    w = 26; x0 = 338
    for j, p in enumerate(P):
        x = x0 + j * w; yy = 67 - (8 * abs(math.sin(t * 4)) if j == i else 0); col = (OK if p["ok"] else NO) if j < done else (SUN if j == i else CREAM)
        c.drawCircle(x + 13, yy, 11 if j < done or j == i else 7, pt(INK)); c.drawCircle(x + 13, yy, 8 if j < done or j == i else 4, pt(col))
    if i is not None:
        rr(c, 1140, 34, 170, 66, 18, INK); text(c, f"{i + 1}/{NQ}", 1225, 68, "b", 38, CREAM)
    for j, (n, col) in enumerate((("JOGADOR 1", "#2F6BFF"), ("JOGADOR 2", "#E83E8C"))): rr(c, 1340 + j * 275, 34, 262, 66, 18, col, ow=6, sh=7); text(c, n, 1471 + j * 275, 68, "b", 32, "#FFFFFF")
def wraptok(s, k, sz, mw):
    ws = s.split(); 
    def lay(z, n):
        best = None
        import itertools
        for cuts in itertools.combinations(range(1, len(ws)), n - 1):
            ls = [ws[a:b] for a, b in zip((0,) + cuts, cuts + (len(ws),))]; m = max(tw(" ".join(l).replace("*", ""), k, z) for l in ls)
            if best is None or m < best[0]: best = (m, ls)
        return best
    for n in (1, 2):
        if n > len(ws): break
        m, ls = lay(sz, n)
        if m <= mw or n == 2: return ls, min(sz, sz * mw / m)
def claim(c, k, i, t, strike=0., y=776):
    """placa da frase: as palavras entram quando são faladas"""
    p = P[i]; X, YY, WW, HH = 440, y, 1420, 214; e = bk(t / .42)
    with At(c, 0, (1 - e) * 330):
        rr(c, X, YY, WW, HH, 30, CREAM, ow=8, sh=13); ls, sz = wraptok(p["tela"], "t", 82, WW - 110); n = sum(map(len, ls)); lh = sz * 1.08
        wt = WD[k]; tot = max(1, len(wt)); fim = VD[k]; hl = False; j = 0
        for li, l in enumerate(ls):
            yl = YY + HH / 2 + (li - (len(ls) - 1) / 2) * lh; x = X + WW / 2 - tw(" ".join(l).replace("*", ""), "t", sz) / 2 + 6
            for w in l:
                if w.startswith("*"): hl = True
                w2 = w.replace("*", ""); a = bk((t - VOFF - fim * .82 * j / max(1, n)) / .22, 2.6); ww = tw(w2, "t", sz)
                if a > 0.02:
                    with At(c, x + ww / 2, yl, a): 
                        text(c, w2, 0, 0, "t", sz, "#D9481C" if hl else INK)
                        if hl: q = skia.Path(); q.moveTo(-ww / 2, sz * .5); q.quadTo(0, sz * .5 + 9, ww / 2, sz * .5 - 3); c.drawPath(q, pt(SUN, 255, True, 8))
                if w.endswith("*"): hl = False
                x += ww + tw(" ", "t", sz); j += 1
def botoes(c, t):
    for j, (lab, col, sg) in enumerate((("VERDADE", OK, -1), ("LOROTA", NO, 1))):
        a = bk((t - .06 * j) / .32); s = a * (1 + .035 * math.sin(t * 6.5 + j * math.pi))
        with At(c, 1000 + j * 560, 668, s, sg * 1.6 * math.sin(t * 3.2)):
            rr(c, -255, -62, 510, 124, 40, col, ow=9, sh=13); text(c, lab, 0, 0, "b", 74, "#FFFFFF", out=INK, ow=7)
def cronometro(c, t, T):
    r = cl(T - t, 0, T); u = r / T; n = math.ceil(r - 1e-6); hot = n <= 2; X0, X1, Y = 440, 1860, 1030
    rr(c, X0, Y - 17, X1 - X0, 34, 17, INK); xx = X0 + 40 + (X1 - X0 - 60) * u
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X0 + 5, Y - 12, max(1, xx - X0 - 5), 24), 12, 12), True); c.drawRect(skia.Rect.MakeXYWH(X0, Y - 20, X1 - X0, 40), pt(NO if hot else SUN))
    for q in range(-2, 60): x = X0 + q * 34 - (t * 60) % 34; poly(c, [(x, Y + 14), (x + 16, Y + 14), (x + 32, Y - 14), (x + 16, Y - 14)], pt("#FFFFFF", 90))
    c.restore(); k = 1 + .35 * (1 - ez((t % 1) / .3))
    with At(c, xx, Y, k, math.sin(t * 20) * (6 if hot else 0)): c.drawCircle(0, 0, 43, pt(NO if hot else SUN)); c.drawCircle(0, 0, 43, pt(INK, 255, True, 8)); text(c, str(max(n, 1)), 0, 0, "b", 48, "#FFFFFF" if hot else INK)
    if hot: a = 150 * (1 - (t % 1)); c.drawRect(skia.Rect.MakeWH(W, H), pt(NO, a, True, 34))
def faixas(c, u, cols, entrando):
    """transição em faixas diagonais: entrando cobre a tela; saindo descobre"""
    for i in range(5):
        v = io(cl(u * 1.7 - i * .14)); y0 = i * H / 5; w = W + 420
        x = -w + v * (w - 0) - 210 if entrando else v * (w + 60) - 210
        poly(c, [(x, y0), (x + w, y0), (x + w - 90, y0 + H / 5 + 1), (x - 90, y0 + H / 5 + 1)], pt([cols[0], cols[1], CREAM, cols[1], cols[0]][i]))
CONF = [(random.Random(i).random(), random.Random(i + 999).random(), random.Random(i + 77).random()) for i in range(130)]
def confete(c, t, a=1.):
    for i, (r1, r2, r3) in enumerate(CONF):
        side = -1 if i % 2 else 1; x0 = W / 2 - side * (W / 2 + 20); vx = side * (420 + 1250 * r1); vy = -(900 + 950 * r2); k = 1 - math.exp(-1.5 * t)
        x = x0 + vx * k / 1.1; y = H * .8 + vy * k / 1.2 + 460 * t * t
        if y > H + 30: continue
        with At(c, x, y, 1, r3 * 360 + t * 420 * (r1 - .5), abs(math.cos(t * 9 * r2 + r3 * 6)) + .08): c.drawRect(skia.Rect.MakeXYWH(-12, -9, 24, 18), pt([OK, SUN, NO, SKY, "#E83E8C", CREAM][i % 6]))
def legenda(c, s, t, y=150):
    if not s: return
    w = tw(s, "t", 30) + 44; e = ez((t - .3) / .4); rr(c, W - 36 - w * e, y, w + 60, 50, 14, INK, 225); text(c, s, W - 36 - w * e + 22, y + 26, "t", 30, CREAM, "l")
def barras(c, p, t, x=1130, y=170):
    bs = p["bars"]; n = len(bs); h = 60 + n * 118; e = bk(t / .4); mx = max(b[1] for b in bs)
    if e <= .02: return
    with At(c, x + 365, y + h / 2, e, (1 - ez(t / .5)) * 6):
        c.translate(-365, -h / 2); rr(c, 0, 0, 730, h, 28, CREAM, ow=8, sh=13)
        for i, (lab, v, tx) in enumerate(bs):
            yy = 34 + i * 118; u = ez((t - .3 - .35 * i) / .9); text(c, lab, 34, yy + 16, "t", 36, INK, "l"); wd = max(14, 662 * v / mx)
            rr(c, 34, yy + 42, 662, 48, 16, "#E9DCC0"); rr(c, 34, yy + 42, max(30, wd * u), 48, 16, [OK, SKY, SUN][i % 3], ow=5)
            if u > .5: ins = wd > 300; text(c, tx, 34 + wd * u + (-16 if ins else 16), yy + 66, "b", 32, "#FFFFFF" if ins else INK, "r" if ins else "l")

# ---------- ilustrações animadas ----------
def pessoa(c, x, base, h, col, t=0, wave=False):
    s = h / 8
    with At(c, x, base, s):
        for q in (-1, 1): rr(c, q * .52 - .42, -4.1, .84, 4.1, .35, INK); rr(c, q * .52 - .3, -4, .6, 3.85, .28, "#5A6B8C")
        for q in (-1, 1): c.drawLine(q * 1.05, -6.1, q * (1.5 + (.9 if wave and q == 1 else 0)), -3.8 if not (wave and q == 1) else -8.1 + .3 * math.sin(t * 8), pt(INK, 255, True, .72)); c.drawLine(q * 1.05, -6.1, q * (1.5 + (.9 if wave and q == 1 else 0)), -3.8 if not (wave and q == 1) else -8.1 + .3 * math.sin(t * 8), pt(col, 255, True, .45))
        rr(c, -1.15, -6.75, 2.3, 3.2, .7, col, ow=.16); c.drawCircle(0, -7.45, .62, pt("#C98B5E")); c.drawCircle(0, -7.45, .62, pt(INK, 255, True, .16))
def regua(c, base, px, x=560):
    c.drawLine(x, base, W, base, pt(INK, 255, True, 8))
    for j in range(0, 31): y = base - j * .1 * px; c.drawLine(x, y, x + (46 if j % 5 == 0 else 22), y, pt(INK, 255, True, 5)); (text(c, f"{j / 10:.1f} m".replace(".", ","), x + 60, y, "t", 30, INK, "l") if j % 5 == 0 and j else None)
def ilustra(c, nome, t, k, i, fase):
    fr = int(round(t * FPS)); X = SC
    if nome == "dino":
        rays(c, t, ("#5BB947", "#6FCB5A"), 1180, 700); dots(c, t, INK, 30)
        with At(c, 1200 - 40 * math.sin(t * .5), 60, 1.0): c.drawImageRect(X["v"].frame(fr), skia.Rect.MakeXYWH(-760, -30, 1520, 856), SMP)
    elif nome == "altoq":
        rays(c, t, FA[fase], 1300, 600); regua(c, 740, 200); pessoa(c, 980, 740, 1.73 * 200, SKY); text(c, "1,73 m", 980, 740 - 380, "b", 36, INK)
        with At(c, 1420, 740, 1, math.sin(t * 2) * 1.2): rr(c, -150, -610, 300, 612, 24, NO, ow=9, sh=12); [c.drawLine(-150 + j * 60, -606, -150 + j * 60, -4, pt("#B92A25", 255, True, 10)) for j in range(1, 5)]; text(c, "?", 0, -310, "b", 260, SUN, out=INK, ow=12)
    elif nome == "altor":
        rays(c, t, FA[fase], 1300, 600); regua(c, 740, 200); hh = 1.73 + (2.72 - 1.73) * ez((t - 1.2) / 1.3)
        rr(c, 760, 740 - 420, 190, 420, 6, "#A86B3C", ow=8); c.drawCircle(920, 540, 9, pt(SUN)); text(c, "porta 2,10 m", 855, 740 - 446, "t", 32, INK)
        pessoa(c, 1080, 740, 346, SKY); text(c, "1,73 m", 1080, 368, "b", 32, INK); pessoa(c, 1400, 740, hh * 200, NO, t, True); yy = 740 - hh * 200; c.drawLine(1240, yy, 1700, yy, pt(INK, 255, True, 5)); text(c, f"{hh:.2f} m".replace(".", ","), 1690, yy + 44, "b", 62, NO, "c", CREAM, 8)
    elif nome == "pista":
        c.drawImageRect(X["v"].frame(fr), skia.Rect.MakeWH(W, H), SMP); c.drawRect(skia.Rect.MakeWH(W, H), pt(INK, 90)); v = min(9.58, max(0, t - 1.0) * 4.2)
        with At(c, 1330, 430, bk(t / .5) * (1 + .03 * math.sin(t * 5)), math.sin(t * 2) * 2):
            rr(c, -36, -342, 72, 70, 14, SUN, ow=9); c.drawCircle(8, 16, 270, pt(INK)); c.drawCircle(0, 0, 270, pt(CREAM)); c.drawCircle(0, 0, 270, pt(INK, 255, True, 18))
            for a in range(60): r = math.radians(a * 6); r0 = 232 if a % 5 else 214; c.drawLine(r0 * math.sin(r), -r0 * math.cos(r), 246 * math.sin(r), -246 * math.cos(r), pt(INK, 255, True, 4 if a % 5 else 9))
            r = math.radians(v / 10 * 360); c.drawLine(0, 0, 190 * math.sin(r), -190 * math.cos(r), pt(NO, 255, True, 14)); c.drawCircle(0, 0, 18, pt(INK)); text(c, f"{v:.2f}".replace(".", ","), 0, 96, "b", 100, INK)
    elif nome == "placar":
        rays(c, t, ("#178A4C", "#1F9C58"), 1180, 420); n = int(149 * io((t - 1.0) / 5.0))
        for j in range(26):
            r1 = random.Random(j).random(); r2 = random.Random(j + 50).random(); u = (t * (.35 + .3 * r1) + r2) % 1; bx, by, br = 480 + 1400 * r1, -60 + 1200 * u, 26 + 16 * r2
            with At(c, bx, by, br / 30, t * 200 * (r1 - .5)):
                c.drawCircle(0, 0, 30, pt("#FFFFFF")); c.drawCircle(0, 0, 30, pt(INK, 255, True, 5)); poly(c, [(11 * math.sin(math.radians(72 * q)), -11 * math.cos(math.radians(72 * q))) for q in range(5)], pt(INK)); [c.drawLine(11 * math.sin(math.radians(72 * q)), -11 * math.cos(math.radians(72 * q)), 27 * math.sin(math.radians(72 * q)), -27 * math.cos(math.radians(72 * q)), pt(INK, 255, True, 4)) for q in range(5)]
        with At(c, 1200, 420, bk(t / .5), math.sin(t * 1.4) * .8):
            rr(c, -560, -250, 1120, 500, 40, INK, ow=16, oc=SUN, sh=16); text(c, "ADEMA", -270, -170, "b", 56, CREAM); text(c, "EMYRNE", 300, -170, "b", 56, CREAM); pul = 1 + .05 * abs(math.sin(t * 14)) * (n < 149)
            with At(c, -270, 40, pul): text(c, str(n), 0, 0, "b", 212, SUN)
            text(c, "×", 60, 40, "b", 110, CREAM); text(c, "0", 300, 40, "b", 250, SUN)
    elif nome in ("palavraq", "palavrar"):
        rays(c, t, FA[fase], 1180, 380); w = "ANTICONSTITUCIONALISSIMAMENTE" if nome == "palavraq" else "PNEUMOULTRAMICROSCOPICOSSILICOVULCANOCONIÓTICO"; rows = [w[:15], w[15:]] if nome == "palavraq" else [w[:16], w[16:32], w[32:]]
        sz = 82; g = 6; idx = 0; t0, dt = (.7, .055)
        if nome == "palavrar":
            z = [x for x in WD[k] if x[0].lower().startswith("pneumo")]
            if z: t0 = z[0][1] + VOFF; dt = max(.02, (z[0][2] - z[0][1]) / 46)
        for ri, row in enumerate(rows):
            xx = 1150 - len(row) * (sz + g) / 2; y = (300 if nome == "palavraq" else 210) + ri * 112
            for ch in row:
                a = bk((t - t0 - idx * dt) / .25, 2.4)
                if a > .02:
                    with At(c, xx + sz / 2, y + sz / 2, a, (idx % 5 - 2) * 1.4 * math.sin(t * 2 + idx)): rr(c, -sz / 2, -sz / 2, sz, sz, 12, CREAM, ow=5, sh=6); text(c, ch, 0, 0, "b", 50, INK)
                xx += sz + g; idx += 1
        if nome == "palavrar" and t > t0:
            n = int(cl((t - t0) / dt, 0, 46))
            with At(c, 1150, 610, 1 + .04 * math.sin(t * 9)): rr(c, -240, -48, 480, 96, 30, INK); text(c, f"{n} letras", 0, 0, "b", 56, SUN)
    elif nome == "venus":
        c.drawColor(C("#150C2B")); r0 = random.Random(5)
        for j in range(150): c.drawCircle(r0.random() * W, r0.random() * H, 1 + 2 * r0.random(), pt("#FFFFFF", 90 + 120 * abs(math.sin(t * 1.5 + j))))
        cx, cy, R = 1200, 405, 290; d = 243 * io((t - .8) / 6.2); ao = -90 + 360 * min(d, 225) / 225 + (d - 225) / 225 * 360 * (d > 225); c.drawCircle(cx, cy, R, pt(CREAM, 70, True, 5)); c.drawArc(skia.Rect.MakeXYWH(cx - R, cy - R, 2 * R, 2 * R), -90, min(360, 360 * d / 225), False, pt(SUN, 255, True, 10))
        for q in (118, 104): c.drawCircle(cx, cy, q + 4 * math.sin(t * 3), pt(SUN, 60))
        c.drawCircle(cx, cy, 88, pt(SUN)); text(c, "SOL", cx, cy, "b", 44, INK); a = math.radians(ao); vx, vy = cx + R * math.cos(a), cy + R * math.sin(a)
        with At(c, vx, vy, 1, -360 * d / 243): c.drawCircle(0, 0, 62, pt("#F2A65A")); c.drawArc(skia.Rect.MakeXYWH(-62, -62, 124, 124), 200, 70, False, pt("#FFD9A0", 255, True, 10)); c.drawCircle(0, 0, 62, pt(INK, 255, True, 6)); c.drawLine(0, 0, 0, -92, pt(NO, 255, True, 12)); c.drawCircle(0, -92, 14, pt(NO))
        for j, (lab, T, col) in enumerate((("volta no Sol", 225, SUN), ("giro em si mesmo", 243, NO))):
            y = 230 + j * 170; rr(c, 480, y, 360, 130, 24, CREAM, ow=6); text(c, lab, 660, y + 36, "t", 34, INK); text(c, f"{int(min(d, T))} dias", 660, y + 88, "b", 48, INK if d < T else OK)
SC = {}
def midia(c, spec, t, k, i, fase, slot):
    tp, v = spec.split(":")
    if tp == "f": draw_photo(c, v, t, fase, slot == 'r' and bool(P[i]['bars'])); return
    if tp == "i": ilustra(c, v, t, k, i, fase); return
    vid, t0 = v.split("@"); key = slot + vid
    if key not in SC: SC[key] = Vid(vid, t0)
    im = SC[key].frame(int(round(t * FPS))); z = 1.03 + .008 * t; c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.drawImage(im, -W / 2, -H / 2, SMP); c.restore()
def full(spec): return not (spec.startswith("f:") and spec[2:] not in FULLK) and not spec.startswith("i:")

# ---------- cenas ----------
def cena(k):
    tp, x, fala, _ = S[k]; D = DUR[k]; g0 = ST[k]
    if tp == "q":
        p = P[x]; fs = p["fase"]; T0 = VD[k] + .35
        def fn(c, t):
            midia(c, p["m"], t, k, x, fs, "q")
            if full(p["m"]): shade(c)
            legenda(c, p["leg"], t); hud(c, x, fs, t); r = t - T0; tm = p["timer"]
            if r >= 0: botoes(c, r); cronometro(c, r, tm)
            md = "feliz" if r < 0 else ("tenso" if r > tm - 2 else "pensa"); robot(c, 235, 1052, 1.02, t, md, mouth(k, t), 0, (.8, -.5) if r < 0 else (math.sin(t * 2.2), -.3), "aponta" if r < 0 else "queixo", tg=g0 + t)
            claim(c, k, x, t)
            if t < .4 and S[k - 1][0] != "dica": faixas(c, t / .4, FA[fs], False)
        return fn
    if tp == "r":
        p = P[x]; fs = p["fase"]; ok = p["ok"]; TA = 1.15; big = p["big"]; num = None
        def fn(c, t):
            cols = ("#12A85C", "#1CBD6A") if ok else ("#E0342E", "#EE4A41")
            def palco():
                rays(c, t * 5, cols, W / 2, 560); dots(c, t, INK, 32); w = "VERDADE!" if ok else "LOROTA!"; sz = 230; xx = W / 2 + 190 - tw(w, "b", sz) / 2; pu = 1 + .10 * max(0, 1 - t / .16)
                n = 0 if ok else 900 * bk((t - .12) / .5, 1.1); robot(c, 310, 1052, 1.4, t, "festa" if ok else "culpado", mouth(k, t), n * .8, (0, 0) if ok else (.9, .4), "alto" if ok else "culpa", OK if ok else NO, g0 + t)
                for j, ch in enumerate(w):
                    a = bk((t - .02 * j) / .2, 3); cw = tw(ch, "b", sz)
                    if a > .02:
                        with At(c, xx + cw / 2, 325 + 16 * math.sin(t * 9 + j * .7), a * pu, (j % 2 * 2 - 1) * 3): text(c, ch, 0, 0, "b", sz, "#FFFFFF", out=INK, ow=16)
                    xx += cw
                if ok: confete(c, t)
            if t < TA: palco()
            u = cl((t - (TA - .25)) / .45)
            if u > 0:                       # abre em círculo para a resposta
                tt = t - (TA - .25); c.save()
                if u < 1: q = skia.Path(); R = 1500 * io(u); q.addCircle(1150, 430, R); c.clipPath(q, True)
                midia(c, p["r"], tt, k, x, fs, "r")
                if full(p["r"]) or p["r"] == "i:pista": shade(c, 170)
                legenda(c, p["legr"], tt); hud(c, x, fs, t, x + 1)
                if ok and t < 2.6: confete(c, t)
                if p["bars"]: barras(c, p, tt - 1.0, y=225 if p['legr'] else 170)
                n = 0 if ok else 190 * (1 - .75 * io((t - 3) / 1.2)); robot(c, 235, 1052, 1.02, t, "feliz" if t > 2.2 else ("festa" if ok else "culpado"), mouth(k, t), n, (.7, -.4), "aponta" if t < D - 1 else "idle", OK if ok else NO, g0 + t)
                e = bk((tt - .25) / .4)
                if e > .01:                 # placa do fato
                    with At(c, 1150, 890, 1, (1 - ez((tt - .25) / .5)) * -4):
                        c.translate(0, (1 - e) * 360); rr(c, -710, -112, 1420, 214, 30, CREAM, ow=8, sh=13); sel = OK
                        with At(c, -710 + 130, -112, 1, -4): rr(c, -150, -34, 300, 62, 18, OK if ok else NO, ow=6); text(c, "é verdade" if ok else "era lorota", 0, -3, "b", 36, "#FFFFFF")
                        z = fitsz(big, "b", 124, 1320); text(c, big, 0, -22, "b", z * (1 + .06 * max(0, 1 - (tt - .3) / .3)), sel, "c", INK, 5); text(c, p["sub"], 0, 66, "t", fitsz(p["sub"], "t", 46, 1300), INK)
                c.restore()
                if u < 1: c.drawCircle(1150, 430, 1500 * io(u), pt(CREAM, 255, True, 26))
            nx = S[k + 1][0] if k + 1 < len(S) else ""
            if t > D - .3 and nx: faixas(c, (t - D + .3) / .3, FA[P[x + 1]["fase"] if x + 1 < NQ else 4], True)
        return fn
    if tp == "gancho":
        spec = {1: "f:mara", 2: "v:198984@4", 3: "v:52177@0"}.get(x); fr = {1: "O Maracanã é o maior estádio do mundo", 2: "Da Lua, dá pra ver a Muralha da China", 3: "Um jogo já terminou 149 a 0"}
        def fn(c, t):
            if x == 0:
                rays(c, t * 4, FA[1], W / 2, 620); dots(c, t, INK, 30); robot(c, W / 2 - 60, 1770, 2.6, t + 1, "sapeca", mouth(k, t), 20 * math.sin(t * 3) + 20, (0, 0), "idle", tg=t)
                for w, xx, yy, sz, col, t0 in (("SÓ 1", 400, 175, 190, CREAM, 0), ("É VERDADE", 1440, 175, 140, SUN, .35)):
                    a = bk((t - t0 + .12) / .25, 3)
                    if a > .02:
                        with At(c, xx, yy, a, -3): text(c, w, 0, 0, "b", sz, col, out=INK, ow=15)
                return
            tm = 99 if x < 3 else 2.75
            if t < tm:
                midia(c, spec, t, k, 0, 1, "g"); shade(c, 200); a = bk(t / .25, 2.6)
                with At(c, 210, 250, a, -8 + 3 * math.sin(t * 4)): c.drawCircle(6, 12, 130, pt(INK)); c.drawCircle(0, 0, 130, pt([SUN, SKY, "#FF6B5E"][x - 1])); c.drawCircle(0, 0, 130, pt(INK, 255, True, 12)); text(c, str(x), 0, 0, "b", 170, INK)
                z = fitsz(fr[x], "t", 104, 1640)
                with At(c, W / 2, 900, .9 + .1 * a): rr(c, -870, -100, 1740, 200, 34, CREAM, ow=9, sh=14); text(c, fr[x], 0, 0, "t", z, INK)
                if t < .12: c.drawRect(skia.Rect.MakeWH(W, H), pt("#FFFFFF", 170 * (1 - t / .12)))
            else:
                q = t - tm; rays(c, t * 2, FA[3]); dots(c, t, INK, 30); trio(c, q, None); a = bk((q - .3) / .4)
                with At(c, W / 2, 170, a, 2 * math.sin(t * 3)): text(c, "QUAL DELAS?", 0, 0, "b", 170, SUN, out=INK, ow=15)
                robot(c, W / 2, 1078, .66, t, "sapeca", mouth(k, t), 25, (math.sin(t * 3), .1), "abre", tg=g0 + t)
        return fn
    if tp == "ola":
        tn = next((w[1] for w in WD[k] if w[0].startswith("nariz")), VD[k] - .4) + VOFF
        def fn(c, t):
            rays(c, t * 2, FA[1], 640, 640); dots(c, t, INK, 30); n = 1250 * bk((t - tn) / .7, 1.0) if t > tn else 14 * math.sin(t * 5) + 14
            robot(c, 500, 1062, 1.6, t, "culpado" if t > tn else ("sapeca" if t > 1.6 else "feliz"), mouth(k, t), n, (.9, 0) if t > tn else (.4, -.1), "culpa" if t > tn else ("tchau" if t < 1.6 else "abre"), NO if t > tn else None, g0 + t)
            a = bk((t - .35) / .35)
            if a > .02 and t < tn + 9:
                with At(c, 1290, 165, a, -3 + math.sin(t * 2)): text(c, "LOROTA", 0, 0, "b", 230, CREAM, out=INK, ow=17); rr(c, -390, 125, 780, 76, 22, INK); text(c, "o robô que não sabe mentir", 0, 163, "t", 48, SUN)
        return fn
    if tp == "regras":
        wt = {w[0].lower().strip(".,!?"): w[1] + VOFF for w in WD[k]}; it = [(wt.get("trinta", 2), "30 frases", SKY), (wt.get("verdade", 3), "Verdade ou lorota?", CREAM), (wt.get("acertou", 5), "Acertou: +1 ponto", "#5BE39A"), (wt.get("bônus", 7), "Bônus: +2 pontos", SUN), (wt.get("perder", 8), "Perdeu: lava a louça", "#FF8E86")]
        def fn(c, t):
            rays(c, t, FA[2], 1500, 700); dots(c, t, INK, 30)
            for j, (n, col) in enumerate((("JOGADOR 1", "#2F6BFF"), ("JOGADOR 2", "#E83E8C"))):
                with At(c, 330 + j * 640, 130, bk((t - .1 - .15 * j) / .35), 1.5 * math.sin(t * 3 + j)): rr(c, -270, -66, 540, 132, 34, col, ow=9, sh=12); text(c, n, 0, 0, "b", 66, "#FFFFFF", out=INK, ow=6)
            with At(c, 650, 130, bk((t - .5) / .3, 3)): text(c, "×", 0, 0, "b", 100, CREAM, out=INK, ow=9)
            for j, (t0, s, col) in enumerate(it):
                a = bk((t - t0) / .32)
                if a > .02:
                    with At(c, 130 - (1 - a) * 900, 260 + j * 156): rr(c, 0, 0, 1040, 128, 30, col, ow=8, sh=11); text(c, s, 44, 66, "b", 66, INK, "l")
            robot(c, 1540, 1040, 1.6, t, "sapeca" if t > it[4][0] else "feliz", mouth(k, t), 20, (-.8, 0), "abre" if int(t / 1.8) % 2 else "idle", tg=g0 + t)
        return fn
    if tp == "fase":
        nome, dif = FASES[x]
        def fn(c, t):
            rays(c, t * 5, FA[x], W / 2, 600, 20); dots(c, t, INK, 34)
            for j in range(4):        # degraus de dificuldade
                h = 90 + j * 95; e = bk((t - .1 - .08 * j) / .3); xx = 1180 + j * 172; on = j < x; rr(c, xx, 1010 - h * e, 158, h * e + 80, 16, [OK, SUN, "#FF7A3D", "#E83E8C"][j] if on else "#FFFFFF", 255 if on else 70, ow=8)
            c.drawRect(skia.Rect.MakeXYWH(0, 1010, W, 70), pt(INK)); jx = 1180 + (x - 1) * 172 + 79; jy = 1010 - (90 + (x - 1) * 95); u = io((t - .55) / .5); robot(c, 420 + (jx - 420) * u, 1010 + (jy - 1010) * u - 260 * math.sin(math.pi * u), .9 if x > 1 else .95, t, "sapeca" if x == 3 else "feliz", mouth(k, t), 70 * abs(math.sin(t * 2)) if x == 3 else 0, (-.6, -.2), "alto" if t < 1.4 else "abre", tg=g0 + t)
            with At(c, 640, 330, bk(t / .35, 2.6), -4): text(c, nome, 0, 0, "b", fitsz(nome, "b", 190, 1120), CREAM if x != 4 else "#E83E8C", out=INK, ow=17)
            with At(c, 560, 540, bk((t - .3) / .3), 2): rr(c, -330, -58, 660, 116, 34, INK); text(c, dif, 0, 0, "b", 66, SUN)
            nq = sum(p["fase"] == x for p in P)
            with At(c, 560, 690, bk((t - .55) / .3), -1): text(c, f"{nq} frases", 0, 0, "t", 74, CREAM if x != 4 else INK)
            if t < .35: faixas(c, t / .35, FA[x], False)
            if t > D - .3: faixas(c, (t - D + .3) / .3, FA[x], True)
        return fn
    if tp == "meio":
        def fn(c, t):
            if x == "girafa":
                rays(c, t * 16, ("#2F6BFF", "#4A80FF"), W / 2, 540, 22); sh = 7 * math.sin(t * 40) * max(0, 1 - t)
                for sx in (-1, 1):
                    with At(c, W / 2 + sx * 700, 520, bk(t / .3) * (1 + .06 * math.sin(t * 9)), sx * 10): q = [(20, -260), (-110, 40), (-10, 40), (-50, 270), (120, -50), (15, -50), (80, -260)]; poly(c, [(a + 10, b + 16) for a, b in q], pt(INK)); poly(c, q, pt(SUN)); poly(c, q, pt(INK, 255, True, 12))
                with At(c, W / 2 + sh, 300, bk(t / .3, 3), -3): text(c, "RELÂMPAGO", 0, 0, "b", 190, SUN, out=INK, ow=17)
                with At(c, W / 2, 500, bk((t - .7) / .3)): rr(c, -430, -62, 860, 124, 34, CREAM, ow=8, sh=11); text(c, "3 segundos por frase", 0, 0, "b", 58, INK)
                robot(c, W / 2, 1062, .86, t, "tenso", mouth(k, t), 0, (0, 0), "alto", tg=g0 + t)
            else:
                rays(c, t * 2, FA[2]); dots(c, t, INK, 30); trio(c, t, 0 if t > 3.4 else None, t - 3.4)
                with At(c, W / 2, 170, bk(t / .3)): text(c, "METADE DO JOGO", 0, 0, "b", 140, CREAM, out=INK, ow=14)
                robot(c, W / 2, 1078, .66, t, "pensa", mouth(k, t), 0, (math.sin(t * 2), 0), "queixo", tg=g0 + t)
            f2 = 1 if x == "girafa" else 2
            if t < .35: faixas(c, t / .35, FA[f2], False)
            if t > D - .3: faixas(c, (t - D + .3) / .3, FA[f2], True)
        return fn
    if tp == "dica":
        def fn(c, t):
            rays(c, t * 2, FA[3], W / 2, 620); dots(c, t, INK, 34); robot(c, 620, 1050, 1.7, t, "sapeca", mouth(k, t), 60 * io((t - 1) / 1.5) * abs(math.sin(t * 3)) + 10, (.7, 0), "abre", tg=g0 + t)
            with At(c, 1330, 330, bk((t - .1) / .3), -3): rr(c, -430, -190, 860, 330, 60, CREAM, ow=9, sh=14); poly(c, [(-330, 130), (-430, 250), (-210, 134)], pt(CREAM)); text(c, "DICA DO LOROTA", 0, -110, "b", 62, "#7D2F92"); (text(c, "Essa é verdade.", 0, -20, "t", 80, INK) if t > .9 else None); (text(c, "Pode confiar em mim...", 0, 70, "t", 66, INK) if t > 1.9 else None)
            if t < .35: faixas(c, t / .35, FA[3], False)
        return fn
    if tp == "fim":
        cr = json.load(open("musica.json"))["credito"]
        def fn(c, t):
            rays(c, t * 2, FA[4], 1450, 640, 20); dots(c, t, INK, 30); robot(c, 1500, 1040 if t < D - 7 else 960, 1.55 if t < D - 7 else 1.2, t, "festa" if t < 2 else "feliz", mouth(k, t), 0, (-.7, 0), "alto" if t < 2 else ("tchau" if t > VD[k] - 2.5 else "aponta"), OK, g0 + t)
            with At(c, 640, 190, bk(t / .35), -3): text(c, "FIM DE JOGO", 0, 0, "b", 150, "#E83E8C", out=INK, ow=15)
            with At(c, 640, 400, bk((t - .8) / .3)): rr(c, -480, -74, 960, 148, 36, INK); text(c, f"valia {MAXP} pontos", 0, 0, "b", 84, SUN)
            with At(c, 640, 620, bk((t - 2.6) / .3), 1.5): rr(c, -480, -100, 960, 200, 36, CREAM, ow=9, sh=13); text(c, "comenta seu placar", 0, -40, "t", 74, INK); text(c, "eu 28 × 20 ela", 0, 46, "b", 64, NO)
            with At(c, 640, 820, bk((t - 6) / .3)): text(c, "Quiz novo todo sábado", 0, 0, "b", 60, INK)
            if t < 4: confete(c, t)
            if t > D - 7: rr(c, 0, 930, W, 150, 0, INK, 255 * ez((t - D + 7) / .4)); text(c, "Vídeos: Pixabay · Fotos: Wikimedia Commons (autores e licenças na descrição) · Ilustrações e Lorota: Rankeado BR", W / 2, 978, "t", 30, CREAM); text(c, cr, W / 2, 1030, "t", 30, CREAM)
        return fn
def trio(c, t, morto, tm=0):
    for j, (kk, s) in enumerate((("mara", "Maracanã, o maior"), ("muralha", "Muralha vista da Lua"), ("placar", "149 a 0"))):
        e = bk((t - .12 * j) / .35); x = 340 + j * 620; m = morto == j
        with At(c, x, 470, e, [-3, 2, -2][j]):
            rr(c, -275, -190, 550, 400, 26, CREAM, ow=9, sh=14); r = skia.Rect.MakeXYWH(-250, -165, 500, 280)
            if kk == "placar": rr(c, -250, -165, 500, 280, 16, INK); text(c, "149 × 0", 0, -25, "b", 100, SUN)
            else: im = img(kk); s2 = max(500 / im.width(), 280 / im.height()); c.save(); c.clipRect(r); c.drawImageRect(im, skia.Rect.MakeXYWH(-im.width() * s2 / 2, -25 - im.height() * s2 / 2, im.width() * s2, im.height() * s2), SMP); c.restore()
            text(c, s, 0, 162, "t", 44, INK)
            if m: a = bk(tm / .25, 3); (rr(c, -275, -190, 550, 400, 26, NO, 110), [c.drawLine(-210 * a, -140 * q * a, 210 * a, 140 * q * a, pt(NO, 255, True, 34)) for q in (-1, 1)]) if a > 0 else None

def prep(k):
    SC.clear(); tp, x = S[k][:2]
    sp = [P[x]["m"]] if tp == "q" else ([P[x]["r"]] if tp == "r" else [])
    if "i:dino" in sp: SC["v"] = Vid(140144, 0, 1520, 856, True, ",tpad=stop_mode=clone:stop_duration=6")
    if "i:pista" in sp: SC["v"] = Vid(271375, 0)
SURF = None
def quadro(k, fn, t):
    global SURF
    if SURF is None: SURF = skia.Surface(np.zeros((H, W, 4), np.uint8)); 
    c = SURF.getCanvas(); c.save(); c.clear(0xFF000000); fn(c, t); c.restore(); return SURF
def render(k):
    prep(k); fn = cena(k); n = int(round(DUR[k] * FPS)); out = f"sc/{k:02d}.mp4"; arr = np.zeros((H, W, 4), np.uint8); sf = skia.Surface(arr); c = sf.getCanvas()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra" if skia.kN32_ColorType == skia.kBGRA_8888_ColorType else "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-threads", "2", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    for i in range(n): c.save(); c.clear(0xFF000000); fn(c, i / FPS); c.restore(); p.stdin.write(sf.makeImageSnapshot().toarray(colorType=skia.kN32_ColorType).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.rename(out + ".tmp.mp4", out)
    return k
if __name__ == "__main__":
    os.makedirs("sc", exist_ok=True)
    if sys.argv[1] == "still":
        for a in sys.argv[2:]:
            k, t = a.split("@"); k = int(k); prep(k); sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(0xFF000000); cena(k)(c, float(t) if float(t) >= 0 else DUR[k] + float(t)); sf.makeImageSnapshot().save(f"/tmp/claude-0/s_{k:02d}_{t}.jpg", skia.kJPEG, 88)
    else:
        from concurrent.futures import ProcessPoolExecutor
        ks = [int(z) for z in sys.argv[2:]] or range(len(S))
        with ProcessPoolExecutor(2, max_tasks_per_child=1) as ex:
            for k in ex.map(render, ks): print("ok", k, flush=True)
