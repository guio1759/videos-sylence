# thumb 1280x720: fotos reais (leão × barata) + 2 linhas de texto enormes
import json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
W, H = 1280, 720; E = json.load(open("especies3.json")); PICK = [e["k"] for e in E if e["pick"]]
im = Image.new("RGB", (W, H), (20, 6, 8))
# fundo: os 20 escolhíveis escurecidos
for i, k in enumerate(PICK):
    t = Image.open(f"img/w/{k}.jpg").resize((256, 160)); im.paste(t, ((i % 5) * 256, (i // 5) * 180))
im = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(3))).enhance(0.35)
ov = Image.new("RGB", (W, H), (150, 10, 10)); im = Image.blend(im, ov, 0.25)
def cardimg(k, w, h, rot, border):
    c = Image.open(f"img/q/{k}.jpg").resize((w, h)); b = Image.new("RGB", (w + 24, h + 24), border); b.paste(c, (12, 12))
    return b.rotate(rot, expand=True, resample=Image.BICUBIC, fillcolor=None)
def paste_rot(dst, src, xy):
    m = Image.new("L", src.size, 0); mm = Image.new("L", (src.size[0], src.size[1]), 255)
    a = src.convert("RGBA"); dst.paste(a, xy, a)
for k, x, y, rot, bc, w, h in [("leao", 20, 150, 6, (255, 255, 255), 560, 420), ("barata", 700, 170, -6, (255, 220, 60), 560, 420)]:
    c = (ImageOps.fit(Image.open(f"fotos/{k}.jpg").convert("RGB"), (w, h), centering=(0.5, 0.5)) if k == "barata" else Image.open(f"img/q/{k}.jpg").resize((w, h))).convert("RGBA"); b = Image.new("RGBA", (w + 28, h + 28), bc + (255,)); b.paste(c, (14, 14))
    sh = Image.new("RGBA", b.size, (0, 0, 0, 160)).rotate(rot, expand=True); b = b.rotate(rot, expand=True, resample=Image.BICUBIC)
    im.paste(sh, (x + 14, y + 18), sh); im.paste(b, (x, y), b)
d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype("/home/claude/fonts/Anton-Regular.ttf", s)
def ctext(y, s, size, fill, stroke=12, sf=(0, 0, 0)):
    f = F(size); w = d.textlength(s, font=f); d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf)
ctext(-18, "100 ENTRAM", 190, (255, 255, 255))
ctext(470, "SÓ 1 SAI", 205, (255, 40, 40), 14, (0, 0, 0))
# VS
f = F(120); d.text((W / 2 - 60, 250), "VS", font=f, fill=(255, 220, 60), stroke_width=10, stroke_fill=(0, 0, 0))
im.save("../../../longos/2026-12-13_100_animais_v3_thumb.jpg", quality=92); print("ok")
