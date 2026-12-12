import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *

# Estilo INAUGURAÇÃO + CRISTÔMETRO: cada estátua é revelada por um VÉU de veludo vermelho que cai sobre a moldura
# dourada (como numa inauguração), placa de bronze com posição/nome/país/altura contando, e à direita a régua
# "CRISTÔMETRO" (0–200 m) onde a altura sobe e os Cristos Redentores (30 m cada) vão se empilhando.
D = "/home/claude/rk19/"
WD = Words(D)
AF = "/home/claude/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
from PIL import ImageFont
META = json.load(open(D + "fotos/meta.json"))
BRONZE = (176, 120, 62); BRZ_D = (96, 62, 28); BRZ_L = (232, 186, 120); RED = (200, 28, 40); VEL = (150, 14, 28)
CRIS = (236, 232, 222); GRN = (60, 200, 110)
# rank, nome (placa), país, bandeira, altura, foto, nota (texto, palavra)
A = [
 (10, "GRANDE KANNON DE KITA NO MIYAKO", "JAPÃO", "f05", 88, "s10", None),
 (9, "SENDAI DAIKANNON", "JAPÃO", "f05", 92, "s09", ("TODA BRANCA", "branca")),
 (8, "GRANDE BUDA DA TAILÂNDIA", "TAILÂNDIA", "f08", 93, "s08", ("TODO DOURADO", "dourado")),
 (7, "MÃE DE TODA A ÁSIA", "FILIPINAS", "f07", 98.15, "s07", ("É MARIA!", "maria")),
 (6, "GUANYIN DE GUISHAN", "CHINA", "f02", 99, "s06", ("BRAÇOS DOURADOS", "braços")),
 (5, "GRANDE BUDA DE USHIKU", "JAPÃO", "f05", 100, "s05", ("SOBE POR DENTRO", "subir")),
 (4, "ESTÁTUA DA CRENÇA", "ÍNDIA", "f01", 106, "s04", ("SHIVA", "shiva")),
 (3, "LAYKYUN SEKKYA", "MIANMAR", "f03", 115.8, "s03", ("+ BUDA DEITADO", "deitado")),
 (2, "BUDA DO TEMPLO DA PRIMAVERA", "CHINA", "f02", 128, "s02", ("208 M COM A BASE", "base")),
 (1, "ESTÁTUA DA UNIDADE", "ÍNDIA", "f01", 182, "s01", ("QUASE 2 ESTÁTUAS DA LIBERDADE", "dobro")),
]
FOCUS = json.load(open(D + "focus.json")) if os.path.exists(D + "focus.json") else {}
def fmtm(v):
    return (f"{v:.1f}".replace(".", ",") if abs(v - round(v)) > 0.05 else f"{int(round(v))}") + " M"

# ---------- fotos ----------
_pc = {}
def photo(fk, w, h):
    k = (fk, w, h)
    if k not in _pc:
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        fx, fy, mode = FOCUS.get(fk, [0.5, 0.4, "auto"])
        if mode == "contain" or (mode == "auto" and im.width / im.height > 0.85):
            bg = cover(im, w, h).filter(ImageFilter.GaussianBlur(30)); bg = ImageEnhance.Brightness(bg).enhance(0.6)
            s = min(w / im.width, h / im.height) * (1.0 if mode == "auto" else 1.0)
            s = max(s, (h * 0.62) / im.height) if mode == "auto" else s
            fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
            if fg.width > w: x = int((fg.width - w) * fx); fg = fg.crop((x, 0, x + w, fg.height))
            bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); _pc[k] = bg
        else:
            _pc[k] = cover(im, w, h, fx, fy)
    return _pc[k]
def flag(fk, h):
    im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB"); return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
def cred(fk):
    m = META[fk]; a = (m.get("artist") or "autor desconhecido").replace("\n", " ")
    return f"Foto: {a[:40]} ({m.get('license') or ''}) · {m.get('src', 'Wikimedia Commons')}"

# ---------- fundo ----------
_bg = None
def bgimg():
    global _bg
    if _bg is None:
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            u = y / H; d.line((0, y, W, y), fill=mixc((30, 16, 26), (12, 10, 18), u))
        r = random.Random(7)
        for i in range(260):
            x, y = r.randrange(W), r.randrange(H); a = r.randint(40, 120)
            d.ellipse((x, y, x + 3, y + 3), fill=(a, int(a * 0.8), int(a * 0.45)))
        # holofote
        g = Image.new("L", (W, H), 0); dg = ImageDraw.Draw(g)
        dg.polygon([(W * 0.32, 0), (W * 0.42, 0), (W * 0.75, 1350), (-60, 1350)], fill=40)
        g = g.filter(ImageFilter.GaussianBlur(60)); im.paste((255, 230, 180), (0, 0), g)
        _bg = im
    return _bg.copy()

def header(img):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 150), fill=(14, 8, 12)); d.line((0, 150, W, 150), fill=BRONZE, width=5)
    d.text((W / 2, 62), "AS 10 ESTÁTUAS MAIS ALTAS DO MUNDO", font=F("an", 58), fill=BRZ_L, anchor="mm")
    d.text((W / 2, 120), "MEDIDAS EM CRISTOS REDENTORES (30 M CADA)", font=BE(38), fill=(200, 170, 130), anchor="mm")

# ---------- moldura + véu ----------
FX, FY, FW, FH = 50, 200, 660, 1060
def frame(img, t, fk, veil_t0=0.12, zoom=True, veil=True):
    d = ImageDraw.Draw(img)
    shadow(img, (FX - 26, FY - 26, FX + FW + 26, FY + FH + 26), r=10, blur=26, alpha=190)
    for i, c in enumerate([(120, 84, 30), (214, 170, 80), (250, 216, 130), (180, 130, 50), (110, 76, 28)]):
        o = 26 - i * 5; d.rectangle((FX - o, FY - o, FX + FW + o, FY + FH + o), fill=c)
    ph = photo(fk, FW, FH)
    s = 1 + (0.06 * min(1, t / 5) if zoom else 0)
    if s > 1.001:
        z = ph.resize((int(FW * s), int(FH * s))); ox, oy = (z.width - FW) // 2, (z.height - FH) // 2; ph = z.crop((ox, oy, ox + FW, oy + FH))
    img.paste(ph, (FX, FY))
    if veil: drape(img, t, veil_t0)
    if t > veil_t0 + 0.45 and fk in META:
        d.text((FX + FW / 2, FY + FH + 48), cred(fk), font=IN(19), fill=(170, 150, 140), anchor="mm")

def drape(img, t, t0):
    u = ease2((t - t0) / 0.55)
    if u >= 1: return
    off = int((FH + 60) * u)
    h = FH - off
    if h <= 0: return
    cl = Image.new("RGB", (FW, FH)); dc = ImageDraw.Draw(cl)
    for x in range(FW):
        v = 0.55 + 0.45 * math.sin(x / FW * math.pi * 9 + 0.6) ** 2
        dc.line((x, 0, x, FH), fill=(int(VEL[0] * v + 30), int(VEL[1] * v), int(VEL[2] * v + 6)))
    dc.rectangle((0, FH - 70, FW, FH - 40), fill=(212, 168, 70))
    for x in range(0, FW, 22): dc.polygon([(x, FH - 40), (x + 22, FH - 40), (x + 11, FH - 8)], fill=(212, 168, 70))
    dc.text((FW / 2, FH * 0.42), "?", font=F("an", 360), fill=(110, 10, 22), anchor="mm")
    img.paste(cl.crop((0, 0, FW, h)), (FX, FY + off))

def sparkles(img, t, t0):
    if not (t0 < t < t0 + 0.9): return
    d = ImageDraw.Draw(img); r = random.Random(int(t0 * 100))
    u = (t - t0) / 0.9
    for i in range(26):
        x = FX + r.random() * FW; y0 = FY + r.random() * FH * 0.6
        y = y0 - 120 * u * r.random(); s = (1 - u) * r.uniform(4, 11)
        d.line((x - s, y, x + s, y), fill=(255, 230, 150), width=3); d.line((x, y - s, x, y + s), fill=(255, 230, 150), width=3)

# ---------- cristômetro ----------
RX, RY0, RY1 = 760, 1190, 280   # régua: 0 m em RY0, 200 m em RY1
PPM = (RY0 - RY1) / 200
def cristo(d, cx, by, h, col):
    hw = h * 0.465; top = by - h
    d.ellipse((cx - h * 0.065, top, cx + h * 0.065, top + h * 0.13), fill=col)
    d.polygon([(cx - hw, top + h * 0.15), (cx + hw, top + h * 0.15), (cx + hw, top + h * 0.23), (cx + h * 0.14, top + h * 0.27),
               (cx + h * 0.2, by), (cx - h * 0.2, by), (cx - h * 0.14, top + h * 0.27), (cx - hw, top + h * 0.23)], fill=col)
def meter(img, t, val, t0, gold=False, dur=1.4, label=True):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((RX - 30, RY1 - 70, W - 14, RY0 + 80), 18, fill=(16, 10, 16), outline=(90, 64, 40), width=3)
    d.text(((RX - 30 + W - 14) / 2, RY1 - 40), "CRISTÔMETRO", font=BE(40), fill=BRZ_L, anchor="mm")
    for m in range(0, 201, 10):
        y = RY0 - m * PPM; big = m % 50 == 0
        d.line((RX - 16, y, RX + (6 if big else -4), y), fill=(150, 120, 90), width=3 if big else 1)
        if big: d.text((RX - 22, y), f"{m}", font=BE(28), fill=(170, 140, 110), anchor="rm")
    u = ease2((t - t0) / dur); v = val * u
    cx = RX + 140
    # cristos (30 m cada) empilhados
    n = int(v // 30); frac = v / 30 - n
    for i in range(n + 1):
        by = RY0 - i * 30 * PPM; hh = 30 * PPM - 4
        if i < n: cristo(d, cx, by, hh, CRIS)
        elif frac > 0.02:
            tmp = Image.new("L", (W, H), 0); cristo(ImageDraw.Draw(tmp), cx, by, hh, 255)
            cut = int(by - frac * 30 * PPM); mask = Image.new("L", (W, H), 0); mask.paste(tmp.crop((0, cut, W, int(by) + 2)), (0, cut))
            img.paste((150, 146, 138), (0, 0), mask)
    # barra de altura
    yv = RY0 - v * PPM; col = (255, 205, 60) if gold else BRONZE
    d.rectangle((RX - 8, yv, RX + 6, RY0), fill=col)
    if u > 0:
        d.polygon([(RX + 8, yv), (RX + 30, yv - 14), (RX + 30, yv + 14)], fill=col)
        d.line((RX + 30, yv, W - 24, yv), fill=col, width=3)
    if label and u > 0:
        txt = f"= {v / 30:.1f} CRISTOS".replace(".", ",")
        d.text(((RX - 30 + W - 14) / 2, RY0 + 44), txt, font=F("an", 44), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=BLACK)

# ---------- placa ----------
PY = 1335
def plaque(img, t, rank, name, country, fk, val, t0, tn, gold=False):
    d = ImageDraw.Draw(img); u = ease((t - t0) / 0.3)
    if u <= 0: return
    y = PY + (1 - u) * 50
    c1, c2, c3 = ((250, 214, 100), (150, 104, 20), (255, 240, 170)) if gold else (BRONZE, BRZ_D, BRZ_L)
    shadow(img, (40, y, W - 40, y + 250), r=22, blur=20, alpha=170)
    d.rounded_rectangle((40, y, W - 40, y + 250), 22, fill=c2)
    d.rounded_rectangle((50, y + 10, W - 50, y + 240), 18, fill=c1)
    for sx in (70, W - 70):
        for sy in (y + 30, y + 220): d.ellipse((sx - 9, sy - 9, sx + 9, sy + 9), fill=c2)
    # medalha da posição
    s = back((t - t0 - 0.05) / 0.3); cx, cy, r = 170, y + 125, 88 * s
    if r > 4:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(30, 18, 10), outline=c3, width=6)
        d.text((cx, cy + 4), f"{rank}" if rank else "BR", font=F("an", 104 * s), fill=c3, anchor="mm")
        if rank: d.text((cx, cy + r * 0.78), "LUGAR", font=BE(26 * s), fill=c3, anchor="mm")
    f = F("an", 62)
    while d.textlength(name, font=f) > 740: f = F("an", f.size - 4)
    d.text((290, y + 70), name, font=f, fill=(40, 22, 8), anchor="lm")
    fl = flag(fk, 46); img.paste(fl, (290, int(y + 118))); d.rectangle((290, y + 118, 290 + fl.width, y + 164), outline=(40, 22, 8), width=2)
    d.text((290 + fl.width + 16, y + 142), country, font=BE(52), fill=(50, 28, 10), anchor="lm")
    # altura contando
    uc = ease((t - tn) / 0.9)
    if t >= tn:
        d.text((W - 80, y + 190), fmtm(val * uc if uc < 1 else val), font=F("an", 92), fill=(30, 16, 6), anchor="rs")

def stamp(img, t, t0, txt, cx=380, cy=1100, ang=-9, col=RED, sz=62):
    if t < t0: return
    u = (t - t0) / 0.22; s = 1 + 1.2 * (1 - ease(u)); a = min(1, u * 2)
    f = F("an", sz); w = int(ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength(txt, font=f)) + 60
    st = Image.new("RGBA", (w, sz + 50), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((4, 4, w - 4, sz + 46), 14, outline=col + (255,), width=7, fill=(255, 255, 255, 228))
    ds.text((w / 2, (sz + 50) / 2 + 2), txt, font=f, fill=col + (255,), anchor="mm")
    st = st.rotate(ang, expand=True, resample=Image.BICUBIC)
    st = st.resize((max(1, int(st.width * s)), max(1, int(st.height * s))), Image.BICUBIC)
    al = st.split()[3].point(lambda p: int(p * a)); img.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), al)

CAPY = 1690
def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    a = A[k - 1]; rank = a[0]
    def fn(t, Dd):
        img = bgimg(); header(img)
        frame(img, t, a[5])
        sparkles(img, t, 0.5)
        tn = max(0.7, WD.first_num(k, 1.2) - 0.1)
        meter(img, t, a[4], tn, gold=(rank == 1))
        plaque(img, t, rank, a[1], a[2], a[3], a[4], 0.2, tn, gold=(rank == 1))
        if a[6]:
            txt, key = a[6]
            stamp(img, t, WD.time_of(k, key, Dd - 1.6) - 0.05, txt, sz=56 if len(txt) > 14 else 64)
        if rank == 1:
            stamp(img, t, max(0.9, WD.time_of(k, "primeira", 0.5) + 0.3), "Nº 1 DO MUNDO", cx=380, cy=330, ang=-5, col=(190, 130, 0), sz=66)
        WD.caption(img, k, t, CAPY)
        return img
    return fn

def s_hook(t, Dd):
    img = bgimg(); header(img)
    frame(img, t, "c00", veil=False)
    meter(img, t, 30, 0.25, dur=0.7)
    plaque(img, t, 0, "CRISTO REDENTOR", "BRASIL", "f00", 30, -0.3, 0.35)
    tp = WD.time_of(0, "perto", 2.0) - 0.05
    if t > tp:
        d = ImageDraw.Draw(img); u = ease((t - tp) / 0.15)
        d.line((FX + 40, FY + 60, FX + 40 + (FW - 80) * u, FY + FH - 60), fill=RED, width=22)
        d.line((FX + FW - 40, FY + 60, FX + FW - 40 - (FW - 80) * u, FY + FH - 60), fill=RED, width=22)
    stamp(img, t, tp + 0.1, "FORA DO TOP 10!", cx=380, cy=720, ang=-8, sz=78)
    WD.caption(img, 0, t, CAPY)
    return img

def s_twist(t, Dd):
    img = bgimg(); header(img)
    tc = WD.time_of(11, "cabem", 1.8) - 0.15
    if t < tc:
        frame(img, t, "c00", veil=False)
        meter(img, t, 30, 0.1, dur=0.5)
        plaque(img, t, 0, "CRISTO REDENTOR", "BRASIL", "f00", 30, -0.3, 0.3)
        stamp(img, t, WD.time_of(11, "trinta", 1.0) - 0.05, "SÓ 30 M", cx=380, cy=720, sz=80)
    else:
        frame(img, t - tc, "s01", veil=False)
        meter(img, t, 182, tc + 0.1, gold=True, dur=2.2)
        plaque(img, t, 1, "ESTÁTUA DA UNIDADE", "ÍNDIA", "f01", 182, tc - 0.3, tc)
        stamp(img, t, WD.time_of(11, "seis", tc + 0.6) - 0.05, "6 CRISTOS!", cx=380, cy=720, sz=96)
    WD.caption(img, 11, t, CAPY)
    return img

def s_cta(t, Dd):
    img = bgimg(); header(img); d = ImageDraw.Draw(img)
    u = back(t / 0.4)
    d.text((W / 2, 300), "QUAL VOCÊ QUERIA VISITAR?", font=F("an", 74 * max(0.01, u)), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    ts = WD.time_of(12, "cristo", 1.2) - 0.1
    for i, (txt, fk, key) in enumerate([("CRISTO", "c00", "cristo"), ("UNIDADE", "s01", "unidade")]):
        a0 = WD.time_of(12, key, ts + i * 0.6) - 0.1
        if t > a0:
            s = back((t - a0) / 0.3); cx = 270 + i * 540; w, h = int(450 * s), int(780 * s)
            if w < 20: continue
            x0, y0 = int(cx - w / 2), int(820 - h / 2)
            shadow(img, (x0, y0, x0 + w, y0 + h), r=30)
            d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 30, fill=(214, 170, 80))
            ph = photo(fk, w - 28, int(h * 0.8))
            img.paste(ph, (x0 + 14, y0 + 14), rounded_mask(ph.width, ph.height, 22))
            d.text((cx, y0 + h * 0.9), txt, font=F("an", 70 * s), fill=(40, 22, 8), anchor="mm")
    if t > ts + 0.3:
        d.text((W / 2, 820), "OU", font=F("an", 96), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=BLACK)
    tc = WD.time_of(12, "comenta", 2.6) - 0.1
    if t > tc: d.text((W / 2, 1330), "COMENTA AÍ", font=F("an", 100), fill=BRZ_L, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    tr = WD.time_of(12, "rankeado", 3.5) - 0.3
    if t > tr: d.text((W / 2, 1455), "SEGUE O RANKEADO BR", font=BE(72), fill=WHITE, anchor="mm")
    d.text((W / 2, 1880), "Dados: Wikipedia (List of tallest statues) e BBC Science Focus · fotos: Wikimedia Commons/Flickr", font=IN(21), fill=(150, 140, 150), anchor="mm")
    WD.caption(img, 12, t, CAPY + 60)
    return img

def stills(durs):
    out = []
    for k in range(13):
        out.append((k, 0.0)); out.append((k, durs[k] * 0.65))
    out += [(0, 0.5), (1, 0.4), (10, durs[10] - 0.3), (11, durs[11] - 0.3), (12, durs[12] - 0.2)]
    return out

if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
