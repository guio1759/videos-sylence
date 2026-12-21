"""Elenco novo: VOCÊ (menina, cabelo comprido, camiseta mostarda nº 7) e DONA NAIR (coque branco, xale roxo, um olho cego).
Convenção: pé em (0,0), topo da cabeça ~ -1000. flip=True = REFLEXO (tudo invertido: olho cego do outro lado, 7 ao contrário).
A avó de VERDADE tem o olho branco do lado ESQUERDO da tela; a falsa = flip."""
import math, random, cairo
import chars as C
from chars import c as rgb, ell, st, mix, OUT
C.CFG["nair"] = dict(skin=rgb(206, 160, 128), hi=rgb(230, 188, 156), sh=rgb(150, 104, 80), hair=rgb(188, 186, 188), hair_hi=rgb(236, 234, 234), hairstyle="bun", lip=rgb(150, 92, 86), age=1.0, mole=False, lashes=False, earrings=False,
                     glasses=None, top=(rgb(92, 52, 104), rgb(58, 60, 74)), flowers=False, wide=.93, eye=.98)
C.CFG["voce"] = dict(skin=rgb(214, 160, 120), hi=rgb(238, 190, 152), sh=rgb(166, 112, 82), hair=rgb(52, 30, 22), hair_hi=rgb(116, 72, 48), hairstyle="bald", lip=rgb(186, 104, 94), age=0.0, mole=False, lashes=True, earrings=False,
                     glasses=None, top=(rgb(222, 164, 40), rgb(222, 164, 40)), flowers=False, wide=.9, eye=1.18)
SHAWL = rgb(104, 58, 118); DRESS = rgb(62, 66, 84); TEE = rgb(224, 166, 42); JEANS = rgb(58, 82, 122); SHOE = rgb(224, 222, 214); HAIR = rgb(52, 30, 22); HAIRH = rgb(120, 76, 50)
def stroke(c, col, w): c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def tube(c, pts, w0, w1, col, ow=4.5):
    """membro que afina, com juntas redondas, contorno e luz lateral"""
    n = len(pts) - 1
    for (e, cc) in ((ow, mix(col, (0, 0, 0), .68)), (0, col)):
        for i in range(n):
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]; a = math.atan2(y1 - y0, x1 - x0); r0 = (w0 + (w1 - w0) * i / n) / 2 + e; r1 = (w0 + (w1 - w0) * (i + 1) / n) / 2 + e
            c.new_path(); c.arc(x0, y0, r0, a + math.pi / 2, a - math.pi / 2); c.arc(x1, y1, r1, a - math.pi / 2, a + math.pi / 2); c.close_path(); c.set_source_rgb(*cc); c.fill()
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]; a = math.atan2(y1 - y0, x1 - x0) - math.pi / 2; r = w0 * .22; c.move_to(x0 + math.cos(a) * r, y0 + math.sin(a) * r); c.line_to(x1 + math.cos(a) * r * .8, y1 + math.sin(a) * r * .8)
        c.set_source_rgba(1, 1, 1, .10); c.set_line_width(w0 * .22); c.set_line_cap(1); c.stroke()
def palm(c, x, y, s, skin, side=1, rot=0.0, spread=1.0, old=False, backside=False):
    """mão aberta (palma pro espectador), dedos pra cima. side=+1 polegar à esquerda"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * side, s); dk = mix(skin, (0, 0, 0), .62)
    F = [(-20, -30, -.24, 52), (-7, -36, -.07, 60), (8, -35, .08, 56), (21, -28, .24, 44)]
    for e, cc in ((3.6, dk), (0, skin)):
        for (fx, fy, a, L) in F:
            a *= spread; c.move_to(fx, fy); c.line_to(fx + math.sin(a) * L, fy - math.cos(a) * L); stroke(c, cc, (13 if not old else 11.5) + 2 * e)
        c.move_to(-20, 2); c.line_to(-46, -20); stroke(c, cc, 14 + 2 * e)
        c.new_path(); c.move_to(-26, -32); c.curve_to(-10, -42, 14, -42, 27, -30); c.curve_to(32, 0, 24, 28, 14, 34); c.line_to(-14, 34); c.curve_to(-26, 22, -30, 0, -26, -32); c.close_path()
        if e: stroke(c, cc, 2 * e)
        else: c.set_source_rgb(*cc); c.fill()
    if not backside:
        for (x0, y0, x1, y1, x2, y2) in ((-20, 6, -4, -8, 18, -8), (-20, 14, 0, 6, 16, 10), (-14, -6, -14, 12, -4, 28)): c.move_to(x0, y0); c.curve_to(x0, y0, x1, y1, x2, y2); c.set_source_rgba(*mix(skin, (.3, 0, 0), .5), .5); c.set_line_width(2); c.stroke()
    else:
        for (fx, fy, a, L) in F: ell(c, fx + math.sin(a) * L, fy - math.cos(a) * L + 2, 4, 5); c.set_source_rgba(1, .9, .85, .6); c.fill()
    if old:
        for (fx, fy, a, L) in F:
            for q in (.35, .68): ell(c, fx + math.sin(a) * L * q, fy - math.cos(a) * L * q, 6, 2); c.set_source_rgba(*dk, .35); c.fill()
    c.restore()
def fist(c, x, y, s, skin):
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 27, 25); c.set_source_rgb(*skin); c.fill_preserve(); stroke(c, mix(skin, (0, 0, 0), .62), 4)
    for k in range(3): c.move_to(-12 + k * 12, -16); c.line_to(-12 + k * 12, 4); c.set_source_rgba(*mix(skin, (0, 0, 0), .6), .6); c.set_line_width(2.5); c.stroke()
    c.restore()
# ------------------------------------------------------------- cabeças
def eye_blind(c, cfg, p, side=-1, glow=0.0):
    eo = max(0, p["eye_open"]); es = cfg["eye"]; W = cfg["wide"]; ex, ey = side * 36 * W, -12; h = 13 * eo * es; ew = 23 * es
    if eo < .1: return
    def al(): c.move_to(ex - ew, ey + 1); c.curve_to(ex - 10, ey - h * 1.35, ex + 10, ey - h * 1.35, ex + ew, ey + 1); c.curve_to(ex + 10, ey + h * .9, ex - 10, ey + h * .9, ex - ew, ey + 1); c.close_path()
    al(); g = cairo.RadialGradient(ex + p["look_x"] * 6, ey, 1, ex, ey, 24); g.add_color_stop_rgb(0, .97, .99, 1); g.add_color_stop_rgb(.4, .80, .88, .93); g.add_color_stop_rgb(.55, .93, .96, .97); g.add_color_stop_rgb(1, .86, .88, .88); c.set_source(g); c.fill()
    al(); st(c, OUT, 3.2)
    if glow > 0:
        g = cairo.RadialGradient(ex, ey, 0, ex, ey, 70); g.add_color_stop_rgba(0, .85, 1, 1, .95 * glow); g.add_color_stop_rgba(.25, .55, .85, 1, .5 * glow); g.add_color_stop_rgba(1, .3, .6, 1, 0); c.save(); c.set_operator(cairo.OPERATOR_ADD); c.set_source(g); c.arc(ex, ey, 70, 0, 6.3); c.fill(); c.restore()
def head_nair(c, p, t, mouth=None, evil=0.0, glow=0.0):
    cfg = C.CFG["nair"]
    if evil > 0: cfg = dict(cfg, skin=mix(cfg["skin"], (.60, .62, .66), .62 * evil), hi=mix(cfg["hi"], (.84, .87, .90), .7 * evil), sh=mix(cfg["sh"], (.22, .20, .30), .7 * evil), lip=mix(cfg["lip"], (.30, .06, .10), .8 * evil))
    c.save(); c.scale(1 - .04 * evil, 1 + .13 * evil); C.head(c, cfg, p, t, mouth)
    if evil > 0:
        for sx in (-1, 1):
            g = cairo.RadialGradient(sx * 34, -10, 14, sx * 34, -8, 46); g.add_color_stop_rgba(0, .06, 0, .04, 0); g.add_color_stop_rgba(.42, .06, 0, .05, .75 * evil); g.add_color_stop_rgba(1, .06, 0, .04, 0); c.set_source(g); c.arc(sx * 34, -8, 46, 0, 6.3); c.fill()
        r = random.Random(3)
        for i in range(9):
            sx = r.choice((-1, 1)); x, y = sx * r.uniform(30, 66), r.uniform(-50, 50); c.move_to(x, y)
            for _ in range(4): x += sx * r.uniform(-4, 9); y += r.uniform(3, 13); c.line_to(x, y)
            c.set_source_rgba(.32, .10, .30, .55 * evil); c.set_line_width(1.7); c.stroke()
    eye_blind(c, cfg, p, -1, glow)
    if evil > 0:   # pupila do olho bom vira um pontinho
        ex, ey = 36 * cfg["wide"] + p["look_x"] * 8, -12 + p["look_y"] * 5; ell(c, ex, ey, 2.6, 2.6); c.set_source_rgba(1, .25, .1, evil); c.fill()
    for (x0, y0, x1, y1) in ((-70, -52, -92, 18), (72, -50, 94, 24)): c.move_to(x0, y0); c.curve_to(x0 + (x1 - x0) * 1.2, y0 + 16, x1, y1 - 24, x1 + (-6 if x1 < 0 else 6), y1 + 14); stroke(c, (.80, .79, .80), 3)  # fios soltos
    c.restore()
def hair_back(c, t, W=1.0):
    sw = math.sin(t * 1.4) * 4; c.move_to(-96, -30); c.curve_to(-122, -132, 122, -132, 96, -30); c.curve_to(112, 60, 118 + sw, 150, 104 + sw, 236); c.curve_to(60, 252, 40, 236, 0, 240); c.curve_to(-40, 236, -60, 252, -104 + sw, 236); c.curve_to(-118 + sw, 150, -112, 60, -96, -30); c.close_path()
    g = cairo.LinearGradient(-110, 0, 110, 0); g.add_color_stop_rgb(0, *mix(HAIR, (0, 0, 0), .3)); g.add_color_stop_rgb(.4, *HAIR); g.add_color_stop_rgb(1, *mix(HAIR, (0, 0, 0), .45)); c.set_source(g); c.fill_preserve(); stroke(c, mix(HAIR, (0, 0, 0), .6), 4)
def strands(c, xs, y0, y1, a=.5):
    for x in xs: c.move_to(x * .8, y0); c.curve_to(x * 1.1, y0 + (y1 - y0) * .3, x * 1.05, y0 + (y1 - y0) * .7, x * 1.12, y1); c.set_source_rgba(*HAIRH, a); c.set_line_width(2.6); c.stroke()
def head_voce(c, p, t, mouth=None, evil=0.0):
    C.head(c, C.CFG["voce"], p, t, mouth)
    c.move_to(-92, 6); c.curve_to(-104, -70, -70, -112, 0, -112); c.curve_to(70, -112, 104, -70, 92, 6); c.curve_to(86, -26, 76, -44, 62, -52); c.curve_to(30, -44, -8, -50, -26, -72); c.curve_to(-40, -50, -70, -40, -80, -22); c.curve_to(-86, -10, -88, 0, -92, 6); c.close_path()
    g = cairo.LinearGradient(0, -112, 0, -30); g.add_color_stop_rgb(0, *mix(HAIR, HAIRH, .45)); g.add_color_stop_rgb(1, *HAIR); c.set_source(g); c.fill_preserve(); stroke(c, mix(HAIR, (0, 0, 0), .6), 3.6)
    for (x0, x1) in ((-26, -64), (-20, 10), (-14, 40), (-8, 66)): c.move_to(x0, -100); c.curve_to(x0 + (x1 - x0) * .5, -96, x1 - 2, -78, x1, -56); c.set_source_rgba(*HAIRH, .7); c.set_line_width(2.6); c.stroke()
    for sx in (-1, 1):
        sw = math.sin(t * 1.4 + sx) * 3; c.move_to(sx * 84, -34); c.curve_to(sx * 104, 20, sx * 106, 100, sx * 98 + sw, 190); c.curve_to(sx * 90 + sw, 206, sx * 80 + sw, 200, sx * 74 + sw, 184); c.curve_to(sx * 88, 100, sx * 90, 40, sx * 74, -20); c.close_path(); c.set_source_rgb(*mix(HAIR, HAIRH, .12)); c.fill_preserve(); stroke(c, mix(HAIR, (0, 0, 0), .6), 3)
        c.move_to(sx * 92, 0); c.curve_to(sx * 98, 60, sx * 98, 120, sx * 88 + sw, 184); c.set_source_rgba(*HAIRH, .6); c.set_line_width(2.4); c.stroke()
    if evil > 0:
        for sx in (-1, 1): g = cairo.RadialGradient(sx * 33, -10, 14, sx * 33, -8, 46); g.add_color_stop_rgba(0, .06, 0, .04, 0); g.add_color_stop_rgba(.42, .06, 0, .05, .7 * evil); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.arc(sx * 33, -8, 46, 0, 6.3); c.fill()
def back_nair(c, t):
    ell(c, 0, -10, 92, 100); c.set_source_rgb(.68, .67, .69); c.fill_preserve(); stroke(c, (.3, .29, .31), 4); ell(c, 0, -66, 48, 42); c.set_source_rgb(.78, .77, .79); c.fill_preserve(); stroke(c, (.35, .34, .36), 4)
    for k in range(-4, 5): c.move_to(k * 21, 70 - abs(k) * 8); c.curve_to(k * 22, 20, k * 12, -10, k * 6, -34); c.set_source_rgba(.95, .95, .97, .5); c.set_line_width(2.4); c.stroke()
    for r in (12, 24, 35): c.new_sub_path(); c.arc(0, -66, r, 2.4 + r * .06, 7.4 + r * .06); c.set_source_rgba(.5, .49, .52, .8); c.set_line_width(2.6); c.stroke()
def back_voce(c, t):
    hair_back(c, t); strands(c, (-84, -60, -36, -12, 14, 38, 62, 86), -70, 226, .55)
# ------------------------------------------------------------- corpos
def body_nair(c, t, pose, bk=False, evil=0.0):
    skin = mix(C.CFG["nair"]["skin"], (.60, .62, .66), .62 * evil); br = math.sin(t * 2) * 3
    for sx in (-1, 1): ell(c, sx * 46, -10, 46, 18); c.set_source_rgb(.22, .13, .12); c.fill_preserve(); stroke(c, (.08, .05, .05), 4)
    c.move_to(-108, -740); c.curve_to(-120, -520, -150, -260, -172, -30); c.curve_to(-90, -8, 90, -8, 172, -30); c.curve_to(150, -260, 120, -520, 108, -740); c.close_path()
    g = cairo.LinearGradient(-170, 0, 170, 0); g.add_color_stop_rgb(0, *mix(DRESS, (0, 0, 0), .45)); g.add_color_stop_rgb(.4, *DRESS); g.add_color_stop_rgb(1, *mix(DRESS, (0, 0, 0), .55)); c.set_source(g); c.fill_preserve(); path = c.copy_path(); stroke(c, mix(DRESS, (0, 0, 0), .7), 5)
    c.save(); c.append_path(path); c.clip(); r = random.Random(2)
    for _ in range(46): x, y = r.uniform(-160, 160), r.uniform(-720, -30); ell(c, x, y, 5, 5); c.set_source_rgba(.75, .72, .82, .35); c.fill()
    for x in (-104, -52, 6, 60, 112): c.move_to(x * .55, -480); c.curve_to(x * .8, -300, x, -160, x * 1.15, -20); c.set_source_rgba(0, 0, 0, .22); c.set_line_width(9); c.stroke()
    c.restore()
    # braços atrás do xale
    def arm(sx):
        w = math.sin(t * 1.6 + sx) * 3
        if pose == "rest": return [(sx * 100, -730), (sx * 128, -600), (sx * 34, -520 + w)]
        if pose == "glass": return [(sx * 100, -730), (sx * 176, -700), (sx * 158, -835)]
        if pose == "bang": u = abs(math.sin(t * 9 + (0 if sx > 0 else 1.5))); return [(sx * 100, -730), (sx * 178, -700 + 14 * u), (sx * (150 + 8 * u), -850 + 34 * u)]
        if pose == "reach": return [(sx * 100, -730), (sx * 170, -790), (sx * 210, -930)]
        if pose == "write": return [(sx * 100, -730), (sx * 140, -600), (sx * 70, -560)] if sx > 0 else [(sx * 100, -730), (sx * 140, -610), (sx * 60, -540)]
        if pose == "one": return [(sx * 100, -730), (sx * 176, -700), (sx * 158, -835)] if sx > 0 else [(sx * 100, -730), (sx * 134, -600), (sx * 110, -470 + w)]
        if pose == "oneL": return [(sx * 100, -730), (sx * 176, -700), (sx * 158, -835)] if sx < 0 else [(sx * 100, -730), (sx * 134, -600), (sx * 110, -470 + w)]
        if pose == "look": return [(sx * 100, -730), (sx * 134, -610), (sx * 62, -650 + w)]
        return [(sx * 100, -730), (sx * 134, -600), (sx * 118, -470 + w)]
    A = {sx: arm(sx) for sx in (-1, 1)}
    def arms():
        for sx in (-1, 1): tube(c, A[sx], 62, 44, mix(DRESS, (1, 1, 1), .06))
    def shawl():
        c.move_to(-58, -822 + br); c.curve_to(-140, -800 + br, -160, -700, -158, -600); c.curve_to(-110, -560, -40, -520, 0, -470); c.curve_to(40, -520, 110, -560, 158, -600); c.curve_to(160, -700, 140, -800 + br, 58, -822 + br); c.close_path()
        g = cairo.LinearGradient(-150, -800, 150, -560); g.add_color_stop_rgb(0, *mix(SHAWL, (1, 1, 1), .14)); g.add_color_stop_rgb(.5, *SHAWL); g.add_color_stop_rgb(1, *mix(SHAWL, (0, 0, 0), .5)); c.set_source(g); c.fill_preserve(); stroke(c, mix(SHAWL, (0, 0, 0), .7), 5)
        for k in range(15):
            u = k / 14; x = -158 + 316 * u; y = -600 + 130 * (1 - abs(2 * u - 1)); c.move_to(x, y); c.line_to(x + 3 * math.sin(t * 2 + k), y + 32); stroke(c, mix(SHAWL, (0, 0, 0), .25), 4)
        for x in (-110, -60, 60, 110): c.move_to(x * .55, -812); c.curve_to(x, -740, x * 1.1, -660, x * .7, -590); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(7); c.stroke()
    def fore():
        for sx in (-1, 1): tube(c, A[sx][1:], 53, 44, mix(DRESS, (1, 1, 1), .06))
    if bk: c.rectangle(-32, -880, 64, 90); c.set_source_rgb(*mix(skin, (0, 0, 0), .35)); c.fill_preserve(); stroke(c, mix(skin, (0, 0, 0), .65), 3)
    arms(); shawl(); fore()
    if not bk:
        c.move_to(-34, -860); c.line_to(-40, -812 + br); c.curve_to(-14, -784, 14, -784, 40, -812 + br); c.line_to(34, -860); c.close_path(); c.set_source_rgb(*mix(skin, (0, 0, 0), .28)); c.fill_preserve(); stroke(c, mix(skin, (0, 0, 0), .65), 3)
        c.move_to(-52, -818 + br); c.line_to(0, -742); c.line_to(52, -818 + br); stroke(c, mix(SHAWL, (0, 0, 0), .6), 7); ell(c, 0, -738, 11, 11); c.set_source_rgb(.85, .7, .3); c.fill()
    for sx in (-1, 1):
        x, y = A[sx][-1]
        if pose in ("glass", "bang", "reach") or (pose == "one" and sx > 0) or (pose == "oneL" and sx < 0): palm(c, x, y - 18, 1.12, skin, side=-sx, rot=sx * .1, old=True, backside=bk)
        else: fist(c, x, y + 6, 1.0, skin)
    return A
def body_voce(c, t, pose, bk=False, walk=0.0, num=True):
    skin = C.CFG["voce"]["skin"]; br = math.sin(t * 2.1) * 3
    for sx in (-1, 1):
        a = math.sin(walk * 2 * math.pi) * sx; k = 34 * max(0, a)
        tube(c, [(sx * 42, -470), (sx * 46, -250 - k * .4), (sx * 44, -40 - k)], 74, 54, JEANS)
        y = -k; c.move_to(sx * 44 - 32, y - 44); c.line_to(sx * 44 + 32, y - 44); c.curve_to(sx * 44 + 44, y - 20, sx * 58 + 34, y - 6, sx * 56 + 30, y); c.line_to(sx * 36 - 32, y); c.curve_to(sx * 36 - 40, y - 16, sx * 44 - 36, y - 30, sx * 44 - 32, y - 44); c.close_path(); c.set_source_rgb(*SHOE); c.fill_preserve(); stroke(c, (.2, .18, .18), 4)
    sw = math.sin(t * 1.7) * 3
    def arm(sx):
        if pose == "candle" and sx > 0: return [(sx * 96, -715), (sx * 128, -600), (sx * 92, -640)]
        if pose in ("glass",): return [(sx * 96, -715), (sx * 160, -660), (sx * 146, -800)]
        if pose == "bang": u = abs(math.sin(t * 9 + (0 if sx > 0 else 1.5))); return [(sx * 96, -715), (sx * 164, -660 + 14 * u), (sx * (140 + 8 * u), -815 + 34 * u)]
        if pose == "push": return [(sx * 96, -715), (sx * 200, -720), (sx * 214, -860)]
        if pose == "pull" and sx > 0: return [(sx * 96, -715), (sx * 170, -740), (sx * 190, -850)]
        if pose == "knock" and sx > 0: u = max(0, math.sin(t * 12)); return [(sx * 96, -715), (sx * 150, -690), (sx * (120 + 16 * u), -800)]
        if pose == "open": return [(sx * 96, -715), (sx * 190, -650), (sx * 282, -712)]
        if pose == "chest": return [(sx * 96, -715), (sx * 134, -590), (sx * 30, -640)]
        s = math.sin(walk * 2 * math.pi) * 26 * sx if walk else 0; return [(sx * 96, -715), (sx * 126, -575), (sx * 116 + sw, -430 + s)]
    A = {sx: arm(sx) for sx in (-1, 1)}
    c.move_to(-100, -738 + br); c.curve_to(-116, -640, -98, -540, -98, -450); c.curve_to(-40, -436, 40, -436, 98, -450); c.curve_to(98, -540, 116, -640, 100, -738 + br); c.curve_to(50, -776 + br, -50, -776 + br, -100, -738 + br); c.close_path()
    g = cairo.LinearGradient(-110, 0, 110, 0); g.add_color_stop_rgb(0, *mix(TEE, (.3, .1, 0), .3)); g.add_color_stop_rgb(.4, *TEE); g.add_color_stop_rgb(1, *mix(TEE, (.25, .08, 0), .5)); c.set_source(g); c.fill_preserve(); stroke(c, mix(TEE, (0, 0, 0), .68), 5)
    if num and not bk:   # número 7 desenhado (inverte junto com o reflexo)
        c.move_to(-34, -664 + br); c.line_to(36, -664 + br); c.curve_to(8, -610, -4, -570, -10, -520 + br); stroke(c, (.16, .08, .06), 25); c.move_to(-34, -664 + br); c.line_to(36, -664 + br); c.curve_to(8, -610, -4, -570, -10, -520 + br); stroke(c, (.97, .95, .9), 15)
    if not bk:
        c.move_to(-32, -830); c.line_to(-36, -764 + br); c.curve_to(-12, -738, 12, -738, 36, -764 + br); c.line_to(32, -830); c.close_path(); c.set_source_rgb(*mix(skin, (0, 0, 0), .25)); c.fill_preserve(); stroke(c, mix(skin, (0, 0, 0), .6), 3)
        c.move_to(-46, -764 + br); c.curve_to(-20, -728, 20, -728, 46, -764 + br); stroke(c, mix(TEE, (.2, 0, 0), .45), 8)
    for sx in (-1, 1):
        p = A[sx]; m = ((p[0][0] * .45 + p[1][0] * .55), (p[0][1] * .45 + p[1][1] * .55)); tube(c, [m, p[1], p[2]], 44, 34, skin); tube(c, [p[0], m], 66, 60, mix(TEE, (.25, .08, 0), .12))
        x, y = p[2]
        if pose in ("glass", "bang", "push", "open") : palm(c, x, y - 16, 1.0, skin, side=-sx, rot=sx * .08, backside=bk)
        else: fist(c, x, y + (8 if pose not in ("pull", "knock", "candle") or sx < 0 else -6), .86, skin)
    if pose == "candle":
        x, y = A[1][2]; c.rectangle(x - 13, y - 90, 26, 82); c.set_source_rgb(.95, .92, .82); c.fill_preserve(); stroke(c, (.4, .36, .3), 3); flame(c, x, y - 92, 1.0, t)
    return A
def flame(c, x, y, s, t):
    k = 1 + .12 * math.sin(t * 13) + .08 * math.sin(t * 29); dx = 5 * math.sin(t * 7)
    for (r, h, col) in ((15, 54, (1, .55, .12)), (9, 34, (1, .88, .45)), (4, 16, (1, 1, .9))):
        c.move_to(x - r * s, y - 6 * s); c.curve_to(x - r * s, y - h * .5 * s, x + dx * .4, y - h * .7 * s, x + dx, y - h * k * s); c.curve_to(x + r * .6 * s, y - h * .6 * s, x + r * s, y - h * .4 * s, x + r * s, y - 6 * s); c.curve_to(x + r * .6 * s, y + 4 * s, x - r * .6 * s, y + 4 * s, x - r * s, y - 6 * s); c.close_path(); c.set_source_rgb(*col); c.fill()
def expr(e, t, look=None, blink=True, off=0.0):
    p = dict(C.EXP[e]) if isinstance(e, str) else dict(e)
    if blink and p["eye_open"] > .3 and p["glint"] < .3:
        u = (t + off) % 3.7
        if u < .16: p["eye_open"] *= abs(u - .08) / .08
    if look: p["look_x"], p["look_y"] = look
    return p
def fig(c, who, e, x, y, h, t, pose="rest", mouth=None, look=None, flip=False, bk=False, tilt=0.0, walk=0.0, evil=0.0, glow=0.0, blink=True, shadow=.5, lean=0.0, off=0.0):
    """pessoa inteira com os pés em (x,y) e altura h. flip = reflexo."""
    s = h / 1000; p = expr(e, t, look, blink, off)
    if flip: p["look_x"] *= -1
    if shadow > 0:
        c.save(); c.translate(x, y); c.scale(1, .16); g = cairo.RadialGradient(0, 0, 0, 0, 0, 230 * s); g.add_color_stop_rgba(0, 0, 0, 0, shadow); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.arc(0, 0, 230 * s, 0, 6.3); c.fill(); c.restore()
    c.save(); c.translate(x, y); c.rotate(lean); c.scale(-s if flip else s, s)
    if walk: c.translate(0, -abs(math.sin(walk * 2 * math.pi)) * 10)
    hy = -905 if who == "nair" else -880; hs = .62 if who == "nair" else .70
    def H():
        c.save(); c.translate(math.sin(t * 1.3) * 1.5, hy + math.sin(t * 2) * 2); c.rotate(tilt + math.sin(t * .9) * .012); c.scale(hs, hs)
        if bk: (back_nair if who == "nair" else back_voce)(c, t)
        elif who == "nair": head_nair(c, p, t, mouth, evil, glow)
        else: head_voce(c, p, t, mouth, evil)
        c.restore()
    if who == "voce" and not bk:
        c.save(); c.translate(math.sin(t * 1.3) * 1.5, hy + math.sin(t * 2) * 2); c.rotate(tilt * .6); c.scale(hs, hs); hair_back(c, t); strands(c, (-92, -80, 82, 96), 40, 220); c.restore()
    if who == "nair": body_nair(c, t, pose, bk, evil); H()
    else: body_voce(c, t, pose, bk, walk); H()
    if who == "voce" and not bk and pose in ("candle",): pass
    c.restore()
def face(c, who, e, x, y, s, t, mouth=None, look=None, flip=False, tilt=0.0, evil=0.0, glow=0.0, blink=True, body=True, pose="rest", off=0.0):
    """close: cabeça de raio ~95*s centrada em (x,y), com o corpo completo embaixo (some fora do quadro)"""
    hs, hy = (.62, -905) if who == "nair" else (.70, -880); k = s / hs; fig(c, who, e, x, y - hy * k, 1000 * k, t, pose, mouth, look, flip, False, tilt, 0.0, evil, glow, blink, 0, 0.0, off)

C.EXP["evil1"] = C.E(smile=1.0, mouth_w=1.75, mouth_open=.30, teeth=1, eye_open=1.25, pupil=.4, brow_h=.4, brow_ang=-.35, blush=0, pale=.3, glint=.7, wrinkle=.6)
C.EXP["evil2"] = C.E(smile=1.15, mouth_w=2.25, mouth_open=.49, teeth=1, eye_open=1.5, pupil=.3, brow_h=.7, brow_ang=-.5, blush=0, pale=.4, glint=1.0, wrinkle=1)
C.EXP["grito"] = C.E(smile=-.2, mouth_w=1.5, mouth_open=1.75, teeth=1, eye_open=1.6, pupil=.3, brow_h=.5, brow_ang=-.9, blush=0, pale=.5, glint=1.0, wrinkle=1)
C.EXP["socorro"] = C.E(brow_h=1.0, brow_ang=1.1, eye_open=1.3, pupil=.6, mouth_open=1.15, mouth_w=.95, smile=-.6, pale=.8, blush=0, teeth=1, wrinkle=1, tears=1)
C.EXP["seco"] = C.E(smile=-.35, brow_h=-.1, brow_ang=-.25, eye_open=.82, blush=.15)
