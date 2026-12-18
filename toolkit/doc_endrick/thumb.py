"""Thumb do longo ENDRICK: de 72 MILHÕES a 160 MINUTOS. Rosto real (Commons) recortado à esquerda + "€72 MI" riscado + "160 MIN" gigante + seta.
uso: python3 thumb.py foto.jpg recorte.png out.jpg"""
import sys
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from fonts import F
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import numpy as np
W, H = 1280, 720
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
base = np.stack([12 + 0 * x, 18 + 0 * x, 16 + 0 * x], -1)
for (gx, gy, col, r, k) in [(330, 380, (40, 200, 110), 560, 0.55), (1050, 330, (200, 20, 30), 620, 0.55)]:
    d = np.sqrt((x - gx) ** 2 + (y - gy) ** 2) / r; a = np.clip(1 - d, 0, 1) ** 2 * k
    base = base * (1 - a[..., None]) + np.array(col, np.float32) * a[..., None]
rng = np.random.default_rng(5); base += rng.normal(0, 5, (H, W, 1))
im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
cut = Image.open(sys.argv[2]).convert("RGBA"); cut = cut.crop(cut.getchannel("A").getbbox())
cut = ImageEnhance.Contrast(ImageEnhance.Color(cut).enhance(1.15)).enhance(1.12)
s = 760 / cut.height; cut = cut.resize((int(cut.width * s), 760), Image.LANCZOS)
g = Image.new("RGBA", (cut.width + 120, cut.height + 120), (0, 0, 0, 0)); g.paste((255, 255, 255, 230), (60, 60), cut.split()[3]); g = g.filter(ImageFilter.GaussianBlur(10))
cx = 300; im.alpha_composite(g, (int(cx - g.width / 2), H - g.height + 60)); im.alpha_composite(cut, (int(cx - cut.width / 2), H - cut.height))


def big(s, size, fill, stroke=14):
    f = F("anton", size); bb = f.getbbox(s); w = bb[2] + stroke * 2 + 30; h = bb[3] + stroke * 2 + 30
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
    td.text((stroke + 18, stroke + 20), s, font=f, fill=(0, 0, 0, 200), stroke_width=stroke, stroke_fill=(0, 0, 0, 200))
    t = t.filter(ImageFilter.GaussianBlur(4)); td = ImageDraw.Draw(t)
    td.text((stroke + 10, stroke + 10), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0)); return t


t1 = big("€72 MI", 150, (255, 214, 10)); X1, Y1 = 610, 30
im.alpha_composite(t1, (X1, Y1))
ln = ImageDraw.Draw(im); ln.line((X1 + 10, Y1 + 160, X1 + t1.width - 20, Y1 + 70), fill=(0, 0, 0), width=26); ln.line((X1 + 10, Y1 + 160, X1 + t1.width - 20, Y1 + 70), fill=(255, 59, 59), width=14)
t2 = big("160 MIN", 230, (255, 255, 255), 16)
im.alpha_composite(t2.rotate(2, expand=True, resample=Image.BICUBIC), (540, 270))
# seta vermelha descendo do preço até os minutos
ar = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ad = ImageDraw.Draw(ar)
ad.line((1170, 120, 1170, 280), fill=(0, 0, 0), width=34); ad.polygon([(1120, 262), (1220, 262), (1170, 350)], fill=(0, 0, 0))
ad.line((1170, 120, 1170, 280), fill=(255, 59, 59), width=20); ad.polygon([(1132, 270), (1208, 270), (1170, 336)], fill=(255, 59, 59))
im.alpha_composite(ar)
# etiqueta pequena
f = F("anton", 44); tag = Image.new("RGBA", (420, 76), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
td.rounded_rectangle((0, 0, 419, 75), 16, fill=(43, 255, 136)); td.text((210, 38), "O QUE ACONTECEU?", font=f, fill=(10, 14, 19), anchor="mm")
im.alpha_composite(tag.rotate(-3, expand=True, resample=Image.BICUBIC), (760, 622))
im.convert("RGB").save(sys.argv[3], quality=92); print("ok")
