# prepara as fotos nos recortes usados no vídeo (SEM CORTAR o bicho: foto inteira + fundo desfocado da própria foto
# quando a proporção não bate) + versões cinza (eliminados). "humano" = ilustração (nunca foto de pessoa real).
import json, os
from PIL import Image, ImageOps, ImageFilter, ImageEnhance, ImageDraw
E = json.load(open("especies3.json"))
SIZES = {"q": (800, 600), "w": (640, 400), "h": (1600, 900)}
CENTER = {"girafa": (0.5, 0.3), "avestruz": (0.5, 0.4)}
FORCE_CONTAIN = {"barata", "besouro", "escorpiao", "tarantula", "girafa", "flamingo", "aguia", "coruja", "pinguim", "macaco", "gorila",
                 "orangotango", "lemure", "naja", "galinha", "galo", "suricato", "ema", "emu", "casuar", "avestruz", "canguru", "coala"}

def humano(w, h):
    s = 1600 / w
    im = Image.new("RGB", (1600, 900)); d = ImageDraw.Draw(im)
    for y in range(900): d.line([(0, y), (1600, y)], fill=(28 + y // 30, 48 + y // 25, 96 + y // 12))
    for r in range(420, 0, -6): d.ellipse((800 - r * 1.6, 470 - r, 800 + r * 1.6, 470 + r), fill=(40 + (420 - r) // 9, 70 + (420 - r) // 8, 130 + (420 - r) // 7))
    c = (244, 236, 225); cx = 800
    d.ellipse((cx - 62, 110, cx + 62, 245), fill=c)                       # cabeça
    d.rounded_rectangle((cx - 26, 230, cx + 26, 290), 12, fill=c)        # pescoço
    d.polygon([(cx - 150, 300), (cx + 150, 300), (cx + 110, 560), (cx - 110, 560)], fill=c)  # tronco
    d.ellipse((cx - 175, 280, cx - 95, 360), fill=c); d.ellipse((cx + 95, 280, cx + 175, 360), fill=c)  # ombros
    d.line([(cx - 150, 330), (cx - 205, 470), (cx - 190, 600)], fill=c, width=58, joint="curve")    # braços
    d.line([(cx + 150, 330), (cx + 205, 470), (cx + 190, 600)], fill=c, width=58, joint="curve")
    d.ellipse((cx - 222, 575, cx - 160, 640), fill=c); d.ellipse((cx + 160, 575, cx + 222, 640), fill=c)
    d.polygon([(cx - 112, 540), (cx + 112, 540), (cx + 100, 620), (cx - 100, 620)], fill=c)
    d.line([(cx - 60, 600), (cx - 75, 860)], fill=c, width=82); d.line([(cx + 60, 600), (cx + 75, 860)], fill=c, width=82)
    d.ellipse((cx - 125, 835, cx - 25, 885), fill=c); d.ellipse((cx + 25, 835, cx + 125, 885), fill=c)
    im = im.filter(ImageFilter.SMOOTH)
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, 0.5))

def make(k, w, h):
    if k == "humano": return humano(w, h)
    src = Image.open(f"fotos/{k}.jpg").convert("RGB")
    ar_i, ar_b = src.width / src.height, w / h; mis = max(ar_i / ar_b, ar_b / ar_i)
    if mis > 1.15 or (k in FORCE_CONTAIN and mis > 1.04):
        bg = ImageOps.fit(src, (w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(max(3, w // 25)))
        bg = ImageEnhance.Brightness(bg).enhance(0.5)
        fg = src.copy(); fg = fg.resize((max(1, round(src.width * min(w / src.width, h / src.height))), max(1, round(src.height * min(w / src.width, h / src.height)))), Image.LANCZOS)
        bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); return bg
    return ImageOps.fit(src, (w, h), Image.LANCZOS, centering=CENTER.get(k, (0.5, 0.45)))

for d in list(SIZES) + ["qg", "wg", "hb"]: os.makedirs(f"img/{d}", exist_ok=True)
for e in E:
    k = e["k"]
    for nm, (w, h) in SIZES.items():
        im = make(k, w, h); im.save(f"img/{nm}/{k}.jpg", quality=88)
        if nm == "h":
            ImageEnhance.Brightness(im.resize((960, 540)).filter(ImageFilter.GaussianBlur(14))).enhance(0.6).save(f"img/hb/{k}.jpg", quality=80)
        if nm in ("q", "w"):
            g = ImageEnhance.Brightness(ImageOps.grayscale(im).convert("RGB")).enhance(0.62); g.save(f"img/{nm}g/{k}.jpg", quality=85)
print("ok")
