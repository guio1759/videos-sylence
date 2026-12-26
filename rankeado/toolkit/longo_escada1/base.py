import math, json, skia, numpy as np
W, H, FPS = 1920, 1080, 30
INK, CREAM, SUN, RED, PINK, BLUE, OK = "#1C1440", "#FFF4DC", "#FFC93C", "#F2433A", "#FF8FB1", "#4FC3EA", "#22B573"
def C(h, a=255): h = h.lstrip("#"); return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(max(0, min(255, a))))
TF = {"b": skia.Typeface.MakeFromFile("fonts/TitanOne.ttf"), "t": skia.Typeface.MakeFromFile("fonts/Baloo2-ExtraBold.ttf")}; _f = {}
def F(k, s):
    s = round(max(6, s) * 2) / 2
    if (k, s) not in _f: f = skia.Font(TF[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); _f[(k, s)] = f
    return _f[(k, s)]
cl = lambda x, a=0., b=1.: max(a, min(b, x))
def ez(x): x = cl(x); return 1 - (1 - x) ** 3
def io(x): x = cl(x); return x * x * (3 - 2 * x)
def bk(x, k=1.9): x = cl(x); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
def pt(col, a=255, w=0):
    p = skia.Paint(AntiAlias=True, Color=C(col, a))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def tw(s, k, sz): return F("t" if k == "b" and any(z in s for z in "≈→>²") else k, sz * (1.06 if k == "b" and any(z in s for z in "≈→>²") else 1)).measureText(s)
def text(c, s, x, y, k="b", *a, **q):
    if k == "b" and any(z in s for z in "≈→>²"): k = "t"; a = (a[0] * 1.06, *a[1:]) if a else a
    return _text(c, s, x, y, k, *a, **q)
def _text(c, s, x, y, k="b", sz=60, col=INK, al="c", out=None, ow=0, a=255, mw=0):
    if mw and F(k, sz).measureText(s) > mw: sz *= mw / F(k, sz).measureText(s)
    f = F(k, sz); w = f.measureText(s); x = x - w / 2 if al == "c" else (x - w if al == "r" else x); y += .35 * sz
    if out: c.drawString(s, x, y, f, pt(out, a, ow * 2))
    c.drawString(s, x, y, f, pt(col, a)); return w
class At:
    def __init__(s, c, x, y, sc=1, rot=0, sy=None): s.c, s.v = c, (x, y, sc, rot, sc if sy is None else sy)
    def __enter__(s): x, y, sc, r, sy = s.v; s.c.save(); s.c.translate(x, y); s.c.rotate(r); s.c.scale(sc, sy); return s.c
    def __exit__(s, *a): s.c.restore()
def P(*pts, close=True):
    q = skia.Path(); q.moveTo(*pts[0])
    for p in pts[1:]:
        if len(p) == 2: q.lineTo(*p)
        elif len(p) == 4: q.quadTo(*p)
        else: q.cubicTo(*p)
    if close: q.close()
    return q
def sh(c, q, col, ow=7, a=255):
    if col: c.drawPath(q, pt(col, a))
    if ow: c.drawPath(q, pt(INK, a, ow))
def rr(c, x, y, w, h, r, col, ow=7, a=255, shd=0):
    R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    if shd: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + shd, y + shd, w, h), r, r), pt(INK, 110))
    c.drawRRect(R, pt(col, a))
    if ow: c.drawRRect(R, pt(INK, a, ow))
def ov(c, x, y, rx, ry, col, ow=7, a=255):
    R = skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry); c.drawOval(R, pt(col, a))
    if ow: c.drawOval(R, pt(INK, a, ow))
def ln(c, pts, col=INK, w=7, a=255): c.drawPath(P(*pts, close=False), pt(col, a, w))
def mix(a, b, f):
    a, b = a.lstrip("#"), b.lstrip("#"); f = cl(f); return "#" + "".join("%02X" % round(int(a[i:i+2], 16) * (1 - f) + int(b[i:i+2], 16) * f) for i in (0, 2, 4))
def grad(c, a, b, y0=0, y1=H, x=0, w=W): c.drawRect(skia.Rect.MakeXYWH(x, y0, w, y1 - y0), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [C(a), C(b)])))
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def rnd(i, k=0): x = math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - math.floor(x)
# ---------- céu conforme o valor ----------
SKY = [(0, "#FFD79A", "#FFEBC8"), (5.7, "#FFD79A", "#FFEBC8"), (6.3, "#5CC8F5", "#C9F0FF"), (9, "#3AA4EE", "#B5E6FF"), (10, "#1F6BD0", "#8CCBF7"), (10.8, "#0E2A73", "#3E86DA"), (11.05, "#070B28", "#1E2A6E"), (13, "#05071C", "#241A55")]
def sky(c, v, t, sc=0.):
    l = math.log10(max(1, v)); j = max(i for i, s in enumerate(SKY) if s[0] <= l); a = SKY[j]; b = SKY[min(j + 1, len(SKY) - 1)]; f = (l - a[0]) / max(1e-6, b[0] - a[0])
    grad(c, mix(a[1], b[1], f), mix(a[2], b[2], f))
    if l < 6:       # papel de parede da casa
        for i in range(-1, 20):
            c.drawRect(skia.Rect.MakeXYWH(i * 108 + 30, 0, 50, H), pt("#FFFFFF", 46))
    elif l < 10.9:
        for i in range(9):
            y = (rnd(i) * 1500 + t * (26 + 14 * rnd(i, 2)) + sc * .35) % 1500 - 200; x = rnd(i, 3) * 2000 - 40; s = .7 + rnd(i, 4) * .9; nuvem(c, x, y, s, 215)
    else:
        for i in range(120): r = 1 + 2.4 * rnd(i, 5); c.drawCircle(rnd(i) * W, (rnd(i, 1) * H + t * 5 + sc * .12 * (.4 + rnd(i, 6))) % H, r, pt("#FFFFFF", 110 + 140 * abs(math.sin(t * 1.3 + i))))
def nuvem(c, x, y, s=1, a=255):
    p = pt("#FFFFFF", a)
    for dx, dy, r in ((-70, 10, 42), (-20, -16, 58), (44, -4, 50), (90, 16, 34)): c.drawCircle(x + dx * s, y + dy * s, r * s, p)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 108 * s, y + 6 * s, 230 * s, 46 * s), 23 * s, 23 * s), p)
def raios(c, x, y, col, t, a=60, n=14):
    for i in range(n):
        g = math.radians(t * 9 + i * 360 / n); g2 = g + math.radians(180 / n); c.drawPath(P((x, y), (x + 2400 * math.cos(g), y + 2400 * math.sin(g)), (x + 2400 * math.cos(g2), y + 2400 * math.sin(g2))), pt(col, a))
# ---------- dinheiro ----------
def nota(c, x, y, s=1, rot=0, holo=0):
    with At(c, x, y, s, rot):
        if holo: rr(c, -110, -50, 220, 100, 8, "#0A2A55", 0, 150); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-110, -50, 220, 100), 8, 8), pt("#58F0FF", 255, 4)); text(c, "100", 0, 0, "b", 56, "#58F0FF"); return
        rr(c, -110, -50, 220, 100, 8, "#8FD6EE", 6); rr(c, -98, -39, 196, 78, 6, "#C6EEF8", 0); c.drawCircle(-48, 0, 30, pt("#58B4D6"))
        c.drawPath(P((-70, 0), (-50, -20, -28, 0), (-50, 20, -70, 0)), pt("#FFFFFF")); c.drawPath(P((-30, 0), (-18, -11), (-18, 11)), pt("#FFFFFF")); c.drawCircle(-60, -4, 3, pt(INK))
        text(c, "100", 42, 2, "b", 48, "#1E6E92")
def moeda(c, x, y, r=60, rot=0, fx=1.):
    with At(c, x, y, r / 60, rot):
        c.scale(max(.06, abs(fx)), 1); ov(c, 0, 0, 60, 60, "#E8B53A", 6); ov(c, 0, 0, 40, 40, "#D9DEE6", 4); text(c, "1", 0, 2, "b", 58, "#5B6172")
def pilha_tex(holo=False):      # holo: False = maços com cinta, True = holograma, 'solta' = notas soltas (até R$ 200 mil)
    sf = skia.Surface(320, 480); c = sf.getCanvas(); c.clear(0)
    for j in range(12):
        y = j * 40; 
        if holo == 'solta':
            for i in range(4): dx = (rnd(j * 4 + i) - .5) * 22; c.drawRect(skia.Rect.MakeXYWH(12 + dx, y + i * 10, 296, 10), pt(('#A9E2F3', '#C6EEF8', '#93D7EC', '#B7E7F5')[i])); c.drawRect(skia.Rect.MakeXYWH(12 + dx, y + i * 10, 296, 10), pt(INK, 200, 3))
            continue
        if holo:
            c.drawRect(skia.Rect.MakeXYWH(10, y + 2, 300, 36), pt("#0B3A6B", 120)); c.drawRect(skia.Rect.MakeXYWH(10, y + 2, 300, 36), pt("#58F0FF", 210, 3))
            text(c, "".join("01"[int(rnd(j * 9 + i) * 2)] for i in range(14)), 160, y + 20, "t", 28, "#58F0FF", a=150); continue
        dx = (rnd(j) - .5) * 12; c.drawRect(skia.Rect.MakeXYWH(10 + dx, y, 300, 40), pt("#A9E2F3" if j % 2 else "#93D7EC"))
        for i in range(1, 6): c.drawLine(12 + dx, y + i * 6.6, 308 + dx, y + i * 6.6, pt("#4C9FBE", 170, 2))
        c.drawRect(skia.Rect.MakeXYWH(118 + dx, y, 84, 40), pt("#FFF4DC")); c.drawRect(skia.Rect.MakeXYWH(118 + dx, y, 84, 40), pt("#E4B94E", 255, 3)); text(c, "10 MIL", 160 + dx, y + 21, "t", 21, "#A5711A")
        c.drawRect(skia.Rect.MakeXYWH(10 + dx, y, 300, 40), pt(INK, 255, 5))
    return sf.makeImageSnapshot()
_T = {}
def coluna(c, x, top, w, off, holo=False, bot=H + 10):
    if holo not in _T: _T[holo] = pilha_tex(holo)
    im = _T[holo]; s = w / 320; h = 480 * s; c.save(); c.clipRect(skia.Rect.MakeLTRB(x - w, top, x + w, bot)); y = top - h + (off % h)
    while y < bot: c.drawImageRect(im, skia.Rect.MakeXYWH(x - w / 2, y, w, h + .5), SMP); y += h
    c.restore()
    q = P((x - w * .47, top + 4), (x - w * .38, top - w * .13), (x + w * .38, top - w * .13), (x + w * .47, top + 4))
    if holo is True: sh(c, q, "#0B3A6B", 0, 200); c.drawPath(q, pt("#58F0FF", 255, 4))
    else: sh(c, q, "#C6EEF8", 6 * min(1, w / 200)); text(c, "100", x, top - w * .06, "b", w * .1, "#1E6E92")
def seta(c, x0, y0, x1, y1, col=RED, w=12):
    a = math.atan2(y1 - y0, x1 - x0); ln(c, [(x0, y0), (x1, y1)], INK, w + 10); ln(c, [(x0, y0), (x1, y1)], col, w)
    q = P((x1 + 26 * math.cos(a), y1 + 26 * math.sin(a)), (x1 + 34 * math.cos(a + 2.3), y1 + 34 * math.sin(a + 2.3)), (x1 + 34 * math.cos(a - 2.3), y1 + 34 * math.sin(a - 2.3))); sh(c, q, col, 6)
def selo(c, s, x, y, t, sz=64, col=RED, fg="#FFFFFF", rot=-3, mw=1250):
    e = bk(t / .28); 
    if t < 0: return
    if tw(s, "b", sz) > mw: sz *= mw / tw(s, "b", sz)
    w = tw(s, "b", sz) + sz * 1.0
    with At(c, x, y, max(.01, e), rot): rr(c, -w / 2, -sz * .78, w, sz * 1.56, sz * .3, col, 7, shd=9); text(c, s, 0, 0, "b", sz, fg)
# ---------- COFRINHO ----------
def porco(c, x, y, s=1., t=0., mood="feliz", roupa="", olha=(0.5, 0), bilhete=0., rot=0., pulo=0., vira=1):
    """origem = chão sob as patas. mood: feliz, uau, medo, sonha, serio"""
    b = math.sin(t * 5.2); y -= pulo
    if mood == "medo": x += math.sin(t * 55) * 2.5
    with At(c, x, y, s * vira, rot, s):
        for lx in (-58, -22, 34, 66): rr(c, lx - 17, -44, 34, 46, 12, "#F0749B", 7)
        ln(c, [(-118, -112), (-150, -140, -150, -104), (-150, -78, -136, -104)], INK, 17); ln(c, [(-118, -112), (-150, -140, -150, -104), (-150, -78, -136, -104)], "#F0749B", 8)
        with At(c, 0, -30, 1 + .012 * b, 0, 1 - .018 * b):
            for ex, r in ((14, -14), (74, 14)):      # orelhas
                with At(c, ex, -166, 1, r + 4 * math.sin(t * 3.1 + ex)): sh(c, P((-26, 12), (-18, -46, 0, -52), (24, -34, 26, 12)), "#F0749B")
            ov(c, 0, -84, 126, 100, PINK, 8); c.drawPath(P((-104, -52), (-70, 8, 0, 10), (80, 8, 108, -50), (60, -18, 0, -18), (-70, -18, -104, -52)), pt("#F0749B", 190)); ov(c, -58, -136, 24, 11, "#FFFFFF", 0, 150)
            rr(c, -62, -186, 62, 13, 6, INK, 0)      # fenda da moeda
            pis = 1 if (t % 3.7) < .13 else 0; big = 1.18 if mood in ("uau", "medo") else 1
            for ex in (24, 84):
                if pis: ln(c, [(ex - 16, -108), (ex, -100, ex + 16, -108)], INK, 7)
                else:
                    ov(c, ex, -110, 20 * big, 25 * big, "#FFFFFF", 6); pr = 8 if mood == "medo" else 12; c.drawCircle(ex + olha[0] * 8, -108 + olha[1] * 10, pr, pt(INK)); c.drawCircle(ex + olha[0] * 8 + 4, -113 + olha[1] * 10, 4, pt("#FFFFFF"))
            if mood == "serio": ln(c, [(8, -146), (40, -136)], INK, 8); ln(c, [(68, -136), (100, -146)], INK, 8)
            ov(c, 72, -66, 38, 27, "#FFB3CB", 7); [c.drawOval(skia.Rect.MakeXYWH(72 + dx - 6, -76, 12, 19), pt(INK)) for dx in (-14, 14)]
            if mood == "uau" or mood == "medo": ov(c, 66, -22, 15, 17, "#8A1F45", 6)
            else: ln(c, [(34, -34), (62, -10, 94, -32)], INK, 7)
            ov(c, 0, -72, 17, 11, "#FF6B98", 0, 130)
            if "oculos" in roupa:
                for ex in (22, 86): rr(c, ex - 27, -132, 54, 40, 14, INK, 0); c.drawLine(ex - 14, -122, ex - 2, -106, pt("#FFFFFF", 150, 5))
                ln(c, [(-8, -116), (-60, -122)], INK, 7); ln(c, [(40, -116), (66, -116)], INK, 8)
            if "cachecol" in roupa: q = P((-100, -40), (-20, 12, 92, -14), (96, 12), (-20, 42, -108, -12)); sh(c, q, RED); sh(c, P((-92, -30), (-150, -20 + 8 * b), (-160, 16 + 12 * b), (-92, 2)), RED)
            if "mascara" in roupa: sh(c, P((26, -96), (72, -110, 122, -90), (124, -44, 72, -30), (26, -44, 26, -96)), "#9BE3D8"); ov(c, 76, -56, 14, 14, "#E9FFFB", 5); ln(c, [(30, -70), (-40, -60), (-112, -84)], INK, 6)
            if "capacete" in roupa: c.drawOval(skia.Rect.MakeLTRB(-60, -214, 156, -2), pt("#CFEFFF", 70)); c.drawOval(skia.Rect.MakeLTRB(-60, -214, 156, -2), pt("#FFFFFF", 255, 9)); c.drawArc(skia.Rect.MakeLTRB(-40, -196, 136, -20), 200, 60, False, pt("#FFFFFF", 190, 9))
        if bilhete > 0:
            with At(c, 176, -128, .56 * bk(bilhete), 8 + 6 * math.sin(t * 4)): volante(c, mini=True)
def volante(c, mini=False):
    rr(c, -95, -125, 190, 250, 10, "#FFFFFF", 7); c.drawRect(skia.Rect.MakeXYWH(-91, -121, 182, 54), pt("#1FA35B")); text(c, "MEGA", 0, -95, "b", 40, "#FFFFFF")
    for i in range(20):
        x, y = -66 + (i % 5) * 33, -44 + (i // 5) * 36; m = i in (2, 5, 9, 11, 16, 18); c.drawCircle(x, y, 13, pt(INK if m else "#DDE6E0"))
    text(c, "R$ 6,00", 0, 104, "t", 26, INK)
