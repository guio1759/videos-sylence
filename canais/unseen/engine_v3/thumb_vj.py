"""Thumb Violet Jessop (1280x720): Titanic afundando (Stöwer) em azul gelado + Violet de verdade em cartão + 'IT HAPPENED / AGAIN' + polaroids 1912 → 1916."""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps, ImageFont
FD = "/home/claude/videos-sylence/assets/fonts/"
def F(n, s): return ImageFont.truetype(FD + n, int(s))
W, H = 1280, 720
RED = (226, 30, 38); YEL = (255, 214, 0); BONE = (245, 236, 215)
IMG = sys.argv[2] if len(sys.argv) > 2 else "img/"
bg0 = Image.open(IMG + "stower.jpg").convert("RGB")
bg0 = ImageOps.fit(bg0, (W, H), Image.LANCZOS, centering=(0.6, 0.5))
bg0 = ImageOps.colorize(ImageOps.grayscale(bg0), (2, 8, 22), (150, 200, 255)); bg0 = ImageEnhance.Contrast(bg0).enhance(1.35)
bg = bg0.convert("RGBA")
grad = Image.new("L", (W, 1)); [grad.putpixel((x, 0), int(min(1, max(0, (x - W * 0.35) / (W * 0.3))) * 170)) for x in range(W)]
bg.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 0),) * 3 + (grad.resize((W, H)),)))
# Violet (foto real) à esquerda, cartão grande
v = Image.open(IMG + "violet.jpg").convert("RGB"); v = v.crop((0, 0, v.width, int(v.height * 0.62)))
v = ImageEnhance.Contrast(ImageOps.grayscale(v).convert("RGB")).enhance(1.25); v = ImageOps.fit(v, (430, 560), Image.LANCZOS, centering=(0.5, 0.15))
card = Image.new("RGBA", (v.width + 20, v.height + 20), (250, 248, 240, 255)); card.paste(v, (10, 10))
card = card.rotate(3, expand=True, resample=Image.BICUBIC)
sh = Image.new("RGBA", (card.width + 60, card.height + 60), (0, 0, 0, 0)); sh.paste((0, 0, 0, 190), (30, 38, card.width + 30, card.height + 38)); sh = sh.filter(ImageFilter.GaussianBlur(14))
bg.alpha_composite(sh, (10, 70)); bg.alpha_composite(card, (36, 76))
d = ImageDraw.Draw(bg)
def st(xy, s, f, fill, sw=9, anchor="la"): d.text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=anchor)
st((W - 34, 30), "IT HAPPENED", F("Anton-Regular.ttf", 118), BONE, 8, "ra")
st((W - 34, 160), "AGAIN", F("Anton-Regular.ttf", 190), YEL, 10, "ra")
# polaroids 1912 -> 1916
def pol(key, lab, w=270):
    im = Image.open(IMG + key).convert("RGB"); im = ImageEnhance.Contrast(im).enhance(1.15); im = ImageOps.fit(im, (w, int(w * 0.58)), Image.LANCZOS)
    p = Image.new("RGBA", (im.width + 20, im.height + 58), (250, 248, 240, 255)); p.paste(im, (10, 10))
    ImageDraw.Draw(p).text((p.width / 2, im.height + 34), lab, font=F("Anton-Regular.ttf", 30), fill=(20, 20, 20), anchor="mm"); return p
p1 = pol("stower.jpg", "TITANIC · 1912").rotate(-5, expand=True, resample=Image.BICUBIC)
p2 = pol("britannic.jpg", "BRITANNIC · 1916").rotate(4, expand=True, resample=Image.BICUBIC)
for p, (x, y) in ((p1, (520, 430)), (p2, (900, 420))):
    s2 = Image.new("RGBA", (p.width + 40, p.height + 40), (0, 0, 0, 0)); s2.paste((0, 0, 0, 170), (20, 26, p.width + 20, p.height + 26)); s2 = s2.filter(ImageFilter.GaussianBlur(10))
    bg.alpha_composite(s2, (x - 20, y - 14)); bg.alpha_composite(p, (x, y))
d = ImageDraw.Draw(bg)
d.line((830, 520, 895, 520), fill=RED, width=14); d.polygon([(890, 498), (925, 520), (890, 542)], fill=RED)
# círculo vermelho no rosto
d.ellipse((168, 190, 350, 362), outline=RED, width=10)
out = sys.argv[1] if len(sys.argv) > 1 else "thumb.jpg"
bg.convert("RGB").save(out, quality=92); print(out)
