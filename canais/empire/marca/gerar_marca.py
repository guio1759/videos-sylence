import sys
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from fonts import F

OUT = sys.argv[1]
BG = (14, 15, 18); BG2 = (28, 30, 36)
GOLD = (222, 178, 82); GOLD2 = (250, 214, 130); RED = (214, 64, 58); CREAM = (236, 230, 216)
INTER_B = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

def radial(w, h, c0, c1, cx=0.5, cy=0.45):
    img = Image.new("RGB", (w, h), c1)
    d = ImageDraw.Draw(img)
    r = int(max(w, h) * 0.75)
    steps = 90
    for i in range(steps, 0, -1):
        t = i / steps
        col = tuple(int(c0[k] * (1 - t) + c1[k] * t) for k in range(3))
        rr = int(r * t)
        d.ellipse([w * cx - rr, h * cy - rr, w * cx + rr, h * cy + rr], fill=col)
    return img.filter(ImageFilter.GaussianBlur(20))

def emblem(size):
    """Coluna de templo feita de barras de gráfico + linha que sobe e despenca."""
    s = size
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u = s / 100
    # frontão
    d.polygon([(14 * u, 30 * u), (50 * u, 10 * u), (86 * u, 30 * u)], fill=GOLD)
    d.polygon([(24 * u, 27 * u), (50 * u, 16 * u), (76 * u, 27 * u)], fill=BG)
    d.rectangle([12 * u, 31 * u, 88 * u, 36 * u], fill=GOLD)
    # colunas = barras do gráfico (alturas diferentes, base alinhada)
    base = 86 * u
    tops = [52, 44, 40, 58]
    xs = [20, 36, 52, 68]
    for x, t in zip(xs, tops):
        d.rounded_rectangle([x * u, t * u, (x + 11) * u, base], radius=int(1.2 * u), fill=GOLD)
    d.rectangle([12 * u, base, 88 * u, base + 5 * u], fill=GOLD)
    # linha: sobe e despenca (ascensão e queda)
    pts = [(14 * u, 72 * u), (34 * u, 60 * u), (50 * u, 48 * u), (62 * u, 42 * u), (76 * u, 70 * u), (88 * u, 80 * u)]
    w = max(2, int(3.2 * u))
    d.line(pts[:4], fill=CREAM, width=w, joint="curve")
    d.line(pts[3:], fill=RED, width=w, joint="curve")
    for p, c in [(pts[3], CREAM), (pts[-1], RED)]:
        r = 2.6 * u
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
    return im

def avatar(path, S=800):
    img = radial(S, S, BG2, BG)
    em = emblem(int(S * 0.62))
    img.paste(em, (int(S * 0.19), int(S * 0.12)), em)
    d = ImageDraw.Draw(img)
    f = F("bebas", int(S * 0.13))
    txt = "EMPIRE MATH"
    tw = d.textlength(txt, font=f)
    d.text(((S - tw) / 2, S * 0.73), txt, font=f, fill=CREAM)
    img.save(path, quality=95)

def banner(path, W=2560, H=1440):
    img = radial(W, H, BG2, BG, cy=0.5)
    d = ImageDraw.Draw(img)
    # grade sutil de gráfico
    for y in range(0, H, 80):
        d.line([(0, y), (W, y)], fill=(22, 23, 28), width=1)
    # área segura 1546x423 centrada
    sx, sy = (W - 1546) // 2, (H - 423) // 2
    em = emblem(360)
    img.paste(em, (sx + 20, sy + 30), em)
    f1 = F("bebas", 190); f2 = ImageFont.truetype(INTER_B, 44); f3 = ImageFont.truetype(INTER_B, 34)
    x = sx + 420
    d.text((x, sy + 40), "EMPIRE ", font=f1, fill=CREAM)
    d.text((x + d.textlength("EMPIRE ", font=f1), sy + 40), "MATH", font=f1, fill=GOLD)
    d.text((x + 6, sy + 250), "How empires make money — and how they lose it.", font=f2, fill=CREAM)
    tag = "NEW VIDEOS EVERY WED & SAT"
    tw = d.textlength(tag, font=f3)
    d.rounded_rectangle([x + 4, sy + 330, x + 4 + tw + 44, sy + 330 + 58], radius=10, fill=GOLD)
    d.text((x + 26, sy + 338), tag, font=f3, fill=BG)
    img.save(path, quality=95)

avatar(OUT + "/empire_math_foto_perfil.png")
banner(OUT + "/empire_math_banner.png")
# prévia do banner com a área segura (só pra conferência)
b = Image.open(OUT + "/empire_math_banner.png").copy(); dd = ImageDraw.Draw(b)
sx, sy = (2560 - 1546) // 2, (1440 - 423) // 2
dd.rectangle([sx, sy, sx + 1546, sy + 423], outline=(0, 255, 0), width=4)
b.resize((1280, 720)).save(OUT + "/_check_banner.jpg")
