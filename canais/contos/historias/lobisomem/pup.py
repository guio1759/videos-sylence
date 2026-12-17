"""Bonecos vetoriais (cairo) do CADERNO DA VÓ — sempre os mesmos personagens, animados por parâmetros.
Coordenadas em px de um quadro 1080x1920. Contorno preto grosso, cores chapadas (estilo webcomic)."""
import math, cairo

INK = (0.07, 0.06, 0.08)
def rgb(c): return tuple(v / 255 for v in c)
def lerp(a, b, u): return a + (b - a) * u
def lerpc(a, b, u): return tuple(lerp(x, y, u) for x, y in zip(a, b))

def fs(ctx, fill, lw=7, stroke=INK, alpha=1.0):
    if fill is not None:
        ctx.set_source_rgba(*rgb(fill), alpha) if max(fill) > 1 else ctx.set_source_rgba(*fill, alpha)
        if lw: ctx.fill_preserve()
        else: ctx.fill(); return
    if lw:
        ctx.set_source_rgb(*stroke); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    else: ctx.new_path()

def ell(ctx, x, y, rx, ry, rot=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(max(rx, 0.01), max(ry, 0.01)); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
def rr(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2); ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
def poly(ctx, pts):
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path()
def line(ctx, pts, col, lw):
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]
    ctx.set_source_rgb(*rgb(col) if max(col) > 1 else col); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
def limb(ctx, pts, col, w):
    """braço/perna: contorno preto grosso + miolo colorido"""
    line(ctx, pts, INK, w + 12); line(ctx, pts, col, w)

# ---------------- boca (formas do Rhubarb) ----------------
MOUTH = {"A": (0.0, 0.55), "B": (0.25, 0.6), "C": (0.5, 0.6), "D": (0.8, 0.75), "E": (0.45, 0.45), "F": (0.3, 0.35),
         "G": (0.25, 0.55), "H": (0.45, 0.55), "X": (0.0, 0.5)}
def mouth(ctx, x, y, R, shape="X", smile=0.6, fear=0.0, grin=0.0, lip=(0.75, 0.2, 0.25)):
    op, wd = MOUTH.get(shape, (0, 0.5))
    if grin > 0.05:  # sorriso monstro: largo, cheio de dente
        w = R * (0.5 + 0.42 * grin); h = R * (0.22 + 0.3 * grin + 0.2 * op)
        ctx.move_to(x - w, y - h * 0.15); ctx.curve_to(x - w * 0.6, y + h * 1.2, x + w * 0.6, y + h * 1.2, x + w, y - h * 0.15)
        ctx.curve_to(x + w * 0.5, y + h * 0.1, x - w * 0.5, y + h * 0.1, x - w, y - h * 0.15); ctx.close_path(); fs(ctx, (0.12, 0.0, 0.02), 6)
        n = int(9 + 6 * grin)
        for row, (yy, sgn) in enumerate(((y - h * 0.05, 1), (y + h * 0.72, -1))):
            for i in range(n):
                tx = x - w * 0.85 + (2 * w * 0.85) * (i + 0.5) / n; tw = w * 0.85 / n
                k = 1 - abs((i + 0.5) / n - 0.5) * 1.3
                th = h * 0.42 * max(0.3, k) * (1.0 if row == 0 else 0.8)
                poly(ctx, [(tx - tw, yy), (tx + tw, yy), (tx, yy + sgn * th)]); fs(ctx, (0.97, 0.95, 0.85), 2.5)
        return
    w = R * wd * (1 - 0.2 * fear)
    if op < 0.08:
        cv = R * 0.18 * (smile - fear)
        ctx.move_to(x - w * 0.6, y); ctx.curve_to(x - w * 0.2, y + cv, x + w * 0.2, y + cv, x + w * 0.6, y); fs(ctx, None, 6)
        return
    h = R * 0.42 * op + R * 0.05
    ell(ctx, x, y + h * 0.3, w * 0.6, h); fs(ctx, (0.3, 0.05, 0.08), 6)
    ctx.save(); ell(ctx, x, y + h * 0.3, w * 0.6, h); ctx.clip()
    rr(ctx, x - w * 0.5, y + h * 0.3 - h - 2, w, h * 0.45, 6); fs(ctx, (1, 1, 1), 0)
    ell(ctx, x, y + h * 1.1, w * 0.35, h * 0.45); fs(ctx, (0.85, 0.35, 0.4), 0)
    ctx.restore(); ell(ctx, x, y + h * 0.3, w * 0.6, h); fs(ctx, None, 6)

def eyes(ctx, x, y, R, look=(0, 0), blink=0.0, fear=0.0, monster=0.0, gap=0.42, size=0.26, brow=0.0, lashes=False):
    for sx in (-1, 1):
        ex = x + sx * R * gap; ew = R * size * (1 + 0.35 * fear); eh = ew * 1.15 * (1 - blink)
        if eh < 2:
            ctx.move_to(ex - ew, y); ctx.line_to(ex + ew, y); fs(ctx, None, 6); continue
        white = lerpc((1, 1, 1), (0.02, 0.02, 0.03), monster)
        ell(ctx, ex, y, ew, eh); fs(ctx, white, 6)
        pr = ew * (0.48 - 0.25 * fear) * (1 - 0.45 * monster)
        px = ex + look[0] * ew * 0.4; py = y + look[1] * eh * 0.4
        if monster > 0.3:
            ctx.save(); grad = cairo.RadialGradient(px, py, 0, px, py, pr * 4.5)
            grad.add_color_stop_rgba(0, 1, 0.1, 0.05, 0.9 * monster); grad.add_color_stop_rgba(1, 1, 0, 0, 0)
            ctx.set_source(grad); ell(ctx, px, py, pr * 4.5, pr * 4.5); ctx.fill(); ctx.restore()
            ell(ctx, px, py, pr * 0.7, pr * 0.7); fs(ctx, (1, 0.85, 0.75), 0)
        else:
            ell(ctx, px, py, pr, pr); fs(ctx, INK, 0)
            ell(ctx, px - pr * 0.35, py - pr * 0.35, pr * 0.3, pr * 0.3); fs(ctx, (1, 1, 1), 0)
        if lashes and monster < 0.5:
            for k in range(3):
                a = -math.pi / 2 + sx * (0.5 + 0.35 * k)
                line(ctx, [(ex + math.cos(a) * ew, y + math.sin(a) * eh), (ex + math.cos(a) * ew * 1.35, y + math.sin(a) * eh * 1.35)], INK, 4)
        by = y - eh - R * 0.12; ang = brow * sx
        line(ctx, [(ex - ew * 0.9, by + ang * R * 0.12), (ex + ew * 0.9, by - ang * R * 0.12)], INK, 9)

# ---------------- chinelo ----------------
def chinelo(ctx, x, y, L, rot=0.0, flip=0.0, col=(40, 110, 220)):
    """flip 0 = normal (tiras), 1 = virado (sola pra cima). Visto de cima."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    sy = abs(math.cos(flip * math.pi)); sy = max(sy, 0.08)
    ctx.scale(1, sy)
    up = flip > 0.5
    ctx.move_to(0, -L * 0.5); ctx.curve_to(L * 0.26, -L * 0.5, L * 0.22, L * 0.05, L * 0.18, L * 0.2)
    ctx.curve_to(L * 0.16, L * 0.45, -L * 0.16, L * 0.45, -L * 0.18, L * 0.2); ctx.curve_to(-L * 0.22, L * 0.05, -L * 0.26, -L * 0.5, 0, -L * 0.5); ctx.close_path()
    fs(ctx, (30, 70, 160) if up else (245, 245, 240), 6)
    if up:
        for k in range(6):
            yy = -L * 0.35 + k * L * 0.12; line(ctx, [(-L * 0.12, yy), (L * 0.12, yy + L * 0.04)], (90, 140, 230), 5)
    else:
        ctx.move_to(-L * 0.2, L * 0.05); ctx.curve_to(-L * 0.1, -L * 0.15, 0, -L * 0.3, 0, -L * 0.32); ctx.curve_to(0, -L * 0.3, L * 0.1, -L * 0.15, L * 0.2, L * 0.05)
        ctx.set_source_rgb(*rgb(col)); ctx.set_line_width(L * 0.09); ctx.stroke()
    ctx.restore()

# ---------------- MÃE (Dona Rose) ----------------
SKIN = (238, 186, 145); DRESS = (128, 52, 140); HAIR = (88, 52, 32)
def mae(ctx, x, y, s=1.0, t=0.0, mouth_shape="X", monster=0.0, look=(0, 0), blink=0.0, brow=0.0, arm_up=0.0, hold_chinelo=False,
        mirror=False, chinelo_virado=False, pajama=False, glass=False, body=True, smile=0.6, fear=0.0, stretch=0.0, tilt=0.0, mole=9, tears=0.0, kiss=False):
    """(x, y) = pés. s=1 → ~700 px de altura."""
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if mirror else s, s)
    br = math.sin(t * 2.2) * 4
    skin = lerpc(rgb(SKIN), (0.58, 0.68, 0.6), monster)
    dress = rgb((70, 90, 150)) if pajama else rgb(DRESS)
    neck = 60 * stretch
    if body:
        # pernas + chinelos
        for sx in (-1, 1):
            limb(ctx, [(sx * 42, -150), (sx * 46, -18)], skin, 30)
            if chinelo_virado: chinelo(ctx, sx * 50, -6, 70, math.pi / 2 * sx * 0.15 + math.pi / 2, 1.0)
            else:
                ell(ctx, sx * 50, -10, 30, 14); fs(ctx, skin, 6)
                ctx.move_to(sx * 36, -12); ctx.line_to(sx * 50, -24); ctx.line_to(sx * 64, -12); ctx.set_source_rgb(*rgb((40, 110, 220))); ctx.set_line_width(7); ctx.stroke()
        # vestido
        ctx.move_to(-95, -440 + br); ctx.curve_to(-150, -350, -170, -220, -150, -140); ctx.line_to(150, -140)
        ctx.curve_to(170, -220, 150, -350, 95, -440 + br); ctx.curve_to(50, -470 + br, -50, -470 + br, -95, -440 + br); ctx.close_path(); fs(ctx, dress, 7)
        if not pajama:
            for (fx, fy) in ((-90, -380), (-40, -300), (60, -360), (100, -250), (-110, -220), (10, -200), (-20, -410), (80, -180), (-60, -170)):
                for k in range(5):
                    a = k * 2 * math.pi / 5 + 0.3; ell(ctx, fx + math.cos(a) * 9, fy + br * 0.5 + math.sin(a) * 9, 7, 7); fs(ctx, (232, 130, 190), 0)
                ell(ctx, fx, fy + br * 0.5, 5, 5); fs(ctx, (250, 210, 80), 0)
        else:
            for k in range(5): line(ctx, [(-40 + k * 20, -430 + k * 50), (-40 + k * 20, -420 + k * 50)], (240, 240, 255), 4)
        # braços
        arm_len = 170 + 90 * monster
        for sx in (-1, 1):
            up = arm_up if sx == 1 else 0.0
            a0 = math.radians(100 if sx == 1 else 80) if up == 0 else math.radians(lerp(100, -60, up))
            sx0, sy0 = sx * 100, -420 + br
            if sx == 1:
                ex, ey = sx0 + math.cos(a0) * arm_len * 0.55 + 30 * (1 - up), sy0 + math.sin(a0) * arm_len * 0.55
                hx, hy = ex + math.cos(a0 - 0.6 * up) * arm_len * 0.5, ey + math.sin(a0 - 0.6 * up) * arm_len * 0.5
            else:
                ex, ey = sx0 - 40, sy0 + arm_len * 0.5; hx, hy = sx0 - 48 - (20 if glass else 0), sy0 + arm_len * (0.95 - (0.4 if glass else 0))
            limb(ctx, [(sx0, sy0), (ex, ey), (hx, hy)], skin, 34)
            ell(ctx, hx, hy, 24, 24); fs(ctx, skin, 6)
            if monster > 0.3:
                for k in range(4): line(ctx, [(hx - 15 + k * 10, hy + 15), (hx - 18 + k * 12, hy + 15 + 30 * monster)], (0.15, 0.12, 0.1), 5)
            if sx == 1 and hold_chinelo: chinelo(ctx, hx + 10, hy - 40, 95, 0.3 + 0.4 * up, 0.0)
            if sx == -1 and glass:
                rr(ctx, hx - 22, hy - 60, 44, 70, 8); fs(ctx, (0.75, 0.88, 1.0), 6, alpha=0.85)
        # pescoço
        limb(ctx, [(0, -450 + br), (0, -500 - neck + br)], skin, 46)
    # cabeça
    hy = -560 - neck + br; R = 95
    ctx.save(); ctx.translate(0, hy + 60); ctx.rotate(tilt); ctx.translate(0, -hy - 60)
    for (cx_, cy_, r_) in ((0, hy - 118, 62), (-45, hy - 98, 36), (45, hy - 98, 36)):  # coque
        ell(ctx, cx_, cy_, r_, r_); fs(ctx, rgb(HAIR), 6)
    for sx in (-1, 1):  # brincos
        ell(ctx, sx * 96, hy + 28, 16, 18); fs(ctx, None, 0); ctx.set_source_rgb(0.95, 0.75, 0.2); ctx.set_line_width(7); ell(ctx, sx * 96, hy + 28, 16, 18); ctx.stroke()
    ell(ctx, 0, hy, R, R * 1.05); fs(ctx, skin, 7)
    for k in range(9):  # cachos na testa
        a = math.pi + 0.25 + k * (math.pi - 0.5) / 8; ell(ctx, math.cos(a) * R * 0.98, hy + math.sin(a) * R * 1.0 - 6, 19, 17); fs(ctx, rgb(HAIR), 5)
    ell(ctx, -R * 0.55, hy + R * 0.3, 20, 13); fs(ctx, (0.95, 0.5, 0.5), 0, alpha=0.55 * (1 - monster))
    ell(ctx, R * 0.55, hy + R * 0.3, 20, 13); fs(ctx, (0.95, 0.5, 0.5), 0, alpha=0.55 * (1 - monster))
    ell(ctx, R * 0.52, hy + R * 0.42, mole, mole); fs(ctx, (0.3, 0.14, 0.08), 3)  # PINTA (lado direito de quem olha; espelhada na impostora)
    if monster > 0.3:
        for sx in (-1, 1):
            ell(ctx, sx * R * 0.42, hy + R * 0.16, R * 0.3, R * 0.14); fs(ctx, (0.15, 0.1, 0.12), 0, alpha=0.6 * monster)
        if monster > 0.6:
            for sx in (-1, 1):
                line(ctx, [(sx * R * 0.6, hy + R * 0.3), (sx * R * 0.75, hy + R * 0.55), (sx * R * 0.68, hy + R * 0.75)], (0.35, 0.1, 0.2), 3)
    eyes(ctx, 0, hy - R * 0.08, R, look, blink, fear, monster, brow=brow, lashes=True)
    if tears > 0:
        for sx in (-1, 1):
            yy = hy + R * 0.12 + (tears * 60 % 50)
            ell(ctx, sx * R * 0.42, yy, 8, 12); fs(ctx, (0.6, 0.85, 1), 3)
    ctx.move_to(-8, hy + R * 0.15); ctx.curve_to(0, hy + R * 0.28, 8, hy + R * 0.28, 12, hy + R * 0.2); fs(ctx, None, 5)
    if kiss: ell(ctx, 0, hy + R * 0.5, R * 0.12, R * 0.1); fs(ctx, (0.75, 0.2, 0.25), 5)
    else: mouth(ctx, 0, hy + R * 0.5, R, mouth_shape, smile, fear, grin=monster)
    ctx.restore()
    ctx.restore()

# ---------------- VOCÊ (protagonista) ----------------
KSKIN = (250, 232, 214); HOOD = (245, 130, 40)
def kid(ctx, x, y, s=1.0, t=0.0, look=(0, 0), fear=0.0, blink=0.0, mouth_shape="X", sweat=0.0, arms="down", shake=0.0, body=True, smile=0.3, older=False, tears=0.0):
    """(x, y) = centro da cabeça."""
    ctx.save(); ctx.translate(x + math.sin(t * 70) * shake, y); ctx.scale(s, s)
    R = 80
    if body:
        col = rgb((235, 235, 240)) if older else rgb(HOOD)
        ctx.move_to(-85, 75); ctx.curve_to(-120, 140, -125, 260, -110, 330); ctx.line_to(110, 330); ctx.curve_to(125, 260, 120, 140, 85, 75); ctx.close_path(); fs(ctx, col, 7)
        if older:
            poly(ctx, [(-12, 80), (12, 80), (8, 200), (0, 215), (-8, 200)]); fs(ctx, (40, 40, 60), 5)
        else:
            ctx.move_to(-40, 80); ctx.curve_to(-30, 120, 30, 120, 40, 80); fs(ctx, None, 6)
        if arms == "up":   # mãos no rosto/cobertor
            for sx in (-1, 1): limb(ctx, [(sx * 95, 120), (sx * 120, 60), (sx * 70, 30)], col, 36); ell(ctx, sx * 66, 28, 22, 22); fs(ctx, rgb(KSKIN), 6)
        elif arms == "reach":
            limb(ctx, [(95, 120), (190, 160), (260, 200)], col, 36); ell(ctx, 268, 206, 22, 22); fs(ctx, rgb(KSKIN), 6)
            limb(ctx, [(-95, 120), (-120, 230)], col, 36)
        else:
            for sx in (-1, 1): limb(ctx, [(sx * 95, 120), (sx * 118, 230), (sx * 112, 300)], col, 36); ell(ctx, sx * 112, 304, 22, 22); fs(ctx, rgb(KSKIN), 6)
    ell(ctx, 0, 0, R, R * 1.02); fs(ctx, rgb(KSKIN), 7)
    # cabelo espetado
    pts = [(-R * 1.0, -R * 0.15)]
    for k in range(9):
        a = math.pi + k * math.pi / 8; r = R * (1.28 if k % 2 else 1.02)
        pts.append((math.cos(a) * r, math.sin(a) * r * 0.95 - R * 0.12))
    pts.append((R * 1.0, -R * 0.15)); pts.append((R * 0.6, -R * 0.42)); pts.append((-R * 0.6, -R * 0.42))
    poly(ctx, pts); fs(ctx, (0.1, 0.1, 0.12), 5)
    eyes(ctx, 0, R * 0.08, R, look, blink, fear, 0, gap=0.38, size=0.3, brow=-0.6 * fear)
    mouth(ctx, 0, R * 0.55, R * 0.9, mouth_shape, smile, fear)
    if tears > 0:
        for sx in (-1, 1): ell(ctx, sx * R * 0.38, R * 0.35 + (t * 50 % 40), 7, 11); fs(ctx, (0.6, 0.85, 1), 3)
    if sweat > 0:
        for k, (sx, sy) in enumerate(((R * 1.05, -R * 0.3), (R * 1.15, R * 0.15))):
            yy = sy + ((t * 60 + k * 30) % 40) * sweat
            ctx.move_to(sx, yy - 22); ctx.curve_to(sx + 14, yy, sx + 10, yy + 12, sx, yy + 12); ctx.curve_to(sx - 10, yy + 12, sx - 14, yy, sx, yy - 22); fs(ctx, (0.6, 0.85, 1), 4)
    ctx.restore()

# ---------------- VÓ CIDA ----------------
def vo(ctx, x, y, s=1.0, t=0.0, mouth_shape="X", blink=0.0, look=(0, 0.6), write=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); R = 78; br = math.sin(t * 1.8) * 3
    ctx.move_to(-90, 90 + br); ctx.curve_to(-130, 160, -135, 260, -120, 320); ctx.line_to(120, 320); ctx.curve_to(135, 260, 130, 160, 90, 90 + br); ctx.close_path(); fs(ctx, (60, 90, 160), 7)
    for k in range(4): ell(ctx, 0, 140 + k * 45, 6, 6); fs(ctx, (0.95, 0.95, 0.9), 3)
    hx = 150 + math.sin(t * 9) * 18 * write; hy = 250 + math.cos(t * 13) * 6 * write
    limb(ctx, [(90, 130), (150, 200), (hx, hy)], (60, 90, 160), 34); ell(ctx, hx, hy, 20, 20); fs(ctx, rgb(SKIN), 6)
    line(ctx, [(hx + 5, hy - 10), (hx + 30, hy - 60)], (40, 40, 120), 7)
    ell(ctx, 0, -R * 1.05, 44, 40); fs(ctx, (0.93, 0.93, 0.95), 6)
    ell(ctx, 0, 0, R, R * 1.02); fs(ctx, rgb(SKIN), 7)
    ctx.move_to(-R, -R * 0.1); ctx.curve_to(-R * 0.9, -R * 1.1, R * 0.9, -R * 1.1, R, -R * 0.1); ctx.curve_to(R * 0.5, -R * 0.6, -R * 0.5, -R * 0.6, -R, -R * 0.1); fs(ctx, (0.93, 0.93, 0.95), 6)
    eyes(ctx, 0, R * 0.05, R, look, blink, 0, 0, gap=0.4, size=0.17)
    for sx in (-1, 1):
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ell(ctx, sx * R * 0.4, R * 0.05, R * 0.27, R * 0.27); ctx.stroke()
    line(ctx, [(-R * 0.13, R * 0.05), (R * 0.13, R * 0.05)], INK, 5)
    for sx in (-1, 1): line(ctx, [(sx * R * 0.25, R * 0.45), (sx * R * 0.45, R * 0.4)], (0.6, 0.4, 0.3), 3)
    mouth(ctx, 0, R * 0.58, R * 0.8, mouth_shape, 0.2, 0)
    ctx.restore()

# ---------------- CARAMELO ----------------
def caramelo(ctx, x, y, s=1.0, t=0.0, growl=0.0, wag=0.0, look=1):
    ctx.save(); ctx.translate(x + (math.sin(t * 80) * 4 * growl), y); ctx.scale(s * look, s)
    C = (205, 140, 70); L = (245, 215, 160)
    a = math.sin(t * 14) * 0.5 * wag
    ctx.move_to(-130, -110); ctx.curve_to(-180 + 30 * a, -180, -200 + 40 * a, -200, -210 + 50 * a, -230); fs(ctx, None, 0)
    line(ctx, [(-130, -110), (-175 + 30 * a, -170), (-200 + 50 * a, -230 + 20 * growl)], INK, 30); line(ctx, [(-130, -110), (-175 + 30 * a, -170), (-200 + 50 * a, -230 + 20 * growl)], C, 18)
    for lx in (-100, -60, 60, 100): limb(ctx, [(lx, -70), (lx + (6 if lx > 0 else -6), 0)], C, 28)
    ell(ctx, 0, -110, 150, 70); fs(ctx, C, 7)
    if growl > 0.2:
        for k in range(7): poly(ctx, [(-100 + k * 28, -170), (-88 + k * 28, -205 - 10 * growl), (-76 + k * 28, -170)]); fs(ctx, C, 5)
    hx, hy = 150, -200 + 20 * growl
    ell(ctx, hx, hy, 75, 68); fs(ctx, C, 7)
    poly(ctx, [(hx - 50, hy - 40), (hx - 30, hy - 120), (hx, hy - 55)]); fs(ctx, C, 6)
    ctx.move_to(hx + 30, hy - 50); ctx.curve_to(hx + 90, hy - 80, hx + 100, hy - 10, hx + 70, hy + 20); ctx.curve_to(hx + 60, hy - 20, hx + 50, hy - 40, hx + 30, hy - 50); fs(ctx, (150, 90, 40), 6)
    ell(ctx, hx + 55, hy + 20, 45, 32); fs(ctx, L, 6)
    ell(ctx, hx + 92, hy + 6, 14, 11); fs(ctx, INK, 0)
    for ex in (hx - 10, hx + 30):
        ell(ctx, ex, hy - 18, 11, 13 * (1 - 0.4 * growl)); fs(ctx, INK, 0)
        if growl > 0.2: line(ctx, [(ex - 16, hy - 40), (ex + 14, hy - 30)], INK, 7)
    if growl > 0.2:
        ctx.move_to(hx + 20, hy + 40); ctx.line_to(hx + 95, hy + 32); fs(ctx, None, 5)
        for k in range(5): poly(ctx, [(hx + 28 + k * 14, hy + 38), (hx + 35 + k * 14, hy + 52), (hx + 42 + k * 14, hy + 37)]); fs(ctx, (1, 1, 1), 3)
    ctx.restore()
