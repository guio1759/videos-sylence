"""Dona Rose v2 — personagem vetorial detalhado (cairo), expressões por parâmetros interpoláveis."""
import math, random, cairo
OUT = (0.2, 0.11, 0.08)
def mix(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))
def c255(c): return tuple(v / 255 for v in c)
SKIN = c255((216, 162, 122)); SKIN_HI = c255((236, 188, 148)); SKIN_SH = c255((168, 112, 82))
PALE = c255((226, 206, 190)); MON = c255((150, 152, 126)); MON_SH = c255((84, 92, 78))
HAIR = c255((48, 30, 22)); HAIR_HI = c255((96, 62, 44)); LIP = c255((166, 82, 78))
BASE = dict(brow_h=0, brow_ang=0, eye_open=1.0, pupil=1.0, look_x=0, look_y=0, mouth_open=0, mouth_w=1.0, smile=0.1, teeth=0,
            tears=0, sweat=0, blush=0.5, pale=0, monster=0, glint=0, wrinkle=0)
def E(**kw): d = dict(BASE); d.update(kw); return d
EXP = {
 "neutro": E(), "falando": E(mouth_open=0.5, brow_h=0.2),
 "sorrindo": E(smile=1.0, mouth_w=1.15, mouth_open=0.18, teeth=1, eye_open=0.8, blush=0.9, brow_h=0.2),
 "medo": E(brow_h=0.9, brow_ang=0.9, eye_open=1.3, pupil=0.65, mouth_open=0.3, mouth_w=0.8, smile=-0.6, pale=0.7, sweat=1, blush=0, wrinkle=0.8),
 "pavor": E(brow_h=1.0, brow_ang=1.0, eye_open=1.45, pupil=0.45, mouth_open=1.0, mouth_w=0.9, smile=-0.5, pale=1, sweat=1, blush=0, teeth=1, wrinkle=1),
 "chorando": E(brow_h=0.3, brow_ang=1.0, eye_open=0.55, mouth_open=0.25, mouth_w=1.05, smile=-1.0, tears=1, blush=0.9, wrinkle=0.6),
 "brava": E(brow_h=-0.5, brow_ang=-1.0, eye_open=0.8, mouth_open=0.35, mouth_w=1.0, smile=-0.8, teeth=1, blush=0.8, wrinkle=0.7),
 "olhos fechados": E(eye_open=0.0, smile=0.3),
 "disfarçada": E(smile=1.0, mouth_w=1.55, mouth_open=0.22, teeth=1, eye_open=1.35, pupil=0.5, brow_h=0.5, blush=0.2, pale=0.35, glint=0.6),
 "disfarçada 2": E(smile=1.0, mouth_w=1.7, mouth_open=0.45, teeth=1, eye_open=1.45, pupil=0.35, brow_h=0.7, blush=0, pale=0.5, glint=1.0),
 "monstro": E(monster=1, smile=0.2, mouth_w=1.5, mouth_open=0.35, teeth=1, eye_open=1.2, brow_h=-0.6, brow_ang=-1, blush=0, wrinkle=1),
 "monstro gritando": E(monster=1, smile=-0.3, mouth_w=1.45, mouth_open=1.25, teeth=1, eye_open=1.4, brow_h=-0.7, brow_ang=-1, blush=0, wrinkle=1),
}
def lerp(a, b, u): return {k: a[k] + (b[k] - a[k]) * u for k in a}

def st(ctx, col=OUT, w=3.5):
    ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
def ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(rx, .01), max(ry, .01)); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
def face_path(ctx):
    ctx.move_to(-86, -20); ctx.curve_to(-92, -100, 92, -100, 86, -20); ctx.curve_to(94, 45, 68, 98, 0, 110); ctx.curve_to(-68, 98, -94, 45, -86, -20); ctx.close_path()
def curls(ctx, pts, seed, r0, r1):
    rnd = random.Random(seed)
    for (x, y) in pts:
        r = rnd.uniform(r0, r1); ell(ctx, x, y, r, r * rnd.uniform(0.85, 1.0)); ctx.set_source_rgb(*HAIR); ctx.fill_preserve(); st(ctx, (0.1, 0.06, 0.04), 2.5)
        a = rnd.uniform(3.4, 4.6); ctx.new_sub_path(); ctx.arc(x, y, r * 0.55, a, a + 1.6); st(ctx, HAIR_HI, 2.2)
        ctx.new_sub_path(); ctx.arc(x + r * .1, y + r * .1, r * 0.28, a + 2.5, a + 4.2); st(ctx, HAIR_HI, 1.6)

def bust(ctx, t=0.0, mon=0.0):
    br = math.sin(t * 2.0) * 2.5
    skin = mix(SKIN, MON, mon)
    # ombros / casaco
    ctx.move_to(-230, 400); ctx.curve_to(-235, 230, -170, 165 + br, -70, 150 + br); ctx.line_to(70, 150 + br); ctx.curve_to(170, 165 + br, 235, 230, 230, 400); ctx.close_path()
    g = cairo.LinearGradient(-230, 0, 230, 0); g.add_color_stop_rgb(0, .42, .1, .1); g.add_color_stop_rgb(.5, .52, .14, .13); g.add_color_stop_rgb(1, .3, .07, .08)
    ctx.set_source(g); ctx.fill_preserve(); st(ctx)
    # vestido
    ctx.move_to(-78, 152 + br); ctx.curve_to(-60, 230, 60, 230, 78, 152 + br); ctx.line_to(105, 400); ctx.line_to(-105, 400); ctx.close_path()
    ctx.set_source_rgb(.82, .66, .42); ctx.fill_preserve(); st(ctx)
    ctx.save(); ctx.move_to(-78, 152 + br); ctx.curve_to(-60, 230, 60, 230, 78, 152 + br); ctx.line_to(105, 400); ctx.line_to(-105, 400); ctx.close_path(); ctx.clip()
    rnd = random.Random(5)
    for _ in range(9):
        fx, fy = rnd.uniform(-90, 90), rnd.uniform(240, 400)
        for k in range(5):
            a = k * 1.2566 + fx; ell(ctx, fx + math.cos(a) * 11, fy + math.sin(a) * 11, 9, 9); ctx.set_source_rgb(.62, .16, .14); ctx.fill()
        ell(ctx, fx, fy, 5, 5); ctx.set_source_rgb(.9, .7, .25); ctx.fill()
    ctx.restore()
    # decote (pele) + pescoço
    ctx.move_to(-70, 150 + br); ctx.curve_to(-50, 215, 50, 215, 70, 150 + br); ctx.close_path(); ctx.set_source_rgb(*mix(skin, (0, 0, 0), .12)); ctx.fill_preserve(); st(ctx)
    ctx.move_to(-48, 80); ctx.line_to(-56, 165 + br); ctx.curve_to(-20, 185 + br, 20, 185 + br, 56, 165 + br); ctx.line_to(48, 80); ctx.close_path()
    g = cairo.LinearGradient(0, 90, 0, 170); g.add_color_stop_rgb(0, *mix(skin, (0, 0, 0), .38)); g.add_color_stop_rgb(1, *skin); ctx.set_source(g); ctx.fill_preserve(); st(ctx)
    for sx in (-1, 1):  # lapela do casaco
        ctx.move_to(sx * 70, 150 + br); ctx.line_to(sx * 112, 400); st(ctx, (.2, .04, .05), 5)

def head(ctx, p, t=0.0, mouth=None):
    """p = dict de expressão. mouth = (open, w) do lip-sync (sobrepõe)."""
    mon = p["monster"]; rnd = random.Random(1)
    skin = mix(mix(SKIN, PALE, p["pale"] * 0.55), MON, mon); hi = mix(mix(SKIN_HI, PALE, p["pale"] * .6), mix(MON, (1, 1, 1), .15), mon); sh = mix(SKIN_SH, MON_SH, mon)
    # cabelo de trás
    back = [(math.cos(a) * rx, math.sin(a) * ry - 10) for rx, ry, n, a0, a1 in ((112, 112, 16, math.radians(150), math.radians(390)), (128, 122, 14, math.radians(160), math.radians(380)))
            for a in [a0 + (a1 - a0) * i / (n - 1) for i in range(n)]]
    back += [(sx * (104 + 8 * k % 3), 20 + k * 24) for sx in (-1, 1) for k in range(5)] + [(sx * 122, 10 + k * 26) for sx in (-1, 1) for k in range(4)]
    ctx.save(); ell(ctx, 0, -15, 112, 108); ctx.set_source_rgb(*HAIR); ctx.fill(); ctx.restore()
    curls(ctx, back, 2, 20, 28)
    # orelhas + brincos
    for sx in (-1, 1):
        ell(ctx, sx * 88, 8, 11, 18); ctx.set_source_rgb(*sh); ctx.fill_preserve(); st(ctx, OUT, 3)
        ctx.new_sub_path(); ctx.arc(sx * 90, 38, 10, 0, 2 * math.pi); st(ctx, (.85, .62, .15), 4)
    # rosto
    face_path(ctx); g = cairo.RadialGradient(-20, -10, 10, 0, 10, 125); g.add_color_stop_rgb(0, *hi); g.add_color_stop_rgb(.6, *skin); g.add_color_stop_rgb(1, *sh)
    ctx.set_source(g); ctx.fill_preserve(); st(ctx)
    ctx.save(); face_path(ctx); ctx.clip()
    g = cairo.LinearGradient(20, 0, 100, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .15, .05, .02, .38); ctx.set_source(g); ctx.paint()   # sombra lateral
    for sx in (-1, 1):
        g = cairo.RadialGradient(sx * 52, 34, 2, sx * 52, 34, 30); g.add_color_stop_rgba(0, .85, .3, .25, .42 * p["blush"]); g.add_color_stop_rgba(1, .85, .3, .25, 0); ctx.set_source(g); ctx.paint()
    if mon > 0:
        for sx in (-1, 1):
            g = cairo.RadialGradient(sx * 36, -12, 4, sx * 36, -12, 42); g.add_color_stop_rgba(0, .05, .0, .02, .85 * mon); g.add_color_stop_rgba(1, .05, 0, .02, 0); ctx.set_source(g); ctx.paint()
        r2 = random.Random(9)
        for _ in range(7):
            x, y = r2.uniform(-70, 70), r2.uniform(-70, 90); ctx.move_to(x, y)
            for _ in range(3): x += r2.uniform(-14, 14); y += r2.uniform(6, 16); ctx.line_to(x, y)
            ctx.set_source_rgba(.35, .05, .1, .7 * mon); ctx.set_line_width(1.8); ctx.stroke()
    ctx.restore()
    # papada, sulcos, rugas
    ctx.move_to(-38, 100); ctx.curve_to(-15, 108, 15, 108, 38, 100); st(ctx, sh, 2.5)
    for sx in (-1, 1):
        ctx.move_to(sx * 22, 36); ctx.curve_to(sx * 34, 48, sx * 40, 60, sx * 38, 74); st(ctx, sh, 2.2 + p["wrinkle"])
        ctx.move_to(sx * 20, 6); ctx.curve_to(sx * 32, 12, sx * 46, 10, sx * 54, 4); st(ctx, sh, 1.8)   # olheira
    for k in range(3):
        a = p["wrinkle"] * max(0, p["brow_h"])
        if a > 0.1: ctx.move_to(-40, -62 - k * 9); ctx.curve_to(-15, -67 - k * 9, 15, -67 - k * 9, 40, -62 - k * 9); ctx.set_source_rgba(*sh, a); ctx.set_line_width(2); ctx.stroke()
    if p["brow_ang"] < -0.3:
        for sx in (-1, 1): ctx.move_to(sx * 5, -40); ctx.line_to(sx * 7, -24); st(ctx, sh, 2.5)
    # olhos
    eo = max(0, p["eye_open"])
    for sx in (-1, 1):
        ex, ey = sx * 36, -12; h = 13 * eo
        def almond():
            ctx.move_to(ex - 23, ey + 1); ctx.curve_to(ex - 10, ey - h * 1.35, ex + 10, ey - h * 1.35, ex + 23, ey + 1); ctx.curve_to(ex + 10, ey + h * .9, ex - 10, ey + h * .9, ex - 23, ey + 1); ctx.close_path()
        if eo > 0.08:
            almond(); ctx.set_source_rgb(*mix((.97, .95, .92), (1, .95, .8), mon)); ctx.fill()
            ctx.save(); almond(); ctx.clip()
            ix, iy = ex + p["look_x"] * 8, ey + p["look_y"] * 5
            if mon > 0.5:
                g = cairo.RadialGradient(ix, iy, 1, ix, iy, 22); g.add_color_stop_rgba(0, 1, 1, .95, 1); g.add_color_stop_rgba(1, 1, .75, .5, .9); ctx.set_source(g); ctx.paint()
            else:
                ell(ctx, ix, iy, 11, 11); g = cairo.RadialGradient(ix, iy, 2, ix, iy, 11); g.add_color_stop_rgb(0, .45, .25, .12); g.add_color_stop_rgb(1, .2, .1, .05); ctx.set_source(g); ctx.fill()
                ell(ctx, ix, iy, 5 * p["pupil"], 5 * p["pupil"]); ctx.set_source_rgb(.02, .01, .01); ctx.fill()
                if p["glint"] > 0:
                    g = cairo.RadialGradient(ix, iy, 0, ix, iy, 9); g.add_color_stop_rgba(0, 1, .1, .05, p["glint"]); g.add_color_stop_rgba(1, 1, 0, 0, 0); ctx.set_source(g); ctx.paint()
                ell(ctx, ix - 4, iy - 4, 2.6, 2.6); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            g = cairo.LinearGradient(0, ey - h * 1.3, 0, ey); g.add_color_stop_rgba(0, 0, 0, 0, .35); g.add_color_stop_rgba(1, 0, 0, 0, 0); ctx.set_source(g); ctx.paint()
            ctx.restore()
            ctx.move_to(ex - 23, ey + 1); ctx.curve_to(ex - 10, ey - h * 1.35, ex + 10, ey - h * 1.35, ex + 23, ey + 1); st(ctx, OUT, 4.5)
            ctx.move_to(ex + 23, ey + 1); ctx.curve_to(ex + 10, ey + h * .9, ex - 10, ey + h * .9, ex - 23, ey + 1); st(ctx, sh, 1.8)
            for k in range(3): ctx.move_to(ex + sx * (14 + k * 4), ey - h * (.75 - k * .22)); ctx.line_to(ex + sx * (19 + k * 4), ey - h * (.75 - k * .22) - 5); st(ctx, OUT, 2)
        else:
            ctx.move_to(ex - 23, ey + 1); ctx.curve_to(ex - 10, ey + 7, ex + 10, ey + 7, ex + 23, ey + 1); st(ctx, OUT, 4)
        ctx.move_to(ex - 20, ey - 14 - h * .5); ctx.curve_to(ex - 8, ey - 20 - h * .6, ex + 8, ey - 20 - h * .6, ex + 20, ey - 13 - h * .5); st(ctx, sh, 1.8)   # dobra da pálpebra
        by = ey - 30 - p["brow_h"] * 9 - h * .25
        ctx.move_to(ex - sx * 20, by - p["brow_ang"] * 9 + 3); ctx.curve_to(ex - sx * 6, by - 7 - p["brow_ang"] * 3, ex + sx * 12, by - 7 + p["brow_ang"] * 2, ex + sx * 25, by + 2 + p["brow_ang"] * 5); st(ctx, HAIR, 8)
    # nariz
    g = cairo.RadialGradient(-3, 30, 2, 0, 32, 20); g.add_color_stop_rgba(0, *hi, .9); g.add_color_stop_rgba(1, *hi, 0); ctx.set_source(g); ell(ctx, 0, 32, 20, 16); ctx.fill()
    ctx.move_to(-9, 2); ctx.curve_to(-11, 18, -19, 28, -17, 38); ctx.curve_to(-12, 44, -5, 42, 0, 44); ctx.curve_to(5, 42, 12, 44, 17, 38); ctx.curve_to(19, 30, 13, 24, 12, 16); st(ctx, sh, 2.6)
    for sx in (-1, 1): ell(ctx, sx * 8, 40, 4.5, 2.6); ctx.set_source_rgb(.25, .1, .08); ctx.fill()
    # pinta (bochecha direita dela = esquerda de quem olha)
    ell(ctx, -50, 22, 5.5, 6.5); ctx.set_source_rgb(.16, .08, .05); ctx.fill()
    # boca
    mo, mw = (p["mouth_open"], p["mouth_w"]) if mouth is None else (max(p["mouth_open"] * .3, mouth[0]) if mon < .5 else max(p["mouth_open"] * .5, mouth[0] * 1.3), p["mouth_w"] * mouth[1])
    w = 27 * mw; cy = 68 - p["smile"] * 8; ym = 68 + p["smile"] * 4; yb = ym + mo * 28
    ct = (ym - .25 * cy) / .75; cb = (yb - .25 * cy) / .75
    def interior():
        ctx.move_to(-w, cy); ctx.curve_to(-w * .5, ct, w * .5, ct, w, cy); ctx.curve_to(w * .5, cb, -w * .5, cb, -w, cy); ctx.close_path()
    lip = mix(LIP, (.25, .12, .12), mon)
    if mo > 0.04:
        interior(); ctx.set_source_rgb(.16, .03, .04); ctx.fill()
        ctx.save(); interior(); ctx.clip()
        if mon > .5:
            n = 11
            for row, (y0, sgn, th) in enumerate(((min(cy, ym) - 4, 1, 6 + mo * 9), (yb + 3, -1, 5 + mo * 7))):
                for i in range(n):
                    tx = -w + 2 * w * (i + .5) / n; tw = w / n
                    ctx.move_to(tx - tw, y0); ctx.line_to(tx + tw, y0); ctx.line_to(tx, y0 + sgn * th * (1.5 if i in (2, 8) else 1)); ctx.close_path()
                    ctx.set_source_rgb(.85, .75, .45); ctx.fill_preserve(); st(ctx, (.3, .2, .1), 1.2)
        else:
            if p["teeth"] > 0 or mo > .3:
                ctx.rectangle(-w, min(cy, ym) - 8, 2 * w, 8 + min(9, mo * 14) + max(0, ym - cy) * .5); ctx.set_source_rgb(.96, .94, .88); ctx.fill()
                for i in range(-3, 4): ctx.move_to(i * w / 3.6, ym - 8); ctx.line_to(i * w / 3.6, ym + 10); ctx.set_source_rgba(.5, .4, .35, .5); ctx.set_line_width(1); ctx.stroke()
            if mo > .35: ell(ctx, 0, yb + 2, w * .55, mo * 11); ctx.set_source_rgb(.75, .32, .34); ctx.fill()
            if mo > .7 and p["teeth"] > 0: ctx.rectangle(-w * .6, yb - 6, 1.2 * w, 8); ctx.set_source_rgb(.93, .9, .84); ctx.fill()
        ctx.restore()
    # lábio superior
    ctx.move_to(-w, cy); ctx.curve_to(-w * .55, ct - 7, -8, ct - 10, -4, ym - 8); ctx.line_to(0, ym - 6); ctx.line_to(4, ym - 8); ctx.curve_to(8, ct - 10, w * .55, ct - 7, w, cy)
    ctx.curve_to(w * .5, ct, -w * .5, ct, -w, cy); ctx.close_path(); ctx.set_source_rgb(*mix(lip, (0, 0, 0), .15)); ctx.fill_preserve(); st(ctx, OUT, 2)
    # lábio inferior
    ctx.move_to(-w, cy); ctx.curve_to(-w * .5, cb, w * .5, cb, w, cy); ctx.curve_to(w * .55, cb + 13, -w * .55, cb + 13, -w, cy); ctx.close_path()
    ctx.set_source_rgb(*lip); ctx.fill_preserve(); st(ctx, OUT, 2)
    ell(ctx, -4, yb + 5.5 if mo > .04 else ym + 5.5, w * .3, 2); ctx.set_source_rgba(1, .85, .8, .35); ctx.fill()
    if p["smile"] > .4 or mw > 1.3:
        for sx in (-1, 1): ctx.move_to(sx * (w + 2), cy - 5); ctx.curve_to(sx * (w + 7), cy - 1, sx * (w + 6), cy + 5, sx * (w + 2), cy + 8); st(ctx, sh, 2)
    if mon > .5:
        for k, (dx, ln) in enumerate(((-w * .4, 22), (w * .1, 34), (w * .5, 16))): ctx.move_to(dx, yb + 10); ctx.line_to(dx + 1, yb + 10 + ln + 4 * math.sin(t * 3 + k)); st(ctx, (.5, .03, .05), 3.5)
    # lágrimas / suor
    if p["tears"] > 0:
        for sx in (-1, 1):
            ctx.move_to(sx * 30, 0); ctx.curve_to(sx * 34, 20, sx * 40, 40, sx * 42, 62); ctx.set_source_rgba(.7, .88, 1, .75 * p["tears"]); ctx.set_line_width(4.5); ctx.stroke()
            yy = 20 + (t * 45 + sx * 13) % 55; ell(ctx, sx * (33 + yy * .16), yy, 4.5, 7); ctx.set_source_rgba(.8, .93, 1, .95 * p["tears"]); ctx.fill()
    if p["sweat"] > 0:
        for k, (x, y) in enumerate(((62, -58), (-70, -40))):
            yy = y + (t * 25 + k * 17) % 26; ctx.move_to(x, yy - 9); ctx.curve_to(x + 7, yy + 2, x + 5, yy + 7, x, yy + 7); ctx.curve_to(x - 5, yy + 7, x - 7, yy + 2, x, yy - 9)
            ctx.set_source_rgba(.75, .9, 1, .85 * p["sweat"]); ctx.fill()
    # franja
    front = [(math.cos(a) * 84, math.sin(a) * 88 - 4) for a in [math.radians(195 + i * 150 / 11) for i in range(12)]] + [(sx * 93, -30 + k * 22) for sx in (-1, 1) for k in range(3)]
    curls(ctx, front, 4, 13, 18)

def draw(ctx, p, x, y, s, t=0.0, mouth=None, tilt=0.0, with_bust=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if with_bust: bust(ctx, t, p["monster"])
    ctx.translate(math.sin(t * 1.3) * 1.5, math.sin(t * 2.0) * 2.0); ctx.rotate(tilt + math.sin(t * 0.9) * 0.012)
    head(ctx, p, t, mouth); ctx.restore()
