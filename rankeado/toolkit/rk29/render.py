import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
import numpy as np

# Estilo PORTO + CONTÊINER + "DE CADA 100": porto ao entardecer, guindaste desce um contêiner verde e amarelo
# com o nº da posição; as portas abrem e revelam a foto do produto; embaixo, 100 mini-contêineres (o mundo)
# vão ficando verde-amarelos até a fatia do Brasil, com o % contando. Nº 1 = contêiner DOURADO.
D = "/home/claude/rk29/"
WD = Words(D)
def BE(sz): return ImageFont.truetype(FD + "BebasNeue-Regular.ttf", max(8, int(sz)))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json"))
GRN = (0, 132, 61); GRN2 = (0, 96, 44); YEL = (255, 214, 0); BLUE = (0, 39, 118); RED = (220, 38, 38); INK = (10, 22, 40)
GOLDC = (232, 182, 40); GOLD2 = (176, 128, 18)
CNT = 0.9
# rank, nome, sub, %, foto, palavra-carimbo, carimbo
A = [
 (10, "ALGODÃO", "DAS EXPORTAÇÕES DO MUNDO", 28, "algodao", "daqui", "SAI DAQUI!"),
 (9, "CELULOSE", "DAS EXPORTAÇÕES DO MUNDO", 29, "celulose", "papel", "O PAPEL DO MUNDO"),
 (8, "FUMO", "DAS EXPORTAÇÕES DO MUNDO", 31, "tabaco", "sul", "96% NO SUL"),
 (7, "CARNE BOVINA", "DAS EXPORTAÇÕES DO MUNDO", 31, "carne", "maior", "MAIOR PRODUTOR TAMBÉM"),
 (6, "CAFÉ", "DAS EXPORTAÇÕES DO MUNDO", 31, "cafe", "sexto", "SÓ O 6º!"),
 (5, "FRANGO", "DAS EXPORTAÇÕES DO MUNDO", 36, "frango", "três", "1 EM CADA 3"),
 (4, "AÇÚCAR", "DAS EXPORTAÇÕES DO MUNDO", 56, "acucar", "metade", "MAIS DA METADE!"),
 (3, "SOJA", "DAS EXPORTAÇÕES DO MUNDO", 59, "soja", "seis", "6 DE CADA 10"),
 (2, "SUCO DE LARANJA", "DAS EXPORTAÇÕES DO MUNDO", 74, "laranja", "três", "3 DE CADA 4"),
 (1, "NIÓBIO", "DA PRODUÇÃO DO MUNDO", 94, "niobio", "planeta", "94% DO PLANETA"),
]
LEG = {"algodao": "algodão", "celulose": "plantação de eucalipto (vira celulose)", "tabaco": "folhas de fumo secando", "carne": "gado nelore",
       "cafe": "colheita de café", "frango": "carne de frango", "acucar": "colheita de cana (açúcar)", "soja": "colheita de soja", "laranja": "suco de laranja", "niobio": "cristais de nióbio"}
def cred(fk):
    m = META[fk]
    return "foto: Pixabay" if m.get("src") == "Pixabay" else f"foto: {m.get('artist','')} · {m.get('license','')}"

# ---------- fundo: porto ao entardecer ----------
SEA = 1560
_bg = None
def bgbase():
    global _bg
    if _bg is None:
        img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
        for y in range(0, SEA, 3): d.rectangle((0, y, W, y + 3), fill=mixc((16, 30, 70), (240, 130, 70), (y / SEA) ** 1.6))
        g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse((700, 1250, 1200, 1750), fill=150)
        img.paste((255, 200, 120), (0, 0), g.filter(ImageFilter.GaussianBlur(80))); d = ImageDraw.Draw(img)
        d.ellipse((840, 1400, 1060, 1620), fill=(255, 214, 140))
        # pilhas de contêineres e guindastes no horizonte
        r = random.Random(7); x = 0
        cols = [(60, 40, 60), (80, 44, 50), (50, 50, 72), (70, 56, 50)]
        while x < W:
            w = r.randint(70, 120); n = r.randint(1, 4)
            for j in range(n): d.rectangle((x, SEA - 34 * (j + 1), x + w, SEA - 34 * j - 3), fill=r.choice(cols))
            x += w + r.randint(2, 10)
        for cx in (130, 520, 930):
            d.rectangle((cx, SEA - 330, cx + 14, SEA - 40), fill=(40, 30, 50)); d.rectangle((cx + 90, SEA - 330, cx + 104, SEA - 40), fill=(40, 30, 50))
            d.rectangle((cx - 60, SEA - 340, cx + 200, SEA - 322), fill=(40, 30, 50))
        for y in range(SEA, H, 3): d.rectangle((0, y, W, y + 3), fill=mixc((40, 52, 92), (8, 16, 36), (y - SEA) / (H - SEA)))
        d.rectangle((0, SEA, W, SEA + 6), fill=(255, 190, 120))
        _bg = img
    return _bg
def bgimg(t):
    img = bgbase().copy(); d = ImageDraw.Draw(img)
    for i in range(5):   # brilho na água
        y = SEA + 16 + i * 22; x = 950 + 30 * math.sin(t * 2 + i * 1.3); w = 110 - i * 14
        if w > 10: d.rectangle((x - w / 2, y, x + w / 2, y + 4), fill=(255, 200, 130))
    # navio cargueiro passando devagar
    sx = 1180 - (t * 22) % 1500
    d.polygon([(sx, 1650), (sx + 420, 1650), (sx + 390, 1700), (sx + 30, 1700)], fill=(18, 20, 34))
    for j in range(5): d.rectangle((sx + 60 + j * 60, 1612, sx + 112 + j * 60, 1650), fill=[(150, 40, 40), (30, 90, 60), (40, 60, 120), (160, 120, 30), (90, 40, 90)][j])
    d.rectangle((sx + 350, 1580, sx + 395, 1650), fill=(230, 230, 230))
    return img

def header(img, done):
    d = ImageDraw.Draw(img); d.rectangle((0, 0, W, 132), fill=GRN)
    d.rectangle((0, 132, W, 142), fill=YEL)
    d.text((W / 2, 50), "O BRASIL É Nº 1 DO MUNDO EM...", font=F("an", 60), fill=WHITE, anchor="mm")
    d.text((W / 2, 106), "FATIA DO MUNDO QUE SAI DAQUI", font=BE(40), fill=YEL, anchor="mm")
    # placar: 10 mini-contêineres
    for i in range(10):
        rk = 10 - i; x = 70 + i * 96; on = rk in done
        c = (GOLDC if rk == 1 else GRN) if on else (36, 44, 66)
        d.rounded_rectangle((x, 154, x + 80, 196), 6, fill=c, outline=YEL if on else (80, 90, 120), width=3)
        d.text((x + 40, 176), f"{rk}º", font=BE(34), fill=WHITE if on else (130, 140, 170), anchor="mm")

# ---------- guindaste + contêiner ----------
CX0, CX1, CY0, CY1 = 70, 1010, 300, 890
CW, CH = CX1 - CX0, CY1 - CY0
_pc = {}
def photo(fk, w, h):
    k = (fk, w, h)
    if k not in _pc:
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        if im.height > im.width * 0.9 or fk == "niobio":   # vertical ou com objeto largo: inteira com fundo desfocado
            bg = ImageEnhance.Brightness(cover(im, w, h).filter(ImageFilter.GaussianBlur(26))).enhance(0.7)
            q = min(w / im.width, h / im.height); r = im.resize((int(im.width * q), int(im.height * q)), Image.LANCZOS)
            bg.paste(r, ((w - r.width) // 2, (h - r.height) // 2)); im = bg
        else: im = cover(im, w, h)
        _pc[k] = ImageEnhance.Color(im).enhance(1.1)
    return _pc[k]
def door(w, h, gold, rank, side):
    im = Image.new("RGB", (max(1, w), h), GOLDC if gold else GRN); d = ImageDraw.Draw(im)
    c2 = GOLD2 if gold else GRN2
    for x in range(0, w, 26): d.rectangle((x, 0, x + 9, h), fill=c2)
    d.rectangle((0, 0, w, 10), fill=c2); d.rectangle((0, h - 10, w, h), fill=c2)
    if w > 60:
        for xx in (w * 0.3, w * 0.7):
            d.rectangle((xx - 6, 10, xx + 6, h - 10), fill=(60, 64, 70))
    return im
def crane(img, cy):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 214, W, 240), fill=(250, 190, 30)); d.rectangle((0, 214, W, 220), fill=(255, 230, 120))
    for x in range(0, W, 60): d.line((x, 240, x + 30, 214), fill=(190, 130, 10), width=4)
    d.rectangle((W / 2 - 70, 236, W / 2 + 70, 262), fill=(60, 64, 74))
    for dx in (-200, 200):
        d.line((W / 2 + dx * 0.25, 262, W / 2 + dx, cy), fill=(30, 30, 36), width=5)
def container(img, t, y_off, open_u, fk, rank, gold=False, shake=0.0, xmark=0.0, qmark=False):
    ox = int(shake * math.sin(t * 70)); y0 = CY0 + y_off
    crane(img, y0)
    shadow(img, (CX0 + ox, y0, CX1 + ox, y0 + CH), r=10, blur=24, alpha=150)
    d = ImageDraw.Draw(img); fr = GOLD2 if gold else GRN2
    d.rectangle((CX0 + ox, y0, CX1 + ox, y0 + CH), fill=fr)
    for cx in (CX0, CX1 - 40):
        for cy in (y0, y0 + CH - 40): d.rectangle((cx + ox, cy, cx + 40 + ox, cy + 40), fill=(50, 50, 56))
    ix0, iy0, iw, ih = CX0 + 24 + ox, y0 + 24, CW - 48, CH - 48
    if open_u > 0 and fk:
        ph = photo(fk, iw, ih).copy()
        if xmark > 0:
            dp = ImageDraw.Draw(ph); u = ease(xmark); L = 220 * u
            dp.line((iw / 2 - L, ih / 2 - L, iw / 2 + L, ih / 2 + L), fill=RED, width=34); dp.line((iw / 2 - L, ih / 2 + L, iw / 2 + L, ih / 2 - L), fill=RED, width=34)
        img.paste(ph, (ix0, iy0))
        d = ImageDraw.Draw(img); d.rectangle((ix0, iy0 + ih - 34, ix0 + iw, iy0 + ih), fill=(0, 0, 0))
        d.text((ix0 + 12, iy0 + ih - 17), (LEG.get(fk, "") + "  ·  " + cred(fk)).upper(), font=IN(20), fill=(230, 230, 230), anchor="lm")
    else:
        img.paste((8, 10, 14), (ix0, iy0, ix0 + iw, iy0 + ih))
    u = ease2(open_u); dw = int((iw / 2) * (1 - u))
    if dw > 2:
        L = door(dw, ih, gold, rank, 0); img.paste(L, (ix0, iy0)); R_ = door(dw, ih, gold, rank, 1); img.paste(R_, (ix0 + iw - dw, iy0))
        d = ImageDraw.Draw(img)
        if u < 0.05:
            txt = "?" if qmark else f"{rank}º"
            d.text((ix0 + iw / 2, iy0 + ih / 2 - 30), txt, font=F("an", 300), fill=YEL if not gold else WHITE, anchor="mm", stroke_width=10, stroke_fill=(0, 60, 30) if not gold else GOLD2)
            d.text((ix0 + iw / 2, iy0 + ih - 70), "BRASIL · EXPORT", font=BE(64), fill=WHITE, anchor="mm")
        else:
            d.line((ix0 + dw, iy0, ix0 + dw, iy0 + ih), fill=(20, 20, 20), width=6); d.line((ix0 + iw - dw, iy0, ix0 + iw - dw, iy0 + ih), fill=(20, 20, 20), width=6)

def nameplate(img, t, t0, name, gold=False):
    a = ease((t - t0) / 0.3)
    if a <= 0: return
    d = ImageDraw.Draw(img); y = 960
    sz = 118
    while d.textlength(name, font=F("an", sz)) > 900: sz -= 6
    w = d.textlength(name, font=F("an", sz)) + 80
    x0 = W / 2 - w / 2 * a; x1 = W / 2 + w / 2 * a
    d.rounded_rectangle((x0, y - 70, x1, y + 72), 20, fill=GOLDC if gold else (255, 255, 255), outline=GRN if not gold else WHITE, width=8)
    if a > 0.7: d.text((W / 2, y + 2), name, font=F("an", sz), fill=GRN if not gold else WHITE, anchor="mm", stroke_width=0 if not gold else 4, stroke_fill=GOLD2)

GX, GY, GC = 72, 1086, 44
def grid(img, n, gold=False, qmark=False):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((GX - 22, GY - 66, GX + 10 * GC + 12, GY + 10 * GC + 12), 18, fill=(10, 18, 40))
    d.text((GX + 5 * GC - 5, GY - 36), "DE CADA 100 NO MUNDO", font=BE(42), fill=WHITE, anchor="mm")
    for i in range(100):
        r, c = divmod(i, 10); x = GX + c * GC; y = GY + r * GC
        on = i < n
        col = (GOLDC if gold else (GRN if (r + c) % 2 == 0 else (20, 150, 75))) if on else (44, 52, 78)
        d.rectangle((x, y, x + GC - 6, y + GC - 6), fill=col)
        if on: d.rectangle((x + 4, y + 4, x + GC - 10, y + 10), fill=YEL if not gold else (255, 240, 170))
def pct(img, t, t0, v, sub, gold=False, qmark=False):
    d = ImageDraw.Draw(img); u = min(1, max(0, (t - t0) / CNT)); n = int(round(v * ease(u)))
    cx = 790
    if qmark and u <= 0: txt = "?%"
    else: txt = f"{n}%"
    sz = 210 * (1 + 0.12 * max(0, 1 - (t - t0 - CNT) / 0.25)) if t > t0 + CNT else 210
    d.text((cx, 1250), txt, font=F("an", sz), fill=(GOLDC if gold else YEL), anchor="mm", stroke_width=10, stroke_fill=(0, 40, 20))
    d.text((cx, 1400), sub, font=BE(40), fill=WHITE, anchor="mm")
    return n
def stamp(img, t, t0, txt, cx=540, cy=600, ang=-8, col=RED, sz=86):
    if t < t0: return
    u = (t - t0) / 0.2; s = 1 + 1.2 * (1 - ease(u)) if u < 1 else 1
    f = F("an", sz); tw = ImageDraw.Draw(img).textlength(txt, font=f)
    lay = Image.new("RGBA", (int(tw + 80), sz + 70), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((6, 6, lay.width - 6, lay.height - 6), 14, outline=col + (255,), width=10, fill=(255, 255, 255, 235))
    dl.text((lay.width / 2, lay.height / 2), txt, font=f, fill=col + (255,), anchor="mm")
    lay = lay.rotate(ang, expand=True, resample=Image.BICUBIC)
    if s != 1: lay = lay.resize((int(lay.width * s), int(lay.height * s)), Image.BICUBIC)
    img.paste(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)), lay)

CAPY = 1760
def footer(img, txt="% = fatia das exportações mundiais em 2025 (Harven/USDA) · nióbio: produção (ANM)"):
    ImageDraw.Draw(img).text((W / 2, 1895), txt, font=IN(20), fill=(200, 210, 230), anchor="mm")

def drop(t):   # contêiner descendo do céu
    u = t / 0.55
    return int(-1100 * (1 - back(u))) if u < 1 else 0

def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    a = A[k - 1]; rk, name, sub, v, fk, kw, st = a; gold = rk == 1
    def fn(t, Dd):
        img = bgimg(t); done = {r for r, *_ in A[:k - 1]}
        if gold:
            to = WD.time_of(10, "nióbio!", 0.76) - 0.05
            yo = drop(t); sh = 6 if t < to else 0
            container(img, t, yo, (t - to) / 0.35, fk, rk, gold=True, shake=sh)
            if t > to: done = done | {1}
            header(img, done)
            nameplate(img, t, to, name, gold=True)
        else:
            header(img, done | ({rk} if t > 1.0 else set()))
            container(img, t, drop(t), (t - 0.55) / 0.4, fk, rk)
            nameplate(img, t, WD.time_of(k, name.split()[0].lower(), 0.5) - 0.1, name)
        t0 = WD.first_num(k, 1.0) - 0.1
        n = pct(img, t, t0, v, sub, gold)
        grid(img, n, gold)
        tk = WD.time_of(k, kw, Dd - 1.2) - 0.08
        if k == 9: tk = [w["t0"] for w in WD.W[9] if w["w"].lower().strip(",.:!") == "três"][0] - 0.08
        stamp(img, t, tk, st, cx=600, cy=760, sz=80 if len(st) < 16 else 66)
        if gold:
            ta = WD.time_of(10, "araxá", 4.5) - 0.1
            if t > ta:
                d = ImageDraw.Draw(img); u = back((t - ta) / 0.3); w = 300 * max(0.05, u)
                d.rounded_rectangle((540 - w, 1450, 540 + w, 1530), 20, fill=BLUE, outline=YEL, width=5)
                if u > 0.6: d.text((540, 1490), "📍 ARAXÁ · MINAS GERAIS".replace("📍 ", ""), font=BE(56), fill=WHITE, anchor="mm")
        footer(img)
        WD.caption(img, k, t, CAPY); return img
    return fn

def s_hook(t, Dd):
    img = bgimg(t); header(img, set())
    tc = WD.time_of(0, "café!", 3.8) - 0.12; tn = WD.time_of(0, "noventa", 1.8) - 0.1
    container(img, t, 0, (t - tc) / 0.25, "cafe", 0, shake=7 if t < tc else 0, xmark=(t - tc - 0.1) / 0.2, qmark=True)
    nameplate(img, t, -1.0, "O QUE É?")
    n = pct(img, t, tn, 94, "DE TUDO NO MUNDO", qmark=True)
    grid(img, n)
    stamp(img, t, tc + 0.1, "NÃO É CAFÉ!", cy=600, sz=110)
    footer(img)
    WD.caption(img, 0, t, CAPY); return img

USOS = [("carro", "CARRO"), ("ponte", "PONTE"), ("gasoduto", "GASODUTO"), ("turbina", "TURBINA DE AVIÃO"), ("ressonância", "RESSONÂNCIA MAGNÉTICA")]
def s_twist(t, Dd):
    img = bgimg(t); header(img, set(range(1, 11)))
    container(img, t, 0, 1, "niobio", 1, gold=True)
    nameplate(img, t, 0.0, "PRA QUE SERVE?", gold=True)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((50, 1030, 1030, 1540), 18, fill=(10, 18, 40))
    tf = WD.time_of(11, "forte:", 2.4) - 0.1
    d.text((540, 1080), "UM POUQUINHO DE NIÓBIO = AÇO MAIS FORTE", font=BE(46), fill=YEL, anchor="mm")
    for i, (w_, lab) in enumerate(USOS):
        tw = WD.time_of(11, w_, 3 + i) - 0.08
        if t < tw: continue
        u = back((t - tw) / 0.25); col = i % 2; row = i // 2
        if i == 4: cx, cy, wd = 540, 1460, 440
        else: cx, cy, wd = 300 + col * 480, 1180 + row * 130, 210
        w = wd * max(0.05, u)
        d.rounded_rectangle((cx - w, cy - 50, cx + w, cy + 50), 22, fill=GRN, outline=YEL, width=5)
        if u > 0.6: d.text((cx, cy), "✔ " .replace("✔ ", "") + lab, font=F("an", 62 if i < 4 else 56), fill=WHITE, anchor="mm")
    stamp(img, t, tf, "AÇO MAIS FORTE", cx=600, cy=760, sz=84)
    footer(img, "Usos do nióbio: CBMM / ANM / USGS")
    WD.caption(img, 11, t, CAPY); return img

def s_cta(t, Dd):
    img = bgimg(t); header(img, set(range(1, 11)))
    container(img, t, 0, 1, "niobio", 1, gold=True)
    nameplate(img, t, 0.0, "VOCÊ SABIA?", gold=True)
    d = ImageDraw.Draw(img)
    tc = WD.time_of(12, "sim", 2.2) - 0.1
    for i, (lab, col) in enumerate((("SIM", GRN), ("NÃO", RED))):
        ts = tc + i * 0.4
        if t < ts: continue
        u = back((t - ts) / 0.3); cx = 290 + i * 500; w = 200 * max(0.05, u)
        d.rounded_rectangle((cx - w, 1080, cx + w, 1260), 30, fill=col, outline=WHITE, width=8)
        if u > 0.6: d.text((cx, 1170), lab, font=F("an", 120), fill=WHITE, anchor="mm")
    tr = WD.time_of(12, "segue", 3.2) - 0.1
    if t > tr:
        u = back((t - tr) / 0.3); w = 420 * max(0.05, u)
        d.rounded_rectangle((540 - w, 1330, 540 + w, 1450), 26, fill=YEL, outline=WHITE, width=6)
        if u > 0.6: d.text((540, 1390), "SEGUE O RANKEADO BR", font=F("an", 72), fill=GRN, anchor="mm")
    d.text((W / 2, 1870), "Fontes: Harven Business School (USDA, Mapa, FAO, CitrusBR, Ibá) · ANM 2026 · USGS · Cepea · SindiTabaco", font=IN(18), fill=(220, 225, 240), anchor="mm")
    d.text((W / 2, 1898), "Fotos: Pixabay · nióbio: Alchemist-hp (Wikimedia Commons)", font=IN(18), fill=(220, 225, 240), anchor="mm")
    WD.caption(img, 12, t, CAPY); return img

def stills(durs):
    out = [(k, durs[k] * 0.85) for k in range(13)]
    out += [(0, 0.0), (0, 0.5), (0, 1.0), (0, 3.9), (1, 0.3), (1, 0.8), (10, 0.5), (10, 1.2), (11, 4.5), (12, 3.0)]
    return out
if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
