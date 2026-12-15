import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo PLACA DE ESTRADA + TAMANHO REAL: cada cidade chega numa placa verde de rodovia (DNIT),
# foto real, mapa do Brasil com o município acendendo em dourado, e o contorno REAL do município
# sobreposto ao contorno de um país na mesma escala ("MAIOR QUE ..."), com hodômetro de km².
D = "/home/claude/rk22/"
WD = Words(D)
AF = "/home/claude/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json")) if os.path.exists(D + "fotos/meta.json") else {}
G = json.load(open(D + "geo.json"))
GREEN = (0, 112, 60); GREEN_D = (0, 70, 38); RED = (215, 35, 40); YEL = (255, 205, 40)
GOLD_ = (255, 196, 40); ASPH = (26, 28, 33); CREAM = (246, 240, 225)
# rank, nome, UF, estado, km², foto, país (geo), país (pt), área país, bandeira, palavra do país
A = [
 (10, "LÁBREA", "AM", "AMAZONAS", 68263, "a10", "Lithuania", "LITUÂNIA", 65300, "lt", "lituânia"),
 (9, "JUTAÍ", "AM", "AMAZONAS", 69457, "a09", "Sri Lanka", "SRI LANKA", 65610, "lk", "sri"),
 (8, "ALMEIRIM", "PA", "PARÁ", 72955, "a08", "Ireland", "IRLANDA", 70273, "ie", "irlanda"),
 (7, "ATALAIA DO NORTE", "AM", "AMAZONAS", 76435, "a07", "Panama", "PANAMÁ", 75417, "pa", "panamá"),
 (6, "SÃO FÉLIX DO XINGU", "PA", "PARÁ", 84213, "a06", "Austria", "ÁUSTRIA", 83871, "at", "áustria"),
 (5, "TAPAUÁ", "AM", "AMAZONAS", 84946, "a05", "Czech Republic", "REP. TCHECA", 78865, "cz", "tcheca"),
 (4, "ORIXIMINÁ", "PA", "PARÁ", 107614, "a04", "Iceland", "ISLÂNDIA", 103000, "is", "islândia"),
 (3, "SÃO GABRIEL DA CACHOEIRA", "AM", "AMAZONAS", 109181, "a03", "South Korea", "COREIA DO SUL", 100210, "kr", "coreia"),
 (2, "BARCELOS", "AM", "AMAZONAS", 122461, "a02", "North Korea", "COREIA DO NORTE", 120538, "kp", "coreia"),
 (1, "ALTAMIRA", "PA", "PARÁ", 159533, "a01", "Greece", "GRÉCIA", 131990, "gr", "grécia"),
]
GEO_NAME = {"LÁBREA": "Lábrea", "JUTAÍ": "Jutaí", "ALMEIRIM": "Almeirim", "ATALAIA DO NORTE": "Atalaia do Norte",
            "SÃO FÉLIX DO XINGU": "São Félix do Xingu", "TAPAUÁ": "Tapauá", "ORIXIMINÁ": "Oriximiná",
            "SÃO GABRIEL DA CACHOEIRA": "São Gabriel da Cachoeira", "BARCELOS": "Barcelos", "ALTAMIRA": "Altamira"}
def fmt(v): return f"{int(round(v)):,}".replace(",", ".")

# ---------- fotos ----------
_pc = {}
def has_photo(fk): return os.path.exists(D + f"fotos/{fk}.jpg")
def photo(fk, w, h):
    k = (fk, w, h)
    if k not in _pc:
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        bg = cover(im, w, h).filter(ImageFilter.GaussianBlur(28)); bg = ImageEnhance.Brightness(bg).enhance(0.55)
        s = min(w / im.width, h / im.height) * 0.98
        if im.width / im.height > w / h * 0.8: s = max(w / im.width, h / im.height)   # foto larga: preenche
        fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        if fg.width > w or fg.height > h: fg = cover(im, w, h)
        bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); _pc[k] = bg
    return _pc[k]
def cred(fk):
    m = META.get(fk, {}); a = (m.get("creator") or m.get("artist") or "autor desconhecido").replace("\n", " ")
    src = m.get("srcname", "Wikimedia Commons")
    return f"Foto: {a[:40]} ({m.get('lic', '')}) · {src}"

_flag = {}
def flag(c, w):
    if (c, w) not in _flag:
        im = Image.open(D + f"flags/{c}.png").convert("RGB"); _flag[(c, w)] = im.resize((w, int(w * 0.75)), Image.LANCZOS)
    return _flag[(c, w)]

# ---------- fundo: asfalto com faixa ----------
_bg = None
def bgimg(t=0.0):
    global _bg
    if _bg is None:
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H): d.line((0, y, W, y), fill=mixc((40, 43, 50), (16, 17, 20), y / H))
        rnd = random.Random(3)
        for _ in range(9000):
            x, y = rnd.randrange(W), rnd.randrange(H); c = rnd.randrange(30, 70); d.point((x, y), fill=(c, c, c + 4))
        d.rectangle((24, 0, 34, H), fill=(210, 190, 60)); d.rectangle((W - 34, 0, W - 24, H), fill=(210, 190, 60))
        _bg = im
    img = _bg.copy(); d = ImageDraw.Draw(img)
    off = (t * 900) % 240       # faixa central tracejada correndo (carro andando)
    for j in range(-1, 9):
        y = j * 240 + off
        d.rectangle((W // 2 - 8, y, W // 2 + 8, y + 120), fill=(120, 120, 120))
    return img

def header(img):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 140), fill=(12, 13, 16)); d.rectangle((0, 140, W, 148), fill=GOLD_)
    d.text((W / 2, 56), "AS MAIORES CIDADES DO BRASIL", font=F("an", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 112), "EM ÁREA · MUNICÍPIOS · IBGE", font=BE(40), fill=GOLD_, anchor="mm")

# ---------- placa verde ----------
SY = 172
def sign(img, t, t0, rank, name, uf, estado, top="BEM-VINDO A", col=GREEN):
    u = back((t - t0) / 0.45)
    if u <= 0: return
    y = SY - (1 - u) * 300
    d = ImageDraw.Draw(img)
    # postes
    d.rectangle((150, y + 200, 168, y + 250), fill=(150, 150, 150)); d.rectangle((W - 168, y + 200, W - 150, y + 250), fill=(150, 150, 150))
    shadow(img, (60, y, W - 60, y + 220), r=20, blur=18, alpha=170)
    d.rounded_rectangle((60, y, W - 60, y + 220), 20, fill=col)
    d.rounded_rectangle((74, y + 14, W - 74, y + 206), 14, outline=WHITE, width=5)
    if rank:
        d.ellipse((96, y + 40, 236, y + 180), fill=WHITE)
        d.text((166, y + 112), f"{rank}º", font=F("an", 74), fill=col, anchor="mm")
        x0 = 262
    else: x0 = 110
    d.text((x0, y + 52), top, font=BE(40), fill=(220, 240, 225), anchor="lm")
    f = F("an", 92)
    while d.textlength(name, font=f) > W - 110 - x0: f = F("an", f.size - 4)
    d.text((x0, y + 118), name, font=f, fill=WHITE, anchor="lm")
    if estado:
        d.text((x0, y + 178), estado, font=BE(42), fill=(230, 245, 235), anchor="lm")
        d.rounded_rectangle((W - 200, y + 154, W - 100, y + 198), 8, fill=WHITE)
        d.text((W - 150, y + 177), uf, font=F("an", 36), fill=col, anchor="mm")

# ---------- foto ----------
PX, PY, PW, PH = 70, 430, 940, 470
def photo_card(img, t, t0, fk, name):
    u = ease((t - t0) / 0.4)
    if u <= 0: return
    x = PX + (1 - u) * 1100
    d = ImageDraw.Draw(img)
    shadow(img, (x - 10, PY - 10, x + PW + 10, PY + PH + 10), r=26, blur=22, alpha=190)
    d.rounded_rectangle((x - 10, PY - 10, x + PW + 10, PY + PH + 10), 26, fill=CREAM)
    if has_photo(fk):
        ph = photo(fk, PW, PH)
        s = 1 + 0.05 * min(1, max(0, t - t0) / 5)
        z = ph.resize((int(PW * s), int(PH * s))); ox, oy = (z.width - PW) // 2, (z.height - PH) // 2; ph = z.crop((ox, oy, ox + PW, oy + PH))
        img.paste(ph, (int(x), PY), rounded_mask(PW, PH, 18))
        if u > 0.95: d.text((W / 2, PY + PH + 32), cred(fk), font=IN(19), fill=(170, 175, 185), anchor="mm")
    else:
        sat_card(img, int(x), name)

def sat_card(img, x, name):
    # sem foto livre: vista "de satélite" do contorno do município
    card = Image.new("RGB", (PW, PH), (18, 52, 34)); d = ImageDraw.Draw(card)
    rnd = random.Random(len(name))
    for _ in range(500):
        cx, cy, r = rnd.randrange(PW), rnd.randrange(PH), rnd.randrange(8, 30)
        g = rnd.randrange(40, 90); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(15, g, 30))
    km = G["mun"][GEO_NAME[name]]["km"]
    xs = [p[0] for r in km for p in r]; ys = [p[1] for r in km for p in r]
    s = min((PW - 80) / (max(xs) - min(xs)), (PH - 80) / (max(ys) - min(ys)))
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    for r in km:
        d.line([(PW / 2 + (p[0] - cx) * s, PH / 2 + (p[1] - cy) * s) for p in r] + [(PW / 2 + (r[0][0] - cx) * s, PH / 2 + (r[0][1] - cy) * s)], fill=GOLD_, width=5)
    img.paste(card, (x, PY), rounded_mask(PW, PH, 18))

# ---------- painel: mapa do Brasil + tamanho real ----------
QY0, QY1 = 960, 1560
BRB = None
def br_bounds():
    global BRB
    if BRB is None:
        xs = [p[0] for s in G["br"] for r in s["ll"] for p in r]; ys = [p[1] for s in G["br"] for r in s["ll"] for p in r]
        BRB = (min(xs), max(xs), min(ys), max(ys))
    return BRB
MX0, MY0, MWID, MHEI = 60, QY0 + 70, 440, 440
def mapxy(lon, lat):
    x0, x1, y0, y1 = br_bounds(); s = min(MWID / (x1 - x0), MHEI / (y1 - y0))
    ox = MX0 + (MWID - (x1 - x0) * s) / 2; oy = MY0 + (MHEI - (y1 - y0) * s) / 2
    return ox + (lon - x0) * s, oy + (y1 - lat) * s
_map = None
def base_map():
    global _map
    if _map is None:
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for s in G["br"]:
            for r in s["ll"]:
                pts = [mapxy(*p) for p in r]
                d.polygon(pts, fill=(52, 58, 66, 255), outline=(110, 118, 130, 255))
        _map = im
    return _map
def mun_poly(d, name, col, outline=None):
    for r in G["mun"][name]["ll"]:
        d.polygon([mapxy(*p) for p in r], fill=col, outline=outline)

def panel(img, t, k, t0, tc, a):
    d = ImageDraw.Draw(img)
    u = ease((t - t0) / 0.35)
    if u <= 0: return
    d.rounded_rectangle((40, QY0, W - 40, QY1), 24, fill=(12, 14, 18), outline=(70, 76, 86), width=3)
    d.text((280, QY0 + 36), "ONDE FICA", font=BE(40), fill=GOLD_, anchor="mm")
    d.text((780, QY0 + 36), "TAMANHO REAL", font=BE(40), fill=GOLD_, anchor="mm")
    d.line((520, QY0 + 20, 520, QY1 - 20), fill=(60, 66, 76), width=2)
    img.paste(base_map(), (0, 0), base_map())
    # anteriores em dourado apagado, atual pulsando
    for b in A:
        if b[0] > a[0]: mun_poly(d, GEO_NAME[b[1]], (140, 110, 40))
    pul = 0.5 + 0.5 * math.sin(t * 7)
    mun_poly(d, GEO_NAME[a[1]], mixc(GOLD_, (255, 255, 200), pul), outline=WHITE)
    lon, lat = G["mun"][GEO_NAME[a[1]]]["c"]; x, y = mapxy(lon, lat)
    r = 18 + 10 * pul; d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 240, 160), width=4)
    # comparação
    compare(img, t, a, tc)

KPX = 1.55   # km por pixel (fixo: dá para ver o crescimento)
CX, CY = 780, QY0 + 290
def shape_img(rings, col, w=0, fill=True):
    pass
def draw_km(d, rings, cx, cy, kpx, fill=None, outline=None, width=4):
    for r in rings:
        pts = [(cx + p[0] / kpx, cy + p[1] / kpx) for p in r]
        if fill: d.polygon(pts, fill=fill)
        if outline: d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")
def compare(img, t, a, tc):
    d = ImageDraw.Draw(img)
    km = G["mun"][GEO_NAME[a[1]]]["km"]
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    draw_km(do, km, CX, CY, KPX, fill=GOLD_ + (235,))
    img.paste(ov, (0, 0), ov)
    if t >= tc:
        u = ease((t - tc) / 0.35)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
        kp = KPX / max(0.05, u)
        draw_km(do, G["cty"][a[6]], CX, CY, kp, fill=(255, 255, 255, 60), outline=(255, 255, 255, 255), width=4)
        img.paste(ov, (0, 0), ov)
        d.rounded_rectangle((548, QY1 - 112, 1020, QY1 - 14), 14, fill=(12, 14, 18, 255), outline=(70, 76, 86))
        fl = flag(a[9], 84); img.paste(fl, (560, QY1 - 100))
        d.text((660, QY1 - 80), a[7], font=F("an", 38), fill=WHITE, anchor="lm")
        d.text((660, QY1 - 38), fmt(a[8]) + " km²", font=BE(36), fill=(200, 205, 215), anchor="lm")
    else:
        d.text((780, QY0 + 72), "CONTORNO REAL DO MUNICÍPIO", font=BE(28), fill=(170, 175, 185), anchor="mm")

# ---------- hodômetro ----------
OY = 1585
def odometer(img, t, val, tn, gold=False):
    d = ImageDraw.Draw(img)
    s = fmt(val); n = len(s)
    u = ease2((t - tn) / 1.0) if t >= tn else 0
    cur = fmt(val * u).rjust(n, "0") if u < 1 else s
    bw, gap = 74, 8; tot = n * bw + (n - 1) * gap + 150
    x0 = (W - tot) / 2
    d.rounded_rectangle((x0 - 20, OY - 10, x0 + tot + 10, OY + 120), 18, fill=(8, 8, 10), outline=(90, 90, 96), width=3)
    for i, ch in enumerate(cur):
        x = x0 + i * (bw + gap)
        if ch == ".":
            d.text((x + bw / 2, OY + 80), ".", font=F("an", 70), fill=WHITE, anchor="mm"); continue
        d.rounded_rectangle((x, OY + 6, x + bw, OY + 104), 8, fill=(250, 250, 245) if not gold else GOLD_)
        d.line((x, OY + 55, x + bw, OY + 55), fill=(200, 200, 200), width=2)
        d.text((x + bw / 2, OY + 56), ch, font=F("an", 76), fill=(16, 16, 20), anchor="mm")
    d.text((x0 + tot - 66, OY + 56), "km²", font=F("an", 60), fill=GOLD_, anchor="mm")

def stamp(img, t, t0, txt, cx=540, cy=680, ang=-7, col=RED, sz=72):
    if t < t0: return
    u = (t - t0) / 0.22; s = 1 + 1.2 * (1 - ease(u)); a = min(1, u * 2)
    f = F("an", sz); w = int(ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength(txt, font=f)) + 60
    st = Image.new("RGBA", (w, sz + 50), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((4, 4, w - 4, sz + 46), 14, outline=col + (255,), width=7, fill=(255, 255, 255, 235))
    ds.text((w / 2, (sz + 50) / 2 + 2), txt, font=f, fill=col + (255,), anchor="mm")
    st = st.rotate(ang, expand=True, resample=Image.BICUBIC)
    st = st.resize((max(1, int(st.width * s)), max(1, int(st.height * s))), Image.BICUBIC)
    al = st.split()[3].point(lambda p: int(p * a)); img.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), al)

CAPY = 1790
def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    a = A[k - 1]
    def fn(t, Dd):
        img = bgimg(t); header(img)
        sign(img, t, 0.0, a[0], a[1], a[2], a[3], col=GREEN if a[0] != 1 else (150, 110, 0))
        photo_card(img, t, 0.2, a[5], a[1])
        tn = max(0.8, WD.first_num(k, 1.3) - 0.1)
        if a[0] == 5: tn = max(0.8, WD.time_of(k, "quase", 1.3) - 0.05)
        tc = WD.time_of(k, a[10], Dd - 1.3) - 0.1
        panel(img, t, k, 0.3, tc, a)
        odometer(img, t, a[4], tn, gold=(a[0] == 1))
        stamp(img, t, tc, f"MAIOR QUE {('A ' if a[7] in ('LITUÂNIA','IRLANDA','ÁUSTRIA','REP. TCHECA','ISLÂNDIA','COREIA DO SUL','COREIA DO NORTE','GRÉCIA') else 'O ')}{a[7]}!", cy=790, sz=64 if len(a[7]) > 9 else 72)
        if a[0] == 1:
            stamp(img, t, max(0.9, WD.time_of(k, "altamira", 0.9)), "Nº 1 DO BRASIL", cy=560, ang=-4, col=(200, 140, 0), sz=76)
        WD.caption(img, k, t, CAPY)
        return img
    return fn

# pontos dentro de Altamira para os 105 São Paulos
def inside(pt, rings):
    x, y = pt; c = False
    for r in rings:
        n = len(r); j = n - 1
        for i in range(n):
            xi, yi = r[i]; xj, yj = r[j]
            if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi: c = not c
            j = i
    return c
_grid = None
def sp_grid():
    global _grid
    if _grid is None:
        km = G["mun"]["Altamira"]["km"]; xs = [p[0] for r in km for p in r]; ys = [p[1] for r in km for p in r]
        step = math.sqrt(1521); pts = []
        y = min(ys) + step / 2
        while y < max(ys):
            x = min(xs) + step / 2
            while x < max(xs):
                if inside((x, y), km): pts.append((x, y))
                x += step
            y += step
        pts.sort(key=lambda p: (p[1], p[0])); _grid = pts
    return _grid

def s_hook(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    sign(img, t, -1, 0, "SÃO PAULO", "SP", "1.521 km²", top="A MAIOR CIDADE DO BRASIL É…", col=GREEN)
    tn = WD.time_of(0, "não", 0.9) - 0.05
    if t > tn:   # X vermelho sobre a placa
        u = ease((t - tn) / 0.25); d.line((90, SY + 20, 90 + (W - 180) * u, SY + 200), fill=RED, width=22)
        d.line((W - 90, SY + 20, W - 90 - (W - 180) * u, SY + 200), fill=RED, width=22)
    ty = WD.time_of(0, "não", 0.9) + 0.2
    if t > ty:
        s_ = back((t - ty) / 0.3)
        d.text((W / 2, 500), "NEM PERTO!", font=F("an", max(8, 130 * s_)), fill=YEL, anchor="mm", stroke_width=9, stroke_fill=BLACK)
    # painel: Altamira com 105 São Paulos
    d.rounded_rectangle((40, 620, W - 40, 1740), 24, fill=(12, 14, 18), outline=(70, 76, 86), width=3)
    kpx = 0.8
    km = G["mun"]["Altamira"]["km"]; cx, cy = 470, 1190
    ta = WD.time_of(0, "cabem", 2.0) - 0.1
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    if t < ta:
        draw_km(do, km, cx, cy, kpx, fill=(60, 66, 76, 255), outline=(140, 146, 156, 255), width=3)
        d2 = ImageDraw.Draw(ov); d2.text((cx, cy), "?", font=F("an", 240), fill=YEL + (255,), anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0, 255))
    else:
        draw_km(do, km, cx, cy, kpx, fill=GOLD_ + (255,), outline=WHITE + (255,), width=3)
    img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
    sp = G["mun"]["São Paulo"]["km"]
    # SP de referência no canto
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    draw_km(do, sp, 110, 700, kpx, fill=RED + (255,), outline=WHITE + (255,), width=2)
    img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
    d.text((160, 700), "= SÃO PAULO (CAPITAL)", font=BE(38), fill=WHITE, anchor="lm")
    if t >= ta:
        pts = sp_grid(); n = len(pts); u = ease2((t - ta) / 1.6); m = int(n * u)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
        for (x, y) in pts[:m]:
            r = 16; do.rounded_rectangle((cx + x / kpx - r, cy + y / kpx - r, cx + x / kpx + r, cy + y / kpx + r), 4, fill=RED + (235,), outline=(255, 255, 255, 200))
        img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
        cnt = int(round(105 * u))
        d.text((880, 1120), f"×{cnt}", font=F("an", 120), fill=YEL, anchor="mm", stroke_width=7, stroke_fill=BLACK)
        if u > 0.9: d.text((880, 1220), "SÃO PAULOS", font=BE(48), fill=WHITE, anchor="mm")
    WD.caption(img, 0, t, CAPY)
    return img

STS = [("RJ", "RIO DE JANEIRO", 43750, "rio", (70, 150, 255)), ("ES", "ESPÍRITO SANTO", 46074, "espírito", (90, 210, 140)),
       ("AL", "ALAGOAS", 27830, "alagoas", (255, 120, 90)), ("SE", "SERGIPE", 21938, "sergipe", (200, 120, 255)),
       ("DF", "DISTRITO FEDERAL", 5761, "distrito", (255, 255, 255))]
POS = {"RJ": (-35, -120), "ES": (40, 40), "AL": (-60, 150), "SE": (55, 205), "DF": (-15, -15)}
def s_twist(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    sign(img, t, -1, 1, "ALTAMIRA", "PA", "159.533 km²", top="O Nº 1 DO BRASIL", col=(150, 110, 0))
    d.rounded_rectangle((40, 430, W - 40, 1740), 24, fill=(12, 14, 18), outline=(70, 76, 86), width=3)
    kpx = 0.95; cx, cy = 320, 960
    km = G["mun"]["Altamira"]["km"]
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    draw_km(do, km, cx, cy, kpx, fill=GOLD_ + (255,), outline=WHITE + (255,), width=3)
    img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
    d.text((cx, 470), "ALTAMIRA", font=F("an", 52), fill=GOLD_, anchor="mt")
    tot = 0; bx0, bx1, by = 80, W - 80, 1500
    d.text((620, 520), "CABEM DENTRO:", font=BE(52), fill=WHITE, anchor="lm")
    for i, (sg, nm, ar, key, col) in enumerate(STS):
        tk = WD.time_of(11, key, 0.8 + 0.6 * i) - 0.1
        if t < tk: continue
        u = back((t - tk) / 0.35)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
        px, py = POS[sg]
        draw_km(do, G["st"][sg], cx + px, cy + py, kpx / max(0.05, u), fill=col + (230,), outline=(0, 0, 0, 255), width=2)
        img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
        d.rounded_rectangle((620, 590 + i * 120, 660, 630 + i * 120), 8, fill=col)
        d.text((680, 610 + i * 120), nm, font=F("an", 46), fill=WHITE, anchor="lm")
        d.text((680, 660 + i * 120), fmt(ar) + " km²", font=BE(36), fill=(190, 195, 205), anchor="lm")
        tot += ar
    # barras honestas
    d.text((bx0, by - 70), "ALTAMIRA", font=BE(42), fill=GOLD_, anchor="lm")
    d.rounded_rectangle((bx0, by - 40, bx1, by + 20), 10, fill=GOLD_)
    d.text((bx1 - 14, by - 10), "159.533", font=F("an", 44), fill=BLACK, anchor="rm")
    d.text((bx0, by + 70), "OS 5 JUNTOS", font=BE(42), fill=WHITE, anchor="lm")
    x = bx0; full = 159533
    for sg, nm, ar, key, col in STS:
        tk = WD.time_of(11, key, 9)
        if t < tk - 0.1: break
        w_ = (bx1 - bx0) * ar / full; d.rectangle((x, by + 100, x + w_, by + 160), fill=col, outline=BLACK); x += w_
    if tot: d.text((bx1, by + 70), fmt(tot), font=F("an", 44), fill=WHITE, anchor="rm")
    tj = WD.time_of(11, "juntos", 3.5) - 0.05
    stamp(img, t, tj, "E AINDA SOBRA!", cx=800, cy=1270, ang=-6, sz=64)
    WD.caption(img, 11, t, CAPY)
    return img

def s_cta(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    u = back(t / 0.4)
    d.text((W / 2, 240), "VOCÊ JÁ TINHA OUVIDO", font=F("an", 78 * max(0.01, u)), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    d.text((W / 2, 330), "FALAR DE ALTAMIRA?", font=F("an", 78 * max(0.01, u)), fill=GOLD_, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    if has_photo("a01"): photo_card(img, t, -1, "a01", "ALTAMIRA")
    else: sat_card(img, PX, "ALTAMIRA")
    for i, (txt, col, key, td) in enumerate([("SIM", (40, 170, 80), "sim", 1.6), ("NÃO", RED, "não", 2.0)]):
        a0 = WD.time_of(12, key, td) - 0.1
        if t > a0:
            s = back((t - a0) / 0.3); cx = 290 + i * 500; w, h = int(400 * s), int(220 * s)
            if w > 20:
                shadow(img, (cx - w / 2, 1040 - h / 2, cx + w / 2, 1040 + h / 2), r=30)
                d.rounded_rectangle((cx - w / 2, 1040 - h / 2, cx + w / 2, 1040 + h / 2), 30, fill=col, outline=WHITE, width=6)
                d.text((cx, 1040), txt, font=F("an", 140 * s), fill=WHITE, anchor="mm")
    tc = WD.time_of(12, "comenta", 2.4) - 0.1
    if t > tc:
        d.text((W / 2, 1300), "COMENTA AÍ", font=F("an", 110), fill=YEL, anchor="mm", stroke_width=8, stroke_fill=BLACK)
        d.text((W / 2, 1410), "e diz qual é a SUA cidade 👇".replace("👇", ""), font=BE(60), fill=WHITE, anchor="mm")
    tr = WD.time_of(12, "rankeado", 3.0) - 0.3
    if t > tr: d.text((W / 2, 1540), "SEGUE O RANKEADO BR", font=BE(76), fill=WHITE, anchor="mm")
    d.text((W / 2, 1890), "Áreas: IBGE (Censo 2022) · países: Worldometers · mapas: IBGE/geodata-br · fotos: ver descrição", font=IN(19), fill=(150, 160, 185), anchor="mm")
    WD.caption(img, 12, t, CAPY)
    return img

def stills(durs):
    out = []
    for k in range(13):
        out.append((k, 0.0)); out.append((k, durs[k] * 0.75))
    out += [(0, 0.5), (0, 1.0), (1, 0.4), (10, durs[10] - 0.3), (11, durs[11] - 0.3), (12, durs[12] - 0.2)]
    return out

if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
