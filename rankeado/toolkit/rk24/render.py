import sys, json, math, random, os
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo CADERNO DE CAMPO + ESCALADA: fundo de floresta escura com névoa, ficha de botânico (papel creme com fita)
# trazendo a foto real, e à direita uma RÉGUA de 0–120 m onde a árvore CRESCE em escala ao lado de um prédio
# (1 andar = 3 m) enquanto um ESCALADOR sobe a corda até o topo com o contador de metros.
D = "/home/claude/rk24/"
WD = Words(D)
AF = "/home/claude/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def CV(sz): return ImageFont.truetype(AF + "Caveat-Bold.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
META = json.load(open(D + "fotos/meta.json"))
RED = (205, 40, 35); LEAF = (120, 200, 90); LEAF_D = (40, 90, 45); PAPER = (244, 236, 214); INK = (40, 34, 28)
GOLD_ = (255, 196, 40); BARK = (120, 78, 44); SKY = (190, 225, 245)
# rank, nome, onde, bandeira, metros, foto, palavra do carimbo, carimbo, foco(x,y)
A = [
 (10, "ABETO-NOBRE", "WASHINGTON · EUA", "us", 89.9, "a10", "trinta", "30 ANDARES", (0.5, 0.5)),
 (9, "EUCALIPTO-MANNA", "TASMÂNIA · AUSTRÁLIA", "au", 91.3, "a09", "tasmânia", "TASMÂNIA", (0.5, 0.5)),
 (8, "EUCALIPTO-AZUL", "TASMÂNIA · AUSTRÁLIA", "au", 92.0, "a08", "parente", "PARENTE DO NOSSO", (0.5, 0.5)),
 (7, "CENTURION", "TASMÂNIA · AUSTRÁLIA", "au", 96.0, "a07", "incêndio", "SOBREVIVEU AO FOGO", (0.5, 0.5)),
 (6, "SEQUOIA-GIGANTE", "CALIFÓRNIA · EUA", "us", 96.4, "a06", "volume", "MAIOR EM VOLUME", (0.5, 0.5)),
 (5, "MENARA", "BORNÉU · MALÁSIA", "my", 97.6, "a05b", "tropical", "Nº 1 DOS TRÓPICOS", (0.15, 0.3)),
 (4, "ABETO-DE-DOUGLAS", "OREGON · EUA", "us", 99.5, "a04b", "quase", "QUASE 100 M", (0.55, 0.5)),
 (3, "ESPRUCE-DE-SITKA", "CALIFÓRNIA · EUA", "us", 100.2, "a03", "achado", "ACHADO EM 2021", (0.5, 0.5)),
 (2, "CIPRESTE-DO-TIBETE", "TIBETE · CHINA", "cn", 102.3, "a02", "ásia", "Nº 1 DA ÁSIA", (0.5, 0.5)),
 (1, "HYPERION", "CALIFÓRNIA · EUA", "us", 116.1, "rw", "andares", "≈ 39 ANDARES", (0.5, 0.5)),
]
NOMES = {"a05b": "meranti-amarelo, espécie do Menara", "rw": "sequoia-vermelha, espécie do Hyperion"}
def mfmt(v): return f"{v:.1f}".replace(".", ",")

# ---------- fotos ----------
_pc = {}
def photo(fk, w, h, foc=(0.5, 0.5)):
    k = (fk, w, h, foc)
    if k not in _pc:
        im = Image.open(D + f"fotos/{fk}.jpg").convert("RGB")
        r_im, r_box = im.width / im.height, w / h
        if r_im > r_box * 1.6 and fk not in ("a05b", "a04b", "rw"):   # muito largo: inteira + fundo desfocado
            bg = cover(im, w, h).filter(ImageFilter.GaussianBlur(26)); bg = ImageEnhance.Brightness(bg).enhance(0.6)
            s = min(w / im.width, h / im.height); fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
            bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); _pc[k] = bg
        else: _pc[k] = cover(im, w, h, *foc)
    return _pc[k]
def cred(fk):
    m = META.get(fk, {}); a = (m.get("artist") or "autor desconhecido").replace("\n", " ")
    a = a.replace(" (talk)", "").replace(" (talk · contribs)", "")
    return f"Foto: {a[:40]} ({m.get('license', '')}) · Wikimedia Commons"

_flag = {}
def flag(c, w):
    if (c, w) not in _flag:
        p = D + f"flags/{c}.png"
        im = Image.open(p).convert("RGB") if os.path.exists(p) else Image.new("RGB", (40, 30), (90, 90, 90))
        _flag[(c, w)] = im.resize((w, int(w * 0.75)), Image.LANCZOS)
    return _flag[(c, w)]

# ---------- fundo: floresta escura com névoa e silhuetas de troncos ----------
_bg = None
def bgimg(t=0.0):
    global _bg
    if _bg is None:
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H): d.line((0, y, W, y), fill=mixc((22, 48, 36), (6, 16, 12), y / H))
        rnd = random.Random(3)
        for i in range(26):     # troncos ao fundo
            x = rnd.randrange(-40, W); w = rnd.randrange(18, 60); c = rnd.randrange(14, 30)
            d.rectangle((x, 0, x + w, H), fill=(c, c + 10, c + 6))
        im = im.filter(ImageFilter.GaussianBlur(6))
        d = ImageDraw.Draw(im)
        for _ in range(9000):
            x, y = rnd.randrange(W), rnd.randrange(H); c = rnd.randrange(20, 46); d.point((x, y), fill=(c, c + 14, c + 8))
        _bg = im
    img = _bg.copy()
    # névoa passando
    fog = Image.new("L", (W, H), 0); df = ImageDraw.Draw(fog)
    for i in range(5):
        x = ((i * 300 + t * 40) % (W + 600)) - 300; y = 300 + i * 330
        df.ellipse((x, y, x + 700, y + 160), fill=34)
    fog = fog.filter(ImageFilter.GaussianBlur(50))
    img.paste((200, 220, 210), (0, 0), fog)
    # folhinhas caindo
    d = ImageDraw.Draw(img); rnd = random.Random(11)
    for i in range(14):
        x0 = rnd.random() * W; sp = 60 + rnd.random() * 60; ph = rnd.random() * 10
        y = (rnd.random() * H + t * sp) % H; x = x0 + 30 * math.sin(t * 1.3 + ph)
        d.ellipse((x - 9, y - 5, x + 9, y + 5), fill=(90, 150, 60))
    return img

def header(img):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 150), fill=(12, 26, 18))
    d.rectangle((0, 146, W, 152), fill=LEAF)
    d.text((W / 2, 58), "AS ÁRVORES MAIS ALTAS DO MUNDO", font=F("an", 60), fill=WHITE, anchor="mm")
    d.text((W / 2, 116), "RECORDE DE CADA ESPÉCIE · ALTURA EM METROS", font=BE(38), fill=LEAF, anchor="mm")

# ---------- plaquinha de madeira (nome) ----------
SY = 178
def plate(img, t, t0, rank, name, where, fl, gold=False):
    u = back((t - t0) / 0.45)
    if u <= 0: return
    y = SY - (1 - u) * 300
    d = ImageDraw.Draw(img)
    shadow(img, (40, y, W - 40, y + 190), r=16, blur=16, alpha=170)
    col = (150, 104, 50) if not gold else (176, 132, 30)
    d.rounded_rectangle((40, y, W - 40, y + 190), 16, fill=col, outline=(70, 44, 20), width=5)
    for j in range(6):   # veios da madeira
        yy = y + 22 + j * 28; d.arc((60, yy - 10, W - 60, yy + 14), 0, 180, fill=mixc(col, (90, 60, 28), 0.5), width=2)
    for (rx, ry) in ((62, y + 22), (W - 62, y + 22), (62, y + 168), (W - 62, y + 168)):
        d.ellipse((rx - 7, ry - 7, rx + 7, ry + 7), fill=(60, 50, 40))
    d.ellipse((76, y + 22, 222, y + 168), fill=GOLD_ if gold else PAPER, outline=INK, width=4)
    d.text((149, y + 98), f"{rank}º", font=F("an", 70), fill=INK, anchor="mm")
    f = F("an", 86)
    while d.textlength(name, font=f) > W - 330: f = F("an", f.size - 4)
    d.text((250, y + 74), name, font=f, fill=WHITE, anchor="lm", stroke_width=4, stroke_fill=(60, 38, 16))
    img.paste(flag(fl, 52), (250, int(y + 126)))
    d.text((314, y + 146), where, font=BE(44), fill=(255, 238, 200), anchor="lm")

# ---------- ficha de botânico com a foto ----------
CX, CY, CW, CH = 50, 400, 640, 900
def card(img, t, t0, fk, foc, label=None, tilt=-2.0):
    u = back((t - t0 - 0.15) / 0.45)
    if u <= 0.02: return
    c = Image.new("RGB", (CW, CH + 90), PAPER); dc = ImageDraw.Draw(c)
    rnd = random.Random(7)
    for _ in range(1500):
        x, y = rnd.randrange(CW), rnd.randrange(CH + 90); v = rnd.randrange(215, 240); dc.point((x, y), fill=(v, v - 8, v - 26))
    ph = photo(fk, CW - 40, CH - 40, foc)
    s = 1 + 0.05 * min(1, max(0, t - t0) / 5)
    z = ph.resize((int(ph.width * s), int(ph.height * s))); ox, oy = (z.width - ph.width) // 2, (z.height - ph.height) // 2
    c.paste(z.crop((ox, oy, ox + ph.width, oy + ph.height)), (20, 20))
    lab = label or NOMES.get(fk)
    if lab: dc.text((CW / 2, CH + 14), lab, font=CV(40), fill=INK, anchor="mm")
    dc.text((CW / 2, CH + 58), cred(fk), font=IN(16), fill=(110, 100, 88), anchor="mm")
    c = c.convert("RGBA").rotate(tilt, expand=True, resample=Image.BICUBIC)
    sc = 0.6 + 0.4 * u
    c = c.resize((int(c.width * sc), int(c.height * sc)), Image.BICUBIC)
    x = CX + (CW - c.width) / 2; y = CY + (CH + 90 - c.height) / 2 + (1 - u) * 200
    shadow(img, (x + 10, y + 10, x + c.width - 10, y + c.height - 10), r=6, blur=18, alpha=180)
    img.paste(c, (int(x), int(y)), c)
    d = ImageDraw.Draw(img)   # fita adesiva
    if u > 0.9:
        tape = Image.new("RGBA", (180, 54), (250, 240, 190, 170)).rotate(8, expand=True)
        img.paste(tape, (int(CX + CW / 2 - 90), int(CY - 34)), tape)

# ---------- régua + árvore crescendo + prédio + escalador ----------
RX0, RX1 = 712, 1050; BASE = 1650; PXM = 10.0   # 10 px por metro (0–120 m)
def ymeter(m): return BASE - m * PXM
def tree_shape(d, cx, hpx, col_tr=BARK, col_cr=LEAF_D, col_cr2=(70, 140, 70)):
    top = BASE - hpx
    d.polygon([(cx - 16, BASE), (cx + 16, BASE), (cx + 5, top + 20), (cx - 5, top + 20)], fill=col_tr)
    n = 9
    for i in range(n):     # copa cônica em camadas
        yy = top + i * (hpx * 0.62) / n; w = 14 + i * 10
        d.polygon([(cx, yy - 14), (cx - w, yy + 46), (cx + w, yy + 46)], fill=col_cr if i % 2 else col_cr2)
def ruler(img, t, t0, meters, gold=False, prev=None):
    d = ImageDraw.Draw(img)
    panel = Image.new("RGBA", (RX1 - RX0, BASE - 410 + 70), (8, 20, 14, 200)); img.paste(panel, (RX0, 410), panel)
    d.rectangle((RX0, 410, RX1, BASE + 70), outline=(70, 110, 80), width=3)
    for m in range(0, 121, 10):
        y = ymeter(m); d.line((RX0, y, RX0 + (26 if m % 50 == 0 else 14), y), fill=(200, 230, 200), width=3)
        d.text((RX0 + 32, y), f"{m}", font=BE(30), fill=(200, 230, 200), anchor="lm")
    d.line((RX0 + 2, ymeter(0), RX0 + 2, ymeter(120)), fill=(200, 230, 200), width=3)
    # linha dos 100 m
    y100 = ymeter(100)
    for x in range(RX0 + 70, RX1 - 6, 22): d.line((x, y100, x + 12, y100), fill=(255, 120, 100), width=3)
    d.text((RX1 - 10, y100 - 18), "100 m", font=BE(28), fill=(255, 140, 120), anchor="rm")
    # prédio em escala (1 andar = 3 m)
    u = ease2((t - t0 - 0.3) / 1.6) if t > t0 + 0.3 else 0
    cur = meters * u
    floors = int(round(cur / 3))
    bx0, bx1 = RX0 + 78, RX0 + 150
    for f_ in range(floors):
        y1 = BASE - f_ * 3 * PXM; y0 = y1 - 3 * PXM + 2
        d.rectangle((bx0, y0, bx1, y1), fill=(70, 80, 96) if f_ % 2 else (82, 92, 108))
        d.rectangle((bx0 + 10, y0 + 8, bx0 + 26, y1 - 8), fill=(255, 220, 120)); d.rectangle((bx1 - 26, y0 + 8, bx1 - 10, y1 - 8), fill=(255, 220, 120))
    if floors:
        d.text(((bx0 + bx1) / 2, BASE - floors * 3 * PXM - 22), f"{floors}", font=F("an", 34), fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=BLACK)
    # árvore anterior (fantasma) para comparação
    if prev: tree_shape(d, RX0 + 270, prev * PXM, (60, 60, 60), (50, 60, 55), (60, 72, 66))
    # árvore crescendo
    cx = RX0 + 240
    if cur > 1: tree_shape(d, cx, cur * PXM, BARK, (200, 150, 20) if gold else LEAF_D, (240, 190, 40) if gold else (70, 150, 70))
    # escalador na corda
    if cur > 1:
        yc = BASE - cur * PXM
        d.line((cx + 22, BASE, cx + 22, yc), fill=(250, 200, 40), width=3)
        d.ellipse((cx + 12, yc - 4, cx + 32, yc + 16), fill=RED)          # capacete
        d.rectangle((cx + 15, yc + 16, cx + 29, yc + 40), fill=(30, 110, 200))
        d.line((cx + 15, yc + 40, cx + 10, yc + 56), fill=(30, 30, 30), width=4); d.line((cx + 29, yc + 40, cx + 34, yc + 56), fill=(30, 30, 30), width=4)
    d.text((RX0 + (RX1 - RX0) / 2, BASE + 36), "ANDARES (3 m)   ÁRVORE", font=BE(28), fill=(170, 200, 170), anchor="mm")
    return cur, floors

# ---------- placa de altura (abaixo da ficha) ----------
def height_sign(img, t, cur, floors, gold=False):
    d = ImageDraw.Draw(img); y = 1400
    d.rounded_rectangle((50, y, 690, y + 240), 18, fill=(12, 24, 16), outline=GOLD_ if gold else LEAF, width=4)
    d.text((90, y + 50), "ALTURA", font=BE(44), fill=(160, 200, 160), anchor="lm")
    d.text((650, y + 112), mfmt(cur) + " m", font=F("an", 120), fill=GOLD_ if gold else WHITE, anchor="rm")
    d.text((90, y + 200), f"= {floors} ANDARES DE PRÉDIO", font=BE(46), fill=(255, 220, 120), anchor="lm")

def stamp(img, t, t0, txt, cx=370, cy=760, ang=-8, col=RED, sz=70):
    if t < t0: return
    u = (t - t0) / 0.22; s = 1 + 1.2 * (1 - ease(u)); a = min(1, u * 2)
    f = F("an", sz); w = int(ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength(txt, font=f)) + 60
    st = Image.new("RGBA", (w, sz + 50), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((4, 4, w - 4, sz + 46), 14, outline=col + (255,), width=7, fill=(255, 255, 255, 235))
    ds.text((w / 2, (sz + 50) / 2 + 2), txt, font=f, fill=col + (255,), anchor="mm")
    st = st.rotate(ang, expand=True, resample=Image.BICUBIC)
    st = st.resize((max(1, int(st.width * s)), max(1, int(st.height * s))), Image.BICUBIC)
    al = st.split()[3].point(lambda p: int(p * a)); img.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), al)

CAPY = 1790
def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    a = A[k - 1]
    def fn(t, Dd):
        img = bgimg(t); header(img)
        gold = a[0] == 1
        plate(img, t, 0.0, a[0], a[1], a[2], a[3], gold)
        card(img, t, 0.0, a[5], a[8], tilt=(-2.0 if k % 2 else 2.0))
        prev = A[k - 2][4] if k >= 2 else None
        cur, fl = ruler(img, t, max(0.6, WD.first_num(k, 1.4) - 0.5), a[4], gold, prev)
        height_sign(img, t, cur, fl, gold)
        tc = WD.time_of(k, a[6], Dd - 1.3) - 0.08
        stamp(img, t, tc, a[7], sz=62 if len(a[7]) > 14 else 70)
        if gold: stamp(img, t, max(0.9, WD.time_of(k, "hyperion", 0.9)), "Nº 1 DO MUNDO", cy=560, ang=-4, col=(200, 140, 0), sz=78)
        WD.caption(img, k, t, CAPY)
        return img
    return fn

def lock(d, cx, cy, s=1.0, col=GOLD_):
    d.arc((cx - 40 * s, cy - 90 * s, cx + 40 * s, cy - 10 * s), 180, 360, fill=col, width=int(14 * s))
    d.line((cx - 40 * s, cy - 50 * s, cx - 40 * s, cy - 10 * s), fill=col, width=int(14 * s)); d.line((cx + 40 * s, cy - 50 * s, cx + 40 * s, cy - 10 * s), fill=col, width=int(14 * s))
    d.rounded_rectangle((cx - 62 * s, cy - 14 * s, cx + 62 * s, cy + 80 * s), int(12 * s), fill=col)
    d.ellipse((cx - 12 * s, cy + 14 * s, cx + 12 * s, cy + 38 * s), fill=(40, 30, 10)); d.rectangle((cx - 5 * s, cy + 30 * s, cx + 5 * s, cy + 60 * s), fill=(40, 30, 10))

def s_hook(t, Dd):
    img = bgimg(t); header(img)
    card(img, t, -1, "rw", (0.5, 0.5), label="a nº 1 é uma sequoia-vermelha…", tilt=-2)
    cur, fl = ruler(img, t, -0.3, 116.1, True)
    d = ImageDraw.Draw(img)
    u = back((t + 0.2) / 0.35)
    d.text((370, 250), "116 METROS", font=F("an", 120 * max(0.05, u)), fill=GOLD_, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    ts = WD.time_of(0, "segredo", 2.6) - 0.1
    d.rounded_rectangle((50, 1400, 690, 1640), 18, fill=(12, 24, 16), outline=GOLD_, width=4)
    d.text((370, 1450), "ENDEREÇO:", font=BE(52), fill=(170, 200, 170), anchor="mm")
    if t < ts:
        q = "?" * (1 + int(t * 6) % 4)
        d.text((370, 1560), q, font=F("an", 120), fill=WHITE, anchor="mm")
    else:
        lock(d, 370, 1530, 0.9)
    stamp(img, t, ts, "SECRETO!", cx=370, cy=780, ang=-9, sz=110)
    tp = WD.time_of(0, "top", 3.6) - 0.15
    if t > tp:
        v = back((t - tp) / 0.3)
        d.text((370, 360), "TOP 10 DO PLANETA", font=F("an", 70 * max(0.05, v)), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    WD.caption(img, 0, t, CAPY)
    return img

def s_twist(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    tb = WD.time_of(11, "brasil", 3.6) - 0.15
    if t < tb:
        plate(img, t, -1, 1, "HYPERION", "LOCAL SECRETO", "us", True)
        # mapa de floresta com X e cadeado
        mx0, my0, mx1, my1 = 90, 420, W - 90, 1180
        d.rounded_rectangle((mx0, my0, mx1, my1), 20, fill=PAPER, outline=INK, width=5)
        rnd = random.Random(4)
        for _ in range(140):
            x = rnd.randrange(mx0 + 30, mx1 - 30); y = rnd.randrange(my0 + 30, my1 - 30); r = rnd.randrange(10, 22)
            d.polygon([(x, y - r), (x - r * 0.7, y + r * 0.6), (x + r * 0.7, y + r * 0.6)], fill=(70 + rnd.randrange(40), 130 + rnd.randrange(50), 70))
        d.line((mx0 + 60, my1 - 60, mx0 + 300, my0 + 380, mx0 + 520, my0 + 200), fill=RED, width=6, joint="curve")
        xx, yy = mx0 + 560, my0 + 170
        d.line((xx - 40, yy - 40, xx + 40, yy + 40), fill=RED, width=16); d.line((xx - 40, yy + 40, xx + 40, yy - 40), fill=RED, width=16)
        d.rounded_rectangle((mx0 + 300, my0 + 430, mx1 - 30, my1 - 30), 18, fill=(12, 24, 16))
        lock(d, mx0 + 420, my0 + 570, 0.8)
        d.text((mx0 + 520, my0 + 500), "LOCAL", font=F("an", 64), fill=WHITE, anchor="lm")
        d.text((mx0 + 520, my0 + 580), "ESCONDIDO", font=F("an", 64), fill=GOLD_, anchor="lm")
        tm = WD.time_of(11, "multa", 1.6) - 0.1
        if t > tm:
            u = back((t - tm) / 0.3)
            d.rounded_rectangle((90, 1230, W - 90, 1600), 22, fill=(120, 20, 20), outline=WHITE, width=5)
            d.text((W / 2, 1320), "MULTA DE", font=F("an", 70 * max(0.05, u)), fill=WHITE, anchor="mm")
            d.text((W / 2, 1450), "US$ 5.000", font=F("an", 150 * max(0.05, u)), fill=GOLD_, anchor="mm", stroke_width=6, stroke_fill=BLACK)
            d.text((W / 2, 1555), "e até 6 meses de prisão (Parque Nacional Redwood, 2022)", font=IN(28), fill=(255, 220, 220), anchor="mm")
    else:
        u = back((t - tb) / 0.35)
        d.text((W / 2, 230), "E O BRASIL?", font=F("an", 120 * max(0.05, u)), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=BLACK)
        card(img, t, tb - 0.1, "br", (0.5, 0.35), label="angelim-vermelho · Amazônia (AP/PA)", tilt=-2)
        # régua comparando o 10º com o angelim
        cur, fl = ruler(img, t, tb + 0.4, 88.5, False, 89.9)
        ty = WD.time_of(11, "décimo", 5.5) - 0.1
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((50, 1400, 690, 1640), 18, fill=(12, 24, 16), outline=LEAF, width=4)
        img.paste(flag("br", 64), (90, 1428))
        d.text((174, 1452), "ANGELIM-VERMELHO", font=F("an", 46), fill=WHITE, anchor="lm")
        d.text((650, 1560), mfmt(cur) + " m", font=F("an", 110), fill=(120, 230, 120), anchor="rm")
        if t > ty:
            stamp(img, t, ty, "11º LUGAR", cx=370, cy=700, ang=-8, sz=96)
            tp = WD.time_of(11, "por", ty - tb + 1.0) - 0.05
            if t > tp:
                v = back((t - tp) / 0.3)
                d = ImageDraw.Draw(img)
                d.rounded_rectangle((90, 1040, 650, 1200), 18, fill=GOLD_, outline=BLACK, width=4)
                d.text((370, 1090), "FICOU DE FORA POR", font=BE(52 * max(0.05, v)), fill=INK, anchor="mm")
                d.text((370, 1155), "1,4 METRO!", font=F("an", 74 * max(0.05, v)), fill=RED, anchor="mm")
    WD.caption(img, 11, t, CAPY)
    return img

def s_cta(t, Dd):
    img = bgimg(t); header(img); d = ImageDraw.Draw(img)
    u = back(t / 0.4)
    d.text((W / 2, 250), "QUAL VOCÊ QUERIA", font=F("an", 84 * max(0.01, u)), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    d.text((W / 2, 350), "VER DE PERTO?", font=F("an", 84 * max(0.01, u)), fill=LEAF, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    for i, (fk, lab, key, td, col, foc) in enumerate([("rw", "HYPERION", "hyperion", 0.1, (40, 120, 200), (0.5, 0.5)), ("br", "ANGELIM", "angelim", 1.0, (40, 150, 70), (0.5, 0.35))]):
        a0 = WD.time_of(12, key, td) - 0.15
        if t < a0: continue
        s = back((t - a0) / 0.3); cw, ch = 470, 600
        x = 50 + i * 510; y = 440
        if s < 0.05: continue
        card_ = Image.new("RGB", (cw, ch), col)
        card_.paste(photo(fk, cw - 20, 480, foc), (10, 10))
        dc = ImageDraw.Draw(card_)
        dc.text((cw / 2, 545), lab, font=F("an", 60), fill=WHITE, anchor="mm")
        card_ = card_.resize((max(1, int(cw * s)), max(1, int(ch * s))))
        shadow(img, (x, y, x + cw, y + ch), r=12, blur=18)
        img.paste(card_, (int(x + (cw - card_.width) / 2), int(y + (ch - card_.height) / 2)))
        d = ImageDraw.Draw(img)
        d.ellipse((x + cw / 2 - 50, y - 50, x + cw / 2 + 50, y + 50), fill=GOLD_, outline=BLACK, width=5)
        d.text((x + cw / 2, y), "AB"[i], font=F("an", 70), fill=BLACK, anchor="mm")
        d.text((x + cw / 2, y + ch + 40), ["116 m · EUA", "88,5 m · BRASIL"][i], font=BE(52), fill=WHITE, anchor="mm")
    tc = WD.time_of(12, "comenta", 2.4) - 0.1
    if t > tc:
        d.text((W / 2, 1270), "COMENTA: A OU B", font=F("an", 108), fill=GOLD_, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    tr = WD.time_of(12, "rankeado", 3.0) - 0.3
    if t > tr: d.text((W / 2, 1420), "SEGUE O RANKEADO BR", font=BE(80), fill=WHITE, anchor="mm")
    d.text((W / 2, 1900), "Alturas: Wikipedia (List of tallest trees) · Wondermondo · NPS · fotos: ver descrição", font=IN(19), fill=(150, 185, 160), anchor="mm")
    WD.caption(img, 12, t, CAPY)
    return img

def stills(durs):
    out = []
    for k in range(13):
        out.append((k, durs[k] * 0.75))
    out += [(0, 0.0), (0, 0.5), (0, 1.0), (0, 4.0), (1, 0.6), (11, 2.5), (11, durs[11] - 0.3), (12, durs[12] - 0.2)]
    return out

if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
