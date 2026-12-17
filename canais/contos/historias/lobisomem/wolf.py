"""O lobisomem em vetor (cairo): cabeça de frente (boca abrindo, olho amarelo brilhando, rosnado), silhueta uivando, silhueta andando,
braço peludo com garras, pegada, tufo de pelo, só os olhos no escuro, mãos humanas (com/sem arranhão, enfaixada)."""
import math, random, cairo
from chars import ell, st, mix, c
FUR = c(64, 58, 56); FUR_HI = c(118, 110, 104); FUR_DK = c(26, 22, 22); MUZ = c(150, 140, 130)
def spiky(ctx, cx, cy, rx, ry, n, amp, seed, a0=0, a1=2 * math.pi):
    rr = random.Random(seed); pts = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n; r = 1 + (amp * rr.uniform(.6, 1.2) if i % 2 else -amp * .3)
        pts.append((cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r))
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path()
def glow_eye(ctx, x, y, r, a=1.0, ang=0.0, slit=True, open_=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r * 3.2); g.add_color_stop_rgba(0, 1, .9, .3, .75 * a); g.add_color_stop_rgba(1, 1, .6, 0, 0); ctx.set_source(g); ctx.arc(x, y, r * 3.2, 0, 6.3); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(1, max(.05, open_))
    ctx.move_to(-r * 1.3, 0); ctx.curve_to(-r * .5, -r * 1.0, r * .6, -r * 1.0, r * 1.3, r * .1); ctx.curve_to(r * .5, r * .8, -r * .5, r * .8, -r * 1.3, 0); ctx.close_path()
    g = cairo.RadialGradient(0, 0, 1, 0, 0, r * 1.3); g.add_color_stop_rgba(0, 1, 1, .7, a); g.add_color_stop_rgba(.6, 1, .78, .1, a); g.add_color_stop_rgba(1, .8, .4, 0, a); ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(.1, .04, .02, a); ctx.set_line_width(r * .18); ctx.stroke()
    if slit: ell(ctx, 0, 0, r * .16, r * .72); ctx.set_source_rgba(.02, 0, 0, a); ctx.fill()
    ctx.restore()
def head(ctx, x, y, s, mouth=0.3, glow=1.0, t=0.0, snarl=0.5, blink=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); br = math.sin(t * 2.2) * 3
    rr0 = random.Random(3); ctx.move_to(-330, 520); ctx.line_to(-300, 250)
    for i in range(1, 30):
        a = math.pi + math.pi * i / 30; r = 1 + (.15 * rr0.uniform(.5, 1.2) if i % 2 else 0); ctx.line_to(math.cos(a) * 300 * r, 250 + br + math.sin(a) * 170 * r)
    ctx.line_to(300, 250); ctx.line_to(330, 520); ctx.close_path()   # ombros
    ctx.set_source_rgb(*FUR_DK); ctx.fill()
    for sx in (-1, 1):   # orelhas
        ctx.move_to(sx * 50, -110); ctx.line_to(sx * 128, -260 - 6 * math.sin(t * 3 + sx)); ctx.line_to(sx * 150, -60); ctx.close_path(); ctx.set_source_rgb(*FUR); ctx.fill_preserve(); st(ctx, FUR_DK, 5)
        ctx.move_to(sx * 72, -110); ctx.line_to(sx * 124, -220); ctx.line_to(sx * 132, -84); ctx.close_path(); ctx.set_source_rgb(.32, .16, .16); ctx.fill()
    spiky(ctx, 0, 0, 165, 150, 46, .12, 7); g = cairo.RadialGradient(-30, -40, 10, 0, 0, 190); g.add_color_stop_rgb(0, *FUR_HI); g.add_color_stop_rgb(.55, *FUR); g.add_color_stop_rgb(1, *FUR_DK)
    ctx.set_source(g); ctx.fill_preserve(); st(ctx, FUR_DK, 5)
    for sx in (-1, 1):   # bochechas peludas
        spiky(ctx, sx * 120, 70, 70, 80, 14, .25, 11 + sx, -1.2 if sx > 0 else 1.9, 1.9 if sx > 0 else 5.0); ctx.set_source_rgb(*mix(FUR, FUR_HI, .3)); ctx.fill()
    mo = max(0, mouth); jaw = 40 + mo * 120
    # focinho
    ctx.move_to(-70, -10); ctx.curve_to(-80, 60, -70, 110, -48, 130); ctx.line_to(48, 130); ctx.curve_to(70, 110, 80, 60, 70, -10); ctx.curve_to(30, -30, -30, -30, -70, -10); ctx.close_path()
    g = cairo.LinearGradient(0, -20, 0, 130); g.add_color_stop_rgb(0, *FUR); g.add_color_stop_rgb(1, *MUZ); ctx.set_source(g); ctx.fill_preserve(); st(ctx, FUR_DK, 4)
    for k in range(-2, 3): ctx.move_to(k * 14, 20 - snarl * 10); ctx.curve_to(k * 16, 40, k * 18, 60, k * 20, 80); ctx.set_source_rgba(*FUR_DK, .5 * snarl); ctx.set_line_width(3); ctx.stroke()  # rugas do rosnado
    # boca
    ctx.move_to(-56, 120); ctx.curve_to(-50, 120 + jaw, 50, 120 + jaw, 56, 120); ctx.close_path(); ctx.set_source_rgb(.22, .02, .04); ctx.fill_preserve(); st(ctx, FUR_DK, 4)
    if mo > .05:
        ell(ctx, 0, 120 + jaw * .7, 34, jaw * .22); ctx.set_source_rgb(.55, .12, .16); ctx.fill()
    for (y0, sg, L) in ((120, 1, 26 + mo * 30), (120 + jaw * .92, -1, 18 + mo * 22)):
        for i in range(8):
            tx = -48 + i * 13.7; Lk = L * (1.6 if i in (0, 7) else 1.0) * (.6 if 2 < i < 5 else 1)
            ctx.move_to(tx - 6, y0); ctx.line_to(tx + 6, y0); ctx.line_to(tx + (1 if i < 4 else -1) * 2, y0 + sg * Lk); ctx.close_path(); ctx.set_source_rgb(.93, .88, .72); ctx.fill_preserve(); st(ctx, (.3, .22, .12), 1.5)
    if mo > .3:
        for k, dx in enumerate((-30, 22)): ctx.move_to(dx, 120 + jaw * .9); ctx.line_to(dx + 2, 120 + jaw + 30 + 10 * math.sin(t * 3 + k)); ctx.set_source_rgba(.85, .85, .9, .6); ctx.set_line_width(3); ctx.stroke()
    ell(ctx, 0, 10 - snarl * 6, 34, 22); ctx.set_source_rgb(.06, .05, .05); ctx.fill(); ell(ctx, -10, 4 - snarl * 6, 9, 5); ctx.set_source_rgba(1, 1, 1, .35); ctx.fill()   # nariz
    for sx in (-1, 1):   # sobrancelhas + olhos
        ctx.move_to(sx * 30, -60); ctx.line_to(sx * 128, -96); ctx.line_to(sx * 120, -70); ctx.line_to(sx * 36, -42); ctx.close_path(); ctx.set_source_rgb(*FUR_DK); ctx.fill()
        glow_eye(ctx, sx * 74, -44, 22, glow, sx * .25, True, blink)
    ctx.restore()
def eyes(ctx, x, y, s, a=1.0, open_=1.0):
    for sx in (-1, 1): glow_eye(ctx, x + sx * 52 * s, y, 18 * s, a, sx * .25, True, open_)
def howl(ctx, x, y, s, col=(0.02, 0.02, 0.04), t=0.0):
    """silhueta sentada uivando pra lua (focinho pra cima, virada pra esquerda); (x,y) = chão"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.set_source_rgb(*col)
    spiky(ctx, 60, -120, 120, 150, 30, .06, 1); ctx.fill()                     # corpo
    ell(ctx, 130, -30, 100, 70); ctx.fill()                                     # coxa
    ctx.move_to(170, -20); ctx.curve_to(260, 0, 300, -40, 330, -10); ctx.curve_to(300, 10, 250, 30, 170, 20); ctx.close_path(); ctx.fill()   # rabo
    for dx in (-10, 30): ctx.rectangle(dx - 16, -120, 32, 120); ctx.fill(); ell(ctx, dx - 6, 0, 26, 10); ctx.fill()   # patas da frente
    ctx.move_to(-20, -200); ctx.line_to(-60, -300); ctx.line_to(10, -330); ctx.line_to(90, -230); ctx.close_path(); ctx.fill()   # pescoço
    ctx.save(); ctx.translate(-20, -330); ctx.rotate(1.05); ell(ctx, 0, 0, 60, 50); ctx.fill()
    ctx.move_to(-30, -34); ctx.line_to(-165, -14); ctx.line_to(-170, -2); ctx.line_to(-40, 4); ctx.close_path(); ctx.fill()     # focinho (mandíbula de cima)
    ctx.move_to(-30, 14); ctx.line_to(-140, 22); ctx.line_to(-136, 36); ctx.line_to(-20, 44); ctx.close_path(); ctx.fill()      # mandíbula de baixo (boca aberta)
    for ex_, ey_ in ((14, -44), (40, -30)):
        ctx.move_to(ex_ - 18, ey_ + 8); ctx.line_to(ex_ + 18, ey_ - 62); ctx.line_to(ex_ + 22, ey_ + 10); ctx.close_path(); ctx.fill()   # orelhas
    ctx.restore()
def walker(ctx, x, y, s, phase=0.0, col=(0.02, 0.02, 0.04)):
    """silhueta grande andando curvada, de perfil pra direita"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -360); ctx.curve_to(-20, -420, 60, -420, 90, -380); ctx.line_to(170, -360); ctx.line_to(160, -335); ctx.line_to(95, -330); ctx.curve_to(80, -300, 70, -280, 80, -250)
    ctx.curve_to(90, -150, 60, -60, 30, 0); ctx.line_to(-60, 0); ctx.curve_to(-110, -100, -120, -250, -60, -360); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill()
    for sx in (-1, 1):   # pernas e braço
        a = math.sin(phase * 6.28) * .5 * sx
        ctx.save(); ctx.translate(-10, -10); ctx.rotate(a); ctx.move_to(-22, 0); ctx.line_to(22, 0); ctx.line_to(34, 200); ctx.line_to(70, 220); ctx.line_to(-10, 220); ctx.close_path(); ctx.fill(); ctx.restore()
        ctx.save(); ctx.translate(30, -280); ctx.rotate(-a * .8 + .3); ctx.move_to(-18, 0); ctx.line_to(18, 0); ctx.line_to(12, 260); ctx.line_to(40, 300); ctx.line_to(0, 300); ctx.line_to(-12, 260); ctx.close_path(); ctx.fill(); ctx.restore()
    ctx.move_to(130, -372); ctx.line_to(150, -430); ctx.line_to(110, -380); ctx.close_path(); ctx.fill()
    ctx.restore()
def arm(ctx, x0, y0, x1, y1, s=1.0, grab=0.0, t=0.0, wound=0.0):
    """braço peludo saindo de (x0,y0) até a mão em (x1,y1), garras pretas; grab 0..1 fecha os dedos"""
    ang = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0); rr = random.Random(2)
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(ang)
    ctx.move_to(0, -55 * s)
    for i in range(1, 22):
        u = i / 21; ctx.line_to(L * u, (-55 + 10 * u) * s - rr.uniform(0, 16) * s)
    ctx.line_to(L, 45 * s)
    for i in range(21, 0, -1):
        u = i / 21; ctx.line_to(L * u, (55 - 10 * u) * s + rr.uniform(0, 16) * s)
    ctx.close_path(); g = cairo.LinearGradient(0, -60 * s, 0, 60 * s); g.add_color_stop_rgb(0, *FUR_HI); g.add_color_stop_rgb(.5, *FUR); g.add_color_stop_rgb(1, *FUR_DK); ctx.set_source(g); ctx.fill()
    ctx.translate(L, 0); ell(ctx, 10 * s, 0, 62 * s, 56 * s); ctx.set_source_rgb(*FUR); ctx.fill()
    for i, a in enumerate((-.75, -.25, .25, .75)):   # dedos
        bend = grab * 1.1 + .15 * math.sin(t * 5 + i)
        ctx.save(); ctx.translate(40 * s, a * 60 * s); ctx.rotate(a * .5)
        ctx.move_to(0, -13 * s); ctx.line_to(60 * s, -10 * s); ctx.rotate(bend * .6); ctx.line_to(60 * s, 10 * s); ctx.line_to(0, 13 * s); ctx.close_path(); ctx.set_source_rgb(*FUR); ctx.fill()
        ctx.translate(58 * s, 0); ctx.rotate(bend * .7)
        ctx.move_to(0, -11 * s); ctx.curve_to(34 * s, -10 * s, 58 * s, 4 * s, 66 * s, 22 * s); ctx.curve_to(44 * s, 12 * s, 22 * s, 10 * s, 0, 11 * s); ctx.close_path()
        ctx.set_source_rgb(.05, .04, .04); ctx.fill(); ctx.restore()
    if wound > 0:
        ctx.move_to(-20 * s, -40 * s); ctx.line_to(30 * s, 30 * s); ctx.set_source_rgba(.55, .05, .06, wound); ctx.set_line_width(9 * s); ctx.stroke()
    ctx.restore()
def paw_print(ctx, x, y, s=1.0, a=1.0, rot=0.0, col=(0.18, 0.11, 0.07)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-46, 20); ctx.curve_to(-50, -30, 50, -30, 46, 20); ctx.curve_to(40, 56, -40, 56, -46, 20); ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill()
    for i, (dx, dy) in enumerate(((-56, -46), (-20, -78), (20, -78), (56, -46))):
        ell(ctx, dx, dy, 15, 20); ctx.set_source_rgba(*col, a); ctx.fill()
        ctx.move_to(dx - 5, dy - 16); ctx.line_to(dx + dx * .12, dy - 52); ctx.line_to(dx + 5, dy - 16); ctx.close_path(); ctx.set_source_rgba(.05, .03, .02, a); ctx.fill()
    ctx.restore()
def tuft(ctx, x, y, s=1.0, a=1.0, t=0.0):
    rr = random.Random(9)
    for _ in range(60):
        ang = rr.uniform(-2.8, -.3); L = rr.uniform(30, 90) * s; x0 = x + rr.uniform(-20, 20) * s; y0 = y + rr.uniform(-6, 6) * s
        ctx.move_to(x0, y0); ctx.curve_to(x0 + math.cos(ang) * L * .5 + 4 * math.sin(t * 2), y0 + math.sin(ang) * L * .5, x0 + math.cos(ang) * L, y0 + math.sin(ang) * L, x0 + math.cos(ang) * L * 1.05, y0 + math.sin(ang) * L * 1.05)
        g = rr.uniform(.35, .7); ctx.set_source_rgba(g, g * .97, g * .95, a); ctx.set_line_width(rr.uniform(1.5, 3.5) * s); ctx.stroke()
def human_hand(ctx, x, y, s=1.0, flip=False, skin=c(176, 118, 80), scratches=0.0, bandage=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s); sh = mix(skin, (0, 0, 0), .35)
    ctx.move_to(-70, 200); ctx.line_to(-80, 40); ctx.curve_to(-82, -10, 80, -10, 80, 40); ctx.line_to(70, 200); ctx.close_path(); ctx.set_source_rgb(*skin); ctx.fill_preserve(); st(ctx, sh, 4)
    for i, (dx, L) in enumerate(((-60, 120), (-22, 150), (16, 145), (52, 115))):
        ctx.move_to(dx - 16, 20); ctx.line_to(dx - 15, -L + 16); ctx.curve_to(dx - 15, -L - 6, dx + 15, -L - 6, dx + 15, -L + 16); ctx.line_to(dx + 16, 20); ctx.close_path()
        ctx.set_source_rgb(*skin); ctx.fill_preserve(); st(ctx, sh, 4)
    ctx.move_to(80, 70); ctx.curve_to(130, 40, 150, -10, 140, -40); ctx.curve_to(120, -50, 100, -10, 76, 20); ctx.set_source_rgb(*skin); ctx.fill_preserve(); st(ctx, sh, 4)
    if scratches > 0:
        for k in range(3): ctx.move_to(-50 + k * 25, 60); ctx.line_to(-10 + k * 25, 160); ctx.set_source_rgba(.6, .08, .08, scratches); ctx.set_line_width(5); ctx.stroke()
    if bandage > 0:
        ctx.rectangle(-84, 50, 168, 110); ctx.set_source_rgba(.95, .94, .9, bandage); ctx.fill()
        for k in range(5): ctx.move_to(-84, 56 + k * 22); ctx.line_to(84, 66 + k * 22); ctx.set_source_rgba(.6, .58, .55, bandage); ctx.set_line_width(2); ctx.stroke()
        ell(ctx, 10, 100, 26, 12); ctx.set_source_rgba(.55, .12, .1, .35 * bandage); ctx.fill()
    ctx.restore()
