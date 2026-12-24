import sys, json, math, random, os
sys.path.insert(0, "/home/claude/vs/rankeado/toolkit")
from rkcommon import *

# Estilo PLACA DE PARQUE + TRILHA + "MESMA ESCALA": fundo de mapa topográfico verde, placa de madeira entalhada
# balança ao entrar (nome do parque), foto real num cartão com mini-mapa do Brasil, e embaixo o COMPARADOR:
# quadrado com a área do parque ao lado da silhueta REAL do país na MESMA escala (Natural Earth), km² contando
# e carimbo "MAIOR QUE <PAÍS>". Trilha com 10 marcos no topo. Nº 1 = placa e quadrado DOURADOS.
D = "/home/claude/rk31/"
WD = Words(D)
def BE(sz): return ImageFont.truetype(FD + "BebasNeue-Regular.ttf", max(8, int(sz)))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json"))
PK = json.load(open(D + "parks.json"))
CG = json.load(open(D + "geo/countries.json"))
BR = json.load(open(D + "geo/br.geojson"))
DK = (14, 38, 26); DK2 = (22, 56, 38); LEAF = (60, 150, 80); LEAF2 = (120, 200, 110)
WOOD = (120, 72, 36); WOOD2 = (90, 50, 24); CARVE = (250, 206, 80); CREAM = (250, 244, 228)
RED = (214, 40, 40); YEL = (255, 210, 40); GOLDC = (232, 182, 40); GOLD2 = (170, 120, 10)
SC = 1.75   # px por km no comparador (constante para todos)
CNT = 0.8
# rank, chave, nome na placa, UF, país, código, área do país, multiplicador, foto?, legenda, palavra do país, selo extra, palavra do selo
A = [
 (10, "divisor", "SERRA DO DIVISOR", "AC", "TRINIDAD E TOBAGO", "tt", 5131, 1, True, "Serra do Divisor", "trinidad", None, None),
 (9, "jamanxim", "JAMANXIM", "PA", "LUXEMBURGO", "lu", 2586, 3, True, "Rio Jamanxim", "três", None, None),
 (8, "acari", "ACARI", "AM", "BRUNEI", "bn", 5765, 1, False, "", "brunei,", "O PAÍS DO SULTÃO", "sultão"),
 (7, "campos", "CAMPOS AMAZÔNICOS", "AM · RO", "CHIPRE", "cy", 9251, 1, False, "", "chipre", None, None),
 (6, "amazonia", "DA AMAZÔNIA", "PA", "LÍBANO", "lb", 10452, 1, True, "Rio Tapajós", "líbano", None, None),
 (5, "mapinguari", "MAPINGUARI", "AM · RO", "TIMOR-LESTE", "tl", 14874, 1, False, "", "timor-leste", "NOME DE MONSTRO DO FOLCLORE", "monstro"),
 (4, "juruena", "JURUENA", "AM · MT", "KUWAIT", "kw", 17818, 1, True, "Cachoeira no Juruena", "kuwait", None, None),
 (3, "neblina", "PICO DA NEBLINA", "AM", "ESLOVÊNIA", "si", 20273, 1, True, "Pico da Neblina", "eslovênia", "PONTO MAIS ALTO DO BRASIL", "ponto"),
 (2, "jau", "JAÚ", "AM", "EL SALVADOR", "sv", 21041, 1, True, "Parque Nacional do Jaú", "salvador", "PATRIMÔNIO DA HUMANIDADE", "patrimônio"),
 (1, "tumucumaque", "MONTANHAS DO TUMUCUMAQUE", "AP", "BÉLGICA", "be", 30689, 1, True, "Rio Oiapoque, Amapá", "bélgica", "MAIOR PARQUE DE FLORESTA TROPICAL DO MUNDO", "floresta"),
]
PHOTO = {"jau": "jau3"}
def fmt(v): return f"{int(round(v)):,}".replace(",", ".")
def cred(fk):
    m = META.get(PHOTO.get(fk, fk), {})
    a = m.get("artist", "") or "?"
    if "não foi fornecido" in a: a = "Arria Belli"
    return f"foto: {a} · {m.get('license','').strip()}"

# ---------- fundo: mapa topográfico ----------
_bg = None
def bgbase():
    global _bg
    if _bg is None:
        import numpy as np
        r = np.random.RandomState(7)
        z = np.zeros((H // 4, W // 4))
        for s, a in ((6, 1.0), (12, 0.5), (24, 0.25)):
            n = r.rand(s, s * H // W + 1)
            n = np.array(Image.fromarray((n * 255).astype("uint8")).resize((W // 4, H // 4), Image.BICUBIC), float) / 255
            z += a * n
        z = np.array(Image.fromarray((z / z.max() * 255).astype("uint8")).resize((W, H), Image.BICUBIC), float)
        band = (z // 14).astype(int)
        edge = (np.abs(np.diff(band, axis=0, prepend=band[:1])) + np.abs(np.diff(band, axis=1, prepend=band[:, :1]))) > 0
        yy = np.linspace(0, 1, H)[:, None]
        base = np.zeros((H, W, 3))
        for i in range(3): base[..., i] = DK[i] + (DK2[i] - DK[i]) * (0.5 + 0.5 * np.sin(yy * 3.1 + band[:, :] * 0.0))
        base[edge] = base[edge] * 0.6 + np.array(LEAF) * 0.4 * 0.55
        img = Image.fromarray(base.clip(0, 255).astype("uint8"))
        img = img.filter(ImageFilter.GaussianBlur(0.6))
        _bg = img
    return _bg

def header(img, done, gold_done=False):
    d = ImageDraw.Draw(img)
    d.text((W / 2, 70), "OS 10 MAIORES PARQUES NACIONAIS", font=F("an", 66), fill=CREAM, anchor="mm")
    d.text((W / 2, 128), "DO BRASIL  ·  CADA UM É MAIOR QUE UM PAÍS", font=BE(42), fill=YEL, anchor="mm")
    # trilha com marcos
    pts = [(70 + i * 104, 196 + 14 * math.sin(i * 1.3)) for i in range(10)]
    for i in range(9):
        x0, y0 = pts[i]; x1, y1 = pts[i + 1]
        for s in range(0, 10, 2):
            a, b = s / 10, (s + 1) / 10
            d.line((x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b), fill=(200, 170, 110), width=5)
    for i, (x, y) in enumerate(pts):
        rk = 10 - i; on = rk in done
        col = (GOLDC if rk == 1 else YEL) if on else WOOD2
        d.rounded_rectangle((x - 30, y - 24, x + 30, y + 24), 8, fill=col, outline=(40, 24, 10), width=3)
        d.text((x, y + 1), f"{rk}º", font=BE(34), fill=((40, 24, 10) if on else (170, 130, 90)), anchor="mm")

# ---------- placa de madeira ----------
PY0, PY1 = 250, 470
_sg = {}
def sign_img(rank, name, uf, gold=False, top="PARQUE NACIONAL"):
    k = (rank, name, uf, gold, top)
    if k in _sg: return _sg[k]
    w, h = 1000, PY1 - PY0
    s = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    # correntes
    for x in (140, w - 140):
        for y in range(0, 60, 14): d.ellipse((x - 6, y, x + 6, y + 16), outline=(160, 160, 160, 255), width=3)
    base = (150, 110, 30) if gold else WOOD
    d.rounded_rectangle((0, 56, w, h + 56), 18, fill=base + (255,), outline=(50, 28, 10, 255), width=6)
    rr = random.Random(rank)
    for i in range(5):   # tábuas + veios
        y = 56 + i * h / 5
        if i: d.line((10, y, w - 10, y), fill=(60, 34, 14, 255), width=3)
        for j in range(4):
            yy = y + rr.uniform(8, h / 5 - 8)
            xa = rr.uniform(-200, w - 300); d.arc((xa, yy - 10, xa + rr.uniform(300, 700), yy + 10), 0, 180, fill=mixc(base, (40, 20, 6), 0.35) + (255,), width=2)
    for x, y in ((24, 80), (w - 24, 80), (24, h + 32), (w - 24, h + 32)): d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(70, 70, 70, 255))
    ink = (255, 236, 160) if gold else CARVE
    # medalhão do rank
    d.ellipse((34, 86, 194, 246), fill=(40, 24, 10, 255), outline=ink + (255,), width=6)
    d.text((114, 170), (f"{rank}º" if isinstance(rank, int) else rank), font=F("an", 84 if isinstance(rank, int) else 60), fill=ink, anchor="mm")
    d.text((600, 98), top, font=BE(44), fill=ink, anchor="mm")
    sz = 96
    while d.textlength(name, font=F("an", sz)) > 740: sz -= 4
    d.text((603, 173), name, font=F("an", sz), fill=(30, 16, 6), anchor="mm")
    d.text((600, 170), name, font=F("an", sz), fill=ink, anchor="mm")
    d.text((600, 240), uf, font=BE(42), fill=ink, anchor="mm")
    _sg[k] = s; return s

def place_sign(img, t, st, t0=0.0):
    u = t - t0
    if u < 0: return
    ang = 22 * math.exp(-u * 4.2) * math.cos(u * 11) if u < 2 else 0
    drop = int(-260 * (1 - ease(u / 0.35)))
    r = st.rotate(ang, center=(st.width / 2, 0), resample=Image.BICUBIC)
    img.paste(r, (int(W / 2 - r.width / 2), PY0 - 56 + drop), r)

# ---------- mapa do Brasil ----------
LAT0 = -14
def pj(lon, lat, lat0=LAT0): return lon * math.cos(math.radians(lat0)) * 111.32, -lat * 110.57
_brp = None
def br_polys():
    global _brp
    if _brp is None:
        _brp = []
        for ft in BR["features"]:
            g = ft["geometry"]; ps = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            for p in ps: _brp.append([pj(x, y) for x, y in p[0]])
    return _brp
BX0, BX1 = pj(-74.2, 0)[0], pj(-34.6, 0)[0]; BY0, BY1 = pj(0, 5.4)[1], pj(0, -33.9)[1]
_mp = {}
def br_map(w, h, alpha=255, dark=False):
    k = (w, h, dark)
    if k in _mp: return _mp[k]
    s = min((w - 20) / (BX1 - BX0), (h - 20) / (BY1 - BY0))
    ox = (w - (BX1 - BX0) * s) / 2 - BX0 * s; oy = (h - (BY1 - BY0) * s) / 2 - BY0 * s
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for p in br_polys():
        d.polygon([(x * s + ox, y * s + oy) for x, y in p], fill=((36, 92, 58, 255) if dark else (232, 226, 200, 255)), outline=((90, 150, 100, 255) if dark else (150, 140, 110, 255)))
    _mp[k] = (im, s, ox, oy); return _mp[k]
def map_xy(key, s, ox, oy):
    x, y = pj(PK[key]["lon"], PK[key]["lat"]); return x * s + ox, y * s + oy

# ---------- cartão da foto ----------
CX0, CY0, CX1, CY1 = 50, 500, 1030, 1070
_ph = {}
def photo(fk, w, h):
    k = (fk, w, h)
    if k not in _ph:
        im = Image.open(D + f"fotos/{PHOTO.get(fk, fk)}.jpg").convert("RGB")
        if im.width / im.height < 1.2:   # foto vertical: inteira sobre fundo desfocado
            bg = cover(im, w, h).filter(ImageFilter.GaussianBlur(28)); bg = ImageEnhance.Brightness(bg).enhance(0.6)
            f = im.copy(); f.thumbnail((w, h), Image.LANCZOS); bg.paste(f, ((w - f.width) // 2, (h - f.height) // 2)); im = bg
        else:
            im = cover(im, w, h, 0.5, {"neblina": 0.3}.get(fk, 0.5))
        _ph[k] = ImageEnhance.Color(im).enhance(1.1)
    return _ph[k]

def card(img, t, key, has_photo, label, t0=0.1, gold=False, pulse_key=None):
    u = (t - t0) / 0.4
    if u < 0: return
    dy = int(260 * (1 - ease(u)))
    w, h = CX1 - CX0, CY1 - CY0
    shadow(img, (CX0, CY0 + dy, CX1, CY1 + dy), r=16, blur=20, alpha=150, off=(0, 12))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((CX0, CY0 + dy, CX1, CY1 + dy), 16, fill=(GOLDC if gold else CREAM))
    iw, ih = w - 28, h - 28
    if has_photo:
        ph = photo(key, iw, ih).copy()
        dp = ImageDraw.Draw(ph)
        dp.rectangle((0, ih - 34, iw, ih), fill=(0, 0, 0))
        dp.text((12, ih - 17), (label + "  ·  " + cred(key)).upper(), font=IN(19), fill=(235, 235, 235), anchor="lm")
        # mini-mapa
        m, s, ox, oy = br_map(230, 230)
        mm = Image.new("RGBA", (246, 246), (255, 255, 255, 215)); mm.paste(m, (8, 8), m)
        dm = ImageDraw.Draw(mm); x, y = map_xy(key, s, ox, oy); r = 9 + 3 * math.sin(t * 7)
        dm.ellipse((x + 8 - r, y + 8 - r, x + 8 + r, y + 8 + r), fill=RED, outline=WHITE, width=3)
        ph.paste(mm, ((16 if key == 'neblina' else iw - 262), 16), mm)
    else:
        ph = Image.new("RGB", (iw, ih), (18, 44, 30)); dp = ImageDraw.Draw(ph)
        m, s, ox, oy = br_map(int(ih * 1.0), ih - 40, dark=True)
        ph.paste(m, (int(iw * 0.36 - m.width / 2), 6), m)
        x, y = map_xy(key, s, ox, oy); x += iw * 0.36 - m.width / 2; y += 6
        rk = math.sqrt(PK[key]["area"] / math.pi) * s
        for j in range(3):
            ph2 = (t * 0.9 + j / 3) % 1; rr = 10 + 70 * ph2
            dp.ellipse((x - rr, y - rr, x + rr, y + rr), outline=mixc(YEL, (18, 44, 30), ph2), width=4)
        dp.ellipse((x - max(rk, 9), y - max(rk, 9), x + max(rk, 9), y + max(rk, 9)), fill=YEL, outline=RED, width=3)
        dp.text((iw * 0.78, ih * 0.36), "ONDE FICA", font=F("an", 64), fill=CREAM, anchor="mm")
        dp.text((iw * 0.78, ih * 0.46), PK[key]["uf"].upper().replace(" ", " · ") if False else PK[key]["uf"].upper(), font=BE(48), fill=YEL, anchor="mm")
        dp.text((iw * 0.78, ih * 0.62), "parque sem foto livre:", font=IN(22), fill=(190, 210, 190), anchor="mm")
        dp.text((iw * 0.78, ih * 0.62 + 30), "mostramos a localização", font=IN(22), fill=(190, 210, 190), anchor="mm")
        dp.rectangle((0, ih - 34, iw, ih), fill=(0, 0, 0))
        dp.text((12, ih - 17), "MAPA: IBGE/CODE FOR AMERICA · PONTO = LOCAL E TAMANHO DO PARQUE", font=IN(19), fill=(235, 235, 235), anchor="lm")
    img.paste(ph, (CX0 + 14, CY0 + 14 + dy))

def tag(img, t, t0, txt, cx=540, cy=1010, col=RED, sz=62, ang=-3, bg=(255, 252, 240)):
    if t < t0: return
    u = (t - t0) / 0.2; s = 1 + 1.0 * (1 - ease(u)) if u < 1 else 1
    f = F("an", sz); tw = ImageDraw.Draw(img).textlength(txt, font=f)
    while tw > 930: sz -= 4; f = F("an", sz); tw = ImageDraw.Draw(img).textlength(txt, font=f)
    lay = Image.new("RGBA", (int(tw + 70), sz + 56), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((5, 5, lay.width - 5, lay.height - 5), 12, outline=col + (255,), width=8, fill=bg + (245,))
    dl.text((lay.width / 2, lay.height / 2), txt, font=f, fill=col + (255,), anchor="mm")
    lay = lay.rotate(ang, expand=True, resample=Image.BICUBIC)
    if s != 1: lay = lay.resize((int(lay.width * s), int(lay.height * s)), Image.BICUBIC)
    img.paste(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)), lay)

# ---------- comparador na mesma escala ----------
QY0, QY1 = 1095, 1650
QCY = 1355
_cl = {}
def country_img(code, sc, col=RED):
    k = (code, sc, col)
    if k in _cl: return _cl[k]
    polys = CG[code]
    lat0 = sum(p[1] for P in polys for p in P) / sum(len(P) for P in polys)
    pp = [[pj(x, y, lat0) for x, y in P] for P in polys]
    xs = [x for P in pp for x, _ in P]; ys = [y for P in pp for _, y in P]
    x0, y0 = min(xs), min(ys)
    w, h = int((max(xs) - x0) * sc) + 12, int((max(ys) - y0) * sc) + 12
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for P in pp: d.polygon([((x - x0) * sc + 6, (y - y0) * sc + 6) for x, y in P], fill=col + (235,), outline=(255, 255, 255, 255), width=4)
    _cl[k] = im; return im
_fl = {}
def flag(code, w):
    k = (code, w)
    if k not in _fl:
        f = Image.open(D + f"flags/{code}.png").convert("RGBA"); _fl[k] = f.resize((w, int(w * 0.75)), Image.LANCZOS)
    return _fl[k]
_sq = {}
def park_square(area, gold=False, sc=SC):
    k = (area, gold, sc)
    if k in _sq: return _sq[k]
    side = int(math.sqrt(area) * sc)
    im = Image.new("RGBA", (side, side), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    base = (200, 160, 40) if gold else (46, 140, 70)
    d.rounded_rectangle((0, 0, side - 1, side - 1), 10, fill=base + (255,), outline=(255, 255, 255, 255), width=4)
    r = random.Random(int(area))
    for i in range(int(side * side / 1400)):
        rr0 = 1
        x, y = r.uniform(8, side - 8), r.uniform(8, side - 8); rr = r.uniform(4, 9)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=mixc(base, (20, 70, 30) if not gold else (120, 80, 10), r.uniform(0.2, 0.5)) + (255,))
    _sq[k] = im; return im

def ckm(code):
    polys = CG[code]; lat0 = sum(p[1] for P in polys for p in P) / sum(len(P) for P in polys)
    pp = [pj(x, y, lat0) for P in polys for x, y in P]
    return max(p[0] for p in pp) - min(p[0] for p in pp), max(p[1] for p in pp) - min(p[1] for p in pp)
def comparator(img, t, area, code, cname, carea, mult, t_sq, t_c, gold=False, park_label="PARQUE"):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((40, QY0, 1040, QY1), 26, fill=(10, 26, 18), outline=((GOLDC if gold else (90, 150, 100))), width=4)
    d.text((540, QY0 + 34), "TAMANHO REAL  ·  MESMA ESCALA", font=BE(40), fill=(170, 210, 170), anchor="mm")
    cwk, chk = ckm(code); sk = math.sqrt(area); gap = 110
    sc = min(330 / max(sk, chk), (880 - gap - 10 * (mult - 1)) / (sk + cwk * mult))
    sq = park_square(area, gold, sc); side = sq.width
    ci = country_img(code, sc)
    cw = ci.width * mult + 10 * (mult - 1); ch = ci.height
    total = side + gap + cw; x0 = 540 - total / 2
    cy = QY0 + 80 + 345 / 2 + 10
    LY = QY1 - 92
    # escala
    bar = 50 * sc; bx1 = 1010; bx0 = bx1 - bar; by = QY0 + 34
    d.line((bx0, by, bx1, by), fill=(170, 210, 170), width=4)
    for xx in (bx0, bx1): d.line((xx, by - 8, xx, by + 8), fill=(170, 210, 170), width=4)
    d.text((bx0 - 10, by), "50 km", font=IN(18), fill=(170, 210, 170), anchor="rm")
    u = (t - t_sq) / 0.6
    if u > 0:
        e = back(min(1, u)) if u < 1 else 1
        s2 = sq.resize((max(1, int(side * min(1.05, e))),) * 2, Image.BICUBIC) if e < 1 else sq
        img.paste(s2, (int(x0 + side / 2 - s2.width / 2), int(cy - s2.height / 2)), s2)
        v = area * ease(min(1, (t - t_sq) / CNT))
        d.text((x0 + side / 2, LY), park_label, font=BE(36), fill=(GOLDC if gold else LEAF2), anchor="mm")
        d.text((x0 + side / 2, LY + 44), f"{fmt(v)} km²", font=F("an", 50), fill=WHITE, anchor="mm")
    u2 = (t - t_c) / 0.35
    cx = x0 + side + gap + cw / 2
    if u2 > 0:
        dy = int(-300 * (1 - ease(u2)))
        xx = cx - cw / 2
        for j in range(mult):
            img.paste(ci, (int(xx), int(cy - ch / 2 + dy)), ci); xx += ci.width + 10
        fl = flag(code, 64)
        lab = (f"{mult} × " if mult > 1 else "") + cname
        f = BE(36); tw = d.textlength(lab, font=f)
        lx = cx - (tw + 74) / 2
        img.paste(fl, (int(lx), int(LY - 24)), fl)
        d.text((lx + 74, LY), lab, font=f, fill=(255, 150, 150), anchor="lm")
        d.text((cx, LY + 44), f"{fmt(carea * mult)} km²", font=F("an", 50), fill=WHITE, anchor="mm")
        if u2 > 0.6:
            d.text((x0 + side + gap / 2, cy), ">", font=F("an", 120), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 26, 18))

CAPY = 1745
def footer(img, txt="Área: ICMBio (via Wikipedia), conferida com WorldAtlas · países: área total · mapas Natural Earth"):
    ImageDraw.Draw(img).text((W / 2, 1878), txt, font=IN(19), fill=(170, 200, 170), anchor="mm")

def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    rk, key, name, uf, cname, code, carea, mult, hasp, label, cw, extra, ew = A[k - 1]; gold = rk == 1
    sg = sign_img(rk, name, uf, gold)
    area = PK[key]["area"]
    def fn(t, Dd):
        img = bgbase().copy(); done = {a[0] for a in A[:k - 1]}
        header(img, done | ({rk} if t > 0.3 else set()))
        card(img, t, key, hasp, label, gold=gold)
        place_sign(img, t, sg)
        tc = WD.time_of(k, cw, Dd - 1.4) - 0.1
        t_sq = 0.55 if not gold else WD.first_num(k, 2.6) - 0.1
        comparator(img, t, area, code, cname, carea, mult, t_sq, tc - 0.35, gold=gold)
        tm = (WD.time_of(k, "maior", tc) if mult == 1 else WD.time_of(k, "cabem", tc)) - 0.08
        tag(img, t, max(tm, tc - 0.1), ("CABEM 3 LUXEMBURGOS!" if mult > 1 else f"MAIOR QUE {cname}!"), cy=1032, col=(GOLD2 if gold else RED), sz=64)
        if extra:
            te = WD.time_of(k, ew, Dd - 1) - 0.08
            tmm = max(tm, tc - 0.1)
            if te < tmm:
                if t < tmm: tag(img, t, te, extra, cx=540, cy=990, col=(30, 110, 50), sz=56, ang=3)
            else: tag(img, t, te, extra, cx=540, cy=590, col=(30, 110, 50), sz=50, ang=3)
        footer(img)
        WD.caption(img, k, t, CAPY); return img
    return fn

FL_HOOK = [("be", 150, 560), ("kw", 940, 420), ("lb", 130, 1010), ("si", 950, 1180), ("sv", 150, 1230), ("tl", 940, 800)]
def s_hook(t, Dd):
    img = bgbase().copy(); header(img, set())
    d = ImageDraw.Draw(img)
    m, s, ox, oy = br_map(940, 1000)
    mx, my = 70, 270
    img.paste(m, (mx, my), m)
    tm = WD.time_of(0, "maior", 0.8) - 0.08; tn = WD.time_of(0, "número", 2.6) - 0.08
    for i, a in enumerate(A):
        ti = 0.0 + i * 0.05
        if t < ti: continue
        x, y = map_xy(a[1], s, ox, oy); x += mx; y += my
        r = max(9, math.sqrt(PK[a[1]]["area"] / math.pi) * s) * min(1, (t - ti) / 0.2)
        gold = a[0] == 1 and t > tn
        if gold:
            for j in range(3):
                ph = (t * 1.2 + j / 3) % 1; rr = 14 + 90 * ph
                d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=mixc(GOLDC, DK, ph), width=5)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(GOLDC if gold else YEL), outline=RED, width=3)
    for i, (c, x, y) in enumerate(FL_HOOK):
        ti = tm + 0.05 + i * 0.12
        if t < ti: continue
        u = back(min(1, (t - ti) / 0.25)); w = int(150 * max(0.05, u))
        fl = flag(c, w).rotate((-8 if i % 2 else 8), expand=True, resample=Image.BICUBIC)
        img.paste(fl, (int(x - fl.width / 2), int(y - fl.height / 2)), fl)
    tag(img, t, tm, "CADA UM > UM PAÍS!", cy=1400, sz=92)
    if t > tn:
        x, y = map_xy("tumucumaque", s, ox, oy)
        tag(img, t, tn, "Nº 1 = ?", cx=mx + x + 40, cy=my + y - 150, col=GOLD2, sz=80, ang=6)
    d.text((540, 1580), "QUAL É O MAIOR?", font=F("an", 92), fill=CREAM, anchor="mm", stroke_width=6, stroke_fill=DK)
    footer(img)
    WD.caption(img, 0, t, CAPY); return img

def s_twist(t, Dd):
    img = bgbase().copy(); header(img, set(range(1, 11)))
    card(img, t, "iguacu", True, "Cataratas do Iguaçu", t0=0.0)
    place_sign(img, t, sign_img("FORA", "IGUAÇU", "PR · O MAIS FAMOSO"))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((40, QY0, 1040, QY1), 26, fill=(10, 26, 18), outline=(90, 150, 100), width=4)
    d.text((540, QY0 + 34), "TAMANHO REAL  ·  MESMA ESCALA", font=BE(40), fill=(170, 210, 170), anchor="mm")
    big = park_square(PK["tumucumaque"]["area"], True, 1.6); sm = park_square(PK["iguacu"]["area"], False, 1.6)
    bx = 640; img.paste(big, (int(bx - big.width / 2), int(QCY - big.width / 2)), big)
    d.text((bx, QCY + big.width / 2 + 40), "TUMUCUMAQUE", font=BE(36), fill=GOLDC, anchor="mm")
    d.text((bx, QCY + big.width / 2 + 84), f"{fmt(PK['tumucumaque']['area'])} km²", font=F("an", 50), fill=WHITE, anchor="mm")
    ti = WD.time_of(11, "iguaçu", 1.0) - 0.1
    if t > ti:
        u = back(min(1, (t - ti) / 0.3)); s2 = sm.resize((max(1, int(sm.width * max(0.05, u))),) * 2)
        sx = 250; img.paste(s2, (int(sx - s2.width / 2), int(QCY + big.width / 2 - s2.height)), s2)
        d.text((sx, QCY + big.width / 2 + 40), "IGUAÇU", font=BE(36), fill=LEAF2, anchor="mm")
        d.text((sx, QCY + big.width / 2 + 84), f"{fmt(PK['iguacu']['area'])} km²", font=F("an", 50), fill=WHITE, anchor="mm")
    tf = WD.time_of(11, "top", 2.0) - 0.1
    tag(img, t, tf, "FORA DO TOP 10", cy=1000, sz=66, ang=-4)
    tv = WD.time_of(11, "vinte", 3.0) - 0.1
    tag(img, t, tv, "+ DE 20× MENOR", cx=330, cy=1240, col=RED, sz=64, ang=5)
    footer(img, "Iguaçu: 1.697 km² (ICMBio/Wikipedia) · Tumucumaque: 38.652 km²")
    WD.caption(img, 11, t, CAPY); return img

def s_cta(t, Dd):
    img = bgbase().copy(); header(img, set(range(1, 11)))
    d = ImageDraw.Draw(img)
    for i, a in enumerate(reversed(A)):
        rk, key, name, uf, cname, code = a[:6]
        ti = i * 0.07
        if t < ti: continue
        col, row = i % 2, i // 2
        x = 50 + col * 500; y = 262 + row * 138
        d.rounded_rectangle((x, y, x + 480, y + 124), 14, fill=(GOLDC if rk == 1 else CREAM))
        d.text((x + 16, y + 40), f"{rk}º", font=F("an", 50), fill=(RED if rk != 1 else (60, 30, 0)), anchor="lm")
        nm = name.replace("MONTANHAS DO ", "")
        if nm == "DA AMAZÔNIA": nm = "AMAZÔNIA"
        d.text((x + 96, y + 40), nm, font=BE(44 if len(nm) < 14 else 36), fill=(30, 20, 10), anchor="lm")
        fl = flag(code, 54); img.paste(fl, (x + 96, y + 70), fl)
        d.text((x + 162, y + 92), f"> {cname}", font=BE(34 if len(cname) < 15 else 28), fill=(80, 60, 40), anchor="lm")
    tc = WD.time_of(12, "sim", 2.2) - 0.1
    for i, (lab, c) in enumerate((("SIM", (30, 140, 60)), ("NÃO", RED))):
        ts = tc + i * 0.4
        if t < ts: continue
        u = back((t - ts) / 0.3); cx = 290 + i * 500; w = 200 * max(0.05, u)
        d.rounded_rectangle((cx - w, 1000, cx + w, 1160), 30, fill=c, outline=WHITE, width=8)
        if u > 0.6: d.text((cx, 1080), lab, font=F("an", 110), fill=WHITE, anchor="mm")
    d.text((540, 1240), "JÁ VISITOU UM PARQUE NACIONAL?", font=F("an", 66), fill=CREAM, anchor="mm")
    tr = WD.time_of(12, "segue", 3.2) - 0.1
    if t > tr:
        u = back((t - tr) / 0.3); w = 420 * max(0.05, u)
        d.rounded_rectangle((540 - w, 1330, 540 + w, 1450), 26, fill=YEL, outline=(30, 110, 50), width=6)
        if u > 0.6: d.text((540, 1390), "SEGUE O RANKEADO BR", font=F("an", 72), fill=(30, 90, 40), anchor="mm")
    d.text((W / 2, 1852), "Fontes: ICMBio/Wikipedia, WorldAtlas, NBC News · mapas Natural Earth, IBGE", font=IN(19), fill=(170, 200, 170), anchor="mm")
    d.text((W / 2, 1880), "Fotos: Wikimedia Commons (autores e licenças na descrição)", font=IN(19), fill=(170, 200, 170), anchor="mm")
    WD.caption(img, 12, t, CAPY); return img

def stills(durs):
    out = [(k, durs[k] * 0.85) for k in range(13)]
    out += [(0, 0.0), (0, 0.5), (0, 1.0), (1, 0.3), (1, 1.2), (3, 2.0), (6, 2.5), (10, 1.0), (10, 3.5), (11, 2.5)]
    return out
if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
