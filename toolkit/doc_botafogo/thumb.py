"""Thumb do longo O CASO BOTAFOGO (estilo thumb3 da Maldição: escudo gigante rachado + 2 palavras enormes + elemento de curiosidade)."""
import sys
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/doc_psg")
from fonts import F
import cenas as CN
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
W, H = 1280, 720
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
left = np.stack([14 + 0 * x, 16 + 0 * x, 20 + 0 * x], -1); right = np.stack([70 + 0 * x, 6 + 0 * x, 10 + 0 * x], -1)
m = np.clip((x - (W * 0.5 + (y - H / 2) * 0.35)) / 40 + 0.5, 0, 1)[..., None]
base = left * (1 - m) + right * m
for (gx, gy, col, r, k) in [(320, 330, (235, 235, 235), 520, 0.30), (1000, 360, (255, 40, 40), 600, 0.5)]:
    d = np.sqrt((x - gx) ** 2 + (y - gy) ** 2) / r; a = np.clip(1 - d, 0, 1) ** 2 * k
    base = base * (1 - a[..., None]) + np.array(col, np.float32) * a[..., None]
rng = np.random.default_rng(3); base += rng.normal(0, 5, (H, W, 1))
im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
dl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(dl)
dd.line((W * 0.5 - H / 2 * 0.35, 0, W * 0.5 + H / 2 * 0.35, H), fill=(255, 255, 255, 230), width=6); im.alpha_composite(dl.filter(ImageFilter.GaussianBlur(3)))
bot = Image.open("/home/claude/videos-sylence/assets/logos/BOT.png").convert("RGBA"); bot = bot.crop(bot.getbbox()); bot = bot.resize((int(560 * bot.width / bot.height), 560), Image.LANCZOS)
g = Image.new("RGBA", (bot.width + 160, bot.height + 160), (0, 0, 0, 0)); g.paste((255, 255, 255, 170), (80, 80), bot.split()[3]); g = g.filter(ImageFilter.GaussianBlur(34))
cx, cy = 300, 340
im.alpha_composite(g, (cx - g.width // 2, cy - g.height // 2)); im.alpha_composite(bot, (cx - bot.width // 2, cy - bot.height // 2))
cr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(cr)
pts = [(300, 40), (340, 150), (290, 250), (360, 350), (310, 450), (370, 560), (340, 640)]
cd.line(pts, fill=(0, 0, 0, 255), width=22); cd.line(pts, fill=(255, 60, 60, 255), width=7)
for a, b in [((340, 150), (410, 175)), ((360, 350), (430, 330)), ((310, 450), (240, 480))]: cd.line([a, b], fill=(0, 0, 0, 255), width=12); cd.line([a, b], fill=(255, 60, 60, 255), width=4)
im.alpha_composite(cr)
def big(s, size, fill, stroke=16):
    f = F("anton", size); bb = f.getbbox(s); w = bb[2] + stroke * 2 + 20; h = bb[3] + stroke * 2 + 20
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
    td.text((stroke + 18, stroke + 20), s, font=f, fill=(0, 0, 0, 200), stroke_width=stroke, stroke_fill=(0, 0, 0, 200))
    t = t.filter(ImageFilter.GaussianBlur(4)); td = ImageDraw.Draw(t)
    td.text((stroke + 10, stroke + 10), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0)); return t
# selo "VENCEU O PSG" com escudo do PSG
psg = CN.L("PSG", 120); box = Image.new("RGBA", (470, 150), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
bd.rounded_rectangle((4, 4, 466, 146), 18, fill=(10, 14, 19, 235), outline=(43, 255, 136), width=6); box.alpha_composite(psg, (20, int(75 - psg.height / 2)))
bd.text((300, 52), "VENCEU", font=F("anton", 54), fill=(43, 255, 136), anchor="mm"); bd.text((300, 108), "O PSG", font=F("anton", 54), fill=(242, 235, 221), anchor="mm")
im.alpha_composite(box.rotate(4, expand=True, resample=Image.BICUBIC), (700, 40))
t1 = big("E CAIU", 210, (255, 255, 255)); t2 = big("SÉRIE B", 140, (255, 214, 10))
im.alpha_composite(t1.rotate(3, expand=True, resample=Image.BICUBIC), (560, 200)); im.alpha_composite(t2.rotate(3, expand=True, resample=Image.BICUBIC), (640, 470))
# seta vermelha para baixo (curiosidade)
ar = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ad = ImageDraw.Draw(ar)
ad.line((520, 120, 520, 560), fill=(0, 0, 0), width=34); ad.polygon([(470, 540), (570, 540), (520, 640)], fill=(0, 0, 0))
ad.line((520, 120, 520, 560), fill=(255, 59, 59), width=20); ad.polygon([(482, 548), (558, 548), (520, 620)], fill=(255, 59, 59))
im.alpha_composite(ar)
im.convert("RGB").save(sys.argv[1], quality=95); print("ok")
