"""CONTOS SOMBROSOS — 'Se o Seu Tio Bater na Porta na Lua Cheia… NÃO ABRA' (LONGO 16:9). Uma cena por fala (SC[k])."""
import sys; sys.path.insert(0, "/home/claude/lobi")
import cast  # elenco novo (tio, tonho, voce) e chapéus/bigode
from base import *
import base as BB
import wolf as WF
BB.BOX = {"casa_noite": ("casa_noite", 0, 140, 1024), "casa_dia": ("casa_dia", 0, 200, 1024), "cozinha": ("cozinha", 0, 260, 1024), "cerca": ("cerca", 0, 250, 1024),
         "galinheiro": ("galinheiro", 0, 60, 1024), "canavial": ("canavial", 0, 150, 1024), "quarto": ("quarto", 0, 240, 1024), "portao": ("portao", 0, 260, 1024),
         "serra": ("serra", 0, 250, 1024), "janela_fora": ("janela_fora", 0, 180, 1024)}
BB.LABEL = {"T": ("TIO ZÉ", (255, 200, 120)), "O": ("SEU TONHO", (190, 230, 140)), "L": ("NA PORTA", CYAN)}
BB.LBL_K = {"e11": ("NA PORTA", RED)}
SHORT = False
GOLD = (255, 200, 60)
def scr_draw(img, fn):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); fn(c)
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); img.alpha_composite(Image.fromarray(np.dstack([a[:, :, [2, 1, 0]], a[:, :, 3]]), "RGBA"))
def hour(img, s, t): tag(img, s, t, (12, 12, 16), YEL, 90)
def P(name, exp, **k): return dict(name=name, exp=exp, **k)
# ---------------- cenas-base ----------------
SCR = [(-150, 260, -110, 520), (-120, 250, -80, 540), (-90, 270, -50, 500), (60, 300, 100, 600), (90, 290, 130, 620), (120, 310, 160, 590), (-40, 520, 0, 780), (-10, 530, 30, 800), (20, 510, 60, 760)]
def door(F_, T, t, z=1.0, cy=560, scratch=0.0, shake=0.0, day=False, bulge=0.0, bar=True):
    F_.bg("cozinha", z, 970, cy, shake=shake, dim=1.35 if day else 0.85, tint=(1.15, 1.05, .9) if day else (.8, .85, 1.1))
    c = F_.ctx(); dx = 970 + (6 * math.sin(T * 70) * bulge)
    if bar:   # tranca de madeira atravessada
        c.rectangle(760, 600, 420, 46); c.set_source_rgb(.36, .24, .14); c.fill_preserve(); c.set_source_rgb(.15, .09, .05); c.set_line_width(4); c.stroke()
    n = scratch * len(SCR)
    for i, (x0, y0, x1, y1) in enumerate(SCR):
        u = max(0, min(1, n - i))
        if u <= 0: continue
        c.move_to(dx + x0, y0); c.line_to(dx + x0 + (x1 - x0) * u, y0 + (y1 - y0) * u); c.set_source_rgba(.85, .78, .62, .9); c.set_line_width(7); c.stroke()
        c.move_to(dx + x0 + 3, y0 + 2); c.line_to(dx + x0 + (x1 - x0) * u + 3, y0 + (y1 - y0) * u + 2); c.set_source_rgba(.1, .06, .03, .8); c.set_line_width(3); c.stroke()
    F_.flush()
    if not day: glow(F_.img, 1440, 640, 520, (255, 160, 70), .14 + flick(T, .08)); dark(F_.img, .7, 970, 560, 300, 1150)
def gap(F_, T, t, feet=0.0, paws=0.0, z=1.0):
    F_.blank((10, 8, 8)); im = F_.img; d = ImageDraw.Draw(im)
    for k in range(9): d.rectangle((k * 230 - 20, 0, k * 230 + 200, 700), fill=(48 + k % 2 * 6, 32, 22))   # tábuas da porta
    for k in range(9): d.line((k * 230 - 20, 0, k * 230 - 20, 700), fill=(20, 12, 8), width=8)
    d.rectangle((0, 700, W, 760), fill=(230, 236, 255)); d.rectangle((0, 760, W, H), fill=(36, 26, 20))
    for k in range(-2, 12): d.line((k * 220, 760, k * 220 - 300, H), fill=(22, 15, 10), width=5)
    def f(c):
        c.save(); c.translate(960, 730); c.scale(z, z); c.translate(-960, -730)
        if feet > 0:
            for i, x in enumerate((780 + 30 * math.sin(T * 1.5), 1130 - 30 * math.sin(T * 1.5))):
                c.rectangle(x - 110, 700, 220, 60); c.set_source_rgba(.02, .02, .03, feet); c.fill()
        if paws > 0:
            for x in (820, 1100):
                for j in range(4):
                    cx = x - 60 + j * 40; L = 30 + 70 * paws
                    c.move_to(cx - 10, 760); c.curve_to(cx - 8, 760 + L * .6, cx + 6, 760 + L * .9, cx + 14, 760 + L); c.curve_to(cx + 8, 760 + L * .6, cx + 8, 760 + L * .3, cx + 10, 760); c.close_path()
                    c.set_source_rgb(.04, .03, .03); c.fill()
        c.restore()
    scr_draw(im, f); glow(im, 960, 730, 900, (200, 220, 255), .12); dark(im, .75, 960, 730, 380, 1100)
def person(F_, T, bgn, who, ex_, talk=None, x=960, y=420, sc=1.3, z=1.0, cx=960, cy=540, dim=1.0, tint=(1, 1, 1), look=None, tilt=0.0, blink=True, under=0.0, fl=None, glowxy=None):
    F_.bg(bgn, z, cx, cy, dim=dim, tint=tint)
    if fl: fl(F_)
    if isinstance(who, str): who = [(who, ex_, talk, x, y, sc, look, tilt)]
    for (n, e, tk, xx, yy, ss, lk, tl) in who: F_.ch(n, xx, yy, ss, e, talk=tk, look=lk, tilt=tl, blink=blink)
    F_.flush()
    if under > 0: glow(F_.img, 960, 900, 700, (255, 150, 60), under)
def sevens(F_, T, t, n=7.0, hl=False, q=False, sep=False):
    F_.blank((14, 10, 10)); im = F_.img
    def f(c):
        for i in range(7):
            u = max(0, min(1, n - i)); x = 300 + i * 220; s = .55 + i * .0; y = 640
            if u <= 0: continue
            col = (.75, .1, .1) if (hl and i == 6) else (.85, .8, .72)
            c.save(); c.translate(x, y + 30 * (1 - ease(u))); C_sil(c, col, u); c.restore()
            if q and i == 6: pass
    scr_draw(im, f)
    for i in range(7):
        if n - i > .3: paste(im, Tx(str(i + 1), 64, (230, 220, 200) if not (hl and i == 6) else RED, 6), 300 + i * 220, 860, min(1, (n - i - .3) * 3))
    if q: paste(im, Tx("?", 200, RED, 10), 300 + 6 * 220, 470, 1, back((t - .1) / .3))
    if sep: wash(im, (90, 60, 20), .25)
def C_sil(c, col, a):
    c.set_source_rgba(*col, a); ell(c, 0, -150, 48, 52); c.fill(); c.move_to(-70, 140); c.curve_to(-80, -40, -50, -80, 0, -84); c.curve_to(50, -80, 80, -40, 70, 140); c.close_path(); c.fill()
from chars import ell
def mud(F_, T, t, z=1.0, cx=960, cy=540, n=5, hand=0.0, day=True):
    F_.blank((84, 58, 38)); im = F_.img
    rnd = random.Random(4); d = ImageDraw.Draw(im, "RGBA")
    for _ in range(260): x, y = rnd.uniform(0, W), rnd.uniform(0, H); r = rnd.uniform(6, 40); d.ellipse((x - r, y - r * .5, x + r, y + r * .5), fill=(60 + rnd.randint(0, 30), 40, 26, 120))
    def f(c):
        c.translate(960, 540); c.scale(z, z); c.translate(-cx, -cy)
        for i in range(n):
            WF.paw_print(c, 360 + i * 340, 640 - (i % 2) * 220, 1.3, 1.0, .5)
        for i in range(6):
            r2 = random.Random(i); fx, fy = r2.uniform(100, 1800), r2.uniform(100, 1000); c.save(); c.translate(fx, fy + 6 * math.sin(T * 2 + i)); c.rotate(r2.uniform(0, 6))
            c.move_to(0, 0); c.curve_to(20, -10, 50, -8, 70, 0); c.curve_to(50, 8, 20, 10, 0, 0); c.set_source_rgba(.95, .93, .9, .9); c.fill(); c.restore()
        if hand > 0: WF.human_hand(c, 760, 760 + 300 * (1 - ease(hand)), .55, skin=(204 / 255, 150 / 255, 112 / 255))
    scr_draw(im, f); dark(im, .45)
def arm_close(F_, T, t, scratches=1.0, sep=False):
    F_.blank((60, 46, 40)); im = F_.img
    def f(c):
        c.save(); c.translate(960, 560); c.rotate(-.12)
        c.rectangle(-900, -150, 1000, 300); c.set_source_rgb(132 / 255, 40 / 255, 34 / 255); c.fill()      # manga xadrez rasgada
        for k in range(-9, 2): c.move_to(k * 100, -150); c.line_to(k * 100, 150); c.set_source_rgba(.1, .05, .05, .4); c.set_line_width(14); c.stroke()
        c.move_to(100, -150); c.line_to(60, -60); c.line_to(120, 0); c.line_to(70, 80); c.line_to(100, 150); c.line_to(1100, 150); c.line_to(1100, -150); c.close_path()
        c.set_source_rgb(176 / 255, 118 / 255, 80 / 255); c.fill()
        for k in range(4):
            u = max(0, min(1, scratches * 4 - k)); c.move_to(250 + k * 45, -120); c.line_to(250 + k * 45 + 220 * u, -120 + 220 * u); c.set_source_rgba(.62, .08, .08, .9); c.set_line_width(9); c.stroke()
        c.restore()
    scr_draw(im, f)
    if sep: wash(im, (110, 80, 40), .35)
    dark(im, .5)
def silhouette_tio(F_, T, x, y, sc, lamp=True):
    F_.ch("tio", x, y, sc, "serio", blink=False); F_.flush((.06, .06, .09))
    if lamp: glow(F_.img, x + 140 * sc, y + 330 * sc, 260, (255, 190, 90), .5 + flick(T, .1))
def moon_scene(F_, T, t, z=1.0, cy=540, wolf_s=0.0, wx=1500, wy=820, rise=0.0):
    F_.bg("serra", z, 760, cy - rise * 0); c = F_.ctx()
    if wolf_s > 0: WF.howl(c, wx, wy, wolf_s, (0.01, 0.015, 0.03), T)
    F_.flush(); glow(F_.img, 576, 253, 600, (255, 150, 40), .12)
def eyes_cane(F_, T, t, a=1.0, z=1.0, op=1.0):
    F_.bg("canavial", z, 960, 560, dim=.8); c = F_.ctx(); WF.eyes(c, 960, 470, 1.1, a, op); F_.flush()
def keyhole(F_, T, t, eye=0.0, z=1.0):
    F_.blank((30, 20, 14)); im = F_.img
    def f(c):
        c.translate(960, 540); c.scale(z, z)
        c.rectangle(-1200, -700, 2400, 1400); c.set_source_rgb(.2, .13, .08); c.fill()
        for k in range(-6, 7): c.move_to(k * 160, -700); c.line_to(k * 160, 700); c.set_source_rgba(0, 0, 0, .3); c.set_line_width(6); c.stroke()
        c.rectangle(-150, -360, 300, 720); c.set_source_rgb(.45, .36, .2); c.fill_preserve(); c.set_source_rgb(.15, .1, .05); c.set_line_width(6); c.stroke()   # espelho da fechadura
        c.arc(0, -60, 62, 0, 6.3); c.move_to(-40, -20); c.line_to(-70, 190); c.line_to(70, 190); c.line_to(40, -20); c.close_path(); c.set_source_rgb(.01, .01, .01); c.fill()
        if eye > 0:
            c.save(); c.arc(0, -60, 62, 0, 6.3); c.move_to(-40, -20); c.line_to(-70, 190); c.line_to(70, 190); c.line_to(40, -20); c.close_path(); c.clip()
            WF.glow_eye(c, 0, 0, 46, eye, .1, True, 1.0); c.restore()
    scr_draw(im, f); dark(im, .6)
def window_hand(F_, T, t, u=0.0, grab=0.0, z=1.0, cx=1300, cy=500, shake=0):
    F_.bg("quarto", z, cx, cy, dim=.9, shake=shake); c = F_.ctx()
    if u > 0: WF.arm(c, 1450, 330, 1450 - 520 * u, 330 + 260 * u, .55, grab, T)
    F_.flush(); glow(F_.img, 1430, 360, 380, (180, 200, 255), .15)
def human_hands(F_, T, t, bandage=False, scratches=0.0, bgn="cozinha", tint=(1.3, 1.15, 1.0)):
    F_.bg(bgn, 1.4, 960, 600, dim=1.2, tint=tint); c = F_.ctx(); c.restore() if False else None; F_.flush(); im = F_.img
    sk = (176 / 255, 118 / 255, 80 / 255) if not bandage else (196 / 255, 150 / 255, 112 / 255)
    def f(c):
        if bandage: WF.human_hand(c, 960, 640, 1.6, False, sk, 0, 1.0)
        else:
            WF.human_hand(c, 790, 640 + 10 * math.sin(T * 2), 1.1, True, sk, scratches); WF.human_hand(c, 1130, 640 + 10 * math.sin(T * 2 + 1), 1.1, False, sk, scratches)
    scr_draw(im, f)
def hem(F_, T, t, z=1.0):
    F_.bg("portao", 1.6, 960, 900, dim=1.0); F_.flush(); im = F_.img
    def f(c):
        c.translate(960, 600); c.scale(z, z)
        for sx in (-1, 1):
            c.rectangle(sx * 190 - 110, -700, 220, 880); c.set_source_rgb(.36, .32, .26); c.fill()
            c.rectangle(sx * 190 - 120, 150, 240, 50); c.set_source_rgb(.3, .26, .2); c.fill()
            ell(c, sx * 190 + 20, 240, 140, 50); c.set_source_rgb(.18, .12, .08); c.fill()
        WF.tuft(c, 190, 175, 1.2, 1.0, T)
    scr_draw(im, f); dark(im, .4)
def sill(F_, T, t, z=1.0):
    F_.bg("quarto", 2.2, 1430, 640, dim=.8); F_.flush(); im = F_.img
    def f(c): c.translate(960, 540); c.scale(z, z); WF.tuft(c, 0, 120, 2.2, 1.0, T)
    scr_draw(im, f); glow(im, 960, 500, 500, (200, 210, 255), .18)
def wolf_face(F_, T, t, mouth=.3, s=1.4, y=520, bg=(18, 4, 6), glow_=1.0, snarl=.6):
    F_.blank(bg); im = F_.img
    scr_draw(im, lambda c: WF.head(c, 960, y, s, mouth, glow_, T, snarl)); dark(im, .55, 960, y, 300, 1100)
def machete(F_, T, t, lift=0.0):
    F_.bg("quarto", 1.5, 1300, 860, dim=.9); c = F_.ctx(); c.save(); c.translate(1300, 820 - 300 * lift); c.rotate(-.2 - lift * .8)
    c.rectangle(-30, -16, 120, 32); c.set_source_rgb(.25, .14, .07); c.fill(); c.move_to(90, -22); c.line_to(560, -40); c.curve_to(620, -30, 620, 10, 560, 26); c.line_to(90, 22); c.close_path()
    g = cairo.LinearGradient(0, -40, 0, 30); g.add_color_stop_rgb(0, .85, .87, .9); g.add_color_stop_rgb(1, .45, .47, .5); c.set_source(g); c.fill(); c.restore(); F_.flush()
def cheese(c, x, y, s=1.0):
    ell(c, x, y, 70 * s, 34 * s); c.set_source_rgb(.95, .9, .7); c.fill(); c.rectangle(x - 70 * s, y - 40 * s, 140 * s, 40 * s); c.fill(); ell(c, x, y - 40 * s, 70 * s, 34 * s); c.set_source_rgb(1, .97, .82); c.fill()
def tonho_fence(F_, T, ex_, talk=None, z=1.0, dusk=False, cheese_=True, cy=540, look=None, tilt=0.0, x=1260):
    F_.bg("cerca", z, 1100, cy, dim=.85 if dusk else 1.0, tint=(1.2, .8, .6) if dusk else (1, 1, 1)); F_.ch("tonho", x, 470, 1.25, ex_, talk=talk, look=look, tilt=tilt)
    c = F_.ctx()
    if cheese_: cheese(c, x - 200, 860, 1.4)
    for k in range(3): c.rectangle(x - 520, 760 + k * 120, 1000, 34); c.set_source_rgb(.3, .2, .12); c.fill_preserve(); c.set_source_rgb(.12, .07, .04); c.set_line_width(4); c.stroke()  # cerca na frente
    F_.flush()
def title(img, T, t):
    paste(img, Tx("SE O SEU TIO BATER NA PORTA", 96, WHITE, 10), W / 2, 150, min(1, t / .4)); paste(img, Tx("NA LUA CHEIA…", 96, WHITE, 10), W / 2, 260, min(1, max(0, (t - .3) / .4)))
    paste(img, Tx("NÃO ABRA", 210, RED, 14), W / 2, 930, 1, back((t - 1.2) / .35))
SC = {}
def S(k):
    def deco(f): SC[k] = f; return f
    return deco
a_ = lambda k: SEG[k][0]
# ---------------- COLD OPEN ----------------
SC["c1"] = lambda F_, T, t, d: (door(F_, T, t, lz(t, d, 1.0, 1.15), scratch=max(0, (T - wt("c1", "alguma", 2.5)) / 3) * .35), hour(F_.img, "SEXTA · 03:00", t - .2))
SC["c2"] = lambda F_, T, t, d: door(F_, T, t, lz(t, d, 1.15, 1.5), cy=lz(t, d, 560, 460), scratch=.35 + .4 * ease(t / d))
SC["c3"] = lambda F_, T, t, d: door(F_, T, t, 1.5 + .05 * t, cy=460, scratch=.75, shake=2)
@S("c4")
def _(F_, T, t, d):
    tv = wt("c4", "mas", 3.2)
    if T < tv: door(F_, T, t, 1.55, cy=470, scratch=.75)
    else: gap(F_, T, T - tv, feet=min(1, (T - tv) / .8), z=lz(T - tv, d, 1.0, 1.15))
@S("c5")
def _(F_, T, t, d):
    tp = wt("c5", "patas", 1.6); u = max(0, (T - tp + .2) / .5); gap(F_, T, t, 1.0, min(1, u), z=1.15 + .25 * ease(u))
    if 0 < T - tp < .15: wash(F_.img, (255, 255, 255), .5)
@S("c6")
def _(F_, T, t, d):
    moon_scene(F_, T, t, lz(t, d, 1.6, 1.0), 400); wash(F_.img, (0, 0, 0), .2)
    tr = wt("c6", "voltar", 3)
    if T > tr: paste(F_.img, Tx("UMA SEMANA ANTES", 140), W / 2, 560, min(1, (T - tr) / .4))
@S("TITLE")
def _(F_, T, t, d):
    wolf_face(F_, T, t, .15 + .6 * ease((t - 1.0) / .5), lz(t, d, 1.05, 1.25), 560, (40, 6, 8)); title(F_.img, T, t)
for k, (s1, s2) in {"CH1": ("CAPÍTULO 1", "O SÉTIMO FILHO"), "CH2": ("CAPÍTULO 2", "OLHOS NO CANAVIAL"), "CH3": ("CAPÍTULO 3", "SEXTA-FEIRA DE LUA CHEIA"),
                    "CH4": ("CAPÍTULO 4", "QUEM É O LOBISOMEM?"), "REAL": ("A LENDA", "É REAL")}.items():
    SC[k] = (lambda a, b: lambda F_, T, t, d: (F_.blank(), card(F_.img, T, t, a, b)))(s1, s2)
# ---------------- ATO 1 ----------------
@S("a1")
def _(F_, T, t, d):
    F_.bg("casa_dia", lz(t, d, 1.0, 1.12), 1000, 560); F_.ch("voce", 380, 600, 1.0, ex("leve", "sorrindo", t / 3), look=(.6, -.1)); F_.flush()
SC["a2"] = lambda F_, T, t, d: person(F_, T, "casa_dia", "tio", "neutro", None, 1100, 400, 1.25, 1.35, 1100, 620)
SC["a3"] = lambda F_, T, t, d: person(F_, T, "casa_dia", "tio", "leve", "a3", 1100, 380, 1.45, 1.4, 1100, 600)
SC["a3b"] = lambda F_, T, t, d: person(F_, T, "casa_noite", [("tio", "serio", None, 1150, 500, 1.1, (-.4, 0), 0), ("voce", "neutro", None, 700, 560, 1.0, (.6, 0), .05)], None, z=1.5, cx=1350, cy=760, under=.25 + flick(T, .08))
SC["a3c"] = lambda F_, T, t, d: person(F_, T, "casa_noite", "tio", ex("serio", "triste", t / d), "a3c", 960, 470, 1.35, lz(t, d, 1.4, 1.55), 1350, 760, under=.35 + flick(T, .1))
@S("a4")
def _(F_, T, t, d):
    tc = wt("a4", "queijo", 6); tonho_fence(F_, T, "leve" if T < tc else "sorrindo", z=lz(t, d, 1.0, 1.15), cheese_=T > tc - .3)
SC["a5"] = lambda F_, T, t, d: tonho_fence(F_, T, "leve", "a5", z=1.25, cy=480)
SC["a6"] = lambda F_, T, t, d: sevens(F_, T, t, 1 + (t / max(.5, d - 1.5)) * 6.2, hl=t > d - 1.2)
@S("a7")
def _(F_, T, t, d):
    tl = wt("a7", "vira", d - 1.5)
    if T < tl - .1: tonho_fence(F_, T, ex("serio", "inquieto", t / d), "a7", z=lz(t, d, 1.3, 1.7), cy=420, cheese_=False); wash(F_.img, (0, 0, 20), .3 * ease(t / d))
    else: moon_scene(F_, T, t, 1.15, 500, 1.0, 1350, 950); wash(F_.img, (255, 255, 255), max(0, .6 - (T - tl) * 3))
SC["a8"] = lambda F_, T, t, d: person(F_, T, "cerca", [("voce", "sorrindo", None, 560, 560, 1.0, (.6, 0), 0), ("tonho", "serio", None, 1360, 470, 1.2, (-.6, 0), 0)], None, z=1.1, cx=1000)
@S("a9")
def _(F_, T, t, d):
    tonho_fence(F_, T, "serio", "a9", z=1.45, cy=420, cheese_=False)
    tc = wt("a9", "cacula", 3)
    if tc - .1 < T < wt("a9", "so", 5.5): paste(F_.img, Tx("CAÇULA DE 7 HOMENS", 78, YEL, 8), W / 2, 90, 1, back((T - tc) / .25))
SC["a10"] = lambda F_, T, t, d: (tonho_fence(F_, T, ex("serio", "inquieto", t / d), "a10", z=lz(t, d, 1.5, 1.9), cy=400, cheese_=False), wash(F_.img, (0, 0, 30), .25))
@S("a11")
def _(F_, T, t, d):
    th = wt("a11", "ferida", d * .7)
    if T < th - .2:
        F_.blank((8, 8, 14)); im = F_.img; scr_draw(im, lambda c: WF.arm(c, -150, 640, 1150, 560, 2.0, .2, T, wound=min(1, max(0, (T - wt("a11", "machucar", 3)) / .4)))); glow(im, 960, 560, 700, (120, 130, 160), .25)
    else:
        F_.blank((40, 30, 24)); im = F_.img; scr_draw(im, lambda c: WF.human_hand(c, 960, 640, 1.6, False, (176 / 255, 118 / 255, 80 / 255), min(1, (T - th + .2) / .4))); dark(im, .4)
SC["b1"] = lambda F_, T, t, d: (moon_scene(F_, T, t, lz(t, d, 1.0, 1.2), 500, .55, 1500, 780), hour(F_.img, "SEGUNDA · 02:00", t - .2))
@S("b2")
def _(F_, T, t, d):
    tp = wt("b2", "pegadas", 6)
    if T < tp - .1: F_.bg("galinheiro", lz(t, d, 1.0, 1.15), 960, 540, dim=.9); F_.flush(); mud_feathers(F_.img, T)
    else: mud(F_, T, t, lz(T - tp, 3, 1.0, 1.2))
def mud_feathers(im, T):
    def f(c):
        for i in range(14):
            r2 = random.Random(i); fx = r2.uniform(0, W); fy = (r2.uniform(0, H) + T * 40 * r2.uniform(.5, 1.5)) % H
            c.save(); c.translate(fx + 20 * math.sin(T + i), fy); c.rotate(T * r2.uniform(-1, 1)); c.move_to(0, 0); c.curve_to(20, -10, 50, -8, 70, 0); c.curve_to(50, 8, 20, 10, 0, 0); c.set_source_rgba(.97, .96, .93, .95); c.fill(); c.restore()
    scr_draw(im, f)
SC["PRINTS"] = lambda F_, T, t, d: mud(F_, T, t, lz(t, d, 1.3, 1.7), 700, 560, hand=min(1, t / .8))
SC["b3"] = lambda F_, T, t, d: person(F_, T, "galinheiro", "tio", "inquieto", "b3", 1200, 420, 1.35, 1.2, 1100, 560, look=(-.5, .2))
@S("b4")
def _(F_, T, t, d):
    ta = wt("b4", "braco", 2.5)
    if T < ta - .1: person(F_, T, "galinheiro", "tio", "serio", None, 1200, 420, 1.35, 1.2, 1100, 560, look=(-.5, .2))
    else: arm_close(F_, T, T - ta, min(1, (T - ta) / .8))
# ---------------- ATO 2 ----------------
@S("d1")
def _(F_, T, t, d):
    tl = wt("d1", "toda", 5)
    tc = wt("d1", "carne", 3)
    if T < tc - .15:
        F_.bg("canavial", lz(t, tc - a_("d1"), 1.6, 1.9), 960, 640, dim=.6); F_.ch("tio", 960, 560, 1.3, "serio", look=(-.3, .1), blink=True); F_.flush((.8, .75, .9))
        glow(F_.img, 1100, 1000, 600, (255, 170, 70), .35 + flick(T, .1))
    elif T < tl - .1:
        F_.blank((30, 20, 14)); im = F_.img; dd = ImageDraw.Draw(im); dd.ellipse((560, 300, 1360, 860), fill=(230, 226, 214), outline=(80, 60, 40), width=8)
        dd.ellipse((720, 420, 1200, 740), fill=(150, 30, 38)); dd.ellipse((760, 450, 1000, 600), fill=(190, 60, 66)); dark(im, .5)
        paste(im, Tx("CARNE QUASE CRUA", 70, WHITE, 8), W / 2, 960, 1 if T > wt("d1", "carne", 3) else 0)
    else:
        F_.bg("casa_noite", lz(T - tl, d, 1.1, 1.3), 1200, 700); F_.flush(); u = (T - tl) / max(1, SEG["d1"][1] - tl); glow(F_.img, 1400 + 400 * u, 860 - 100 * u, 120, (255, 200, 90), .7 + flick(T, .1))
@S("d2")
def _(F_, T, t, d):
    F_.bg("canavial", lz(t, d, 1.0, 1.15), 960, 600); silhouette_tio(F_, T, 960, 720, .55)
SC["CANE"] = lambda F_, T, t, d: (F_.bg("canavial", 1.15 + .03 * t, 960, 560, shake=1), silhouette_tio(F_, T, 960, 720, .55))
@S("d3")
def _(F_, T, t, d):
    F_.bg("canavial", lz(t, d, 1.2, 2.0), 960, 640, dim=.6); F_.ch("tio", 960, 520, 1.2, "serio", look=(lz(t, d, -.9, 0), .1), tilt=lz(t, d, .25, 0), blink=False); F_.flush((.8, .75, .9))
    glow(F_.img, 1100, 1000, 600, (255, 170, 70), .35 + flick(T, .1))
SC["d4"] = lambda F_, T, t, d: (person(F_, T, "canavial", "tio", "serio", "d4", 960, 470, 1.6, 2.0, 960, 640, dim=.6, tint=(.8, .75, .9), blink=False), glow(F_.img, 1100, 1000, 600, (255, 170, 70), .4))
@S("d5")
def _(F_, T, t, d):
    te = wt("d5", "dois", 3); eyes_cane(F_, T, t, min(1, max(0, (T - te) / .3)), lz(t, d, 1.0, 1.3))
@S("EYES")
def _(F_, T, t, d):
    eyes_cane(F_, T, t, 1.0 if t < 1.4 else 0.0, 1.3 + 1.2 * ease(t / .3), op=1.0 if t < 1.0 else max(.05, 1 - (t - 1.0) / .3)); wash(F_.img, (255, 0, 0), .15 if t < .2 else 0)
SC["d6"] = lambda F_, T, t, d: tonho_fence(F_, T, "neutro", z=lz(t, d, 1.0, 1.15), dusk=True, cheese_=False)
SC["d7"] = lambda F_, T, t, d: tonho_fence(F_, T, "inquieto", "d7", z=1.4, cy=430, dusk=True, cheese_=False, look=(-.3, 0))
@S("d8")
def _(F_, T, t, d):
    ts = wt("d8", "cheirou", 3); u = max(0, min(1, (T - ts) / .6)); e = dict(ex("neutro", "dormindo", u)); tonho_fence(F_, T, e, z=1.6, cy=380, dusk=True, cheese_=False, tilt=-.25 * u)
# ---------------- ATO 2b ----------------
SC["e1"] = lambda F_, T, t, d: (moon_scene(F_, T, t, lz(t, d, 1.0, 1.2), 520), hour(F_.img, "SEXTA-FEIRA", t - .2))
SC["MOON"] = lambda F_, T, t, d: moon_scene(F_, T, t, 1.2 + .05 * t, 400)
@S("e2")
def _(F_, T, t, d):
    tt = wt("e2", "trancou", 5)
    person(F_, T, "casa_noite", "tio", "serio", None, 1150, 640, 1.15, 1.5, 1300, 720, under=.2)
    if T < tt:
        c = F_.ctx(); c.save(); c.translate(1330, 1070); c.scale(1.15, 1.15); c.rotate(-1.25); c.rectangle(-40, -10, 520, 24); c.set_source_rgb(.18, .16, .16); c.fill(); c.rectangle(-180, -16, 160, 40); c.set_source_rgb(.36, .22, .12); c.fill(); c.restore(); F_.flush()
    else: door(F_, T, t, 1.3, 600, 0, bar=False); paste(F_.img, Tx("TRANCADO POR FORA", 70, WHITE, 8), W / 2, 960, 1, back((T - tt) / .3))
SC["e3"] = lambda F_, T, t, d: person(F_, T, "casa_noite", "tio", "serio", "e3", 960, 580, 1.4, lz(t, d, 1.5, 1.65), 1350, 760, under=.35)
@S("e4")
def _(F_, T, t, d):
    tm = wt("e4", "mesma", 2)
    if T < tm - .1: door(F_, T, t, 1.0, bar=False); c = F_.ctx(); F_.flush(); person_over(F_, T, "voce", "inquieto")
    else: tonho_fence(F_, T, "serio", z=1.4, cy=430, cheese_=False); wash(F_.img, (110, 80, 40), .35)
def person_over(F_, T, n, e, x=500, y=560, sc=1.05, look=(.7, -.1)):
    F_.ch(n, x, y, sc, e, look=look); F_.flush()
SC["e5"] = lambda F_, T, t, d: (moon_scene(F_, T, t, lz(t, d, 1.3, 1.4), 520), F_.img, hour(F_.img, "00:00", t - .2))
@S("e6")
def _(F_, T, t, d):
    t2 = wt("e6", "duas", 4)
    if T < t2 - .1: moon_scene(F_, T, t, 1.0, 540, .35, 1700, 760); hour(F_.img, "01:00", t - .2)
    else: F_.bg("casa_noite", 1.2, 1000, 600); c = F_.ctx(); WF.howl(c, 1650, 1000, .9, (0, 0, .02), T); F_.flush(); hour(F_.img, "02:00", T - t2)
SC["HOWL"] = lambda F_, T, t, d: (moon_scene(F_, T, t, 1.0 + .05 * t, 420, .9, 700, 640), wash(F_.img, (0, 0, 0), 0))
@S("e7")
def _(F_, T, t, d):
    ta = wt("e7", "arranhar", 6); door(F_, T, t, lz(t, d, 1.0, 1.2), scratch=max(0, (T - ta) / 2) * .5, shake=1 if T > ta else 0); hour(F_.img, "03:00", t - .2)
SC["SCRATCH"] = lambda F_, T, t, d: door(F_, T, t, 1.2 + .1 * t, 500, .5 + .4 * t / d, 2)
SC["e8"] = lambda F_, T, t, d: door(F_, T, t, 1.35 + .03 * t, 480, .9, 1)
SC["e9"] = lambda F_, T, t, d: (door(F_, T, t, 1.0, bar=True, scratch=.9), person_over(F_, T, "voce", ex("inquieto", "medo", t / d)))
SC["e10"] = lambda F_, T, t, d: (door(F_, T, t, 1.1, bar=True, scratch=.9), person_over(F_, T, "voce", "pavor", 520, 540, 1.2))
@S("e10b")
def _(F_, T, t, d):
    te = wt("e10b", "olho", d - 1.2); keyhole(F_, T, t, min(1, max(0, (T - te + .3) / .4)), lz(t, d, 1.0, 1.6))
SC["KEYHOLE"] = lambda F_, T, t, d: (keyhole(F_, T, t, 1.0, 1.6 + 2.5 * ease(t / .4)), wash(F_.img, (255, 255, 255), max(0, .5 - t * 3)))
SC["e11"] = lambda F_, T, t, d: (door(F_, T, t, 1.3, 520, .9, 6 + 4 * math.sin(T * 9), bulge=1), wash(F_.img, (200, 0, 0), .12 + .1 * abs(math.sin(T * 6))))
SC["BANG"] = lambda F_, T, t, d: door(F_, T, t, 1.2, 520, .9, 14 if (t % .8) < .25 else 2)
SC["f1"] = lambda F_, T, t, d: door(F_, T, t, lz(t, d, 1.2, 1.0), 540, .9, 10 if (t % 1.0) < .2 and t < 3.2 else 1)
@S("f2")
def _(F_, T, t, d):
    F_.bg("casa_noite", 1.25, 1100, 640); c = F_.ctx(); u = t / d; WF.walker(c, 700 + 600 * u, 1010, .62, t * .7); F_.flush(); dark(F_.img, .4)
@S("f3")
def _(F_, T, t, d):
    th = wt("f3", "entrou", 4); u = max(0, (T - th) / (d - (th - SEG["f3"][0]))); window_hand(F_, T, t, min(1, u * 1.3), .2 + .3 * math.sin(T * 3), lz(t, d, 1.0, 1.25))
SC["HAND"] = lambda F_, T, t, d: window_hand(F_, T, t, 1.0 + .15 * t, .5 + .4 * math.sin(T * 4), 1.25 + .1 * t, 1250, 520)
@S("f4")
def _(F_, T, t, d):
    tg = wt("f4", "pegou", 4); td = wt("f4", "desceu", d - 1)
    if T < tg - .1: machete(F_, T, t)
    elif T < td - .2: F_.bg("quarto", 1.3, 1300, 560, dim=.8); F_.ch("voce", 1120, 560, 1.15, "pavor" if T > tg + 1 else "medo", look=(.8, -.2)); F_.flush()
    else: machete(F_, T, t, min(1, (T - td + .2) / .3)); wash(F_.img, (255, 255, 255), min(.9, max(0, (T - td) * 3)))
@S("JUMP")
def _(F_, T, t, d):
    if t < .15: F_.blank((255, 255, 255))
    elif t < 2.2: wolf_face(F_, T, t, 1.0, 1.4 + 1.2 * ease((t - .15) / .5), 420 + 60 * math.sin(T * 40), (120, 0, 0), 1.0, 1.0)
    else: F_.blank((0, 0, 0))
@S("f5")
def _(F_, T, t, d):
    tr = wt("f5", "passou", 5)
    if T < tr - .1: sill(F_, T, t, lz(t, d, 1.0, 1.2))
    else: F_.bg("quarto", 1.2, 700, 640, dim=.7); F_.ch("voce", 640, 600, 1.0, "medo", look=(.8, -.1)); F_.flush(); machete_hand(F_.img, T)
def machete_hand(im, T):
    def f(c):
        c.save(); c.translate(760, 1010); c.rotate(-1.2); c.move_to(0, -18); c.line_to(420, -34); c.curve_to(470, -20, 470, 10, 420, 22); c.line_to(0, 18); c.close_path(); c.set_source_rgb(.7, .72, .76); c.fill(); c.restore()
    scr_draw(im, f)
@S("DAWN")
def _(F_, T, t, d):
    F_.bg("casa_dia", 1.0 + .03 * t, 1000, 560, tint=(1.15, .85, .8)); F_.flush(); wash(F_.img, (255, 180, 150), .15); hour(F_.img, "SÁBADO · 05:30", t - .2)
# ---------------- ATO 3 ----------------
SC["g1"] = lambda F_, T, t, d: person(F_, T, "cozinha", "tio_suj", "triste", None, 960, 430, 1.4, lz(t, d, 1.0, 1.2), 970, 560, dim=1.4, tint=(1.3, 1.15, 1.0))
@S("g2")
def _(F_, T, t, d):
    tm = wt("g2", "ele", 3)
    if T < tm - .1: person(F_, T, "cozinha", "voce", "pavor", None, 960, 460, 1.4, 1.2, 970, 560, dim=1.3, tint=(1.3, 1.15, 1.0))
    else: human_hands(F_, T, t)
SC["g3"] = lambda F_, T, t, d: person(F_, T, "cozinha", "tio_suj", ex("triste", "leve", t / d), "g3", 960, 420, 1.6, 1.4, 970, 520, dim=1.4, tint=(1.3, 1.15, 1.0))
@S("g4")
def _(F_, T, t, d):
    tq = wt("g4", "entao", 6)
    if T < tq - .1: arm_close(F_, T, t, 1.0, True)
    else: sevens(F_, T, t, 7, hl=True, q=True)
@S("g5")
def _(F_, T, t, d):
    tb = wt("g5", "outra", 6)
    if T < tb - .1:
        F_.bg("portao", lz(t, d, 1.0, 1.3), 1000, 560); F_.ch("tonho", 1000, 470, 1.15, "sorrindo"); c = F_.ctx(); cheese(c, 760, 900, 1.3); F_.flush()
    else: human_hands(F_, T, t, True, bgn="portao", tint=(1, 1, 1))
SC["GATE"] = lambda F_, T, t, d: human_hands(F_, T, t, True, bgn="portao", tint=(1, 1, 1))
SC["g6"] = lambda F_, T, t, d: person(F_, T, "portao", "tonho", "sorrindo", "g6", 960, 420, 1.55, 1.3, 1000, 560)
@S("g7")
def _(F_, T, t, d):
    tb = wt("g7", "e", 2)
    if T < tb - .1: sevens(F_, T, t, 7, hl=True, sep=True)
    else: hem(F_, T, t, lz(T - tb, 3, 1.0, 1.3))
@S("g8")
def _(F_, T, t, d):
    p = dict(C.EXP["disf1"]); p["glint"] = min(1, t / 2.0); p["blush"] = 0
    F_.bg("portao", lz(t, d, 1.6, 2.4), 1000, 420, dim=lz(t, d, 1.0, .6)); F_.ch("tonho", 960, 420, 1.6, p, talk="g8", blink=False); F_.flush(); dark(F_.img, .5 * ease(t / d))
@S("SMILE")
def _(F_, T, t, d):
    p = dict(C.EXP["disf2"]); p["glint"] = 1; p["blush"] = 0
    F_.bg("portao", 2.6 + .4 * t, 1000, 400, dim=.5); F_.ch("tonho", 960, 420, 1.6, p, blink=False); F_.flush()
    if .5 < t < .9: im = F_.img; scr_draw(im, lambda c: WF.head(c, 960, 480, 1.5, .4, 1.0, T)); wash(im, (120, 0, 0), .3)
    dark(F_.img, .6)
@S("g9")
def _(F_, T, t, d):
    tn = wt("g9", "ate", 5)
    if T < tn - .1: F_.bg("portao", lz(t, d, 1.0, 1.1), 1000, 560); F_.flush()
    else: door(F_, T, t, lz(T - tn, 4, 1.0, 1.2), scratch=.9); glow(F_.img, 1500, 200, 300, (220, 230, 255), .2)
@S("r1")
def _(F_, T, t, d):
    F_.blank((10, 8, 8)); im = F_.img; ta = wt("r1", "argentina", 9)
    lines = (["O LOBISOMEM VEIO COM OS PORTUGUESES.", "NO INTERIOR: O 7º FILHO HOMEM VIRA", "LOBISOMEM SE O IRMÃO MAIS VELHO", "NÃO FOR O PADRINHO."] if T < ta - .2 else
             ["NA ARGENTINA, O PRESIDENTE", "VIRA PADRINHO DO 7º FILHO.", "É LEI DESDE 1974."])
    t0 = SEG["r1"][0] if T < ta - .2 else ta
    for i, l in enumerate(lines): paste(im, Tx(l, 72, WHITE if i else YEL, 6), W / 2, 330 + i * 120, min(1, max(0, (T - t0 - i * .5) / .4)))
    paste(im, text_el("Fontes: Câmara Cascudo, Dicionário do Folclore Brasileiro · NPR (29/12/2014) e Smithsonian (2014) sobre a lei argentina", "inter", 26, (170, 160, 150), 0), W / 2, 1030)
@S("h1")
def _(F_, T, t, d):
    door(F_, T, t, 1.1, scratch=.9); im = F_.img; wash(im, (0, 0, 0), .45)
    paste(im, Tx("VOCÊ ABRIRIA A PORTA", 110, WHITE, 10), W / 2, 380, 1, back(t / .3)); paste(im, Tx("PRO SEU TIO?", 110, WHITE, 10), W / 2, 510, 1, back((t - .2) / .3))
    paste(im, Tx("COMENTA AÍ 👇".replace(" 👇", ""), 120, YEL, 10), W / 2, 700, 1, back((t - .6) / .3))
@S("END")
def _(F_, T, t, d):
    F_.blank((0, 0, 0)); im = F_.img; scr_draw(im, lambda c: WF.eyes(c, 960, 430, 2.2, min(1, t / 1.0), 1.0 if (t % 3.5) > .15 else .1))
    paste(im, Tx("CONTOS SOMBROSOS", 90, WHITE, 8), W / 2, 700, min(1, t / .5)); b = Image.new("RGBA", (620, 120), RED + (255,)); ImageDraw.Draw(b).text((310, 56), "INSCREVA-SE", font=F("anton", 84), fill=WHITE, anchor="mm"); paste(im, b, W / 2, 860, 1, back((t - .6) / .3))
    paste(im, text_el("história fictícia inspirada no folclore · narração e vozes por IA · Contos Sombrosos", "inter", 26, (200, 200, 200), 3), W / 2, 1060)
    paste(im, text_el("Música: Kevin MacLeod (incompetech.com) — CC BY 4.0", "inter", 26, (200, 200, 200), 3), W / 2, 1024)
import chars as C
FOCUS_SX = None
# ================= v2 (17/12): CORPO INTEIRO, pé no chão, perspectiva do cenário, câmera que aproxima (com desfoque de fundo) =================
import body as BD
def scr(F_, x, y): return 960 + (x - F_.cx) * F_.z, 540 + (y - F_.cy) * F_.z
_bg0 = Fr.bg
def _bg_dof(s, name, z=1.0, cx=960, cy=540, shake=0, **kw):
    _bg0(s, name, z, cx, cy, shake, **kw)
    if s.z > 1.45: s.img = s.img.filter(ImageFilter.GaussianBlur(float(min(7, (s.z - 1.3) * 2.0))))
    return s
Fr.bg = _bg_dof
NIGHT_T = (.62, .7, .95); KITCH_N = (.72, .74, .92); DUSK_T = (1.08, .86, .72); DAY_T = (1, 1, 1); LAMP_T = (.85, .78, .8)
FGH = .80
NEAR = {"med": (1.7, .62), "close": (2.5, .32)}
def near_y(bgn, who, kind, zm=1.0):
    z, frac = NEAR[kind]; z *= zm; h = 1080 / (frac * z); yh, s_ = BD.PERSP[bgn]; return yh + h / (s_ * BD.ALT[who]), z, h
def shot(F_, T, bgn, cast, focus=0, kind="med", tint=DAY_T, dim=1.0, btint=None, zmul=1.0, dx=0, dy=0, under=0.0, shake=0, cam=None, fg=True):
    """cast = [(nome, expressão, x_pé, y_pé, {kw})]. kind 'full'/'wide' = câmera longe (pés no chão visíveis);
    'med'/'close' = a pessoa em foco vem pra PERTO da câmera (perspectiva: cabeça na linha do horizonte, pés fora do quadro)."""
    cast = list(cast)
    if cam is None:
        n, e, x, y, kw = cast[focus]
        if kind in NEAR:
            yn, z, h = near_y(bgn, n, kind, zmul); offp = (540 - 420) if kind == 'close' else (540 - 360)
            yh_, s_ = BD.PERSP[bgn]; k = .912 * s_ * BD.ALT[n]
            for _ in range(3):
                hc = yn - k * (yn - yh_)
                if hc + offp / z <= 1080 - 540 / z + 1 or k > 1.08: break
                z = min(3.4, (540 + offp) / max(60, 1080 - hc)); fr = NEAR[kind][1]; h = 1080 / (fr * z); yn = yh_ + h / (s_ * BD.ALT[n])
            hc = yn - k * (yn - yh_); cy = min(max(hc + offp / z, 540 / z), 1080 - 540 / z)
            if abs(hc + offp / z - cy) > 1 and k > 1.08: yn = (cy - offp / z - k * yh_) / (1 - k)
            dyf = yn - y; cast = [(a, b, c_, d_ + dyf, k_) for (a, b, c_, d_, k_) in cast]; cx = x
        else:
            z = (1.0 if kind == "wide" else 1.12) * zmul; cx, cy = x, 540
    else: z, cx, cy = cam
    fgnd = fg and (kind not in NEAR or cam is not None)
    F_.bg(bgn, z, cx + dx, cy + dy, shake=shake, dim=dim, **({"tint": btint} if btint else {}))
    if fgnd:   # plano geral: todos em PRIMEIRO PLANO, corpo inteiro ocupando ~80% da altura do quadro, pés perto da borda de baixo
        yl = F_.cy + (1045 - 540) / F_.z; cast = [(a, b, c_, yl, k_) for (a, b, c_, d_, k_) in cast]
    HF = (lambda n, y: FGH * 1080 / F_.z * BD.ALT[n] / 1.80) if fgnd else (lambda n, y: BD.hpx(bgn, y, n))
    for (n, e, x, y, kw) in sorted(cast, key=lambda q: q[3]):
        kw = dict(kw); kw.setdefault("tint", tint); BD.fig(F_, n, e, x, y, HF(n, y), **kw)
    global FOCUS_SX
    n, e, x, y, kw = cast[focus]; FOCUS_SX = scr(F_, x, y)[0]
    if under > 0:
        h = HF(n, y); sx, sy = scr(F_, x, y - .75 * h); glow(F_.img, sx, sy + 200, 700, (255, 160, 60), under)
# --- ato 1
TIO_D = (1110, 940); VOCE_D = (640, 1050)
@S("a1")
def _(F_, T, t, d):
    shot(F_, T, "casa_dia", [("voce", ex("leve", "sorrindo", t / 3), VOCE_D[0], VOCE_D[1], dict(look=(.6, -.1), walk=(t * .9) % 1 if t < 3 else 0)),
                            ("tio", "neutro", TIO_D[0], TIO_D[1], {})], cam=(lz(t, d, 1.0, 1.5), lz(t, d, 960, 760), lz(t, d, 540, 760)))
SC["a2"] = lambda F_, T, t, d: shot(F_, T, "casa_dia", [("tio", "neutro", TIO_D[0], TIO_D[1], {}), ("voce", "leve", 820, 1070, dict(look=(.7, -.2)))], 0, "full", zmul=lz(t, d, 1.0, 1.15))
SC["a3"] = lambda F_, T, t, d: shot(F_, T, "casa_dia", [("tio", "leve", TIO_D[0], TIO_D[1], dict(talk="a3", look=(-.3, .1)))], 0, "med")
PORCH = ((1330, 1005), (1530, 1012))
SC["a3b"] = lambda F_, T, t, d: shot(F_, T, "casa_noite", [("tio", "serio", PORCH[0][0], PORCH[0][1], dict(look=(.4, 0))), ("voce", "neutro", PORCH[1][0], PORCH[1][1], dict(look=(-.6, -.1)))],
                                     cam=(lz(t, d, 2.2, 2.5), 1430, 770), tint=(.75, .72, .85), under=.25 + flick(T, .08))
SC["a3c"] = lambda F_, T, t, d: shot(F_, T, "casa_noite", [("tio", ex("serio", "triste", t / d), PORCH[0][0], PORCH[0][1], dict(talk="a3c", look=(.3, .1))),
                                                           ("voce", "neutro", PORCH[1][0], PORCH[1][1], dict(look=(-.6, -.1)))], 0, "med", tint=(.75, .72, .85), under=.35 + flick(T, .1))
TON_C = (1380, 985)
def tonho_c(F_, T, e, talk=None, kind="med", tint=DAY_T, btint=None, dim=1.0, cheese_=False, look=(-.2, 0), tilt=0.0, zmul=1.0, walk=0.0, x=None):
    pose = "cheese" if cheese_ else "rest"; pr = ("cheese",) if cheese_ else ()
    shot(F_, T, "cerca", [("tonho", e, x or TON_C[0], TON_C[1], dict(talk=talk, look=look, tilt=tilt, pose=pose, props=pr, walk=walk))], 0, kind, tint=tint, btint=btint, dim=dim, zmul=zmul)
@S("a4")
def _(F_, T, t, d):
    tc = wt("a4", "queijo", 6); u = min(1, t / 3.0)
    tonho_c(F_, T, "leve" if T < tc else "sorrindo", kind="full", cheese_=True, zmul=lz(t, d, .7, 1.0), walk=(t * .9) % 1 if t < 3 else 0, x=1560 - 180 * ease(u))
SC["a5"] = lambda F_, T, t, d: tonho_c(F_, T, "leve", "a5", "med", cheese_=True)
SC["a6"] = SC["a6"]
@S("a7")
def _(F_, T, t, d):
    tl = wt("a7", "vira", d - 1.5)
    if T < tl - .1: tonho_c(F_, T, ex("serio", "inquieto", t / d), "a7", "close", zmul=lz(t, d, .85, 1.0)); wash(F_.img, (0, 0, 20), .3 * ease(t / d))
    else: moon_scene(F_, T, t, 1.15, 500, 1.0, 1350, 950); wash(F_.img, (255, 255, 255), max(0, .6 - (T - tl) * 3))
SC["a8"] = lambda F_, T, t, d: shot(F_, T, "cerca", [("voce", "sorrindo", 860, 1060, dict(look=(.6, -.1))), ("tonho", "serio", TON_C[0], TON_C[1], dict(look=(-.6, 0)))], cam=(1.25, 1120, 640))
@S("a9")
def _(F_, T, t, d):
    tonho_c(F_, T, "serio", "a9", "close"); tc = wt("a9", "cacula", 3)
    if tc - .1 < T < wt("a9", "so", 5.5): paste(F_.img, Tx("CAÇULA DE 7 HOMENS", 78, YEL, 8), W / 2, 90, 1, back((T - tc) / .25))
SC["a10"] = lambda F_, T, t, d: (tonho_c(F_, T, ex("serio", "inquieto", t / d), "a10", "close", zmul=lz(t, d, 1.0, 1.25), tint=(.85, .85, .95)), wash(F_.img, (0, 0, 30), .25))
GAL = (1360, 1062)
SC["b3"] = lambda F_, T, t, d: shot(F_, T, "galinheiro", [("tio", "inquieto", GAL[0], GAL[1], dict(talk="b3", look=(-.5, .2)))], 0, "med")
@S("b4")
def _(F_, T, t, d):
    ta = wt("b4", "braco", 2.5)
    if T < ta - .1: shot(F_, T, "galinheiro", [("tio", "serio", GAL[0], GAL[1], dict(look=(-.5, .2)))], 0, "full")
    else: arm_close(F_, T, T - ta, min(1, (T - ta) / .8))
# --- ato 2
CANE_D = (960, 1010)
@S("d1")
def _(F_, T, t, d):
    tl = wt("d1", "toda", 5); tc = wt("d1", "carne", 3)
    if T < tc - .15:
        shot(F_, T, "casa_noite", [("tio", "serio", PORCH[0][0], PORCH[0][1], dict(look=(-.3, .1)))], 0, "med", tint=(.75, .72, .85), under=.3 + flick(T, .1))
    elif T < tl - .1:
        F_.blank((30, 20, 14)); im = F_.img; dd = ImageDraw.Draw(im); dd.ellipse((560, 300, 1360, 860), fill=(230, 226, 214), outline=(80, 60, 40), width=8)
        dd.ellipse((720, 420, 1200, 740), fill=(150, 30, 38)); dd.ellipse((760, 450, 1000, 600), fill=(190, 60, 66)); dark(im, .5)
    else:
        u = (T - tl) / max(1, SEG["d1"][1] - tl); x = 1250 + 450 * u
        shot(F_, T, "casa_noite", [("tio", "serio", x, 1040, dict(pose="lamp", props=("lamp",), walk=(T * .8) % 1, tint=(.45, .5, .7)))], kind="full", zmul=.9)
        hs = FGH * 1080; sx, sy = scr(F_, x, 0)[0] + .15 * hs, 1045 - .45 * hs; glow(F_.img, sx, sy, 220, (255, 200, 90), .6 + flick(T, .1))
def cane_tio(F_, T, z=1.0, cy=600):
    shot(F_, T, "canavial", [("tio", "serio", CANE_D[0], CANE_D[1], dict(pose="lamp", props=("lamp",), sil=True, shadow=0))], cam=(z * 1.7, 960, 760), fg=False)
    h = BD.hpx("canavial", CANE_D[1], "tio"); sx, sy = scr(F_, CANE_D[0] + 150 * h / 1000, CANE_D[1] - .45 * h); glow(F_.img, sx, sy, 180 * F_.z, (255, 190, 90), .55 + flick(T, .1))
SC["d2"] = lambda F_, T, t, d: cane_tio(F_, T, lz(t, d, 1.0, 1.15))
SC["CANE"] = lambda F_, T, t, d: cane_tio(F_, T, 1.15 + .03 * t)
SC["d3"] = lambda F_, T, t, d: (shot(F_, T, "canavial", [("tio", "serio", CANE_D[0], CANE_D[1], dict(pose="lamp", props=("lamp",), look=(lz(t, d, -.9, 0), .1), tilt=lz(t, d, .25, 0), blink=False))], 0, "med", tint=LAMP_T, dim=.6, zmul=lz(t, d, .8, 1.15), under=.35 + flick(T, .1)))
SC["d4"] = lambda F_, T, t, d: shot(F_, T, "canavial", [("tio", "serio", CANE_D[0], CANE_D[1], dict(talk="d4", pose="lamp", props=("lamp",), blink=False))], 0, "close", tint=LAMP_T, dim=.6, under=.4)
SC["d6"] = lambda F_, T, t, d: tonho_c(F_, T, "neutro", None, "full", tint=DUSK_T, btint=(1.2, .8, .6), dim=.85, zmul=lz(t, d, .8, 1.0))
SC["d7"] = lambda F_, T, t, d: tonho_c(F_, T, "inquieto", "d7", "med", tint=DUSK_T, btint=(1.2, .8, .6), dim=.85, look=(-.3, 0))
@S("d8")
def _(F_, T, t, d):
    ts = wt("d8", "cheirou", 3); u = max(0, min(1, (T - ts) / .6)); e = dict(ex("neutro", "dormindo", u)); tonho_c(F_, T, e, None, "close", tint=DUSK_T, btint=(1.2, .8, .6), dim=.85, tilt=-.25 * u)
# --- ato 2b
@S("e2")
def _(F_, T, t, d):
    tt = wt("e2", "trancou", 5)
    if T < tt: shot(F_, T, "casa_noite", [("tio", "serio", PORCH[0][0], PORCH[0][1], dict(pose="gun", props=("gun",))), ("voce", "inquieto", PORCH[1][0], PORCH[1][1], dict(look=(-.6, -.1)))], 0, "full", tint=(.75, .72, .85), under=.2)
    else: door(F_, T, t, 1.3, 600, 0, bar=False); paste(F_.img, Tx("TRANCADO POR FORA", 70, WHITE, 8), W / 2, 960, 1, back((T - tt) / .3))
SC["e3"] = lambda F_, T, t, d: shot(F_, T, "casa_noite", [("tio", "serio", PORCH[0][0], PORCH[0][1], dict(talk="e3", pose="gun", props=("gun",), look=(.3, 0)))], 0, "med", tint=(.75, .72, .85), zmul=lz(t, d, 1.0, 1.2), under=.35)
KV = (600, 1075)
def voce_k(F_, T, t, e, scratch=.9, zz=1.0, bar=True):
    door(F_, T, t, zz, 560, scratch, bar=bar); BD.fig(F_, "voce", e, KV[0] - 120, F_.cy + 505 / F_.z, FGH * 1080 / F_.z * BD.ALT["voce"] / 1.8, look=(.8, -.15), tint=KITCH_N)
@S("e4")
def _(F_, T, t, d):
    tm = wt("e4", "mesma", 2)
    if T < tm - .1: voce_k(F_, T, t, "inquieto", 0, 1.0, False)
    else: tonho_c(F_, T, "serio", None, "close"); wash(F_.img, (110, 80, 40), .35)
SC["e9"] = lambda F_, T, t, d: voce_k(F_, T, t, ex("inquieto", "medo", t / d), .9, lz(t, d, 1.0, 1.15))
SC["e10"] = lambda F_, T, t, d: voce_k(F_, T, t, "pavor", .9, 1.2)
# --- ato 3
QV = (800, 1075)
@S("f4")
def _(F_, T, t, d):
    tg = wt("f4", "pegou", 4); td = wt("f4", "desceu", d - 1)
    if T < tg - .1: machete(F_, T, t)
    elif T < td - .2: shot(F_, T, "quarto", [("voce", "pavor" if T > tg + 1 else "medo", QV[0], QV[1], dict(look=(.9, -.3), pose="machete", props=("machete",)))], 0, "med", tint=(.6, .68, .95))
    else: machete(F_, T, t, min(1, (T - td + .2) / .3)); wash(F_.img, (255, 255, 255), min(.9, max(0, (T - td) * 3)))
@S("f5")
def _(F_, T, t, d):
    tr = wt("f5", "passou", 5)
    if T < tr - .1: sill(F_, T, t, lz(t, d, 1.0, 1.2))
    else: shot(F_, T, "quarto", [("voce", "medo", 700, 1075, dict(look=(.8, -.1), pose="machete", props=("machete",)))], 0, "full", tint=(.55, .62, .9), dim=.8, zmul=lz(T - tr, 5, 1.0, 1.2))
KD = (980, 1060)
SC["g1"] = lambda F_, T, t, d: shot(F_, T, "cozinha", [("tio_suj", "triste", KD[0], KD[1], dict(pose="gun", props=("gun",)))], 0, "full", dim=1.4, btint=(1.3, 1.15, 1.0), zmul=.95)
@S("g2")
def _(F_, T, t, d):
    tm = wt("g2", "ele", 3)
    if T < tm - .1: shot(F_, T, "cozinha", [("tio_suj", "triste", KD[0], KD[1], dict(pose="gun", props=("gun",))), ("voce", "pavor", KV[0], KV[1], dict(look=(.8, -.2)))], 1, "med", dim=1.3, btint=(1.3, 1.15, 1.0))
    else: human_hands(F_, T, t)
SC["g3"] = lambda F_, T, t, d: shot(F_, T, "cozinha", [("tio_suj", ex("triste", "leve", t / d), KD[0], KD[1], dict(talk="g3", look=(-.4, .1)))], 0, "med", dim=1.4, btint=(1.3, 1.15, 1.0))
GT = (960, 880)
@S("g5")
def _(F_, T, t, d):
    tb = wt("g5", "outra", 6)
    if T < tb - .1: shot(F_, T, "portao", [("tonho", "sorrindo", GT[0], GT[1], dict(pose="cheese", props=("cheese", "bandage")))], 0, "full", zmul=lz(t, d, .8, 1.0))
    else: human_hands(F_, T, t, True, bgn="portao", tint=(1, 1, 1))
SC["g6"] = lambda F_, T, t, d: shot(F_, T, "portao", [("tonho", "sorrindo", GT[0], GT[1], dict(talk="g6", pose="cheese", props=("cheese", "bandage")))], 0, "med")
@S("g8")
def _(F_, T, t, d):
    p = dict(C.EXP["disf1"]); p["glint"] = min(1, t / 2.0); p["blush"] = 0
    shot(F_, T, "portao", [("tonho", p, GT[0], GT[1], dict(talk="g8", blink=False, props=("bandage",)))], 0, "close", dim=lz(t, d, 1.0, .6), zmul=lz(t, d, 1.0, 1.35)); dark(F_.img, .5 * ease(t / d))
@S("SMILE")
def _(F_, T, t, d):
    p = dict(C.EXP["disf2"]); p["glint"] = 1; p["blush"] = 0
    shot(F_, T, "portao", [("tonho", p, GT[0], GT[1], dict(blink=False, props=("bandage",)))], 0, "close", dim=.5, zmul=1.45 + .2 * t)
    if .5 < t < .9: im = F_.img; scr_draw(im, lambda c: WF.head(c, 960, 480, 1.5, .4, 1.0, T)); wash(im, (120, 0, 0), .3)
    dark(F_.img, .6)
NOCAP = {"TITLE", "CH1", "CH2", "CH3", "CH4", "REAL", "EYES", "HOWL", "SCRATCH", "BANG", "JUMP", "SMILE", "END", "PRINTS", "CANE", "MOON", "KEYHOLE", "HAND", "DAWN", "GATE", "r1", "h1"}
HARD = {"a1", "a3b", "a4", "a6", "a11", "b1", "b2", "d1", "d2", "d6", "e1", "e2", "e5", "e7", "f2", "f3", "g1", "g5", "g9", "TITLE", "r1", "h1", "END"}
def isH(k): return k in HARD or k.startswith("CH") or k == "REAL"
def frame(T):
    i = max([n for n, s in enumerate(SEGS) if T >= s[2]] or [0]); k, sp, a, b = SEGS[i]; nx = SEGS[i + 1][2] if i + 1 < len(SEGS) else TOTAL
    F_ = Fr(T); SC[k](F_, T, T - a, nx - a); F_.flush(); img = F_.img
    if isH(k): wash(img, (0, 0, 0), max(0, 1 - (T - a) / .2))
    if nx - T < .15 and isH(SEGS[min(i + 1, len(SEGS) - 1)][0]): wash(img, (0, 0, 0), 1 - (nx - T) / .15)
    if k not in NOCAP: caption(img, T)
    return img.convert("RGB")
if __name__ == "__main__":
    if sys.argv[1] == "prev":
        ts = [float(x) for x in sys.argv[2:]]; ims = [frame(t).resize((480, 270)) for t in ts]; n = len(ims); c = Image.new("RGB", (480 * min(4, n), 270 * ((n + 3) // 4)))
        for i, (im, t) in enumerate(zip(ims, ts)): ImageDraw.Draw(im).text((4, 2), f"{t:.1f}", fill=(255, 255, 0)); c.paste(im, ((i % 4) * 480, (i // 4) * 270))
        c.save("/tmp/claude-0/film_prev.jpg", quality=80)
    elif sys.argv[1] == "sheet":
        step = float(sys.argv[2]); a0 = float(sys.argv[3]); a1 = float(sys.argv[4]); out = sys.argv[5]; ts = np.arange(a0, min(a1, TOTAL), step)
        ims = [frame(t).resize((320, 180)) for t in ts]; c = Image.new("RGB", (320 * 6, 180 * ((len(ims) + 5) // 6)))
        for i, (im, t) in enumerate(zip(ims, ts)): ImageDraw.Draw(im).text((4, 2), f"{t:.0f}", fill=(255, 255, 0)); c.paste(im, ((i % 6) * 320, (i // 6) * 180))
        c.save(out, quality=78)
    else:
        k, K = int(sys.argv[2]), int(sys.argv[3]); n = int(TOTAL * FPS); a, b = n * k // K, n * (k + 1) // K
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", D + f"p{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait()
