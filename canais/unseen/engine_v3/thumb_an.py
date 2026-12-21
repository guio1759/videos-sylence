"""Thumb Andrée (1280x720): foto real do balão caído (Strindberg, 1897) em azul gelado + 'LOST FOR / 33 YEARS' + homem circulado + retrato de Nils e Anna em polaroid."""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps, ImageFont
FD = "/home/claude/videos-sylence/assets/fonts/"
def F(n, s): return ImageFont.truetype(FD + n, int(s))
W, H = 1280, 720; RED = (226, 30, 38); YEL = (255, 214, 0); BONE = (250, 244, 228)
im = Image.open("img/crash2.jpg").convert("L"); s = 1.36; im = im.resize((int(960 * s), int(644 * s)), Image.LANCZOS)
im = im.crop((26, 100, 26 + W, 100 + H)); im = ImageEnhance.Contrast(im).enhance(1.15)
bg = ImageOps.colorize(im, (3, 8, 20), (196, 232, 255), (28, 104, 170)).filter(ImageFilter.UnsharpMask(3, 80)).convert("RGBA")
g = Image.new("L", (1, H)); [g.putpixel((0, y), int(max(0, 1 - y / 430) * 150)) for y in range(H)]
bg.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 0),) * 3 + (g.resize((W, H)),)))
d = ImageDraw.Draw(bg)
d.text((36, 14), "LOST FOR", font=F("Anton-Regular.ttf", 138), fill=BONE, stroke_width=9, stroke_fill=(0, 0, 0))
d.text((36, 158), "33 YEARS", font=F("Anton-Regular.ttf", 190), fill=YEL, stroke_width=11, stroke_fill=(0, 0, 0))
cx, cy = 380, 488
d.ellipse((cx - 58, cy - 62, cx + 58, cy + 62), outline=RED, width=12)
v = Image.open("img/lovers.png").convert("RGB"); v = ImageEnhance.Contrast(v).enhance(1.2).resize((230, 235))
p = Image.new("RGBA", (254, 300), (250, 248, 240, 255)); p.paste(v, (12, 12)); ImageDraw.Draw(p).text((127, 272), "1896", font=F("Caveat-Bold.ttf", 50), fill=(30, 30, 40), anchor="mm")
p = p.rotate(5, expand=True, resample=Image.BICUBIC); sh = Image.new("RGBA", (p.width + 40, p.height + 40)); sh.paste((0, 0, 0, 180), (22, 26, p.width + 16, p.height + 20)); sh = sh.filter(ImageFilter.GaussianBlur(11))
if len(sys.argv) > 2: bg.alpha_composite(sh, (380, 366)); bg.alpha_composite(p, (396, 376))
bg.convert("RGB").save(sys.argv[1], quality=92)
