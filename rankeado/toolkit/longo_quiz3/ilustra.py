# Ilustrações próprias para itens sem foto livre (rótulo "ILUSTRAÇÃO" na tela)
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, random, sys
W, H = 1200, 900
def grad(c1, c2):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        u = y / H; d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * u) for a, b in zip(c1, c2)))
    return im
def soft_shadow(im, poly_or_box, kind="ellipse", off=(0, 30), blur=30, a=140):
    m = Image.new("L", im.size, 0); dm = ImageDraw.Draw(m)
    if kind == "ellipse": dm.ellipse(poly_or_box, fill=a)
    else: dm.polygon(poly_or_box, fill=a)
    m = m.filter(ImageFilter.GaussianBlur(blur))
    im.paste((0, 0, 0), off, m)
# --- torrada de queijo num prato
def torrada():
    im = grad((70, 40, 30), (30, 18, 14)); d = ImageDraw.Draw(im)
    soft_shadow(im, (230, 560, 970, 820)); d = ImageDraw.Draw(im)
    d.ellipse((200, 500, 1000, 800), fill=(240, 240, 236)); d.ellipse((260, 530, 940, 770), fill=(225, 225, 220))
    # fatia de pão (forma clássica)
    def slice_(dx, dy, col, crust):
        pts = [(380+dx, 690+dy), (380+dx, 420+dy), (360+dx, 360+dy), (390+dx, 290+dy), (480+dx, 250+dy), (600+dx, 245+dy), (720+dx, 250+dy), (810+dx, 290+dy), (840+dx, 360+dy), (820+dx, 420+dy), (820+dx, 690+dy)]
        d.polygon(pts, fill=crust)
        inner = [(x + (600+dx - x) * 0.09, y + (470+dy - y) * 0.09) for x, y in pts]
        d.polygon(inner, fill=col)
    slice_(0, 0, (222, 160, 80), (140, 80, 30))
    # queijo derretido escorrendo
    d.rounded_rectangle((400, 470, 800, 520), 20, fill=(250, 196, 60))
    for x in (430, 520, 610, 700, 760):
        h = random.Random(x).randint(40, 120); d.rounded_rectangle((x, 500, x + 34, 500 + h), 17, fill=(250, 196, 60))
    # marcas de tostado + "rosto" sugerido (só sombras suaves)
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    dm.ellipse((520, 300, 690, 470), fill=90); dm.ellipse((545, 350, 580, 380), fill=150); dm.ellipse((625, 350, 660, 380), fill=150)
    dm.ellipse((585, 410, 620, 430), fill=130)
    m = m.filter(ImageFilter.GaussianBlur(16)); im.paste((110, 60, 20), (0, 0), m)
    # mordida
    return im
# --- banana presa com fita prateada numa parede branca
def banana():
    im = grad((236, 234, 228), (214, 212, 205))
    # banana: faixa curva com espessura variável (centro do arco abaixo)
    cx, cy, R = 600, 170, 380
    outer, inner = [], []
    N = 60
    for i in range(N + 1):
        u = i / N; a = math.radians(25 + 130 * u)
        th = 24 + 110 * math.sin(math.pi * u) ** 0.7
        x, y = cx + R * math.cos(a), cy + R * math.sin(a); nx, ny = math.cos(a), math.sin(a)
        outer.append((x + nx * th / 2, y + ny * th / 2)); inner.append((x - nx * th / 2, y - ny * th / 2))
    poly = outer + inner[::-1]
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    im.paste((110, 108, 100), (16, 26), m.filter(ImageFilter.GaussianBlur(20)).point(lambda v: int(v * 0.55)))
    im.paste((246, 206, 38), (0, 0), m)
    # brilho na parte de cima
    hl = Image.new("L", (W, H), 0); dh = ImageDraw.Draw(hl)
    dh.line([((o[0] * 0.55 + i_[0] * 0.45), (o[1] * 0.55 + i_[1] * 0.45)) for o, i_ in zip(outer[8:-8], inner[8:-8])], fill=200, width=16)
    im.paste((255, 240, 150), (0, 0), hl.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im)
    # pontas escuras
    for pt in (outer[0], outer[-1]):
        d.ellipse((pt[0] - 16, pt[1] - 16, pt[0] + 16, pt[1] + 16), fill=(100, 72, 28))
    # fita prateada atravessando o meio da banana
    mid = ((outer[N // 2][0] + inner[N // 2][0]) / 2, (outer[N // 2][1] + inner[N // 2][1]) / 2)
    tape = Image.new("RGBA", (130, 360), (192, 194, 198, 238)); dt = ImageDraw.Draw(tape)
    for y in range(0, 360, 12): dt.line((0, y, 130, y), fill=(172, 174, 180, 238), width=2)
    dt.line((0, 0, 0, 360), fill=(150, 150, 156, 255), width=5); dt.line((129, 0, 129, 360), fill=(150, 150, 156, 255), width=5)
    tape = tape.rotate(4, expand=True, resample=Image.BICUBIC)
    im.paste(tape, (int(mid[0] - tape.width / 2), int(mid[1] - tape.height / 2)), tape)
    return im
# --- diamante rosa facetado
def diamante():
    im = grad((40, 10, 40), (12, 4, 20)); d = ImageDraw.Draw(im)
    cx, cy = 600, 470
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse((250, 150, 950, 800), fill=120)
    im.paste((255, 120, 200), (0, 0), glow.filter(ImageFilter.GaussianBlur(90)))
    d = ImageDraw.Draw(im)
    top = [(cx - 300, cy - 60), (cx - 180, cy - 210), (cx + 180, cy - 210), (cx + 300, cy - 60)]
    bot = (cx, cy + 330)
    cols = [(255, 150, 210), (240, 100, 180), (255, 190, 230), (220, 80, 160), (250, 130, 200), (200, 60, 140)]
    # coroa
    xs = [cx - 300, cx - 180, cx - 60, cx + 60, cx + 180, cx + 300]
    d.polygon(top, fill=(250, 140, 205))
    for j in range(5):
        a, b = xs[j], xs[j + 1]
        d.polygon([(a, cy - 60), ((a + b) / 2, cy - 210 + (0 if j % 2 else 0)), (b, cy - 60)], fill=cols[j % 6])
    d.polygon([(cx - 180, cy - 210), (cx + 180, cy - 210), (cx + 90, cy - 150), (cx - 90, cy - 150)], fill=(255, 205, 235))
    # pavilhão
    for j in range(5):
        a, b = xs[j], xs[j + 1]
        d.polygon([(a, cy - 60), (b, cy - 60), bot], fill=cols[(j + 3) % 6])
    for x in xs: d.line((x, cy - 60, bot[0], bot[1]), fill=(255, 220, 240), width=3)
    d.line((cx - 300, cy - 60, cx + 300, cy - 60), fill=(255, 230, 245), width=4)
    for j in range(5):
        a, b = xs[j], xs[j + 1]; d.line((a, cy - 60, (a + b) / 2, cy - 210), fill=(255, 225, 240), width=3); d.line(((a + b) / 2, cy - 210, b, cy - 60), fill=(255, 225, 240), width=3)
    # brilhos
    for (x, y, s) in ((cx - 120, cy - 170, 40), (cx + 210, cy - 40, 28), (cx - 40, cy + 120, 22)):
        d.polygon([(x, y - s), (x + s / 5, y - s / 5), (x + s, y), (x + s / 5, y + s / 5), (x, y + s), (x - s / 5, y + s / 5), (x - s, y), (x - s / 5, y - s / 5)], fill=(255, 255, 255))
    return im
# --- caixinha de jogo lacrada (genérica, sem marca)
def jogo():
    im = grad((30, 40, 90), (10, 14, 40)); d = ImageDraw.Draw(im)
    soft_shadow(im, (330, 760, 870, 840)); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 360, 120, 840, 800
    d.rounded_rectangle((x0 + 40, y0 - 30, x1 + 40, y1 - 30), 18, fill=(150, 20, 20))      # lateral
    d.rounded_rectangle((x0, y0, x1, y1), 18, fill=(220, 30, 30))
    d.rounded_rectangle((x0 + 30, y0 + 30, x1 - 30, y0 + 170), 14, fill=(255, 214, 60))
    try: f = ImageFont.truetype("/home/claude/fonts/Anton-Regular.ttf", 120); f2 = ImageFont.truetype("/home/claude/fonts/Anton-Regular.ttf", 300)
    except Exception: f = f2 = None
    d.text(((x0 + x1) / 2, y0 + 100), "GAME", font=f, fill=(180, 20, 20), anchor="mm")
    d.text(((x0 + x1) / 2, (y0 + y1) / 2 + 110), "64", font=f2, fill=(255, 255, 255), anchor="mm", stroke_width=10, stroke_fill=(120, 10, 10))
    for i in range(7):
        a = i / 7 * 2 * math.pi; r = 40; sx, sy = (x0 + x1) / 2 + 170 * math.cos(a), (y0 + y1) / 2 + 110 + 170 * math.sin(a)
        d.regular_polygon((sx, sy, 22), 5, fill=(255, 220, 70))
    # plástico lacrado: reflexo diagonal
    gl = Image.new("L", (W, H), 0); dg = ImageDraw.Draw(gl); dg.polygon([(x0, y0 + 160), (x0 + 160, y0), (x0 + 300, y0), (x0, y0 + 300)], fill=90)
    im.paste((255, 255, 255), (0, 0), gl.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((x0 - 6, y0 - 6, x1 + 6, y1 + 6), 22, outline=(235, 240, 255), width=4)
    return im
# --- carta manuscrita antiga
def carta():
    im = grad((60, 50, 40), (24, 20, 16)); d = ImageDraw.Draw(im)
    soft_shadow(im, [(300, 120), (900, 90), (930, 820), (330, 850)], kind="poly", blur=25)
    paper = Image.new("RGB", (560, 740), (244, 236, 214)); dp = ImageDraw.Draw(paper)
    r = random.Random(7)
    for k in range(26):
        y = 70 + k * 25; x = 50
        while x < 500:
            w = r.randint(20, 70); dp.line((x, y + r.randint(-1, 1), min(500, x + w), y + r.randint(-1, 1)), fill=(40, 40, 90), width=3); x += w + r.randint(8, 16)
        if k == 25: break
    dp.line((300, 700, 470, 690), fill=(40, 40, 90), width=4); dp.arc((300, 650, 360, 710), 180, 360, fill=(40, 40, 90), width=4)
    paper = paper.rotate(3, expand=True, resample=Image.BICUBIC, fillcolor=(0, 0, 0))
    m = Image.new("L", paper.size, 0); ImageDraw.Draw(m).polygon([(0, 0), (paper.width, 0), (paper.width, paper.height), (0, paper.height)], fill=255)
    m2 = Image.new("L", (560, 740), 255).rotate(3, expand=True)
    im.paste(paper, (320, 90), m2)
    return im
OUT = {"torr": torrada, "ban": banana, "pink": diamante, "mario": jogo, "ein": carta}
for k in (sys.argv[1:] or OUT):
    OUT[k]().save(f"fotos/{k}.jpg", quality=92); print("ok", k)
