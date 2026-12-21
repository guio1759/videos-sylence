"""'Se a Sua Vó Cobrir o Espelho na Tempestade… NÃO DESCUBRA' — uma cena por fala. python3 film.py sheet passo t0 t1 saida [port] | render k K"""
from eng import *
import cast2 as K, subprocess
from cast2 import ell, tube, palm, fist, stroke, mix, fig, face
NT = (.03, .06, .19)      # cor da noite
MX, MT, MB, MH = 960, 500, 1440, 285   # espelho: centro x, topo, base, meia largura
def fl(t, ts, k=1.0):
    """relâmpago: clarão que pisca e some"""
    v = 0
    for t0 in ts:
        d = t - t0
        if 0 <= d < .9: v = max(v, (1.0 if d < .07 else .25 if d < .13 else .95 * math.exp(-(d - .13) * 4.2)))
    return v * k
def night(c, L=0.0, a=.56): return tint(c, NT if L < .25 else mix(NT, (.75, .85, 1.0), min(1, L)), a * (1 - L) + .16 * L)
MK = .82; MY = 1500   # espelho desenhado em escala .82 (cabe inteiro no plano aberto)
from contextlib import contextmanager
@contextmanager
def MM(c): c.save(); c.translate(MX, MY); c.scale(MK, MK); c.translate(-MX, -MY); yield; c.restore()
def arch(c, g=0):
    w = MH + g; c.new_path(); c.move_to(MX - w, MB + g); c.line_to(MX - w, MT + 210); c.curve_to(MX - w, MT - g, MX - w * .55, MT - g, MX, MT - g); c.curve_to(MX + w * .55, MT - g, MX + w, MT - g, MX + w, MT + 210); c.line_to(MX + w, MB + g); c.close_path()
def mirror(v, *a_, **k_):
    with MM(v.c): _mirror(v, *a_, **k_)
def _mirror(v, inner=None, grade="vidro", L=0.0, L2="raio", sheen=.10, dy=0):
    c = v.c; c.save(); g = cairo.LinearGradient(MX - 340, 0, MX + 340, 0); g.add_color_stop_rgb(0, .17, .09, .05); g.add_color_stop_rgb(.12, .46, .28, .15); g.add_color_stop_rgb(.5, .34, .19, .10); g.add_color_stop_rgb(.9, .40, .24, .13); g.add_color_stop_rgb(1, .12, .06, .04)
    c.rectangle(MX - 250, MB + 40, 60, 60); c.rectangle(MX + 190, MB + 40, 60, 60); c.set_source_rgb(.16, .09, .05); c.fill()
    dim = .35 + .65 * min(1, L + (.55 if grade == "vidrodia" else 0))
    arch(c, 56); c.set_source(g); c.fill_preserve(); stroke(c, (.07, .03, .02), 7); arch(c, 30); stroke(c, (.10, .05, .03), 5); arch(c, 42); stroke(c, (.60, .40, .22), 3)
    for i in range(-3, 4): ell(c, MX + i * 34, MT - 62 + abs(i) * 7, 20 - abs(i) * 2, 20 - abs(i) * 2); c.set_source_rgb(.42, .25, .13); c.fill_preserve(); stroke(c, (.09, .04, .02), 4)
    for sy in range(6):
        for sx in (-1, 1): ell(c, MX + sx * (MH + 42), MT + 270 + sy * 130, 11, 22); c.set_source_rgb(.50, .32, .17); c.fill_preserve(); stroke(c, (.10, .05, .03), 3)
    if dim < 1: arch(c, 60); c.set_source_rgba(.01, .02, .07, .72 * (1 - dim)); c.fill()
    c.save(); arch(c, 0); c.clip()
    c.save(); c.translate(MX - 960 * .62, MB - 1440 * .62); c.scale(.62, .62); c.set_source_surface(bgs("sala", grade, 5, True), 0, 0); c.paint()
    if L > .01: c.set_source_surface(bgs("sala", L2, 5, True), 0, 0); c.paint_with_alpha(min(1, L) * .7)
    c.restore()
    if inner: inner(c)
    g = cairo.LinearGradient(MX - 300, MT, MX + 200, MB); 
    for p, a in ((0, 0), (.30, 0), (.36, sheen), (.44, sheen * .3), (.48, sheen * .9), (.52, 0), (1, 0)): g.add_color_stop_rgba(p, .8, .92, 1, a)
    c.set_source(g); c.paint(); c.restore(); arch(c, 0); stroke(c, (.05, .03, .03), 9); c.restore()
def cloth_col(L=0.0): return (.86, .85, .83)
def sheet(v, *a_, **k_):
    with MM(v.c): _sheet(v, *a_, **k_)
def _sheet(v, T, push=(), facea=0.0, face_y=800, fall=0.0, rope=0.0, shake=0.0, lift=0.0, open_=0.0, ripple=None):
    """lençol sobre o espelho. push=[(x,y,força,lado)] mãos por baixo do pano; facea = rosto por baixo; fall 0..1 cai; lift = ponta levantada"""
    c = v.c; c.save(); W = 372; top = MT - 86; bot = MB + 74
    if fall <= 0:
        for fx in (-250, 190): c.rectangle(MX + fx, MB + 40, 60, 74); c.set_source_rgb(.20, .11, .06); c.fill_preserve(); stroke(c, (.07, .03, .02), 5)
    if fall > 0:
        e = fall ** 1.8; top = top + (bot - 130 - top) * e; W = W * (1 + .25 * e)
    n = 12; pts = []
    for i in range(n + 1):
        x = -W + 2 * W * i / n; y = bot + 16 * math.sin(i * 1.9 + T * 1.6) + 10 * math.sin(i * 3.1); y -= lift * 320 * max(0, (i / n - .62) / .38) ** 1.4; pts.append((MX + x + shake * 5 * math.sin(T * 41 + i), y))
    sx = shake * 4 * math.sin(T * 47)
    def path():
        c.new_path(); c.move_to(MX - W * .72, top + 80); c.curve_to(MX - W * .62, top + 6, MX - W * .3, top, MX + sx, top); c.curve_to(MX + W * .3, top, MX + W * .62, top + 6, MX + W * .72, top + 80); c.curve_to(MX + W * .92, top + 260 * (1 - fall), MX + W * .94, bot - 300 * (1 - fall), pts[-1][0], pts[-1][1])
        for i in range(n - 1, -1, -1):
            x1, y1 = pts[i + 1]; x0, y0 = pts[i]; c.curve_to(x1 - 20, y1 + 14, x0 + 20, y0 + 14, x0, y0)
        c.curve_to(MX - W * .94, bot - 300 * (1 - fall), MX - W * .92, top + 260 * (1 - fall), MX - W * .72, top + 80); c.close_path()
    path(); g = cairo.LinearGradient(MX - W, 0, MX + W, 0); 
    for p, k in ((0, .60), (.1, .84), (.2, .72), (.33, .92), (.5, .84), (.62, .95), (.75, .74), (.88, .88), (1, .52)): g.add_color_stop_rgb(p, k * .99, k * .98, k * .96)
    c.set_source(g); c.fill_preserve(); stroke(c, (.20, .19, .22), 6)
    path(); c.clip()
    for i, x in enumerate((-300, -232, -170, -96, -30, 44, 118, 180, 246, 306)):   # dobras
        w = 9 + 5 * (i % 3); c.move_to(MX + x * .62, top + 40); c.curve_to(MX + x * .9 + 8 * math.sin(T * 1.3 + i), top + (bot - top) * .35, MX + x * 1.02, top + (bot - top) * .7, MX + x * 1.12, bot + 40); c.set_source_rgba(.25, .25, .32, .26); c.set_line_width(w); c.stroke()
        c.move_to(MX + x * .62 + w, top + 40); c.curve_to(MX + x * .9 + w + 8 * math.sin(T * 1.3 + i), top + (bot - top) * .35, MX + x * 1.02 + w, top + (bot - top) * .7, MX + x * 1.12 + w, bot + 40); c.set_source_rgba(1, 1, 1, .30); c.set_line_width(w * .6); c.stroke()
    if ripple is not None:
        for q in range(3):
            r = 60 + 420 * (ripple + q * .12); a = max(0, .5 - ripple * .6); c.new_sub_path(); c.arc(MX, 900, r, 0, 6.3); c.set_source_rgba(.2, .2, .3, a * .5); c.set_line_width(14); c.stroke(); c.new_sub_path(); c.arc(MX, 900, r - 12, 0, 6.3); c.set_source_rgba(1, 1, 1, a * .6); c.set_line_width(8); c.stroke()
    for (px, py, k, side) in push:   # mão empurrando o pano
        if k <= .01: continue
        g = cairo.RadialGradient(px, py, 10, px, py, 190); g.add_color_stop_rgba(0, 1, 1, 1, .5 * k); g.add_color_stop_rgba(.55, .3, .3, .4, .25 * k); g.add_color_stop_rgba(1, .3, .3, .4, 0); c.set_source(g); c.arc(px, py, 190, 0, 6.3); c.fill()
        c.push_group(); c.save(); c.translate(9, 12); palm(c, px, py, 1.75 * (.8 + .2 * k), (.36, .36, .44), side, side * .12); c.restore(); palm(c, px, py, 1.75 * (.8 + .2 * k), (.95, .94, .93), side, side * .12, backside=True); c.pop_group_to_source(); c.paint_with_alpha(.80 * k)
        for a in range(0, 360, 30): r0, r1 = 115, 210; q = math.radians(a + 8); c.move_to(px + math.cos(q) * r0, py + math.sin(q) * r0); c.line_to(px + math.cos(q) * r1, py + math.sin(q) * r1); c.set_source_rgba(.25, .25, .33, .22 * k); c.set_line_width(6); c.stroke()
    if facea > .01:   # rosto por baixo do pano
        c.push_group(); c.save(); c.translate(MX + sx, face_y); c.scale(1.5, 1.6)
        def sh(x, y, r, col, a, sq=1.0):
            c.save(); c.translate(x, y); c.scale(1, sq); g = cairo.RadialGradient(0, 0, 0, 0, 0, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(.55, *col, a * .75); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(0, 0, r, 0, 6.3); c.fill(); c.restore()
        sh(0, 6, 150, (.18, .18, .27), .55, 1.18); sh(0, -8, 112, (1, 1, 1), .85, 1.2); sh(0, -60, 60, (1, 1, 1), .8, .6)
        for q in (-1, 1): sh(q * 37, -12, 33, (.05, .05, .11), .95, .82); sh(q * 58, 32, 26, (1, 1, 1), .75)
        sh(0, 18, 18, (1, 1, 1), 1, 2.2); mo = .7 + .3 * math.sin(T * 5); sh(0, 74, 36, (.03, .03, .08), .97, .75 + .75 * mo)
        for a in range(0, 360, 20): q = math.radians(a); r0, r1 = 118, 176; c.move_to(math.cos(q) * r0, math.sin(q) * r0 * 1.2); c.line_to(math.cos(q) * r1, math.sin(q) * r1 * 1.2); c.set_source_rgba(.22, .22, .32, .30); c.set_line_width(4); c.stroke()
        c.restore(); c.pop_group_to_source(); c.paint_with_alpha(facea)
    c.reset_clip()
    if rope > 0:
        for y in (840, 1120):
            for lw, cc in ((24, (.16, .10, .06)), (16, (.58, .43, .26))): c.move_to(MX - W * .95, y); c.curve_to(MX - 100, y + 26, MX + 100, y + 26, MX + W * .95, y); stroke(c, cc, lw)
            for i in range(22): x = MX - W * .9 + i * W * 1.8 / 21; c.move_to(x - 7, y + 24); c.line_to(x + 7, y + 4); c.set_source_rgba(.25, .15, .08, .8); c.set_line_width(4); c.stroke()
        ell(c, MX, 1140, 30, 24); c.set_source_rgb(.58, .43, .26); c.fill_preserve(); stroke(c, (.16, .10, .06), 5)
    c.restore()
def candle_glow(v, x, y, T, r=900, a=.55):
    f = 1 + .10 * math.sin(T * 11) + .07 * math.sin(T * 23); v.glow(x, y, r * f, (255, 150, 60), a * f); v.glow(x, y, r * .35 * f, (255, 200, 120), a * .7)
def rain(v, T, n=170, a=.38, sl=.18):
    c = v.px(); r = random.Random(int(T * 30)); c.set_source_rgba(.75, .84, 1, a); c.set_line_width(2)
    for _ in range(n): x = r.uniform(-200, v.W); y = r.uniform(-100, v.H); l = r.uniform(50, 140); c.move_to(x, y); c.line_to(x + l * sl, y + l)
    c.stroke()
def bolt(v, x0, y0, x1, y1, seed, a=1.0, w=9):
    c = v.c; r = random.Random(seed)
    def br(xa, ya, xb, yb, w, dep):
        P = [(xa, ya)]; n = 11
        for i in range(1, n): u = i / n; P.append((xa + (xb - xa) * u + r.uniform(-46, 46) * (1 if dep == 0 else .6), ya + (yb - ya) * u))
        P.append((xb, yb))
        for lw, cc in ((w * 5, (.45, .6, 1, .22 * a)), (w * 2.2, (.7, .82, 1, .6 * a)), (w, (1, 1, 1, a))):
            c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.set_source_rgba(*cc); c.set_line_width(lw); c.set_line_join(1); c.stroke()
        if dep < 2:
            for i in (3, 5, 7): xs, ys = P[i]; br(xs, ys, xs + r.uniform(-260, 260) / (dep + 1), ys + r.uniform(140, 300) / (dep + 1), w * .45, dep + 1)
    br(x0, y0, x1, y1, w, 0)
def _mc(cx, cy, z): return MX + (cx - MX) * MK, MY - (MY - cy) * MK, z * (1 + (1 / MK - 1) * cl((z - 1.1) / .4))
def sala(v, cx=960, cy=1000, z=1.0, L=0.0, grade="noite", blur=0, p=None, shake=0):
    if blur < 5: cx, cy, z = _mc(cx, cy, z); p = _mc(*p) if p else None
    v.cam(cx, cy, z, p, shake); v.bg("sala", grade, "raio", L, blur); return v.c
def table(c, y, T, cups=(700, 1220), bread=960, paper=False, night_=False):
    """mesa em primeiro plano (tampa a parte de baixo de quem está sentado)"""
    c.move_to(-200, y); c.line_to(2120, y); c.line_to(2300, y + 900); c.line_to(-380, y + 900); c.close_path(); g = cairo.LinearGradient(0, y, 0, y + 420); g.add_color_stop_rgb(0, .62, .40, .22); g.add_color_stop_rgb(1, .33, .19, .10); c.set_source(g); c.fill_preserve(); stroke(c, (.12, .06, .03), 7)
    for i in range(7): c.move_to(-200, y + 40 + i * 62); c.curve_to(500, y + 34 + i * 62, 1300, y + 48 + i * 64, 2200, y + 40 + i * 64); c.set_source_rgba(.18, .09, .04, .35); c.set_line_width(3); c.stroke()
    for x in cups:
        c.rectangle(x - 34, y - 30, 68, 74); c.set_source_rgb(.90, .92, .90); c.fill_preserve(); stroke(c, (.2, .2, .22), 4); ell(c, x, y - 30, 34, 11); c.set_source_rgb(.24, .12, .06); c.fill_preserve(); stroke(c, (.2, .2, .22), 4); c.new_sub_path(); c.arc(x + 44, y + 4, 18, -1.4, 1.4); stroke(c, (.2, .2, .22), 9)
        for k in range(2):
            c.move_to(x - 12 + k * 22, y - 46)
            for j in range(1, 7): c.line_to(x - 12 + k * 22 + 11 * math.sin(T * 2.4 + j * .9 + k), y - 46 - j * 17)
            c.set_source_rgba(1, 1, 1, .30); c.set_line_width(7); c.stroke()
    if bread:
        ell(c, bread, y + 52, 128, 30); c.set_source_rgb(.86, .86, .82); c.fill_preserve(); stroke(c, (.25, .22, .2), 4)
        for dx in (-54, 6, 62): ell(c, bread + dx, y + 26, 44, 27); c.set_source_rgb(.80, .54, .26); c.fill_preserve(); stroke(c, (.35, .18, .07), 4); c.move_to(bread + dx - 22, y + 20); c.curve_to(bread + dx - 6, y + 8, bread + dx + 10, y + 8, bread + dx + 24, y + 18); stroke(c, (.94, .76, .46), 5)
def photo(v, x, y, s, T, frame=True):
    """porta-retrato oval antigo com a avó de verdade (olho branco à esquerda)"""
    c = v.c; c.save(); c.translate(x, y); c.scale(s, s); ell(c, 14, 20, 250, 320); c.set_source_rgba(0, 0, 0, .4); c.fill()
    ell(c, 0, 0, 250, 320); g = cairo.LinearGradient(-250, -320, 250, 320); g.add_color_stop_rgb(0, .72, .52, .22); g.add_color_stop_rgb(.5, .42, .27, .10); g.add_color_stop_rgb(1, .62, .43, .18); c.set_source(g); c.fill_preserve(); stroke(c, (.12, .06, .02), 7); ell(c, 0, 0, 222, 290); stroke(c, (.85, .68, .36), 5)
    c.save(); ell(c, 0, 0, 205, 272); c.clip(); c.push_group(); c.set_source_rgb(.74, .68, .56); c.paint(); face(c, "nair", "sorrindo", 0, -20, 1.42, 1.0, blink=False); c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgba(.62, .46, .28, .80); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
    g = cairo.LinearGradient(-200, -270, 160, 200); g.add_color_stop_rgba(.42, 1, 1, 1, 0); g.add_color_stop_rgba(.47, 1, 1, 1, .20); g.add_color_stop_rgba(.55, 1, 1, 1, 0); c.set_source(g); c.paint(); c.restore(); ell(c, 0, 0, 205, 272); stroke(c, (.10, .05, .02), 6); c.restore()
def ring(v, x, y, r, u, col=RED):
    if u > 0: c = v.c; c.new_sub_path(); c.arc(x, y, r, -1.9, -1.9 + 6.5 * ease(u)); stroke(c, [k / 255 for k in col], 9 / v.z * 1.4)
def rm(v, *a_):
    with MM(v.c): ring(v, *a_)
def fog_text(v, x, y, t, dur, lines=("ME TIRA", "DAQUI"), a=1.0):
    c = v.c; c.save(); c.translate(x, y); c.scale(1, .62); g = cairo.RadialGradient(0, 0, 60, 0, 0, 280); g.add_color_stop_rgba(0, .82, .90, .95, .50 * a); g.add_color_stop_rgba(.7, .82, .90, .95, .36 * a); g.add_color_stop_rgba(1, .8, .9, .95, 0); c.set_source(g); c.arc(0, 0, 280, 0, 6.3); c.fill(); c.restore()
    tot = sum(len(l) for l in lines); n = tot * cl(t / dur)
    for i, l in enumerate(lines):
        k = cl(n, 0, len(l)); n -= len(l)
        if k <= 0: continue
        su, w, h = text_s(l, "caveat", 170, (14, 26, 40), 5, (14, 26, 40)); c.save(); c.translate(x, y - 62 + i * 122); c.scale(-.86, .86); c.rectangle(-w / 2, -h / 2 - 20, w * k / len(l), h + 40); c.clip(); c.set_source_surface(su, -w / 2, -h / 2); c.paint_with_alpha(.92); c.restore()
        if 0 < k < len(l): fx = x - .86 * (-w / 2 + w * k / len(l)); return fx, y - 62 + i * 122
def inside(v, T, a=1.0, hands=0.0, hx=((640, 1010), (1280, 1010))):
    """vidro visto por dentro: borda escura em arco + brilho azulado"""
    c = v.px(); W, H = v.W, v.H
    v.wash((60, 110, 130), .16 * a); c = v.px(); c.save(); m = .06 * min(W, H); c.new_path(); c.rectangle(-9, -9, W + 18, H + 18); r = min(W, H) * .30
    c.move_to(m, H + 20); c.line_to(m, m + r); c.curve_to(m, m, W * .28, m * .6, W / 2, m * .6); c.curve_to(W * .72, m * .6, W - m, m, W - m, m + r); c.line_to(W - m, H + 20); c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(.01, .01, .02, .97 * a); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    g = cairo.LinearGradient(0, 0, W * .9, H); 
    for p, q in ((.28, 0), (.33, .16), (.38, .04), (.42, .12), (.46, 0)): g.add_color_stop_rgba(p, .85, .95, 1, q * a)
    c.set_source(g); c.paint(); c.restore(); v.vig(.7 * a)
SC = {}
def S(*ks):
    def deco(f):
        for k in ks: SC[k] = f
        return f
    return deco
FAC = dict(flip=True)   # a falsa é sempre o reflexo
CANDLE = True
def false_face(v, T, t, e, x, y, s, talk=None, evil=0.0, glow=0.0, L=0.0, na=.45, look=None, tilt=0.0, blink=True, day=False):
    c = v.c
    ctx = tint(c, (1, .8, .5), .06) if day else night(c, L, na)
    with ctx: face(c, "nair", e, x, y, s, T, lipm(talk, T) if talk else None, look, True, tilt, evil, 0, blink, pose="side" if v.port else "rest")
    if glow > 0: hx = x + 36 * .93 * s; v.glow(hx, y - 12 * s * (1 + .13 * evil), 90 * s, (170, 215, 255), .85 * glow); v.glow(x - 36 * .93 * s, y - 12 * s * (1 + .13 * evil), 34 * s, (255, 40, 20), .8 * glow)
def trapped(v, T, e="socorro", h=900, y=1500, pose="bang", L=0.0, x=MX, a=.40, look=None, tilt=0.0):
    def f(c):
        with tint(c, (.05, .16, .24) if L < .3 else (.7, .85, 1), a * (1 - L) + .12 * L): fig(c, "nair", e, x, y, h, T, pose, None, look, False, False, tilt, blink=False, shadow=0)
    return f
# ---------------- cold open
@S("c1")
def _(v, T, t, d):
    L = max(fl(t, [.02, 2.7, 4.3]), .12); sala(v, 960, lz(t, d, 960, 900), lz(t, d, 1.05, 1.55), L, "breu", p=(960, 860, lz(t, d, 1.3, 1.5)), shake=2 + 5 * L); mirror(v, trapped(v, T, L=L), "vidro", L); v.vig(.75)
    if t < 3 and not v.port: v.tx("23:00", 60, v.W / 2, 90, YEL, 8, a=min(1, t * 4))
@S("c2")
def _(v, T, t, d):
    L = max(fl(t, [.05, 2.4]), .15); sala(v, 960, 760, lz(t, d, 1.9, 2.5), L, "breu", p=(960, 800, lz(t, d, 1.5, 1.9)), shake=3); mirror(v, trapped(v, T, h=1080, y=1690, L=L), "vidro", L); v.vig(.7)
def behind(v, T, t, d, L, e="pavor", fe="seco", evil=0.0, glow=0.0, big=1.0, dim=1.0):
    sala(v, 960, 1000, 1.0, L * .7, "breu", 7, p=(960, 1000, 1.0))
    X = (-90, 90) if v.port else (-250, 250); fs = 1.75 if v.port else 1.9
    HB = 1180 * big; YB = (560 if v.port else 700) + .912 * HB
    with night(v.c, L, .72 if L < .2 else .45): fig(v.c, "nair", fe, 960 + X[1] * 1.35, YB, HB, T, "rest", None, None, True, evil=evil, blink=False)
    if glow > 0: y0 = YB - .912 * HB; k = 1.18 * big * .62; v.glow(960 + X[1] * 1.35 + 33 * k, y0 - 12 * k, 120, (170, 215, 255), glow)
    with night(v.c, L, .34): face(v.c, "voce", e, 960 + X[0] * 1.5, 1140 if not v.port else 1130, fs, T, None, (.75, -.1), False, .05)
@S("c3")
def _(v, T, t, d): behind(v, T, t, d, 0.0, ex("medo", "pavor", t / d), glow=.55 * ease((t - 1.4) / 1.0)); v.vig(.7)
def ex(a, b, u): return K.C.lerp(K.C.EXP[a] if isinstance(a, str) else a, K.C.EXP[b] if isinstance(b, str) else b, ease(u))
@S("JUMP0")
def _(v, T, t, d):
    L = fl(t, [0, .5, .95]); sala(v, 960, 960, 1.0, L, "breu", 9, shake=16 * max(0, 1 - t * 1.4)); false_face(v, T, t, "evil2", 960, 930 - 40 * ease(t / .2), 2.2 + 1.2 * ease(t / .16) + .15 * t, evil=1, glow=1, L=L, na=.30, blink=False); v.wash((255, 255, 255), .7 * max(0, 1 - t / .1)); v.vig(.8)
@S("c4", "d14")
def _(v, T, t, d, k="c4"):
    k = "c4" if T < 100 else "d14"; L = max(fl(t, [1.9]), .10); sala(v, 960, 960, 1.0, L * .8, "breu", 9); false_face(v, T, t, ex("seco", "evil1", (t - d * .45) / 1.5), 960, 960, lz(t, d, 2.1, 2.5), k, .55, .45, L, .42, blink=False); v.vig(.75)
@S("c5")
def _(v, T, t, d):
    L = fl(t, [.3]); sala(v, 960, 960, lz(t, d, 1.15, 1.0), L, "breu"); sheet(v, T); 
    with_dark(v, L); v.vig(.7); tv = wt("c5", "voltar", 2.6)
    if T > tv: v.wash((0, 0, 0), .45 * ease((T - tv) / .4)); v.tx("TRÊS DIAS ANTES", 120 if not v.port else 104, v.W / 2, v.H * .45, WHITE, 10, a=(T - tv) / .4, maxw=v.W * .9)
def with_dark(v, L=0.0, a=.55):
    c = v.c; c.save(); c.identity_matrix(); c.set_operator(cairo.OPERATOR_MULTIPLY); k = min(1, .34 + .66 * L + (1 - a / .55) * .3); c.set_source_rgb(k * .82, k * .9, min(1, k * 1.25)); c.paint(); c.restore()
@S("TITLE")
def _(v, T, t, d):
    L = fl(t, [0, 1.6, 2.1]); c = sala(v, 960, 1000, 1.0, L * .6, "breu", 8); v.wash((90, 0, 10), .35); v.cam(960, 1000, 1.0); false_face(v, T, t, ex("evil1", "evil2", (t - 1.4) / .5), 960 if v.port else 1370, 940, lz(t, d, 2.3, 2.75), None, 1, 1, L, .22, blink=False); v.vig(.6)
    x = v.W * (.5 if v.port else .30); m = v.W * (.92 if v.port else .54)
    v.tx("SE A SUA VÓ COBRIR", 100, x, 210, WHITE, 10, a=t / .4, maxw=m); v.tx("O ESPELHO NA TEMPESTADE…", 100, x, 330, WHITE, 10, a=(t - .35) / .4, maxw=m); v.tx("NÃO", 260, x, 580, WHITE, 14, sc=back((t - 1.5) / .3), maxw=m); v.tx("DESCUBRA", 230, x, 840, RED, 14, sc=back((t - 1.75) / .3), maxw=m)
# ---------------- ato 1
@S("a1")
def _(v, T, t, d):
    u = ease(t / d); v.cam(960, 1120, lz(t, d, 1.0, 1.22), (960, 1050, lz(t, d, 1.0, 1.15))); v.bg("fachada", "dia"); c = v.c; tm = wt("a1", "uma", 5)
    h = 760 - 250 * u; y = 1600 - 190 * u; fig(c, "voce", "leve", 960 + 20 * math.sin(t * .7), y, h, T, "side", bk=True, walk=(t * .85) % 1); v.vig(.35, col=(.12, .03, 0)); v.tx("DIA 1", 62, v.W / 2, 90 if not v.port else 240, YEL, 8, a=min(1, t * 3) * cl(4 - t))
@S("a2")
def _(v, T, t, d): v.cam(960, 1160, 1.0); v.bg("fachada", "tarde", blur=7); false_face(v, T, t, "seco", 960, 880, lz(t, d, 1.5, 1.65), "a2", day=True); v.vig(.45)
@S("a3")
def _(v, T, t, d):
    te = wt("a3", "olho", 4.2); ta = wt("a3", "era", 6.2); tb = wt("a3", "abracou", 8.6)
    if T < te - .1: v.cam(960, 1130, lz(t, 4, 1.0, 1.12), (960, 1130, 1.0)); v.bg("fachada", "tarde", blur=3); fig(v.c, "nair", "seco", 960, 1640, 960, T, "rest", None, None, True); 
    elif T < ta - .1: v.cam(960, 960, 1.0); v.bg("fachada", "tarde", blur=10); false_face(v, T, t, "seco", 960 - 110, 1010, lz(T - te, 2, 3.0, 4.2), day=True, blink=False)
    else:
        v.cam(960, 1130, lz(T - ta, 6, 1.0, 1.15), (960, 1130, 1.0)); v.bg("fachada", "tarde", blur=3); dx = 170 if v.port else 330; fig(v.c, "nair", "seco", 960 + dx, 1640, 940, T, "rest", None, (.5, .1), True); u = ease((T - tb + 1.6) / .8) * (1 - ease((T - tb - .6) / .8)); fig(v.c, "voce", ex("leve", "triste", (T - tb) / .8), 960 - dx + 40 * u, 1650, 850, T, "open" if u > .3 else "side", None, (.8, -.2))
    v.vig(.45)
@S("a4")
def _(v, T, t, d):
    te = wt("a4", "espelho", d - .8); sala(v, 960, lz(t, d, 1080, 940), lz(t, d, 1.0, 1.3), 0, "tarde", p=(960, 960, lz(t, d, 1.0, 1.12))); sheet(v, T)
    if T < te - .1:
        fig(v.c, "voce", "neutro", 540 if v.port else 420, 1640, 830, T, bk=True)
    v.vig(.55)
@S("a5")
def _(v, T, t, d): sala(v, 960, 1000, 1.0, 0, "tarde", 6); false_face(v, T, t, "serio", 960, 940, lz(t, d, 1.6, 1.8), "a5", na=.12); v.vig(.5)
@S("a6")
def _(v, T, t, d):
    ts = wt("a6", "tava", 3.4, 2)
    if T < ts - .1: sala(v, 960, 1000, lz(t, 4, 1.0, 1.1), 0, "dia"); sheet(v, T); fig(v.c, "voce", "inquieto", 590 if v.port else 420, 1640, 830, T, "chest", None, (.7, -.2))
    else: sala(v, lz(T - ts, 3, 430, 960), lz(T - ts, 3, 760, 960), lz(T - ts, 3, 1.7, 1.15), 0, "dia", p=(lz(T - ts, 3, 640, 960), 900, 1.0)); sheet(v, T); v.glow(430, 700, 900, (255, 220, 150), .35)
    v.vig(.4)
@S("a7")
def _(v, T, t, d):
    ts = wt("a7", "segurou", 2.6)
    if T < ts - .05: sala(v, 960, 1040, 1.1, 0, "tarde", p=(900, 1000, 1.0)); sheet(v, T); u = ease((T - a("a7") - .8) / 1.4); fig(v.c, "voce", "neutro", 700, 1640, 830, T, "pull", bk=True)
    else:
        u = back((T - ts) / .18); v.cam(960, 1000, 1.0, shake=6 * max(0, 1 - (T - ts) * 3)); v.bg("sala", "tarde", blur=9); c = v.c; sk = K.C.CFG["voce"]["skin"]; ok = K.C.CFG["nair"]["skin"]
        tube(c, [(380, 1240), (960, 1000), (1420, 820)], 190, 130, sk, 8); c.save(); c.translate(1420, 820); c.rotate(1.1); palm(c, 0, -60, 2.6, sk, 1, backside=True); c.restore()
        c.save(); c.translate(980, 1000 - 340 * (1 - u)); c.rotate(-.42); tube(c, [(60, -620), (20, -150)], 170, 130, (.30, .32, .42), 8)   # mão velha agarrando o braço
        ok = mix(ok, (.55, .62, .72), .35)
        for i in range(4): x = -84 + i * 54; tube(c, [(x + 10, -90), (x, 40), (x + 6, 128)], 48, 38, ok, 6); ell(c, x + 6, 134, 13, 17); c.set_source_rgb(.86, .84, .82); c.fill()
        tube(c, [(-100, -60), (-150, 30), (-120, 90)], 50, 40, ok, 6); c.restore()
    v.vig(.55)
@S("a8")
def _(v, T, t, d):
    u = t / d; c = sala(v, 960, 1000, 1.0, 0, "tarde", 9); v.wash((0, 0, 12), .62 * ease(u)); v.cam(960, 1000, 1.0); false_face(v, T, t, ex("serio", "disf0", (u - .55) * 2.2), 960, 960, lz(t, d, 2.1, 3.0), "a8", .18 * ease(u), .35 * ease((u - .4) * 2), na=.12 + .25 * ease(u), blink=False); v.vig(.5 + .35 * u)
@S("a9")
def _(v, T, t, d):
    tn = wt("a9", "ela", 3.0); c = sala(v, 960, 1000, 1.0, 0, "tarde", 6)
    if T < tn - .1: face(c, "voce", ex("sorrindo", "leve", t / 2.5), 960, 990, 1.55, T, None, (.3, -.1))
    else: false_face(v, T, t, "seco", 960, 960, 2.2 + .1 * (T - tn), na=.2, blink=False)
    v.vig(.5)
@S("a10")
def _(v, T, t, d):
    x = lz(t, d, 200, 560); L = 0; sala(v, lz(t, d, 700, 900), 1060, 1.05, 0, "noite2", p=(lz(t, d, 700, 900), 1020, 1.0)); v.glow(470, 700, 700, (90, 130, 220), .35); 
    with night(v.c, 0, .45): sheet(v, T)
    with night(v.c, 0, .42): fig(v.c, "voce", ex("neutro", "inquieto", (t - 5) / 1.0), (x + 120) if v.port else x, 1660, 860, T, "side", None, (.8, -.1), walk=(t * .8) % 1 if t < d - 1.4 else 0)
    v.vig(.65); v.tx("03:00", 60, v.W / 2, 90 if not v.port else 240, YEL, 8, a=min(1, t * 3) * cl(3.5 - t))
@S("TOC")
def _(v, T, t, d):
    k = max([i for i in range(3) if t >= .25 + i * .85] or [-1]); q = t - (.25 + k * .85) if k >= 0 else 9; sala(v, 960, 930, 1.35 + .12 * (k + 1) + .02 * t, 0, "noite2", p=(960, 930, 1.05 + .08 * (k + 1)), shake=10 * max(0, 1 - q * 5))
    with night(v.c, 0, .40): sheet(v, T, ripple=q * 1.4 if q < .7 else None, shake=max(0, 1 - q * 4))
    v.vig(.7)
@S("a11")
def _(v, T, t, d):
    td = wt("a11", "de", 3.2, 3)
    if t < 1.6: sala(v, 960, 1000, 1.0, 0, "noite", 7); 
    else: sala(v, 960, 930, lz(t - 1.6, 4, 1.3, 1.75), 0, "noite2", p=(960, 930, lz(t - 1.6, 4, 1.05, 1.35)))
    if t < 1.6:
        with night(v.c, 0, .36): face(v.c, "voce", "medo", 960, 1010, 1.7, T, None, (.4, -.1))
    else:
        with night(v.c, 0, .40): sheet(v, T)
    v.vig(.7)
@S("TOC2")
def _(v, T, t, d):
    u = ease((t - .35) / .35); sala(v, 960, 900, 1.8 + .05 * t, 0, "noite2", p=(960, 900, 1.4), shake=8 * max(0, 1 - abs(t - .5) * 3))
    with night(v.c, 0, .36): sheet(v, T, push=[(1010, 860, u, 1)])
    v.vig(.72)
# ---------------- ato 2
def kitchen(v, grade="manha", blur=4, cx=960, cy=1000, z=1.0, p=None, shake=0): v.cam(cx, cy, z, p, shake); v.bg("cozinha", grade, blur=blur); return v.c
@S("b1")
def _(v, T, t, d):
    c = kitchen(v, "manha", 3, z=lz(t, d, 1.0, 1.1)); dx = 210 if v.port else 420; fig(c, "voce", "inquieto", 960 - dx, 1690, 940, T, "side", None, (.8, 0)); fig(c, "nair", K.C.EXP["seco"] | dict(eye_open=.5), 960 + dx * .8, 1760, 980, T, "write", None, (0, 1.3), True, tilt=.13); table(c, 1330, T, (960 - dx * .2,), None); 
    c.save(); c.translate(960 + dx * .75, 1385); c.rotate(-.05); c.rectangle(-90, -26, 180, 60); c.set_source_rgb(.95, .94, .88); c.fill_preserve(); stroke(c, (.3, .3, .3), 3); c.restore(); v.vig(.4); v.tx("DIA 2", 62, v.W / 2, 90 if not v.port else 240, YEL, 8, a=min(1, t * 3) * cl(4 - t))
@S("b2")
def _(v, T, t, d):
    c = kitchen(v, "manha", 8); e = dict(K.C.EXP["seco"]); e["eye_open"] = .55; false_face(v, T, t, e, 960, 960, lz(t, d, 1.75, 1.95), "b2", look=(0, 1.2), day=True, blink=False, tilt=.06); table(c, 1420, T, (), None); v.vig(.45)
@S("b3")
def _(v, T, t, d):
    """vista de cima: a lista e a mão ESQUERDA escrevendo"""
    v.cam(960, 960, lz(t, d, 1.0, 1.25), (930, 960, lz(t, d, 1.0, 1.15)), free=True); c = v.c; c.set_source_rgb(.45, .28, .15); c.paint()
    for i in range(-2, 16): c.move_to(-400, i * 140); c.curve_to(500, i * 140 + 14, 1300, i * 140 - 12, 2400, i * 140 + 8); c.set_source_rgba(.2, .1, .05, .4); c.set_line_width(5); c.stroke()
    c.save(); c.translate(980, 960); c.rotate(.04); c.rectangle(-330, -430, 660, 900); c.set_source_rgba(0, 0, 0, .3); c.fill(); c.rectangle(-345, -445, 660, 900); c.set_source_rgb(.96, .94, .86); c.fill()
    for i in range(9): c.move_to(-345, -330 + i * 92); c.line_to(315, -330 + i * 92); c.set_source_rgba(.4, .55, .8, .5); c.set_line_width(3); c.stroke()
    L = ["arroz", "feijão", "café", "velas"]; tot = sum(map(len, L)); n = 6 + (tot - 6) * cl(t / d); hx, hy = -300, -380
    for i, l in enumerate(L):
        k = cl(n, 0, len(l)); n -= len(l); su, w, h = text_s(l, "caveat", 118, (30, 34, 90), 0)
        if k > 0: c.save(); c.rectangle(-310, -440 + i * 184, w * k / len(l) + 4, 180); c.clip(); c.set_source_surface(su, -310, -420 + i * 184); c.paint(); c.restore(); hx, hy = -310 + w * k / len(l), -345 + i * 184
    hx += 8 * math.sin(t * 17); hy += 7 * math.sin(t * 23); sk = K.C.CFG["nair"]["skin"]   # antebraço vem da ESQUERDA
    tube(c, [(-900, hy + 620), (hx - 210, hy + 190)], 190, 120, (.30, .32, .42), 7); tube(c, [(hx - 230, hy + 210), (hx - 130, hy + 120)], 112, 100, sk, 6)
    c.move_to(hx, hy + 6); c.line_to(hx - 96, hy - 150); stroke(c, (.1, .08, .05), 26); c.move_to(hx - 8, hy - 8); c.line_to(hx - 96, hy - 150); stroke(c, (.85, .55, .12), 18)
    for i, (ax, ay, bx, by) in enumerate(((-120, 150, -14, 96), (-124, 120, -4, 60), (-120, 84, -12, 22))): tube(c, [(hx + ax, hy + ay), (hx + bx - 40, hy + by + 14), (hx + bx - 10, hy + by - 8)], 46, 36, sk, 5)
    tube(c, [(hx - 150, hy + 80), (hx - 84, hy + 14), (hx - 34, hy + 20)], 48, 38, sk, 5); c.restore(); v.vig(.5)
@S("b3b")
def _(v, T, t, d):
    c = kitchen(v, "noite", 0, 960, 960, lz(t, d, 1.05, 1.3), p=(960, 960, lz(t, d, 1.0, 1.15))); x0, x1, y0, y1 = 785, 1135, 690, 1062
    v.glow(960, 700, 420, (255, 190, 110), .10); c.save(); c.move_to(x0, y1); c.line_to(x0, y0 + 60); c.curve_to(x0 + 60, y0 - 26, x1 - 60, y0 - 26, x1, y0 + 60); c.line_to(x1, y1); c.close_path(); c.set_source_rgb(.03, .05, .10); c.fill_preserve(); c.clip()
    u = t / d; X = lz(t - 1.2, 4.5, 330 if v.port else 100, 1600 if v.port else 1880)
    with tint(c, (.1, .2, .34), .45, ease((t - 2.2) / 2) * .95): face(c, "nair", ex("triste", "socorro", (t - 5) / 1.5), 960, 905, 1.15, T, None, (cl((X - 960) / 500, -1, 1) if t < 6 else 0, 0), blink=False)
    for xx in (902, 1018): c.move_to(xx, y0 - 30); c.line_to(xx, y1); stroke(c, (.17, .10, .06), 11)
    for yy in (800, 930): c.move_to(x0, yy); c.line_to(x1, yy); stroke(c, (.17, .10, .06), 11)
    c.restore()
    with night(c, 0, .5): fig(c, "nair", "triste", X, 1780, 1010, T, "rest", None, (0, 1), True, tilt=.20)
    v.vig(.7)
@S("b4")
def _(v, T, t, d):
    ts = wt("b4", "a", 2.6, 1); tz = wt("b4", "olhou", 6)
    v.cam(960, 1000, lz(t, d, 1.0, 1.55), (960, 960, lz(t, d, 1.0, 1.3))); v.bg("sala", "tarde", blur=5); v.wash((30, 14, 0), .25); v.cam(960, lz(t, d, 1000, 830), lz(t, d, 1.0, 1.55), (960, 860, lz(t, d, 1.0, 1.3))); photo(v, 960, 830, 1.05, T)
    if t < 4.6: fig(v.c, "voce", "neutro", 960 - (260 if v.port else 420), 1900, 1000, T, bk=True)
    v.vig(.55)
@S("b5")
def _(v, T, t, d):
    to = wt("b5", "o", 1.8, 2); tn = wt("b5", "nao", 4.2)
    z = 1.0
    if t < 2.6: v.cam(960, 960, 1.0); v.bg("sala", "tarde", blur=9); v.wash((30, 14, 0), .3); v.cam(960, 960, 1.0); s = 2.1 + .08 * t; photo(v, 960, 1010, s, T); ring(v, 960 - 36 * .93 * 1.42 * s, 1010 + (-20 - 12 * 1.42) * s, 62 * s, (t - .9) / .5)
    else: sala(v, 960, 960, 1.0, 0, "tarde", 9); s = 2.5 + .10 * (t - 2.6); false_face(v, T, t, "seco", 960, 980, s, na=.16, blink=False); ring(v, 960 + 36 * .93 * s, 980 - 12 * s, 46 * s, (t - 3.0) / .5)
    v.vig(.5)
@S("b6")
def _(v, T, t, d):
    j = ease(t / .12); sala(v, 960, 1000, 1.0, 0, "tarde", 8, shake=9 * max(0, 1 - t * 3)); X = 150 if v.port else 330; false_face(v, T, t, ex("disf0", "disf1", t / d), 960 + X, 740 if v.port else 900, (1.75 if v.port else 1.9) * (.6 + .4 * j), "b6", .25, .3, na=.22, look=(.6, .1), tilt=.08, blink=False)
    face(v.c, "voce", "pavor", 960 - X * 1.05, 1165 if v.port else 1130, 1.45, T, None, (.9, -.5), tilt=-.05); v.wash((255, 255, 255), .35 * max(0, 1 - t / .1)); v.vig(.6)
@S("b7")
def _(v, T, t, d):
    c = sala(v, 960, 1000, 1.0, 0, "tarde", 6); X = 150 if v.port else 330; false_face(v, T, t, "seco", 960 + X, 740 if v.port else 900, 1.75 if v.port else 1.75, na=.2, look=(.6, .1), blink=False); tp = wt("b7", "entao", 3.6)
    m = (.25 + .35 * abs(math.sin(T * 11)), 1) if T > wt("b7", "vo", 5.6) and T < SEG["b7"][1] else None; face(c, "voce", "inquieto" if T > tp else "pavor", 960 - X * 1.05, 1165 if v.port else 1130, 1.45, T, m, (.8, -.4)); v.vig(.5)
@S("b8")
def _(v, T, t, d):
    c = sala(v, 960, 1000, 1.0, fl(T, [wt("b8", "raio", 7.6)]) * .5, "tarde", 8); v.wash((0, 0, 14), .5 * ease(t / d)); v.cam(960, 1000, 1.0); false_face(v, T, t, "serio", 960, 950, lz(t, d, 1.8, 2.4), "b8", na=.2 + .2 * ease(t / d), look=(lz(t, 3, 0, -.9), -.3), blink=False); v.vig(.65)
def swap(v, T, ph, L=0.0, z=1.0, cx=960, cy=1000, p=None, wipe=True, gr="noite2", shake=0, evil=.35):
    """a troca de um ano atrás. ph 0 = avó de costas limpando o vidro (reflexo faz igual); 1 = trocaram"""
    sala(v, cx, cy, z, L, gr, p=p, shake=shake); w = 16 * math.sin(T * 4) if wipe else 0
    if ph == 0:
        def inn(c):
            with tint(c, (.05, .14, .22), .34 * (1 - L)): fig(c, "nair", "neutro", 974 + w, 1500, 958, T, "oneL", None, (.4, 0), True, shadow=0)
        mirror(v, inn, "vidro", L)
        with night(v.c, L, .30):
            fig(v.c, "nair", "neutro", 1250 + w * .82, 1640, 980, T, "oneL", bk=True)
        c = v.c; 
    else:
        mirror(v, trapped(v, T, L=L), "vidro", L)
        with night(v.c, L, .34): fig(v.c, "nair", "evil1" if evil > .3 else "leve", 960 + (270 if v.port else 520), 1680, 960, T, "look" if ph == 1 else "rest", None, (.5, .8) if ph == 1 else None, True, evil=evil * .6, blink=False)
@S("b9")
def _(v, T, t, d): L = fl(T, [wt("b9", "raio", 4.0)]); swap(v, T, 0, L, lz(t, d, 1.05, 1.5), 1100, 860, (1110, 900, lz(t, d, 1.0, 1.2))); v.wash((90, 60, 30), .14); v.vig(.7)
DX, DY = 1009, 1262
def bedroom(v, T, z=1.0, cy=1000, L=0.0, grade="noite", fh=0.0, e="seco", evil=0.0, glow=0.0, talk=None, a=.50, p=None, cx=DX, dawn=0.0):
    v.cam(cx, cy, z, p); v.bg("quarto", grade, "frio", dawn); c = v.c; c.rectangle(850, 530, 318, 720); g = cairo.LinearGradient(0, 530, 0, 1250); g.add_color_stop_rgba(0, 0, 0, 0, .75 * (1 - dawn)); g.add_color_stop_rgba(1, 0, 0, 0, .55 * (1 - dawn)); c.set_source(g); c.fill()
    if fh > 0:
        c.save(); c.rectangle(600, 300, 820, 962); c.clip()
        with tint(c, (.02, .04, .12), a, fh): fig(c, "nair", e, DX, DY + 40, 640, T, "rest", lipm(talk, T) if talk else None, None, True, evil=evil, blink=False, shadow=0)
        c.restore()
        if glow > 0: y = DY + 40 - .905 * 640 - 5; v.glow(DX + 33 * .62 * .64, y, 75, (170, 215, 255), glow)
@S("b10")
def _(v, T, t, d):
    bedroom(v, T, lz(t, d, 1.0, 1.15), 1050, p=(DX, 1000, 1.0)); u = ease((t - .1) / .7) - .5 * max(0, 1 - abs(t - 1.5) * 5); c = v.px(); h = v.H * .52 * (1 - cl(u))
    c.set_source_rgb(0, 0, 0); c.rectangle(0, 0, v.W, h); c.rectangle(0, v.H - h, v.W, h); c.fill(); v.vig(.75); v.tx("03:00", 60, v.W / 2, 90 if not v.port else 240, YEL, 8, a=cl((t - 1) * 3) * cl(4 - t))
@S("b11")
def _(v, T, t, d):
    ts = wt("b11", "sorrindo", d - 1.2); bedroom(v, T, lz(t, d, 1.15, 2.3), lz(t, d, 1000, 800), fh=ease(t / .8), e=ex("seco", "evil1", (T - ts + .5) / .8), evil=.35 * ease((T - ts) / .8), glow=.5 * ease(t / 1.5), a=lz(t, d, .78, .42), p=(DX, lz(t, d, 960, 820), lz(t, d, 1.0, 1.9))); v.vig(.75)
@S("SMILE")
def _(v, T, t, d):
    u = ease(t / .18); v.cam(DX, 900, 1.6, (DX, 900, 1.5), 7 * max(0, 1 - t * 2)); v.bg("quarto", "breu", blur=9); v.cam(960, 960, 1.0); false_face(v, T, t, ex("evil1", "evil2", t / 1.6), 960, 960, 1.6 + 1.0 * u + .16 * t, evil=.8, glow=.9, na=.42, blink=False); v.vig(.85)
@S("b12")
def _(v, T, t, d): v.cam(DX, 900, 1.6); v.bg("quarto", "breu", blur=9); v.cam(960, 960, 1.0); false_face(v, T, t, "evil1", 960, 970, 2.7 + .1 * t, "b12", .7, .8, na=.42, blink=False); v.vig(.85)
@S("b13")
def _(v, T, t, d):
    te = wt("b13", "ela", 3.4)
    if T < te - .1:
        v.cam(960, 960, 1.0, free=True); c = v.c; c.set_source_rgb(.10, .11, .17); c.paint(); 
        with night(c, 0, .5): face(c, "voce", ex("medo", "dormindo", (t - 1.6) / .5) if t > 1.4 else "medo", 960, 980, 2.0, T, None, (0, -.4), body=True, tilt=.12)
        for (y, k) in ((1330, 1), (560, -1)):   # coberta em volta do rosto
            c.move_to(-400, y + k * 60); 
            for i in range(9): x = -400 + i * 330; c.curve_to(x + 100, y - k * 40 + 24 * math.sin(i * 2 + T), x + 230, y + k * 30, x + 330, y + 16 * math.sin(i * 1.3))
            c.line_to(2600, y + k * 1500); c.line_to(-600, y + k * 1500); c.close_path(); c.set_source_rgb(.40, .41, .47); c.fill_preserve(); stroke(c, (.12, .12, .17), 8)
            for i in range(7): x = -100 + i * 330; c.move_to(x, y + k * 40); c.curve_to(x + 40, y + k * 160, x - 20, y + k * 280, x + 60, y + k * 480); c.set_source_rgba(.16, .16, .24, .55); c.set_line_width(12); c.stroke()
        with_dark(v, .15)
    else: u = (T - te) / (SEG["b13"][1] - te); bedroom(v, T, 1.2 + .1 * u, 960, fh=1, e="evil1", evil=.3, glow=.5 * (1 - u * .6), a=.62 - .35 * u, dawn=.85 * ease(u), p=(DX, 940, 1.15))
    v.vig(.7)
# ---------------- ato 3
def storm(v, T, t, d, ev, z0=1.0, z1=1.15, bx=1180, by=900, seed=3, cx=1010, cy=1100):
    L = fl(t, ev); v.cam(cx, cy, lz(t, d, z0, z1), (980, 1000, lz(t, d, 1.0, 1.1)), 3 * L); v.bg("ceu", "dia", "raio", L * .8)
    for i, e in enumerate(ev):
        if 0 <= t - e < .32: bolt(v, bx - 260 + i * 330, 120, bx - 60 + i * 60, by, seed + i, 1 - (t - e) / .34)
    rain(v, T); v.vig(.6); return L
@S("STORM")
def _(v, T, t, d): L = storm(v, T, t, d, [.5, 1.9]); v.tx("DIA 3", 62, v.W / 2, 90 if not v.port else 240, YEL, 8, a=min(1, t * 3))
@S("d1")
def _(v, T, t, d):
    ta = wt("d1", "ela", 3.4); L = fl(t, [1.2, 5.6])
    if T < ta - .1: storm(v, T, t, 4, [1.2], 1.15, 1.35)
    else:
        sala(v, 960, 1000, lz(T - ta, 5, 1.0, 1.12), L, "noite2"); 
        with night(v.c, L, .34): sheet(v, T, rope=1); fig(v.c, "nair", "serio", 960 + (290 if v.port else 520), 1650, 930, T, "rest", None, None, True, blink=False)
        v.vig(.6)
@S("d2")
def _(v, T, t, d): L = fl(t, [2.4]); sala(v, 960, 1000, 1.0, L, "noite2", 6); false_face(v, T, t, "brava", 960, 950, lz(t, d, 1.75, 2.0), "d2", .15, 0, L, .36); v.vig(.65)
@S("d3")
def _(v, T, t, d):
    tr = wt("d3", "um", 1.6); ta = wt("d3", "a", 3.8, 2)
    if T < ta - .1: storm(v, T, t, 3.6, [tr - SEG["d3"][0] + .3], 1.1, 1.3, by=1080); v.tx("23:00", 60, v.W / 2, 90 if not v.port else 240, YEL, 8, a=min(1, t * 3) * cl(3 - t))
    else: L = fl(T - ta, [1.4]); on = T < ta + .35 and math.sin(T * 60) > 0; sala(v, 960, 1000, 1.05 + .02 * t, L, "tarde" if on else "breu"); 
    if T >= ta - .1:
        with night(v.c, L if not on else .6, .66): sheet(v, T, rope=1)
        v.vig(.75)
@S("d4")
def _(v, T, t, d):
    ts = wt("d4", "soco", d - .7); q = (t * 2.3) % 1; k = 1 if t > .8 else 0; L = fl(t, [2.6]); sala(v, 960, 930, lz(t, d, 1.05, 1.6), L, "breu", p=(960, 940, lz(t, d, 1.0, 1.25)), shake=11 * max(0, 1 - q * 4) * k); hx = 860 if int(t * 2.3) % 2 else 1060
    with night(v.c, L, .55): sheet(v, T, rope=1, push=[(hx, 860, k * max(0, 1 - q * 1.6), 1 if hx > 960 else -1)], shake=k * max(0, 1 - q * 2))
    v.vig(.75)
@S("d5")
def _(v, T, t, d):
    v.cam(960, lz(t, d, 1080, 1000), lz(t, d, 1.0, 1.15)); v.bg("corredor", "breu"); w = (t * .62) % 1; h = lz(t, d, 780, 1080); y = lz(t, d, 1560, 1840); cy = y - .74 * h; cx = 960 + .092 * h; candle_glow(v, cx, cy, T, 760, .42)
    with tint(v.c, (.20, .08, .04), .30): fig(v.c, "voce", "medo", 960, y, h, T, "candle", None, (.2 * math.sin(t), 0), walk=w)
    candle_glow(v, cx, cy, T, 330, .35); v.vig(.8, r0=.2, r1=.62)
@S("d6")
def _(v, T, t, d):
    t1 = wt("d6", "uma", 5.4); t2 = wt("d6", "outra", 6.6); t3 = wt("d6", "um", 8.2); L = 0
    sala(v, 960, lz(t, d, 960, 850), lz(t, d, 1.1, 1.7), 0, "vela" if CANDLE else "noite2", p=(960, lz(t, d, 960, 900), lz(t, d, 1.0, 1.22)), shake=2); a1, a2, a3 = (ease((T - x) / .35) for x in (t1, t2, t3))
    with tint(v.c, (.12, .05, .03) if CANDLE else NT, .42): sheet(v, T, push=[(815, 900, a1, -1), (1105, 900, a2, 1)], facea=a3, shake=.5 + .5 * math.sin(T * 7) * (1 if t > 1 else 0))
    if CANDLE: candle_glow(v, 700, 1500, T, 1100, .26)
    v.vig(.75)
@S("FACE")
def _(v, T, t, d):
    sala(v, 960, 840, 1.7 + .55 * ease(t / d), 0, "vela" if CANDLE else "noite2", p=(960, 880, 1.22 + .5 * ease(t / d)), shake=4)
    with tint(v.c, (.12, .05, .03) if CANDLE else NT, .38): sheet(v, T, push=[(800 - 8 * math.sin(T * 9), 900, 1, -1), (1120 + 8 * math.sin(T * 8), 900, 1, 1)], facea=1, shake=1)
    if CANDLE: candle_glow(v, 700, 1500, T, 1100, .22)
    v.vig(.8)
@S("d7")
def _(v, T, t, d):
    tr = wt("d7", "segurou", 2.0); sala(v, 960, 1000, lz(t, d, 1.0, 1.12), 0, "vela"); x = 560 if v.port else 500
    with tint(v.c, (.12, .05, .03), .40): sheet(v, T, rope=1 if T < tr - .5 else 0, shake=.4, facea=.35)
    with tint(v.c, (.12, .05, .03), .36): fig(v.c, "voce", "neutro", x + (30 * ease((T - tr) / .5)), 1660, 880, T, "pull" if T > tr - .2 else "side", bk=True)
    candle_glow(v, x - 160, 1250, T, 900, .40); v.vig(.75)
def refl_you(v, T, e="medo", h=800, y=1480, L=0.0, x=960):
    def f(c):
        with tint(c, (.10, .08, .10), .34 * (1 - L)): fig(c, "voce", e, x, y, h, T, "candle", None, None, True, shadow=0)
    return f
@S("PULL")
def _(v, T, t, d):
    u = cl((t - .12) / .55); sala(v, 960, 980, 1.08, 0, "vela", shake=5 * max(0, 1 - t)); mirror(v, refl_you(v, T) if t > .3 else None)
    if u < 1:
        with tint(v.c, (.12, .05, .03), .36): sheet(v, T, fall=u)
    else: heap(v, T)
    candle_glow(v, 760, 1350, T, 1000, .34); v.vig(.72)
def heap(v, T, x=960, y=1545, a=.4, day=False):
    c = v.c; c.save(); c.translate(x, y)
    with (tint(c, (1, .9, .7), .05) if day else tint(c, (.05, .06, .14), a)):
        c.move_to(-440, 40); c.curve_to(-400, -60, -300, -40, -230, -84); c.curve_to(-140, -120, -90, -60, 0, -96); c.curve_to(110, -130, 170, -50, 260, -76); c.curve_to(350, -80, 420, -20, 450, 44); c.curve_to(200, 78, -200, 76, -440, 40); c.close_path(); c.set_source_rgb(.88, .87, .85); c.fill_preserve(); stroke(c, (.2, .19, .23), 6)
        for (x0, x1) in ((-300, -340), (-190, -150), (-60, -110), (70, 120), (190, 160), (300, 350)): c.move_to(x0, -60); c.curve_to(x0 + 20, -20, x1, 0, x1 + 10, 46); c.set_source_rgba(.25, .25, .33, .45); c.set_line_width(9); c.stroke()
    c.restore()
@S("d8")
def _(v, T, t, d):
    tn = wt("d8", "o", 5.0); ts = wt("d8", "voce", 8.8, 2)
    if tn - .1 < T < ts - .5: zz = lz(T - tn, 2.6, 2.2, 3.0); sala(v, 960, 1000, zz, 0, "vela", p=(960, 1000, zz * .8)); mirror(v, refl_you(v, T, h=880, y=1560))
    else:
        sala(v, 960, 980, lz(t, d, 1.05, 1.3), 0, "vela", p=(960, 960, lz(t, d, 1.0, 1.15))); mirror(v, refl_you(v, T, "medo" if T < ts else ex("medo", "alivio", (T - ts) / .8) | dict(tears=0))); heap(v, T)
        if not v.port and T < tn: 
            with tint(v.c, (.12, .05, .03), .42): fig(v.c, "voce", "medo", 470, 1720, 900, T, "side", bk=True)
    candle_glow(v, 900, 900, T, 900, .26); v.vig(.72)
@S("d9")
def _(v, T, t, d):
    L = fl(T, [wt("d9", "raio", 1.7)]); sala(v, 960, 940, lz(t, d, 1.3, 1.55), L, "vela", p=(960, 940, lz(t, d, 1.05, 1.25))); mirror(v, refl_you(v, T, "medo", L=L), L=L); candle_glow(v, 900, 900, T, 900, .22); v.wash((225, 235, 255), .75 * L); v.vig(.72)
@S("JUMP")
def _(v, T, t, d):
    L = fl(t, [0, .75, 1.6]); u = ease(t / .14); sala(v, 960, 860, 1.4 + .35 * u + .05 * t, L, "breu", p=(960, 900, 1.1 + .25 * u), shake=20 * max(0, 1 - t * .9) + 4); mirror(v, trapped(v, T, "socorro", 700 + 420 * u, 1500 + 230 * u, L=L), "vidro", L); v.wash((255, 255, 255), .85 * max(0, 1 - t / .1)); v.vig(.7)
@S("d10")
def _(v, T, t, d):
    to = wt("d10", "olho", 6.0); L = max(fl(t, [.1, 3.2, 6.4]), .22)
    if T < to - .3: sala(v, 960, 940, lz(t, 5, 1.1, 1.35), L, "breu", p=(960, 860, lz(t, 5, 1.3, 1.5)), shake=5); mirror(v, trapped(v, T, L=L), "vidro", L)
    else: q = T - to + .3; sala(v, 960, 770, 2.7 + .15 * q, L, "breu", p=(960, 790, 1.9 + .1 * q), shake=2); mirror(v, trapped(v, T, "socorro", 1000, 1660, "glass", L=L), "vidro", L); rm(v, 960 - 36 * .93 * .62, 1660 - 905 - 7, 44, (q - .5) / .5)
    v.vig(.7)
@S("d11", "WRITE")
def _(v, T, t, d):
    k = "d11"; t0 = wt(k, "escreveu", 2.2); t1 = wt(k, "me", 6.0); L = .20 + .6 * fl(T, [t1]); sala(v, 960, 870, lz(T - SEG[k][0], 8, 1.45, 1.6), L, "breu", p=(960, 900, lz(T - SEG[k][0], 8, 1.15, 1.3)))
    b = ease((T - SEG[k][0] - .3) / .8); e = ex("socorro", "triste", (t - 1) / 1.0) if T < t0 else "triste"
    def inn(c):
        trapped(v, T, e, 920, 1420, "glass" if T < SEG[k][0] + 1.2 else "one", L=L)(c)
    hp = [None]; mirror(v, inn, "vidro", L)
    c = v.c; c.save(); c.translate(MX, MY); c.scale(MK, MK); c.translate(-MX, -MY); arch(c, 0); c.clip(); r = fog_text(v, 960, 950, T - t0, max(1.5, t1 - t0 - .2), a=b)
    if r: sk = K.C.CFG["nair"]["skin"]; tube(c, [(r[0] + 60, r[1] + 230), (r[0] + 24, r[1] + 110), (r[0], r[1] + 26)], 40, 28, mix(sk, (.1, .3, .4), .3), 4)
    c.restore(); v.vig(.7)
@S("d12")
def _(v, T, t, d):
    k = "d12"; tm = wt(k, "um", 1.6); tr = wt(k, "o", 4.4); tt = wt(k, "a", 5.2, 2); tp = wt(k, "ela", 7.0); ts = wt(k, "e", 8.4, 2); trf = wt(k, "raio", 4.6)
    if T < tm - .1: sala(v, 960, 1000, 1.0, 0, "breu", 7); 
    if T < tm - .1:
        with night(v.c, 0, .3): face(v.c, "voce", ex("medo", "inquieto", t), 960, 1000, 1.8, T)
    elif T < trf + .12: L = fl(T, [trf]); swap(v, T, 0, L, lz(T - tm, 3, 1.05, 1.4), 1100, 860, (1110, 930, 1.05)); v.wash((90, 60, 30), .12); v.wash((255, 255, 255), .9 * ease((T - trf) / .1))
    elif T < tp - .05: q = T - trf; swap(v, T, 1, fl(q, [.1]), 1.0, 1020, 1000, (1060, 1000, 1.0), evil=.6); v.wash((255, 255, 255), .9 * max(0, 1 - (q - .12) / .3))
    elif T < ts - .05: L = .2; sala(v, 960, 800, 2.0, L, "breu", p=(960, 850, 1.5), shake=3); mirror(v, trapped(v, T, L=L, h=960, y=1560), "vidro", L)
    else: sala(v, 960, 1000, 1.0, 0, "noite", 7); q = T - ts; false_face(v, T, t, ex("seco", "evil1", q / 1.6), 960, 960, 1.9 + .25 * q, evil=.5 * ease(q / 1.6), glow=.6 * ease(q / 1.6), na=.4, blink=False)
    v.vig(.68)
@S("d13")
def _(v, T, t, d): behind(v, T, t, d, fl(t, [1.15]), ex("inquieto", "pavor", t / 1.0), "evil1", .7, .9 * ease(t / 1.2)); v.vig(.72)
@S("FALSE")
def _(v, T, t, d):
    L = fl(t, [.05, .9]); sala(v, 960, 960, 1.0, L, "breu", 9, shake=8 * max(0, 1 - t)); false_face(v, T, t, ex("evil1", "evil2", t / .5), 960, 960, 2.4 + .8 * ease(t / 1.6), evil=1, glow=1, L=L, na=.34, blink=False); v.vig(.8)
# ---------------- clímax
@S("e1")
def _(v, T, t, d):
    tn = wt("e1", "eu", 5.8); L = fl(t, [2.6]); sala(v, 960, 960, 1.0, L * .7, "breu", 8); false_face(v, T, t, ex("evil1", "grito", 0) if T < tn else ex("evil1", "brava", (T - tn) / .3) | dict(glint=1), 960, 950, lz(t, d, 1.8, 2.7), "e1", .8, .8, L, .40, blink=False); v.vig(.75)
def held_cloth(c, x, y, T, w=330, h=620):
    c.move_to(x - w, y); c.curve_to(x - w * .4, y + 60, x + w * .4, y + 60, x + w, y); c.curve_to(x + w * .9, y + h * .5, x + w * 1.05, y + h * .8, x + w * .9, y + h); c.curve_to(x + w * .3, y + h + 40, x - w * .3, y + h - 20, x - w * .9, y + h + 10); c.curve_to(x - w * 1.05, y + h * .6, x - w * .9, y + h * .4, x - w, y); c.close_path(); c.set_source_rgb(.88, .87, .85); c.fill_preserve(); stroke(c, (.2, .19, .23), 6)
    for i in range(-4, 5): c.move_to(x + i * w * .2, y + 34); c.curve_to(x + i * w * .22 + 8 * math.sin(T * 3 + i), y + h * .4, x + i * w * .2, y + h * .7, x + i * w * .24, y + h); c.set_source_rgba(.25, .25, .34, .35); c.set_line_width(10); c.stroke()
@S("e2")
def _(v, T, t, d):
    te = wt("e2", "e", 3.0); L = max(fl(t, [.4, 5.2]), .14)
    if T < te - .1: sala(v, 960, 1000, lz(t, 4, 1.0, 1.1), L, "breu", shake=2); mirror(v, trapped(v, T, L=L, pose="glass"), "vidro", L); u = ease(t / 2.4); x = 960 + (300 if v.port else 420) - 150 * u
    if T < te - .1:
        with night(v.c, L, .36): held_cloth(v.c, x, 1690 - .925 * 1010, T, 232, 900); fig(v.c, "nair", "serio", x, 1690, 1010, T, "reach", bk=True)
    else: q = T - te; sala(v, 960, 900, 1.45 + .06 * q, L, "breu", p=(960, 900, 1.2)); mirror(v, trapped(v, T, ex("triste", "serio", q / 3), L=L, pose="glass", h=960, y=1560), "vidro", L)
    v.vig(.7)
@S("e2b")
def _(v, T, t, d):
    L = max(fl(t, [3.3]), .18); ty = wt("e2b", "sim", 3.6); nod = .5 * math.sin(cl((T - ty) / 1.3) * 6.28 * 1.0); sala(v, 960, 800, 1.95, L, "breu", p=(930, 840, 1.45)); mirror(v, trapped(v, T, ex("triste", "alivio", (T - ty) / 1.0), L=L, pose="glass", h=960, y=1560 + 22 * max(0, nod), look=(-.5, .2)), "vidro", L)
    with night(v.c, L, .55): fig(v.c, "nair", "serio", 1290, 2010, 1330, T, "side", bk=True)
    v.vig(.72)
@S("e3")
def _(v, T, t, d):
    tq = wt("e3", "quem", 1.6); tf = wt("e3", "entao", 5.4); L = max(fl(t, [7.3]), .1)
    if T < tq - .1 or T > tf - .1:
        sala(v, 960, 1000, 1.0, L, "breu", 7)
        with night(v.c, L, .30): face(v.c, "voce", ex("medo", "brava", (T - tf) / 1.5) | dict(teeth=0, mouth_open=0) if T > tf - .1 else "medo", 960, 1000, lz(t, d, 1.7, 2.3), T, None, (.6, -.2) if T < tf else (0, 0))
    else: sala(v, 960, 860, lz(T - tq, 4, 1.8, 2.3), L, "breu", p=(960, 880, 1.35)); mirror(v, trapped(v, T, "triste", L=max(L, .25), pose="glass", h=960, y=1560), "vidro", L); u = (T - tq) / .8; rm(v, 960 - 152, 1560 - 875, 82, u); rm(v, 960 + 152, 1560 - 875, 82, u - .4)
    v.vig(.7)
@S("e4")
def _(v, T, t, d):
    a0 = SEG["e4"][0]; e1 = wt("e4", "clareou", .6) - a0; e2 = wt("e4", "clareou", 3.4, 2) - a0; tp = wt("e4", "o", 6.0, 2) - a0
    if t < tp - .1: storm(v, T, t, 6, [e1, e2], 1.0, 1.25, bx=1300 if t < e2 - .2 else 1000, by=560 if t < e2 - .2 else 800)
    else: storm(v, T, t, d, [99], 1.25, 2.0, cy=1240); q = t - tp; v.wash((150, 180, 255), .14 * abs(math.sin(q * 9)) * ease(q / 2))
def pressed(v, T, t, L=0.0, e="grito", talk=None, mark=0.0, shake=6, z=1.0):
    """visto de DENTRO do espelho: a falsa espremida no vidro e as SUAS mãos encostadas nele"""
    v.cam(960, 960, z, (960, 960, z * .98), shake); v.bg("sala", "breu", "raio", L, 8); c = v.c; X = 330 if v.port else 560
    with night(c, L, .30): face(c, "voce", "brava", 960 - (190 if v.port else 330), 560, 1.35, T, None, (.4, .5), tilt=-.12)
    false_face(v, T, t, e, 960 + 14 * math.sin(T * 13), 960, 2.15 if v.port else 2.45, talk, .9, .8, L, .30, tilt=.05 * math.sin(T * 11), blink=False)
    sk = mix(K.C.CFG["voce"]["skin"], (1, .92, .85), .25)
    for sx in (-1, 1):
        x, y = 960 + sx * X, 1130; g = cairo.RadialGradient(x, y - 60, 20, x, y - 60, 260); g.add_color_stop_rgba(0, .9, .95, 1, .28); g.add_color_stop_rgba(1, .9, .95, 1, 0); c.set_source(g); c.arc(x, y - 60, 260, 0, 6.3); c.fill()
        with night(c, L, .16): tube(c, [(x + sx * 130, y + 900), (x + sx * 30, y + 90)], 130, 96, sk, 7); palm(c, x, y, 2.6, sk, -sx, sx * .10)
        ring(v, x, y - 90, 215, mark - (.35 if sx > 0 else 0))
    c = v.px(); g = cairo.LinearGradient(0, 0, v.W * .9, v.H); 
    for p, q in ((.28, 0), (.33, .15), (.38, .04), (.42, .11), (.46, 0)): g.add_color_stop_rgba(p, .85, .95, 1, q)
    c.set_source(g); c.paint(); v.vig(.7)
@S("e5")
def _(v, T, t, d):
    ts = wt("e5", "empurrou", .5); tb = wt("e5", "a", 3.6, 2)
    if T < tb - .05:
        u = ease((T - ts) / .30); L = max(fl(t, [1.4]), .15); hit = max(0, 1 - abs(T - ts - .32) * 4); sala(v, 960, 980, 1.08 + .12 * u, L, "breu", p=(960, 980, 1.02), shake=4 + 24 * hit); mirror(v, trapped(v, T, "medo", L=L, pose="glass", h=900), "vidro", L)
        with night(v.c, L, .34): fig(v.c, "nair", "grito", 1180 - 215 * u, 1640 - 20 * u, 980, T, "reach", bk=True, lean=-.10 * math.sin(u * 3.14)); fig(v.c, "voce", "brava", (420 if v.port else 280) + (560 if not v.port else 430) * u, 1830 - 60 * u, 1040, T, "push", bk=True, lean=.12 * (1 - u) + .04, walk=(t * 2) % 1 if u < 1 else 0)
        v.vig(.68)
    else: pressed(v, T, t, max(fl(T - tb, [1.2]), .1))
@S("e6")
def _(v, T, t, d): pressed(v, T, t, max(fl(t, [.8, 2.4]), .12), "grito", "e6", shake=11, z=1.0 + .12 * t / d)
@S("BOLT")
def _(v, T, t, d):
    if t < .55: v.cam(1010, 1100, 1.35 + .3 * t, shake=8); v.bg("ceu", "dia", "raio", .9); bolt(v, 900, 60, 1010, 1130, 21, 1, 16); bolt(v, 1250, 60, 1040, 1130, 33, .7, 9); rain(v, T); v.wash((255, 255, 255), max(0, (t - .3) / .25))
    elif t < 1.9:
        q = t - .55; v.cam(960, 960, 1.0, shake=20); v.bg("sala", "raio", blur=6); X = 330 if v.port else 560; s = 2.45 - 1.1 * ease(q / 1.3); c = v.c
        false_face(v, T, t, "grito", 960, 960, s, None, 1, 1, .6, .2, blink=False); sk = K.C.CFG["voce"]["skin"]
        for sx in (-1, 1): palm(c, 960 + sx * X, 1130, 2.6, sk, -sx, sx * .1)
        if int(t * 18) % 3 == 0: c = v.px(); c.save(); c.set_operator(cairo.OPERATOR_DIFFERENCE); c.set_source_rgb(1, 1, 1); c.paint(); c.restore()
        v.wash((255, 255, 255), max(.25, 1 - q / .5)); v.wash((255, 255, 255), ease((q - .8) / .5))
    else: v.wash((255, 255, 255), cl(1 - (t - 1.9) / .7))
# ---------------- ato 4
def kit4(v, T, t, z=1.0, cx=960, cy=1000, p=None, nair=None, you=None, blur=2, dx=None, tb=1330):
    """cozinha de manhã: avó de verdade à esquerda, 'você' à direita, mesa na frente. nair/you = (expr, look, mouth, extra)"""
    c = kitchen(v, "manha", blur, cx, cy, z, p); dx = dx or (215 if v.port else 400)
    if nair: fig(c, "nair", nair[0], 960 - dx, 1760, 990, T, nair[3] if len(nair) > 3 else "side", nair[2], nair[1])
    if you: x = 960 + dx + (you[4] if len(you) > 4 else 0); fig(c, "voce", you[0], x, 1760, 930, T, "side", you[2], you[1], True, evil=you[3] if len(you) > 3 else 0, blink=not (len(you) > 3 and you[3] > 0), walk=(t * .9) % 1 if len(you) > 5 and you[5] else 0)
    if tb: table(c, tb, T, (960 - dx * .55, 960 + dx * .55), 960)
    v.glow(960, 800, 900, (255, 205, 120), .16)
def hum(T): return (.10 + .16 * abs(math.sin(T * 3.1)) * abs(math.sin(T * 1.3)), .8)
@S("g1")
def _(v, T, t, d):
    kit4(v, T, t, 1.0, nair=("leve", (-.4, .4), hum(T))); inside(v, T, .22); u = ease((t - .2) / 1.0) - .55 * max(0, 1 - abs(t - 1.7) * 5); c = v.px(); h = v.H * .52 * (1 - cl(u)); c.set_source_rgb(0, 0, 0); c.rectangle(0, 0, v.W, h); c.rectangle(0, v.H - h, v.W, h); c.fill()
@S("g2")
def _(v, T, t, d):
    to = wt("g2", "o", 3.2); c = kitchen(v, "manha", 8); face(c, "nair", ex("leve", "sorrindo", (t - 2) / 2), 960, 950, lz(t, d, 1.6, 2.4), T, hum(T) if t < 5 else None, (-.5, .1), pose="side" if v.port else "rest"); v.glow(960, 700, 900, (255, 205, 120), .2); inside(v, T, .18)
@S("g3")
def _(v, T, t, d): kit4(v, T, t, 1.05, nair=("sorrindo", (1.0, -.1), lipm("g3", T))); inside(v, T, .2)
@S("g4")
def _(v, T, t, d):
    tm = wt("g4", "mas", 2.6); 
    if T < tm - .05: sala(v, 960, 1000, 1.0, 0, "vidrodia", 7); m = (.2 + .3 * abs(math.sin(T * 10)), 1) if .9 < t < 2.0 else None; face(v.c, "voce", "alivio" if t < 2 else "leve", 960, 1000, 1.8, T, m, (0, 0)); inside(v, T, .2)
    else: kit4(v, T, t, 1.1, nair=("leve", (1.0, 0), None)); inside(v, T, .25)
@S("g5")
def _(v, T, t, d): kit4(v, T, t, 1.0, nair=("sorrindo", (1.0, 0), None), you=("neutro", (-.6, 0), lipm("g5", T), 0, lz(t, d, 620, 180), 1)); inside(v, T, .25)
@S("g6")
def _(v, T, t, d): sala(v, 960, 1000, 1.0, 0, "vidrodia", 7); v.wash((0, 10, 30), .35 * ease(t / 3)); v.cam(960, 1000, 1.0); face(v.c, "voce", ex("inquieto", "pavor", (t - 1.6) / 1.4), 960, 1000, lz(t, d, 1.7, 2.3), T, None, (.5, 0)); inside(v, T, .3); v.vig(.5)
@S("g7")
def _(v, T, t, d):
    tc = wt("g7", "o", 4.4, 2); tn = wt("g7", "e", 7.6, 2); tr = wt("g7", "rosto", 6.6)
    if T < tc - .1: kit4(v, T, t, 1.0, nair=("sorrindo", (.9, .1), hum(T)), you=("leve", (-.7, .1), None, 0, lz(t, 2.4, 330, 0), t < 2.2))
    elif T < tn - .1: c = kitchen(v, "manha", 8); q = T - tc; face(c, "voce", "leve", 960, 970, 1.6 + .1 * q, T, None, (-.6, .1), True)
    else: c = kitchen(v, "manha", 8); q = T - tn; h = 1500 + 260 * ease(q / 2.4); fig(c, "voce", "leve", 960, 1000 + .60 * h, h, T, "side", None, None, True); ring(v, 960, 1000 + .60 * h - .59 * h, .13 * h, (q - 1.3) / .5)
    inside(v, T, .3)
@S("g8")
def _(v, T, t, d):
    tb = wt("g8", "bateu", 2.0); tv = wt("g8", "vidro", d - .6); q = T - tb; u = ease(t / max(.1, tb - SEG["g8"][0])); hit = max(0, 1 - q * 3) if q > 0 else 0
    kit4(v, T, t, 1.0 + .06 * u, nair=("leve", (1, .1), hum(T)), you=("leve", (-.7, .1), None)); inside(v, T, .35 + .6 * ease(q / .3)); c = v.c; c.identity_matrix(); s = v.H / 1080 if not v.port else 1.25
    h = 900 * s; fig(c, "voce", "pavor", v.W * .5 + math.sin(T * 60) * 10 * hit, v.H + (380 - 60 * u) * s, h * (1.25 - .15 * u), T, "glass" if q > -.12 else "side", bk=True, walk=(t * 1.6) % 1 if q < 0 else 0, shadow=0)
    if q > 0: r = q * 900; c.identity_matrix(); [(c.new_sub_path(), c.arc(v.W / 2, v.H * .55, r * k + 60, 0, 6.3), c.set_source_rgba(.8, .95, 1, max(0, .5 - q * .7)), c.set_line_width(8), c.stroke()) for k in (1, .7)]
    v.wash((200, 230, 255), .4 * hit)
@S("GLASS")
def _(v, T, t, d): outside(v, T, t, d, 1.0 + .15 * ease(t / d), None)
def outside(v, T, t, d, z, nair, you2=None, e="socorro", cy=960, p=None):
    """do lado de FORA: o espelho na sala de dia, com você presa dentro"""
    sala(v, 960, cy, z, 0, "manha", p=p)
    def inn(c):
        with tint(c, (.05, .22, .32), .26): fig(c, "voce", e, 960, 1470, 830, T, "bang", None, None, False, blink=False, shadow=0)
    mirror(v, inn, "vidrodia", .3, "frio"); heap(v, T, day=True); v.vig(.5)
@S("g9")
def _(v, T, t, d): tm = wt("g9", "as", 4.4); pressed(v, T, t, .25 + .3 * fl(t, [.1, 3.6]), "grito", mark=(T - tm) / .5, shake=2, z=1.0 + .06 * t / d); v.wash((60, 50, 90), .12)
@S("g10")
def _(v, T, t, d):
    ta = wt("g10", "a", 3.6); tm = wt("g10", "mas", 5.6)
    if T < ta - .1: outside(v, T, t, d, lz(t, 4, 1.1, 1.5), None, p=(960, 850, lz(t, 4, 1.3, 1.5)))
    elif T < tm - .1: outside(v, T, t, d, 1.0, None); q = (T - ta) / 2.0; fig(v.c, "nair", "leve", lz(T - ta, 2.2, 1500, 380) if not v.port else lz(T - ta, 2.2, 1420, 420), 1790, 1060, T, "rest", hum(T), (-.9, 0)); v.vig(.3)
    else: q = T - tm; c = kitchen(v, "manha", 8); v.wash((0, 0, 14), .35 * ease(q / 1.5)); v.cam(960, 1000, 1.0); face(c, "voce", ex("neutro", "disf0", (q - .8) / 1.2), 960, 980, 1.6 + .25 * q, T, None, (lz(q, .5, -1, 0), 0), True, evil=.35 * ease(q / 1.6), blink=False); inside(v, T, .7)
@S("g11")
def _(v, T, t, d):
    to = wt("g11", "olhou", 2.6); tp = wt("g11", "pegou", 4.4); ts = wt("g11", "sorriu", d - .6)
    if T < to - .1: u = ease(t / 2.8); c = kitchen(v, "manha", 5); v.wash((0, 0, 14), .3); v.cam(960, 1000, 1.0); fig(c, "voce", "neutro", 960, 1560 + 420 * u, 760 + 640 * u, T, "side", None, None, True, evil=.3, blink=False, walk=(t * .6) % 1)
    elif T < tp - .1: q = T - to; c = kitchen(v, "manha", 9); v.wash((0, 0, 14), .4); v.cam(960, 1000, 1.0); face(c, "voce", "neutro", 960, 1010, 2.6 + .45 * q, T, None, (0, 0), True, evil=.5, blink=False)
    else: q = T - tp; c = kitchen(v, "manha", 6); v.wash((0, 0, 14), .4); v.cam(960, 1000, 1.0); fig(c, "voce", ex("neutro", "disf1", (T - ts + .3) / .8), 960, 1960, 1360, T, "glass" if q > .5 else "side", None, None, True, evil=.55, blink=False); held_cloth(c, 960, 1640 - 760 * ease((q - .3) / .9), T, 400, 1100)
    inside(v, T, .85)
@S("g12")
def _(v, T, t, d): c = kitchen(v, "manha", 9); v.wash((0, 0, 14), .45); v.cam(960, 1000, 1.0); face(c, "voce", "disf1", 960, 980, 2.5 + .25 * t, T, lipm("g12", T), (0, 0), True, evil=.7, blink=False); inside(v, T, .85)
@S("COVER")
def _(v, T, t, d):
    c = kitchen(v, "manha", 9); v.wash((0, 0, 14), .45); v.cam(960, 1000, 1.0); face(c, "voce", "disf2", 960, 980, 2.8, T, None, (0, 0), True, evil=.8, blink=False); inside(v, T, .85); drape(v, T, ease((t - .2) / 1.3)); v.wash((0, 0, 0), ease((t - 1.9) / 1.2))
def drape(v, T, u):
    c = v.px(); W, H = v.W, v.H; y = H * (1.08 - 1.2 * u); c.move_to(-40, y + 40)
    for i in range(7): x = i * W / 6; c.curve_to(x - W / 9, y - 26 + 20 * math.sin(i * 2 + T * 3), x - W / 14, y + 40, x + 6, y + 14 * math.sin(i * 1.7))
    c.line_to(W + 60, H + 60); c.line_to(-60, H + 60); c.close_path(); g = cairo.LinearGradient(0, 0, W, 0)
    for i in range(13): k = (.80, .62, .74, .52, .78, .66)[i % 6]; g.add_color_stop_rgb(i / 12, k, k * .99, k * .97)
    c.set_source(g); c.fill_preserve(); stroke(c, (.25, .24, .28), 7)
    for i in range(12): x = (i + .5) * W / 12; c.move_to(x, y + 60); c.curve_to(x + 24 * math.sin(T * 2 + i), y + H * .3, x - 20, y + H * .7, x + 12, H + 60); c.set_source_rgba(.22, .22, .3, .30); c.set_line_width(13); c.stroke()
@S("g13")
def _(v, T, t, d):
    v.cam(960, 960, 1.0, free=True); u = ease((t - .5) / 1.8); s = 2.0 + .10 * t; 
    if u > .01: false_face(v, T, t, ex("seco", "evil1", (t - 3.4) / 1.5), 960, 950, s, "g13", .9, u, 0, .90 - .22 * u, blink=False)
    v.vig(.9, r0=.1, r1=.5, col=(0, 0, 0)); v.wash((0, 0, 0), 1 - ease((t - .2) / 1.2))
@S("DARK")
def _(v, T, t, d):
    if t < .9: v.cam(960, 960, 1.0, free=True, shake=14); false_face(v, T, t, "evil2", 960, 950, 2.7 + 1.6 * ease(t / .5), evil=1, glow=1, na=.40, blink=False); v.vig(.8, col=(0, 0, 0))
# ---------------- final
@S("REAL")
def _(v, T, t, d): sala(v, 960, 960, 1.0 + .03 * t, 0, "noite", 3); 
def _real(v, T, t, d):
    sala(v, 960, 960, 1.0 + .03 * t, 0, "noite", 4)
    with night(v.c, 0, .45): sheet(v, T)
    v.wash((0, 0, 0), .55); v.tx("A CRENDICE", 130, v.W / 2, v.H * .42, WHITE, 10, a=t / .3); v.tx("É REAL", 210, v.W / 2, v.H * .58, RED, 12, sc=back((t - .4) / .3))
SC["REAL"] = _real
@S("r1")
def _(v, T, t, d):
    k = "r1"; tc = wt(k, "a", 7.0, 3); tc = next((c["t0"] for c in CAPS if c["k"] == k and norm(c["w"]) == "ciencia"), tc) - .2; tv = wt(k, "vai", 13); L = fl(T, [tv - .4]); sala(v, 960, 960, 1.05 + .008 * t, L, "noite", 4)
    with night(v.c, L, .45): sheet(v, T)
    v.wash((0, 0, 0), .60 * (1 - ease((T - tv + .6) / .5))); 
    if T < tv - .5:
        A = ["MUITA AVÓ BRASILEIRA", "COBRE OS ESPELHOS", "QUANDO TROVEJA."] if T < tc else ["MAS É MITO:", "ESPELHO NÃO", "ATRAI RAIO."]; t0 = SEG[k][0] + 1.4 if T < tc else tc
        for i, l in enumerate(A): v.tx(l, 104, v.W / 2, v.H * .5 - 130 + i * 132, YEL if (i == 0) == (T >= tc) and i == 0 else WHITE, 9, a=(T - t0 - i * .45) / .35, maxw=v.W * .9)
        v.tx("Fontes: O Imparcial (jul/2026), sobre mitos dos raios · USC Folklore Archives (2007), relato de uma avó brasileira", 25, v.W / 2, v.H - 40, (185, 180, 175), 3, "inter", maxw=v.W * .94)
    v.vig(.5)
@S("h1")
def _(v, T, t, d):
    L = fl(t, [.3, 2.6]); sala(v, 960, 930, 1.1 + .04 * t, L, "breu")
    with night(v.c, L, .5): sheet(v, T, facea=.75 * ease((t - 2.4) / 1.0), push=[(800, 900, ease((t - 2.8) / .6), -1), (1120, 900, ease((t - 3.1) / .6), 1)])
    v.wash((0, 0, 0), .30); v.tx("ALGUÉM NA SUA CASA", 104, v.W / 2, 150, WHITE, 10, a=t / .3); v.tx("COBRE O ESPELHO?", 130, v.W / 2, 280, YEL, 11, sc=back((t - .4) / .3))
@S("END")
def _(v, T, t, d):
    v.cam(960, 960, 1.0, free=True); false_face(v, T, t, "evil1", 960, 760, 1.55, evil=1, glow=min(1, t), na=.55 if (t % 3.4) > .12 else .95, blink=False); v.vig(.9, r0=.1, r1=.5, col=(0, 0, 0)); v.wash((0, 0, 0), max(0, 1 - t / .8))
    v.tx("CONTOS SOMBROSOS", 92, v.W / 2, 690, WHITE, 9, a=t / .5); c = v.px(); s = back((t - .6) / .3)
    if s > 0: c.save(); c.translate(v.W / 2, 850); c.scale(s, s); c.rectangle(-310, -62, 620, 124); c.set_source_rgb(.84, .11, .14); c.fill(); c.restore(); v.tx("INSCREVA-SE", 84, v.W / 2, 848, WHITE, 0, sc=s)
    v.tx("Música: Kevin MacLeod (incompetech.com) — CC BY 4.0", 26, v.W / 2, 1000, (205, 205, 205), 3, "inter"); v.tx("história fictícia inspirada em crendice popular · narração e vozes por IA", 26, v.W / 2, 1040, (205, 205, 205), 3, "inter")
# ---------------- cenas extras só dos shorts (tempo local)
@S("a4n")
def _(v, T, t, d):
    L = fl(t, [d * .62]); sala(v, 960, 950, lz(t, d, 1.0, 1.15), L, "noite2")
    with night(v.c, L, .42): sheet(v, T)
    v.vig(.68)
@S("KNOCK")
def _(v, T, t, d):
    k = t > d * .66; q = ((t - d * .66) / .42) % 1 if k and t < d * .66 + 1.26 else 9; sala(v, 900, 980, lz(t, d, 1.0, 1.1), 0, "noite2", p=(900, 980, 1.0), shake=6 * max(0, 1 - q * 4))
    with night(v.c, 0, .42): sheet(v, T, ripple=q * .5 if q < 1 else None)
    with night(v.c, 0, .36): fig(v.c, "voce", "neutro", 640, 1660, 900, T, "knock" if k else "side", bk=True)
    v.vig(.65)
@S("PRINT")
def _(v, T, t, d):
    u = ease((t - .3) / 1.7); v.cam(990, 1130, lz(t, d, 1.35, 1.7), (985, 1100, lz(t, d, 1.45, 1.75))); v.bg("sala", "tarde"); mirror(v, None, "vidro", .35, "frio"); c = v.c
    for (x, y, r, s) in ((905, 1120, -.12, -1), (1050, 1070, .16, 1), (960, 1290, .35, 1)):   # marcas de mão por dentro
        c.push_group(); palm(c, x, y, 1.25, (.90, .97, 1), s, r, backside=True); c.pop_group_to_source(); c.paint_with_alpha(.66)
        for q in range(3): c.move_to(x - 22 + q * 22, y + 34); c.line_to(x - 22 + q * 22, y + 60 + 34 * ((q * .37 + t * .12) % 1)); c.set_source_rgba(.88, .97, 1, .5); c.set_line_width(6); c.stroke()
    yl, yr = 1540 - 520 * u, 1540 - 860 * u   # lençol subindo pela ponta
    c.move_to(560, 200); c.line_to(1420, 200); c.line_to(1420, yr); c.curve_to(1250, yr + 60, 1160, yr + 120, 1060, (yl + yr) / 2 + 10); c.curve_to(930, (yl + yr) / 2 + 80, 760, yl - 30, 560, yl); c.close_path()
    g = cairo.LinearGradient(560, 0, 1420, 0); [g.add_color_stop_rgb(i / 11, *(k * q for q in (.99, .97, .94))) for i, k in enumerate((.70, .88, .76, .93, .82, .95, .74, .90, .80, .94, .78, .86))]; c.set_source(g); c.fill_preserve(); stroke(c, (.2, .18, .18), 7)
    for i in range(9): x = 620 + i * 90; yb = yl + (yr - yl) * (x - 560) / 860; c.move_to(x, 200); c.curve_to(x + 8, 500, x - 8, 700, x + 14, yb - 12); c.set_source_rgba(.28, .25, .28, .28); c.set_line_width(11); c.stroke()
    v.vig(.5)
@S("TOCH")
def _(v, T, t, d):   # gancho: o rosto no pano some e vêm as três batidas
    f = 1 - ease((t - .7) / .7); st = [1.5, 2.3, 3.1]; q = min([t - x for x in st if t >= x] or [9]); n = sum(t >= x for x in st); sala(v, 960, 900, 1.4, 0, "noite2", p=(960, 880, 1.28 + .05 * n + .01 * t), shake=9 * max(0, 1 - q * 5) + 3 * f)
    with night(v.c, 0, .38): sheet(v, T, facea=f, push=[(800, 900, f, -1), (1120, 900, f, 1)], ripple=q * 1.4 if q < .7 else None, shake=max(f * .8, 1 - q * 4, 0))
    v.vig(.7)
@S("DOORUP")
def _(v, T, t, d):
    bedroom(v, T, lz(t, d, 1.9, 2.5), 800, fh=1, e="evil1", evil=.35, glow=.22, a=.20, p=(DX, lz(t, d, 860, 820), lz(t, d, 2.6, 3.5))); v.vig(.72)
@S("EYE")
def _(v, T, t, d):
    sala(v, 960, 960, 1.0, 0, "tarde", 9); s = lz(t, d, 2.5, 4.6); false_face(v, T, t, "seco", 960 - (s - 2.5) * 17, 980, s, evil=.15, glow=.35, na=.2, blink=False); v.vig(.6)
@S("MIRV")
def _(v, T, t, d):
    sala(v, 960, 960, lz(t, d, 1.05, 1.35), .1, "noite2", p=(960, 860, lz(t, d, 1.25, 1.5))); mirror(v, trapped(v, T, ex("serio", "socorro", (t - d * .5) / .5), pose="glass", L=.25), "vidro", .2); v.vig(.65)
@S("WIPE")
def _(v, T, t, d): L = .5 * fl(t, [1.0]); swap(v, T, 0, L, lz(t, d, 1.0, 1.15), 1080, 960, (1100, 960, 1.0)); v.vig(.6)
@S("SWAP")
def _(v, T, t, d):
    e = d * .56; L = fl(t, [e, e + 1.0]); q = t - e
    swap(v, T, 0 if t < e + .08 else 1, L, lz(t, d, 1.0, 1.12), 1080 if t < e + .08 else 1020, 960, (1100 if t < e + .08 else 1070, 960, 1.0), shake=10 * max(0, 1 - q * 2) if q > 0 else 0, evil=.6); v.wash((255, 255, 255), max(0, 1 - abs(q - .08) / .22)); v.vig(.6)
@S("SWAP2")
def _(v, T, t, d):   # dela: presa, do lado de dentro
    v.cam(960, 1000, 1.0); v.bg("sala", "vidrodia", mirror=True); v.wash((0, 20, 40), .35); v.cam(960, 1000, 1.0); L = max(0, 1 - t / .6)
    with tint(v.c, (.05, .16, .24), .3): fig(v.c, "nair", ex("inquieto", "pavor", (t - 2) / 2), 960, 1640, 960, T, "side" if t < d * .6 else "glass", None, (math.sin(t * 2.2), -.1))
    inside(v, T, .8); v.wash((255, 255, 255), L)
@S("OUT")
def _(v, T, t, d):
    s = d * .74; sala(v, 960, 1000, 1.0, 0, "noite2", 4); 
    if t < s: 
        with night(v.c, 0, .28): fig(v.c, "nair", "neutro", 960, 1560 + 200, 1100 + 60 * t, T, "look", None, (0, 1.2), True, tilt=.05, blink=False)
    else: q = t - s; false_face(v, T, t, ex("seco", "evil1", q / .7), 960, 960, 2.0 + .3 * q, evil=.6 * ease(q / .8), glow=.7 * ease(q / .6), na=.34, blink=False)
    v.vig(.65)
@S("COVERV")
def _(v, T, t, d):   # visto de dentro: a falsa cobre o vidro
    v.cam(960, 1000, 1.0); v.bg("sala", "noite2", blur=6); c = v.c
    with night(c, 0, .28): fig(c, "nair", "evil1", 960, 1900, 1330, T, "glass", None, None, True, evil=.5, blink=False); held_cloth(c, 960, lz(t, d * .5, 1650, 1230), T, 360, 800)
    inside(v, T, .8); drape(v, T, ease((t - d * .5) / (d * .42)))
NOCAP = {"TITLE", "REAL", "END", "r1", "h1"} | {k for k, sp, *_ in SEGS if sp == "S"}
def a(k): return SEG[k][0]
def nxt(k): i = KEYS.index(k); return SEGS[i + 1][2] if i + 1 < len(SEGS) else TOTAL
HARD = {"a1", "a10", "b1", "b3b", "b4", "b10", "STORM", "d3", "d5", "REAL", "END", "TITLE"}
def frame(T, W=1920, H=1080):
    i = max([n for n, s in enumerate(SEGS) if T >= s[2]] or [0]); k, sp, a0, b0 = SEGS[i]; n = nxt(k); v = V(T, W, H); SC[k](v, T, T - a0, n - a0)
    if k in HARD: v.wash((0, 0, 0), max(0, 1 - (T - a0) / .22))
    if n - T < .16 and i + 1 < len(SEGS) and SEGS[i + 1][0] in HARD: v.wash((0, 0, 0), 1 - (n - T) / .16)
    if k not in NOCAP: caption(v, CHUNKS, T, LABEL.get(sp, YEL))
    return v
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "sheet":
        st, t0, t1, out = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]; P = len(sys.argv) > 6; WH = (1080, 1920) if P else (1920, 1080); th = (216, 384) if P else (384, 216); nc = 8 if P else 5
        ims = [(t, Image.fromarray(frame(t, *WH).out().copy()).resize(th, Image.BILINEAR)) for t in np.arange(t0, min(t1, TOTAL), st)]; C_ = Image.new("RGB", (th[0] * nc, th[1] * ((len(ims) + nc - 1) // nc)))
        for i, (t, im) in enumerate(ims): ImageDraw.Draw(im).text((4, 2), f"{t:.1f} {[s[0] for s in SEGS if t >= s[2]][-1]}", fill=(255, 255, 0)); C_.paste(im, ((i % nc) * th[0], (i // nc) * th[1]))
        C_.save(out, quality=82)
    elif m == "render":
        k, KK = int(sys.argv[2]), int(sys.argv[3]); n = int(TOTAL * FPS); a0, b0 = n * k // KK, n * (k + 1) // KK
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", f"{D}part{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(a0, b0): p.stdin.write(frame(i / FPS).out().tobytes())
        p.stdin.close(); p.wait(); print("ok", k)
