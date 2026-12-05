import json, os, sys, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
from roteiro import S
from stats import *
W, H, FPS = 1920, 1080, 30
FD = "/home/claude/fonts/"
_fc = {}
def F(k, sz):
    sz = max(8, int(sz)); key = (k, sz)
    if key not in _fc: _fc[key] = ImageFont.truetype(FD + {"an": "Anton-Regular.ttf", "be": "BebasNeue-Regular.ttf", "lg": "LuckiestGuy-Regular.ttf"}[k], sz)
    return _fc[key]
def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0., min(1., x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
WHITE = (255, 255, 255); GREEN = (40, 200, 110); RED = (230, 45, 45); GOLD = (255, 200, 60); GRAY = (120, 120, 128)
DUR = json.load(open("durs.json")); VD = json.load(open("vdur.json"))
TL = json.load(open("timeline.json"))   # por segmento: dead_before, events [[t,k,tipo]], fase, alive_after

# ---------- fundo: arena ----------
def mkbg():
    g = Image.new("RGB", (W, H)); d = ImageDraw.Draw(g)
    for y in range(H):
        u = y / H; d.line([(0, y), (W, y)], fill=(int(18 + 22 * u), int(10 + 8 * u), int(14 + 10 * u)))
    # chão de areia (elipse)
    fl = Image.new("L", (W, H), 0); ImageDraw.Draw(fl).ellipse((-300, 640, W + 300, H + 520), fill=255)
    sand = Image.new("RGB", (W, H), (70, 40, 26))
    g.paste(sand, (0, 0), fl.filter(ImageFilter.GaussianBlur(40)))
    # arquibancada (faixas)
    for i in range(7):
        y = 140 + i * 58
        d.rectangle((0, y, W, y + 30), fill=(28 + i * 2, 16 + i, 20 + i))
    vig = Image.new("L", (W, H), 0); ImageDraw.Draw(vig).ellipse((-200, -260, W + 200, H + 260), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(g, Image.new("RGB", (W, H), (0, 0, 0)), vig)
BG = mkbg()
def beams(img, t, col=(255, 230, 180), a=34):
    ov = Image.new("L", (W, H), 0); d = ImageDraw.Draw(ov)
    for i, x0 in enumerate((260, 960, 1660)):
        ang = math.sin(t * 0.6 + i * 2.1) * 0.35
        xb = x0 + math.sin(ang) * 900
        d.polygon([(x0 - 18, -10), (x0 + 18, -10), (xb + 230, H), (xb - 230, H)], fill=a)
    ov = ov.filter(ImageFilter.GaussianBlur(30))
    img.paste(col, (0, 0), ov)
_bgc = {}
def bg(t, tint=None):
    im = BG.copy()
    beams(im, t)
    if tint: im = Image.blend(im, Image.new("RGB", (W, H), tint), 0.12)
    return im

# ---------- fotos ----------
META = json.load(open("fotos/meta.json")) if os.path.exists("fotos/meta.json") else {}
def humano_img(w, h):
    im = Image.new("RGB", (w, h), (36, 44, 70)); d = ImageDraw.Draw(im)
    for y in range(h): d.line([(0, y), (w, y)], fill=(30 + int(30 * y / h), 40 + int(20 * y / h), 80))
    s = min(w, h) / 10; cx, cy = w / 2, h / 2; c = (245, 245, 250); lw = int(s * 0.55)
    d.ellipse((cx - s * 0.9 + s, cy - s * 3.6, cx + s * 0.9 + s, cy - s * 1.8), fill=c)
    P = lambda a, b: (cx + a * s, cy + b * s)
    for a, b in [((0.7, -1.6), (-0.2, 1.0)), ((-0.2, 1.0), (1.6, 2.2)), ((1.6, 2.2), (1.2, 3.8)), ((-0.2, 1.0), (-1.4, 2.6)), ((-1.4, 2.6), (-2.8, 2.4)),
                 ((0.6, -1.0), (2.2, -0.2)), ((2.2, -0.2), (3.0, -1.4)), ((0.6, -1.0), (-1.0, -0.2)), ((-1.0, -0.2), (-2.2, -1.2))]:
        d.line([P(*a), P(*b)], fill=c, width=lw); d.ellipse((P(*b)[0] - lw / 2, P(*b)[1] - lw / 2, P(*b)[0] + lw / 2, P(*b)[1] + lw / 2), fill=c)
    return im
_ph = {}
def photo(k, w, h, gray=False, sil=False):
    key = (k, w, h, gray, sil)
    if key in _ph: return _ph[key]
    if k == "humano": im = humano_img(w, h)
    else:
        src = Image.open(f"fotos/{k}.jpg").convert("RGB")
        ar_i = src.width / src.height; ar_b = w / h
        if k in CONTAIN and max(ar_i / ar_b, ar_b / ar_i) > 1.2:
            # foto inteira (sem cortar o bicho) sobre fundo desfocado da própria foto
            bgim = ImageOps.fit(src, (w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(max(2, w // 18)))
            bgim = ImageEnhance.Brightness(bgim).enhance(0.55)
            fg = src.copy(); fg.thumbnail((w, h), Image.LANCZOS)
            bgim.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); im = bgim
        else:
            im = ImageOps.fit(src, (w, h), Image.LANCZOS, centering=CENTER.get(k, (0.5, 0.45)))
    if gray: im = ImageEnhance.Brightness(ImageOps.grayscale(im).convert("RGB")).enhance(0.42)
    if sil: im = ImageEnhance.Brightness(im).enhance(0.0)
    if len(_ph) > 900: _ph.clear()
    _ph[key] = im; return im
_mask = {}
def rmask(w, h, r):
    if (w, h, r) not in _mask:
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); _mask[(w, h, r)] = m
    return _mask[(w, h, r)]
def shadow(img, box, r=26, blur=20, a=170):
    x0, y0, x1, y1 = [int(v) for v in box]; p = blur * 2
    sh = Image.new("L", (x1 - x0 + 2 * p, y1 - y0 + 2 * p), 0)
    ImageDraw.Draw(sh).rounded_rectangle((p, p, p + x1 - x0, p + y1 - y0), r, fill=a)
    img.paste((0, 0, 0), (x0 - p, y0 - p + 12), sh.filter(ImageFilter.GaussianBlur(blur)))
def ctext(d, xy, s, f, fill=WHITE, sw=0, sf=(0, 0, 0), anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=sf)
def fit(d, s, kind, sz, maxw):
    while d.textlength(s, font=F(kind, sz)) > maxw and sz > 16: sz -= 2
    return F(kind, sz)
def credit(k):
    if k == "humano" or k not in META: return ""
    m = META[k]; a = m["artist"].replace("\n", " ")
    if len(a) > 38: a = a[:36] + "…"
    return f"Foto: {a} · {m['license']} · Wikimedia Commons"

# ---------- HUD ----------
LADDER = ["100", "50", "25", "12", "6", "3", "1"]
REG_T = [5.0, 5.75, 6.5, 7.25, 7.9, 8.5, 9.1]
def hud(img, fase, alive, t, hit=0.0):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 96), fill=(10, 6, 8)); d.rectangle((0, 96, W, 100), fill=RED)
    if fase:
        nome, cor = FASE_NOME[fase], FASE_COR[fase]
        f = F("an", 40); tw = d.textlength(nome, font=f)
        d.rounded_rectangle((24, 20, 24 + tw + 44, 78), 28, fill=cor)
        ctext(d, (24 + 22 + tw / 2, 49), nome, f, fill=(10, 8, 10))
    else:
        ctext(d, (40, 49), "100 ENTRAM · SÓ 1 SAI", F("an", 42), fill=GOLD, anchor="lm")
    # escada
    idx = FASE_IDX.get(fase, 0)
    x = 690
    for i, s in enumerate(LADDER):
        on = i <= idx; cur = i == idx
        f = F("an", 46 if cur else 34)
        col = GOLD if cur else ((235, 235, 240) if on else (90, 80, 86))
        ctext(d, (x, 49), s, f, fill=col, anchor="lm"); x += d.textlength(s, font=f) + 14
        if i < 6: ctext(d, (x, 50), "›", F("an", 34), fill=(110, 90, 96), anchor="lm"); x += 28
    # sobreviventes
    sc = 1 + 0.18 * hit
    bx = W - 420
    d.rounded_rectangle((bx, 14, W - 22, 84), 18, fill=(150 + int(90 * hit), 20, 24), outline=GOLD if hit > 0.05 else (255, 120, 120), width=3)
    ctext(d, (bx + 22, 49), "SOBREVIVENTES", F("an", 34), fill=WHITE, anchor="lm")
    ctext(d, (W - 48, 49), str(alive), F("an", int(56 * sc)), fill=WHITE, anchor="rm")

# ---------- estado no tempo ----------
def state_at(seg, t):
    dead = set(TL[seg]["dead"]); last = -9; rev = set()
    for (te, k, ty) in TL[seg]["ev"]:
        if te <= t:
            if ty == "x": dead.add(k)
            else: dead.discard(k); rev.add(k)
            last = max(last, te)
    return dead, max(0.0, 1 - (t - last) / 0.35) if last > -9 else 0.0
def ev_time(seg, k):
    for (te, kk, ty) in TL[seg]["ev"]:
        if kk == k: return te
    return None

# ---------- grade de 100 ----------
ORDER = [a[0] for a in A]
def grid(img, dead, t, seg, x0=40, y0=118, cell=92, gap=4, cols=10, pop=None, hl=None):
    d = ImageDraw.Draw(img)
    for i, k in enumerate(ORDER):
        r, c = divmod(i, cols)
        x = x0 + c * (cell + gap); y = y0 + r * (cell + gap)
        if pop is not None:
            a = (pop - i * 0.022) / 0.25
            if a <= 0: continue
            s = back(a); cs = int(cell * s)
            if cs < 6: continue
            im = photo(k, cs, cs); img.paste(im, (int(x + (cell - cs) / 2), int(y + (cell - cs) / 2)), rmask(cs, cs, 12)); continue
        isd = k in dead
        te = ev_time(seg, k) if seg is not None else None
        dy = 0
        if isd and te is not None and 0 <= t - te < 0.4:
            u = (t - te) / 0.4; dy = int(14 * math.sin(u * math.pi)); x += int(6 * math.sin(u * 40) * (1 - u))
        im = photo(k, cell, cell, gray=isd)
        img.paste(im, (x, y + dy), rmask(cell, cell, 12))
        if isd:
            d.line((x + 18, y + 18 + dy, x + cell - 18, y + cell - 18 + dy), fill=RED, width=7)
            d.line((x + 18, y + cell - 18 + dy, x + cell - 18, y + 18 + dy), fill=RED, width=7)
            if te is not None and 0 <= t - te < 0.25:
                d.rounded_rectangle((x - 3, y - 3 + dy, x + cell + 3, y + cell + 3 + dy), 14, outline=(255, 80, 60), width=5)
        if hl and k in hl:
            pulse = 0.5 + 0.5 * math.sin(t * 8)
            d.rounded_rectangle((x - 4, y - 4, x + cell + 4, y + cell + 4), 14, outline=GOLD, width=int(4 + 3 * pulse))

def duo_v_time(D, i, corte, fato):
    if fato: return D * 0.88
    if corte: return D * 0.5
    return D * (0.45 if i == 0 else 0.6)
# ---------- painéis ----------
def stamp(img, cx, cy, txt, col, u, ang=-8, size=96):
    if u <= 0: return
    s = 1 + 1.4 * (1 - ease(u / 0.25))
    f = F("an", int(size * s)); d0 = ImageDraw.Draw(img)
    tw = d0.textlength(txt, font=f); th = int(size * s * 1.25)
    lay = Image.new("RGBA", (int(tw + 60), th + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((6, 6, tw + 54, th + 34), 18, outline=col, width=max(6, int(10 * s)), fill=col + (60,))
    d.text(((tw + 60) / 2, (th + 40) / 2), txt, font=f, fill=col, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    lay = lay.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)), lay)

ST_TXT = {"x": ("ELIMINADO", RED), "v": ("PASSOU", GREEN), "r": ("VOLTOU!", GOLD), "x2": ("FICA DE FORA", RED)}
def photo_box(img, k, x, y, w, h, t, D, gray, sil=False, border=WHITE):
    z = 1.0 + 0.10 * (t / max(D, 1))
    big = photo(k, int(w * 1.12), int(h * 1.12), gray=gray, sil=sil)
    bw, bh = big.size; cw, ch = int(bw / z), int(bh / z); ox, oy = (bw - cw) // 2, (bh - ch) // 2
    ph = big.crop((ox, oy, ox + cw, oy + ch)).resize((w, h), Image.BILINEAR)
    shadow(img, (x, y, x + w, y + h))
    d = ImageDraw.Draw(img); d.rounded_rectangle((x - 7, y - 7, x + w + 7, y + h + 7), 30, fill=border)
    img.paste(ph, (x, y), rmask(w, h, 24))
    c = credit(k)
    if c:
        f = F("be", 22); tw = d.textlength(c, font=f)
        d.rectangle((x + w - tw - 22, y + h - 32, x + w - 6, y + h - 6), fill=(0, 0, 0))
        d.text((x + w - 14, y + h - 19), c, font=f, fill=(200, 200, 200), anchor="rm")

def valfmt(fase, k):
    return VALTXT(fase, k)

def stat_block(img, cx, y, fase, k, u, big=150, col=WHITE):
    d = ImageDraw.Draw(img)
    lab = STAT_LAB[fase]
    ctext(d, (cx, y), lab, F("an", 40), fill=(255, 190, 120))
    v = valfmt(fase, k)
    if u > 0:
        s = 0.6 + 0.4 * back(u)
        f = fit(d, v, "an", big * s, 760)
        ctext(d, (cx, y + 30 + big * 0.62), v, f, fill=col, sw=5)

def card_scene(img, seg, t, D, k, st, fase, dead, fato=None):
    d = ImageDraw.Draw(img)
    te = ev_time(seg, k)
    stt = (te if te is not None else min(2.2, D * 0.45))
    gray = (st in ("x", "x2")) and (t >= stt)
    u = ease(t / 0.45)
    pw, ph = 1010, 760; x0 = int(60 - (1 - u) * 600); y0 = 150
    photo_box(img, k, x0, y0, pw, ph, t, D, gray, border=(RED if gray else (GOLD if st == "r" and t >= stt else (GREEN if st == "v" and t >= stt else WHITE))))
    rx = 1500
    nm = NOME[k].upper()
    f = fit(d, nm, "an", 92, 760)
    a = ease((t - 0.2) / 0.4)
    ctext(d, (rx + (1 - a) * 300, 250), nm, f, fill=WHITE, sw=4)
    if fato:
        txt = FATOS[fato]
        for j, line in enumerate(txt):
            uu = ease((t - 0.6 - 0.5 * j) / 0.4)
            if uu <= 0: continue
            ff = fit(d, line, "an", 64, 760)
            ctext(d, (rx + (1 - uu) * 200, 400 + j * 100), line, ff, fill=GOLD if j == 0 else WHITE, sw=4)
    else:
        stat_block(img, rx, 340, fase, k, (t - 0.5) / 0.5, col=WHITE)
    lab, col = ST_TXT[st]
    if not fato: stamp(img, rx, 790, lab, col, t - stt)
    if st in ("x", "x2") and 0 <= t - stt < 0.2:
        img.paste((120, 0, 0), (0, 0), Image.new("L", (W, H), int(90 * (1 - (t - stt) / 0.2))))

def duo_scene(img, seg, t, D, ks, st, fase, dead, corte=False, fato=None):
    d = ImageDraw.Draw(img)
    pw, ph = 800, 560; xs = [120, W - 120 - pw]; y0 = 200 if not corte else 230
    if corte:
        u = ease(t / 0.4); ctext(d, (W / 2, 160), "ÚLTIMA VAGA", F("an", int(74 * (0.7 + 0.3 * u))), fill=GOLD, sw=5)
    if fato:
        ctext(d, (W / 2, 150), FATOS[fato][0], F("an", 62), fill=GOLD, sw=5)
    for i, k in enumerate(ks):
        s_ = st[i]
        te = ev_time(seg, k)
        stt = te if te is not None else min(D * 0.55, 1.6 + 1.4 * i)
        if s_ == "v" and te is None: stt = duo_v_time(D, i, corte, fato)
        u = ease((t - 0.15 * i) / 0.4)
        x = int(xs[i] + (1 - u) * (-500 if i == 0 else 500))
        gray = s_ == "x" and t >= stt
        bcol = RED if gray else (GREEN if (s_ == "v" and t >= stt) else WHITE)
        photo_box(img, k, x, y0, pw, ph, t, D, gray, border=bcol)
        nm = NOME[k].upper()
        ctext(d, (x + pw / 2, y0 + ph + 60), nm, fit(d, nm, "an", 66, pw), fill=WHITE, sw=4)
        if not fato or i == 1 or True:
            v = valfmt(fase, k)
            uu = back((t - 0.6 - 0.3 * i) / 0.45)
            if uu > 0 and not fato:
                f = fit(d, v, "an", 84 * (0.6 + 0.4 * uu), pw - 40)
                ctext(d, (x + pw / 2, y0 + ph + 150), v, f, fill=GOLD, sw=4)
        lab, col = ST_TXT[s_]
        stamp(img, x + pw / 2, y0 + ph / 2, lab, col, t - stt, ang=-8 if i == 0 else 7, size=88)
    if fato:
        for j, line in enumerate(FATOS[fato][1:]):
            uu = ease((t - 1.0 - 0.6 * j) / 0.4)
            if uu > 0: ctext(d, (W / 2, 990 + j * 0), line, F("an", 50), fill=WHITE, sw=4) if j == 0 else None
    else:
        ctext(d, (W / 2, y0 + ph / 2), "VS", F("an", 120), fill=GOLD, sw=6)

def ticker(img, seg, t, fase):
    d = ImageDraw.Draw(img)
    evs = [e for e in TL[seg]["ev"] if e[0] <= t][-9:]
    x0 = 1030; d.rounded_rectangle((x0, 130, W - 30, 1050), 26, fill=(14, 8, 10))
    ctext(d, (x0 + (W - 30 - x0) / 2, 180), "ELIMINADOS AGORA", F("an", 48), fill=RED)
    for j, (te, k, ty) in enumerate(reversed(evs)):
        y = 250 + j * 88; a = ease((t - te) / 0.25)
        x = x0 + 30 + (1 - a) * 200
        im = photo(k, 72, 72, gray=True); img.paste(im, (int(x), y), rmask(72, 72, 12))
        nm = NOME[k]; f = fit(d, nm, "an", 40, 420)
        d.text((x + 92, y + 36), nm, font=f, fill=WHITE if j == 0 else (180, 180, 186), anchor="lm")
        d.text((W - 60, y + 36), valfmt(fase, k), font=F("an", 38), fill=GOLD if j == 0 else (170, 150, 110), anchor="rm")

def rank_scene(img, seg, t, D, fase, dead):
    d = ImageDraw.Draw(img)
    pool = TL[seg]["pool"]; cut = TL[seg]["cut"]
    n = len(pool); rows = n; top = 150
    rh = min(70, int(890 / rows)); x0 = 120
    vmax = max(VAL[fase][k] for k in pool)
    ctext(d, (W / 2, 128 + 0), "", F("an", 10))
    for i, k in enumerate(pool):
        y = top + i * rh
        a = ease((t - 0.08 * i) / 0.5)
        isd = k in dead
        ph = photo(k, rh - 6, rh - 6, gray=isd); img.paste(ph, (x0, y + 3), rmask(rh - 6, rh - 6, 8))
        nm = NOME[k]; f = fit(d, nm, "an", int(rh * 0.82), 430)
        d.text((x0 + rh + 14, y + rh / 2), nm, font=f, fill=(140, 140, 146) if isd else WHITE, anchor="lm")
        bx = x0 + rh + 450; bwmax = W - bx - 260
        v = VAL[fase][k]; frac = math.sqrt(v / vmax)
        bw = int(bwmax * frac * a)
        col = (80, 70, 74) if isd else (GOLD if i < cut else (200, 90, 60))
        d.rounded_rectangle((bx, y + 6, bx + max(8, bw), y + rh - 6), 8, fill=col)
        d.text((bx + max(8, bw) + 16, y + rh / 2), valfmt(fase, k), font=F("an", int(rh * 0.72)), fill=(150, 150, 150) if isd else WHITE, anchor="lm")
        if i == cut - 1:
            yy = y + rh + 1
            for xx in range(x0, W - 60, 40): d.line((xx, yy, xx + 22, yy), fill=RED, width=5)
            d.rounded_rectangle((W - 330, yy - 22, W - 60, yy + 22), 12, fill=RED)
            ctext(d, (W - 195, yy), "LINHA DE CORTE", F("an", 30), fill=WHITE)

def tiles(img, ks, t, dead, y0=170, maxw=1800, maxh=700):
    n = len(ks)
    cols = {1: 1, 2: 2, 3: 3, 6: 3, 12: 6, 15: 5, 25: 5}.get(n, min(n, 6)); rows = math.ceil(n / cols)
    gap = 24; cw = min(int((maxw - (cols - 1) * gap) / cols), int((maxh - (rows - 1) * gap) / rows * 1.25))
    ch = int(cw / 1.25)
    tot = cols * cw + (cols - 1) * gap; x0 = (W - tot) / 2
    d = ImageDraw.Draw(img)
    for i, k in enumerate(ks):
        r, c = divmod(i, cols); x = int(x0 + c * (cw + gap)); y = int(y0 + r * (ch + gap + 46))
        a = back((t - 0.06 * i) / 0.4)
        if a <= 0: continue
        w2, h2 = int(cw * a), int(ch * a)
        if w2 < 8: continue
        im = photo(k, w2, h2, gray=k in dead)
        img.paste(im, (x + (cw - w2) // 2, y + (ch - h2) // 2), rmask(w2, h2, 18))
        if a > 0.9:
            nm = NOME[k].upper(); ctext(d, (x + cw / 2, y + ch + 24), nm, fit(d, nm, "an", 36, cw), fill=WHITE, sw=3)

# ---------- cenas ----------
def scene(seg):
    tp, p, fala = S[seg]; D = DUR[seg]; fase = TL[seg]["fase"]
    def fn(t):
        dead, hit = state_at(seg, t); alive = 100 - len(dead)
        img = bg(t, None)
        d = ImageDraw.Draw(img)
        if tp == "abre":
            if t < 1.3: grid(img, dead, t, None, x0=(W - 960) // 2, pop=t + 1.2)
            else: grid(img, dead, t, None, x0=(W - 960) // 2)
            ov = Image.new("L", (W, H), int(150 * ease((t - 0.7) / 0.3))); img.paste((0, 0, 0), (0, 0), ov)
            u = back((t - 0.0) / 0.35)
            ctext(d, (W / 2, 420), "100 ENTRAM.", F("an", int(190 * (0.5 + 0.5 * u))), fill=WHITE, sw=8)
            if True:
                u2 = back((t - 2.4) / 0.4)
                if u2 > 0: ctext(d, (W / 2, 660), "SÓ 1 SAI.", F("an", int(230 * (0.5 + 0.5 * u2))), fill=RED, sw=8)
        elif tp == "flash":
            ks = p["ks"]; n = len(ks); i = min(n - 1, int(t / (D / n))); tt = t - i * D / n
            k = ks[i]
            photo_box(img, k, 160, 150, 1600, 760, tt, D / n, False)
            tag = TAG[k]; u = back(tt / 0.3)
            ctext(d, (W / 2, 990), tag, F("an", int(80 * (0.6 + 0.4 * u))), fill=GOLD, sw=6)
        elif tp == "regras":
            ctext(d, (W / 2, 220), "6 PROVAS · DADOS REAIS · METADE CAI", F("an", 70), fill=GOLD, sw=5)
            seq = LADDER
            for i, s in enumerate(seq):
                a = back((t - REG_T[i]) / 0.3)
                c = 175 + i * 262
                if a > 0:
                    r = 100 * a
                    col = RED if i < 6 else GOLD
                    d.ellipse((c - r, 560 - r, c + r, 560 + r), fill=col, outline=WHITE, width=6)
                    ctext(d, (c, 563), s, F("an", int(110 * a if len(s) < 3 else 90 * a)), fill=WHITE, sw=3)
                    if i < 6 and a >= 1: ctext(d, (c + 131, 560), "›", F("an", 80), fill=WHITE)
        elif tp == "escolha":
            grid(img, dead, t, None, x0=40, hl=None)
            ctext(d, (1450, 300), "PAUSA", F("an", 170), fill=WHITE, sw=7)
            ctext(d, (1450, 470), "E ESCOLHE", F("an", 110), fill=GOLD, sw=6)
            ctext(d, (1450, 600), "O SEU!", F("an", 110), fill=GOLD, sw=6)
            T0 = D - 5.0
            if t >= T0:
                n = max(1, 5 - int(t - T0)); fr = (t - T0) % 1; s = 1 + 0.3 * (1 - ease(fr / 0.25))
                d.ellipse((1450 - 110 * s, 840 - 110 * s, 1450 + 110 * s, 840 + 110 * s), fill=(20, 8, 10), outline=RED, width=10)
                ctext(d, (1450, 845), str(n), F("an", int(130 * s)), fill=WHITE)
        elif tp == "tease":
            u = ease(t / 0.4)
            photo_box(img, "falcao", 100, 200, 820, 600, t, D, False)
            ctext(d, (510, 890), "O MAIS RÁPIDO DO MUNDO", F("an", 56), fill=WHITE, sw=4)
            if t > D * 0.32: stamp(img, 510, 500, "CAI NA PROVA 2", RED, t - D * 0.32, size=80)
            if t > D * 0.5:
                photo_box(img, "orca", 1000, 200, 820, 600, t, D, False, sil=True, border=GOLD)
                ctext(d, (1410, 500), "?", F("an", 300), fill=GOLD, sw=6)
                ctext(d, (1410, 890), "O CAMPEÃO", F("an", 56), fill=GOLD, sw=4)
        elif tp == "titulo":
            n = p["n"]; cor = FASE_COR[fase]
            u = back(t / 0.35)
            img.paste(cor, (0, 0), Image.new("L", (W, H), int(40 + 60 * max(0, 1 - t / 0.3))))
            lab = "REPESCAGEM" if n == "R" else ("PROVA FINAL" if n == 6 else f"PROVA {n}")
            ctext(d, (W / 2, 330), lab, F("an", int(150 * (0.5 + 0.5 * u))), fill=WHITE, sw=7)
            u2 = back((t - 0.5) / 0.35)
            if u2 > 0:
                nm = TIT_NOME[n]; ctext(d, (W / 2, 560), nm, fit(d, nm, "an", 210 * (0.5 + 0.5 * u2), 1800), fill=cor, sw=8)
            u3 = ease((t - 1.3) / 0.4)
            if u3 > 0:
                rg = TIT_REGRA[n]; ctext(d, (W / 2 + (1 - u3) * 300, 780), rg, fit(d, rg, "an", 64, 1700), fill=WHITE, sw=4)
        elif tp == "card":
            card_scene(img, seg, t, D, p["k"], p["st"], fase, dead, fato=p.get("fato"))
        elif tp == "duo":
            duo_scene(img, seg, t, D, p["ks"], p["st"], fase, dead, corte=p.get("corte"), fato=p.get("fato"))
        elif tp == "onda":
            grid(img, dead, t, seg, x0=40, cell=92, gap=4)
            ticker(img, seg, t, fase)
        elif tp == "rank":
            rank_scene(img, seg, t, D, fase, dead)
        elif tp == "vivo":
            al = TL[seg]["alive_after"]
            if len(al) > 25: grid(img, dead, t, seg, x0=40); xc = 1460
            else: tiles(img, al, t, dead, y0=330, maxh=640); xc = W / 2
            u = back((t - 0.3) / 0.4)
            if len(al) > 25:
                ctext(d, (xc, 380), f"{len(al)}", F("an", int(260 * (0.5 + 0.5 * u))), fill=GOLD, sw=8)
                ctext(d, (xc, 560), "SOBREVIVENTES", F("an", 80), fill=WHITE, sw=5)
                if t > 1.2: ctext(d, (xc, 760), "O SEU AINDA", F("an", 92), fill=WHITE, sw=5); ctext(d, (xc, 880), "TÁ VIVO?", F("an", 120), fill=RED, sw=6)
            else:
                ctext(d, (W / 2, 190), f"{len(al)} SOBREVIVENTES · O SEU AINDA TÁ VIVO?", fit(d, "x" * 40, "an", 76 * (0.6 + 0.4 * u), 1800), fill=WHITE, sw=5)
        elif tp == "final":
            k = p["k"]; photo_box(img, k, 260, 150, 1400, 700, t, D, False, border=GOLD)
            u = back((t - 1.2) / 0.4)
            if u > 0: ctext(d, (W / 2, 950), "CAMPEÃ: ORCA", F("an", int(130 * (0.5 + 0.5 * u))), fill=GOLD, sw=8)
            rnd = random.Random(int(t * 30))
            for j in range(90):
                rj = random.Random(j); x = rj.random() * W; sp = 200 + rj.random() * 300
                y = (rj.random() * H + t * sp) % H - 20
                if t > 1.2: d.rectangle((x, y, x + 14, y + 8), fill=[GOLD, RED, WHITE, GREEN][j % 4])
        elif tp == "fim":
            T2 = D - 6.5
            if t < T2:
                photo_box(img, "orca", 80, 200, 760, 560, t, D, False, border=GOLD)
                ctext(d, (460, 830), "CAMPEÃ", F("an", 70), fill=GOLD, sw=5)
                lines = [("QUAL ANIMAL", WHITE), ("VOCÊ ESCOLHEU?", GOLD), ("EM QUE PROVA", WHITE), ("ELE CAIU?", RED)]
                for j, (s_, c) in enumerate(lines):
                    uu = back((t - 4.0 - 0.6 * j) / 0.35)
                    if uu > 0: ctext(d, (1380, 300 + j * 150), s_, F("an", int(110 * (0.6 + 0.4 * uu))), fill=c, sw=6)
                if t > 9: ctext(d, (1380, 920), "COMENTA AQUI EMBAIXO ↓", F("an", 60), fill=WHITE, sw=4)
            else:
                img.paste((0, 0, 0), (0, 0), Image.new("L", (W, H), 200))
                ctext(d, (W / 2, 260), "RANKEADO BR", F("an", 110), fill=GOLD, sw=5)
                cr = ["Música: Kevin MacLeod (incompetech.com) · Licença CC BY 4.0",
                      "Fotos: Wikimedia Commons (autores e licenças na descrição)",
                      "Dados: AnAge, National Geographic, Erickson et al. 2012,",
                      "Towers et al. 2019, Towner et al. 2022, Marine Mammal Science 2022"]
                for j, s_ in enumerate(cr): ctext(d, (W / 2, 470 + j * 80), s_, F("be", 54), fill=WHITE)
                ctext(d, (W / 2, 900), "INSCREVA-SE PRO PRÓXIMO DOMINGO", F("an", 64), fill=RED, sw=4)
        hud(img, fase, alive, t, hit)
        return img
    return fn

def render_seg(seg):
    out = f"seg/s_{seg:02d}.mp4"
    if os.path.exists(out): return
    D = DUR[seg]; n = int(round(D * FPS)); fn = scene(seg)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(i / FPS).tobytes())
    p.stdin.close(); p.wait(); os.rename(out + ".tmp.mp4", out)

if __name__ == "__main__":
    os.makedirs("seg", exist_ok=True)
    a = sys.argv[1]
    if a == "still":
        seg = int(sys.argv[2]); t = float(sys.argv[3]); scene(seg)(t).save(f"still_{seg}_{t}.jpg", quality=88)
    elif a == "part":
        k, m = int(sys.argv[2]), int(sys.argv[3])
        for s in range(len(S)):
            if s % m == k: render_seg(s); print("ok", s, flush=True)
    elif a == "concat":
        open("seg/list.txt", "w").write("".join(f"file 's_{s:02d}.mp4'\n" for s in range(len(S))))
        subprocess.run("ffmpeg -y -loglevel error -f concat -safe 0 -i seg/list.txt -c copy video_mudo.mp4", shell=True, check=True)
