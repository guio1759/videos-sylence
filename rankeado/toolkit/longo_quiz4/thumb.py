from PIL import Image, ImageDraw, ImageFont, ImageOps
W, H = 1280, 720; FD = "/home/claude/fonts/"
def F(s): return ImageFont.truetype(FD + "Anton-Regular.ttf", s)
im = ImageOps.fit(Image.open("fotos/muralha.jpg").convert("RGB"), (W, H), Image.LANCZOS, centering=(0.6, 0.5))
from PIL import ImageEnhance
im = ImageEnhance.Color(im).enhance(1.35); im = ImageEnhance.Contrast(im).enhance(1.1)
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for x in range(W): d.line((x, 0, x, H), fill=(0, 0, 0, int(max(0, 200 * (1 - x / 820)))))
im.paste(ov, (0, 0), ov); d = ImageDraw.Draw(im)
d.text((40, 150), "VERDADE", font=F(190), fill=(46, 214, 113), anchor="lm", stroke_width=10, stroke_fill=(0, 0, 0))
d.text((40, 330), "OU", font=F(110), fill=(255, 255, 255), anchor="lm", stroke_width=8, stroke_fill=(0, 0, 0))
d.text((40, 500), "MENTIRA?", font=F(190), fill=(245, 60, 50), anchor="lm", stroke_width=10, stroke_fill=(0, 0, 0))
# polaroid da Terra vista da Lua
p = ImageOps.fit(Image.open("fotos/terra.jpg").convert("RGB"), (300, 300), Image.LANCZOS)
fr = Image.new("RGB", (330, 380), (250, 250, 250)); fr.paste(p, (15, 15))
ImageDraw.Draw(fr).text((165, 350), "DA LUA?", font=F(40), fill=(20, 20, 20), anchor="mm")
fr = fr.convert("RGBA").rotate(8, expand=True, resample=Image.BICUBIC); im.paste(fr, (900, 40), fr); d = ImageDraw.Draw(im)
# círculo vermelho na muralha + seta
d.ellipse((900, 470, 1270, 700), outline=(245, 40, 40), width=12)
im.save("thumb.jpg", quality=90); print(im.size)
