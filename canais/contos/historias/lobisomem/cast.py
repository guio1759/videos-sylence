"""Elenco NOVO da história do Lobisomem (por cima do motor chars.py): VOCÊ (menino de 14), TIO ZÉ (bigode, chapéu de couro),
SEU TONHO (velho magro, chapéu de palha; no fim, olhos amarelos). Acrescenta bigode, chapéu, barba por fazer, sujeira e olho amarelo."""
import math, random, cairo
import chars as C
from chars import c, ell, st, mix, OUT
_head = C.head
def hat(ctx, kind, W=1.0):
    if kind == "palha":
        base, dk, band = c(214, 184, 112), c(150, 120, 60), c(90, 50, 30)
    else:
        base, dk, band = c(112, 72, 44), c(70, 44, 26), c(40, 24, 16)
    ell(ctx, 0, -58, 150 * W, 34); ctx.set_source_rgb(*base); ctx.fill_preserve(); st(ctx, OUT, 3.5)          # aba
    ctx.move_to(-84 * W, -60); ctx.curve_to(-90 * W, -150, -40 * W, -175, 0, -168); ctx.curve_to(40 * W, -175, 90 * W, -150, 84 * W, -60)
    ctx.curve_to(40 * W, -48, -40 * W, -48, -84 * W, -60); ctx.close_path()
    g = cairo.LinearGradient(-90, 0, 90, 0); g.add_color_stop_rgb(0, *mix(base, (0, 0, 0), .2)); g.add_color_stop_rgb(.45, *base); g.add_color_stop_rgb(1, *dk)
    ctx.set_source(g); ctx.fill_preserve(); st(ctx, OUT, 3.5)
    ctx.move_to(-84 * W, -72); ctx.curve_to(-40 * W, -60, 40 * W, -60, 84 * W, -72); ctx.line_to(86 * W, -92); ctx.curve_to(40 * W, -80, -40 * W, -80, -86 * W, -92); ctx.close_path()
    ctx.set_source_rgb(*band); ctx.fill()
    if kind == "palha":
        for k in range(-6, 7): ctx.move_to(k * 13 * W, -100); ctx.line_to(k * 11 * W, -160 + abs(k) * 2); ctx.set_source_rgba(*dk, .5); ctx.set_line_width(1.5); ctx.stroke()
        rr = random.Random(4)
        for _ in range(26): a = rr.uniform(0, 6.28); r = rr.uniform(95, 148); ctx.move_to(math.cos(a) * r * W, -58 + math.sin(a) * r * .22); ctx.line_to(math.cos(a) * (r + 10) * W, -58 + math.sin(a) * (r + 10) * .22); ctx.set_source_rgba(*dk, .6); ctx.set_line_width(1.4); ctx.stroke()
def head(ctx, cfg, p, t=0.0, mouth=None):
    _head(ctx, cfg, p, t, mouth); W = cfg["wide"]
    if cfg.get("stubble"):
        ctx.save(); C.face_path(ctx, W, False); ctx.clip(); rr = random.Random(11)
        for _ in range(260):
            x, y = rr.uniform(-80, 80), rr.uniform(45, 112)
            if abs(x) < 34 and 52 < y < 92: continue
            ell(ctx, x, y, 1.2, 1.2); ctx.set_source_rgba(*cfg["stubble"], .55); ctx.fill()
        ctx.restore()
    if cfg.get("mustache"):
        col = cfg["mustache"]; mo = p["mouth_open"] if mouth is None else max(p["mouth_open"] * .3, mouth[0]); y0 = 58 - p["smile"] * 6
        for sx in (-1, 1):
            ctx.move_to(0, y0 - 8); ctx.curve_to(sx * 18, y0 - 14, sx * 40, y0 - 8, sx * 46, y0 + 10 + mo * 4); ctx.curve_to(sx * 30, y0 + 4, sx * 14, y0 + 2, 0, y0 + 2); ctx.close_path()
            ctx.set_source_rgb(*col); ctx.fill_preserve(); st(ctx, mix(col, (0, 0, 0), .5), 2)
    if cfg.get("dirt2", 0) or p.get("dirt", 0):
        for (dx, dy, r) in ((48, 26, 12), (-40, 50, 8), (22, -40, 9), (-58, -4, 7)): ell(ctx, dx, dy, r, r * .7); ctx.set_source_rgba(.3, .2, .1, .5); ctx.fill()
    if cfg.get("hat"):
        for sx in (-1, 1):   # costeletas
            ctx.rectangle(sx * 86 * W - (6 if sx > 0 else 4), -48, 10, 40); ctx.set_source_rgb(*cfg["hair"]); ctx.fill()
        hat(ctx, cfg["hat"], W)
    if p["glint"] > 0 and cfg.get("yeyes"):
        for sx in (-1, 1):
            ex, ey = sx * 36 * W + p["look_x"] * 8, -12 + p["look_y"] * 5
            g = cairo.RadialGradient(ex, ey, 0, ex, ey, 30); g.add_color_stop_rgba(0, 1, .95, .4, p["glint"]); g.add_color_stop_rgba(.35, 1, .75, .1, .85 * p["glint"]); g.add_color_stop_rgba(1, 1, .6, 0, 0)
            ctx.set_source(g); ctx.arc(ex, ey, 30, 0, 6.3); ctx.fill()
            ell(ctx, ex, ey, 2.2, 8); ctx.set_source_rgba(0, 0, 0, p["glint"]); ctx.fill()
C.head = head
SHIRT_V = (c(46, 104, 72), c(46, 104, 72)); PLAID = (c(132, 40, 34), c(200, 180, 150)); BEGE = (c(176, 160, 128), c(226, 214, 190))
C.CFG["voce"] = dict(skin=c(204, 150, 112), hi=c(226, 176, 138), sh=c(158, 104, 76), hair=c(58, 36, 24), hair_hi=c(110, 74, 52), hairstyle="top", lip=c(176, 108, 92),
                     age=0.0, mole=False, lashes=False, earrings=False, glasses=None, top=SHIRT_V, flowers=False, wide=0.9, eye=1.12, hoodie=False)
C.CFG["tio"] = dict(skin=c(176, 118, 80), hi=c(200, 142, 104), sh=c(126, 80, 54), hair=c(30, 22, 18), hair_hi=c(70, 54, 44), hairstyle="bald", lip=c(140, 84, 70),
                    age=0.6, mole=False, lashes=False, earrings=False, glasses=None, top=PLAID, flowers=False, wide=1.06, eye=0.92, mustache=c(30, 22, 18), hat="couro", stubble=c(40, 30, 26))
C.CFG["tonho"] = dict(skin=c(196, 150, 112), hi=c(218, 174, 136), sh=c(146, 104, 76), hair=c(200, 196, 190), hair_hi=c(236, 234, 230), hairstyle="bald", lip=c(150, 100, 90),
                      age=1.0, mole=False, lashes=False, earrings=False, glasses=None, top=BEGE, flowers=False, wide=0.86, eye=0.95, mustache=c(214, 210, 204), hat="palha", yeyes=True)
C.CFG["tio_suj"] = dict(C.CFG["tio"], dirt2=1)
