"""Thumb do piloto Empire Math (Costco). 1280x720: fundo vermelho saturado, rosto real do fundador (PD), cachorro-quente real, 2 blocos de texto."""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
import numpy as np
FD = "/home/claude/videos-sylence/assets/fonts/"
def F(n, s): return ImageFont.truetype(FD + n, int(s))
W, H = 1280, 720
RED = (205, 22, 40); BLUE = (0, 84, 166); YEL = (255, 214, 0); WHITE = (255, 255, 255)
y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W * 0.62) / W) ** 2 + ((y - H * 0.45) / H) ** 2)
u = np.clip(r / 0.8, 0, 1)[..., None]
bgc = (np.array((235, 40, 52)) * (1 - u) + np.array((96, 6, 16)) * u).astype(np.uint8)
img = Image.fromarray(bgc, "RGB").convert("RGBA")
# raios sutis
rays = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(rays)
import math
for k in range(16):
    a0 = k * math.pi / 8; a1 = a0 + math.pi / 20
    d.polygon([(W * 0.62, H * 0.45), (W * 0.62 + 2000 * math.cos(a0), H * 0.45 + 2000 * math.sin(a0)), (W * 0.62 + 2000 * math.cos(a1), H * 0.45 + 2000 * math.sin(a1))], fill=(255, 255, 255, 18))
img.alpha_composite(rays)
# cachorro-quente (foto real recortada num cartão inclinado)
hd = Image.open("/home/claude/em/fotos/hotdog.jpg").convert("RGB"); w0, h0 = hd.size
hd = hd.crop((int(w0 * 0.05), int(h0 * 0.28), int(w0 * 0.98), int(h0 * 0.98)))
hd = ImageEnhance.Color(ImageEnhance.Contrast(hd).enhance(1.15)).enhance(1.25); hd.thumbnail((470, 470), Image.LANCZOS)
card = Image.new("RGBA", (hd.width + 22, hd.height + 22), WHITE + (255,)); card.paste(hd, (11, 11)); card = card.rotate(-7, expand=True, resample=Image.BICUBIC)
sh = Image.new("RGBA", (card.width + 40, card.height + 40), (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (20, 28, card.width + 20, card.height + 28), card.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(14))
cx0, cy0 = 40, H - card.height - 26
img.alpha_composite(sh, (cx0 - 20, cy0 - 14)); img.alpha_composite(card, (cx0, cy0))
# fundador (recorte) à direita
sg = Image.open("/home/claude/em/fotos/sinegal_cut.png").convert("RGBA"); sg = sg.crop(sg.getbbox())
sg = sg.crop((0, 0, sg.width, int(sg.height * 0.62)))  # cabeça e tronco
s = 700 / sg.height; sg = sg.resize((int(sg.width * s), 700), Image.LANCZOS)
glow = Image.new("RGBA", sg.size, (0, 0, 0, 0)); glow.paste((255, 255, 255, 255), (0, 0), sg.split()[3]); glow = glow.filter(ImageFilter.GaussianBlur(10))
px = W - sg.width + 40; py = H - sg.height + 10
img.alpha_composite(glow, (px, py)); img.alpha_composite(sg, (px, py))
# texto
d = ImageDraw.Draw(img)
d.text((48, 18), "$1.50", font=F("Anton-Regular.ttf", 230), fill=YEL, stroke_width=12, stroke_fill=(0, 0, 0))
f2 = F("Anton-Regular.ttf", 96); tw = f2.getlength("FOREVER?")
d.rectangle((50, 300, 50 + tw + 44, 300 + 118), fill=BLUE); d.text((72, 300 + 59), "FOREVER?", font=f2, fill=WHITE, anchor="lm")
out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/em/out/thumb.jpg"
img.convert("RGB").save(out, quality=93); print(out)
