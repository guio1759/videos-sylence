"""O CADERNO DA VÓ — Página 1, versão ANIMADA (bonecos vetoriais fixos, cenários desenhados, câmera e atuação por quadro)."""
import sys, json, math, subprocess, functools
import numpy as np, cairo
from PIL import Image, ImageDraw
sys.path.insert(0, "/home/claude/cad1")
import pup as P
import render as R          # legenda, textos, caderno de papel, timeline (SEG/wt)
from pup import ell, rr, poly, line, fs, rgb, INK
W, H, FPS = 1080, 1920, 30
SEG = R.SEG; wt = R.wt; TOTAL = R.TOTAL
LIPS = json.load(open("/home/claude/cad1/lips.json"))
def lip(k, T):
    for a, b, v in LIPS.get(k, []):
        if a <= T < b: return v
    return "X"
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def blink(T, off=0.0, every=3.1):
    u = (T + off) % every; return max(0.0, 1 - abs(u - 0.08) / 0.08) if u < 0.16 else 0.0

# ---------------- câmera ----------------
def cam(ctx, fx, fy, z, shake=0.0, T=0.0):
    ctx.translate(W / 2 + math.sin(T * 63) * shake, H / 2 + math.cos(T * 57) * shake); ctx.scale(z, z); ctx.translate(-fx, -fy)

# ---------------- cenários ----------------
def wall(ctx, col, x0=-600, x1=1680, y0=-800, y1=1500):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); fs(ctx, col, 0)
def floor(ctx, y, col=(110, 72, 50), x0=-600, x1=1680):
    ctx.rectangle(x0, y, x1 - x0, 1400); fs(ctx, col, 0)
    for k in range(-6, 20): line(ctx, [(x0 + k * 140, y), (x0 + k * 140 - 200, y + 1400)], (0, 0, 0, ) if False else (85, 55, 38), 5)
    line(ctx, [(x0, y), (x1, y)], INK, 8)
def window(ctx, x, y, w, h, night=True, t=0):
    rr(ctx, x - 14, y - 14, w + 28, h + 28, 10); fs(ctx, (230, 225, 215), 8)
    ctx.rectangle(x, y, w, h); fs(ctx, (25, 35, 80) if night else (150, 210, 245), 6)
    if night:
        ell(ctx, x + w * 0.65, y + h * 0.35, 55, 55); fs(ctx, (245, 240, 200), 5)
        for k in range(5): ell(ctx, x + 30 + k * 47 % w, y + 30 + (k * 71) % (h - 60), 3, 3); fs(ctx, (1, 1, 1), 0)
    else:
        ell(ctx, x + w * 0.7, y + h * 0.3, 60, 60); fs(ctx, (255, 230, 110), 5)
    line(ctx, [(x + w / 2, y), (x + w / 2, y + h)], (230, 225, 215), 12); line(ctx, [(x, y + h / 2), (x + w, y + h / 2)], (230, 225, 215), 12)
    for sx, cxx in ((-1, x - 10), (1, x + w + 10)):  # cortinas
        ctx.move_to(cxx, y - 30); ctx.curve_to(cxx + sx * 60, y + h * 0.3 + math.sin(t) * 8, cxx - sx * 10, y + h * 0.7, cxx + sx * 50, y + h + 40)
        ctx.line_to(cxx + sx * 110, y + h + 40); ctx.line_to(cxx + sx * 110, y - 30); ctx.close_path(); fs(ctx, (180, 60, 60), 6)
def door(ctx, x, y, w, h, open_=0.0, gap_light=0.0, col=(140, 88, 55), dark=(8, 6, 10), inside=None):
    rr(ctx, x - 24, y - 24, w + 48, h + 24, 6); fs(ctx, (220, 210, 195), 7)
    ctx.rectangle(x, y, w, h); fs(ctx, dark, 6)
    if inside:
        ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); inside(); ctx.restore()
    dw = w * (1 - 0.85 * open_)
    poly(ctx, [(x, y), (x + dw, y + 18 * open_), (x + dw, y + h - 18 * open_), (x, y + h)]); fs(ctx, col, 7)
    for (yy, hh) in ((0.08, 0.35), (0.5, 0.42)):
        poly(ctx, [(x + dw * 0.15, y + h * yy + 8 * open_), (x + dw * 0.85, y + h * yy + 14 * open_), (x + dw * 0.85, y + h * (yy + hh) - 6 * open_), (x + dw * 0.15, y + h * (yy + hh))]); fs(ctx, (120, 74, 46), 5)
    ell(ctx, x + dw * 0.86, y + h * 0.52, 13, 13); fs(ctx, (230, 190, 70), 5)
    if gap_light > 0:
        ctx.rectangle(x, y + h - 8, w, 10); fs(ctx, (1, 0.8, 0.45), 0, alpha=gap_light)
def bed(ctx, x, y, w, h):
    rr(ctx, x, y - 160, 60, h + 160, 14); fs(ctx, (120, 75, 50), 7)
    rr(ctx, x + 40, y, w, h, 30); fs(ctx, (240, 240, 245), 7)
    ell(ctx, x + 170, y + 10, 110, 55); fs(ctx, (250, 250, 255), 6)
def blanket(ctx, x, y, w, h, t=0.0, tremble=0.0):
    ctx.move_to(x, y + math.sin(t * 40) * 4 * tremble); ctx.curve_to(x + w * 0.3, y - 30, x + w * 0.7, y + 20, x + w, y - 10)
    ctx.line_to(x + w + 10, y + h); ctx.line_to(x - 10, y + h); ctx.close_path(); fs(ctx, (60, 90, 170), 7)
    for k in range(4): line(ctx, [(x + 60 + k * w / 4, y + 40), (x + 30 + k * w / 4, y + h - 20)], (80, 115, 200), 8)
def nightstand(ctx, x, y, T, clock_on=True):
    rr(ctx, x, y, 200, 220, 10); fs(ctx, (150, 95, 60), 7); line(ctx, [(x + 20, y + 110), (x + 180, y + 110)], INK, 5)
    rr(ctx, x + 20, y - 90, 160, 90, 14); fs(ctx, (25, 25, 30), 6)
    if clock_on and (T % 1.0) < 0.75:
        ctx.select_font_face("monospace", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(64)
        ctx.set_source_rgb(1, 0.15, 0.1); ctx.move_to(x + 32, y - 22); ctx.show_text("3:00")
def night(ctx, a=0.55, cx=540, cy=700, r=900, col=(0.02, 0.03, 0.12), redc=0.0):
    ctx.save(); ctx.identity_matrix()
    g = cairo.RadialGradient(cx, cy, r * 0.15, cx, cy, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a * 0.35); g.add_color_stop_rgba(1, col[0], col[1], col[2], min(0.95, a * 1.25))
    ctx.set_source(g); ctx.paint()
    if redc > 0: ctx.set_source_rgba(0.6, 0, 0, redc); ctx.paint()
    ctx.restore()
def kitchen(ctx, day=True, T=0.0):
    wall(ctx, (250, 236, 200) if day else (70, 70, 95))
    for i in range(-4, 14):
        for j in range(3): ctx.rectangle(i * 90, 800 + j * 90, 88, 88); fs(ctx, (235, 240, 235) if day else (90, 95, 115), 2)
    window(ctx, 90, 330, 330, 360, night=not day, t=T)
    rr(ctx, 520, 300, 520, 230, 10); fs(ctx, (180, 120, 70), 7)
    for k in range(2): rr(ctx, 545 + k * 250, 320, 220, 190, 8); fs(ctx, (200, 140, 85), 5)
    rr(ctx, 600, 820, 360, 300, 10); fs(ctx, (240, 240, 240) if day else (150, 150, 160), 7)
    for k in range(2): ell(ctx, 690 + k * 180, 850, 50, 16); fs(ctx, (50, 50, 55), 4)
    floor(ctx, 1110, (200, 170, 130) if day else (90, 75, 70))
def fridge(ctx, x, y, open_=0.0):
    rr(ctx, x, y, 240, 560, 26); fs(ctx, (230, 235, 240), 8)
    line(ctx, [(x + 10, y + 200), (x + 230, y + 200)], INK, 6); line(ctx, [(x + 30, y + 240), (x + 30, y + 330)], INK, 10)
def table(ctx, x, y, w):
    rr(ctx, x, y, w, 40, 10); fs(ctx, (190, 120, 70), 7)
    for lx in (x + 30, x + w - 60): rr(ctx, lx, y + 40, 30, 260, 6); fs(ctx, (160, 100, 60), 6)

# ---------------- render de um quadro ----------------
def to_pil(surf):
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy()
    return Image.fromarray(a[:, :, [2, 1, 0, 3]], "RGBA")

def scene(ctx, T):
    k = next((k for k, a, b in reversed(J) if T >= a), "N0")
    if k == "N0": s_hook(ctx, T)
    elif k in ("N1", "V2"): s_vo(ctx, T)
    elif k in ("N3", "M4"): s_brava(ctx, T)
    elif k == "N5": s_quarto(ctx, T)
    elif k == "M6": s_porta(ctx, T)
    elif k in ("N7", "M8"): s_corredor(ctx, T)
    elif k in ("N9", "GAME", "N10"): s_jogo(ctx, T)
    elif k == "N11": s_vira(ctx, T)
    elif k == "M12": s_manha(ctx, T, closeup=True)
    else: pass
    return k
J = [(k, a, b) for k, a, b in R.J["segs"]]

def bedroom(ctx, T, door_open=0.0, gap=0.0, kid_fear=0.6, kid_look=(0.3, -0.6), tremble=0.3, mouth="X", door_shake=0.0, mae_in_door=None):
    wall(ctx, (70, 80, 130))
    for i in range(-5, 16): line(ctx, [(i * 110, -800), (i * 110, 1000)], (80, 92, 145), 14)
    floor(ctx, 960)
    window(ctx, 30, 260, 230, 300, True, T)
    door(ctx, 390 + math.sin(T * 90) * door_shake, 330, 300, 630, door_open, gap, inside=mae_in_door)
    nightstand(ctx, 830, 1020, T)
    bed(ctx, -100, 1200, 1100, 330)
    P.kid(ctx, 470, 1110, 1.25, T, look=kid_look, fear=kid_fear, blink=blink(T, 0.4), mouth_shape=mouth, sweat=kid_fear, arms="down", shake=2 * tremble, body=False)
    blanket(ctx, -60, 1220, 1150, 400, T, tremble)

def s_hook(ctx, T):
    tc = wt("N0", "chinelo", 2.0); tn = wt("N0", "nao", 4.2)
    if T < tc - 0.1:
        ctx.save(); cam(ctx, 540, 900, 1.12 + 0.1 * ease(T / 2), 0, T)
        def md():
            ctx.set_source_rgba(0.8, 0.05, 0.05, 1); ctx.paint()
            P.mae(ctx, 600, 1150, 0.8, T, "X", monster=1.0, stretch=0.6, look=(-0.4, 0.6), arm_up=0.35, hold_chinelo=True)
        bedroom(ctx, T, door_open=0.6, kid_fear=1.0, tremble=1.0, mouth="D", mae_in_door=md)
        ctx.restore(); night(ctx, 0.5, 540, 700, 900)
    elif T < tn - 0.15:
        u = T - tc; ctx.save(); cam(ctx, 540, 1250, 1.6 + 0.2 * ease(u / 2), 0, T)
        floor(ctx, 1000); wall(ctx, (70, 80, 130), y1=1000)
        P.chinelo(ctx, 430, 1300, 260, -0.2, 0.0)
        P.chinelo(ctx, 650, 1290, 260, 0.25, ease((u - 0.3) / 0.35))   # o chinelo VIRA sozinho
        ctx.restore(); night(ctx, 0.55, 540, 1100, 800)
    else:
        u = T - tn; ctx.save(); cam(ctx, 540, 760, 1.25 + 0.3 * ease(u / 1.5), 14 if u < 0.4 else 3, T)
        ctx.set_source_rgba(0.7, 0.04, 0.05, 1); ctx.paint()
        P.mae(ctx, 540, 1900, 1.6, T, "X", monster=1.0, stretch=0.6, look=(0, 0.1), arm_up=0.35, hold_chinelo=True)
        ctx.restore(); night(ctx, 0.35, 540, 700, 900)

def s_vo(ctx, T):
    a = SEG["N1"][0]; va, vb = SEG["V2"]; t = T - a
    if T < va + 2.2:
        ctx.save(); cam(ctx, 520, 1000, 1.0 + 0.3 * ease(t / 4.5), 0, T)
        kitchen(ctx, day=False, T=T)
        line(ctx, [(520, -300), (520, 560)], INK, 6); poly(ctx, [(440, 560), (600, 560), (570, 510), (470, 510)]); fs(ctx, (240, 200, 70), 6)
        P.vo(ctx, 430, 980, 1.45, T, lip("V2", T), blink(T, 1.1), write=1.0 if T < va else 0.3)
        table(ctx, 150, 1390, 800)
        rr(ctx, 500, 1340, 300, 60, 6); fs(ctx, (240, 228, 190), 6)
        P.caramelo(ctx, 330, 1850, 0.9, T, 0, wag=0.6)
        ctx.restore(); night(ctx, 0.35, 520, 560, 1000, col=(0.1, 0.06, 0.0))
    else:
        img = Image.new("RGBA", (W, H)); R.caderno(img, T); return img
def s_brava(ctx, T):
    a = SEG["N3"][0]; tm = SEG["M4"][0]; t = T - a
    ctx.save(); cam(ctx, 540, 1000, 1.0, 10 if 0 <= T - tm < 0.4 else 0, T)
    kitchen(ctx, day=True, T=T)
    up = ease((T - (tm - 0.6)) / 0.4)
    P.mae(ctx, 360, 1820, 1.35, T, lip("M4", T), brow=0.8, arm_up=up, hold_chinelo=T < tm + 0.9, look=(0.6, 0), blink=blink(T, 0.3), smile=0.0)
    # chinelada voando
    if T >= tm + 0.9:
        u = ease((T - tm - 0.9) / 0.5); P.chinelo(ctx, 560 + 340 * u, 900 + 250 * u - 350 * math.sin(u * math.pi), 120, T * 18, 0)
    ducking = ease((T - tm - 0.8) / 0.3)
    P.kid(ctx, 850, 1250 + 90 * ducking, 1.15, T, look=(-0.8, 0), fear=0.3 + 0.6 * ducking, mouth_shape="X" if T < tm else "C", arms="up" if ducking > 0.5 else "down", smile=0.6 - ducking)
    ctx.restore()
def s_quarto(ctx, T):
    a, b = SEG["N5"]; tb = wt("N5", "bateram", 2.0); t = T - a
    knock = any(0 <= T - (tb + k * 0.32) < 0.12 for k in range(3))
    ctx.save(); cam(ctx, 540, 960 if T < tb else 700, 1.1 + (0.35 if T >= tb else 0.08 * ease(t / 2)), 6 if knock else 0, T)
    bedroom(ctx, T, 0.0, gap=0.8, kid_fear=0.4 if T < tb else 1.0, kid_look=(-0.1, -0.8), tremble=0.2 if T < tb else 1.0, mouth="X" if T < tb else "E", door_shake=1.0 if knock else 0)
    ctx.restore(); night(ctx, 0.6, 540, 700, 900)
    if T >= tb:
        for k in range(3):
            if T > tb + k * 0.32: R.paste(IMG[0], R.text_el("TOC", R.F("anton", 120), (255, 255, 255), 10), 540 + (k - 1) * 220, 520 - k * 40, 1, 1.0, (-8, 6, -4)[k])
def s_porta(ctx, T):
    a, b = SEG["M6"]; t = T - a
    ctx.save(); cam(ctx, 540, 900, 1.0 + 0.2 * ease(t / (b - a)), 0, T)
    wall(ctx, (60, 50, 70)); floor(ctx, 1500, (80, 55, 40))
    op = 0.2 + 0.25 * ease((t - 0.3) / 1.8)
    def ins():
        ctx.set_source_rgb(0.25, 0.02, 0.03); ctx.paint()
        P.mae(ctx, 760, 1850, 1.35, T, lip("M6", T), monster=0.6, look=(-0.9, 0.1), body=True, stretch=0.3, smile=1.0)
    door(ctx, 240, 400, 600, 1100, op, 1.0, inside=ins)
    for sx in (-1, 1): ell(ctx, 540 + sx * 70, 1515, 50, 12); fs(ctx, (0, 0, 0), 0, alpha=0.6)
    ctx.restore(); night(ctx, 0.5, 700, 900, 800)
def s_corredor(ctx, T):
    a = SEG["N7"][0]; tz = wt("N7", "cozinha", 4.0)
    if T < tz - 0.2:
        t = T - a; ctx.save(); cam(ctx, 560, 1200, 1.3 + 0.12 * ease(t / 3), 5 * (t < 1.5), T)
        wall(ctx, (60, 60, 90)); floor(ctx, 1350, (90, 60, 45))
        door(ctx, 600, 650, 330, 700, 0, 0.8)
        P.caramelo(ctx, 360, 1500, 1.25, T, growl=1.0)
        ctx.restore(); night(ctx, 0.55, 500, 1200, 900)
    else:
        t = T - tz; ctx.save(); cam(ctx, 540, 1000, 1.08 - 0.06 * ease(t / 2), 0, T)
        kitchen(ctx, day=False, T=T); fridge(ctx, 40, 560)
        g = cairo.RadialGradient(200, 700, 50, 200, 700, 700); g.add_color_stop_rgba(0, 1, 1, 0.85, 0.45); g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
        ctx.set_source(g); ctx.paint()
        P.mae(ctx, 600, 1820, 1.35, T, lip("M8", T), pajama=True, glass=True, look=(0.7, 0), brow=-0.4, blink=blink(T, 0.7), smile=0.1)
        ctx.restore(); night(ctx, 0.45, 300, 700, 900)
def s_jogo(ctx, T):
    a = SEG["N9"][0]; g0, g1 = SEG["GAME"]; r0 = SEG["N10"][0]
    ctx.set_source_rgb(0.1, 0.04, 0.06); ctx.paint()
    for k in range(-3, 12): line(ctx, [(k * 140, 0), (k * 140 - 600, 1920)], (0.13, 0.06, 0.08), 40)
    pc = wt("N10", "chinelo", 3.2)
    for i, (x, fake) in enumerate(((272, True), (808, False))):
        u = ease((T - a - 0.25 - 0.15 * i) / 0.4)
        rr(ctx, x - 255, 540 + (1 - u) * 1200, 510, 1080, 30); fs(ctx, (245, 235, 215), 8)
        ctx.save(); ctx.rectangle(x - 255, 540 + (1 - u) * 1200, 510, 1080); ctx.clip()
        mon = ease((T - pc - 0.1) / 0.8) if fake and T > pc else 0.0
        P.mae(ctx, x, 1590 + (1 - u) * 1200, 1.15, T, "X", monster=mon, stretch=0.4 * mon, mirror=fake, chinelo_virado=fake,
              look=(0, 0.05), blink=blink(T, 0.9 if fake else 0.2, 2.6 if fake else 3.1), smile=0.7)
        ctx.restore()
        rr(ctx, x - 255, 540 + (1 - u) * 1200, 510, 1080, 30); fs(ctx, None, 8)
        if T > pc and fake: ctx.set_source_rgba(1, 0, 0, 0.18 * mon); rr(ctx, x - 255, 540, 510, 1080, 30); ctx.fill()
def s_vira(ctx, T):
    a, b = SEG["N11"]; tp = wt("N11", "parou", 2.4); tm = wt("N11", "manha", 4.0)
    if T < tp + 0.3:
        t = T - a; ctx.save(); cam(ctx, 540, 1250, 1.5, 0, T)
        floor(ctx, 1000); wall(ctx, (70, 80, 130), y1=1000)
        P.chinelo(ctx, 430, 1300, 260, -0.2, 0.0)
        fl = 1.0 - ease((t - 1.0) / 0.4); P.chinelo(ctx, 650, 1290, 260, 0.25, fl)
        hx = 900 - 250 * ease((t - 0.4) / 0.6); P.limb(ctx, [(1300, 1500), (hx + 60, 1320)], P.rgb(P.HOOD), 60); ell(ctx, hx + 40, 1310, 40, 40); fs(ctx, P.rgb(P.KSKIN), 6)
        ctx.restore(); night(ctx, 0.5, 540, 1200, 800)
    elif T < tm - 0.2:
        ctx.set_source_rgb(0, 0, 0); ctx.paint()
    else:
        s_manha(ctx, T)
def s_manha(ctx, T, closeup=False):
    tm = wt("N11", "manha", 4.0); m0 = SEG["M12"][0]; t = T - tm
    if closeup: z = 1.5 + 0.5 * ease((T - m0) / 5.0); fx, fy = 470, 1100
    else: z = 1.0 + 0.08 * ease(t / 4); fx, fy = 540, 1050
    ctx.save(); cam(ctx, fx, fy, z, 0, T)
    kitchen(ctx, day=True, T=T); table(ctx, 540, 1480, 560)
    P.kid(ctx, 790, 1150, 1.2, T, look=(-0.7, -0.4), fear=0.9, sweat=1.0, mouth_shape="X", older=True, blink=0)
    mon = 0.25 * ease((T - m0 - 3.5) / 1.5) if closeup else 0.0
    P.mae(ctx, 400, 1830, 1.35, T, lip("M12", T) if T >= m0 else "X", look=(0.6, 0.3), monster=mon, smile=1.0, blink=blink(T, 0.5, 4.0), arm_up=0.3 + 0.1 * math.sin(T * 3))
    ctx.restore()
    if closeup: night(ctx, 0.25 * ease((T - m0) / 4), 470, 700, 800, col=(0.3, 0.0, 0.0))

IMG = [None]
def frame(T):
    k = next((k for k, a, b in reversed(J) if T >= a), "N0")
    if k == "N13": return R.frame(T)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source_rgb(0, 0, 0); ctx.paint()
    IMG[0] = None
    if k in ("N1", "V2") and T >= SEG["V2"][0] + 2.2:
        img = Image.new("RGBA", (W, H)); R.caderno(img, T)
    else:
        if k in ("N5",):
            IMG[0] = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        scene(ctx, T); img = to_pil(surf)
        if IMG[0] is not None: img.alpha_composite(IMG[0])
    if k == "N0":
        R.paste(img, R.text_el("CHINELO VIRADO?", R.F("anton", 118), (255, 255, 255), 12), W / 2, 250, 1, 1 + 0.12 * max(0, 1 - T * 6), -2)
        band = Image.new("RGBA", (700, 170), R.RED + (255,)); ImageDraw.Draw(band).text((350, 80), "NÃO ABRA.", font=R.F("anton", 140), fill=(255, 255, 255), anchor="mm")
        R.paste(img, band, W / 2, 410, 1, 1 + 0.12 * max(0, 1 - T * 6), 2)
        R.flash(img, T, wt("N0", "nao", 4.2) - 0.15, R.RED, 0.15, 170)
    if k == "M4" or (k == "N3" and False): pass
    if k == "M4":
        tm = SEG["M4"][0]; b = Image.new("RGBA", (760, 150), (255, 255, 255, 255)); dd = ImageDraw.Draw(b); dd.rounded_rectangle((0, 0, 759, 149), 40, outline=R.INK, width=8)
        dd.text((380, 75), "DESVIRA ESSE CHINELO!", font=R.F("anton", 76), fill=R.RED, anchor="mm"); R.paste(img, b, W / 2, 330, 1, R.back((T - tm) / 0.25), -3)
    if k in ("N9", "GAME", "N10"): game_overlay(img, T)
    if k == "N11" and T > wt("N11", "manha", 4.0):
        tag = Image.new("RGBA", (420, 90), R.YEL + (255,)); ImageDraw.Draw(tag).text((210, 45), "07:10 · MANHÃ", font=R.F("anton", 62), fill=R.INK, anchor="mm")
        R.paste(img, tag, W / 2, 300, 1, R.back((T - wt("N11", "manha", 4.0)) / 0.25))
        R.flash(img, T, wt("N11", "manha", 4.0) - 0.2, (255, 250, 220), 0.3, 255)
    if k == "N5" and T > wt("N5", "tres", 1.0):
        tag = Image.new("RGBA", (360, 90), R.RED + (255,)); ImageDraw.Draw(tag).text((180, 45), "03:00", font=R.F("anton", 70), fill=(255, 255, 255), anchor="mm")
        R.paste(img, tag, W / 2, 300, 1, R.back((T - wt("N5", "tres", 1.0)) / 0.25))
    # cortes com flash
    for kk in ("N1", "N3", "N5", "M6", "N7", "N9", "N11", "M12"):
        R.flash(img, T, SEG[kk][0], (255, 255, 255) if kk not in ("M6",) else (0, 0, 0), 0.12, 160 if kk != "M6" else 255)
    img.alpha_composite(R.vignette())
    R.paste(img, R.text_el("O CADERNO DA VÓ · PÁGINA 1", R.fI(34), (255, 255, 255), 5), W / 2, 120, 0.9)
    R.caption(img, T)
    R.paste(img, R.text_el("história fictícia baseada no folclore · narração IA", R.fI(26), (230, 230, 230), 3), W / 2, H - 90, 0.8)
    return img.convert("RGB")

def game_overlay(img, T):
    a = SEG["N9"][0]; g0, g1 = SEG["GAME"]; r0 = SEG["N10"][0]; d = ImageDraw.Draw(img)
    R.paste(img, R.text_el("QUAL É A", R.F("anton", 110), (255, 255, 255), 10), W / 2, 250, 1, R.back((T - a) / 0.3))
    R.paste(img, R.text_el("SUA MÃE?", R.F("anton", 170), R.RED, 12), W / 2, 400, 1, R.back((T - a - 0.15) / 0.3))
    for i, (x, lab) in enumerate(((272, "A"), (808, "B"))):
        if T > a + 0.6: R.paste(img, R.text_el(lab, R.F("anton", 110), R.YEL, 10), x - 185, 610, 1, R.back((T - a - 0.6) / 0.25))
    if g0 <= T < g1:
        left = 5 - int((T - g0) / ((g1 - g0) / 5)); frac = ((T - g0) % ((g1 - g0) / 5)) / ((g1 - g0) / 5)
        cx, cy, Rr = W / 2, 1720, 90
        d.ellipse((cx - Rr, cy - Rr, cx + Rr, cy + Rr), fill=(10, 10, 12), outline=(255, 255, 255), width=8)
        d.arc((cx - Rr, cy - Rr, cx + Rr, cy + Rr), -90, -90 + 360 * (1 - frac), fill=R.RED, width=14)
        R.paste(img, R.text_el(str(max(1, left)), R.F("anton", 110), (255, 255, 255), 6), cx, cy - 4, 1, 1.0 + 0.25 * max(0, 1 - frac * 5))
    if T >= r0:
        pin = wt("N10", "pinta", 0.6); pe = wt("N10", "errado", 2.0); pc = wt("N10", "chinelo", 3.2)
        # pinta: rosto da mãe no card (escala 0.95, pés em y=1440) → cabeça em y≈1440-560*0.95
        fy = 1590 - 1.15 * 560 + 1.15 * 95 * 0.12
        if T > pin:
            xb = 808 + 1.15 * 95 * 0.44; d.ellipse((xb - 34, fy - 34, xb + 34, fy + 34), outline=(60, 220, 90), width=8)
            if T > pe: xa = 272 - 1.15 * 95 * 0.44; d.ellipse((xa - 38, fy - 38, xa + 38, fy + 38), outline=R.RED, width=10)
        if T > pc:
            d.ellipse((272 - 130, 1580 - 55, 272 + 130, 1580 + 55), outline=R.RED, width=10)
            R.paste(img, R.text_el("NÃO É ELA", R.F("anton", 110), (255, 255, 255), 10, R.RED), 272, 1730, 1, R.back((T - pc) / 0.25), -6)
            R.paste(img, R.text_el("SUA MÃE", R.fI(64), (60, 220, 90), 8), 808, 1730, 1, R.back((T - pc - 0.2) / 0.25))
        R.flash(img, T, pe, R.RED, 0.15, 150)

if __name__ == "__main__":
    if sys.argv[1] == "prev":
        ts = [float(x) for x in sys.argv[2:]]; ims = [frame(t).resize((270, 480)) for t in ts]
        c = Image.new("RGB", (270 * min(6, len(ims)), 480 * ((len(ims) + 5) // 6)))
        for i, im in enumerate(ims): c.paste(im, ((i % 6) * 270, (i // 6) * 480))
        c.save("/tmp/claude-0/anim_prev.jpg", quality=85)
    else:
        k, K = int(sys.argv[2]), int(sys.argv[3]); n = int(TOTAL * FPS); a, b = n * k // K, n * (k + 1) // K
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", f"/home/claude/cad1/a{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait()
