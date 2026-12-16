import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo COMPORTA + ANGRÔMETRO: cada usina chega numa placa de aço industrial (faixa zebrada),
# a COMPORTA de aço sobe espirrando água e revela a foto real, painel LED conta os gigawatts
# e o ANGRÔMETRO acende quantas "Angras" (usinas nucleares Angra 1 + 2 ≈ 2 GW) a usina vale.
D = "/home/claude/rk23/"
WD = Words(D)
AF = "/home/claude/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json")) if os.path.exists(D + "fotos/meta.json") else {}
FOC = json.load(open(D + "focus.json")) if os.path.exists(D + "focus.json") else {}
RED = (220, 38, 38); YEL = (255, 206, 0); STEEL = (70, 80, 92); STEEL_D = (38, 44, 52)
WATER = (40, 150, 220); CYAN = (90, 210, 255); GOLD_ = (255, 196, 40)
ANGRA = 1.99   # GW: Angra 1 (640 MW) + Angra 2 (1.350 MW)
# rank, nome, país, bandeiras, GW, foto, palavra do carimbo, carimbo
A = [
 (10, "XIANGJIABA", "CHINA", ["cn"], 6.4, "u10", "três", "MAIS DE 3 ANGRAS"),
 (9, "GRAND COULEE", "ESTADOS UNIDOS", ["us"], 6.8, "u09", "maior", "Nº 1 DOS EUA"),
 (8, "TUCURUÍ", "PARÁ · BRASIL", ["br"], 8.4, "u08", "primeira", "1ª DO BRASIL!"),
 (7, "WUDONGDE", "CHINA", ["cn"], 10.2, "u07", "cinco", "5 ANGRAS"),
 (6, "GURI", "VENEZUELA", ["ve"], 10.2, "u06", "caroní", "RIO CARONÍ"),
 (5, "BELO MONTE", "PARÁ · BRASIL", ["br"], 11.2, "u05", "cem", "100% BRASILEIRA"),
 (4, "XILUODU", "CHINA", ["cn"], 13.9, "u04", "sete", "7 ANGRAS"),
 (3, "ITAIPU", "BRASIL E PARAGUAI", ["br", "py"], 14.0, "u03", "recorde", "RECORDE MUNDIAL"),
 (2, "BAIHETAN", "CHINA", ["cn"], 16.0, "u02", "passou", "PASSOU ITAIPU"),
 (1, "TRÊS GARGANTAS", "CHINA", ["cn"], 22.5, "u01", "onze", "11 ANGRAS!"),
]
BYK = {a[5]: a for a in A}
def gw(v): return f"{v:.1f}".replace(".", ",")

# ---------- fotos ----------
_pc = {}
def has_photo(fk): return os.path.exists(D + f"fotos/{fk}.jpg")
def photo(fk, w, h):
    k = (fk, w, h)
    if k not in _pc:
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        bg = cover(im, w, h).filter(ImageFilter.GaussianBlur(28)); bg = ImageEnhance.Brightness(bg).enhance(0.55)
        fx, fy = FOC.get(fk, (0.5, 0.5))
        if im.width / im.height > w / h * 0.75: fg = cover(im, w, h, fx, fy)
        else:
            s = min(w / im.width, h / im.height); fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); _pc[k] = bg
    return _pc[k]
def cred(fk):
    m = META.get(fk, {}); a = (m.get("artist") or m.get("creator") or "autor desconhecido").replace("\n", " ")
    return f"Foto: {a[:42]} ({m.get('license', '')}) · Wikimedia Commons"

_flag = {}
def flag(c, w):
    if (c, w) not in _flag:
        im = Image.open(D + f"flags/{c}.png").convert("RGB"); _flag[(c, w)] = im.resize((w, int(w * 0.75)), Image.LANCZOS)
    return _flag[(c, w)]

# ---------- fundo: muro de concreto da barragem + água correndo ----------
_bg = None
def bgimg(t=0.0):
    global _bg
    if _bg is None:
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H): d.line((0, y, W, y), fill=mixc((26, 36, 48), (8, 14, 22), y / H))
        rnd = random.Random(5)
        for _ in range(12000):
            x, y = rnd.randrange(W), rnd.randrange(H); c = rnd.randrange(30, 60); d.point((x, y), fill=(c, c + 6, c + 12))
        for x in range(0, W, 180): d.line((x, 150, x, H), fill=(34, 46, 60), width=3)       # juntas do concreto
        for y in range(300, H, 260): d.line((0, y, W, y), fill=(30, 42, 56), width=2)
        _bg = im
    img = _bg.copy(); d = ImageDraw.Draw(img)
    # água descendo pelo vertedouro (faixa inferior)
    y0 = 1700
    for y in range(y0, H): d.line((0, y, W, y), fill=mixc((20, 70, 110), (10, 40, 70), (y - y0) / (H - y0)))
    rnd = random.Random(int(t * 30) // 2)
    for i in range(60):
        x = (i * 97 + t * 0) % W; yy = y0 + ((i * 53 + t * 420) % (H - y0))
        d.line((x, yy, x, yy + 26), fill=(150, 210, 245), width=2)
    return img

def header(img):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 140), fill=(10, 14, 20))
    for i in range(-2, 40):   # faixa zebrada
        x = i * 40; d.polygon([(x, 140), (x + 20, 140), (x + 40, 152), (x + 20, 152)], fill=YEL)
    d.rectangle((0, 152, W, 156), fill=(10, 14, 20))
    d.text((W / 2, 56), "AS MAIORES HIDRELÉTRICAS DO MUNDO", font=F("an", 58), fill=WHITE, anchor="mm")
    d.text((W / 2, 112), "POTÊNCIA INSTALADA · GIGAWATTS", font=BE(40), fill=CYAN, anchor="mm")

# ---------- placa de aço ----------
SY = 180
def plate(img, t, t0, rank, name, country, flags, top=None, col=STEEL, rcol=YEL):
    u = back((t - t0) / 0.45)
    if u <= 0: return
    y = SY - (1 - u) * 320
    d = ImageDraw.Draw(img)
    shadow(img, (50, y, W - 50, y + 200), r=14, blur=18, alpha=170)
    d.rounded_rectangle((50, y, W - 50, y + 200), 14, fill=col, outline=(150, 160, 172), width=4)
    for (rx, ry) in ((70, y + 20), (W - 70, y + 20), (70, y + 180), (W - 70, y + 180)):   # rebites
        d.ellipse((rx - 8, ry - 8, rx + 8, ry + 8), fill=(170, 178, 190), outline=(40, 46, 54))
    if rank:
        d.rounded_rectangle((90, y + 30, 230, y + 170), 18, fill=rcol)
        d.text((160, y + 104), f"{rank}º", font=F("an", 78), fill=(15, 15, 18), anchor="mm")
        x0 = 258
    else: x0 = 100
    if top: d.text((x0, y + 48), top, font=BE(44), fill=CYAN, anchor="lm")
    f = F("an", 96 if not top else 84)
    while d.textlength(name, font=f) > W - 90 - x0: f = F("an", f.size - 4)
    d.text((x0, y + (98 if not top else 118)), name, font=f, fill=WHITE, anchor="lm", stroke_width=3, stroke_fill=(20, 24, 30))
    if country:
        xf = x0
        for c in flags:
            img.paste(flag(c, 52), (int(xf), int(y + 146))); xf += 62
        d.text((xf + 4, y + 166), country, font=BE(44), fill=(225, 232, 240), anchor="lm")

# ---------- foto atrás da comporta ----------
PX, PY, PW, PH = 70, 410, 940, 500
def gate_card(img, t, t0, fk, lift=0.35, show_cred=True):
    d = ImageDraw.Draw(img)
    # moldura de concreto
    shadow(img, (PX - 16, PY - 16, PX + PW + 16, PY + PH + 16), r=18, blur=22, alpha=190)
    d.rounded_rectangle((PX - 16, PY - 16, PX + PW + 16, PY + PH + 16), 18, fill=(92, 100, 108), outline=(140, 148, 156), width=3)
    if has_photo(fk):
        ph = photo(fk, PW, PH)
        s = 1 + 0.06 * min(1, max(0, t - t0) / 5)
        z = ph.resize((int(PW * s), int(PH * s))); ox, oy = (z.width - PW) // 2, (z.height - PH) // 2
        img.paste(z.crop((ox, oy, ox + PW, oy + PH)), (PX, PY))
    else:
        dam_drawing(img)
    # comporta subindo
    u = ease2((t - t0 - lift) / 0.55)
    gh = int(PH * (1 - u))
    if gh > 0:
        g = Image.new("RGB", (PW, gh), STEEL_D); dg = ImageDraw.Draw(g)
        for yy in range(gh - PH, gh, 62): dg.rectangle((0, yy, PW, yy + 8), fill=(80, 90, 102))
        for xx in range(40, PW, 130): dg.rectangle((xx, 0, xx + 10, gh), fill=(56, 64, 74))
        dg.rectangle((0, gh - 22, PW, gh), fill=YEL)
        for i in range(-1, PW // 40 + 2): dg.polygon([(i * 40, gh), (i * 40 + 20, gh), (i * 40 + 40, gh - 22), (i * 40 + 20, gh - 22)], fill=(20, 20, 20))
        img.paste(g, (PX, PY))
        if 0 < u < 1:     # água espirrando debaixo da comporta
            rnd = random.Random(int(t * 60))
            for _ in range(90):
                x = PX + rnd.random() * PW; yy = PY + gh + rnd.random() * 90 * (0.4 + u)
                r = rnd.randrange(3, 9); d.ellipse((x - r, yy - r, x + r, yy + r), fill=(190, 230, 255))
    if show_cred and u >= 1 and has_photo(fk):
        d.text((W / 2, PY + PH + 36), cred(fk), font=IN(20), fill=(160, 175, 190), anchor="mm")

def dam_drawing(img):
    # sem foto livre (Baihetan): ilustração de barragem em ARCO num cânion, assumida como ilustração
    card = Image.new("RGB", (PW, PH), (0, 0, 0)); d = ImageDraw.Draw(card)
    for y in range(PH): d.line((0, y, PW, y), fill=mixc((120, 170, 215), (200, 225, 240), y / 200) if y < 200 else (60, 110, 80))
    d.polygon([(0, 60), (250, 120), (330, PH), (0, PH)], fill=(96, 88, 76))           # paredões do cânion
    d.polygon([(PW, 40), (PW - 260, 110), (PW - 330, PH), (PW, PH)], fill=(86, 80, 70))
    d.polygon([(0, 60), (180, 90), (120, 140), (0, 120)], fill=(70, 120, 70)); d.polygon([(PW, 40), (PW - 200, 80), (PW - 140, 130), (PW, 110)], fill=(70, 120, 70))
    d.ellipse((150, 60, PW - 150, 260), fill=(40, 110, 160))                            # reservatório atrás
    d.chord((210, 150, PW - 210, 520), 180, 360, fill=(205, 205, 200), outline=(150, 150, 146), width=4)   # arco
    for i in range(1, 8):
        x = 210 + (PW - 420) * i / 8; d.line((x, 170 + 2 * abs(i - 4) ** 2, x, 335), fill=(170, 170, 166), width=3)
    d.rectangle((300, 335, PW - 300, 400), fill=(185, 185, 180))
    for x in range(330, PW - 330, 60): d.rectangle((x, 400, x + 30, PH), fill=(170, 215, 240))   # água saindo
    d.rectangle((0, PH - 40, PW, PH), fill=(10, 14, 20))
    d.text((PW / 2, PH - 20), "ILUSTRAÇÃO · sem foto livre de Baihetan", font=IN(22), fill=(200, 210, 220), anchor="mm")
    img.paste(card, (PX, PY))

# ---------- painel LED de gigawatts ----------
LY = 965
def led(img, t, val, tn, gold=False):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((70, LY, W - 70, LY + 160), 18, fill=(6, 10, 14), outline=(60, 72, 86), width=4)
    d.text((110, LY + 80), "POTÊNCIA", font=BE(46), fill=(120, 140, 160), anchor="lm")
    u = ease2((t - tn) / 1.0) if t >= tn else 0
    s = gw(val * u)
    f = F("an", 124)
    col = GOLD_ if gold else (90, 255, 160)
    d.text((W - 270, LY + 82), "88,8", font=f, fill=(18, 34, 26) if not gold else (40, 32, 10), anchor="rm")
    d.text((W - 270, LY + 82), s, font=f, fill=col, anchor="rm")
    d.text((W - 110, LY + 92), "GW", font=F("an", 80), fill=col, anchor="rm")

# ---------- ANGRÔMETRO ----------
AY = 1160
def tower(d, cx, by, s, lit, glow):
    # torre de resfriamento estilizada (hiperboloide)
    top, wst, base, h = 34 * s, 26 * s, 46 * s, 110 * s
    pts = [(cx - top, by - h), (cx - wst, by - h * 0.45), (cx - base, by), (cx + base, by), (cx + wst, by - h * 0.45), (cx + top, by - h)]
    fill = mixc((48, 56, 66), (255, 214, 60), lit)
    d.polygon(pts, fill=fill, outline=(20, 24, 30))
    if lit > 0.99:
        for j in range(2):
            r = (14 + j * 7) * s; yy = by - h - 12 * s - j * 16 * s - glow * 6
            d.ellipse((cx - r + j * 6, yy - r * 0.7, cx + r + j * 6, yy + r * 0.7), fill=(235, 240, 245))
def angrometro(img, t, val, tn, k=0):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((70, AY, W - 70, AY + 490), 18, fill=(10, 16, 24), outline=(60, 72, 86), width=4)
    d.text((110, AY + 46), "ANGRÔMETRO", font=F("an", 52), fill=YEL, anchor="lm")
    d.text((110, AY + 100), "1 TORRE = USINAS NUCLEARES ANGRA 1 + 2 (≈ 2 GW)", font=BE(32), fill=(150, 165, 180), anchor="lm")
    n = val / ANGRA
    u = ease2((t - tn) / 1.4) if t >= tn else 0
    cur = n * u
    for i in range(12):
        row, col = divmod(i, 6)
        cx = 175 + col * 146; by = AY + 300 + row * 158
        lit = max(0.0, min(1.0, cur - i))
        tower(d, cx, by, 0.85, lit, (t * 3 + i) % 1)
    d.text((W - 110, AY + 46), f"= {str(round(cur, 1)).replace('.', ',')} ANGRAS", font=F("an", 50), fill=WHITE, anchor="rm")

def stamp(img, t, t0, txt, cx=540, cy=700, ang=-7, col=RED, sz=72):
    if t < t0: return
    u = (t - t0) / 0.22; s = 1 + 1.2 * (1 - ease(u)); a = min(1, u * 2)
    f = F("an", sz); w = int(ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength(txt, font=f)) + 60
    st = Image.new("RGBA", (w, sz + 50), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((4, 4, w - 4, sz + 46), 14, outline=col + (255,), width=7, fill=(255, 255, 255, 235))
    ds.text((w / 2, (sz + 50) / 2 + 2), txt, font=f, fill=col + (255,), anchor="mm")
    st = st.rotate(ang, expand=True, resample=Image.BICUBIC)
    st = st.resize((max(1, int(st.width * s)), max(1, int(st.height * s))), Image.BICUBIC)
    al = st.split()[3].point(lambda p: int(p * a)); img.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), al)

CAPY = 1760
def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    a = A[k - 1]
    def fn(t, Dd):
        img = bgimg(t); header(img)
        gold = a[0] == 1
        plate(img, t, 0.0, a[0], a[1], a[2], a[3], col=(120, 92, 20) if gold else STEEL, rcol=GOLD_ if gold else YEL)
        gate_card(img, t, 0.0, a[5])
        tn = max(0.8, WD.first_num(k, 1.3) - 0.1)
        if a[0] == 4: tn = max(0.8, WD.time_of(k, "quase", 1.3) - 0.05)
        if a[0] == 6: tn = max(0.8, WD.time_of(k, "passa", 1.3) - 0.05)
        led(img, t, a[4], tn, gold)
        angrometro(img, t, a[4], tn + 0.2, k)
        tc = WD.time_of(k, a[6], Dd - 1.3) - 0.08
        stamp(img, t, tc, a[7], cy=820, sz=68 if len(a[7]) > 12 else 76)
        if a[0] == 3:
            ts = WD.time_of(k, "recorde", 4) + 0.5
            if t > ts:
                d = ImageDraw.Draw(img); u = back((t - ts) / 0.3)
                d.rounded_rectangle((150, 560, W - 150, 700), 16, fill=(10, 14, 20), outline=GOLD_, width=4)
                d.text((W / 2, 610), "103 MILHÕES DE MWh", font=F("an", 62 * max(0.05, u)), fill=GOLD_, anchor="mm")
                d.text((W / 2, 668), "EM 2016 · 1ª USINA ACIMA DE 100 TWh", font=BE(38), fill=WHITE, anchor="mm")
        if gold:
            stamp(img, t, max(0.9, WD.time_of(k, "gargantas", 0.9)), "Nº 1 DO MUNDO", cy=560, ang=-4, col=(200, 140, 0), sz=80)
        WD.caption(img, k, t, CAPY)
        return img
    return fn

def s_hook(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    plate(img, t, -1, 0, "ITAIPU", "", [], top="A MAIOR USINA DO MUNDO É…")
    gate_card(img, t, -1, "u03", show_cred=False)
    d = ImageDraw.Draw(img)
    tn = WD.time_of(0, "não", 0.9) - 0.05
    if t > tn:
        u = ease((t - tn) / 0.25)
        d.line((PX + 20, PY + 20, PX + 20 + (PW - 40) * u, PY + 20 + (PH - 40) * u), fill=RED, width=26)
        d.line((PX + PW - 20, PY + 20, PX + PW - 20 - (PW - 40) * u, PY + 20 + (PH - 40) * u), fill=RED, width=26)
    stamp(img, t, WD.time_of(0, "segunda", 1.8) - 0.05, "NEM A 2ª!", cy=660, ang=-8, sz=96)
    # pódio com interrogação
    tp = WD.time_of(0, "dez", 2.6) - 0.2
    if True:
        u = back((t + 0.4) / 0.4)
        for i, (lab, hh, x) in enumerate([("2", 260, 250), ("1", 360, 540), ("3", 190, 830)]):
            h = hh * max(0.0, u); bx0, bx1 = x - 130, x + 130; by = 1640
            d.rectangle((bx0, by - h, bx1, by), fill=(GOLD_ if lab == "1" else (180, 186, 194) if lab == "2" else (190, 120, 60)), outline=(20, 20, 20), width=4)
            if h > 80:
                d.text((x, by - h + 60), lab + "º", font=F("an", 70), fill=(20, 20, 20), anchor="mm")
                d.text((x, by - h - 70), "?", font=F("an", 120), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
        d.text((W / 2, 1010), "QUEM É O Nº 1?" if t < tp else "TOP 10 DO PLANETA", font=F("an", 84), fill=YEL if t < tp else CYAN, anchor="mm", stroke_width=6, stroke_fill=BLACK)
        if False:
            d.text((W / 2, 1000), "TOP 10 DO PLANETA", font=F("an", 84), fill=CYAN, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    WD.caption(img, 0, t, CAPY)
    return img

def globe(img, t, cx, cy, r):
    d = ImageDraw.Draw(img)
    d.ellipse((cx - r - 16, cy - r - 16, cx + r + 16, cy + r + 16), fill=(30, 80, 140))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(20, 90, 170), outline=(140, 200, 255), width=4)
    rot = t * 0.9
    for i in range(8):     # continentes estilizados girando
        lon = (rot + i * 0.8) % (2 * math.pi)
        if math.cos(lon) < 0: continue
        x = cx + r * 0.85 * math.sin(lon); yy = cy + r * 0.5 * math.sin(i * 1.7)
        rr = r * 0.22 * math.cos(lon) + 6
        d.ellipse((x - rr, yy - rr * 0.8, x + rr, yy + rr * 0.8), fill=(60, 160, 80))
    for j in range(5):
        lon = (rot * 1.0 + j * math.pi / 5) % math.pi
        w = abs(r * math.cos(lon))
        d.ellipse((cx - w, cy - r, cx + w, cy + r), outline=(120, 180, 230), width=2)

def s_twist(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    plate(img, t, -1, 1, "TRÊS GARGANTAS", "CHINA", ["cn"], col=(120, 92, 20), rcol=GOLD_)
    tb = WD.time_of(11, "brasil", 3.6) - 0.15
    if t < tb:
        globe(img, t, W // 2, 760, 250)
        tn = WD.time_of(11, "nasa", 1.4) - 0.1
        if t > tn:
            u = back((t - tn) / 0.35)
            d.rounded_rectangle((110, 1060, W - 110, 1300), 20, fill=(10, 14, 20), outline=CYAN, width=4)
            d.text((W / 2, 1130), "DIA DA TERRA", font=F("an", 60 * max(0.05, u)), fill=WHITE, anchor="mm")
            d.text((W / 2, 1220), "+0,06 MICROSSEGUNDO", font=F("an", 78 * max(0.05, u)), fill=YEL, anchor="mm")
            d.text((W / 2, 1340), "cálculo da NASA (2005): a água do reservatório muda a rotação", font=IN(26), fill=(170, 185, 200), anchor="mm")
        tq = WD.time_of(11, "tiquinho", 2.6) - 0.1
        stamp(img, t, tq, "ATRASOU A TERRA!", cy=520, ang=-6, sz=70)
    else:
        u = back((t - tb) / 0.35)
        d.text((W / 2, 470), "E O BRASIL?", font=F("an", 110 * max(0.05, u)), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
        tt = WD.time_of(11, "três", tb + 0.6) - 0.1
        items = [("u03", "3º ITAIPU", 14.0), ("u05", "5º BELO MONTE", 11.2), ("u08", "8º TUCURUÍ", 8.4)]
        for i, (fk, lab, v) in enumerate(items):
            ti = tt + i * 0.22
            if t < ti: continue
            s = back((t - ti) / 0.3); cw, ch = 300, 400
            x = 60 + i * 330; y = 600
            if s > 0.05:
                card = Image.new("RGB", (cw, ch), (20, 24, 30))
                if has_photo(fk): card.paste(photo(fk, cw, 300), (0, 0))
                dc = ImageDraw.Draw(card)
                card.paste(flag("br", 70), (14, 314))
                dc.text((96, 336), lab.split(" ", 1)[0], font=F("an", 40), fill=YEL, anchor="lm")
                dc.text((cw / 2, 374), lab.split(" ", 1)[1], font=F("an", 34), fill=WHITE, anchor="mm")
                card = card.resize((max(1, int(cw * s)), max(1, int(ch * s))))
                shadow(img, (x, y, x + cw, y + ch), r=12, blur=16)
                img.paste(card, (int(x + (cw - card.width) / 2), int(y + (ch - card.height) / 2)))
        if t > tt + 0.5:
            d = ImageDraw.Draw(img)
            d.text((W / 2, 1150), "3 NO TOP 10", font=F("an", 150), fill=YEL, anchor="mm", stroke_width=9, stroke_fill=BLACK)
            d.text((W / 2, 1290), "SÓ A CHINA TEM MAIS", font=BE(70), fill=WHITE, anchor="mm")
    WD.caption(img, 11, t, CAPY)
    return img

def s_cta(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    u = back(t / 0.4)
    d.text((W / 2, 250), "QUAL VOCÊ QUERIA", font=F("an", 84 * max(0.01, u)), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    d.text((W / 2, 350), "CONHECER?", font=F("an", 84 * max(0.01, u)), fill=CYAN, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    for i, (fk, lab, key, td, col) in enumerate([("u03", "ITAIPU", "itaipu", 0.1, (40, 170, 80)), ("u01", "TRÊS GARGANTAS", "gargantas", 1.0, RED)]):
        a0 = WD.time_of(12, key, td) - 0.15
        if t < a0: continue
        s = back((t - a0) / 0.3); cw, ch = 470, 560
        x = 50 + i * 510; y = 440
        if s < 0.05: continue
        card = Image.new("RGB", (cw, ch), col)
        if has_photo(fk): card.paste(photo(fk, cw - 20, 440), (10, 10))
        dc = ImageDraw.Draw(card)
        f = F("an", 60)
        while dc.textlength(lab, font=f) > cw - 30: f = F("an", f.size - 4)
        dc.text((cw / 2, 505), lab, font=f, fill=WHITE, anchor="mm")
        card = card.resize((max(1, int(cw * s)), max(1, int(ch * s))))
        shadow(img, (x, y, x + cw, y + ch), r=12, blur=18)
        img.paste(card, (int(x + (cw - card.width) / 2), int(y + (ch - card.height) / 2)))
        d = ImageDraw.Draw(img)
        d.ellipse((x + cw / 2 - 50, y - 50, x + cw / 2 + 50, y + 50), fill=YEL, outline=BLACK, width=5)
        d.text((x + cw / 2, y), "AB"[i], font=F("an", 70), fill=BLACK, anchor="mm")
    if t > WD.time_of(12, "gargantas", 1.0) + 0.3:
        d.text((W / 2, 1072), "OU", font=F("an", 70), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    tc = WD.time_of(12, "comenta", 2.4) - 0.1
    if t > tc:
        d.text((W / 2, 1230), "COMENTA: A OU B", font=F("an", 108), fill=YEL, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    tr = WD.time_of(12, "rankeado", 3.0) - 0.3
    if t > tr: d.text((W / 2, 1380), "SEGUE O RANKEADO BR", font=BE(80), fill=WHITE, anchor="mm")
    d.text((W / 2, 1890), "Potências: Wikipedia/Power Technology · NASA (2005) · Itaipu Binacional · fotos: ver descrição", font=IN(19), fill=(150, 165, 185), anchor="mm")
    WD.caption(img, 12, t, CAPY)
    return img

def stills(durs):
    out = []
    for k in range(13):
        out.append((k, 0.0)); out.append((k, durs[k] * 0.75))
    out += [(0, 0.5), (0, 1.0), (0, 3.5), (1, 0.6), (8, durs[8] - 0.3), (11, 1.5), (11, durs[11] - 0.3), (12, durs[12] - 0.2)]
    return out

if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
