"""Elenco vetorial do CADERNO DA VÓ (cairo). Um mesmo desenho de rosto parametrizado por personagem (CFG) e por expressão (EXP).
Expressões são dicts interpoláveis -> transições suaves. Rosto centrado em (0,0), raio ~95; busto até y=400; corpo inteiro com long=True."""
import math, random, cairo
OUT = (0.2, 0.11, 0.08)
def mix(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))
def c(*v): return tuple(x / 255 for x in v)
PALE = c(226, 206, 190); MON = c(150, 152, 126); MON_SH = c(84, 92, 78)
BASE = dict(brow_h=0, brow_ang=0, eye_open=1.0, pupil=1.0, look_x=0, look_y=0, mouth_open=0, mouth_w=1.0, smile=0.1, teeth=0,
            tears=0, sweat=0, blush=0.5, pale=0, monster=0, glint=0, wrinkle=0)
def E(**kw): d = dict(BASE); d.update(kw); return d
EXP = {
 "neutro": E(), "serio": E(smile=-0.25, brow_h=-0.2, brow_ang=-0.3), "leve": E(smile=0.55, blush=0.7),
 "sorrindo": E(smile=1.0, mouth_w=1.15, mouth_open=0.2, teeth=1, eye_open=0.8, blush=0.9, brow_h=0.2),
 "triste": E(smile=-0.6, brow_ang=0.8, brow_h=0.2, eye_open=0.8),
 "inquieto": E(brow_h=0.5, brow_ang=0.6, eye_open=1.12, pupil=0.85, smile=-0.35, pale=0.3, blush=0.2, wrinkle=0.4),
 "medo": E(brow_h=0.9, brow_ang=0.9, eye_open=1.3, pupil=0.65, mouth_open=0.3, mouth_w=0.8, smile=-0.6, pale=0.7, sweat=1, blush=0, wrinkle=0.8),
 "pavor": E(brow_h=1.0, brow_ang=1.0, eye_open=1.45, pupil=0.45, mouth_open=1.0, mouth_w=0.9, smile=-0.5, pale=1, sweat=1, blush=0, teeth=1, wrinkle=1),
 "chorando": E(brow_h=0.3, brow_ang=1.0, eye_open=0.55, mouth_open=0.2, mouth_w=1.05, smile=-0.9, tears=1, blush=0.9, wrinkle=0.6),
 "alivio": E(brow_h=0.3, brow_ang=0.8, eye_open=0.6, mouth_open=0.15, smile=0.7, teeth=1, tears=1, blush=0.9),
 "brava": E(brow_h=-0.5, brow_ang=-1.0, eye_open=0.8, mouth_open=0.3, smile=-0.8, teeth=1, blush=0.8, wrinkle=0.7),
 "dormindo": E(eye_open=0.0, smile=0.25),
 "disf0": E(smile=0.9, mouth_w=1.25, mouth_open=0.12, teeth=1, eye_open=1.15, pupil=0.75, brow_h=0.35, blush=0.3, pale=0.2),
 "disf1": E(smile=1.0, mouth_w=1.5, mouth_open=0.2, teeth=1, eye_open=1.35, pupil=0.5, brow_h=0.5, blush=0.1, pale=0.4, glint=0.5),
 "disf2": E(smile=1.0, mouth_w=1.7, mouth_open=0.42, teeth=1, eye_open=1.45, pupil=0.35, brow_h=0.7, blush=0, pale=0.5, glint=1.0),
 "monstro": E(monster=1, smile=0.2, mouth_w=1.5, mouth_open=0.35, teeth=1, eye_open=1.2, brow_h=-0.6, brow_ang=-1, blush=0, wrinkle=1),
 "monstro_grito": E(monster=1, smile=-0.3, mouth_w=1.45, mouth_open=1.25, teeth=1, eye_open=1.4, brow_h=-0.7, brow_ang=-1, blush=0, wrinkle=1),
}
def lerp(a, b, u): return {k: a[k] + (b[k] - a[k]) * u for k in a}

CFG = {
 "rose": dict(skin=c(216, 162, 122), hi=c(236, 188, 148), sh=c(168, 112, 82), hair=c(48, 30, 22), hair_hi=c(96, 62, 44), hairstyle="curly", lip=c(166, 82, 78),
              age=0.55, mole=True, lashes=True, earrings=True, glasses=None, top=(c(128, 30, 32), c(210, 168, 108)), flowers=True, wide=1.0, eye=1.0),
 "kid": dict(skin=c(222, 172, 132), hi=c(240, 196, 158), sh=c(176, 122, 90), hair=c(30, 22, 20), hair_hi=c(78, 56, 46), hairstyle="top", lip=c(190, 120, 104),
             age=0.0, mole=False, lashes=False, earrings=False, glasses=(0.07, 0.06, 0.07), top=(c(36, 30, 34), c(36, 30, 34)), flowers=False, wide=0.9, eye=1.12),
 "zefa": dict(skin=c(186, 128, 92), hi=c(208, 152, 114), sh=c(132, 84, 60), hair=c(40, 30, 28), hair_hi=c(80, 64, 58), hairstyle="scarf", lip=c(140, 84, 74),
              age=1.0, mole=False, lashes=False, earrings=True, glasses=(0.55, 0.1, 0.1), top=(c(150, 62, 40), c(214, 196, 160)), flowers=False, wide=0.96, eye=0.9),
 "vo": dict(skin=c(214, 166, 130), hi=c(234, 192, 158), sh=c(164, 116, 88), hair=c(176, 172, 170), hair_hi=c(226, 224, 222), hairstyle="bun", lip=c(170, 110, 100),
            age=1.0, mole=False, lashes=False, earrings=False, glasses=(0.6, 0.48, 0.2), top=(c(196, 160, 104), c(92, 50, 44)), flowers=False, wide=0.98, eye=0.88),
}

def st(ctx, col=OUT, w=3.5):
    ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
def ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(rx, .01), max(ry, .01)); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
def face_path(ctx, w=1.0, young=False):
    j = 60 if young else 68
    ctx.move_to(-86 * w, -20); ctx.curve_to(-92 * w, -100, 92 * w, -100, 86 * w, -20); ctx.curve_to(94 * w, 45, j * w, 98, 0, 110 if not young else 106)
    ctx.curve_to(-j * w, 98, -94 * w, 45, -86 * w, -20); ctx.close_path()
def curls(ctx, pts, seed, r0, r1, col, hi):
    rnd = random.Random(seed)
    for (x, y) in pts:
        r = rnd.uniform(r0, r1); ell(ctx, x, y, r, r * rnd.uniform(0.85, 1.0)); ctx.set_source_rgb(*col); ctx.fill_preserve(); st(ctx, mix(col, (0, 0, 0), .55), 2.2)
        a = rnd.uniform(3.4, 4.6); ctx.new_sub_path(); ctx.arc(x, y, r * 0.55, a, a + 1.6); st(ctx, hi, 2.0)

def bust(ctx, cfg, t=0.0, mon=0.0, long=False):
    br = math.sin(t * 2.0) * 2.5; skin = mix(cfg["skin"], MON, mon); top, inner = cfg["top"]
    if long:
        if cfg["hairstyle"] == "top":  # calça
            for sx in (-1, 1):
                ctx.rectangle(sx * 62 - 48, 380, 96, 560); ctx.set_source_rgb(.16, .13, .13); ctx.fill_preserve(); st(ctx)
                ctx.rectangle(sx * 62 - 56, 930, 112, 40); ctx.set_source_rgb(.85, .82, .78); ctx.fill_preserve(); st(ctx)
        else:
            ctx.move_to(-150, 380); ctx.line_to(150, 380); ctx.line_to(200, 800); ctx.line_to(-200, 800); ctx.close_path(); ctx.set_source_rgb(*inner); ctx.fill_preserve(); st(ctx)
            for sx in (-1, 1):
                ctx.rectangle(sx * 70 - 28, 800, 56, 130); ctx.set_source_rgb(*skin); ctx.fill_preserve(); st(ctx)
                ell(ctx, sx * 76, 945, 50, 20); ctx.set_source_rgb(.3, .16, .1); ctx.fill_preserve(); st(ctx)
        for sx in (-1, 1):  # braços
            ctx.move_to(sx * 200, 230); ctx.curve_to(sx * 250, 330, sx * 245, 480, sx * 215, 600); ctx.line_to(sx * 160, 600); ctx.line_to(sx * 150, 260); ctx.close_path()
            ctx.set_source_rgb(*top); ctx.fill_preserve(); st(ctx); ell(ctx, sx * 188, 620, 30, 34); ctx.set_source_rgb(*skin); ctx.fill_preserve(); st(ctx)
    ctx.move_to(-230, 400); ctx.curve_to(-235, 230, -170, 165 + br, -70, 150 + br); ctx.line_to(70, 150 + br); ctx.curve_to(170, 165 + br, 235, 230, 230, 400); ctx.close_path()
    g = cairo.LinearGradient(-230, 0, 230, 0); g.add_color_stop_rgb(0, *mix(top, (0, 0, 0), .25)); g.add_color_stop_rgb(.5, *top); g.add_color_stop_rgb(1, *mix(top, (0, 0, 0), .45))
    ctx.set_source(g); ctx.fill_preserve(); st(ctx)
    if cfg["hairstyle"] == "top" and cfg.get("hoodie", True):  # gola do moletom + faixa
        ctx.move_to(-60, 152 + br); ctx.curve_to(-40, 200, 40, 200, 60, 152 + br); st(ctx, mix(top, (1, 1, 1), .12), 16)
        ctx.rectangle(-120, 300, 240, 26); ctx.set_source_rgb(.62, .1, .12); ctx.fill()
    else:
        ctx.move_to(-78, 152 + br); ctx.curve_to(-60, 230, 60, 230, 78, 152 + br); ctx.line_to(105, 400); ctx.line_to(-105, 400); ctx.close_path()
        ctx.set_source_rgb(*inner); ctx.fill_preserve(); st(ctx)
        if cfg["flowers"]:
            ctx.save(); ctx.move_to(-78, 152 + br); ctx.curve_to(-60, 230, 60, 230, 78, 152 + br); ctx.line_to(105, 400); ctx.line_to(-105, 400); ctx.close_path(); ctx.clip()
            rnd = random.Random(5)
            for _ in range(9):
                fx, fy = rnd.uniform(-90, 90), rnd.uniform(240, 400)
                for k in range(5):
                    a = k * 1.2566 + fx; ell(ctx, fx + math.cos(a) * 11, fy + math.sin(a) * 11, 9, 9); ctx.set_source_rgb(.62, .16, .14); ctx.fill()
                ell(ctx, fx, fy, 5, 5); ctx.set_source_rgb(.9, .7, .25); ctx.fill()
            ctx.restore()
        ctx.move_to(-70, 150 + br); ctx.curve_to(-50, 215, 50, 215, 70, 150 + br); ctx.close_path(); ctx.set_source_rgb(*mix(skin, (0, 0, 0), .12)); ctx.fill_preserve(); st(ctx)
        for sx in (-1, 1): ctx.move_to(sx * 70, 150 + br); ctx.line_to(sx * 112, 400); st(ctx, mix(top, (0, 0, 0), .5), 5)
        if cfg["hairstyle"] in ("scarf", "bun"):  # franjas do xale
            for k in range(-9, 10): ctx.move_to(k * 24, 398); ctx.line_to(k * 24 + 3, 430); st(ctx, mix(top, (0, 0, 0), .2), 4)
    ctx.move_to(-48, 80); ctx.line_to(-56, 165 + br); ctx.curve_to(-20, 185 + br, 20, 185 + br, 56, 165 + br); ctx.line_to(48, 80); ctx.close_path()
    g = cairo.LinearGradient(0, 90, 0, 170); g.add_color_stop_rgb(0, *mix(skin, (0, 0, 0), .38)); g.add_color_stop_rgb(1, *skin); ctx.set_source(g); ctx.fill_preserve(); st(ctx)
    if cfg["hairstyle"] == "scarf":  # terço
        ctx.move_to(-40, 170); ctx.curve_to(-30, 260, 30, 260, 40, 170); ctx.set_source_rgb(.2, .1, .08); ctx.set_line_width(5); ctx.set_dash([2, 9]); ctx.stroke(); ctx.set_dash([])
        ctx.rectangle(-4, 250, 8, 34); ctx.rectangle(-12, 260, 24, 7); ctx.set_source_rgb(.25, .13, .08); ctx.fill()

def head(ctx, cfg, p, t=0.0, mouth=None):
    mon = p["monster"]; W = cfg["wide"]; young = cfg["age"] < .2; age = cfg["age"]
    skin = mix(mix(cfg["skin"], PALE, p["pale"] * 0.55), MON, mon); hi = mix(mix(cfg["hi"], PALE, p["pale"] * .6), mix(MON, (1, 1, 1), .15), mon); sh = mix(cfg["sh"], MON_SH, mon)
    HAIR, HH = cfg["hair"], cfg["hair_hi"]; hs = cfg["hairstyle"]
    # --- cabelo de trás
    if hs == "curly":
        back = [(math.cos(a) * 100, math.sin(a) * 100 - 14) for a in [math.radians(160 + i * 220 / 15) for i in range(16)]]
        back += [(sx * (96 + 5 * (k % 2)), 14 + k * 22) for sx in (-1, 1) for k in range(4)]
        ell(ctx, 0, -18, 100, 98); ctx.set_source_rgb(*HAIR); ctx.fill(); curls(ctx, back, 2, 17, 23, HAIR, HH)
    elif hs == "top":
        ell(ctx, 0, -30, 92, 84); ctx.set_source_rgb(*HAIR); ctx.fill()
    elif hs == "bun":
        ell(ctx, 0, -104, 46, 40); ctx.set_source_rgb(*HAIR); ctx.fill_preserve(); st(ctx, mix(HAIR, (0, 0, 0), .4), 3)
        ell(ctx, 0, -20, 98, 96); ctx.set_source_rgb(*HAIR); ctx.fill_preserve(); st(ctx, mix(HAIR, (0, 0, 0), .4), 3)
    elif hs == "scarf":
        ctx.move_to(-98, 20); ctx.curve_to(-112, -118, 112, -118, 98, 20); ctx.curve_to(110, 70, 90, 100, 70, 110); ctx.line_to(-70, 110); ctx.curve_to(-90, 100, -110, 70, -100, 20); ctx.close_path()
        ctx.set_source_rgb(.62, .13, .12); ctx.fill_preserve(); st(ctx)
    for sx in (-1, 1):
        if hs != "scarf":
            ell(ctx, sx * 88 * W, 8, 11, 18); ctx.set_source_rgb(*sh); ctx.fill_preserve(); st(ctx, OUT, 3)
        if cfg["earrings"]: ctx.new_sub_path(); ctx.arc(sx * 90 * W, 40, 9, 0, 2 * math.pi); st(ctx, (.85, .62, .15), 4)
    # --- rosto
    face_path(ctx, W, young); g = cairo.RadialGradient(-20, -10, 10, 0, 10, 125); g.add_color_stop_rgb(0, *hi); g.add_color_stop_rgb(.6, *skin); g.add_color_stop_rgb(1, *sh)
    ctx.set_source(g); ctx.fill_preserve(); st(ctx)
    ctx.save(); face_path(ctx, W, young); ctx.clip()
    g = cairo.LinearGradient(20, 0, 100, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .15, .05, .02, .38); ctx.set_source(g); ctx.paint()
    for sx in (-1, 1):
        g = cairo.RadialGradient(sx * 52 * W, 34, 2, sx * 52 * W, 34, 30); g.add_color_stop_rgba(0, .85, .3, .25, .42 * p["blush"]); g.add_color_stop_rgba(1, .85, .3, .25, 0); ctx.set_source(g); ctx.paint()
    if mon > 0:
        for sx in (-1, 1):
            g = cairo.RadialGradient(sx * 36, -12, 4, sx * 36, -12, 42); g.add_color_stop_rgba(0, .05, .0, .02, .85 * mon); g.add_color_stop_rgba(1, .05, 0, .02, 0); ctx.set_source(g); ctx.paint()
        r2 = random.Random(9)
        for _ in range(7):
            x, y = r2.uniform(-70, 70), r2.uniform(-70, 90); ctx.move_to(x, y)
            for _ in range(3): x += r2.uniform(-14, 14); y += r2.uniform(6, 16); ctx.line_to(x, y)
            ctx.set_source_rgba(.35, .05, .1, .7 * mon); ctx.set_line_width(1.8); ctx.stroke()
    if hs == "scarf":   # lenço na testa
        ctx.move_to(-100, -40); ctx.curve_to(-50, -72, 50, -72, 100, -40); ctx.line_to(100, -120); ctx.line_to(-100, -120); ctx.close_path(); ctx.set_source_rgb(.62, .13, .12); ctx.fill()
        rr = random.Random(3)
        for _ in range(16): ell(ctx, rr.uniform(-80, 80), rr.uniform(-100, -62), 6, 6); ctx.set_source_rgb(.93, .85, .7); ctx.fill()
        ctx.move_to(-100, -40); ctx.curve_to(-50, -72, 50, -72, 100, -40); st(ctx, OUT, 3)
    if hs == "bun":
        ctx.move_to(-95, -30); ctx.curve_to(-70, -80, -20, -62, 0, -72); ctx.curve_to(20, -62, 70, -80, 95, -30); ctx.line_to(95, -120); ctx.line_to(-95, -120); ctx.close_path()
        ctx.set_source_rgb(*HAIR); ctx.fill()
        for k in range(-3, 4): ctx.move_to(k * 22, -100); ctx.curve_to(k * 24, -85, k * 26, -75, k * 27, -66 + abs(k) * 4); st(ctx, HH, 2)
    ctx.restore()
    if not young:
        ctx.move_to(-38, 100); ctx.curve_to(-15, 108, 15, 108, 38, 100); st(ctx, sh, 2.5)
    for sx in (-1, 1):
        if not young:
            ctx.move_to(sx * 22, 36); ctx.curve_to(sx * 34, 48, sx * 40, 60, sx * 38, 74); st(ctx, sh, 2.0 + p["wrinkle"] + age)
            ctx.move_to(sx * 20, 6); ctx.curve_to(sx * 32, 12, sx * 46, 10, sx * 54, 4); st(ctx, sh, 1.6 + age)
        if age > .8:
            for k in range(3): ctx.move_to(sx * 62, -18 + k * 7); ctx.line_to(sx * 76, -24 + k * 10); st(ctx, sh, 1.5)
            ctx.move_to(sx * 50, 50); ctx.curve_to(sx * 58, 62, sx * 58, 76, sx * 50, 88); st(ctx, sh, 1.8)
    wr = max(p["wrinkle"] * max(0, p["brow_h"]), age * .7)
    if wr > 0.1 and hs not in ("scarf",):
        for k in range(3): ctx.move_to(-40, -56 - k * 8); ctx.curve_to(-15, -61 - k * 8, 15, -61 - k * 8, 40, -56 - k * 8); ctx.set_source_rgba(*sh, wr); ctx.set_line_width(1.8); ctx.stroke()
    if p["brow_ang"] < -0.3:
        for sx in (-1, 1): ctx.move_to(sx * 5, -40); ctx.line_to(sx * 7, -24); st(ctx, sh, 2.5)
    # --- olhos
    eo = max(0, p["eye_open"]); es = cfg["eye"]
    for sx in (-1, 1):
        ex, ey = sx * 36 * W, -12; h = 13 * eo * es; ew = 23 * es
        def almond():
            ctx.move_to(ex - ew, ey + 1); ctx.curve_to(ex - 10, ey - h * 1.35, ex + 10, ey - h * 1.35, ex + ew, ey + 1); ctx.curve_to(ex + 10, ey + h * .9, ex - 10, ey + h * .9, ex - ew, ey + 1); ctx.close_path()
        if eo > 0.08:
            almond(); ctx.set_source_rgb(*mix((.97, .95, .92), (1, .95, .8), mon)); ctx.fill()
            ctx.save(); almond(); ctx.clip()
            ix, iy = ex + p["look_x"] * 8, ey + p["look_y"] * 5
            if mon > 0.5:
                g = cairo.RadialGradient(ix, iy, 1, ix, iy, 22); g.add_color_stop_rgba(0, 1, 1, .95, 1); g.add_color_stop_rgba(1, 1, .75, .5, .9); ctx.set_source(g); ctx.paint()
            else:
                ell(ctx, ix, iy, 11 * es, 11 * es); g = cairo.RadialGradient(ix, iy, 2, ix, iy, 11 * es); g.add_color_stop_rgb(0, .45, .25, .12); g.add_color_stop_rgb(1, .2, .1, .05); ctx.set_source(g); ctx.fill()
                ell(ctx, ix, iy, 5 * p["pupil"] * es, 5 * p["pupil"] * es); ctx.set_source_rgb(.02, .01, .01); ctx.fill()
                if p["glint"] > 0:
                    g = cairo.RadialGradient(ix, iy, 0, ix, iy, 10); g.add_color_stop_rgba(0, 1, .1, .05, p["glint"]); g.add_color_stop_rgba(1, 1, 0, 0, 0); ctx.set_source(g); ctx.paint()
                ell(ctx, ix - 4, iy - 4, 2.6, 2.6); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            g = cairo.LinearGradient(0, ey - h * 1.3, 0, ey); g.add_color_stop_rgba(0, 0, 0, 0, .35); g.add_color_stop_rgba(1, 0, 0, 0, 0); ctx.set_source(g); ctx.paint()
            ctx.restore()
            ctx.move_to(ex - ew, ey + 1); ctx.curve_to(ex - 10, ey - h * 1.35, ex + 10, ey - h * 1.35, ex + ew, ey + 1); st(ctx, OUT, 4.2)
            ctx.move_to(ex + ew, ey + 1); ctx.curve_to(ex + 10, ey + h * .9, ex - 10, ey + h * .9, ex - ew, ey + 1); st(ctx, sh, 1.8)
            if cfg["lashes"]:
                for k in range(3): ctx.move_to(ex + sx * (14 + k * 4), ey - h * (.75 - k * .22)); ctx.line_to(ex + sx * (19 + k * 4), ey - h * (.75 - k * .22) - 5); st(ctx, OUT, 2)
        else:
            ctx.move_to(ex - ew, ey + 1); ctx.curve_to(ex - 10, ey + 7, ex + 10, ey + 7, ex + ew, ey + 1); st(ctx, OUT, 4)
        by = ey - 30 - p["brow_h"] * 9 - h * .25
        ctx.move_to(ex - sx * 20, by - p["brow_ang"] * 9 + 3); ctx.curve_to(ex - sx * 6, by - 7 - p["brow_ang"] * 3, ex + sx * 12, by - 7 + p["brow_ang"] * 2, ex + sx * 25, by + 2 + p["brow_ang"] * 5)
        st(ctx, HAIR if hs != "bun" else (.5, .48, .47), 8 if not young else 6.5)
    # --- nariz
    ctx.move_to(-9, 2); ctx.curve_to(-11, 18, -19, 28, -17, 38); ctx.curve_to(-12, 44, -5, 42, 0, 44); ctx.curve_to(5, 42, 12, 44, 17, 38)
    if not young: ctx.curve_to(19, 30, 13, 24, 12, 16)
    st(ctx, sh, 2.6)
    for sx in (-1, 1): ell(ctx, sx * 8, 40, 4.5, 2.6); ctx.set_source_rgb(.25, .1, .08); ctx.fill()
    if cfg["mole"]: ell(ctx, -50, 22, 5.5, 6.5); ctx.set_source_rgb(.16, .08, .05); ctx.fill()
    if cfg.get("dirt"):
        for (dx, dy, r) in ((52, 30, 13), (-38, 52, 9), (20, -60, 11), (-62, -10, 8)): ell(ctx, dx, dy, r, r * .7); ctx.set_source_rgba(.32, .2, .1, .45); ctx.fill()
    # --- óculos
    if cfg["glasses"]:
        gc = cfg["glasses"]; rw, rh = (30, 27) if young else (29, 22)
        for sx in (-1, 1):
            ell(ctx, sx * 37 * W, -10, rw, rh); ctx.set_source_rgba(.8, .9, 1, .10); ctx.fill_preserve(); st(ctx, gc, 5.5 if young else 4)
            ctx.move_to(sx * (37 * W + rw), -12); ctx.line_to(sx * 90 * W, -16); st(ctx, gc, 4)
            ctx.move_to(sx * 37 * W - 16, -22); ctx.line_to(sx * 37 * W - 6, -27); ctx.set_source_rgba(1, 1, 1, .45); ctx.set_line_width(3); ctx.stroke()
        ctx.move_to(-37 * W + rw, -12); ctx.curve_to(-4, -18, 4, -18, 37 * W - rw, -12); st(ctx, gc, 4.5)
    # --- boca
    mo, mw = (p["mouth_open"], p["mouth_w"]) if mouth is None else ((max(p["mouth_open"] * .3, mouth[0]) if mon < .5 else max(p["mouth_open"] * .5, mouth[0] * 1.3)), p["mouth_w"] * mouth[1])
    w = 27 * mw; cy = 68 - p["smile"] * 8; ym = 68 + p["smile"] * 4; yb = ym + mo * 28; ct = (ym - .25 * cy) / .75; cb = (yb - .25 * cy) / .75
    def interior():
        ctx.move_to(-w, cy); ctx.curve_to(-w * .5, ct, w * .5, ct, w, cy); ctx.curve_to(w * .5, cb, -w * .5, cb, -w, cy); ctx.close_path()
    lip = mix(cfg["lip"], (.25, .12, .12), mon)
    if mo > 0.04:
        interior(); ctx.set_source_rgb(.16, .03, .04); ctx.fill(); ctx.save(); interior(); ctx.clip()
        if mon > .5:
            n = 11
            for (y0, sgn, th) in ((min(cy, ym) - 4, 1, 6 + mo * 9), (yb + 3, -1, 5 + mo * 7)):
                for i in range(n):
                    tx = -w + 2 * w * (i + .5) / n; tw = w / n
                    ctx.move_to(tx - tw, y0); ctx.line_to(tx + tw, y0); ctx.line_to(tx, y0 + sgn * th * (1.5 if i in (2, 8) else 1)); ctx.close_path()
                    ctx.set_source_rgb(.85, .75, .45); ctx.fill_preserve(); st(ctx, (.3, .2, .1), 1.2)
        else:
            if p["teeth"] > 0.3 and mo < 0.5:   # sorriso: dentes ocupam a boca toda, com a linha entre as arcadas
                ctx.paint_with_alpha(0); ctx.set_source_rgb(.96, .94, .88); ctx.paint()
                ctx.move_to(-w, cy + (yb - ym) * .5); ctx.curve_to(-w * .5, (ct + cb) / 2 + 1, w * .5, (ct + cb) / 2 + 1, w, cy + (yb - ym) * .5); st(ctx, (.45, .3, .28), 1.6)
                for i in range(-4, 5): ctx.move_to(i * w / 4.6, ym - 10); ctx.line_to(i * w / 4.6, yb + 10); ctx.set_source_rgba(.5, .4, .35, .45); ctx.set_line_width(1); ctx.stroke()
                if cfg.get("gap"): ctx.rectangle(w * .2, min(cy, ym) - 14, w * .26, (cy + (yb - ym) * .5) - min(cy, ym) + 14); ctx.set_source_rgb(.16, .03, .04); ctx.fill()
            else:
                ctx.rectangle(-w, min(cy, ym) - 8, 2 * w, 8 + min(9, mo * 14) + max(0, ym - cy) * .5); ctx.set_source_rgb(.96, .94, .88); ctx.fill()
                for i in range(-3, 4): ctx.move_to(i * w / 3.6, min(cy, ym) - 8); ctx.line_to(i * w / 3.6, min(cy, ym) + min(9, mo * 14)); ctx.set_source_rgba(.5, .4, .35, .5); ctx.set_line_width(1.2); ctx.stroke()
                if cfg.get("gap"): ctx.rectangle(w * .2, min(cy, ym) - 10, w * .26, 10 + min(9, mo * 14) + max(0, ym - cy) * .5); ctx.set_source_rgb(.16, .03, .04); ctx.fill()
                if mo > .35: ell(ctx, 0, yb + 2, w * .55, mo * 11); ctx.set_source_rgb(.75, .32, .34); ctx.fill()
        ctx.restore()
    ctx.move_to(-w, cy); ctx.curve_to(-w * .55, ct - 7, -8, ct - 10, -4, ym - 8); ctx.line_to(0, ym - 6); ctx.line_to(4, ym - 8); ctx.curve_to(8, ct - 10, w * .55, ct - 7, w, cy)
    ctx.curve_to(w * .5, ct, -w * .5, ct, -w, cy); ctx.close_path(); ctx.set_source_rgb(*mix(lip, (0, 0, 0), .15)); ctx.fill_preserve(); st(ctx, OUT, 2)
    ctx.move_to(-w, cy); ctx.curve_to(-w * .5, cb, w * .5, cb, w, cy); ctx.curve_to(w * .55, cb + (13 if not young else 9), -w * .55, cb + (13 if not young else 9), -w, cy); ctx.close_path()
    ctx.set_source_rgb(*lip); ctx.fill_preserve(); st(ctx, OUT, 2)
    if p["smile"] > .4 or mw > 1.3:
        for sx in (-1, 1): ctx.move_to(sx * (w + 2), cy - 5); ctx.curve_to(sx * (w + 7), cy - 1, sx * (w + 6), cy + 5, sx * (w + 2), cy + 8); st(ctx, sh, 2)
    if mon > .5:
        for k, (dx, ln) in enumerate(((-w * .4, 22), (w * .1, 34), (w * .5, 16))): ctx.move_to(dx, yb + 10); ctx.line_to(dx + 1, yb + 10 + ln + 4 * math.sin(t * 3 + k)); st(ctx, (.5, .03, .05), 3.5)
    if p["tears"] > 0:
        for sx in (-1, 1):
            ctx.move_to(sx * 30, 0); ctx.curve_to(sx * 34, 20, sx * 40, 40, sx * 42, 62); ctx.set_source_rgba(.7, .88, 1, .75 * p["tears"]); ctx.set_line_width(4.5); ctx.stroke()
            yy = 20 + (t * 45 + sx * 13) % 55; ell(ctx, sx * (33 + yy * .16), yy, 4.5, 7); ctx.set_source_rgba(.8, .93, 1, .95 * p["tears"]); ctx.fill()
    if p["sweat"] > 0:
        for k, (x, y) in enumerate(((62, -58), (-70, -40))):
            yy = y + (t * 25 + k * 17) % 26; ctx.move_to(x, yy - 9); ctx.curve_to(x + 7, yy + 2, x + 5, yy + 7, x, yy + 7); ctx.curve_to(x - 5, yy + 7, x - 7, yy + 2, x, yy - 9)
            ctx.set_source_rgba(.75, .9, 1, .85 * p["sweat"]); ctx.fill()
    # --- cabelo da frente
    if hs == "curly":
        front = [(math.cos(a) * 80, math.sin(a) * 86 - 6) for a in [math.radians(198 + i * 144 / 10) for i in range(11)]] + [(sx * 90, -34 + k * 20) for sx in (-1, 1) for k in range(2)]
        curls(ctx, front, 4, 12, 16, HAIR, HH)
    elif hs == "top":
        pts = [(math.cos(a) * rr, math.sin(a) * rr * .8 - 62) for rr, n in ((90, 13), (70, 10), (48, 7), (24, 4)) for a in [math.radians(190 + i * 160 / (n - 1)) for i in range(n)]]
        curls(ctx, pts, 7, 15, 21, HAIR, HH)

def draw(ctx, name, p, x, y, s, t=0.0, mouth=None, tilt=0.0, long=False, flip=False, body=True):
    cfg = CFG[name]; ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
    if body:
        ctx.save(); ctx.scale(0.84 if name == 'kid' else 1.0, 1.0); bust(ctx, cfg, t, p["monster"], long); ctx.restore()
    ctx.translate(math.sin(t * 1.3) * 1.5, math.sin(t * 2.0) * 2.0); ctx.rotate(tilt + math.sin(t * 0.9) * 0.012)
    head(ctx, cfg, p, t, mouth); ctx.restore()

# --- Página 2: Dona Rose com a roupa do plantão (com e sem os brincos de ouro da vó) e o Corpo-seco (Lázaro)
SCRUB = (c(46, 132, 130), c(120, 196, 190))
CFG["rose_h"] = dict(CFG["rose"], top=SCRUB, flowers=False)
CFG["rose_hn"] = dict(CFG["rose_h"], earrings=False)
CFG["seco"] = dict(skin=c(150, 130, 104), hi=c(176, 156, 126), sh=c(96, 80, 62), hair=c(60, 54, 50), hair_hi=c(110, 100, 92), hairstyle="bald", lip=c(90, 60, 56),
                   age=1.0, mole=False, lashes=False, earrings=False, glasses=None, top=(c(70, 60, 50), c(110, 96, 80)), flowers=False, wide=0.84, eye=0.85)

# --- Página 3: impostora sem a pinta (blusa de florzinha), você banguela (perdeu o canino) e o Romãozinho
CFG["rose_nm"] = dict(CFG["rose"], mole=False)
CFG["kidg"] = dict(CFG["kid"], gap=True)
CFG["romao"] = dict(skin=c(146, 98, 66), hi=c(170, 120, 86), sh=c(104, 66, 44), hair=c(26, 18, 14), hair_hi=c(70, 50, 40), hairstyle="top", lip=c(120, 70, 60),
                    age=0.0, mole=False, lashes=False, earrings=False, glasses=None, top=(c(150, 118, 78), c(150, 118, 78)), flowers=False, wide=0.84, eye=1.2, hoodie=False, dirt=True)
