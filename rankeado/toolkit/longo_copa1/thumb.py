from PIL import Image, ImageDraw, ImageFilter
import render as R
img = R.bg(3.0).convert("RGB"); img = img.resize((1280, 720))
d = ImageDraw.Draw(img)
def fl(c, w, rot):
    f = R.flag(c, w); f = f.rotate(rot, expand=True, resample=Image.BICUBIC); return f
for c, x, rot in (("BRA", 40, 8), ("JPN", 1280 - 40 - 470, -8)):
    f = fl(c, 440, rot); sh = Image.new("RGBA", f.size, (0, 0, 0, 0)); sh.putalpha(f.split()[3].point(lambda v: int(v * 0.7)))
    img.paste((0, 0, 0), (x + 14, 250 + 18), sh.split()[3].filter(ImageFilter.GaussianBlur(12))); img.paste(f, (x, 250), f)
tr = R.trophy(330); img.paste(tr, (640 - 165, 230), tr)
R.ct(d, (640, 110), "COPA DOS PAÍSES", R.F("an", 132), fill=R.GOLD, sw=10)
d.rounded_rectangle((330, 585, 950, 700), 22, fill=(220, 30, 40))
R.ct(d, (640, 642), "QUEM GANHA?", R.F("an", 96), fill=(255, 255, 255), sw=4)
img.save("thumb.jpg", quality=92); print(img.size)
