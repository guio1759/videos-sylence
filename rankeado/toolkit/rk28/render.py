import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
import numpy as np

# Estilo RELÓGIO DE RUA + PICOLÉ DERRETENDO: totem de rua brasileiro (relógio/termômetro de LED com painel de anúncio
# rotativo). O LED conta a temperatura, o anúncio rola e mostra a foto real; à direita um termômetro 40–60 °C com a linha
# do RECORDE DO BRASIL (44,8); embaixo, 10 picolés no asfalto: cada posição derrete um.
D = "/home/claude/rk28/"
WD = Words(D)
AF = "/home/claude/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", max(8, int(sz)))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json"))
RED = (220, 38, 38); GREEN = (0, 140, 66); INK = (44, 14, 20); YEL = (255, 210, 50); LEDC = (255, 120, 20); HOT = (235, 50, 30)
BR = 44.8
# rank, nome, onde, bandeira, °C, foto, palavra do carimbo, carimbo, foco, legenda
A = [
 (10, "JEDÁ", "ARÁBIA SAUDITA · 2010", "sa", 52.0, "je", "beira", "NA BEIRA DO MAR", (0.5, 0.5), "Jedá, Arábia Saudita"),
 (9, "EMIRADOS ÁRABES", "DESERTO · 2002", "ae", 52.1, "ua", "deserto", "NO MEIO DO DESERTO", (0.5, 0.5), "Deserto de Liwa, Emirados (foto do país)"),
 (8, "TURPAN", "XINJIANG · CHINA · 2023", "cn", 52.2, "fm2", "flamejantes", "MONTANHAS FLAMEJANTES", (0.5, 0.5), "Montanhas Flamejantes, Turpan"),
 (7, "TURBAT", "PAQUISTÃO · 2017", "pk", 53.7, "tu", "maio", "E ERA SÓ MAIO!", (0.5, 0.5), "Turbat, Paquistão"),
 (6, "BASRA", "IRAQUE · 2016", "iq", 53.9, "ba", "margem", "NA MARGEM DO RIO", (0.5, 0.5), "Rio Shatt al-Arab, Basra"),
 (5, "MITRIBAH", "KUWAIT · 2016", "kw", 53.9, "kw", "recorde", "RECORDE DA ÁSIA (OMM)", (0.5, 0.5), "Deserto do Kuwait (foto do país)"),
 (4, "AHVAZ", "IRÃ · 2017", "ir", 54.0, "ah", "pontes", "CIDADE DAS PONTES", (0.5, 0.5), "Ponte Branca, Ahvaz"),
 (3, "TIRAT ZVI", "ISRAEL · 1942", "il", 54.0, "tz", "vila", "VILA AGRÍCOLA", (0.5, 0.5), "Tirat Zvi, Israel"),
 (2, "KEBILI", "TUNÍSIA · 1931", "tn", 55.0, "ke3", "oásis", "UM OÁSIS!", (0.5, 0.5), "Entrada do oásis de Kebili"),
 (1, "VALE DA MORTE", "CALIFÓRNIA · EUA · 1913", "us", 56.7, "dv", "califórnia", "NOS ESTADOS UNIDOS!", (0.5, 0.6), "Badwater, Vale da Morte"),
]
def fm(m): return f"{m:.1f}".replace(".", ",")
def cred(k):
    m = META[k]; a = m["artist"]
    if "Unknown" in a: a = "autor desconhecido"
    if a.startswith("File:"): a = "autor não informado"
    if any("\u0590" < c < "\u05ff" for c in a): a = "Asaf.Tz"
    return f"{a} · {m['license']}".replace("Public domain", "domínio público")

_pc = {}
def photo(fk, w, h, foc=(0.5, 0.5)):
    k = (fk, w, h, foc)
    if k not in _pc:
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        if im.width / im.height > 1.9:   # panorama: inteira, com fundo desfocado
            bg = ImageEnhance.Brightness(cover(im, w, h).filter(ImageFilter.GaussianBlur(24))).enhance(0.75)
            q = min(w * 1.45 / im.width, h / im.height); r = im.resize((int(im.width * q), int(im.height * q)), Image.LANCZOS)
            bg.paste(r, ((w - r.width) // 2, (h - r.height) // 2)); im = bg
        else: im = cover(im, w, h, *foc)
        _pc[k] = ImageEnhance.Color(im).enhance(1.12)
    return _pc[k]
_flag = {}
def flag(c, w):
    if (c, w) not in _flag:
        im = Image.open(D + f"flags/{c}.png").convert("RGB"); _flag[(c, w)] = im.resize((w, int(w * 0.75)), Image.LANCZOS)
    return _flag[(c, w)]

def shimmer(im, t, amp):
    if amp < 0.4: return im
    a = np.asarray(im); h = a.shape[0]; y = np.arange(h)
    s = (amp * np.sin(y / 17 + t * 9) + amp * 0.6 * np.sin(y / 7 - t * 13)).astype(int)
    idx = np.clip(np.arange(a.shape[1])[None] + s[:, None], 0, a.shape[1] - 1)
    return Image.fromarray(a[y[:, None], idx])

# ---------- fundo: pôr do sol escaldante + cidade + asfalto ----------
_bg = {}
HOR = 1430
def bgbase(lv):
    if lv not in _bg:
        img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img); q = lv / 10
        top = mixc((255, 150, 60), (190, 20, 30), q); bot = mixc((255, 226, 130), (255, 150, 50), q)
        for y in range(0, HOR, 3): d.rectangle((0, y, W, y + 3), fill=mixc(top, bot, y / HOR))
        g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse((60, 620, 960, 1520), fill=120)
        img.paste((255, 244, 190), (0, 0), g.filter(ImageFilter.GaussianBlur(90))); d = ImageDraw.Draw(img)
        d.ellipse((230, 790, 790, 1350), fill=mixc((255, 248, 200), (255, 220, 120), q))
        r = random.Random(4); x = 0
        while x < W:
            w = r.randint(60, 130); h = r.randint(110, 330); d.rectangle((x, HOR - h, x + w, HOR), fill=mixc((190, 90, 60), (110, 24, 34), q))
            for wy in range(HOR - h + 18, HOR - 20, 34):
                for wx in range(x + 12, x + w - 16, 28):
                    if r.random() < 0.35: d.rectangle((wx, wy, wx + 10, wy + 16), fill=mixc((230, 150, 90), (190, 70, 50), q))
            x += w + r.randint(0, 14)
        for y in range(HOR, H, 3): d.rectangle((0, y, W, y + 3), fill=mixc((92, 66, 66), (38, 30, 38), (y - HOR) / (H - HOR)))
        for i in range(900):
            xx, yy = r.uniform(0, W), r.uniform(HOR + 4, H); c = r.randint(50, 120); d.point((xx, yy), fill=(c, c - 8, c - 6))
        d.rectangle((0, HOR, W, HOR + 12), fill=(214, 190, 160))
        _bg[lv] = img
    return _bg[lv]
def bgimg(t, lv):
    img = bgbase(lv).copy()
    band = img.crop((0, HOR - 340, W, HOR + 60)); img.paste(shimmer(band, t, 3 + lv * 0.45), (0, HOR - 340))
    return img

def header(img, sub="MAIOR TEMPERATURA JÁ REGISTRADA EM CADA PAÍS"):
    d = ImageDraw.Draw(img); d.rectangle((0, 0, W, 150), fill=INK)
    d.text((W / 2, 54), "OS LUGARES MAIS QUENTES DO MUNDO", font=F("an", 60), fill=WHITE, anchor="mm")
    d.text((W / 2, 114), sub, font=BE(42), fill=YEL, anchor="mm")

# ---------- LED de 7 segmentos ----------
SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg", "-": "g", " ": "", "C": "afed", "?": "abge"}
def led_char(d, ch, x, y, w, h, on, off):
    s = w * 0.17; g = 3
    P = {"a": (x + s, y, x + w - s, y + s, 1), "d": (x + s, y + h - s, x + w - s, y + h, 1), "g": (x + s, y + h / 2 - s / 2, x + w - s, y + h / 2 + s / 2, 1),
         "f": (x, y + s, x + s, y + h / 2 - g, 0), "b": (x + w - s, y + s, x + w, y + h / 2 - g, 0), "e": (x, y + h / 2 + g, x + s, y + h - s, 0), "c": (x + w - s, y + h / 2 + g, x + w, y + h - s, 0)}
    for k, (x0, y0, x1, y1, hz) in P.items():
        c = on if k in SEG.get(ch, "") else off
        if hz: d.polygon([(x0, (y0 + y1) / 2), (x0 + s / 2, y0), (x1 - s / 2, y0), (x1, (y0 + y1) / 2), (x1 - s / 2, y1), (x0 + s / 2, y1)], fill=c)
        else: d.polygon([((x0 + x1) / 2, y0), (x1, y0 + s / 2), (x1, y1 - s / 2), ((x0 + x1) / 2, y1), (x0, y1 - s / 2), (x0, y0 + s / 2)], fill=c)
def led(txt, w, h, on, unit=True):
    im = Image.new("RGB", (w, h), (14, 12, 14)); d = ImageDraw.Draw(im); off = (38, 26, 24)
    chh = h - 60; cw = chh * 0.56; gap = 22
    items = []; tot = 0
    for ch in txt:
        ww = 26 if ch in ",:" else cw; items.append((ch, ww)); tot += ww + gap
    if unit: tot += 130
    x = (w - tot + gap) / 2
    for ch, ww in items:
        if ch == ",": d.ellipse((x, h - 58, x + 28, h - 30), fill=on); d.polygon([(x + 28, h - 44), (x + 22, h - 12), (x + 4, h - 10), (x + 12, h - 36)], fill=on)
        elif ch == ":":
            for yy in (0.33, 0.67): d.ellipse((x, 30 + chh * yy - 13, x + 26, 30 + chh * yy + 13), fill=on)
        else: led_char(d, ch, x, 30, ww, chh, on, off)
        x += ww + gap
    if unit:
        d.ellipse((x, 30, x + 34, 64), outline=on, width=9); led_char(d, "C", x + 46, 44, chh * 0.4, chh * 0.62, on, (14, 12, 14))
    glow = im.filter(ImageFilter.GaussianBlur(14)); return ImageChops.screen(im, glow)

# ---------- totem ----------
PX0, PX1 = 40, 800; LY0, LY1 = 384, 610; PY0, PY1 = 650, 1200
PW, PH = PX1 - PX0 - 32, PY1 - PY0 - 32
def ad_blank(rank, rot=0.0, z=1.0):   # verso do anúncio
    im = Image.new("RGB", (PW, PH), YEL); d = ImageDraw.Draw(im)
    for i in range(24):
        a0 = i * 15 + rot; d.pieslice((PW / 2 - 900, PH / 2 - 900, PW / 2 + 900, PH / 2 + 900), a0, a0 + 7.5, fill=(255, 160, 40))
    fs = 330
    while d.textlength(rank, font=F("an", fs)) > PW - 90: fs -= 10
    d.text((PW / 2, PH / 2 - 10), rank, font=F("an", fs * z), fill=HOT, anchor="mm", stroke_width=12, stroke_fill=WHITE); return im
def totem(img, t, ledtxt, lcol, cur, prev=None, roll=0.0, label=None, rank=None, gold=False, unit=True, shake=0):
    """cur/prev = imagens PWxPH; roll 0→1 = anúncio rolando de prev para cur"""
    ox = int(shake * math.sin(t * 90))
    d = ImageDraw.Draw(img)
    d.rectangle((370 + ox, PY1, 470 + ox, HOR + 70), fill=(58, 62, 70)); d.rectangle((370 + ox, PY1, 392 + ox, HOR + 70), fill=(92, 98, 108)); d.ellipse((330, HOR + 50, 510, HOR + 90), fill=(40, 42, 48))
    shadow(img, (PX0 + ox, LY0, PX1 + ox, PY1), r=34, blur=22, alpha=120); d = ImageDraw.Draw(img)
    d.rounded_rectangle((PX0 + ox, LY0 - 14, PX1 + ox, PY1), 34, fill=(70, 75, 84), outline=(130, 136, 146), width=5)
    img.paste(led(ledtxt, PX1 - PX0 - 32, LY1 - LY0, lcol, unit), (PX0 + 16 + ox, LY0))
    if roll >= 1 or prev is None: ad = cur
    else:
        ad = Image.new("RGB", (PW, PH), (30, 30, 34)); o = int((PH + 14) * ease2(roll)); ad.paste(prev, (0, -o)); ad.paste(cur, (0, PH + 14 - o))
    ad = ad.copy(); da = ImageDraw.Draw(ad)
    img.paste(ad, (PX0 + 16 + ox, PY0 + 16 - 32)); d = ImageDraw.Draw(img)
    yb = PY0 - 16; d.rectangle((PX0 + 16 + ox, yb, PX1 - 16 + ox, yb + PH), outline=(20, 20, 24), width=4)
    if label: d.text(((PX0 + PX1) / 2, PY1 - 26), label, font=IN(19), fill=WHITE, anchor="mm")
    if rank is not None:
        d.ellipse((PX1 - 150, yb + 14, PX1 - 30, yb + 134), fill=YEL if gold else WHITE, outline=INK, width=6)
        d.text((PX1 - 90, yb + 75), f"{rank}", font=F("an", 78), fill=INK, anchor="mm")

def nameplate(img, t, name, where, fl, gold=False):
    u = back((t + 0.05) / 0.35)
    if u <= 0: return
    d = ImageDraw.Draw(img); x0 = 50 + max(0, 1 - u) * 800; f = F("an", 104)
    while d.textlength(name, font=f) > 980: f = F("an", f.size - 4)
    d.text((x0, 222), name, font=f, fill=YEL if gold else WHITE, anchor="lm", stroke_width=8, stroke_fill=INK)
    img.paste(flag(fl, 62), (int(x0), 298)); d.text((x0 + 78, 322), where, font=BE(48), fill=WHITE, anchor="lm", stroke_width=4, stroke_fill=INK)

# ---------- termômetro ----------
TX, TY0, TY1 = 930, 440, 1290
def thermo(img, t, cur, lo=40, hi=60, prevs=(), step=5, qmark=False, br=True):
    d = ImageDraw.Draw(img)
    ty = lambda v: TY1 - (TY1 - TY0) * (min(max(v, lo), hi) - lo) / (hi - lo)
    d.rounded_rectangle((TX - 44, TY0 - 40, TX + 44, TY1 + 60), 44, fill=(255, 250, 240), outline=INK, width=7)
    d.ellipse((TX - 78, TY1 + 10, TX + 78, TY1 + 166), fill=(255, 250, 240), outline=INK, width=7)
    d.rectangle((TX - 36, TY1 - 6, TX + 36, TY1 + 60), fill=(255, 250, 240))
    pul = 2 * math.sin(t * 10)
    d.ellipse((TX - 58 - pul, TY1 + 30 - pul, TX + 58 + pul, TY1 + 146 + pul), fill=HOT)
    d.rectangle((TX - 20, ty(cur), TX + 20, TY1 + 60), fill=HOT); d.rectangle((TX - 14, ty(cur) + 6, TX - 7, TY1 + 40), fill=(255, 140, 110))
    n = int((hi - lo) / (step / 5)) + 1
    for i in range(n):
        v = lo + i * step / 5; y = ty(v); b = i % 5 == 0
        d.line((TX + (18 if b else 28), y, TX + 40, y), fill=INK, width=5 if b else 2)
        if b: d.text((TX + 54, y), f"{v:.0f}°", font=BE(44), fill=WHITE, anchor="lm", stroke_width=4, stroke_fill=INK)
    for p in prevs: d.line((TX - 36, ty(p), TX - 22, ty(p)), fill=HOT, width=4)
    if br:
        y = ty(BR); d.polygon([(TX - 22, y), (TX - 50, y - 16), (TX - 50, y + 16)], fill=GREEN)
        d.line((TX - 22, y, TX + 40, y), fill=GREEN, width=6)
        img.paste(flag("br", 52), (TX - 106, int(y) - 20))
        d.text((TX - 80, y + 40), fm(BR) + "°", font=BE(38), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=(0, 80, 40))
    if qmark: d.text((TX, TY0 + 70), "?", font=F("an", 100), fill=HOT, anchor="mm")

# ---------- picolés no asfalto ----------
PC = [(255, 70, 110), (255, 150, 30), (120, 200, 60), (90, 170, 255), (190, 90, 230)]
def pops(img, t, done, live=0.0):
    """done = quantos já derreteram; live = 0..1 derretimento do picolé atual"""
    d = ImageDraw.Draw(img); base = 1690
    for i in range(10):
        cx = 78 + i * 103; m = 1.0 if i < done else (live if i == done else 0.0); c = PC[i % 5]; dk = mixc(c, (0, 0, 0), 0.25)
        if m > 0:
            pw = 14 + 26 * m; d.ellipse((cx - pw, base - 8, cx + pw, base + 14), fill=c); d.ellipse((cx - pw * 0.5, base - 4, cx, base + 3), fill=mixc(c, WHITE, 0.5))
        d.rounded_rectangle((cx - 6, base - 56, cx + 6, base + 2), 5, fill=(226, 190, 140))
        hh = 112 * (1 - m)
        if hh > 8:
            y1 = base - 40; y0 = y1 - hh; wv = 3 * m * math.sin(t * 7 + i)
            d.rounded_rectangle((cx - 25 + wv * 0.5, y0, cx + 25 + wv * 0.5, y1), min(24, hh / 2), fill=c)
            d.rounded_rectangle((cx - 15, y0 + 16, cx - 9, max(y0 + 17, y1 - 16)), 3, fill=mixc(c, WHITE, 0.55)); d.rounded_rectangle((cx + 6, y0 + 16, cx + 11, max(y0 + 17, y1 - 16)), 3, fill=dk)
            if 0 < m < 1:
                for j in (-14, 4, 18):
                    q = (t * 1.6 + j * 0.13 + i) % 1; yy = y1 + q * 38; d.ellipse((cx + j - 5, yy - 5, cx + j + 5, yy + 9), fill=c)

def badge(img, t, t0, v):
    if t < t0: return
    u = back((t - t0) / 0.3); d = ImageDraw.Draw(img); cx, cy = 420, 1276; w = 380 * max(0.05, u)
    d.rounded_rectangle((cx - w, cy - 54, cx + w, cy + 54), 24, fill=GREEN, outline=WHITE, width=6)
    if u > 0.6:
        img.paste(flag("br", 72), (66, cy - 27)); d.text((cx + 44, cy + 1), f"+{fm(v - BR)}° ACIMA DO RECORDE DO BRASIL", font=BE(51), fill=WHITE, anchor="mm")

def stamp(img, t, t0, txt, cx=420, cy=640, ang=-8, col=RED, sz=66):
    if t < t0: return
    u = (t - t0) / 0.22; s = 1 + 1.2 * (1 - ease(u)); a = min(1, u * 2); f = F("an", sz)
    w = int(ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength(txt, font=f)) + 60
    st = Image.new("RGBA", (w, sz + 50), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((4, 4, w - 4, sz + 46), 14, outline=col + (255,), width=7, fill=(255, 255, 255, 240))
    ds.text((w / 2, (sz + 50) / 2 + 2), txt, font=f, fill=col + (255,), anchor="mm")
    st = st.rotate(ang, expand=True, resample=Image.BICUBIC); st = st.resize((int(st.width * s), int(st.height * s)), Image.BICUBIC)
    cx = min(max(cx, st.width / 2 + 10), W - st.width / 2 - 10)
    al = st.split()[3].point(lambda p: int(p * a)); img.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), al)

def tnum(k): return max(0.6, WD.time_of(k, "cinquenta", 1.5) - 0.25)
CNT = 1.0
CAPY = 1800
def zoomed(fk, foc, t):
    ph = photo(fk, PW, PH, foc); s = 1 + 0.05 * min(1, max(0, t) / 5); z = ph.resize((int(PW * s), int(PH * s)))
    ox, oy = (z.width - PW) // 2, (z.height - PH) // 2; return z.crop((ox, oy, ox + PW, oy + PH))
def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    a = A[k - 1]
    def fn(t, Dd):
        gold = a[0] == 1; tn = tnum(k)
        v0 = 40.0 if k == 1 else A[k - 2][4]
        u = ease2((t - tn) / CNT); cur = v0 + (a[4] - v0) * u if t > tn else v0
        img = bgimg(t, k); header(img)
        thermo(img, t, cur, prevs=[x[4] for x in A[:k - 1]])
        reveal = 0.0 if not gold else WD.time_of(10, "é", 1.4)   # nº 1: segura o "?" até "é nos Estados Unidos"
        if gold: reveal = [w["t0"] for w in WD.W[10] if w["w"].strip(",.:!").lower() == "é"][1] - 0.1
        nm_t = t - reveal
        if gold and t < reveal:
            d = ImageDraw.Draw(img); d.text((50, 222), "O Nº 1 É...", font=F("an", 104), fill=YEL, anchor="lm", stroke_width=8, stroke_fill=INK)
            d.text((50, 322), "O SAARA?", font=BE(56), fill=WHITE, anchor="lm", stroke_width=4, stroke_fill=INK)
        else: nameplate(img, nm_t, a[1], a[2], a[3], gold)
        # LED: antes da contagem mostra a marca anterior piscando "--,-"; depois conta
        lt = "--,-" if t < tn else fm(cur)
        col = LEDC if not gold else (255, 60, 30)
        cp = zoomed(a[5], a[8], nm_t); cp = shimmer(cp, t, 9 * max(0, 1 - nm_t / 0.9))
        if gold and t < reveal:
            sa = photo("sa", PW, PH).copy()
            tx = WD.time_of(10, "não", 0.7) - 0.05
            if t > tx:
                ds = ImageDraw.Draw(sa); v = ease((t - tx) / 0.2); r = 200 * v; cx, cy = PW / 2, PH / 2
                for sg in (1, -1): ds.line((cx - r, cy - r * 0.8 * sg, cx + r, cy + r * 0.8 * sg), fill=RED, width=40)
            totem(img, t, "--,-", col, sa, photo(A[8][5], PW, PH, A[8][8]), (t - 0.0) / 0.35, None, None, True)
        else:
            pv = photo("sa", PW, PH) if gold else (ad_blank("TOP 10") if k == 1 else photo(A[k - 2][5], PW, PH, A[k - 2][8]))
            sh = 7 * max(0, 1 - abs(t - tn - CNT) / 0.18) if t > tn else 0
            totem(img, t, lt, col, cp, pv, (nm_t - 0.02) / 0.4, f"{a[9]}  ·  {cred(a[5])}", a[0], gold, shake=sh)
        pops(img, t, k - 1, min(1, max(0, t / Dd)) ** 1.2)
        badge(img, t, tn + CNT, a[4])
        stamp(img, t, WD.time_of(k, a[6], Dd - 1.3) - 0.08 if not gold else WD.time_of(10, "estados", 1.7) - 0.08, a[7], sz=54 if len(a[7]) > 16 else 66, cy=1062 if not gold else 740, cx=420 if not gold else 330) if not (gold and t > tn + CNT + 0.1) else None
        if gold: stamp(img, t, tn + CNT + 0.1, "RECORDE MUNDIAL", cx=330, cy=740, ang=-6, col=(200, 120, 0), sz=74)
        WD.caption(img, k, t, CAPY); return img
    return fn

def s_hook(t, Dd):
    tr = WD.time_of(0, "recorde", 1.2) - 0.1; tp = WD.time_of(0, "nem", 3.9) - 0.1; tb = WD.time_of(0, "quarenta", 2.3) - 0.15
    img = bgimg(t, 2 if t < tp else 6); header(img)
    d = ImageDraw.Draw(img); u = back((t + 0.3) / 0.35)
    if t < tr:
        d.text((50, 222), "O VERÃO COMEÇOU", font=F("an", 100 * u), fill=WHITE, anchor="lm", stroke_width=8, stroke_fill=INK)
        d.text((50, 322), "AGORA! HOJE, 17h50", font=F("an", 68 * u), fill=YEL, anchor="lm", stroke_width=6, stroke_fill=INK)
    elif t < tp:
        nameplate(img, t - tr, "RECORDE DO BRASIL", "ARAÇUAÍ (MG) · NOVEMBRO DE 2023", "br")
    else:
        v = back((t - tp) / 0.3)
        d.text((50, 222), "NEM CHEGA PERTO", font=F("an", 104 * max(0.05, v)), fill=YEL, anchor="lm", stroke_width=8, stroke_fill=INK)
        d.text((50, 322), "DO TOP 10 DO MUNDO!", font=F("an", 68 * max(0.05, v)), fill=WHITE, anchor="lm", stroke_width=6, stroke_fill=INK)
    q = ease2((t - tb) / 0.9) if t > tb else 0
    cur = 40 + 4.8 * q; thermo(img, t, cur, qmark=t > tp, br=t > tb + 0.9)
    if t > tp:   # faixa do top 10 lá em cima
        v = ease((t - tp) / 0.4); ty = lambda x: TY1 - (TY1 - TY0) * (x - 40) / 20
        d = ImageDraw.Draw(img); y0, y1 = ty(56.7), ty(52); xr = TX - 50
        d.line((xr, y0, xr, y0 + (y1 - y0) * v), fill=HOT, width=12); d.line((xr, y0, xr + 14, y0), fill=HOT, width=12); d.line((xr, y1, xr + 14, y1), fill=HOT, width=12)
    ar = zoomed("ar", (0.5, 0.35), t)
    if t < tr:
        sun = ad_blank("VERÃO", t * 40, 1 + 0.07 * math.sin(t * 9)); lt = "17:50"; totem(img, t, lt if t < 0.5 or int(t * 6) % 2 else "17 50", (90, 255, 120), sun, None, 1, None, unit=False)
    elif t < tp:
        totem(img, t, fm(cur) if t > tb else "--,-", LEDC, ar, ad_blank("VERÃO"), (t - tr) / 0.4, "Araçuaí (MG)  ·  " + cred("ar"))
    else:
        totem(img, t, fm(BR), LEDC, ad_blank("?"), ar, (t - tp) / 0.4, None, shake=6 * max(0, 1 - (t - tp) / 0.3))
        stamp(img, t, WD.time_of(0, "perto", 4.3) - 0.05, "FORA DO TOP 10!", cy=1062, sz=70)
    pops(img, t, 0, 0.0)
    if t < 0.35:   # tranco de abertura
        q = 1 + 0.16 * (1 - ease(t / 0.35)); z = img.resize((int(W * q), int(H * q)), Image.BICUBIC); ox, oy = (z.width - W) // 2, (z.height - H) // 3; img = z.crop((ox, oy, ox + W, oy + H))
    WD.caption(img, 0, t, CAPY); return img

_egg = {}
def s_twist(t, Dd):
    ts = WD.time_of(11, "sombra", 0.6) - 0.08; tc = WD.time_of(11, "chão", 1.0) - 0.1; tn = WD.time_of(11, "noventa", 1.9) - 0.2; tw = WD.time_of(11, "água", 3.8) - 0.1
    img = bgimg(t, 10); header(img, "RECORDE DE TEMPERATURA DO CHÃO · 15/07/1972")
    u = ease2((t - tn) / 1.1) if t > tn else 0; cur = 56.7 + (93.9 - 56.7) * u
    thermo(img, t, cur, 40, 100, step=10)
    if t < tc: nameplate(img, 9, "VALE DA MORTE", "56,7° É NA SOMBRA!", "us", True)
    else: nameplate(img, t - tc, "O CHÃO DE LÁ...", "FURNACE CREEK · CALIFÓRNIA", "us", True)
    pv = photo("dv", PW, PH, (0.5, 0.6)); cp = zoomed("fc", (0.5, 0.4), t - tc)
    totem(img, t, fm(cur), (255, 60, 30), cp if t > tc else pv, pv, (t - tc) / 0.4 if t > tc else 1, ("Furnace Creek, onde foi medido  ·  " + cred("fc")) if t > tc else ("Badwater, Vale da Morte  ·  " + cred("dv")), shake=9 * max(0, 1 - abs(t - tn - 1.1) / 0.25))
    if t < tc: stamp(img, t, ts, "NA SOMBRA!", cy=1062, sz=84)
    if t > tn + 1.1:
        v = back((t - tn - 1.1) / 0.3); d = ImageDraw.Draw(img); d.rounded_rectangle((420 - 380 * max(0.05, v), 1222, 420 + 380 * max(0.05, v), 1330), 24, fill=HOT, outline=WHITE, width=6)
        if v > 0.6: d.text((420, 1277), "93,9 °C NO CHÃO (NPS)", font=BE(56), fill=WHITE, anchor="mm")
    stamp(img, t, tw, "QUASE ÁGUA FERVENDO", cy=1070, sz=62)
    pops(img, t, 10, 1)
    # vapor subindo
    if t > tn:
        st = Image.new("L", (W, 420), 0); ds = ImageDraw.Draw(st)
        for i in range(14):
            q = (t * 0.55 + (i * 0.618) % 1) % 1; x = 70 + i * 70 + 20 * math.sin(t * 3 + i); y = 400 - q * 340; r = 14 + 34 * q; ds.ellipse((x - r, y - r, x + r, y + r), fill=int(110 * (1 - q)))
        img.paste(WHITE, (0, 1290), st.filter(ImageFilter.GaussianBlur(10)))
    WD.caption(img, 11, t, CAPY); return img

def s_cta(t, Dd):
    img = bgimg(t, 4); header(img); d = ImageDraw.Draw(img); u = back((t + 0.1) / 0.4)
    d.text((W / 2, 212), "QUANTOS GRAUS AÍ", font=F("an", 112 * max(0.01, u)), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
    d.text((W / 2, 312), "NA SUA CIDADE AGORA?", font=F("an", 80 * max(0.01, u)), fill=YEL, anchor="mm", stroke_width=7, stroke_fill=INK)
    vals = [31, 27, 38, 22, 34, 29, 36, 25]; lt = str(vals[int(t * 5) % 8]) if t < 1.9 else "--"
    ad = Image.new("RGB", (PW, PH), YEL); da = ImageDraw.Draw(ad)
    tc = WD.time_of(12, "comenta", 2.1) - 0.1
    da.text((PW / 2, 60), "COMENTA ASSIM:", font=BE(66), fill=INK, anchor="mm")
    for i, (tx, tt) in enumerate([("CUIABÁ · 38°", tc), ("CURITIBA · 22°", tc + 0.35), ("SUA CIDADE · ?°", tc + 0.75)]):
        if t < tt: continue
        v = back((t - tt) / 0.3); y = 165 + i * 125; w = 330 * max(0.05, v)
        da.rounded_rectangle((PW / 2 - w, y - 50, PW / 2 + w, y + 50), 40, fill=WHITE if i < 2 else HOT, outline=INK, width=5)
        if v > 0.6: da.text((PW / 2, y), tx, font=F("an", 62), fill=INK if i < 2 else WHITE, anchor="mm")
    totem(img, t, lt, (90, 255, 120), ad, None, 1); thermo(img, t, 41 + 3 * math.sin(t * 5), qmark=True, br=True)
    pops(img, t, 10, 1); d = ImageDraw.Draw(img)
    tr = WD.time_of(12, "segue", 3.6) - 0.1
    if t > tr:
        v = back((t - tr) / 0.3); w = 380 * max(0.05, v); d.rounded_rectangle((420 - w, 1222, 420 + w, 1330), 24, fill=RED, outline=WHITE, width=6)
        if v > 0.6: d.text((420, 1277), "SEGUE O RANKEADO BR", font=BE(76), fill=WHITE, anchor="mm")
    d.text((W / 2, 1880), "Fontes: OMM · Visual Capitalist (jun/2026) · BBC Science Focus · National Park Service · Inmet", font=IN(19), fill=WHITE, anchor="mm")
    d.text((W / 2, 1905), "Marcas de 1913, 1931 e 1942 são contestadas por parte dos cientistas · fotos: ver descrição", font=IN(19), fill=WHITE, anchor="mm")
    WD.caption(img, 12, t, CAPY); return img

def stills(durs):
    out = [(k, durs[k] * 0.8) for k in range(13)]
    out += [(0, 0.0), (0, 0.5), (0, 1.0), (0, 3.4), (1, 0.2), (1, 1.0), (10, 0.9), (10, 1.7), (11, 0.8), (11, 2.6), (12, 1.0)]
    return out
if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
