import json, os, math, random, subprocess, wave, numpy as np, skia
W, H, FPS = 1920, 1080, 30; VOFF = .12
def C(h, a=255): h = h.lstrip("#"); return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16), int(max(0, min(255, a))))
INK, CREAM, RED, BLUE, SUN, GREEN, ORANGE = "#1E1438", "#FFF7E6", "#FF4B3E", "#2D6BFF", "#FFC42E", "#17B26A", "#FF8A2B"
TF = {"b": skia.Typeface.MakeFromFile("fonts/Lilita.ttf"), "t": skia.Typeface.MakeFromFile("fonts/Bricolage-ExtraBold.ttf")}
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
def fitsz(s, k, sz, mw): w = tw(s, k, sz); return sz if w <= mw else sz * mw / w
def text(c, s, x, y, k="t", sz=60, col=INK, al="c", out=None, ow=0, a=255):
    f = F(k, sz); w = f.measureText(s); x = x - w / 2 if al == "c" else (x - w if al == "r" else x); y += .35 * sz
    if out: c.drawString(s, x, y, f, pt(out, a, True, ow * 2))
    c.drawString(s, x, y, f, pt(col, a)); return w
def rr(c, x, y, w, h, r, col, a=255, ow=0, oc=INK, sh=0):
    R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    if sh: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + sh * .4, y + sh, w, h), r, r), pt(INK, a))
    c.drawRRect(R, pt(col, a))
    if ow: c.drawRRect(R, pt(oc, a, True, ow))
def path(ps, close=True):
    q = skia.Path(); q.moveTo(*ps[0]); [q.lineTo(*z) for z in ps[1:]]; (q.close() if close else None); return q
def poly(c, ps, p): c.drawPath(path(ps), p)
def blob(c, q, col, ow=8, oc=INK): c.drawPath(q, pt(col)); c.drawPath(q, pt(oc, 255, True, ow)) if ow else None
def oval(c, x, y, rx, ry, col, ow=0, a=255): r = skia.Rect.MakeXYWH(x - rx, y - ry, 2 * rx, 2 * ry); c.drawOval(r, pt(col, a)); c.drawOval(r, pt(INK, a, True, ow)) if ow else None
class At:
    def __init__(s, c, x, y, sc=1., rot=0., sy=None): s.a = (c, x, y, sc, rot, sy)
    def __enter__(s): c, x, y, sc, r, sy = s.a; c.save(); c.translate(x, y); c.rotate(r); k = lambda v: v if abs(v) > 1e-3 else 1e-3; c.scale(k(sc), k(sy if sy is not None else abs(sc))); return c
    def __exit__(s, *e): s.a[0].restore()
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def grad(c, x0, y0, x1, y1, c0, a0, c1, a1, rect=None):
    g = skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], [C(c0, a0), C(c1, a1)]); c.drawRect(rect or skia.Rect.MakeWH(W, H), skia.Paint(Shader=g))
# ---------- mídia ----------
MI = json.load(open("midia/midia.json")); _img = {}
def img(p):
    if p not in _img: _img[p] = skia.Image.open(p)
    return _img[p]
class Vid:
    def __init__(s, k, t0=0.):
        s.n, s.im = -1, None
        s.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-stream_loop", "3", "-ss", str(t0), "-i", f"midia/{k}.mp4", "-an", "-vf", "fps=30", "-pix_fmt", "rgba", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, bufsize=W * H * 4)
    def frame(s, n):
        while s.n < n:
            b = s.p.stdout.read(W * H * 4); s.n += 1
            if len(b) == W * H * 4: s.im = skia.Image.fromarray(np.frombuffer(b, np.uint8).reshape(H, W, 4).copy(), skia.ColorType.kRGBA_8888_ColorType)
        return s.im
# ---------- personagens (desenho próprio) ----------
def membro(c, pts, w, col):
    q = skia.Path(); q.moveTo(*pts[0]); q.quadTo(*pts[1], *pts[2]); c.drawPath(q, pt(INK, 255, True, w + 11)); c.drawPath(q, pt(col, 255, True, w))
def ovo_path(rx=120, h=310):
    q = skia.Path(); q.moveTo(0, -h); q.cubicTo(rx * .78, -h, rx * 1.12, -h * .52, rx * 1.02, -h * .33); q.cubicTo(rx * .92, -h * .03, rx * .5, 0, 0, 0); q.cubicTo(-rx * .5, 0, -rx * .92, -h * .03, -rx * 1.02, -h * .33); q.cubicTo(-rx * 1.12, -h * .52, -rx * .78, -h, 0, -h); q.close(); return q
def olho(c, x, y, r, look, t, mood, seed=0.):
    bl = ((t + seed) * .31) % 1 > .962
    if mood == "festa": c.drawArc(skia.Rect.MakeXYWH(x - r, y - r * .6, 2 * r, 1.6 * r), 200, 140, False, pt(INK, 255, True, 10)); return
    if bl or mood == "dorme": c.drawArc(skia.Rect.MakeXYWH(x - r, y - r * .9, 2 * r, 1.5 * r), 20, 140, False, pt(INK, 255, True, 9)); return
    oval(c, x, y, r, r * 1.16, "#FFFFFF", 7); pr = r * (.34 if mood in ("tenso", "choque") else .52); px, py = x + cl(look[0], -1, 1) * r * .42, y + cl(look[1], -1, 1) * r * .45
    oval(c, px, py, pr, pr * 1.1, INK); c.drawCircle(px - pr * .32, py - pr * .36, pr * .32, pt("#FFFFFF"))
def ovo(c, x, y, sc, t, mood="feliz", mouth=0., look=(0, 0), arms="idle", rot=0., flip=1, rach=0.):
    b = abs(math.sin(t * 4.2)); jump = -abs(math.sin(t * 7)) * 60 * max(0, 1 - t / 2.4) if mood == "festa" else 0; sh = math.sin(t * 58) * 3 if mood == "tenso" else 0
    oval(c, x, y, 120 * sc * (1 + jump / 400), 20 * sc, INK, a=80)
    with At(c, x + sh * sc, y + jump * sc, sc * flip, rot + math.sin(t * 2.1) * 2, sc):
        for s in (-1, 1):
            membro(c, [(s * 42, -80), (s * 50, -48), (s * 46, -22)], 17, CREAM); q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(s * 50 - 42 + 6, -34, 88, 36), 18, 18); blob(c, q, BLUE, 7); c.drawLine(s * 50 - 30, -6, s * 50 + 44, -6, pt("#FFFFFF", 255, True, 7))
        sq = 1 + .025 * (1 - b)
        with At(c, 0, -66 - 7 * b, 1 / sq ** .5, 0, sq):
            wv = math.sin(t * 9) * 20
            A = {"idle": [(-158, -70), (158, -70)], "alto": [(-175, -330 + wv), (175, -330 - wv)], "aponta": [(-150, -75), (205, -210 + wv * .3)], "queixo": [(-150, -75), (52, -92)], "tchau": [(-150, -75), (180, -320 + wv)], "cintura": [(-108, -70), (108, -70)], "abre": [(-200, -190 + wv * .3), (200, -190 - wv * .3)]}[arms]
            def br(i):
                s = -1 if i == 0 else 1; hx, hy = A[i]; el = {"cintura": (s * 205, -120), "queixo": (s * 180, -60)}.get(arms, (s * 165, -130)); membro(c, [(s * 108, -128), el, (hx, hy)], 15, CREAM); oval(c, hx, hy, 24, 24, "#FFFFFF", 7)
            br(0); (br(1) if arms != "queixo" else None)
            q = ovo_path(); c.drawPath(q, pt(CREAM)); c.save(); c.clipPath(q, True)
            oval(c, -60, -60, 200, 330, "#F0D9B0"); oval(c, 22, -172, 138, 190, CREAM); oval(c, 46, -258, 26, 40, "#FFFFFF", a=230); c.restore()
            for fx, fy in ((-78, -58), (-58, -38), (72, -46), (84, -72), (-20, -288)): c.drawCircle(fx, fy, 5, pt("#D9A86B"))
            c.drawPath(q, pt(INK, 255, True, 9))
            for s in (-1, 1): oval(c, s * 84, -112, 17, 12, "#FF9C8A", a=220)
            for s in (-1, 1): olho(c, s * 44, -165, 33, look, t, mood)
            by = {"tenso": (-218, 12), "pensa": (-216, -8), "sapeca": (-214, -12), "choque": (-226, 8), "bravo": (-206, -14)}.get(mood)
            if by: [c.drawLine(s * 24, by[0] - s * 0 + (by[1] if s else 0) * (-1), s * 68, by[0] + by[1], pt(INK, 255, True, 11)) for s in (-1, 1)]
            mo = cl(mouth)
            if mo > .1:
                h = 10 + 42 * mo; w = 62 - 12 * mo; q2 = skia.Path(); q2.addRoundRect(skia.Rect.MakeXYWH(-w / 2, -104, w, h), min(w, h) * .48, min(w, h) * .48); c.drawPath(q2, pt("#8E1F2F")); c.save(); c.clipPath(q2, True); oval(c, 0, -104 + h, w * .36, h * .4, "#FF7B7B"); c.restore(); c.drawPath(q2, pt(INK, 255, True, 7))
            elif mood == "choque": oval(c, 0, -84, 14, 18, "#8E1F2F", 7)
            elif mood == "tenso": q3 = path([(-26, -86), (-13, -94), (0, -86), (13, -94), (26, -86)], False); c.drawPath(q3, pt(INK, 255, True, 8))
            else: c.drawArc(skia.Rect.MakeXYWH(-30, -116, 60, 40), 20, 140, False, pt(INK, 255, True, 9))
            # gravatinha
            poly(c, [(-34, -46), (0, -32), (-34, -14)], pt(RED)); poly(c, [(34, -46), (0, -32), (34, -14)], pt(RED)); poly(c, [(-34, -46), (0, -32), (-34, -14)], pt(INK, 255, True, 6)); poly(c, [(34, -46), (0, -32), (34, -14)], pt(INK, 255, True, 6)); oval(c, 0, -31, 9, 10, SUN, 5)
            if rach > 0: rachadura(c, rach, 0, -300)
            if arms == "queixo": br(1)
RC = [[(0, 0), (-18, 40), (14, 66), (-10, 104), (22, 132), (2, 170)], [(14, 66), (56, 80), (70, 112), (100, 120)], [(-10, 104), (-50, 110), (-66, 146), (-98, 150)], [(22, 132), (60, 158), (54, 200)]]
def rachadura(c, u, x=0, y=0, w=7):
    for i, l in enumerate(RC):
        v = cl(u * 2.2 - i * .4); n = v * (len(l) - 1); ps = []
        if v <= 0: continue
        for j in range(len(l)):
            if j <= n: ps.append(l[j])
            elif j - 1 < n: f = n - (j - 1); ps.append((l[j - 1][0] + (l[j][0] - l[j - 1][0]) * f, l[j - 1][1] + (l[j][1] - l[j - 1][1]) * f))
        if len(ps) > 1: c.save(); c.translate(x, y); c.drawPath(path(ps, False), pt(INK, 255, True, w)); c.restore()
def galinha(c, x, y, sc, t, mood="brava", look=(0, 0), arms="idle", rot=0., flip=1, bico=0., placa=None):
    """olha para a ESQUERDA (flip=1)"""
    b = abs(math.sin(t * 3.7 + 1)); jump = -abs(math.sin(t * 8)) * 50 * max(0, 1 - t / 2) if mood == "festa" else 0; sh = math.sin(t * 50) * 4 if mood in ("brava2",) else 0
    PEN, PEN2, AS = "#C9552B", "#A63F1E", "#E0713C"
    oval(c, x, y, 130 * sc, 20 * sc, INK, a=80)
    with At(c, x + sh * sc, y + jump * sc, sc * flip, rot + math.sin(t * 1.9) * 1.6, sc):
        for s in (-1, 1):
            c.drawLine(s * 34, -84, s * 36, -8, pt(INK, 255, True, 21)); c.drawLine(s * 34, -84, s * 36, -8, pt(ORANGE, 255, True, 11))
            for a in (-34, 0, 34): c.drawLine(s * 36, -10, s * 36 + a, 2, pt(INK, 255, True, 19)); 
            for a in (-34, 0, 34): c.drawLine(s * 36, -10, s * 36 + a, 2, pt(ORANGE, 255, True, 10))
        with At(c, 0, -74 - 6 * b, 1, 0, 1 + .02 * b):
            for i in range(3):        # rabo
                with At(c, 110, -130, 1, 30 + i * 26 + 5 * math.sin(t * 4 + i)): oval(c, 0, -78, 27, 84, [PEN2, AS, PEN][i], 8)
            q = skia.Path(); q.moveTo(-60, -300); q.cubicTo(20, -330, 62, -270, 66, -200); q.cubicTo(150, -190, 170, -90, 118, -36); q.cubicTo(70, 10, -70, 12, -118, -34); q.cubicTo(-160, -90, -128, -170, -116, -210); q.cubicTo(-120, -260, -100, -290, -60, -300); q.close()
            for cx, cy, r in ((-72, -304, 24), (-34, -322, 29), (8, -306, 23)): oval(c, cx, cy, r, r * 1.15, RED, 8)
            c.drawPath(q, pt(PEN)); c.save(); c.clipPath(q, True); oval(c, 40, 20, 170, 70, PEN2); oval(c, -80, -60, 90, 74, "#F2C79A")
            for i in range(5): c.drawArc(skia.Rect.MakeXYWH(-110 + i * 34, -84 + (i % 2) * 14, 34, 26), 20, 140, False, pt(PEN2, 255, True, 6))
            c.restore(); c.drawPath(q, pt(INK, 255, True, 9))
            # bico e barbela
            o = 16 * bico; oval(c, -122, -186, 17, 26, RED, 7)
            poly(c, [(-108, -236), (-176, -214 - o * .3), (-106, -204)], pt(SUN)); poly(c, [(-108, -236), (-176, -214 - o * .3), (-106, -204)], pt(INK, 255, True, 8))
            if o > 2: poly(c, [(-106, -204), (-160, -196 + o), (-100, -186 + o * .5)], pt(ORANGE)); poly(c, [(-106, -204), (-160, -196 + o), (-100, -186 + o * .5)], pt(INK, 255, True, 7))
            m2 = {"brava2": "brava"}.get(mood, mood)
            for xx, r in ((-84, 25), (-22, 31)): olho(c, xx, -246, r, look, t, m2, 1.3)
            if m2 == "brava": c.drawLine(-108, -284, -66, -268, pt(INK, 255, True, 12)); c.drawLine(8, -290, -46, -270, pt(INK, 255, True, 12))
            if m2 == "choque": c.drawLine(-106, -288, -70, -296, pt(INK, 255, True, 10)); c.drawLine(8, -294, -38, -300, pt(INK, 255, True, 10))
            wv = math.sin(t * 11) * 14
            ang = {"idle": 8 + wv * .2, "alto": -120 + wv, "cintura": 30, "placa": -70 + wv * .15}[arms]
            if placa:
                with At(c, 112, -250, 1, 4 + 2 * math.sin(t * 3)): 
                    c.drawLine(0, 0, 0, 170, pt(INK, 255, True, 22)); c.drawLine(0, 0, 0, 170, pt("#B9824A", 255, True, 11)); z = 50; w = tw(placa, "b", z) + 60; 
                    c.save(); c.scale(flip, 1); rr(c, -w / 2, -90, w, 104, 18, CREAM, ow=9); text(c, placa, 0, -38, "b", z, RED); c.restore()
            with At(c, 50, -128, 1, ang): q = skia.Path(); q.moveTo(-26, -6); q.cubicTo(20, -40, 92, -10, 104, 50); q.cubicTo(70, 56, 64, 62, 50, 74); q.cubicTo(34, 66, 20, 72, 6, 70); q.cubicTo(-26, 50, -40, 20, -26, -6); q.close(); blob(c, q, AS, 8)
_env = {}
def boca(k, t):
    if k not in _env:
        w = wave.open(f"v/v_{k:02d}.wav"); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; n = 1470
        e = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, max(1, len(a) - n), n)]); _env[k] = e / (np.percentile(e, 92) + 1e-6)
    i = int((t - VOFF) * 30); e = _env[k]
    if i < 0 or i >= len(e) or e[i] < .13: return 0.
    return cl(e[i] * .85) * (.75 + .25 * math.sin(t * 38))
CONF = [(random.Random(i).random(), random.Random(i + 999).random(), random.Random(i + 77).random()) for i in range(90)]
def confete(c, t):
    for i, (r1, r2, r3) in enumerate(CONF):
        side = -1 if i % 2 else 1; x0 = W / 2 - side * (W / 2 + 20); vx = side * (420 + 1250 * r1); vy = -(900 + 950 * r2); k = 1 - math.exp(-1.5 * t)
        x = x0 + vx * k / 1.1; y = H * .8 + vy * k / 1.2 + 460 * t * t
        if y > H + 30: continue
        with At(c, x, y, 1, r3 * 360 + t * 420 * (r1 - .5), abs(math.cos(t * 9 * r2 + r3 * 6)) + .08): c.drawRect(skia.Rect.MakeXYWH(-12, -9, 24, 18), pt([GREEN, SUN, RED, BLUE, CREAM][i % 5]))
