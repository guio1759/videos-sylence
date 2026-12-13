import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo HANGAR + CAMPÔMETRO: cada avião é revelado quando as portas de um hangar (chapa ondulada, faixa
# zebrada amarela/preta) se abrem; etiqueta de "ficha técnica" com posição, nome e envergadura contando;
# embaixo um campo de futebol oficial (105 m) visto de cima onde a silhueta do avião abre as asas em escala.
D = "/home/claude/rk20/"
WD = Words(D)
AF = "/home/claude/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json"))
YEL = (255, 196, 0); RED = (220, 30, 40); STEEL = (120, 128, 138); STEEL_D = (64, 70, 80); GRN = (60, 200, 110)
# rank, nome, fabricante/país, envergadura, foto, nota (texto, palavra)
A = [
 (10, "AIRBUS A350", "EUROPA", 64.75, "a10", None),
 (9, "LOCKHEED C-5 GALAXY", "EUA", 67.9, "a09", ("LEVA TANQUE", "tanque")),
 (8, "BOEING 747-8", "EUA", 68.4, "a08", ("JUMBO MAIS COMPRIDO", "comprido")),
 (7, "CONVAIR B-36", "EUA", 70.1, "a07", ("10 MOTORES", "motores")),
 (6, "BOEING 777X", "EUA", 71.75, "a06", ("A ASA DOBRA!", "dobra")),
 (5, "ANTONOV AN-124", "UCRÂNIA", 73.3, "a05", ("CARGUEIRO", "cargueiro")),
 (4, "AIRBUS A380", "EUROPA", 79.75, "a04", ("2 ANDARES", "andares")),
 (3, "ANTONOV AN-225 MRIYA", "UCRÂNIA", 88.4, "a03", ("DESTRUÍDO EM 2022", "destruído")),
 (2, "HUGHES H-4 HERCULES", "EUA", 97.5, "a02", ("VOOU 1 VEZ", "única")),
 (1, "STRATOLAUNCH ROC", "EUA", 117.3, "a01", ("2 FUSELAGENS", "fuselagens")),
]
def fmtm(v):
    return (f"{v:.1f}".replace(".", ",") if abs(v - round(v)) > 0.05 else f"{int(round(v))}") + " M"

# ---------- fotos ----------
_pc = {}
def photo(fk, w, h, fill=False):
    k = (fk, w, h, fill)
    if k not in _pc:
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        if fill: _pc[k] = cover(im, w, h, 0.5, 0.5)
        else:
            bg = cover(im, w, h).filter(ImageFilter.GaussianBlur(30)); bg = ImageEnhance.Brightness(bg).enhance(0.6)
            s = min(w / im.width, h / im.height)
            fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
            bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); _pc[k] = bg
    return _pc[k]
def cred(fk):
    m = META[fk]; a = (m.get("artist") or "autor desconhecido").replace("\n", " ")
    return f"Foto: {a[:42]} ({m.get('license') or ''}) · {m.get('src', 'Wikimedia Commons')}"

# ---------- fundo: pátio do aeroporto à noite ----------
_bg = None
def bgimg():
    global _bg
    if _bg is None:
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            u = y / H; d.line((0, y, W, y), fill=mixc((18, 26, 44), (8, 10, 16), u))
        # luzes de pista
        r = random.Random(3)
        for i in range(70):
            x = r.randrange(W); y = r.randrange(140, H)
            c = r.choice([(255, 210, 90), (90, 180, 255), (255, 255, 255)])
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=tuple(int(v * 0.5) for v in c))
        _bg = im
    return _bg.copy()

def header(img):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 150), fill=(10, 12, 18))
    for x in range(-40, W + 40, 60): d.polygon([(x, 150), (x + 30, 150), (x + 54, 162), (x + 24, 162)], fill=YEL)
    d.text((W / 2, 60), "OS 10 AVIÕES DE MAIOR ASA DO MUNDO", font=F("an", 60), fill=WHITE, anchor="mm")
    d.text((W / 2, 118), "ENVERGADURA: DE UMA PONTA DA ASA À OUTRA", font=BE(40), fill=YEL, anchor="mm")

# ---------- hangar ----------
HX, HY, HW, HH = 40, 270, 1000, 640
def hangar(img, t, fk, open_t0=0.1, doors=True, label=""):
    d = ImageDraw.Draw(img)
    # telhado em arco + estrutura
    d.chord((HX - 30, HY - 110, HX + HW + 30, HY + 120), 180, 360, fill=(46, 52, 62))
    d.chord((HX - 10, HY - 90, HX + HW + 10, HY + 110), 180, 360, fill=(30, 34, 42))
    for i in range(1, 12):
        x = HX + HW * i / 12; d.line((x, HY - 60 * math.sin(math.pi * i / 12) - 20, x, HY), fill=(60, 66, 78), width=4)
    d.text((W / 2, HY - 50), f"HANGAR {label}", font=BE(46), fill=YEL, anchor="mm")
    shadow(img, (HX - 16, HY - 6, HX + HW + 16, HY + HH + 16), r=6, blur=22, alpha=200)
    d.rectangle((HX - 16, HY - 6, HX + HW + 16, HY + HH + 16), fill=(70, 76, 88))
    ph = photo(fk, HW, HH)
    s = 1 + 0.05 * min(1, max(0, t - open_t0) / 5)
    if s > 1.001:
        z = ph.resize((int(HW * s), int(HH * s))); ox, oy = (z.width - HW) // 2, (z.height - HH) // 2; ph = z.crop((ox, oy, ox + HW, oy + HH))
    img.paste(ph, (HX, HY))
    if doors: door(img, t, open_t0, label)
    if t > open_t0 + 0.5 and fk in META:
        d.text((W / 2, HY + HH + 40), cred(fk), font=IN(19), fill=(160, 166, 180), anchor="mm")

_dc = {}
def door_panel(w, h, side, label):
    k = (w, h, side, label)
    if k in _dc: return _dc[k]
    p = Image.new("RGB", (w, h)); dp = ImageDraw.Draw(p)
    for x in range(w):
        v = 0.72 + 0.28 * math.sin(x / 9.0) ** 2
        dp.line((x, 0, x, h), fill=tuple(int(c * v) for c in STEEL))
    for x in range(-60, w + 60, 46):
        dp.polygon([(x, h - 60), (x + 23, h - 60), (x + 53, h), (x + 30, h)], fill=YEL)
        dp.polygon([(x + 23, h - 60), (x + 46, h - 60), (x + 76, h), (x + 53, h)], fill=(20, 20, 20))
    big = F("an", 300)
    txt = label[:1] if side == 0 else label[1:]
    if txt: dp.text((w - 40 if side == 0 else 40, h * 0.45), txt, font=big, fill=(245, 245, 245), anchor="rm" if side == 0 else "lm", stroke_width=6, stroke_fill=(40, 40, 40))
    dp.line((w - 3 if side == 0 else 2, 0, w - 3 if side == 0 else 2, h), fill=(30, 30, 30), width=6)
    _dc[k] = p; return p

def door(img, t, t0, label):
    u = ease2((t - t0) / 0.6)
    if u >= 1: return
    w = HW // 2; off = int(w * u)
    lab = (label if len(label) == 2 else " " + label) if label else "  "
    L = door_panel(w, HH, 0, lab); R_ = door_panel(w, HH, 1, lab)
    if w - off > 0:
        img.paste(L.crop((off, 0, w, HH)), (HX, HY))
        img.paste(R_.crop((0, 0, w - off, HH)), (HX + w + off, HY))

# ---------- ficha técnica ----------
TY = 990
def tag(img, t, rank, name, origin, val, t0, tn, gold=False):
    d = ImageDraw.Draw(img); u = ease((t - t0) / 0.3)
    if u <= 0: return
    y = TY + (1 - u) * 40
    bgc = (250, 205, 40) if gold else (238, 240, 244)
    shadow(img, (40, y, W - 40, y + 190), r=18, blur=18, alpha=170)
    d.rounded_rectangle((40, y, W - 40, y + 190), 18, fill=bgc)
    d.rounded_rectangle((40, y, 230, y + 190), 18, fill=(20, 22, 30))
    d.rectangle((200, y, 230, y + 190), fill=(20, 22, 30))
    s = back((t - t0 - 0.05) / 0.3)
    if s > 0.05:
        d.text((135, y + 88), f"{rank}º" if rank else "?", font=F("an", 120 * s), fill=YEL, anchor="mm")
        d.text((135, y + 162), "LUGAR", font=BE(30 * s), fill=(200, 200, 210), anchor="mm")
    f = F("an", 64)
    while d.textlength(name, font=f) > 760: f = F("an", f.size - 4)
    d.text((260, y + 58), name, font=f, fill=(16, 18, 26), anchor="lm")
    d.text((262, y + 128), origin, font=BE(44), fill=(70, 74, 86), anchor="lm")
    if t >= tn:
        uc = ease((t - tn) / 0.9)
        d.text((W - 70, y + 165), fmtm(val * uc if uc < 1 else val), font=F("an", 96), fill=(16, 18, 26), anchor="rs")
        d.text((W - 70, y + 50), "ENVERGADURA", font=BE(30), fill=(90, 94, 106), anchor="rm")

# ---------- campômetro ----------
FLX, FLY, FLH = 130, 1272, 330        # campo visto de cima
PPM = 820 / 105                       # 105 m = 820 px
def field(img, highlight=False):
    d = ImageDraw.Draw(img)
    x0, x1 = FLX, FLX + 105 * PPM; y0, y1 = FLY, FLY + FLH
    d.rounded_rectangle((x0 - 70, y0 - 22, x1 + 70, y1 + 22), 14, fill=(22, 70, 36))
    for i in range(12):
        c = (46, 140, 64) if i % 2 == 0 else (40, 126, 58)
        d.rectangle((x0 + (x1 - x0) * i / 12, y0, x0 + (x1 - x0) * (i + 1) / 12, y1), fill=c)
    wl = (240, 250, 240)
    d.rectangle((x0, y0, x1, y1), outline=wl, width=4)
    mx = (x0 + x1) / 2; my = (y0 + y1) / 2
    d.line((mx, y0, mx, y1), fill=wl, width=4); r = 9.15 * PPM
    d.ellipse((mx - r, my - r, mx + r, my + r), outline=wl, width=4)
    for xa, sg in ((x0, 1), (x1, -1)):
        bw = 16.5 * PPM; bh = 40.3 * PPM * FLH / (68 * PPM)
        xs_ = sorted([xa, xa + sg * bw]); d.rectangle((xs_[0], my - bh / 2, xs_[1], my + bh / 2), outline=wl, width=4)
        gh = 7.32 * FLH / 68
        xg_ = sorted([xa, xa - sg * 12]); d.rectangle((xg_[0], my - gh / 2, xg_[1], my + gh / 2), fill=wl)
    d.text((mx, y0 - 46), "CAMPO OFICIAL: 105 M DE GOL A GOL", font=BE(36), fill=(210, 240, 210), anchor="mm")

def plane_sil(d, cx, cy, span, col, twin=False):
    """silhueta vista de cima: asas na horizontal (envergadura em escala), fuselagem na vertical"""
    hs = span * PPM / 2; L = FLH * 0.86
    top = cy - L * 0.5; bot = cy + L * 0.5
    fus = [(0,)] if not twin else None
    xs = [cx] if not twin else [cx - hs * 0.22, cx + hs * 0.22]
    wy = cy - L * 0.02
    d.polygon([(cx - hs, wy + L * 0.10), (cx - hs, wy + L * 0.16), (cx, wy + L * 0.05), (cx + hs, wy + L * 0.16), (cx + hs, wy + L * 0.10), (cx, wy - L * 0.10)], fill=col)
    for fx in xs:
        fw = max(10, L * 0.06)
        d.rounded_rectangle((fx - fw / 2, top, fx + fw / 2, bot), int(fw / 2), fill=col)
        ts = L * 0.17
        d.polygon([(fx - ts, bot - L * 0.06), (fx, bot - L * 0.16), (fx + ts, bot - L * 0.06), (fx + ts, bot - L * 0.02), (fx - ts, bot - L * 0.02)], fill=col)

def meter(img, t, val, t0, dur=1.2, gold=False, twin=False, show_pct=True):
    field(img); d = ImageDraw.Draw(img)
    u = ease2((t - t0) / dur)
    if u <= 0: return
    v = val * u
    cx = FLX + 105 * PPM / 2; cy = FLY + FLH / 2
    col = (255, 205, 40) if gold else (250, 250, 255)
    sh = Image.new("L", (W, H), 0); plane_sil(ImageDraw.Draw(sh), cx + 10, cy + 14, v, 255, twin)
    img.paste((0, 0, 0), (0, 0), sh.point(lambda p: p * 0.45))
    plane_sil(d, cx, cy, v, col, twin)
    # cota da envergadura
    hs = v * PPM / 2; yc = FLY + FLH + 52
    d.line((cx - hs, yc, cx + hs, yc), fill=col, width=5)
    for xx in (cx - hs, cx + hs): d.line((xx, yc - 16, xx, yc + 16), fill=col, width=5)
    if show_pct:
        txt = f"{fmtm(v)} = {v / 105 * 100:.0f}% DO CAMPO"
        d.text((W / 2, yc + 50), txt, font=F("an", 46), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=BLACK)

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
    def fn(t, Dd):
        img = bgimg(); header(img)
        hangar(img, t, a[4], 0.12, label=f"{rank:02d}")
        tn = max(0.8, WD.first_num(k, 1.2) - 0.1)
        tag(img, t, rank, a[1], a[2], a[3], 0.25, tn, gold=(rank == 1))
        meter(img, t, a[3], tn, gold=(rank == 1), twin=(rank == 1))
        if a[5]:
            txt, key = a[5]
            stamp(img, t, WD.time_of(k, key, Dd - 1.6) - 0.05, txt, sz=64 if len(txt) > 14 else 74)
        if rank == 1:
            stamp(img, t, max(0.9, WD.time_of(k, "primeiro", 0.5) + 0.3), "Nº 1 DO MUNDO", cy=330, ang=-4, col=(200, 140, 0), sz=70)
        WD.caption(img, k, t, CAPY)
        return img
    return fn

def s_hook(t, Dd):
    img = bgimg(); header(img)
    hangar(img, t, "a04", -1, label="??")
    tag(img, t, 0, "AIRBUS A380", "O MAIOR DO MUNDO?", 79.75, -0.3, 99)
    tp = WD.time_of(0, "não", 1.0) - 0.05
    if t > tp:
        d = ImageDraw.Draw(img); u = ease((t - tp) / 0.15)
        d.line((HX + 60, HY + 50, HX + 60 + (HW - 120) * u, HY + HH - 50), fill=RED, width=24)
        d.line((HX + HW - 60, HY + 50, HX + HW - 60 - (HW - 120) * u, HY + HH - 50), fill=RED, width=24)
    stamp(img, t, tp + 0.1, "NÃO É O Nº 1!", sz=90)
    tq = WD.time_of(0, "passageiro", 2.6) - 0.1
    field(img)
    if t > tq:
        d = ImageDraw.Draw(img); s = back((t - tq) / 0.3)
        d.text((FLX + 105 * PPM / 2, FLY + FLH / 2), "?", font=F("an", 300 * max(0.05, s)), fill=YEL, anchor="mm", stroke_width=10, stroke_fill=BLACK)
    WD.caption(img, 0, t, CAPY)
    return img

def s_twist(t, Dd):
    img = bgimg(); header(img); d = ImageDraw.Draw(img)
    tg = WD.time_of(11, "asa", 2.2) - 0.1
    tf = WD.time_of(11, "foguete", Dd - 1.2) - 0.1
    hangar(img, t, "a01", -1, label="01")
    meter(img, t, 117.3, tg, dur=1.4, gold=True, twin=True, show_pct=False)
    shadow(img, (40, TY, W - 40, TY + 190), r=18, blur=18, alpha=170)
    d.rounded_rectangle((40, TY, W - 40, TY + 190), 18, fill=(238, 240, 244))
    d.text((80, TY + 56), "CAMPO OFICIAL", font=BE(48), fill=(70, 74, 86), anchor="lm")
    d.text((W - 80, TY + 56), "105 M", font=F("an", 70), fill=(16, 18, 26), anchor="rm")
    if t > tg:
        d.rounded_rectangle((52, TY + 100, W - 52, TY + 178), 12, fill=(250, 205, 40))
        d.text((80, TY + 139), "ASA DO STRATOLAUNCH", font=BE(48), fill=(16, 18, 26), anchor="lm")
        v = 117.3 * ease((t - tg) / 1.4)
        d.text((W - 80, TY + 139), fmtm(v), font=F("an", 70), fill=(16, 18, 26), anchor="rm")
    if t > tg + 1.3:
        yc = FLY + FLH + 102
        d.text((W / 2, yc), "117 M  >  105 M", font=F("an", 60), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    stamp(img, t, WD.time_of(11, "gol", tg + 1.0) - 0.05, "PASSA DE GOL A GOL!", cy=800, ang=-5, sz=76)
    stamp(img, t, tf, "LANÇA FOGUETE!", cy=500, ang=6, col=(200, 140, 0), sz=84)
    WD.caption(img, 11, t, CAPY)
    return img

def s_cta(t, Dd):
    img = bgimg(); header(img); d = ImageDraw.Draw(img)
    u = back(t / 0.4)
    d.text((W / 2, 290), "QUAL VOCÊ QUERIA VER DE PERTO?", font=F("an", 70 * max(0.01, u)), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    for i, (txt, fk, key, t_def) in enumerate([("A380", "a04", "a380", 0.1), ("STRATOLAUNCH", "a01", "stratolaunch", 0.8)]):
        a0 = WD.time_of(12, key, t_def) - 0.1
        if t > a0:
            s = back((t - a0) / 0.3); cy = 620 + i * 560; w, h = int(940 * s), int(480 * s)
            if w < 20: continue
            x0, y0 = int(W / 2 - w / 2), int(cy - h / 2)
            shadow(img, (x0, y0, x0 + w, y0 + h), r=30)
            d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 30, fill=YEL)
            ph = photo(fk, w - 24, int(h * 0.78))
            img.paste(ph, (x0 + 12, y0 + 12), rounded_mask(ph.width, ph.height, 22))
            d.text((W / 2, y0 + h * 0.895), txt, font=F("an", 64 * s), fill=(16, 18, 26), anchor="mm")
    if t > WD.time_of(12, "stratolaunch", 0.8) + 0.2:
        d.text((W / 2, 900), "OU", font=F("an", 100), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=BLACK)
    tc = WD.time_of(12, "comenta", 2.6) - 0.1
    if t > tc: d.text((W / 2, 1520), "COMENTA AÍ", font=F("an", 100), fill=YEL, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    tr = WD.time_of(12, "rankeado", 3.5) - 0.3
    if t > tr: d.text((W / 2, 1640), "SEGUE O RANKEADO BR", font=BE(72), fill=WHITE, anchor="mm")
    d.text((W / 2, 1890), "Envergaduras: fabricantes, Guinness, Interesting Engineering, AeroCorner · fotos: Wikimedia Commons", font=IN(20), fill=(150, 150, 165), anchor="mm")
    WD.caption(img, 12, t, CAPY)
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
