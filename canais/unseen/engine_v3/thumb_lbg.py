"""Thumb do piloto Lady Be Good (1280x720): foto aérea real do avião no deserto + círculo vermelho + rostos da tripulação + 4 palavras."""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps, ImageFont
FD = "/home/claude/videos-sylence/assets/fonts/"
def F(n, s): return ImageFont.truetype(FD + n, int(s))
W, H = 1280, 720
RED = (226, 30, 38); YEL = (255, 214, 0); BONE = (245, 236, 215)
disc = Image.open("/home/claude/ul/img/disc.jpg").convert("RGB")
iw, ih = disc.size
# recorte com o avião grande à esquerda
box = (0, int(ih * 0.12), int(iw * 0.62), int(ih * 0.12 + iw * 0.62 * H / W))
bg = disc.crop(box).resize((W, H), Image.LANCZOS)
bg = ImageOps.colorize(ImageOps.grayscale(bg), (40, 22, 8), (255, 226, 170))  # areia quente, contraste alto
bg = ImageEnhance.Contrast(bg).enhance(1.35).convert("RGBA")
# escurece a direita para o texto
grad = Image.new("L", (W, 1)); [grad.putpixel((x, 0), int(max(0, (x - W * 0.35) / (W * 0.65)) * 200)) for x in range(W)]
bg.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 0),) * 3 + (grad.resize((W, H)),)))
d = ImageDraw.Draw(bg)
# círculo vermelho no avião (avião fica ~ x 0.31*W, y 0.62*H depois do recorte)
px, py = 395, 528
for k in range(3): d.ellipse((px - 275 - k, py - 140 - k, px + 275 + k, py + 140 + k), outline=RED, width=11)
# seta
d.line((px + 200, py - 150, px + 330, py - 290), fill=RED, width=16); d.polygon([(px + 180, py - 128), (px + 236, py - 140), (px + 200, py - 182)], fill=RED)
# texto
def stroke_text(xy, s, f, fill, sw=8, anchor="la"):
    d.text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=anchor)
stroke_text((W - 40, 40), "NO ONE", F("Anton-Regular.ttf", 170), BONE, 9, "ra")
stroke_text((W - 40, 225), "ON BOARD", F("Anton-Regular.ttf", 120), YEL, 8, "ra")
# tripulação (polaroid) — os 9 homens, rostos reais
crew = Image.open("/home/claude/ul/img/crew.jpg").convert("RGB"); cw, ch = crew.size
crew = crew.crop((0, 0, cw, int(ch * 0.62))); crew = ImageEnhance.Contrast(crew).enhance(1.15)
crew.thumbnail((470, 300), Image.LANCZOS)
pol = Image.new("RGBA", (crew.width + 28, crew.height + 70), (250, 248, 240, 255)); pol.paste(crew, (14, 14))
pd = ImageDraw.Draw(pol); pd.text((pol.width / 2, crew.height + 44), "9 MEN · VANISHED 1943", font=F("Anton-Regular.ttf", 34), fill=(20, 20, 20), anchor="mm")
pol = pol.rotate(4, expand=True, resample=Image.BICUBIC)
sh = Image.new("RGBA", (pol.width + 40, pol.height + 40), (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (20, 26, pol.width + 20, pol.height + 26)); sh = sh.filter(ImageFilter.GaussianBlur(12))
x0, y0 = W - pol.width - 30, H - pol.height - 18
bg.alpha_composite(sh, (x0 - 20, y0 - 14)); bg.alpha_composite(pol, (x0, y0))
out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ul/thumb.jpg"
bg.convert("RGB").save(out, quality=93); print(out)
