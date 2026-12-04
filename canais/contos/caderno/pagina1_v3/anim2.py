"""O CADERNO DA VÓ — Página 1 (v3): mais medo, drama e emoção. Bonecos fixos (pup.py), cenários desenhados, luz dramática."""
import sys, json, math, subprocess, random
import numpy as np, cairo
from PIL import Image, ImageDraw
sys.path.insert(0, "/home/claude/cad1"); sys.path.insert(0, "/home/claude/cad2")
import pup as P
import anim as A                     # cenários/câmera do v2 (funções puras)
import rtx as R                      # legenda, textos, papel, timeline da v3
from pup import ell, rr, poly, line, fs, INK
W, H, FPS = 1080, 1920, 30
SEG = R.SEG; wt = R.wt; TOTAL = R.TOTAL
J = [(k, a, b) for k, a, b in R.J["segs"]]
LIPS = json.load(open("/home/claude/cad2/lips.json"))
ease = A.ease; blink = A.blink; cam = A.cam
def lip(k, T):
    for a, b, v in LIPS.get(k, []):
        if a <= T < b: return v
    return "X"
def face(ctx, cx, cy, s, T, **kw): P.mae(ctx, cx, cy + 560 * s, s, T, body=False, **kw)
def glow(ctx, cx, cy, r, col, a):
    ctx.save(); ctx.identity_matrix(); g = cairo.RadialGradient(cx, cy, 0, cx, cy, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0); ctx.set_source(g); ctx.paint(); ctx.restore()
def dark(ctx, cx, cy, r, a=0.9, col=(0.0, 0.0, 0.03)):
    ctx.save(); ctx.identity_matrix(); g = cairo.RadialGradient(cx, cy, r * 0.25, cx, cy, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a * 0.15); g.add_color_stop_rgba(1, col[0], col[1], col[2], a); ctx.set_source(g); ctx.paint(); ctx.restore()
def flick(T, base=1.0, amt=0.12):   # luz de vela/lâmpada tremendo
    return base - amt * (0.5 + 0.5 * math.sin(T * 23) * math.sin(T * 7.3))

def photo_frame(ctx, x, y, torn=True):
    rr(ctx, x, y, 200, 160, 6); fs(ctx, (150, 100, 60), 7); ctx.rectangle(x + 18, y + 18, 164, 124); fs(ctx, (245, 235, 210), 4)
    for i, (px, col) in enumerate(((60, (245, 130, 40)), (100, (128, 52, 140)), (145, (60, 90, 160)))):
        if torn and i == 2: continue
        ell(ctx, x + px, y + 60, 14, 14); fs(ctx, (238, 186, 145), 3); rr(ctx, x + px - 14, y + 76, 28, 50, 8); fs(ctx, col, 3)
    if torn:
        poly(ctx, [(x + 125, y + 18), (x + 182, y + 18), (x + 182, y + 142), (x + 120, y + 142), (x + 132, y + 110), (x + 118, y + 80), (x + 133, y + 50)]); fs(ctx, (30, 25, 25), 3)

def two_faces(ctx, T, a0, monA=0.0, tiltA=0.0, lunge=0.0, labels=True, red=True):
    ctx.set_source_rgb(0.02, 0.01, 0.03); ctx.paint()
    sA = 2.05 * (1 + 2.2 * lunge); xA = 280 + (540 - 280) * min(1, lunge * 1.5); yA = 1000 + 150 * lunge
    face(ctx, 800, 1000, 2.05, T, look=(-0.2, 0.05), blink=blink(T, 0.3, 3.4), smile=0.55, mole=11)
    glow(ctx, 800, 1200, 560, (0.55, 0.75, 1.0), 0.18)
    ctx.save()
    if lunge > 0: ctx.translate(math.sin(T * 90) * 25 * lunge, math.cos(T * 70) * 25 * lunge)
    face(ctx, xA, yA, sA, T, mirror=True, look=(0.2, 0.05), blink=blink(T, 1.4, 4.6) * 1.0, smile=0.55 + 0.4 * monA, monster=monA, tilt=tiltA, mole=11)
    ctx.restore()
    if red: glow(ctx, xA, yA + 250, 560, (1.0, 0.08, 0.05), 0.35 + 0.25 * monA)
    dark(ctx, 540, 1000, 1100, 0.75)

# ---------------- cenas ----------------
def s_N0(ctx, T):
    t = T - SEG["N0"][0]; ctx.save(); cam(ctx, 540, 960, 1.05 + 0.08 * ease(t / 3.7), 0, T); two_faces(ctx, T, 0); ctx.restore()
def s_N1(ctx, T):
    a, b = SEG["N1"]; t = T - a; tp = wt("N1", "pai", 1.0)
    fx, fy, z = (760, 560, 1.9) if tp - 0.2 <= T < tp + 1.6 else (540, 1000, 1.05 + 0.05 * ease(t / 3))
    ctx.save(); cam(ctx, fx, fy, z, 0, T)
    A.wall(ctx, (110, 95, 120)); [line(ctx, [(i * 110, -800), (i * 110, 1000)], (120, 104, 132), 14) for i in range(-5, 16)]
    A.floor(ctx, 960); photo_frame(ctx, 660, 480)
    A.bed(ctx, -100, 1200, 1100, 330)
    P.kid(ctx, 380, 1110, 1.25, T, look=(0.7, -0.5), fear=0.0, blink=blink(T, 0.4), body=False, smile=0.5)
    A.blanket(ctx, -60, 1220, 1150, 400, T, 0)
    P.mae(ctx, 790, 1560, 1.15, T, "X", look=(-0.8, 0.3), blink=blink(T, 1.2), smile=0.9, tilt=-0.12)
    ctx.restore(); glow(ctx, 900, 900, 900, (1.0, 0.75, 0.35), 0.22); dark(ctx, 600, 950, 1150, 0.55, (0.05, 0.02, 0.0))
def s_N2(ctx, T):
    a, b = SEG["N2"]; t = T - a; tp = wt("N2", "pintinha", 3.5)
    if T < tp - 0.2: z, fx, fy = 1.0 + 0.1 * ease(t / 3), 540, 960
    else: z, fx, fy = 1.0 + 0.6 * ease((T - tp + 0.2) / 0.7), 540 + (95 * 0.52 * 2.6) * ease((T - tp + 0.2) / 0.7), 960 + (95 * 0.42 * 2.6) * ease((T - tp + 0.2) / 0.7)
    ctx.save(); cam(ctx, fx, fy, z, 0, T)
    ctx.set_source_rgb(0.35, 0.25, 0.3); ctx.paint()
    face(ctx, 540, 960, 2.6, T, look=(0, 0.15), blink=blink(T, 0.8), smile=0.95, mole=11)
    ctx.restore(); glow(ctx, 700, 700, 1000, (1.0, 0.8, 0.45), 0.25); dark(ctx, 540, 900, 1200, 0.5, (0.05, 0.02, 0.0))
def s_M3(ctx, T):
    a, b = SEG["M3"]; t = T - a; off = b + 0.15
    ctx.save(); cam(ctx, 540, 1000, 1.25, 0, T)
    ctx.set_source_rgb(0.35, 0.25, 0.3); ctx.paint()
    P.kid(ctx, 540, 1100, 1.8, T, look=(0, -0.8), blink=0.6, body=False, smile=0.6)
    face(ctx, 560, 640 + 30 * math.sin(min(1, t / 0.5) * math.pi / 2), 1.9, T, look=(0, 0.8), blink=0.5, smile=0.9, mouth_shape=lip("M3", T), tilt=0.15, mole=11)
    ctx.restore(); glow(ctx, 700, 700, 1000, (1.0, 0.8, 0.45), 0.25)
    if T > off - 0.05: ctx.set_source_rgba(0, 0, 0.02, min(0.92, (T - off + 0.05) / 0.08)); ctx.paint()
def s_N4(ctx, T):
    a, b = SEG["N4"]; t = T - a
    ctx.save(); cam(ctx, 560, 1150, 1.0 + 0.6 * ease(t / 3.4), 0, T)
    A.wall(ctx, (60, 55, 75)); A.floor(ctx, 1110, (80, 65, 60))
    # retrato da vó com fita de luto
    rr(ctx, 380, 380, 300, 360, 8); fs(ctx, (120, 80, 50), 8); ctx.rectangle(405, 405, 250, 310); fs(ctx, (230, 215, 190), 4)
    P.vo(ctx, 530, 560, 0.95, 0, "X", blink=0, look=(0, 0))
    poly(ctx, [(380, 380), (470, 380), (380, 470)]); fs(ctx, (0.05, 0.05, 0.05), 4)
    A.table(ctx, 150, 1300, 800)
    rr(ctx, 430, 1230, 320, 70, 8); fs(ctx, (120, 40, 40), 7); line(ctx, [(445, 1265), (735, 1265)], (220, 200, 150), 4)
    rr(ctx, 820, 1150, 40, 150, 8); fs(ctx, (245, 240, 225), 6)
    fl = flick(T); ell(ctx, 840, 1135 - 6 * fl, 14, 26 * fl); fs(ctx, (1, 0.8, 0.3), 0)
    ctx.restore(); glow(ctx, 840 * 1 - 0, 1100, 800, (1.0, 0.6, 0.2), 0.25 * flick(T)); dark(ctx, 700, 1100, 1000 * flick(T, 1, 0.05), 0.9)
def s_V5(ctx, T):
    a, b = SEG["V5"]; img_paper = R.paper()
    return img_paper
def s_N6(ctx, T):
    a, b = SEG["N6"]; t = T - a
    ctx.save(); cam(ctx, 560, 1280, 1.7 + 0.25 * ease(t / 2.6), 0, T)
    A.floor(ctx, 1000); A.wall(ctx, (50, 55, 90), y1=1000)
    P.chinelo(ctx, 430, 1300, 260, -0.2, 0.0)
    P.chinelo(ctx, 660, 1290, 260, 0.25, ease((t - 0.9) / 1.3))
    ctx.restore(); glow(ctx, 700, 900, 700, (0.6, 0.7, 1.0), 0.15); dark(ctx, 560, 1100, 850, 0.85)
def s_N7(ctx, T):
    a, b = SEG["N7"]; t = T - a
    if t < 0.55:
        ctx.set_source_rgb(0.01, 0.01, 0.02); ctx.paint()
        rr(ctx, 190, 760, 700, 360, 40); fs(ctx, (0.08, 0.08, 0.1), 10)
        ctx.select_font_face("monospace", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(250)
        glow(ctx, 540, 940, 500, (1, 0.1, 0.05), 0.4); ctx.set_source_rgb(1, 0.12, 0.08); ctx.move_to(255, 1030); ctx.show_text("3:00")
    else:
        ctx.save(); cam(ctx, 540, 960, 1.0, 0, T); ctx.set_source_rgb(0.08, 0.09, 0.16); ctx.paint()
        P.kid(ctx, 540, 1000, 3.2, T, look=(0.6, -0.4), fear=0.9, blink=max(0, 1 - (t - 0.55) / 0.25), body=False, sweat=0.6)
        ctx.restore(); glow(ctx, 900, 600, 800, (0.5, 0.6, 1.0), 0.2); dark(ctx, 540, 900, 900, 0.8)
def s_M8(ctx, T):
    a, b = SEG["M8"]; t = T - a
    knock = any(0 <= t - k * 0.3 < 0.12 for k in range(3))
    ctx.save(); cam(ctx, 540, 1000, 1.0 + 0.25 * ease(t / 5.5), 8 if knock else 0, T)
    A.wall(ctx, (45, 45, 70)); A.floor(ctx, 1500, (70, 50, 40))
    A.door(ctx, 240 + (math.sin(T * 90) * 6 if knock else 0), 400, 600, 1100, 0, 1.0)
    for sx in (-1, 1): ell(ctx, 540 + sx * 70, 1515, 55, 14); fs(ctx, (0, 0, 0), 0, alpha=0.75)
    ctx.restore(); glow(ctx, 540, 1500, 600, (1, 0.75, 0.4), 0.25); dark(ctx, 540, 1200, 1000, 0.85)
def s_N9(ctx, T):
    a, b = SEG["N9"]; t = T - a; tc = wt("N9", "caramelo", 2.6)
    if T < tc - 0.2:
        ctx.save(); cam(ctx, 600, 900, 1.6, 0, T)
        A.wall(ctx, (45, 45, 70)); A.door(ctx, 240, 300, 600, 1300, 0, 1.0)
        u = ease(t / 1.8); hx, hy = 1300 - 520 * u, 1500 - 470 * u
        P.limb(ctx, [(1250, 1900), (hx + 40, hy + 30)], P.rgb(P.HOOD), 90); ell(ctx, hx, hy, 60, 55); fs(ctx, P.rgb(P.KSKIN), 7)
        ctx.restore(); dark(ctx, 700, 1000, 900, 0.85)
    else:
        u = T - tc; ctx.save(); cam(ctx, 520, 1300, 1.6 + 0.15 * ease(u / 2), 6, T)
        A.wall(ctx, (35, 35, 55)); A.floor(ctx, 1450, (60, 45, 35))
        P.caramelo(ctx, 420, 1600, 1.4, T, growl=1.0)
        ctx.restore(); dark(ctx, 600, 1150, 800, 0.85)
        for sx in (0, 1): glow(ctx, 540 + 165 * 1.6 * 0 + (sx * 60) + 170, 870, 60, (1, 0.9, 0.3), 0.0)
def s_M10(ctx, T):
    a, b = SEG["M10"]; t = T - a
    ctx.save(); cam(ctx, 540, 1000, 1.0 + 1.2 * ease(t / 4.6), 0, T)
    ctx.set_source_rgb(0.08, 0.08, 0.12); ctx.paint()
    # corredor em perspectiva
    poly(ctx, [(0, 0), (380, 700), (380, 1250), (0, 1920)]); fs(ctx, (40, 40, 60), 5)
    poly(ctx, [(1080, 0), (700, 700), (700, 1250), (1080, 1920)]); fs(ctx, (40, 40, 60), 5)
    poly(ctx, [(0, 1920), (380, 1250), (700, 1250), (1080, 1920)]); fs(ctx, (55, 42, 35), 5)
    ctx.rectangle(380, 700, 320, 550); fs(ctx, (0.95, 0.95, 0.85), 4)
    ctx.save(); ctx.rectangle(380, 700, 320, 550); ctx.clip()
    P.mae(ctx, 600, 1330, 0.55, T, lip("M10", T), pajama=True, look=(-0.5, 0.2), brow=-0.6, fear=0.9, smile=0, blink=blink(T, 0.2))
    ctx.restore(); ctx.restore(); dark(ctx, 540, 1000, 900, 0.85)
def s_M11(ctx, T):
    a, b = SEG["M11"]; t = T - a
    bang = any(0 <= t - k * 0.42 < 0.18 for k in range(6))
    ctx.save(); cam(ctx, 540, 1000, 1.05 + 0.04 * math.sin(T * 40), 26 if bang else 4, T)
    A.wall(ctx, (45, 30, 40)); A.floor(ctx, 1500, (60, 40, 32))
    A.door(ctx, 240 + (math.sin(T * 120) * 18 if bang else 0), 400, 600, 1100, 0, 0)
    ctx.rectangle(240, 1492, 600, 14); fs(ctx, (1, 0.1, 0.05), 0)
    n = int(t / 0.42) + 1
    for k in range(min(n, 5)):
        random.seed(k); x0 = 300 + random.random() * 450; y0 = 600 + random.random() * 700
        pts = [(x0, y0)] + [(x0 + random.uniform(-60, 60), y0 + random.uniform(-80, 80)) for _ in range(3)]
        line(ctx, pts, (0.05, 0.02, 0.02), 6)
    ctx.restore(); glow(ctx, 540, 1500, 700, (1, 0.05, 0.02), 0.45); dark(ctx, 540, 1200, 1000, 0.8)
    if bang:
        random.seed(int(T * 30))
        for _ in range(40): ctx.set_source_rgba(0.8, 0.7, 0.6, 0.6); ell(ctx, random.uniform(200, 880), random.uniform(300, 1500), 3, 3); ctx.fill()
def s_GAME(ctx, T):
    pc = wt("N13", "errado", 2.5); mon = ease((T - pc - 0.1) / 0.6) if T > pc else 0.0
    two_faces(ctx, T, 0, monA=mon, tiltA=0.18 * mon)
def s_JUMP(ctx, T):
    a, b = SEG["JUMP"]; t = T - a
    if t < 0.9: two_faces(ctx, T, 0, monA=1.0, tiltA=0.25, lunge=ease(t / 0.35), labels=False)
    else: ctx.set_source_rgb(0, 0, 0); ctx.paint()
def s_N14(ctx, T):
    a, b = SEG["N14"]; t = T - a
    ctx.save(); cam(ctx, 560, 1280, 1.7, 0, T)
    A.floor(ctx, 1000); A.wall(ctx, (50, 55, 90), y1=1000)
    P.chinelo(ctx, 430, 1300, 260, -0.2, 0.0)
    fl = 1.0 - ease((t - 0.6) / 0.5); P.chinelo(ctx, 660, 1290, 260, 0.25, fl)
    hx = 950 - 280 * ease(t / 0.6); P.limb(ctx, [(1300, 1550), (hx + 60, 1330)], P.rgb(P.HOOD), 60); ell(ctx, hx + 40, 1320, 40, 40); fs(ctx, P.rgb(P.KSKIN), 6)
    ctx.restore(); dark(ctx, 560, 1200, 900, 0.85 - 0.3 * ease((t - 1.2) / 2.0))
def hug(ctx, T, mirror=False, zoom=1.0, fx=540, fy=1000, mon=0.0, eye_red=False):
    ctx.save(); cam(ctx, fx, fy, zoom, 0, T)
    ctx.set_source_rgb(0.28, 0.25, 0.35); ctx.paint()
    P.kid(ctx, 640, 1150, 1.9, T, look=(-0.5, -0.4), fear=0.1, blink=blink(T, 0.6), body=True, tears=1.0, smile=0.2, arms="up")
    face(ctx, 420, 900, 1.9, T, mouth_shape=lip("M15", T) if T < SEG["N16"][0] else lip("M17", T), mirror=mirror, look=(0.6, 0.3),
         blink=0.0 if eye_red else blink(T, 0.2), smile=0.8 + 0.2 * mon, monster=mon, tears=0.0 if (mon > 0 or T >= SEG['N16'][0]) else T, tilt=0.0, mole=12)
    limb = P.limb
    limb(ctx, [(240, 1500), (420, 1350), (700, 1330)], P.rgb((70, 90, 150)), 60); ell(ctx, 720, 1330, 30, 30); fs(ctx, P.rgb(P.SKIN), 6)
    ctx.restore()
def s_M15(ctx, T):
    a, b = SEG["M15"]; t = T - a; hug(ctx, T, mirror=True, zoom=1.0 + 0.1 * ease(t / 2.7))
    glow(ctx, 600, 700, 1100, (1.0, 0.85, 0.6), 0.25)
def s_N16(ctx, T):
    a, b = SEG["N16"]; t = T - a; te = wt("N16", "esquerdo", 2.6)
    u = ease(t / 2.2); mx = 420 - 95 * 0.52 * 1.9; my = 900 + 95 * 0.42 * 1.9
    hug(ctx, T, mirror=True, zoom=1.0 + 1.6 * u, fx=540 + (mx - 540) * u, fy=1000 + (my - 1000) * u)
    glow(ctx, 600, 700, 1100, (1.0, 0.85, 0.6), 0.2 * (1 - u)); dark(ctx, 540, 960, 1000, 0.5 * u)
def s_M17(ctx, T):
    a, b = SEG["M17"]; t = T - a
    ctx.save(); cam(ctx, 470, 880, 2.0 + 0.6 * ease(t / 3.2), 0, T)
    ctx.set_source_rgb(0.05, 0.03, 0.05); ctx.paint()
    face(ctx, 420, 900, 1.9, T, mouth_shape=lip("M17", T), mirror=True, look=(0.0, 0.0), blink=0, smile=1.0, monster=0.35 + 0.35 * ease(t / 3), tilt=0.2 + 0.1 * ease(t / 3), mole=12)
    ctx.restore(); glow(ctx, 540, 1200, 700, (1, 0.05, 0.05), 0.3); dark(ctx, 540, 900, 900 - 200 * ease(t / 3), 0.92)
def s_N18(ctx, T):
    two_faces(ctx, T, 0, red=True)

SC = {"N0": s_N0, "N1": s_N1, "N2": s_N2, "M3": s_M3, "N4": s_N4, "N6": s_N6, "N7": s_N7, "M8": s_M8, "N9": s_N9, "M10": s_M10,
      "M11": s_M11, "N12": s_GAME, "GAME": s_GAME, "N13": s_GAME, "JUMP": s_JUMP, "N14": s_N14, "M15": s_M15, "N16": s_N16, "M17": s_M17, "N18": s_N18}

def to_pil(surf):
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy(); return Image.fromarray(a[:, :, [2, 1, 0, 3]], "RGBA")
def T_(s, size, col=(255, 255, 255), st=10, font="anton"): return R.text_el(s, R.F(font, size), col, st)
def caderno(img, T):
    a, b = SEG["V5"]; img.alpha_composite(R.paper()); d = ImageDraw.Draw(img)
    d.text((190, 300), "Página 1", font=R.F("caveat", 120), fill=(30, 40, 110))
    lines = ["Chinelo virado,", "a mãe some."]; full = sum(len(l) for l in lines)
    n = int(full * max(0, min(1, (T - a) / ((b - a) * 0.85)))); y = 600
    for l in lines:
        d.text((190, y), l[:max(0, n)], font=R.F("caveat", 140), fill=(110, 10, 10)); n -= len(l); y += 230
    if T > b - 0.5: d.text((520, 1150), "— Vó Cida", font=R.F("caveat", 80), fill=(40, 40, 60))

def frame(T):
    k = next((k for k, a, b in reversed(J) if T >= a), "N0")
    if k == "V5":
        img = Image.new("RGBA", (W, H)); caderno(img, T)
        img.alpha_composite(Image.new("RGBA", (W, H), (60, 30, 0, int(60 * (1 - A.math.sin(T * 23) * 0.3)))))
    else:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); ctx.set_source_rgb(0, 0, 0); ctx.paint()
        SC[k](ctx, T); img = to_pil(surf)
    a, b = SEG[k]; t = T - a
    if k == "N0":
        R.paste(img, T_("SÓ UMA É A", 104), W / 2, 260, 1, 1 + 0.1 * max(0, 1 - T * 6), -2)
        band = Image.new("RGBA", (720, 170), R.RED + (255,)); ImageDraw.Draw(band).text((360, 80), "SUA MÃE", font=R.F("anton", 140), fill=(255, 255, 255), anchor="mm")
        R.paste(img, band, W / 2, 410, 1, 1 + 0.1 * max(0, 1 - T * 6), 2)
        for x, lab in ((280, "A"), (800, "B")): R.paste(img, T_(lab, 120, R.YEL), x, 1480, 1)
        if b - 0.22 <= T < b:  # susto subliminar
            img = Image.new("RGBA", (W, H), (0, 0, 0, 255)); s2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c2 = cairo.Context(s2)
            c2.set_source_rgb(0.3, 0, 0); c2.paint(); face(c2, 540, 900, 4.2, T, monster=1.0, mirror=True, tilt=0.2); img = to_pil(s2)
    if k == "N2" and T > wt("N2", "pintinha", 3.5) + 0.4:
        d = ImageDraw.Draw(img); d.ellipse((540 - 80, 960 - 80, 540 + 80, 960 + 80), outline=R.YEL, width=12)
        R.paste(img, T_("PINTA: LADO DIREITO", 84, R.YEL), W / 2, 1180, 1, R.back((T - wt("N2", "pintinha", 3.5) - 0.4) / 0.25))
    if k == "N7" and t >= 0.55: pass
    if k == "M8":
        for j in range(3):
            if t > j * 0.3: R.paste(img, T_("TOC", 120), 540 + (j - 1) * 230, 560 - j * 30, 1, 1.0, (-8, 6, -4)[j])
    if k == "M11":
        for j in range(min(5, int(t / 0.42) + 1)): R.paste(img, T_("BAM!", 130, R.RED), (300, 780, 420, 700, 540)[j], (500, 650, 1250, 1100, 820)[j], 1, 1.0, (-10, 8, -5, 12, 0)[j])
    if k in ("N12", "GAME", "N13", "N18"):
        R.paste(img, T_("QUAL É A", 100), W / 2, 230, 1, R.back((T - SEG["N12"][0]) / 0.3) if k != "N18" else 1)
        R.paste(img, T_("SUA MÃE?", 160, R.RED, 12), W / 2, 380, 1, R.back((T - SEG["N12"][0] - 0.15) / 0.3) if k != "N18" else 1)
        for x, lab in ((280, "A · PORTA"), (800, "B · COZINHA")): R.paste(img, T_(lab, 64, R.YEL, 8), x, 1490, 1)
    if k == "GAME":
        g0, g1 = SEG["GAME"]; left = 5 - int((T - g0) / 1.0); frac = (T - g0) % 1.0; d = ImageDraw.Draw(img); cx, cy, Rr = W / 2, 1680, 95
        d.ellipse((cx - Rr, cy - Rr, cx + Rr, cy + Rr), fill=(10, 10, 12), outline=(255, 255, 255), width=8)
        d.arc((cx - Rr, cy - Rr, cx + Rr, cy + Rr), -90, -90 + 360 * (1 - frac), fill=R.RED, width=14)
        R.paste(img, T_(str(max(1, left)), 120, (255, 255, 255), 6), cx, cy - 4, 1, 1.0 + 0.3 * max(0, 1 - frac * 5))
    if k == "N13":
        d = ImageDraw.Draw(img); td = wt("N13", "direito", 1.2); te = wt("N13", "errado", 2.5)
        mB = (800 + 2.05 * 95 * 0.52, 1000 + 2.05 * 95 * 0.42); mA = (280 - 2.05 * 95 * 0.52, 1000 + 2.05 * 95 * 0.42)
        if T > td: d.ellipse((mB[0] - 45, mB[1] - 45, mB[0] + 45, mB[1] + 45), outline=(60, 230, 90), width=10); R.paste(img, T_("CERTA", 60, (60, 230, 90), 8), mB[0], mB[1] + 90, 1)
        if T > te - 0.6 and T < te + 0.15: d.ellipse((mA[0] - 45, mA[1] - 45, mA[0] + 45, mA[1] + 45), outline=R.RED, width=10)
        if T > te: R.paste(img, T_("NÃO É ELA", 120, (255, 255, 255), 12, ), 280, 1660, 1, R.back((T - te) / 0.2), -6)
    if k == "JUMP" and t < 0.9:
        R.flash(img, T, a + 0.3, (255, 255, 255), 0.12, 230)
    if k == "N16" and T > wt("N16", "esquerdo", 2.6):
        d = ImageDraw.Draw(img); d.ellipse((540 - 110, 960 - 110, 540 + 110, 960 + 110), outline=R.RED, width=14)
        R.paste(img, T_("LADO ESQUERDO", 96, R.RED, 12), W / 2, 1230, 1, R.back((T - wt("N16", "esquerdo", 2.6)) / 0.2))
    if k == "N18":
        R.paste(img, T_("QUAL ERA A VERDADEIRA?", 74, (255, 255, 255), 10), W / 2, 1600, 1, R.back(t / 0.3))
        R.paste(img, T_("COMENTA  A  OU  B", 90, R.YEL, 10), W / 2, 1730, 1, R.back((t - 0.3) / 0.3))
    for kk in ("N1", "N4", "V5", "N6", "N7", "M8", "N9", "M10", "N12", "N14", "M15", "M17", "N18"):
        R.flash(img, T, SEG[kk][0], (255, 255, 255) if kk in ("N1", "M15") else (0, 0, 0), 0.12, 150 if kk in ("N1", "M15") else 255)
    if k == "M11": R.flash(img, T, a, R.RED, 0.15, 200)
    img.alpha_composite(R.vignette())
    R.paste(img, T_("O CADERNO DA VÓ · PÁGINA 1", 40, (255, 255, 255), 5, "bebas"), W / 2, 115, 0.85)
    if k not in ("N0", "JUMP", "N18"): R.caption(img, T)
    R.paste(img, R.text_el("história fictícia baseada no folclore · narração IA", R.fI(26), (230, 230, 230), 3), W / 2, H - 90, 0.8)
    if T > TOTAL - 2.6: R.paste(img, R.text_el("Música: Kevin MacLeod (incompetech.com) CC BY 4.0", R.fI(24), (230, 230, 230), 3), W / 2, H - 140, 0.8)
    return img.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "prev":
        ts = [float(x) for x in sys.argv[2:]]; ims = [frame(t).resize((270, 480)) for t in ts]
        c = Image.new("RGB", (270 * min(6, len(ims)), 480 * ((len(ims) + 5) // 6)))
        for i, im in enumerate(ims): c.paste(im, ((i % 6) * 270, (i // 6) * 480))
        c.save("/tmp/claude-0/v3_prev.jpg", quality=85)
    else:
        k, K = int(sys.argv[2]), int(sys.argv[3]); n = int(TOTAL * FPS); a, b = n * k // K, n * (k + 1) // K
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", f"/home/claude/cad2/a{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait()
