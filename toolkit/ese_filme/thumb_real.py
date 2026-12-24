"""Thumb do E SE… Real Madrid: escudo gigante caindo num campo verde + CAMPEÃO? x VEXAME? (sem spoiler do resultado). uso: thumb_real.py fundo.jpg saida.jpg"""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from fonts import F
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
W, H = 1280, 720; LG = "/home/claude/vs/assets/"
bg = Image.open(sys.argv[1]).convert("RGB").crop((0, 0, 1920, 840)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3)); im = ImageEnhance.Color(ImageEnhance.Brightness(bg).enhance(1.25)).enhance(1.5).convert("RGBA")
# raios verdes abrindo atrás do escudo
r = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(r); import math
for k in range(24):
    a, b = k * math.pi / 12, k * math.pi / 12 + .13; d.polygon([(330, 330), (330 + 1500 * math.cos(a), 330 + 1500 * math.sin(a)), (330 + 1500 * math.cos(b), 330 + 1500 * math.sin(b))], fill=(43, 255, 136, 70))
im.alpha_composite(r.filter(ImageFilter.GaussianBlur(3)))
def crest(p, h, x, y, rot=0, gl=24):
    c = Image.open(LG + p).convert("RGBA"); c = c.crop(c.getchannel("A").getbbox()); c = c.resize((int(h * c.width / c.height), h), Image.LANCZOS)
    o = Image.new("RGBA", (c.width + 120, c.height + 120), (0, 0, 0, 0)); o.paste((255, 255, 255, 255), (60, 60), c.getchannel("A")); o = o.filter(ImageFilter.MaxFilter(13)); g = o.filter(ImageFilter.GaussianBlur(gl)); g.alpha_composite(o); g.alpha_composite(c, (60, 60)); g = g.rotate(rot, expand=True, resample=Image.BICUBIC); im.alpha_composite(g, (max(0, int(x - g.width / 2)), max(0, int(y - g.height / 2))))
def txt(s, size, col, x, y, an="mm", st=12):
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); q = ImageDraw.Draw(l); q.text((x + 7, y + 9), s, font=F("anton", size), fill=(0, 0, 0, 200), anchor=an, stroke_width=st, stroke_fill=(0, 0, 0, 200)); l = l.filter(ImageFilter.GaussianBlur(5)); q = ImageDraw.Draw(l); q.text((x, y), s, font=F("anton", size), fill=col, anchor=an, stroke_width=st, stroke_fill=(0, 0, 0)); im.alpha_composite(l)
# leitura em 1 s (outliers vidIQ 24/12: Aaron Data, 22x e 15x): time -> seta -> liga -> "?"
def cresce(p, h, x, y): crest(p, h, x, y, 0, 10)
for k, c in enumerate(["PAL", "FLA", "COR", "SAO", "CRU", "SAN", "GRE", "VAS"]): cresce(f"logos/{c}.png", 118, 735 + (k % 4) * 152, 105 + (k // 4) * 160)
crest("logos_hd/RMA.png", 470, 235, 265, 0)
def seta(x, y, w, h):
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); q = ImageDraw.Draw(l); P = [(x, y - h * .22), (x + w * .5, y - h * .22), (x + w * .5, y - h * .5), (x + w, y), (x + w * .5, y + h * .5), (x + w * .5, y + h * .22), (x, y + h * .22)]
    q.polygon(P, fill=(255, 214, 10)); q.line(P + [P[0], P[1]], fill=(0, 0, 0), width=11, joint="curve"); im.alpha_composite(l)
seta(462, 190, 190, 170)
l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); q = ImageDraw.Draw(l); q.rounded_rectangle((915, 345, 1245, 695), 34, fill=(255, 214, 10, 255)); im.alpha_composite(l.filter(ImageFilter.GaussianBlur(30))); q.rounded_rectangle((920, 350, 1240, 690), 30, fill=(255, 214, 10), outline=(255, 255, 255), width=9); q.text((1080, 522), "?º", font=F("anton", 270), fill=(4, 44, 26), anchor="mm"); im.alpha_composite(l)
l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); q = ImageDraw.Draw(l); q.rounded_rectangle((36, 530, 880, 694), 26, fill=(3, 58, 34), outline=(43, 255, 136), width=8); q.text((458, 616), "EM QUE LUGAR?", font=F("anton", 122), fill=(255, 255, 255), anchor="mm"); im.alpha_composite(l)
im.convert("RGB").save(sys.argv[2], quality=93)
