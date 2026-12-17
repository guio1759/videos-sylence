"""Thumb Empire Math #6 (The Children's Place). 1280x720: foto real da loja (com as placas de 75% OFF circuladas), fundo vermelho saturado,
'$2B' riscado -> '$31M' com seta caindo."""
import sys, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
import numpy as np
FD = "/home/claude/vs/assets/fonts/"
def F(n, s): return ImageFont.truetype(FD + n, int(s))
W, H = 1280, 720
YEL = (255, 214, 0); WHITE = (255, 255, 255); RED = (214, 20, 36); BLK = (0, 0, 0)
y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W * 0.3) / W) ** 2 + ((y - H * 0.5) / H) ** 2)
u = np.clip(r / 0.85, 0, 1)[..., None]
img = Image.fromarray((np.array((232, 36, 48)) * (1 - u) + np.array((90, 4, 14)) * u).astype(np.uint8), "RGB").convert("RGBA")
# foto da loja à direita, grande, com borda branca
ph = Image.open("/home/claude/em/fotos/store.jpg").convert("RGB")  # 1280x720
ph = ph.crop((40, 40, 1000, 640))
ph = ImageEnhance.Color(ImageEnhance.Contrast(ph).enhance(1.12)).enhance(1.3)
ph = ph.resize((760, int(760 * ph.height / ph.width)), Image.LANCZOS)
card = Image.new("RGBA", (ph.width + 20, ph.height + 20), WHITE + (255,)); card.paste(ph, (10, 10))
card = card.rotate(4, expand=True, resample=Image.BICUBIC)
sh = Image.new("RGBA", (card.width + 60, card.height + 60), (0, 0, 0, 0)); sh.paste((0, 0, 0, 190), (30, 40), card.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(16))
cx, cy = W - card.width + 70, 150
img.alpha_composite(sh, (cx - 30, cy - 20)); img.alpha_composite(card, (cx, cy))
d = ImageDraw.Draw(img)
# círculo vermelho à mão nas placas de liquidação (75% OFF) na vitrine
sx = (75 - 40) * 760 / 960; sy = (70 - 40) * 760 / 960  # posição aproximada da placa na foto original (x~75..135, y~90..130 em 400px)
def hand_circle(cx_, cy_, rx, ry, col, w, seed=3):
    rnd = random.Random(seed); pts = []
    for k in range(70):
        a = -2.2 + 2 * math.pi * 1.12 * k / 69; f = 1 + 0.05 * math.sin(k * 0.4 + seed) + rnd.uniform(-0.01, 0.01)
        pts.append((cx_ + rx * f * math.cos(a), cy_ + ry * f * math.sin(a)))
    d.line(pts, fill=col, width=w, joint="curve")
# placa "75% OFF" fica em ~(0.20W, 0.47H) da foto original de 1280x720 -> converter
ox, oy = 1280 * 0.215 - 40, 720 * 0.47 - 40
k = 760 / 960; px, py = cx + 10 + ox * k, cy + 10 + oy * k
hand_circle(752, 445, 78, 74, (255, 30, 40), 10)
# texto
f1 = F("Anton-Regular.ttf", 250); d.text((40, 0), "$2B", font=f1, fill=WHITE, stroke_width=12, stroke_fill=BLK)
tw = f1.getlength("$2B")
d.line((30, 175, 40 + tw + 10, 120), fill=YEL, width=22)  # risco
f2 = F("Anton-Regular.ttf", 210)
d.text((40, 330), "$31M", font=f2, fill=YEL, stroke_width=12, stroke_fill=BLK)
# seta caindo do $2B ao $31M
pts = [(40 + tw + 40, 120), (40 + tw + 90, 230), (40 + tw + 70, 330)]
d.line(pts, fill=WHITE, width=16, joint="curve")
ax, ay = pts[-1]; d.polygon([(ax - 40, ay - 30), (ax + 34, ay - 24), (ax - 6, ay + 40)], fill=WHITE)
f3 = F("Anton-Regular.ttf", 62); lab = "EVERY STORE CLOSING"
d.rectangle((40, 600, 40 + f3.getlength(lab) + 40, 690), fill=BLK); d.text((60, 645), lab, font=f3, fill=WHITE, anchor="lm")
out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/em/out/thumb.jpg"
img.convert("RGB").save(out, quality=92); print(out)
