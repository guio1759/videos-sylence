import sys, json, math, random
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

D = "/home/claude/rk11/"
WD = Words(D, fix={"QUATROCENTOS E": "QUATROCENTOS E"})
AF = "/home/claude/videos-sylence/assets/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))

BRASIL = 8510  # mil km2
MAXA = 14200
# rank, nome, onde, mil km2, tipo, foto, crédito na tela
B = [
 (10, "GRANDE BACIA", "ESTADOS UNIDOS", 492, "F", "p10.jpg", "Foto: Ken Lund / Wikimedia Commons, CC BY-SA 2.0"),
 (9, "DESERTO SÍRIO", "SÍRIA · JORDÂNIA · IRAQUE", 500, "Q", "p09.jpg", "Foto: yeowatzup / Wikimedia Commons, CC BY 2.0"),
 (8, "GRANDE VITÓRIA", "AUSTRÁLIA", 650, "Q", "p08.jpg", "Foto: Marian Deschain / Wikimedia Commons, CC BY-SA 3.0"),
 (7, "PATAGÔNIA", "ARGENTINA", 673, "F", "p07.jpg", "Foto: Pixabay"),
 (6, "KALAHARI", "BOTSUANA · NAMÍBIA · ÁFRICA DO SUL", 930, "Q", "p06.jpg", "Foto: Giles Laurent / Wikimedia Commons, CC BY-SA 4.0"),
 (5, "GOBI", "MONGÓLIA · CHINA", 1300, "F", "p05.jpg", "Foto: Pixabay"),
 (4, "ARÁBIA", "PENÍNSULA ARÁBICA", 2300, "Q", "p04.jpg", "Foto: Srk60 / Wikimedia Commons, CC BY-SA 4.0"),
 (3, "SAARA", "11 PAÍSES DA ÁFRICA", 9000, "Q", "p03.jpg", "Foto: Luca Galuzzi / Wikimedia Commons, CC BY-SA 2.5"),
 (2, "ÁRTICO", "GROENLÂNDIA · CANADÁ · RÚSSIA…", 13900, "G", "p02.jpg", "Foto: Nationalmuseet (Dinamarca) / Wikimedia Commons, CC BY-SA 2.0"),
 (1, "ANTÁRTIDA", "O CONTINENTE INTEIRO", 14200, "G", "p01.jpg", "Foto: Pixabay"),
]
SAND = (232, 176, 96); SAND2 = (196, 128, 58); DUSK = (44, 22, 18); DUSK2 = (98, 46, 28)
ICE = (205, 238, 255); ICE2 = (120, 190, 235); NIGHT = (8, 22, 44); NIGHT2 = (20, 60, 100)
RED = (230, 60, 45); ORANGE = (255, 130, 40); CYAN = (110, 215, 255)
TIPO = {"Q": ("DESERTO QUENTE", ORANGE), "F": ("DESERTO FRIO", (90, 150, 230)), "G": ("DESERTO DE GELO", (60, 170, 240))}

_ph = {}
def photo(fn, w, h, fy=0.5):
    k = (fn, w, h, fy)
    if k not in _ph: _ph[k] = cover(Image.open(D + "fotos/use/" + fn).convert("RGB"), w, h, fy=fy)
    return _ph[k]

_bgc = {}
def bg(t, k, ice):
    key = ice
    if key not in _bgc:
        img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
        top, bot = (NIGHT2, NIGHT) if ice else (DUSK2, DUSK)
        for y in range(0, H, 4): d.rectangle((0, y, W, y + 4), fill=mixc(top, bot, y / H))
        _bgc[key] = img
    img = _bgc[key].copy(); d = ImageDraw.Draw(img)
    # dunas / montes de gelo ao fundo
    col = (70, 36, 24) if not ice else (16, 44, 78)
    pts = [(0, H)]
    for x in range(0, W + 20, 20): pts.append((x, 1560 + 40 * math.sin(x / 140 + t * 0.4 + k) + 25 * math.sin(x / 55)))
    pts.append((W, H)); d.polygon(pts, fill=col)
    # grãos de areia / neve voando
    rnd = random.Random(k * 7)
    for i in range(60):
        x0 = rnd.uniform(0, W); y0 = rnd.uniform(0, H); sp = rnd.uniform(60, 220)
        x = (x0 + sp * t * (1.6 if not ice else 0.6)) % W; y = (y0 + sp * t * (0.15 if not ice else 0.9)) % H
        r = rnd.uniform(1.5, 4.5)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 200, 140) if not ice else (235, 245, 255))
    return img

def pills(img, rank, ice):
    d = ImageDraw.Draw(img); x0 = 70; w = (W - 140) / 10
    for i, r in enumerate(range(10, 0, -1)):
        x = x0 + i * w; on = r == rank; done = r > rank
        c = (255, 214, 90) if on else ((SAND2 if not ice else ICE2) if done else (80, 60, 55) if not ice else (40, 60, 95))
        d.rounded_rectangle((x + 4, 70, x + w - 4, 112), 14, fill=c)
        d.text((x + w / 2, 91), str(r), font=BE(34), fill=(30, 20, 10) if on else WHITE, anchor="mm")

def fmt_area(a):  # mil km2 -> texto
    return f"{int(round(a * 1000)):,}".replace(",", ".")

def hourglass(img, x0, y0, w, h, frac, flowing, t, ice):
    """ampulheta: bulbo de baixo enche com frac (0..1)"""
    d = ImageDraw.Draw(img); cx = x0 + w / 2; mid = y0 + h / 2; neck = 14
    frame = (120, 80, 40) if not ice else (150, 190, 220)
    grain = SAND if not ice else ICE
    # moldura
    d.rounded_rectangle((x0 - 20, y0 - 30, x0 + w + 20, y0 - 6), 10, fill=frame)
    d.rounded_rectangle((x0 - 20, y0 + h + 6, x0 + w + 20, y0 + h + 30), 10, fill=frame)
    glass = [(x0, y0), (x0 + w, y0), (cx + neck, mid), (x0 + w, y0 + h), (x0, y0 + h), (cx - neck, mid)]
    d.polygon(glass, fill=(255, 255, 255) if False else (40, 30, 30) if not ice else (20, 40, 70), outline=(255, 245, 230), width=6)
    # areia de cima (diminui)
    top = 1 - frac; th_ = (h / 2 - 12) * top
    if th_ > 2:
        yt = mid - th_; half = lambda y: (w / 2) * (mid - y) / (h / 2) + neck * (1 - (mid - y) / (h / 2))
        d.polygon([(cx - half(yt) + 8, yt), (cx + half(yt) - 8, yt), (cx + neck - 4, mid - 4), (cx - neck + 4, mid - 4)], fill=grain)
    # areia de baixo (enche, em monte)
    bh = (h / 2 - 14) * frac
    if bh > 2:
        yb = y0 + h - bh
        def halfb(y): return (w / 2) * (y - mid) / (h / 2) + neck * (1 - (y - mid) / (h / 2))
        hw = halfb(yb) - 8
        d.polygon([(x0 + 8, y0 + h - 6), (x0 + w - 8, y0 + h - 6), (cx + hw, yb + 18), (cx, yb - 10), (cx - hw, yb + 18)], fill=grain)
    if flowing:
        for i in range(10):
            yy = mid + ((t * 900 + i * 37) % (h / 2 - 10))
            d.ellipse((cx - 4, yy - 4, cx + 4, yy + 4), fill=grain)
        d.line((cx, mid, cx, y0 + h - bh - 4), fill=grain, width=4)

def brasil_bar(img, x0, y0, w, a, grow, ice):
    d = ImageDraw.Draw(img)
    scale = w / 2.0  # barra cobre 2 Brasis
    d.text((x0, y0 - 18), "TAMANHO DO BRASIL", font=BE(40), fill=(255, 230, 190) if not ice else (210, 235, 255), anchor="ls")
    d.rounded_rectangle((x0, y0, x0 + w, y0 + 56), 28, fill=(30, 20, 20) if not ice else (12, 30, 55), outline=(255, 255, 255), width=3)
    fr = min(2.0, a / BRASIL * grow)
    if fr > 0.02:
        d.rounded_rectangle((x0 + 4, y0 + 4, x0 + 4 + max(30, (w - 8) * fr / 2), y0 + 52), 24, fill=(40, 170, 80))
    xb = x0 + scale
    d.line((xb, y0 - 8, xb, y0 + 64), fill=(255, 214, 90), width=5)
    d.text((xb, y0 + 96), "1 BRASIL", font=BE(34), fill=(255, 214, 90), anchor="mm")
    v = a / BRASIL
    if grow >= 0.999:
        txt = f"{v*100:.1f}% DO BRASIL".replace(".", ",") if v < 1 else (f"{v:.2f} BRASIS".replace(".", ",") if v < 1.1 else f"{v:.1f} BRASIS".replace(".", ","))
        if 1 <= v < 1.1: txt = "MAIOR QUE O BRASIL"
        d.text((x0 + w / 2, y0 + 160), txt, font=F("an", 64), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=BLACK)

def stamp(img, text, cx, cy, sz, ang, col, u):
    if u <= 0: return
    f = F("an", sz); tw = int(ImageDraw.Draw(img).textlength(text, font=f)) + 60
    s = Image.new("RGBA", (tw, int(sz * 1.5)), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
    ds.rounded_rectangle((4, 4, tw - 4, s.height - 4), 18, outline=WHITE, width=8, fill=col + (235,))
    ds.text((tw / 2, s.height / 2), text, font=f, fill=WHITE, anchor="mm")
    sc = 1 + 1.2 * (1 - ease(u)); s = s.resize((max(1, int(s.width * sc)), max(1, int(s.height * sc))))
    s = s.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)

def card(img, fn, cred, t, Dk, y0, fy=0.5):
    pw, ph = 940, 560; big = photo(fn, pw + 120, ph + 80, fy)
    z = 1 + 0.07 * t / Dk; cw, ch = int((pw + 120) / z), int((ph + 80) / z)
    cx0 = (pw + 120 - cw) // 2; cy0 = (ph + 80 - ch) // 2
    crop = big.crop((cx0, cy0, cx0 + cw, cy0 + ch)).resize((pw, ph))
    shadow(img, (70, y0, 70 + pw, y0 + ph), r=36)
    img.paste(crop, (70, y0), rounded_mask(pw, ph, 36))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((70, y0, 70 + pw, y0 + ph), 36, outline=(255, 240, 220), width=5)
    d.text((92, y0 + ph - 22), cred, font=IN(21), fill=(240, 240, 240), anchor="ls", stroke_width=2, stroke_fill=BLACK)

def scene(k):
    durs = json.load(open(D + "durs.json")); Dk = durs[k]
    def fn(t, Dd):
        if k == 0: return intro(t, Dk)
        if k == 11: return outro(t, Dk)
        r, nome, onde, a, tipo, foto, cred = B[k - 1]
        ice = tipo == "G"
        img = bg(t, k, ice); d = ImageDraw.Draw(img)
        pills(img, r, ice)
        d.text((W - 60, 760), str(r), font=F("an", 560), fill=(78, 40, 28) if not ice else (22, 58, 100), anchor="rm")
        ua = ease((t - 0.05) / 0.35)
        y0 = int(400 + 70 * (1 - ua))
        card(img, foto, cred, t, Dk, y0)
        d = ImageDraw.Draw(img)
        lab, lc = TIPO[tipo]; bu = back((t - 0.35) / 0.3)
        if bu > 0:
            f = BE(int(46 * bu)); tw_ = d.textlength(lab, font=f)
            d.rounded_rectangle((W - 90 - tw_ - 30, y0 + 24, W - 90, y0 + 24 + 64 * bu), 18, fill=lc)
            d.text((W - 90 - 15 - tw_ / 2, y0 + 24 + 33 * bu), lab, font=f, fill=WHITE, anchor="mm")
        u = back(t / 0.3)
        d.text((80, 225), f"#{r}", font=F("an", int(150 * max(0.01, u))), fill=GOLD, anchor="lm", stroke_width=6, stroke_fill=BLACK)
        nx = 80 + int(-500 * (1 - ease((t - 0.1) / 0.3)))
        fsz = 120
        while d.textlength(nome, font=F("an", fsz)) > W - 340 and fsz > 64: fsz -= 6
        d.text((nx + 240, 225), nome, font=F("an", fsz), fill=WHITE, anchor="lm", stroke_width=6, stroke_fill=BLACK)
        osz = 52
        while d.textlength(onde, font=BE(osz)) > W - 340 and osz > 30: osz -= 4
        d.text((nx + 242, 322), onde, font=BE(osz), fill=(255, 200, 120) if not ice else CYAN, anchor="lm")
        grow = ease((t - 0.3) / max(0.8, Dk * 0.55))
        hourglass(img, 90, 1035, 250, 420, math.sqrt(a / MAXA) * grow, grow < 0.999, t, ice)
        d = ImageDraw.Draw(img)
        val = a * grow
        d.text((690, 1080), fmt_area(val), font=F("an", 128), fill=GOLD if grow >= 0.999 else WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
        d.text((690, 1185), "KM²", font=F("an", 64), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=BLACK)
        brasil_bar(img, 420, 1290, 580, a, grow, ice)
        WD.caption(img, k, t, 1720, size=90)
        if r == 3 and t > Dk * 0.6:
            stamp(img, "SÓ O 3º?!", W / 2, 900, 96, -6, RED, (t - Dk * 0.6) / 0.25)
        if r == 2 and t > 0.6 and t < Dk * 0.75:
            stamp(img, "DESERTO DE GELO?!", W / 2, 900, 80, 5, (40, 120, 220), (t - 0.6) / 0.25)
        if r == 1 and t < 0.3:
            img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.75 * (1 - t / 0.3))
        return img
    return fn

def intro(t, Dk):
    img = Image.new("RGB", (W, H), BLACK)
    a = photo("p03.jpg", W, 960); b = photo("p01.jpg", W, 960)
    za = 1 + 0.06 * t / Dk
    a2 = a.resize((int(W * za), int(960 * za))).crop((0, 0, W, 960))
    img.paste(a2, (0, 0)); img.paste(b, (0, 960))
    d = ImageDraw.Draw(img)
    # tarja no meio
    d.rectangle((0, 900, W, 1020), fill=(20, 14, 10))
    f = F("an", 92)
    d.text((W / 2, 960), "O MAIOR DESERTO DO MUNDO", font=f, fill=WHITE, anchor="mm")
    # X no Saara cedo (gancho visual < 1,5 s)
    ux = ease((t - 0.35) / 0.3)
    if ux > 0:
        L = 220 * ux; cx, cy = W / 2, 470
        for s in (1, -1):
            d.line((cx - L, cy - s * L, cx + L, cy + s * L), fill=RED, width=34)
        d.text((W / 2, 760), "SAARA", font=F("an", 120), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    if t > 1.2:
        stamp(img, "ENTÃO QUAL É?", W / 2, 1360, 100, -4, (40, 120, 220), (t - 1.2) / 0.25)
    if t > 2.4:
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((W / 2 - 360, 1560, W / 2 + 360, 1660), 26, fill=GOLD)
        d.text((W / 2, 1610), "CABEM 1,7 BRASIL NELE", font=F("an", 66), fill=(30, 20, 10), anchor="mm")
    if t < 0.1: img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.3 * (1 - t / 0.1))
    d = ImageDraw.Draw(img)
    d.text((24, 878), "Foto: Luca Galuzzi / Wikimedia Commons, CC BY-SA 2.5", font=IN(20), fill=(235, 235, 235), anchor="ls", stroke_width=2, stroke_fill=BLACK)
    d.text((24, H - 24), "Foto: Pixabay", font=IN(20), fill=(235, 235, 235), anchor="ls", stroke_width=2, stroke_fill=BLACK)
    WD.caption(img, 0, t, 1780, size=88)
    return img

def outro(t, Dk):
    ph = photo("p01.jpg", W + 160, H + 160)
    z = 1.0 + 0.08 * t / Dk; cw, ch = int((W + 160) / z), int((H + 160) / z)
    ox, oy = (W + 160 - cw) // 2, (H + 160 - ch) // 2
    img = ph.crop((ox, oy, ox + cw, oy + ch)).resize((W, H))
    img = ImageEnhance.Brightness(img).enhance(0.5)
    d = ImageDraw.Draw(img)
    u = max(0.01, back(t / 0.3))
    f = F("an", int(112 * u))
    d.text((W / 2, 420), "A ANTÁRTIDA", font=f, fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    d.text((W / 2, 560), "É UM DESERTO?", font=f, fill=GOLD, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    for i, (txt, col, x) in enumerate([("SIM", (40, 170, 80), W / 2 - 220), ("NÃO", RED, W / 2 + 220)]):
        pu = back((t - 0.5 - 0.2 * i) / 0.3)
        if pu > 0:
            r = int(150 * pu); d.ellipse((x - r, 950 - r, x + r, 950 + r), fill=col, outline=WHITE, width=8)
            d.text((x, 950), txt, font=F("an", int(96 * pu)), fill=WHITE, anchor="mm")
    if t > 1.4:
        d.rounded_rectangle((W / 2 - 330, 1240, W / 2 + 330, 1350), 30, fill=GOLD)
        d.text((W / 2, 1295), "COMENTA AÍ", font=F("an", 80), fill=(30, 20, 10), anchor="mm")
    d.text((40, 40), "Foto: Pixabay", font=IN(22), fill=(220, 220, 220), anchor="lt")
    d.text((W / 2, H - 70), "Áreas: Wikipedia / Live Science / WorldAtlas · Trilha: \"Crossing the Chasm\" Kevin MacLeod (incompetech.com) CC BY 4.0", font=IN(18), fill=(210, 210, 210), anchor="mm")
    WD.caption(img, 11, t, 1640, size=88)
    return img

if __name__ == "__main__":
    import sys as _s
    if len(_s.argv) > 1 and _s.argv[1] == "stills":
        durs = json.load(open(D + "durs.json"))
        for k, t in [(0, 0.0), (0, 0.6), (0, 1.5), (0, 3.0), (1, 3.5), (4, 3.0), (8, 4.0), (9, 2.0), (10, 4.0), (11, 3.0)]:
            scene(k)(t, durs[k]).convert("RGB").save(f"{D}st_{k}_{t}.png")
    else:
        main(scene, D + "durs.json", 12, D + "sc", None)
