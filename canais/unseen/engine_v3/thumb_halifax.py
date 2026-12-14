"""Thumb Halifax (1280x720): nuvem real da explosão em tom de fogo + polaroid do Mont-Blanc com seta + 'THEY WATCHED / A BOMB'."""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps, ImageFont
FD = "/home/claude/videos-sylence/assets/fonts/"
def F(n, s): return ImageFont.truetype(FD + n, int(s))
W, H = 1280, 720
RED = (226, 30, 38); YEL = (255, 214, 0); BONE = (245, 236, 215)
IMG = "/home/claude/hx/img/"
cl = Image.open(IMG + "cloud.jpg").convert("RGB")  # vertical
iw, ih = cl.size
crop = cl.crop((0, int(ih * 0.05), iw, int(ih * 0.05 + iw * 0.95)))
bgc = crop.resize((int(H * crop.width / crop.height), H), Image.LANCZOS)
bgc = ImageOps.colorize(ImageOps.grayscale(bgc), (25, 2, 0), (255, 150, 40))
bgc = ImageEnhance.Contrast(bgc).enhance(1.6)
bg = Image.new("RGBA", (W, H), (12, 4, 2, 255))
blur = ImageOps.colorize(ImageOps.grayscale(cl.resize((W, int(W * ih / iw)))), (20, 4, 0), (200, 120, 60)).crop((0, 300, W, 300 + H)).filter(ImageFilter.GaussianBlur(25))
bg.paste(ImageEnhance.Brightness(blur).enhance(0.55).convert("RGBA"), (0, 0))
bg.paste(bgc.convert("RGBA"), (0, 0))
grad = Image.new("L", (W, 1)); [grad.putpixel((x, 0), int(min(1, max(0, (x - bgc.width * 0.7) / (W * 0.25))) * 225)) for x in range(W)]
bg.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 8),) * 3 + (grad.resize((W, H)),)))
d = ImageDraw.Draw(bg)
def st(xy, s, f, fill, sw=9, anchor="la"): d.text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=anchor)
st((W - 36, 22), "THEY", F("Anton-Regular.ttf", 112), BONE, 8, "ra")
st((W - 36, 140), "WATCHED", F("Anton-Regular.ttf", 112), BONE, 8, "ra")
st((W - 36, 258), "A BOMB", F("Anton-Regular.ttf", 150), YEL, 10, "ra")
# polaroid do navio
sh_ = Image.open(IMG + "montblanc.png").convert("RGB"); sh_ = ImageEnhance.Contrast(sh_).enhance(1.2); sh_.thumbnail((300, 165), Image.LANCZOS)
pol = Image.new("RGBA", (sh_.width + 24, sh_.height + 64), (250, 248, 240, 255)); pol.paste(sh_, (12, 12))
ImageDraw.Draw(pol).text((pol.width / 2, sh_.height + 40), "THE MONT-BLANC", font=F("Anton-Regular.ttf", 30), fill=(20, 20, 20), anchor="mm")
pol = pol.rotate(-4, expand=True, resample=Image.BICUBIC)
x0, y0 = W - pol.width - 30, H - pol.height - 8
shadow = Image.new("RGBA", (pol.width + 40, pol.height + 40), (0, 0, 0, 0)); shadow.paste((0, 0, 0, 170), (20, 26, pol.width + 20, pol.height + 26)); shadow = shadow.filter(ImageFilter.GaussianBlur(12))
bg.alpha_composite(shadow, (x0 - 20, y0 - 14)); bg.alpha_composite(pol, (x0, y0))
# seta do navio para a nuvem
d = ImageDraw.Draw(bg)
ax, ay = x0 - 10, y0 + 70; bx, by = 470, 470
d.line((ax, ay, bx, by), fill=RED, width=16)
d.polygon([(bx - 30, by + 10), (bx + 18, by - 32), (bx - 8, by + 40)], fill=RED)
out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/hx/thumb.jpg"
bg.convert("RGB").save(out, quality=93); print(out)
