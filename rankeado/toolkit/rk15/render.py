import sys, json, math, random
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo QUEDA LIVRE: foto real da cachoeira num card, régua vertical de 0 a 1000 m ao lado com o
# Burj Khalifa (828 m) desenhado como referência, um barril despencando do topo da queda até a base
# (contador de metros + splash), carimbos casados com a palavra falada. Virada: a maior cachoeira
# fica DEBAIXO DO MAR (Estreito da Dinamarca, 3.505 m) -> a régua reescala e o Salto Ángel encolhe.
D = "/home/claude/rk15/"
WD = Words(D, fix={"PUUKAÔKU": "PU'UKA'OKU", "BALÁIFOSSEN": "BALÅIFOSSEN", "VÍNUFOSSEN": "VINNUFOSSEN", "OLÔUPENA": "OLO'UPENA"})
AF = "/home/claude/videos-sylence/assets/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))

META = json.load(open(D + "fotos/meta.json"))
def cred(k):
    m = META[k]; l = m["license"] or "CC"
    l = "domínio público" if "public" in l.lower() or l.upper() in ("PD", "CC0") else l
    a = (m["artist"] or "autor desconhecido").split("\n")[0][:34]
    return f"Foto: {a} · {l} · Wikimedia Commons"

AQ = (60, 220, 230); FOAM = (235, 250, 255); RED = (255, 72, 72); YEL = (255, 210, 60)
DEEP = (4, 22, 34); PAN = (10, 40, 56); GRY = (120, 140, 150)
# rank, nome, país, altura m, foto, carimbo, palavra-chave, texto da altura
B = [
 (10, "BROWNE FALLS", "NOVA ZELÂNDIA", 836, "c10", "> BURJ KHALIFA!", "burj", None),
 (9, "JAMES BRUCE FALLS", "CANADÁ", 840, "c09", "840 m", "quarenta", None),
 (8, "PU'UKA'OKU", "HAVAÍ · EUA", 840, "c08", "EMPATE!", "empatada", None),
 (7, "BALÅIFOSSEN", "NORUEGA", 850, None, "SEM FOTO LIVRE", "foto", None),
 (6, "VINNUFOSSEN", "NORUEGA", 860, "c06", "ÁGUA DE GELEIRA", "geleira", "845–860"),
 (5, "YUMBILLA", "PERU", 896, "c05", "SELVA AMAZÔNICA", "selva", None),
 (4, "OLO'UPENA", "HAVAÍ · EUA", 900, "c04", "SÓ DE BARCO OU HELICÓPTERO", "barco", None),
 (3, "TRES HERMANAS", "PERU", 914, "c03", "3 QUEDAS = 3 IRMÃS", "três", None),
 (2, "TUGELA", "ÁFRICA DO SUL", 948, "c02", "5 QUEDAS SEGUIDAS", "novecentos", None),
 (1, "SALTO ÁNGEL", "VENEZUELA", 979, "c01", "≈ 12 IGUAÇUS EMPILHADAS", "doze", None),
]
BURJ = 828; IGU = 82

def fmt(v): return f"{int(round(v)):,}".replace(",", ".")

_bg = None
def bgimg():
    global _bg
    if _bg is None:
        img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
        for y in range(H):
            d.line((0, y, W, y), fill=mixc((6, 34, 48), (2, 12, 20), y / H))
        _bg = img
    return _bg.copy()

def rain(img, t, n=70, col=(170, 230, 240), seed=3):
    d = ImageDraw.Draw(img); rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(0, W); sp = rnd.uniform(500, 1100); L = rnd.uniform(30, 90); ph = rnd.uniform(0, H + 200)
        y = (ph + sp * t) % (H + 200) - 100; a = rnd.randint(25, 70)
        d.line((x, y, x, y + L), fill=mixc((6, 34, 48), col, a / 100), width=2)

def pills(img, rank):
    d = ImageDraw.Draw(img); x0 = 60; w = (W - 120) / 10
    for i, r in enumerate(range(10, 0, -1)):
        cx = x0 + i * w + w / 2; on = r == rank; done = r > rank
        R = 30 if on else 24
        c = YEL if on else ((20, 110, 125) if done else (14, 36, 48))
        d.ellipse((cx - R, 82 - R, cx + R, 82 + R), fill=c, outline=AQ if (on or done) else (40, 70, 85), width=3)
        d.text((cx, 83), str(r), font=BE(34), fill=DEEP if on else (WHITE if done else (90, 120, 135)), anchor="mm")

def blurfill(im, w, h):
    b = cover(im, w, h).filter(ImageFilter.GaussianBlur(28))
    b = ImageEnhance.Brightness(b).enhance(0.5)
    s = min(w / im.width, h / im.height); nw, nh = int(im.width * s), int(im.height * s)
    b.paste(im.resize((nw, nh), Image.LANCZOS), ((w - nw) // 2, (h - nh) // 2)); return b

_ph = {}
def photo(k, w, h):
    key = (k, w, h)
    if key not in _ph: _ph[key] = blurfill(Image.open(D + f"fotos/{k}.jpg").convert("RGB"), w, h)
    return _ph[key]

CX0, CY0, CW, CH = 40, 330, 760, 1100      # card da foto
RX, RY0, RY1 = 905, 340, 1420              # régua: x do eixo, topo (1000 m) e base (0 m)
def ry(m, top=1000): return RY1 - (RY1 - RY0) * m / top

def card(img, k, t, Dk):
    if k is None:   # sem foto livre: ilustração assumida
        c = Image.new("RGB", (CW, CH)); dc = ImageDraw.Draw(c)
        for y in range(CH): dc.line((0, y, CW, y), fill=mixc((20, 40, 50), (8, 16, 22), y / CH))
        dc.polygon([(0, 260), (230, 120), (330, 200), (470, 90), (CW, 230), (CW, CH), (0, CH)], fill=(24, 34, 40))
        rnd = random.Random(5)
        for i in range(70):
            x = 360 + rnd.uniform(-40, 40); L = rnd.uniform(80, 260); y = (rnd.uniform(0, CH) + 900 * t) % CH + 160
            dc.line((x, y, x + rnd.uniform(-6, 6), min(CH, y + L)), fill=(200, 230, 240), width=rnd.choice([2, 3, 4]))
        dc.text((CW / 2, CH - 140), "ILUSTRAÇÃO", font=BE(54), fill=GRY, anchor="mm")
        dc.text((CW / 2, CH - 90), "EIDFJORD · HARDANGER · NORUEGA", font=BE(40), fill=GRY, anchor="mm")
        v = c
    else:
        big = photo(k, CW, CH)
        z = 1.12 - 0.12 * ease(t / 0.8) + 0.03 * t / max(Dk, 0.1)
        cw, ch = int(CW / z), int(CH / z); ox, oy = (CW - cw) // 2, (CH - ch) // 2
        v = big.crop((ox, oy, ox + cw, oy + ch)).resize((CW, CH))
    shadow(img, (CX0, CY0, CX0 + CW, CY0 + CH), r=28)
    img.paste(v, (CX0, CY0), rounded_mask(CW, CH, 28))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((CX0, CY0, CX0 + CW, CY0 + CH), 28, outline=AQ, width=4)
    if k:
        d.rectangle((CX0 + 3, CY0 + CH - 42, CX0 + CW - 3, CY0 + CH - 6), fill=(0, 0, 0))
        d.text((CX0 + 18, CY0 + CH - 24), cred(k), font=IN(19), fill=(200, 220, 230), anchor="lm")

def burj(d, x, top=1000, col=(95, 110, 120)):
    # silhueta estilizada do Burj Khalifa com 828 m na escala da régua
    yb = RY1; yt = ry(BURJ, top); hh = yb - yt
    pts = [(x - 26, yb), (x - 18, yb - hh * 0.25), (x - 12, yb - hh * 0.5), (x - 7, yb - hh * 0.72), (x - 3, yb - hh * 0.9), (x, yt),
           (x + 3, yb - hh * 0.9), (x + 7, yb - hh * 0.72), (x + 12, yb - hh * 0.5), (x + 18, yb - hh * 0.25), (x + 26, yb)]
    d.polygon(pts, fill=col)

def ruler(img, t, Dk, hgt, rank, top=1000):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((RX - 85, RY0 - 50, W - 20, RY1 + 50), 22, fill=(6, 26, 36), outline=(30, 80, 95), width=3)
    d.line((RX, RY0, RX, RY1), fill=(80, 130, 140), width=4)
    step = 100 if top <= 1000 else 500
    for m in range(0, top + 1, step):
        y = ry(m, top); d.line((RX - 14, y, RX + 14, y), fill=(80, 130, 140), width=3)
        d.text((RX + 22, y), fmt(m), font=BE(30), fill=(120, 165, 175), anchor="lm")
    burj(d, RX - 48, top)
    d.text((RX - 48, RY1 + 28), "BURJ KHALIFA", font=BE(22), fill=(130, 145, 155), anchor="mm")
    # topo da cachoeira e barril caindo
    yt = ry(hgt, top)
    u = ease((t - 0.25) / 0.35)
    d.line((RX - 70, yt, RX + 70, yt), fill=YEL, width=int(2 + 4 * u))
    f = ease2((t - 0.6) / max(0.8, min(1.6, Dk * 0.38)))          # queda
    by = yt + (RY1 - yt) * (f ** 1.6)
    # rastro de água
    if f > 0: d.line((RX, yt, RX, by), fill=FOAM, width=10)
    if f < 1:
        d.rounded_rectangle((RX - 20, by - 26, RX + 20, by + 26), 8, fill=(150, 90, 40), outline=(90, 50, 20), width=3)
        d.line((RX - 20, by - 10, RX + 20, by - 10), fill=(90, 50, 20), width=3); d.line((RX - 20, by + 10, RX + 20, by + 10), fill=(90, 50, 20), width=3)
    else:   # splash
        s = (t - 0.6 - max(0.8, min(1.6, Dk * 0.38)))
        rnd = random.Random(rank)
        for i in range(16):
            a = rnd.uniform(math.pi * 1.05, math.pi * 1.95); sp = rnd.uniform(120, 300)
            px = RX + math.cos(a) * sp * s; py = RY1 + math.sin(a) * sp * s + 500 * s * s
            if s < 0.7: d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=FOAM)
    return f

def header(img, t, r, nome, pais):
    d = ImageDraw.Draw(img)
    u = back(t / 0.3)
    d.text((48, 205), f"#{r}", font=F("an", int(130 * max(0.01, u))), fill=YEL, anchor="lm", stroke_width=6, stroke_fill=BLACK)
    nx0 = 60 + int(d.textlength(f"#{r}", font=F("an", 130))) + 28
    nx = nx0 + int(-900 * (1 - ease((t - 0.08) / 0.3)))
    fsz = 92
    while d.textlength(nome, font=F("an", fsz)) > W - 60 - nx0 and fsz > 50: fsz -= 4
    d.text((nx, 190), nome, font=F("an", fsz), fill=WHITE, anchor="lm", stroke_width=5, stroke_fill=BLACK)
    d.text((nx + 4, 268), pais, font=BE(48), fill=AQ, anchor="lm")

def heightbox(img, t, Dk, hgt, f, label=None):
    d = ImageDraw.Draw(img); y = 1470
    d.rounded_rectangle((40, y, W - 40, y + 170), 24, fill=PAN, outline=(30, 90, 105), width=3)
    d.text((80, y + 48), "QUEDA TOTAL", font=BE(46), fill=AQ, anchor="lm")
    txt = label if (label and f >= 0.999) else fmt(hgt * f)
    col = YEL if f >= 0.999 else WHITE
    d.text((80, y + 118), txt, font=F("an", 96), fill=col, anchor="lm")
    tw = d.textlength(txt, font=F("an", 96)); d.text((80 + tw + 14, y + 132), "METROS", font=BE(56), fill=AQ, anchor="lm")
    if f >= 0.999 and hgt > BURJ:
        d.text((W - 80, y + 48), f"+{hgt - BURJ} m QUE O BURJ", font=BE(40), fill=(150, 190, 200), anchor="rm")

def stamp(img, text, cx, cy, sz, ang, col, u, fill=(6, 22, 30, 235)):
    if u <= 0: return
    f = F("an", sz); tw = int(ImageDraw.Draw(img).textlength(text, font=f)) + 60
    s = Image.new("RGBA", (tw, int(sz * 1.5)), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
    ds.rounded_rectangle((4, 4, tw - 4, s.height - 4), 16, outline=col + (255,), width=8, fill=fill)
    ds.text((tw / 2, s.height / 2), text, font=f, fill=col, anchor="mm")
    sc = 1 + 1.2 * (1 - ease(u)); s = s.resize((max(1, int(s.width * sc)), max(1, int(s.height * sc))))
    s = s.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)

def item_scene(k):
    r, nome, pais, hgt, ph, st, key, lbl = B[k - 1]
    def fn(t, Dk):
        img = bgimg(); rain(img, t)
        pills(img, r); header(img, t, r, nome, pais)
        card(img, ph, t, Dk)
        f = ruler(img, t, Dk, hgt, r)
        if r == 1:   # 12 Iguaçus empilhadas na régua
            d = ImageDraw.Draw(img); ts = WD.time_of(k, "quase", 4.0)
            n = int(min(12, max(0, (t - ts) / 0.12)))
            for i in range(n):
                y0 = ry(IGU * (i + 1)); y1 = ry(IGU * i)
                d.rectangle((RX + 70, y0 + 2, RX + 120, y1 - 2), fill=(40, 170, 90), outline=(10, 60, 30), width=2)
            if n: d.text((RX + 95, ry(IGU * n) - 24), f"{n}×", font=BE(36), fill=(90, 230, 140), anchor="mm")
        heightbox(img, t, Dk, hgt, f, lbl)
        ts = WD.time_of(k, key, Dk * 0.5)
        stamp(img, st, CX0 + CW / 2, CY0 + 160, 64 if len(st) < 18 else 52, 6 if k % 2 else -6, RED if r != 1 else YEL, (t - ts + 0.05) / 0.25)
        WD.caption(img, k, t, 1770, 86)
        return img
    return fn

def intro(t, Dk):
    img = bgimg()
    b = photo("c01", W, H).filter(ImageFilter.GaussianBlur(6)); b = ImageEnhance.Brightness(b).enhance(0.42)
    z = 1.15 - 0.1 * t / Dk; cw, ch = int(W / z), int(H / z)
    img.paste(b.crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)).resize((W, H)), (0, 0))
    rain(img, t, 110)
    d = ImageDraw.Draw(img)
    u = 0.75 + 0.25 * back(t / 0.25)
    d.text((W / 2, 420), "A MAIOR CACHOEIRA", font=F("an", int(118 * max(0.01, u))), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    d.text((W / 2, 560), "DO MUNDO", font=F("an", int(118 * max(0.01, u))), fill=YEL, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    te = WD.time_of(0, "escondida", 1.3)
    stamp(img, "TÁ ESCONDIDA!", W / 2, 760, 84, -5, RED, (t - te + 0.05) / 0.25)
    tq = WD.time_of(0, "dez", 3.2)
    if t > tq - 0.1:
        v = ease((t - tq + 0.1) / 0.35)
        d.rounded_rectangle((90, 1060 + 60 * (1 - v), W - 90, 1300 + 60 * (1 - v)), 30, fill=(6, 26, 36), outline=AQ, width=5)
        d.text((W / 2, 1130 + 60 * (1 - v)), "TOP 10", font=F("an", 90), fill=YEL, anchor="mm")
        d.text((W / 2, 1235 + 60 * (1 - v)), "CACHOEIRAS MAIS ALTAS", font=F("an", 72), fill=WHITE, anchor="mm")
    # interrogação pulsando
    q = 1 + 0.06 * math.sin(t * 7)
    d.text((W / 2, 930), "?", font=F("an", int(150 * q)), fill=AQ, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    WD.caption(img, 0, t, 1660, 92)
    return img

def ocean_bg(t, seed=11):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for y in range(H): d.line((0, y, W, y), fill=mixc((10, 70, 120), (1, 6, 18), (y / H) ** 0.8))
    rnd = random.Random(seed)
    for i in range(60):   # bolhas subindo
        x = rnd.uniform(0, W) + 12 * math.sin(t * 2 + i); sp = rnd.uniform(60, 180); r = rnd.uniform(3, 11)
        y = (rnd.uniform(0, H) - sp * t) % H
        d.ellipse((x - r, y - r, x + r, y + r), outline=(120, 190, 230), width=2)
    return img

def twist(t, Dk):
    k = 11; img = ocean_bg(t); d = ImageDraw.Draw(img)
    pills(img, 0)
    d.rounded_rectangle((60, 40, W - 60, 124), 20, fill=RED)
    d.text((W / 2, 83), "PLOT TWIST", font=F("an", 64), fill=WHITE, anchor="mm")
    u = back(t / 0.35)
    d.text((W / 2, 205), "DEBAIXO DO MAR", font=F("an", int(110 * max(0.01, u))), fill=AQ, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    d.text((W / 2, 290), "CATARATA DO ESTREITO DA DINAMARCA", font=BE(50), fill=WHITE, anchor="mm")
    # corte do fundo do mar (esquerda): superfície, degrau submarino e água fria despencando
    X0, X1, Y0, Y1 = 40, 760, 360, 1430
    d.rounded_rectangle((X0, Y0, X1, Y1), 26, fill=(4, 30, 60), outline=AQ, width=4)
    d.line((X0 + 10, Y0 + 70, X1 - 10, Y0 + 70), fill=(150, 210, 240), width=4)
    d.text((X0 + 30, Y0 + 40), "SUPERFÍCIE", font=BE(32), fill=(150, 210, 240), anchor="lm")
    top = 3600
    def yy(m): return Y0 + 70 + (Y1 - 40 - (Y0 + 70)) * m / top
    sea = [(X0 + 4, yy(600)), (X0 + 260, yy(600)), (X0 + 330, yy(1400)), (X0 + 420, yy(2600)), (X0 + 520, yy(3500)), (X1 - 4, yy(3500)), (X1 - 4, Y1 - 4), (X0 + 4, Y1 - 4)]
    d.polygon(sea, fill=(40, 34, 30))
    d.text((X0 + 40, yy(600) + 40), "GROENLÂNDIA — ISLÂNDIA", font=BE(30), fill=(200, 180, 150), anchor="lm")
    g = ease((t - 0.8) / 2.5)
    rnd = random.Random(4)
    for i in range(40):   # água fria (mais densa) descendo a encosta
        s = (rnd.uniform(0, 1) + t * 0.35) % 1.0
        if s > g: continue
        p0 = sea[1]; pts = sea[1:6]
        seg = min(3, int(s * 4)); a = s * 4 - seg
        x = pts[seg][0] + (pts[seg + 1][0] - pts[seg][0]) * a; y = pts[seg][1] + (pts[seg + 1][1] - pts[seg][1]) * a
        d.ellipse((x - 9, y - 22, x + 9, y + 4), fill=(140, 220, 255))
    d.text((X0 + 470, yy(1700)), "ÁGUA\nGELADA", font=BE(40), fill=(170, 230, 255), anchor="mm", align="center")
    # régua reescalada à direita: Ángel encolhe, catarata enorme
    d.rounded_rectangle((790, 360, W - 30, 1430), 22, fill=(4, 20, 36), outline=(30, 80, 95), width=3)
    base = 1400; tp = 400
    def ry2(m): return base - (base - tp) * m / 3600
    sc = ease((t - 0.3) / 1.0)
    ang = 979
    hA = ry2(ang) * sc + ry(ang) * (1 - sc)
    d.rectangle((815, hA, 895, base), fill=(250, 230, 120))
    d.text((855, hA - 22), "979", font=BE(32), fill=YEL, anchor="mm")
    d.text((855, base + 16), "ÁNGEL", font=BE(26), fill=YEL, anchor="mm")
    h = ease((t - WD.time_of(k, "três", 4.5) + 0.1) / 1.2)
    yT = base - (base - ry2(3505)) * h
    d.rectangle((945, yT, 1025, base), fill=AQ)
    d.text((985, yT - 22), fmt(3505 * h), font=BE(34), fill=AQ, anchor="mm")
    d.text((985, base + 16), "DINAMARCA", font=BE(26), fill=AQ, anchor="mm")
    # números
    t3 = WD.time_of(k, "três", 4.5)
    stamp(img, "3.505 m DE QUEDA", 400, 1520, 70, -4, YEL, (t - t3 + 0.05) / 0.25)
    tv = WD.time_of(k, "vinte", 8.0)
    stamp(img, "20 X A VAZÃO DO AMAZONAS", W / 2, 1640, 62, 4, RED, (t - tv + 0.05) / 0.25)
    WD.caption(img, k, t, 1790, 84)
    return img

def cta(t, Dk):
    k = 12; img = bgimg(); d = ImageDraw.Draw(img)
    hh = 680
    a = photo("c01", W - 80, hh); img.paste(a, (40, 200), rounded_mask(W - 80, hh, 28))
    ob = ocean_bg(t).crop((0, 600, W - 80, 600 + hh)); img.paste(ob, (40, 920), rounded_mask(W - 80, hh, 28))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((40, 200, W - 40, 200 + hh), 28, outline=YEL, width=6)
    d.rounded_rectangle((40, 920, W - 40, 920 + hh), 28, outline=AQ, width=6)
    d.text((W / 2, 120), "QUAL VOCÊ IA VER?", font=F("an", 90), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    d.text((80, 270), "A", font=F("an", 120), fill=YEL, anchor="lm", stroke_width=6, stroke_fill=BLACK)
    d.text((W / 2, 200 + hh - 70), "SALTO ÁNGEL · 979 m", font=F("an", 74), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    d.text((80, 990), "B", font=F("an", 120), fill=AQ, anchor="lm", stroke_width=6, stroke_fill=BLACK)
    d.text((W / 2, 920 + hh / 2), "DEBAIXO DO MAR · 3.505 m", font=F("an", 70), fill=AQ, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    d.rectangle((44, 200 + hh - 30, W - 44, 200 + hh - 6), fill=(0, 0, 0))
    d.text((60, 200 + hh - 18), cred("c01"), font=IN(18), fill=(200, 220, 230), anchor="lm")
    tc = WD.time_of(k, "comenta", 3.0)
    stamp(img, "COMENTA: A OU B?", W / 2, 1680, 74, -3, RED, (t - tc + 0.05) / 0.25)
    if t > WD.time_of(k, "segue", 4.0):
        d.text((W / 2, 1810), "SEGUE O @RANKEADOBR", font=F("an", 66), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=BLACK)
    return img

def scene(k):
    if k == 0: return intro
    if k == 11: return twist
    if k == 12: return cta
    return item_scene(k)

def stills(durs):
    out = []
    for k in range(13):
        for tt in (0.05, durs[k] * 0.5, durs[k] - 0.1): out.append((k, tt))
    return out

if __name__ == "__main__":
    main(scene, D + "durs.json", 13, D + "sc", stills)
