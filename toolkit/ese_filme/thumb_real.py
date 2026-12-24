"""Thumb do E SE… Real Madrid: escudo gigante caindo num campo verde + tabela com o Real em 5º. uso: thumb_real.py fundo.jpg saida.jpg"""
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
crest("logos_hd/RMA.png", 500, 300, 400, 7)
rows = [("1", "PAL", "PALMEIRAS"), ("2", "FLA", "FLAMENGO"), ("3", "SAN", "SANTOS"), ("4", "CRU", "CRUZEIRO")]
for k, (p, c, n) in enumerate(rows):
    y = 34 + k * 88; l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); q = ImageDraw.Draw(l); q.rounded_rectangle((650, y, 1240, y + 78), 12, fill=(3, 44, 27, 240), outline=(43, 255, 136), width=3); q.text((690, y + 40), p, font=F("anton", 54), fill=(43, 255, 136), anchor="mm")
    s = Image.open(LG + f"logos/{c}.png").convert("RGBA"); s.thumbnail((62, 62)); l.alpha_composite(s, (764 - s.width // 2, y + 39 - s.height // 2)); q.text((815, y + 40), n, font=F("anton", 52), fill=(255, 255, 255), anchor="lm"); im.alpha_composite(l)
l = Image.new("RGBA", (860, 220), (0, 0, 0, 0)); q = ImageDraw.Draw(l); q.rounded_rectangle((6, 6, 853, 213), 22, fill=(225, 20, 38), outline=(255, 255, 255), width=8); q.text((90, 112), "5", font=F("anton", 172), fill=(255, 255, 255), anchor="mm"); q.text((175, 114), "REAL MADRID", font=F("anton", 134), fill=(255, 255, 255), anchor="lm"); l = l.rotate(-3, expand=True, resample=Image.BICUBIC); im.alpha_composite(l, (395, 400))
txt("E SE…?", 128, (255, 214, 10), 40, 86, "lm", 14)
im.convert("RGB").save(sys.argv[2], quality=93)
