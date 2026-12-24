"""Thumb Toys R Us (24/12/2026). Fundo = foto real da loja (Mike Mozart? ver créditos; store2) com tom azul de fim de tarde,
faixa vermelha "STORE CLOSING" desenhada na fachada. Texto em BLOCOS DE BRINQUEDO coloridos (tema = loja de brinquedos),
família Bowlby One (Google Fonts OFL) no texto todo. Uso: python3 thumb_toys.py A|B saida.jpg"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.argv_ = sys.argv; sys.argv = [sys.argv[0], "A", "/tmp/_x.jpg"]
exec(open("/home/claude/em4/thumb_pop.py").read().split("v = sys.argv[1]")[0])  # font, text_layer, sticker, hand_arrow, grain
sys.argv = sys.argv_
W, H = 1280, 720
F = "/home/claude/em4/fotos/"
BOW = "BowlbyOne-Regular.ttf"


def scene():
    ph = Image.open(F + "store2.jpg").convert("RGB")  # 1280x956
    cx0 = 130; crop = ph.crop((cx0, 150, 1280, 150 + H))
    bg = Image.new("RGB", (W, H), (8, 12, 26)); bg.paste(crop, (W - crop.width, 0))
    fill = crop.crop((0, 0, W - crop.width, H)).transpose(Image.FLIP_LEFT_RIGHT).filter(ImageFilter.GaussianBlur(6)); bg.paste(fill, (0, 0))
    edge = Image.new("L", (W, H), 0); ImageDraw.Draw(edge).rectangle((W - crop.width, 0, W, H), fill=255)
    bg = ImageEnhance.Contrast(bg).enhance(1.18); bg = ImageEnhance.Color(bg).enhance(1.4); bg = ImageEnhance.Brightness(bg).enhance(0.8)
    arr = np.asarray(bg).astype(np.float32); arr[..., 2] *= 1.15; arr[..., 0] *= 0.9
    bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    yy = np.linspace(0, 1, H); a = (np.clip(1 - yy / 0.45, 0, 1) ** 1.1 * 0.75)[:, None].repeat(W, 1)
    top = Image.new("RGBA", (W, H), (10, 18, 60, 0)); top.putalpha(Image.fromarray((a * 255).astype(np.uint8))); bg.alpha_composite(top)
    return bg, cx0, 150, 1.0


def banner(img, cx, cy, w, h, rot):
    b = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.rectangle((0, 0, w - 1, h - 1), fill=(214, 20, 30, 255))
    d.rectangle((6, 6, w - 7, h - 7), outline=(255, 230, 230, 255), width=3)
    f = font(BOW, h * 0.56); d.text((w / 2, h / 2 + 2), "STORE CLOSING", font=f, fill=(255, 255, 255), anchor="mm")
    for gx in (14, w - 14):
        d.ellipse((gx - 6, 10, gx + 6, 22), fill=(230, 230, 230))
    b = b.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (b.width + 30, b.height + 30), (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (15, 22), b.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(7))
    img.alpha_composite(sh, (int(cx - b.width / 2 - 15), int(cy - b.height / 2 - 15))); img.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))


def block(ch, size, col, rot):
    """bloco de brinquedo: cubo de plástico com bisel, letra branca com contorno"""
    S = int(size); pad = 30; im = Image.new("RGBA", (S + pad * 2, S + pad * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dk = tuple(int(c * 0.55) for c in col); lt = tuple(min(255, int(c * 1.25 + 40)) for c in col)
    dep = int(S * 0.12)
    d.rounded_rectangle((pad + dep, pad + dep, pad + S + dep, pad + S + dep), int(S * 0.16), fill=dk + (255,))  # lado (profundidade)
    d.rounded_rectangle((pad, pad, pad + S, pad + S), int(S * 0.16), fill=col + (255,))
    d.rounded_rectangle((pad + S * 0.07, pad + S * 0.07, pad + S * 0.93, pad + S * 0.93), int(S * 0.12), outline=lt + (255,), width=max(3, int(S * 0.03)))
    hl = Image.new("L", im.size, 0); ImageDraw.Draw(hl).ellipse((pad + S * 0.1, pad + S * 0.02, pad + S * 0.7, pad + S * 0.32), fill=80)
    im.alpha_composite(Image.merge("RGBA", (Image.new("L", im.size, 255),) * 3 + (hl.filter(ImageFilter.GaussianBlur(10)),)))
    f = font(BOW, S * 0.72)
    d = ImageDraw.Draw(im); d.text((pad + S / 2, pad + S / 2 + S * 0.02), ch, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=max(4, int(S * 0.04)), stroke_fill=dk)
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (im.width + 40, im.height + 40), (0, 0, 0, 0)); sh.paste((0, 0, 0, 190), (24, 30), im.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(10))
    sh.alpha_composite(im, (20, 20)); return sh


v = sys.argv[1]; out = sys.argv[2]
BX, BY = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (930, 470)
img, x0, y0, s = scene()
# faixa STORE CLOSING sobre a entrada (fachada da direita)
banner(img, BX, BY, 360, 66, -3)
# escurecer só a faixa esquerda
x = np.linspace(0, 1, W); a = (np.clip(1 - x / 0.62, 0, 1) ** 1.1 * 0.9)[None, :].repeat(H, 0)
dark = Image.new("RGBA", (W, H), (4, 8, 22, 0)); dark.putalpha(Image.fromarray((a * 255).astype(np.uint8))); img.alpha_composite(dark)

COLS = [(226, 36, 44), (255, 160, 0), (40, 170, 70), (30, 110, 220), (150, 60, 200)]
if v == "A":   # KILLED BY / D E B T (blocos) + adesivo
    t = text_layer("KILLED BY", font(BOW, 92), top=(255, 255, 255), bottom=(210, 215, 230), extrude=8, glow=(120, 160, 255))
    img.alpha_composite(t, (40, 52))
    bx = 34
    for i, (ch, rot) in enumerate(zip("DEBT", (-6, 4, -3, 6))):
        b = block(ch, 150, COLS[i], rot); img.alpha_composite(b, (bx, 165 + (i % 2) * 14)); bx += b.width - 46
    st = sticker("99¢ OF EVERY $1", font(BOW, 46), rot=-4)
    sx, sy = 46, 440; img.alpha_composite(st, (sx, sy))
    xa = sx + st.width - 30; ya = sy + st.height / 2
    hand_arrow(img, (xa, ya), ((xa + BX - 190) / 2, ya + 10), (BX - 190, BY + 10))
else:          # NOT / AMAZON? riscado -> DEBT
    t = text_layer("NOT AMAZON.", font(BOW, 84), top=(255, 255, 255), bottom=(210, 215, 230), extrude=8, glow=(120, 160, 255))
    img.alpha_composite(t, (40, 52))
    bx = 34
    for i, (ch, rot) in enumerate(zip("DEBT", (-6, 4, -3, 6))):
        b = block(ch, 150, COLS[i], rot); img.alpha_composite(b, (bx, 175 + (i % 2) * 14)); bx += b.width - 46
    st = sticker("$457M OF $460M", font(BOW, 46), rot=-4)
    sx, sy = 46, 450; img.alpha_composite(st, (sx, sy))
    xa = sx + st.width - 30; ya = sy + st.height / 2
    hand_arrow(img, (xa, ya), ((xa + BX - 190) / 2, ya + 10), (BX - 190, BY + 10))
img = grain(img, 5)
img.convert("RGB").save(out, quality=93); print(out)
