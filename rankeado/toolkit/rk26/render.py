import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo TELEFÉRICO + ALTÍMETRO "NEBLINÔMETRO": céu que escurece com a altitude, Andes ao fundo,
# cabine de teleférico pendurada no cabo (a foto real é a JANELA da cabine; portas deslizam e revelam),
# torres do cabo passando para baixo enquanto sobe, régua de altitude à esquerda com a linha vermelha
# do PICO DA NEBLINA (2.995 m, ponto mais alto do Brasil) e o selo "+X m acima do Pico da Neblina".
D = "/home/claude/rk26/"
WD = Words(D)
AF = "/home/claude/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def CV(sz): return ImageFont.truetype(AF + "Caveat-Bold.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json"))
RED = (220, 38, 38); GREEN = (22, 150, 70); INK = (20, 26, 44); GOLD_ = (255, 196, 40); CAB = (232, 60, 40); CAB_D = (150, 30, 20)
NEB = 2995
# rank, nome, onde, bandeira, altitude, foto, palavra do carimbo, carimbo, foco
A = [
 (10, "SHANGRI-LA", "YUNNAN · CHINA", "cn", 3160, "sg2", "livro", "NOME DE LIVRO!", (0.5, 0.5)),
 (9, "CUSCO", "PERU", "pe", 3399, "cu2", "inca", "CAPITAL INCA", (0.5, 0.5)),
 (8, "LA PAZ", "BOLÍVIA", "bo", 3640, "lp", "governo", "SEDE DE GOVERNO", (0.5, 0.5)),
 (7, "LHASA", "TIBETE · CHINA", "cn", 3658, "lh", "potala", "PALÁCIO DE POTALA", (0.5, 0.5)),
 (6, "ORURO", "BOLÍVIA", "bo", 3706, "or2", "unesco", "PATRIMÔNIO UNESCO", (0.5, 0.4)),
 (5, "PUNO", "PERU", "pe", 3819, "pu", "titicaca", "LAGO TITICACA", (0.5, 0.5)),
 (4, "JULIACA", "PERU", "pe", 3825, "ju2", "ventos", "CIDADE DOS VENTOS", (0.5, 0.5)),
 (3, "SHIGATSE", "TIBETE · CHINA", "cn", 3836, "sh", "tibetana", "2ª MAIOR DO TIBETE", (0.5, 0.45)),
 (2, "POTOSÍ", "BOLÍVIA", "bo", 4090, "po", "prata", "MONTANHA DE PRATA", (0.5, 0.5)),
 (1, "EL ALTO", "BOLÍVIA", "bo", 4150, "ea", "milhão", "+1 MILHÃO DE PESSOAS", (0.5, 0.5)),
]
NOMES = {"pn": "Pico da Neblina (AM)", "tel": "Mi Teleférico · La Paz e El Alto",
         "lr2": "La Rinconada, Peru · vilarejo do ouro"}

def fmt(n): return f"{int(round(n)):,}".replace(",", ".")

# ---------- fotos ----------
_pc = {}
def photo(fk, w, h, foc=(0.5, 0.5)):
    k = (fk, w, h, foc)
    if k not in _pc:
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        r_im, r_box = im.width / im.height, w / h
        if r_im < r_box / 1.4 or r_im > r_box * 1.6:
            bg = cover(im, w, h).filter(ImageFilter.GaussianBlur(26)); bg = ImageEnhance.Brightness(bg).enhance(0.65)
            s = min(w / im.width, h / im.height); fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
            bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); _pc[k] = bg
        else: _pc[k] = cover(im, w, h, *foc)
    return _pc[k]
def cred(fk):
    m = META.get(fk, {}); a = (m.get("artist") or "autor desconhecido").replace("\n", " ").strip()
    lic = m.get("license", "").replace("Public domain", "domínio público")
    if any(ord(ch) > 0x2000 for ch in a): a = "autor na descrição"
    return f"Foto: {a[:36]} ({lic}) · Wikimedia Commons"
_flag = {}
def flag(c, w):
    if (c, w) not in _flag:
        im = Image.open(D + f"flags/{c}.png").convert("RGB"); _flag[(c, w)] = im.resize((w, int(w * 0.75)), Image.LANCZOS)
    return _flag[(c, w)]

# ---------- fundo: céu + Andes + nuvens, escurece com a altitude ----------
def _ridge(seed, base, amp, n=60):
    r = random.Random(seed); pts = []; y = base
    for i in range(n + 1):
        x = i * W / n; y = base - amp * (0.5 + 0.5 * math.sin(i * 0.37 + seed)) - r.uniform(0, amp * 0.5)
        pts.append((x, y))
    return pts
R1 = _ridge(3, 1500, 420, 16); R2 = _ridge(7, 1750, 300, 22)
def bgimg(t, alt):
    u = min(1, alt / 5200)
    top = mixc((120, 185, 240), (22, 30, 92), u); bot = mixc((205, 230, 250), (120, 150, 215), u)
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for y in range(0, H, 4): d.rectangle((0, y, W, y + 4), fill=mixc(top, bot, y / H))
    sh = alt * 0.07   # parallax: montanhas descem conforme sobe
    p1 = [(x, y + sh) for x, y in R1]; d.polygon(p1 + [(W, H), (0, H)], fill=(240, 244, 252))
    d.polygon([(x, y + 46) for x, y in p1] + [(W, H), (0, H)], fill=mixc((110, 120, 150), (70, 75, 120), u))
    p2 = [(x, y + sh * 1.6) for x, y in R2]; d.polygon(p2 + [(W, H), (0, H)], fill=mixc((80, 95, 90), (50, 55, 85), u))
    r = random.Random(11)
    for i in range(7):   # nuvens
        cx = (r.uniform(0, W) + t * 18 * (1 + i % 3)) % (W + 400) - 200; cy = r.uniform(300, 1500) + sh * 0.5
        for j in range(4): d.ellipse((cx + j * 50 - 70, cy - 30 - (j % 2) * 18, cx + j * 50 + 40, cy + 30), fill=mixc((255, 255, 255), (170, 180, 220), u))
    return img

def header(img, sub="ALTITUDE · CIDADES COM MAIS DE 100 MIL HABITANTES"):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 150), fill=INK)
    d.text((W / 2, 54), "AS CIDADES MAIS ALTAS DO MUNDO", font=F("an", 62), fill=WHITE, anchor="mm")
    d.text((W / 2, 114), sub, font=BE(40), fill=(255, 190, 120), anchor="mm")

# ---------- régua de altitude ----------
RX0, RX1, RY0, RY1 = 24, 200, 380, 1680
def ry(h, hmax): return RY1 - (RY1 - RY0) * h / hmax
def ruler(img, cur, hmax=4500, prevs=(), gold=False, qmarks=False):
    pan = Image.new("RGBA", (RX1 - RX0, RY1 - RY0 + 60), (12, 18, 40, 190)); img.paste(pan, (RX0, RY0 - 30), pan)
    d = ImageDraw.Draw(img)
    for h in range(0, int(hmax) + 1, 500):
        y = ry(h, hmax); big = h % 1000 == 0
        d.line((RX1 - (40 if big else 22), y, RX1 - 4, y), fill=WHITE, width=3 if big else 2)
        if big and h and abs(h - NEB) > 200: d.text((RX1 - 48, y), fmt(h), font=BE(34), fill=WHITE, anchor="rm")
    d.text(((RX0 + RX1) / 2, RY1 + 14), "0 m", font=BE(30), fill=WHITE, anchor="mm")
    y = ry(760, hmax); d.line((RX0 + 6, y, RX1 - 4, y), fill=(160, 200, 255), width=3)
    d.text((RX0 + 10, y - 16), "SÃO PAULO", font=BE(24), fill=(160, 200, 255), anchor="lm")
    y = ry(NEB, hmax)
    for x in range(RX0 - 10, RX1 + 30, 22): d.line((x, y, x + 12, y), fill=RED, width=6)
    img.paste(flag("br", 44), (RX0 + 8, int(y + 10)))
    d.text((RX0 + 58, y + 26), "NEBLINA", font=BE(28), fill=(255, 120, 110), anchor="lm")
    for p in prevs:
        yy = ry(p, hmax); d.line((RX1 - 30, yy, RX1 + 6, yy), fill=(255, 255, 255, 120), width=2)
    if qmarks:
        for i in range(10): d.text((RX0 + 30 + (i % 2) * 60, ry(3200 + i * 100, hmax)), "?", font=F("an", 34), fill=GOLD_, anchor="mm")
    if cur > 0:
        yy = ry(cur, hmax); col = GOLD_ if gold else (255, 255, 255)
        d.rectangle((RX0 + 6, yy, RX0 + 22, RY1), fill=col)
        d.polygon([(RX1 + 2, yy), (RX1 + 30, yy - 18), (RX1 + 30, yy + 18)], fill=col, outline=INK)

# ---------- cabo, torres e cabine ----------
CB0 = (210, 620); CB1 = (W + 40, 300)   # cabo (sobe da esquerda p/ direita)
def cable_y(x): return CB0[1] + (CB1[1] - CB0[1]) * (x - CB0[0]) / (CB1[0] - CB0[0])
def cables(img, climb):
    d = ImageDraw.Draw(img)
    d.line((CB0[0] - 60, cable_y(CB0[0] - 60), CB1[0], CB1[1]), fill=(30, 30, 36), width=6)
    d.line((CB0[0] - 60, cable_y(CB0[0] - 60) + 26, CB1[0], CB1[1] + 26), fill=(30, 30, 36), width=4)
    # torre passando (desce enquanto a cabine sobe)
    ty = (climb * 0.9) % 2600 - 600
    tx = 930
    for k in range(2):
        yb = ty + k * 1300
        if -400 < yb < H + 200:
            x = 1000 if k == 0 else 260
            d.line((x - 60, yb + 900, x - 10, yb), fill=(60, 64, 76), width=14); d.line((x + 60, yb + 900, x + 10, yb), fill=(60, 64, 76), width=14)
            for j in range(1, 6): d.line((x - 60 + j * 10, yb + 900 - j * 170, x + 60 - j * 10, yb + 900 - j * 170 - 120), fill=(60, 64, 76), width=6)
            d.rectangle((x - 70, yb - 16, x + 70, yb + 6), fill=(60, 64, 76))

CX0, CY0, CX1, CY1 = 240, 470, 1048, 1150     # cabine
PX0, PY0, PX1, PY1 = 280, 560, 1008, 1040     # janela (foto)
def cabin(img, t, t0, fk, foc=(0.5, 0.5), rank=None, gold=False, door_t=None, label=None, blur=False):
    u = back((t - t0) / 0.45)
    if u <= 0.01: return
    sw = 1.6 * math.sin(t * 2.2) * (1 - 0.0)
    cw, ch = CX1 - CX0, CY1 - CY0 + 120
    c = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    body = GOLD_ if gold else CAB; dark = (160, 110, 0) if gold else CAB_D
    # braço/pinça até o cabo
    dc.rectangle((cw / 2 - 10, 0, cw / 2 + 10, 110), fill=(40, 40, 48))
    dc.rounded_rectangle((cw / 2 - 60, 0, cw / 2 + 60, 36), 10, fill=(55, 55, 64))
    dc.rounded_rectangle((0, 100, cw, ch - 1), 46, fill=body, outline=dark, width=8)
    dc.rectangle((20, ch - 90, cw - 20, ch - 60), fill=dark)
    # janela com foto
    pw, ph = PX1 - PX0, PY1 - PY0
    if fk == "?":
        p = photo("ea", pw, ph).filter(ImageFilter.GaussianBlur(24))
    else:
        p = photo(fk, pw, ph, foc).copy()
        if blur: p = p.filter(ImageFilter.GaussianBlur(20))
    s = 1 + 0.05 * min(1, max(0, t - t0) / 5)
    z = p.resize((int(pw * s), int(ph * s))); ox, oy = (z.width - pw) // 2, (z.height - ph) // 2; p = z.crop((ox, oy, ox + pw, oy + ph))
    # portas deslizando
    dt = (t - t0 - 0.35) / 0.55 if door_t is None else door_t
    op = ease(dt)
    if op < 1:
        dp = ImageDraw.Draw(p); half = pw / 2 * (1 - op)
        for x0, x1 in ((0, half), (pw - half, pw)):
            dp.rectangle((x0, 0, x1, ph), fill=(200, 205, 215)); dp.rectangle((x0, 0, x1, ph), outline=(120, 125, 140), width=6)
        if half > 30:
            dp.line((half, 0, half, ph), fill=(60, 60, 70), width=6); dp.line((pw - half, 0, pw - half, ph), fill=(60, 60, 70), width=6)
            dp.text((half - 40, ph / 2), "◀", font=IN(40), fill=(80, 80, 90), anchor="mm")
    c.paste(p, (PX0 - CX0, PY0 - CY0 + 100))
    dc.rectangle((PX0 - CX0, PY0 - CY0 + 100, PX1 - CX0, PY1 - CY0 + 100), outline=(30, 30, 36), width=10)
    dc.line(((PX0 + PX1) / 2 - CX0, PY0 - CY0 + 100, (PX0 + PX1) / 2 - CX0, PY0 - CY0 + 120), fill=(30, 30, 36), width=8)
    if rank is not None:
        dc.ellipse((cw - 150, 112, cw - 30, 232), fill=WHITE, outline=dark, width=6)
        dc.text((cw - 90, 174), f"{rank}", font=F("an", 82), fill=dark if not gold else (150, 90, 0), anchor="mm")
    lab = label or NOMES.get(fk)
    txt = cred(fk) if fk != "?" else "?"
    if fk != "?":
        dc.text((cw / 2, ch - 42), (lab + "  ·  " if lab else "") + txt, font=IN(17 if lab else 19), fill=WHITE, anchor="mm")
    c = c.rotate(sw, resample=Image.BICUBIC, center=(cw / 2, 0))
    sc = 0.75 + 0.25 * u
    c = c.resize((int(c.width * sc), int(c.height * sc)), Image.BICUBIC)
    x = CX0 + (cw - c.width) / 2 + (1 - u) * -500; y = CY0 - 100 + (1 - u) * 300
    img.paste(c, (int(x), int(y)), c)
    if fk == "?":
        ImageDraw.Draw(img).text(((PX0 + PX1) / 2 + (1 - u) * -500, (PY0 + PY1) / 2), "?", font=F("an", 300), fill=WHITE, anchor="mm", stroke_width=10, stroke_fill=INK)

def nameplate(img, t, t0, name, where, fl, gold=False):
    u = back((t - t0 - 0.1) / 0.4)
    if u <= 0: return
    d = ImageDraw.Draw(img); x0 = 240 + (1 - u) * 800
    f = F("an", 96)
    while d.textlength(name, font=f) > W - 260: f = F("an", f.size - 4)
    d.text((x0, 228), name, font=f, fill=GOLD_ if gold else WHITE, anchor="lm", stroke_width=7, stroke_fill=INK)
    img.paste(flag(fl, 60), (int(x0), 300)); d.text((x0 + 74, 324), where, font=BE(48), fill=WHITE, anchor="lm", stroke_width=3, stroke_fill=INK)

def altbox(img, t, cur, alt, gold=False, show_neb=True, neb_t=None):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 240, 1290, 1048, 1650
    pan = Image.new("RGBA", (x1 - x0, y1 - y0), (12, 18, 40, 215)); img.paste(pan, (x0, y0), pan)
    d.rounded_rectangle((x0, y0, x1, y1), 20, outline=GOLD_ if gold else WHITE, width=5)
    d.text((x0 + 30, y0 + 44), "ALTITUDE", font=BE(50), fill=(255, 190, 120), anchor="lm")
    d.text(((x0 + x1) / 2 + 170, y0 + 140), fmt(cur), font=F("an", 150), fill=GOLD_ if gold else WHITE, anchor="rm")
    d.text(((x0 + x1) / 2 + 186, y0 + 160), "METROS", font=F("an", 64), fill=(170, 200, 255), anchor="lm")
    if show_neb and neb_t is not None and t > neb_t:
        v = back((t - neb_t) / 0.3); diff = alt - NEB
        bw = int((x1 - x0 - 60) * max(0.05, v))
        d.rounded_rectangle(((x0 + x1) / 2 - bw / 2, y0 + 240, (x0 + x1) / 2 + bw / 2, y0 + 330), 16, fill=GREEN)
        if v > 0.6:
            img.paste(flag("br", 56), (x0 + 50, y0 + 264))
            d.text((x0 + 124, y0 + 286), f"+{fmt(diff)} m ACIMA DO PICO DA NEBLINA", font=F("an", 46), fill=WHITE, anchor="lm")

def stamp(img, t, t0, txt, cx=740, cy=640, ang=-8, col=RED, sz=66):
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
        img = bgimg(t, cur);
        cables(img, cur)
        header(img)
        prevs = [x[4] for x in A[:k - 1]]
        ruler(img, cur, 4500, prevs, gold)
        nameplate(img, t, 0.0, a[1], a[2], a[3], gold)
        cabin(img, t, 0.05, a[5], a[8], a[0], gold)
        altbox(img, t, cur, a[4], gold, True, tn + 1.65)
        tc = WD.time_of(k, a[6], Dd - 1.3) - 0.08
        stamp(img, t, tc, a[7], sz=54 if len(a[7]) > 16 else 64, cy=700, cx=600)
        if gold:
            tg = WD.time_of(10, "primeira", 0.3) + 0.4
            stamp(img, t, tg, "Nº 1 DO MUNDO", cx=420, cy=930, ang=6, col=(200, 140, 0), sz=80)
        WD.caption(img, k, t, CAPY)
        return img
    return fn

def s_hook(t, Dd):
    tm = WD.time_of(0, "mais", 1.0) - 0.1
    tb = WD.time_of(0, "brasil", 3.0) - 0.1
    tt = WD.time_of(0, "teleférico", 4.0) - 0.15
    img = bgimg(t, 1200 + 400 * min(1, t / 4)); cables(img, t * 200); header(img)
    ruler(img, 0, 4500, (), False, qmarks=t > tm)
    d = ImageDraw.Draw(img)
    u = back((t + 0.3) / 0.35)
    d.text((240, 228), "10 CIDADES ACIMA", font=F("an", 92 * max(0.05, u)), fill=WHITE, anchor="lm", stroke_width=7, stroke_fill=INK)
    d.text((240, 322), "DO TOPO DO BRASIL", font=F("an", 76 * max(0.05, u)), fill=GOLD_, anchor="lm", stroke_width=6, stroke_fill=INK)
    if t < tt:
        cabin(img, t, -1, "pn", (0.5, 0.5), None, False, door_t=1.0)
        if t > tb:
            stamp(img, t, tb, "2.995 m · TOPO DO BRASIL", cx=640, cy=1000, ang=-5, col=GREEN, sz=58)
    else:
        cabin(img, t, tt, "?", rank="?", gold=True, door_t=1.0)
    stamp(img, t, tm, "TODAS MAIS ALTAS!", cx=640, cy=600, ang=-7, sz=72)
    if t > tt:
        v = back((t - tt) / 0.3)
        d = ImageDraw.Draw(img)
        d.text((640, 1440), "SOBE NO TELEFÉRICO!", font=F("an", 96 * max(0.05, v)), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=INK)
    WD.caption(img, 0, t, CAPY)
    return img

def s_twist(t, Dd):
    tv = WD.time_of(11, "vilarejo", 3.4) - 0.2
    tm = WD.time_of(11, "maior", 1.5) - 0.1
    tc = WD.time_of(11, "cinco", 5.0) - 0.5
    if t < tv:
        img = bgimg(t, 3700); cables(img, t * 300); header(img, "EL ALTO E LA PAZ: CIDADES VIZINHAS")
        ruler(img, 4150, 4500, [x[4] for x in A], True)
        nameplate(img, t, -1, "MI TELEFÉRICO", "LA PAZ · EL ALTO", "bo")
        cabin(img, t, -1, "tel", (0.5, 0.5), None, False, door_t=1.0)
        stamp(img, t, tm, "MAIOR DO MUNDO · GUINNESS", cx=640, cy=560, ang=-6, sz=56)
        d = ImageDraw.Draw(img)
        x0, y0, x1, y1 = 240, 1290, 1048, 1650
        pan = Image.new("RGBA", (x1 - x0, y1 - y0), (12, 18, 40, 215)); img.paste(pan, (x0, y0), pan)
        d.rounded_rectangle((x0, y0, x1, y1), 20, outline=WHITE, width=5)
        d.text(((x0 + x1) / 2, y0 + 110), "TRANSPORTE PÚBLICO", font=F("an", 74), fill=WHITE, anchor="mm")
        d.text(((x0 + x1) / 2, y0 + 220), "DE CABINE NO CÉU", font=F("an", 74), fill=GOLD_, anchor="mm")
        d.text(((x0 + x1) / 2, y0 + 310), "El Alto 4.150 m  ·  La Paz 3.640 m", font=BE(44), fill=(170, 200, 255), anchor="mm")
    else:
        cur = counting(t, tc, 4150, 5100, 1.0)
        img = bgimg(t, cur); cables(img, cur); header(img, "FORA DA LISTA: MENOS DE 100 MIL HABITANTES")
        ruler(img, cur, 5500, [x[4] for x in A], True)
        nameplate(img, t, tv, "LA RINCONADA", "PERU · VILAREJO", "pe")
        cabin(img, t, tv, "lr2", (0.5, 0.5), None, True, label=NOMES["lr2"])
        altbox(img, t, cur, 5100, True, False)
        if t > tc + 1.0: stamp(img, t, tc + 1.0, "AINDA MAIS ALTO!", cx=700, cy=560, ang=-6, sz=70)
    WD.caption(img, 11, t, CAPY)
    return img

def s_cta(t, Dd):
    img = bgimg(t, 4150); cables(img, 0); header(img)
    d = ImageDraw.Draw(img)
    u = back(t / 0.4)
    d.text((W / 2, 250), "VOCÊ MORARIA A", font=F("an", 96 * max(0.01, u)), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=INK)
    d.text((W / 2, 360), "4.000 METROS?", font=F("an", 120 * max(0.01, u)), fill=GOLD_, anchor="mm", stroke_width=8, stroke_fill=INK)
    ph = photo("ea", 900, 520)
    shadow(img, (90, 450, 990, 970), r=20, blur=18)
    img.paste(ph, (90, 450)); d = ImageDraw.Draw(img)
    d.rectangle((90, 450, 990, 970), outline=WHITE, width=6)
    d.text((540, 995), "El Alto, Bolívia · 4.150 m · " + cred("ea"), font=IN(18), fill=WHITE, anchor="mm")
    for i, (lab, key, td, col) in enumerate([("SIM", "sim", 1.8, GREEN), ("NÃO", "não", 2.2, RED)]):
        a0 = WD.time_of(12, key, td) - 0.15
        if t < a0: continue
        s = back((t - a0) / 0.3)
        if s < 0.05: continue
        cx = 300 + i * 480; cy = 1180; w2 = 200 * s; h2 = 100 * s
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), 30, fill=col, outline=WHITE, width=6)
        d.text((cx, cy), lab, font=F("an", int(120 * s)), fill=WHITE, anchor="mm")
    tc = WD.time_of(12, "comenta", 2.8) - 0.1
    if t > tc: d.text((W / 2, 1400), "COMENTA AÍ", font=F("an", 110), fill=GOLD_, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    tr = WD.time_of(12, "rankeado", 3.4) - 0.3
    if t > tr: d.text((W / 2, 1530), "SEGUE O RANKEADO BR", font=BE(84), fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=INK)
    d.text((W / 2, 1905), "Altitudes: Wikipedia (List of highest large cities) · Culture Trip · Olhar Digital · fotos: ver descrição", font=IN(18), fill=WHITE, anchor="mm")
    WD.caption(img, 12, t, CAPY)
    return img

def stills(durs):
    out = [(k, durs[k] * 0.75) for k in range(13)]
    out += [(0, 0.0), (0, 0.5), (0, 1.0), (1, 0.3), (1, 0.8), (11, 1.5), (11, durs[11] - 0.3), (12, durs[12] - 0.2)]
    return out

if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
