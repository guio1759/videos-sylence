"""Thumb v2 do longo PSG (estilo das thumbs virais de futebol: rosto com emoção recortado + escudo gigante do rival + 2-3 palavras enormes)."""
import sys, math, random
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/doc_psg")
from fonts import F
import cenas as CN
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import numpy as np
W, H = 1280, 720
# fundo: lado esquerdo azul-noite do PSG com brilho vermelho, lado direito verde com brilho
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
left = np.stack([10 + 0 * x, 18 + 0 * x, 52 + 0 * x], -1); right = np.stack([6 + 0 * x, 58 + 0 * x, 32 + 0 * x], -1)
m = np.clip((x - (W * 0.52 + (y - H / 2) * 0.35)) / 40 + 0.5, 0, 1)[..., None]
base = left * (1 - m) + right * m
for (gx, gy, col, r, k) in [(360, 360, (220, 30, 50), 520, 0.55), (1000, 300, (40, 255, 140), 520, 0.35)]:
    d = np.sqrt((x - gx) ** 2 + (y - gy) ** 2) / r; a = np.clip(1 - d, 0, 1) ** 2 * k
    base = base * (1 - a[..., None]) + np.array(col, np.float32) * a[..., None]
rng = np.random.default_rng(1); base += rng.normal(0, 5, (H, W, 1))
im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
d = ImageDraw.Draw(im)
for k in range(14):  # luzes de estádio
    lx = rng.integers(0, W); ly = rng.integers(0, 140); d.ellipse((lx - 3, ly - 3, lx + 3, ly + 3), fill=(255, 255, 230, 180))
im = im.filter(ImageFilter.GaussianBlur(0.6)).convert("RGBA")
# linha diagonal brilhante na divisa
dl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(dl)
x0 = W * 0.52 - H / 2 * 0.35; x1 = W * 0.52 + H / 2 * 0.35
dd.line((x0, 0, x1, H), fill=(255, 255, 255, 230), width=6); dl = dl.filter(ImageFilter.GaussianBlur(3)); im.alpha_composite(dl)
# escudo do PSG gigante, rachado
psg = Image.open("/home/claude/work/logos/PSG.png").convert("RGBA"); psg = psg.crop(psg.getbbox()); psg = psg.resize((560, int(560 * psg.height / psg.width)), Image.LANCZOS)
g = Image.new("RGBA", (psg.width + 160, psg.height + 160), (0, 0, 0, 0)); g.paste((255, 40, 60, 230), (80, 80), psg.split()[3]); g = g.filter(ImageFilter.GaussianBlur(34))
cx, cy = 320, 290
im.alpha_composite(g, (cx - g.width // 2, cy - g.height // 2)); im.alpha_composite(psg, (cx - psg.width // 2, cy - psg.height // 2))
cr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(cr)
pts = [(300, -10), (345, 110), (300, 200), (372, 300), (330, 400), (390, 520), (360, 600)]
cd.line(pts, fill=(0, 0, 0, 255), width=22); cd.line(pts, fill=(255, 245, 220, 255), width=7)
for a, b in [((345, 110), (420, 140)), ((372, 300), (440, 280)), ((330, 400), (260, 430))]: cd.line([a, b], fill=(0, 0, 0, 255), width=12); cd.line([a, b], fill=(255, 245, 220, 255), width=4)
im.alpha_composite(cr)
im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 0)))
# jogador gritando (recorte) com contorno branco e brilho verde
pl = Image.open("/home/claude/videos-sylence/toolkit/doc_psg/th_grito_cut.png").convert("RGBA"); pl = pl.crop(pl.getbbox())
pl = ImageEnhance.Contrast(ImageEnhance.Sharpness(pl).enhance(1.8)).enhance(1.12)
sc = 640 / pl.height; pl = pl.resize((int(pl.width * sc), int(pl.height * sc)), Image.LANCZOS)
a = pl.split()[3]
outline = Image.new("RGBA", (pl.width + 40, pl.height + 40), (0, 0, 0, 0)); ol = a.filter(ImageFilter.MaxFilter(15))
outline.paste((255, 255, 255, 255), (20, 20), ol)
glow = Image.new("RGBA", outline.size, (0, 0, 0, 0)); glow.paste((40, 255, 140, 200), (20, 20), a.filter(ImageFilter.MaxFilter(31))); glow = glow.filter(ImageFilter.GaussianBlur(26))
px, py = W - pl.width + 40, H - pl.height + 10
im.alpha_composite(glow, (px - 20, py - 20)); im.alpha_composite(outline, (px - 20, py - 20)); im.alpha_composite(pl, (px, py))
# escudo do Palmeiras pequeno
pal = CN.L("PAL", 150); im.alpha_composite(pal, (W - pal.width - 30, 24))
# texto gigante com contorno preto grosso
def big(s, size, fill, stroke=16):
    f = F("anton", size); bb = f.getbbox(s); w = bb[2] + stroke * 2 + 20; h = bb[3] + stroke * 2 + 20
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
    td.text((stroke + 10 + 8, stroke + 10 + 10), s, font=f, fill=(0, 0, 0, 200), stroke_width=stroke, stroke_fill=(0, 0, 0, 200))
    t = t.filter(ImageFilter.GaussianBlur(4)); td = ImageDraw.Draw(t)
    td.text((stroke + 10, stroke + 10), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0)); return t
t1 = big("DÁ PRA", 110, (255, 255, 255)); t2 = big("DERRUBAR?", 150, (255, 214, 10))
im.alpha_composite(t1.rotate(3, expand=True, resample=Image.BICUBIC), (22, 395)); im.alpha_composite(t2.rotate(3, expand=True, resample=Image.BICUBIC), (10, 500))
im.convert("RGB").save(sys.argv[1], quality=95); print("ok")
