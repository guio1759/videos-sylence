import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo PARA-BRISA + PLUVIÔMETRO "ANDARÔMETRO": noite de tempestade com chuva caindo e relâmpagos,
# a foto real aparece num PARA-BRISA embaçado e cheio de gotas que o LIMPADOR varre e revela,
# ao lado um PLUVIÔMETRO de vidro (0–12 m) que enche de água, com os andares de um prédio (1 andar = 3 m)
# e a linha de MANAUS (chuva média ~2.850 mm/ano) para comparar.
D = "/home/claude/rk27/"
WD = Words(D)
AF = "/home/claude/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json"))
RED = (220, 38, 38); GREEN = (22, 150, 70); INK = (14, 20, 38); GOLD_ = (255, 196, 40); WATER = (60, 150, 235); CYAN = (150, 215, 255)
MAN = 2850
# rank, nome, onde, bandeira, mm, foto, palavra do carimbo, carimbo, foco, legenda
A = [
 (10, "MONTE EMEI", "SICHUAN · CHINA", "cn", 8169, "em", "templos", "TEMPLOS NAS NUVENS", (0.5, 0.5), "Monte Emei, China"),
 (9, "PU'U KUKUI", "MAUI · HAVAÍ (EUA)", "us", 9293, "ku", "maui", "TOPO DE MAUI", (0.7, 0.4), "Pu'u Kukui (montanhas ao fundo), Maui"),
 (8, "MONTE WAIALEALE", "KAUAI · HAVAÍ (EUA)", "us", 9763, "wa2", "lágrimas", "MURO DAS LÁGRIMAS", (0.5, 0.5), "Muro das Lágrimas, Monte Waialeale"),
 (7, "BIG BOG", "MAUI · HAVAÍ (EUA)", "us", 10272, "bb", "pântano", "PÂNTANO NA MONTANHA", (0.45, 0.5), "Big Bog, Haleakalā (com o pluviômetro!)"),
 (6, "DEBUNDSCHA", "CAMARÕES", "cm", 10299, "il_de", "vulcão", "AOS PÉS DO VULCÃO", (0.5, 0.5), None),
 (5, "URECA", "ILHA DE BIOKO · GUINÉ EQUATORIAL", "gq", 10450, "il_ur", "tartarugas", "PRAIA DAS TARTARUGAS", (0.5, 0.5), None),
 (4, "CROPP RIVER", "NOVA ZELÂNDIA", "nz", 11516, "cr", "rio", "RIO DE MONTANHA", (0.5, 0.5), "Cropp River, Nova Zelândia"),
 (3, "TUTUNENDO", "CHOCÓ · COLÔMBIA", "co", 11770, "tu", "chocó", "SELVA DO CHOCÓ", (0.5, 0.5), "Tutunendo, Colômbia"),
 (2, "CHERRAPUNJI", "MEGHALAYA · ÍNDIA", "in", 11777, "ch", "placa", "TEM ATÉ PLACA!", (0.5, 0.35), "Cherrapunji (Sohra), Índia"),
 (1, "MAWSYNRAM", "MEGHALAYA · ÍNDIA", "in", 11871, "mw", "andares", "≈ 4 ANDARES DE ÁGUA", (0.5, 0.5), "Mawsynram, Índia"),
]
NOMES = {"ma": "Manaus (AM)", "rb": "Ponte de raízes vivas", "mw": "Mawsynram, Índia"}

def fmt(n): return f"{int(round(n)):,}".replace(",", ".")
def fm(m): return f"{m:.1f}".replace(".", ",")

# ---------- ilustrações (locais sem foto livre) ----------
def illus(kind, w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    for y in range(h): d.line((0, y, w, y), fill=mixc((70, 84, 110), (150, 165, 185), y / h))
    if kind == "il_de":
        d.polygon([(w * 0.15, h * 0.62), (w * 0.55, h * 0.12), (w * 0.62, h * 0.14), (w * 1.05, h * 0.62)], fill=(58, 66, 70))
        d.polygon([(w * 0.5, h * 0.2), (w * 0.55, h * 0.12), (w * 0.62, h * 0.14), (w * 0.66, h * 0.22)], fill=(40, 44, 48))
        d.polygon([(0, h * 0.62), (w, h * 0.55), (w, h * 0.72), (0, h * 0.76)], fill=(34, 92, 50))
        for i in range(9):
            x = w * (0.05 + i * 0.11); d.rectangle((x, h * 0.6, x + 46, h * 0.68), fill=(190, 160, 120)); d.polygon([(x - 8, h * 0.6), (x + 23, h * 0.55), (x + 54, h * 0.6)], fill=(120, 60, 40))
        d.rectangle((0, h * 0.72, w, h), fill=(40, 80, 110))
        for i in range(14): d.line((0, h * (0.76 + i * 0.018), w, h * (0.76 + i * 0.018) + 6), fill=(70, 110, 140), width=2)
    else:
        d.rectangle((0, h * 0.45, w, h * 0.62), fill=(40, 80, 110))
        for i in range(8): d.line((0, h * (0.47 + i * 0.02), w, h * (0.47 + i * 0.02)), fill=(80, 125, 155), width=2)
        d.polygon([(0, h * 0.6), (w, h * 0.58), (w, h), (0, h)], fill=(196, 176, 140))
        d.polygon([(0, h * 0.45), (w * 0.3, h * 0.2), (w * 0.5, h * 0.45)], fill=(34, 80, 46))
        for cx, cy, s in ((w * 0.38, h * 0.8, 1.0), (w * 0.7, h * 0.74, 0.7)):
            d.ellipse((cx - 110 * s, cy - 60 * s, cx + 110 * s, cy + 60 * s), fill=(70, 70, 60))
            d.ellipse((cx + 90 * s, cy - 30 * s, cx + 150 * s, cy + 20 * s), fill=(90, 90, 75))
            for fx, fy in ((-80, -50), (60, -50), (-80, 50), (60, 50)): d.ellipse((cx + fx * s - 30 * s, cy + fy * s - 16 * s, cx + fx * s + 30 * s, cy + fy * s + 16 * s), fill=(90, 90, 75))
            for j in range(-2, 3): d.line((cx + j * 30 * s, cy - 50 * s, cx + j * 30 * s, cy + 50 * s), fill=(55, 55, 48), width=3)
    r = random.Random(5)
    for i in range(160):
        x = r.uniform(0, w); y = r.uniform(0, h); d.line((x, y, x - 8, y + 34), fill=(210, 220, 235), width=2)
    d.rounded_rectangle((w - 300, 20, w - 20, 70), 12, fill=(0, 0, 0))
    d.text((w - 160, 45), "ILUSTRAÇÃO", font=BE(40), fill=WHITE, anchor="mm")
    return img

_pc = {}
def photo(fk, w, h, foc=(0.5, 0.5)):
    k = (fk, w, h, foc)
    if k not in _pc:
        if fk.startswith("il_"): _pc[k] = illus(fk, w, h); return _pc[k]
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        r_im, r_box = im.width / im.height, w / h
        if r_im < r_box / 1.4 or r_im > r_box * 1.6:
            bg = cover(im, w, h).filter(ImageFilter.GaussianBlur(26)); bg = ImageEnhance.Brightness(bg).enhance(0.65)
            s = min(w / im.width, h / im.height); fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
            bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); _pc[k] = bg
        else: _pc[k] = cover(im, w, h, *foc)
    return _pc[k]
def cred(fk):
    if fk.startswith("il_"): return "Ilustração: não há foto livre do local"
    m = META.get(fk, {}); a = (m.get("artist") or "autor desconhecido").replace("\n", " ").strip()
    if a.startswith("No machine-readable"): a = "RMehra"
    if a.startswith("John DeLay"): a = "J. DeLay e S. Crausbay"
    lic = m.get("license", "").replace("Public domain", "domínio público")
    return f"Foto: {a[:34]} ({lic}) · Wikimedia Commons"
_flag = {}
def flag(c, w):
    if (c, w) not in _flag:
        im = Image.open(D + f"flags/{c}.png").convert("RGB"); _flag[(c, w)] = im.resize((w, int(w * 0.75)), Image.LANCZOS)
    return _flag[(c, w)]

# ---------- fundo de tempestade ----------
_bg = {}
def bgbase():
    if "b" not in _bg:
        img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
        for y in range(0, H, 4): d.rectangle((0, y, W, y + 4), fill=mixc((18, 26, 48), (40, 58, 92), y / H))
        r = random.Random(3)
        for i in range(14):
            cx = r.uniform(-100, W + 100); cy = r.uniform(120, 420); rr = r.uniform(120, 260)
            d.ellipse((cx - rr, cy - rr * 0.45, cx + rr, cy + rr * 0.45), fill=mixc((30, 38, 60), (55, 64, 90), r.random()))
        _bg["b"] = img.filter(ImageFilter.GaussianBlur(30))
    return _bg["b"]
DROPS = [(random.Random(i).uniform(0, W), random.Random(i + 999).uniform(0, H), random.Random(i + 77).uniform(0.7, 1.4)) for i in range(220)]
def bgimg(t, flash=None):
    img = bgbase().copy(); d = ImageDraw.Draw(img)
    for x, y, s in DROPS:
        yy = (y + t * 1500 * s) % (H + 60) - 30; xx = (x - t * 220 * s) % W
        d.line((xx, yy, xx - 10 * s, yy + 44 * s), fill=(150, 175, 215), width=2)
    if flash is not None:
        for f0 in flash:
            u = t - f0
            if 0 <= u < 0.35:
                a = (1 - u / 0.35) * (0.55 if u < 0.06 or 0.12 < u < 0.18 else 0.25)
                img = Image.blend(img, Image.new("RGB", (W, H), (230, 235, 255)), a); d = ImageDraw.Draw(img)
    return img

def header(img, sub="CHUVA MÉDIA POR ANO"):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 150), fill=INK)
    d.text((W / 2, 54), "OS LUGARES MAIS CHUVOSOS DO MUNDO", font=F("an", 58), fill=WHITE, anchor="mm")
    d.text((W / 2, 114), sub, font=BE(42), fill=CYAN, anchor="mm")

# ---------- pluviômetro / andarômetro ----------
TX0, TX1, TY0, TY1 = 880, 1010, 420, 1640
def ty(m, mmax): return TY1 - (TY1 - TY0) * m / mmax
def gauge(img, t, cur_m, mmax=12.5, prevs=(), gold=False, qmark=False, step=3):
    d = ImageDraw.Draw(img)
    # prédio atrás do pluviômetro (1 andar = 3 m)
    bx0, bx1 = 812, 870
    nfl = int(mmax // 3)
    for f in range(nfl):
        y0, y1 = ty((f + 1) * 3, mmax), ty(f * 3, mmax)
        d.rectangle((bx0, y0 + 2, bx1, y1), fill=(60, 66, 86), outline=(30, 34, 50), width=2)
        for wx in (bx0 + 10, bx0 + 34):
            wy = (y0 + y1) / 2 - 18
            d.rectangle((wx, wy, wx + 16, wy + 36), fill=(255, 220, 120) if (f + wx) % 2 else (90, 110, 150))
        d.text((bx0 - 8, (y0 + y1) / 2), f"{f + 1}º", font=BE(30), fill=(200, 210, 235), anchor="rm")
    d.text((bx0 - 2, ty(nfl * 3, mmax) - 28), "ANDAR", font=BE(26), fill=(200, 210, 235), anchor="lm")
    # tubo de vidro
    glass = Image.new("RGBA", (TX1 - TX0, TY1 - TY0 + 40), (200, 225, 255, 50)); img.paste(glass, (TX0, TY0 - 20), glass)
    d = ImageDraw.Draw(img)
    if cur_m > 0:
        yy = ty(min(cur_m, mmax), mmax)
        col = (255, 196, 40) if gold else WATER
        d.rectangle((TX0 + 6, yy, TX1 - 6, TY1), fill=col)
        for i in range(6):
            x = TX0 + 6 + i * 22; d.arc((x, yy - 8 + 4 * math.sin(t * 6 + i), x + 22, yy + 8 + 4 * math.sin(t * 6 + i)), 180, 360, fill=WHITE, width=3)
    d.rounded_rectangle((TX0, TY0 - 20, TX1, TY1 + 10), 18, outline=(220, 235, 255), width=5)
    d.polygon([(TX0 - 30, TY0 - 70), (TX1 + 30, TY0 - 70), (TX1, TY0 - 18), (TX0, TY0 - 18)], fill=(200, 215, 235), outline=(120, 135, 160))
    for m in range(0, int(mmax) + 1, 1 if mmax < 15 else 2):
        y = ty(m, mmax); big = m % step == 0
        d.line((TX1 - (34 if big else 18), y, TX1 - 4, y), fill=WHITE, width=3 if big else 2)
        if big: d.text((TX1 + 12, y), f"{m} m", font=BE(34), fill=WHITE, anchor="lm", stroke_width=2, stroke_fill=INK)
    y = ty(MAN / 1000, mmax)
    for x in range(TX0 - 70, TX1 + 6, 20): d.line((x, y, x + 10, y), fill=(120, 230, 140), width=5)
    img.paste(flag("br", 40), (TX0 - 64, int(y + 8)))
    d.text((TX0 - 20, y + 22), "MANAUS", font=BE(26), fill=(140, 240, 160), anchor="lm")
    for p in prevs:
        yy = ty(p, mmax); d.line((TX0 + 4, yy, TX1 - 4, yy), fill=(255, 255, 255), width=2)
    if qmark: d.text(((TX0 + TX1) / 2, ty(11.9, mmax)), "?", font=F("an", 110), fill=GOLD_, anchor="mm", stroke_width=6, stroke_fill=INK)

# ---------- para-brisa com limpador ----------
WX0, WY0, WX1, WY1 = 40, 400, 790, 1030
WW, WH = WX1 - WX0, WY1 - WY0
def _wmask():
    m = Image.new("L", (WW, WH), 0); dm = ImageDraw.Draw(m)
    dm.rounded_rectangle((0, 0, WW, WH), 60, fill=255); dm.polygon([(0, 0), (60, 0), (0, 120)], fill=0); dm.polygon([(WW, 0), (WW - 60, 0), (WW, 120)], fill=0)
    return m
WMASK = _wmask()
_glass = {}
def droplets(seed, n):
    k = (seed, n)
    if k not in _glass:
        r = random.Random(seed); lay = Image.new("RGBA", (WW, WH), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(n):
            x = r.uniform(0, WW); y = r.uniform(0, WH); rr = r.uniform(5, 16)
            dl.ellipse((x - rr, y - rr, x + rr, y + rr * 1.2), fill=(220, 235, 255, 120), outline=(255, 255, 255, 200), width=2)
            dl.ellipse((x - rr * 0.4, y - rr * 0.6, x, y - rr * 0.2), fill=(255, 255, 255, 220))
        _glass[k] = lay
    return _glass[k]
PIV = (WW / 2, WH + 40); LEN = WH + 10
def windshield(img, t, t0, fk, foc=(0.5, 0.5), rank=None, gold=False, wipe=0.35, label=None, qm=False):
    """Foto num para-brisa embaçado: o limpador passa em t0+wipe e revela; gotas voltam aos poucos."""
    u = back((t - t0) / 0.4)
    if u <= 0.01: return
    clear = photo(fk, WW, WH, foc).copy()
    if qm: clear = clear.filter(ImageFilter.GaussianBlur(26))
    s = 1 + 0.05 * min(1, max(0, t - t0) / 5)
    z = clear.resize((int(WW * s), int(WH * s))); ox, oy = (z.width - WW) // 2, (z.height - WH) // 2; clear = z.crop((ox, oy, ox + WW, oy + WH))
    fog = clear.filter(ImageFilter.GaussianBlur(22)); fog = Image.blend(fog, Image.new("RGB", (WW, WH), (170, 185, 205)), 0.45)
    fog.paste(droplets(int(t0 * 10) % 97, 140), (0, 0), droplets(int(t0 * 10) % 97, 140))
    tw = t - t0 - wipe                     # varredura: 0..0.5 s vai, 0.5..1.0 volta
    if tw < 0: ang = 0; swept = 0
    elif tw < 1.0: ang = math.sin(math.pi * min(1, tw)) * 160; swept = min(1, tw / 0.5)
    else: ang = 0; swept = 1
    if swept >= 1:
        out = clear.copy(); dd = min(1, max(0, tw - 1.0) / 6)
        n = int(10 + 60 * dd); out.paste(droplets(int(t0 * 10) % 97 + 1, n), (0, 0), droplets(int(t0 * 10) % 97 + 1, n))
    else:
        out = fog.copy()
        if swept > 0:
            m = Image.new("L", (WW, WH), 0); dm = ImageDraw.Draw(m)
            a1 = 190; a2 = 190 + 160 * swept
            dm.pieslice((PIV[0] - LEN, PIV[1] - LEN, PIV[0] + LEN, PIV[1] + LEN), a1, a2, fill=255)
            out.paste(clear, (0, 0), m)
    d = ImageDraw.Draw(out)
    # braço do limpador
    a = math.radians(190 + ang)
    ex, ey = PIV[0] + LEN * math.cos(a), PIV[1] + LEN * math.sin(a)
    d.line((PIV[0], PIV[1], ex, ey), fill=(25, 25, 30), width=16)
    d.line((PIV[0] + (ex - PIV[0]) * 0.25, PIV[1] + (ey - PIV[1]) * 0.25, ex, ey), fill=(55, 55, 62), width=8)
    if rank is not None:
        d.ellipse((WW - 170, 40, WW - 40, 170), fill=GOLD_ if gold else WHITE, outline=INK, width=6)
        d.text((WW - 105, 106), f"{rank}", font=F("an", 84), fill=INK, anchor="mm")
    if qm: d.text((WW / 2, WH / 2), "?", font=F("an", 300), fill=WHITE, anchor="mm", stroke_width=10, stroke_fill=INK)
    sc = 0.8 + 0.2 * u
    card = Image.new("RGBA", (WW + 40, WH + 40), (0, 0, 0, 0)); dc = ImageDraw.Draw(card)
    dc.rounded_rectangle((0, 0, WW + 39, WH + 39), 76, fill=(20, 20, 24, 255))
    card.paste(out, (20, 20), WMASK)
    card = card.resize((int(card.width * sc), int(card.height * sc)), Image.BICUBIC)
    x = WX0 - 20 + (WW + 40 - card.width) / 2 + (1 - u) * -300; y = WY0 - 20 + (WH + 40 - card.height) / 2
    shadow(img, (x, y, x + card.width, y + card.height), r=60, blur=20)
    img.paste(card, (int(x), int(y)), card)
    lab = label if label is not None else NOMES.get(fk)
    if not qm:
        ImageDraw.Draw(img).text((WX0 + WW / 2, WY1 + 40), ((lab + "  ·  ") if lab else "") + cred(fk), font=IN(19), fill=WHITE, anchor="mm")

def nameplate(img, t, t0, name, where, fl, gold=False):
    u = back((t - t0 - 0.1) / 0.4)
    if u <= 0: return
    d = ImageDraw.Draw(img); x0 = 50 + (1 - u) * 800
    f = F("an", 100)
    while d.textlength(name, font=f) > 1000: f = F("an", f.size - 4)
    d.text((x0, 228), name, font=f, fill=GOLD_ if gold else WHITE, anchor="lm", stroke_width=7, stroke_fill=INK)
    img.paste(flag(fl, 62), (int(x0), 300)); d.text((x0 + 78, 324), where, font=BE(46), fill=WHITE, anchor="lm", stroke_width=3, stroke_fill=INK)

def rainbox(img, t, cur, mm, gold=False, show=True, tsel=None):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 40, 1120, 790, 1500
    pan = Image.new("RGBA", (x1 - x0, y1 - y0), (10, 16, 36, 220)); img.paste(pan, (x0, y0), pan)
    d.rounded_rectangle((x0, y0, x1, y1), 22, outline=GOLD_ if gold else CYAN, width=5)
    d.text((x0 + 30, y0 + 44), "CHUVA POR ANO", font=BE(48), fill=CYAN, anchor="lm")
    d.text((x0 + 430, y0 + 145), fmt(cur), font=F("an", 140), fill=GOLD_ if gold else WHITE, anchor="rm")
    d.text((x0 + 446, y0 + 168), "mm", font=F("an", 70), fill=CYAN, anchor="lm")
    d.text((x1 - 30, y0 + 44), f"= {fm(cur / 1000)} m", font=BE(52), fill=WHITE, anchor="rm")
    if show and tsel is not None and t > tsel:
        v = back((t - tsel) / 0.3); bw = int((x1 - x0 - 60) * max(0.05, v))
        d.rounded_rectangle(((x0 + x1) / 2 - bw / 2, y0 + 262, (x0 + x1) / 2 + bw / 2, y0 + 350), 16, fill=GREEN)
        if v > 0.6:
            img.paste(flag("br", 54), (x0 + 46, y0 + 285))
            d.text((x0 + 116, y0 + 306), f"{fm(mm / MAN)}× A CHUVA DE MANAUS", font=F("an", 50), fill=WHITE, anchor="lm")

def stamp(img, t, t0, txt, cx=420, cy=640, ang=-8, col=RED, sz=66):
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

def counting(t, tn, v0, v1, dur=1.6):
    return v0 + (v1 - v0) * ease2((t - tn) / dur) if t > tn else v0

CAPY = 1790
def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    a = A[k - 1]
    def fn(t, Dd):
        gold = a[0] == 1
        tn = max(0.7, WD.first_num(k, 1.4) - 0.4)
        cur = counting(t, tn, 0, a[4])
        img = bgimg(t, [0.0] if gold else [])
        header(img)
        gauge(img, t, cur / 1000, 12.5, [x[4] / 1000 for x in A[:k - 1]], gold)
        nameplate(img, t, 0.0, a[1], a[2], a[3], gold)
        windshield(img, t, 0.05, a[5], a[8], a[0], gold, label=a[9])
        rainbox(img, t, cur, a[4], gold, True, tn + 1.65)
        tc = WD.time_of(k, a[6], Dd - 1.3) - 0.08
        stamp(img, t, tc, a[7], sz=52 if len(a[7]) > 16 else 62, cy=980, cx=420)
        if gold:
            tg = WD.time_of(10, "primeiro", 0.3) + 0.5
            stamp(img, t, tg, "Nº 1 DO MUNDO", cx=330, cy=540, ang=6, col=(200, 140, 0), sz=80)
        WD.caption(img, k, t, CAPY)
        return img
    return fn

def s_hook(t, Dd):
    tn = WD.time_of(0, "não", 0.9) - 0.05
    tq = WD.time_of(0, "quatro", 2.6) - 0.1
    tl = WD.time_of(0, "limpador", 4.2) - 0.2
    img = bgimg(t, [0.0, tl]); header(img)
    gauge(img, t, MAN / 1000 if t > tq else 0, 12.5, (), False, qmark=t > tq)
    d = ImageDraw.Draw(img)
    u = back((t + 0.3) / 0.35)
    d.text((50, 228), "O LUGAR MAIS CHUVOSO", font=F("an", 86 * max(0.05, u)), fill=WHITE, anchor="lm", stroke_width=7, stroke_fill=INK)
    d.text((50, 322), "DA TERRA É...?", font=F("an", 80 * max(0.05, u)), fill=GOLD_, anchor="lm", stroke_width=6, stroke_fill=INK)
    if t < tl:
        windshield(img, t, -1.0, "ma", (0.5, 0.5), None, False, wipe=0.0)
        if t > tn:
            d = ImageDraw.Draw(img); v = ease((t - tn) / 0.2)
            cx, cy = WX0 + WW / 2, WY0 + WH / 2; r = 230 * v
            d.line((cx - r, cy - r * 0.7, cx + r, cy + r * 0.7), fill=RED, width=34); d.line((cx - r, cy + r * 0.7, cx + r, cy - r * 0.7), fill=RED, width=34)
            stamp(img, t, tn, "NÃO É A AMAZÔNIA!", cx=420, cy=980, ang=-6, sz=70)
    else:
        windshield(img, t, tl, "mw", (0.5, 0.5), "?", True, wipe=0.15, qm=True)
    if t > tq:
        v = back((t - tq) / 0.3)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((40, 1120, 790, 1500), 22, fill=(10, 16, 36), outline=GOLD_, width=5)
        d.text((415, 1240), "4× MAIS CHUVA", font=F("an", 110 * max(0.05, v)), fill=GOLD_, anchor="mm")
        d.text((415, 1380), "QUE EM MANAUS", font=F("an", 90 * max(0.05, v)), fill=WHITE, anchor="mm")
    WD.caption(img, 0, t, CAPY)
    return img

def s_twist(t, Dd):
    tr = WD.time_of(11, "recorde", 1.0) - 0.1
    tv = WD.time_of(11, "vinte", 2.4) - 0.3
    tp = WD.time_of(11, "pontes", 4.0) - 0.2
    img = bgimg(t, [tv + 1.4]); header(img, "RECORDE MUNDIAL EM 12 MESES · 1860–1861")
    cur = counting(t, tv, 11.87, 26.47, 1.4)
    gauge(img, t, cur, 28, [x[4] / 1000 for x in A], True, step=6)
    nameplate(img, t, -1, "CHERRAPUNJI", "MEGHALAYA · ÍNDIA", "in")
    if t < tp:
        windshield(img, t, -1, "nk", (0.5, 0.5), None, False, wipe=0.0, label="Cachoeira Nohkalikai")
        stamp(img, t, tr, "RECORDE MUNDIAL · OMM", cx=420, cy=980, ang=-6, sz=58)
    else:
        windshield(img, t, tp, "rb", (0.5, 0.5), None, False, wipe=0.2)
        stamp(img, t, tp + 0.9, "PONTE DE RAÍZES VIVAS", cx=420, cy=980, ang=-5, col=GREEN, sz=56)
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 40, 1120, 790, 1500
    pan = Image.new("RGBA", (x1 - x0, y1 - y0), (10, 16, 36, 220)); img.paste(pan, (x0, y0), pan)
    d.rounded_rectangle((x0, y0, x1, y1), 22, outline=GOLD_, width=5)
    d.text((x0 + 30, y0 + 44), "CHUVA EM 1 ANO SÓ", font=BE(48), fill=CYAN, anchor="lm")
    d.text((x0 + 470, y0 + 160), fm(cur), font=F("an", 150), fill=GOLD_, anchor="rm")
    d.text((x0 + 486, y0 + 180), "metros", font=F("an", 64), fill=CYAN, anchor="lm")
    if t > tv + 1.4:
        d.text(((x0 + x1) / 2, y0 + 310), "QUASE 9 ANDARES DE ÁGUA", font=F("an", 60), fill=WHITE, anchor="mm")
    WD.caption(img, 11, t, CAPY)
    return img

def s_cta(t, Dd):
    img = bgimg(t, []); header(img)
    d = ImageDraw.Draw(img)
    u = back(t / 0.4)
    d.text((W / 2, 250), "MORARIA ONDE CHOVE", font=F("an", 90 * max(0.01, u)), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=INK)
    d.text((W / 2, 360), "QUASE TODO DIA?", font=F("an", 110 * max(0.01, u)), fill=GOLD_, anchor="mm", stroke_width=8, stroke_fill=INK)
    ph = photo("mw", 900, 520)
    shadow(img, (90, 450, 990, 970), r=20, blur=18)
    img.paste(ph, (90, 450)); d = ImageDraw.Draw(img)
    d.rectangle((90, 450, 990, 970), outline=WHITE, width=6)
    d.text((540, 995), "Mawsynram, Índia · 11.871 mm/ano · " + cred("mw"), font=IN(18), fill=WHITE, anchor="mm")
    for i, (lab, key, td, col) in enumerate([("SIM", "sim", 2.2, GREEN), ("NÃO", "não", 2.6, RED)]):
        a0 = WD.time_of(12, key, td) - 0.15
        if t < a0: continue
        s = back((t - a0) / 0.3)
        if s < 0.05: continue
        cx = 300 + i * 480; cy = 1180; w2 = 200 * s; h2 = 100 * s
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), 30, fill=col, outline=WHITE, width=6)
        d.text((cx, cy), lab, font=F("an", int(120 * s)), fill=WHITE, anchor="mm")
    tc = WD.time_of(12, "comenta", 3.0) - 0.1
    if t > tc: d.text((W / 2, 1400), "COMENTA AÍ", font=F("an", 110), fill=GOLD_, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    tr = WD.time_of(12, "rankeado", 3.6) - 0.3
    if t > tr: d.text((W / 2, 1530), "SEGUE O RANKEADO BR", font=BE(84), fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=INK)
    d.text((W / 2, 1880), "Chuva média anual: WorldAtlas · Earth.com · Weather Underground (C. Burt) · recorde: OMM", font=IN(18), fill=WHITE, anchor="mm")
    d.text((W / 2, 1905), "Manaus: Climatempo (média 30 anos) · fotos: ver descrição", font=IN(18), fill=WHITE, anchor="mm")
    WD.caption(img, 12, t, CAPY)
    return img

def stills(durs):
    out = [(k, durs[k] * 0.75) for k in range(13)]
    out += [(0, 0.0), (0, 0.5), (0, 1.0), (0, durs[0] - 0.3), (1, 0.3), (1, 0.6), (1, 1.0), (11, 1.5), (11, durs[11] - 0.3), (12, durs[12] - 0.2)]
    return out

if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
