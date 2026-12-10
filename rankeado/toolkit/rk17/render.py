import sys, json, math, random
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo MAPA DE CONQUISTA (tabuleiro tipo WAR): mapa real do Brasil com os 27 estados; a cada item o estado é
# "conquistado" (acende em dourado, pino com a bandeira cai no centro, depois fica verde), contador "% DO BRASIL"
# no topo somando. Card com foto real do estado + bandeira + km² contando. Carimbo "MAIOR QUE <país>" com a bandeira
# do país na palavra falada. Virada: Sul + Sudeste juntos (azul) x Amazonas (dourado) em barras.
D = "/home/claude/rk17/"
WD = Words(D)
AF = "/home/claude/videos-sylence/assets/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
def INB(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", int(sz))
META = json.load(open(D + "fotos/meta.json"))

BRASIL = 8509379.576
NAVY = (12, 20, 36); GRAY = (48, 58, 78); GRN = (40, 170, 95); GOLDC = (255, 200, 50); RED = (220, 40, 50); BLUE = (60, 140, 255)
# rank, sigla, nome, área, foto, bandeira, país, bandeira país, carimbo, palavra
B = [
 (10, "TO", "TOCANTINS", 277423.627, "s10", "b10", "REINO UNIDO", "c10", "MAIOR QUE", "reino"),
 (9, "RS", "RIO GRANDE DO SUL", 281707.151, "s09", "b09", "NOVA ZELÂNDIA", "c09", "MAIOR QUE", "nova"),
 (8, "MA", "MARANHÃO", 329651.478, "s08", "b08", "ITÁLIA", "c08", "MAIOR QUE", "itália"),
 (7, "GO", "GOIÁS", 340242.860, "s07", "b07", "VIETNÃ", "c07", "MAIOR QUE", "vietnã"),
 (6, "MS", "MATO GROSSO DO SUL", 357142.010, "s06", "b06", "ALEMANHA", "c06", "CABE UMA", "alemanha"),
 (5, "BA", "BAHIA", 564760.429, "s05", "b05", "ESPANHA", "c05", "MAIOR QUE", "espanha"),
 (4, "MG", "MINAS GERAIS", 586513.984, "s04", "b04", "FRANÇA", "c04", "MAIOR QUE", "frança"),
 (3, "MT", "MATO GROSSO", 903208.362, "s03", "b03", "CHILE", "c03", "MAIOR QUE", "chile"),
 (2, "PA", "PARÁ", 1245828.829, "s02", "b02", "COLÔMBIA", "c02", "MAIOR QUE", "colômbia"),
 (1, "AM", "AMAZONAS", 1558706.127, "s01", "b01", "PERU", "c01", "MAIOR QUE", "peru"),
]
SUL_SE = ["PR", "SC", "RS", "SP", "RJ", "MG", "ES"]; SULSE_AREA = 924558.342 + 576736.821
def fmt(v): return f"{int(round(v)):,}".replace(",", ".")

# ---------- mapa ----------
MX0, MY0, MW = 150, 175, 780
GJ = json.load(open(D + "br.geojson"))
LON0, LON1, LAT0, LAT1 = -74.2, -34.6, -33.9, 5.4
CL = math.cos(math.radians(14))
SC = MW / ((LON1 - LON0) * CL); MH = int((LAT1 - LAT0) * SC)
def proj(lon, lat): return ((lon - LON0) * CL * SC, (LAT1 - lat) * SC)
POLY = {}
for f in GJ["features"]:
    s = f["properties"]["sigla"]; ps = []
    for poly in f["geometry"]["coordinates"]:
        ring = poly[0]
        if len(ring) < 8: continue
        ps.append([proj(x, y) for x, y in ring[::2]])
    POLY[s] = ps
SS = 2
def mask(sig, grow=0):
    m = Image.new("L", (MW * SS, MH * SS), 0); d = ImageDraw.Draw(m)
    for p in POLY[sig]: d.polygon([(x * SS, y * SS) for x, y in p], fill=255)
    m = m.resize((MW, MH), Image.LANCZOS)
    if grow: m = m.filter(ImageFilter.MaxFilter(grow))
    return m
MASK = {s: mask(s) for s in POLY}
def centroid(s):
    import numpy as np
    a = np.array(MASK[s]) > 128; ys, xs = np.nonzero(a); return xs.mean(), ys.mean()
CEN = {s: centroid(s) for s in POLY}
CEN["MA"] = (CEN["MA"][0] - 10, CEN["MA"][1] + 10)
_borders = None
def borders():
    global _borders
    if _borders is None:
        m = Image.new("L", (MW * SS, MH * SS), 0); d = ImageDraw.Draw(m)
        for s, ps in POLY.items():
            for p in ps: d.line([(x * SS, y * SS) for x, y in p] + [(p[0][0] * SS, p[0][1] * SS)], fill=255, width=3)
        _borders = m.resize((MW, MH), Image.LANCZOS)
    return _borders
ALLM = None
def allmask():
    global ALLM
    if ALLM is None:
        ALLM = Image.new("L", (MW, MH), 0)
        for s in POLY: ALLM = ImageChops.lighter(ALLM, MASK[s])
    return ALLM

def draw_map(img, fills, pulse=None, pulse_a=0.0, glow_col=GOLDC):
    """fills: dict sigla -> cor. pulse: sigla com brilho."""
    layer = Image.new("RGB", (MW, MH), GRAY)
    for s, c in fills.items():
        layer.paste(c, (0, 0), MASK[s])
    # sombra do continente
    sh = allmask().filter(ImageFilter.GaussianBlur(18))
    img.paste((0, 0, 0), (MX0 + 10, MY0 + 22), sh.point(lambda v: int(v * 0.7)))
    if pulse:
        g = MASK[pulse].filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(22))
        img.paste(glow_col, (MX0, MY0), g.point(lambda v: int(v * pulse_a)))
    img.paste(layer, (MX0, MY0), allmask())
    img.paste((14, 22, 40), (MX0, MY0), borders().point(lambda v: int(v * 0.85)))

# ---------- fundo tabuleiro ----------
_bg = None
def bgimg(t):
    global _bg
    if _bg is None:
        img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
        for y in range(H): d.line((0, y, W, y), fill=mixc((18, 30, 54), (6, 10, 20), y / H))
        for x in range(0, W, 60): d.line((x, 0, x, H), fill=(26, 40, 66))
        for y in range(0, H, 60): d.line((0, y, W, y), fill=(26, 40, 66))
        v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse((-300, -200, W + 300, H + 200), fill=255)
        v = v.filter(ImageFilter.GaussianBlur(220))
        dark = Image.new("RGB", (W, H), (0, 0, 0)); img = Image.composite(img, dark, v)
        _bg = img
    return _bg.copy()

# ---------- imagens ----------
_ph = {}
def photo_card(k, w, h):
    key = (k, w, h)
    if key not in _ph:
        im = Image.open(D + f"fotos/{k}.jpg").convert("RGB")
        bg = cover(im, w, h).filter(ImageFilter.GaussianBlur(28)); bg = ImageEnhance.Brightness(bg).enhance(0.55)
        s = min(w / im.width, h / im.height); fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); _ph[key] = bg
    return _ph[key]
def flag(k, h):
    key = ("f", k, h)
    if key not in _ph:
        im = Image.open(D + f"fotos/{k}.jpg").convert("RGB"); s = h / im.height
        _ph[key] = im.resize((int(im.width * s), h), Image.LANCZOS)
    return _ph[key]
def cred(k):
    m = META[k]; l = m["license"] or "CC"
    l = "domínio público" if "public" in l.lower() else l
    a = (m["artist"] or "autor desconhecido").split("\n")[0].strip()
    if len(a) > 40: a = a[:38] + "…"
    return f"Foto: {a} · {l} · Wikimedia Commons"

def topbar(img, pct, t, bump=0.0):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((40, 48, 1040, 142), 26, fill=(8, 12, 24), outline=(70, 90, 130), width=3)
    d.text((70, 95), "MAIORES ESTADOS DO BRASIL", font=BE(64), fill=WHITE, anchor="lm")
    s = 1 + 0.25 * bump
    d.text((1010, 95), f"{pct:.1f}%".replace(".", ","), font=F("an", 58 * s), fill=GOLDC, anchor="rm")
    d.text((1010, 140), "DO BRASIL", font=BE(30), fill=(170, 190, 220), anchor="rm")

def pin(img, s, t0, t, fk):
    if t < t0: return
    u = ease((t - t0) / 0.35); cx, cy = CEN[s]; x = MX0 + cx; y = MY0 + cy - 60 * (1 - u) - 10
    d = ImageDraw.Draw(img)
    fl = flag(fk, 46); fx = int(x - 4); fy = int(y - 95)
    d.line((x, y, x, fy), fill=WHITE, width=5)
    d.rectangle((fx - 3, fy - 3, fx + fl.width + 3, fy + fl.height + 3), fill=WHITE); img.paste(fl, (fx, fy))
    d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=RED, outline=WHITE, width=3)

def stamp(img, t, t0, top, name, fk, cx=760, cy=1250, ang=-9, col=RED):
    if t < t0: return
    u = min(1, (t - t0) / 0.18); sc = 1.9 - 0.9 * ease(u)
    w, h = 520, 230
    st = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    d.rounded_rectangle((8, 8, w - 8, h - 8), 22, outline=col + (255,), width=10, fill=(255, 245, 235, 235))
    d.text((w / 2, 52), top, font=F("an", 52), fill=col + (255,), anchor="mm")
    fl = flag(fk, 74); f = F("an", 70)
    while d.textlength(name, font=f) + fl.width + 24 > w - 50: f = F("an", f.size - 4)
    tw = d.textlength(name, font=f) + fl.width + 24; x0 = (w - tw) / 2
    st.paste(fl, (int(x0), 112)); d.rectangle((int(x0), 112, int(x0) + fl.width, 186), outline=(40, 40, 40, 255), width=2)
    d.text((x0 + fl.width + 24, 150), name, font=f, fill=(30, 30, 40, 255), anchor="lm")
    st = st.resize((int(w * sc), int(h * sc)), Image.LANCZOS).rotate(ang, expand=True, resample=Image.BICUBIC)
    a = st.split()[3].point(lambda v: int(v * min(1, u * 2)))
    img.paste(st.convert("RGB"), (int(cx - st.width / 2), int(cy - st.height / 2)), a)

def fills_until(k, cur_col=None):
    f = {}
    for j in range(k - 1): f[B[j][1]] = GRN
    return f

CARD = (70, 965, 1010, 1455)
def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    r, sig, nome, area, fk, bk, pais, ck, top, key = B[k - 1]
    tk = WD.time_of(k, key, 2.6) - 0.12
    tnum = WD.first_num(k, 1.2)
    prev = sum(b[3] for b in B[:k - 1]) / BRASIL * 100; now = prev + area / BRASIL * 100
    def fn(t, Dd):
        img = bgimg(t)
        u = ease(t / 0.5)
        fills = fills_until(k); fills[sig] = mixc(GRAY, GOLDC, u)
        draw_map(img, fills, pulse=sig, pulse_a=0.55 + 0.45 * math.sin(t * 6) if t > 0.2 else u)
        pin(img, sig, 0.25, t, bk)
        pc = prev + (now - prev) * ease((t - 0.3) / 0.6)
        topbar(img, pc, t, bump=max(0, 1 - abs(t - 0.6) / 0.3))
        # card
        cu = back(t / 0.42); y0 = CARD[1] + (1 - cu) * 900
        x0, _, x1, _ = CARD; ch = CARD[3] - CARD[1]
        shadow(img, (x0, y0, x1, y0 + ch + 150), r=34)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((x0 - 6, y0 - 6, x1 + 6, y0 + ch + 156), 38, fill=WHITE)
        ph = photo_card(fk, x1 - x0, ch)
        z = 1 + 0.04 * t / Dd; phz = ph.resize((int(ph.width * z), int(ph.height * z)), Image.LANCZOS)
        phz = phz.crop(((phz.width - ph.width) // 2, (phz.height - ph.height) // 2, (phz.width - ph.width) // 2 + ph.width, (phz.height - ph.height) // 2 + ph.height))
        img.paste(phz, (x0, int(y0)), rounded_mask(ph.width, ph.height, 32))
        d.rounded_rectangle((x0, y0 + ch - 40, x1, y0 + ch + 150), 32, fill=(14, 22, 40))
        d.rectangle((x0, y0 + ch - 40, x1, y0 + ch), fill=(14, 22, 40))
        fl = flag(bk, 70); img.paste(fl, (x0 + 26, int(y0 + ch - 18)))
        f = F("an", 70)
        while d.textlength(nome, font=f) > 520: f = F("an", f.size - 4)
        d.text((x0 + 44 + fl.width, y0 + ch + 17), nome, font=f, fill=WHITE, anchor="lm")
        cnt = area * ease((t - tnum + 0.1) / 1.3) if t > tnum - 0.1 else 0
        d.text((x1 - 26, y0 + ch + 100), fmt(cnt) + " km²", font=F("an", 52), fill=GOLDC, anchor="rm")
        d.text((x0 + 26, y0 + ch + 100), cred(fk), font=IN(19), fill=(150, 165, 190), anchor="lm")
        # badge
        bx, by = x0 + 70, y0 + 10; bs = back((t - 0.15) / 0.35)
        if t > 0.15:
            R = 72 * bs
            d.ellipse((bx - R, by - R, bx + R, by + R), fill=RED if r > 1 else GOLDC, outline=WHITE, width=6)
            d.text((bx, by + 2), f"#{r}", font=F("an", 70 * bs), fill=WHITE if r > 1 else (30, 20, 0), anchor="mm")
        stamp(img, t, tk, top, pais, ck, cy=y0 + 300)
        WD.caption(img, k, t, 1690)
        return img
    return fn

FLAGS = [b[7] for b in B]
def s_hook(t, Dd):
    img = bgimg(t)
    fills = {}; seq = [b[1] for b in B]
    for i, s in enumerate(seq):
        a = 0.15 + i * 0.28
        if t > a: fills[s] = GOLDC if t - a < 0.25 else GRN
    draw_map(img, fills)
    d = ImageDraw.Draw(img)
    for i, s in enumerate(seq):
        a = 0.15 + i * 0.28
        if t > a:
            cx, cy = CEN[s]; R = 26 * back((t - a) / 0.25)
            d.ellipse((MX0 + cx - R, MY0 + cy - R, MX0 + cx + R, MY0 + cy + R), fill=WHITE)
            d.text((MX0 + cx, MY0 + cy + 2), "?", font=F("an", 40 * R / 26 + 1), fill=RED, anchor="mm")
    pc = sum(b[3] for b in B) / BRASIL * 100 * ease((t - 0.2) / 3.0)
    topbar(img, pc, t)
    # bandeiras dos países girando em baralho
    for i, ck in enumerate(FLAGS):
        a = 0.1 + i * 0.12
        if t < a: continue
        u = back((t - a) / 0.3); fl = flag(ck, int(92 * u) + 1)
        col, row = i % 5, i // 5
        x = 110 + col * 190 + (95 - fl.width / 2) * 0; y = 1020 + row * 140
        img.paste(fl, (int(x), int(y)))
    tt = 0.08
    sc = 1 + 0.4 * (1 - ease((t - tt) / 0.2)) if t > tt else 0
    if sc:
        txt = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); dt = ImageDraw.Draw(txt)
        dt.text((W / 2, 130), "MAIOR QUE UM PAÍS?!", font=F("an", 120), fill=GOLDC, anchor="mm", stroke_width=10, stroke_fill=BLACK)
        txt = txt.resize((int(W * sc), int(260 * sc))).rotate(-4, expand=True)
        img.paste(txt, (int(W / 2 - txt.width / 2), int(1360 - txt.height / 2)), txt)
    WD.caption(img, 0, t, 1690)
    return img

def s_twist(t, Dd):
    img = bgimg(t)
    tsul = WD.time_of(11, "sul", 1.2) - 0.1; tse = WD.time_of(11, "sudeste", 2.2) - 0.1; tam = WD.time_of(11, "amazonas", 3.6) - 0.1
    fills = {}
    for s in SUL_SE[:3]:
        if t > tsul: fills[s] = BLUE
    for s in SUL_SE[3:]:
        if t > tse: fills[s] = BLUE
    if t > tam: fills["AM"] = GOLDC
    draw_map(img, fills, pulse="AM" if t > tam else None, pulse_a=0.6 + 0.4 * math.sin(t * 7))
    topbar(img, sum(b[3] for b in B) / BRASIL * 100, t)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((60, 1000, 1020, 1470), 34, fill=(8, 12, 24), outline=(70, 90, 130), width=3)
    d.text((W / 2, 1050), "QUEM É MAIOR?", font=F("an", 60), fill=WHITE, anchor="mm")
    mx = 1600000; L = 880
    u1 = ease((t - tsul) / 1.8)
    vs = SULSE_AREA * u1
    d.text((100, 1125), "SUL + SUDESTE (7 ESTADOS)", font=BE(46), fill=BLUE, anchor="lm")
    d.rounded_rectangle((100, 1150, 100 + max(20, L * vs / mx), 1220), 16, fill=BLUE)
    d.text((110 + L * vs / mx, 1185) if vs / mx < 0.7 else (90 + L * vs / mx, 1185), fmt(vs) + " km²", font=F("an", 46),
           fill=WHITE, anchor="lm" if vs / mx < 0.7 else "rm")
    if t > tam:
        u2 = ease((t - tam) / 1.0); va = 1558706.127 * u2
        d.text((100, 1285), "AMAZONAS (SOZINHO)", font=BE(46), fill=GOLDC, anchor="lm")
        d.rounded_rectangle((100, 1310, 100 + max(20, L * va / mx), 1380), 16, fill=GOLDC)
        d.text((90 + L * va / mx, 1345) if va / mx > 0.7 else (110 + L * va / mx, 1345), fmt(va) + " km²", font=F("an", 46),
               fill=(30, 20, 0) if va / mx > 0.7 else WHITE, anchor="rm" if va / mx > 0.7 else "lm")
        if u2 >= 1:
            d.text((W / 2, 1430), "+57 MIL km² A MAIS", font=BE(44), fill=GOLDC, anchor="mm")
    tw = WD.time_of(11, "maior", 4.8) - 0.1
    if t > tam + 1.1:
        stamp(img, t, max(tw, tam + 1.1), "SOZINHO", "AMAZONAS VENCE", "b01", cx=720, cy=860, ang=-8)
    WD.caption(img, 11, t, 1690)
    return img

def s_cta(t, Dd):
    img = bgimg(t)
    fills = {b[1]: GRN for b in B}
    draw_map(img, fills)
    d = ImageDraw.Draw(img)
    for b in B:
        cx, cy = CEN[b[1]]
        d.text((MX0 + cx, MY0 + cy), b[1], font=F("an", 34), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=(10, 40, 20))
    topbar(img, sum(b[3] for b in B) / BRASIL * 100, t)
    u = back(t / 0.4)
    d.text((W / 2, 1060), "SEU ESTADO ENTROU?", font=F("an", 100 * max(0.01, u)), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    ts = WD.time_of(12, "sim", 1.6) - 0.1
    for i, (txt, col) in enumerate([("SIM", GRN), ("NÃO", RED)]):
        a = ts + i * 0.25
        if t > a:
            s = back((t - a) / 0.3); cx = 300 + i * 480; w, h = 380 * s, 170 * s
            d.rounded_rectangle((cx - w / 2, 1240 - h / 2, cx + w / 2, 1240 + h / 2), 40, fill=col, outline=WHITE, width=6)
            d.text((cx, 1243), txt, font=F("an", 110 * s), fill=WHITE, anchor="mm")
    tr = WD.time_of(12, "rankeado", 4.5) - 0.3
    if t > tr:
        d.text((W / 2, 1420), "SEGUE O RANKEADO BR", font=BE(70), fill=GOLDC, anchor="mm")
    d.text((W / 2, 1870), "Áreas: IBGE (2025) · países: CIA World Factbook", font=IN(24), fill=(150, 165, 190), anchor="mm")
    WD.caption(img, 12, t, 1690)
    return img

def stills(durs):
    out = []
    for k in range(13):
        out.append((k, 0.0)); out.append((k, durs[k] * 0.6))
    out.append((0, 0.5)); out.append((11, durs[11] - 0.2))
    return out

if __name__ == "__main__":
    main(scene, D + "durs.json", 13, ("/home/claude/rk17/rev/st" if sys.argv[1]=="stills" else "/home/claude/rk17/sc"), stills)
