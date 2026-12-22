"""Colares v2 — atores com esqueleto, luz com lógica, uma linha só. python3 film.py cuts | sheet i j out | prev | part i n"""
import sys, subprocess
from pe import *
from elenco import *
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
def olho_fx(g): f = .8 + .2 * math.sin(g.T * 9); g.dimall(.75); g.light(672, 330, 420, (.35, .75, .55), f); g.dust(26, a=.3)
def ventre_up(g): p = ss(0, g.d * .85, g.t); g.dimall(.6 + .5 * p); g.ball(673, 387, 6 + 34 * p, AMB, .5 + .5 * p, flare=1.2 * p); [g.beam(673, 387, 673 + 700 * math.cos(i * .785 + g.T * .15), 387 + 700 * math.sin(i * .785 + g.T * .15), 6, 70, AMB, .30 * p, 1) for i in range(8)]
def solda(g): f = .8 + .35 * math.sin(g.T * 41) * math.sin(g.T * 17); g.stars(250, 40); x, y = 860, 210; g.ball(x, y, 17 * (.95 + .1 * f), BLU, f, flare=1.6); g.reflect(x, 412, 50, BLU, .8 * f); [g._spark(x + math.cos(j * 2.4 + g.T * 2) * (20 + (g.T * 90 + j * 37) % 90), y + math.sin(j * 2.4 + g.T * 2) * (20 + (g.T * 90 + j * 37) % 90), 1.6, (200, 230, 255), .8 * f) for j in range(14)]

lerp = lambda p, q, u: p + (q - p) * u
def lamp(x, y, r=300, g_=1.0, col=(.45, .28, .10)): return lambda g: (g.flick(x, y, r, col, g_), g.dust(20, (255, 220, 160), .16))
def both(*F): return lambda g: [f(g) for f in F if f]
def night(g): g.stars(300); g.fog(430, .32); g.flies(8)
SHOTS = []
def at(t, sh): SHOTS.append((t, sh))
# ============ ATORES
NOI, FRIO, LAMP, SOL, FOGO = (.40, .48, .66), (.50, .60, .78), (.80, .70, .56), (.98, .92, .78), (.86, .62, .44)
def mix(a, b, u): return tuple(p + (q - p) * u for p, q in zip(a, b))
def kf(t, ks):
    """curva por poses-chave (t, valor ou tupla), com suavização"""
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1: u = ease((t - t0) / max(.01, t1 - t0)); return mix(v0, v1, u) if isinstance(v0, tuple) else v0 + (v1 - v0) * u
    return ks[-1][1]
GEST = [(12, 8, 0), (26, 34, 0), (15, -74, 0), (34, 40, 0), (12, 14, 0), (18, -88, 0), (30, 30, 0), (14, -52, 0)]
def gest(T, s, amp=1.0, per=1.15):
    """fala com as mãos: muda de gesto a cada ~1,2 s, com antecipação e parada suave"""
    x = T / per + s * 1.7; i = math.floor(x); u = ease((x - i) / .42); a, b = GEST[(i * 5 + int(s * 3)) % 8], GEST[((i + 1) * 5 + int(s * 3)) % 8]; b0 = GEST[0]; q = mix(a, b, u); w = math.sin(T * 5.3 + s) * 1.6; return tuple(z + (p - z) * amp + w for z, p in zip(b0, q))
def F_(g, n, x, y, h, arm1=None, arm2=None, tone=NOI, rim=None, s=0, flip=1, head=0, sh=.55, clip=None, hip=None, lean=0, nod=0, order=None):
    """ator de frente/costas parado, sempre vivo"""
    A = E_(n); T = g.T + s * 3.1; w = wob(T, s, .22); br = 5 * math.sin(T * 1.9 + s); hp = 26 * w if hip is None else hip; a1 = arm1 or (11 + 1.5 * math.sin(T * 1.9 + s), 9, 4); a2 = arm2 or (11 + 1.5 * math.sin(T * 1.9 + s + .4), 9, 4)
    if sh: g.shadow(x, y - 2, h * .20, h * .045, sh)
    g.actor(A.sh, A.pose(a1, a2, hip=hp, lean=lean + 1.2 * w, head=head + 3 * wob(T, s + 2, .3), breath=br, nod=nod), x, y, h, flip, (0, 0), tone, rim, clip=clip, order=order)
def L_(g, n, x, y, h, d=1, arm=None, arm2=None, tone=NOI, rim=None, s=0, head=0, lean=2.5, crouch=0, sh=.55, ph=0, amt=0, clip=None):
    A = E_(n); T = g.T + s * 3.1; br = 5 * math.sin(T * 1.9 + s) * (1 - amt)
    if sh: g.shadow(x, y - 2, h * .20, h * .045, sh)
    g.actor(A.sh, A.pose(ph, amt, lean + wob(T, s, .25) * 1.2, arm, arm2, head + 2.5 * wob(T, s + 2, .3), br, crouch), x, y, h, d, (0, 0), tone, rim, clip=clip)
def anda(g, n, x0, x1, y, h, t0=0.0, cad=.92, **k):
    """anda de x0 a x1 sem patinar: a fase do passo vem da distância. devolve quanto tempo faz que parou (<0 = ainda andando)"""
    A = E_(n); sc = h / A.sh.H; st = A.passo() * sc; v = st * cad; D_ = abs(x1 - x0); d = 1 if x1 > x0 else -1; t = g.t - t0; r = .30; tt = D_ / v + r
    def pos(t): t = max(0, min(tt, t)); return v * (t * t / 2 / r if t < r else t - r / 2 if t < tt - r else tt - r - (tt - t) ** 2 / 2 / r) if tt > 2 * r else D_ * ease(t / tt)
    q = pos(t); amt = min(ease(t / r), ease((tt - t) / r)) if 0 < t < tt else 0; L_(g, n, x0 + d * q, y, h, d, ph=q / st + .12, amt=amt, **k); return t - tt
def recua(g, n, x0, dx, y, h, d, t0, dur, **k):
    """passo pra trás (susto)"""
    A = E_(n); st = A.passo() * h / A.sh.H; u = ease((g.t - t0) / dur); q = dx * u; amt = math.sin(math.pi * cl((g.t - t0) / dur)) ** .5 * .8; L_(g, n, x0 - d * q, y, h, d, ph=.5 - q / st, amt=amt, **k)
def Am(*a): return (*a, 1)
rimB, rimG, rimA, rimF, rimS = ((90, 160, 255), 3, -3), ((120, 255, 170), 0, -4), ((255, 190, 90), 0, -4), ((255, 140, 50), 3, 0), ((255, 210, 130), -3, -2)
def night2(a_=.0): return lambda g: (g.stars(330, 60), g.fog(560, a_) if a_ else None)
AC = dict(par=.35, face=None)
def Q(k, A, B=None, act=None, fx=None, w=None, **o): return K_(k, A, B, fx, w, **{**AC, "act": act, **o})
# ============ CENÁRIOS: pontos fixos (o buraco da telha é o mesmo por fora e por dentro)
FURO_F, FURO_D, PEITO = (652, 336), (684, 150), (610, 462)
RIM = np.array([(430, 380), (480, 446), (560, 506), (672, 536), (784, 512), (850, 452), (900, 380)], np.float32)
def rede_clip(g):   # a mulher só aparece acima da beirada da frente da rede
    y = np.interp(g.X[0], RIM[:, 0], RIM[:, 1]).astype(np.float32); return np.clip((y[None] + balanco(g)[1] - g.Y) / 3 + .5, 0, 1)
def balanco(g): return 5 * math.sin(g.T * .9), 1.5 * math.sin(g.T * 1.8)
@functools.lru_cache(None)
def mulher():
    s = Sheet("mulher_dorme", dict(a=(140, 420), b=(1290, 420)), {"corpo": (("a", "b"), (420, 420))}, ["corpo"]); s.H = 2688; return s
def rede_act(g):
    s = mulher(); dx, dy = balanco(g); br = 1.6 * math.sin(g.T * 1.5); J = s.J; P = {"a": (J["a"][0], J["a"][1] - br), "b": J["b"]}; g.actor(s, P, 662 + dx, 470 + dy, 440, 1, ((J["a"][0] + J["b"][0]) / 2, 520 * 2), (.50, .56, .70), clip=rede_clip(g))
def rede_w(g): dx, dy = balanco(g); g.move(666, 470, 240, 110, dx, dy)
def raio_dentro(g, p, al=1.0, tocou=False):
    """só existe do buraco pra baixo"""
    x0, y0 = FURO_D; dx, dy = balanco(g); x1, y1 = PEITO[0] + dx, PEITO[1] + dy; g.glow(x0, 95, 120, GRN, .55 * al, 70); g.light(x0, 190, 210, (.12, .30, .20), al)
    if p > 0: g.beam(x0, y0, x1, y1, 5, 13, GRN, 1.0 * al, p, core=.7, end=.15); q = min(1, p); g.light(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q, 190, (.10, .28, .18), al); g.light(x1, 690, 300, (.05, .14, .10), al * q, 60)
    if p >= .97: g.glow(x1, y1, 52, GRN, .50 * al); g.light(x1, y1, 330, (.12, .34, .22), al)
def dentro(p, al=lambda g: 1.0): return lambda g: (g.dimall(.62), g.flick(1030, 532, 170, (.35, .22, .08)), raio_dentro(g, p(g), al(g)), g.dust(50, a=.32))
def fora(ball, beam=None, lk=0):
    def f(g):
        g.stars(200, 60); g.dimall(.62); x, y, r, al = ball(g); g.ball(x, y, r, GRN, al, flare=.9, lit=.8); b_ = beam(g) if beam else 0; g.light(652, 300, 260, (.18, .42, .28), al * (.4 + .6 * ss(420, 80, abs(x - 652) + 0)))
        if b_: g.beam(x, y + r * .6, FURO_F[0], FURO_F[1], 7, 15, GRN, 1.0 * al, b_, core=.7, end=0)
        if b_ >= .98: k = ease((g.t - lk) / .6) * al; g.glow(652, 336, 46, GRN, .9 * k, 26); g.glow(606, 483, 62, GRN, .55 * k, 78); g.light(606, 600, 260, (.10, .30, .20), k, 60)   # a luz entrou: a janela acende por dentro
        g.fog(600, .25, (50, 90, 80))
    return f
palF = lambda g: palms(g, (110, 130, 230), (1240, 120, 230), amp=2.6)
# ============ ABERTURA — a praia
BX, BY = 860, 230
def azul(x=BX, y=BY, r=14, a_=1.0): return lambda g: (g.stars(330, 60), g.dimall(.80), g.ball(x, y, r, BLU, a_, flare=1.3), g.reflect(x, 585, 44, BLU, .8 * a_, 668), g.light(x, 700, 420, (.05, .14, .30), a_, 90))
def tres(g, tone=NOI, rim=rimB, k=None, h=350): k = k or {}; F_(g, "sol_c", 330, 716, h * .93, tone=tone, rim=rim, s=1, **k.get("a", {})); F_(g, "sol_c", 940, 720, h * .95, tone=mix(tone, (.3, .3, .3), .2), rim=rim, s=2, flip=-1, **k.get("b", {})); F_(g, "cap_c", 610, 748, h, tone=tone, rim=rim, s=0, **k.get("c", {}))
pvw = lambda g: (g.water(585, 655, 1.4, False), palms(g, (110, 130, 200), amp=2.4))
at(0, Q("praia_vazia", (640, 330, 1.05), (640, 470, 1.38), lambda g: F_(g, "cap_c", 560, 740, 350, rim=rimB), azul(), pvw, ease=1))
at(a("a2") - .1, Q("praia_vazia", (800, 360, 1.55), (840, 340, 1.75), lambda g: F_(g, "cap_c", 610, 770, 420, rim=rimB, head=-3), azul(), pvw))
at(wt("a2", "E", 3.2, 1) - .1 if wt("a2", "E", 3.2, 1) > a("a2") + 1 else a("a2") + 3.4, K_("capceu", (690, 384, 1.08), (690, 330, 1.32), lambda g: g.light(200, 150, 700, (.05, .18, .40), 1), lambda g: g.breathe(690, 650, 250, 110, 2.4), face=lambda g, n: dict(m=-.3)))
def vem(g):
    p = cl((g.t - .4) / 1.7); x, y, r = lerp(BX, 640, p), lerp(BY, 330, p ** 1.4), 14 + 330 * p ** 3.2; g.stars(330, 40); g.dimall(.8); g.ball(x, y, r, BLU, 1, flare=1.2, lit=1.3); g.reflect(x, 585, 44 + 160 * p, BLU, .9, 668); g.flash((200, 225, 255), ss(.90, 1, p) * (1 - ss(2.35, 2.75, g.t)))
at(a("a3") - .1, Q("praia_vazia", (640, 400, 1.12), (630, 430, 1.40), lambda g: recua(g, "cap", 600, 70, 745, 360, 1, 1.0, .8, tone=mix(FRIO, (1.2, 1.3, 1.5), ss(.8, 2.0, g.t)), rim=rimB, arm=(128, 34, 10, ease((g.t - 1.1) / .4)), lean=2 - 9 * ease((g.t - 1.1) / .5)), vem, pvw, shake=lambda g: 4 * ss(1.2, 2.0, g.t)))
at(a("JUMP") + .15, K_("olhos", (691, 370, 1.15), (691, 340, 1.55), lambda g: (g.light(500, 300, 600, (.1, .35, .8), 1.2), g.flash((200, 225, 255), 1 - ease(g.t / .5)), g.L.__imul__(np.float32(1 - ss(1.4, 1.75, g.t)))), None, face=lambda g, n: dict(blink=0, m=0, px=0), shake=3))
at(a("TITLE"), K_("t1", (672, 400, 1.05), (672, 370, 1.18), lambda g: (g.dimall(.35 + .55 * ss(.1, 1, g.t)), g.glow(672, 110, 330, GRN, .35, 150), g.fog(430, .4, (60, 110, 100)), g.dust(40)), lambda g: (g.water(520, 768, 2.2, False), g.rot(672, 110, 230, .10 * math.sin(g.T * .5)))))
at(a("b1") - .1, K_("ilha", (672, 420, 1.06), (640, 330, 1.30), lambda g: g.fog(120, .20, (150, 150, 130), y1=400), lambda g: (palms(g, (330, 100, 210), (60, 120, 180), (1180, 200, 220), amp=2.6), g.water(600, 768, 1.4, False)), vig=.45))
# ============ ATO 1 — a sala do coronel
desk = lambda g: np.clip((400 - g.Y) / 3 + .5, 0, 1) if True else None
def deskc(g): return np.where((g.X > 392) & (g.X < 1086), np.clip((404 - g.Y) / 3 + .5, 0, 1), 1.0).astype(np.float32)
slx = lambda g: (g.light(300, 200, 600, (.10, .08, .03)), g.dust(44, (255, 235, 190), .3))
def cor(g, **k): F_(g, "cor_f", 700, 706, 590, tone=(.74, .72, .62), rim=rimS, s=4, sh=0, clip=deskc(g), **k)
at(a("BEL"), Q("sala_vazia", (672, 384, 1.04), (600, 384, 1.14), lambda g: (cor(g, arm1=(16, 30, 0), arm2=(16, 30, 0)), anda(g, "cap", -120, 235, 752, 640, .2, tone=(.78, .74, .62), rim=rimS)), slx))
at(a("b2") + 2.6, Q("sala_vazia", (600, 320, 1.30), (620, 310, 1.42), lambda g: (cor(g, arm1=kf(g.t, [(0, (16, 30, 0)), (.6, (16, 30, 0)), (1.2, (38, 62, 0)), (3, (34, -63, 0))]), lean=2), L_(g, "cap", 235, 752, 640, tone=(.78, .74, .62), rim=rimS)), slx))
at(a("b3") - .2, K_("coronel", (672, 360, 1.15), (672, 340, 1.30), lambda g: (g.light(1050, 200, 500, (.10, .08, .03)), g.dust(40, (255, 235, 190), .28)), lambda g: g.breathe(672, 640, 260, 110, 2), face=spk("b3", .85)))
at(b("b3") + .25, K_("capdia", (672, 290, 1.35), (672, 280, 1.5), lambda g: g.dust(30, (255, 235, 190), .28), None, face=dict(per=1.3)))
at(a("b4") - .1, Q("sala_vazia", (600, 384, 1.10), (560, 384, 1.25), lambda g: (cor(g, arm1=gest(g.T, 1, .9), arm2=gest(g.T, 2.3, .9), lean=1), L_(g, "cap", 235, 752, 640, tone=(.78, .74, .62), rim=rimS, head=2 * math.sin(g.T * 1.3))), slx))
at(wt("b4", "A", 5.4, 1) - .1, K_("ilha", (640, 360, 1.25), (760, 330, 1.45), lambda g: g.fog(120, .20, (150, 150, 130), y1=400), lambda g: (palms(g, (330, 100, 210), (60, 120, 180), (1180, 200, 220), amp=2.6), g.water(600, 768, 1.4, False)), vig=.45))
at(a("b5") - .1, Q("casa_fora", (672, 420, 1.05), (660, 380, 1.25), None, fora(lambda g: path(g.t, [(0, 1180, 120, 5, 1), (4.0, 720, 110, 11, 1), (20, 705, 108, 11, 1)]), lambda g: ss(4.0, 5.0, g.t), 5.0), palF))
at(wt("b5", "O", 6.0, 2) - .1 if wt("b5", "O", 6.0, 2) > a("b5") + 4 else a("b5") + 6.2, K_("cochicho", (672, 420, 1.08), (672, 390, 1.25), lambda g: (g.flick(673, 520, 330, (.5, .28, .08)), g.fire(673, 535, 26, 90, 4)), None))
at(a("b5b") - .1, K_("fuga", (600, 420, 1.10), (560, 400, 1.30), lambda g: g.fog(250, .55, (110, 140, 140), 1.6), lambda g: (g.water(560, 768, 2.0, False), g.rot(560, 600, 420, .02 * math.sin(g.T * 1.2))), par=1.4))
at(a("b6") - .1, Q("sala_vazia", (470, 384, 1.25), (440, 370, 1.42), lambda g: (cor(g), L_(g, "cap", 250, 752, 640, tone=(.78, .74, .62), rim=rimS, arm=kf(g.t, [(0, Am(2, 10, 4)), (1.6, Am(2, 10, 4)), (2.2, Am(34, -66, 0)), (3.2, Am(26, -79, 0)), (4.2, Am(48, 52, 0)), (5.4, Am(30, -72, 0)), (6.6, Am(4, 14, 4)), (20, Am(4, 14, 4))]), head=kf(g.t, [(0, 0), (.5, -4), (1.0, 4), (1.5, -4), (2, 0), (9, 0)]))), slx))
at(wt("b6", "E", 6.8, 2) - .1 if wt("b6", "E", 6.8, 2) > a("b6") + 4 else a("b6") + 7.2, Q("sala_vazia", (672, 384, 1.04), (600, 384, 1.12), lambda g: (cor(g, arm2=kf(g.t, [(0, (14, 20, 4)), (.6, (14, 20, 4)), (1.2, (62, 20, 0)), (2.4, (58, 26, 0)), (3.2, (14, 20, 4)), (9, (14, 20, 4))])), L_(g, "cap", 250, 752, 640, tone=(.78, .74, .62), rim=rimS) if g.t < 3.4 else anda(g, "cap", 250, -260, 752, 640, 3.4, tone=(.78, .74, .62), rim=rimS)), slx))
at(a("b7") - .2, K_("capdia", (672, 305, 1.18), (672, 290, 1.34), lambda g: g.dust(30, (255, 235, 190), .28), lambda g: g.breathe(672, 640, 260, 110, 2), face=spk("b7", .95)))
at(a("b8") - .1, K_("pasta", (677, 384, 1.08), (677, 350, 1.32), lambda g: (g.flick(160, 90, 700, (.28, .22, .12)), g.dust(20, (255, 235, 190), .2)), None))
# ============ ATO 2 — Colares
prw = lambda g: (palms(g, (150, 100, 200), (420, 90, 160), (1100, 90, 180), (1290, 80, 160)), g.water(520, 700, 1.3, False), g.rot(300, 600, 300, .012 * math.sin(g.T * 1.2)))
at(a("BARCO") - .1, Q("porto", (560, 430, 1.05), (700, 420, 1.15), lambda g: (anda(g, "sol", 640, 860, 690, 250, 1.1, tone=SOL, rim=rimS, s=2), anda(g, "sol", 650, 990, 712, 258, .5, tone=SOL, rim=rimS, s=1), anda(g, "cap", 660, 1130, 742, 275, 0, tone=SOL, rim=rimS)), lambda g: (g.fog(200, .22, (190, 200, 170), y1=700), g.light(200, 60, 700, (.10, .08, .03))), prw, vig=.4))
at(wt("c1", "De", 3.6, 2) - .1 if wt("c1", "De", 3.6, 2) > a("c1") + 2.5 else a("c1") + 3.9, Q("porto", (980, 430, 1.35), (1000, 400, 1.55), lambda g: F_(g, "cap_f", 960, 745, 330, tone=mix(SOL, NOI, ss(2.2, 4.2, g.t)), rim=rimS, head=kf(g.t, [(0, -8), (1.4, 8), (3, -4), (9, 6)]), arm1=kf(g.t, [(0, (14, -93, 0)), (9, (14, -93, 0))])), lambda g: (lambda p: g.L.__imul__(np.array((1 - .72 * p, 1 - .62 * p, 1 - .42 * p), np.float32)))(ss(2.2, 4.4, g.t)), prw, vig=.45))
ffx = lambda g: (g.fire(682, 462, 48, 190, 7), g.embers(682, 400, 180, 380, 50), g.flick(682, 440, 620, (.22, .11, .03)), g.stars(200, 30))
at(a("c2") - .1, Q("rua_fogo", (672, 420, 1.05), (690, 430, 1.22), lambda g: (F_(g, "vel_f", 470, 600, 215, tone=FOGO, rim=rimF, s=3, head=-6, arm1=gest(g.T, 1, .5)), F_(g, "dra_f", 900, 590, 0.01, sh=0) if False else None, anda(g, "sol", -60, 330, 700, 300, .5, tone=mix(FOGO, NOI, .4), rim=rimF, s=1), anda(g, "cap", 40, 520, 738, 330, 0, tone=mix(FOGO, NOI, .35), rim=rimF)), ffx))
at(wt("c2", "O", 3.4, 1) - .1 if wt("c2", "O", 3.4, 1) > a("c2") + 2 else a("c2") + 3.6, K_("fogueira", (672, 420, 1.06), (672, 440, 1.32), lambda g: (g.fire(673, 665, 85, 330, 9), g.embers(673, 560, 260, 540, 60), g.flick(673, 560, 800, (.25, .12, .03))), lambda g: ([g.sway(x, 500, 60, 110, 2.0, 1.6, .7, i * 1.3) for i, x in enumerate((190, 290, 380, 470, 880, 980, 1080, 1180))], palms(g, (150, 130, 180), (1230, 130, 180)))))
at(a("CEU") - 1.2, K_("rastro", (672, 400, 1.15), (675, 430, 1.42), lambda g: (g.dimall(.8), g.flick(560, 650, 260), g.dust(40, a=.3)), lambda g: (g.breathe(560, 520, 110, 110, 2, .7), g.breathe(800, 520, 110, 110, 2, .7, 2))))
vfx = lambda g: (g.light(1150, 250, 500, (.10, .08, .04)), g.dust(30, (255, 235, 190), .25)); vaw_ = lambda g: (palms(g, (900, 200, 160), (1180, 120, 200)), g.water(600, 768, 1.2))
def velho(g, x=770, amp=1.0, **k): F_(g, "vel_f", x, 742, 500, arm1=gest(g.T, .4, amp), arm2=gest(g.T, 2.1, amp), tone=(.86, .76, .62), rim=rimS, s=5, lean=2 * wob(g.T, 7, .4), **k)
at(a("c3") - .1, Q("varanda", (560, 400, 1.06), (580, 400, 1.18), lambda g: (velho(g, amp=ease((g.t - 2.6) / .6)), anda(g, "cap", -90, 330, 756, 510, 0, tone=(.80, .72, .60), rim=rimS)), vfx, vaw_))
at(a("c4") - .1, Q("varanda", (600, 400, 1.22), (660, 380, 1.45), lambda g: (velho(g, 740) if g.t < 3.2 else F_(g, "vel_f", 740, 742, 500, arm2=kf(g.t, [(3.2, gest(3.2 + g.T - g.t, 2.1)), (3.9, (138, 12, 0)), (9, (132, 16, 0))]), arm1=(14, 16, 4), head=kf(g.t, [(3.2, 0), (3.9, 9), (9, 9)]), tone=(.86, .76, .62), rim=rimS, s=5), L_(g, "cap", 330, 756, 510, tone=(.80, .72, .60), rim=rimS, head=kf(g.t, [(0, 0), (3.6, 0), (4.4, -12), (9, -12)]))), vfx, vaw_))
# a história: fora -> buraco -> dentro
at(a("c5") - .1, Q("casa_fora", (690, 400, 1.04), (680, 390, 1.14), None, fora(lambda g: path(g.t, [(0, 1330, 330, 2, 0), (1.2, 1250, 280, 4, 1), (6.2, 712, 112, 11, 1), (30, 705, 110, 11, 1)])), palF))
at(a("PARA") - .3, Q("casa_fora", (690, 260, 1.55), (680, 250, 1.75), None, fora(lambda g: (706 + 3 * math.sin(g.T * 2), 110 + 2 * math.sin(g.T * 3), 12, 1)), palF))
at(a("c6") - .1, Q("casa_fora", (672, 290, 1.9), (655, 320, 2.7), None, fora(lambda g: (lerp(740, 706, ease(g.t / 2.4)) + 26 * math.sin(g.t * 2.2) * (1 - ease(g.t / 3)), 110, 12, 1), lambda g: 0), palF, ease=1))
at(a("FURO") - 1.1, Q("casa_fora", (680, 330, 1.35), (650, 380, 1.55), None, fora(lambda g: (706, 110, 13, 1), lambda g: ss(.3, 1.3, g.t), 1.2), palF, shake=lambda g: 1.2 * ss(1.0, 1.4, g.t)))
at(a("c7") - .1, Q("casa_dentro", (672, 384, 1.04), (672, 400, 1.12), rede_act, dentro(lambda g: 0, lambda g: .5 + .1 * math.sin(g.T * 5)), rede_w))
at(wt("c7", "O", 2.8, 1) - .1 if wt("c7", "O", 2.8, 1) > a("c7") + 1.5 else a("c7") + 3.0, Q("casa_dentro", (690, 260, 1.35), (650, 400, 1.55), rede_act, dentro(lambda g: ease(g.t / 6.6) * .93), rede_w, ease=1))
at(a("PEITO") - .3, Q("casa_dentro", (620, 440, 2.1), (600, 440, 2.6), rede_act, dentro(lambda g: ss(0, .5, g.t) * .08 + .93), rede_w, shake=lambda g: .8 * ss(.4, .6, g.t)))
at(a("c8") - .1, K_("olho", (672, 384, 1.06), (672, 365, 1.30), olho_fx, None, face=lambda g, n: dict(m=.05 + .6 * ss(1.2, 2.6, g.t) + .06 * math.sin(g.T * 21), blink=0 if g.t > .55 else 1 - ease((g.t - .15) / .3), px=0 if g.t < 3.5 else .8 * math.sin(g.T * 3)), shake=.5))
at(a("TRAVA") - 1.7, Q("casa_dentro", (640, 400, 1.6), (640, 400, 1.35), rede_act, dentro(lambda g: 1.02), rede_w, shake=.4))
at(a("c9") - .1, Q("casa_fora", (690, 330, 1.25), (690, 380, 1.05), None, fora(lambda g: path(g.t, [(0, 706, 110, 13, 1), (1.2, 706, 110, 13, 1), (3.2, 1330, 40, 6, 1), (3.5, 1360, 30, 3, 0)]), lambda g: 1 if g.t < .6 else 0), palF))
at(wt("c9", "De", 2.8, 1) - .1 if wt("c9", "De", 2.8, 1) > a("c9") + 1.5 else a("c9") + 3.0, K_("doente", (672, 400, 1.10), (680, 330, 1.45), lambda g: (g.light(100, 120, 420, (.18, .20, .18)), g.dust(30, (220, 220, 200), .2)), lambda g: (g.breathe(690, 380, 140, 150, 2.6, .5), g.sway(680, 260, 90, 90, 1.6, 1.2, 1.4))))
at(a("c9b") - .1, K_("cochicho", (560, 330, 1.6), (590, 340, 1.4), lambda g: g.flick(673, 520, 330, (.5, .28, .08)), None))
at(wt("c9b", "E", 6.0, 2) - .1 if wt("c9b", "E", 6.0, 2) > a("c9b") + 4 else a("c9b") + 6.0, K_("rastro", (672, 420, 1.45), (672, 400, 1.12), lambda g: (g.dimall(.8), g.flick(560, 650, 260), g.dust(40, a=.3)), lambda g: (g.breathe(560, 520, 110, 110, 2, .7), g.breathe(800, 520, 110, 110, 2, .7, 2))))
at(a("d1") - .1, Q("rua_fogo", (600, 430, 1.10), (560, 430, 1.35), lambda g: (F_(g, "cap_f", 520, 745, 400, tone=mix(FOGO, NOI, .3), rim=rimF, arm1=kf(g.t, [(0, (18, -88, 0)), (9, (18, -88, 0))]), arm2=kf(g.t, [(0, (14, -79, 0)), (3.0, (14, -79, 0)), (3.8, (12, -100, 0)), (12, (12, -100, 0))]), head=kf(g.t, [(0, 5), (3, 5), (3.8, -4), (12, 3)]))), ffx))
at(wt("d1", "Se", 5.4, 1) - .1, K_("t3", (672, 384, 1.06), (672, 350, 1.22), lambda g: (g.flick(200, 640, 420), g.flies(6)), lambda g: g.breathe(672, 640, 260, 110, 2)))
# médica
pfx = lambda g: (g.light(680, 80, 420, (.10, .13, .12), .8 + .2 * (math.sin(g.T * 33) > -.6)), g.flick(350, 380, 160, (.2, .12, .04)), g.dust(20))
PT_, DT_ = (.72, .80, .80), (.80, .86, .88)
def dra(g, x=700, amp=1.0, s=.2, **k): F_(g, "dra_f", x, 742, 500, arm1=gest(g.T, s, amp), arm2=gest(g.T, s + 1.9, amp), tone=DT_, s=6, **k)
at(a("POSTO") - .1, Q("posto_dentro", (720, 400, 1.04), (760, 400, 1.12), lambda g: (dra(g, amp=ease((g.t - 5) / .6)), anda(g, "cap", 1360, 1010, 752, 520, .2, tone=PT_), anda(g, "sol", 1470, 1190, 740, 500, .6, tone=mix(PT_, (.4, .4, .4), .3), s=2)), pfx))
at(wt("d2", "Ela", 3.6, 1) - .1, K_("dra", (690, 384, 1.06), (675, 360, 1.25), lambda g: (g.light(60, 200, 420, (.2, .16, .08)), g.dust(26, (255, 235, 190), .22)), lambda g: g.breathe(680, 620, 260, 110, 2)))
at(a("d3") - .1, Q("posto_dentro", (780, 384, 1.22), (800, 370, 1.36), lambda g: (dra(g, 670, .8), L_(g, "cap", 1070, 752, 520, -1, tone=PT_, arm=Am(14, -86, 0), arm2=Am(8, -75, 0))), pfx))
at(wt("d3", "E", 4.8, 2) - .1 if wt("d3", "E", 4.8, 2) > a("d3") + 3.5 else a("d3") + 4.6, K_("furos", (560, 420, 1.25), (625, 422, 2.6), lambda g: (g.flick(60, 30, 500, (.3, .22, .1)), g.dust(20, (255, 230, 180), .16)), None, ease=1))
at(a("d4") - .1, Q("posto_dentro", (720, 384, 1.35), (700, 360, 1.55), lambda g: (F_(g, "dra_f", 690, 742, 500, arm1=gest(g.T, .2, .8), arm2=kf(g.t, [(0, (12, 14, 4)), (1.2, (12, 14, 4)), (2.0, (120, 24, 0)), (4, (112, 30, 0))]), tone=DT_, s=6, head=kf(g.t, [(0, 0), (1.2, 0), (2, 8), (9, 8)])), L_(g, "cap", 1010, 752, 520, -1, tone=PT_)), pfx))
sky = lambda g: (g.light(900, 330, 500, (.10, .05, .03)), g.fog(420, .15, (150, 100, 130)))
def cilw(g): g.rot(705, 177, 260, .16 * math.sin(g.T * 1.5), .45); g.move(705, 177, 230, 170, 10 * math.sin(g.T * .75), 5 * math.sin(g.T * 1.5)); palms(g, (150, 180, 200), (1150, 250, 220))
at(wt("d4", "tarde", 3.6) - .2, K_("dracena", (672, 400, 1.06), (560, 350, 1.25), sky, lambda g: (g.sway(560, 250, 160, 220, 2.2, 1.2, .5), g.breathe(560, 560, 170, 150, 2))))
at(wt("d4", "e", 6.6, 1) - .1 if wt("d4", "viu", 6.8) < 1 else wt("d4", "viu", 6.8) - .3, K_("cilindro", (700, 200, 1.9), (700, 260, 1.45), sky, cilw))
at(a("CIL") - 1.0, K_("cilindro", (672, 340, 1.35), (672, 384, 1.05), sky, cilw, par=1.6))
at(a("d5") - .1, Q("posto_dentro", (860, 384, 1.10), (930, 384, 1.25), lambda g: (dra(g, 640, .3), L_(g, "cap", 1000, 752, 520, -1, tone=PT_, head=kf(g.t, [(0, 0), (3, 6), (9, 6)])), F_(g, "sol_f", 1180, 742, 495, tone=mix(PT_, (.4, .4, .4), .3), s=2, flip=-1)), pfx))
at(wt("d5", "E", 4.6, 2) - .1 if wt("d5", "E", 4.6, 2) > a("d5") + 3 else a("d5") + 5.0, K_("t3", (672, 370, 1.12), (672, 335, 1.32), lambda g: (g.flick(200, 640, 420), g.flies(6)), lambda g: g.breathe(672, 640, 260, 110, 2)))
# ============ vigília
p2f = lambda g: (g.stars(260, 60), g.flick(476, 575, 260), g.fog(600, .15)); p2w = lambda g: (g.water(520, 600, 1.3), palms(g, (90, 200, 200), (1270, 220, 180)))
P2 = mix(NOI, FOGO, .35)
at(a("MONTA") - .1, Q("praia2", (672, 420, 1.04), (690, 420, 1.12), lambda g: (L_(g, "sol", 800, 700, 400, 1, tone=P2, rim=rimF, s=1, arm=kf(g.t, [(0, Am(60, 40, 0)), (.9, Am(72, 26, 0)), (1.8, Am(58, 46, 6)), (2.8, Am(70, 30, 0)), (20, Am(62, 40, 0))]), arm2=Am(66, 30, 0), lean=8), anda(g, "cap", -80, 600, 745, 420, 0, tone=P2, rim=rimF)), p2f, p2w))
def tempo(g): u = g.t; [g._spark(672 + math.cos(i * 2.4 + u * .5) * (120 + i * 13), 300 + math.sin(i * 2.4 + u * .5) * (60 + i * 7), 1.3, (210, 230, 255), .8) for i in range(46) if 300 + math.sin(i * 2.4 + u * .5) * (60 + i * 7) < 330]; g.flick(476, 575, 260)
at(wt("e1", "Uma", 4.0) - .15, Q("praia2", (672, 384, 1.10), (672, 360, 1.18), lambda g: (F_(g, "sol_c", 850, 716, 380, tone=NOI, rim=rimF, s=1, hip=30 * math.sin(g.t * 1.6)), F_(g, "cap_c", 640, 742, 405, tone=NOI, rim=rimF, head=kf(g.t, [(0, -8), (1, 8), (2, -8), (3, 6), (9, 0)]))), tempo, p2w))
at(a("e2") - .1, Q("praia2", (740, 384, 1.35), (760, 370, 1.5), lambda g: (F_(g, "sol_f", 800, 742, 420, tone=P2, rim=rimF, s=1, arm1=gest(g.T, .6), arm2=(20, -88, 0)), L_(g, "cap", 590, 750, 425, 1, tone=P2, rim=rimF, arm=Am(24, -86, 0), head=3 * math.sin(g.T * 2))), p2f, p2w))
at(wt("e2", "Uma", 2.8) - .1, K_("venus", (689, 384, 1.10), (689, 330, 1.45), lambda g: (g.flick(900, 640, 400), g.glow(689, 294, 40, (230, 235, 255), .3)), lambda g: g.sway(689, 330, 330, 260, 2.4, 1.6, .5)))
at(wt("e2", "era", 6.4) - .1, K_("venus", (689, 300, 2.2), (689, 296, 2.8), lambda g: (g.flick(900, 640, 400), g.glow(689, 294, 60, (230, 235, 255), .4)), lambda g: g.sway(689, 330, 330, 260, 2.4, 1.6, .5)))
at(a("e3") - .1, Q("praia_vazia", (640, 400, 1.06), (660, 380, 1.18), lambda g: tres(g, rim=None, k={"b": dict(arm1=kf(g.t, [(0, (12, 9, 4)), (3.6, (12, 9, 4)), (4.3, (128, 14, 0)), (9, (122, 18, 0))]))}), lambda g: (g.stars(330, 60), g.dimall(.8), [pball(g, g.t - 3.0 - i * .7, [(0, 500 + 270 * i, 560, 1, 0), (.7, 510 + 260 * i, 520, 3, 1), (4, 560 + 230 * i, 300 - 60 * (i % 2), 7, 1), (20, 590 + 210 * i, 270 - 60 * (i % 2), 7, 1)], [CY, (255, 210, 140), BLU][i], 585, refl=.5, flare=.7) for i in range(3)]), pvw))
JP = [(0, 420, 250, 8, 1), (1.0, 440, 250, 8, 1), (1.12, 980, 170, 9, 1), (2.1, 985, 170, 9, 1), (2.22, 640, 110, 9, 1), (3.2, 640, 112, 9, 1), (3.32, 1080, 330, 9, 1), (4.3, 1080, 330, 9, 1), (4.42, 700, 200, 10, 1), (5.6, 700, 200, 10, 1), (5.7, 700, 200, 18, 1), (5.85, 700, 200, .5, 0)]
def olha_luz(g, t0): x = path(g.t - t0, JP)[0]; return kf(0, [(0, 0)]) + (x - 700) / 55
at(wt("e3", "luzes", 6.0) + .3, Q("praia_vazia", (640, 400, 1.12), (640, 390, 1.22), lambda g: (lambda q: tres(g, rim=None, k={"a": dict(head=q), "c": dict(head=q), "b": dict(head=-q, arm1=(120 - (path(g.t, JP)[0] - 700) / 14, 14, 0))}))(olha_luz(g, 0)), lambda g: (g.stars(330, 60), g.dimall(.8), pball(g, g.t, JP, CY, 585)), pvw))
at(a("VIRA") - .2, K_("volta", (672, 384, 1.12), (672, 360, 1.28), lambda g: (g.stars(300, 80), g.dimall(.85), pball(g, g.t, [(0, 420, 120, 6, 1), (.5, 460, 125, 6, 1), (.62, 900, 90, 7, 1), (1.3, 930, 90, 7, 1), (1.42, 520, 60, 7, 1), (2.0, 510, 60, 9, 1), (2.1, 510, 60, 16, 1), (2.22, 510, 60, .5, 0)], CY)), lambda g: [g.breathe(x, 600, 90, 120, 1.8, .4, x) for x in (407, 670, 890)], face=lambda g, n: dict(px=math.sin(g.t * 3), blink=0)))
at(a("e3b") - .1, Q("praia2", (560, 420, 1.20), (600, 420, 1.35), lambda g: (L_(g, "sol", 330, 728, 390, 1, tone=mix(P2, FOGO, .4), rim=rimF, s=2, crouch=.20, lean=20, arm=(46 + 8 * math.sin(g.T * 9), 50, 10, 1), arm2=Am(50, 40, 0), head=8), F_(g, "cap_f", 700, 748, 420, tone=P2, rim=rimF, arm2=kf(g.t, [(0, (12, 10, 4)), (.8, (12, 10, 4)), (1.5, (76, 20, 0)), (3.0, (70, 26, 0)), (3.8, (30, -63, 0)), (12, (26, -72, 0))]))), p2f, p2w))
at(wt("e3b", "Os", 4.6, 1) - .1, K_("registro", (752, 360, 1.25), (770, 290, 1.65), lambda g: (g.flick(200, 30, 700, (.28, .22, .12)), g.dust(16)), None))
at(a("e4") - .1, K_("homens", (672, 384, 1.08), (680, 340, 1.25), lambda g: (g.flick(672, 760, 600, (.2, .12, .04)), g.flies(6, .3)), lambda g: (g.breathe(510, 600, 130, 110, 2), g.breathe(870, 600, 130, 110, 2, .3, 2))))
at(a("e5") - .1, Q("praia2", (690, 390, 1.25), (720, 370, 1.45), lambda g: (F_(g, "cap_f", 700, 750, 440, tone=P2, rim=rimF, arm1=kf(g.t, [(0, (14, 20, 4)), (.5, (14, 20, 4)), (1.1, (40, 78, 0)), (2.0, (30, -54, 0)), (3.2, (18, -93, 0)), (12, (18, -93, 0))]), arm2=kf(g.t, [(0, (14, 20, 4)), (2.0, (14, 20, 4)), (3.0, (18, -93, 0)), (12, (18, -93, 0))]), head=kf(g.t, [(0, 0), (.4, -6), (.9, 6), (1.4, -6), (1.9, 0), (12, 2)])), L_(g, "sol", 1090, 745, 415, -1, tone=mix(P2, NOI, .5), s=1)), p2f, p2w))
at(wt("e5", "Que", 4.0, 2) - .1 if wt("e5", "Que", 4.0, 2) > a("e5") + 3 else a("e5") + 4.2, K_("t3", (672, 360, 1.18), (672, 330, 1.40), lambda g: (g.flick(200, 640, 420), g.flies(6)), None))
# ============ ATO 3 — Baía do Sol
at(a("RETORNO") - .1, Q("praia_vazia", (640, 380, 1.04), (660, 370, 1.16), lambda g: tres(g), lambda g: (g.stars(330, 60), g.dimall(.8), pball(g, g.t, [(0, 1180, 560, 1, 0), (.8, 1160, 530, 3, 1), (5.5, BX, BY, 12, 1), (30, BX, BY, 13, 1)], BLU, 585, 30)), pvw))
at(wt("f1", "Azul", 5.6) - 1.0, K_("baia", (800, 270, 1.6), (840, 240, 1.9), solda, lambda g: g.water(408, 520, 1.4)))
at(a("f2") - .1, Q("praia_vazia", (600, 420, 1.35), (590, 420, 1.50), lambda g: (L_(g, "sol", 420, 742, 375, 1, tone=FRIO, rim=rimB, s=1, arm=kf(g.t, [(0, Am(6, 14, 4)), (.5, Am(56, 40, 0)), (1.6, Am(40, 62, 0)), (2.4, Am(104, 8, 0)), (3.8, Am(100, 10, 0)), (4.6, Am(10, 20, 4)), (12, Am(10, 20, 4))]), lean=6), L_(g, "cap", 690, 750, 400, -1 if g.t < 4.9 else 1, tone=FRIO, rim=rimB, head=kf(g.t, [(0, 0), (4.9, 0), (5.5, -10), (12, -10)]), arm=kf(g.t, [(0, Am(4, 12, 4)), (5.6, Am(4, 12, 4)), (6.3, Am(62, 26, 0)), (12, Am(58, 30, 0))]))), azul(900, 210), pvw))
at(a("f3") - .1, Q("praia_vazia", (700, 360, 1.25), (720, 350, 1.32), lambda g: tres(g), azul(BX, BY, 14), pvw, hand=.3))
at(wt("f3", "Faz", 1.6) - .1, Q("praia_vazia", (660, 384, 1.08), (650, 384, 1.12), lambda g: tres(g, k={"a": dict(arm2=kf(g.t, [(0, (12, 9, 4)), (.5, (60, 30, 0)), (9, (60, 30, 0))]))}), lambda g: (g.stars(330, 60), g.dimall(.8), pball(g, g.t, [(0, BX, BY, 14, 1), (.9, 1180, 120, 11, 1), (1.6, 760, 150, 17, 1), (9, 740, 170, 20, 1)], BLU, 585, 40)), pvw))
def vem2(g):
    p = cl((g.t - .2) / 1.7); x, y = lerp(740, 640, p), lerp(170, 250, p); g.stars(330, 40); g.dimall(.8); g.ball(x, y, 20 + 330 * p ** 3.2, BLU, 1, flare=1.2, lit=1.3); g.reflect(x, 585, 60 + 160 * p, BLU, .9, 668); g.flash((200, 225, 255), ss(.90, 1, p) * (1 - ss(2.1, 2.5, g.t)))
at(wt("f3", "E", 2.6, 1) - .1 if wt("f3", "E", 2.6, 1) > a("f3") + 1.8 else a("f3") + 2.6, Q("praia_vazia", (640, 420, 1.10), (630, 430, 1.35), lambda g: (recua(g, "sol", 330, 120, 720, 335, 1, .7, .9, tone=FRIO, rim=rimB, s=1, arm=(130, 30, 0, ease((g.t - .7) / .35))), recua(g, "sol", 900, 110, 725, 340, -1, .8, .9, tone=FRIO, rim=rimB, s=2, arm=(126, 40, 0, ease((g.t - .9) / .35))), L_(g, "cap", 610, 750, 360, 1, tone=mix(FRIO, (1.2, 1.3, 1.5), ss(.8, 1.8, g.t)), rim=rimB, head=-10, arm=(118, 44, 10, ease((g.t - 1.2) / .35)), lean=2 - 6 * ease((g.t - 1.2) / .4))), vem2, pvw, shake=lambda g: 4 * ss(.8, 1.9, g.t)))
def orb(g, sp=2.3): th = g.t * sp + 3.4; return 650 + 520 * math.cos(th), 150 + 80 * math.sin(th), .5 + .5 * math.sin(th)
def orbfx(g): x, y, d = orb(g); g.stars(330, 40); g.dimall(.75); g.ball(x, y, 10 + 10 * d, BLU, 1, trail=[(650 + 520 * math.cos(g.t * 2.3 + 3.4 - .07 * i), 150 + 80 * math.sin(g.t * 2.3 + 3.4 - .07 * i)) for i in range(1, 8)], lit=1.5); g.reflect(x, 585, 40, BLU, .6, 668); g.light(x, 720, 340, (.08, .22, .45), 1, 80)
at(a("f4") - .15, Q("praia_vazia", (650, 384, 1.04), (650, 384, 1.12), lambda g: (lambda x: tres(g, tone=FRIO, k={"a": dict(head=(x - 330) / 60, arm2=(70 + (x - 650) / 14, 30, 0)), "c": dict(head=(x - 610) / 55), "b": dict(head=-(x - 940) / 60, arm1=(90, 60, 0))}))(orb(g)[0]), orbfx, pvw))
at(wt("f4", "como", 3.4) - .1, K_("volta", (670, 260, 1.7), (670, 240, 2.1), lambda g: (lambda x, y, d: (g.stars(300, 40), g.ball(x + 20, y, 10 + 9 * d, BLU, 1, lit=1.4)))(*orb(g, 2.6)), lambda g: g.breathe(670, 560, 120, 140, 2.2, .8), face=lambda g, n: dict(px=math.cos(g.t * 2.6 + 3.4), blink=0)))
at(wt("f4", "E", 5.4, 2) - .1 if wt("f4", "E", 5.4, 2) > a("f4") + 4 else a("f4") + 5.2, Q("praia_vazia", (680, 384, 1.10), (700, 384, 1.06), lambda g: tres(g, tone=mix(FRIO, NOI, ease(g.t))), lambda g: (g.stars(330, 60), g.dimall(.8), pball(g, g.t, [(0, 640, 150, 17, 1), (.6, 800, 260, 10, 1), (1.6, 1150, 545, 1.5, 1), (1.9, 1170, 555, .4, 0)], BLU, 585)), pvw))
at(a("f5") - .15, K_("capceu", (690, 340, 1.20), (690, 320, 1.38), lambda g: g.light(200, 150, 700, (.05, .18, .40), .5), lambda g: g.breathe(690, 650, 250, 110, 2.6, .6), face=spk("f5", 1.1, -.2)))
at(a("f5b") - .15, Q("praia_vazia", (610, 480, 1.7), (610, 400, 1.15), lambda g: F_(g, "cap_c", 610, 748, 350, tone=NOI, head=kf(g.t, [(0, -8), (3, -8), (4.4, 6), (9, 6)]), nod=kf(g.t, [(0, 0), (3.6, 0), (4.6, 14), (9, 14)])), night2(.2), pvw, ease=1))
at(a("f6") - .1, Q("praia2", (600, 420, 1.08), (560, 430, 1.25), lambda g: (L_(g, "sol", 560, 735, 400, -1, tone=P2, rim=rimF, s=2, crouch=kf(g.t, [(0, .05), (.6, .22), (3.2, .22), (4.2, .02), (12, .02)]), lean=kf(g.t, [(0, 10), (.6, 26), (3.2, 26), (4.2, 3), (12, 3)]), arm=Am(50, 26, 0) if g.t < 3.2 else kf(g.t, [(3.2, Am(50, 26, 0)), (4.2, Am(6, 14, 4)), (12, Am(6, 14, 4))]), arm2=Am(56, 20, 0) if g.t < 3.2 else kf(g.t, [(3.2, Am(56, 20, 0)), (4.2, Am(6, 14, 4)), (12, Am(6, 14, 4))])), F_(g, "cap_f", 860, 745, 415, tone=P2, rim=rimF, arm2=(24, -81, 0))), p2f, p2w))
at(wt("f6", "Ai", 5.0) - .1, K_("soldado", (672, 384, 1.12), (650, 340, 1.42), lambda g: (g.L.__imul__(np.array((.62, .72, 1.0), np.float32)), g.stars(200, 20)), lambda g: g.breathe(640, 640, 240, 110, 2.6, .8), face=lambda g, n: dict(blink=0, py=.6 * ss(.5, 1.5, g.t), m=.25 * abs(math.sin(g.T * 8)) if g.T > wt("f6", "olha", 8.6) - .1 else -.5)))
DH = (682, 276)
dkw = lambda g: (g.move(682, 270, 420, 200, 5 * wob(g.T, 1, .5), 7 * wob(g.T, 2, .5)), g.water(620, 690, 1.3, False))
def disc_fx(p):
    def f(g):
        q = p(g); g.L *= np.float32(.80 + .28 * q); g.stars(580, 30); g.fog(560, .25, (60, 80, 85))
        if q > .01: x, y = DH[0] + 5 * wob(g.T, 1, .5), DH[1] + 7 * wob(g.T, 2, .5); g.glow(x, y, 96, AMB, 1.0 * q, 84); g.glow(x, y, 330, AMB, .5 * q, 190); g.glow(x, y, 40, (255, 250, 230), 1.0 * q); g.beam(x, y + 44, x, 745, 62, 250, AMB, .62 * q, 1, core=.35, end=.25); g.light(x, 735, 620, (.62, .40, .14), q, 130); g.light(x, y, 380, (.35, .22, .08), q)
    return f
def equipe(g, tone=NOI, rim=None, h=190, cob=0.0, **k):
    A_ = lambda s: (lerp(12, 66, cob) + 2 * math.sin(g.T * 3 + s), lerp(9, 104, cob), 0); F_(g, "sol_c", 520, 712, h * .95, tone=tone, rim=rim, s=1, arm2=A_(1), head=-4, **k); F_(g, "sol_c", 850, 714, h * .95, tone=tone, rim=rim, s=2, arm1=A_(2), head=4, **k); F_(g, "cap_c", 682, 730, h, tone=tone, rim=rim, s=0, arm2=A_(3) if cob else None, **k)
at(a("OLHA"), Q("disco2", (682, 600, 2.1), (672, 384, 1.03), lambda g: equipe(g, tone=(.30, .34, .40)), disc_fx(lambda g: 0), dkw, ease=1, par=.6))
at(a("f7") + .2, Q("disco2", (672, 384, 1.05), (676, 370, 1.16), lambda g: equipe(g, tone=(.30, .34, .40)), disc_fx(lambda g: .05), dkw, par=.6))
at(wt("f7", "Uns", 3.4) - .1, K_("ventre", (420, 384, 1.5), (900, 384, 1.5), lambda g: (g.dimall(.85), g.fog(0, .16, (40, 50, 50), y1=10)), lambda g: g.rot(673, 387, 620, .05 * math.sin(g.T * .5)), ease=1))
at(wt("f7", "E", 6.0, 2) - .1 if wt("f7", "E", 6.0, 2) > a("f7") + 4.5 else a("f7") + 6.0, Q("disco2", (682, 560, 1.7), (682, 590, 1.9), lambda g: equipe(g, tone=(.30, .34, .40)), disc_fx(lambda g: .06 + .03 * math.sin(g.T * 40)), dkw, shake=1.0))
at(a("f8") - .1, K_("ventre", (673, 387, 1.3), (673, 387, 1.75), ventre_up, lambda g: g.rot(673, 387, 620, .3 * g.u), shake=lambda g: .5 + 1.2 * g.u))
at(wt("f8", "E", 6.0, 1) - .1 if wt("f8", "E", 6.0, 1) > a("f8") + 4.5 else a("f8") + 6.0, Q("disco2", (672, 384, 1.04), (676, 400, 1.18), lambda g: equipe(g, tone=mix((.30, .34, .40), (.38, .33, .27), ss(.2, 1.0, g.t)), rim=rimA, cob=ease((g.t - 1.0) / .5)), disc_fx(lambda g: ss(.1, 1.0, g.t) * (1 + .1 * math.sin(g.T * 9))), dkw, shake=lambda g: 1.5 * ss(.2, 1, g.t)))
at(a("f9") - .15, Q("ambar", (672, 340, 1.30), (672, 330, 1.42), None, lambda g: (g.beam(665, -40, 665, 720, 90, 330, AMB, .28, 1, core=.12), g.dust(50, (255, 220, 160), .4)), lambda g: [g.breathe(x, 380, 90, 120, 2, .8, x) for x in (430, 670, 890)]))
at(wt("f9", "Ninguem", 2.0, 2) - .1, Q("disco2", (682, 540, 1.6), (682, 560, 1.75), lambda g: equipe(g, tone=(.38, .33, .27), rim=rimA, cob=.0 if g.t > 1.2 else 1 - ease((g.t - .2) / .9)), disc_fx(lambda g: 1 + .1 * math.sin(g.T * 9)), dkw, shake=1.2))
at(wt("f9", "Eles", 4.0, 1) - .1, K_("olhos", (691, 384, 1.06), (691, 350, 1.25), lambda g: (g.L.__imul__(np.array((1.05, .72, .42), np.float32)), g.dust(30, (255, 215, 150), .35)), None, face=lambda g, n: dict(blink=0, m=0, py=.7), shake=.5))
OFF = wt("f9", "apaga", 7.4)
at(wt("f9", "E", 5.8, 1) - .1 if wt("f9", "E", 5.8, 1) > a("f9") + 4.5 else a("f9") + 5.9, Q("disco2", (672, 384, 1.05), (672, 384, 1.10), lambda g: equipe(g, tone=mix((.38, .33, .27), (.22, .26, .34), ss(0, .12, g.T - OFF)), rim=rimA if g.T < OFF else None), lambda g: (disc_fx(lambda g: (1 + .1 * math.sin(g.T * 9)) * (1 - ss(0, .10, g.T - OFF)))(g), g.L.__imul__(np.float32(1 - .45 * ss(0, .1, g.T - OFF)))), dkw))
at(wt("f9", "disco", 8.6) + .1, Q("praia_vazia", (640, 330, 1.10), (660, 384, 1.04), lambda g: tres(g, rim=None), lambda g: (g.stars(330, 60), g.dimall(.8), pball(g, g.t, [(0, 640, 120, 16, 1), (1.4, 900, 300, 6, 1), (2.6, 1080, 520, 1.5, 1), (2.9, 1100, 545, .4, 0)], AMB, 585)), pvw, ease=1))
# ============ ATO 4 — a ordem
at(a("SEDE") - .1, Q("sala_vazia", (640, 384, 1.04), (600, 384, 1.12), lambda g: (cor(g), anda(g, "cap", -140, 245, 752, 640, .2, tone=(.78, .74, .62), rim=rimS, arm=Am(34, -72, 0) if g.t > 0 else None)), slx))
at(a("g1") + 3.2, Q("sala_vazia", (430, 384, 1.35), (470, 370, 1.50), lambda g: (cor(g, head=3), L_(g, "cap", 245, 752, 640, tone=(.78, .74, .62), rim=rimS, arm=kf(g.t, [(0, Am(34, -72, 0)), (.6, Am(70, 34, 0)), (1.4, Am(82, 24, 0)), (2.2, Am(52, 60, 0)), (3.0, Am(80, 20, 0)), (4.0, Am(40, 70, 0)), (20, Am(30, -72, 0))]), arm2=kf(g.t, [(0, Am(4, 12, 4)), (1.4, Am(60, 50, 0)), (3, Am(50, 66, 0)), (20, Am(10, 20, 0))]), lean=5)), slx))
at(wt("g1", "com", 6.0, 1) - .1, K_("entrega", (672, 420, 1.12), (640, 430, 1.40), lambda g: (g.flick(612, 238, 420, (.28, .2, .08)), g.dust(26, (255, 230, 180), .22)), None, par=1.6))
at(a("g2") - .1, Q("sala_vazia", (690, 310, 1.35), (695, 300, 1.48), lambda g: (cor(g, head=kf(g.t, [(0, 0), (1.0, -5), (1.6, 5), (2.2, -5), (2.8, 0), (9, 0)]), arm1=kf(g.t, [(0, (14, 20, 4)), (2.4, (14, 20, 4)), (3.0, (56, 40, 0)), (9, (50, 44, 0))]))), slx))
at(wt("g2", "encerrar", 2.4) + .5, K_("carimbo", (640, 400, 1.15), (620, 420, 1.40), lambda g: g.dust(20, (255, 230, 180), .2), lambda g: (lambda q: g.move(760, 330, 300, 230, -10 * q, -46 * q))(1 - ss(.8, .92, g.t)), shake=lambda g: 5 * max(0, 1 - abs(g.t - .98) / .16)))
at(a("g3") - .2, K_("velho", (680, 340, 1.35), (680, 330, 1.50), lambda g: (g.flick(1120, 338, 420, (.22, .14, .05), .8), g.dust(18, (255, 225, 170), .18)), None, face=spk("g3", .8)))
at(a("g3b") - .15, K_("gaveta", (640, 400, 1.12), (560, 420, 1.40), lambda g: g.dust(26, (230, 240, 220), .22), lambda g: g.sway(850, 330, 260, 160, 6, 2, .6), par=1.4))
at(wt("g3b", "E", 2.0, 1) - .1, K_("rua", (640, 420, 1.30), (640, 390, 1.10), both(night, lamp(475, 370, 160)), lambda g: palms(g, (150, 100, 220), (1230, 130, 220))))
at(a("g4") - .1, K_("jornal", (600, 430, 1.12), (560, 420, 1.42), lambda g: (g.smoke(1108, 320, 60, 260, .35, (150, 160, 150)), g.dust(20, (230, 240, 230), .18)), None, par=1.5))
at(wt("g4", "Mas", 6.8) - .1, Q("sala_vazia", (560, 384, 1.10), (420, 384, 1.22), lambda g: (cor(g, arm2=kf(g.t, [(0, (14, 20, 4)), (.8, (14, 20, 4)), (1.4, (80, 12, 0)), (2.6, (76, 14, 0)), (3.2, (14, 20, 4)), (9, (14, 20, 4))])), L_(g, "cap", 250, 752, 640, tone=(.78, .74, .62), rim=rimS, head=kf(g.t, [(0, 0), (2.4, 8), (9, 8)])) if g.t < 3.3 else anda(g, "cap", 250, -300, 752, 640, 3.3, cad=.72, tone=(.78, .74, .62), rim=rimS, head=9, lean=5)), slx))
at(a("VINTE") - 1.2, K_("velho", (690, 384, 1.06), (680, 350, 1.22), lambda g: (g.flick(1120, 338, 420, (.22, .14, .05), .8), g.dust(18, (255, 225, 170), .18), g.L.__imul__(np.float32(ss(0, 1.0, g.t)))), lambda g: g.breathe(680, 640, 260, 110, 2)))
at(wt("g5", "So", 1.6) - .1, K_("velho2", (672, 384, 1.08), (560, 360, 1.32), lambda g: (g.flick(673, 254, 420, (.2, .13, .05), .8), g.dust(20, (255, 225, 170), .18)), lambda g: (g.breathe(450, 420, 110, 100, 2), g.sway(560, 440, 60, 50, 3, 3, 1.2), g.breathe(880, 460, 90, 90, 1.6, .3, 1), g.breathe(1100, 470, 90, 90, 1.6, .3, 3))))
at(a("g6") - .1, K_("velho", (690, 370, 1.18), (690, 384, 1.06), lambda g: (g.flick(1120, 338, 420, (.22, .14, .05), .8), g.L.__imul__(np.float32(1 - .8 * ss(1.5, g.d, g.t)))), lambda g: g.breathe(680, 640, 260, 110, 2)))
arq = lambda g: (g.flick(673, 181, 330, (.2, .14, .05)), g.beam(673, 190, 673, 768, 40, 240, (255, 215, 150), .22, 1), g.dust(60, (255, 230, 180), .3))
at(a("ARQ") - .1, K_("arquivo", (672, 384, 1.06), (672, 400, 1.50), arq, None, par=2.2))
at(wt("h1", "Sao", 3.6) - .1, K_("registro", (752, 400, 1.15), (752, 350, 1.42), lambda g: (g.flick(200, 30, 700, (.28, .22, .12)), g.dust(16)), None))
at(a("h2") - .1, Q("porto", (760, 420, 1.20), (640, 430, 1.05), lambda g: (anda(g, "sol", 980, 640, 712, 258, .4, tone=mix(SOL, NOI, .55), s=1), anda(g, "cap", 1130, 690, 742, 275, 0, cad=.78, tone=mix(SOL, NOI, .5), head=6)), lambda g: (g.L.__imul__(np.array((.62, .62, .74), np.float32)), g.fog(200, .3, (130, 140, 150), y1=700)), prw))
at(wt("h2", "O", 4.4, 1) - .1 if wt("h2", "O", 4.4, 1) > a("h2") + 3 else a("h2") + 4.6, K_("pasta", (300, 560, 1.5), (300, 560, 2.1), lambda g: (g.dimall(.75), g.glow(285, 590, 70, (220, 230, 255), .3 + .25 * math.sin(g.T * 4)), g.dust(16)), None))
at(a("h3") - .1, K_("vazia", (640, 420, 1.06), (600, 390, 1.20), lambda g: (g.stars(200, 30), g.flick(1205, 430, 150), g.fog(480, .5, (60, 85, 95)), g.flies(6, .6)), lambda g: palms(g, (180, 120, 200), (1120, 90, 160)), par=1.5))
def volta_fx(g):
    t = g.t; p = cl((t - 3.9) / 1.4); x, y, r, al = path(t, [(0, 1330, 330, 2, 0), (.8, 1260, 290, 5, 1), (2.6, 706, 112, 12, 1), (30, 706, 112, 12, 1)])
    fora(lambda g: (x, lerp(y, 300, p), r + 420 * p ** 3, al), lambda g: ss(2.7, 3.4, t) if p <= 0 else 0, 3.4)(g); g.flash((225, 255, 240), ss(.82, .98, p)); k = float(ss(5.6, 5.7, t)); g.L *= 1 - k; g.A *= 1 - k; g.post = g.post if k < .5 else []
at(wt("h3", "A", 2.6, 1) - .15 if wt("h3", "A", 2.6, 1) > a("h3") + 1.5 else a("h3") + 3.0, Q("casa_fora", (690, 400, 1.05), (680, 360, 1.35), None, volta_fx, palF, shake=lambda g: 3 * ss(3.8, 5.2, g.t)))
at(a("r1") - .05, K_("arquivo", (672, 420, 1.45), (672, 384, 1.10), lambda g: (arq(g), g.L.__imul__(np.float32(ss(0, .6, g.t)))), None, par=2))
at(wt("r1", "O", 5.6, 1) - .1 if wt("r1", "O", 5.6, 1) > a("r1") + 4 else a("r1") + 6.0, Q("praia_vazia", (640, 384, 1.06), (640, 440, 1.30), lambda g: F_(g, "cap_c", 560, 740, 350, rim=rimB), azul(), pvw))
at(a("END"), Q("praia_vazia", (640, 384, 1.08), (640, 384, 1.14), lambda g: F_(g, "cap_c", 330, 750, 330, rim=rimB), lambda g: (azul(1080, 300, 11)(g), g.dimall(.55)), pvw, vig=.7))
SHOTS.sort(key=lambda x: x[0]); ST = [x[0] for x in SHOTS]
TXTS = [(1.2, 6.0, "BAÍA DO SOL, PARÁ · NOVEMBRO DE 1977", 960, 110, 60, WHITE), (a("b1"), b("b1") + .2, "ALGUMAS SEMANAS ANTES", 960, 120, 76, YEL), (a("BEL") + .2, a("b2") + 2.4, "BELÉM · OUTUBRO DE 1977", 1440, 130, 60, WHITE), (wt("b8", "Operacao", 1.6) - .05, b("OP"), "OPERAÇÃO PRATO", 960, 330, 104, (170, 24, 24)),
        (a("BARCO") + .3, a("c1") + 3.4, "ILHA DE COLARES", 960, 110, 72, WHITE), (a("c5"), a("c5") + 3.6, "O QUE OS MORADORES CONTAVAM", 960, 110, 60, YEL), (wt("e3", "vinte", 1.8) - .1, wt("e3", "Aparecem", 5.6), "23 DE OUTUBRO · 00:30", 960, 110, 60, WHITE), (a("RETORNO") + .1, a("f1") + 3.0, "BAÍA DO SOL · NOVEMBRO DE 1977", 960, 110, 60, WHITE),
        (a("SEDE") + .1, a("g1") + 2.6, "DE VOLTA A BELÉM", 1440, 130, 60, WHITE), (wt("g5", "Por", 0) + .1, wt("g5", "So", 1.6) - .2, "20 ANOS DEPOIS", 360, 250, 84, YEL), (wt("h1", "Sao", 3.6), b("h1"), "130 REGISTROS", 960, 110, 72, WHITE), (a("h2"), a("h2") + 4.0, "FIM DA MISSÃO: DEZEMBRO DE 1977", 960, 120, 68, WHITE),
        (wt("h2", "novembro", 5.8) - .05, a("h3") - .3, "ÚLTIMO REGISTRO: NOVEMBRO DE 1978", 960, 120, 76, YEL), (a("r1") + .3, a("r1") + 4.6, "O CASO É REAL", 960, 120, 84, YEL)]
def overlay(im, T):
    tt0, te = a("TITLE"), a("END")
    if tt0 + .4 < T < b("TITLE"): u = T - tt0 - .4; al = cl((b("TITLE") - T) / .4); tx(im, "A LUZ VAMPIRA", 230, 960, 470, WHITE, 14, a=cl(u / .25) * al, sc=.92 + .08 * back(u / .4) + .012 * u); tx(im, "O CASO REAL QUE A FORÇA AÉREA INVESTIGOU", 62, 960, 660, YEL, 7, a=cl((u - .9) / .3) * al)
    for t0, t1, s, x, y, z, c in TXTS:
        if t0 <= T < t1: ink = c[0] == 170; tx(im, s, z, x, y, c, 0 if ink else 7, a=min(1, (T - t0) / .2) * cl((t1 - T) / .2), sc=1 + (.25 * (1 - ease((T - t0) / .18)) if ink else 0))
    if T >= te:
        u = T - te; tx(im, "VOCÊ PEDIRIA PRA VER DE PERTO?", 124, 960, 250, WHITE, 10, a=cl(u / .3), sc=.9 + .1 * back(u / .35)); tx(im, "A) PEDIRIA       B) NEM MORTO", 76, 960, 400, YEL, 8, a=cl((u - .8) / .3))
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
