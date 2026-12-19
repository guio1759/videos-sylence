# COPA DO MUNDO DOS PAÍSES — render 16:9 (PIL → ffmpeg), uma cena por mp4 em sc/.
import json, os, sys, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
from roteiro import S
from dados import PA, Q, V
from fmt import fv
from itens import IT
import plan as PL
from plan import T, P, DUR, ST, vivos
W, H, FPS = 1920, 1080, 30
FD = "/home/claude/fonts/"
_fc = {}
def F(k, sz):
    sz = max(8, int(sz)); key = (k, sz)
    if key not in _fc: _fc[key] = ImageFont.truetype(FD + {"an": "Anton-Regular.ttf", "be": "BebasNeue-Regular.ttf"}[k], sz)
    return _fc[key]
def cl(x): return max(0., min(1., x))
def ease(x): x = cl(x); return 1 - (1 - x) ** 3
def back(x):
    x = cl(x); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
WHITE = (255, 255, 255); GOLD = (255, 205, 60); GREEN = (40, 200, 110); RED = (232, 60, 52); INK = (8, 14, 26); GREY = (130, 136, 150)
NAVY = (14, 22, 44); CYAN = (70, 200, 255)
QC = {"pop": (255, 140, 60), "area": (60, 190, 120), "pib": (70, 150, 255), "pibpc": (180, 110, 255), "vida": (255, 90, 140), "ouro": (255, 205, 60), "alto": (90, 210, 230)}
QS = {"pop": "POP", "area": "TAM", "pib": "PIB", "pibpc": "RIQ", "vida": "VIDA", "ouro": "OURO", "alto": "MONT"}
FASEN = ["OITAVAS DE FINAL", "QUARTAS DE FINAL", "SEMIFINAL", "FINAL"]
NM = lambda c: PA[c][0].upper()
SG = lambda c: PA[c][2]

# ---------- fundo: estádio à noite ----------
def mkbg():
    g = Image.new("RGB", (W + 160, H + 90)); d = ImageDraw.Draw(g); Hh = H + 90
    hz = int(Hh * 0.46)
    for y in range(hz):
        u = y / hz; d.line([(0, y), (W + 160, y)], fill=(int(8 + 10 * u), int(12 + 16 * u), int(30 + 26 * u)))
    r = random.Random(5)
    for i in range(900):  # torcida (pontinhos)
        x = r.randint(0, W + 160); y = r.randint(int(hz * 0.35), hz)
        c = r.choice([(40, 46, 70), (60, 60, 90), (90, 80, 70), (120, 40, 40), (40, 80, 120), (200, 200, 210)])
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=c)
    for y in range(hz, Hh):  # gramado com faixas
        u = (y - hz) / (Hh - hz); band = int((y - hz) / (18 + 60 * u)) % 2
        base = (22 + 20 * u, 92 + 50 * u, 46 + 18 * u)
        if band: base = (base[0] * 0.86, base[1] * 0.86, base[2] * 0.86)
        d.line([(0, y), (W + 160, y)], fill=tuple(int(v) for v in base))
    d.line([(0, hz + 4), (W + 160, hz + 4)], fill=(210, 230, 210), width=3)
    lights = Image.new("RGB", g.size, (0, 0, 0)); dl = ImageDraw.Draw(lights)
    for x in (140, 560, 1360, 1840):
        dl.ellipse((x - 70, 40, x + 70, 120), fill=(255, 250, 220))
    lights = lights.filter(ImageFilter.GaussianBlur(60))
    from PIL import ImageChops
    g = ImageChops.add(g, lights)
    v = Image.new("L", g.size, 0); ImageDraw.Draw(v).ellipse((-300, -250, W + 460, Hh + 300), fill=255)
    g = Image.composite(g, ImageEnhance.Brightness(g).enhance(0.45), v.filter(ImageFilter.GaussianBlur(160)))
    return g
BG = mkbg()
def bg(t):
    ox = int(80 + 60 * math.sin(t * 0.07)); oy = int(45 + 30 * math.sin(t * 0.05))
    return BG.crop((ox, oy, ox + W, oy + H))

# ---------- recursos ----------
_fl = {}
def flag(c, w):
    w = max(8, int(w))
    key = (c, w)
    if key not in _fl:
        im = Image.open(f"flags/{c}.png").convert("RGBA"); h = int(w * 3 / 4)
        im = im.resize((w, h), Image.LANCZOS)
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), max(3, w // 14), fill=255)
        im.putalpha(m); _fl[key] = im
    return _fl[key]
_ph = {}
def photo(c, w, h):
    key = (c, w, h)
    if key not in _ph:
        im = Image.open(f"fotos/{c}.jpg").convert("RGB")
        base = ImageOps.fit(im, (w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(24)); base = ImageEnhance.Brightness(base).enhance(0.5)
        r = min(w / im.width, h / im.height); sm = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        if sm.width >= w * 0.92 and sm.height >= h * 0.92: base = ImageOps.fit(im, (w, h), Image.LANCZOS)  # quase do mesmo formato: preenche
        else: base.paste(sm, ((w - sm.width) // 2, (h - sm.height) // 2))
        _ph[key] = base
    return _ph[key]
_mk = {}
def rmask(w, h, r):
    if (w, h, r) not in _mk:
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); _mk[(w, h, r)] = m
    return _mk[(w, h, r)]
def shadow(img, box, r=24, blur=18, a=150):
    x0, y0, x1, y1 = [int(v) for v in box]; p = blur * 2
    sh = Image.new("L", (x1 - x0 + 2 * p, y1 - y0 + 2 * p), 0)
    ImageDraw.Draw(sh).rounded_rectangle((p, p, p + x1 - x0, p + y1 - y0), r, fill=a)
    img.paste((0, 0, 0), (x0 - p, y0 - p + 10), sh.filter(ImageFilter.GaussianBlur(blur)))
def panel(img, box, fill=(12, 20, 38), a=225, r=22, outline=None, ow=3):
    x0, y0, x1, y1 = [int(v) for v in box]
    ov = Image.new("RGBA", (x1 - x0, y1 - y0), fill + (a,)); img.paste(ov, (x0, y0), Image.composite(ov, Image.new("RGBA", ov.size, (0, 0, 0, 0)), rmask(x1 - x0, y1 - y0, r)))
    if outline: ImageDraw.Draw(img).rounded_rectangle((x0, y0, x1, y1), r, outline=outline, width=ow)
def ct(d, xy, s, f, fill=WHITE, sw=0, sf=(0, 0, 0), anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=sf)
def fit(d, s, k, sz, maxw):
    while d.textlength(s, font=F(k, sz)) > maxw and sz > 16: sz -= 2
    return F(k, sz)
def gray(im):
    g = ImageOps.grayscale(im.convert("RGB")).convert("RGB"); g = ImageEnhance.Brightness(g).enhance(0.6)
    if im.mode == "RGBA": g.putalpha(im.split()[3])
    return g
def trophy(sz):
    sz = max(4, int(sz))
    key = ("tr", sz)
    if key in _fl: return _fl[key]
    s = 400; im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    gold, dark, hi = (245, 190, 40), (190, 130, 20), (255, 236, 150)
    d.rectangle((120, 345, 280, 385), fill=dark); d.rectangle((140, 320, 260, 350), fill=gold)
    d.polygon([(170, 250), (230, 250), (245, 322), (155, 322)], fill=gold)
    d.ellipse((90, 20, 310, 270), fill=gold); d.rectangle((90, 20, 310, 140), fill=gold)
    d.arc((30, 50, 140, 200), 90, 270, fill=gold, width=22); d.arc((260, 50, 370, 200), 270, 90, fill=gold, width=22)
    d.ellipse((130, 40, 175, 200), fill=hi); d.rectangle((88, 14, 312, 34), fill=hi)
    ct(d, (200, 150), "★", ImageFont.truetype(FD + "Anton-Regular.ttf", 10), fill=dark)
    im = im.resize((sz, sz), Image.LANCZOS); _fl[key] = im; return im
def ball(sz, ang=0):
    sz = max(4, int(sz))
    key = ("ball", sz, int(ang) % 360 // 15)
    if key in _fl: return _fl[key]
    s = 200; im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((4, 4, s - 4, s - 4), fill=(250, 250, 250), outline=(30, 30, 30), width=6)
    def pent(cx, cy, r, rot):
        pts = [(cx + r * math.cos(math.radians(rot + 72 * i - 90)), cy + r * math.sin(math.radians(rot + 72 * i - 90))) for i in range(5)]
        d.polygon(pts, fill=(25, 25, 25))
    pent(100, 100, 30, 0)
    for i in range(5):
        a = math.radians(72 * i - 90); pent(100 + 78 * math.cos(a), 100 + 78 * math.sin(a), 24, 36)
    m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).ellipse((4, 4, s - 4, s - 4), fill=255)
    im.putalpha(Image.composite(im.split()[3], m, m))
    im = im.rotate(ang, resample=Image.BICUBIC).resize((sz, sz), Image.LANCZOS); _fl[key] = im; return im
def stamp(img, xy, txt, col, t, sz=90, rot=-10):
    if t < 0: return
    k = back(t / 0.3); s = 1.8 - 0.8 * k if t < 0.3 else 1.0
    f = F("an", sz); d0 = ImageDraw.Draw(img); tw = int(d0.textlength(txt, font=f)) + 60; th = int(sz * 1.45)
    im = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, tw - 4, th - 4), 14, outline=col + (255,), width=8); ct(d, (tw / 2, th / 2 + 2), txt, f, fill=col + (255,))
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC); im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))))
    a = cl(t / 0.12); im.putalpha(im.split()[3].point(lambda v: int(v * a)))
    img.paste(im, (int(xy[0] - im.width / 2), int(xy[1] - im.height / 2)), im)

# ---------- HUD (sempre na tela) ----------
def hud(img, tg, label, sub=None):
    d = ImageDraw.Draw(img)
    panel(img, (24, 20, 470, 96), a=210, r=18)
    img.paste(trophy(62), (34, 26), trophy(62))
    ct(d, (106, 40), "COPA DO MUNDO", F("an", 26), fill=GOLD, anchor="lm"); ct(d, (106, 74), "DOS PAÍSES", F("an", 26), anchor="lm")
    if label:
        f = fit(d, label, "an", 40, 760); w = d.textlength(label, font=f) + 70
        panel(img, (W / 2 - w / 2, 22, W / 2 + w / 2, 92), a=215, r=18, outline=(60, 80, 120), ow=2); ct(d, (W / 2, 57), label, f, fill=WHITE)
    n = vivos(tg)
    panel(img, (W - 330, 20, W - 24, 96), a=215, r=18, outline=GOLD, ow=3)
    ct(d, (W - 300, 58), "VIVOS", F("an", 30), fill=(200, 210, 230), anchor="lm"); ct(d, (W - 52, 58), str(n), F("an", 56), fill=GOLD, anchor="rm")
    if sub:
        ct(d, (W - 177, 120), sub, F("an", 24), fill=(220, 225, 240), sw=3)

# ---------- cartões de país ----------
CW, CH = 520, 520
def card(c, state=None, glow=0.0):
    """state: None | 'win' | 'lose'"""
    key = ("card", c, state)
    if key not in _ph:
        im = Image.new("RGBA", (CW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, CW - 1, CH - 1), 26, fill=(16, 24, 44, 245), outline=(70, 90, 130, 255), width=3)
        ph = photo(c, CW - 24, 330); m = rmask(CW - 24, 330, 18); im.paste(ph, (12, 12), m)
        d.rectangle((12, 300, CW - 12, 342), fill=(0, 0, 0, 150)); ct(d, (CW / 2, 321), IT[c][0], F("be", 30), fill=(235, 235, 235))
        fl = flag(c, 150); im.paste(fl, (CW // 2 - 75, 300 - 40 + 70), fl)
        f = fit(d, NM(c), "an", 58, CW - 40); ct(d, (CW / 2, 470), NM(c), f, fill=WHITE)
        if state == "lose": im = gray(im)
        _ph[key] = im
    return _ph[key]
def put_card(img, c, x, y, state=None, sc=1.0, glow=0.0, gcol=GOLD):
    cd = card(c, state)
    if sc != 1.0: cd = cd.resize((int(CW * sc), int(CH * sc)), Image.BILINEAR)
    if glow > 0:
        gl = Image.new("RGBA", (cd.width + 80, cd.height + 80), (0, 0, 0, 0)); ImageDraw.Draw(gl).rounded_rectangle((40, 40, 40 + cd.width, 40 + cd.height), 30, fill=gcol + (int(230 * glow),))
        gl = gl.filter(ImageFilter.GaussianBlur(22)); img.paste(gl, (int(x - 40), int(y - 40)), gl)
    img.paste(cd, (int(x), int(y)), cd)

def placar(img, a, b, ga, gb, pop=0.0, y=160):
    d = ImageDraw.Draw(img); w = 760
    panel(img, (W / 2 - w / 2, y - 52, W / 2 + w / 2, y + 52), a=235, r=24, outline=(80, 100, 140), ow=3)
    fa, fb = flag(a, 96), flag(b, 96)
    img.paste(fa, (int(W / 2 - w / 2 + 20), y - 36), fa); img.paste(fb, (int(W / 2 + w / 2 - 116), y - 36), fb)
    ct(d, (W / 2 - 250, y), SG(a), F("an", 52), anchor="lm"); ct(d, (W / 2 + 250, y), SG(b), F("an", 52), anchor="rm")
    s = 1 + 0.35 * math.sin(math.pi * cl(pop)) if pop > 0 else 1
    ct(d, (W / 2, y), f"{ga}  ×  {gb}", F("an", int(76 * s)), fill=GOLD)

def chip(img, q, x, y, scale=1.0, alpha=1.0, txt=None, h=46):
    d = ImageDraw.Draw(img); s = txt or Q[q][0]; f = F("an", int(28 * scale)); w = d.textlength(s, font=f) + 40 * scale; hh = h * scale
    col = QC[q]
    ov = Image.new("RGBA", (int(w), int(hh)), col + (int(255 * alpha),)); img.paste(ov, (int(x - w / 2), int(y - hh / 2)), Image.composite(ov, Image.new("RGBA", ov.size, (0, 0, 0, 0)), rmask(int(w), int(hh), int(hh / 2))))
    ct(d, (x, y + 1), s, f, fill=INK)
    return w

# ---------- roleta de quesitos ----------
QL = list(Q)
def roleta(img, t, e, cx, cy):
    """t = tempo da cena. gira de spin0 até land."""
    d = ImageDraw.Draw(img); w, h = 640, 250
    panel(img, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), a=235, r=26, outline=GOLD, ow=4)
    T0, T1 = e["spin0"], e["land"]; target = QL.index(e["q"])
    u = cl((t - T0) / max(0.01, T1 - T0)); turns = 3 if T1 - T0 < 2 else 5
    pos = target + len(QL) * turns * (1 - (1 - u) ** 3) - len(QL) * turns if u < 1 else target
    lay = Image.new("RGBA", (w - 20, h - 20), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for j in range(-2, 3):
        idx = math.floor(pos) + j; fr = pos - math.floor(pos); yy = (h - 20) / 2 + (j - fr) * 92
        q = QL[idx % len(QL)]; dist = abs(j - fr)
        a = int(255 * max(0, 1 - dist * 0.55)); sz = int(60 - 14 * min(1, dist))
        ct(dl, ((w - 20) / 2, yy), Q[q][0], F("an", sz), fill=QC[q] + (a,))
    img.paste(lay, (int(cx - w / 2 + 10), int(cy - h / 2 + 10)), lay)
    d.polygon([(cx - w / 2 + 6, cy - 18), (cx - w / 2 + 30, cy), (cx - w / 2 + 6, cy + 18)], fill=GOLD)
    d.polygon([(cx + w / 2 - 6, cy - 18), (cx + w / 2 - 30, cy), (cx + w / 2 - 6, cy + 18)], fill=GOLD)
    if u >= 1:
        fl = cl((t - T1) / 0.35)
        if fl < 1: d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 26, outline=WHITE, width=int(10 * (1 - fl)))
    ct(d, (cx, cy - h / 2 - 26), "ROLETA DO QUESITO", F("an", 30), fill=GOLD, sw=3)

def duelo_bars(img, t, e, a, b, cx, cy, final=False):
    """barras com os números reais; t relativo à cena"""
    d = ImageDraw.Draw(img); q = e["q"]; w = 660; h = 360
    panel(img, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), a=240, r=26, outline=QC[q], ow=5)
    ct(d, (cx, cy - h / 2 + 46), Q[q][0], fit(d, Q[q][0], "an", 54, w - 40), fill=QC[q])
    u = ease((t - e["land"] - 0.1) / e["cnt"]) if e["cnt"] <= 1.0 else cl((t - e["land"] - 0.1) / e["cnt"]) ** 0.7
    va, vb = V[a][q], V[b][q]; mx = max(va, vb)
    for i, (c, v, side) in enumerate(((a, va, "a"), (b, vb, "b"))):
        y = cy - 40 + i * 120
        fl = flag(c, 70); img.paste(fl, (int(cx - w / 2 + 24), int(y - 26)), fl)
        bw = (w - 150) * max(0.02, v / mx) * u; x0 = cx - w / 2 + 108
        win = e["kind"] == "gol" and e["side"] == side and t >= e["goal"] - 0.3
        col = (GREEN if win else QC[q]) if e["kind"] == "gol" else QC[q]
        d.rounded_rectangle((x0, y - 24, x0 + max(10, bw), y + 24), 12, fill=col)
        # valor contando
        val = fv(c, q) if u >= 1 else fv_partial(c, q, u)
        ct(d, (x0 + 8, y + 52), val, F("an", 34), fill=WHITE, anchor="lm")
        if q == "alto" and u >= 1: ct(d, (cx + w / 2 - 24, y + 52), PL_MONTE(c), F("be", 28), fill=(190, 200, 220), anchor="rm")
    if e["kind"] == "gol" and t >= e["goal"] - 0.3 and e["g"] == 2:
        hi, lo = max(va, vb), min(va, vb); r = hi / lo if lo > 0 else None
        txt = f"{r:.0f}× MAIOR = 2 GOLS" if r and r < 100 else ("SEM OURO = 2 GOLS" if not r else f"{r:.0f}× MAIOR = 2 GOLS")
        ct(d, (cx, cy + h / 2 - 26), txt, F("an", 30), fill=GOLD)
from dados import MONTE
TRAD = {"Mount Fuji on Honshu": "Monte Fuji", "Pico da Neblina": "Pico da Neblina", "Zugspitze": "Zugspitze", "Mont Blanc": "Mont Blanc",
        "Denali": "Denali", "Mount Logan": "Monte Logan", "Mount Elbrus": "Monte Elbrus", "Mount Ararat": "Monte Ararat", "Dufourspitze": "Dufourspitze",
        "Galdhøpiggen": "Galdhøpiggen", "Kangchenjunga": "Kangchenjunga", "Mount Everest": "Everest"}
def PL_MONTE(c): return TRAD.get(MONTE[c], MONTE[c])
def fv_partial(c, q, u):
    x = V[c][q] * u
    from dados import V as VV
    old = VV[c][q]; VV[c][q] = x
    try: return fv(c, q)
    finally: VV[c][q] = old

def gol_fx(img, t, side, cx, cy, g):
    """explosão 'GOL!' saindo do lado do vencedor"""
    if t < 0 or t > 1.6: return
    d = ImageDraw.Draw(img); s = back(t / 0.35)
    a = 1 - cl((t - 1.1) / 0.5)
    lay = Image.new("RGBA", (900, 300), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    txt = "GOLEADA!" if g == 2 else "GOOOL!"
    ct(dl, (450, 150), txt, F("an", 170), fill=GOLD + (255,), sw=10, sf=(0, 0, 0, 255))
    lay = lay.resize((max(1, int(900 * s)), max(1, int(300 * s))))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    img.paste(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)), lay)
    bx = cx + (-1 if side == "a" else 1) * (200 + 500 * ease(t / 0.6)); by = cy + 160 - 260 * math.sin(math.pi * cl(t / 0.6))
    bl = ball(90, t * 900); img.paste(bl, (int(bx - 45), int(by - 45)), bl)

def var_fx(img, t, cx, cy, e, a, b):
    if t < 0: return
    d = ImageDraw.Draw(img); w, h = 700, 330
    sc = back(t / 0.3)
    panel(img, (cx - w / 2 * sc, cy - h / 2 * sc, cx + w / 2 * sc, cy + h / 2 * sc), fill=(40, 8, 10), a=245, r=26, outline=RED, ow=6)
    if t < 0.25: return
    blink = 1 if int(t * 4) % 2 == 0 or t > 1.2 else 0
    ct(d, (cx, cy - 92), "VAR", F("an", 110), fill=(255, 255, 255) if blink else RED)
    ct(d, (cx, cy + 12), f"{Q[e['q']][0]}: EMPATE TÉCNICO", fit(d, f"{Q[e['q']][0]}: EMPATE TÉCNICO", "an", 40, w - 40), fill=WHITE)
    ct(d, (cx, cy + 62), f"{fv(a, e['q'])}  ×  {fv(b, e['q'])}", F("an", 34), fill=(255, 200, 200))
    stamp(img, (cx, cy + 128), "ANULADO", RED, t - 0.5, sz=54, rot=-4)

# ---------- cenas ----------
def phase_label(k):
    tp, ref = S[k][0], S[k][1]
    if tp == "jogo" and ref[0] == "G": return f"FASE DE GRUPOS · GRUPO {ref[1]}"
    if tp == "jogo": return FASEN[ref[1]] + ("" if ref[1] == 3 else f" · JOGO {ref[2] + 1}/{[8, 4, 2, 1][ref[1]]}")
    if tp == "grupo": return f"FASE DE GRUPOS · GRUPO {ref}"
    if tp in ("sorteio",): return "SORTEIO DOS GRUPOS"
    if tp == "regras": return "AS REGRAS"
    if tp == "chave": return ["CLASSIFICADOS", "QUARTAS DE FINAL", "SEMIFINAIS"][ref]
    if tp == "fase": return FASEN[ref]
    if tp == "campeao": return "CAMPEÃO"
    if tp == "fim": return "E O SEU?"
    return ""

def scene_jogo(k):
    p = P[k]; a, b = p["a"], p["b"]; D = DUR[k]; final = S[k][1][0] == "M" and S[k][1][1] == 3
    lab = phase_label(k)
    def fn(t):
        img = bg(ST[k] + t).convert("RGB"); d = ImageDraw.Draw(img)
        hud(img, ST[k] + t, lab)
        ga = sum(e["g"] for e in p["items"] if e["kind"] == "gol" and e["side"] == "a" and t >= e["goal"])
        gb = sum(e["g"] for e in p["items"] if e["kind"] == "gol" and e["side"] == "b" and t >= e["goal"])
        lastg = max([e["goal"] for e in p["items"] if e["kind"] == "gol" and t >= e["goal"]] or [-9])
        # entrada dos cartões
        ia = ease(t / 0.5); ib = ease((t - 0.15) / 0.5)
        done = t >= p["fim"]; wa = p["win"] == a
        st_a = ("win" if wa else "lose") if (done and p["mata"]) else None; st_b = ("lose" if wa else "win") if (done and p["mata"]) else None
        if done and not p["mata"]:
            st_a = "lose" if p["ga"] < p["gb"] else None; st_b = "lose" if p["gb"] < p["ga"] else None
        ya = 300 + 6 * math.sin(t * 1.3); yb = 300 + 6 * math.sin(t * 1.3 + 1.5)
        # brilho no lado que acabou de marcar
        ga_glow = gb_glow = 0.0
        for e in p["items"]:
            if e["kind"] == "gol" and 0 <= t - e["goal"] < 1.4:
                gg = 1 - (t - e["goal"]) / 1.4
                if e["side"] == "a": ga_glow = max(ga_glow, gg)
                else: gb_glow = max(gb_glow, gg)
        if done: ga_glow = 0.8 if (p["win"] == a or (not p["mata"] and p["ga"] > p["gb"])) else 0; gb_glow = 0.8 if (p["win"] == b or (not p["mata"] and p["gb"] > p["ga"])) else 0
        put_card(img, a, -CW + (60 + CW) * ia, ya, st_a, glow=ga_glow)
        put_card(img, b, W - (60 + CW) * ib, yb, st_b, glow=gb_glow)
        placar(img, a, b, ga, gb, pop=(t - lastg) / 0.4 if 0 <= t - lastg < 0.4 else 0)
        # quesito atual
        cur = None
        for e in p["items"]:
            if t >= e["spin0"]: cur = e
        cx, cy = W / 2, 590
        if not done:
            if cur is None:
                ct(d, (cx, cy - 30), "VS", F("an", 200), fill=WHITE, sw=8)
                ct(d, (cx, cy + 110), "3 QUESITOS SORTEADOS", F("an", 40), fill=GOLD, sw=4)
            elif t < cur["land"] + 0.35:
                roleta(img, t, cur, cx, cy)
            elif cur["kind"] == "var":
                var_fx(img, t - cur["land"] - 0.35, cx, cy, cur, a, b)
            else:
                duelo_bars(img, t, cur, a, b, cx, cy, final)
                gol_fx(img, t - cur["goal"], cur["side"], cx, cy - 20, cur["g"])
            # trilha dos quesitos já jogados
            xs = cx - 420; yy = 1000
            for e in p["items"]:
                if t >= e["land"] + 0.4:
                    txt = QS[e["q"]] + (" ✗" if e["kind"] == "var" else "")
                    if e["kind"] == "gol" and t >= e["goal"]: txt = f"{QS[e['q']]} +{e['g']} {SG(a if e['side'] == 'a' else b)}"
                    if e["kind"] == "var": txt = f"{QS[e['q']]} ANULADO"
                    w = chip(img, e["q"], xs + 130, yy, scale=1.1, txt=txt)
                    xs += w + 14
        else:
            u = t - p["fim"]
            if p["mata"]:
                w_ = p["win"]; l_ = b if w_ == a else a
                panel(img, (cx - 330, cy - 150, cx + 330, cy + 190), a=240, r=26, outline=GOLD, ow=5)
                fl = flag(w_, 220); img.paste(fl, (int(cx - 110), int(cy - 130)), fl)
                nxt = "CAMPEÃO!" if final else "CLASSIFICADO!"
                ct(d, (cx, cy + 75), NM(w_), fit(d, NM(w_), "an", 64, 600), fill=WHITE)
                ct(d, (cx, cy + 145), nxt, F("an", 52), fill=GREEN if not final else GOLD)
                xl = 60 + CW / 2 if l_ == a else W - 60 - CW / 2
                stamp(img, (xl, ya + 250), "ELIMINADO" if not final else "VICE", RED if not final else (200, 200, 210), u - 0.25, sz=72)
            else:
                panel(img, (cx - 300, cy - 110, cx + 300, cy + 110), a=240, r=26, outline=GOLD, ow=4)
                if p["ga"] == p["gb"]: txt = "EMPATE"
                else: txt = "VITÓRIA " + NM(a if p["ga"] > p["gb"] else b)
                ct(d, (cx, cy - 30), "FIM DE JOGO", F("an", 44), fill=GOLD)
                ct(d, (cx, cy + 40), txt, fit(d, txt, "an", 58, 560), fill=WHITE)
        return img
    return fn

def mini_jogo(img, m, x, y, u, w=860):
    """linha de jogo rápido da fase de grupos"""
    d = ImageDraw.Draw(img); h = 104
    xo = x - (1 - ease(u / 0.35)) * 80; al = cl(u / 0.25)
    panel(img, (xo, y, xo + w, y + h), a=int(230 * al), r=20, outline=(60, 80, 120) if al > 0.9 else None, ow=2)
    if al < 0.5: return
    a, b = m["a"], m["b"]
    fa, fb = flag(a, 72), flag(b, 72)
    img.paste(fa, (int(xo + 16), int(y + 12)), fa); img.paste(fb, (int(xo + 320), int(y + 12)), fb)
    ct(d, (xo + 100, y + 40), SG(a), F("an", 40), anchor="lm"); ct(d, (xo + 310, y + 40), SG(b), F("an", 40), anchor="rm")
    ct(d, (xo + 205, y + 40), f"{m['ga']} × {m['gb']}", F("an", 48), fill=GOLD)
    xs = xo + 420
    for q, wv, g in m["lan"]:
        txt = f"{QS[q]} +{g} {SG(a if wv == 'a' else b)}"; cw = chip(img, q, 0, -500, scale=0.78, txt=txt)
        chip(img, q, xs + cw / 2, y + 40, scale=0.78, txt=txt); xs += cw + 8
    for q in m["anul"]:
        txt = f"VAR: {QS[q]} ANULADO"; cw = chip(img, q, 0, -500, scale=0.7, txt=txt)
        chip(img, q, xo + 420 + cw / 2, y + 84, scale=0.7, txt=txt)

def tabela(img, g, nshown, x, y, elim_t, hi=None):
    d = ImageDraw.Draw(img); G = T["grupos"][g]; ts = list(T["grupos"][g]["ordem"])
    tab = {c: [0, 0, 0] for c in ts}  # pts, sg, gp
    for m in G["jogos"][:nshown]:
        for c, gf, gc in ((m["a"], m["ga"], m["gb"]), (m["b"], m["gb"], m["ga"])):
            tab[c][0] += 3 if gf > gc else 1 if gf == gc else 0; tab[c][1] += gf - gc; tab[c][2] += gf
    ordem = sorted(ts, key=lambda c: (-tab[c][0], -tab[c][1], -tab[c][2], G["ordem"].index(c))) if nshown else G["ordem"]
    if nshown == 6: ordem = G["ordem"]
    w, h = 820, 470
    panel(img, (x, y, x + w, y + h), a=235, r=24, outline=GOLD, ow=3)
    ct(d, (x + 30, y + 44), f"GRUPO {g}", F("an", 46), fill=GOLD, anchor="lm")
    for j, lab in enumerate(("PTS", "SG", "GP")): ct(d, (x + 560 + j * 95, y + 44), lab, F("an", 30), fill=(190, 200, 220))
    for i, c in enumerate(ordem):
        yy = y + 120 + i * 88
        if i < 2: d.rounded_rectangle((x + 14, yy - 38, x + w - 14, yy + 38), 14, fill=(20, 70, 50))
        fl = flag(c, 76); fim = elim_t is not None and elim_t >= 0 and i >= 2
        if fim: fl = gray(fl)
        img.paste(fl, (int(x + 30), int(yy - 29)), fl)
        ct(d, (x + 125, yy), NM(c), fit(d, NM(c), "an", 42, 210 if (elim_t is not None and elim_t >= 0) else 400), fill=GREY if fim else WHITE, anchor="lm")
        for j, v in enumerate(tab[c] if nshown else (0, 0, 0)):
            s = f"{v:+d}" if j == 1 and v else str(v)
            ct(d, (x + 560 + j * 95, yy), s, F("an", 42), fill=GOLD if j == 0 else WHITE)
        if fim and elim_t is not None: stamp(img, (x + 420, yy), "ELIMINADO", RED, elim_t - 0.15 * (i - 2), sz=32, rot=-6)
        if elim_t is not None and elim_t >= 0 and i < 2: ct(d, (x + 420, yy), "CLASSIFICADO", F("an", 28), fill=(120, 255, 170))

def scene_grupo(k):
    g = S[k][1]; p = P[k]; lab = phase_label(k); G = T["grupos"][g]
    def fn(t):
        img = bg(ST[k] + t).convert("RGB")
        hud(img, ST[k] + t, lab, sub="O SEU AINDA TÁ VIVO?" if t > p["elim"] else None)
        n = sum(1 for s in p["show"] if t >= s)
        for j in range(n):
            mini_jogo(img, G["jogos"][j], 40, 150 + j * 140, t - p["show"][j])
        tabela(img, g, n, W - 860, 300, (t - p["elim"]) if t >= p["elim"] else None)
        return img
    return fn

def scene_intro(k):
    b = P[k]["b"]; D = DUR[k]
    allc = list(PA)
    def fn(t):
        img = bg(t).convert("RGB"); d = ImageDraw.Draw(img); hud(img, t, None)
        beat = sum(1 for x in b if t >= x) - 1; u = t - b[beat]
        if beat == 0:  # 32 bandeiras
            for i, c in enumerate(allc):
                ap = (t + 0.35 - 0.035 * i) / 0.2
                if ap <= 0: continue
                cx = 260 + (i % 8) * 200; cy = 270 + (i // 8) * 170
                f = flag(c, 150); s = back(ap); fs = f.resize((max(1, int(150 * s)), max(1, int(112 * s))))
                img.paste(fs, (int(cx - fs.width / 2), int(cy - fs.height / 2)), fs)
            ct(d, (W / 2, 960), "32 PAÍSES", F("an", 120), fill=GOLD, sw=8)
        elif beat == 1:
            tr = trophy(int(420 * back(u / 0.4))); img.paste(tr, (int(W / 2 - tr.width / 2), int(560 - tr.height / 2)), tr)
            ct(d, (W / 2, 880), "UMA COPA DO MUNDO", F("an", 110), fill=WHITE, sw=8)
        elif beat == 2:
            bl = ball(300, t * 200); img.paste(bl, (W // 2 - 150, 380), bl)
            if u > 0.3: d.line((W / 2 - 190, 340, W / 2 + 190, 720), fill=RED, width=30); d.line((W / 2 + 190, 340, W / 2 - 190, 720), fill=RED, width=30)
            ct(d, (W / 2, 880), "NINGUÉM CHUTA BOLA", F("an", 100), fill=WHITE, sw=8)
        elif beat == 3:
            for i, q in enumerate(QL):
                if u > 0.12 * i: chip(img, q, W / 2 + (i - 3) * 245, 520 + (60 if i % 2 else -60), scale=1.15, txt=Q[q][0] if len(Q[q][0]) < 12 else QS[q])
            ct(d, (W / 2, 860), "DECIDIDA POR NÚMEROS REAIS", F("an", 96), fill=GOLD, sw=8)
        elif beat == 4:
            panel(img, (W / 2 - 300, 260, W / 2 + 300, 760), a=235, r=26, outline=GOLD, ow=4)
            ct(d, (W / 2, 470), "?", F("an", 320), fill=GOLD)
            ct(d, (W / 2, 700), "O FAVORITO", F("an", 64), fill=WHITE)
            stamp(img, (W / 2, 520), "CAI NAS OITAVAS", RED, u - 0.6, sz=80)
        elif beat == 5:
            put_card(img, "ARG", W / 2 - CW / 2, 260)
            stamp(img, (W / 2, 560), "FORA NOS GRUPOS", RED, u - 0.7, sz=80)
        elif beat == 6:
            put_card(img, "BRA", 300, 260, glow=0.6)
            panel(img, (W - 300 - CW, 260, W - 300, 260 + CH), a=235, r=26, outline=GOLD, ow=4); ct(d, (W - 300 - CW / 2, 500), "?", F("an", 300), fill=GOLD)
            ct(d, (W / 2, 520), "VS", F("an", 140), sw=8); ct(d, (W / 2, 900), "A FINAL", F("an", 110), fill=GOLD, sw=8)
        else:
            for i, c in enumerate(allc):
                cx = 170 + (i % 8) * 226; cy = 250 + (i // 8) * 180
                f = flag(c, 130); img.paste(f, (int(cx - 65), int(cy - 60)), f)
                ct(d, (cx, cy + 58), PA[c][0].upper(), fit(d, PA[c][0].upper(), "an", 28, 210), sw=3)
            if int(t * 2.5) % 2 == 0 or u > 1.5:
                panel(img, (W / 2 - 620, 935, W / 2 + 620, 1045), a=235, r=24, outline=GOLD, ow=4)
                ct(d, (W / 2, 990), "PAUSA E ESCOLHE O SEU CAMPEÃO", F("an", 70), fill=GOLD)
        return img
    return fn

def scene_regras(k):
    b = P[k]["b"]
    def fn(t):
        img = bg(ST[k] + t).convert("RGB"); d = ImageDraw.Draw(img); hud(img, ST[k] + t, phase_label(k))
        ct(d, (W / 2, 180), "A ROLETA SORTEIA 3 DE 7 QUESITOS", F("an", 60), fill=WHITE, sw=5)
        for i, q in enumerate(QL):
            if t >= b[i]:
                s = back((t - b[i]) / 0.3); x = 290 + (i % 4) * 450 - (0 if i < 4 else -225); y = 300 + (i // 4) * 100
                chip(img, q, x, y, scale=1.2 * s)
        if t >= b[7]:
            u = t - b[7]; panel(img, (120, 520, 900, 960), a=235, r=26, outline=GREEN, ow=4)
            ct(d, (510, 570), "NÚMERO MAIOR = GOL", F("an", 52), fill=GREEN)
            for i, (c, v) in enumerate((("BRA", 0.9), ("JPN", 0.25))):
                fl = flag(c, 90); img.paste(fl, (160, 640 + i * 140), fl)
                d.rounded_rectangle((280, 660 + i * 140, 280 + 560 * v * ease(u / 0.8), 720 + i * 140), 14, fill=GREEN if i == 0 else GREY)
            if u > 1.0: bl = ball(80, u * 500); img.paste(bl, (800, 650), bl)
        if t >= b[8]:
            u = t - b[8]; panel(img, (1000, 520, 1800, 730), a=235, r=26, outline=GOLD, ow=4)
            ct(d, (1400, 580), "3× MAIOR = GOLEADA", F("an", 52), fill=GOLD); ct(d, (1400, 670), "VALE 2 GOLS", F("an", 60), fill=WHITE)
        if t >= b[9]:
            u = t - b[9]; panel(img, (1000, 760, 1800, 960), fill=(40, 8, 10), a=240, r=26, outline=RED, ow=4)
            ct(d, (1400, 815), "VAR", F("an", 70), fill=WHITE); ct(d, (1400, 895), "EMPATE TÉCNICO OU FONTES DISCORDAM = ANULADO", fit(d, "EMPATE TÉCNICO OU FONTES DISCORDAM = ANULADO", "an", 34, 760), fill=(255, 190, 190))
        return img
    return fn

def scene_sorteio(k):
    bra = P[k]["bra"]
    def fn(t):
        img = bg(ST[k] + t).convert("RGB"); d = ImageDraw.Draw(img); hud(img, ST[k] + t, phase_label(k))
        for i, g in enumerate("ABCDEFGH"):
            ap = (t - 0.3 - 0.35 * i) / 0.35
            if ap <= 0: continue
            x = 60 + (i % 4) * 460; y = 160 + (i // 4) * 450; s = ease(ap)
            hl = g == "A" and t >= bra
            panel(img, (x, y + (1 - s) * 60, x + 430, y + 420 + (1 - s) * 60), a=int(235 * s), r=22, outline=GOLD if hl else (60, 80, 120), ow=6 if hl else 2)
            if s < 0.6: continue
            ct(d, (x + 215, y + 45), f"GRUPO {g}", F("an", 44), fill=GOLD)
            for j, c in enumerate(PL.T["grupos"][g]["jogos"] and __import__("sim").GR[g]):
                fl = flag(c, 70); img.paste(fl, (x + 24, y + 90 + j * 80), fl)
                ct(d, (x + 110, y + 116 + j * 80), NM(c), fit(d, NM(c), "an", 38, 300), fill=WHITE, anchor="lm")
        return img
    return fn

# chave (mata-mata)
def chave_img(img, lvl, t, tg):
    d = ImageDraw.Draw(img); R = [T["mata"][i][1] for i in range(4)]
    def slot(x, y, c, alive=True, w=210, pop=1.0):
        hl = c == "BRA"
        panel(img, (x - w / 2, y - 32, x + w / 2, y + 32), a=235, r=12, outline=GOLD if hl else (70, 90, 130), ow=4 if hl else 2)
        if c is None: ct(d, (x, y), "?", F("an", 40), fill=GREY); return
        if pop < 1: return
        fl = flag(c, 66); fl = fl if alive else gray(fl); img.paste(fl, (int(x - w / 2 + 10), int(y - 25)), fl)
        ct(d, (x - w / 2 + 90, y), SG(c), F("an", 40), fill=WHITE if alive else GREY, anchor="lm")
    def line(pts, col=(90, 110, 150)): d.line(pts, fill=col, width=4)
    ry = [180 + r * 112 for r in range(8)]
    for side in (0, 1):
        sg = 1 if side == 0 else -1; X = [130, 380, 620, 830] if side == 0 else [W - 130, W - 380, W - 620, W - 830]
        for j in range(4):
            m = R[0][j + 4 * side]; ya, yb = ry[2 * j], ry[2 * j + 1]; yq = (ya + yb) / 2
            line([(X[0] + sg * 105, ya), (X[0] + sg * 125, ya), (X[0] + sg * 125, yb), (X[0] + sg * 105, yb)]); line([(X[0] + sg * 125, yq), (X[1] - sg * 105, yq)])
            for c, y in ((m["a"], ya), (m["b"], yb)): slot(X[0], y, c, alive=lvl < 1 or m["win"] == c)
        for j in range(2):
            m = R[1][j + 2 * side]; ya, yb = (ry[4 * j] + ry[4 * j + 1]) / 2, (ry[4 * j + 2] + ry[4 * j + 3]) / 2; ys = (ya + yb) / 2
            line([(X[1] + sg * 105, ya), (X[1] + sg * 125, ya), (X[1] + sg * 125, yb), (X[1] + sg * 105, yb)]); line([(X[1] + sg * 125, ys), (X[2] - sg * 105, ys)])
            for i, (c, y) in enumerate(((m["a"], ya), (m["b"], yb))):
                ap = cl((t - 0.3 - 0.25 * (2 * j + i)) / 0.3) if lvl == 1 else 1
                slot(X[1], y, c if lvl >= 1 else None, alive=lvl < 2 or m["win"] == c, pop=ap)
        m = R[2][side]; ya, yb = (ry[0] + ry[3]) / 2, (ry[4] + ry[7]) / 2
        line([(X[2] + sg * 105, ya), (X[2] + sg * 125, ya), (X[2] + sg * 125, yb), (X[2] + sg * 105, yb)])
        for i, (c, y) in enumerate(((m["a"], ya), (m["b"], yb))):
            ap = cl((t - 0.3 - 0.3 * i - 0.6 * side) / 0.3) if lvl == 2 else 1
            slot(X[2], y, c if lvl >= 2 else None, pop=ap)
        line([(X[2] + sg * 125, (ya + yb) / 2), (W / 2 - sg * 120, (ya + yb) / 2)])
    tr = trophy(200); img.paste(tr, (W // 2 - 100, 300), tr)
    ct(d, (W / 2, 540), "FINAL", F("an", 54), fill=GOLD, sw=4)
    slot(W / 2, 640, None, w=200); slot(W / 2, 740, None, w=200)

def scene_chave(k):
    lvl = S[k][1]
    def fn(t):
        img = bg(ST[k] + t).convert("RGB"); d = ImageDraw.Draw(img); hud(img, ST[k] + t, phase_label(k), sub="O SEU AINDA TÁ VIVO?")
        chave_img(img, lvl, t, ST[k] + t)
        return img
    return fn

def scene_fase(k):
    f = S[k][1]; D = DUR[k]
    n = [16, 8, 4, 2][f]
    def fn(t):
        img = bg(ST[k] + t).convert("RGB"); d = ImageDraw.Draw(img); hud(img, ST[k] + t, None)
        s = back(t / 0.45)
        tr = trophy(int(300 * s)); img.paste(tr, (int(W / 2 - tr.width / 2), int(340 - tr.height / 2)), tr)
        ct(d, (W / 2, 640), FASEN[f], F("an", int(150 * min(1, s))), fill=GOLD, sw=10)
        if f < 3: ct(d, (W / 2, 790), f"{n} PAÍSES · PERDEU, TÁ FORA", F("an", 64), fill=WHITE, sw=5)
        else:
            ia = ease((t - 0.6) / 0.5)
            fa, fb = flag("JPN", 260), flag("BRA", 260)
            img.paste(fa, (int(W / 2 - 560 - (1 - ia) * 600), 730), fa); img.paste(fb, (int(W / 2 + 300 + (1 - ia) * 600), 730), fb)
            ct(d, (W / 2, 830), "JAPÃO × BRASIL", F("an", 90), fill=WHITE, sw=6)
            if t > 2.5: ct(d, (W / 2, 950), "NA ESTREIA: JAPÃO 4 × 2 BRASIL", F("an", 50), fill=(255, 190, 190), sw=4)
        return img
    return fn

def confete(img, t, seed=1):
    r = random.Random(seed); d = ImageDraw.Draw(img)
    for i in range(160):
        x0 = r.uniform(0, W); sp = r.uniform(140, 320); ph = r.uniform(0, 10)
        y = (r.uniform(-H, 0) + sp * t) % (H + 60) - 30; x = x0 + 30 * math.sin(t * 2 + ph)
        c = r.choice([GOLD, WHITE, (230, 0, 18), (255, 255, 255), (60, 120, 255)])
        a = math.sin(t * 5 + ph); d.rectangle((x, y, x + 14, y + 6 + 10 * abs(a)), fill=c)

def scene_campeao(k):
    vice = P[k]["vice"]
    def fn(t):
        img = bg(ST[k] + t).convert("RGB"); d = ImageDraw.Draw(img); hud(img, ST[k] + t, phase_label(k))
        s = back(t / 0.5)
        fl = flag("JPN", int(520 * s)); img.paste(fl, (int(W / 2 - fl.width / 2 - 330), int(470 - fl.height / 2)), fl)
        tr = trophy(int(440 * s)); img.paste(tr, (int(W / 2 + 330 - tr.width / 2), int(470 - tr.height / 2)), tr)
        ct(d, (W / 2, 800), "JAPÃO CAMPEÃO!", F("an", 150), fill=GOLD, sw=10)
        ct(d, (W / 2, 910), "7 JOGOS · 7 VITÓRIAS · VENCEU O BRASIL 2 VEZES", F("an", 46), fill=WHITE, sw=4)
        if t >= vice:
            u = t - vice; panel(img, (W / 2 - 420, 960, W / 2 + 420, 1050), a=235, r=20, outline=(200, 200, 210), ow=3)
            fb = flag("BRA", 80); img.paste(fb, (int(W / 2 - 400), 975), fb)
            ct(d, (W / 2 + 40, 1005), "BRASIL VICE · POR 781 M DE MONTANHA", F("an", 40), fill=WHITE)
        confete(img, t)
        return img
    return fn

FASE_CAIU = {}
for g, Gd in T["grupos"].items():
    for c in Gd["ordem"][2:]: FASE_CAIU[c] = "GRUPOS"
for i, (n, ms) in enumerate(T["mata"]):
    for m in ms:
        l = m["b"] if m["win"] == m["a"] else m["a"]; FASE_CAIU[l] = ["OITAVAS", "QUARTAS", "SEMI", "VICE"][i]
FASE_CAIU[T["campeao"]] = "CAMPEÃO"
def scene_fim(k):
    D = DUR[k]; mus = json.load(open("musica.json"))["credito"]
    def fn(t):
        img = bg(ST[k] + t).convert("RGB"); d = ImageDraw.Draw(img); hud(img, ST[k] + t, phase_label(k))
        cols = {"GRUPOS": GREY, "OITAVAS": (120, 160, 220), "QUARTAS": (90, 200, 230), "SEMI": (120, 220, 150), "VICE": (220, 220, 230), "CAMPEÃO": GOLD}
        for i, c in enumerate(PA):
            ap = (t - 0.04 * i) / 0.25
            if ap <= 0: continue
            cx = 160 + (i % 8) * 228; cy = 200 + (i // 8) * 158
            f = flag(c, 110); img.paste(f, (int(cx - 55), int(cy - 50)), f)
            fc = FASE_CAIU[c]; ct(d, (cx, cy + 50), fc, F("an", 30), fill=cols[fc], sw=3)
        panel(img, (W / 2 - 720, 820, W / 2 + 720, 950), a=240, r=24, outline=GOLD, ow=4)
        ct(d, (W / 2, 885), "QUAL VOCÊ ESCOLHEU? EM QUE FASE CAIU? COMENTA!", fit(d, "QUAL VOCÊ ESCOLHEU? EM QUE FASE CAIU? COMENTA!", "an", 62, 1380), fill=GOLD)
        if t > D - 6.5:
            ct(d, (W / 2, 990), "Dados: Banco Mundial, FMI, ONU, CIA World Factbook, Wikipedia, Topend Sports · Fotos: Pixabay e Wikimedia Commons (créditos na descrição)", F("be", 30), fill=(200, 205, 220))
            ct(d, (W / 2, 1030), mus, F("be", 30), fill=(200, 205, 220))
        return img
    return fn

def scene(k):
    tp = S[k][0]
    return {"jogo": scene_jogo, "grupo": scene_grupo, "intro": scene_intro, "regras": scene_regras, "sorteio": scene_sorteio,
            "chave": scene_chave, "fase": scene_fase, "campeao": scene_campeao, "fim": scene_fim}[tp](k)

def render(k):
    fn = scene(k); n = int(round(DUR[k] * FPS)); out = f"sc/{k:02d}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); return out

if __name__ == "__main__":
    os.makedirs("sc", exist_ok=True); mode = sys.argv[1]
    if mode == "still":
        os.makedirs("st", exist_ok=True)
        for a in sys.argv[2:]:
            k, t = a.split("@"); k = int(k); t = float(t)
            scene(k)(t).convert("RGB").save(f"st/{k:02d}_{t:05.1f}.jpg", quality=85); print("st", k, t)
    else:
        ks = [int(x) for x in sys.argv[2:]] or range(len(S))
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(int(os.environ.get("NP", "2"))) as ex:
            for r in ex.map(render, ks): print(r, flush=True)
