"""Thumb Empire Math #5 (airlines x credit cards). 1280x720: fundo azul-marinho saturado com brilho vermelho, avião real da Delta,
cartão de crédito dourado desenhado à frente, "$8.2B" gigante + faixa "NOT FROM FLYING", seta vermelha à mão no cartão."""
import sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
FD = "/home/claude/videos-sylence/assets/fonts/"
def F(n, s): return ImageFont.truetype(FD + n, int(s))
W, H = 1280, 720
YEL = (255, 214, 0); WHITE = (255, 255, 255); RED = (226, 24, 44); GOLD = (232, 186, 84)
y, x = np.mgrid[0:H, 0:W]
r = np.sqrt(((x - W * 0.70) / W) ** 2 + ((y - H * 0.40) / H) ** 2); u = np.clip(r / 0.85, 0, 1)[..., None]
bgc = (np.array((30, 70, 170)) * (1 - u) + np.array((6, 14, 48)) * u).astype(np.uint8)
img = Image.fromarray(bgc, "RGB").convert("RGBA")
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse((700, -120, 1400, 520), fill=(230, 30, 50, 120))
img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120)))
# avião real (recorte do céu por cor: o céu azul vira transparente)
pl = Image.open("/home/claude/em/fotos/plane.jpg").convert("RGB"); w0, h0 = pl.size
pl = pl.crop((0, int(h0 * 0.12), w0, int(h0 * 0.85)))
a = np.asarray(pl).astype(int); sky = (a[..., 2] > a[..., 0] + 25) & (a[..., 2] > 120) & (a[..., 1] > 80)
alpha = np.where(sky, 0, 255).astype(np.uint8)
m = Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
pl = ImageEnhance.Contrast(pl).enhance(1.12).convert("RGBA"); pl.putalpha(m)
s = 1040 / pl.width; pl = pl.resize((1040, int(pl.height * s)), Image.LANCZOS).rotate(6, expand=True, resample=Image.BICUBIC)
sh = Image.new("RGBA", pl.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), pl.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(16))
img.alpha_composite(sh, (330, 40)); img.alpha_composite(pl, (310, 10))
# cartão dourado
cw, ch = 470, 296
card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
gy, gx = np.mgrid[0:ch, 0:cw]; t = (gx / cw * 0.7 + gy / ch * 0.3)[..., None]
grad = (np.array((250, 222, 140)) * (1 - t) + np.array((176, 128, 40)) * t).astype(np.uint8)
gi = Image.fromarray(grad, "RGB").convert("RGBA"); mk = Image.new("L", (cw, ch), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, cw - 1, ch - 1), 26, fill=255)
card.paste(gi, (0, 0), mk); d = ImageDraw.Draw(card)
d.rounded_rectangle((40, 92, 112, 146), 9, fill=(214, 200, 160), outline=(120, 90, 30), width=2)
for k in range(3): d.line((40, 106 + k * 14, 112, 106 + k * 14), fill=(150, 120, 60), width=2)
d.text((40, 190), "4000  1234  5678  9010", font=F("Anton-Regular.ttf", 34), fill=(90, 60, 10))
d.text((40, 236), "MILES  REWARDS", font=F("Anton-Regular.ttf", 26), fill=(110, 75, 15))
d.text((cw - 36, 40), "✈", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 54), fill=(110, 75, 15), anchor="ra")
card = card.rotate(-12, expand=True, resample=Image.BICUBIC)
cs = Image.new("RGBA", card.size, (0, 0, 0, 0)); cs.paste((0, 0, 0, 190), (0, 0), card.split()[3]); cs = cs.filter(ImageFilter.GaussianBlur(18))
cx, cy = 760, 360
img.alpha_composite(cs, (cx + 14, cy + 22)); img.alpha_composite(card, (cx, cy))
# texto
d = ImageDraw.Draw(img)
d.text((40, 14), "$8.2B", font=F("Anton-Regular.ttf", 250), fill=YEL, stroke_width=12, stroke_fill=(0, 0, 0))
f2 = F("Anton-Regular.ttf", 84); txt = "NOT FROM FLYING"; tw = f2.getlength(txt)
d.rectangle((44, 330, 44 + tw + 40, 330 + 108), fill=RED); d.text((64, 330 + 54), txt, font=f2, fill=WHITE, anchor="lm")
# seta vermelha "à mão" apontando para o cartão
pts = [(470, 520), (560, 590), (660, 610), (745, 560)]
d.line(pts, fill=RED, width=13, joint="curve")
ex, ey = pts[-1]; ang = math.atan2(ey - pts[-2][1], ex - pts[-2][0])
d.polygon([(ex + 22 * math.cos(ang), ey + 22 * math.sin(ang)), (ex + 34 * math.cos(ang + 2.4), ey + 34 * math.sin(ang + 2.4)), (ex + 34 * math.cos(ang - 2.4), ey + 34 * math.sin(ang - 2.4))], fill=RED)
d.text((60, 470), "the real\nbusiness?", font=F("Caveat-Bold.ttf", 76), fill=WHITE, spacing=-6)
out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/em/out/thumb.jpg"
img.convert("RGB").save(out, quality=93); print(out)
