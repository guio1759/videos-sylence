"""Shorts 2-8 da luz vampira refeitos em 25/12/2026 com BONECOS DE ESQUELETO, 9:16 nativo, som da biblioteca de terror.
A narração é a mesma dos shorts v1 (voz separada com demucs em /tmp/v1). python3 sh2.py sheet N [passo] | render N | mux N | q N t.."""
import sys, os; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from film import *; import sscript as SS, mix as MX, soundfile as sf
from som_terror import Terror
SR = 44100; W, H = 1080, 1920; OUT = "/home/claude/vs/contos/2026-12/"; WD = json.load(open("/tmp/v1/words.json"))
def P(k, x, y=384, z=1.04, x2=None, y2=None, z2=None, fx=None, w=None, **o): return K_(k, (x, y, z), (x2 or x, y2 or y, z2 or z * 1.12), fx, w, **o)
def A_(k, x, y=384, z=1.04, x2=None, y2=None, z2=None, act=None, fx=None, w=None, **o): return Q(k, (x, y, z), (x2 or x, y2 or y, z2 or z * 1.10), act, fx, w, **o)
prx = lambda ball: (lambda g: (g.stars(330, 60), g.dimall(.82), ball(g)))
SALA = dict(tone=(.78, .74, .62), rim=rimS)
def trio(g, tone=NOI, rim=rimB, k=None, h=400):
    k = k or {}; F_(g, "sol_c", 505, 726, h * .93, tone=mix(tone, (.3, .3, .3), .15), rim=rim, s=1, **k.get("a", {})); F_(g, "sol_c", 795, 728, h * .94, tone=mix(tone, (.3, .3, .3), .15), rim=rim, s=2, flip=-1, **k.get("b", {})); F_(g, "cap_c", 650, 752, h * 1.04, tone=tone, rim=rim, s=0, **k.get("c", {}))
def vemS(x0, y0, x1, y1, d=1.7, fl=.4):
    def f(g):
        p = cl((g.t - .15) / d); x, y = lerp(x0, x1, p), lerp(y0, y1, p ** 1.4); g.stars(330, 40); g.dimall(.82); g.ball(x, y, 16 + 250 * p ** 3.2, BLU, 1, flare=1.1, lit=1.2); g.reflect(x, 585, 44 + 120 * p, BLU, .9, 668); g.flash((200, 225, 255), ss(.93, 1, p) * (1 - ss(d + .3, d + .7, g.t)))
    return f
def orbS(g, sp=2.2): th = g.t * sp + 3.4; return 650 + 230 * math.cos(th), 190 + 70 * math.sin(th), .5 + .5 * math.sin(th)
def orbS_fx(g): x, y, d = orbS(g); g.stars(330, 40); g.dimall(.78); g.ball(x, y, 11 + 9 * d, BLU, 1, trail=[(650 + 230 * math.cos(g.t * 2.2 + 3.4 - .07 * i), 190 + 70 * math.sin(g.t * 2.2 + 3.4 - .07 * i)) for i in range(1, 8)], lit=1.4); g.reflect(x, 585, 40, BLU, .6, 668)
velf = lambda g: (g.flick(700, 560, 300, (.22, .14, .05), .8), g.dust(18, (255, 225, 170), .18))
ENV = {}
def fala(n):   # boca segue o volume da voz
    def f(g, nm):
        i = int((g.T - 50) * SR); v = ENV[n]; return dict(blink=0, m=cl(float(v[max(0, i - 900):i + 900].max()) * .34 - .02, 0, .25) if 0 <= i < len(v) else 0)
    return f
B_ = {
2: [
 [(0, A_("praia_vazia", 610, 400, 1.12, 620, 400, 1.24, act=lambda g: F_(g, "cap_c", 585, 760, 540, rim=rimB, head=-4), fx=lambda g: (g.stars(330, 60), g.dimall(.82), g.ball(690, 205, 17, BLU, 1, flare=1.0), g.reflect(690, 585, 44, BLU, .8, 668)), w=pvw)),
  (.62, K_("capceu", (690, 330, 1.12), (690, 310, 1.30), lambda g: g.light(300, 150, 700, (.05, .18, .40), 1), lambda g: g.breathe(690, 650, 250, 110, 2.4), face=lambda g, n: dict(m=-.3)))],
 [(0, A_("sala_vazia", 560, 384, 1.06, 570, 384, 1.16, act=lambda g: (cor(g, arm1=kf(g.t, [(0, (16, 30, 0)), (1.6, (16, 30, 0)), (2.2, (70, 18, 0)), (4, (62, 24, 0))])), anda(g, "cap", 250, 455, 752, 640, 0, **SALA)), fx=slx)),
  (.40, A_("rua_fogo", 640, 400, 1.06, 660, 400, 1.16, act=lambda g: (F_(g, "vel_f", 560, 690, 400, tone=FOGO, rim=rimF, s=3, head=-8, arm2=(130, 14, 0)), F_(g, "dra_f", 780, 690, 385, tone=mix(FOGO, NOI, .2), rim=rimF, s=5, head=6, arm1=(14, -110, 0), arm2=(12, 10, 4))), fx=ffx)),
  (.66, A_("porto", 860, 400, 1.06, 900, 400, 1.14, act=lambda g: (anda(g, "sol", 660, 800, 720, 420, .1, tone=SOL, rim=rimS, s=2), F_(g, "cap_f", 935, 752, 500, tone=SOL, rim=rimS, head=kf(g.t, [(0, 0), (.7, -6), (1.1, 6), (1.5, -6), (1.9, 4), (9, 0)]), arm1=(24, -81, 0), arm2=kf(g.t, [(0, (12, 12, 4)), (.5, (12, 12, 4)), (1.0, (58, 42, 0)), (1.6, (44, 66, 0)), (2.1, (58, 42, 0)), (9, (14, 14, 4))]))), fx=lambda g: (g.fog(200, .22, (190, 200, 170), y1=700), g.light(700, 60, 700, (.10, .08, .03))), w=prw, vig=.4))],
 [(0, A_("praia_vazia", 650, 384, 1.04, 660, 384, 1.10, act=lambda g: trio(g, k={"b": dict(arm1=kf(g.t, [(0, (12, 9, 4)), (1.9, (12, 9, 4)), (2.5, (84, 60, 0)), (9, (84, 56, 0))]))}), fx=prx(lambda g: pball(g, g.t, [(0, 760, 575, 1, 0), (.6, 755, 540, 4, 1), (2.8, 700, 215, 13, 1), (30, 700, 210, 13, 1)], BLU, 585, 30)), w=pvw)),
  (.44, K_("baia", (850, 270, 1.25), (860, 230, 1.5), solda, lambda g: g.water(408, 520, 1.4))),
  (.70, A_("praia_vazia", 640, 420, 1.14, 650, 420, 1.24, act=lambda g: (L_(g, "sol", 520, 745, 470, 1, tone=FRIO, rim=rimB, s=1, arm=kf(g.t, [(0, Am(6, 14, 4)), (.35, Am(92, 14, 0)), (1.2, Am(96, 10, 0)), (1.6, Am(50, 60, 0)), (12, Am(44, 64, 0))]), lean=6), L_(g, "cap", 765, 755, 500, -1, tone=FRIO, rim=rimB, head=kf(g.t, [(0, 0), (.9, 0), (1.5, -10), (12, -10)]))), fx=prx(lambda g: (g.ball(650, 215, 15, BLU, 1), g.reflect(650, 585, 40, BLU, .8, 668))), w=pvw))],
 [(0, A_("praia_vazia", 650, 420, 1.22, 670, 400, 1.36, act=lambda g: L_(g, "cap", 575, 755, 520, 1, tone=FRIO, rim=rimB, head=-10, arm=kf(g.t, [(0, Am(4, 12, 4)), (.5, Am(4, 12, 4)), (1.1, Am(84, 16, 0)), (1.6, Am(78, 40, 0)), (2.1, Am(88, 12, 0)), (12, Am(82, 20, 0))]), lean=4), fx=prx(lambda g: (g.ball(765, 225, 15, BLU, 1), g.reflect(765, 585, 40, BLU, .8, 668))), w=pvw))],
 [(0, A_("praia_vazia", 650, 384, 1.04, 650, 384, 1.06, act=lambda g: trio(g, k={"a": dict(arm2=kf(g.t, [(0, (12, 9, 4)), (1.5, (12, 9, 4)), (1.9, (70, 40, 0)), (9, (70, 40, 0))])), "c": dict(head=(path(g.t, [(0, 700, 0, 0, 0), (1.4, 700, 0, 0, 0), (2.1, 820, 0, 0, 0), (3, 620, 0, 0, 0)])[0] - 650) / 22)}), fx=prx(lambda g: pball(g, g.t, [(0, 700, 210, 14, 1), (1.4, 700, 210, 14, 1), (2.1, 825, 140, 11, 1), (2.8, 640, 170, 18, 1), (9, 640, 175, 19, 1)], BLU, 585, 40)), w=pvw, hand=.4)),
  (.62, A_("praia_vazia", 640, 420, 1.10, 630, 430, 1.32, act=lambda g: (recua(g, "sol", 520, 60, 722, 400, 1, .5, .8, tone=FRIO, rim=rimB, s=1, arm=(96, 60, 0, ease((g.t - .5) / .3))), L_(g, "cap", 670, 756, 480, 1, tone=mix(FRIO, (1.2, 1.3, 1.5), ss(.5, 1.4, g.t)), rim=rimB, head=-10, arm=(96, 74, 10, ease((g.t - .8) / .3)), lean=2 - 7 * ease((g.t - .8) / .4))), fx=vemS(640, 170, 640, 270, 1.5), w=pvw, shake=lambda g: 4 * ss(.6, 1.5, g.t)))],
 [(0, A_("praia_vazia", 650, 384, 1.04, 650, 384, 1.10, act=lambda g: (lambda x: trio(g, tone=FRIO, k={"a": dict(head=(x - 505) / 30, arm2=(60, 40, 0)), "c": dict(head=(x - 650) / 24), "b": dict(head=-(x - 795) / 30, arm1=(70, 60, 0))}))(orbS(g)[0]), fx=orbS_fx, w=pvw)),
  (.64, A_("praia_vazia", 660, 384, 1.08, 680, 384, 1.04, act=lambda g: trio(g, tone=mix(FRIO, NOI, ease(g.t))), fx=prx(lambda g: pball(g, g.t, [(0, 640, 170, 16, 1), (.3, 700, 240, 10, 1), (1.1, 815, 540, 1.8, 1), (1.4, 822, 555, .4, 0)], BLU, 585)), w=pvw))],
 [(0, P("v_velho", 384, 640, 1.05, z2=1.14, fx=velf))],
 [(0, P("v_velho", 370, 560, 1.28, z2=1.42, fx=velf, face=fala(2)))]],
}
ENDP = {2: A_("praia_vazia", 640, 400, 1.06, act=lambda g: F_(g, "cap_c", 600, 760, 520, rim=rimB), fx=lambda g: (g.stars(330, 60), g.ball(700, 200, 12, BLU, 1), g.L.__imul__(np.float32(.42)), g.A.__imul__(np.float32(.55))), w=pvw)}
MUS = {2: ("Anguish", 0)}
# som: (batida, fração ou ("t", s), nome, opções) — nome do catálogo de terror, ou "!nome" = síntese do mix.py; "pas" = passos
SOM = {
2: [(0, 0, "batida_grave_1", {}), (0, 0, "!luz", .6), (1, .05, "pas", (3, .8)), (1, .69, "pas", (3, .3)), (2, 0, "luz_ovni_1", dict(corta=4.5, vol=.9)), (2, .44, "!solda", .8), (2, .72, "swell_stinger", {}), (3, 0, "coracao_som", dict(vol=.9)), (4, ("t", .1), "stab_curto", dict(vol=.7)), (4, .36, "passagem_sombria_2", {}), (4, .97, "susto_1", {}), (5, .02, "luz_vento_estranho", dict(corta=2.6)), (5, .30, "!whoosh_3", .7), (5, .45, "!whoosh_2", .7), (5, .74, "passagem_sombria_3", {}), (6, 0, "sino_sombrio", dict(corta=5, vol=.5))]}
CAMA = {2: [("clima_terror", .8)]}; SEA = {2: .15}
def disco(g, h=300, tone=(.30, .34, .40), rim=None, cob=0.0, **k):
    A2 = lambda s: (lerp(12, 70, cob) + 2 * math.sin(g.T * 3 + s), lerp(9, 104, cob), 0); F_(g, "sol_c", 545, 722, h * .94, tone=tone, rim=rim, s=1, arm2=A2(1), head=-5, **k); F_(g, "sol_c", 820, 724, h * .94, tone=tone, rim=rim, s=2, arm1=A2(2), head=5, flip=1, **k); F_(g, "cap_c", 682, 745, h * 1.05, tone=tone, rim=rim, s=0, arm2=A2(3) if cob else None, head=-3, **k)
PU3 = []
def pulso(g):   # acende e apaga junto com as palavras
    t = g.T - 50; q = 1.0
    for i, (a_, liga) in enumerate(PU3):
        if t >= a_: q = ss(-.02, .22, t - a_) if liga else 1 - ss(-.02, .22, t - a_)
    return q
P2S = dict(tone=P2, rim=rimF)
B_[3] = [
 [(0, A_("disco2", 682, 384, 1.04, 682, 400, 1.12, act=lambda g: disco(g, 330, tone=(.48, .50, .54), rim=((110, 150, 150), 2, -3)), fx=lambda g: (disc_fx(lambda g: .34 + .14 * math.sin(g.T * 5))(g), g.L.__imul__(np.float32(1.22))), w=dkw, par=.5, shake=.6)),
  (.58, A_("disco2", 682, 560, 1.45, 682, 575, 1.62, act=lambda g: disco(g, 330, tone=(.44, .46, .50), rim=((110, 150, 150), 2, -3)), fx=lambda g: (disc_fx(lambda g: .28 + .1 * math.sin(g.T * 5))(g), g.L.__imul__(np.float32(1.15))), w=dkw, par=.5))],
 [(0, A_("praia2", 740, 384, 1.05, 760, 384, 1.12, act=lambda g: (L_(g, "sol", 800, 715, 440, 1, s=1, arm=kf(g.t, [(0, Am(60, 40, 0)), (.9, Am(72, 26, 0)), (1.8, Am(58, 46, 6)), (2.8, Am(70, 30, 0)), (20, Am(62, 40, 0))]), arm2=Am(66, 30, 0), lean=8, **P2S), anda(g, "cap", 480, 640, 752, 500, .1, **P2S)), fx=p2f, w=p2w)),
  (.58, A_("praia2", 560, 400, 1.08, 545, 420, 1.22, act=lambda g: (L_(g, "sol", 600, 735, 440, -1, s=2, crouch=kf(g.t, [(0, .02), (.5, .22), (2.0, .22), (2.9, .02), (12, .02)]), lean=kf(g.t, [(0, 4), (.5, 26), (2.0, 26), (2.9, 3), (12, 3)]), arm=kf(g.t, [(0, Am(10, 20, 4)), (.5, Am(50, 26, 0)), (2.0, Am(50, 26, 0)), (2.9, Am(6, 14, 4)), (12, Am(6, 14, 4))]), arm2=Am(40, 20, 0), **P2S), F_(g, "cap_f", 705, 756, 480, arm2=(24, -81, 0), arm1=(14, 10, 4), **P2S)), fx=p2f, w=p2w))],
 [(0, K_("soldado", (640, 370, 1.08), (640, 330, 1.30), lambda g: (g.L.__imul__(np.array((.62, .72, 1.0), np.float32)), g.stars(200, 20)), lambda g: g.breathe(640, 640, 240, 110, 2.6, .8), face=lambda g, n: dict(blink=0, py=.7 * ss(.4, 1.2, g.t), m=.25 * abs(math.sin(g.T * 8)) if g.t > 1.7 else -.5)))],
 [(0, A_("disco2", 682, 570, 1.9, 682, 384, 1.04, act=lambda g: disco(g, 330), fx=disc_fx(lambda g: .05), w=dkw, ease=1, par=.5)),
  (.60, K_("ventre", (600, 384, 1.06), (740, 384, 1.2), lambda g: (g.dimall(.85), g.glow(673, 387, 140, AMB, .22 + .1 * math.sin(g.T * 40))), lambda g: g.rot(673, 387, 620, .10 * g.t), shake=.8))],
 [(0, K_("ventre", (673, 387, 1.06), (673, 387, 1.45), ventre_up, lambda g: g.rot(673, 387, 620, .3 * g.u), shake=lambda g: .5 + 1.2 * g.u)),
  (.38, A_("disco2", 682, 384, 1.04, 682, 392, 1.12, act=lambda g: (lambda q: disco(g, 330, tone=mix((.26, .30, .36), (.40, .34, .27), q), rim=rimA if q > .4 else None, cob=ease((g.t - .5) / .5) * (.55 + .45 * q)))(pulso(g)), fx=disc_fx(lambda g: pulso(g) * (1 + .06 * math.sin(g.T * 9))), w=dkw, par=.5, shake=lambda g: 1.4 * pulso(g)))],
 [(0, A_("disco2", 682, 540, 1.38, 682, 560, 1.5, act=lambda g: disco(g, 330, tone=(.40, .34, .27), rim=rimA, cob=1 - ease((g.t - .2) / .8)), fx=disc_fx(lambda g: 1 + .08 * math.sin(g.T * 9)), w=dkw, par=.5, shake=1.0)),
  (.5, K_("volta", (670, 250, 1.45), (670, 235, 1.75), lambda g: (g.L.__imul__(np.array((1.35, .95, .50), np.float32)), g.dust(30, (255, 215, 150), .35)), lambda g: g.breathe(670, 560, 120, 140, 2.2, .8), shake=.5))],
 [(0, P("v_velho", 384, 640, 1.05, z2=1.18, fx=velf)),
  (.44, A_("praia2", 780, 384, 1.06, 800, 370, 1.16, act=lambda g: anda(g, "sol", 560, 800, 745, 480, 0, cad=1.5, s=1, arm=(66, 30, 0, ease((g.t - 1.0) / .4)), lean=9, **P2S), fx=lambda g: (p2f(g), pball(g, g.t, [(0, 780, 190, 26, 1), (.7, 780, 185, 22, 1), (1.7, 900, 90, 6, 1), (2.0, 930, 60, .5, 0)], AMB)), w=p2w))]]
ENDP[3] = A_("disco2", 682, 400, 1.06, act=lambda g: disco(g, 330), fx=lambda g: (disc_fx(lambda g: .5)(g), g.L.__imul__(np.float32(.45)), g.A.__imul__(np.float32(.5))), w=dkw, par=.5)
MUS[3] = ("Oppressive_Gloom", 0); CAMA[3] = [("clima_tremor", .9)]; SEA[3] = .14
SOM[3] = [(0, 0, "batida_grave_4", {}), (0, .02, "nave_ameaca", dict(corta=6, vol=.8)), (1, .02, "pas", (3, .6)), (1, .72, "!tecla", .8), (2, .05, "coracao_som", {}), (3, ("t", .05), "susto_2", {}), (3, .05, "!zum", .8), (3, .6, "!zum", .8), (4, .36, "tremor_cresce", dict(vol=.7)), (4, ("w", "acendia.", 1), "batida_media_2", {}), (4, ("w", "apagava.", 1), "!desliga", 1.0), (4, ("w", "acendia.", 2), "batida_grave_2", {}), (5, 0, "coracao_rapido_eco", dict(vol=.8)), (5, .5, "!zum", .6), (6, .02, "sino_sombrio", dict(corta=4, vol=.45)), (6, .46, "pas", (4, .7)), (6, .74, "passagem_sombria_2", {}), (6, .78, "!desliga", .8)]
# ---- 4: a médica
PO = dict(tone=DT_); 
def doen(g, x, h=500, trem_=1.0, **k): F_(g, "vel_f", x + 1.6 * trem_ * math.sin(g.T * 34), 752, h, tone=PT_, s=3, **k)
MAO_P = (26, -112, 0)
B_[4] = [
 [(0, A_("posto_dentro", 715, 384, 1.12, 700, 370, 1.24, act=lambda g: (doen(g, 812, 520, arm1=(16, -110, 0), arm2=(12, 10, 4), head=-6), F_(g, "dra_f", 610, 750, 525, arm2=kf(g.t, [(0, (24, 30, 0)), (1.2, (24, 30, 0)), (2.0, (78, 24, 0)), (12, (74, 28, 0))]), arm1=(24, -81, 0), tone=DT_, s=6, head=5)), fx=pfx)),
  (.56, K_("furos", (632, 420, 1.35), (632, 424, 2.3), lambda g: (g.flick(60, 30, 700, (.3, .22, .1)), g.dust(20, (255, 230, 180), .16)), None, ease=1))],
 [(0, A_("posto_dentro", 700, 384, 1.04, 715, 384, 1.12, act=lambda g: dra(g, 700, .9), fx=pfx)),
  (.55, K_("dra", (680, 370, 1.06), (675, 345, 1.24), lambda g: (g.light(60, 200, 420, (.2, .16, .08)), g.dust(26, (255, 235, 190), .22)), lambda g: g.breathe(680, 620, 260, 110, 2)))],
 [(0, A_("posto_dentro", 690, 384, 1.08, 710, 384, 1.20, act=lambda g: (F_(g, "dra_f", 565, 748, 505, arm2=kf(g.t, [(0, (12, 12, 4)), (.8, (12, 12, 4)), (1.5, (62, 30, 0)), (12, (58, 34, 0))]), arm1=(12, 12, 4), tone=DT_, s=6, head=5), doen(g, 762, 545, 2.0, arm1=(14, -112, 0), arm2=kf(g.t, [(0, (12, 10, 4)), (1.6, (12, 10, 4)), (2.2, (40, 100, 0)), (12, (40, 104, 0))]), head=-5, lean=3)), fx=pfx)),
  (.52, A_("casa_fora", 672, 300, 1.12, 655, 330, 1.35, fx=fora(lambda g: path(g.t, [(0, 800, 80, 7, 1), (1.0, 706, 110, 13, 1), (30, 706, 110, 13, 1)]), lambda g: ss(1.0, 1.7, g.t), 1.6), w=palF)),
  (.80, A_("casa_dentro", 650, 384, 1.10, 630, 420, 1.30, act=rede_act, fx=dentro(lambda g: ss(0, .8, g.t)), w=rede_w))],
 [(0, K_("dra", (675, 350, 1.22), (675, 335, 1.36), lambda g: (g.light(60, 200, 420, (.2, .16, .08)), g.dust(26, (255, 235, 190), .22)), lambda g: g.breathe(680, 620, 260, 110, 2), face=lambda g, n: dict(px=math.sin(g.t * 2.2) * .8)))],
 [(0, K_("dracena", (560, 400, 1.06), (560, 350, 1.2), sky, lambda g: (g.sway(560, 250, 160, 220, 2.2, 1.2, .5), g.breathe(560, 560, 170, 150, 2)))),
  (.36, K_("cilindro", (705, 230, 1.75), (705, 300, 1.15), sky, cilw)), (.68, K_("cilindro", (690, 384, 1.12), (670, 384, 1.04), sky, cilw, par=1.6))],
 [(0, A_("posto_dentro", 715, 384, 1.10, 705, 370, 1.24, act=lambda g: (doen(g, 825, 515, .6, arm1=(14, 14, 4), head=-6), F_(g, "dra_f", 620, 752, 535, arm1=gest(g.T, .2, .8), arm2=gest(g.T, 2.1, .8), tone=DT_, s=6)), fx=pfx)),
  (.68, A_("posto_dentro", 700, 340, 1.45, 700, 330, 1.6, act=lambda g: F_(g, "dra_f", 700, 760, 540, arm1=(24, -81, 0), arm2=kf(g.t, [(0, (12, 12, 4)), (.2, (12, 12, 4)), (.6, (46, 78, 0)), (1.0, (62, 60, 0)), (1.4, (46, 78, 0)), (9, (30, 40, 0))]), tone=DT_, s=6, head=kf(g.t, [(0, 0), (.25, -7), (.6, 7), (.95, -7), (1.3, 5), (1.7, 0), (9, 0)])), fx=pfx))]]
ENDP[4] = A_("posto_dentro", 700, 384, 1.08, act=lambda g: dra(g, 700, .2), fx=lambda g: (pfx(g), g.L.__imul__(np.float32(.36)), g.A.__imul__(np.float32(.5))))
MUS[4] = ("Unseen_Horrors", 0); CAMA[4] = [("clima_subterraneo", .8)]
SOM[4] = [(0, 0, "batida_media_1", {}), (0, .02, "ofego_morrendo", dict(quem="o doente assustado", vol=.5, corta=3)), (0, .57, "batida_aguda_2", dict(vol=.8)), (1, .02, "!lamp", .5), (2, .03, "!respiracao", .4), (2, .53, "luz_ovni_1", dict(corta=3.4, vol=.9)), (2, .69, "!facho", .9), (2, .81, "stab_curto", dict(vol=.8)), (3, .05, "!relogio", .3), (4, .10, "clima_nada", {}), (4, .37, "sobe_e_bate_3", {}), (4, .70, "rangido_tenso", dict(vol=.8)), (5, .66, "batida_grave_3", dict(vol=.9)), (5, .72, "coracao_som", dict(vol=.6))]
SOM[4] = [x for x in SOM[4] if x[2] != "clima_nada"]
# ================= objetos presos na mão e gente deitada
@functools.lru_cache(None)
def obj(n):
    a_, b_, r = {"p_arma": ((30, 215), (1315, 205), 260), "p_panela": ((60, 215), (960, 215), 420)}[n]; s = Sheet(n, dict(a=a_, b=b_), {"corpo": (("a", "b"), (r, r))}, ["corpo"]); s.H = 1000.; s.L = dist(s.J["a"], s.J["b"]); return s
def prop(g, n, A, B, tone=NOI, rim=None):
    """objeto da ponta A até a ponta B (pontos do cenário)"""
    s = obj(n); L = dist(A, B); sc = L / s.L; an = math.atan2(B[1] - A[1], B[0] - A[0]); g.actor(s, {"a": (0, 0), "b": (s.L * math.cos(an), s.L * math.sin(an))}, A[0], A[1], sc * s.H, 1, (0, 0), tone, rim)
def atira(g, x, y, h, arm, arm2, up=0., tone=NOI, rim=None, d=1, lean=3, head=0, crouch=0, L=None, ph=0, amt=0):
    """homem com a espingarda nas duas mãos: a arma liga a mão de trás à da frente"""
    A = E_("hom"); T = g.T; P = A.pose(ph, amt, lean + wob(T, 0, .25), arm, arm2, head, 4 * math.sin(T * 1.9), crouch); sc = h / A.sh.H; pt = lambda p: (x + d * p[0] * sc, y + p[1] * sc); m1, m2 = pt(P["m1"]), pt(P["m2"]); an = math.atan2(m2[1] - m1[1], m2[0] - m1[0]) + up; L = L or h * .62; u = (math.cos(an), math.sin(an)); a_ = (m1[0] - u[0] * L * .30, m1[1] - u[1] * L * .30 - 4); b_ = (a_[0] + u[0] * L, a_[1] + u[1] * L)
    g.shadow(x, y - 2, h * .2, h * .045, .55); g.actor(A.sh, P, x, y, h, d, (0, 0), tone, rim, hide=("ante1", "manga1")); prop(g, "p_arma", a_, b_, tone, rim); g.actor(A.sh, P, x, y, h, d, (0, 0), tone, rim, order=["ante1", "manga1"]); return b_
@functools.lru_cache(None)
def deit(n):
    if n == "neta_dorme": s = Sheet(n, dict(a=(170, 500), b=(1130, 560), o=(500, 372), m=(470, 95)), {"corpo": (("a", "b"), (190, 150)), "braco": (("o", "m"), (58, 60))}, ["braco", "corpo"])
    else: s = Sheet(n, dict(a=(140, 400), b=(1290, 440)), {"corpo": (("a", "b"), (420, 420))}, ["corpo"])
    s.H = 2688.; return s
CAMA_T = (.44, .54, .70)
def deita(g, n, x, y, w, br=1.6, tone=CAMA_T, rim=None, braco=None, sp=1.5, rot_=0.):
    s = deit(n); J = s.J; b_ = br * 2 * math.sin(g.T * sp); c = ((J["a"][0] + J["b"][0]) / 2, (J["a"][1] + J["b"][1]) / 2); R = lambda p: (c[0] + (p[0] - c[0]) * math.cos(rot_) - (p[1] - c[1]) * math.sin(rot_), c[1] + (p[0] - c[0]) * math.sin(rot_) + (p[1] - c[1]) * math.cos(rot_) - b_); P = {"a": R(J["a"]), "b": R(J["b"])}
    if n == "neta_dorme": o = R(J["o"]); l = dist(J["o"], J["m"]); an = math.radians(braco if braco is not None else 12) ; P["o"] = o; P["m"] = (o[0] + l * math.cos(an), o[1] + l * math.sin(an))
    g.actor(s, P, x, y, w, 1, c, tone, rim)
FURO_Q, BRACO_Q = (716, 150), (512, 508)
def quarto(p, al=lambda g: 1.0, col=GRN):
    def f(g):
        g.dimall(.80); g.flick(980, 460, 200, (.35, .22, .08)); x0, y0 = FURO_Q; x1, y1 = BRACO_Q; q, a_ = p(g), al(g); g.glow(x0, 118, 110, col, .6 * a_, 60)
        if q > 0 and a_ > .02: g.beam(x0, y0 - 10, x1, y1, 7, 16, col, 1.05 * a_, q, core=.7, end=.12); g.light(x0 + (x1 - x0) * min(1, q), y0 + (y1 - y0) * min(1, q), 230, (.12, .32, .20), a_)
        if q > .96: g.glow(x1, y1, 60, col, .6 * a_); g.light(x1, y1, 330, (.14, .36, .24), a_)
        g.dust(46, a=.32)
    return f
def cama_a(ac=True, braco=None, dx=0): return lambda g: (deita(g, "avo_acorda" if ac else "avo_dorme", 625 + dx, 508, 560, br=.8 if ac else 1.8, sp=5 if ac else 1.5), deita(g, "neta_dorme", 728 + dx, 588, 430, braco=braco(g) if braco else None))
def fogos(g):
    g.stars(260, 40); 
    for i, (x, t0) in enumerate(((620, .1), (760, .55), (690, 1.0))):
        u = g.t - t0; 
        if 0 < u < .55: g._spark(x + 6 * math.sin(u * 30), lerp(560, 190, u / .55), 3.4, (255, 220, 150), 1.6)
        elif .55 <= u < 1.6: v = u - .55; [g._spark(x + math.cos(j * .524) * 150 * (1 - math.exp(-v * 4)), 190 + math.sin(j * .524) * 150 * (1 - math.exp(-v * 4)) + 60 * v * v, 2.6, [(255, 170, 80), (140, 255, 190), (255, 230, 170)][i], (1 - v / 1.05) * 1.5) for j in range(12)]; g.light(x, 190, 420, (.5, .35, .15), max(0, 1 - v * 2.4))
def quint(ball, d=.95): return lambda g: (g.dimall(d), g.flick(805, 470, 170, (.25, .15, .05)), g.fog(560, .22, (60, 95, 95)), ball(g))
qw = lambda g: palms(g, (130, 180, 190), (1260, 230, 200), amp=2.4)
HT, HR = (.52, .58, .70), ((120, 200, 230), 3, -3)
LZ = (592, 205)
MIRA = (Am(52, 84, 0), Am(98, 12, 0)); BAIXA = (Am(8, 40, 0), Am(26, 44, 0))
def braz(t, ks): i = [kf(t, [(a_, v[j]) for a_, v in ks]) for j in (0, 1)]; return i
B_[5] = [
 [(0, A_("quintal", 430, 384, 1.06, 440, 380, 1.16, act=lambda g: atira(g, 350, 756, 540, *MIRA, up=-.12, tone=HT, rim=HR, lean=-9, head=-7), fx=quint(lambda g: g.ball(*LZ, 17, CY, 1, flare=1.0)), w=qw)),
  (.56, A_("quintal", 440, 330, 1.55, 450, 310, 1.75, act=lambda g: atira(g, 350, 756, 540, *MIRA, up=-.12, tone=HT, rim=HR, lean=-9, head=-7), fx=quint(lambda g: g.ball(*LZ, 17 + 2 * math.sin(g.T * 7), CY, 1, flare=1.0)), w=qw))],
 [(0, K_("telhas", (960, 384, 1.05), (1000, 384, 1.18), lambda g: (night(g), g.ball(990, lerp(90, 240, ease(g.t / 2.5)), 13, CY, 1), g.beam(990, 250, 1010, 620, 8, 80, CY, .9 * ss(2.0, 2.8, g.t), ss(2.0, 3.2, g.t))))),
  (.52, A_("rua_fogo", 650, 400, 1.06, 660, 390, 1.16, act=lambda g: (F_(g, "vel_f", 535, 706, 425, tone=FOGO, rim=rimF, s=3, head=-9, arm2=(130, 14, 0)), F_(g, "mul_f", 775, 712, 425, tone=mix(FOGO, NOI, .2), rim=rimF, s=5, head=8, arm1=kf(g.t, [(0, (14, 10, 0)), (.6, (24, 60, 0)), (9, (24, 70, 0))]))), fx=ffx))],
 [(0, A_("quintal", 420, 384, 1.05, 440, 380, 1.14, act=lambda g: (lambda t: atira(g, lerp(255, 350, ease(t / 1.5)), 756, 540, *braz(t, [(0, BAIXA), (1.9, BAIXA), (2.7, MIRA), (20, MIRA)]), up=kf(t, [(0, .10), (1.9, .10), (2.7, -.12), (20, -.12)]), tone=HT, rim=HR, lean=kf(t, [(0, 4), (1.9, 4), (2.7, -9), (9, -9)]), head=kf(t, [(0, 0), (1.9, 0), (2.7, -6), (9, -6)]), ph=lerp(0, .85, ease(t / 1.5)), amt=max(0, math.sin(math.pi * cl(t / 1.5))) ** .5))(g.t), fx=quint(lambda g: g.ball(*LZ, 16, CY, 1, flare=1.0)), w=qw))],
 [(0, A_("quintal", 440, 384, 1.10, 440, 390, 1.16, act=lambda g: (lambda q: atira(g, 350 - 22 * q, 756, 540, *braz(q, [(0, MIRA), (1, (Am(80, 60, 0), Am(96, 40, 0)))]), up=-.12 - .55 * q, tone=mix(HT, (1.1, .45, .42), ss(1.55, 1.7, g.t)), rim=HR if g.t < 1.6 else ((255, 60, 40), 3, -3), lean=-9 - 5 * q, head=-7 - 8 * q, crouch=.05 * q))(ease((g.t - 1.95) / .35)), fx=quint(lambda g: (g.ball(*LZ, 17 + 8 * ss(1.4, 1.9, g.t), RD if g.t > 1.55 else CY, 1), (g.beam(LZ[0], LZ[1], 338, 452, 6, 16, RD, 1.7, ss(1.86, 1.96, g.t), core=1.0), g.glow(338, 452, 60, RD, 1.2), g.light(338, 452, 500, (.9, .06, .02)), g.flash((255, 60, 40), .7 * (1 - ease((g.t - 1.95) / .5)) if g.t > 1.95 else 0)) if g.t > 1.86 else None)), w=qw, shake=lambda g: 6 * max(0, 1 - abs(g.t - 2.0) / .3)))],
 [(0, K_("vermelho", (470, 384, 1.10), (440, 330, 1.42), lambda g: (g.light(650, 380, 600, (.35, 0, 0), .6 + .4 * math.sin(g.T * 5)), g.flash((255, 40, 30), .7 * (1 - ease(g.t / .4)))), lambda g: g.breathe(700, 420, 170, 130, 2.6, .7), face=dict(blink=0, px=0)))],
 [(0, K_("cama", (520, 400, 1.06), (600, 400, 1.18), lambda g: g.dust(34, (240, 235, 210), .25), lambda g: (g.breathe(600, 500, 130, 80, 2.4, .5), g.breathe(960, 330, 110, 110, 1.6, .3, 2)))),
  (.30, A_("varanda", 590, 390, 1.10, 610, 390, 1.20, act=lambda g: (F_(g, "hom_f", 735, 748, 500, arm1=gest(g.T, .4), arm2=gest(g.T, 2.1), tone=(.84, .78, .66), rim=rimS, s=5, head=-4), L_(g, "cap", 470, 756, 510, tone=(.80, .72, .60), rim=rimS, arm=Am(34, -72, 0), head=3 * math.sin(g.T * 2))), fx=vfx, w=vaw_)),
  (.62, K_("registro", (752, 384, 1.10), (760, 340, 1.35), lambda g: (g.flick(200, 30, 700, (.28, .22, .12)), g.dust(16)), None))]]
ENDP[5] = A_("quintal", 430, 384, 1.06, act=lambda g: atira(g, 350, 756, 540, *MIRA, up=-.12, tone=HT, rim=HR, lean=-9, head=-7), fx=lambda g: (g.L.__imul__(np.float32(.40)), g.ball(592, 90, 10, CY, .6)), w=qw)
MUS[5] = ("Malicious", 0); CAMA[5] = [("clima_fera_longe", .7)]
SOM[5] = [(0, 0, "batida_media_5", {}), (0, .02, "luz_ovni_2", dict(corta=5, vol=.8)), (1, .22, "!facho", .8), (2, .02, "pas", (3, .7)), (2, .5, "destranca", {}), (3, ("t", .1), "coracao_som", dict(vol=.9)), (3, ("t", 1.96), "susto_4", {}), (3, ("t", 1.9), "!raio_v", 1.2), (4, .06, "batida_grave_6", dict(vol=.9)), (4, .14, "sopro_humano", dict(quem="o homem caído")), (4, .3, "coracao_lento", {}), (4, .5, "!respiracao", .4), (5, .63, "gongo", dict(vol=.6))]
SOM[5] = [x if x[2] != "susto_4" else (3, ("t", 1.96), "susto_1", {}) for x in SOM[5]]
# ---------------- 6: a cidade que não dorme
def panelada(g, n, x, y, h, flip=1, off_=0., **k):
    """bate a panela no ritmo do som (3 batidas a cada ~0,33 s)"""
    b_ = abs(math.sin((g.T + off_) * 9.4)); A = E_(n); a1, a2 = (34, -98, 0), (44 + 6 * b_, -84 - 26 * b_, 0); hd = 3 * math.sin((g.T + off_) * 4.7); F_(g, n, x, y, h, arm1=a1, arm2=a2, flip=flip, hip=0, head=hd, **k); P = A.pose(a1, a2, hip=0); sc = h / A.sh.H; m = (x + flip * P["m1"][0] * sc, y + P["m1"][1] * sc); w_ = h * .23; q = g.acts[-1]; prop(g, "p_panela", (m[0] - flip * 4, m[1] - 4), (m[0] + flip * w_, m[1] - 2 + 5 * b_), k.get("tone", NOI), k.get("rim")); ly = ["ante2", "manga2"] if "ante2" in A.sh.tex else ["braco2"]; g.acts.append((*q[:10], ly, q[11]))
B_[6] = [
 [(0, A_("rua_fogo", 655, 400, 1.05, 665, 390, 1.15, act=lambda g: (F_(g, "hom_f", 655, 640, 330, tone=FOGO, rim=rimF, s=1, head=-6) if False else None, F_(g, "vel_f", 520, 716, 440, tone=FOGO, rim=rimF, s=3, head=kf(g.t, [(0, -9), (1.6, 6), (3.2, -9), (6, 4), (12, 0)])), F_(g, "mul_f", 795, 720, 440, tone=mix(FOGO, NOI, .2), rim=rimF, s=5, head=kf(g.t, [(0, 8), (2, -6), (4, 8), (12, 0)]), arm1=(22, 66, 0))), fx=ffx)),
  (.55, K_("rastro", (675, 400, 1.2), (678, 420, 1.42), lambda g: (g.dimall(.85), g.flick(560, 650, 260), g.dust(40, a=.3)), lambda g: (g.breathe(560, 520, 110, 110, 2, .7), g.breathe(800, 520, 110, 110, 2, .7, 2))))],
 [(0, K_("telhas", (960, 384, 1.05), (1000, 384, 1.18), lambda g: (night(g), g.ball(990, lerp(90, 240, ease(g.t / 2.5)), 13, GRN, 1), g.beam(990, 250, 1010, 620, 8, 80, GRN, .9 * ss(2.0, 2.8, g.t), ss(2.0, 3.2, g.t))))),
  (.45, A_("casa_fora", 672, 300, 1.12, 655, 330, 1.35, fx=fora(lambda g: path(g.t, [(0, 800, 80, 7, 1), (.8, 706, 110, 13, 1), (30, 706, 110, 13, 1)]), lambda g: ss(.8, 1.4, g.t), 1.3), w=palF)), (.70, A_("casa_dentro", 650, 384, 1.10, 630, 420, 1.30, act=rede_act, fx=dentro(lambda g: ss(0, 1.0, g.t)), w=rede_w))],
 [(0, A_("rua_fogo", 640, 400, 1.06, 650, 400, 1.14, act=lambda g: (anda(g, "hom", 420, 560, 740, 460, 0, tone=FOGO, rim=rimF), F_(g, "mul_f", 765, 716, 420, tone=mix(FOGO, NOI, .2), rim=rimF, s=5, arm1=kf(g.t, [(0, (20, 10, 0)), (.6, (62, 40, 0)), (1.4, (40, 70, 0)), (9, (50, 60, 0))]))), fx=ffx)),
  (.42, K_("v_fog", (390, 860, 1.4), (390, 800, 1.18), lambda g: (g.fire(392, 1115, 75, 330, 9), g.embers(392, 1000, 230, 700, 60), g.flick(392, 1000, 700, (.22, .11, .03))), lambda g: [g.sway(x, 1000, 55, 110, 2.0, 1.6, .7, i * 1.3) for i, x in enumerate((90, 190, 280, 520, 610, 700))])), (.74, K_("foguete", (680, 384, 1.04), (680, 340, 1.14), fogos, None))],
 [(0, K_("panela", (560, 384, 1.06), (640, 384, 1.20), lambda g: (g.fire(1080, 740, 130, 560, 11), g.embers(900, 640, 330, 600, 50), g.flick(1080, 500, 900, (.2, .1, .03))), lambda g: (g.move(640, 290, 190, 170, 12 * abs(math.sin(g.T * 9.4)), 7 * abs(math.sin(g.T * 9.4))), g.sway(470, 160, 130, 130, 3, 4, 2.2)), shake=1.0)),
  (.48, A_("rua_fogo", 640, 400, 1.06, 640, 380, 1.18, act=lambda g: (lambda b1, b2: F_(g, "hom_f", 640, 750, 520, tone=FOGO, rim=rimF, s=1, arm1=(66 + 8 * b1, 92 + 18 * b1, 0), arm2=(66 + 8 * b2, 92 + 18 * b2, 0), head=4 * b1, hip=-22 * b2))(math.sin(g.T * 9.4), math.sin(g.T * 9.4 + 2.2)), fx=ffx, shake=.8))],
 [(0, A_("porto", 640, 420, 1.08, 600, 420, 1.16, act=lambda g: (F_(g, "mul_f", 500, 700, 380, tone=mix(SOL, NOI, .55), s=5, head=-8), anda(g, "hom", 830, 640, 742, 470, 0, cad=.75, tone=mix(SOL, NOI, .5), head=7, lean=5)), fx=lambda g: (g.L.__imul__(np.array((.62, .62, .74), np.float32)), g.fog(200, .3, (130, 140, 150), y1=700)), w=prw)),
  (.42, K_("fuga", (570, 400, 1.06), (555, 420, 1.24), lambda g: g.fog(250, .5, (110, 140, 140), 1.6), lambda g: (g.water(560, 768, 2, False), g.rot(560, 600, 420, .02 * math.sin(g.T * 1.2)))))],
 [(0, K_("prefeito", (730, 384, 1.06), (740, 384, 1.18), lambda g: g.flick(834, 362, 330), None)),
  (.33, A_("porto", 900, 400, 1.05, 930, 400, 1.12, act=lambda g: (anda(g, "sol", 720, 850, 716, 420, .2, tone=SOL, rim=rimS, s=2), anda(g, "cap", 800, 985, 750, 480, 0, tone=SOL, rim=rimS)), fx=lambda g: (g.fog(200, .22, (190, 200, 170), y1=700), g.light(700, 60, 700, (.10, .08, .03))), w=prw, vig=.4)),
  (.60, A_("praia_vazia", 650, 384, 1.04, 660, 384, 1.12, act=lambda g: trio(g, k={"b": dict(arm1=kf(g.t, [(0, (12, 9, 4)), (1.5, (12, 9, 4)), (2.0, (84, 60, 0)), (9, (84, 56, 0))]))}), fx=prx(lambda g: pball(g, g.t, [(0, 760, 575, 1, 0), (.5, 755, 540, 4, 1), (2.2, 700, 215, 14, 1), (30, 700, 210, 14, 1)], CY, 585, 30)), w=pvw))]]
ENDP[6] = A_("rua_fogo", 655, 400, 1.06, act=lambda g: (F_(g, "vel_f", 520, 716, 440, tone=FOGO, rim=rimF, s=3), F_(g, "mul_f", 795, 720, 440, tone=FOGO, rim=rimF, s=5)), fx=lambda g: (ffx(g), g.L.__imul__(np.float32(.38)), g.A.__imul__(np.float32(.45))))
MUS[6] = ("Clenched_Teeth", 0); CAMA[6] = [("clima_gongo_longe", .7)]
SOM[6] = [(0, 0, "batida_media_6", {}), (0, .02, "!fogo", .8), (0, .5, "!cachorro", .2), (1, .20, "!facho", .8), (1, .48, "luz_ovni_1", dict(corta=2.4, vol=.8)), (1, .72, "stab_curto", dict(vol=.8)), (2, .02, "!fogo", .8), (2, .05, "pas", (3, .6)), (2, .78, "!foguete", .8), (2, .86, "!foguete", .7), (3, .0, "!fogo", .6), (4, .03, "pas", (4, .5)), (4, .42, "!agua", .8), (4, .1, "sino_sombrio", dict(corta=5, vol=.45)), (5, .34, "pas", (3, .6)), (5, .74, "swell_stinger", {})]
# ---------------- 7: a avó e a neta
B_[7] = [
 [(0, A_("quarto", 552, 490, 1.26, 556, 515, 1.40, act=cama_a(True), fx=quarto(lambda g: 1)))],
 [(0, A_("casa_fora", 690, 330, 1.05, 680, 330, 1.18, fx=fora(lambda g: path(g.t, [(0, 860, 150, 3, 1), (4.5, 712, 105, 12, 1), (30, 706, 110, 12, 1)])), w=palF))],
 [(0, A_("casa_fora", 672, 290, 1.4, 655, 330, 1.8, fx=fora(lambda g: (706, 110, 13, 1), lambda g: ss(.3, 1.2, g.t), 1.1), w=palF)),
  (.36, A_("quarto", 660, 300, 1.12, 590, 420, 1.25, act=cama_a(False), fx=quarto(lambda g: ease(g.t / 2.6)), ease=1))],
 [(0, A_("quarto", 480, 470, 2.0, 470, 465, 2.35, act=cama_a(True), fx=quarto(lambda g: 1), shake=.6)), (.55, A_("quarto", 552, 520, 1.40, 556, 505, 1.28, act=cama_a(True), fx=quarto(lambda g: 1)))],
 [(0, A_("quarto", 590, 520, 1.42, 625, 530, 1.60, act=cama_a(True, lambda g: kf(g.t, [(0, 14), (1.5, 14), (2.3, -80), (2.6, -86), (3.2, -163), (20, -166)])), fx=quarto(lambda g: 1)))],
 [(0, A_("quarto", 620, 400, 1.12, 640, 330, 1.10, act=cama_a(True, lambda g: -166), fx=quarto(lambda g: 1 - ease(g.t / .8) if g.t < .8 else 0, lambda g: 1 - ss(.7, 1.3, g.t)), shake=lambda g: 2.5 * max(0, 1 - g.t / .5)))],
 [(0, K_("v_conta", (384, 640, 1.26), (384, 700, 1.08), lambda g: (g.fire(384, 1190, 24, 80, 4), g.flick(384, 1150, 420, (.4, .22, .06)), g.dust(40, (255, 220, 150), .35)), lambda g: (g.sway(270, 520, 90, 130, 5, 6, .8), g.breathe(390, 700, 130, 130, 2), g.sway(180, 900, 90, 120, 2.4, 1.6, .7), g.sway(600, 900, 90, 120, 2.2, 1.8, .6, 2)))), (.62, K_("v_conta", (390, 480, 1.92), (390, 468, 2.10), lambda g: (g.flick(384, 1150, 420, (.4, .22, .06)), g.dust(30, (255, 220, 150), .35)), lambda g: (g.sway(270, 520, 90, 130, 4, 5, .8), g.breathe(390, 700, 130, 130, 2))))]]
ENDP[7] = A_("quarto", 600, 400, 1.08, act=cama_a(False, lambda g: -166), fx=lambda g: (quarto(lambda g: 0, lambda g: .3)(g), g.L.__imul__(np.float32(.45)), g.A.__imul__(np.float32(.5))))
MUS[7] = ("Ice_Flow", 0); CAMA[7] = [("clima_baleia", .7)]
SOM[7] = [(0, 0, "batida_aguda_4", dict(vol=.8)), (0, .02, "luz_ovni_1", dict(corta=4.5, vol=.9)), (1, .1, "luz_ovni_2", dict(corta=4.5, vol=.5)), (2, .05, "!facho", .9), (2, .40, "!facho", .9), (2, .80, "sobe_e_bate_6", dict(vol=.9)), (3, .02, "coracao_rapido_eco", {}), (3, .25, "coracao_rapido_eco", {}), (3, .5, "coracao_rapido_eco", {}), (4, .42, "!pano", .8), (4, .70, "batida_grave_5", dict(vol=.6)), (5, 0, "!desliga", 1.0), (5, .1, "passagem_sombria_1", {}), (6, .02, "!fogo", .4), (6, .6, "sino_sombrio", dict(corta=4, vol=.35))]
# ---------------- 8: a pasta
nov = lambda g: (g.dimall(.8), g.glow(285, 590, 70, (220, 230, 255), .3 + .25 * math.sin(g.T * 4)), g.dust(16))
B_[8] = [
 [(0, K_("pasta", (300, 540, 1.50), (660, 390, 1.22), lambda g: (g.flick(160, 90, 700, (.32, .25, .14)), g.glow(285, 590, 90, (170, 255, 210), .55 + .35 * math.sin(g.T * 5)), g.dust(20, (255, 235, 190), .2)), None, ease=1)), (.50, K_("arquivo", (672, 384, 1.06), (672, 400, 1.40), lambda g: (g.flick(673, 181, 330, (.2, .14, .05)), g.beam(673, 190, 673, 768, 40, 240, (255, 215, 150), .22, 1), g.dust(60, (255, 230, 180), .3)), None, par=2.2))],
 [(0, A_("porto", 880, 400, 1.05, 920, 400, 1.12, act=lambda g: (anda(g, "sol", 680, 860, 716, 420, .3, tone=SOL, rim=rimS, s=2), anda(g, "cap", 760, 1000, 750, 480, 0, tone=SOL, rim=rimS)), fx=lambda g: (g.fog(200, .22, (190, 200, 170), y1=700), g.light(700, 60, 700, (.10, .08, .03))), w=prw, vig=.4)),
  (.36, A_("rua_fogo", 650, 400, 1.06, 660, 390, 1.16, act=lambda g: (F_(g, "vel_f", 535, 706, 425, tone=FOGO, rim=rimF, s=3, head=-9, arm2=(130, 14, 0)), F_(g, "mul_f", 775, 712, 425, tone=mix(FOGO, NOI, .2), rim=rimF, s=5, head=8, arm1=(24, 66, 0))), fx=ffx)),
  (.68, A_("sala_vazia", 560, 384, 1.06, 570, 384, 1.16, act=lambda g: (cor(g, arm1=gest(g.T, 1, .9), arm2=(16, 30, 0)), L_(g, "cap", 455, 752, 640, **SALA)), fx=slx))],
 [(0, A_("praia2", 740, 384, 1.05, 760, 384, 1.12, act=lambda g: (L_(g, "sol", 800, 715, 440, 1, s=1, arm=kf(g.t, [(0, Am(60, 40, 0)), (.9, Am(72, 26, 0)), (1.8, Am(58, 46, 6)), (20, Am(62, 40, 0))]), arm2=Am(66, 30, 0), lean=8, **P2S), F_(g, "cap_f", 640, 752, 490, arm1=(24, -81, 0), head=8, **P2S)), fx=p2f, w=p2w)),
  (.34, K_("registro", (752, 384, 1.10), (770, 330, 1.45), lambda g: (g.flick(200, 30, 700, (.28, .22, .12)), g.dust(16)), None)),
  (.62, A_("varanda", 590, 390, 1.10, 610, 390, 1.20, act=lambda g: (F_(g, "vel_f", 735, 748, 500, arm1=gest(g.T, .4), arm2=gest(g.T, 2.1), tone=(.84, .78, .66), rim=rimS, s=5), L_(g, "cap", 470, 756, 510, tone=(.80, .72, .60), rim=rimS, arm=Am(34, -72, 0), head=3 * math.sin(g.T * 2))), fx=vfx, w=vaw_))],
 [(0, A_("sala_vazia", 600, 340, 1.18, 620, 330, 1.30, act=lambda g: (cor(g, head=kf(g.t, [(0, 0), (1.0, 0), (1.3, -5), (1.7, 5), (2.1, -4), (9, 0)]), arm1=kf(g.t, [(0, (14, 20, 0)), (.9, (14, 20, 0)), (1.4, (76, 40, 0)), (9, (70, 44, 0))])), L_(g, "cap", 470, 752, 640, **SALA, head=kf(g.t, [(0, 0), (1.6, 0), (2.3, 8), (9, 8)]))), fx=slx)), (.62, K_("carimbo", (640, 400, 1.12), (625, 415, 1.34), lambda g: g.dust(20, (255, 230, 180), .2), lambda g: (lambda q: g.move(760, 330, 300, 230, -10 * q, -46 * q))(1 - ss(.35, .47, g.t)), shake=lambda g: 5 * max(0, 1 - abs(g.t - .5) / .16)))],
 [(0, K_("registro", (752, 400, 1.10), (752, 350, 1.32), lambda g: (g.flick(200, 30, 700, (.28, .22, .12)), g.dust(16)), None)), (.5, K_("gaveta", (620, 400, 1.08), (560, 420, 1.30), lambda g: g.dust(26, (230, 240, 220), .22), lambda g: g.sway(850, 330, 260, 160, 6, 2, .6), par=1.4))],
 [(0, K_("pasta", (300, 560, 1.4), (300, 560, 2.0), nov, None))],
 [(0, A_("porto", 760, 420, 1.10, 700, 430, 1.04, act=lambda g: (anda(g, "sol", 920, 700, 716, 420, .2, tone=mix(SOL, NOI, .55), s=1), anda(g, "cap", 1010, 800, 750, 480, 0, cad=.8, tone=mix(SOL, NOI, .5), head=6)), fx=lambda g: (g.L.__imul__(np.array((.62, .62, .74), np.float32)), g.fog(200, .3, (130, 140, 150), y1=700)), w=prw)),
  (.50, A_("casa_fora", 690, 360, 1.05, 680, 340, 1.25, fx=fora(lambda g: path(g.t, [(0, 860, 330, 2, 0), (.5, 830, 260, 5, 1), (1.7, 706, 112, 13, 1), (30, 706, 112, 13, 1)])), w=palF))]]
ENDP[8] = A_("casa_fora", 690, 384, 1.06, fx=lambda g: (fora(lambda g: (706, 112, 12, 1))(g), g.L.__imul__(np.float32(.55)), g.A.__imul__(np.float32(.6))), w=palF)
MUS[8] = ("Mining_by_Moonlight", 0); CAMA[8] = [("clima_desespero", .6)]; SEA[8] = .05
SOM[8] = [(0, 0, "gongo", dict(vol=.8)), (0, .05, "!lamp", .5), (1, .02, "pas", (4, .6)), (1, .37, "!fogo", .6), (1, .70, "!carimbo", .7), (2, .05, "!tecla", .8), (2, .18, "!obturador", .7), (3, .12, "swell_stinger", dict(vol=.7)), (3, ("t", 2.3), "!carimbo", 1.2), (4, .52, "porta_range_curto", dict(vol=.7)), (4, .60, "clima_nada", {}), (5, .02, "batida_grave_2", {}), (5, .3, "coracao_som", dict(vol=.7)), (6, .03, "pas", (4, .4)), (6, .52, "luz_ovni_1", dict(corta=3.5)), (6, .66, "stab_curto", dict(vol=.7))]
SOM[8] = [x for x in SOM[8] if x[2] != "clima_nada"]
TX8 = {8: [(5, .10, 1, "NOVEMBRO DE 1978", 470)]}
def voz(n):
    x, _ = sf.read(f"/tmp/v1/sep/htdemucs/s{n}/vocals.wav", dtype="float32"); x = x.mean(1); m = np.zeros(len(x), np.float32)
    for w in WD[str(n)]: m[int(max(0, w["t0"] - .10) * SR):int((w["t1"] + .16) * SR)] = 1
    k = int(.06 * SR); m = np.convolve(m, np.ones(k) / k, "same").astype(np.float32); return x * m
def build(n):
    v = voz(n); L = len(v); T = L / SR; WS = WD[str(n)]; nb = max(w["b"] for w in WS) + 1; st = [max(0, next(w["t0"] for w in WS if w["b"] == i) - .12) for i in range(nb)]; st[0] = 0; segs = []
    for i in range(nb):
        t0 = st[i]; t1 = st[i + 1] if i + 1 < nb else T; ws = [dict(w=w["w"], t0=w["t0"] - t0, t1=w["t1"] - t0) for w in WS if w["b"] == i]; segs.append(dict(t=t0, d=t1 - t0, words=chunk(ws, 4), hot=LABEL["C"] if (n, i) == (2, 7) else YEL, sh=B_[n][i] if i < nb - 1 else [(0, None)]))
    if n == 3: PU3[:] = [(segs[4]["t"] + w["t0"], w["w"].lower().startswith("ac")) for c in segs[4]["words"] for w in c if w["w"].lower() in ("acendia.", "apagava.")]
    e = np.abs(v); k = int(.04 * SR); ENV[n] = np.sqrt(np.convolve(e ** 2, np.ones(k) / k, "same")); ENV[n] /= np.percentile(ENV[n], 99.5); return v, segs, T
def som(n, v, segs, T):
    L = len(v); B = MX.Bus(L); tr = Terror(T); B.loop("noite_grilos", 0, T, .035); B.drone(0, T, .045, 47)
    if n in SEA: B.loop("mar", 0, T, SEA[n])
    for c, vol in CAMA.get(n, []): tr.cama(c, 0, T, vol)
    for b_, f, nm, o in SOM[n]:
        s = segs[b_]; t = s["t"] + (f * s["d"] if not isinstance(f, tuple) else f[1] if f[0] == "t" else [w["t0"] for c in s["words"] for w in c if w["w"].lower() == f[1]][f[2] - 1])
        if nm == "pas": [B.add("pe", t + i * .5, o[1]) for i in range(o[0])]
        elif nm[0] == "!": B.add(nm[1:], t, o)
        else: tr.ev(nm, t, **o)
    if n == 6:
        s = segs[3]; z = s["t"]; i = 0
        while z < s["t"] + s["d"] - .2: B.add(("panela1", "panela2", "panela3")[i % 3], z, .5); z += .167 if i % 3 else .334; i += 1
    for q, s in enumerate(segs):
        for i, (fr, _) in enumerate(s["sh"]):
            if s["t"] + fr * s["d"] > .1: B.add(("whoosh_1", "whoosh_2", "whoosh_3")[(q + i) % 3], s["t"] + fr * s["d"] - .06, .28)
    tr.ev("batida_media_4", segs[-1]["t"] + .05); mn, off = MUS[n]; mu = MX.mus(L, [(mn, 0, T, off, .85, 1.0)]); WS = WD[str(n)]; sp = []
    for w in WS:
        if sp and w["t0"] - sp[-1][1] < .5: sp[-1][1] = w["t1"]
        else: sp.append([w["t0"], w["t1"]])
    v2, bd = MX.level(v, B.x + tr.render() + mu * MX.duck(v), sp); print(tr.relatorio()); return np.tanh((v2 + bd) * .95).astype(np.float32)
def endcard(n, t):
    im = G(ENDP[n], t, 5, 50 + t, W, H).out(); q = SS.SH[n]["end"]; ws = q.split(); m = (len(ws) + 1) // 2 if len(q) > 16 else len(ws); R_ = [" ".join(ws[:m]), " ".join(ws[m:])]
    for i, l in enumerate(x for x in R_ if x): tx(im, l, 150, W / 2, 560 + i * 175, WHITE, 13, sc=.88 + .12 * back(t / .3), maxw=W * .86)
    s = ease((t - .4) / .25)
    if s > 0: hw, hh = int(450 * s), 82; im[980 - hh:980 + hh, W // 2 - hw:W // 2 + hw] = (205, 24, 30); tx(im, "HISTÓRIA COMPLETA NO CANAL", 84, W / 2, 980, WHITE, 0, a=s, maxw=850)
    tx(im, "Baseado em caso real · narração, vozes e imagens geradas por IA", 28, W / 2, 1120, (215, 225, 220), 3, "inter", a=cl((t - .7) / .3), maxw=860); tx(im, f"Música: {MUS[n][0].replace('_', ' ')}, Kevin MacLeod (incompetech.com), CC BY 4.0", 26, W / 2, 1165, (190, 200, 196), 3, "inter", a=cl((t - .7) / .3), maxw=860); return im
def shot(s, tl): i = max(j for j, (f, _) in enumerate(s["sh"]) if f * s["d"] <= tl + 1e-6); return i, s["sh"][i][0] * s["d"], (s["sh"][i + 1][0] if i + 1 < len(s["sh"]) else 1) * s["d"]
def fr(n, segs, t):
    s = [x for x in segs if x["t"] <= t + 1e-6][-1]; tl = t - s["t"]
    if s["sh"][0][1] is None: return endcard(n, tl)
    i, f0, f1 = shot(s, tl); im = G(s["sh"][i][1], tl - f0, f1 - f0, 50 + t, W, H).out(); caption(im, s["words"], tl, s["hot"], 1440)
    for b_, u0, u1, tt, y in TX8.get(n, []):
        if segs[b_] is s and u0 <= tl / s["d"] <= u1: tx(im, tt, 130, W / 2, y, YEL, 11, a=cl((tl - u0 * s["d"]) / .2), sc=1 + .25 * (1 - ease((tl - u0 * s["d"]) / .2)), maxw=W * .84)
    return im
if __name__ == "__main__":
    m, n = sys.argv[1], int(sys.argv[2]); v, segs, T = build(n)
    if m == "q": [cv2.imwrite(f"/tmp/v1/q{n}_{t}.jpg", cv2.resize(fr(n, segs, float(t)), (720, 1280), interpolation=cv2.INTER_AREA)[:, :, ::-1], [1, 92]) for t in sys.argv[3:]]
    if m == "sheet":
        dt = float(sys.argv[3]) if len(sys.argv) > 3 else 1.3; ts = np.arange(0, T, dt); R = np.zeros((512 * math.ceil(len(ts) / 9), 9 * 288, 3), np.uint8)
        for i, t in enumerate(ts): im = cv2.resize(fr(n, segs, t), (288, 512), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{t:.1f}", (4, 16), 0, .5, (255, 255, 0), 1); y, x = divmod(i, 9); R[y * 512:y * 512 + 512, x * 288:x * 288 + 288] = im
        cv2.imwrite(f"/tmp/v1/sheet{n}.jpg", R[:, :, ::-1], [1, 86]); print(T)
    if m in ("render", "mux"): sf.write(f"/tmp/v1/a{n}.wav", som(n, v, segs, T), SR)
    if m == "part":   # sh2.py part N i de
        i, k = int(sys.argv[3]), int(sys.argv[4]); N = int(T * FPS); a0, a1 = N * i // k, N * (i + 1) // k; o = f"/tmp/v1/r{n}_{i}.mp4"; p = subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {o}".split(), stdin=subprocess.PIPE)
        for f in range(a0, a1): p.stdin.write(fr(n, segs, f / FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0; print("ok", o)
