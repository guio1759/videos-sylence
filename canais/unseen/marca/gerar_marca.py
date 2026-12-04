import sys
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
from fonts import F
D = "/home/claude/marca/"; O = D + "out/"
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; INTERB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
W, H = 2560, 1440; SX, SY = (W - 1546) // 2, (H - 423) // 2
BONE = (238, 228, 208); BLOOD = (214, 32, 40); YEL = (255, 205, 0)

def cover(path, w, h, fx=0.5, fy=0.5):
    im = Image.open(path).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))

def hgrad(w, h, stops):  # stops: [(x0..1, alpha)], black overlay
    g = Image.new("L", (w, 1)); px = g.load()
    for x in range(w):
        u = x / (w - 1)
        for (a, va), (b, vb) in zip(stops, stops[1:]):
            if a <= u <= b: px[x, 0] = int(va + (vb - va) * (u - a) / max(1e-6, b - a))
    return g.resize((w, h))

def spaced(d, xy, s, f, fill, sp):
    x, y = xy
    for ch in s: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp
    return x

def spaced_len(d, s, f, sp): return sum(d.textlength(c, font=f) + sp for c in s) - sp

def grain(im, amt=10):
    import numpy as np
    a = np.asarray(im).astype(np.int16); n = np.random.default_rng(1).normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype("uint8"))

# ---------- THE UNSEEN STORY ----------
def unseen_avatar():
    im = Image.open(D + "u_eye3.jpg").convert("RGB")
    cx, cy, r = int(0.475 * im.width), int(0.46 * im.height), int(0.235 * im.width)
    a = im.crop((cx - r, cy - r, cx + r, cy + r)).resize((800, 800), Image.LANCZOS)
    a = ImageEnhance.Contrast(a).enhance(1.15); a = ImageEnhance.Brightness(a).enhance(1.12)
    a.save(O + "unseen_foto_perfil.png")
    im = Image.open(D + "u_eye1.jpg").convert("RGB")
    cx, cy, r = int(0.53 * im.width), int(0.48 * im.height), int(0.30 * im.width)
    b = im.crop((cx - r, cy - r, cx + r, cy + r)).resize((800, 800), Image.LANCZOS)
    ImageEnhance.Brightness(b).enhance(1.15).save(O + "unseen_foto_perfil_alt.png")

def unseen_banner():
    bg = cover(D + "u_bg.jpg", W, H, 0.5, 0.55)
    bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(0.5)).enhance(0.55)
    black = Image.new("RGB", (W, H), (8, 8, 9))
    bg = Image.composite(black, bg, hgrad(W, H, [(0, 255), (0.30, 255), (0.56, 175), (0.78, 40), (1, 20)]))
    eye = Image.open(O + "unseen_foto_perfil.png").resize((380, 380)); m = Image.new("L", eye.size, 0)
    ImageDraw.Draw(m).ellipse((0, 0, 379, 379), fill=255); m = m.filter(ImageFilter.GaussianBlur(2))
    bg.paste(eye, (SX + 10, SY + 22), m)
    d = ImageDraw.Draw(bg)
    d.ellipse((SX + 10, SY + 22, SX + 390, SY + 402), outline=BLOOD, width=5)
    x = SX + 450
    d.text((x, SY + 8), "THE UNSEEN", font=F("anton", 168), fill=(245, 245, 245))
    d.text((x, SY + 205), "STORY", font=F("anton", 92), fill=(245, 245, 245))
    f2 = F("bebas", 50); tw = spaced_len(d, "REAL STORIES THEY LEFT OUT", f2, 9)
    d.rectangle((x + 330, SY + 232, x + 330 + tw + 40, SY + 300), fill=BLOOD)
    spaced(d, (x + 350, SY + 240), "REAL STORIES THEY LEFT OUT", f2, (250, 245, 235), 9)
    f3 = ImageFont.truetype(INTER, 34)
    d.text((x + 4, SY + 340), "NEW STORIES EVERY TUESDAY & FRIDAY", font=f3, fill=BONE)
    grain(bg, 7).save(O + "unseen_banner.png")

# ---------- CONTOS SOMBROSOS ----------
def contos_banner():
    bg = cover(D + "c_bg.jpg", W, H, 0.5, 0.62)
    bg = ImageEnhance.Brightness(bg).enhance(0.8)
    dark = Image.new("RGB", (W, H), (6, 10, 16))
    bg = Image.composite(dark, bg, hgrad(W, H, [(0, 220), (0.25, 200), (0.55, 120), (0.75, 30), (1, 30)]))
    d = ImageDraw.Draw(bg)
    x = SX + 10
    d.text((x, SY - 6), "CONTOS", font=F("anton", 190), fill=(246, 246, 246))
    f = F("anton", 150); s = "SOMBROSOS"; tw = d.textlength(s, font=f)
    d.rectangle((x - 6, SY + 222, x + tw + 34, SY + 400), fill=(196, 22, 30))
    d.text((x + 14, SY + 224), s, font=f, fill=(250, 250, 250))
    f3 = F("bebas", 54); x2 = x + tw + 90
    d.text((x2, SY + 230), "LENDAS DO BRASIL QUE", font=f3, fill=(235, 235, 235))
    d.text((x2, SY + 284), "NÃO TE DEIXAM DORMIR", font=f3, fill=(235, 235, 235))
    f4 = ImageFont.truetype(INTER, 30); t = "HISTÓRIAS NOVAS • SEG E QUI • 21H"
    tw4 = d.textlength(t, font=f4)
    d.rounded_rectangle((x2, SY + 352, x2 + tw4 + 36, SY + 402), 8, outline=(196, 22, 30), width=3)
    d.text((x2 + 18, SY + 359), t, font=f4, fill=(235, 235, 235))
    bg.save(O + "contos_banner.png")

# ---------- RANKEADO BR ----------
def rank_banner():
    bg = Image.new("RGB", (W, H), (14, 14, 16)); d = ImageDraw.Draw(bg)
    for k in range(-H, W, 70): d.polygon([(k, 0), (k + 26, 0), (k + 26 + H, H), (k + H, H)], fill=(19, 19, 22))
    # pódio / barras de ranking ao fundo (direita)
    bars = [0.35, 0.5, 0.42, 0.66, 0.58, 0.82, 1.0]
    for i, b in enumerate(bars):
        bx = 1640 + i * 120; bh = int(560 * b)
        d.rounded_rectangle((bx, 1060 - bh, bx + 92, 1060), 10, fill=(255, 205, 0) if i == 6 else (40, 40, 46))
    d.text((1640 + 6 * 120 + 46, 1060 - 560 - 70), "1º", font=F("anton", 90), fill=YEL, anchor="mm")
    lg = Image.open(D + "yt_av_rankeado.jpg").convert("RGB").resize((400, 400), Image.LANCZOS)
    m = Image.new("L", (400, 400), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 399, 399), 60, fill=255)
    bg.paste(lg, (SX + 5, SY + 12), m)
    x = SX + 450
    d.text((x, SY - 10), "RANKEADO", font=F("anton", 200), fill=YEL)
    xb = x + d.textlength("RANKEADO", font=F("anton", 200)) + 26
    d.rounded_rectangle((xb, SY + 40, xb + 150, SY + 150), 14, fill=(36, 140, 70))
    d.text((xb + 75, SY + 95), "BR", font=F("anton", 84), fill=(255, 255, 255), anchor="mm")
    d.text((x + 4, SY + 250), "DO 10º AO 1º: O MAIOR, O MAIS CARO,", font=F("bebas", 58), fill=(240, 240, 240))
    d.text((x + 4, SY + 305), "O MAIS RÁPIDO E O MAIS PERIGOSO DO MUNDO", font=F("bebas", 58), fill=(240, 240, 240))
    f4 = ImageFont.truetype(INTERB, 30); t = "VÍDEO NOVO TODO DIA • 18H"
    tw = d.textlength(t, font=f4)
    d.rounded_rectangle((x, SY + 372, x + tw + 40, SY + 422), 10, fill=YEL)
    d.text((x + 20, SY + 379), t, font=f4, fill=(14, 14, 16))
    bg.save(O + "rankeado_banner.png")

def preview():
    ims = [Image.open(O + n) for n in ("unseen_banner.png", "contos_banner.png", "rankeado_banner.png")]
    c = Image.new("RGB", (1280, 720 * 3 + 40), (255, 255, 255))
    for i, im in enumerate(ims):
        t = im.resize((1280, 720)); dd = ImageDraw.Draw(t)
        dd.rectangle((SX / 2, SY / 2, (SX + 1546) / 2, (SY + 423) / 2), outline=(0, 255, 0), width=2)
        c.paste(t, (0, i * 740))
    c.save("/tmp/claude-0/banners.jpg", quality=85)
    a = Image.open(O + "unseen_foto_perfil.png"); b = Image.open(O + "unseen_foto_perfil_alt.png")
    c2 = Image.new("RGB", (1000, 500), (30, 30, 30))
    for i, im in enumerate((a, b)):
        t = im.resize((400, 400)); m = Image.new("L", (400, 400), 0); ImageDraw.Draw(m).ellipse((0, 0, 399, 399), fill=255)
        c2.paste(t, (50 + 500 * i, 10), m); s = im.resize((88, 88)); m2 = m.resize((88, 88)); c2.paste(s, (380 + 500 * i, 400), m2)
    c2.save("/tmp/claude-0/avatars.jpg")

unseen_avatar(); unseen_banner(); contos_banner(); rank_banner(); preview()
