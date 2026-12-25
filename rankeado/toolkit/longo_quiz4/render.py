import json, os, sys, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
from dados import P, FASES, TIMER, pts, MAXP, NQ
from roteiro import S
# Quiz "VERDADE OU MENTIRA: RECORDES DO MUNDO" — estilo DETECTOR DE MENTIRAS (polígrafo com agulha riscando papel)
# Regra 24/12: nunca foto com fundo desfocado. Foto de formato parecido = recorte nítido; formato diferente = foto inteira
# impressa (borda branca + fita) sobre papel desenhado.
W, H, FPS = 1920, 1080, 30
FD = "/home/claude/fonts/"
_fc = {}
def F(k, sz):
    sz = max(8, int(sz)); key = (k, sz)
    if key not in _fc: _fc[key] = ImageFont.truetype(FD + {"an": "Anton-Regular.ttf", "be": "BebasNeue-Regular.ttf", "cv": "Caveat-Bold.ttf"}[k], sz)
    return _fc[key]
def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0., min(1., x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
WHITE = (255, 255, 255); GREEN = (46, 204, 113); RED = (235, 64, 52); GOLD = (255, 214, 90); INK = (14, 16, 30)
PAPER = (240, 232, 214); DGREEN = (30, 150, 80)
DUR = json.load(open("durs.json")); VD = json.load(open("vdur.json"))
NOTE = {"ilu_alto": "ILUSTRAÇÃO", "ilu_bolt": "ILUSTRAÇÃO", "ilu_placar": "ILUSTRAÇÃO", "ilu_palavra": "ILUSTRAÇÃO",
        "dino": "ESQUELETO DO ARGENTINOSSAURO", "pinus": "PINHEIRO DA MESMA ESPÉCIE", "trieste": "BATISCAFO TRIESTE (1960)",
        "terra": "A TERRA VISTA DA LUA (APOLLO 8)", "pac": "MAPA", "atl": "MAPA DO FUNDO DO MAR", "baikal": "FOTO DE SATÉLITE",
        "vostok": "ESTAÇÃO VOSTOK", "russia": "MOSCOU", "china": "XANGAI", "india": "MULTIDÃO NA ÍNDIA", "paris": "FRANÇA",
        "japao": "ILHAS DO JAPÃO", "suecia": "ILHAS DA SUÉCIA", "mara": "MARACANÃ", "modi": "ESTÁDIO NARENDRA MODI",
        "iguacu": "CATARATAS DO IGUAÇU", "angel": "SALTO ÁNGEL", "tubarao": "TUBARÃO-DA-GROENLÂNDIA", "cacha": "CACHALOTES",
        "ibira": "PARQUE IBIRAPUERA", "vatic": "VATICANO", "olimpo": "MONTE OLIMPO (MARTE)", "polo": "POLO NORTE"}
CEN = {"ilu_alto": (0.5, 0.0)}

# ---------- fundo: mesa escura com papel milimetrado ----------
def mkbg():
    g = Image.new("RGB", (W + 120, H + 120), (18, 22, 30)); d = ImageDraw.Draw(g)
    for y in range(H + 120):
        u = y / (H + 120); d.line([(0, y), (W + 120, y)], fill=(int(16 + 10 * u), int(20 + 10 * u), int(30 + 14 * u)))
    for x in range(0, W + 120, 40): d.line((x, 0, x, H + 120), fill=(28, 34, 46), width=1)
    for y in range(0, H + 120, 40): d.line((0, y, W + 120, y), fill=(28, 34, 46), width=1)
    for x in range(0, W + 120, 200): d.line((x, 0, x, H + 120), fill=(36, 44, 60), width=2)
    for y in range(0, H + 120, 200): d.line((0, y, W + 120, y), fill=(36, 44, 60), width=2)
    return g
BG = mkbg()
def bg(t, tint=None, a=0.10):
    o = int((t * 12) % 40); im = BG.crop((o, o, o + W, o + H))
    if tint: im = Image.blend(im, Image.new("RGB", (W, H), tint), a)
    return im
_paper = {}
def paper(w, h, c=PAPER):
    if (w, h, c) not in _paper:
        im = Image.new("RGB", (w, h), c); d = ImageDraw.Draw(im); r = random.Random(w * 7 + h)
        for _ in range(w * h // 60):
            x, y = r.randrange(w), r.randrange(h); v = r.randint(-12, 6)
            d.point((x, y), fill=tuple(max(0, min(255, a + v)) for a in c))
        _paper[(w, h, c)] = im
    return _paper[(w, h, c)]

_src = {}
def src(k):
    if k not in _src: _src[k] = Image.open(f"fotos/{k}.jpg").convert("RGB")
    return _src[k]
_ph = {}
def photo(k, w, h, z=1.0):
    """painel de foto SEM desfoque: recorte nítido se o formato é parecido; senão foto inteira impressa sobre papel."""
    key = (k, w, h)
    if key not in _ph:
        im = src(k); ar, pr = im.width / im.height, w / h
        if 0.78 < ar / pr < 1.28 or k.startswith("ilu_") or w < 400:
            out = ImageOps.fit(im, (w, h), Image.LANCZOS, centering=CEN.get(k, (0.5, 0.5))); mode = "fill"
        else:
            out = paper(w, h).copy(); d = ImageDraw.Draw(out)
            r = min((w - 90) / im.width, (h - 90) / im.height); sm = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
            pr_ = Image.new("RGB", (sm.width + 24, sm.height + 24), WHITE); pr_.paste(sm, (12, 12))
            pr_ = pr_.convert("RGBA").rotate(-1.5, expand=True, resample=Image.BICUBIC)
            x, y = (w - pr_.width) // 2, (h - pr_.height) // 2
            sh = Image.new("L", out.size, 0); ImageDraw.Draw(sh).rectangle((x + 10, y + 14, x + pr_.width + 6, y + pr_.height + 10), fill=110)
            out.paste((60, 50, 40), (0, 0), sh.filter(ImageFilter.GaussianBlur(10)))
            out.paste(pr_, (x, y), pr_); d = ImageDraw.Draw(out)
            for tx in (x + pr_.width // 2 - 60,):
                tp = Image.new("RGBA", (130, 38), (235, 225, 170, 190)).rotate(4, expand=True)
                out.paste(tp, (tx, y - 16), tp)
            mode = "print"
        _ph[key] = (out, mode)
    out, mode = _ph[key]
    if z != 1.0 and mode == "fill":
        cw, ch = int(w / z), int(h / z); ox, oy = (w - cw) // 2, (h - ch) // 2
        return out.crop((ox, oy, ox + cw, oy + ch)).resize((w, h), Image.BILINEAR)
    return out
_mask = {}
def rmask(w, h, r):
    if (w, h, r) not in _mask:
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); _mask[(w, h, r)] = m
    return _mask[(w, h, r)]
def shadow(img, box, r=20, blur=18, a=150):
    x0, y0, x1, y1 = [int(v) for v in box]; p = blur * 2
    sh = Image.new("L", (x1 - x0 + 2 * p, y1 - y0 + 2 * p), 0)
    ImageDraw.Draw(sh).rounded_rectangle((p, p, p + x1 - x0, p + y1 - y0), r, fill=a)
    img.paste((0, 0, 0), (x0 - p, y0 - p + 10), sh.filter(ImageFilter.GaussianBlur(blur)))
def ctext(d, xy, s, f, fill=WHITE, sw=0, sf=(0, 0, 0), anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=sf)
def fit(d, s, kind, sz, maxw):
    while d.textlength(s, font=F(kind, sz)) > maxw and sz > 18: sz -= 2
    return F(kind, sz)
def wrap2(d, s, kind, sz, maxw):
    """1 linha se couber; senão 2 linhas equilibradas"""
    f = F(kind, sz)
    if d.textlength(s, font=f) <= maxw: return [s], f
    ws = s.split()
    best = min(range(1, len(ws)), key=lambda j: max(d.textlength(" ".join(ws[:j]), font=f), d.textlength(" ".join(ws[j:]), font=f)))
    l = [" ".join(ws[:best]), " ".join(ws[best:])]
    while max(d.textlength(x, font=F(kind, sz)) for x in l) > maxw and sz > 24: sz -= 2
    return l, F(kind, sz)
def _wrap2_old(d, s, kind, sz, maxw):
    """quebra em até 2 linhas e reduz a fonte até caber"""
    while sz > 24:
        f = F(kind, sz); ws = s.split(); lines = [""]
        for w_ in ws:
            tt = (lines[-1] + " " + w_).strip()
            if d.textlength(tt, font=f) <= maxw: lines[-1] = tt
            else: lines.append(w_)
        if len(lines) <= 2: return lines, f
        sz -= 3
    return [s], F(kind, sz)

def topbar(img, fase, qi, t):
    d = ImageDraw.Draw(img); d.rectangle((0, 0, W, 104), fill=(8, 10, 20))
    nome, sub, col = FASES[fase]; lab = f"{nome} · {sub}"; f = F("an", 40); tw = d.textlength(lab, font=f)
    d.rounded_rectangle((28, 22, 28 + tw + 44, 84), 30, fill=col); ctext(d, (28 + 22 + tw / 2, 53), lab, f, fill=(10, 10, 20))
    if qi is not None:
        s = f"AFIRMAÇÃO {qi + 1}/{NQ}" if P[qi][0] != 4 else f"BÔNUS {qi - (NQ - 3) + 1}/3 · VALE 2"
        ctext(d, (W / 2 + 40, 52), s, F("an", 50), fill=WHITE)
    x = W - 560
    for j, nm in enumerate(("JOGADOR 1", "JOGADOR 2")):
        bx = x + j * 290; c = (40, 46, 96) if j == 0 else (90, 34, 70)
        d.rounded_rectangle((bx, 18, bx + 250, 88), 16, fill=c, outline=(120, 130, 200), width=3)
        ctext(d, (bx + 125, 53), nm, F("an", 36), fill=WHITE)
    ctext(d, (x + 270, 53), "X", F("an", 40), fill=GOLD)
    w0 = W / NQ; done = qi if qi is not None else sum(1 for p in P if p[0] < fase)
    for k in range(NQ):
        cc = FASES[P[k][0]][2]; fc = cc if k < done else (40, 44, 70)
        if qi is not None and k == qi: fc = tuple(int(v * (0.6 + 0.4 * abs(math.sin(t * 4)))) for v in cc)
        d.rectangle((k * w0 + 2, 104, (k + 1) * w0 - 2, 114), fill=fc)

# ---------- layout ----------
BX0, BY0, BX1, BY1 = 60, 134, W - 60, 300          # faixa da afirmação
PX, PY, PW, PH = 60, 330, 1030, 600                 # foto
GX0, GY0, GX1, GY1 = 1130, 330, 1860, 930           # polígrafo
def banner(img, txt, t0, t, col=PAPER, ink=INK):
    a = ease((t - t0) / 0.35)
    if a <= 0: return
    d = ImageDraw.Draw(img); yo = (1 - a) * -40
    shadow(img, (BX0, BY0 + yo, BX1, BY1 + yo), r=14)
    d.rounded_rectangle((BX0, BY0 + yo, BX1, BY1 + yo), 14, fill=col)
    d.rectangle((BX0, BY0 + yo, BX0 + 18, BY1 + yo), fill=RED)
    lines, f = wrap2(d, txt, "an", 70, BX1 - BX0 - 110)
    cy = (BY0 + BY1) / 2 + yo
    if len(lines) == 1: ctext(d, ((BX0 + BX1) / 2 + 9, cy), lines[0], f, fill=ink)
    else:
        ctext(d, ((BX0 + BX1) / 2 + 9, cy - f.size * 0.55), lines[0], f, fill=ink)
        ctext(d, ((BX0 + BX1) / 2 + 9, cy + f.size * 0.55), lines[1], f, fill=ink)

def photo_panel(img, k, t, z=1.0, x=PX, y=PY, w=PW, h=PH, note=True):
    shadow(img, (x, y, x + w, y + h)); d = ImageDraw.Draw(img)
    d.rounded_rectangle((x - 8, y - 8, x + w + 8, y + h + 8), 22, fill=(230, 230, 236))
    im = photo(k, w, h, z); img.paste(im, (x, y), rmask(w, h, 16)); d = ImageDraw.Draw(img)
    if note and k in NOTE:
        nt = NOTE[k]; fn = F("be", 30); tw = d.textlength(nt, font=fn)
        d.rounded_rectangle((x + 16, y + h - 54, x + 16 + tw + 26, y + h - 14), 10, fill=(8, 10, 24))
        ctext(d, (x + 29, y + h - 34), nt, fn, fill=(215, 220, 240), anchor="lm")

def trace_y(tt, mode_at):
    m = mode_at(tt); r = random.Random(int(tt * 40))
    if m == "calm": return 6 * math.sin(tt * 3.0)
    if m == "q": return 16 * math.sin(tt * 7.3) + 10 * math.sin(tt * 13.1 + 1) + r.uniform(-4, 4)
    if m == "timer": return 30 * math.sin(tt * 11.0) + 18 * math.sin(tt * 23.0) + r.uniform(-8, 8)
    if m == "true": return 7 * math.sin(tt * 4.0)
    if m == "lie": return (130 if int(tt * 9) % 2 else -130) * r.uniform(0.4, 1.0) + 25 * math.sin(tt * 40)
    return 0
def polygraph(img, t, mode_at, lamp=None, title="DETECTOR DE MENTIRA"):
    d = ImageDraw.Draw(img); shadow(img, (GX0, GY0, GX1, GY1), r=26)
    d.rounded_rectangle((GX0, GY0, GX1, GY1), 26, fill=(54, 58, 66), outline=(110, 116, 128), width=4)
    for (rx, ry) in ((GX0 + 22, GY0 + 22), (GX1 - 22, GY0 + 22), (GX0 + 22, GY1 - 22), (GX1 - 22, GY1 - 22)):
        d.ellipse((rx - 7, ry - 7, rx + 7, ry + 7), fill=(150, 155, 165))
    ctext(d, ((GX0 + GX1) / 2, GY0 + 46), title, F("an", 44), fill=(230, 232, 240))
    # janela do papel
    wx0, wy0, wx1, wy1 = GX0 + 40, GY0 + 90, GX1 - 40, GY0 + 410
    d.rectangle((wx0 - 6, wy0 - 6, wx1 + 6, wy1 + 6), fill=(20, 22, 26))
    sp = 170; off = (t * sp) % 40
    pp = paper(wx1 - wx0, wy1 - wy0, (244, 240, 226)).copy(); dp = ImageDraw.Draw(pp)
    for gx in range(int(-off), wx1 - wx0, 40): dp.line((gx, 0, gx, wy1 - wy0), fill=(214, 186, 180), width=1)
    for gy in range(0, wy1 - wy0, 40): dp.line((0, gy, wx1 - wx0, gy), fill=(214, 186, 180), width=1)
    nx = (wx1 - wx0) - 110; cy = (wy1 - wy0) / 2; pts_ = []
    for px in range(0, nx + 1, 3):
        tt = t - (nx - px) / sp
        pts_.append((px, cy + max(-140, min(140, trace_y(tt, mode_at)))))
    dp.line(pts_, fill=(30, 40, 140), width=4)
    img.paste(pp, (wx0, wy0)); d = ImageDraw.Draw(img)
    # agulha
    ny = wy0 + pts_[-1][1]; bx = wx0 + nx
    d.line((wx1 + 4, wy0 + cy - 20, bx, ny), fill=(30, 30, 34), width=7); d.ellipse((bx - 7, ny - 7, bx + 7, ny + 7), fill=RED)
    d.rectangle((wx1 - 2, wy0 + cy - 40, wx1 + 26, wy0 + cy + 10), fill=(30, 30, 34))
    # lâmpadas
    for j, (lab, c) in enumerate((("VERDADE", GREEN), ("MENTIRA", RED))):
        lx = GX0 + (GX1 - GX0) * (0.26 + 0.48 * j); ly = GY0 + 480; on = (lamp == j)
        if on:
            for rr in (70, 58, 48): d.ellipse((lx - rr, ly - rr, lx + rr, ly + rr), fill=tuple(int(v * 0.35) + 30 for v in c))
        d.ellipse((lx - 38, ly - 38, lx + 38, ly + 38), fill=c if on else tuple(int(v * 0.3) for v in c), outline=(20, 20, 24), width=5)
        ctext(d, (lx, ly + 72), lab, F("an", 40), fill=c if on else (130, 134, 146))

def buttons(img, t, state=None, truth=None):
    d = ImageDraw.Draw(img); bw, bh = 340, 92; y = 960
    for j, (lab, ok, col) in enumerate((("VERDADE", True, GREEN), ("MENTIRA", False, RED))):
        x = GX0 + (0 if j == 0 else (GX1 - GX0) - bw); s = 1.0; c = col; tc = INK
        if state is None: s = 1 + 0.04 * math.sin(t * 7 + j * math.pi)
        else:
            if ok != truth: c = (60, 62, 80); tc = (120, 124, 146)
            else: s = 1 + 0.10 * back(t / 0.35)
        cx, cy = x + bw / 2, y + bh / 2; ww, hh = bw * s, bh * s
        d.rounded_rectangle((cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2), 24, fill=c, outline=WHITE if (state and ok == truth) else None, width=5)
        ctext(d, (cx, cy + 2), lab, F("an", int(54 * s)), fill=tc)

def timer(img, t, T):
    d = ImageDraw.Draw(img); rem = max(0.0, T - t); n = int(math.ceil(rem)) if rem > 0 else 0
    x0, x1, cy = PX, PX + PW, 1006; u = rem / T; col = RED if rem < 2 else GOLD
    d.rounded_rectangle((x0 + 80, cy - 16, x1, cy + 16), 16, fill=(30, 34, 60))
    d.rounded_rectangle((x0 + 80, cy - 16, x0 + 80 + (x1 - x0 - 80) * u, cy + 16), 16, fill=col)
    fr = t - math.floor(t); s = 1 + 0.25 * (1 - ease(fr / 0.25)); r = 50; cx = x0 + 44
    d.ellipse((cx - r * s, cy - r * s, cx + r * s, cy + r * s), fill=INK, outline=col, width=8)
    ctext(d, (cx, cy + 2), str(n) if n > 0 else "!", F("an", int(64 * s)), fill=col)

def stamp(img, txt, col, t, cx, cy, sz=130, rot=-9):
    a = back(t / 0.28); s = (1.6 - 0.6 * a) if t < 0.28 else 1.0
    f = F("an", sz); tw = int(ImageDraw.Draw(img).textlength(txt, font=f))
    st = Image.new("RGBA", (tw + 80, sz + 70), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((6, 6, tw + 74, sz + 64), 22, outline=col + (255,), width=12, fill=(250, 246, 236, 225))
    ds.text(((tw + 80) / 2, (sz + 70) / 2 + 4), txt, font=f, fill=col + (255,), anchor="mm")
    st = st.rotate(rot, expand=True, resample=Image.BICUBIC)
    st = st.resize((max(2, int(st.width * s)), max(2, int(st.height * s))), Image.BILINEAR)
    if t < 0.28: st.putalpha(st.getchannel("A").point(lambda v: int(v * min(1, t / 0.12))))
    img.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), st)

# ---------- cenas ----------
def qscene(k, i):
    fase, kk = P[i][0], P[i][1]; col = FASES[fase][2]; T0 = VD[k] + 0.3
    def mode_at(tt): return "q" if tt < T0 else "timer"
    def fn(t, D):
        img = bg(t, col); topbar(img, fase, i, t)
        e = ease(t / 0.45); x = int(PX - (1 - e) * 1200)
        photo_panel(img, kk, t, z=1.0 + 0.025 * t, x=x)
        banner(img, P[i][3], 0.15, t)
        polygraph(img, t, mode_at)
        d = ImageDraw.Draw(img)
        if t >= T0: timer(img, t - T0, TIMER); buttons(img, t - T0)
        else:
            ctext(d, (PX + PW / 2, 1006), "ANOTA SEU PALPITE...", F("an", 46), fill=(170, 180, 230))
            a = ease((t - 0.6) / 0.4)
            if a > 0: ctext(d, ((GX0 + GX1) / 2, 1006 + (1 - a) * 40), "VERDADE OU MENTIRA?", F("an", 56), fill=WHITE, sw=5)
        return img
    return fn

def rscene(k, i):
    fase, k1, k2, _, _, truth, big, sub = P[i][:8]; col = FASES[fase][2]
    k2 = k2 or k1; tsw = 0.9 if k2 != k1 else 99
    def mode_at(tt): return "timer" if tt < 0 else ("true" if truth else "lie")
    def fn(t, D):
        img = bg(t, GREEN if truth else RED, 0.12); topbar(img, fase, i, t)
        kk = k1 if t < tsw else k2
        photo_panel(img, kk, t, z=1.0 + 0.02 * (t if kk == k1 else t - tsw))
        if tsw <= t < tsw + 0.12:
            img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.5 * (1 - (t - tsw) / 0.12))
        polygraph(img, t, mode_at, lamp=0 if truth else 1, title="RESULTADO")
        d = ImageDraw.Draw(img)
        # faixa: afirmação riscada/marcada e depois o FATO no lugar (foto fica livre)
        tf = 1.1
        if t < tf:
            banner(img, P[i][3], -1, t); d = ImageDraw.Draw(img)
            u = ease((t - 0.15) / 0.4)
            if u > 0 and not truth: d.line((BX0 + 60, (BY0 + BY1) / 2, BX0 + 60 + (BX1 - BX0 - 120) * u, (BY0 + BY1) / 2 - 8), fill=RED, width=12)
            if u > 0 and truth: d.rounded_rectangle((BX0 + 30, BY0 + 14, BX0 + 30 + (BX1 - BX0 - 60) * u, BY1 - 14), 12, outline=DGREEN, width=8)
        else:
            a = back((t - tf) / 0.35); c = DGREEN if truth else RED
            shadow(img, (BX0, BY0, BX1, BY1), r=14); d = ImageDraw.Draw(img)
            d.rounded_rectangle((BX0, BY0, BX1, BY1), 14, fill=(10, 12, 26), outline=c, width=6)
            d.rounded_rectangle((BX0, BY0, BX0 + 330, BY1), 14, fill=c)
            ctext(d, (BX0 + 165, (BY0 + BY1) / 2 - 26), "É VERDADE" if truth else "A VERDADE", F("an", 50), fill=WHITE)
            ctext(d, (BX0 + 165, (BY0 + BY1) / 2 + 30), "▼ O FATO" if False else "É ESTA:" if not truth else "O DADO:", F("an", 44), fill=WHITE)
            cx = (BX0 + 330 + BX1) / 2; mw = BX1 - BX0 - 400
            ctext(d, (cx, BY0 + 58), big, fit(d, big, "an", int(84 * min(1.0, 0.7 + 0.3 * a)), mw), fill=GOLD)
            ctext(d, (cx, BY1 - 34), sub, fit(d, sub, "be", 50, mw), fill=WHITE)
        # carimbo sobre a foto
        if t < 1.6 or kk == k1: stamp(img, "VERDADE!" if truth else "MENTIRA!", DGREEN if truth else RED, t, PX + 300, PY + 130)
        d = ImageDraw.Draw(img)
        buttons(img, t, "rev", truth)
        mp = "+2 PONTOS SE ACERTOU" if fase == 4 else "+1 PONTO SE ACERTOU"
        ctext(d, (PX + PW / 2, 1006), mp, F("an", 54), fill=GOLD, sw=5)
        return img
    return fn

def scene(k):
    tp, pidx, fala, _ = S[k]; D = DUR[k]
    if tp == "q": return qscene(k, pidx)
    if tp == "r": return rscene(k, pidx)
    if tp == "intro":
        txt = {"mara": "O MARACANÃ É O MAIOR ESTÁDIO DO MUNDO?", "muralha": "DÁ PRA VER A MURALHA DA CHINA DA LUA?", "ilu_placar": "UM JOGO TERMINOU 149 A 0?"}[pidx]
        def fn(t, D):
            img = photo(pidx, W, H, 1.0 + 0.03 * t).copy() if True else None
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
            for y in range(H // 2, H): do.line((0, y, W, y), fill=(0, 0, 0, int(200 * (y - H / 2) / (H / 2))))
            img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
            if t < 0.1: img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.3 * (1 - t / 0.1)); d = ImageDraw.Draw(img)
            u = 0.75 + 0.25 * back(t / 0.3)
            ctext(d, (W / 2, 900), txt, fit(d, txt, "an", int(104 * u), W - 120), fill=WHITE, sw=9)
            ctext(d, (W / 2, 70), "QUIZ · JOGUE COM UM AMIGO", F("an", 50), fill=WHITE, sw=5)
            s2 = 1 + 0.06 * math.sin(t * 8)
            ctext(d, (W / 2, 1010), "VERDADE OU MENTIRA?", F("an", int(54 * s2)), fill=GOLD, sw=5)
            return img
        return fn
    if tp == "titulo":
        def fn(t, D):
            img = bg(t, (120, 60, 200), 0.12); d = ImageDraw.Draw(img)
            def mode_at(tt): return "lie" if int(tt / 1.2) % 2 else "true"
            u = back(t / 0.4)
            fa, fb = F("an", int(170 * u)), F("an", int(110 * u)); gap = 40
            wa, wb, wc = d.textlength("VERDADE", font=fa), d.textlength("OU", font=fb), d.textlength("MENTIRA?", font=fa)
            x0 = W / 2 - (wa + wb + wc + 2 * gap) / 2
            ctext(d, (x0, 230), "VERDADE", fa, fill=GREEN, sw=10, anchor="lm")
            ctext(d, (x0 + wa + gap, 240), "OU", fb, fill=WHITE, sw=8, anchor="lm")
            ctext(d, (x0 + wa + wb + 2 * gap, 230), "MENTIRA?", fa, fill=RED, sw=10, anchor="lm")
            ctext(d, (W / 2, 390), "RECORDES DO MUNDO", F("an", 90), fill=WHITE, sw=7)
            # polígrafo central menor
            global GX0, GY0, GX1, GY1
            sv = (GX0, GY0, GX1, GY1); GX0, GY0, GX1, GY1 = 595, 470, 1325, 1050
            polygraph(img, t, mode_at, lamp=(1 if int(t / 1.2) % 2 else 0)); GX0, GY0, GX1, GY1 = sv
            d = ImageDraw.Draw(img)
            if t > 0.9:
                a = back((t - 0.9) / 0.4); d.rounded_rectangle((90, 560, 520, 660), 26, fill=GOLD)
                ctext(d, (305, 610), "30 AFIRMAÇÕES", F("an", int(60 * a)), fill=INK)
            if t > 4.6:
                a = back((t - 4.6) / 0.4); d.rounded_rectangle((1400, 560, 1840, 700), 26, fill=RED)
                ctext(d, (1620, 605), "NO FINAL,", F("an", int(50 * a)), fill=WHITE); ctext(d, (1620, 660), "SÓ GÊNIO ACERTA", F("an", int(50 * a)), fill=WHITE)
            return img
        return fn
    if tp == "regras":
        def fn(t, D):
            img = bg(t); d = ImageDraw.Draw(img); u = back(t / 0.4)
            for j, (nm, c) in enumerate((("JOGADOR 1", (40, 46, 130)), ("JOGADOR 2", (130, 34, 90)))):
                cx = W / 2 + (-420 if j == 0 else 420) * u
                d.rounded_rectangle((cx - 300, 120, cx + 300, 360), 36, fill=c, outline=WHITE, width=6)
                ctext(d, (cx, 190), nm, F("an", 80), fill=WHITE); ctext(d, (cx, 295), "PONTOS: ___", F("an", 60), fill=GOLD)
            ctext(d, (W / 2, 240), "VS", F("an", int(120 * (1 + 0.08 * math.sin(t * 8)))), fill=GOLD, sw=8)
            steps = [(2.2, "1. EU LEIO A AFIRMAÇÃO", WHITE), (4.0, "2. VOCÊS TÊM 5 SEGUNDOS", GOLD), (5.6, "3. ANOTA: VERDADE OU MENTIRA", WHITE),
                     (8.2, "ACERTOU = +1 PONTO", GREEN), (9.6, "BÔNUS = +2 PONTOS", (190, 120, 255)), (11.6, "DADOS REAIS · FONTES NA DESCRIÇÃO", GOLD)]
            for j, (t0, s, c) in enumerate(steps):
                a = ease((t - t0) / 0.35)
                if a <= 0: continue
                y = 450 + j * 98; x = 160 + (1 - a) * -300
                d.rounded_rectangle((x, y, x + 1100, y + 80), 18, fill=(14, 18, 34), outline=c, width=4)
                ctext(d, (x + 30, y + 42), s, F("an", 52), fill=c, anchor="lm")
            a = ease((t - 2.2) / 0.4)
            if a > 0:
                def mode_at(tt): return "timer"
                global GX0, GY0, GX1, GY1
                sv = (GX0, GY0, GX1, GY1); GX0, GY0, GX1, GY1 = 1330, 430 + int((1 - a) * 600), 1860, 1050 + int((1 - a) * 600)
                polygraph(img, t, mode_at, title="DETECTOR"); GX0, GY0, GX1, GY1 = sv
            return img
        return fn
    if tp == "fase":
        nome, sub, col = FASES[pidx]; nxt = sum(1 for p in P if p[0] == pidx)
        played = [p[1] for p in P if p[0] < pidx][-10:]
        def fn(t, D):
            img = bg(t, col, 0.16); topbar(img, pidx, None, t); d = ImageDraw.Draw(img)
            u = back(t / 0.45); ctext(d, (W / 2, 330), nome, F("an", int(200 * u)), fill=col, sw=10)
            u2 = ease((t - 0.35) / 0.4)
            if u2 > 0: ctext(d, (W / 2 + (1 - u2) * 400, 520), sub, F("an", 110), fill=WHITE, sw=8)
            u3 = ease((t - 1.2) / 0.4)
            if u3 > 0:
                s = {1: f"{nxt} AFIRMAÇÕES · 1 PONTO CADA", 2: f"{nxt} AFIRMAÇÕES · FICA MAIS DIFÍCIL", 3: f"{nxt} AFIRMAÇÕES · AQUI ATÉ PROFESSOR ERRA", 4: "3 AFIRMAÇÕES · CADA ACERTO VALE 2"}[pidx]
                ctext(d, (W / 2, 690), s, F("an", 64), fill=GOLD, sw=6)
            for j, kk in enumerate(played):
                a = ease((t - 0.8 - 0.07 * j) / 0.3)
                if a <= 0: continue
                fw, fh = 160, 110; x = W / 2 - len(played) * 87 + j * 174; y = 850 + (1 - a) * 40
                d.rounded_rectangle((x - 4, y - 4, x + fw + 4, y + fh + 4), 12, fill=(220, 222, 235))
                img.paste(photo(kk, fw, fh), (int(x), int(y)), rmask(fw, fh, 10)); d = ImageDraw.Draw(img)
            return img
        return fn
    if tp == "meio":
        fase = P[pidx][0]; col = FASES[fase][2]
        txt = {5: "METADE DA FASE 1", 14: "METADE DA FASE 2", 23: "A RÚSSIA VOLTOU..."}[pidx]
        sub = {5: "A PRÓXIMA PARECE FÁCIL... MUITA GENTE ERRA", 14: "AGORA VEM UM RECORDE DE FRIO", 23: "PEGADINHA... OU NÃO?"}[pidx]
        def fn(t, D):
            img = bg(t, col, 0.14); topbar(img, fase, pidx - 1, t); d = ImageDraw.Draw(img)
            s = 1 + 0.06 * math.sin(t * 6); ctext(d, (W / 2, 300), "ATENÇÃO", F("an", int(150 * s)), fill=RED, sw=10)
            u = ease((t - 0.3) / 0.4); ctext(d, (W / 2 + (1 - u) * 500, 490), txt, fit(d, txt, "an", 100, W - 200), fill=WHITE, sw=8)
            u2 = ease((t - 1.0) / 0.4)
            if u2 > 0: ctext(d, (W / 2, 650), sub, fit(d, sub, "an", 64, W - 160), fill=GOLD, sw=6)
            if pidx == 23 and t > 1.4:
                a = back((t - 1.4) / 0.4); w_, h_ = int(420 * a), int(300 * a)
                if w_ > 10: img.paste(photo("russia", w_, h_), (int(W / 2 - w_ / 2), 740), rmask(w_, h_, 18))
            elif t > 1.6:
                ctext(d, (W / 2, 820), "CONFERE O PLACAR: QUEM TÁ GANHANDO?", F("an", 60), fill=WHITE, sw=5)
            return img
        return fn
    if tp == "fim":
        cred = json.load(open("musica.json"))["credito"]
        def fn(t, D):
            img = bg(t, (170, 90, 255), 0.14); d = ImageDraw.Draw(img)
            u = back(t / 0.45); ctext(d, (W / 2, 180), "FIM DE JOGO!", F("an", int(170 * u)), fill=GOLD, sw=10)
            if t > 1.6: ctext(d, (W / 2, 350), f"MÁXIMO: {MAXP} PONTOS", F("an", 90), fill=WHITE, sw=6)
            if t > 3.6:
                u3 = back((t - 3.6) / 0.4)
                d.rounded_rectangle((W / 2 - 700, 450, W / 2 + 700, 730), 40, fill=PAPER)
                ctext(d, (W / 2, 530), "COMENTA SEU PLACAR", F("an", int(90 * u3)), fill=INK)
                ctext(d, (W / 2, 650), "EU 28 × 20 MEU AMIGO", F("an", int(80 * u3)), fill=RED)
            if t > 7.6: ctext(d, (W / 2, 820), "QUAL TE ENGANOU? · TODO SÁBADO TEM QUIZ NOVO", F("an", 56), fill=GOLD, sw=5)
            if t > D - 7:
                ctext(d, (W / 2, 950), "Fotos: Wikimedia Commons (autores e licenças na descrição) · Ilustrações: Rankeado BR", F("be", 38), fill=(220, 220, 235))
                ctext(d, (W / 2, 1000), cred, F("be", 38), fill=(220, 220, 235))
            return img
        return fn

def render(k):
    D = DUR[k]; n = int(round(D * FPS)); out = f"sc/sc_{k:02d}.mp4"; tmp = out + ".tmp.mp4"; fn = scene(k)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(n):
        random.seed(k * 1000 + i); p.stdin.write(fn(i / FPS, D).convert("RGB").tobytes())
    p.stdin.close()
    if p.wait() == 0: os.rename(tmp, out)
    return k

if __name__ == "__main__":
    os.makedirs("sc", exist_ok=True); mode = sys.argv[1]
    if mode == "still":
        for a in sys.argv[2:]:
            k, t = a.split("@"); k = int(k); t = float(t)
            scene(k)(t, DUR[k]).convert("RGB").save(f"/tmp/claude-0/st_{k}_{t}.jpg", quality=85)
    else:
        ks = [int(x) for x in sys.argv[2:]] or range(len(S))
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(int(os.environ.get("NP", "2"))) as ex:
            for k in ex.map(render, ks): print("ok", k, flush=True)
