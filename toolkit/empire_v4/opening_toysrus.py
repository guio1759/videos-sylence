"""Abertura animada ilustrada do longo Toys R Us (usuário 24/12/2026: "que início feio e horrível, faz um bagulho mais foda,
com mais animações, mais desenho, muito mais bonito"). Tudo desenhado (sem foto): loja de brinquedos à noite com letras em
blocos caindo e faixa EVERYTHING MUST GO, grade de 735 lojinhas apagando, contador de empregos, pote de moedas do lucro sendo
drenado pelos juros, "?" de blocos de brinquedo e um TABULEIRO com peão andando pelos capítulos.
Uso: python3 opening.py f0 f1 saida.mp4   (30 fps, 1920x1080; tempos das frases de out/c0/segs.json)"""
import sys, math, random, functools, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H, FPS = 1920, 1080, 30
FD = "/home/claude/vs/assets/fonts/"
def font(name, size, w=None):
    f = ImageFont.truetype(FD + name, int(size))
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
@functools.lru_cache(64)
def BOW(s): return font("v3/BowlbyOne-Regular.ttf", s)
@functools.lru_cache(64)
def IT(s, w=800): return font("v3/InterTight[wght].ttf", s, w)
@functools.lru_cache(64)
def CAV(s): return font("Caveat-Bold.ttf", s, 700)

def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(u): u = cl(u); return u * u * (3 - 2 * u)
def eout(u): u = cl(u); return 1 - (1 - u) ** 3
def eob(u, s=1.7):
    u = cl(u); u -= 1; return u * u * ((s + 1) * u + s) + 1
def bounce(u):
    u = cl(u)
    if u < 1 / 2.75: return 7.5625 * u * u
    if u < 2 / 2.75: u -= 1.5 / 2.75; return 7.5625 * u * u + .75
    if u < 2.5 / 2.75: u -= 2.25 / 2.75; return 7.5625 * u * u + .9375
    u -= 2.625 / 2.75; return 7.5625 * u * u + .984375
def lerp(a, b, u): return a + (b - a) * u
def mixc(a, b, u): return tuple(int(lerp(x, y, cl(u))) for x, y in zip(a, b))

NAVY = (10, 16, 44); NAVY2 = (36, 40, 96); GOLD = (255, 196, 40); RED = (226, 36, 44); CREAM = (250, 244, 228)
TOY = [(226, 36, 44), (255, 160, 0), (40, 170, 70), (30, 110, 220), (150, 60, 200), (255, 205, 0)]
INK = (34, 30, 40)

def ss(w, h): return Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
def down(im): return im.resize((im.width // 2, im.height // 2), Image.LANCZOS)

def shadow_of(im, off=(10, 14), blur=10, op=150):
    sh = Image.new("RGBA", (im.width + 60, im.height + 60), (0, 0, 0, 0)); sh.paste((0, 0, 0, op), (30 + off[0], 30 + off[1]), im.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(blur)); sh.alpha_composite(im, (30, 30)); return sh

def paste_c(img, sp, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0.01: return
    s = sp
    if abs(scale - 1) > 0.01: s = s.resize((max(1, int(s.width * scale)), max(1, int(s.height * scale))), Image.BILINEAR)
    if abs(rot) > 0.2: s = s.rotate(rot, expand=True, resample=Image.BICUBIC)
    if alpha < 0.99:
        a = s.split()[3].point(lambda v: int(v * alpha)); s = s.copy(); s.putalpha(a)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))

def text_sprite(s, f, fill, stroke=0, sfill=(0, 0, 0), shadow=True):
    bb = f.getbbox(s, stroke_width=stroke); w, h = bb[2] - bb[0] + 20, bb[3] - bb[1] + 20
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10 - bb[0], 10 - bb[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill)
    return shadow_of(im, (6, 8), 8, 140) if shadow else im

@functools.lru_cache(32)
def block(ch, size, ci):
    col = TOY[ci % len(TOY)]; S = size * 2; pad = 20; im = Image.new("RGBA", (S + pad * 2 + S // 8, S + pad * 2 + S // 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dk = tuple(int(c * .55) for c in col); lt = tuple(min(255, int(c * 1.2 + 50)) for c in col); dep = S // 9
    d.rounded_rectangle((pad + dep, pad + dep, pad + S + dep, pad + S + dep), S // 6, fill=dk + (255,))
    d.rounded_rectangle((pad, pad, pad + S, pad + S), S // 6, fill=col + (255,))
    d.rounded_rectangle((pad + S * .08, pad + S * .08, pad + S * .92, pad + S * .92), S // 8, outline=lt + (255,), width=max(3, S // 30))
    d.ellipse((pad + S * .14, pad + S * .06, pad + S * .6, pad + S * .26), fill=(255, 255, 255, 60))
    if ch: d.text((pad + S / 2, pad + S / 2 + S * .03), ch, font=BOW(int(S * .66)), fill=(255, 255, 255), anchor="mm", stroke_width=max(3, S // 26), stroke_fill=dk)
    return shadow_of(down(im), (6, 9), 7, 150)

# ======================= cena A: a loja à noite =======================
RNG = random.Random(7)
@functools.lru_cache(1)
def store_bg():
    im = Image.new("RGB", (W * 2, H * 2)); d = ImageDraw.Draw(im)
    for y in range(H * 2):
        u = y / (H * 2); d.line((0, y, W * 2, y), fill=mixc((6, 10, 34), (52, 46, 110), u ** 1.3))
    for _ in range(260):
        x, y, r = RNG.randint(0, W * 2), RNG.randint(0, int(H * 1.1)), RNG.choice((1, 1, 2, 2, 3))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 230))
    g = Image.new("L", (W * 2, H * 2), 0); ImageDraw.Draw(g).ellipse((3200, 120, 3640, 560), fill=150); g = g.filter(ImageFilter.GaussianBlur(70))
    im.paste((255, 240, 200), (0, 0), g); d.ellipse((3330, 250, 3510, 430), fill=(255, 248, 225)); d.ellipse((3380, 230, 3540, 400), fill=mixc((6, 10, 34), (52, 46, 110), .1))
    # cidade ao fundo
    x = 0
    while x < W * 2:
        bw, bh = RNG.randint(120, 300), RNG.randint(220, 620); d.rectangle((x, 1380 - bh, x + bw, 1400), fill=(22, 24, 62))
        for wy in range(1380 - bh + 30, 1380, 60):
            for wx in range(x + 20, x + bw - 20, 50):
                if RNG.random() < .25: d.rectangle((wx, wy, wx + 18, wy + 26), fill=(255, 214, 120))
        x += bw + RNG.randint(10, 40)
    # chão molhado
    for y in range(1400, H * 2):
        u = (y - 1400) / (H * 2 - 1400); d.line((0, y, W * 2, y), fill=mixc((40, 40, 80), (12, 12, 30), u))
    for _ in range(70):
        y = RNG.randint(1600, H * 2); x = RNG.randint(0, W * 2); d.line((x, y, x + RNG.randint(80, 300), y), fill=(70, 70, 130), width=3)
    # prédio da loja
    bx0, bx1, by0, by1 = 760, 3080, 620, 1520
    d.rectangle((bx0 + 30, by0 + 30, bx1 + 30, by1 + 30), fill=(8, 8, 24))
    d.rectangle((bx0, by0, bx1, by1), fill=(232, 220, 200)); d.rectangle((bx0, by0, bx1, by0 + 60), fill=(200, 60, 60))
    for k in range(bx0, bx1, 90): d.rectangle((k, by0 + 14, k + 40, by0 + 46), fill=(255, 210, 60))
    d.rectangle((bx0, by1 - 40, bx1, by1), fill=(160, 140, 120))
    return im, (bx0, by0, bx1, by1)

def win_sprite(lit, w=560, h=460, kind=0):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, h), fill=(90, 70, 60, 255))
    inner = (255, 214, 120) if lit else (36, 40, 70)
    d.rectangle((16, 16, w - 16, h - 16), fill=inner + (255,))
    if lit:
        g = Image.new("L", (w, h), 0); ImageDraw.Draw(g).ellipse((w * .1, h * .1, w * .9, h * 1.1), fill=120); im.paste((255, 250, 220), (0, 0), g.filter(ImageFilter.GaussianBlur(40)))
    sil = (120, 70, 30) if lit else (20, 22, 44)
    if kind == 0:  # ursinho
        cx, cy = w * .32, h * .62; d.ellipse((cx - 70, cy - 40, cx + 70, cy + 120), fill=sil); d.ellipse((cx - 55, cy - 140, cx + 55, cy - 30), fill=sil)
        d.ellipse((cx - 70, cy - 160, cx - 30, cy - 115), fill=sil); d.ellipse((cx + 30, cy - 160, cx + 70, cy - 115), fill=sil)
        d.polygon([(w * .62, h * .85), (w * .7, h * .3), (w * .78, h * .85)], fill=sil); d.ellipse((w * .66, h * .22, w * .74, h * .34), fill=sil)  # foguete
    else:  # bola + trem
        d.ellipse((w * .15, h * .5, w * .42, h * .86), fill=sil); d.rectangle((w * .5, h * .62, w * .88, h * .82), fill=sil)
        d.rectangle((w * .5, h * .5, w * .62, h * .62), fill=sil)
        for x in (w * .56, w * .7, w * .82): d.ellipse((x - 22, h * .8, x + 22, h * .88), fill=sil)
    d.line((w / 2, 16, w / 2, h - 16), fill=(90, 70, 60), width=10)
    return im

@functools.lru_cache(4)
def store_layers(lit):
    bg, (bx0, by0, bx1, by1) = store_bg(); im = bg.convert("RGBA")
    im.alpha_composite(win_sprite(lit, kind=0), (bx0 + 160, by0 + 360)); im.alpha_composite(win_sprite(lit, kind=1), (bx1 - 720, by0 + 360))
    d = ImageDraw.Draw(im); dx0, dx1 = (bx0 + bx1) // 2 - 230, (bx0 + bx1) // 2 + 230
    d.rectangle((dx0 - 30, by0 + 300, dx1 + 30, by1 - 40), fill=(90, 70, 60))
    d.rectangle((dx0, by0 + 330, dx1, by1 - 40), fill=(255, 222, 140) if lit else (40, 44, 80)); d.line(((dx0 + dx1) // 2, by0 + 330, (dx0 + dx1) // 2, by1 - 40), fill=(90, 70, 60), width=12)
    if lit:  # luz da porta refletida no chão
        g = Image.new("L", im.size, 0); ImageDraw.Draw(g).polygon([(dx0, by1), (dx1, by1), (dx1 + 400, H * 2), (dx0 - 400, H * 2)], fill=90)
        im.paste((255, 220, 140, 255), (0, 0), g.filter(ImageFilter.GaussianBlur(50)))
    return down(im)

@functools.lru_cache(1)
def banner_sprite():
    w, h = 1500, 230; im = ss(w, h); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w * 2, h * 2), fill=(214, 22, 32, 255)); d.rectangle((14, 14, w * 2 - 14, h * 2 - 14), outline=(255, 235, 235, 255), width=8)
    d.text((w, h + 6), "EVERYTHING MUST GO", font=BOW(176), fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(140, 10, 20))
    for gx in (40, w * 2 - 40): d.ellipse((gx - 16, 24, gx + 16, 56), fill=(230, 230, 230))
    return down(im)

@functools.lru_cache(1)
def sale_sprite():
    im = ss(230, 150); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 460, 300), 30, fill=(255, 220, 0, 255), outline=(30, 30, 30, 255), width=8)
    d.text((230, 110), "70%", font=BOW(130), fill=(214, 22, 32), anchor="mm"); d.text((230, 230), "OFF", font=BOW(90), fill=(30, 30, 30), anchor="mm")
    return shadow_of(down(im), (5, 7), 6, 140)

RAIN = [(RNG.uniform(0, W), RNG.uniform(0, H), RNG.uniform(900, 1400)) for _ in range(150)]

def scene_A(t):
    lit = t < 5.95
    base = store_layers(True).copy()
    if t > 5.6:  # luzes apagando uma a uma (pisca)
        off = store_layers(False)
        u = cl((t - 5.6) / 0.9); fl = 1.0 if u > .85 else (0.0 if (int(t * 22) % 3) else 0.6 * u + .3)
        base = Image.blend(base, off, fl)
    img = base
    bx0, by0, bx1, by1 = [v // 2 for v in store_bg()[1]]; cx = (bx0 + bx1) / 2
    # letras em bloco caindo no telhado
    for i, ch in enumerate("TOYS"):
        t0 = 0.0 + i * 0.16; u = bounce((t + 1.3 - t0) / 0.7)
        y = lerp(-200, by0 - 70, u); x = cx + (i - 1.5) * 168
        paste_c(img, block(ch, 150, i), x, y, 1.0, (i % 2 * 2 - 1) * 4 * (1 - u * .4))
    st = block("★", 96, 5) if False else None
    # placas de 70% nas vitrines (3.5 s)
    for k, (x, y) in enumerate(((bx0 + 260, by0 + 230), (bx1 - 210, by0 + 230))):
        u = eob((t - 3.5 - k * .2) / .35); paste_c(img, sale_sprite(), x, y, u, -8 + 16 * k)
    # faixa desenrolando
    if t > 4.85:
        u = eout((t - 4.85) / 0.55); b = banner_sprite(); hh = max(2, int(b.height * u)); part = b.crop((0, 0, b.width, hh))
        sway = math.sin((t - 4.85) * 5) * 2.2 * math.exp(-(t - 4.85) * 1.2)
        paste_c(img, part, cx, by0 + 40 + hh / 2, 1.0, sway - 2)
    # chuva
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for (x, y, v) in RAIN:
        yy = (y + v * t) % (H + 80) - 40; xx = (x - 0.18 * v * t) % W; dl.line((xx, yy, xx - 10, yy + 34), fill=(200, 210, 255, 90), width=2)
    img.alpha_composite(lay)
    # câmera: push-in lento
    z = 1 + 0.07 * ease(t / 6.8)
    if t > 6.45: z += 2.5 * ease((t - 6.45) / 0.35)  # mergulho na porta (transição)
    img = zoom(img, z * 1.14, cx / W, 0.5)
    # anotação à mão
    if t > 1.9:
        u = ease((t - 1.9) / 0.4); d = ImageDraw.Draw(img); s = "spring 2018"
        f = CAV(84); d.text((120, 150), s[:int(len(s) * u)], font=f, fill=(255, 230, 120))
        if u >= 1: d.line((140, 245, 140 + f.getlength(s), 238), fill=(255, 230, 120), width=5)
    # gancho no frame 0
    if t < 2.0:
        a = 1 - ease((t - 1.6) / 0.4); d = ImageDraw.Draw(img)
        g1 = text_sprite("$457M", BOW(200), GOLD, 8, (40, 20, 0)); g2 = text_sprite("OF $460M. GONE.", BOW(70), (255, 255, 255), 0)
        x = 90 - 600 * (1 - a)
        img.alpha_composite(g1, (int(x), 300)); bw = g2.width + 10
        ImageDraw.Draw(img).rectangle((x + 20, 300 + g1.height - 10, x + 20 + bw, 300 + g1.height + 90), fill=RED)
        img.alpha_composite(g2, (int(x + 18), 300 + g1.height - 12))
    if t > 6.55: img = Image.blend(img, Image.new("RGBA", (W, H), (255, 236, 190, 255)), ease((t - 6.55) / 0.2))
    return img

def zoom(img, z, fx=0.5, fy=0.5):
    if z <= 1.001: return img
    w, h = W / z, H / z; x0 = cl(fx * W - w / 2, 0, W - w); y0 = cl(fy * H - h / 2, 0, H - h)
    return img.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BILINEAR)

# ======================= cena B: 735 lojinhas apagando =======================
@functools.lru_cache(2)
def mini_store(lit):
    im = ss(40, 36); d = ImageDraw.Draw(im)
    body = (240, 228, 206) if lit else (70, 74, 100); roof = TOY[0] if lit else (80, 60, 70)
    d.polygon([(4, 30), (40, 4), (76, 30)], fill=roof); d.rectangle((10, 28, 70, 70), fill=body)
    d.rectangle((30, 44, 50, 70), fill=(255, 210, 90) if lit else (34, 36, 60))
    if lit: d.rectangle((14, 36, 26, 48), fill=(255, 210, 90)); d.rectangle((54, 36, 66, 48), fill=(255, 210, 90))
    return down(im)

GX, GY, CW, CH = 35, 21, 48, 40
X0G = (W - GX * CW) / 2 + CW / 2; Y0G = 250
ORDER = sorted(range(GX * GY), key=lambda k: (math.hypot(k % GX - GX / 2, (k // GX - GY / 2) * 1.6) + random.Random(k).random() * 2.5))
RANK = {k: i for i, k in enumerate(ORDER)}

@functools.lru_cache(1)
def dark_bg():
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H): d.line((0, y, W, y), fill=mixc((14, 18, 46), (6, 8, 24), y / H))
    g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse((W * .15, H * .1, W * .85, H * 1.1), fill=60); im.paste((60, 70, 150), (0, 0), g.filter(ImageFilter.GaussianBlur(160)))
    return im.convert("RGBA")

def person(col):
    im = ss(26, 52); d = ImageDraw.Draw(im); d.ellipse((14, 0, 38, 24), fill=col); d.rounded_rectangle((8, 26, 44, 74), 10, fill=col)
    d.rectangle((12, 70, 22, 104), fill=col); d.rectangle((30, 70, 40, 104), fill=col); return down(im)

def counter(img, val, label, x, y, col, size=170, sub=None):
    s = f"{int(round(val)):,}"
    sp = text_sprite(s, BOW(size), col, 6, (20, 10, 0)); img.alpha_composite(sp, (int(x - sp.width / 2), int(y - sp.height / 2)))
    if label:
        lb = text_sprite(label, IT(46, 800), (235, 235, 245), 0); img.alpha_composite(lb, (int(x - lb.width / 2), int(y + sp.height / 2 - 20)))

def scene_B(t):  # t relativo a 6.75
    T = t + 6.75; img = dark_bg().copy()
    off_t0, off_t1 = 7.35, 9.0
    dim = 1 - 0.75 * ease((T - 9.3) / 0.5)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for k in range(GX * GY):
        gx, gy = k % GX, k // GX; r = RANK[k] / (GX * GY)
        pop = eob((t - r * 0.45) / 0.3)
        if pop <= 0: continue
        lit = T < off_t0 + r * (off_t1 - off_t0)
        x = X0G + gx * CW; y = Y0G + gy * CH
        paste_c(lay, mini_store(lit), x, y, pop)
    if dim < 1: a = lay.split()[3].point(lambda v: int(v * dim)); lay.putalpha(a)
    img.alpha_composite(lay)
    # contador de lojas
    if T < 9.6:
        u = ease((T - 7.2) / 1.6); a = 1 - ease((T - 9.3) / .3)
        top = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); counter(top, 735 * u, "STORES CLOSED", W / 2, 100, GOLD, 150)
        if a < 1: top.putalpha(top.split()[3].point(lambda v: int(v * a)))
        img.alpha_composite(top, (0, -10))
    # 33,000 empregos + bonequinhos saindo
    if T > 9.45 and T < 12.4:
        a = ease((T - 9.45) / .3) * (1 - ease((T - 12.1) / .3))
        lay2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); counter(lay2, 33000 * ease((T - 9.7) / 1.4), "PEOPLE LOST THEIR JOBS", W / 2, H * .36, (255, 255, 255), 230)
        P = person((255, 205, 90))
        for i in range(33):
            st = 10.1 + i * 0.045; u = ease((T - st) / 0.5)
            if u <= 0: continue
            x = W * .14 + i * (W * .72 / 32); y = H * .74 + (1 - u) * 60
            walk = max(0, T - 11.4) * 260 * (0.6 + (i % 5) * .12)
            paste_c(lay2, P, x + walk, y + math.sin(T * 14 + i) * 3 * (walk > 0), 1.0, 0, u)
        d2 = ImageDraw.Draw(lay2); d2.text((W * .14, H * .84), "each figure = 1,000 people", font=CAV(52), fill=(255, 220, 140))
        lay2.putalpha(lay2.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay2)
    # régua 1948 -> 2018 que quebra
    if T > 12.15:
        a = ease((T - 12.15) / .3); d = ImageDraw.Draw(img); x0, x1, y = W * .1, W * .9, H * .5
        u = ease((T - 12.25) / 1.4); xe = lerp(x0, x1, u)
        d.line((x0, y, xe, y), fill=(255, 255, 255), width=8)
        for k, yr in enumerate(range(1948, 2019, 10)):
            xx = lerp(x0, x1, (yr - 1948) / 70)
            if xx <= xe: d.line((xx, y - 22, xx, y + 22), fill=(255, 255, 255), width=5); d.text((xx, y + 60), str(yr), font=IT(40, 700), fill=(220, 220, 235), anchor="mm")
        if u >= 1: d.text((x1, y + 60), "2018", font=IT(40, 800), fill=GOLD, anchor="mm")
        sp = text_sprite("70 YEARS", BOW(130), GOLD, 6, (30, 15, 0)); img.alpha_composite(sp, (int(W / 2 - sp.width / 2), int(H * .18)))
        if T > 13.7:  # GONE: X vermelho à mão + texto
            v = ease((T - 13.7) / .35); r = 70
            d.line((x1 - r, y - r, x1 - r + 2 * r * v, y - r + 2 * r * v), fill=RED, width=14)
            if v >= 1: d.line((x1 + r, y - r, x1 + r - 2 * r * ease((T - 14.05) / .25), y - r + 2 * r * ease((T - 14.05) / .25)), fill=RED, width=14)
            d.text((x1 - 40, y + 140), "gone in a few months", font=CAV(76), fill=(255, 110, 110), anchor="rm")
    return img

# ======================= cena C: pote de moedas =======================
@functools.lru_cache(1)
def paper_bg():
    rng = np.random.default_rng(3); n = rng.normal(0, 7, (H // 4, W // 4)).astype(np.float32)
    n = np.array(Image.fromarray(n).resize((W, H), Image.BICUBIC))
    base = np.array(CREAM, np.float32)[None, None, :] + n[..., None]
    yy, xx = np.mgrid[0:H, 0:W]; v = 1 - 0.18 * (((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 2.2
    return Image.fromarray(np.clip(base * v[..., None], 0, 255).astype(np.uint8)).convert("RGBA")

@functools.lru_cache(1)
def coin():
    im = ss(30, 30); d = ImageDraw.Draw(im); d.ellipse((2, 2, 58, 58), fill=(196, 140, 20)); d.ellipse((6, 4, 56, 54), fill=(255, 205, 60))
    d.ellipse((12, 10, 50, 48), outline=(214, 160, 30), width=3); d.text((31, 30), "$", font=BOW(30), fill=(200, 140, 20), anchor="mm"); d.ellipse((14, 10, 28, 20), fill=(255, 245, 200))
    return down(im)

JX, JY, JW, JH = 640, 690, 440, 500   # centro e tamanho do pote
VX, VY = 1520, 640                      # cofre dos credores
COINS = [(random.Random(i).uniform(-150, 150), random.Random(i * 7).uniform(0, 1), random.Random(i * 3).uniform(-40, 40)) for i in range(70)]

def jar_layer(level, glow=0.0):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = JX - JW / 2, JY - JH / 2, JX + JW / 2, JY + JH / 2
    # moedas dentro (nível)
    top = y1 - 20 - (JH - 60) * level
    if level > 0.003:
        d.rounded_rectangle((x0 + 18, top, x1 - 18, y1 - 18), 40, fill=(240, 180, 30, 255))
        rr = random.Random(5)
        for k in range(int(220 * level) + 3):
            cx, cy = rr.uniform(x0 + 40, x1 - 40), rr.uniform(top + 12, y1 - 36); d.ellipse((cx - 22, cy - 9, cx + 22, cy + 9), fill=(255, 214, 80), outline=(190, 130, 20), width=2)
    # vidro
    d.rounded_rectangle((x0, y0, x1, y1), 50, outline=(120, 150, 170, 255), width=10)
    d.rounded_rectangle((x0 - 20, y0 - 50, x1 + 20, y0 + 10), 18, fill=(110, 90, 80, 255))
    d.line((x0 + 50, y0 + 60, x0 + 50, y1 - 80), fill=(255, 255, 255, 120), width=14)
    d.text((JX, y0 + 90), "TOYS R US · 2016", font=IT(34, 800), fill=(70, 70, 80, 255), anchor="mm")
    return im

@functools.lru_cache(1)
def vault():
    im = ss(420, 460); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 840, 920), 50, fill=(52, 56, 70, 255)); d.rounded_rectangle((40, 40, 800, 880), 40, fill=(78, 84, 104, 255))
    d.ellipse((220, 300, 620, 700), fill=(52, 56, 70, 255)); d.ellipse((260, 340, 580, 660), outline=(200, 200, 210, 255), width=16)
    for a in range(0, 360, 60):
        r = math.radians(a); d.line((420, 500, 420 + 150 * math.cos(r), 500 + 150 * math.sin(r)), fill=(200, 200, 210, 255), width=18)
    d.text((420, 150), "LENDERS", font=BOW(110), fill=(255, 255, 255), anchor="mm")
    return shadow_of(down(im), (10, 14), 12, 160)

def pipe_pt(u):  # arco do pote até o cofre
    x0, y0 = JX + JW / 2 - 10, JY + JH / 2 - 120; x2, y2 = VX - 150, VY - 40; cx, cy = (x0 + x2) / 2, JY - 420
    return ((1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx + u * u * x2, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy + u * u * y2)

def scene_C(t):  # t relativo a 15.22
    T = t + 15.22; img = paper_bg().copy(); d = ImageDraw.Draw(img)
    # título do trecho
    s = "the part most people never hear"; u = ease((T - 15.35) / 1.2)
    if T < 19.9: d.text((110, 90), s[:int(len(s) * u)], font=CAV(80), fill=mixc((60, 60, 70), CREAM, ease((T - 19.5) / 0.4)))
    fill_u = ease((T - 19.8) / 3.0); drain_u = ease((T - 23.5) / 2.6)
    level = 0.92 * fill_u * (1 - 0.993 * drain_u)
    ju = eob((T - 15.5) / 0.5); jl = jar_layer(level)
    if ju < 1: jl = zoom_center(jl, ju, JX, JY + JH / 2)
    img.alpha_composite(jl)
    # moedas caindo dentro do pote
    if 19.6 < T < 23.2:
        for i, (dx, ph, rot) in enumerate(COINS):
            st = 19.7 + ph * 2.8; v = (T - st) / 0.55
            if 0 <= v <= 1:
                y = lerp(-60, JY + JH / 2 - 40 - (JH - 60) * level, v * v); paste_c(img, coin(), JX + dx, y, 1.0, rot + v * 200)
    # contador do lucro
    if T > 19.7:
        a = ease((T - 19.7) / .3); val = 460 * ease((T - 20.4) / 1.9)
        sp = text_sprite(f"${int(round(val))}M", BOW(130), (30, 140, 70), 0); img.alpha_composite(sp, (int(JX - sp.width / 2), int(JY - JH / 2 - 330)))
        d.text((JX, JY - JH / 2 - 100), "operating profit", font=CAV(64), fill=(30, 120, 60), anchor="mm")
    # cano + cofre + moedas indo embora
    if T > 23.0:
        a = ease((T - 23.0) / .4)
        pts = [pipe_pt(k / 40) for k in range(int(41 * a))]
        if len(pts) > 1: d.line(pts, fill=(90, 96, 110), width=46, joint="curve"); d.line(pts, fill=(140, 146, 160), width=30, joint="curve")
        paste_c(img, vault(), VX, VY, eob((T - 23.1) / .45))
        if a >= 1:
            lbl = "INTEREST"; px, py = pipe_pt(0.5); d.text((px, py - 70), lbl, font=BOW(64), fill=RED, anchor="mm")
        for i in range(60):
            st = 23.55 + (i / 60) * 2.5; v = (T - st) / 0.8
            if 0 <= v <= 1: x, y = pipe_pt(v); paste_c(img, coin(), x, y - 4, 0.9, v * 360)
        if T > 23.4:
            val = 457 * ease((T - 23.6) / 2.4); sp = text_sprite(f"-${int(round(val))}M", BOW(120), RED, 0)
            img.alpha_composite(sp, (int(VX - sp.width / 2), int(VY + 250)))
    if T > 26.3:  # post-it "$3M left"
        u = eob((T - 26.3) / .35); pi = Image.new("RGBA", (300, 220), (0, 0, 0, 0)); dp = ImageDraw.Draw(pi)
        dp.rectangle((0, 0, 300, 220), fill=(255, 236, 110, 255)); dp.text((150, 75), "left:", font=CAV(70), fill=(60, 50, 40), anchor="mm"); dp.text((150, 150), "$3M", font=CAV(96), fill=RED, anchor="mm")
        paste_c(img, shadow_of(pi, (6, 9), 8, 120), JX - 330, JY + 90, u, 8)
    return img

def zoom_center(lay, s, cx, cy):
    if s <= 0.01: return Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sm = lay.resize((int(W * s), int(H * s)), Image.BILINEAR); out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(sm, (int(cx - cx * s), int(cy - cy * s))); return out

# ======================= cena D: "?" de blocos =======================
@functools.lru_cache(1)
def qmask():
    m = Image.new("L", (9, 13), 0); d = ImageDraw.Draw(m)
    f = BOW(14); d.text((4.5, 6.5), "?", font=f, fill=255, anchor="mm")
    big = Image.new("L", (90, 130), 0); ImageDraw.Draw(big).text((45, 62), "?", font=BOW(140), fill=255, anchor="mm")
    sm = big.resize((9, 13), Image.BOX); return [(x, y) for y in range(13) for x in range(9) if sm.getpixel((x, y)) > 110]

def scene_D(t):  # t relativo a 27.02
    T = t + 27.02; img = dark_bg().copy(); cells = qmask(); S = 62
    x0 = W / 2 - 4.5 * S + S / 2 - 260; y0 = H / 2 - 6.5 * S + S / 2
    for i, (gx, gy) in enumerate(sorted(cells, key=lambda c: -c[1])):
        st = i * 0.028; u = bounce((t - st) / 0.55)
        if t - st < 0: continue
        paste_c(img, block("", S - 6, (gx + gy) % 5), x0 + gx * S, lerp(-120, y0 + gy * S, u))
    if T > 28.3:
        u = eob((T - 28.3) / .4); sp = text_sprite("WHO GOT", BOW(120), (255, 255, 255), 0); sp2 = text_sprite("PAID FIRST?", BOW(120), GOLD, 0)
        paste_c(img, sp, W * .66, H * .42, u); paste_c(img, sp2, W * .66, H * .58, eob((T - 28.5) / .4))
    if t > 2.75:  # blocos caem / clarão para o tabuleiro
        img = Image.blend(img, Image.new("RGBA", (W, H), (255, 255, 255, 255)), ease((t - 2.75) / 0.34))
    return img

# ======================= cena E: tabuleiro =======================
BW_ = 4200
def path_xy(s):
    return (260 + s * (BW_ - 620), 600 + 190 * math.sin(s * math.pi * 3.2))
NSQ = 70
STOPS = [(0.06, "1957", "THE TOY\nSUPERMARKET", "store"), (0.30, "2000", "THE AMAZON\nDEAL", "box"), (0.54, "2005", "THE $6.6B\nBUYOUT", "bag"),
         (0.76, "2017", "THE LAST\nCHRISTMAS", "gift"), (0.96, "2026", "120 NEW\nSTORES", "new")]

def icon(kind, S=220):
    im = ss(S, S); d = ImageDraw.Draw(im); s = S * 2
    if kind in ("store", "new"):
        d.polygon([(s * .1, s * .45), (s * .5, s * .15), (s * .9, s * .45)], fill=TOY[0] if kind == "store" else TOY[2]); d.rectangle((s * .18, s * .43, s * .82, s * .85), fill=(245, 235, 215))
        d.rectangle((s * .42, s * .58, s * .58, s * .85), fill=(255, 205, 80)); d.rectangle((s * .24, s * .5, s * .36, s * .62), fill=(120, 190, 255)); d.rectangle((s * .64, s * .5, s * .76, s * .62), fill=(120, 190, 255))
        if kind == "new":
            for (x, y) in ((.12, .18), (.86, .12), (.9, .7)): d.text((s * x, s * y), "✦", font=IT(int(s * .16)), fill=GOLD, anchor="mm") if False else d.ellipse((s * x - 14, s * y - 14, s * x + 14, s * y + 14), fill=GOLD)
    elif kind == "box":
        d.polygon([(s * .2, s * .35), (s * .5, s * .22), (s * .8, s * .35), (s * .5, s * .48)], fill=(222, 180, 120)); d.polygon([(s * .2, s * .35), (s * .5, s * .48), (s * .5, s * .85), (s * .2, s * .72)], fill=(196, 150, 90))
        d.polygon([(s * .5, s * .48), (s * .8, s * .35), (s * .8, s * .72), (s * .5, s * .85)], fill=(170, 126, 70)); d.line((s * .35, s * .28, s * .65, s * .42), fill=(240, 230, 200), width=int(s * .04))
    elif kind == "bag":
        d.ellipse((s * .2, s * .32, s * .8, s * .88), fill=(120, 170, 80)); d.polygon([(s * .38, s * .34), (s * .3, s * .14), (s * .7, s * .14), (s * .62, s * .34)], fill=(110, 160, 72))
        d.text((s * .5, s * .62), "$", font=BOW(int(s * .34)), fill=(240, 250, 230), anchor="mm")
    elif kind == "gift":
        d.rectangle((s * .2, s * .42, s * .8, s * .86), fill=TOY[0]); d.rectangle((s * .16, s * .32, s * .84, s * .44), fill=(240, 60, 70)); d.rectangle((s * .45, s * .32, s * .55, s * .86), fill=GOLD)
        d.ellipse((s * .3, s * .16, s * .5, s * .34), outline=GOLD, width=int(s * .04)); d.ellipse((s * .5, s * .16, s * .7, s * .34), outline=GOLD, width=int(s * .04))
    return down(im)

@functools.lru_cache(1)
def board():
    im = Image.new("RGB", (BW_ * 2, H * 2)); d = ImageDraw.Draw(im)
    for y in range(H * 2): d.line((0, y, BW_ * 2, y), fill=mixc((40, 150, 90), (20, 100, 60), y / (H * 2)))
    rr = random.Random(2)
    for _ in range(900):  # textura de feltro
        x, y = rr.randint(0, BW_ * 2), rr.randint(0, H * 2); d.ellipse((x, y, x + 5, y + 5), fill=(56, 166, 104))
    for k in range(NSQ):
        s = k / (NSQ - 1); x, y = path_xy(s); x, y = x * 2, y * 2; c = TOY[k % 5]
        d.rounded_rectangle((x - 58 + 8, y - 58 + 12, x + 58 + 8, y + 58 + 12), 22, fill=(16, 70, 40))
        d.rounded_rectangle((x - 58, y - 58, x + 58, y + 58), 22, fill=c, outline=(255, 255, 255), width=8)
    im = down(im).convert("RGBA")
    for (s, yr, lbl, kind) in STOPS:
        x, y = path_xy(s); dd = ImageDraw.Draw(im)
        dd.ellipse((x - 150 + 8, y - 150 + 14, x + 150 + 8, y + 150 + 14), fill=(16, 70, 40)); dd.ellipse((x - 150, y - 150, x + 150, y + 150), fill=(255, 250, 238), outline=(255, 255, 255), width=8)
        paste_c(im, icon(kind), x, y - 10)
        ly = y - 290 if math.sin(s * math.pi * 3.2) > 0 else y + 210
        tg = Image.new("RGBA", (420, 190), (0, 0, 0, 0)); dt = ImageDraw.Draw(tg)
        dt.rounded_rectangle((0, 0, 420, 190), 26, fill=(255, 255, 255, 255)); dt.rounded_rectangle((0, 0, 420, 56), 26, fill=RED + (255,)); dt.rectangle((0, 30, 420, 56), fill=RED + (255,))
        dt.text((210, 28), yr, font=BOW(40), fill=(255, 255, 255), anchor="mm"); dt.multiline_text((210, 122), lbl, font=IT(40, 900), fill=INK, anchor="mm", align="center", spacing=4)
        paste_c(im, shadow_of(tg, (6, 9), 8, 120), x, ly + 95)
    return im

@functools.lru_cache(1)
def pawn():
    im = ss(110, 170); d = ImageDraw.Draw(im)
    d.ellipse((30, 280, 190, 336), fill=(150, 10, 20)); d.polygon([(48, 300), (172, 300), (126, 120), (94, 120)], fill=(226, 36, 44)); d.ellipse((62, 30, 158, 126), fill=(240, 50, 60))
    d.ellipse((84, 50, 112, 74), fill=(255, 180, 180)); return shadow_of(down(im), (8, 12), 8, 160)

def stamp(txt, col=RED, size=70):
    f = BOW(size); w = int(f.getlength(txt) + 60); h = int(size * 1.6)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((4, 4, w - 4, h - 4), 16, outline=col + (235,), width=9)
    d.text((w / 2, h / 2 + 3), txt, font=f, fill=col + (235,), anchor="mm"); return im

def sq_of(s): return round(s * (NSQ - 1))
HOPS = [(30.3, 31.3, 0.06, 0.30), (33.15, 34.9, 0.30, 0.54), (36.6, 39.4, 0.54, 0.96)]
def pawn_s(T):
    s = 0.06; hop = 0.0
    for (a, b, s0, s1) in HOPS:
        if T >= b: s = s1
        elif T >= a:
            n = sq_of(s1) - sq_of(s0); u = (T - a) / (b - a) * n; k = int(u); f = u - k
            s = (sq_of(s0) + k + ease(f)) / (NSQ - 1); hop = math.sin(math.pi * f) * 70; break
    return s, hop

def scene_E(t):  # t relativo a 30.11
    T = t + 30.11; B = board(); s, hop = pawn_s(T); px, py = path_xy(s)
    camx = cl(px - W * 0.42, 0, BW_ - W)
    if not hasattr(scene_E, "cx"): scene_E.cx = camx
    img = B.crop((int(camx), 0, int(camx) + W, H)).copy(); ox = -camx
    def at(sv): x, y = path_xy(sv); return x + ox, y
    # brilho na parada atual
    for (st, ss_, txt, col, when) in ((0.30, None, "HURT", (255, 160, 0), 32.5), (0.54, None, "THE REAL STORY", RED, 35.0), (0.96, None, "SAME NAME. NEW COMPANY.", (255, 245, 200), 41.2)):
        if T > when:
            x, y = at(st); u = eob((T - when) / .3)
            if txt == "THE REAL STORY":
                g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); r = 190 + 20 * math.sin(T * 7)
                ImageDraw.Draw(g).ellipse((x - r, y - r, x + r, y + r), outline=(255, 60, 60, 220), width=14); img.alpha_composite(g.filter(ImageFilter.GaussianBlur(4)))
            paste_c(img, stamp(txt, col, 64 if len(txt) < 16 else 54), x, y + (140 if txt == "HURT" else -205), 1.6 - 0.6 * u, -8, cl(u))
    # balão "AMAZON?" quando falam da Amazon
    if 30.9 < T < 33.1:
        u = eob((T - 30.9) / .3) * (1 - ease((T - 32.8) / .3)); x, y = at(0.30)
        bl = Image.new("RGBA", (420, 170), (0, 0, 0, 0)); db = ImageDraw.Draw(bl); db.rounded_rectangle((0, 0, 420, 130), 40, fill=(255, 255, 255, 255)); db.polygon([(80, 125), (150, 125), (90, 170)], fill=(255, 255, 255, 255))
        db.text((210, 65), "AMAZON?", font=BOW(60), fill=INK, anchor="mm"); paste_c(img, shadow_of(bl, (5, 8), 6, 110), x + 260, y - 250, u)
    # "120" pulando
    if 39.3 < T < 41.4:
        x, y = at(0.96); u = eob((T - 39.3) / .4) * (1 - ease((T - 41.0) / .3)); sp = text_sprite("120", BOW(150), GOLD, 7, (40, 20, 0)); paste_c(img, sp, x, y - 230, u, -6)
    paste_c(img, pawn(), px + ox, py - 70 - hop)
    if t < 0.4: img = Image.blend(Image.new("RGBA", (W, H), (255, 255, 255, 255)), img, ease(t / 0.4))
    if T > 43.55: img = Image.blend(img, Image.new("RGBA", (W, H), (255, 240, 210, 255)), ease((T - 43.55) / 0.3))
    return img

# ======================= montagem =======================
rng = np.random.default_rng(11)
GRAIN = [Image.fromarray(rng.integers(0, 255, (H // 2, W // 2), dtype=np.uint8)).resize((W, H)).convert("RGBA") for _ in range(4)]

def frame(T):
    if T < 6.75: img = scene_A(T)
    elif T < 15.22: img = scene_B(T - 6.75)
    elif T < 27.02: img = scene_C(T - 15.22)
    elif T < 30.11: img = scene_D(T - 27.02)
    else: img = scene_E(T - 30.11)
    # transições curtas: B entra empurrando, C entra de baixo
    if 6.75 <= T < 7.0: img = Image.blend(Image.new("RGBA", (W, H), (255, 236, 190, 255)), img, ease((T - 6.75) / 0.25))
    if 15.22 - 0.3 <= T < 15.22:
        nxt = scene_C(0.0); u = ease((T - 14.92) / 0.3); out = img.copy(); out.alpha_composite(nxt.crop((0, 0, W, int(H * u))), (0, H - int(H * u))) if u > 0.01 else None; img = out
    if 27.02 <= T < 27.2: img = Image.blend(Image.new("RGBA", (W, H), (255, 255, 255, 255)), img, ease((T - 27.02) / 0.18))
    img = Image.blend(img, GRAIN[int(T * FPS) % 4], 0.035)
    return img.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "prev":
        ts = [float(x) for x in sys.argv[2:]]; ims = [frame(t).resize((480, 270)) for t in ts]
        c = Image.new("RGB", (480 * 4, 270 * ((len(ims) + 3) // 4)))
        for k, im in enumerate(ims): c.paste(im, ((k % 4) * 480, (k // 4) * 270))
        c.save("/tmp/claude-0/op_sheet.jpg", quality=85); print("ok"); sys.exit()
    f0, f1, outp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", outp], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); p.wait(); print("done", outp)
