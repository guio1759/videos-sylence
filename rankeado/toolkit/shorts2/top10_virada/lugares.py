# cada parada em pé no planeta: base em (0,0), y para cima negativo, ~500 de largura e até 430 de altura. t = tempo, u = segundos desde que o nome foi dito
from arte import *
def bal(t, a, f=1., s=0): return a * math.sin(t * f * 2 * math.pi + s)
def moita(c, x, s, cor=VD, seed=0):
    q = une(circ(x - 34 * s, -18 * s, 34 * s), circ(x + 4 * s, -36 * s, 42 * s), circ(x + 42 * s, -16 * s, 32 * s)); xi(c, q, cor, 7, 5, seed=seed); talhos(c, q, PP, 1.1, 13 * s, 5 * s, (.2, .5), 1, seed, 220)
def canguru(c, x, y, s, t, u, fl=1, chap=True):
    pulo = abs(math.sin(t * 5.2)) if u > 0 else abs(math.sin(t * 2)) * .15
    with At(c, x, y - 58 * pulo * s, s * fl, bal(t, 3, .8), s):
        c.scale(1, 1)
        rabo = cur2([(60, -70), (120, -30), (190, -14 - 26 * pulo), (232, -40 - 40 * pulo), (228, -20 - 34 * pulo), (180, 8), (110, 0), (50, -20)]); xi(c, rabo, "#C4672A", 9)
        corpo = cur2([(-52, -262), (-20, -250), (20, -190), (74, -130), (86, -60), (50, -14), (-20, -12), (-52, -60), (-58, -130), (-62, -200)]); xi(c, corpo, "#C4672A", 9); talhos(c, corpo, PP, 1.2, 17, 7, (.2, .42), -1, 3)
        xi(c, cur2([(-54, -170), (-30, -150), (-16, -90), (-26, -40), (-46, -50), (-56, -100)]), PP, 5, 0, 0)
        for dx in (-18, 24): xi(c, cur2([(dx - 4, -340), (dx + 12, -404 + bal(t, 6, 1.3, dx)), (dx + 26, -396), (dx + 22, -330)]), "#C4672A", 8, 5)
        cab = cur2([(-128, -262), (-120, -290), (-70, -318), (-34, -356), (10, -352), (28, -318), (12, -272), (-30, -250), (-90, -240)]); xi(c, cab, "#C4672A", 9); c.drawPath(circ(-120, -272, 13, 10), P(PT)); olho(c, -30, -312, 19, (-.5, .1), t); linha(c, [(-110, -254), (-80, -262), (-50, -262)], PT, 6)
        xi(c, cur2([(30, -70), (72, -66), (76, -30), (30, -6), (-40, 6), (-92, 4), (-90, -14), (-20, -26)]), "#C4672A", 8, 0)
        for k in (0, 1): a = -.4 + .5 * k + bal(t, .5, 1.6, k); linha(c, [(-44, -190 + k * 14), (-82, -172 + k * 14 + 20 * a), (-112, -196 + k * 18 + 60 * a)], PT, 21); linha(c, [(-44, -190 + k * 14), (-82, -172 + k * 14 + 20 * a), (-112, -196 + k * 18 + 60 * a)], "#C4672A", 11)
        chap and chapeu(c, 0, -350, .95, 12)
def eucla(c, t, u):
    q = poli([(60, 30), (60, -210), (90, -250), (130, -205), (150, -255), (250, -240), (250, 30)]); xi(c, q, "#D8B77A", 10); talhos(c, q, PT, .1, 34, 8, (.2, .7), 1, 4, 200)
    for x, y in ((95, -160), (180, -160)): xi(c, ret(x, y, 46, 74), PT, 5, 0)
    d = cur2([(-20, 40), (30, -10), (90, -72), (160, -40), (240, -96), (320, -10), (330, 60)]); xi(c, d, AM, 9); talhos(c, d, PT, -.35, 24, 6, (.2, .6), 1, 2, 190)
    with At(c, 175, -330 + bal(t, 5, .6), 1, bal(t, 4, .5)):
        linha(c, [(0, 60), (4, 160)], PT, 18, 6); xi(c, poli([(-150, -52), (150, -58), (168, 0), (148, 56), (-150, 50)]), PP, 9, 6, 0); s = "FUSO 8h45"; z = 44; c.drawString(s, -tw(s, "a", z) / 2 - 2, 16, F("a", z), P(VM))
    canguru(c, -110, 8, .92, t, u)
def japao(c, t, u):
    for sg in (-1, 1): q = poli([(sg * 205 - 21, 20), (sg * 190 - 18, -330), (sg * 190 + 18, -330), (sg * 205 + 21, 20)]); xi(c, q, VM, 9); talhos(c, q, PP, 1.5, 12, 5, (.2, .6), 1, sg + 3)
    xi(c, ret(-235, -290, 470, 34), VM, 9); q = cur([(-290, -400), (-150, -372), (0, -366), (150, -372), (290, -400), (274, -340), (0, -322), (-274, -340)]); xi(c, q, VM, 10); talhos(c, q, PP, 0, 14, 5, (.1, .4), 1, 5)
    bat = max(0, math.sin(u * 2 * math.pi / .62)) if u > .1 else 0; g = bal(u, 7, 1 / .62, .9) if u > .1 else bal(t, 1.5, .5)
    with At(c, -10, -262, 1, g):
        linha(c, [(0, -10), (0, 26)], PT, 14); q = cur([(-24, 20), (24, 20), (74, 60), (84, 150), (104, 214), (0, 232), (-104, 214), (-84, 150), (-74, 60)]); xi(c, q, TQ, 10); talhos(c, q, PP, 1.45, 17, 7, (.25, .7), 1, 6); linha(c, [(-92, 176), (0, 190), (92, 176)], PT, 8)
        olho(c, -30, 104, 21, (0, .1), t, u > .1 and bat > .7); olho(c, 30, 104, 21, (0, .1), t, u > .1 and bat > .7); boquinha(c, 0, 140, 24, 3 if bat > .5 else 1)
    xb = 250 - 96 * bat if u > .1 else 262; xi(c, ret(xb - 100, -160, 250, 44, 20), "#C4672A", 9); talhos(c, ret(xb - 100, -160, 250, 44, 20), PP, 0, 12, 5, (.3, .8), 1, 3); linha(c, [(xb + 90, -156), (212, -330)], PT, 7)
    if bat > .5:
        for r in (150, 190): q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(-10 - r, -120 - r, -10 + r, -120 + r), 150, 60); c.drawPath(q, P(PP, 255, 9))
    n = int(cl(u / 2.2) * 108) if u > 0 else 0
    if u > 0: letras(c, str(n), -2, 40, 104, AM, talha=False)
def darwin(c, t, u):
    x = 205; linha(c, [(x + 20, 20), (x + 8, -150), (x - 20, -300)], PT, 40, 7); linha(c, [(x + 20, 20), (x + 8, -150), (x - 20, -300)], "#C4672A", 25)
    for i in range(7): a = math.radians(-200 + i * 38 + bal(t, 5, .5, i)); p = [(x - 20, -305), (x - 20 + math.cos(a) * 90, -330 + math.sin(a) * 80), (x - 20 + math.cos(a) * 160, -300 + math.sin(a) * 74 + 40), (x - 20 + math.cos(a) * 80, -304 + math.sin(a) * 50)]; q = cur2(p); xi(c, q, VD, 7, 4, seed=i)
    ab = (.5 + .5 * math.sin(u * 9)) if u > 0 else .12; ab = ab * 24 + 3
    cp = cur2([(-30, -150), (60, -172), (150, -120), (280, -60), (340, -8), (330, 20), (100, 26), (-60, 20), (-80, -60)]); xi(c, cp, "#5E9B3C", 10)
    for i in range(6): xx = 10 + i * 46; xi(c, poli([(xx - 20, -150 + i * i * 3.2), (xx + 6, -204 + i * i * 4), (xx + 28, -142 + i * i * 4)]), "#5E9B3C", 7, 3, seed=i)
    talhos(c, cp, PP, .3, 20, 8, (.3, .7), 1, 8)
    with At(c, -40, -62, 1, -ab * .35):   # mandíbula
        q = cur([(40, -34), (-60, -22), (-250, -16), (-262, 12), (-120, 44), (40, 60)]); xi(c, q, "#8CBF5A", 10)
        for i in range(6): c.drawPath(tosco(poli([(-240 + i * 38, -14), (-226 + i * 38, -46), (-210 + i * 38, -14)])), P(PT, 255, 6)); c.drawPath(poli([(-240 + i * 38, -14), (-226 + i * 38, -46), (-210 + i * 38, -14)]), P(PP))
    with At(c, -30, -80, 1, ab):
        q = cur([(50, 18), (-40, 14), (-262, 10), (-288, -22), (-258, -52), (-120, -56), (-70, -110), (-10, -116), (50, -70)]); xi(c, q, "#5E9B3C", 10); talhos(c, q, PP, .1, 17, 6, (.15, .5), -1, 4)
        for i in range(6): c.drawPath(tosco(poli([(-244 + i * 38, 8), (-228 + i * 38, 42), (-212 + i * 38, 8)])), P(PT, 255, 6)); c.drawPath(poli([(-244 + i * 38, 8), (-228 + i * 38, 42), (-212 + i * 38, 8)]), P(PP))
        c.drawCircle(-262, -36, 8, P(PT)); olho(c, -40, -96, 30, (-.6, .2), t); chapeu(c, 20, -100, 1.05, 14, RX)
    for xx in (30, 190): xi(c, cur2([(xx - 26, -30), (xx + 24, -30), (xx + 30, 10), (xx - 46, 22), (xx - 50, 8)]), "#5E9B3C", 8, 0)
def brisbane(c, t, u):
    q = cur2([(30, 30), (54, -120), (40, -260), (70, -420), (130, -430), (112, -260), (130, -100), (150, 30)]); xi(c, q, "#D8B77A", 10); talhos(c, q, PT, 1.55, 18, 6, (.2, .6), 1, 2, 200)
    linha(c, [(90, -250), (190, -320), (280, -350)], PT, 38, 6); linha(c, [(90, -250), (190, -320), (280, -350)], "#D8B77A", 22)
    for i, (x, y) in enumerate(((60, -430), (140, -440), (235, -390), (290, -340), (100, -395))): xi(c, cur2([(x, y), (x + 50, y - 26 + bal(t, 7, .7, i)), (x + 84, y + 10), (x + 40, y + 26)]), VD, 7, 4, seed=i)
    ac = io(u / .3); y = -150 - 14 * abs(math.sin(t * 7)) * ac
    with At(c, -30, y, 1.06, bal(t, 3, .5)):
        xi(c, cur2([(-70, -20), (0, -50), (76, -10), (92, 80), (50, 150), (-40, 150), (-86, 80)]), "#8D97A5", 10); xi(c, circ(-8, 70, 44, 62), PP, 5, 0, 0)
        for sg in (-1, 1): xi(c, circ(sg * 98, -160, 52), "#8D97A5", 10, seed=sg); xi(c, circ(sg * 98, -156, 27), PP, 4, 0, 0)
        cab = circ(0, -110, 100, 88); xi(c, cab, "#8D97A5", 10); talhos(c, cab, PP, .9, 18, 7, (.12, .28), 1, 5)
        for sg in (-1, 1): olho(c, sg * 46, -124, 24, (-.3, .2), t, ac < .5)
        xi(c, circ(0, -100, 21, 32), PT, 3, 0); boquinha(c, 0, -56, 24, (2 + int(u * 5) % 2) if ac > .5 else 0)
        if ac < .5: letras(c, "z", 120, -230 - (t * 60) % 60, 60, PP, talha=False)
        linha(c, [(66, 0), (110, 10), (130, -40)], PT, 36); linha(c, [(66, 0), (110, 10), (130, -40)], "#8D97A5", 20); a = -70 * ac + bal(t, 14, 1.4) * ac; linha(c, [(-66, 0), (-120, 40 + a), (-150, 20 + a * 1.9)], PT, 36); linha(c, [(-66, 0), (-120, 40 + a), (-150, 20 + a * 1.9)], "#8D97A5", 20)
        chapeu(c, 6, -186, .95, -8, AZ)
def cacatua(c, x, y, s, t):
    with At(c, x, y, s, bal(t, 5, .9)):
        for i in range(4): xi(c, cur2([(4, -190), (20 + i * 20, -262 + i * 16), (44 + i * 22, -258 + i * 26), (30, -170)]), AM, 6, 4)
        q = cur2([(-40, -190), (0, -206), (42, -176), (56, -90), (80, 20), (40, 30), (-30, -10), (-52, -90)]); xi(c, q, PP, 9, 5, 0); talhos(c, q, PT, 1.1, 20, 6, (.2, .4), -1, 3); q = cur2([(-44, -170), (-84, -160), (-78, -120), (-50, -136)]); xi(c, q, PT, 5, 3); olho(c, -14, -164, 14, (-.4, 0), t)
def adelaide(c, t, u):
    q = ret(80, -150, 190, 170, 40); xi(c, q, "#C4672A", 10); talhos(c, q, PP, 1.57, 24, 7, (.3, .8), 1, 3); [c.drawRect(skia.Rect.MakeXYWH(74, y, 202, 16), P(PT)) for y in (-116, -30)]; cacatua(c, 180, -150, .95, t)
    es = u > .05; k = bal(t, 7, 3) if -1 < u < .05 else bal(t, 4, .9)
    with At(c, -80, 20, 1.05, k - 6):
        if es:
            for i in range(16): f = ((u * 1.5 + i / 16) % 1); a = -math.pi / 2 + .2 * (i % 7 - 3); c.drawPath(tosco(circ(math.cos(a) * f * 230 + bal(i, 14), -350 + math.sin(a) * f * 150 + 150 * f * f, 16 * (1 - f * .6))), P(PT, 255, 6)); c.drawCircle(math.cos(a) * f * 230 + bal(i, 14), -350 + math.sin(a) * f * 150 + 150 * f * f, 15 * (1 - f * .6), P(AM if i % 3 else PP))
        q = cur([(-30, -340), (30, -340), (34, -240), (84, -170), (88, 0), (-88, 0), (-84, -170), (-34, -240)]); xi(c, q, VD, 11); talhos(c, q, PP, 1.5, 20, 8, (.3, .8), 1, 9); xi(c, ret(-34, -348, 68, 44, 8), AM, 7, 0); xi(c, ret(-80, -160, 160, 118, 10), PP, 7, 0, 0)
        olho(c, -32, -118, 20, (.2, -.5), t); olho(c, 32, -118, 20, (.2, -.5), t); boquinha(c, 0, -82, 24, 3 if es and u < 1.4 else 1)
        if u < .7: xi(c, ret(-24, -392 - max(0, u) * 900, 48, 56, 10), "#D8B77A", 7)
def sydney(c, t, u):
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(-330, -330, 330, 330), 180, 180); i = skia.Path(); i.addArc(skia.Rect.MakeLTRB(-300, -262, 300, 262), 180, 180); arco = skia.Op(q, i, skia.PathOp.kDifference_PathOp); xi(c, arco, "#34507A", 10)
    for k in range(-9, 10): x = k * 32; y = -math.sqrt(max(0, 1 - (x / 300) ** 2)) * 262; c.drawLine(x, y, x, -90, P(PT, 255, 7)); c.drawLine(x, y - 4, x + 16, y - 60 + abs(k) * 1.5, P(PP, 255, 6))
    xi(c, ret(-350, -106, 700, 30), "#34507A", 9)
    for sg in (-1, 1): xi(c, ret(sg * 318 - 30, -190, 60, 210), "#D8B77A", 9)
    if u > 0:
        for k in range(-7, 8): f = (u * 1.6 + abs(k) * .13) % 1; x = k * 38; y = -math.sqrt(max(0, 1 - (x / 330) ** 2)) * 330; c.drawPath(poli(cunha(x, y, x + k * 7 * f, y - 130 * f, 16)), P(AM if k % 2 else PP))
    ab = abs(math.sin(u * 8)) * 8 if u > 0 else 0
    for i, (x, s, r) in enumerate(((150, .8, 16), (70, 1.05, 10), (-30, 1.3, 2))):
        with At(c, x, 0, s, r + ab): q = cur([(-120, 0), (-96, -96), (-20, -186), (44, -214), (40, -120), (62, 0)]); xi(c, q, PP, 9, 6, 0, seed=i); talhos(c, q, PT, 1.2, 22, 6, (.2, .5), -1, i + 2)
    with At(c, -170, 0, .85, -8 - ab): q = cur([(100, 0), (90, -90), (20, -170), (-50, -196), (-46, -110), (-60, 0)]); xi(c, q, PP, 9, 6, 0); talhos(c, q, PT, 1.9, 22, 6, (.2, .5), 1, 4)
    olho(c, -62, -112, 21, (-.2, -.5), t); olho(c, -12, -118, 21, (-.2, -.5), t); boquinha(c, -36, -66, 26, (2 if ab > 4 else 1) if u > 0 else 0); xi(c, ret(-260, -14, 520, 50), "#C4672A", 9)
def palmeira(c, x, h, t, s=1., cv=30, luz=0):
    ps = [(x, 20), (x + cv * .5, -h * .5), (x + cv, -h)]; linha(c, ps, PT, 40 * s, 6); linha(c, ps, "#C4672A", 25 * s); X, Y = ps[-1]
    for i in range(1, 7): z = i / 7; c.drawLine(x + cv * z - 11 * s, -h * z + 6, x + cv * z + 11 * s, -h * z, P(PT, 255, 6))
    for i in range(7): a = math.radians(-205 + i * 39 + bal(t, 5, .55, i)); L = 150 * s; ex, ey = X + math.cos(a) * L, Y + math.sin(a) * L * .55 + 46 * s; q = cur2([(X, Y), (X + math.cos(a) * L * .55, Y + math.sin(a) * L * .7 - 16 * s), (ex, ey), (X + math.cos(a) * L * .45, Y + math.sin(a) * L * .4 + 6 * s)]); xi(c, q, VD, 7, 4, seed=i); talhos(c, q, PP, a, 11, 4, (.2, .5), 1, i)
    for sg in (-1, 1): xi(c, circ(X + sg * 13 * s, Y + 16 * s, 14 * s), "#8A4B1E", 6, 0)
    if luz:
        for i in range(9): z = i / 8; on = (int(t * 5) + i) % 3; xx = x + cv * z + 24 * s * math.sin(i * 1.9); c.drawCircle(xx, -h * z * .95, 11 * s, P(PT)); c.drawCircle(xx, -h * z * .95, 8 * s, P((VM, AM, PP)[on]))
def fiji(c, t, u):
    ondas = cur2([(-330, 50), (-290, -6 + bal(t, 6, .8)), (-200, 14), (-100, -8), (0, 14), (120, -8), (230, 14), (330, -4), (340, 60)]); il = cur2([(-190, 40), (-150, -36), (-60, -84), (60, -92), (160, -50), (210, 40)]); xi(c, il, AM, 10); talhos(c, il, PT, -.2, 26, 6, (.2, .5), 1, 3, 190)
    palmeira(c, -40, 260, t, 1.05, -30); palmeira(c, 70, 200, t + 1, .9, 46)
    with At(c, 10, -34, 1, bal(t, 3, 1)): xi(c, cur2([(-52, 0), (-34, -44), (10, -56), (48, -36), (58, 4)]), VD, 8); [xi(c, circ(xx, 6, 15, 10), "#8CBF5A", 6, 0) for xx in (-34, 38)]; xi(c, circ(-70, -14 + bal(t, 4, 2), 25, 21), "#8CBF5A", 8); olho(c, -76, -20, 9, (0, 0), t)
    xi(c, ondas, AZ, 9); talhos(c, ondas, PP, 0, 18, 6, (.2, .6), 1, 5)
def fiji_linha(c, t, k):   # linha da data: desce reta e, na palavra "entorta", desvia da ilha
    b = bk(k, 1.6); ps = []
    for i in range(31): y = -560 + i * 22; f = math.exp(-((y + 160) / 175.) ** 4); ps.append((20 + 262 * f * b, y))
    q = cur2(ps, False); d = skia.Paint(PathEffect=skia.DashPathEffect.Make([44, 26], -t * 90)); o = skia.Path(); d.getFillPath(q, o)
    pp = lambda col, w: skia.Paint(AntiAlias=True, Color=C(col), Style=skia.Paint.kStroke_Style, StrokeWidth=w, PathEffect=skia.DashPathEffect.Make([44, 26], -t * 90)); c.drawPath(q, pp(PP, 32)); c.drawPath(q, pp(PT, 25)); c.drawPath(q, pp(VM, 14))
def ovelha(c, x, y, s, t, chap=None, fl=1, u=0):
    p = abs(math.sin(t * 6 + x)) * 24 if u > 0 else 0
    with At(c, x, y - p * s, s * fl, bal(t, 2.5, .8, x), s):
        for xx in (-46, -20, 26, 50): linha(c, [(xx, -34), (xx + bal(t, 4, 2, xx) * (u > 0), 8)], PT, 17, 4)
        q = une(*[circ(70 * math.cos(i * math.pi / 5), -84 + 40 * math.sin(i * math.pi / 5), 36) for i in range(10)], circ(0, -84, 70, 50)); xi(c, q, PP, 10, 5, 0); talhos(c, q, PT, .9, 26, 6, (.15, .4), -1, 4)
        q = cur2([(-128, -96), (-112, -150), (-74, -156), (-60, -112), (-84, -72), (-116, -70)]); xi(c, q, PT, 6, 5); olho(c, -106, -122, 13, (-.3, .1), t); olho(c, -76, -124, 13, (-.3, .1), t); xi(c, cur2([(-62, -146), (-28, -150), (-24, -132), (-58, -124)]), PT, 4, 4); boquinha(c, -98, -90, 12, 2 if (u > 0 and int(t * 5) % 2) else 1); chap and chapeu(c, -92, -152, .7, -8, chap)
def nz(c, t, u):
    q = cur2([(-340, 60), (-250, -60), (-120, -20), (20, -80), (180, -20), (300, -70), (350, 60)]); xi(c, q, VD, 10); talhos(c, q, PP, .3, 24, 8, (.2, .6), 1, 3)
    q = poli([(90, -20), (112, -300), (138, -300), (160, -20)]); xi(c, q, "#D8B77A", 10); talhos(c, q, PT, 1.55, 14, 5, (.2, .7), 1, 2); q = poli([(66, -340), (184, -340), (160, -288), (90, -288)]); xi(c, q, VM, 9); [c.drawRect(skia.Rect.MakeXYWH(84 + i * 24, -330, 12, 18), P(AM)) for i in range(4)]; xi(c, poli([(100, -340), (118, -400), (124, -470), (130, -400), (150, -340)]), "#D8B77A", 8)
    if u > 0:
        for i in range(11): f = (u * 1.7 + i * .29) % 1; a = math.radians(-90 + (i - 5) * 33); r0, r1 = 60 + f * 90, 90 + f * 170; c.drawPath(poli(cunha(125 + math.cos(a) * r0, -330 + math.sin(a) * r0, 125 + math.cos(a) * r1, -330 + math.sin(a) * r1, 24 * (1 - f))), P(PT)); c.drawPath(poli(cunha(125 + math.cos(a) * r0, -330 + math.sin(a) * r0, 125 + math.cos(a) * r1, -330 + math.sin(a) * r1, 15 * (1 - f))), P(AM if i % 2 else PP))
    ovelha(c, -70, 0, 1.1, t, AZ, 1, u); ovelha(c, 250, 16, .62, t + .4, None, -1, u)
def chatham(c, t, u):
    q = cur2([(-280, 60), (-220, -50), (-60, -100), (120, -110), (240, -40), (300, 60)]); xi(c, q, "#5E9B3C", 10); talhos(c, q, PP, .25, 26, 8, (.2, .6), 1, 6)
    for i, (x, y, s, f) in enumerate(((-120, -40, .8, 1), (150, -60, .72, -1), (30, -20, 1.15, 1))): ovelha(c, x, y, s, t + i * .37, (VM, AZ, AM)[i], f, u)
    with At(c, 60 + bal(t, 40, .22), -330 + bal(t, 14, .5), 1.05, bal(t, 5, .4)):   # albatroz
        a = bal(t, 34, .9)
        for sg in (-1, 1): q = cur([(sg * 10, -8), (sg * 110, -50 - a), (sg * 230, -30 - a * 1.7), (sg * 120, -16 - a * .8), (sg * 20, 22)]); xi(c, q, "#34507A", 9); talhos(c, q, PP, .2, 12, 5, (.2, .6), sg, 2)
        q = cur2([(-66, -6), (-30, -30), (40, -16), (86, 10), (30, 26), (-40, 22)]); xi(c, q, PP, 9, 5, 0); xi(c, poli([(-64, -8), (-112, 10), (-60, 14)]), AM, 6, 3); olho(c, -44, -6, 9, (0, 0), t)
    o = cur2([(-350, 70), (-300, 16), (-220, 34), (-120, 14 + bal(t, 6, .9)), (0, 34), (120, 14), (230, 34), (340, 10), (350, 70)]); xi(c, o, AZ, 9); talhos(c, o, PP, 0, 18, 6, (.2, .6), 1, 5)
def interroga(c, t, u):
    q = une(circ(-150, -80, 100), circ(-60, -190, 120), circ(80, -200, 130), circ(170, -90, 110), circ(0, -80, 140)); s = 1 + .03 * math.sin(t * 7)
    with At(c, 0, 0, s, bal(t, 2, 1.2)): xi(c, q, "#4A3A5C", 12); talhos(c, q, PP, .6, 28, 9, (.15, .4), 1, 4); letras(c, "?", 0, -170 + bal(t, 8, 1.4), 330, AM)
def natal(c, t, u):
    q = cur2([(-330, 60), (-260, -30), (-80, -64), (110, -60), (260, -30), (330, 60)]); xi(c, q, AM, 10); talhos(c, q, PT, .1, 26, 6, (.2, .6), 1, 6, 190); palmeira(c, -190, 300, t, 1.05, -26, 1); palmeira(c, 200, 330, t + 2, 1.15, 28, 1)
    q = [(-216 + i * 45, -286 + 74 * math.sin(i / 10 * math.pi) - i * 2.6) for i in range(10)]; linha(c, q, PT, 7)
    for i, (x, y) in enumerate(q): c.drawCircle(x, y + 14, 17, P(PT)); c.drawCircle(x, y + 14, 12, P((VM, AM, PP, TQ)[(int(t * 4) + i) % 4]))
    pu = 26 * abs(math.sin(t * 6)) if u > 0 else 0
    with At(c, 0, -74 - pu, 1.12, bal(t, 4, 1.2)):   # caranguejo de gorro de Papai Noel
        for sg in (-1, 1):
            for k in range(3): linha(c, [(sg * 70, 14 + k * 8), (sg * (118 - k * 8), -6 + k * 22 + bal(t, 6, 3, k)), (sg * (136 - k * 14), 48 + k * 8)], PT, 20, 4); linha(c, [(sg * 70, 14 + k * 8), (sg * (118 - k * 8), -6 + k * 22 + bal(t, 6, 3, k)), (sg * (136 - k * 14), 48 + k * 8)], VM, 9)
            a = bal(t, 16, 1.4, sg); linha(c, [(sg * 74, -10), (sg * 128, -50), (sg * 142, -96 + a)], PT, 28, 4); linha(c, [(sg * 74, -10), (sg * 128, -50), (sg * 142, -96 + a)], VM, 15)
            with At(c, sg * 146, -128 + a, 1, sg * 12): q = skia.Op(circ(0, 0, 46, 52), poli([(0, 6), (-22 - 8 * math.sin(t * 9), -70), (22 + 8 * math.sin(t * 9), -70)]), skia.PathOp.kDifference_PathOp); xi(c, q, VM, 8, 4); talhos(c, q, PP, .8, 16, 5, (.1, .35), 1, 3)
        q = cur2([(-108, 6), (-80, -46), (0, -66), (80, -46), (108, 6), (70, 52), (0, 64), (-70, 52)]); xi(c, q, VM, 11); talhos(c, q, PP, .9, 18, 7, (.12, .3), 1, 7)
        for sg in (-1, 1): linha(c, [(sg * 30, -40), (sg * 34, -76)], PT, 16); olho(c, sg * 35, -92, 25, (0, -.1), t)
        boquinha(c, 0, 0, 34, (2 + int(t * 5) % 2) if u > 0 else 1); q = cur2([(-66, -150), (-40, -206), (20, -236), (90, -212), (116, -164), (86, -184), (66, -150)]); xi(c, q, VM, 9, 5); xi(c, ret(-78, -160, 156, 30, 15), PP, 8, 3, 0); xi(c, circ(116, -156, 19), PP, 7, 3, 0)
def base(c, t, u):   # rampa de lançamento / chegada (Brasil)
    q = poli([(-190, 30), (-150, -40), (150, -40), (190, 30)]); xi(c, q, VD, 10); talhos(c, q, PP, 0, 16, 6, (.2, .6), 1, 3); q = poli([(-70, -8), (0, -34), (70, -8), (0, 20)]); c.drawPath(q, P(PT, 255, 7)); c.drawPath(q, P(AM)); c.drawPath(circ(0, -7, 20, 15), P(AZ))
LUG = [base, eucla, japao, darwin, brisbane, adelaide, sydney, fiji, nz, chatham, None, natal]
