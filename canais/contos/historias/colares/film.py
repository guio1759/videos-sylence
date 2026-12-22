"""Colares / Operação Prato — tomadas do longo. python3 film.py sheet | prev T.. | full"""
import sys, subprocess
from pe import *
a = lambda k: SEG[k][0]; b = lambda k: SEG[k][1]
GRN = (140, 255, 190); BLU = (70, 150, 255); AMB = (255, 175, 70); RD = (255, 40, 30); CY = (120, 220, 255)
def path(t, ks):
    """ks = (t,x,y,r,a) com suavização"""
    if t <= ks[0][0]: return ks[0][1:]
    for p, q in zip(ks, ks[1:]):
        if t <= q[0]: u = ease((t - p[0]) / (q[0] - p[0])); return tuple(p[i] + (q[i] - p[i]) * u for i in range(1, 5))
    return ks[-1][1:]
def pball(g, t, ks, col=BLU, hor=None, w=26, lit=1.0, refl=.8, flare=1.0):
    x, y, r, al = path(t, ks); tr = [path(t - .05 * (i + 1), ks)[:2] for i in range(6)]; g.ball(x, y, r, col, al, lit=lit, trail=tr, flare=flare)
    if hor: g.reflect(x, hor, w + r, col, refl * al)
def palms(g, *P, amp=3.0):
    for i, (x, y, r) in enumerate(P): g.sway(x, y, r, r, amp, amp * .35, .42, i * 1.7)
def K_(k, A, B=None, fx=None, w=None, **o): return dict(k=k, a=A, b=B, fx=fx, w=w, **o)
MO = {"A": 0, "B": .42, "C": .8, "D": 1.0, "E": .8, "F": .38, "G": .3, "H": .62, "X": 0}
def mou(key, T): return next((MO[v] for p, q, v in LIPS.get(key, []) if p <= T < q), 0)
def spk(key, gain=1.0, off=0.0, **o): return lambda g, n: dict(m=cl(sum(mou(key, g.T + dt) for dt in (-.05, -.017, .017, .05)) / 4 * gain + off, -1, 1), **o)
def trem(base=.12, **o): return lambda g, n: dict(m=cl(base + .13 * math.sin(g.T * 19) + .08 * math.sin(g.T * 31), 0, 1), **o)
SHOTS = []
def at(t, sh): SHOTS.append((t, sh))
# ============ luzes por cenário
def rede_fx(pr, col=GRN, w1=14, al=1.0):
    def f(g):
        p = pr(g); g.dimall(.80); g.beam(677, 48, 612, 462, 2.2, w1, col, al, p); g.dust(44, a=.3); g.glow(677, 46, 60, col, .5 * min(1, p * 4))
        if p > .97: g.glow(612, 462, 80, col, .35); g.light(612, 462, 230, np.array(col) / 255 * .8)
    return f
hamm = lambda g: (g.sway(560, 420, 420, 130, 5, 2, .45), g.breathe(500, 425, 110, 60, 1.8))
def olho_fx(g): f = .8 + .2 * math.sin(g.T * 9); g.dimall(.75); g.light(672, 330, 420, (.35, .75, .55), f); g.dust(26, a=.3)
def telh_fx(up):
    def f(g): p = up(g); g.dimall(.45 + .55 * p); g.light(665, 250, 330, (.2, .5, .35), p); g.beam(665, 200, 700, 480, 40, 170, GRN, .55 * p, 1, core=.3); g.glow(665, 185, 200, GRN, .3 * p, 60); g.fog(560, .45, (60, 110, 95)); g.stars(330, 40)
    return f
telh_w = lambda g: (palms(g, (150, 150, 230), (1180, 150, 230)), g.move(665, 150, 330, 110, 4 * wob(g.T, 1, .6), 4 * wob(g.T, 2, .5)))
def lamp(x, y, r=300, g_=1.0, col=(.45, .28, .10)):
    return lambda g: (g.flick(x, y, r, col, g_), g.dust(20, (255, 220, 160), .16))
def both(*F): return lambda g: [f(g) for f in F if f]
def night(g): g.stars(300); g.fog(430, .32); g.flies(8)
# ============ ABERTURA
at(0, K_("rede", (677, 330, 1.12), (640, 380, 1.32), rede_fx(lambda g: ease((g.t - 1.2) / 2.2) * .22), hamm, par=1.4))
at(wt("c1", "Uma", 4.0) - .1, K_("rede", (420, 420, 2.3), (470, 420, 2.15), rede_fx(lambda g: .22), hamm))
at(wt("c1", "Telhado", 6.5) - .1, K_("teto", (700, 300, 1.35), (705, 285, 1.7), lambda g: (g.dimall(.8), g.glow(705, 278, 200 + 60 * g.u, GRN, .30 * g.u), g.dust(40, a=.3), g.beam(705, 200, 700, 700, 30, 120, GRN, .35 * g.u, 1)), None))
at(a("c2") - .1, K_("rede", (677, 190, 2.4), (670, 215, 2.1), rede_fx(lambda g: .10 + .35 * ease(g.t / 3)), hamm))
at(wt("c2", "E", 3.6, 1) - .1, K_("rede", (650, 270, 1.55), (590, 380, 1.9), rede_fx(lambda g: .40 + .60 * ease(g.t / (g.d - .3))), hamm, par=1.5))
at(a("c3") - .1, K_("olho", (672, 384, 1.06), (672, 370, 1.30), olho_fx, None, face=lambda g, n: dict(m=.05 + .5 * ss(0, 1.5, g.t) + .06 * math.sin(g.T * 21), blink=0 if g.t > .55 else 1 - ease((g.t - .15) / .3), px=0), shake=.5))
at(wt("c3", "Nao", 3.4) - .1, K_("rede", (720, 430, 2.4), (690, 430, 2.6), rede_fx(lambda g: 1.0, w1=20), None))
at(a("c4") - .15, K_("telhado", (672, 470, 1.35), (668, 330, 1.10), telh_fx(lambda g: ss(1.6, 3.2, g.t)), telh_w, ease=1))
def jump_fx(g): p = ss(0, .45, g.t); telh_fx(lambda g: 1)(g); g.ball(665, 210, 10 + 260 * p ** 2, GRN, 1, flare=2); g.flash((225, 255, 240), ss(.28, .5, g.t))
at(a("JUMP"), K_("telhado", (665, 230, 1.3), (665, 210, 2.6), jump_fx, telh_w, shake=3))
at(a("JUMP") + .62, K_("olho", (672, 350, 1.25), (672, 345, 1.55), lambda g: (g.light(672, 330, 500, (.5, .9, .7), 1 - .7 * g.u), g.flash((225, 255, 240), 1 - ease(g.t / .35)), g.L.__imul__(1 - ss(1.25, 1.55, g.t))), None, face=lambda g, n: dict(m=1.0, blink=0, px=0), shake=4))
at(a("c5"), K_("heroi", (672, 420, 1.05), (700, 330, 1.22), lambda g: (g.beam(725, 235, 725, 640, 55, 210, GRN, .45, 1, core=.25), g.glow(725, 215, 260, GRN, .25, 50), g.fog(470, .4, (70, 120, 100)), g.dust(30)), lambda g: (palms(g, (120, 200, 200), (1230, 180, 200)), g.move(725, 210, 380, 90, 4 * wob(g.T, 1, .5), 5 * wob(g.T, 2, .5)))))
at(wt("c5", "Forca", 4.5) - .3, K_("chegada", (600, 430, 1.35), (640, 380, 1.12), lambda g: (g.light(300, 100, 600, (.25, .2, .1)), g.dust(30, (255, 240, 200), .25)), lambda g: (palms(g, (150, 140, 200), (1180, 110, 200)), [g.move(x, 330, 95, 260, 0, 3.5 * math.sin(g.T * 7 + i * 2)) for i, x in enumerate((560, 690, 850))], g.water(330, 560, 1.4)), vig=.45))
def title_fx(g): p = ss(.1, 1.0, g.t); g.dimall(.35 + .55 * p); g.glow(672, 110, 330, GRN, .4 * p, 150); [g.beam(640 + i * 60, 150, 480 + i * 330, 640, 12, 70, GRN, .5 * p * (.7 + .3 * math.sin(g.T * 3 + i)), 1) for i in (0, 1)]; g.fog(430, .4, (60, 110, 100)); g.dust(40)
at(a("TITLE"), K_("t1", (672, 400, 1.05), (672, 370, 1.20), title_fx, lambda g: (g.water(520, 768, 2.2, False), g.rot(672, 110, 230, .10 * math.sin(g.T * .5)))))
# ============ ATO 1
isl = lambda g: palms(g, (330, 100, 210), (60, 120, 180), (1180, 200, 220), amp=2.6)
at(a("a1"), K_("ilha", (672, 420, 1.06), (640, 330, 1.35), lambda g: (g.fog(120, .20, (150, 150, 130), y1=400), g.light(800, 80, 500, (.12, .09, .04))), lambda g: (isl(g), g.water(600, 768, 1.4, False)), vig=.45))
at(wt("a1", "Em", 5.0, 2) - .1, K_("rua", (640, 440, 1.12), (560, 400, 1.35), both(night, lamp(475, 370, 160)), lambda g: palms(g, (150, 100, 220), (1230, 130, 220))))
at(wt("a1", "noite", 7.6) - .3, K_("canoa", (672, 390, 1.06), (700, 360, 1.18), lambda g: (g.stars(360, 90), g.dimall(.8), g.flick(200, 545, 150)), lambda g: (g.water(410), g.rot(700, 700, 520, .016 * math.sin(g.T * 1.1)))))
at(a("a2") - .1, K_("praialuz", (672, 400, 1.08), (680, 360, 1.25), lambda g: (g.stars(330), g.water(405, 768, 1.4), pball(g, g.t, [(0, 1000, 395, 1.0, 0), (1.0, 980, 385, 2.5, .8), (3.5, 860, 330, 5, 1), (9, 700, 280, 7, 1)], CY, 415, refl=.6)), lambda g: palms(g, (110, 160, 220), (1250, 160, 200)), mir=False))
at(wt("a2", "Vinham", 2.8) - .1, K_("canoa", (640, 370, 1.10), (560, 330, 1.30), lambda g: (g.stars(300, 80), [pball(g, g.t - i * .35, [(0, 60 + i * 190, 400, 1.2, 0), (.8, 80 + i * 180, 385, 2.4, .9), (4, 150 + i * 170, 290 - 30 * (i % 2), 5.5, 1)], CY, 412, 16, refl=.5, flare=.6) for i in range(3)]), lambda g: (g.water(410), g.rot(700, 700, 520, .014 * math.sin(g.T * 1.1)))))
at(wt("a2", "Paravam", 5.4) - .1, K_("telhas", (672, 420, 1.35), (680, 330, 1.10), lambda g: (night(g), [pball(g, g.t, [(0, 200 + 420 * i, 150 - 30 * i % 40, 6, 1), (1.2, 230 + 420 * i, 170, 7, 1), (2.6, [255, 560, 1010][i], [420, 330, 420][i], 9, 1), (9, [255, 560, 1010][i], [430, 340, 430][i], 9, 1)], GRN, flare=.6) for i in range(3)]), lambda g: palms(g, (150, 120, 180), (1200, 120, 200))))
def desce(g): p = ease(g.t / 1.6); x, y = 640, lerp(-20, 215, p); night(g); g.ball(x, y, 12, GRN, 1, flare=1.2); g.beam(x, y + 10, 733, 470, 6, 120, GRN, .85 * ss(1.4, 2.2, g.t), ss(1.4, 2.3, g.t))
lerp = lambda p, q, u: p + (q - p) * u
at(a("DESCE"), K_("telhas", (820, 420, 1.7), (840, 470, 1.95), lambda g: (night(g), (lambda p: (g.ball(990, lerp(120, 270, p), 13, GRN, 1, flare=1.0), g.beam(990, lerp(120, 270, p), 1010, 620, 8, 90, GRN, .9 * ss(1.0, 1.4, g.t), ss(1.0, 2.0, g.t))))(ease(g.t / 1.3))), None, par=1.4))
at(a("a3") - .1, K_("rede", (672, 400, 1.35), (590, 420, 1.9), rede_fx(lambda g: ease(g.t / 1.6), w1=22), hamm))
at(wt("a3", "O", 5.2, 1) - .1, K_("olho", (672, 370, 1.15), (672, 360, 1.35), olho_fx, None, face=trem(.1, blink=0), shake=.4))
at(wt("a3", "E", 6.6, 1) - .1, K_("doente", (672, 400, 1.10), (680, 330, 1.45), lambda g: (g.light(100, 120, 420, (.18, .20, .18)), g.dust(30, (220, 220, 200), .2)), lambda g: (g.breathe(690, 380, 140, 150, 2.6, .5), g.sway(680, 260, 90, 90, 1.6, 1.2, 1.4))))
at(a("a4") - .1, K_("cochicho", (672, 420, 1.08), (672, 390, 1.28), lambda g: (g.flick(673, 520, 330, (.5, .28, .08)), g.fire(673, 535, 26, 90, 4)), None))
at(wt("a4", "E", 3.8, 1) - .1, K_("cochicho", (470, 330, 2.0), (490, 330, 2.15), lambda g: g.flick(673, 520, 330, (.5, .28, .08)), None))
at(a("VAMP") - 1.3, K_("t1", (672, 200, 1.6), (672, 130, 2.0), lambda g: (g.glow(672, 110, 300, GRN, .35 + .1 * math.sin(g.T * 5), 130), g.beam(690, 150, 600, 640, 12, 70, GRN, .6, 1), g.beam(740, 150, 850, 640, 12, 70, GRN, .6, 1), g.dust(40)), lambda g: g.rot(672, 110, 230, .16 * math.sin(g.T * .8))))
at(a("a4b") - .1, K_("prima", (672, 390, 1.08), (640, 360, 1.22), lambda g: (g.dimall(.8 if g.t < 9 else 1), g.dust(26)), lambda g: g.breathe(490, 330, 90, 120, 2.0), face=dict(px=0)))
at(wt("a4b", "A", 5.0, 3) - .15, K_("prima", (820, 270, 1.5), (640, 250, 1.75), lambda g: (g.beam(990, 262, 480, 330, 12, 95, GRN, .9, ss(.05, .55, g.t)), g.glow(990, 262, 150, GRN, .6), g.dust(50, a=.35)), lambda g: g.breathe(490, 330, 90, 120, 2.6, .8), face=trem(.1, blink=0, px=.8), ease=1))
esp = lambda g: (g.sway(560, 260, 330, 240, 2.2, 1.8, .8), palms(g, (190, 120, 160), amp=2))
at(a("a5"), K_("espingarda", (672, 390, 1.06), (740, 320, 1.30), lambda g: (g.stars(250, 30), pball(g, g.t, [(0, 1330, 60, 5, .9), (2.5, 1140, 120, 10, 1), (9, 1080, 115, 12, 1)], CY), g.fog(560, .35)), esp))
at(wt("a5", "Veio", 4.0) - .45, K_("espingarda", (800, 280, 1.55), (840, 260, 1.7), lambda g: (g.ball(1080, 115, 14 + 6 * ss(.1, .45, g.t), RD if g.t > .2 else CY), (g.beam(1080, 115, 590, 350, 5, 16, RD, 1.6, 1, core=1.0), g.flash((255, 60, 40), .75 * (1 - ease((g.t - .45) / .35)))) if g.t > .45 else None, g.light(700, 300, 700, (.9, .05, .0), ss(.4, .5, g.t))), esp, shake=lambda g: 4 * ss(.4, .5, g.t)))
at(wt("a5", "Ele", 6.0) - .1, K_("vermelho", (672, 384, 1.35), (640, 360, 1.10), lambda g: (g.light(650, 380, 600, (.35, .0, .0), .6 + .4 * math.sin(g.T * 5)), g.flash((255, 40, 30), .8 * (1 - ease(g.t / .4)))), lambda g: g.breathe(700, 420, 170, 130, 2.6, .7), face=dict(blink=0, px=0), shake=lambda g: 3 * (1 - ss(0, .6, g.t))))
at(a("CAIU") - .5, K_("cama", (640, 400, 1.12), (560, 400, 1.32), lambda g: (g.light(300, 130, 420, (.12, .12, .10)), g.dust(34, (240, 235, 210), .25)), lambda g: (g.breathe(600, 500, 130, 80, 2.4, .5), g.breathe(960, 330, 110, 110, 1.6, .3, 2))))
def azul_fx(up): return lambda g: (lambda p: (g.L.__imul__(np.array((lerp(.25, 1, p), lerp(.27, 1, p), lerp(.35, 1.05, p)), np.float32)), [g.beam(x, y, x2, 720, 10, 60, (60, 150, 255), .5 * p * (.75 + .25 * math.sin(g.T * 2 + x)), 1) for x, y, x2 in ((480, 10, 330), (672, 0, 640), (860, 10, 980), (181, 240, 420), (1108, 240, 900))], g.dust(60, (150, 200, 255), .4)))(up(g))
at(a("a6") - .1, K_("telhas", (420, 470, 1.6), (330, 500, 1.9), lambda g: (night(g), g.dimall(.8)), lambda g: palms(g, (150, 120, 180))))
at(wt("a6", "Numa", 3.3) - .1, K_("azul", (672, 384, 1.5), (672, 370, 1.35), azul_fx(lambda g: .0 + .12 * ss(1.0, 3.0, g.t)), lambda g: (g.sway(672, 520, 330, 120, 4, 2), g.breathe(672, 430, 80, 70, 1.6)), face=lambda g, n: dict(blink=1 if g.t < 1.2 else 1 - ease((g.t - 1.2) / .4))))
at(wt("a6", "e", 5.6, 2) - .1, K_("azul", (672, 384, 1.35), (672, 390, 1.06), azul_fx(lambda g: ss(0, .9, g.t)), lambda g: (g.sway(672, 520, 330, 120, 4, 2), g.breathe(672, 430, 80, 70, 1.8, .8)), face=lambda g, n: dict(blink=0, px=.8 * math.sin(g.T * 2.2)), ease=1))
at(a("AZUL"), K_("azul", (672, 340, 2.2), (672, 335, 2.7), azul_fx(lambda g: 1 + .25 * math.sin(g.T * 7)), lambda g: g.breathe(672, 430, 80, 70, 2.0, 1), face=lambda g, n: dict(blink=0, px=0), shake=.8))
at(a("a7") - .05, K_("cega", (640, 384, 1.25), (620, 370, 1.08), lambda g: (g.light(120, 250, 500, (.15, .4, .6), .7 + .3 * math.sin(g.T * 6)), g.beam(-60, 120, 640, 420, 40, 170, BLU, .5, 1), g.flash((150, 210, 255), .7 * (1 - ease(g.t / .5)))), lambda g: (g.sway(420, 250, 240, 200, 3, 3, 1.2), g.sway(760, 330, 200, 220, 1.6, 2, 1.0))))
fog_fx = lambda g: (g.fire(673, 665, 85, 330, 9), g.embers(673, 560, 260, 540, 60), g.flick(673, 560, 800, (.25, .12, .03)))
def crowd(g):
    for i, x in enumerate((190, 290, 380, 470, 880, 980, 1080, 1180)): g.sway(x, 500, 60, 110, 2.0, 1.6, .7, i * 1.3)
at(a("a8") - .1, K_("rastro", (672, 400, 1.06), (675, 430, 1.40), lambda g: (g.dimall(.9), g.beam(681, 80, 672, 520, 40, 190, GRN, .28 + .12 * math.sin(g.T * 1.7), 1, core=.1), g.flick(560, 650, 200), g.dust(40, a=.35)), lambda g: (g.breathe(560, 520, 110, 110, 2, .7), g.breathe(800, 520, 110, 110, 2, .7, 2)), par=1.4))
at(wt("a8", "Acendiam", 4.6) - .1, K_("fogueira", (672, 420, 1.06), (672, 440, 1.35), fog_fx, both(crowd, lambda g: palms(g, (150, 130, 180), (1230, 130, 180)))))
def fogos(g):
    night(g)
    for i, (t0, x, y, c) in enumerate(((-.25, 560, 130, (255, 200, 90)), (.1, 820, 100, (255, 120, 80)), (.5, 690, 170, (255, 230, 150)))):
        q = g.t - t0
        if 0 < q < .35: g.beam(672 + (x - 672) * .3, 420, x, y, 2, 3, c, 1.2, q / .35)
        if q > .35:
            e = min(1, (q - .35) / 1.3); g.glow(x, y, 260 * (1 - e * .3), c, .7 * (1 - e)); g.light(x, y + 200, 700, np.array(c) / 255 * .5, (1 - e))
            for j in range(26): th = j * .2417 + i; rr = (50 + 70 * ((j * 37) % 10) / 10) * (1 - (1 - e) ** 3); g._spark(x + math.cos(th * 6.283 / 1.6) * rr, y + math.sin(th * 6.283 / 1.6) * rr + 30 * e * e, 2.6, c, 1.8 * (1 - e))
at(wt("a8", "Soltavam", 6.0) - .1, K_("foguete", (672, 330, 1.10), (672, 300, 1.18), fogos, lambda g: palms(g, (120, 150, 200), (1150, 200, 230))))
at(wt("a8", "Batiam", 7.4) - .1, K_("panela", (672, 384, 1.10), (640, 360, 1.25), lambda g: (g.fire(1080, 740, 130, 560, 11), g.embers(1050, 640, 330, 600, 50), g.flick(1080, 500, 900, (.2, .1, .03))), lambda g: (g.move(640, 290, 190, 170, 12 * abs(math.sin(g.T * 9.4)), 7 * abs(math.sin(g.T * 9.4))), g.sway(470, 160, 130, 130, 3, 4, 2.2)), shake=1.0))
at(wt("a8", "pra", 9.6) - .1, K_("cao", (672, 470, 1.55), (672, 400, 1.12), lambda g: (night(g), g.dimall(.9)), lambda g: (g.sway(673, 560, 60, 90, 1.5, 2.5, 1.6), palms(g, (230, 130, 180), (1060, 130, 180)))))
at(a("a9") - .3, K_("fuga", (600, 420, 1.10), (560, 400, 1.30), lambda g: g.fog(250, .55, (110, 140, 140), 1.6), lambda g: (g.water(560, 768, 2.0, False), g.rot(560, 600, 420, .02 * math.sin(g.T * 1.2))), par=1.4))
def avo_fx(pr, al=1.0): return lambda g: (g.dimall(.72), g.beam(717, 93, 606, 482, 12, 22, CY, .60 * (al(g) if callable(al) else al), pr(g), core=.35), g.glow(717, 90, 150, CY, .5 * (al(g) if callable(al) else al)), g.flick(967, 435, 200), g.dust(36, a=.3))
avw = lambda g: (g.breathe(620, 470, 150, 70, 2.6, .28), g.breathe(850, 480, 160, 60, 1.6, .28, 1))
at(a("a9b") - .1, K_("avo", (672, 420, 1.08), (640, 420, 1.35), avo_fx(lambda g: 0), avw))
at(wt("a9b", "quando", 3.6) - .1, K_("avo", (690, 220, 1.5), (610, 380, 1.75), avo_fx(lambda g: ease(g.t / 3.0)), avw, ease=1))
at(wt("a9b", "Ela", 7.2, 2) - .1, K_("avo2", (600, 420, 2.3), (595, 415, 2.8), avo_fx(lambda g: 1), avw, shake=.6, face=lambda g, n: dict(blink=0, px=.8 * math.sin(g.T * 2.4))))
at(wt("a9b", "Ai", 8.8) - .1, K_("avo2", (690, 440, 2.4), (640, 440, 2.6), avo_fx(lambda g: 1), lambda g: (avw(g), (lambda p: g.move(690, 455, 70, 42, -22 * p, -4 * p))(ease((g.t - 1.4) / .7))), face=dict(blink=0)))
at(a("MAO") - .55, K_("avo", (640, 330, 1.45), (672, 384, 1.06), avo_fx(lambda g: 1 - ease(g.t / 1.0), lambda g: 1 - .8 * ease((g.t - .6) / .9)), avw, ease=1))
at(a("a10") - .05, K_("posto", (740, 400, 1.08), (560, 380, 1.55), lambda g: (g.light(1023, 200, 260, (.15, .22, .2), .8 + .2 * (math.sin(g.T * 33) > -.6)), g.fog(560, .3), g.dust(14)), lambda g: (palms(g, (110, 110, 170), (1240, 130, 170)), [g.breathe(x, 460, 45, 60, 1.6, .4, x) for x in (770, 860, 940, 1040)])))
at(wt("a10", "Recem", 2.6) - .1, K_("dra", (690, 384, 1.06), (675, 360, 1.25), lambda g: (g.light(60, 200, 420, (.2, .16, .08)), g.dust(26, (255, 235, 190), .22)), lambda g: g.breathe(680, 620, 260, 110, 2)))
at(a("a11") - .1, K_("examina", (672, 384, 1.08), (700, 350, 1.22), lambda g: (g.flick(72, 133, 420, (.18, .15, .05)), g.dust(20)), lambda g: (g.sway(900, 420, 200, 200, 2.2, 1.0, 3.2), g.breathe(900, 520, 170, 90, 2, .7))))
at(wt("a11", "E", 5.0, 1) - .1, K_("furos", (560, 420, 1.25), (610, 425, 1.9), lambda g: (g.flick(60, 30, 500, (.3, .22, .1)), g.dust(20, (255, 230, 180), .16)), None))
at(wt("a11", "Pequenos", 8.2) - .3, K_("furos", (632, 420, 2.8), (632, 422, 3.3), lambda g: g.flick(60, 30, 700, (.3, .22, .1)), None))
sky = lambda g: (g.light(900, 330, 500, (.10, .05, .03)), g.fog(420, .15, (150, 100, 130)))
at(a("a12") - .1, K_("dracena", (672, 400, 1.06), (560, 350, 1.25), sky, lambda g: (g.sway(560, 250, 160, 220, 2.2, 1.2, .5), g.breathe(560, 560, 170, 150, 2))))
at(wt("a12", "e", 5.6, 2) - .1, K_("t2", (672, 330, 1.10), (672, 310, 1.30), lambda g: (g.light(672, 100, 500, (.20, .25, .22)), g.dust(20)), None, face=lambda g, n: dict(m=.35 * ss(.3, 1.2, g.t), py=.5, blink=0)))
def cilw(g): g.rot(705, 177, 260, .16 * math.sin(g.T * 1.5), .45); g.move(705, 177, 230, 170, 10 * math.sin(g.T * .75), 5 * math.sin(g.T * 1.5)); palms(g, (150, 180, 200), (1150, 250, 220))
at(wt("a12", "Um", 7.4) - .1, K_("cilindro", (700, 200, 1.9), (700, 250, 1.5), sky, cilw))
at(wt("a12", "balancando", 9.4) - .1, K_("cilindro", (672, 330, 1.35), (672, 384, 1.05), sky, cilw, par=1.6))
at(a("a13") - .05, K_("prefeito", (672, 384, 1.10), (760, 390, 1.40), lambda g: (g.flick(834, 362, 330), g.dust(16, (255, 230, 180), .16)), lambda g: (g.breathe(560, 420, 170, 150, 2), g.sway(790, 440, 60, 40, 3, 1.5, 2.5))))
# ============ ATO 2
blind = lambda g: (g.light(1050, 200, 500, (.10, .08, .03)), g.beam(1180, 60, 420, 620, 30, 120, (255, 220, 150), .16, 1), g.dust(40, (255, 235, 190), .28))
at(a("BELEM"), K_("chegada", (300, 260, 1.7), (420, 280, 1.5), lambda g: (g.light(300, 100, 600, (.25, .2, .1)), g.dust(30, (255, 240, 200), .25)), lambda g: (palms(g, (150, 140, 200), (1180, 110, 200)), g.water(330, 560, 1.4)), vig=.45)) if False else at(a("BELEM"), K_("sala", (672, 384, 1.35), (672, 384, 1.10), blind, lambda g: (g.breathe(400, 460, 120, 90, 2), g.breathe(1040, 480, 160, 160, 2, .3, 2))))
at(wt("b1", "Capitao", 3.2) - .1, K_("capdia", (672, 325, 1.08), (672, 295, 1.28), blind, lambda g: g.breathe(672, 640, 260, 110, 2)))
at(a("b2") - .25, K_("coronel", (672, 360, 1.15), (672, 340, 1.30), blind, lambda g: g.breathe(672, 640, 260, 110, 2), face=spk("b2", .85)))
at(b("b2") + .25, K_("capdia", (672, 285, 1.45), (672, 275, 1.55), blind, None, face=dict(blink=None, per=1.2)))
at(a("b3") - .1, K_("pasta", (677, 384, 1.08), (677, 350, 1.32), lambda g: (g.flick(160, 90, 700, (.28, .22, .12)), g.dust(20, (255, 235, 190), .2)), None))
at(wt("b3", "Prato", 4.0, 2) - .1, K_("registro", (752, 330, 1.35), (770, 270, 1.75), lambda g: (g.flick(200, 30, 700, (.28, .22, .12)), g.dust(16)), None))
at(a("b4") - .1, K_("chegada", (640, 400, 1.08), (640, 350, 1.32), lambda g: (g.light(300, 100, 600, (.25, .2, .1)), g.dust(30, (255, 240, 200), .25)), lambda g: (palms(g, (150, 140, 200), (1180, 110, 200)), [g.move(x, 330, 95, 260, 0, 3.5 * math.sin(g.T * 7 + i * 2)) for i, x in enumerate((560, 690, 850))], g.water(330, 560, 1.4)), vig=.45))
at(wt("b4", "Ele", 3.6) - .1, K_("t3", (672, 384, 1.06), (672, 350, 1.22), lambda g: (g.flick(200, 640, 420), g.flies(6)), lambda g: g.breathe(672, 640, 260, 110, 2)))
at(a("b5") - .2, K_("capdia", (672, 305, 1.18), (672, 290, 1.34), blind, lambda g: g.breathe(672, 640, 260, 110, 2), face=spk("b5", .95)))
at(a("b6") - .1, K_("caixas", (672, 420, 1.12), (560, 430, 1.35), lambda g: (g.flick(544, 584, 330), g.stars(180, 40)), lambda g: (g.water(260, 420, 1.2), [g.sway(x, 420, 90, 110, 1.6, 1.6, .7, i) for i, x in enumerate((340, 620, 910))])))
at(wt("b6", "De", 5.0, 2) - .1, K_("entrevista", (672, 384, 1.10), (760, 350, 1.28), lambda g: (g.light(1000, 100, 500, (.10, .10, .06)), g.dust(16, (255, 240, 200), .2)), lambda g: (g.sway(800, 90, 130, 80, 4, 3, .9), g.sway(520, 610, 90, 50, 4, 1.5, 3.0), g.breathe(420, 400, 150, 140, 2)), vig=.4))
at(wt("b6", "De", 7.5, 3) - .1, K_("vigia", (672, 400, 1.35), (672, 370, 1.08), lambda g: (g.stars(400, 110), g.fog(560, .2)), lambda g: (g.water(480, 660, 1.5), g.breathe(510, 420, 60, 90, 1.5), g.breathe(870, 420, 60, 90, 1.5, .3, 2))))
at(a("b7") - .1, K_("vigia", (430, 330, 1.7), (560, 330, 1.6), lambda g: (g.stars(400, 110), pball(g, g.t, [(0, 640, 130, 3, .9), (9, 650, 126, 3.2, 1)], (220, 230, 255), 480, refl=.3)), lambda g: g.water(480, 660, 1.5)))
at(wt("b7", "Uma", 2.6) - .1, K_("venus", (689, 384, 1.10), (689, 330, 1.45), lambda g: (g.flick(900, 640, 400), g.glow(689, 294, 40, (230, 235, 255), .3)), lambda g: g.sway(689, 330, 330, 260, 2.4, 1.6, .5)))
at(wt("b7", "Era", 6.0) - .1, K_("venus", (689, 300, 2.2), (689, 296, 2.8), lambda g: (g.flick(900, 640, 400), g.glow(689, 294, 60, (230, 235, 255), .4)), lambda g: g.sway(689, 330, 330, 260, 2.4, 1.6, .5)))
at(a("b7b") - .1, K_("carta", (700, 420, 1.15), (740, 380, 1.40), lambda g: (g.flick(960, 100, 420, (.3, .22, .1)), g.smoke(560, 250, 60, 240, .3)), lambda g: (g.move(530, 560, 130, 70, 3 * math.sin(g.T * 13), 5 * abs(math.sin(g.T * 11)))), par=.8))
at(wt("b7b", "Luzes", 3.6) - .1, K_("vigia", (672, 400, 1.08), (672, 330, 1.25), lambda g: (g.stars(400, 110), [pball(g, g.t - i * .8, [(0, 300 + 340 * i, 420, 1, 0), (.8, 310 + 330 * i, 380, 3, 1), (5, 380 + 250 * i, 230 - 50 * (i % 2), 5, 1), (9, 430 + 200 * i, 200, 5, 1)], [CY, (255, 210, 140), BLU][i], 480, refl=.5, flare=.7) for i in range(3)]), lambda g: g.water(480, 660, 1.5)))
orw = lambda g: (g.water(452, 768, 1.6), palms(g, (300, 90, 230), amp=2.5), g.breathe(290, 330, 90, 90, 1.8), g.breathe(420, 350, 60, 80, 1.6, .3, 2))
orl = lambda g: g.flick(530, 626, 200)
at(a("b8") - .1, K_("orla", (672, 400, 1.06), (740, 370, 1.22), lambda g: (g.stars(400, 90), pball(g, g.t, [(0, 1240, 130, 6, 1), (1.4, 880, 210, 10, 1), (4, 885, 210, 10, 1)], CY, 455), orl(g)), orw))
at(wt("b8", "Virava", 2.2) - .1, K_("volta", (672, 400, 1.12), (672, 360, 1.25), lambda g: (g.stars(300, 80), g.dimall(.8), pball(g, g.t, [(0, 420, 120, 6, 1), (.7, 460, 125, 6, 1), (.85, 900, 90, 6, 1), (1.7, 930, 90, 6, 1), (1.85, 520, 60, 6, 1), (2.6, 510, 60, 6, 1), (2.75, 1000, 150, 7, 1), (4, 1010, 150, 7, 1), (4.1, 1400, 40, 3, 0)], CY)), lambda g: [g.breathe(x, 600, 90, 120, 1.8, .4, x) for x in (407, 670, 890)], face=lambda g, n: dict(px=math.sin(g.T * 2.6), blink=0)))
omw = lambda g: (g.water(392, 640, 1.5), g.breathe(1040, 560, 230, 170, 2.2), g.sway(1000, 210, 130, 150, 2.0, 1.0, .5))
at(a("VIRA") - .1, K_("ombro", (640, 370, 1.08), (620, 350, 1.18), lambda g: (g.stars(360, 80), pball(g, g.t, [(0, 240, 250, 8, 1), (.45, 250, 250, 8, 1), (.60, 700, 150, 9, 1), (1.2, 700, 150, 9, 1), (1.35, 420, 90, 9, 1), (1.9, 420, 90, 10, 1), (2.0, 420, 90, 17, 1), (2.12, 420, 90, .5, 0)], CY, 392)), omw, par=1.5))
at(a("b9"), K_("homens", (672, 384, 1.08), (680, 340, 1.25), lambda g: (g.flick(672, 760, 600, (.2, .12, .04)), g.flies(6, .3)), lambda g: (g.breathe(510, 600, 130, 110, 2), g.breathe(870, 600, 130, 110, 2, .3, 2))))
at(wt("b9", "O", 2.4, 1) - .1, K_("t3", (672, 360, 1.12), (672, 330, 1.30), lambda g: (g.flick(200, 640, 420), g.flies(6)), lambda g: g.breathe(672, 640, 260, 110, 2)))
at(a("b10") - .3, K_("baia", (672, 430, 1.35), (672, 370, 1.08), lambda g: (g.stars(380, 110), g.flick(685, 596, 90)), lambda g: g.water(408, 520, 1.4)))
at(wt("b10", "E", 4.8, 1) - .1, K_("orla", (672, 400, 1.06), (780, 370, 1.28), lambda g: (g.stars(400, 90), pball(g, g.t, [(0, 1180, 440, .8, 0), (.8, 1165, 425, 2.5, 1), (6, 930, 290, 10, 1)], BLU, 455, 20), orl(g)), orw))
def solda(g): f = .8 + .35 * math.sin(g.T * 41) * math.sin(g.T * 17); g.stars(250, 40); x, y = 860, 210; g.ball(x, y, 17 * (.95 + .1 * f), BLU, f, flare=1.6); g.reflect(x, 412, 50, BLU, .8 * f); [g._spark(x + math.cos(j * 2.4 + g.T * 2) * (20 + (g.T * 90 + j * 37) % 90), y + math.sin(j * 2.4 + g.T * 2) * (20 + (g.T * 90 + j * 37) % 90), 1.6, (200, 230, 255), .8 * f) for j in range(14)]
at(wt("b10", "Azul", 7.0) - .1, K_("baia", (800, 270, 1.6), (840, 240, 1.9), solda, lambda g: g.water(408, 520, 1.4)))
bl_l = lambda s=1.0: (lambda g: g.light(200, 150, 700, (.05, .18, .40), s * (.85 + .15 * math.sin(g.T * 30))))
at(a("b11") - .1, K_("homens", (520, 350, 1.55), (560, 340, 1.42), lambda g: (bl_l()(g), g.flies(4, .3)), lambda g: g.breathe(510, 600, 130, 110, 2), face=lambda g, n: dict(m=0)))
at(wt("b11", "E", 3.6, 1) - .1 if wt("b11", "E", 3.6, 1) > a("b11") + 2 else a("b11") + 4.0, K_("capceu", (690, 384, 1.08), (690, 320, 1.30), bl_l(1.2), lambda g: g.breathe(690, 650, 250, 110, 2.4), face=lambda g, n: dict(m=-.3, blink=None)))
at(a("PEDIU"), K_("ombro", (640, 380, 1.06), (560, 330, 1.30), lambda g: (g.stars(360, 60), g.ball(520, 185, 15, BLU, 1, flare=1.3), g.reflect(520, 392, 46, BLU, .8, 640)), omw, par=1.6))
at(a("b12") - .05, K_("baia", (860, 230, 2.1), (860, 230, 2.2), lambda g: (g.stars(300, 50), g.ball(860, 210, 15, BLU, 1, flare=.8), g.reflect(860, 412, 50, BLU, .8)), lambda g: g.water(408, 520, 1.4), hand=.2))
at(wt("b12", "Fez", 1.7) - .1, K_("orla", (700, 384, 1.08), (680, 370, 1.16), lambda g: (g.stars(400, 60), pball(g, g.t, [(0, 980, 230, 10, 1), (.8, 1180, 110, 11, 1), (1.6, 760, 170, 17, 1)], BLU, 455), orl(g)), orw))
at(wt("b12", "E", 3.0, 1) - .1, K_("olhos", (691, 330, 1.15), (691, 310, 1.45), lambda g: (g.light(500, 300, 600, (.1, .35, .8), .5 + g.u), g.glow(540, 300, 26, (200, 230, 255), .5 * g.u), g.glow(858, 300, 26, (200, 230, 255), .5 * g.u)), None, face=lambda g, n: dict(blink=0, m=0, px=0), shake=1.2))
at(a("VEIO"), K_("ombro", (600, 350, 1.12), (560, 320, 1.30), lambda g: (g.stars(360, 50), (lambda p: (g.ball(lerp(420, 520, p), lerp(150, 260, p), 15 + 330 * p ** 3, BLU, 1, flare=1.2), g.reflect(460, 392, 60 + 200 * p, BLU, .9, 640)))(cl(g.t / 1.9)), g.flash((190, 220, 255), ss(1.7, 1.95, g.t) * (1 - ss(2.15, 2.6, g.t)))), omw, shake=lambda g: 3 * g.u, par=1.5))
def circ(sp=2.4, R=520): return lambda g: (lambda th: (lambda x, y, d: (g.stars(300, 40), g.ball(x, y, 9 + 9 * d, BLU, 1, trail=[(672 + R * math.cos(th - .07 * i), 150 + 75 * math.sin(th - .07 * i)) for i in range(1, 8)], lit=1.4), g.fog(600, .2, (60, 90, 140))))(672 + R * math.cos(th), 150 + 75 * math.sin(th), .5 + .5 * math.sin(th)))(g.t * sp + 3.6)
at(a("b13"), K_("volta", (672, 384, 1.05), (672, 360, 1.18), circ(), lambda g: [g.breathe(x, 600, 90, 120, 2.2, .8, x) for x in (407, 670, 890)], face=lambda g, n: dict(px=math.cos(g.t * 2.4 + 3.6), blink=0), par=1.4))
def gira(g):
    th = g.t * 2.6 + .6; x, y = 670 + 330 * math.cos(th), 440 + 200 * math.sin(th); g.dimall(.8); g.light(x, y, 210, (.35, .8, 1.6), 1.3); g.glow(x, y, 230, BLU, .45); [g.glow(670 + 330 * math.cos(th - .1 * i), 440 + 200 * math.sin(th - .1 * i), 170 - 14 * i, BLU, .16 * (1 - i / 8)) for i in range(1, 8)]; g.flick(670, 540, 170); g.dust(24, (150, 200, 255), .3)
at(a("b13") + 1.05, K_("aerea", (672, 420, 1.10), (670, 440, 1.30), gira, lambda g: g.water(0, 300, 1.4, False)))
at(wt("b13", "Como", 2.6) - .1, K_("volta", (670, 260, 1.9), (670, 240, 2.2), circ(3.0, 290), lambda g: g.breathe(670, 560, 120, 140, 2.2, .8), face=lambda g, n: dict(px=math.cos(g.t * 3 + 3.6), blink=0)))
at(a("SOME") - .5, K_("orla", (680, 390, 1.12), (700, 384, 1.06), lambda g: (g.stars(400, 80), pball(g, g.t, [(0, 860, 190, 15, 1), (.5, 960, 260, 10, 1), (1.4, 1210, 440, 1.5, 1), (1.7, 1240, 446, .4, 0)], BLU, 455), orl(g)), orw))
at(a("b14") - .1, K_("capceu", (690, 340, 1.20), (690, 320, 1.38), bl_l(.5), lambda g: g.breathe(690, 650, 250, 110, 2.6, .6), face=spk("b14", 1.1, -.2)))
# ============ ATO 3
at(a("PRAIA") - .5, K_("vazia", (572, 384, 1.05), (572, 370, 1.15), lambda g: (night(g), g.dimall(.8)), None)) if False else at(a("PRAIA") - .5, K_("orla", (600, 420, 1.30), (680, 390, 1.10), lambda g: (g.stars(400, 90), orl(g), g.fog(560, .25)), orw))
cx_w = lambda g: (g.water(260, 420, 1.2), [g.sway(x, 420, 90, 110, 1.8, 1.6, .7, i) for i, x in enumerate((340, 620, 910))])
at(a("d1") - .05, K_("caixas", (672, 400, 1.08), (620, 400, 1.25), lambda g: (g.flick(544, 584, 330), g.stars(180, 40)), cx_w))
at(wt("d1", "As", 3.4) - .1, K_("caixas", (430, 520, 1.9), (480, 520, 2.05), lambda g: g.flick(544, 584, 330), cx_w))
at(a("d2") - .1, K_("soldado", (672, 384, 1.12), (650, 340, 1.42), lambda g: (g.L.__imul__(np.array((.62, .72, 1.0), np.float32)), g.stars(200, 20)), lambda g: g.breathe(640, 640, 240, 110, 2.6, .8), face=lambda g, n: dict(blink=0, py=.6 * ss(.5, 1.5, g.t), m=.25 * abs(math.sin(g.T * 8)) if g.T > wt("d2", "olha", 2.6) - .1 else -.5)))
dis_w = lambda g: (g.move(669, 235, 430, 160, 3 * wob(g.T, 1, .5), 4 * wob(g.T, 2, .5)), g.water(560, 640, 1.4))
def disco_fx(p, dim=1.0): return lambda g: (lambda q: (g.L.__imul__(np.float32((.72 + .36 * q) if not callable(dim) else dim(g))), g.beam(689, 400, 689, 640, 60, 200, AMB, .75 * q, 1, core=.4), g.glow(689, 395, 260, AMB, .55 * q, 90), g.light(689, 640, 520, (.6, .38, .12), q), g.fog(520, .3, (60, 80, 85)), g.dust(30)))(p(g))
at(a("OLHA"), K_("disco", (672, 610, 1.75), (672, 250, 1.12), disco_fx(lambda g: .05), dis_w, ease=1, par=1.8))
at(a("d3") - .05, K_("disco", (672, 384, 1.06), (672, 360, 1.18), disco_fx(lambda g: .10 + .05 * math.sin(g.T * 2)), dis_w, par=1.6))
at(wt("d3", "Uns", 3.6) - .1, K_("ventre", (420, 384, 1.5), (900, 384, 1.5), lambda g: (g.dimall(.85), g.fog(0, .16, (40, 50, 50), y1=10)), lambda g: g.rot(673, 387, 620, .05 * math.sin(g.T * .5)), ease=1))
at(a("d4") - .1, K_("ambar", (672, 340, 1.30), (672, 320, 1.42), lambda g: (g.dimall(.72), g.stars(300, 20)), lambda g: (g.water(460, 560), [g.breathe(x, 380, 90, 120, 2, .8, x) for x in (430, 670, 890)]), shake=.5))
at(wt("d4", "Um", 2.6) - .1, K_("ventre", (673, 387, 1.15), (673, 387, 1.45), lambda g: (g.dimall(.88), g.glow(673, 387, 140, AMB, .25 + .1 * math.sin(g.T * 40))), lambda g: g.rot(673, 387, 620, .25 * g.u), shake=1.0))
def ventre_up(g): p = ss(0, g.d * .85, g.t); g.dimall(.6 + .5 * p); g.ball(673, 387, 6 + 34 * p, AMB, .5 + .5 * p, flare=1.2 * p); [g.beam(673, 387, 673 + 700 * math.cos(i * .785 + g.T * .15), 387 + 700 * math.sin(i * .785 + g.T * .15), 6, 70, AMB, .30 * p, 1) for i in range(8)]
at(a("d5") - .1, K_("ventre", (673, 387, 1.3), (673, 387, 1.75), ventre_up, lambda g: g.rot(673, 387, 620, .3 * g.u), shake=lambda g: .5 + 1.5 * g.u))
at(wt("d5", "E", 5.2, 1) - .1, K_("ambar", (672, 340, 1.35), (672, 384, 1.05), lambda g: (g.beam(665, -40, 665, 720, 90, 330, AMB, .30 * ss(0, .6, g.t), 1, core=.12), g.flash((255, 215, 150), .6 * (1 - ease(g.t / .6))), g.dust(50, (255, 220, 160), .4)), lambda g: (g.water(460, 560), [g.breathe(x, 380, 90, 120, 2, .8, x) for x in (430, 670, 890)])))
_on = [wt("d6", "Acendia", .2), wt("d6", "apagava", 1.4), wt("d6", "Acendia", 2.4, 2), wt("d6", "apagava", 3.6, 2)]
def pul(T):   # acende/apaga junto com a palavra; depois segue o ciclo de ~2 s que ele contou
    if T < _on[0]: return .9
    if T < _on[1]: return ss(0, .35, T - _on[0])
    if T < _on[2]: return 1 - ss(0, .35, T - _on[1])
    if T < _on[3]: return ss(0, .35, T - _on[2])
    u = (T - _on[3]) % 2.0; return 1 - ss(0, .35, u) if u < 1.0 else ss(0, .35, u - 1.0)
at(a("d6") - .1, K_("disco", (672, 384, 1.05), (672, 360, 1.15), disco_fx(lambda g: pul(g.T)), dis_w))
at(_on[2] - .5, K_("ambar", (672, 330, 1.45), (672, 320, 1.6), lambda g: (g.dimall(.42 + .75 * pul(g.T)), g.beam(665, -40, 665, 720, 90, 330, AMB, .28 * pul(g.T), 1, core=.12), g.dust(40, (255, 220, 160), .4)), lambda g: [g.breathe(x, 380, 90, 120, 2, .8, x) for x in (430, 670, 890)]))
at(wt("d6", "E", 5.0, 3) - .1 if wt("d6", "E", 5.0, 3) > a("d6") + 4 else a("d6") + 5.4, K_("soldado", (650, 360, 1.25), (650, 340, 1.45), lambda g: g.dimall(.42 + .7 * pul(g.T)), lambda g: g.breathe(640, 640, 240, 110, 2.6, .9), face=trem(.1, blink=0, py=.6)))
at(b("d6") - 2.2, K_("olhos", (691, 384, 1.06), (691, 350, 1.25), lambda g: (g.L.__imul__(np.array((1.05, .72, .42), np.float32) * (.35 + .75 * pul(g.T))), g.dust(30, (255, 215, 150), .35)), None, face=lambda g, n: dict(blink=0, m=0, py=.7), shake=.5))
def apaga(g): q = 1 - ss(1.9, 2.15, g.t); f = pul(g.T) * q + (1.6 * ss(1.5, 1.85, g.t) * q); disco_fx(lambda g: f)(g); g.flash((255, 215, 150), .85 * ss(1.65, 1.85, g.t) * q); g.L *= max(.0, q) if g.t > 1.9 else 1
at(a("PULSA"), K_("disco", (672, 384, 1.08), (672, 340, 1.30), apaga, dis_w, shake=lambda g: 2 * ss(1, 1.8, g.t)))
at(a("PULSA") + 2.35, K_("aerea", (672, 440, 1.35), (672, 410, 1.08), lambda g: (g.L.__imul__(np.float32(ss(0, .8, g.t))), g.flick(670, 540, 170, g=float(ss(0, .8, g.t)))), lambda g: g.water(0, 300, 1.4, False)))
liv = lambda g: (g.flick(1120, 338, 420, (.22, .14, .05), .8), g.dust(18, (255, 225, 170), .18))
at(a("d7") - .15, K_("velho", (690, 384, 1.06), (680, 350, 1.22), liv, lambda g: g.breathe(680, 640, 260, 110, 2)))
at(wt("d7", "E", 2.8, 1) - .1, K_("caixas", (430, 500, 1.55), (500, 500, 1.75), lambda g: (g.flick(544, 584, 330), g.stars(180, 20)), cx_w))
# ============ ATO 4
at(a("DEZ") - .5, K_("fuga", (700, 330, 1.35), (640, 360, 1.15), lambda g: g.fog(200, .6, (110, 140, 140), 1.6), lambda g: (g.water(560, 768, 2.0, False), g.rot(560, 600, 420, .02 * math.sin(g.T * 1.2))))) if False else at(a("DEZ") - .5, K_("sala", (300, 380, 1.55), (420, 380, 1.4), blind, lambda g: g.breathe(400, 460, 120, 90, 2)))
at(wt("e1", "Com", 2.6) - .1, K_("entrega", (672, 420, 1.12), (640, 430, 1.40), lambda g: (g.flick(612, 238, 420, (.28, .2, .08)), g.dust(26, (255, 230, 180), .22)), None, par=1.6))
at(wt("e1", "E", 7.0, 2) - .1 if wt("e1", "E", 7.0, 2) > a("e1") + 5 else a("e1") + 6.4, K_("carimbo", (640, 400, 1.15), (620, 420, 1.45), lambda g: (g.dust(20, (255, 230, 180), .2),), lambda g: (lambda q: g.move(760, 330, 300, 230, -10 * q, -46 * q))(1 - ss(.8, .92, g.t)), shake=lambda g: 5 * max(0, 1 - abs(g.t - .98) / .16)))
at(a("e2") - .2, K_("velho", (680, 340, 1.35), (680, 330, 1.50), liv, None, face=spk("e2", .8)))
at(a("e3") - .15, K_("jornal", (600, 430, 1.12), (560, 420, 1.42), lambda g: (g.smoke(1108, 320, 60, 260, .35, (150, 160, 150)), g.dust(20, (230, 240, 230), .18)), None, par=1.5))
at(wt("e3", "E", 5.0, 2) - .1 if wt("e3", "E", 5.0, 2) > a("e3") + 4 else a("e3") + 5.8, K_("medicos", (672, 384, 1.08), (700, 370, 1.30), lambda g: (g.light(645, 40, 500, (.15, .18, .17), .7 + .3 * (math.sin(g.T * 29) > -.8)), g.flick(1130, 290, 200)), lambda g: (g.sway(920, 330, 130, 160, 2.4, 1.2, 2.6), g.sway(290, 440, 60, 30, 4, 1, 3), g.sway(500, 440, 60, 30, 4, 1, 2.7))))
at(a("e3b") - .1, K_("recusa", (672, 384, 1.06), (675, 340, 1.30), lambda g: g.dust(16, (240, 240, 210), .18), lambda g: (g.breathe(400, 420, 150, 200, 1.8), g.breathe(960, 420, 150, 200, 1.8, .3, 2))))
at(wt("e3b", "Ela", 4.4) - .15, K_("recusa", (677, 270, 2.2), (677, 262, 2.45), lambda g: g.dust(10), None, face=dict(px=0)))
at(a("e4") - .1, K_("rua", (640, 420, 1.30), (640, 390, 1.10), both(night, lamp(475, 370, 160)), lambda g: palms(g, (150, 100, 220), (1230, 130, 220))))
at(wt("e4", "gente", 3.2) - .1, K_("cochicho", (860, 370, 1.75), (830, 370, 1.6), lambda g: g.flick(673, 520, 330, (.5, .28, .08)), None))
at(wt("e4", "Ate", 6.0) - .1, K_("examina", (760, 370, 1.40), (820, 360, 1.55), lambda g: (g.flick(72, 133, 420, (.18, .15, .05)), g.dust(20)), lambda g: g.breathe(900, 520, 170, 90, 2, .5)))
at(wt("e4", "Anos", 11.0) - .1, K_("posto", (900, 420, 1.35), (860, 420, 1.55), lambda g: (g.light(1023, 200, 260, (.15, .22, .2), .8 + .2 * (math.sin(g.T * 33) > -.6)), g.fog(560, .3)), lambda g: [g.breathe(x, 460, 45, 60, 1.6, .4, x) for x in (770, 860, 940, 1040)]))
at(a("e5") - .1, K_("olhos", (691, 400, 1.06), (691, 340, 1.28), lambda g: (g.light(500, 300, 600, (.03, .12, .25), .6 + .3 * math.sin(g.T * 1.6)),), None, face=lambda g, n: dict(m=0)))
at(a("e6") - .1, K_("velho2", (672, 384, 1.08), (560, 360, 1.32), lambda g: (g.flick(673, 254, 420, (.2, .13, .05), .8), g.dust(20, (255, 225, 170), .18)), lambda g: (g.breathe(450, 420, 110, 100, 2), g.sway(560, 440, 60, 50, 3, 3, 1.2), g.breathe(880, 460, 90, 90, 1.6, .3, 1), g.breathe(1100, 470, 90, 90, 1.6, .3, 3))))
at(wt("e6", "Poucos", 7.2) - .1, K_("velho", (690, 370, 1.18), (690, 384, 1.06), lambda g: (liv(g), g.L.__imul__(np.float32(1 - .65 * ss(1.5, g.d, g.t)))), lambda g: g.breathe(680, 640, 260, 110, 2)))
arq = lambda g: (g.flick(673, 181, 330, (.2, .14, .05)), g.beam(673, 190, 673, 768, 40, 240, (255, 215, 150), .22, 1), g.dust(60, (255, 230, 180), .3))
at(a("e7") - .1, K_("arquivo", (672, 384, 1.06), (672, 400, 1.50), arq, None, par=2.2))
at(wt("e7", "Cento", 3.2) - .1, K_("registro", (752, 400, 1.15), (752, 350, 1.42), lambda g: (g.flick(200, 30, 700, (.28, .22, .12)), g.dust(16)), None))
at(a("e8") - .1, K_("pasta", (677, 384, 1.30), (677, 370, 1.12), lambda g: (g.flick(160, 90, 700, (.28, .22, .12)), g.dust(20, (255, 235, 190), .2)), None))
at(wt("e8", "Mas", 6.0) - .1, K_("gaveta", (640, 400, 1.12), (560, 420, 1.40), lambda g: g.dust(26, (230, 240, 220), .22), lambda g: g.sway(850, 330, 260, 160, 6, 2, .6), par=1.4))
at(a("e9") - .1, K_("registro", (752, 384, 1.35), (752, 330, 1.75), lambda g: (g.dimall(.42), g.flick(752, 330, 380, (.35, .28, .14)), g.dust(20)), None))
at(a("DATA") - .2, K_("pasta", (300, 560, 1.9), (300, 560, 2.2), lambda g: (g.dimall(.7), g.glow(285, 590, 70, (220, 230, 255), .3 + .25 * math.sin(g.T * 4)), g.dust(16)), None))
vz = lambda g: (g.stars(200, 30), g.flick(1205, 430, 150), g.fog(480, .5, (60, 85, 95)), g.flies(6, .6))
at(a("e10") - .1, K_("vazia", (640, 420, 1.06), (600, 380, 1.22), vz, lambda g: palms(g, (180, 120, 200), (1120, 90, 160)), par=1.5))
def volta_fx(g):
    vz(g); t = g.t; p = cl((t - 2.6) / 1.9)
    if t > 0: x, y, r, al = path(t, [(0, 575, 285, .5, 0), (.9, 575, 280, 2.2, 1), (2.6, 590, 220, 6, 1), (9, 590, 220, 6, 1)]); y = lerp(y, 330, p); r = r + 420 * p ** 3; g.ball(x, y, r, GRN, al, flare=1.2, lit=1.2); g.beam(x, y, x, 700, 6, 70, GRN, .7 * ss(1.8, 2.5, t) * (1 - p), 1); g.flash((225, 255, 240), ss(.82, .98, p)); g.L *= 1; k = float(ss(4.62, 4.7, t)); g.L *= 1 - k; g.A *= 1 - k; g.post = [(x_, y_, r_, a_ * (1 - k)) for x_, y_, r_, a_ in g.post] if k < 1 else []
at(a("VOLTA") - .9, K_("vazia", (580, 360, 1.35), (585, 330, 1.75), lambda g: (setattr(g, "t", g.t - .9), volta_fx(g)), lambda g: palms(g, (180, 120, 200), (1120, 90, 160)), shake=lambda g: 3 * ss(3.6, 5.3, g.t)))
at(a("REAL"), K_("arquivo", (672, 420, 1.45), (672, 384, 1.10), lambda g: (arq(g), g.L.__imul__(np.float32(ss(0, .8, g.t)))), None, par=2))
at(wt("r1", "e", 4.2, 2) - .1 if wt("r1", "e", 4.2, 2) > a("r1") + 2.5 else a("r1") + 3.6, K_("velho2", (560, 370, 1.5), (520, 340, 1.65), lambda g: (g.flick(673, 254, 420, (.2, .13, .05), .8), g.dust(20, (255, 225, 170), .18)), lambda g: (g.breathe(450, 420, 110, 100, 2), g.sway(560, 440, 60, 50, 3, 3, 1.2))))
at(wt("r1", "O", 6.8, 3) - .1 if wt("r1", "O", 6.8, 3) > a("r1") + 5 else a("r1") + 7.0, K_("telhas", (672, 400, 1.10), (680, 330, 1.25), lambda g: (night(g), pball(g, g.t, [(0, 880, 130, 5, 1), (4, 560, 150, 7, 1)], GRN)), lambda g: palms(g, (150, 120, 180), (1200, 120, 200))))
at(a("h1") - .1, K_("teto", (700, 384, 1.10), (705, 290, 1.60), lambda g: (g.dimall(.85), g.glow(705, 260, 120, GRN, .5 * g.u), g.ball(lerp(560, 720, g.u), lerp(170, 270, g.u), 7, GRN, ss(.8, 1.6, g.t), flare=.8), g.beam(715, 270, 700, 700, 10, 60, GRN, .8 * ss(2.6, 3.6, g.t), ss(2.6, 4.2, g.t)), g.dust(40, a=.3)), None))
at(a("END"), K_("heroi", (672, 400, 1.08), (672, 384, 1.14), lambda g: (g.dimall(.32), g.beam(725, 235, 725, 640, 55, 210, GRN, .22, 1, core=.2), g.fog(470, .4, (50, 90, 80)), g.dust(30)), lambda g: palms(g, (120, 200, 200), (1230, 180, 200)), vig=.7))
SHOTS.sort(key=lambda x: x[0]); ST = [x[0] for x in SHOTS]
# ============ textos (um por vez)
TXTS = [(1.0, 5.2, "COLARES, PARÁ · 1977", 960, 110, 64, WHITE), (a("a6"), wt("a6", "Numa", 3.3) - .2, "14 DE OUTUBRO · 3 DA MANHÃ", 960, 110, 60, WHITE), (wt("b3", "Operacao", 2.4) - .05, wt("b3", "Prato", 4, 2) - .25, "OPERAÇÃO PRATO", 960, 330, 104, (170, 24, 24)),
        (wt("b7b", "Luzes", 3.6), b("b7b") + .3, "23/10 · 00:30 ATÉ 02:35", 960, 110, 60, WHITE), (a("b10"), wt("b10", "E", 4.8, 1) - .2, "BAÍA DO SOL · NOVEMBRO DE 1977", 960, 110, 60, WHITE), (a("DEZ"), a("e1") + 1.6, "DEZEMBRO DE 1977", 960, 110, 60, WHITE),
        (wt("e3", "ilusao", 2.0) - .05, wt("e3", "E", 5, 2) - .3 if wt("e3", "E", 5, 2) > a("e3") + 4 else a("e3") + 5.5, "“ILUSÃO DE ÓTICA”", 960, 130, 84, YEL), (wt("e6", "Em", 1.9), wt("e6", "Em", 1.9) + 3.4, "1997", 960, 110, 72, WHITE), (wt("e7", "Cento", 3.2), b("e7") + .3, "130 REGISTROS", 960, 110, 72, WHITE),
        (wt("e9", "novembro", 1.4) - .05, a("DATA") + 1.9, "ÚLTIMO REGISTRO: NOVEMBRO DE 1978", 960, 120, 76, YEL), (a("REAL") + .5, wt("r1", "e", 4.2, 2) - .3 if wt("r1", "e", 4.2, 2) > a("r1") + 2.5 else a("r1") + 3.4, "O CASO É REAL", 960, 120, 84, YEL)]
def overlay(im, T):
    tt0, te = a("TITLE"), a("END")
    if tt0 + .5 < T < b("TITLE"): u = T - tt0 - .5; al = cl((b("TITLE") - T) / .4); tx(im, "A LUZ VAMPIRA", 230, 960, 470, WHITE, 14, a=cl(u / .25) * al, sc=.92 + .08 * back(u / .4) + .012 * u); tx(im, "O CASO REAL QUE A FORÇA AÉREA INVESTIGOU", 62, 960, 660, YEL, 7, a=cl((u - .9) / .3) * al)
    for t0, t1, s, x, y, z, c in TXTS:
        if t0 <= T < t1: ink = c[0] == 170; tx(im, s, z, x, y, c, 0 if ink else 7, a=min(1, (T - t0) / .2) * cl((t1 - T) / .2), sc=1 + (.25 * (1 - ease((T - t0) / .18)) if ink else 0))
    if T >= te:
        u = T - te; tx(im, "VOCÊ DORMIRIA EM COLARES?", 128, 960, 250, WHITE, 10, a=cl(u / .3), sc=.9 + .1 * back(u / .35)); tx(im, "A) DORMIRIA       B) NEM DE DIA", 76, 960, 400, YEL, 8, a=cl((u - .8) / .3))
        for i, l in enumerate(CREDITS): tx(im, l, 27, 960, 940 + i * 40, (215, 225, 220), 3, "inter", a=cl((u - 1.2) / .4), maxw=1800)
CREDITS = ["Fontes: registros da Operação Prato (Arquivo Nacional), entrevista do cap. Uyrangê Hollanda (1997) e imprensa do Pará", "Narração, vozes e imagens geradas por IA · as cenas são ilustrações, não registros reais", "Música: Kevin MacLeod (incompetech.com), CC BY 4.0: Dark Times, Darkest Child, Ghost Story, Interloper, Lightless Dawn, Dark Fog"]
def frame(T, n=None):
    i = max(j for j, t in enumerate(ST) if t <= T + 1e-6); t0 = ST[i]; t1 = ST[i + 1] if i + 1 < len(ST) else TOTAL; g = G(SHOTS[i][1], T - t0, t1 - t0, T); im = g.out(); overlay(im, T)
    if T < a("END") and not (a("TITLE") < T < b("TITLE")): caption(im, CHUNKS, T, LABEL.get(next((SPK[c[0]["k"]] for c in CHUNKS if c[0]["t0"] - .05 <= T < c[-1]["t1"] + .25), "N"), YEL))
    return im
def rng_render(f0, f1, out):
    p = subprocess.Popen(f"ffmpeg -nostdin -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 30 -i - -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p -g 60 {out}.part.mp4".replace("-nostdin ", "").split(), stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.rename(out + ".part.mp4", out); print("ok", out, flush=True)
def sheet(ts, out, c=6, w=384):
    H = w * 9 // 16; R = np.zeros((math.ceil(len(ts) / c) * H, c * w, 3), np.uint8)
    for i, t in enumerate(ts): im = cv2.resize(frame(t), (w, H), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{t:.1f} {SHOTS[max(j for j, q in enumerate(ST) if q <= t + 1e-6)][1]['k']}", (4, 14), 0, .45, (255, 255, 0), 1); y, x = divmod(i, c); R[y * H:(y + 1) * H, x * w:(x + 1) * w] = im
    cv2.imwrite(out, R[:, :, ::-1], [1, 88])
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "cuts": print(len(ST), [(round(q - p, 1), SHOTS[i][1]["k"]) for i, (p, q) in enumerate(zip(ST, ST[1:] + [TOTAL])) if q - p < 1.0 or q - p > 7.5]); json.dump(ST, open(D + "cuts.json", "w"))
    if m == "sheet":   # 2 quadros por tomada; argumentos: primeira última
        i0, i1 = int(sys.argv[2]), int(sys.argv[3]); E = ST + [TOTAL]; sheet([t for i in range(i0, min(i1, len(ST))) for t in (E[i] + .30 * (E[i + 1] - E[i]), E[i] + .82 * (E[i + 1] - E[i]))], sys.argv[4])
    if m == "prev":
        for t in sys.argv[3:]: cv2.imwrite(f"{sys.argv[2]}_{t}.jpg", frame(float(t))[:, :, ::-1], [1, 92])
    if m == "part":   # part i n : pedaços do filme, em segmentos de 20 s
        i, n = int(sys.argv[2]), int(sys.argv[3]); N = int(TOTAL * FPS); os.makedirs(D + "seg", exist_ok=True); S_ = [(q, min(N, q + 600)) for q in range(0, N, 600)]
        for j, (x, y) in enumerate(S_):
            if j % n == i and not os.path.exists(D + f"seg/{j:03d}.mp4"): rng_render(x, y, D + f"seg/{j:03d}.mp4")
