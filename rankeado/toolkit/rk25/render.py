import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo POSTO DE SALVA-VIDAS + COPACABÔMETRO: areia com pegadas, mar com espuma no topo,
# torre de salva-vidas com a placa "POSTO N" (a posição do ranking), cartão-postal cuja foto real é
# revelada por uma ONDA que varre a tela, e o COPACABÔMETRO: faixa de calçadão (ondas pretas e brancas)
# que enche de Copacabanas (1 Copacabana = 4 km) até o tamanho da praia.
D = "/home/claude/rk25/"
WD = Words(D)
AF = "/home/claude/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def CV(sz): return ImageFont.truetype(AF + "Caveat-Bold.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json"))
RED = (215, 40, 35); SEA = (18, 120, 150); SEA_D = (8, 70, 98); SAND = (238, 218, 172); INK = (28, 36, 52)
GOLD_ = (255, 196, 40); ORANGE = (255, 120, 20); WET = (196, 170, 120)
# rank, nome, onde, bandeiras, km, foto, palavra do carimbo, carimbo, foco
A = [
 (10, "TRÓIA", "PORTUGAL", ["pt"], 65, "tr", "dezesseis", "16 COPACABANAS!", (0.5, 0.5)),
 (9, "PLAYA NOVILLERO", "NAYARIT · MÉXICO", ["mx"], 82, None, "américa", "Nº 1 DA AMÉRICA DO NORTE", (0.5, 0.5)),
 (8, "NINETY MILE BEACH", "NOVA ZELÂNDIA", ["nz"], 88, "nz", "estrada", "É UMA ESTRADA!", (0.5, 0.5)),
 (7, "GRAND STRAND", "CAROLINA DO SUL · EUA", ["us"], 97, "gs", "carolina", "60 MILHAS DE PRAIA", (0.5, 0.5)),
 (6, "ISTMO DA CURLÂNDIA", "LITUÂNIA · RÚSSIA", ["lt", "ru"], 98, "cu", "dunas", "DUNAS GIGANTES", (0.5, 0.5)),
 (5, "PADRE ISLAND", "TEXAS · EUA", ["us"], 105, "pi", "ilha-barreira", "ILHA-BARREIRA Nº 1", (0.5, 0.5)),
 (4, "COX'S BAZAR", "BANGLADESH", ["bd"], 120, "cx", "ásia", "Nº 1 DA ÁSIA", (0.5, 0.5)),
 (3, "NINETY MILE BEACH", "VICTORIA · AUSTRÁLIA", ["au"], 151, "vi", "areia", "PÓDIO!", (0.5, 0.5)),
 (2, "EIGHTY MILE BEACH", "AUSTRÁLIA OCIDENTAL", ["au"], 220, "em", "deserta", "QUASE DESERTA", (0.5, 0.5)),
 (1, "PRAIA DO CASSINO", "RIO GRANDE DO SUL · BRASIL", ["br"], 254, "ca", "guinness", "RECORDE NO GUINNESS", (0.5, 0.5)),
]
NOMES = {"ca3": "Cassino no verão: carro e churrasco na areia", "al": "navio Altair, encalhado em 1976", "co": "Copacabana, Rio de Janeiro"}
COPA = 4.0

# ---------- fotos ----------
_pc = {}
def photo(fk, w, h, foc=(0.5, 0.5)):
    k = (fk, w, h, foc)
    if k not in _pc:
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        r_im, r_box = im.width / im.height, w / h
        if r_im < r_box / 1.4 or r_im > r_box * 1.6:   # formato muito diferente: inteira + fundo desfocado
            bg = cover(im, w, h).filter(ImageFilter.GaussianBlur(26)); bg = ImageEnhance.Brightness(bg).enhance(0.65)
            s = min(w / im.width, h / im.height); fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
            bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); _pc[k] = bg
        else: _pc[k] = cover(im, w, h, *foc)
    return _pc[k]
def cred(fk):
    if fk is None: return "ilustração · não há foto livre da Playa Novillero"
    m = META.get(fk, {}); a = (m.get("artist") or "autor desconhecido").replace("\n", " ").replace("\t", " ")
    a = a.split("  ")[0].split(" You can")[0].replace("[www.flickr.com/photos/26912057@N02/ ", "").replace("]", "")
    lic = m.get("license", "").replace("Public domain", "domínio público")
    return f"Foto: {a[:38]} ({lic}) · Wikimedia Commons"

_flag = {}
def flag(c, w):
    if (c, w) not in _flag:
        im = Image.open(D + f"flags/{c}.png").convert("RGB")
        _flag[(c, w)] = im.resize((w, int(w * 0.75)), Image.LANCZOS)
    return _flag[(c, w)]

# ---------- ilustração (Novillero, sem foto livre) ----------
def illus(w, h):
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        if y < h * 0.45: d.line((0, y, w, y), fill=mixc((120, 190, 240), (210, 235, 250), y / (h * 0.45)))
        elif y < h * 0.62: d.line((0, y, w, y), fill=mixc((30, 140, 170), (60, 170, 190), (y - h * 0.45) / (h * 0.17)))
        else: d.line((0, y, w, y), fill=mixc((245, 225, 180), (225, 200, 150), (y - h * 0.62) / (h * 0.38)))
    for i in range(6):   # espuma
        yy = h * 0.62 + i * 3; d.line((0, yy, w, yy), fill=(250, 250, 245), width=2)
    d.ellipse((w * 0.72, h * 0.08, w * 0.84, h * 0.28), fill=(255, 236, 160))
    for (px, sc) in ((0.15, 1.0), (0.27, 0.8)):   # coqueiros
        x = w * px; yb = h * 0.92; ht = h * 0.55 * sc
        d.line((x, yb, x + 30 * sc, yb - ht), fill=(120, 84, 50), width=int(16 * sc))
        tx, ty = x + 30 * sc, yb - ht
        for a in range(0, 360, 50):
            r = 120 * sc; ex = tx + r * math.cos(math.radians(a)); ey = ty + r * 0.5 * math.sin(math.radians(a)) + 30 * sc
            d.line((tx, ty, ex, ey), fill=(40, 130, 60), width=int(14 * sc))
    d.text((w / 2, h * 0.8), "ilustração", font=CV(46), fill=(120, 90, 50), anchor="mm")
    return im

# ---------- fundo: areia com pegadas + mar no topo ----------
_bg = None
def bgimg(t=0.0):
    global _bg
    if _bg is None:
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H): d.line((0, y, W, y), fill=mixc((242, 224, 182), (220, 192, 140), y / H))
        rnd = random.Random(5)
        for _ in range(26000):
            x, y = rnd.randrange(W), rnd.randrange(H); v = rnd.randrange(-22, 18)
            c = im.getpixel((x, y)); d.point((x, y), fill=(c[0] + v, c[1] + v, c[2] + v))
        for i in range(16):   # pegadas
            x = 140 + i * 58 + 20 * math.sin(i); y = 1880 - i * 110
            side = 1 if i % 2 else -1
            d.ellipse((x + side * 14 - 9, y - 16, x + side * 14 + 9, y + 10), fill=(214, 188, 140))
        _bg = im
    img = _bg.copy(); d = ImageDraw.Draw(img)
    # mar + espuma ondulando logo abaixo do cabeçalho
    pts = [(0, 150)]
    for x in range(0, W + 20, 20):
        pts.append((x, 205 + 14 * math.sin(x / 70 + t * 2.4) + 8 * math.sin(x / 31 - t * 3.1)))
    pts.append((W, 150))
    d.polygon(pts, fill=SEA)
    d.line(pts[1:-1], fill=(250, 250, 245), width=7)
    pts2 = [(x, y + 16 + 4 * math.sin(x / 40 + t)) for x, y in pts[1:-1]]
    d.line(pts2, fill=(228, 206, 160), width=5)
    return img

def header(img):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 152), fill=SEA_D)
    d.text((W / 2, 56), "AS PRAIAS MAIS LONGAS DO MUNDO", font=F("an", 62), fill=WHITE, anchor="mm")
    d.text((W / 2, 116), "EXTENSÃO DE AREIA EM KM · 1 COPACABANA = 4 KM", font=BE(40), fill=(140, 225, 235), anchor="mm")

# ---------- torre de salva-vidas com a placa POSTO N ----------
TY = 250
def tower(img, t, t0, rank, gold=False):
    u = back((t - t0) / 0.45)
    if u <= 0: return
    dy = (1 - u) * -420
    d = ImageDraw.Draw(img); y = TY + dy
    for x0, x1 in ((80, 100), (250, 230)):   # pernas
        d.line((x0, y + 230, x1 - 10, y + 360), fill=(90, 70, 50), width=10)
    d.line((90, y + 300, 230, y + 300), fill=(90, 70, 50), width=6)
    d.polygon([(46, y + 40), (290, y + 40), (270, y + 0), (66, y + 0)], fill=RED)        # telhado
    d.rectangle((60, y + 40, 276, y + 232), fill=(250, 250, 248), outline=(60, 60, 60), width=4)
    d.rectangle((60, y + 214, 276, y + 232), fill=RED)
    # bandeira tremulando no mastro
    d.line((270, y + 2, 270, y - 110), fill=(60, 60, 60), width=6)
    fl = []
    for i in range(11):
        xx = 272 + i * 9; fl.append((xx, y - 108 + 6 * math.sin(i / 2 + t * 9)))
    fl2 = [(x, yy + 54) for x, yy in reversed(fl)]
    d.polygon(fl + fl2, fill=GOLD_ if gold else RED)
    d.text((168, y + 66), "POSTO", font=F("an", 38), fill=INK, anchor="mm")
    d.text((168, y + 145), f"{rank}", font=F("an", 118), fill=(200, 140, 0) if gold else RED, anchor="mm", stroke_width=3, stroke_fill=INK)

def namebox(img, t, t0, name, where, flags, cur, gold=False):
    u = back((t - t0 - 0.1) / 0.4)
    if u <= 0: return
    d = ImageDraw.Draw(img); x0 = 340 + (1 - u) * 700
    f = F("an", 84)
    while d.textlength(name, font=f) > W - 370: f = F("an", f.size - 4)
    d.text((x0, TY + 52), name, font=f, fill=INK, anchor="lm", stroke_width=5, stroke_fill=WHITE)
    fx = x0
    for c in flags: img.paste(flag(c, 60), (int(fx), TY + 112)); fx += 70
    d.text((fx + 6, TY + 136), where, font=BE(46), fill=SEA_D, anchor="lm")
    # contador de km
    d.rounded_rectangle((x0, TY + 186, x0 + 560, TY + 350), 20, fill=SEA_D if not gold else (120, 80, 0), outline=GOLD_ if gold else WHITE, width=5)
    d.text((x0 + 300, TY + 272), f"{int(round(cur))}", font=F("an", 128), fill=GOLD_ if gold else WHITE, anchor="rm")
    d.text((x0 + 322, TY + 290), "KM", font=F("an", 80), fill=(140, 225, 235) if not gold else WHITE, anchor="lm")

# ---------- cartão-postal revelado pela onda ----------
CX0, CY0, CX1, CY1 = 50, 650, 1030, 1272
PW, PH = 920, 520
def card(img, t, t0, fk, foc, label=None, tilt=0.0, wave_t=None):
    u = back((t - t0) / 0.4)
    if u <= 0.02: return
    cw, ch = CX1 - CX0, CY1 - CY0
    c = Image.new("RGB", (cw, ch), (252, 250, 244)); dc = ImageDraw.Draw(c)
    ph = (illus(PW, PH) if fk is None else photo(fk, PW, PH, foc)).copy()
    s = 1 + 0.05 * min(1, max(0, t - t0) / 5)
    z = ph.resize((int(PW * s), int(PH * s))); ox, oy = (z.width - PW) // 2, (z.height - PH) // 2
    ph = z.crop((ox, oy, ox + PW, oy + PH))
    # onda varrendo da esquerda para a direita revela a foto
    wt = (t - (t0 + 0.15)) / 0.75 if wave_t is None else wave_t
    if wt < 1.15:
        p = ease2(wt) * (PW + 160) - 80
        m = Image.new("L", (PW, PH), 0); dm = ImageDraw.Draw(m)
        edge = [(p + 26 * math.sin(y / 38 + t * 10), y) for y in range(0, PH + 10, 10)]
        dm.polygon([(-10, 0)] + edge + [(-10, PH)], fill=255)
        base = Image.new("RGB", (PW, PH), WET)
        base.paste(ph, (0, 0), m)
        db = ImageDraw.Draw(base)
        db.line(edge, fill=(255, 255, 255), width=16)
        db.line([(x + 18, y) for x, y in edge], fill=(220, 240, 245), width=8)
        ph = base
    c.paste(ph, (30, 30))
    lab = label or NOMES.get(fk)
    if lab: dc.text((cw / 2, PH + 54), lab, font=CV(40), fill=INK, anchor="mm")
    dc.text((cw / 2, PH + 92 if lab else PH + 62), cred(fk), font=IN(19), fill=(110, 100, 88), anchor="mm")
    c = c.convert("RGBA")
    if tilt: c = c.rotate(tilt, expand=True, resample=Image.BICUBIC)
    sc = 0.7 + 0.3 * u
    c = c.resize((int(c.width * sc), int(c.height * sc)), Image.BICUBIC)
    x = CX0 + (cw - c.width) / 2; y = CY0 + (ch - c.height) / 2 + (1 - u) * 260
    shadow(img, (x + 10, y + 10, x + c.width - 10, y + c.height - 10), r=6, blur=18, alpha=150)
    img.paste(c, (int(x), int(y)), c)

# ---------- COPACABÔMETRO ----------
MX0, MX1, MY0, MY1 = 50, 1030, 1300, 1660
SX0, SX1, SY0, SY1 = 80, 1000, 1390, 1462
KMAX = 260.0
def kx(km): return SX0 + (SX1 - SX0) * km / KMAX
_pat = None
def pattern():
    global _pat
    if _pat is None:
        w, h = SX1 - SX0, SY1 - SY0
        im = Image.new("RGB", (w, h), (250, 250, 245)); d = ImageDraw.Draw(im)
        for y in range(h):     # ondas do calçadão
            for x in range(w):
                v = math.sin(x / 9.0 + 2.2 * math.sin(y / 12.0))
                if v > 0.15: d.point((x, y), fill=(25, 25, 25))
        _pat = im
    return _pat
def copameter(img, t, cur, prev=None, gold=False):
    d = ImageDraw.Draw(img)
    pan = Image.new("RGBA", (MX1 - MX0, MY1 - MY0), (8, 60, 84, 225)); img.paste(pan, (MX0, MY0), pan)
    d.rounded_rectangle((MX0, MY0, MX1, MY1), 18, outline=GOLD_ if gold else (140, 225, 235), width=4)
    d.text((MX0 + 30, MY0 + 46), "COPACABÔMETRO", font=F("an", 50), fill=WHITE, anchor="lm")
    d.rectangle((SX0, SY0, SX1, SY1), fill=(214, 196, 150))
    xe = kx(min(cur, KMAX))
    if xe > SX0 + 1:
        img.paste(pattern().crop((0, 0, int(xe - SX0), SY1 - SY0)), (SX0, SY0))
        d = ImageDraw.Draw(img)
        n = int(cur // COPA)
        for i in range(1, n + 1):   # divisória a cada Copacabana
            xx = kx(i * COPA); d.line((xx, SY0, xx, SY1), fill=(255, 150, 40), width=2)
    d.rectangle((SX0, SY0, SX1, SY1), outline=WHITE, width=3)
    for km in range(0, 251, 50):
        xx = kx(km); d.line((xx, SY1, xx, SY1 + 14), fill=WHITE, width=3)
        d.text((xx, SY1 + 32), f"{km}", font=BE(30), fill=(200, 235, 240), anchor="mm")
    if prev:
        xp = kx(prev)
        for yy in range(SY0 - 18, SY1 + 4, 12): d.line((xp, yy, xp, yy + 6), fill=(255, 90, 80), width=4)
    if cur > 0.5:   # banhista andando na ponta
        yb = SY0 - 6; xb = xe
        d.ellipse((xb - 10, yb - 52, xb + 10, yb - 32), fill=(140, 90, 60))
        d.line((xb, yb - 32, xb, yb - 12), fill=(30, 110, 200), width=8)
        ph_ = math.sin(t * 14) * 7
        d.line((xb, yb - 12, xb - ph_, yb), fill=(140, 90, 60), width=5); d.line((xb, yb - 12, xb + ph_, yb), fill=(140, 90, 60), width=5)
    n = cur / COPA
    txt = f"= {int(n)} COPACABANAS" if n >= 2 else f"= {int(n)} COPACABANA"
    d.text(((MX0 + MX1) / 2, MY1 - 58), txt, font=F("an", 84), fill=GOLD_ if gold else WHITE, anchor="mm", stroke_width=5, stroke_fill=BLACK)

def stamp(img, t, t0, txt, cx=740, cy=760, ang=-8, col=RED, sz=66):
    if t < t0: return
    u = (t - t0) / 0.22; s = 1 + 1.2 * (1 - ease(u)); a = min(1, u * 2)
    f = F("an", sz); w = int(ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength(txt, font=f)) + 60
    st = Image.new("RGBA", (w, sz + 50), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((4, 4, w - 4, sz + 46), 14, outline=col + (255,), width=7, fill=(255, 255, 255, 235))
    ds.text((w / 2, (sz + 50) / 2 + 2), txt, font=f, fill=col + (255,), anchor="mm")
    st = st.rotate(ang, expand=True, resample=Image.BICUBIC)
    st = st.resize((max(1, int(st.width * s)), max(1, int(st.height * s))), Image.BICUBIC)
    cx = min(max(cx, st.width / 2 + 10), W - st.width / 2 - 10)
    al = st.split()[3].point(lambda p: int(p * a)); img.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), al)

def counting(t, tn, km, dur=1.6):
    return km * ease2((t - tn) / dur) if t > tn else 0.0

CAPY = 1790
def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    a = A[k - 1]
    def fn(t, Dd):
        img = bgimg(t); header(img)
        gold = a[0] == 1
        tn = max(0.7, WD.first_num(k, 1.4) - 0.4)
        cur = counting(t, tn, a[4])
        tower(img, t, 0.0, a[0], gold)
        namebox(img, t, 0.0, a[1], a[2], a[3], cur, gold)
        card(img, t, 0.05, a[5], a[8])
        prev = A[k - 2][4] if k >= 2 else None
        copameter(img, t, cur, prev, gold)
        tc = WD.time_of(k, a[6], Dd - 1.3) - 0.08
        stamp(img, t, tc, a[7], sz=56 if len(a[7]) > 16 else 66, cy=730)
        if gold:
            tg = WD.time_of(10, "cassino", 1.2) - 0.05
            stamp(img, t, tg, "Nº 1 DO MUNDO", cx=330, cy=1010, ang=5, col=(200, 140, 0), sz=78)
            tf = WD.time_of(10, "sessenta", Dd - 1.5)
            if t > tf: ImageDraw.Draw(img).text((W / 2, MY1 + 26), "medições variam de 212 a 254 km · Guinness / Setur-RS", font=IN(24), fill=INK, anchor="mm")
        WD.caption(img, k, t, CAPY)
        return img
    return fn

def s_hook(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    tb = WD.time_of(0, "brasileira", 1.6) - 0.1
    tn = WD.time_of(0, "nordeste", 2.6) - 0.1
    tp = WD.time_of(0, "top", 3.4) - 0.15
    tower(img, t, -1, "?", True)
    d = ImageDraw.Draw(img)
    u = back((t + 0.3) / 0.35)
    d.text((340, TY + 60), "A Nº 1 DO MUNDO", font=F("an", 70 * max(0.05, u)), fill=INK, anchor="lm", stroke_width=5, stroke_fill=WHITE)
    d.text((340, TY + 150), "MAIS DE 200 KM", font=F("an", 86 * max(0.05, u)), fill=RED, anchor="lm", stroke_width=5, stroke_fill=WHITE)
    if t > tb:
        v = back((t - tb) / 0.3)
        fw = int(170 * max(0.05, v)); img.paste(flag("br", fw), (int(560 - fw / 2), int(TY + 290 - fw * 0.375)))
    # cartão: foto escondida (desfocada) até o nº 1
    cw, ch = CX1 - CX0, CY1 - CY0
    c = photo("ca", PW, PH).filter(ImageFilter.GaussianBlur(22))
    shadow(img, (CX0, CY0 + 40, CX1, CY0 + 40 + PH + 60), r=8, blur=18, alpha=150)
    d.rectangle((CX0, CY0 + 40, CX1, CY0 + 40 + PH + 60), fill=(252, 250, 244))
    img.paste(c, (CX0 + 30, CY0 + 70)); d = ImageDraw.Draw(img)
    d.text((W / 2, CY0 + 70 + PH / 2), "?", font=F("an", 300), fill=WHITE, anchor="mm", stroke_width=10, stroke_fill=INK)
    stamp(img, t, tb, "100% BRASILEIRA", cx=540, cy=CY0 + 120, ang=-7, sz=76)
    if t > tn:   # placa NORDESTE riscada
        v = back((t - tn) / 0.3); sx, sy = 540, CY0 + 470
        d.rounded_rectangle((sx - 260, sy - 60, sx + 260, sy + 60), 14, fill=(20, 110, 60), outline=WHITE, width=6)
        d.text((sx, sy), "NORDESTE", font=F("an", 84 * max(0.05, v)), fill=WHITE, anchor="mm")
        if t > tn + 0.25:
            d.line((sx - 280, sy - 80, sx + 280, sy + 80), fill=RED, width=20); d.line((sx - 280, sy + 80, sx + 280, sy - 80), fill=RED, width=20)
    if t > tp:
        v = back((t - tp) / 0.3)
        d.text((W / 2, 1380), "TOP 10 DO PLANETA", font=F("an", 100 * max(0.05, v)), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=SEA_D)
    d.text((W / 2, 1530), "1 COPACABANA = 4 KM", font=BE(60), fill=SEA_D, anchor="mm")
    WD.caption(img, 0, t, CAPY)
    return img

def s_twist(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    tc = WD.time_of(11, "carro", 3.2) - 0.1
    tv = WD.time_of(11, "navio", 4.8) - 0.12
    ty = WD.time_of(11, "mil", 5.6) - 0.1
    if t < tv:
        # mapa da costa: Cassino → Chuí
        mx0, my0, mx1, my1 = 50, 250, 1030, 900
        d.rounded_rectangle((mx0, my0, mx1, my1), 22, fill=(76, 150, 90), outline=WHITE, width=5)
        coast = [(800, 290), (690, 470), (560, 640), (420, 800), (330, 880)]
        sea = coast + [(mx1 - 6, my1 - 6), (mx1 - 6, my0 + 6)]
        d.polygon(sea, fill=SEA)
        d.line(coast, fill=SAND, width=26, joint="curve")
        d.text((900, 600), "OCEANO\nATLÂNTICO", font=BE(44), fill=(190, 235, 245), anchor="mm", align="center")
        d.line((mx0 + 6, 860, 360, 860), fill=(255, 255, 255), width=3)
        d.text((180, 830), "URUGUAI", font=BE(40), fill=WHITE, anchor="mm")
        img.paste(flag("uy", 70), (145, 880 - 6 - 53 - 70)); img.paste(flag("br", 70), (520, 300))
        d.text((600, 300), "BRASIL · RS", font=BE(44), fill=WHITE, anchor="lm")
        u = ease2((t - 0.2) / 2.2)    # rota sendo traçada
        n = len(coast) - 1; L = u * n
        path = [coast[0]]
        for i in range(n):
            if L >= i + 1: path.append(coast[i + 1])
            elif L > i:
                f = L - i; path.append((coast[i][0] + (coast[i + 1][0] - coast[i][0]) * f, coast[i][1] + (coast[i + 1][1] - coast[i][1]) * f)); break
        if len(path) > 1: d.line(path, fill=RED, width=10, joint="curve")
        for (x, y), nm in ((coast[0], "CASSINO"), (coast[-1], "CHUÍ")):
            d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=GOLD_, outline=INK, width=4)
            d.text((x - 30, y), nm, font=F("an", 52), fill=WHITE, anchor="rm", stroke_width=4, stroke_fill=INK)
        if t > tc:   # carrinho andando na areia
            v = ease2((t - tc) / 1.6); L2 = v * n; i = min(n - 1, int(L2)); f = L2 - i
            x = coast[i][0] + (coast[i + 1][0] - coast[i][0]) * f; y = coast[i][1] + (coast[i + 1][1] - coast[i][1]) * f
            d.rounded_rectangle((x - 34, y - 34, x + 34, y - 6), 8, fill=(30, 90, 200), outline=WHITE, width=3)
            d.ellipse((x - 26, y - 12, x - 10, y + 4), fill=BLACK); d.ellipse((x + 10, y - 12, x + 26, y + 4), fill=BLACK)
        d.rounded_rectangle((200, 935, 880, 1015), 16, fill=SEA_D)
        d.text((540, 975), "254 KM DE AREIA SEM PARAR", font=F("an", 52), fill=WHITE, anchor="mm")
        card2(img, t, 0.8, "ca3")
    else:
        card(img, t, tv - 0.05, "al", (0.5, 0.5), tilt=-1.5)
        stamp(img, t, tv + 0.05, "NAVIO ENCALHADO!", cx=540, cy=560, ang=-6, sz=86)
        if t > ty:
            v = back((t - ty) / 0.3)
            d = ImageDraw.Draw(img)
            d.rounded_rectangle((240, 1330, 840, 1560), 24, fill=(120, 20, 20), outline=WHITE, width=6)
            d.text((540, 1380), "ALI DESDE", font=F("an", 60 * max(0.05, v)), fill=WHITE, anchor="mm")
            d.text((540, 1485), "1976", font=F("an", 150 * max(0.05, v)), fill=GOLD_, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    WD.caption(img, 11, t, CAPY)
    return img

def card2(img, t, t0, fk):
    u = back((t - t0) / 0.4)
    if u <= 0.02: return
    cw, ch = 760, 560
    c = Image.new("RGB", (cw, ch), (252, 250, 244)); dc = ImageDraw.Draw(c)
    c.paste(photo(fk, cw - 40, 440), (20, 20))
    dc.text((cw / 2, 492), NOMES[fk], font=CV(40), fill=INK, anchor="mm")
    dc.text((cw / 2, 534), cred(fk), font=IN(17), fill=(110, 100, 88), anchor="mm")
    c = c.convert("RGBA").rotate(2.5, expand=True, resample=Image.BICUBIC)
    sc = 0.6 + 0.4 * u; c = c.resize((int(c.width * sc), int(c.height * sc)), Image.BICUBIC)
    x = 540 - c.width / 2; y = 1060 + (1 - u) * 300
    shadow(img, (x + 10, y + 10, x + c.width - 10, y + c.height - 10), r=6, blur=18, alpha=150)
    img.paste(c, (int(x), int(y)), c)

def s_cta(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    u = back(t / 0.4)
    d.text((W / 2, 290), "EM QUAL VOCÊ", font=F("an", 90 * max(0.01, u)), fill=INK, anchor="mm", stroke_width=6, stroke_fill=WHITE)
    d.text((W / 2, 395), "PASSAVA O VERÃO?", font=F("an", 90 * max(0.01, u)), fill=RED, anchor="mm", stroke_width=6, stroke_fill=WHITE)
    for i, (fk, lab, key, td, col, sub) in enumerate([("ca", "CASSINO", "cassino", 0.1, SEA_D, "254 km · RS"), ("co", "COPACABANA", "copacabana", 1.0, (200, 90, 20), "4 km · RJ")]):
        a0 = WD.time_of(12, key, td) - 0.15
        if t < a0: continue
        s = back((t - a0) / 0.3); cw, ch = 470, 600
        x = 50 + i * 510; y = 500
        if s < 0.05: continue
        card_ = Image.new("RGB", (cw, ch), col)
        card_.paste(photo(fk, cw - 20, 480), (10, 10))
        dc = ImageDraw.Draw(card_)
        dc.text((cw / 2, 545), lab, font=F("an", 60), fill=WHITE, anchor="mm")
        card_ = card_.resize((max(1, int(cw * s)), max(1, int(ch * s))))
        shadow(img, (x, y, x + cw, y + ch), r=12, blur=18)
        img.paste(card_, (int(x + (cw - card_.width) / 2), int(y + (ch - card_.height) / 2)))
        d = ImageDraw.Draw(img)
        d.ellipse((x + cw / 2 - 50, y - 50, x + cw / 2 + 50, y + 50), fill=GOLD_, outline=BLACK, width=5)
        d.text((x + cw / 2, y), "AB"[i], font=F("an", 70), fill=BLACK, anchor="mm")
        d.text((x + cw / 2, y + ch + 42), sub, font=BE(54), fill=INK, anchor="mm")
    tc = WD.time_of(12, "comenta", 2.4) - 0.1
    if t > tc:
        d.text((W / 2, 1300), "COMENTA: A OU B", font=F("an", 108), fill=GOLD_, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    tr = WD.time_of(12, "rankeado", 3.0) - 0.3
    if t > tr: d.text((W / 2, 1440), "SEGUE O RANKEADO BR", font=BE(84), fill=SEA_D, anchor="mm")
    d.text((W / 2, 1900), "Extensões: WorldAtlas · Wikipedia (List of longest beaches) · Setur-RS · fotos: ver descrição", font=IN(19), fill=(110, 90, 60), anchor="mm")
    WD.caption(img, 12, t, CAPY)
    return img

def stills(durs):
    out = []
    for k in range(13):
        out.append((k, durs[k] * 0.75))
    out += [(0, 0.0), (0, 0.5), (0, 1.0), (1, 0.5), (1, 1.2), (11, 2.5), (11, durs[11] - 0.3), (12, durs[12] - 0.2)]
    return out

if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
