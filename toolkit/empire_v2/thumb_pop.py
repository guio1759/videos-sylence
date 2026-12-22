"""Thumb v3 Empire Math (17/12/2026, pedido do usuário: "fontes diferentes e coisas mais atuais e foda").
Fundo = cena gerada no Canva (bgA.png). Acabamento moderno: texto com gradiente + extrusão 3D + brilho, adesivo girado com
borda branca, gráfico de queda com glow vermelho, grão de filme e aberração cromática leve. Fontes: /home/claude/fonts (Google Fonts, OFL).
Uso: python3 thumb_v3.py <variante 1|2|3> <saida.jpg>"""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageEnhance

FD = "/home/claude/vs/assets/fonts/v3/"
W, H = 1280, 720


def font(name, size, wght=None):
    f = ImageFont.truetype(FD + name, int(size))
    try:
        axes = f.get_variation_axes(); vals = []
        for a in axes:
            n = a.get("name", b""); n = n.decode() if isinstance(n, bytes) else str(n)
            vals.append(a["maximum"] if ("eight" in n or n == "wght") and wght is None else (wght if ("eight" in n or n == "wght") else a["default"]))
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f


def base():
    ph = Image.open("/home/claude/em4/fotos/popcorn.jpg").convert("RGB"); ph = ph.resize((int(ph.width * 760 / ph.height), 760))
    bg = Image.new("RGB", (W, H), (10, 8, 6)); bl = ph.resize((W, H)).filter(ImageFilter.GaussianBlur(30)); bg.paste(ImageEnhance.Brightness(bl).enhance(0.45))
    m = Image.new("L", ph.size, 255); m = ImageChops.multiply(m, Image.linear_gradient("L").rotate(90, expand=True).resize(ph.size).point(lambda v: min(255, v * 3)))
    bg.paste(ph, (W - ph.width + 150, -20), m)
    bg = ImageEnhance.Contrast(ImageEnhance.Color(bg).enhance(1.25)).enhance(1.12)
    # aberração cromática leve
    r, g, b = bg.split(); r = ImageChops.offset(r, 3, 0); b = ImageChops.offset(b, -3, 0); bg = Image.merge("RGB", (r, g, b))
    # escurece a faixa esquerda (texto) + vinheta
    x = np.linspace(0, 1, W); y = np.linspace(0, 1, H)
    left = np.clip(1 - x / 0.45, 0, 1) ** 1.4 * 0.75
    vig = np.clip(np.sqrt((x[None, :] - 0.55) ** 2 + (y[:, None] - 0.45) ** 2) - 0.42, 0, 1) * 0.6
    a = np.clip(left[None, :] + vig, 0, 0.88)
    arr = np.asarray(bg).astype(np.float32) * (1 - a[..., None])
    return Image.fromarray(arr.astype(np.uint8)).convert("RGBA")


def grain(img, amt=10):
    n = np.random.default_rng(1).normal(0, amt, (H, W, 1))
    arr = np.clip(np.asarray(img.convert("RGB")).astype(np.float32) + n, 0, 255).astype(np.uint8)
    return Image.fromarray(arr).convert("RGBA")


def text_layer(s, f, top=(255, 236, 90), bottom=(255, 140, 0), stroke=10, extrude=10, skew=0.0, glow=(255, 160, 0)):
    """texto com gradiente vertical, contorno preto, extrusão 3D para baixo-direita e brilho"""
    bb = f.getbbox(s, stroke_width=stroke); tw, th = bb[2] - bb[0] + 60, bb[3] - bb[1] + 60
    pad = extrude + 40; L = Image.new("RGBA", (tw + pad * 2, th + pad * 2), (0, 0, 0, 0))
    ox, oy = pad - bb[0] + 30, pad - bb[1] + 30
    mask = Image.new("L", L.size, 0); ImageDraw.Draw(mask).text((ox, oy), s, font=f, fill=255)
    smask = Image.new("L", L.size, 0); ImageDraw.Draw(smask).text((ox, oy), s, font=f, fill=255, stroke_width=stroke, stroke_fill=255)
    out = Image.new("RGBA", L.size, (0, 0, 0, 0))
    if glow:  # brilho externo
        gl = Image.new("RGBA", L.size, glow + (0,)); gl.putalpha(smask.filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.75)))
        out.alpha_composite(gl)
    for k in range(extrude, 0, -1):  # extrusão
        sh = Image.new("RGBA", L.size, (60, 8, 8, 255) if k > 2 else (0, 0, 0, 255)); sh.putalpha(ImageChops.offset(smask, k, k))
        out.alpha_composite(sh)
    blk = Image.new("RGBA", L.size, (0, 0, 0, 255)); blk.putalpha(smask); out.alpha_composite(blk)
    grad = np.zeros((L.size[1], L.size[0], 4), np.uint8); t = np.linspace(0, 1, L.size[1])[:, None]
    for c in range(3): grad[..., c] = (top[c] * (1 - t) + bottom[c] * t).astype(np.uint8)
    grad[..., 3] = 255; gi = Image.fromarray(grad, "RGBA"); gi.putalpha(mask); out.alpha_composite(gi)
    # reflexo branco no topo das letras
    hl = Image.new("RGBA", L.size, (255, 255, 255, 0)); hm = Image.new("L", L.size, 0)
    ImageDraw.Draw(hm).rectangle((0, 0, L.size[0], oy + (bb[3] - bb[1]) * 0.28 + bb[1]), fill=70)
    hl.putalpha(ImageChops.multiply(mask, hm)); out.alpha_composite(hl)
    if skew: out = out.transform(out.size, Image.AFFINE, (1, skew, -skew * out.size[1] / 2, 0, 1, 0), Image.BICUBIC)
    return out.crop(out.getbbox())


def sticker(s, f, bgc=(220, 18, 34), fg=(255, 255, 255), rot=-4, padx=26, pady=12):
    bb = f.getbbox(s); w, h = bb[2] - bb[0] + padx * 2, bb[3] - bb[1] + pady * 2
    st = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    d.rounded_rectangle((0, 0, w + 15, h + 15), 14, fill=(255, 255, 255, 255))
    d.rounded_rectangle((7, 7, w + 8, h + 8), 10, fill=bgc + (255,))
    d.text((8 + padx - bb[0], 8 + pady - bb[1]), s, font=f, fill=fg)
    st = st.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (st.width + 60, st.height + 60), (0, 0, 0, 0)); sh.paste((0, 0, 0, 200), (30, 40), st.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(12)); sh.alpha_composite(st, (30, 30))
    return sh


def crash_line(img, pts, col=(255, 40, 50)):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line(pts, fill=col + (255,), width=26, joint="curve"); g = lay.filter(ImageFilter.GaussianBlur(16))
    img.alpha_composite(g); img.alpha_composite(g)
    d2 = ImageDraw.Draw(img); d2.line(pts, fill=(0, 0, 0), width=16, joint="curve"); d2.line(pts, fill=col, width=10, joint="curve")
    d2.line(pts, fill=(255, 190, 190), width=3, joint="curve")
    x1, y1 = pts[-1]; x0, y0 = pts[-2]; a = math.atan2(y1 - y0, x1 - x0); L = 46
    tri = [(x1 + 18 * math.cos(a), y1 + 18 * math.sin(a)), (x1 + L * math.cos(a + 2.6), y1 + L * math.sin(a + 2.6)), (x1 + L * math.cos(a - 2.6), y1 + L * math.sin(a - 2.6))]
    d2.polygon(tri, fill=col, outline=(0, 0, 0))


def hand_arrow(img, p0, p1, p2, col=(255, 40, 50)):
    d = ImageDraw.Draw(img); pts = []
    for k in range(41):
        t = k / 40; pts.append(((1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0], (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).line(pts, fill=(0, 0, 0, 230), width=22, joint="curve")
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5)))
    d.line(pts, fill=col, width=12, joint="curve")
    a = math.atan2(pts[-1][1] - pts[-4][1], pts[-1][0] - pts[-4][0]); x1, y1 = pts[-1]; L = 44
    for da in (2.55, -2.55):
        d.line((x1, y1, x1 + L*math.cos(a+da), y1 + L*math.sin(a+da)), fill=(0, 0, 0), width=20)
    for da in (2.55, -2.55):
        d.line((x1, y1, x1 + L*math.cos(a+da), y1 + L*math.sin(a+da)), fill=col, width=12)



v = sys.argv[1]; out = sys.argv[2]
img = base()
FAM = {"A": ("InterTight-Italic[wght].ttf", 260, 70, -4, "20\u00a2", "OF EVERY $1?"), "B": ("BigShouldersDisplay[wght].ttf", 330, 88, -4, "20\u00a2", "OF EVERY $1?")}[v]
t = text_layer(FAM[4], font(FAM[0], FAM[1]), extrude=12, glow=(255, 150, 0))
img.alpha_composite(t, (30, 120))
s = sticker(FAM[5], font(FAM[0], FAM[2] * 1.25), rot=FAM[3])
sx, sy = 20, 120 + t.height - 10
img.alpha_composite(s, (sx, sy))
x0 = sx + s.width - 30; y0 = sy + s.height / 2
hand_arrow(img, (x0 + 4, y0), (x0 + 110, y0 + 10), (x0 + 230, y0 - 120))
img = grain(img, 5)
img.convert("RGB").save(out, quality=93); print(out)
