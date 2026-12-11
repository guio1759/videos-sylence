import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo PAINEL DE EMBARQUE: quadro split-flap "PARTIDAS" no topo que vai se preenchendo do 10º ao 1º (letras
# girando), JANELA DE AVIÃO no meio com a persiana subindo e revelando a foto real do aeroporto, contador de
# passageiros em plaquinhas split-flap. Nº 1 com "EMBARQUE IMEDIATO" dourado; virada Guarulhos x Atlanta em barras.
D = "/home/claude/rk18/"
WD = Words(D)
AF = "/home/claude/videos-sylence/assets/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
def MO(sz): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", int(sz))
META = json.load(open(D + "fotos/meta.json"))
AMBER = (255, 190, 40); BG = (14, 16, 20); TILE = (30, 32, 38); GRN = (60, 200, 110); RED = (225, 50, 55); BLUE = (70, 150, 255)
# rank, código, cidade (painel), nome grande, país, bandeira, passageiros, foto
A = [
 (10, "DEN", "DENVER", "DENVER", "EUA", "f01", 82427962, "a10"),
 (9, "CAN", "GUANGZHOU", "GUANGZHOU BAIYUN", "CHINA", "f05", 83582952, "a09"),
 (8, "IST", "ISTAMBUL", "ISTAMBUL", "TURQUIA", "f08", 84437710, "a08"),
 (7, "LHR", "LONDRES", "LONDRES HEATHROW", "REINO UNIDO", "f07", 84482126, "a07"),
 (6, "ORD", "CHICAGO", "CHICAGO O'HARE", "EUA", "f01", 84856018, "a06"),
 (5, "PVG", "XANGAI", "XANGAI PUDONG", "CHINA", "f05", 84994548, "a05"),
 (4, "DFW", "DALLAS", "DALLAS/FORT WORTH", "EUA", "f01", 85660127, "a04"),
 (3, "HND", "TÓQUIO", "TÓQUIO HANEDA", "JAPÃO", "f03", 91679814, "a03"),
 (2, "DXB", "DUBAI", "DUBAI", "EMIRADOS ÁRABES", "f02", 95192160, "a02"),
 (1, "ATL", "ATLANTA", "ATLANTA", "EUA", "f01", 106302208, "a01"),
]
NOTE = {8: ("28º EM 2019", "fim"), 7: ("MAIOR DA EUROPA", "europa"), 6: ("Nº 1 EM POUSOS", "campeão"),
        5: ("10º → 5º", "subiu"), 4: ("> MANHATTAN", "manhattan"), 3: ("MAIOR DA ÁSIA", "ásia"),
        2: ("Nº 1 INTERNACIONAL", "internacionais")}
def fmt(v): return f"{int(round(v)):,}".replace(",", ".")
CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

_pc = {}
CONTAIN = {"g00": 1.12}
def photo(fk, w, h, fx=0.5, fy=0.5):
    k = (fk, w, h)
    if k not in _pc:
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        if fk in CONTAIN:
            bg = cover(im, w + 80, h + 80).filter(ImageFilter.GaussianBlur(28)); bg = ImageEnhance.Brightness(bg).enhance(0.7)
            s = min((w + 80) / im.width, (h + 80) / im.height) * CONTAIN[fk]; fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
            bg.paste(fg, ((bg.width - fg.width) // 2, (bg.height - fg.height) // 2)); _pc[k] = bg
        else:
            _pc[k] = cover(im, w + 80, h + 80, fx, fy)
    return _pc[k]
def flag(fk, h):
    im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB"); return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
def cred(fk):
    m = META[fk]; a = m.get("artist") or "autor desconhecido"; l = m.get("license") or ""
    return f"Foto: {a[:46]} ({l}) / Wikimedia Commons"

# ---------- fundo ----------
_bg = None
def bgimg():
    global _bg
    if _bg is None:
        im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
        for y in range(H):
            c = int(14 + 10 * (y / H)); d.line((0, y, W, y), fill=(c, c + 2, c + 6))
        for x in range(-H, W, 90): d.line((x, H, x + H * 0.5, 600), fill=(24, 27, 33), width=2)
        _bg = im
    return _bg.copy()

def header(img, t):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 128), fill=(8, 9, 12)); d.line((0, 128, W, 128), fill=AMBER, width=4)
    # aviãozinho
    cx, cy = 80, 64
    d.polygon([(cx - 34, cy + 4), (cx + 36, cy - 2), (cx + 40, cy + 4), (cx + 36, cy + 10), (cx - 34, cy + 8)], fill=AMBER)
    d.polygon([(cx - 4, cy + 4), (cx + 14, cy + 4), (cx - 10, cy + 34), (cx - 20, cy + 34)], fill=AMBER)
    d.polygon([(cx - 4, cy + 2), (cx + 14, cy + 2), (cx - 10, cy - 26), (cx - 20, cy - 26)], fill=AMBER)
    d.polygon([(cx - 34, cy + 4), (cx - 26, cy + 4), (cx - 36, cy - 14), (cx - 42, cy - 14)], fill=AMBER)
    d.text((140, 64), "PARTIDAS", font=BE(84), fill=AMBER, anchor="lm")
    d.text((470, 70), "DEPARTURES · TOP 10 DO MUNDO", font=BE(36), fill=(170, 150, 90), anchor="lm")
    d.text((W - 40, 64), "2025", font=MO(44), fill=WHITE, anchor="rm")

def tile(d, x, y, w, h, ch, col, flip=0.0):
    d.rounded_rectangle((x, y, x + w, y + h), 5, fill=TILE)
    d.text((x + w / 2, y + h / 2 + 1), ch, font=MO(h * 0.92), fill=col, anchor="mm")
    d.line((x, y + h / 2, x + w, y + h / 2), fill=(10, 10, 12), width=2)
    if flip > 0:
        d.rectangle((x, y + h / 2 - h / 2 * flip, x + w, y + h / 2), fill=(44, 46, 54))

def flap(d, x, y, text, n, cw, ch, t, t0, col, stagger=0.035, dur=0.42):
    text = text.ljust(n)[:n]
    for i, c in enumerate(text):
        st = t0 + i * stagger; xx = x + i * (cw + 4)
        if t < st: tile(d, xx, y, cw, ch, " ", col); continue
        if t < st + dur:
            r = random.Random(int(t * 30) * 131 + i * 7 + int(x)); fc = r.choice(CH) if c != " " else r.choice(CH + "   ")
            tile(d, xx, y, cw, ch, fc, col, flip=1 - ((t - st) * 30 % 1))
        else: tile(d, xx, y, cw, ch, c, col)

BY0, RH = 150, 42
def board(img, t, cur, t0=0.25, hook=False, gold1=False):
    """cur = rank sendo revelado agora (11 = nenhum ainda). Linhas na ordem 1..10."""
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((24, BY0 - 8, W - 24, BY0 + 10 * RH + 46), 18, fill=(10, 11, 14), outline=(50, 52, 60), width=3)
    d.text((48, BY0 + 6), "#", font=BE(30), fill=(140, 140, 150), anchor="lm")
    d.text((100, BY0 + 6), "VOO", font=BE(30), fill=(140, 140, 150), anchor="lm")
    d.text((250, BY0 + 6), "DESTINO", font=BE(30), fill=(140, 140, 150), anchor="lm")
    d.text((720, BY0 + 6), "PASSAG./ANO", font=BE(30), fill=(140, 140, 150), anchor="lm")
    for r in range(1, 11):
        y = BY0 + 26 + (r - 1) * RH
        a = A[10 - r]
        col = AMBER
        if r == cur: d.rectangle((30, y - 3, W - 30, y + RH - 5), fill=(60, 48, 12))
        if gold1 and r == 1: col = (255, 225, 90)
        d.text((60, y + 17), f"{r:02d}", font=MO(30), fill=(200, 200, 210), anchor="mm")
        if hook:
            flap(d, 100, y, "??? ", 3, 32, 34, t, 0.1 + r * 0.05, col, 0.02, 99)
            flap(d, 250, y, "?????????", 9, 32, 34, t, 0.1 + r * 0.05, col, 0.02, 99)
            flap(d, 720, y, "??,?M", 5, 32, 34, t, 0.1 + r * 0.05, col, 0.02, 99)
        elif r >= cur:
            tt = t0 if r == cur else -9
            flap(d, 100, y, a[1], 3, 32, 34, t, tt, col)
            flap(d, 250, y, a[2], 9, 32, 34, t, tt + 0.1, col)
            flap(d, 720, y, f"{a[6] / 1e6:.1f}M".replace(".", ","), 5, 32, 34, t, tt + 0.25, col)
        else:
            for xx, n in ((100, 3), (250, 9), (720, 5)):
                for i in range(n): tile(d, xx + i * 36, y, 32, 34, " ", col)

WX, WY, WW, WH = 250, 640, 580, 650
def window(img, t, fk, shade_t0=0.1, zoom=True, closed_txt=None):
    d = ImageDraw.Draw(img)
    # moldura do avião (parede)
    shadow(img, (WX - 70, WY - 60, WX + WW + 70, WY + WH + 60), r=200, blur=30, alpha=160)
    d.rounded_rectangle((WX - 70, WY - 60, WX + WW + 70, WY + WH + 60), 230, fill=(226, 224, 216))
    d.rounded_rectangle((WX - 30, WY - 25, WX + WW + 30, WY + WH + 25), 210, fill=(196, 194, 186))
    m = rounded_mask(WW, WH, 190)
    if fk:
        ph = photo(fk, WW, WH)
        s = 1 + (0.05 * min(1, t / 6) if zoom else 0)
        z = ph.resize((int(ph.width * s), int(ph.height * s)))
        ox = (z.width - WW) // 2; oy = (z.height - WH) // 2
        img.paste(z.crop((ox, oy, ox + WW, oy + WH)), (WX, WY), m)
    else:
        sky = Image.new("RGB", (WW, WH), (90, 150, 220)); ds = ImageDraw.Draw(sky)
        for y in range(WH): ds.line((0, y, WW, y), fill=mixc((40, 90, 180), (170, 210, 250), y / WH))
        img.paste(sky, (WX, WY), m)
    # persiana
    u = ease((t - shade_t0) / 0.45) if closed_txt is None else 0.0
    sh = int(WH * (1 - u))
    if sh > 0:
        sp = Image.new("RGB", (WW, WH), (236, 234, 228)); dp = ImageDraw.Draw(sp)
        for yy in range(0, WH, 26): dp.line((0, yy, WW, yy), fill=(222, 220, 214), width=2)
        dp.rounded_rectangle((WW / 2 - 70, WH - 40, WW / 2 + 70, WH - 18), 10, fill=(200, 198, 190))
        if closed_txt: dp.text((WW / 2, WH / 2 - 30), closed_txt, font=F("an", 330), fill=(60, 60, 70), anchor="mm")
        mm = Image.new("L", (WW, WH), 0); mm.paste(m.crop((0, 0, WW, sh)), (0, 0))
        img.paste(sp.crop((0, WH - sh, WW, WH)), (WX, WY), mm.crop((0, 0, WW, WH)) if False else None) if False else None
        part = sp.crop((0, WH - sh, WW, WH)); pm = m.crop((0, 0, WW, sh))
        img.paste(part, (WX, WY), pm)
    # reflexo
    gl = Image.new("L", (WW, WH), 0); dg = ImageDraw.Draw(gl)
    dg.polygon([(WW * 0.55, 0), (WW * 0.75, 0), (WW * 0.35, WH), (WW * 0.15, WH)], fill=22)
    img.paste((255, 255, 255), (WX, WY), ImageChops.multiply(gl, m))
    if fk and fk.startswith(("a", "g")) and (closed_txt is None and t > shade_t0 + 0.4):
        d.text((WX + WW / 2, WY + WH + 46), cred(fk), font=IN(19), fill=(90, 90, 96), anchor="mm")

def badge(img, t, rank, t0=0.15):
    d = ImageDraw.Draw(img); u = back((t - t0) / 0.35)
    if u <= 0: return
    cx, cy, r = 175, 690, 105 * u
    col = (255, 205, 60) if rank == 1 else AMBER
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=BLACK, width=6)
    d.text((cx, cy + 4), f"{rank}º", font=F("an", 120 * u), fill=BLACK, anchor="mm")

def namebar(img, t, a, t0=0.35):
    d = ImageDraw.Draw(img); u = ease((t - t0) / 0.3)
    if u <= 0: return
    y = 1395 + (1 - u) * 40
    f = F("an", 92)
    while d.textlength(a[3], font=f) > 860: f = F("an", f.size - 6)
    fl = flag(a[5], 62); tw = d.textlength(a[3], font=f); x0 = (W - (tw + fl.width + 24)) / 2
    img.paste(fl, (int(x0), int(y - 31))); d.rectangle((x0, y - 31, x0 + fl.width, y + 31), outline=BLACK, width=2)
    d.text((x0 + fl.width + 24, y + 4), a[3], font=f, fill=WHITE, anchor="lm", stroke_width=6, stroke_fill=BLACK)

def counter(img, t, val, t0, label="PASSAGEIROS EM 2025", y=1490, col=AMBER):
    d = ImageDraw.Draw(img)
    s = fmt(val); n = len(s); cw = 70; x = (W - n * (cw + 4)) / 2
    flap(d, x, y, s, n, cw, 96, t, t0, col, 0.06, 0.5)
    d.text((W / 2, y + 126), label, font=BE(40), fill=(180, 180, 190), anchor="mm")

def stamp(img, t, t0, txt, cx=780, cy=1215, ang=-10, col=RED, sz=64):
    if t < t0: return
    u = (t - t0) / 0.22; s = 1 + 1.2 * (1 - ease(u)); a = min(1, u * 2)
    f = F("an", sz); tmp = Image.new("RGBA", (10, 10)); w = int(ImageDraw.Draw(tmp).textlength(txt, font=f)) + 60
    st = Image.new("RGBA", (w, sz + 50), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((4, 4, w - 4, sz + 46), 14, outline=col + (255,), width=7, fill=(255, 255, 255, 225))
    ds.text((w / 2, (sz + 50) / 2 + 2), txt, font=f, fill=col + (255,), anchor="mm")
    st = st.rotate(ang, expand=True, resample=Image.BICUBIC)
    st = st.resize((max(1, int(st.width * s)), max(1, int(st.height * s))), Image.BICUBIC)
    al = st.split()[3].point(lambda p: int(p * a)); img.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), al)

def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    a = A[k - 1]; rank = a[0]
    def fn(t, Dd):
        img = bgimg(); header(img, t)
        board(img, t, rank, gold1=(rank == 1))
        window(img, t, a[7])
        badge(img, t, rank)
        namebar(img, t, a)
        counter(img, t, a[6], max(0.6, WD.first_num(k, 1.0) - 0.1))
        if rank in NOTE:
            txt, key = NOTE[rank]; stamp(img, t, WD.time_of(k, key, Dd - 1.6) - 0.05, txt)
        if rank == 1:
            tp = WD.time_of(k, "dia", Dd - 1.2) - 0.35
            stamp(img, t, max(1.0, WD.time_of(k, "primeiro", 0.5)), "EMBARQUE IMEDIATO", cx=W / 2, cy=600, ang=-4, col=(200, 140, 0), sz=58)
            if t > tp:
                stamp(img, t, tp, "290 MIL POR DIA", cx=760, cy=1225, ang=-8)
        WD.caption(img, k, t, 1735)
        return img
    return fn

def s_hook(t, Dd):
    img = bgimg(); header(img, t)
    board(img, t, 11, hook=True)
    window(img, t, None, closed_txt="?")
    d = ImageDraw.Draw(img)
    u = back((t + 0.2) / 0.35)
    if u > 0:
        d.text((W / 2, 1430), "QUAL É O Nº 1?", font=F("an", 130 * u), fill=AMBER, anchor="mm", stroke_width=9, stroke_fill=BLACK)
    te = WD.time_of(0, "errar", 2.6) - 0.05
    stamp(img, t, te, "VOCÊ VAI ERRAR", cx=W / 2, cy=1560, ang=-6, sz=70)
    WD.caption(img, 0, t, 1735)
    return img

def bar(d, x, y, w, h, frac, col, label, val, t, t0):
    u = ease((t - t0) / 0.7)
    d.rounded_rectangle((x, y, x + w, y + h), 14, fill=(34, 36, 44))
    if u > 0: d.rounded_rectangle((x, y, x + max(28, w * frac * u), y + h), 14, fill=col)
    d.text((x, y - 34), label, font=BE(50), fill=WHITE, anchor="ls")
    d.text((x + w, y - 34), val, font=BE(50), fill=col, anchor="rs")

def s_twist(t, Dd):
    img = bgimg(); header(img, t)
    board(img, t, 1)
    window(img, t, "g00")
    d = ImageDraw.Draw(img)
    u = ease((t - 0.3) / 0.3)
    if u > 0:
        fl = flag("f00", 60); txt = "GUARULHOS (SP)"; f = F("an", 84); tw = d.textlength(txt, font=f); x0 = (W - tw - fl.width - 22) / 2
        img.paste(fl, (int(x0), 1365)); d.text((x0 + fl.width + 22, 1398), txt, font=f, fill=WHITE, anchor="lm", stroke_width=6, stroke_fill=BLACK)
    stamp(img, t, WD.time_of(11, "um", 1.6) - 0.05, "Nº 1 DA AMÉRICA LATINA", cx=W / 2, cy=600, ang=-4, col=(0, 140, 60), sz=54)
    tb = WD.time_of(11, "quarenta", 2.6) - 0.1
    if t > tb:
        d.rectangle((0, 1450, W, 1660), fill=(12, 13, 16))
        bar(d, 90, 1505, 900, 44, 1.0, AMBER, "ATLANTA", "106,3 MI", t, tb)
        bar(d, 90, 1640, 900, 44, 47.1 / 106.3, GRN, "GUARULHOS", "47,1 MI", t, tb + 0.15)
    tm = WD.time_of(11, "metade", 4.0) - 0.1
    stamp(img, t, tm, "NEM METADE!", cx=790, cy=1230, ang=-9)
    WD.caption(img, 11, t, 1760)
    return img

def s_cta(t, Dd):
    img = bgimg(); header(img, t)
    board(img, t, 1, gold1=True)
    d = ImageDraw.Draw(img)
    u = back(t / 0.4)
    d.text((W / 2, 720), "VOCÊ CHUTAVA...", font=F("an", 96 * max(0.01, u)), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    ts = WD.time_of(12, "dubai", 1.2) - 0.1
    for i, (txt, fk, col) in enumerate([("DUBAI", "a02", AMBER), ("ATLANTA", "a01", (255, 205, 60))]):
        a0 = ts + i * 0.35
        if t > a0:
            s = back((t - a0) / 0.3); cx = 255 + i * 570; w, h = int(400 * s), int(460 * s)
            if w < 20: continue
            x0, y0 = int(cx - w / 2), int(1080 - h / 2)
            shadow(img, (x0, y0, x0 + w, y0 + h), r=36)
            d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 36, fill=(240, 236, 226))
            ph = cover(Image.open(D + f"fotos/{fk}.jpg").convert("RGB"), w - 30, int(h * 0.66))
            img.paste(ph, (x0 + 15, y0 + 15), rounded_mask(ph.width, ph.height, 26))
            d.text((cx, y0 + h * 0.84), txt, font=F("an", 84 * s), fill=BLACK, anchor="mm")
    if t > ts + 0.2:
        d.text((W / 2, 1080), "OU", font=F("an", 90), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    tc = WD.time_of(12, "comenta", 2.2) - 0.1
    if t > tc:
        d.text((W / 2, 1420), "COMENTA AÍ 👇".replace(" 👇", ""), font=F("an", 90), fill=AMBER, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    tr = WD.time_of(12, "rankeado", 3.3) - 0.3
    if t > tr: d.text((W / 2, 1540), "SEGUE O RANKEADO BR", font=BE(70), fill=WHITE, anchor="mm")
    d.text((W / 2, 1880), "Dados: ACI World, ranking de 2025 · fotos: Wikimedia Commons", font=IN(24), fill=(140, 145, 160), anchor="mm")
    WD.caption(img, 12, t, 1735)
    return img

def stills(durs):
    out = []
    for k in range(13):
        out.append((k, 0.0)); out.append((k, durs[k] * 0.6))
    out.append((0, 0.5)); out.append((10, durs[10] - 0.3)); out.append((11, durs[11] - 0.2))
    return out

if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
