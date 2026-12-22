"""8 shorts 9:16 nativos (1080x1920), narração própria. python3 shorts.py sheet N.. | N.. | mux N.."""
import sys, os; from film import *; import sscript as SS, mix as MX, soundfile as sf
SR = 44100; W, H = 1080, 1920; WM = None; OUTD = "/home/claude/vs/contos/2026-12/"
def clean(s): return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", s)).strip()
src = open("/home/claude/esp/shorts.py").read(); exec(src[src.index("def squeeze"):src.index("def words_of")]); exec(src[src.index("def words_of"):src.index("# clima de som")])
# ---- luzes verticais
def vr(pr, al=1.0): return lambda g: (g.dimall(.82), g.beam(422, 205, 409, 985, 3, 22, GRN, al, pr(g)), g.glow(422, 205, 110, GRN, .5), g.dust(44, a=.35), (g.glow(409, 985, 110, GRN, .35), g.light(409, 985, 300, (.4, .8, .6))) if pr(g) > .97 else None)
vrw = lambda g: (g.sway(400, 960, 250, 160, 6, 2, .45), g.breathe(400, 980, 90, 70, 1.8))
def vdis(p): return lambda g: (lambda q: (g.L.__imul__(np.float32(.66 + .42 * q)), g.beam(380, 350, 380, 1090, 60, 210, AMB, .7 * q, 1, core=.35), g.glow(380, 345, 260, AMB, .6 * q, 90), g.light(380, 1080, 420, (.6, .38, .12), q), g.fog(900, .3, (60, 80, 85)), g.dust(30)))(p(g))
vdw = lambda g: (g.move(384, 211, 360, 170, 4 * wob(g.T, 1, .5), 5 * wob(g.T, 2, .5)), g.water(840, 1000, 1.6), palms(g, (90, 560, 150), (690, 560, 150)))
def vav(pr, al=lambda g: 1.0): return lambda g: (g.dimall(.80), g.beam(*((472, 160, 330, 990) if g.sh["k"] == "v_avo2" else (506, 148, 392, 985)), 12, 24, CY, .62 * al(g), pr(g), core=.35), g.glow(472 if g.sh["k"] == "v_avo2" else 506, 150, 150, CY, .55 * al(g)), g.dust(40, a=.32))
vaw = lambda g: (g.breathe(330, 1000, 170, 110, 2.8, .28), g.breathe(500, 960, 110, 80, 1.8, .28, 1))
ve = lambda ball: (lambda g: (g.L.__imul__(np.float32(1.12)), g.light(300, 560, 300, (.06, .16, .20)), g.stars(500, 40), g.fog(950, .35), ball(g)))
vew = lambda g: (g.sway(600, 380, 200, 240, 2.6, 2.2, .8), g.breathe(330, 850, 170, 170, 2.4, .7))
vfo = lambda g: (g.fire(392, 1115, 75, 330, 9), g.embers(392, 1000, 230, 700, 60), g.flick(392, 1000, 700, (.22, .11, .03)))
vfw = lambda g: [g.sway(x, 1000, 55, 110, 2.0, 1.6, .7, i * 1.3) for i, x in enumerate((90, 190, 280, 520, 610, 700))]
C1 = 1.04
def P(k, x, y=384, z=C1, x2=None, y2=None, z2=None, fx=None, w=None, **o): return K_(k, (x, y, z), (x2 or x, y2 or y, z2 or z * 1.14), fx, w, **o)
orv = lambda ks, col=BLU: (lambda g: (g.stars(420, 60), pball(g, g.t, ks, col, 455), g.fog(620, .15)))
fam = lambda g: (g.flick(673, 520, 330, (.5, .28, .08)), g.fire(673, 535, 26, 90, 4)); pst = lambda g: (g.flick(160, 90, 700, (.28, .22, .12)), g.dust(20, (255, 235, 190), .2)); dc = lambda g: (g.light(100, 120, 420, (.18, .20, .18)), g.dust(30, (220, 220, 200), .2)); dow = lambda g: (g.breathe(690, 380, 140, 150, 2.6, .5), g.sway(680, 260, 90, 90, 1.6, 1.2, 1.4))
sol = lambda g: (g.light(300, 100, 600, (.25, .2, .1)), g.dust(30, (255, 240, 200), .25)); solw = lambda g: (palms(g, (150, 140, 200), (1180, 110, 200)), [g.move(x, 330, 95, 260, 0, 3.5 * math.sin(g.T * 7 + i * 2)) for i, x in enumerate((560, 690, 850))], g.water(330, 560, 1.4))
trav = lambda g, n: dict(m=.55 + .08 * math.sin(g.T * 21), blink=0, px=0)
def vila(g):   # luz volta e vem
    g.stars(700, 60); g.fog(900, .45); t = g.t - max(0, g.d - 4.2); p = cl((t - 2.2) / 1.7); x, y, r, al = path(t, [(0, 392, 838, .5, 0), (.8, 392, 830, 3, 1), (2.2, 400, 640, 8, 1), (9, 400, 640, 8, 1)]); g.ball(x, y, r + 380 * p ** 3, GRN, al, lit=1.2); g.beam(x, y, x, 1150, 8, 80, GRN, .7 * ss(1.4, 2.1, t) * (1 - p), 1); g.flash((225, 255, 240), ss(.85, 1, p))
B_ = {   # por batida: lista de (fração, tomada)
1: [[(0, P("v_rede", 400, 806, 1.25, y2=820, z2=1.42, fx=vr(lambda g: lerp(.45, 1.0, ease(g.t / (g.d - .3)))), w=vrw))],
    [(0, P("telhas", 960, 384, C1, x2=1000, z2=1.2, fx=lambda g: (night(g), g.ball(990, lerp(100, 230, ease(g.t / 2.5)), 12, GRN, 1), g.beam(990, 240, 1010, 620, 8, 80, GRN, .9 * ss(2.2, 3, g.t), ss(2.2, 3.4, g.t))))), (.5, P("v_rede", 400, 900, 1.45, y2=940, z2=1.6, fx=vr(lambda g: ease(g.t / 2.2) * .5 + .5), w=vrw))],
    [(0, K_("olho", (672, 384, C1), (672, 384, 1.25), olho_fx, None, face=trav, shake=.8))], [(0, P("doente", 690, 384, C1, z2=1.25, fx=dc, w=dow))], [(0, P("cochicho", 470, 400, 1.06, fx=fam))],
    [(0, P("chegada", 700, 400, fx=sol, w=solw, vig=.4)), (.5, P("v_rede", 400, 830, 1.4, y2=806, z2=1.25, fx=vr(lambda g: 1), w=vrw))]],
2: [[(0, K_("v_cap", (384, 640, 1.05), (365, 600, 1.25), lambda g: (g.light(100, 300, 700, (.05, .2, .5), .8 + .3 * math.sin(g.T * 27)), g.stars(420, 40), g.ball(620, 170, 8 + 3 * g.u, BLU, 1)), None, face=dict(blink=0)))],
    [(0, P("sala", 1060, 384, fx=blind)), (.45, P("chegada", 700, 400, fx=sol, w=solw, vig=.4))],
    [(0, P("orla", 470, 384, C1, x2=560, fx=orv([(0, 650, 440, 2, 1), (3.5, 625, 230, 11, 1)]), w=orw)), (.38, P("baia", 860, 300, 1.35, z2=1.5, fx=solda, w=lambda g: g.water(408, 520, 1.4))), (.72, P("homens", 560, 384, 1.08, fx=bl_l()))],
    [(0, P("capceu", 690, 384, C1, z2=1.2, fx=bl_l(1.2), face=lambda g, n: dict(m=-.3)))],
    [(0, P("orla", 900, 384, C1, z2=1.06, fx=orv([(0, 900, 250, 12, 1), (1.5, 900, 250, 12, 1), (2.4, 1060, 150, 12, 1), (3.3, 860, 200, 17, 1)]), w=orw)), (.66, K_("v_cap", (355, 620, 1.6), (355, 600, 1.9), lambda g: g.light(200, 400, 600, (.1, .35, .8), .5 + g.u), None, face=dict(blink=0, px=0), shake=1.2))],
    [(0, P("ombro", 640, 384, C1, x2=560, z2=1.2, fx=lambda g: (g.stars(360, 50), g.ball(lerp(480, 560, g.u), lerp(170, 270, g.u), 14 + 260 * g.u ** 3, BLU, 1), g.flash((190, 220, 255), ss(.88, 1, g.u))), w=omw, shake=lambda g: 3 * g.u)), (.26, P("volta", 670, 384, C1, fx=circ(3.0, 175), face=lambda g, n: dict(blink=0, px=math.cos(g.t * 3 + 3.6)))), (.62, P("aerea", 670, 420, C1, fx=gira))],
    [(0, P("v_velho", 384, 640, 1.05, fx=lambda g: (g.flick(700, 560, 300, (.22, .14, .05), .8), g.dust(18, (255, 225, 170), .18))))], [(0, P("v_velho", 370, 560, 1.3, z2=1.42, fx=lambda g: g.flick(700, 560, 300, (.22, .14, .05), .8), face=spk("b14", .8)))]],
3: [[(0, K_("v_disco", (384, 640, 1.05), (384, 600, 1.16), vdis(lambda g: .25 + .1 * math.sin(g.T * 2)), vdw, par=1.6))], [(0, P("vigia", 560, 384, fx=lambda g: g.stars(400, 90), w=lambda g: g.water(480, 660, 1.5))), (.6, P("caixas", 560, 400, 1.08, fx=lambda g: g.flick(544, 584, 330), w=cx_w))],
    [(0, P("soldado", 640, 384, C1, z2=1.2, fx=lambda g: g.L.__imul__(np.array((.62, .72, 1.0), np.float32)), face=lambda g, n: dict(blink=0, py=.6 * ss(.5, 1.5, g.t), m=.25 * abs(math.sin(g.T * 8)) if g.t > 1.7 else -.5)))],
    [(0, K_("v_disco", (384, 960, 1.6), (384, 420, 1.25), vdis(lambda g: .12), vdw, ease=1, par=1.6)), (.55, P("ventre", 673, 387, C1, fx=lambda g: (g.dimall(.88), g.glow(673, 387, 140, AMB, .25 + .1 * math.sin(g.T * 40))), w=lambda g: g.rot(673, 387, 620, .25 * g.u), shake=1.0))],
    [(0, P("ventre", 673, 387, C1, z2=1.3, fx=ventre_up, w=lambda g: g.rot(673, 387, 620, .3 * g.u))), (.42, K_("v_disco", (384, 660, 1.05), (384, 640, 1.12), vdis(lambda g: puls3(g.T)), vdw))],
    [(0, P("ambar", 670, 384, C1, fx=lambda g: g.dust(40, (255, 220, 160), .4), w=lambda g: g.breathe(670, 380, 90, 120, 2, .8))), (.5, P("soldado", 640, 384, 1.15, fx=lambda g: g.dimall(.75 + .3 * math.sin(g.T * 3)), face=trem(.1, blink=0, py=.6)))],
    [(0, P("v_velho", 384, 640, 1.05, fx=lambda g: (g.flick(700, 560, 300, (.22, .14, .05), .8), g.dust(18, (255, 225, 170), .18)))), (.55, K_("v_disco", (384, 640, 1.14), (384, 660, 1.05), vdis(lambda g: 1 - ss(.55, .75, g.u)), vdw))]],
4: [[(0, P("examina", 900, 384, C1, fx=lambda g: g.dust(20), w=lambda g: g.sway(900, 420, 200, 200, 2.2, 1.0, 3.2), face=dict(blink=None, px=0))), (.55, P("furos", 632, 420, 1.5, y2=424, z2=1.9, fx=lambda g: g.flick(60, 30, 700, (.3, .22, .1))))], [(0, P("posto", 640, 384, C1, x2=600, fx=lambda g: (g.light(1023, 200, 260, (.15, .22, .2), .8 + .2 * (math.sin(g.T * 33) > -.6)), g.fog(560, .3)))), (.5, P("v_dra", 390, 640, 1.05, fx=lambda g: g.dust(20)))],
    [(0, P("doente", 690, 384, fx=dc, w=lambda g: g.sway(680, 380, 160, 220, 2.2, 1, 3.2))), (.45, P("examina", 600, 384, C1, x2=760, fx=lambda g: g.flick(72, 133, 420, (.18, .15, .05)))), (.8, P("teto", 705, 384, C1, fx=lambda g: (g.dimall(.85), g.ball(705, 260, 9, GRN, 1), g.beam(705, 270, 690, 700, 10, 60, GRN, .8, 1))))],
    [(0, P("dra", 675, 384, C1, fx=lambda g: g.dust(26, (255, 235, 190), .22)))],
    [(0, P("dracena", 560, 384, C1, fx=sky, w=lambda g: g.breathe(560, 560, 170, 150, 2))), (.32, P("t2", 672, 384, C1, z2=1.2, face=lambda g, n: dict(m=.35 * ss(.3, 1.2, g.t), py=.5, blink=0))), (.5, P("cilindro", 700, 384, C1, y2=330, z2=1.2, fx=sky, w=cilw))],
    [(0, P("recusa", 677, 384, C1, z2=1.25, fx=lambda g: g.dust(16))), (.62, P("v_dra", 390, 600, 1.2, z2=1.35, fx=lambda g: g.dust(20), face=dict(px=0)))]],
5: [[(0, K_("v_esp", (384, 640, 1.05), (400, 560, 1.18), ve(lambda g: g.ball(690, 125, 19, CY, 1, flare=1.2)), vew))], [(0, P("telhas", 560, 384, C1, fx=lambda g: (night(g), pball(g, g.t, [(0, 420, 120, 7, 1), (2.2, 640, 150, 9, 1), (4, 640, 320, 11, 1)], CY)))), (.55, P("rastro", 680, 384, C1, y2=420, fx=lambda g: (g.beam(681, 80, 672, 520, 40, 190, GRN, .3, 1, core=.1), g.flick(560, 650, 200), g.dust(40, a=.35))))],
    [(0, K_("v_esp", (300, 560, 1.7), (460, 420, 1.35), ve(lambda g: g.ball(690, 125, 19, CY, 1)), vew))],
    [(0, K_("v_esp", (384, 600, 1.1), (384, 590, 1.2), ve(lambda g: (g.ball(690, 125, 19 + 7 * ss(1.5, 2.0, g.t), RD if g.t > 1.6 else CY), (g.beam(690, 125, 300, 760, 6, 18, RD, 1.6, 1, core=1.0), g.flash((255, 60, 40), .75 * (1 - ease((g.t - 2.0) / .35))), g.light(384, 700, 700, (.9, .05, 0))) if g.t > 2.0 else None)), vew, shake=lambda g: 5 * ss(1.95, 2.05, g.t)))],
    [(0, P("vermelho", 480, 384, 1.10, x2=440, y2=330, z2=1.35, fx=lambda g: (g.light(650, 380, 600, (.35, 0, 0), .6 + .4 * math.sin(g.T * 5)), g.flash((255, 40, 30), .7 * (1 - ease(g.t / .4)))), w=lambda g: g.breathe(700, 420, 170, 130, 2.6, .7), face=dict(blink=0, px=0)))],
    [(0, P("cama", 500, 400, C1, fx=lambda g: g.dust(34, (240, 235, 210), .25), w=lambda g: (g.breathe(600, 500, 130, 80, 2.4, .5), g.breathe(960, 330, 110, 110, 1.6, .3, 2)))), (.33, P("pasta", 677, 384, fx=pst)), (.7, P("registro", 780, 384, C1, x2=826, fx=lambda g: (g.flick(200, 30, 700, (.28, .22, .12)), g.dust(16))))]],
6: [[(0, K_("v_fog", (392, 806, 1.25), (392, 850, 1.45), vfo, vfw))], [(0, P("telhas", 960, 384, C1, x2=1000, z2=1.2, fx=lambda g: (night(g), g.ball(990, lerp(100, 230, ease(g.t / 2.5)), 12, GRN, 1), g.beam(990, 240, 1010, 620, 8, 80, GRN, .9 * ss(2.2, 3, g.t), ss(2.2, 3.4, g.t))))), (.55, P("v_rede", 400, 806, 1.25, y2=850, z2=1.4, fx=vr(lambda g: ease(g.t / 2.5)), w=vrw))],
    [(0, P("rastro", 680, 400, C1, fx=lambda g: (g.beam(681, 80, 672, 520, 40, 190, GRN, .3, 1, core=.1), g.flick(560, 650, 200), g.dust(40, a=.35)))), (.42, K_("v_fog", (390, 860, 1.4), (390, 800, 1.2), vfo, vfw)), (.72, P("foguete", 680, 384, C1, fx=fogos))], [(0, P("panela", 560, 384, C1, x2=640, fx=lambda g: (g.fire(1080, 740, 130, 560, 11), g.embers(900, 640, 330, 600, 50), g.flick(1080, 500, 900, (.2, .1, .03))), w=lambda g: (g.move(640, 290, 190, 170, 12 * abs(math.sin(g.T * 9.4)), 7 * abs(math.sin(g.T * 9.4))), g.sway(470, 160, 130, 130, 3, 4, 2.2)), shake=1.0))],
    [(0, P("fuga", 560, 384, C1, y2=420, z2=1.2, fx=lambda g: g.fog(250, .5, (110, 140, 140), 1.6), w=lambda g: (g.water(560, 768, 2, False), g.rot(560, 600, 420, .02 * math.sin(g.T * 1.2)))))],
    [(0, P("prefeito", 720, 384, C1, fx=lambda g: g.flick(834, 362, 330))), (.33, P("vigia", 560, 384, C1, fx=lambda g: g.stars(400, 90), w=lambda g: g.water(480, 660, 1.5))), (.62, P("orla", 440, 384, C1, x2=540, fx=orv([(0, 640, 440, 2, 0), (.6, 635, 400, 4, 1), (3.5, 610, 210, 13, 1)], CY), w=orw))]],
7: [[(0, K_("v_avo2", (370, 806, 1.25), (330, 850, 1.45), vav(lambda g: 1), vaw, face=lambda g, n: dict(blink=0, px=.8 * math.sin(g.T * 2.4))))], [(0, P("ilha", 640, 384, C1, fx=lambda g: g.fog(120, .2, (150, 150, 130), y1=400), w=isl, vig=.4)), (.5, P("v_avo", 384, 800, 1.3, y2=780, z2=1.2, fx=vav(lambda g: 0, lambda g: .1), w=vaw))],
    [(0, K_("v_avo", (440, 420, 1.35), (400, 800, 1.25), vav(lambda g: ease(g.t / (g.d - .8))), vaw, ease=1))], [(0, K_("v_avo2", (330, 890, 1.8), (320, 890, 2.1), vav(lambda g: 1), vaw, shake=.6, face=lambda g, n: dict(blink=0, px=.8 * math.sin(g.T * 2.4))))], [(0, P("avo2", 645, 440, 1.6, z2=1.85, fx=avo_fx(lambda g: 1), w=lambda g: (avw(g), (lambda p: g.move(690, 455, 70, 42, -22 * p, -4 * p))(ease((g.t - 2.0) / .8))), face=dict(blink=0)))],
    [(0, K_("v_avo", (420, 640, 1.2), (400, 640, 1.05), vav(lambda g: 1 - ease(g.t / 1.0), lambda g: 1 - .85 * ease((g.t - .5) / .8)), vaw))], [(0, K_("v_conta", (384, 640, 1.30), (384, 720, 1.10), lambda g: (g.fire(384, 1190, 24, 80, 4), g.flick(384, 1150, 420, (.4, .22, .06)), g.dust(40, (255, 220, 150), .35)), lambda g: (g.sway(270, 520, 90, 130, 5, 6, .8), g.breathe(390, 700, 130, 130, 2))))]],
8: [[(0, P("registro", 800, 384, 1.06, z2=1.2, fx=lambda g: (g.flick(200, 30, 700, (.28, .22, .12)), g.dust(16)))), (.45, P("arquivo", 672, 384, C1, z2=1.35, fx=arq, par=2))], [(0, P("chegada", 700, 400, fx=sol, w=solw, vig=.4)), (.4, P("telhas", 560, 384, C1, fx=lambda g: (night(g), pball(g, g.t, [(0, 420, 120, 7, 1), (2.2, 640, 150, 9, 1), (4, 640, 320, 11, 1)], CY)))), (.72, P("pasta", 677, 384, fx=pst))],
    [(0, P("vigia", 560, 384, C1, fx=lambda g: (g.stars(400, 90), pball(g, g.t, [(0, 420, 420, 2, 1), (3, 620, 200, 8, 1)], CY, 480)), w=lambda g: g.water(480, 660, 1.5))), (.55, P("entrevista", 1000, 384, C1, x2=960, vig=.4))], [(0, P("carimbo", 640, 400, 1.06, w=lambda g: (lambda q: g.move(760, 330, 300, 230, -10 * q, -46 * q))(1 - ss(1.6, 1.72, g.t)), shake=lambda g: 5 * max(0, 1 - abs(g.t - 1.78) / .16)))],
    [(0, P("registro", 440, 384, 1.06, x2=826, z2=1.1, fx=lambda g: (g.flick(200, 30, 700, (.28, .22, .12)), g.dust(16)))), (.5, P("gaveta", 640, 384, C1, fx=lambda g: g.dust(26, (230, 240, 220), .22), w=lambda g: g.sway(850, 330, 260, 160, 6, 2, .6)))], [(0, P("pasta", 300, 560, 1.5, z2=1.8, fx=lambda g: (g.dimall(.8), g.glow(285, 590, 70, (220, 230, 255), .3 + .25 * math.sin(g.T * 4)))))], [(0, K_("v_vila", (384, 672, 1.05), (392, 640, 1.18), vila, None, par=1.5, shake=lambda g: 3 * ss(g.d - 1.6, g.d, g.t)))]]}
ENDP = {1: ("v_rede", (400, 700, 1.1)), 2: ("v_cap", (384, 640, 1.1)), 3: ("v_disco", (384, 640, 1.08)), 4: ("v_dra", (390, 640, 1.1)), 5: ("v_esp", (384, 640, 1.08)), 6: ("v_fog", (384, 700, 1.08)), 7: ("v_avo", (384, 700, 1.08)), 8: ("v_heroi", (384, 640, 1.06))}
MUS = {1: ("Return_of_Lazarus", 0), 2: ("Anguish", 0), 3: ("Dark_Walk", 0), 4: ("Nerves", 0), 5: ("Malicious", 0), 6: ("Clenched_Teeth", 0), 7: ("Ice_Flow", 0), 8: ("Mining_by_Moonlight", 0)}
# efeitos: (batida, fração, som, volume[, dur])
IMP = [("tambor_impacto", .9), ("stinger_3", .55)]
FXS = {1: [(0, 0, "facho", .9), (0, .3, "luz", .7), (1, .3, "facho", .8), (1, .55, "luz", .7), (2, 0, "grito", .5), (2, 0, "tambor_impacto", 1.0), (2, .1, "coracao_rapido", .5, 6), (3, 0, "respiracao", .5, 3), (4, .55, "stinger_3", .6), (4, .55, "tambor_impacto", .7), (5, .5, "facho", .8), (5, .7, "luz", .8)],
 2: [(0, 0, "solda", .6), (0, .5, "luz", .5), (1, 0, "passos", .3, 3), (2, 0, "luz", .8), (2, .38, "solda", .8), (3, 0, "coracao", .5, 3), (4, 0, "tambor_impacto", .8), (4, .35, "whoosh_grave", .9), (4, .66, "stinger_3", .7), (4, .75, "riser", .6), (5, 0, "solda", .6), (5, .2, "tambor_impacto", 1.0), (5, .24, "explosao", .5), (5, .4, "whoosh_3", .7), (5, .6, "whoosh_2", .8), (5, .75, "whoosh_3", .7), (5, .92, "desliga", .7)],
 3: [(0, 0, "zum", .9, 7), (1, .6, "tecla", .8), (2, 0, "coracao", .5, 4), (2, .8, "riser", .4), (3, 0, "zum", .9, 8), (3, .5, "tambor_impacto", .6), (4, 0, "zum", .8, 8), (4, .3, "riser", .4), (4, .42, "whoosh_boom", .8), (4, .42, "tambor_impacto", .9), (5, 0, "zum", .7, 5), (5, 0, "coracao_rapido", .5, 5), (6, .55, "zum", .6, 3), (6, .8, "desliga", 1.4)],
 4: [(0, .5, "respiracao", .5, 3), (1, 0, "lamp", .6), (2, 0, "respiracao", .5, 3), (2, .8, "facho", .8), (3, 0, "relogio", .4, 3), (4, .32, "coracao", .5, 3), (4, .5, "tambor_impacto", .9), (4, .5, "stinger_3", .6), (4, .55, "rangido", .3, 3), (5, .62, "tambor_impacto", .7)],
 5: [(0, .1, "luz", .8), (0, .5, "tecla", .9), (1, .1, "luz", .7), (1, .55, "facho", .8), (2, .5, "tecla", 1.0), (3, 0, "coracao_rapido", .6, 2), (3, ("t", 1.95), "raio_v", 1.3), (3, ("t", 1.98), "tambor_impacto", 1.1), (4, 0, "porta_chute", 1.0), (4, .1, "coracao", .5, 5), (5, .7, "carimbo", .9)],
 6: [(0, 0, "fogo", 1.0), (1, .25, "facho", .9), (1, .6, "luz", .7), (2, .4, "fogo", .9, 3), (2, .72, "foguete", .8), (2, .78, "foguete", .8), (2, .85, "foguete", .7), (3, 0, "fogo", .8), (4, 0, "agua", .8), (5, .62, "luz", .9), (5, .8, "stinger_3", .5)],
 7: [(0, 0, "facho", .8), (0, .2, "luz", .8), (1, .5, "respiracao", .35, 3), (2, 0, "facho", .9), (2, .4, "luz", .9), (3, 0, "coracao_rapido", .55, 6), (4, .4, "pano", .8), (5, 0, "desliga", 1.0), (5, .1, "whoosh_grave", .9), (6, 0, "respiracao", .2, 3)],
 8: [(0, .45, "lamp", .6), (1, .4, "luz", .7), (1, .72, "carimbo", .9), (2, .1, "luz", .7), (2, .3, "obturador", .8), (3, ("t", 1.72), "carimbo", 1.3), (4, .5, "rangido", .6, 2), (5, 0, "stinger_3", .6), (5, 0, "tambor_impacto", .8), (6, .3, "luz", .9), (6, .75, "riser", .7), (6, .93, "tambor_impacto", 1.1)]}
NARR = MX.rd(D + "narr.wav"); SEA = {2: .16, 3: .18, 8: .05}
PT = []
def puls3(T):
    q = 1.0 if not PT or T < PT[0] else 0
    if PT: q = ss(-.05, .3, T - PT[0]) if T < PT[1] else 1 - ss(-.05, .3, T - PT[1]) if T < PT[2] else ss(-.05, .3, T - PT[2])
    return q if PT and T >= PT[0] - .3 else 1.0
def build(n):
    cfg = SS.SH[n]; segs = []; t = 0.0; voc = []
    for i, tx_ in enumerate([*cfg["b"], None]):
        if isinstance(tx_, tuple):
            k = tx_[1]; t0, t1 = SEG[k]; y = NARR[int(t0 * SR):int((t1 + .5) * SR)]; d = len(y) / SR; q = dict(t=t, d=d, t0=t0, words=chunk([{"w": c["w"], "t0": c["t0"] - t0, "t1": c["t1"] - t0} for c in CAPS if c["k"] == k], 4), hot=LABEL["C"])
        else:
            key = "END" if tx_ is None else f"s{n}_{i}"; x = squeeze(MX.rd(D + f"svox/{key}.wav"), .75, .62); x = x / (np.abs(x).max() + 1e-9) * .85; tail = 2.8 if tx_ is None else .75 if n == 1 else 1.0 if (n == 8 and i == 6) else .5; d = len(x) / SR + tail; y = np.zeros(int(d * SR), np.float32); y[:len(x)] = x[:len(y)]; q = dict(t=t, d=d, t0=None, words=chunk(words_of(x, tx_ or SS.END, key), 4), hot=YEL)
        q["sh"] = [(0, None)] if tx_ is None else B_[n][i]; segs.append(q); voc.append(y); t += len(y) / SR
    if n == 3: PT[:] = [50 + segs[4]['t'] + w['t0'] for c in segs[4]['words'] for w in c if norm(w['w']) in ('acendia', 'apagava')][:3]
    v = np.concatenate(voc); L = len(v); B = MX.Bus(L); T = L / SR; B.loop("noite_grilos", 0, T, .045); B.drone(0, T, .05, 47); B.loop("vento", 0, T, .04)
    if n in SEA: B.loop("mar", 0, T, SEA[n])
    for e in FXS[n]: s = segs[e[0]]; B.add(e[2], s["t"] + (e[1][1] if isinstance(e[1], tuple) else e[1] * s["d"]), e[3], md=e[4] if len(e) > 4 else None)
    if n == 6:
        s = segs[3]; z = s["t"]; i = 0
        while z < s["t"] + s["d"] - .2: B.add(("panela1", "panela2", "panela3")[i % 3], z, .6); z += .167 if i % 3 else .334; i += 1
    for q, s in enumerate(segs):
        for fr, _ in s["sh"]:
            if s["t"] + fr * s["d"] > .1: B.add(("whoosh_1", "whoosh_2", "whoosh_3")[q % 3], s["t"] + fr * s["d"] - .06, .42)
    [B.add(nm, segs[-1]["t"], g) for nm, g in IMP]; B.add("tambor_impacto", 0, .9); B.add("stinger_3", 0, .4)
    mn, off = MUS[n]; mu = MX.mus(L, [(mn, 0, T, off, .85, 1.0)]); v2, bd = MX.level(v, B.x + mu * MX.duck(v), [(s["t"], s["t"] + s["d"] - .4) for s in segs]); return segs, np.tanh((v2 + bd) * .95).astype(np.float32), T
def endcard(n, t, T):
    k, c = ENDP[n]; g = G(K_(k, c, (c[0], c[1], c[2] * 1.06), lambda g: (g.L.__imul__(np.float32(.34)), g.dust(30)), None, vig=.7), t, 5, T, W, H); im = g.out(); q = SS.SH[n]["end"]; ws = q.split(); m = (len(ws) + 1) // 2 if len(q) > 16 else len(ws); R_ = [" ".join(ws[:m]), " ".join(ws[m:])]
    for i, l in enumerate(x for x in R_ if x): tx(im, l, 150, W / 2, 620 + i * 175, WHITE, 13, sc=.88 + .12 * back(t / .3), maxw=W * .9)
    s = ease((t - .4) / .25)
    if s > 0: hw, hh = int(480 * s), 82; im[1040 - hh:1040 + hh, W // 2 - hw:W // 2 + hw] = (205, 24, 30); tx(im, "HISTÓRIA COMPLETA NO CANAL", 84, W / 2, 1040, WHITE, 0, a=s, maxw=900)
    tx(im, "Baseado em caso real · narração, vozes e imagens geradas por IA", 28, W / 2, 1190, (215, 225, 220), 3, "inter", a=cl((t - .7) / .3), maxw=980); tx(im, f"Música: {MUS[n][0].replace('_', ' ')}, Kevin MacLeod (incompetech.com), CC BY 4.0", 26, W / 2, 1235, (190, 200, 196), 3, "inter", a=cl((t - .7) / .3), maxw=980); return im
def sframe(n, segs, t):
    s = [x for x in segs if x["t"] <= t + 1e-6][-1]; tl = t - s["t"]
    if s["sh"][0][1] is None: im = endcard(n, tl, 50 + t)
    else:
        i = max(j for j, (f, _) in enumerate(s["sh"]) if f * s["d"] <= tl + 1e-6); f0 = s["sh"][i][0] * s["d"]; f1 = s["sh"][i + 1][0] * s["d"] if i + 1 < len(s["sh"]) else s["d"]; im = G(s["sh"][i][1], tl - f0, f1 - f0, s["t0"] + tl if s["t0"] else 50 + t, W, H).out()
    caption(im, s["words"], tl, s["hot"], 1470); return im
def lab(segs, t): s = [x for x in segs if x["t"] <= t][-1]; i = max(j for j, (f, _) in enumerate(s["sh"]) if f * s["d"] <= t - s["t"] + 1e-6); q = s["sh"][i][1]; return q["k"] if q else "END"
if __name__ == "__main__":
    m = sys.argv[1]
    for n in map(int, sys.argv[2:]):
        segs, au, tot = build(n); sf.write(f"/tmp/claude-0/s_{n}.wav", au, SR)
        if m == "sheet":
            ts = np.arange(0, tot, 1.7); R = np.zeros((384 * ((len(ts) + 9) // 10), 2160, 3), np.uint8)
            for i, t in enumerate(ts): im = cv2.resize(sframe(n, segs, t), (216, 384), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{t:.1f} {lab(segs, t)}", (4, 14), 0, .42, (255, 255, 0), 1); y, x = divmod(i, 10); R[y * 384:y * 384 + 384, x * 216:x * 216 + 216] = im
            cv2.imwrite(f"/tmp/claude-0/s_{n}.jpg", R[:, :, ::-1], [1, 86]); print(n, round(tot, 1), flush=True)
        if m == "render":
            o = D + f"short{n}.mp4"; p = subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p {o}.part.mp4".split(), stdin=subprocess.PIPE)
            for i in range(int(tot * FPS)): p.stdin.write(sframe(n, segs, i / FPS).tobytes())
            p.stdin.close(); assert p.wait() == 0; os.rename(o + ".part.mp4", o); m2 = True
        if m in ("render", "mux"):
            subprocess.run(f"ffmpeg -nostdin -loglevel error -y -i {D}short{n}.mp4 -i /tmp/claude-0/s_{n}.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 44100 -af loudnorm=I=-14:TP=-1.5 -movflags +faststart -shortest {OUTD}Colares_short{n}.mp4", shell=True, check=True); print("short", n, round(tot, 1), flush=True)
