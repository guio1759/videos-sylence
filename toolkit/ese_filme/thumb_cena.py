"""THUMB CINEMATOGRÁFICA: cena de IA (sem texto/logo/rosto real) + escudos reais + título dourado. uso: thumb_cena.py cena.jpg saida.jpg"""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from fonts import F
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
import numpy as np
S = 2; W, H = 1280 * S, 720 * S; LG = "/home/claude/vs/assets/"
im = Image.open(sys.argv[1]).convert("RGB").resize((W, H), Image.LANCZOS); im = ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.06)).enhance(1.22).convert("RGBA")
def halo(l, col, r, k=1.0):
    g = Image.new("RGBA", l.size, (0, 0, 0, 0)); g.paste(col + (255,), (0, 0), l.getchannel("A")); g = g.filter(ImageFilter.GaussianBlur(r * S)); g.putalpha(g.getchannel("A").point(lambda v: min(255, int(v * k)))); return g
def crest(p, h, x, y, rot=0, borda=4, col=(255, 255, 255), gl=16, k=1.3):
    c = Image.open(LG + p).convert("RGBA"); c = c.crop(c.getchannel("A").getbbox()); h *= S; c = c.resize((int(h * c.width / c.height), int(h)), Image.LANCZOS).rotate(rot, expand=True, resample=Image.BICUBIC)
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); l.alpha_composite(c, (int(x * S - c.width / 2), int(y * S - c.height / 2))); o = Image.new("RGBA", l.size, (0, 0, 0, 0)); o.paste((255, 255, 255, 255), (0, 0), l.getchannel("A").filter(ImageFilter.MaxFilter(borda * S + 1)))
    im.alpha_composite(halo(o, col, gl, k)); im.alpha_composite(o); im.alpha_composite(l)
def titulo(s, size, x, y, rot=0, a=(255, 247, 190), b=(255, 178, 0)):
    f = F("anton", size * S); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).text((x * S, y * S), s, font=f, fill=255, anchor="mm"); m = m.rotate(rot, center=(x * S, y * S), resample=Image.BICUBIC); bb = m.getbbox()
    ext = m.copy()
    for k in range(1, 9 * S): ext = ImageChops.lighter(ext, ImageChops.offset(m, 0, k)) if k % 2 == 0 else ext   # profundidade
    br = ext.filter(ImageFilter.MaxFilter(9 * S + 1)); sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.paste((0, 0, 0, 255), (0, 0), br); im.alpha_composite(halo(sh, (0, 0, 0), 14, 1.6)); im.alpha_composite(sh)
    d = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d.paste((140, 70, 0, 255), (0, 0), ext); im.alpha_composite(d)
    u = np.clip((np.arange(H) - bb[1]) / (bb[3] - bb[1]), 0, 1)[:, None, None]; g = (np.array(a) * (1 - u) + np.array(b) * u).repeat(W, 1).astype(np.uint8); gi = Image.fromarray(g).convert("RGBA"); gi.putalpha(m); im.alpha_composite(gi)
# LAYOUTS (3º argumento; uso: thumb_cena.py cena.jpg saida.jpg [muralha|bota|cabo]); cada cena nova ganha o seu: escudos (arq, h, x, y, rot) + títulos
LEG = (43, 255, 136); OURO = (255, 225, 120); T1 = "1 CONTRA 19"; T2 = "QUEM GANHA?"
L = {
 "gigante": dict(real=(150, 310, 178, 2), riv=[(c, 78, 622 + k * 92, 424 - (10 if k % 2 else 0), 0) for k, c in enumerate(["PAL", "FLA", "COR", "SAO", "CRU", "SAN", "VAS"])], t=[(T1, 168, 872, 150, 2.5), (T2, 82, 880, 292, 2.5)]),
 "muralha": dict(real=(112, 408, 246, 0), riv=[(c, 70, 580 + k * 92, 362 - (8 if k % 2 else 0), 0) for k, c in enumerate(["PAL", "FLA", "COR", "SAO", "CRU", "SAN", "VAS"])], t=[(T1, 158, 880, 120, 2.5), (T2, 78, 886, 254, 2.5)]),
 "bota": dict(real=(104, 258, 150, 4), riv=[("PAL", 74, 690, 408, 0), ("FLA", 74, 800, 430, 0), ("COR", 74, 900, 432, 0), ("CRU", 70, 1034, 452, 0)], t=[(T1, 164, 858, 140, 2.5), (T2, 80, 866, 280, 2.5)]),
 "cabo": dict(real=(96, 272, 352, 8), riv=[("PAL", 78, 880, 520, 18), ("FLA", 76, 948, 428, 14), ("COR", 74, 1070, 408, 24), ("CRU", 74, 1204, 462, 18)], t=[(T1, 196, 640, 118, 0), (T2, 72, 640, 262, 0)]),
}[sys.argv[3] if len(sys.argv) > 3 else "gigante"]
h, x, y, r = L["real"]; crest("logos_hd/RMA.png", h, x, y, r, 3, OURO, 12, 1.0)
for c, h, x, y, r in L["riv"]: crest(f"logos/{c}.png", h, x, y, r, 3, LEG, 9, 1.2)
for k, t in enumerate(L["t"]): titulo(*t, *(() if k == 0 else ((255, 255, 255), (190, 255, 220))))
im = im.convert("RGB").resize((1280, 720), Image.LANCZOS); ImageEnhance.Sharpness(im).enhance(1.15).save(sys.argv[2], quality=94)
