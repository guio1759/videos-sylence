"""Thumb: split rubro x verde, escudos gigantes, '3 x 2' riscado, 'FALTA UMA' e cartão sépia 1943. uso: python3 thumb.py out.jpg"""
import sys
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from fonts import F
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
W, H = 1280, 720; LG = "/home/claude/videos-sylence/assets/logos/"
y, x = np.mgrid[0:H, 0:W].astype(np.float32); cut = W * 0.5 + (H / 2 - y) * 0.22
m = np.clip((x - cut) / 3 + 0.5, 0, 1)[..., None]
base = np.array([168, 14, 26], np.float32) * (1 - m) + np.array([6, 104, 56], np.float32) * m
for gx, col in ((260, (255, 70, 70)), (1020, (50, 230, 130))):
    a = np.clip(1 - np.sqrt((x - gx) ** 2 + (y - 250) ** 2) / 520, 0, 1) ** 1.6 * 0.55; base = base * (1 - a[..., None]) + np.array(col, np.float32) * a[..., None]
base *= np.clip(1.1 - ((x - W / 2) ** 2 / (W * 0.8) ** 2 + (y - H / 2) ** 2 / (H * 0.85) ** 2), 0.35, 1)[..., None]
im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
dl = ImageDraw.Draw(im); dl.line((W * 0.5 + H / 2 * 0.22, 0, W * 0.5 - H / 2 * 0.22, H), fill=(255, 255, 255, 255), width=8)


def crest(code, h, cx, cy):
    c = Image.open(LG + code + ".png").convert("RGBA"); c = c.crop(c.getchannel("A").getbbox()); c = c.resize((int(h * c.width / c.height), h), Image.LANCZOS)
    o = Image.new("RGBA", (c.width + 80, c.height + 80), (0, 0, 0, 0)); o.paste((255, 255, 255, 255), (40, 40), c.getchannel("A").filter(ImageFilter.MaxFilter(9))); g = o.filter(ImageFilter.GaussianBlur(16)); g.alpha_composite(c, (40, 40))
    im.alpha_composite(g, (max(0, int(cx - g.width / 2)), max(0, int(cy - g.height / 2))))


def big(s, size, fill, cx, cy, stroke=16, rot=0):
    f = F("anton", size); bb = f.getbbox(s); t = Image.new("RGBA", (bb[2] + stroke * 2 + 60, bb[3] + stroke * 2 + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    d.text((stroke + 32, stroke + 28), s, font=f, fill=(0, 0, 0, 230), stroke_width=stroke, stroke_fill=(0, 0, 0, 230)); t = t.filter(ImageFilter.GaussianBlur(6)); d = ImageDraw.Draw(t)
    d.text((stroke + 20, stroke + 14), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0)); t = t.crop(t.getbbox())
    if rot: t = t.rotate(rot, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(t, (max(0, int(cx - t.width / 2)), max(0, int(cy - t.height / 2))))


crest("FLA", 345, 205, 205); crest("PAL", 345, W - 205, 205)
big("3 x 2", 250, (255, 255, 255), W / 2, 165, 16)
big("FALTA UMA!", 262, (255, 214, 10), W / 2, 562, 18)
f = F("anton", 84); c = Image.new("RGBA", (260, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(c); d.rounded_rectangle((0, 0, 259, 129), 14, fill=(236, 212, 164), outline=(0, 0, 0), width=7); d.text((130, 64), "1943", font=f, fill=(60, 36, 14), anchor="mm")
im.alpha_composite(c.rotate(-9, expand=True, resample=Image.BICUBIC), (W // 2 - 138, 278))
im.convert("RGB").save(sys.argv[1], quality=93)
