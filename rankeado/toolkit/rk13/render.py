import sys, json, math, random
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo CARTA NÁUTICA / DIÁRIO DE BORDO: papel de mapa antigo, rosa dos ventos girando,
# cartão-postal com fita, mapa-múndi real com navio navegando até a ilha, área em km² subindo
# e carimbo "do tamanho de <estado do Brasil>". Virada: projeção de Mercator x tamanho real.
D = "/home/claude/rk13/"
WD = Words(D)
AF = "/home/claude/videos-sylence/assets/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))

META = json.load(open(D + "fotos/meta.json"))
def cred(k):
    m = META[k]; l = m["license"]
    l = "domínio público" if "public" in l.lower() else l
    a = m["artist"] or "autor desconhecido"
    return f"Foto: {a} / Wikimedia Commons, {l}"

# rank, nome, país, área km², foto, fy, lat, lon, comparação, local da foto
B = [
 (10, "ELLESMERE", "CANADÁ", 196236, "p10", 0.5, 79.5, -78, "QUASE UM PARANÁ", "Sawtooth Range"),
 (9, "GRÃ-BRETANHA", "REINO UNIDO", 209331, "p09", 0.5, 54.0, -2.5, None, "Seven Sisters, Inglaterra"),
 (8, "ILHA VITÓRIA", "CANADÁ", 217291, "p08", 0.5, 71.0, -110, None, "Cambridge Bay"),
 (7, "HONSHU", "JAPÃO", 227960, "p07", 0.4, 36.5, 138.5, None, "Monte Fuji"),
 (6, "SUMATRA", "INDONÉSIA", 443066, "p06", 0.5, -0.5, 101.5, None, "Lago Toba"),
 (5, "BAFFIN", "CANADÁ", 507451, "p05", 0.5, 68.0, -70, "QUASE UMA BAHIA", "Fiorde Pangnirtung"),
 (4, "MADAGASCAR", "MADAGASCAR", 587295, "p04", 0.5, -19.0, 46.5, "= MINAS GERAIS", "Avenida dos Baobás"),
 (3, "BORNÉU", "INDONÉSIA · MALÁSIA · BRUNEI", 748168, "p03", 0.4, 0.8, 114, "3 PAÍSES", "Monte Kinabalu"),
 (2, "NOVA GUINÉ", "INDONÉSIA · PAPUA-NOVA GUINÉ", 785753, "p02", 0.5, -5.5, 141, "~1.000 LÍNGUAS", "Vale do Baliem"),
 (1, "GROENLÂNDIA", "DINAMARCA", 2130800, "p01", 0.5, 72.0, -40, "1/4 DO BRASIL", "Fiorde de Ilulissat"),
]
PAPER = (236, 222, 188); PAPER2 = (214, 194, 150); INK = (60, 42, 26); SEA = (32, 92, 140)
RED = (196, 38, 34); NAVY = (24, 44, 78)

_ph = {}
def photo(k, w, h, fy=0.5):
    key = (k, w, h, fy)
    if key not in _ph: _ph[key] = cover(Image.open(D + f"fotos/{k}.jpg").convert("RGB"), w, h, fy=fy)
    return _ph[key]

def rose(img, cx, cy, R, ang, col=INK, alpha=90):
    ov = Image.new("RGBA", (2 * R + 4, 2 * R + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); c = R + 2
    d.ellipse((c - R, c - R, c + R, c + R), outline=col + (alpha,), width=4)
    d.ellipse((c - R * 0.82, c - R * 0.82, c + R * 0.82, c + R * 0.82), outline=col + (alpha,), width=2)
    for i in range(16):
        a = ang + i * math.pi / 8; L = R * (0.95 if i % 4 == 0 else (0.6 if i % 2 == 0 else 0.4)); wd = R * (0.13 if i % 4 == 0 else 0.07)
        tip = (c + L * math.cos(a), c + L * math.sin(a))
        l1 = (c + wd * math.cos(a + math.pi / 2), c + wd * math.sin(a + math.pi / 2))
        l2 = (c + wd * math.cos(a - math.pi / 2), c + wd * math.sin(a - math.pi / 2))
        d.polygon([tip, l1, (c, c)], fill=col + (alpha,)); d.polygon([tip, l2, (c, c)], fill=col + (alpha // 2,))
    img.paste(ov, (int(cx - c), int(cy - c)), ov)

_bg = None
def bg(t, k):
    global _bg
    if _bg is None:
        img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)
        rnd = random.Random(5)
        for i in range(2600):
            x = rnd.uniform(0, W); y = rnd.uniform(0, H); r = rnd.uniform(1, 3)
            d.ellipse((x - r, y - r, x + r, y + r), fill=mixc(PAPER, PAPER2, rnd.uniform(0.2, 0.9)))
        for x in range(0, W, 120): d.line((x, 0, x, H), fill=(205, 186, 145), width=2)
        for y in range(0, H, 120): d.line((0, y, W, y), fill=(205, 186, 145), width=2)
        # vinheta queimada nas bordas
        vg = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(vg)
        dv.rectangle((50, 50, W - 50, H - 50), fill=255); vg = vg.filter(ImageFilter.GaussianBlur(70))
        img = Image.composite(img, Image.new("RGB", (W, H), (150, 112, 66)), vg)
        _bg = img
    img = _bg.copy()
    rose(img, W - 120, 1700, 150, t * 0.35 + k)
    return img

def pills(img, rank):
    d = ImageDraw.Draw(img); x0 = 70; w = (W - 140) / 10
    for i, r in enumerate(range(10, 0, -1)):
        x = x0 + i * w; on = r == rank; done = r > rank
        c = RED if on else (NAVY if done else PAPER2)
        d.rounded_rectangle((x + 4, 70, x + w - 4, 112), 14, fill=c, outline=INK, width=2)
        d.text((x + w / 2, 91), str(r), font=BE(34), fill=WHITE if (on or done) else INK, anchor="mm")

def fmt(v): return f"{int(round(v)):,}".replace(",", ".")

def postcard(img, k, fy, t, Dk, cx, cy, pw=900, ph=520, ang=-2.0, label=None):
    big = photo(k, pw + 100, ph + 70, fy)
    z = 1 + 0.07 * t / max(Dk, 0.1); cw, ch = int((pw + 100) / z), int((ph + 70) / z)
    cx0 = (pw + 100 - cw) // 2; cy0 = (ph + 70 - ch) // 2
    crop = big.crop((cx0, cy0, cx0 + cw, cy0 + ch)).resize((pw, ph))
    m = 22; card = Image.new("RGBA", (pw + 2 * m, ph + 2 * m + 46), (250, 246, 236, 255))
    card.paste(crop, (m, m)); dc = ImageDraw.Draw(card)
    dc.text((m + 4, ph + m + 26), cred(k), font=IN(20), fill=(70, 60, 50), anchor="lm")
    if label: dc.text((pw + m - 4, ph + m + 26), label, font=IN(20), fill=(70, 60, 50), anchor="rm")
    sh = Image.new("RGBA", (card.width + 60, card.height + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((30, 40, 30 + card.width, 40 + card.height), fill=(40, 25, 10, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    sh.paste(card, (30, 30), card)
    # fitas adesivas
    dt = ImageDraw.Draw(sh)
    for tx in (90, sh.width - 90):
        dt.polygon([(tx - 70, 18), (tx + 70, 8), (tx + 76, 52), (tx - 64, 62)], fill=(240, 230, 190, 190))
    sh = sh.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2)), sh)

MAPW, MAPH = 980, 494
_map = None
def worldmap():
    global _map
    if _map is None:
        m = Image.open(D + "fotos/map.jpg").convert("RGB").resize((MAPW, MAPH), Image.LANCZOS)
        m = ImageEnhance.Color(m).enhance(0.75)
        sep = Image.new("RGB", m.size, (200, 170, 120)); m = Image.blend(m, sep, 0.18)
        _map = m
    return _map
def LL(lat, lon, x0, y0): return (x0 + (lon + 180) / 360 * MAPW, y0 + (90 - lat) / 180 * MAPH)

def ship(d, x, y, s=1.0, ang=0):
    pts = [(-30, 0), (30, 0), (20, 14), (-22, 14)]
    d.polygon([(x + a * s, y + b * s) for a, b in pts], fill=INK)
    d.line((x, y, x, y - 46 * s), fill=INK, width=4)
    d.polygon([(x + 2, y - 44 * s), (x + 30 * s, y - 10 * s), (x + 2, y - 8 * s)], fill=(250, 246, 236), outline=INK)
    d.polygon([(x - 3, y - 40 * s), (x - 24 * s, y - 10 * s), (x - 3, y - 10 * s)], fill=(250, 246, 236), outline=INK)

def mappanel(img, idx, t, x0=50, y0=990):
    d = ImageDraw.Draw(img)
    d.rectangle((x0 - 12, y0 - 12, x0 + MAPW + 12, y0 + MAPH + 12), fill=INK)
    img.paste(worldmap(), (x0, y0)); d = ImageDraw.Draw(img)
    # ilhas já visitadas: X vermelho pequeno
    for j in range(idx):
        x, y = LL(B[j][6], B[j][7], x0, y0)
        d.line((x - 9, y - 9, x + 9, y + 9), fill=RED, width=5); d.line((x - 9, y + 9, x + 9, y - 9), fill=RED, width=5)
    r, nome, _, _, _, _, lat, lon, _, _ = B[idx]
    xe, ye = LL(lat, lon, x0, y0)
    if idx == 0: xs, ys = LL(-23, -46, x0, y0)   # parte do Brasil (São Paulo)
    else: xs, ys = LL(B[idx - 1][6], B[idx - 1][7], x0, y0)
    u = ease2((t - 0.15) / 1.2)
    # rota pontilhada até onde o navio chegou
    n = 40
    for i in range(n):
        f0 = i / n
        if f0 > u: break
        if i % 2 == 0:
            f1 = min(u, (i + 1) / n)
            d.line((lerp(xs, xe, f0), lerp(ys, ye, f0), lerp(xs, xe, f1), lerp(ys, ye, f1)), fill=RED, width=5)
    sx, sy = lerp(xs, xe, u), lerp(ys, ye, u) + 3 * math.sin(t * 6)
    if u < 1: ship(d, sx, sy, 0.8)
    else:
        pu = back((t - 1.35) / 0.3)
        if pu > 0:
            R = 26 * pu
            d.ellipse((xe - R * 2.2, ye - R * 2.2, xe + R * 2.2, ye + R * 2.2), outline=RED, width=5)
            d.line((xe - R, ye - R, xe + R, ye + R), fill=RED, width=9); d.line((xe - R, ye + R, xe + R, ye - R), fill=RED, width=9)
    # moldura com coordenadas
    lt = f"{abs(lat):.0f}°{'N' if lat >= 0 else 'S'}  {abs(lon):.0f}°{'L' if lon >= 0 else 'O'}"
    d.rounded_rectangle((x0 + 14, y0 + MAPH - 62, x0 + 290, y0 + MAPH - 12), 12, fill=(250, 246, 236), outline=INK, width=3)
    d.text((x0 + 152, y0 + MAPH - 37), lt, font=BE(40), fill=INK, anchor="mm")
    d.text((x0 + MAPW - 10, y0 + MAPH + 34), "Mapa: Strebe / Wikimedia Commons, CC BY-SA 3.0", font=IN(18), fill=INK, anchor="rm")

def stamp(img, text, cx, cy, sz, ang, col, u):
    if u <= 0: return
    f = F("an", sz); tw = int(ImageDraw.Draw(img).textlength(text, font=f)) + 60
    s = Image.new("RGBA", (tw, int(sz * 1.5)), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
    ds.rounded_rectangle((4, 4, tw - 4, s.height - 4), 18, outline=col + (255,), width=9, fill=(250, 246, 236, 225))
    ds.text((tw / 2, s.height / 2), text, font=f, fill=col, anchor="mm")
    sc = 1 + 1.2 * (1 - ease(u)); s = s.resize((max(1, int(s.width * sc)), max(1, int(s.height * sc))))
    s = s.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)

KEY = {1: "Paraná", 6: "Bahia", 7: "Minas", 8: "três", 9: "mil", 10: "quarto"}
def scene(k):
    durs = json.load(open(D + "durs.json")); Dk = durs[k]
    def fn(t, Dd):
        if k == 0: return intro(t, Dk)
        if k == 11: return twist(t, Dk)
        if k == 12: return outro(t, Dk)
        idx = k - 1
        r, nome, pais, area, foto, fy, lat, lon, comp, local = B[idx]
        img = bg(t, k); d = ImageDraw.Draw(img)
        pills(img, r)
        u = back(t / 0.3)
        d.text((70, 225), f"#{r}", font=F("an", int(150 * max(0.01, u))), fill=RED, anchor="lm")
        nx = 70 + int(-600 * (1 - ease((t - 0.1) / 0.3)))
        fsz = 116
        while d.textlength(nome, font=F("an", fsz)) > W - 330 and fsz > 60: fsz -= 6
        d.text((nx + 250, 215), nome, font=F("an", fsz), fill=INK, anchor="lm")
        psz = 50
        while d.textlength(pais, font=BE(psz)) > W - 330 and psz > 30: psz -= 4
        d.text((nx + 252, 305), pais, font=BE(psz), fill=NAVY, anchor="lm")
        ua = ease((t - 0.05) / 0.35)
        postcard(img, foto, fy, t, Dk, W / 2, int(640 + 80 * (1 - ua)), ang=-2 if r % 2 else 2, label=local)
        mappanel(img, idx, t)
        d = ImageDraw.Draw(img)
        # área subindo
        g = ease((t - 0.3) / max(0.8, Dk * 0.45))
        d.text((70, 1585), fmt(area * g), font=F("an", 104), fill=RED if g >= 0.999 else INK, anchor="lm")
        tw = d.textlength(fmt(area * g), font=F("an", 104))
        d.text((70 + tw + 18, 1600), "KM²", font=BE(64), fill=INK, anchor="lm")
        # barra relativa à Groenlândia
        d.rounded_rectangle((70, 1655, 760, 1685), 14, fill=PAPER2, outline=INK, width=3)
        d.rounded_rectangle((73, 1658, 73 + max(20, 684 * area / 2130800 * g), 1682), 12, fill=NAVY)
        if comp:
            ts = WD.time_of(k, KEY.get(k, ""), 1.7) - 0.05
            if t > ts: stamp(img, comp, 760, 1580, 62, 6, RED, (t - ts) / 0.25)
        if r == 1:
            tg = WD.time_of(k, "coberto", 6.0)
            if t > tg: stamp(img, "80% GELO", W / 2, 640, 110, -6, NAVY, (t - tg) / 0.25)
        WD.caption(img, k, t, 1795, size=86, col=WHITE, numcol=GOLD)
        if r == 1 and t < 0.3:
            img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.75 * (1 - t / 0.3))
        return img
    return fn

def merc_xy(lat, lon, w, h):
    y = math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
    return ((lon + 180) / 360 * w, h / 2 - y * w / (2 * math.pi))

def intro(t, Dk):
    img = bg(t, 0)
    mw = 1080; m = Image.open(D + "fotos/merc.jpg").convert("RGB")
    mh = int(m.height * mw / m.width); m = m.resize((mw, mh), Image.LANCZOS)
    z = 1 + 0.06 * t / Dk
    zm = m.resize((int(mw * z), int(mh * z))); ox = (zm.width - mw) // 2; oy = (zm.height - mh) // 2
    m = zm.crop((ox, oy, ox + mw, oy + mh))
    y0 = 330; img.paste(m, (0, y0)); d = ImageDraw.Draw(img)
    def P(lat, lon):
        x, y = merc_xy(lat, lon, mw, mh); return (W / 2 + (x - mw / 2) * z, y0 + mh / 2 + (y - mh / 2) * z)
    for i, (lat, lon, R, lab, tt) in enumerate([(73, -41, 165, "GROENLÂNDIA", 0.25), (3, 19, 205, "ÁFRICA", 0.6)]):
        u = back((t - tt) / 0.35)
        if u <= 0: continue
        x, y = P(lat, lon); RR = R * u
        d.ellipse((x - RR, y - RR, x + RR, y + RR), outline=RED, width=10)
        d.text((x, y), lab, font=F("an", 62), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=INK)
    if t > 1.0:
        d.text((W / 2, y0 + mh - 60), "= MESMO TAMANHO?", font=F("an", 70), fill=GOLD, anchor="mm", stroke_width=6, stroke_fill=INK)
    if t > 2.0:
        stamp(img, "O MAPA MENTE!", W / 2, 1450, 110, -6, RED, (t - 2.0) / 0.25)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 120, W, 300), fill=NAVY)
    d.text((W / 2, 170), "AS 10 MAIORES", font=F("an", 92), fill=WHITE, anchor="mm")
    d.text((W / 2, 255), "ILHAS DO MUNDO", font=F("an", 80), fill=GOLD, anchor="mm")
    d.text((W - 20, y0 + mh + 26), "Mapa (projeção de Mercator): Strebe / Wikimedia Commons, CC BY-SA 3.0", font=IN(18), fill=INK, anchor="rm")
    if t < 0.1: img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.3 * (1 - t / 0.1))
    WD.caption(img, 0, t, 1640, size=88)
    return img

ROWS = [4, 4, 3, 3]   # 14 Groenlândias formando a "África"
def twist(t, Dk):
    img = bg(t, 11); d = ImageDraw.Draw(img)
    u = back(t / 0.3)
    d.text((W / 2, 180), "TAMANHO REAL", font=F("an", int(118 * max(0.01, u))), fill=RED, anchor="mm")
    d.text((W / 2, 285), "ÁFRICA: 30,4 MILHÕES DE KM²  ·  GROENLÂNDIA: 2,2 MILHÕES", font=BE(44), fill=INK, anchor="mm")
    cs = 190; gap = 8; top = 420
    cells = []
    for ri, n in enumerate(ROWS):
        rw = n * cs + (n - 1) * gap; x0 = (W - rw) / 2 + (0 if ri < 2 else cs * 0.35 * (ri - 1))
        for c in range(n): cells.append((x0 + c * (cs + gap), top + ri * (cs + gap)))
    # contorno da "África"
    for (x, y) in cells:
        d.rectangle((x, y, x + cs, y + cs), fill=PAPER2, outline=INK, width=3)
        d.text((x + cs / 2, y + cs / 2), "?", font=F("an", 90), fill=(185, 160, 115), anchor="mm")
    d.text((W / 2, top + 4 * (cs + gap) + 50), "ÁFRICA", font=F("an", 80), fill=INK, anchor="mm")
    t0 = 0.5; step = (WD.time_of(11, "catorze", 2.4) + 0.15 - t0) / 13
    cnt = 0
    ph = photo("p01", cs, cs, 0.5)
    for i, (x, y) in enumerate(cells):
        ti = t0 + i * step; pu = back((t - ti) / 0.2)
        if pu <= 0: continue
        cnt = i + 1; s = max(1, int(cs * pu))
        im = ph.resize((s, s)); img.paste(im, (int(x + (cs - s) / 2), int(y + (cs - s) / 2)))
        d = ImageDraw.Draw(img)
        d.rectangle((x, y, x + cs, y + cs), outline=WHITE, width=4)
    d.text((W / 2, 1420), f"{cnt}×", font=F("an", 190), fill=RED if cnt == 14 else INK, anchor="mm")
    d.text((W / 2, 1545), "GROENLÂNDIAS", font=F("an", 70), fill=INK, anchor="mm")
    WD.caption(img, 11, t, 1720, size=84)
    return img

def outro(t, Dk):
    img = bg(t, 12); d = ImageDraw.Draw(img)
    u = max(0.01, back(t / 0.3))
    d.text((W / 2, 250), "VOCÊ ACHAVA QUE", font=F("an", int(92 * u)), fill=INK, anchor="mm")
    d.text((W / 2, 360), "ERAM DO MESMO TAMANHO?", font=F("an", int(80 * u)), fill=RED, anchor="mm")
    postcard(img, "p01", 0.5, t, Dk, W / 2, 720, pw=820, ph=440, ang=-2, label="Groenlândia")
    for i, (txt, x, col) in enumerate([("SIM", W / 2 - 230, NAVY), ("NÃO", W / 2 + 230, RED)]):
        pu = back((t - 0.6 - 0.25 * i) / 0.35)
        if pu <= 0: continue
        w2, h2 = 190 * pu, 90 * pu
        d.rounded_rectangle((x - w2, 1140 - h2, x + w2, 1140 + h2), 40, fill=col, outline=INK, width=5)
        d.text((x, 1140), txt, font=F("an", int(110 * pu)), fill=WHITE, anchor="mm")
    if t > 1.8:
        d.rounded_rectangle((W / 2 - 330, 1310, W / 2 + 330, 1420), 30, fill=GOLD, outline=INK, width=4)
        d.text((W / 2, 1365), "COMENTA AÍ", font=F("an", 80), fill=INK, anchor="mm")
    d.text((W / 2, H - 92), "Áreas: Wikipedia (List of islands by area) / Britannica · África: Britannica", font=IN(20), fill=INK, anchor="mm")
    d.text((W / 2, H - 60), "Trilha: \"Call to Adventure\" Kevin MacLeod (incompetech.com) CC BY 4.0", font=IN(20), fill=INK, anchor="mm")
    WD.caption(img, 12, t, 1620, size=86)
    return img

if __name__ == "__main__":
    import sys as _s
    if len(_s.argv) > 1 and _s.argv[1] == "stills":
        durs = json.load(open(D + "durs.json"))
        for k, t in [(0, 0.0), (0, 0.6), (0, 1.2), (0, 3.0), (1, 0.5), (1, 3.0), (4, 2.0), (7, 3.0), (9, 3.5), (10, 0.4), (10, 5.0), (11, 2.5), (11, 4.6), (12, 3.0)]:
            scene(k)(t, durs[k]).convert("RGB").save(f"{D}st_{k}_{t}.png")
    else:
        main(scene, D + "durs.json", 13, D + "sc", None)
