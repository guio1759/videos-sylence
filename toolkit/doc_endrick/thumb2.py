"""Thumb v2 do longo ENDRICK (estilo das thumbs do doc_psg/maldição: split diagonal com escudos gigantes, rosto recortado com contorno branco,
2 linhas enormes com contorno preto). uso: python3 thumb2.py recorte.png out.jpg"""
import sys
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from fonts import F
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import numpy as np
W, H = 1280, 720
LG = "/home/claude/videos-sylence/assets/logos/"
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
cut_x = W * 0.52 + (y - H / 2) * 0.32
m = np.clip((x - cut_x) / 3 + 0.5, 0, 1)[..., None]
left = np.array([10, 92, 52], np.float32); right = np.array([22, 24, 58], np.float32)
base = left * (1 - m) + right * m
for (gx, gy, col, r, k) in [(300, 300, (40, 220, 120), 560, 0.45), (1030, 300, (120, 90, 200), 560, 0.45)]:
    d = np.sqrt((x - gx) ** 2 + (y - gy) ** 2) / r; a = np.clip(1 - d, 0, 1) ** 2 * k
    base = base * (1 - a[..., None]) + np.array(col, np.float32) * a[..., None]
vig = np.clip(1 - ((x - W / 2) ** 2 / (W * 0.75) ** 2 + (y - H / 2) ** 2 / (H * 0.85) ** 2), 0.35, 1)[..., None]
base = base * vig + np.random.default_rng(2).normal(0, 4, (H, W, 1))
im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")


def crest(code, h, alpha):
    c = Image.open(LG + code + ".png").convert("RGBA"); c = c.crop(c.getchannel("A").getbbox())
    c = c.resize((int(h * c.width / c.height), h), Image.LANCZOS)
    if alpha < 255: c.putalpha(c.getchannel("A").point(lambda v: v * alpha // 255))
    return c


pal = crest("PAL", 620, 120); im.alpha_composite(pal, (-130, 20))
rma = crest("RMA", 560, 235)
g = Image.new("RGBA", (rma.width + 120, rma.height + 120), (0, 0, 0, 0)); g.paste((255, 255, 255, 140), (60, 60), rma.getchannel("A")); g = g.filter(ImageFilter.GaussianBlur(30))
im.alpha_composite(g, (W - rma.width - 20, 30)); im.alpha_composite(rma, (W - rma.width + 40, 90))
# linha do split
dl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(dl)
dd.line((W * 0.52 - H / 2 * 0.32, 0, W * 0.52 + H / 2 * 0.32, H), fill=(255, 255, 255, 235), width=7); im.alpha_composite(dl.filter(ImageFilter.GaussianBlur(2)))
# rosto
cut = Image.open(sys.argv[1]).convert("RGBA")
a = np.array(cut.getchannel("A"))
from scipy import ndimage
lab, n = ndimage.label(a > 8)
if n > 1:
    sizes = ndimage.sum(np.ones_like(a), lab, range(1, n + 1)); keep = 1 + int(np.argmax(sizes))
    mk = ndimage.binary_dilation(lab == keep, iterations=6); a = np.where(mk, a, 0).astype(np.uint8); cut.putalpha(Image.fromarray(a))
cut = cut.crop(cut.getchannel("A").getbbox())
cut = ImageEnhance.Contrast(ImageEnhance.Color(cut).enhance(1.12)).enhance(1.1)
s = 700 / cut.height; cut = cut.resize((int(cut.width * s), 700), Image.LANCZOS)
cx = 600; X0 = int(cx - cut.width / 2); Y0 = H - cut.height + 20
ol = Image.new("RGBA", (cut.width + 40, cut.height + 40), (0, 0, 0, 0)); ol.paste((255, 255, 255, 255), (20, 20), cut.getchannel("A").filter(ImageFilter.MaxFilter(15)))
sh = Image.new("RGBA", ol.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 200), (0, 0), ol.getchannel("A")); sh = sh.filter(ImageFilter.GaussianBlur(18))
im.alpha_composite(sh, (X0 - 20 + 14, Y0 - 20 + 10)); im.alpha_composite(ol, (X0 - 20, Y0 - 20)); im.alpha_composite(cut, (X0, Y0))


def big(s, size, fill, stroke=14):
    f = F("anton", size); bb = f.getbbox(s); w = bb[2] + stroke * 2 + 30; h = bb[3] + stroke * 2 + 30
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
    td.text((stroke + 18, stroke + 20), s, font=f, fill=(0, 0, 0, 220), stroke_width=stroke, stroke_fill=(0, 0, 0, 220))
    t = t.filter(ImageFilter.GaussianBlur(5)); td = ImageDraw.Draw(t)
    td.text((stroke + 10, stroke + 10), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0)); return t


l1 = big("€72 MILHÕES", 112, (255, 255, 255), 12); l2 = big("NO BANCO", 190, (255, 214, 10), 15)
im.alpha_composite(l1, (24, 375)); im.alpha_composite(l2, (14, 468))
# selo 160 MIN
box = Image.new("RGBA", (330, 120), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
bd.rounded_rectangle((0, 0, 329, 119), 18, fill=(255, 59, 59), outline=(0, 0, 0), width=6)
bd.text((165, 60), "160 MIN", font=F("anton", 86), fill=(255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
im.alpha_composite(box.rotate(-6, expand=True, resample=Image.BICUBIC), (920, 560))
im.convert("RGB").save(sys.argv[2], quality=93); print("ok")
