# elenco: cada fruta = f(c, t, humor, olha, fala, ...) desenhada em volta de (0,0) com raio ~100
from arte import *
def _pos(c, x, y, s, rot=0, sx=1., sy=1.): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * sx, s * sy)
def laranja(c, x, y, s, t, humor="feliz", olha=(0, 0), fala=0., rot=0, sx=1., sy=1., cor_=None, br=None, pe=True, anda=0, cr=False, pisca=True):
    _pos(c, x, y, s, rot, sx, sy)
    if pe: pernas(c, 0, 84, 62, t, 36, anda=anda, r=.9)
    if br is None: br = [((-128, 40), "aberta", 20), ((128, 40), "aberta", -20)]
    for (a, tp, cv), lado in zip(br, (-1, 1)):
        if a[1] > -60: braco(c, (lado * 88, 22), a, cv, 13, tp, 25, fl=1)
    ink(c, ell(0, 0, 102, 98), "#ff9a1f", "#f0560f", 9, 5, 7, .3)
    for i in range(16): a = i * 2.4; q = 20 + i * 4.6; c.drawCircle(math.cos(a) * q, math.sin(a) * q, 2.4, pf("#d95a00", .8))
    brilho(c, -52, -58, 20); c.drawPath(liso([(-5, -92), (-9, -118), (4, -122), (6, -92)]), pf(K)); folha(c, 2, -100, 62, -24 + math.sin(t * 3) * 6)
    olhos(c, 0, -18, 31, t, humor, olha, pisca=pisca); boca(c, 0, 42, 30, fala, humor)
    for (a, tp, cv), lado in zip(br, (-1, 1)):
        if a[1] <= -60: braco(c, (lado * 86, -6), a, cv, 13, tp, 25)
    if cr: coroa(c, -6, -94, 50, -7 + math.sin(t * 2.6) * 2, t)
    c.restore()
def carambola(c, x, y, s, t, humor="feliz", olha=(0, 0), fala=0., rot=0, **k):
    _pos(c, x, y, s); pernas(c, 0, 70, 74, t, 30, "#2b57d8", r=.9); br = k["br"] if k.get("br") is not None else [((-140, -70), "aberta", -26), ((140, -70), "aberta", 26)]
    for (a, tp, cv), l in zip(br, (-1, 1)): braco(c, (l * 66, 10), a, cv, 13, tp, 25)
    c.rotate(rot); p = []
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        for d, r in ((-.16, 118), (.16, 118), (.62 - .12, 72), (.62 + .14, 72)): p.append((math.cos(a + d) * r, math.sin(a + d) * r))
    ink(c, liso(p), "#ffe23a", "#9fc31c", 9, 5, 7, .2)
    for i in range(5): a = -math.pi / 2 + i * 2 * math.pi / 5; c.drawLine(math.cos(a) * 66, math.sin(a) * 66, math.cos(a) * 104, math.sin(a) * 104, ps("#b3a300", 6)); c.drawPath(ell(math.cos(a + .2) * 52, math.sin(a + .2) * 52, 5, 9), pf("#a8741a"))
    c.rotate(-rot); olhos(c, 0, -14, 27, t, humor, olha, seed=1); boca(c, 0, 36, 25, fala, humor); c.restore()
def morango(c, x, y, s, t, humor="metido", olha=(0, 0), fala=0., rot=0, oculos=False, **k):
    _pos(c, x, y, s, rot); pernas(c, 0, 92, 60, t, 26, "#ffffff", k.get("anda", 0), .9); br = k["br"] if k.get("br") is not None else [((-122, 62), "punho", 34), ((132, -60), "aberta", 20)]
    for (a, tp, cv), l in zip(br, (-1, 1)): braco(c, (l * 76, 10), a, cv, 13, tp, 25)
    ink(c, liso([(0, -84), (60, -92), (104, -56), (100, 4), (62, 74), (0, 118), (-62, 74), (-100, 4), (-104, -56), (-60, -92)]), "#ff2e43", "#a80a35", 9, 5, 7, .25)
    for i, (a, b) in enumerate([(-74, -44), (74, -44), (-84, 2), (84, 2), (-60, 50), (60, 50), (-26, 84), (26, 84), (0, -70), (-38, -66), (38, -66), (0, 102), (-88, -24), (88, -24)]): c.drawPath(ell(a, b, 5.5, 9), pf(K)); c.drawPath(ell(a - 1, b - 1, 3.4, 6.5), pf("#ffe27a"))
    ink(c, poli([(-84, -70), (-52, -98), (-60, -124), (-22, -104), (0, -138), (22, -104), (60, -124), (52, -98), (84, -70), (40, -80), (18, -56), (0, -80), (-18, -56), (-40, -80)]), "#43b649", "#1d6b3a", 8, 2, 3)
    if oculos:
        for l in (-1, 1): ink(c, liso([(l * 6, -34), (l * 62, -40), (l * 70, -16), (l * 46, 12), (l * 16, 8)]), K, "#5b4bff", 7, 0, 0); c.drawLine(l * 22, -24, l * 34, -6, ps("#ffffff", 5))
        c.drawLine(-10, -28, 10, -28, ps(K, 9))
    else: olhos(c, 0, -14, 29, t, humor, olha, seed=2, cil=True)
    boca(c, 0, 46, 26, fala, humor); c.restore()
def manga(c, x, y, s, t, humor="feliz", olha=(0, 0), fala=0., rot=0, fiapo=True, perna=True, **k):
    _pos(c, x, y, s, rot)
    if perna: pernas(c, 0, 90, 58, t, 30, "#17a2a2", r=.9)
    br = k["br"] if k.get("br") is not None else [((-130, 30), "aberta", 24), ((130, -50), "joia", 20)]
    for (a, tp, cv), l in zip(br, (-1, 1)): braco(c, (l * 84, 10), a, cv, 13, tp, 25, ang=0 if tp == "joia" else None)
    P = liso([(-30, -112), (36, -104), (92, -50), (100, 24), (64, 88), (0, 108), (-66, 90), (-102, 30), (-92, -52)]); ink(c, P, "#ffb31a", None, 9, 5, 7); c.save(); c.clipPath(P, skia.ClipOp.kIntersect, True); c.drawPaint(ret("#e8262b", (30, 20), (-60, -130), 14, 0, 1.)); c.drawPaint(ret("#4da83c", (0, 20), (110, 130), 14, 0, .8)); c.restore(); c.drawPath(P, ps(K, 9)); brilho(c, 50, -62, 18, 35)
    c.drawPath(liso([(-34, -106), (-40, -130), (-24, -134), (-20, -108)]), pf(K)); folha(c, -30, -118, 74, 12 + math.sin(t * 2.4) * 5); olhos(c, 0, -18, 30, t, humor, olha, seed=3)
    if fiapo:
        p = liso([(-50, 26), (0, 34), (50, 26), (42, 62), (0, 78), (-42, 62)]); c.drawPath(p, pf("#ffffff")); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        for i in range(-3, 4): c.drawLine(i * 15, 20, i * 14, 80, ps(K, 4, boil=False))
        c.drawLine(-60, 50, 60, 52, ps(K, 4, boil=False)); c.restore(); c.drawPath(p, ps(K, 7))
        for i, (a, l) in enumerate([(-32, 28), (-14, 42), (6, 30), (18, 46), (34, 26)]): q = skia.Path(); q.moveTo(a, 40); q.quadTo(a + 9 * math.sin(t * 6 + i), 46 + l * .5, a + 7 * math.sin(t * 6 + i * 2), 48 + l); c.drawPath(q, ps(K, 7, boil=False)); c.drawPath(q, ps("#ffc21a", 4, boil=False))
    else: boca(c, 0, 44, 28, fala, humor)
    c.restore()
def kiwi(c, x, y, s, t, humor="sono", olha=(0, 0), fala=0., rot=0, espuma=0., raspado=0., perna=True, **k):
    _pos(c, x, y, s, rot)
    if perna: pernas(c, 0, 84, 62, t, 32, "#7a3fd0", r=.9)
    br = k["br"] if k.get("br") is not None else [((-130, 46), "aberta", 24), ((126, 46), "aberta", -24)]
    for (a, tp, cv), l in zip(br, (-1, 1)): braco(c, (l * 90, 16), a, cv, 13, tp, 25)
    R = random.Random(5)
    for i in range(120):
        a = i / 120 * 6.283
        if raspado and 0 < (a if a < 3.4 else 9) < .5 + raspado * 2.1: continue
        q = R.uniform(14, 30); m = R.uniform(-.14, .14) + .05 * math.sin(t * 5 + i); c.drawLine(math.cos(a) * 100, math.sin(a) * 92, math.cos(a + m) * (106 + q), math.sin(a + m) * (98 + q), ps(K if i % 3 else "#6b451c", 5, boil=False))
    ink(c, ell(0, 0, 106, 98), "#a9733a", "#5b3513", 9, 4, 6, .2)
    for i in range(40): a = R.uniform(0, 6.283); q = R.uniform(30, 92); xx, yy = math.cos(a) * q, math.sin(a) * q * .9; c.drawLine(xx, yy, xx + R.uniform(-5, 5), yy + 13, ps("#5b3513", 4, boil=False))
    olhos(c, 0, -20, 30, t, humor, olha, seed=4)
    if espuma > .02:
        for i, (a, b, r) in enumerate([(-66, 34, 26), (-44, 58, 28), (-14, 72, 28), (18, 72, 28), (46, 58, 28), (68, 32, 24), (-28, 26, 17), (30, 26, 17)]):
            if i / 8 < espuma: ink(c, ell(a, b + math.sin(t * 4 + i) * 2, r), "#ffffff", "#b9d9f2", 6, 0, 0)
    boca(c, 0, 40, 24, fala, humor); c.restore()
def semente(c, x, y, r, t, i=0, humor="feliz"):
    k = abs(math.sin(t * 5.4 + i * 1.7)); _pos(c, x, y - k * r * 1.5, 1, math.sin(t * 5 + i) * 12); ink(c, ell(0, 0, r, r * 1.12), "#3a3350", "#0c0914", 6, 2, 3); brilho(c, -r * .4, -r * .6, r * .2); olhos(c, 0, -r * .1, r * .34, t, humor, (0, 0), seed=i, est=1.1); boca(c, 0, r * .5, r * .3, .5 + .4 * math.sin(t * 7 + i), "feliz"); c.restore()
def mamao(c, x, y, s, t, humor="feliz", olha=(0, 0), fala=0., rot=0, perna=True, sem=True, **k):
    _pos(c, x, y, s, rot)
    if perna: pernas(c, 0, 120, 44, t, 30, "#e8262b", r=.9)
    br = k["br"] if k.get("br") is not None else [((-138, 60), "aberta", 30), ((138, 60), "aberta", -30)]
    for (a, tp, cv), l in zip(br, (-1, 1)): braco(c, (l * 84, 34), a, cv, 13, tp, 25)
    ink(c, liso([(0, -150), (44, -136), (70, -84), (98, -10), (104, 60), (70, 118), (0, 138), (-70, 118), (-104, 60), (-98, -10), (-70, -84), (-44, -136)]), "#ffc93c", "#5da52f", 9, 5, 7, .1)
    ink(c, liso([(0, -128), (34, -114), (54, -72), (80, 0), (84, 58), (56, 102), (0, 118), (-56, 102), (-84, 58), (-80, 0), (-54, -72), (-34, -114)]), "#ff7a2e", "#e0431a", 6, 0, 0, .3)
    ink(c, liso([(0, 12), (40, 24), (54, 56), (34, 90), (0, 98), (-34, 90), (-54, 56), (-40, 24)]), "#b8321a", None, 6, 0, 0)
    if sem:
        for i, (a, b) in enumerate([(-28, 44), (0, 36), (28, 44), (-36, 66), (-12, 62), (14, 62), (37, 66), (-20, 84), (6, 86), (26, 82)]): c.drawPath(ell(a, b, 11), pf(K)); c.drawCircle(a - 3, b - 4, 3, pf("#ffffff"))
    olhos(c, 0, -66, 25, t, humor, olha, seed=5); boca(c, 0, -20, 22, fala, humor); c.restore()
def bicho(c, x, y, s, t, sai=1., fala=0., chapeu=True):   # bicho da goiaba
    _pos(c, x, y, s); n = 7
    for i in range(n): a = i / n; ink(c, ell(math.sin(t * 4 + i * .8) * 7, -a * 120 * sai + 20, 27 - i * .4), "#f7ecc9", "#cda96a", 6, 0, 0)
    X, Y = math.sin(t * 4 + 5.6) * 7, -120 * sai; ink(c, ell(X, Y, 36, 34), "#fff3d2", "#d8b070", 7, 2, 3); olhos(c, X, Y - 6, 13, t, "feliz", (.3, 0), seed=6); boca(c, X, Y + 15, 11, fala)
    if chapeu: ink(c, ret_(X - 34, Y - 42, 68, 12, 6), "#2b57d8", None, 6, 0, 0); ink(c, ret_(X - 22, Y - 76, 44, 36, 8), "#2b57d8", "#101f6b", 6, 0, 0)
    c.restore()
def goiaba(c, x, y, s, t, humor="sono", olha=(0, 0), fala=0., rot=0, verme=0., perna=True, **k):
    _pos(c, x, y, s, rot)
    if perna: pernas(c, 0, 90, 58, t, 32, "#ff7ab0", r=.9)
    br = k["br"] if k.get("br") is not None else [((-130, 40), "aberta", 24), ((130, 40), "aberta", -24)]
    for (a, tp, cv), l in zip(br, (-1, 1)): braco(c, (l * 88, 16), a, cv, 13, tp, 25)
    ink(c, liso([(0, -98), (58, -86), (96, -30), (100, 34), (62, 86), (0, 102), (-62, 86), (-100, 34), (-96, -30), (-58, -86)]), "#c9e04a", "#5f9a2a", 9, 5, 7, .2); brilho(c, -56, -54, 17)
    ink(c, poli([(-26, -92), (-30, -118), (-12, -104), (0, -124), (12, -104), (30, -118), (26, -92)]), "#7d8f35", None, 7, 0, 0)
    olhos(c, -12, -14, 27, t, humor, olha, seed=7); boca(c, -14, 42, 24, fala, humor)
    ink(c, ell(62, 34, 33, 30), "#fff3c7", "#e3cf7f", 7, 0, 0)
    if verme > .02: c.save(); c.clipRect(skia.Rect.MakeLTRB(-400, -400, 500, 40)); bicho(c, 62, 44, .62, t, verme, fala=.5 + .5 * math.sin(t * 9)); c.restore(); q = skia.Path(); q.moveTo(31, 38); q.quadTo(62, 72, 93, 38); c.drawPath(q, pf("#fff3c7")); c.drawPath(q, ps(K, 7))
    c.restore()
def mexerica(c, x, y, s, t, humor="feliz", olha=(0, 0), fala=0., rot=0, perna=True, **k):
    _pos(c, x, y, s, rot)
    if perna: pernas(c, 0, 74, 72, t, 32, "#ff4f9a", r=.9)
    br = k["br"] if k.get("br") is not None else [((-132, -50), "aberta", -24), ((132, -50), "aberta", 24)]
    for (a, tp, cv), l in zip(br, (-1, 1)): braco(c, (l * 96, 10), a, cv, 13, tp, 25)
    ink(c, liso([(0, -72), (56, -84), (108, -42), (114, 14), (78, 72), (0, 86), (-78, 72), (-114, 14), (-108, -42), (-56, -84)]), "#ff7412", "#c93209", 9, 5, 7, .25)
    for l in (-1, 1): q = skia.Path(); q.moveTo(l * 8, -70); q.quadTo(l * 60, -66, l * 92, -20); c.drawPath(q, ps("#c93209", 6))
    for i in range(14): a = i * 2.4; q = 36 + i * 4; c.drawCircle(math.cos(a) * q, math.sin(a) * q * .75, 2.6, pf("#b83206", .8))
    brilho(c, -66, -48, 15); c.drawPath(liso([(-5, -66), (-4, -92), (6, -92), (7, -66)]), pf(K)); folha(c, 2, -80, 56, -14); folha(c, -2, -80, 50, 200)
    c.save(); c.translate(58, -84); c.rotate(18); [ink(c, liso([(0, 0), (l * 20, -24), (l * 48, -24), (l * 50, 20), (l * 20, 18)]), "#ff4f9a", "#a3145b", 6, 0, 0) for l in (-1, 1)]; ink(c, ell(0, 0, 12), "#ff86bb", None, 6, 0, 0); c.restore()
    olhos(c, 0, -10, 29, t, humor, olha, seed=8, cil=True); boca(c, 0, 42, 26, fala, humor); c.restore()
def caju(c, x, y, s, t, humor="feliz", olha=(0, 0), fala=0., rot=0, perna=True, **k):   # em pé fica com a castanha na cabeça; pendurado (rot=180) fica como no pé
    _pos(c, x, y, s, rot)
    if perna: pernas(c, 0, 92, 62, t, 30, "#2b57d8", r=.9)
    br = k["br"] if k.get("br") is not None else [((-132, 20), "aberta", 24), ((132, 20), "aberta", -24)]
    for (a, tp, cv), l in zip(br, (-1, 1)): braco(c, (l * 84, 16), a, cv, 13, tp, 25)
    ink(c, liso([(-8, -96), (-44, -112), (-62, -150), (-34, -178), (8, -172), (44, -184), (64, -158), (50, -118)]), "#8c8a6c", "#45432f", 9, 4, 5, .2); brilho(c, -30, -154, 11)
    P = liso([(0, -104), (66, -96), (100, -40), (92, 30), (54, 88), (0, 100), (-54, 88), (-92, 30), (-100, -40), (-66, -96)]); ink(c, P, "#ffcb2b", None, 9, 5, 7); c.save(); c.clipPath(P, skia.ClipOp.kIntersect, True); c.drawPaint(ret("#f02c1d", (0, 110), (0, -90), 14, 0, 1.)); c.restore(); c.drawPath(P, ps(K, 9)); brilho(c, -60, -52, 17)
    olhos(c, 0, -18, 30, t, humor, olha, seed=9); boca(c, 0, 44, 27, fala, humor); c.restore()
def acerola(c, x, y, s, t, humor="bravo", olha=(0, 0), fala=0., rot=0, forte=False, perna=True, **k):
    _pos(c, x, y, s, rot)
    if perna: pernas(c, 0, 80, 62, t, 32, "#ffd21f", r=.9)
    br = k["br"] if k.get("br") is not None else [((-130, -62), "punho", -50), ((130, -62), "punho", 50)]
    for (a, tp, cv), l in zip(br, (-1, 1)):
        if forte: ink(c, ell(l * 124, -4, 42, 32), "#ff4a4a", "#a00b2c", 7, 0, 0)
        braco(c, (l * (150 if forte else 86), -14 if forte else 6), a, cv, 15, tp, 28)
    ink(c, liso([(0, -72), (40, -90), (86, -66), (104, -8), (86, 54), (40, 88), (0, 80), (-40, 88), (-86, 54), (-104, -8), (-86, -66), (-40, -90)]), "#f5222d", "#980a33", 9, 5, 7, .25); brilho(c, -58, -50, 17)
    for l in (-1, 1): q = skia.Path(); q.moveTo(l * 22, -78); q.quadTo(l * 40, -60, l * 42, -44); c.drawPath(q, ps("#980a33", 6))
    q = skia.Path(); q.moveTo(0, -70); q.quadTo(6, -120, 30, -138); c.drawPath(q, ps(K, 12)); c.drawPath(q, ps("#57a83a", 5)); folha(c, 22, -130, 56, -10)
    olhos(c, 0, -10, 30, t, humor, olha, seed=10); boca(c, 0, 44, 26, fala, humor); c.restore()
def camu(c, x, y, s, t, humor="metido", olha=(0, 0), fala=0., rot=0, cr=True, perna=True, **k):
    _pos(c, x, y, s, rot)
    if perna: pernas(c, 0, 84, 58, t, 32, "#22b8a0", r=.9)
    br = k["br"] if k.get("br") is not None else [((-126, 44), "punho", 40), ((132, -62), "aberta", 22)]
    for (a, tp, cv), l in zip(br, (-1, 1)): braco(c, (l * 90, 12), a, cv, 13, tp, 25)
    P = ell(0, 0, 102, 99); ink(c, P, "#b3164e", None, 9, 5, 7); c.save(); c.clipPath(P, skia.ClipOp.kIntersect, True); c.drawPaint(ret("#4b0f4f", (-50, -60), (110, 120), 14, 0, 1.)); c.drawPaint(ret("#ff5a5a", (20, 10), (-90, -110), 14, 0, .7)); c.restore(); c.drawPath(P, ps(K, 9)); brilho(c, -52, -56, 21)
    for i in range(7): a = i * .9 + .4; c.drawCircle(math.cos(a) * 76, math.sin(a) * 70, 2.6, pf("#ffb0c0"))
    olhos(c, 0, -14, 31, t, humor, olha, seed=11); boca(c, 0, 44, 28, fala, humor)
    if cr: coroa(c, 2, -92, 54, 5 + math.sin(t * 2.2) * 3, t)
    else: folha(c, 0, -96, 56, -20)
    c.restore()
