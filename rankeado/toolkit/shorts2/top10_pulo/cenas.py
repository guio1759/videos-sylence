from bichos import *
import random, json
V = 260; GY = 318; LW = 350   # folga pro alto, linha do chão na tela, largura das camadas
class Cam(Spr):
    def __init__(s, w=LW, h=H + V): super().__init__(w, h); s.M = skia.Matrix(); s.M.setTranslate(0, V)
    def p(s, *a, **k): s.peca(*a, **k)
def rnd(n): return random.Random(n)
def nuvem(S, x, y, s=1, c="#FFFFFF"): S.p(cir(x, y, 14 * s, 8 * s) + cir(x + 13 * s, y + 2 * s, 12 * s, 6 * s) + cir(x - 13 * s, y + 3 * s, 11 * s, 5 * s) + cir(x + 3 * s, y - 6 * s, 9 * s, 7 * s), R(c, d=.14, l=.3, esc="#5577BB"), k=3, linha=False)
def morro(S, x, y, w, h, c, k=5): S.p(blob((x - w / 2, y + 60), (x - w / 2, y), (x - w * .25, y - h * .75), (x, y - h), (x + w * .25, y - h * .75), (x + w / 2, y), (x + w / 2, y + 60)), R(c, d=.16, l=.2), k=0, kl=k, linha=False)
def folha(S, x, y, r, c, n=0, d=.3):
    g = rnd(n); P = sum([cir(x + r * .62 * math.cos(a), y + r * .5 * math.sin(a), r * .55, r * .5) for a in np.arange(0, 6.2, .9)], cir(x, y, r * .8, r * .7)); S.p(P, R(c, d=d), k=max(3, int(r / 4)), kl=2)
    for _ in range(int(r * 1.1)): a, q = g.random() * 6.28, g.random() ** .5 * r * .85; S.p(ret(x + q * math.cos(a), y + q * .8 * math.sin(a), 3, 2), R(c, d=d)[3 if math.sin(a) < .1 else 1], so="dentro")
def arvore(S, x, y, h, c="#3FA34D", t="#7A4A32", n=0): S.p(cap(x, y, h * .06, x, y - h * .6, h * .04), R(t), k=2); folha(S, x, y - h * .72, h * .3, c, n)
def pinho(S, x, y, h, c="#2F7D5B"):
    S.p(ret(x - 2, y - h * .2, 5, h * .2), R("#6B4030"), k=1)
    for i in range(4): q = i / 4; S.p(pol((x - h * .22 * (1.1 - q), y - h * (.15 + q * .6)), (x, y - h * (.5 + q * .5)), (x + h * .22 * (1.1 - q), y - h * (.15 + q * .6))), R(c), k=3)
def chao(S, c, topo, n=0, tufo=True, pedras=8, tc=None):
    S.p(ret(-5, GY, LW + 10, 200), R(c, d=.25), k=0, kl=0, linha=False); g = rnd(n)
    for _ in range(70): x, y = g.randrange(LW), GY + 14 + g.randrange(150); S.p(ret(x, y, g.choice((3, 5, 8)), 2), R(c)[g.choice((1, 3))], so="dentro")
    for _ in range(pedras): x, y = g.randrange(LW), GY + 16 + g.randrange(120); S.p(cir(x, y, g.uniform(3, 6), g.uniform(2, 4)), R(mix(c, "#FFFFFF", .25) if 0 else c, d=.2, l=.5), k=2)
    S.p(ret(-5, GY, LW + 10, 9), R(topo), k=3, kl=2)
    for x in range(-2, LW, 7): S.p(cir(x + g.randrange(5), GY + 9, 4, 3 + g.random() * 3), R(topo)[1 if x % 2 else 2])
    if tufo:
        for x in range(0, LW, 9): q = g.random() * 5; [S.p(cap(x + q + d, GY + 1, 1.2, x + q + d * 2.2, GY - 3 - g.random() * 4, .7), R(tc or topo)[2 + (d > 0)]) for d in (-1, 1)]
def cerca(S, x0, x1, y, h, c, p=26, n=2):
    for i in range(n): S.p(ret(x0, y - h * (.45 + .35 * i), x1 - x0, 4), R(c), k=1)
    for x in range(int(x0), int(x1), p): S.p(ret(x, y - h, 6, h), R(c), k=2)
def flor(S, x, y, h, c, r=9): S.p(cap(x, y, 1.6, x + 3, y - h, 1.4), R("#3E9448"), k=1); [S.p(cir(x + 3 + r * .75 * math.cos(a), y - h + r * .75 * math.sin(a), r * .45), R(c), k=1) for a in np.arange(0, 6.2, 1.05)]; S.p(cir(x + 3, y - h, r * .42), R("#FFC83D"), k=2)
def predio(S, x, y, w, h, c, j="#FFE9A0", n=0, a=9):
    S.p(ret(x, y - h, w, h), R(c, d=.2), k=0, kl=2); g = rnd(n + int(x)); S.p(ret(x + w * .72, y - h, w * .28, h), R(c, d=.22)[1])
    for yy in np.arange(y - h + 6, y - 6, a):
        for xx in np.arange(x + 4, x + w - 5, 7): S.p(ret(xx, yy, 4, a * .5), j if g.random() < .45 else R(c, d=.35)[1])
def torcida(S, x0, x1, y0, y1, n, f):
    g = rnd(n)
    for j, y in enumerate(range(y0, y1, 11)):
        S.p(ret(x0, y + 4, x1 - x0, 11), R("#5A6AA0" if j % 2 else "#4C5A90", d=.2), k=2, kl=1, linha=False)
        for x in range(x0 + 3 + 4 * (j % 2), x1, 9):
            c = g.choice(["#FFD23C", "#2FAE62", "#2456C8", "#F0F0F0", "#E8463C", "#FFD23C"]); p = g.choice(["#8A5236", "#C98A5E", "#5E3626", "#E5B48C"]); d = -2 if (g.random() < .5) == bool(f) else 0; S.p(ret(x, y + 1 + d, 6, 6), c); S.p(ret(x + 1, y - 3 + d, 4, 4), p)
            if d and g.random() < .5: S.p(ret(x - 1, y - 4 + d, 2, 5), p); S.p(ret(x + 5, y - 4 + d, 2, 5), p)
def sol(S, x, y, r, c="#FFF3B0", h="#FFD76A"): S.p(cir(x, y, r * 1.35), h); S.p(cir(x, y, r), c)
B = lambda c, h=H + V: ceu(LW, h, c)
def z10():
    a = B(["#5FB8EE", "#8FD6F6", "#CFF1F4", "#FFF6D6"]); f = Cam(); nuvem(f, 60, 110, 1.4); nuvem(f, 230, 150, 1.7); nuvem(f, 150, -60); [morro(f, x, 330, 170, h, c) for x, h, c in ((40, 120, "#8CCF9A"), (200, 95, "#7CC48E"), (330, 130, "#8CCF9A"))]
    m = Cam(); g = rnd(3)
    for x in range(-5, LW, 8): h = g.uniform(60, 150); d = g.uniform(-22, 22); m.p(blob((x - 4, GY + 5), (x + d * .4 - 3, GY - h * .6), (x + d, GY - h), (x + d * .5 + 4, GY - h * .55), (x + 5, GY + 5)), R(g.choice(["#4DB15C", "#3E9E55", "#62C163"])), k=2)
    flor(m, 24, GY, 172, "#FFFFFF", 25); flor(m, 236, GY, 138, "#FF8FB0", 22); flor(m, 300, GY, 175, "#FFFFFF", 24)
    m.p(ret(200, GY - 34, 9, 36), R("#FFF1DC"), k=2); m.p(blob((180, GY - 32), (190, GY - 56), (205, GY - 62), (220, GY - 56), (230, GY - 32), (205, GY - 28)), R("#E8463C"), k=4); [m.p(cir(x, y, 4, 3), "#FFF6E8") for x, y in ((194, GY - 46), (210, GY - 52), (217, GY - 39))]
    c = Cam(); chao(c, "#8A5A3C", "#6CC85A", 1); return a, [(f.b, .25), (m.b, .6), (c.b, 1)]
def z9():
    a = B(["#4FB0EA", "#8AD2F4", "#D7F3EE"]); f = Cam(); nuvem(f, 90, 90, 1.5); nuvem(f, 270, 130, 1.1); [morro(f, x, 325, 220, h, c) for x, h, c in ((280, 110, "#9AD07C"), (60, 85, "#86C56E"), (190, 60, "#74B862"))]
    m = Cam(); m.p(ret(170, 186, 100, 134), R("#C93A34"), k=5); [m.p(ret(x, 188, 2, 130), R("#C93A34")[1]) for x in range(178, 268, 10)]; m.p(pol((158, 190), (182, 146), (220, 126), (258, 146), (282, 190), (262, 190), (248, 156), (220, 142), (192, 156), (178, 190)), R("#FFF4E6"), k=2); m.p(pol((178, 190), (192, 156), (220, 142), (248, 156), (262, 190)), R("#A82C2E"), k=0); m.p(ret(204, 160, 32, 24), R("#5A2A2E"), k=2); m.p(ret(198, 256, 46, 64), R("#FFF4E6"), k=2); m.p(ret(203, 261, 36, 59), R("#A82C2E"), k=2); m.p(cap(204, 262, 2, 238, 318, 2) + cap(238, 262, 2, 204, 318, 2), "#FFF4E6")
    m.p(ret(290, 170, 34, 150, 10), R("#B8C4D4"), k=5); arvore(m, 26, GY, 150, "#4CAF50", n=4); m.p(cir(92, 296, 26, 24), R("#EBC04A"), k=5, kl=3); [m.p(cir(92, 296, r, r * .92), R("#EBC04A")[1]) or m.p(cir(92, 296, r - 1.6, (r - 1.6) * .92), R("#EBC04A")[2]) for r in (19, 12, 6)]
    c = Cam(); cerca(c, 0, 128, GY + 2, 40, "#E8D2B0"); chao(c, "#7A4B30", "#7CCB56", 2); c.p(cir(226, GY + 10, 52, 9), R("#5E3626", d=.2), k=2); c.p(cir(222, GY + 8, 34, 4), R("#5E3626")[3]); return a, [(f.b, .25), (m.b, .6), (c.b, 1)]
def z8():
    a = B(["#6CC7F0", "#A8E2F2", "#FFF2CC"]); f = Cam(); nuvem(f, 210, 100, 1.6); nuvem(f, 40, 140); [morro(f, x, 325, 240, h, c) for x, h, c in ((60, 120, "#A6D77E"), (270, 90, "#92CB70"))]
    m = Cam(); m.p(pol((226, 320), (236, 190), (262, 190), (272, 320)), R("#FFF1DC"), k=6); m.p(pol((232, 192), (249, 166), (266, 192)), R("#D9553E"), k=3); m.p(ret(243, 282, 14, 38), R("#7A4A32"), k=2); arvore(m, 36, GY, 160, "#5DBB4E", n=8); arvore(m, 120, GY, 100, "#74C95A", n=9); [m.p(cir(36 + dx, 205 + dy, 4), R("#E8362E"), k=1) for dx, dy in ((-24, 4), (10, -18), (22, 12), (-6, 18))]
    c = Cam(); chao(c, "#7A4A32", "#8BD05A", 3); g = rnd(5)
    for i, x in enumerate(range(8, LW, 27)):
        if i % 3 == 1: c.p(cir(x, GY - 5, 12, 9), R("#8FD66A"), k=3); c.p(cir(x + 2, GY - 6, 6, 5), R("#C7F09A"), k=2)
        else: c.p(cir(x, GY + 2, 6, 5), R("#FF8A2A"), k=1); [c.p(cap(x, GY - 2, 1.5, x + d, GY - 20 - g.random() * 6, 2.4), R("#3FA34D"), k=1) for d in (-7, 0, 7)]
    c.p(ret(-5, GY + 3, LW + 10, 5), R("#8BD05A")[1]); return a, [(f.b, .25), (m.b, .6), (c.b, 1)]
def pico(S, x, y, w, h, c): S.p(pol((x - w / 2, y + 60), (x - w * .3, y - h * .45), (x - w * .12, y - h * .72), (x, y - h), (x + w * .1, y - h * .8), (x + w * .28, y - h * .5), (x + w / 2, y + 60)), R(c, d=.2), k=0, kl=4); S.p(pol((x - w * .16, y - h * .66), (x, y - h), (x + w * .16, y - h * .7), (x + w * .09, y - h * .62), (x + w * .03, y - h * .72), (x - w * .04, y - h * .56), (x - w * .1, y - h * .66)), R("#F8FCFF", d=.12), k=2, linha=False); S.p(pol((x, y - h), (x + w * .1, y - h * .8), (x + w * .28, y - h * .5), (x + w / 2, y + 60), (x + w * .1, y + 60), (x + w * .04, y - h * .5)), R(c)[1], so=None) if 0 else None
def z7():
    a = B(["#2F7FD0", "#5FB4EC", "#BFE8F6"]); f = Cam(); [pico(f, x, 320, w, h, c) for x, w, h, c in ((70, 200, 190, "#8593C4"), (270, 230, 215, "#7A88BC"), (170, 180, 140, "#6B79AE"))]; nuvem(f, 40, 130); nuvem(f, 300, 90, 1.3)
    m = Cam(); [m.p(blob((x - 90, 330), (x - 70, 330 - h), (x, 322 - h * 1.15), (x + 70, 330 - h), (x + 90, 330)), R(c), k=0, kl=4) for x, h, c in ((40, 75, "#7FA05A"), (190, 48, "#93B060"), (320, 80, "#7FA05A"))]
    [m.p(ret(-5, y, LW + 9, 3), R("#7FA05A")[1], so="dentro") for y in range(262, 320, 13)]; m.p(ret(212, 270, 42, 50), R("#B98A62"), k=4); m.p(pol((204, 272), (233, 246), (262, 272)), R("#D9A44A"), k=3); m.p(ret(227, 292, 12, 28), R("#4A2A2A"), k=1)
    c = Cam(); g = rnd(7); [c.p(cir(x + g.random() * 4, GY - 4 - 9 * r, 8, 6), R(g.choice(["#A9A3A8", "#BDB6B4", "#958F9C"])), k=2) for r in range(2) for x in range(0 + 7 * r, 120, 14)]; chao(c, "#8C6A4E", "#B5B45C", 4, pedras=16); [c.p(cap(x, GY, 5, x, GY - h, 5) + cap(x, GY - h * .4, 3.5, x + 13, GY - h * .4, 3.5) + cap(x + 13, GY - h * .4, 3.5, x + 13, GY - h * .75, 3.5), R("#4C9A5A"), k=2) for x, h in ((330, 60), (300, 32))]; return a, [(f.b, .25), (m.b, .6), (c.b, 1)]
def z6():
    a = B(["#4FA9E8", "#9BDAF3", "#F3F4D8"]); f = Cam(); nuvem(f, 80, 80, 1.5); nuvem(f, 240, 50, 1.2); [predio(f, x, 325, w, h, c, "#EAF7FF", 3) for x, w, h, c in ((-4, 38, 150, "#8FB4D8"), (30, 30, 200, "#7EA3CC"), (66, 44, 120, "#9CC0DE"), (112, 30, 175, "#87ACD2"), (148, 46, 135, "#9CC0DE"), (196, 34, 215, "#7EA3CC"), (232, 42, 150, "#8FB4D8"), (276, 36, 185, "#87ACD2"), (314, 40, 125, "#9CC0DE"))]
    m = Cam(); [arvore(m, x, GY, h, c, n=x) for x, h, c in ((18, 165, "#3FA34D"), (92, 110, "#57B85A"), (250, 175, "#3FA34D"), (320, 130, "#57B85A"))]; m.p(cap(176, GY, 2.5, 176, 200, 2), R("#3A4660"), k=1); m.p(cir(176, 194, 8, 9), R("#FFF3B0"), k=2)
    c = Cam(); [c.p(ret(x, GY - 22, 5, 24), R("#5A4030"), k=1) for x in (14, 62)]; [c.p(ret(8, GY - y, 66, 6), R("#D98A45"), k=2) for y in (22, 34, 44)]; chao(c, "#8A5A3C", "#6CC85A", 6); return a, [(f.b, .25), (m.b, .6), (c.b, 1)]
def z5():
    a = B(["#1E3F8C", "#3E74C8", "#8CC6EE"]); f = Cam(); [(f.p(ret(x, 40, 5, 200), R("#8FA3C8"), k=1), f.p(ret(x - 18, 18, 42, 26), R("#C8D4E8"), k=2), [f.p(cir(x - 12 + 10 * i, 26 + 11 * j, 4), "#FFFCE0") for i in range(4) for j in range(2)]) for x in (40, 290)]
    ms = []
    for q in (0, 1): m = Cam(); m.p(pol((-5, 120), (175, 134), (LW + 5, 118), (LW + 5, 330), (-5, 330)), R("#3C4878"), k=0, kl=4); torcida(m, 0, LW, 140, 274, 5, q); m.p(ret(-5, 274, LW + 9, 46), R("#1F6FD0"), k=3); [m.p(ret(x, 282, 44, 28), R(c, d=.1), k=0) for x, c in ((10, "#FFD23C"), (66, "#2FAE62"), (122, "#FFD23C"), (178, "#2FAE62"), (234, "#FFD23C"), (290, "#2FAE62"))]; [m.p(blob((x + 12, 306), (x + 22, 288), (x + 32, 306)), "#FFFFFF") for x in (10, 66, 122, 178, 234, 290)]; ms.append(m.b)
    c = Cam(); c.p(ret(-5, GY, LW + 9, 200), R("#C8503C", d=.25), k=0); [c.p(ret(-5, GY + y, LW + 9, 2), "#FFE9DC") for y in (12, 30, 54)]; c.p(ret(-5, GY, LW + 9, 3), R("#C8503C")[3]); c.p(ret(176, GY - 26, 104, 28, 6), R("#2F7FE0"), k=6, kl=3); c.p(ret(176, GY - 14, 104, 3), "#FFFFFF"); return a, [(f.b, .25), (ms, .6), (c.b, 1)]
def z4():
    a = B(["#F08A4B", "#FFB85C", "#FFE39A", "#FFF6D0"]); f = Cam(); sol(f, 80, 150, 24, "#FFFBE0", "#FFE9A0"); nuvem(f, 220, 110, 1.6, "#FFE9D0"); [morro(f, x, 325, 230, h, c) for x, h, c in ((40, 90, "#C9A24E"), (260, 120, "#B9923F"))]
    m = Cam(); m.p(ret(150, 190, 190, 12), R("#E8463C"), k=4); [m.p(ret(x, 200, 5, 60), R("#FFF4E6"), k=1) for x in (158, 214, 270, 326)]; torcida(m, 152, 336, 222, 266, 4, 0); m.p(ret(148, 262, 192, 58), R("#FFF4E6"), k=5); [m.p(pol((x, 176), (x + 18, 182), (x, 188)), R(q), k=1) or m.p(ret(x - 2, 174, 2, 18), "#6B4030") for x, q in ((168, "#2FAE62"), (224, "#FFD23C"), (280, "#2456C8"))]; arvore(m, 28, GY, 140, "#8FA33A", n=2); arvore(m, 92, GY, 100, "#A5B544", n=3)
    c = Cam(); cerca(c, -4, LW, GY + 1, 34, "#FFFFFF", 42, 1); chao(c, "#A8683C", "#C9B84A", 8); folha(c, 178, GY - 14, 22, "#4C9A3E", 5); return a, [(f.b, .25), (m.b, .6), (c.b, 1)]
def acacia(S, x, y, h, c): S.p(cap(x, y, h * .045, x + h * .05, y - h * .55, h * .03) + cap(x + h * .05, y - h * .5, h * .03, x - h * .2, y - h * .82, h * .018) + cap(x + h * .05, y - h * .5, h * .03, x + h * .28, y - h * .8, h * .018), R("#5A3030"), k=1); [S.p(cir(x + dx * h, y - h * dy, w * h, .085 * h), R(c), k=3) for dx, dy, w in ((-.22, .84, .27), (.25, .82, .3), (.02, .95, .3))]
def z3():
    a = B(["#D9414E", "#F4703E", "#FFA63E", "#FFD76A"]); f = Cam(); sol(f, 176, 196, 58, "#FFF0A0", "#FFC24A"); [f.p(ret(x, y, w, 4), "#FFB85C") for x, y, w in ((20, 90, 90), (200, 120, 110), (60, 60, 60))]; morro(f, 60, 325, 260, 50, "#C25A3C"); morro(f, 290, 325, 240, 70, "#B04E38")
    m = Cam(); acacia(m, 50, GY, 190, "#7A7A30"); acacia(m, 292, GY, 150, "#6B6E2C"); m.p(blob((120, GY + 2), (128, GY - 22), (138, GY - 40), (147, GY - 20), (156, GY + 2)), R("#9A4A30"), k=4)
    c = Cam(); g = rnd(2); [c.p(cap(x, GY + 2, 1.3, x + g.uniform(-9, 9), GY - g.uniform(10, 26), .8), R("#E0A83C")[g.choice((1, 2, 3))]) for x in range(0, LW, 4)]; chao(c, "#9A5230", "#E0A83C", 9); return a, [(f.b, .25), (m.b, .6), (c.b, 1)]
def z2():
    a = B(["#3A1E6B", "#7A2F86", "#D9507A", "#FF9A5C"]); f = Cam(); g = rnd(1); [f.p(ret(g.randrange(LW), g.randrange(-250, 90), 2, 2), "#FFE9D0") for _ in range(70)]; f.p(blob((30, 330), (44, 226), (90, 206), (180, 200), (262, 210), (300, 236), (322, 330)), R("#C2412E"), k=0, kl=5); [f.p(cap(x, 222, 2, x + 6, 318, 3), R("#C2412E")[1], so="dentro") for x in range(60, 312, 19)]
    m = Cam(); [folha(m, x, GY - 6, r, c, x) for x, r, c in ((20, 22, "#6B5A3A"), (130, 15, "#7A6440"), (300, 26, "#6B5A3A"))]; m.p(cap(62, GY, 4, 70, 236, 3) + cap(70, 262, 3, 44, 222, 2) + cap(68, 250, 3, 96, 214, 2), R("#D8C4B4"), k=2); folha(m, 44, 218, 16, "#7F8A4A", 3); folha(m, 96, 210, 18, "#8C9650", 4); folha(m, 70, 200, 17, "#7F8A4A", 6)
    c = Cam(); chao(c, "#A83E26", "#E0703C", 10, tufo=False, pedras=14); g = rnd(4); [c.p(cap(x + d, GY + 1, 1, x + d * 2.4, GY - 10, .7), "#D9B45C") for x in range(12, LW, 38) for d in (-3, -1, 1, 3)]; return a, [(f.b, .25), (m.b, .6), (c.b, 1)]
def z1():
    a = B(["#0C1238", "#141E52", "#1F3A70", "#2C5E80"]); f = Cam(); g = rnd(8); [f.p(ret(g.randrange(LW), g.randrange(-250, 160), 2, 2), g.choice(["#FFFFFF", "#9FC4F0"])) for _ in range(90)]; sol(f, 62, 40, 24, "#FFF8DC", "#3A5590"); [f.p(cir(62 + x, 40 + y, r), "#E6DCB8") for x, y, r in ((-8, -5, 5), (7, 6, 4), (6, -10, 3))]; [morro(f, x, 325, 200, h, "#1C4A5C") for x, h in ((40, 130), (190, 105), (330, 140))]
    m = Cam()
    for x, r in ((10, 11), (78, 8), (128, 6), (300, 12)): m.p(cap(x, GY + 4, r, x + 5, -200, r * .7), R("#22384E", d=.25), k=4)
    [folha(m, x, y, r, "#1F5C54", int(x + y)) for x, y, r in ((0, 20, 50), (80, -40, 46), (150, 10, 34), (310, 0, 60), (330, 100, 40), (-5, 130, 34))]; [m.p(cap(x, y, 1.4, x + 8, y + 70, 1.4), "#2F7A5C") for x, y in ((40, 40), (140, 30), (286, 40))]
    for x in range(0, LW, 24): [m.p(cap(x, GY + 2, 2, x + d, GY - 26 - abs(d), 1.4), R("#2A7A5A")[1 + (d > 0)]) for d in (-16, -7, 6, 15)]
    c = Cam(); tx = 236; by = GY - 5.42 * 66   # galho a 5,5 m
    c.p(blob((tx - 24, GY + 8), (tx - 13, GY - 60), (tx - 12, GY - 420), (tx + 20, GY - 420), (tx + 20, GY - 60), (tx + 34, GY + 8)), R("#6B4636"), k=7, kl=3); g = rnd(3); [c.p(cap(x, y, 1.2, x + 1, y + g.randrange(10, 26), 1.2), R("#6B4636")[g.choice((1, 3))], so="dentro") for x, y in ((tx - 8 + g.randrange(24), GY - g.randrange(20, 420)) for _ in range(46))]
    c.p(cap(tx, by + 18, 10, tx - 52, by + 7, 7) + cap(tx - 52, by + 7, 7, tx - 98, by + 5, 4), R("#7A5240"), k=4, kl=2); folha(c, tx - 104, by + 1, 13, "#2F9A5C", 1); folha(c, tx + 40, by + 26, 24, "#2F9A5C", 2); folha(c, tx - 4, GY - 440, 60, "#2A8A54", 3); folha(c, tx - 70, GY - 470, 46, "#2F9A5C", 7)
    chao(c, "#3A2A34", "#2F8A54", 11); return a, [(f.b, .25), (m.b, .6), (c.b, 1)]
def zcid():
    a = B(["#3E7FD8", "#7FC4F0", "#FFE0B0", "#FFC08A"]); f = Cam(); nuvem(f, 70, 60, 1.3); nuvem(f, 270, 20, 1.5); nuvem(f, 40, -100, 1.6); [predio(f, x, 325, w, h, c, "#FFF3C8", 7) for x, w, h, c in ((-4, 40, 90, "#C98AA0"), (38, 34, 130, "#B87A98"), (190, 40, 110, "#C98AA0"), (232, 44, 150, "#B87A98"), (280, 60, 100, "#C98AA0"))]
    c = Cam(); c.p(ret(-5, GY, LW + 9, 200), R("#4A4A60", d=.2), k=0); c.p(ret(-5, GY, LW + 9, 10), R("#C8C4CC"), k=3, kl=2); [c.p(ret(x, GY + 24, 22, 4), "#FFD23C") for x in range(0, LW, 40)]; bx = 112; c.p(ret(bx, GY - 225, 52, 225), R("#F0B45C", d=.25), k=0, kl=3); c.p(ret(bx + 40, GY - 225, 12, 225), R("#F0B45C")[1]); c.p(ret(bx - 3, GY - 230, 58, 7), R("#D9553E"), k=2); return a, [(f.b, .25), (c.b, 1)]
def mapa(w=96):
    d = json.load(open(f"{AQ}/../quiz_estados/br.geojson")); S = Spr(w, w); m = skia.Matrix(); k = (w - 6) / 39.6; m.preScale(k, k); m.preTranslate(74.4, 0); m.postTranslate(2, 0); S.M = m; fs = []
    for f in d["features"]:
        g = f["geometry"]
        for po in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
            q = po[0]
            if len(q) > 40: fs += pol(*[(x, 5.6 - y) for x, y in q[::max(1, len(q) // 250)]])
    S.peca(fs, R("#2FAE62"), k=2, kl=1); S.contorno("#FFFFFF"); S.contorno(); return S.b
