import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo VIGIA DE NAVIO + TITANÔMETRO: cada navio aparece numa vigia de latão (moldura com rebites) que
# abre como uma íris; linha do tempo 1858→2024 no topo com o navio avançando; ficha com tonelagem
# contando; embaixo o TITANÔMETRO: quantos Titanics cabem em cada navio (silhuetas enchendo).
D = "/home/claude/rk21/"
WD = Words(D, fix={"UM DEZ": "UM! DEZ"})
AF = "/home/claude/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json"))
BRASS = (196, 150, 70); BRASS_L = (240, 205, 120); BRASS_D = (110, 78, 30)
RED = (215, 35, 40); YEL = (255, 200, 40); NAVY = (8, 22, 44); CREAM = (246, 238, 220)
TIT = 46328
# rank, nome, ano, dono, GT, foto, carimbo (texto, palavra)
A = [
 (10, "GREAT EASTERN", 1858, "INGLATERRA", 18915, "a10", ("40+ ANOS NO TOPO", "quarenta")),
 (9, "LUSITANIA", 1907, "CUNARD", 31550, "a09", ("AFUNDADO EM 1915", "submarino")),
 (8, "TITANIC", 1912, "WHITE STAR LINE", 46328, "a08", ("AFUNDOU NA ESTREIA", "primeira")),
 (7, "NORMANDIE", 1935, "FRANÇA", 79280, "a07", ("DESTRUÍDO PELO FOGO", "incêndio")),
 (6, "QUEEN ELIZABETH", 1940, "CUNARD", 83673, "a06", ("56 ANOS DE RECORDE", "cinquenta")),
 (5, "CARNIVAL DESTINY", 1996, "CARNIVAL", 101353, "a05", ("1º COM +100 MIL", "cem")),
 (4, "VOYAGER OF THE SEAS", 1999, "ROYAL CARIBBEAN", 137276, "a04", ("PISTA DE GELO!", "patinação")),
 (3, "QUEEN MARY 2", 2003, "CUNARD", 148528, "a03", ("MAIOR TRANSATLÂNTICO", "transatlântico")),
 (2, "OASIS OF THE SEAS", 2009, "ROYAL CARIBBEAN", 225282, "a02", ("PARQUE COM ÁRVORES", "árvores")),
 (1, "ICON OF THE SEAS", 2024, "ROYAL CARIBBEAN", 248663, "a01", ("7.600 PASSAGEIROS", "passageiros")),
]
def fmt(v): return f"{int(round(v)):,}".replace(",", ".")

# ---------- fotos ----------
_pc = {}
def photo(fk, w, h):
    k = (fk, w, h)
    if k not in _pc:
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        bg = cover(im, w, h).filter(ImageFilter.GaussianBlur(28)); bg = ImageEnhance.Brightness(bg).enhance(0.55)
        s = min(w / im.width, h / im.height) * 0.98
        fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); _pc[k] = bg
    return _pc[k]
def cred(fk):
    m = META[fk]; a = (m.get("artist") or "autor desconhecido").replace("\n", " ")
    return f"Foto: {a[:40]} ({m.get('license') or ''}) · Wikimedia Commons"

# ---------- fundo: oceano à noite ----------
_bg = None
def bgimg(t=0.0):
    global _bg
    if _bg is None:
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            u = y / H; d.line((0, y, W, y), fill=mixc((14, 40, 74), (3, 10, 22), u))
        _bg = im
    img = _bg.copy(); d = ImageDraw.Draw(img)
    for j in range(9):   # ondas finas animadas
        y0 = 1180 + j * 80
        pts = [(x, y0 + 7 * math.sin(x / 70 + t * 1.6 + j)) for x in range(0, W + 20, 20)]
        d.line(pts, fill=(30, 70, 110), width=2)
    return img

def header(img):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 150), fill=NAVY)
    d.rectangle((0, 150, W, 158), fill=BRASS)
    d.text((W / 2, 58), "JÁ FOI O MAIOR NAVIO DO MUNDO", font=F("an", 66), fill=CREAM, anchor="mm")
    d.text((W / 2, 118), "TAMANHO EM ARQUEAÇÃO BRUTA (GT)", font=BE(40), fill=BRASS_L, anchor="mm")

# ---------- linha do tempo ----------
Y0, Y1 = 1858, 2024
TLX0, TLX1, TLY = 90, 990, 222
def tx(y): return TLX0 + (TLX1 - TLX0) * (y - Y0) / (Y1 - Y0)
def timeline(img, t, year, prev, t0=0.0):
    d = ImageDraw.Draw(img)
    d.line((TLX0, TLY, TLX1, TLY), fill=(70, 100, 140), width=6)
    for y in (1858, 1900, 1950, 2000, 2024):
        x = tx(y); d.line((x, TLY - 12, x, TLY + 12), fill=(110, 140, 180), width=3)
        d.text((x, TLY + 34), str(y), font=BE(30), fill=(150, 175, 210), anchor="mm")
    u = ease2((t - t0) / 0.7)
    yy = prev + (year - prev) * u
    x = tx(yy); d.line((TLX0, TLY, x, TLY), fill=BRASS_L, width=6)
    # naviozinho
    d.polygon([(x - 26, TLY - 14), (x + 26, TLY - 14), (x + 18, TLY), (x - 18, TLY)], fill=CREAM)
    d.rectangle((x - 8, TLY - 28, x + 4, TLY - 14), fill=RED)
    d.text((x, TLY - 52), str(int(round(yy))), font=F("an", 40), fill=YEL, anchor="mm", stroke_width=4, stroke_fill=BLACK)

# ---------- vigia (moldura de latão) ----------
PX, PY, PW, PH = 70, 320, 940, 600
def porthole(img, t, fk, t0=0.0, iris=True):
    d = ImageDraw.Draw(img)
    shadow(img, (PX - 34, PY - 34, PX + PW + 34, PY + PH + 34), r=70, blur=26, alpha=200)
    d.rounded_rectangle((PX - 34, PY - 34, PX + PW + 34, PY + PH + 34), 70, fill=BRASS_D)
    d.rounded_rectangle((PX - 28, PY - 28, PX + PW + 28, PY + PH + 28), 66, fill=BRASS)
    d.rounded_rectangle((PX - 28, PY - 28, PX + PW + 28, PY + PH - 260), 66, fill=mixc(BRASS, BRASS_L, 0.35))
    d.rounded_rectangle((PX - 8, PY - 8, PX + PW + 8, PY + PH + 8), 54, fill=BRASS_D)
    # rebites
    for i in range(14):
        a = 2 * math.pi * i / 14
        rx = PX + PW / 2 + (PW / 2 + 18) * math.cos(a) / max(abs(math.cos(a)), abs(math.sin(a)) * PW / PH) if False else None
    for xx in [PX + PW * i / 6 for i in range(7)]:
        for yy in (PY - 18, PY + PH + 18):
            d.ellipse((xx - 7, yy - 7, xx + 7, yy + 7), fill=BRASS_L, outline=BRASS_D, width=2)
    for yy in [PY + PH * i / 4 for i in range(1, 4)]:
        for xx in (PX - 18, PX + PW + 18):
            d.ellipse((xx - 7, yy - 7, xx + 7, yy + 7), fill=BRASS_L, outline=BRASS_D, width=2)
    ph = photo(fk, PW, PH)
    s = 1 + 0.06 * min(1, max(0, t - t0) / 5)
    z = ph.resize((int(PW * s), int(PH * s))); ox, oy = (z.width - PW) // 2, (z.height - PH) // 2; ph = z.crop((ox, oy, ox + PW, oy + PH))
    glass = Image.new("RGB", (PW, PH), (20, 44, 70))
    u = ease((t - t0) / 0.55) if iris else 1
    m = Image.new("L", (PW, PH), 0); dm = ImageDraw.Draw(m)
    r = u * math.hypot(PW, PH) / 2
    dm.ellipse((PW / 2 - r, PH / 2 - r, PW / 2 + r, PH / 2 + r), fill=255)
    comp = Image.composite(ph, glass, m)
    img.paste(comp, (PX, PY), rounded_mask(PW, PH, 48))
    # reflexo do vidro
    hl = Image.new("L", (PW, PH), 0); dh = ImageDraw.Draw(hl)
    dh.polygon([(40, 0), (180, 0), (40, 200), (0, 260), (0, 60)], fill=38)
    img.paste((255, 255, 255), (PX, PY), Image.composite(hl, Image.new("L", (PW, PH), 0), rounded_mask(PW, PH, 48)))
    if t > t0 + 0.4 and fk in META:
        d.text((W / 2, PY + PH + 58), cred(fk), font=IN(19), fill=(150, 170, 200), anchor="mm")

# ---------- ficha ----------
TY = 1000
def tag(img, t, rank, name, owner, year, val, t0, tn, gold=False):
    d = ImageDraw.Draw(img); u = ease((t - t0) / 0.3)
    if u <= 0: return
    y = TY + (1 - u) * 40
    bgc = (250, 210, 70) if gold else CREAM
    shadow(img, (40, y, W - 40, y + 190), r=18, blur=18, alpha=170)
    d.rounded_rectangle((40, y, W - 40, y + 190), 18, fill=bgc)
    d.rounded_rectangle((40, y, 230, y + 190), 18, fill=NAVY)
    d.rectangle((200, y, 230, y + 190), fill=NAVY)
    s = back((t - t0 - 0.05) / 0.3)
    if s > 0.05:
        d.text((135, y + 88), f"{rank}º" if rank else "?", font=F("an", 120 * s), fill=YEL, anchor="mm")
        d.text((135, y + 162), "LUGAR", font=BE(30 * s), fill=(200, 200, 210), anchor="mm")
    f = F("an", 64)
    while d.textlength(name, font=f) > 760: f = F("an", f.size - 4)
    d.text((260, y + 58), name, font=f, fill=(16, 18, 26), anchor="lm")
    d.text((262, y + 128), f"{year} · {owner}", font=BE(42), fill=(80, 74, 66), anchor="lm")
    if t >= tn:
        uc = ease((t - tn) / 0.9)
        d.text((W - 70, y + 170), fmt(val * uc) + " GT", font=F("an", 78), fill=(16, 18, 26), anchor="rs")

# ---------- titanômetro ----------
MY = 1300
SW, SH = 150, 74       # cada Titanic
def titanic_sil(w, h, col):
    im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im)
    hy = h * 0.58
    d.polygon([(0, hy), (w, hy), (w * 0.93, h), (w * 0.06, h)], fill=255)          # casco
    d.rectangle((w * 0.12, h * 0.42, w * 0.86, hy), fill=255)                        # superestrutura
    for i in range(4):                                                               # 4 chaminés
        x = w * (0.24 + 0.15 * i); d.polygon([(x, h * 0.42), (x + w * 0.07, h * 0.42), (x + w * 0.085, h * 0.08), (x + w * 0.015, h * 0.08)], fill=255)
    d.line((w * 0.06, h * 0.0, w * 0.06, hy), fill=255, width=3); d.line((w * 0.95, h * 0.05, w * 0.95, hy), fill=255, width=3)
    return im
_ts = None
def meter(img, t, val, t0, dur=1.3, gold=False, label=True, nslots=6):
    global _ts
    if _ts is None: _ts = titanic_sil(SW, SH, 255)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((40, MY - 70, W - 40, MY + 250), 22, fill=(6, 16, 32), outline=(50, 80, 120), width=3)
    d.text((W / 2, MY - 32), "TITANÔMETRO: QUANTOS TITANICS CABEM?", font=BE(44), fill=BRASS_L, anchor="mm")
    n = val / TIT; u = ease2((t - t0) / dur) if t >= t0 else 0
    cur = n * u
    gap = (W - 120 - nslots * SW) / (nslots - 1)
    for i in range(nslots):
        x = int(60 + i * (SW + gap)); y = int(MY + 40)
        img.paste((40, 60, 90), (x, y), _ts)
        f = max(0.0, min(1.0, cur - i))
        if f > 0:
            m = _ts.copy(); ImageDraw.Draw(m).rectangle((int(SW * f), 0, SW, SH), fill=0)
            img.paste((255, 205, 50) if gold else CREAM, (x, y), m)
    if label and t >= t0:
        txt = f"= {cur:.2f}".replace(".", ",") + (" TITANIC" if cur < 1.995 else " TITANICS")
        d.text((W / 2, MY + 175), txt, font=F("an", 64), fill=YEL if gold else WHITE, anchor="mm", stroke_width=5, stroke_fill=BLACK)

def stamp(img, t, t0, txt, cx=540, cy=560, ang=-8, col=RED, sz=72):
    if t < t0: return
    u = (t - t0) / 0.22; s = 1 + 1.2 * (1 - ease(u)); a = min(1, u * 2)
    f = F("an", sz); w = int(ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength(txt, font=f)) + 60
    st = Image.new("RGBA", (w, sz + 50), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((4, 4, w - 4, sz + 46), 14, outline=col + (255,), width=7, fill=(255, 255, 255, 232))
    ds.text((w / 2, (sz + 50) / 2 + 2), txt, font=f, fill=col + (255,), anchor="mm")
    st = st.rotate(ang, expand=True, resample=Image.BICUBIC)
    st = st.resize((max(1, int(st.width * s)), max(1, int(st.height * s))), Image.BICUBIC)
    al = st.split()[3].point(lambda p: int(p * a)); img.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), al)

CAPY = 1790
def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    a = A[k - 1]; rank = a[0]
    prev = A[k - 2][2] if k > 1 else Y0
    def fn(t, Dd):
        img = bgimg(t); header(img)
        timeline(img, t, a[2], prev, 0.0)
        porthole(img, t, a[5], 0.08)
        tn = 0.9 if rank == 5 else max(0.8, WD.first_num(k, 1.2) - 0.1)
        tag(img, t, rank, a[1], a[3], a[2], a[4], 0.25, tn, gold=(rank == 1))
        meter(img, t, a[4], tn, gold=(rank == 1))
        if a[6]:
            txt, key = a[6]
            stamp(img, t, WD.time_of(k, key, Dd - 1.4) - 0.05, txt, cy=820, sz=62 if len(txt) > 15 else 72)
        if rank == 1:
            stamp(img, t, max(0.9, WD.time_of(k, "primeiro", 0.5) + 0.3), "Nº 1 DO MUNDO", cy=420, ang=-4, col=(200, 140, 0), sz=70)
        WD.caption(img, k, t, CAPY)
        return img
    return fn

def s_hook(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    timeline(img, t, 1912, 1912)
    porthole(img, t, "a08", -1, iris=False)
    tag(img, t, 0, "TITANIC", "O MAIOR DO MUNDO EM 1912", 1912, TIT, -0.3, 99) if False else None
    shadow(img, (40, TY, W - 40, TY + 190), r=18, blur=18, alpha=170)
    d.rounded_rectangle((40, TY, W - 40, TY + 190), 18, fill=CREAM)
    d.text((W / 2, TY + 62), "TITANIC · 1912", font=F("an", 70), fill=(16, 18, 26), anchor="mm")
    d.text((W / 2, TY + 138), "O MAIOR NAVIO DO MUNDO", font=BE(54), fill=(120, 30, 30), anchor="mm")
    tq = WD.time_of(0, "quinto", 2.4) - 0.1
    meter(img, t, TIT, -1, dur=0.5)
    if t > tq:
        stamp(img, t, tq, "HOJE: NEM 1/5 DO Nº 1", cy=830, sz=74)
        # '?' nos slots vazios
        gap = (W - 120 - 6 * SW) / 5
        for i in range(1, 6):
            s = back((t - tq - 0.08 * i) / 0.3)
            if s > 0.05: d.text((60 + i * (SW + gap) + SW / 2, MY + 77), "?", font=F("an", 90 * s), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=BLACK)
    WD.caption(img, 0, t, CAPY)
    return img

def s_twist(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    timeline(img, t, 2024, 2024)
    porthole(img, t, "a01", -1, iris=False)
    ts = WD.time_of(11, "sozinho", 2.6) - 0.1
    shadow(img, (40, TY, W - 40, TY + 190), r=18, blur=18, alpha=170)
    d.rounded_rectangle((40, TY, W - 40, TY + 190), 18, fill=(250, 210, 70))
    d.text((W / 2, TY + 62), "ICON OF THE SEAS", font=F("an", 70), fill=(16, 18, 26), anchor="mm")
    d.text((W / 2, TY + 140), "248.663 GT  ÷  46.328 GT DO TITANIC", font=BE(52), fill=(60, 50, 30), anchor="mm")
    meter(img, t, 248663, 0.15, dur=1.6, gold=True)
    stamp(img, t, WD.time_of(11, "cinco", 0.6) + 0.15, "CABEM 5 TITANICS!", cy=830, ang=-5, sz=80)
    if t > ts:   # irmãos
        s = back((t - ts) / 0.35); w, h = int(900 * s), int(330 * s)
        if w > 30:
            x0, y0 = int(W / 2 - w / 2), int(PY + 20)
            shadow(img, (x0, y0, x0 + w, y0 + h), r=26)
            d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 26, fill=NAVY, outline=BRASS_L, width=5)
            pw, ph_ = int(w * 0.5), int(h * 0.8)
            p = photo("b01", pw, ph_); img.paste(p, (x0 + int(h * 0.1), y0 + int(h * 0.1)), rounded_mask(pw, ph_, 16))
            tx0 = x0 + int(h * 0.1) + pw + 20; cxx = (tx0 + x0 + w) / 2
            d.text((cxx, y0 + h * 0.22), "IRMÃOS GÊMEOS", font=BE(46 * s), fill=BRASS_L, anchor="mm")
            d.text((cxx, y0 + h * 0.46), "STAR (2025)", font=F("an", 50 * s), fill=CREAM, anchor="mm")
            d.text((cxx, y0 + h * 0.68), "LEGEND (2026)", font=F("an", 50 * s), fill=CREAM, anchor="mm")
            d.text((cxx, y0 + h * 0.88), "MESMO TAMANHO", font=BE(38 * s), fill=YEL, anchor="mm")
    WD.caption(img, 11, t, CAPY)
    return img

def s_cta(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    u = back(t / 0.4)
    d.text((W / 2, 260), "EM QUAL VOCÊ EMBARCAVA?", font=F("an", 80 * max(0.01, u)), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    for i, (txt, fk, key, t_def) in enumerate([("TITANIC · 1912", "a08", "titanic", 0.1), ("ICON · 2024", "a01", "icon", 0.6)]):
        a0 = WD.time_of(12, key, t_def) - 0.1
        if t > a0:
            s = back((t - a0) / 0.3); cy = 590 + i * 560; w, h = int(940 * s), int(480 * s)
            if w < 20: continue
            x0, y0 = int(W / 2 - w / 2), int(cy - h / 2)
            shadow(img, (x0, y0, x0 + w, y0 + h), r=30)
            d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 30, fill=BRASS)
            ph = photo(fk, w - 24, int(h * 0.78))
            img.paste(ph, (x0 + 12, y0 + 12), rounded_mask(ph.width, ph.height, 22))
            d.text((W / 2, y0 + h * 0.895), txt, font=F("an", 64 * s), fill=(16, 18, 26), anchor="mm")
    if t > WD.time_of(12, "icon", 0.6) + 0.2:
        d.text((W / 2, 870), "OU", font=F("an", 100), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=BLACK)
    tc = WD.time_of(12, "comenta", 2.2) - 0.1
    if t > tc: d.text((W / 2, 1480), "COMENTA AÍ", font=F("an", 100), fill=YEL, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    tr = WD.time_of(12, "rankeado", 3.0) - 0.3
    if t > tr: d.text((W / 2, 1600), "SEGUE O RANKEADO BR", font=BE(72), fill=WHITE, anchor="mm")
    d.text((W / 2, 1890), "Dados: Wikipedia (Timeline of largest passenger ships), Cruise Critic, Cruise Hive · fotos: Wikimedia Commons", font=IN(19), fill=(150, 160, 185), anchor="mm")
    WD.caption(img, 12, t, CAPY)
    return img

def stills(durs):
    out = []
    for k in range(13):
        out.append((k, 0.0)); out.append((k, durs[k] * 0.7))
    out += [(0, 0.5), (0, 1.0), (1, 0.4), (10, durs[10] - 0.3), (11, durs[11] - 0.3), (12, durs[12] - 0.2)]
    return out

if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
