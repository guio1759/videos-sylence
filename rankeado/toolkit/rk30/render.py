import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *

# Estilo SELO DOS CORREIOS + MÁQUINA DO TEMPO: envelope antigo "via aérea" verde-amarelo, cada capital é um SELO
# picotado com a foto real; o CARIMBO POSTAL bate com o ano na palavra falada; embaixo, odômetro de 4 rodas
# volta de 2026 até o ano de fundação + IDADE contando + linha do tempo 1500→2026. Nº 1 = selo DOURADO.
D = "/home/claude/rk30/"
WD = Words(D)
def BE(sz): return ImageFont.truetype(FD + "BebasNeue-Regular.ttf", max(8, int(sz)))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json"))
PAPER = (236, 224, 198); PAPER2 = (222, 206, 174); INK = (34, 40, 70); INK2 = (60, 66, 96)
GRN = (0, 132, 61); YEL = (255, 204, 0); RED = (200, 30, 40); BLUE = (20, 50, 130)
GOLDC = (226, 176, 40); GOLD2 = (160, 112, 14)
PMK = (30, 60, 150)          # tinta do carimbo
CNT = 1.0
NOW = 2026
# rank, cidade, UF, ano, foto, legenda, palavra, carimbo
A = [
 (10, "MANAUS", "AM", 1669, "manaus", "Teatro Amazonas", "forte", "NASCEU DE UM FORTE"),
 (9, "BELÉM", "PA", 1616, "belem", "Casa das Onze Janelas", "presépio", "FORTE DO PRESÉPIO"),
 (8, "SÃO LUÍS", "MA", 1612, "saoluis", "Centro Histórico", "franceses", "FUNDADA POR FRANCESES"),
 (7, "NATAL", "RN", 1599, "natal", "Forte dos Reis Magos", "vinte", "NASCEU NO DIA 25/12!"),
 (6, "JOÃO PESSOA", "PB", 1585, "joaopessoa", "Estação Cabo Branco", "sol", "O SOL NASCE AQUI 1º"),
 (5, "RIO DE JANEIRO", "RJ", 1565, "rio", "Pão de Açúcar", "duzentos", "CAPITAL DO PAÍS 197 ANOS"),
 (4, "SÃO PAULO", "SP", 1554, "saopaulo", "Ponte Estaiada", "jesuítas", "COLÉGIO DE JESUÍTAS"),
 (3, "VITÓRIA", "ES", 1551, "vitoria", "Terceira Ponte", "batalha", "NOME DE BATALHA"),
 (2, "SALVADOR", "BA", 1549, "salvador", "Elevador Lacerda", "primeira", "1ª CAPITAL DO BRASIL"),
 (1, "RECIFE", "PE", 1537, "recife", "Recife Antigo", "doze", "12 ANOS ANTES DE SALVADOR"),
]
def cred(fk):
    m = META.get(fk, {})
    if not m and not os.path.exists(D + f"fotos/{fk}.jpg"): return "ilustração"
    if m.get("src") == "Pixabay": return "foto: Pixabay"
    if m.get("src") == "ilustra": return "ilustração"
    return f"foto: {m.get('artist','')} · {m.get('license','')}"

# ---------- fundo: envelope antigo ----------
_bg = None
def bgbase():
    global _bg
    if _bg is None:
        r = random.Random(3)
        img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)
        for y in range(0, H, 4): d.rectangle((0, y, W, y + 4), fill=mixc(PAPER, PAPER2, 0.5 + 0.5 * math.sin(y / 170)))
        n = Image.effect_noise((W // 2, H // 2), 26).resize((W, H)).convert("L")
        img = Image.composite(img, ImageEnhance.Brightness(img).enhance(0.9), n.point(lambda v: 255 if v > 118 else 160))
        d = ImageDraw.Draw(img)
        # carimbos apagados no fundo
        for i in range(9):
            cx, cy, rr = r.randint(60, 1020), r.randint(250, 1880), r.randint(70, 120)
            col = mixc(PAPER, PMK, 0.12)
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=col, width=5)
            d.ellipse((cx - rr + 16, cy - rr + 16, cx + rr - 16, cy + rr - 16), outline=col, width=3)
            for j in range(5): d.arc((cx + rr - 10 + j * 0, cy - 40 + j * 18, cx + rr + 260, cy - 10 + j * 18), 190, 350, fill=col, width=4)
        # faixa "via aérea" verde-amarela nas bordas
        for edge in (0, H - 26):
            for x in range(-60, W + 60, 60):
                d.polygon([(x, edge), (x + 30, edge), (x + 56, edge + 26), (x + 26, edge + 26)], fill=GRN if (x // 60) % 2 else YEL)
        for edge in (0, W - 18):
            for y in range(0, H, 60):
                d.polygon([(edge, y), (edge + 18, y + 26), (edge + 18, y + 56), (edge, y + 30)], fill=GRN if (y // 60) % 2 else YEL)
        _bg = img
    return _bg

def header(img, done):
    d = ImageDraw.Draw(img)
    d.text((W / 2, 78), "AS CAPITAIS MAIS ANTIGAS", font=F("an", 74), fill=INK, anchor="mm")
    d.text((W / 2, 140), "DO BRASIL · PELO ANO DE FUNDAÇÃO", font=BE(44), fill=RED, anchor="mm")
    for i in range(10):
        rk = 10 - i; x = 64 + i * 96; on = rk in done; y = 176
        fill = (GOLDC if rk == 1 else (255, 255, 255)) if on else (210, 196, 166)
        d.rectangle((x, y, x + 80, y + 54), fill=fill)
        for px in range(x + 4, x + 80, 10):
            d.ellipse((px - 3, y - 3, px + 3, y + 3), fill=PAPER2); d.ellipse((px - 3, y + 51, px + 3, y + 57), fill=PAPER2)
        d.text((x + 40, y + 28), f"{rk}º", font=BE(36), fill=(INK if on else (160, 146, 120)), anchor="mm")

# ---------- selo ----------
SX0, SY0, SX1, SY1 = 110, 300, 970, 960
SW, SH = SX1 - SX0, SY1 - SY0
PH = (40, 40, SW - 40, SH - 120)   # área da foto dentro do selo
_pc = {}
def photo(fk, w, h):
    k = (fk, w, h)
    if k not in _pc:
        p = D + f"fotos/{fk}.jpg"
        if os.path.exists(p):
            im = Image.open(p).convert("RGB")
            fy = {"recife": 0.55, "vitoria": 0.45}.get(fk, 0.5)
            im = cover(im, w, h, 0.5, fy)
        else:
            im = ilustra(fk, w, h)
        _pc[k] = ImageEnhance.Color(im).enhance(1.08)
    return _pc[k]

def ilustra(fk, w, h):
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h): d.line((0, y, w, y), fill=mixc((120, 190, 230), (250, 220, 170), y / h))
    if fk == "natal":   # forte em estrela na boca do rio
        for y in range(int(h * 0.62), h): d.line((0, y, w, y), fill=mixc((40, 120, 170), (20, 70, 120), (y - h * 0.62) / (h * 0.38)))
        cx, cy = w * 0.5, h * 0.66
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5; rr = 230 if i % 2 == 0 else 150
            pts.append((cx + rr * math.cos(a), cy + rr * 0.35 * math.sin(a)))
        d.polygon([(x, y + 40) for x, y in pts], fill=(150, 130, 100)); d.polygon(pts, fill=(222, 206, 170))
        d.rectangle((cx - 60, cy - 70, cx + 60, cy - 10), fill=(240, 232, 210)); d.polygon([(cx - 70, cy - 70), (cx, cy - 110), (cx + 70, cy - 70)], fill=(200, 80, 60))
        d.line((cx, cy - 110, cx, cy - 170), fill=(60, 60, 60), width=4); d.rectangle((cx, cy - 170, cx + 50, cy - 140), fill=GRN)
    else:               # sobrados com azulejos
        bw = w // 4
        cols = [(40, 90, 170), (230, 200, 90), (200, 80, 70), (60, 150, 120)]
        for i in range(4):
            x = i * bw; top = int(h * 0.18) + (i % 2) * 30
            d.rectangle((x + 4, top, x + bw - 4, h), fill=(245, 240, 228))
            for yy in range(top + 10, h, 24):
                for xx in range(x + 10, x + bw - 10, 24):
                    d.rectangle((xx, yy, xx + 20, yy + 20), fill=cols[i]); d.ellipse((xx + 6, yy + 6, xx + 14, yy + 14), fill=(245, 240, 228))
            for j in range(2):
                for wy in range(2):
                    wx = x + 30 + j * (bw - 90); wy0 = top + 40 + wy * 140
                    d.rectangle((wx, wy0, wx + 50, wy0 + 90), fill=(90, 50, 30))
            d.rectangle((x, top - 14, x + bw, top), fill=(200, 120, 80))
        d.rectangle((0, h - 40, w, h), fill=(120, 110, 100))
    dd = ImageDraw.Draw(im)
    if w > 300: dd.rounded_rectangle((16, 16, 230, 60), 10, fill=(0, 0, 0)); dd.text((123, 38), "ILUSTRAÇÃO", font=BE(34), fill=WHITE, anchor="mm")
    return im
    dd.rounded_rectangle((w - 230, 16, w - 16, 60), 10, fill=(0, 0, 0)); dd.text((w - 123, 38), "ILUSTRAÇÃO", font=BE(34), fill=WHITE, anchor="mm")
    return im

def stamp_img(fk, rank, name, gold=False, xmark=0.0, label=None):
    s = Image.new("RGBA", (SW, SH), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    frame = (250, 244, 228) if not gold else (250, 222, 120)
    d.rectangle((0, 0, SW, SH), fill=frame + (255,))
    # picote
    for x in range(0, SW + 1, 30):
        d.ellipse((x - 11, -11, x + 11, 11), fill=(0, 0, 0, 0)); d.ellipse((x - 11, SH - 11, x + 11, SH + 11), fill=(0, 0, 0, 0))
    for y in range(0, SH + 1, 30):
        d.ellipse((-11, y - 11, 11, y + 11), fill=(0, 0, 0, 0)); d.ellipse((SW - 11, y - 11, SW + 11, y + 11), fill=(0, 0, 0, 0))
    x0, y0, x1, y1 = PH
    d.rectangle((x0 - 6, y0 - 6, x1 + 6, y1 + 6), fill=(GOLD2 if gold else INK) + (255,))
    if fk:
        ph = photo(fk, x1 - x0, y1 - y0).copy()
        if xmark > 0:
            dp = ImageDraw.Draw(ph); u = ease(xmark); L = 230 * u; cx, cy = ph.width / 2, ph.height / 2
            dp.line((cx - L, cy - L, cx + L, cy + L), fill=RED, width=38); dp.line((cx - L, cy + L, cx + L, cy - L), fill=RED, width=38)
        s.paste(ph, (x0, y0))
        d.rectangle((x0, y1 - 34, x1, y1), fill=(0, 0, 0, 200))
        d.text((x0 + 12, y1 - 17), ((label or "") + "  ·  " + cred(fk)).upper(), font=IN(20), fill=(235, 235, 235), anchor="lm")
    else:
        d.rectangle((x0, y0, x1, y1), fill=(40, 40, 48, 255))
        d.text(((x0 + x1) / 2, (y0 + y1) / 2), "?", font=F("an", 300), fill=YEL, anchor="mm", stroke_width=8, stroke_fill=INK)
    # faixa inferior do selo: BRASIL · CORREIO + valor
    yb = y1 + 18
    d.text((x0, yb + 40), "BRASIL", font=F("an", 64), fill=GRN, anchor="lm")
    d.text((x0 + 230, yb + 46), name, font=BE(56 if len(name) < 13 else 46), fill=INK, anchor="lm")
    d.text((x1, yb + 40), (f"{rank}º" if isinstance(rank, int) else rank) if rank else "?", font=F("an", 80), fill=(RED if not gold else GOLD2), anchor="rm")
    return s

def place_stamp(img, t, t_in, st, ang0=-14):
    u = (t - t_in) / 0.45
    if u < 0: return
    e = back(u); ang = ang0 * (1 - ease(u)) + 1.5
    dx = int(900 * (1 - ease(u)))
    sc = 1.0 + 0.25 * (1 - ease(u))
    shadow(img, (SX0 + dx + 10, SY0 + 10, SX1 + dx + 10, SY1 + 10), r=4, blur=18, alpha=120, off=(0, 0))
    s = st.rotate(ang, expand=True, resample=Image.BICUBIC)
    if sc != 1: s = s.resize((int(s.width * sc), int(s.height * sc)), Image.BICUBIC)
    cx, cy = (SX0 + SX1) / 2 + dx, (SY0 + SY1) / 2
    img.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)

# ---------- carimbo postal ----------
_pm = {}
def postmark(city, year, col=PMK, top="CORREIO DO BRASIL"):
    k = (city, year, col, top)
    if k in _pm: return _pm[k]
    R = 150; L = Image.new("RGBA", (R * 2 + 360, R * 2 + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    c = col + (230,); cx, cy = R + 10, R + 10
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=c, width=9); d.ellipse((cx - R + 22, cy - R + 22, cx + R - 22, cy + R - 22), outline=c, width=4)
    f = BE(40)
    txt = city
    for i, ch in enumerate(txt):   # cidade em arco
        a = math.radians(-160 + i * (140 / max(1, len(txt) - 1)))
        x = cx + (R - 46) * math.cos(a); y = cy + (R - 46) * math.sin(a)
        ch_im = Image.new("RGBA", (50, 50), (0, 0, 0, 0)); ImageDraw.Draw(ch_im).text((25, 25), ch, font=f, fill=c, anchor="mm")
        ch_im = ch_im.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC); L.paste(ch_im, (int(x - 25), int(y - 25)), ch_im)
    d.text((cx, cy + 8), str(year), font=F("an", 96), fill=c, anchor="mm")
    d.text((cx, cy + 92), "FUNDAÇÃO", font=BE(30), fill=c, anchor="mm")
    for j in range(5):   # ondas
        y = cy - 70 + j * 34
        pts = [(cx + R + 10 + x, y + 10 * math.sin(x / 26)) for x in range(0, 340, 6)]
        d.line(pts, fill=c, width=6)
    # textura de tinta falhada
    n = Image.effect_noise(L.size, 90).convert("L").point(lambda v: 255 if v > 95 else 0)
    a = ImageChops.multiply(L.split()[3], n); L.putalpha(a)
    _pm[k] = L; return L
def slam(img, t, t0, city, year, cx=760, cy=420, ang=-12, col=PMK):
    if t < t0: return
    u = (t - t0) / 0.16; s = 1 + 0.9 * (1 - ease(u)) if u < 1 else 1
    L = postmark(city, year, col).rotate(ang, expand=True, resample=Image.BICUBIC)
    if s != 1: L = L.resize((int(L.width * s), int(L.height * s)), Image.BICUBIC)
    img.paste(L, (int(cx - L.width * 0.3), int(cy - L.height / 2)), L)

def tag(img, t, t0, txt, cx=540, cy=1035, col=RED, sz=70, ang=-4):
    if t < t0: return
    u = (t - t0) / 0.2; s = 1 + 1.0 * (1 - ease(u)) if u < 1 else 1
    f = F("an", sz); tw = ImageDraw.Draw(img).textlength(txt, font=f)
    while tw > 900: sz -= 4; f = F("an", sz); tw = ImageDraw.Draw(img).textlength(txt, font=f)
    lay = Image.new("RGBA", (int(tw + 70), sz + 60), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((5, 5, lay.width - 5, lay.height - 5), 12, outline=col + (255,), width=9, fill=(255, 252, 240, 240))
    dl.text((lay.width / 2, lay.height / 2), txt, font=f, fill=col + (255,), anchor="mm")
    lay = lay.rotate(ang, expand=True, resample=Image.BICUBIC)
    if s != 1: lay = lay.resize((int(lay.width * s), int(lay.height * s)), Image.BICUBIC)
    img.paste(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)), lay)

# ---------- máquina do tempo ----------
MY0 = 1100
def machine(img, t, t0, year, known=True, fwd=False, gold=False, dots=()):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((40, MY0, 1040, MY0 + 520), 26, fill=(28, 30, 44), outline=(GOLDC if gold else (120, 100, 60)), width=6)
    d.text((540, MY0 + 40), "MÁQUINA DO TEMPO · ANO DE FUNDAÇÃO", font=BE(40), fill=(230, 200, 120), anchor="mm")
    u = min(1, max(0, (t - t0) / CNT)) if known else 0
    e = ease2(u)
    if fwd: val = 1537 + (year - 1537) * e   # vai para a frente (Palmas)
    else: val = NOW + (year - NOW) * e
    if not known or t < t0: val = None
    # 4 rodas
    for i in range(4):
        x = 110 + i * 130; y = MY0 + 80
        d.rounded_rectangle((x, y, x + 116, y + 170), 12, fill=(12, 12, 18), outline=(90, 90, 110), width=3)
        if val is None:
            d.text((x + 58, y + 86), "?", font=F("an", 120), fill=YEL, anchor="mm"); continue
        txt = str(int(round(val))).zfill(4)[i]
        rolling = u < 1 and (i >= 2 or u < 0.85)
        off = (math.sin(t * 60 + i) * 18) if rolling else 0
        d.text((x + 58, y + 86 + off), txt, font=F("an", 120), fill=(GOLDC if (gold and u >= 1) else WHITE), anchor="mm")
        d.rectangle((x + 4, y + 82, x + 112, y + 86), fill=(0, 0, 0))
    # idade
    age = None if val is None else int(round(NOW - val))
    d.text((860, MY0 + 108), "IDADE", font=BE(44), fill=(200, 200, 210), anchor="mm")
    d.text((860, MY0 + 190), ("?" if age is None else f"{age}"), font=F("an", 112), fill=(GOLDC if gold else YEL), anchor="mm")
    d.text((860, MY0 + 262), "ANOS", font=BE(40), fill=(200, 200, 210), anchor="mm")
    # linha do tempo
    lx0, lx1, ly = 90, 990, MY0 + 400
    def X(yr): return lx0 + (yr - 1500) / (2030 - 1500) * (lx1 - lx0)
    d.line((lx0, ly, lx1, ly), fill=(150, 150, 170), width=6)
    for yr in range(1500, 2031, 100):
        d.line((X(yr), ly - 16, X(yr), ly + 16), fill=(150, 150, 170), width=4)
        d.text((X(yr), ly + 44), str(yr), font=BE(34), fill=(170, 170, 190), anchor="mm")
    d.text((X(2026), ly - 46), "HOJE", font=BE(30), fill=(170, 170, 190), anchor="mm"); d.ellipse((X(2026) - 7, ly - 7, X(2026) + 7, ly + 7), fill=(170, 170, 190))
    for yr, g in dots:
        d.ellipse((X(yr) - 10, ly - 10, X(yr) + 10, ly + 10), fill=(GOLDC if g else (90, 170, 110)))
    if val is not None:
        cx = X(val); pulse = 1 + 0.25 * math.sin(t * 8)
        r = 16 * pulse; d.ellipse((cx - r, ly - r, cx + r, ly + r), fill=(GOLDC if gold else YEL), outline=WHITE, width=3)
        d.line((cx, ly - 20, cx, ly - 64), fill=YEL, width=4)
        lab = f"{int(round(val))}"; d.rounded_rectangle((cx - 60, ly - 112, cx + 60, ly - 64), 10, fill=YEL)
        d.text((cx, ly - 88), lab, font=BE(40), fill=INK, anchor="mm")
    return age

CAPY = 1735
def footer(img, txt="Ano de fundação oficial de cada capital (aniversário da cidade) · fontes na descrição"):
    ImageDraw.Draw(img).text((W / 2, 1866), txt, font=IN(20), fill=INK2, anchor="mm")

def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    rk, name, uf, yr, fk, leg, kw, st = A[k - 1]; gold = rk == 1
    stmp = stamp_img(fk, rk, f"{name} · {uf}", gold=gold, label=leg)
    dots = [(a[3], False) for a in A[:k - 1]]
    def fn(t, Dd):
        img = bgbase().copy(); done = {a[0] for a in A[:k - 1]}
        ty = WD.first_num(k, 1.0) - 0.1
        header(img, done | ({rk} if t > ty else set()))
        tin = 0.0 if not gold else max(0.0, WD.time_of(10, "recife!", 1.4) - 0.35)
        if gold and t < tin:
            place_stamp(img, 1.0, 0.0, stamp_img(None, None, "?", gold=True))
        else:
            place_stamp(img, t, tin, stmp)
        slam(img, t, ty, name if len(name) <= 12 else name.split()[0], yr, col=(GOLD2 if gold else PMK))
        tk = WD.time_of(k, kw, Dd - 1.3) - 0.08
        tag(img, t, tk, st, col=(GOLD2 if gold else RED))
        if gold:
            tq = WD.time_of(10, "quinhentos", Dd - 1.0) - 0.08
            tag(img, t, tq, "QUASE 500 ANOS!", cy=300 + 40, col=GRN, ang=5)
        machine(img, t, ty, yr, gold=gold, dots=dots)
        footer(img)
        WD.caption(img, k, t, CAPY); return img
    return fn

def s_hook(t, Dd):
    img = bgbase().copy(); header(img, set())
    tp = WD.time_of(0, "primeira", 0.6) - 0.08; tn = WD.time_of(0, "não", 2.2) - 0.08
    st = stamp_img("salvador", None, "SALVADOR · BA", label="Elevador Lacerda", xmark=(t - tn) / 0.2)
    place_stamp(img, t, -0.2, st)
    slam(img, t, tp, "SALVADOR", 1549)
    tag(img, t, tp + 0.05, "1ª CAPITAL", cx=330, cy=330, col=GRN, sz=74, ang=6)
    tag(img, t, tn + 0.12, "NÃO É A MAIS ANTIGA!", sz=84)
    machine(img, t, 99, 1549, known=False)
    footer(img)
    WD.caption(img, 0, t, CAPY); return img

def s_twist(t, Dd):
    img = bgbase().copy(); header(img, set(range(1, 11)))
    tp = WD.time_of(11, "palmas,", 0.9) - 0.1
    st = stamp_img("palmas", "27ª", "PALMAS · TO", label="Palmas, Tocantins")
    place_stamp(img, t, max(0, tp - 0.3), st)
    ty = WD.first_num(11, 2.0) - 0.1
    slam(img, t, ty, "PALMAS", 1989, col=GRN)
    tg = WD.time_of(11, "muita", Dd - 1.8) - 0.08
    tag(img, t, tg, "A CAPITAL MAIS NOVA", col=GRN)
    machine(img, t, ty, 1989, fwd=True, dots=[(a[3], a[0] == 1) for a in A])
    footer(img, "Palmas: fundada em 20/05/1989 (Portal Amazônia / prefeitura)")
    WD.caption(img, 11, t, CAPY); return img

def s_cta(t, Dd):
    img = bgbase().copy(); header(img, set(range(1, 11)))
    d = ImageDraw.Draw(img)
    # mural de 10 selos pequenos
    for i, a in enumerate(reversed(A)):
        rk, name, uf, yr, fk = a[:5]
        col, row = i % 2, i // 2
        x = 70 + col * 480; y = 270 + row * 150
        if t < i * 0.08: continue
        sm = photo(fk, 150, 110)
        d.rectangle((x, y, x + 460, y + 136), fill=(GOLDC if rk == 1 else (250, 244, 228)))
        img.paste(sm, (x + 12, y + 13))
        d.text((x + 178, y + 44), f"{rk}º {name}", font=BE(46 if len(name) < 12 else 38), fill=INK, anchor="lm")
        d.text((x + 178, y + 98), f"{uf} · {yr}", font=BE(40), fill=RED if rk != 1 else GOLD2, anchor="lm")
    tc = WD.time_of(12, "sim", 2.2) - 0.1
    for i, (lab, c) in enumerate((("SIM", GRN), ("NÃO", RED))):
        ts = tc + i * 0.4
        if t < ts: continue
        u = back((t - ts) / 0.3); cx = 290 + i * 500; w = 200 * max(0.05, u)
        d.rounded_rectangle((cx - w, 1060, cx + w, 1230), 30, fill=c, outline=WHITE, width=8)
        if u > 0.6: d.text((cx, 1145), lab, font=F("an", 116), fill=WHITE, anchor="mm")
    d.text((540, 1300), "SUA CAPITAL ENTROU?", font=F("an", 84), fill=INK, anchor="mm")
    tr = WD.time_of(12, "segue", 3.2) - 0.1
    if t > tr:
        u = back((t - tr) / 0.3); w = 420 * max(0.05, u)
        d.rounded_rectangle((540 - w, 1400, 540 + w, 1520), 26, fill=YEL, outline=GRN, width=6)
        if u > 0.6: d.text((540, 1460), "SEGUE O RANKEADO BR", font=F("an", 72), fill=GRN, anchor="mm")
    d.text((W / 2, 1848), "Fontes: prefeituras/IBGE, Correio Braziliense, Portal Amazônia, Wikipedia", font=IN(19), fill=INK2, anchor="mm")
    d.text((W / 2, 1874), "Fotos: Pixabay" + (" · " + "; ".join(f"{a[1].title()}: {META[a[4]]['artist']}" for a in A if META.get(a[4], {}).get("src") == "Commons") if any(META.get(a[4], {}).get("src") == "Commons" for a in A) else ""), font=IN(19), fill=INK2, anchor="mm")
    WD.caption(img, 12, t, CAPY); return img

def stills(durs):
    out = [(k, durs[k] * 0.85) for k in range(13)]
    out += [(0, 0.0), (0, 0.5), (0, 1.0), (0, 3.0), (1, 0.3), (1, 1.6), (4, 3.5), (10, 0.8), (10, 2.5), (11, 3.0)]
    return out
if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
