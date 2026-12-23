"""Thumb v3b da pipoca (22/12/2026, usuário: "faz uma thumb melhor"). Cena montada com fotos reais (Canva generate-image deu erro):
sala escura (Famartin, CC BY-SA) + balde real recortado + notas de dólar voando + feixe do projetor. Uso: python3 thumb_pop2.py A|B saida.jpg"""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
sys.argv_ = sys.argv; sys.argv = [sys.argv[0], "A", "/tmp/_x.jpg"]
exec(open("/home/claude/em4/thumb_pop.py").read().split("v = sys.argv[1]")[0])  # font, text_layer, sticker, hand_arrow, grain
sys.argv = sys.argv_
W, H = 1280, 720
F = "/home/claude/em4/fotos/"

def scene():
    bg = Image.open(F + "empty.jpg").convert("RGB"); bg = bg.resize((W, int(bg.height * W / bg.width))).crop((0, 40, W, 40 + H))
    bg = ImageEnhance.Brightness(bg).enhance(0.55); bg = ImageEnhance.Color(bg).enhance(1.3)
    arr = np.asarray(bg).astype(np.float32); arr[..., 2] *= 1.25; arr[..., 0] *= 0.9  # tom azul/teal
    bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5)).convert("RGBA")
    # feixe do projetor (do alto à esquerda para o balde)
    beam = Image.new("L", (W, H), 0); ImageDraw.Draw(beam).polygon([(380, -20), (470, -20), (1180, 720), (760, 720)], fill=120)
    beam = beam.filter(ImageFilter.GaussianBlur(40)); lay = Image.new("RGBA", (W, H), (255, 236, 190, 0)); lay.putalpha(beam); bg.alpha_composite(lay)
    # brilho quente atrás do balde
    gl = Image.new("L", (W, H), 0); ImageDraw.Draw(gl).ellipse((640, 150, 1320, 820), fill=200); gl = gl.filter(ImageFilter.GaussianBlur(90))
    lay = Image.new("RGBA", (W, H), (255, 150, 30, 0)); lay.putalpha(gl); bg.alpha_composite(lay)
    return bg

def bucket(size):
    ph = Image.open(F + "popcorn.jpg").convert("RGB")
    cx, cy, rx, ry = 662, 492, 528, 470
    m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=255)
    b = ph.copy().convert("RGBA"); b.putalpha(m.filter(ImageFilter.GaussianBlur(2)))
    b = b.crop((cx - rx - 4, cy - ry - 4, cx + rx + 4, min(ph.height, cy + ry + 4)))
    b = ImageEnhance.Color(ImageEnhance.Contrast(b).enhance(1.15)).enhance(1.35)
    s = size / b.width; return b.resize((int(b.width * s), int(b.height * s)), Image.LANCZOS)

def bill(w, rot):
    h = int(w * 0.43); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 6, fill=(196, 214, 176, 255), outline=(70, 100, 72, 255), width=3)
    d.rectangle((8, 8, w - 9, h - 9), outline=(110, 140, 110, 255), width=2)
    d.ellipse((w / 2 - h * 0.3, h * 0.2, w / 2 + h * 0.3, h * 0.8), outline=(60, 90, 64, 255), width=3)
    f = font("InterTight[wght].ttf", h * 0.32); d.text((w / 2, h / 2), "$", font=f, fill=(60, 90, 64), anchor="mm")
    for (x, y) in ((h * 0.22, h * 0.24), (w - h * 0.22, h * 0.24), (h * 0.22, h * 0.76), (w - h * 0.22, h * 0.76)):
        d.text((x, y), "1", font=font("InterTight[wght].ttf", h * 0.2), fill=(60, 90, 64), anchor="mm")
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (im.width + 40, im.height + 40), (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (20, 28), im.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(8)); sh.alpha_composite(im, (20, 20)); return sh

v = sys.argv[1]; out = sys.argv[2]
img = scene()
bk = bucket(600)
bx, by = 690, 140
sh = Image.new("RGBA", (bk.width + 120, bk.height + 120), (0, 0, 0, 0)); sh.paste((0, 0, 0, 220), (60, 90), bk.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(30))
img.alpha_composite(sh, (bx - 60, by - 60))
random.seed(4)
for (x, y, w, r) in ((690, 70, 170, 22), (1090, 110, 150, -28), (1150, 430, 140, 35), (610, 520, 130, -18)):  # notas atrás/ao lado
    img.alpha_composite(bill(w, r), (x, y))
img.alpha_composite(bk, (bx, by))
for (x, y, w, r) in ((880, 40, 190, -12), (1000, 300, 160, 48), (760, 330, 140, 16)):  # notas saindo da pipoca
    b_ = bill(w, r); img.alpha_composite(b_, (x, y))
# faixa esquerda escura para o texto
x = np.linspace(0, 1, W); a = (np.clip(1 - x / 0.55, 0, 1) ** 1.3 * 0.82)[None, :].repeat(H, 0)
dark = Image.new("RGBA", (W, H), (4, 6, 14, 0)); dark.putalpha(Image.fromarray((a * 255).astype(np.uint8))); img.alpha_composite(dark)
if v == "A":
    t = text_layer("80\u00a2", font("InterTight-Italic[wght].ttf", 300), extrude=12, glow=(255, 150, 0))
    img.alpha_composite(t, (24, 90))
    s = sticker("KEPT PER $1?", font("InterTight-Italic[wght].ttf", 84), rot=-4)
    sx, sy = 16, 90 + t.height - 6; img.alpha_composite(s, (sx, sy))
    x0 = sx + s.width - 34; y0 = sy + s.height / 2
    hand_arrow(img, (x0 + 4, y0 + 10), (x0 + 90, y0 + 120), (x0 + 210, y0 + 40))
else:
    t = text_layer("NOT THE", font("InterTight-Italic[wght].ttf", 128), top=(255, 255, 255), bottom=(205, 205, 215), extrude=10, glow=(120, 160, 255))
    t2 = text_layer("MOVIE.", font("InterTight-Italic[wght].ttf", 176), extrude=12, glow=(255, 150, 0))
    img.alpha_composite(t, (26, 70)); img.alpha_composite(t2, (20, 70 + t.height - 20))
    s = sticker("THEIR REAL BUSINESS", font("InterTight-Italic[wght].ttf", 56), rot=-4)
    sx, sy = 22, 70 + t.height + t2.height - 30; img.alpha_composite(s, (sx, sy))
    x0 = sx + s.width - 34; y0 = sy + s.height / 2
    hand_arrow(img, (x0 + 4, y0), (x0 + 80, y0 - 40), (x0 + 170, y0 - 150))
img = grain(img, 5)
img.convert("RGB").save(out, quality=93); print(out)
