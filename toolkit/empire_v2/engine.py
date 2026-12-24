"""Empire Math — motor de cenas (16:9 e 9:16). Desenha cada cena em PIL a partir de (tipo, params, t, dur)."""
import sys, os, math, json, functools, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
sys.path.insert(0, "/home/claude/vs/toolkit/common")
from fonts import F as FF

W, H = 1920, 1080
BG = (14, 15, 18); BG2 = (30, 32, 38); GOLD = (222, 178, 82); GOLD2 = (250, 214, 130); RED = (224, 70, 62)
CREAM = (236, 230, 216); GREY = (120, 122, 130); YEL = (255, 222, 0); JBLUE = (20, 70, 170); FGREEN = (40, 160, 100); DIM = (70, 72, 80)
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; INTERB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FOT = "/home/claude/em/fotos/"
PH = dict(p1="cc_95bfe7e9.jpg", p2="cc_c1ea031f.jpg", p3="cc_cd6d4394.jpg", p4="cc_e9613a92.jpg", p5="cc_942642c9.jpg", plane1="cc_95bfe7e9.jpg")
CRED = json.load(open(FOT + "creditos.json")) if os.path.exists(FOT + "creditos.json") else {}


def setsize(w, h):
    global W, H
    W, H = w, h
    for f in (bgbase, vign, photo_cover, _plane_icon, _band): f.cache_clear()


def S(x): return x * min(W, H) / 1080  # escala relativa ao lado menor


@functools.lru_cache(256)
def fi(size, bold=False): return ImageFont.truetype(INTERB if bold else INTER, int(size))


def fb(size): return FF("bebas", int(size))


def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3


def eob(u):
    u = max(0, min(1, u)); c = 1.70158; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2


def lerp(a, b, u): return a + (b - a) * u


def mix(c1, c2, u): return tuple(int(lerp(a, b, u)) for a, b in zip(c1, c2))


@functools.lru_cache(4)
def bgbase(tint=0):
    w2, h2 = W + 200, H + 200
    y, x = np.mgrid[0:h2, 0:w2]; r = np.sqrt(((x - w2 / 2) / w2) ** 2 + ((y - h2 * 0.45) / h2) ** 2)
    u = np.clip(r / 0.75, 0, 1)[..., None]
    c0 = np.array(BG2 if tint == 0 else (40, 30, 18)); c1 = np.array(BG)
    a = (c0 * (1 - u) + c1 * u).astype(np.uint8); im = Image.fromarray(a, "RGB"); d = ImageDraw.Draw(im)
    step = int(S(80))
    for yy in range(0, h2, step): d.line([(0, yy), (w2, yy)], fill=(24, 25, 30), width=1)
    for xx in range(0, w2, step): d.line([(xx, 0), (xx, h2)], fill=(20, 21, 26), width=1)
    return im


def bg(T, tint=0):
    b = bgbase(tint); ox = int(100 + 60 * math.sin(T * 0.07)); oy = int(100 + 40 * math.cos(T * 0.05))
    return b.crop((ox, oy, ox + W, oy + H)).copy()


@functools.lru_cache(4)
def vign(a=170):
    v = Image.new("L", (W, H), 0); d = ImageDraw.Draw(v); d.ellipse((-W * .2, -H * .3, W * 1.2, H * 1.3), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(S(180))); return Image.eval(v, lambda x: int((255 - x) * a / 255))


def darken(img, a=170):
    blk = Image.new("RGB", (W, H), (0, 0, 0)); img.paste(blk, (0, 0), vign(a))


@functools.lru_cache(12)
def photo_cover(key, z, mode):
    im = Image.open(FOT + PH.get(key, key)).convert("RGB"); r = W / H; w, h = im.size
    if w / h > r: ch = h; cw = ch * r
    else: cw = w; ch = cw / r
    x0 = (w - cw) / 2; y0 = (h - ch) / 2
    im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((int(W * z), int(H * z)), Image.BILINEAR)
    if mode == "night":
        g = ImageOps.grayscale(im); im = ImageOps.colorize(g, (4, 8, 22), (150, 170, 210)); im = ImageEnhance.Brightness(im).enhance(0.8)
    elif mode == "dead": im = ImageEnhance.Brightness(ImageOps.grayscale(im).convert("RGB")).enhance(0.55)
    elif mode == "blur": im = ImageEnhance.Brightness(im).enhance(0.36)  # piloto 09/12: fundo nítido e escuro, não borrado
    elif mode == "soft": im = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(S(26)))).enhance(0.45)
    return im


@functools.lru_cache(12)
def photo_full(key):
    return Image.open(FOT + PH.get(key, key)).convert("RGB")


def kb(img, key, t, dur, mode="color", z0=1.0, z1=1.12, fx=(0.5, 0.5), fy=(0.5, 0.45)):
    full = photo_full(key); ar = full.width / full.height
    if mode == "color" and abs(ar - W / H) > 0.5:  # outro formato: foto INTEIRA impressa/colada sobre papel (usuário 24/12/2026: NUNCA fundo desfocado)
        import gfx3 as _G
        u = min(1, t / max(dur, .1)); _G.paper(img, t)
        mh, mw = H * 0.80, W * 0.80; ch_ = mh; cw_ = ch_ * ar
        if cw_ > mw: cw_ = mw; ch_ = cw_ / ar
        z = lerp(1.0, 1.04, u); pw_, ph_ = int(cw_ * z), int(ch_ * z); bd = int(S(18))
        card = Image.new("RGBA", (pw_ + 2 * bd, ph_ + 2 * bd), (252, 250, 244, 255)); card.paste(full.resize((pw_, ph_), Image.BILINEAR), (bd, bd))
        tp = Image.new("RGBA", (int(S(150)), int(S(46))), (240, 226, 170, 200))
        for (tx, tr) in ((0.18, -14), (0.82, 12)):
            tt = tp.rotate(tr, expand=True, resample=Image.BICUBIC); card.alpha_composite(tt, (int(card.width * tx - tt.width / 2), 0))
        rot = -2.2 if (sum(map(ord, key)) % 2) else 2.0
        card = card.rotate(rot, expand=True, resample=Image.BICUBIC)
        sh = Image.new("RGBA", (card.width + 80, card.height + 80), (0, 0, 0, 0)); sh.paste((0, 0, 0, 120), (40 + int(S(10)), 40 + int(S(16))), card.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(S(14))); sh.alpha_composite(card, (40, 40))
        dy = (1 - ease(min(1, t / 0.45))) * H * 0.05
        img.paste(sh, (int(W / 2 - sh.width / 2), int(H / 2 - sh.height / 2 + dy)), sh)
        return credit(key)
    u = min(1, t / max(dur, .1)); big = photo_cover(key, 1.18, mode); z = lerp(z0, z1, u) / 1.18
    cw, ch = big.width * z, big.height * z
    # recorte do tamanho W/z dentro da imagem ampliada
    vw, vh = W / (lerp(z0, z1, u)) * 1.18 / 1.18, H / (lerp(z0, z1, u))
    vw = big.width / lerp(z0, z1, u) / 1.0 * (1 / 1.18) * 1.0
    vw = W * 1.18 / lerp(z0, z1, u); vh = H * 1.18 / lerp(z0, z1, u)
    cx = lerp(fx[0], fx[1], u) * big.width; cy = lerp(fy[0], fy[1], u) * big.height
    x0 = max(0, min(big.width - vw, cx - vw / 2)); y0 = max(0, min(big.height - vh, cy - vh / 2))
    img.paste(big.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.BILINEAR), (0, 0))
    return credit(key)


def credit(key):
    c = CRED.get(PH.get(key, key), {}).get("credit", "")
    return c.replace("Foto:", "Photo:").replace("autor desconhecido", "unknown")


def text_c(d, xy, s, font, fill, anchor="mm", stroke=0, sfill=(0, 0, 0)):
    d.text(xy, s, font=font, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)


def fit_font(s, maxw, size, maker=fb):
    while size > 20 and maker(size).getlength(s) > maxw: size -= 4
    return maker(size)


def wrap(s, font, maxw):
    out, cur = [], ""
    for w in s.split():
        c = (cur + " " + w).strip()
        if font.getlength(c) > maxw and cur: out.append(cur); cur = w
        else: cur = c
    if cur: out.append(cur)
    return out


def fmtnum(v, b, pre, suf):
    if suf.startswith("B") and round(b, 1) != b: x = f"{v:.2f}"
    elif suf.startswith("B") and b == int(b) and abs(b) >= 10: x = f"{v:.0f}"
    elif suf.startswith("B") or (suf.startswith("M") and b != int(b)): x = f"{v:.1f}"
    elif b != int(b): x = f"{v:.2f}"
    else: x = f"{v:,.0f}"
    return pre + x + suf


# ------------------------------- cenas ---------------------------------
def sc_big(img, t, dur, main, sub, col=None):
    d = ImageDraw.Draw(img); u = eob(t / 0.45)
    col = col or (RED if main.startswith("-") or main in ("NO", "BUT", "BUT...", "CHAPTER 11") else GOLD)
    f = fit_font(main, W * 0.86, int(S(300) * (0.85 + 0.15 * u)))
    y = H * 0.44 - (1 - u) * S(40)
    if u > 0: text_c(d, (W / 2, y), main, f, mix(BG, col, min(1, t / 0.25)))
    if sub:
        n = int(len(sub) * ease((t - 0.35) / 0.9)); fs = fi(S(46))
        lines = wrap(sub[:n], fs, W * 0.8)
        for i, ln in enumerate(lines): text_c(d, (W / 2, H * 0.44 + S(190) + i * S(60)), ln, fs, CREAM)
    # linha dourada
    lw = W * 0.18 * ease((t - 0.2) / 0.6); d.rectangle((W / 2 - lw, H * 0.44 + S(140), W / 2 + lw, H * 0.44 + S(146)), fill=GOLD)


def sc_count(img, t, dur, a, b, pre, suf, label, colname):
    d = ImageDraw.Draw(img); col = RED if colname == "red" else GOLD
    u = ease(t / min(1.8, dur * 0.6)); v = lerp(a, b, u)
    s = fmtnum(v, b, pre, suf); f = fit_font(fmtnum(b if abs(b) > abs(a) else a, b, pre, suf) + "0", W * 0.9, int(S(330)))
    text_c(d, (W / 2, H * 0.47), s, f, col)
    fl = fi(S(44), True); lab = label
    text_c(d, (W / 2, H * 0.47 - S(230)), lab, fl if fl.getlength(lab) < W * 0.9 else fi(S(32), True), CREAM)
    bw = W * 0.3 * u; d.rectangle((W / 2 - bw, H * 0.47 + S(190), W / 2 + bw, H * 0.47 + S(198)), fill=col)


def card(d, box, title, val, col, active, dim):
    x0, y0, x1, y1 = box; fill = (24, 25, 30) if not dim else (18, 19, 22)
    d.rounded_rectangle(box, radius=int(S(28)), fill=fill, outline=col if active else (50, 52, 58), width=int(S(8) if active else S(3)))
    tc = CREAM if not dim else DIM; vc = col if not dim else DIM
    ft = fit_font(title, (x1 - x0) * 0.85, int(S(84)))
    text_c(d, ((x0 + x1) / 2, y0 + (y1 - y0) * 0.30), title, ft, tc)
    if val:
        fv = fit_font(val, (x1 - x0) * 0.85, int(S(170)))
        text_c(d, ((x0 + x1) / 2, y0 + (y1 - y0) * 0.66), val, fv, vc)


def sc_vs(img, t, dur, L, Lv, R, Rv, pick):
    d = ImageDraw.Draw(img); vert = H > W
    cl = FGREEN if "FRONTIER" in L else (YEL if L == "SPIRIT" else GOLD); cr = JBLUE if "JETBLUE" in R else (RED if Rv.startswith("-") or Rv == "$0" else GOLD)
    if R == "BIG 3": cr = (110, 150, 220)
    if L == "PASSENGERS": cl = FGREEN
    if "PROBABLY" in R or R == "THE DEAL THAT CLOSES": cl, cr = GOLD, (GOLD if R == "THE DEAL THAT CLOSES" else RED)
    if R == "JETBLUE" and Rv == "$3.8B": cr = (90, 150, 255)
    ul = ease(t / 0.5); ur = ease((t - 0.35) / 0.5)
    late = t > dur * 0.45
    if vert:
        bl = (W * .08, H * .13 - (1 - ul) * H * .5, W * .92, H * .38 - (1 - ul) * H * .5); br = (W * .08, H * .50 + (1 - ur) * H * .5, W * .92, H * .75 + (1 - ur) * H * .5)
    else:
        bl = (W * .06 - (1 - ul) * W * .5, H * .2, W * .45 - (1 - ul) * W * .5, H * .8); br = (W * .55 + (1 - ur) * W * .5, H * .2, W * .94 + (1 - ur) * W * .5, H * .8)
    card(d, bl, L, Lv, cl, late and pick == 1, late and pick == 2)
    if R != "?" or t > dur * 0.6: card(d, br, R, Rv, cr, late and pick == 2, late and pick == 1)
    else: card(d, br, "?", "", GREY, False, True)
    fv = fb(S(120)); c = ((bl[2] + br[0]) / 2, (bl[3] + br[1]) / 2) if vert else ((bl[2] + br[0]) / 2, H / 2)
    if ur > 0.5:
        d.ellipse((c[0] - S(62), c[1] - S(62), c[0] + S(62), c[1] + S(62)), fill=BG, outline=GOLD, width=int(S(5)))
        text_c(d, c, "VS", fi(S(48), True), GOLD)


def sc_tl(img, t, dur, items, _k):
    d = ImageDraw.Draw(img); n = len(items); vert = H > W
    shown = min(n, 1 + int(t / max(0.6, dur * 0.8 / n)))
    if vert:
        x = W * 0.22; y0, y1 = H * 0.2, H * 0.8; d.line((x, y0, x, y0 + (y1 - y0) * ease(t / 0.8)), fill=GOLD, width=int(S(8)))
        for i, (a, b) in enumerate(items):
            if i >= shown: break
            y = y0 + (y1 - y0) * (i + 0.5) / n; last = i == shown - 1; c = GOLD if last else GREY
            r = S(26 if last else 18); d.ellipse((x - r, y - r, x + r, y + r), fill=c)
            text_c(d, (x + S(70), y - S(40)), a, fb(S(110)), c, "lm"); text_c(d, (x + S(74), y + S(45)), b, fi(S(44)), CREAM, "lm")
        return
    y = H * 0.52; x0, x1 = W * 0.1, W * 0.9; d.line((x0, y, x0 + (x1 - x0) * ease(t / 0.8), y), fill=GOLD, width=int(S(8)))
    for i, (a, b) in enumerate(items):
        if i >= shown: break
        x = x0 + (x1 - x0) * (i + 0.5) / n; last = i == shown - 1; c = GOLD if last else GREY
        r = S(26 if last else 18); d.ellipse((x - r, y - r, x + r, y + r), fill=c)
        fa = fit_font(a, (x1 - x0) / n * 0.9, int(S(130))); text_c(d, (x, y - S(110)), a, fa, c)
        fbb = fi(S(42)); text_c(d, (x, y + S(90)), b, fbb if fbb.getlength(b) < (x1 - x0) / n * 0.95 else fi(S(32)), CREAM)


def sc_receipt(img, t, dur):
    d = ImageDraw.Draw(img); items = ["SEAT SELECTION", "CARRY-ON BAG", "CHECKED BAG", "SODA & SNACKS", "PRINTED BOARDING PASS"]
    pw, ph = (S(820), S(940)); x0 = W / 2 - pw / 2; y0 = H / 2 - ph / 2 + (1 - ease(t / 0.5)) * H * 0.6
    d.rectangle((x0, y0, x0 + pw, y0 + ph), fill=(240, 236, 226))
    for k in range(0, int(pw), int(S(40))): d.polygon([(x0 + k, y0 + ph), (x0 + k + S(20), y0 + ph + S(20)), (x0 + k + S(40), y0 + ph)], fill=(240, 236, 226))
    text_c(d, (W / 2, y0 + S(80)), "YOUR TICKET", fb(S(90)), BG); d.line((x0 + S(40), y0 + S(140), x0 + pw - S(40), y0 + S(140)), fill=GREY, width=2)
    per = max(0.5, (dur - 1.2) / len(items))
    for i, it in enumerate(items):
        yy = y0 + S(210) + i * S(115); text_c(d, (x0 + S(50), yy), it, fi(S(40), True), BG, "lm")
        if t > 0.6 + i * per:
            u = eob((t - 0.6 - i * per) / 0.3); fs = fb(S(70 * (2 - u)))
            text_c(d, (x0 + pw - S(130), yy), "+ FEE", fs, RED)
    text_c(d, (W / 2, y0 + ph - S(70)), "BASE FARE: THE SEAT. THAT'S IT.", fi(S(36), True), BG)


def sc_chain(img, t, dur, items, _n):
    d = ImageDraw.Draw(img); n = len(items); vert = H > W or n > 4
    per = max(0.55, (dur - 0.8) / n); shown = min(n, 1 + int(t / per))
    if H > W:
        bw, bh = W * 0.8, H * 0.11; gap = H * 0.05; ytot = n * bh + (n - 1) * gap; y = H / 2 - ytot / 2
        for i, s in enumerate(items):
            if i >= shown: break
            u = ease((t - i * per) / 0.35); x = W / 2 - bw / 2 + (1 - u) * W * 0.3; c = GOLD if i == shown - 1 else (60, 62, 70)
            d.rounded_rectangle((x, y, x + bw, y + bh), radius=int(S(20)), fill=(24, 25, 30), outline=c, width=int(S(6)))
            text_c(d, (x + bw / 2, y + bh / 2), s, fit_font(s, bw * 0.88, int(S(84))), CREAM)
            if i < n - 1 and i < shown - 1: text_c(d, (W / 2, y + bh + gap / 2), "↓", fi(S(60), True), GOLD)
            y += bh + gap
        return
    bw = W * 0.84 / n; bh = H * 0.36; gap = W * 0.2 / max(1, n - 1) if n > 1 else 0; x = W * 0.05
    gap = (W * 0.9 - n * bw) / max(1, n - 1)
    for i, s in enumerate(items):
        if i >= shown: break
        u = ease((t - i * per) / 0.35); y = H / 2 - bh / 2 + (1 - u) * S(200); c = GOLD if i == shown - 1 else (60, 62, 70)
        d.rounded_rectangle((x, y, x + bw, y + bh), radius=int(S(24)), fill=(24, 25, 30), outline=c, width=int(S(6)))
        fs = fb(S(80)); lines = wrap(s, fs, bw * 0.85)
        while max(fs.getlength(l) for l in lines) > bw * 0.88: fs = fb(fs.size - 4); lines = wrap(s, fs, bw * 0.85)
        for j, ln in enumerate(lines): text_c(d, (x + bw / 2, y + bh / 2 + (j - (len(lines) - 1) / 2) * fs.size), ln, fs, CREAM)
        if i < n - 1 and i < shown - 1: text_c(d, (x + bw + gap / 2, H / 2), "→", fi(S(64), True), GOLD)
        x += bw + gap


NI = {2010: 72, 2011: 76, 2012: 108, 2013: 177, 2014: 225, 2015: 317, 2016: 263, 2017: 416, 2018: 156, 2019: 335, 2020: -429, 2021: -473, 2022: -554, 2023: -447}


def sc_bars(img, t, dur, y0, y1):
    d = ImageDraw.Draw(img); vert = H > W
    yrs = [y for y in range(2010, 2024)]; n = len(yrs)
    L, R = W * (0.08 if vert else 0.1), W * (0.92 if vert else 0.9); top, bot = H * (0.25 if vert else 0.2), H * (0.75 if vert else 0.82)
    vmax, vmin = 450, -600; zy = top + (bot - top) * vmax / (vmax - vmin); sc = (bot - top) / (vmax - vmin)
    d.line((L, zy, R, zy), fill=GREY, width=2)
    text_c(d, (W / 2, top - S(70)), "SPIRIT AIRLINES · NET INCOME ($ MILLIONS)", fi(S(36 if not vert else 34), True), CREAM)
    bw = (R - L) / n * 0.7
    for i, y in enumerate(yrs):
        x = L + (R - L) * (i + 0.5) / n
        if y > y1: d.text((x, zy + S(20)), str(y)[2:], font=fi(S(26)), fill=(60, 62, 68), anchor="mt"); continue
        v = NI[y]; grow = 1.0 if y < y1 else ease(t / 0.9)
        h = v * sc * grow; c = GOLD if v > 0 else RED
        if y < y1 and y1 != y: c = mix(c, BG, 0.35)
        d.rectangle((x - bw / 2, min(zy, zy - h), x + bw / 2, max(zy, zy - h)), fill=c)
        d.text((x, (zy + S(20)) if v > 0 else (zy - S(50))), "'" + str(y)[2:], font=fi(S(26)), fill=CREAM, anchor="mt")
        if y == y1:
            s = f"{'+' if v > 0 else '-'}${abs(int(v * grow))}M"
            text_c(d, (x, zy - h - (S(50) if v > 0 else -S(50))), s, fb(S(70)), c)


def sc_stock(img, t, dur, pct):
    d = ImageDraw.Draw(img); L, R = W * 0.1, W * 0.9; top, bot = H * 0.25, H * 0.78
    rng = np.random.default_rng(3 if pct == -47 else 7); n = 60
    if pct == -47:
        v = list(1 + np.cumsum(rng.normal(0, 0.01, n - 6))) ; last = v[-1]; v += [last * 0.53] * 6
    else:
        v = list(np.exp(np.linspace(0, math.log(0.03), n)) * (1 + rng.normal(0, 0.06, n)))
    v = np.array(v); v = (v - v.min()) / (v.max() - v.min() + 1e-9)
    k = int(n * ease(t / 1.6)); pts = [(L + (R - L) * i / (n - 1), bot - (bot - top) * v[i]) for i in range(max(2, k))]
    d.line(pts, fill=RED if k > n * 0.8 else CREAM, width=int(S(8)), joint="curve")
    lab = "SPIRIT STOCK · JAN 16, 2024" if pct == -47 else "SPIRIT STOCK · LATE 2018 → NOV 2024"
    text_c(d, (W / 2, top - S(80)), lab, fi(S(38), True), CREAM)
    if t > 1.4:
        u = eob((t - 1.4) / 0.4); text_c(d, (W * 0.4, H * 0.6), f"{pct}%", fb(S(260 * u + 1)), RED, stroke=int(S(6)), sfill=BG)


def plane_draw(col, w):
    h = w * 0.36; im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fy, fh = h * 0.55, h * 0.2
    d.rounded_rectangle((w * 0.04, fy, w * 0.92, fy + fh), radius=int(fh / 2), fill=col)
    d.polygon([(w * 0.92, fy + fh * 0.1), (w * 1.0, fy + fh * 0.45), (w * 0.92, fy + fh)], fill=col)
    d.polygon([(w * 0.04, fy + fh * 0.2), (w * 0.0, fy - h * 0.0), (w * 0.08, fy - h * 0.45), (w * 0.2, fy)], fill=col)
    d.polygon([(w * 0.42, fy + fh * 0.6), (w * 0.62, fy + fh * 0.6), (w * 0.42, fy + fh * 2.4), (w * 0.36, fy + fh * 2.4)], fill=mix(col, (0, 0, 0), 0.2))
    d.rounded_rectangle((w * 0.46, fy + fh * 1.0, w * 0.6, fy + fh * 1.55), radius=int(fh * 0.25), fill=mix(col, (0, 0, 0), 0.35))
    for k in range(14): x = w * (0.2 + k * 0.045); d.ellipse((x, fy + fh * 0.3, x + w * 0.012, fy + fh * 0.55), fill=(30, 30, 36))
    d.polygon([(w * 0.86, fy + fh * 0.2), (w * 0.9, fy + fh * 0.2), (w * 0.93, fy + fh * 0.45), (w * 0.88, fy + fh * 0.45)], fill=(30, 30, 36))
    return im


@functools.lru_cache(8)
def _plane_icon(col, w): return plane_draw(col, w)


def sc_plane(img, t, dur, mode, label):
    d = ImageDraw.Draw(img); cr = ""
    if mode in ("fly", "land"):
        cr = kb(img, "p2" if mode == "fly" else "p3", t, dur, "night", 1.0, 1.15, (0.45, 0.55), (0.5, 0.5)); darken(img, 150)
    elif mode == "dark":
        cr = kb(img, "p4", t, dur, "dead", 1.05, 1.15); darken(img, 190)
    elif mode == "repaint":
        u = ease((t - dur * 0.25) / (dur * 0.5)); pw = W * (0.7 if W > H else 0.95)
        p = plane_draw(mix(YEL, JBLUE, u), pw); img.paste(p, (int(W / 2 - pw / 2), int(H * 0.5 - p.height / 2)), p)
    if label:
        img.paste(Image.new("RGB", (W, int(H * 0.4)), (0, 0, 0)), (0, int(H * 0.6)), _band())
        f = fit_font(label, W * 0.9, int(S(110))); a = ease((t - 0.3) / 0.6)
        text_c(d, (W / 2, H * (0.82 if W > H else 0.72)), label, f, mix((0, 0, 0), GOLD if mode != "dark" else CREAM, a), stroke=int(S(5)), sfill=(0, 0, 0))
    return cr


@functools.lru_cache(2)
def _band():
    h = int(H * 0.4); a = np.linspace(0, 235, h).astype(np.uint8)[:, None].repeat(W, 1); return Image.fromarray(a, "L")


def sc_photo(img, t, dur, key):
    cr = kb(img, key, t, dur, "color", 1.0, 1.12, (0.4, 0.6), (0.5, 0.5)); darken(img, 90); return cr


def sc_fleet(img, t, dur, n, k):
    d = ImageDraw.Draw(img); cols = 20 if W > H else 10; rows = math.ceil(n / cols)
    L, R = W * 0.06, W * 0.94; top = H * (0.22 if W > H else 0.2); cw = (R - L) / cols; chh = cw * 0.45
    ic = _plane_icon(YEL, int(cw * 0.9)); icr = _plane_icon((200, 60, 55), int(cw * 0.9)); icg = _plane_icon((90, 90, 96), int(cw * 0.9))
    shown = int(n * ease(t / 1.2)); bad = int(k * ease((t - 1.4) / 1.4))
    order = list(range(n)); rng = np.random.default_rng(5); badset = set(rng.permutation(n)[:k]) if k < n else set(order)
    ranked = [i for i in order if i in badset]; badnow = set(ranked[:bad])
    for i in range(shown):
        x = L + (i % cols) * cw; y = top + (i // cols) * chh
        im = (icg if k == n else icr) if i in badnow else ic
        img.paste(im, (int(x), int(y)), im)
    lab = f"~{n} PLANES" if k < n else f"{n} JETS · FOR SALE"
    text_c(d, (W / 2, top - S(70)), lab, fi(S(44), True), CREAM)
    if bad > 0 and k < n: text_c(d, (W / 2, top + rows * chh + S(90)), f"~{bad} GROUNDED", fb(S(150)), RED)
    if k == n and bad > 0: text_c(d, (W / 2, top + rows * chh + S(90)), "LIQUIDATION", fb(S(150)), RED)


def sc_quote(img, t, dur, text, who):
    d = ImageDraw.Draw(img); text_c(d, (W * 0.12, H * 0.25), "“", fb(S(400)), GOLD)
    fs = fi(S(64 if W > H else 58), True); n = int(len(text) * ease(t / max(1, dur * 0.55)))
    lines = wrap(text, fs, W * 0.76); shown = text[:n]; out = []; acc = 0
    for ln in lines:
        take = max(0, min(len(ln), n - acc)); out.append(ln[:take]); acc += len(ln) + 1
    y0 = H / 2 - len(lines) * S(85) / 2
    for i, ln in enumerate(out): d.text((W * 0.14, y0 + i * S(85)), ln, font=fs, fill=CREAM)
    if t > 0.6: d.text((W * 0.14, y0 + len(lines) * S(85) + S(40)), "— " + who, font=fi(S(36)), fill=GOLD)


def sc_chap(img, t, dur, n, title):
    d = ImageDraw.Draw(img); u = ease(t / 0.6)
    text_c(d, (W / 2, H * 0.4), f"CHAPTER {n}", fi(S(44), True), mix(BG, GOLD, u))
    f = fit_font(title, W * 0.9, int(S(240))); text_c(d, (W / 2, H * 0.55), title, f, mix(BG, CREAM, ease((t - 0.2) / 0.6)))
    lw = W * 0.3 * u; d.rectangle((W / 2 - lw, H * 0.66, W / 2 + lw, H * 0.66 + S(6)), fill=GOLD)


def emblem(s):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); u = s / 100
    d.polygon([(14 * u, 30 * u), (50 * u, 10 * u), (86 * u, 30 * u)], fill=GOLD); d.polygon([(24 * u, 27 * u), (50 * u, 16 * u), (76 * u, 27 * u)], fill=BG)
    d.rectangle([12 * u, 31 * u, 88 * u, 36 * u], fill=GOLD); base = 86 * u
    for x, tp in zip([20, 36, 52, 68], [52, 44, 40, 58]): d.rectangle([x * u, tp * u, (x + 11) * u, base], fill=GOLD)
    d.rectangle([12 * u, base, 88 * u, base + 5 * u], fill=GOLD)
    pts = [(14 * u, 72 * u), (34 * u, 60 * u), (50 * u, 48 * u), (62 * u, 42 * u), (76 * u, 70 * u), (88 * u, 80 * u)]
    d.line(pts[:4], fill=CREAM, width=max(2, int(3.2 * u))); d.line(pts[3:], fill=RED, width=max(2, int(3.2 * u)))
    return im


MUSIC_CREDIT = "Music: Kevin MacLeod (incompetech.com) · CC BY 4.0"


def sc_end(img, t, dur, music_titles=""):
    d = ImageDraw.Draw(img); e = emblem(int(S(300))); a = ease(t / 0.6)
    img.paste(e, (int(W / 2 - e.width / 2), int(H * 0.16)), e)
    text_c(d, (W / 2, H * 0.53), "EMPIRE MATH", fb(S(170)), mix(BG, CREAM, a))
    text_c(d, (W / 2, H * 0.65), END_Q, fi(S(46)), mix(BG, GOLD, ease((t - 0.5) / 0.6)))
    d.text((W / 2, H * 0.9), MUSIC_CREDIT + ((" — " + music_titles) if music_titles else ""), font=fi(S(24)), fill=GREY, anchor="mm")
    d.text((W / 2, H * 0.94), "Photos: Wikimedia Commons (CC BY / CC BY-SA, authors credited on screen) · Sources in the description", font=fi(S(22)), fill=GREY, anchor="mm")


def render_scene(img, spec, t, dur, extra=None):
    k = spec[0]; p = spec[1:]
    if k == "big": return sc_big(img, t, dur, *p)
    if k == "count": return sc_count(img, t, dur, *p)
    if k == "vs": return sc_vs(img, t, dur, *p)
    if k == "tl": return sc_tl(img, t, dur, *p)
    if k == "receipt": return sc_receipt(img, t, dur)
    if k == "chain": return sc_chain(img, t, dur, *p)
    if k == "bars": return sc_bars(img, t, dur, *p)
    if k == "stock": return sc_stock(img, t, dur, *p)
    if k == "plane": return sc_plane(img, t, dur, *p)
    if k == "photo": return sc_photo(img, t, dur, *p)
    if k == "fleet": return sc_fleet(img, t, dur, *p)
    if k == "quote": return sc_quote(img, t, dur, *p)
    if k == "chap": return sc_chap(img, t, dur, *p)
    if k == "end": return sc_end(img, t, dur, extra or "")
    raise ValueError(k)


PHOTO_BG = {"big": None}


def frame(spec, t, dur, T, chap_label="", bgphoto=None, extra=None):
    if bgphoto and spec[0] in ("big", "count", "chain", "quote"):
        img = Image.new("RGB", (W, H)); kb(img, bgphoto, T % 30, 30, "blur"); cr0 = credit(bgphoto)
    else:
        img = bg(T, 1 if spec[0] == "chap" else 0); cr0 = ""
    cr = render_scene(img, spec, t, dur, extra) or cr0
    d = ImageDraw.Draw(img)
    if spec[0] not in ("chap", "end"):
        if W > H:
            hc = (150, 110, 30) if globals().get("ON_PAPER") else GOLD; gc = (120, 110, 100) if globals().get("ON_PAPER") else GREY
            d.text((S(40), S(36)), "EMPIRE MATH", font=fb(S(40)), fill=hc)
            if chap_label: d.text((S(40) + fb(S(40)).getlength("EMPIRE MATH  "), S(36)), chap_label, font=fb(S(40)), fill=gc)
    if cr: d.text((W - S(24), H - S(18)), cr, font=fi(S(20)), fill=(200, 200, 200), anchor="rd")
    # fade de entrada curto (corte com respiro)
    if t < 0.12 and T > 0.5: img = Image.blend(Image.new("RGB", (W, H), PAPER_BG if globals().get("ON_PAPER") else BG), img, t / 0.12)
    return img


def hook0(img, h):
    """texto do gancho já no frame 0 (título gigante + faixa)"""
    d = ImageDraw.Draw(img); big = fb(S(250) if W > H else S(260)); sub = fb(S(88) if W > H else S(100))
    x = W * 0.035 if W > H else W / 2; an = "lm" if W > H else "mm"; y = H * 0.40 if W > H else H * 0.2
    d.text((x, y), h[0], font=big, fill=GOLD2, anchor=an, stroke_width=int(S(8)), stroke_fill=(0, 0, 0))
    if len(h) > 1:
        tw = sub.getlength(h[1]); bx = x if W > H else x - tw / 2 - S(20)
        d.rectangle((bx - S(10), y + S(140) - S(52), bx + tw + S(30), y + S(140) + S(52)), fill=RED)
        d.text((bx + S(10), y + S(140)), h[1], font=sub, fill=CREAM, anchor="lm")
    return img


# =================== cenas genéricas (adicionadas em 08/12/2026, ep. 2 Gift Cards) ===================
EMER = (46, 196, 140)
COLS = {"gold": GOLD, "red": RED, "emer": EMER, "cream": CREAM, "grey": GREY}
END_Q = "Which company should we break down next?"


def _card_img(w, col, label, val, stamp_u=0, stamp="", sub_top="GIFT CARD"):
    h = int(w / 1.586); im = Image.new("RGBA", (int(w) + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # sombra
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((24, 28, w + 24, h + 28), radius=int(w * 0.06), fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    g = np.linspace(0, 1, int(w))[None, :, None]; c0 = np.array(col); c1 = np.array(mix(col, (0, 0, 0), 0.55))
    grad = (c0 * (1 - g) + c1 * g).repeat(h, 0).astype(np.uint8)
    gi = Image.fromarray(grad, "RGB"); m = Image.new("L", (int(w), h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=int(w * 0.06), fill=255)
    im.paste(gi, (10, 10), m); d = ImageDraw.Draw(im)
    # faixas decorativas
    for k in range(3): d.line((10 + w * (0.55 + k * 0.08), 10, 10 + w * (0.95 + k * 0.08), 10 + h), fill=(*mix(col, (255, 255, 255), 0.12), 255), width=int(w * 0.02))
    im2 = Image.new("RGBA", im.size, (0, 0, 0, 0)); im2.paste(im, (0, 0), Image.composite(im.split()[3], Image.new("L", im.size, 0), Image.new("L", im.size, 255)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((10 + w * 0.08, 10 + h * 0.30, 10 + w * 0.22, 10 + h * 0.50), radius=int(w * 0.015), fill=GOLD)
    d.text((10 + w * 0.08, 10 + h * 0.08), sub_top, font=fb(w * 0.09), fill=(255, 255, 255))
    if label: d.text((10 + w * 0.08, 10 + h * 0.62), label, font=fi(w * 0.035, True), fill=(235, 245, 240))
    if val: d.text((10 + w * 0.08, 10 + h * 0.70), val, font=fb(w * 0.18), fill=(255, 255, 255))
    if stamp and stamp_u > 0:
        st = Image.new("RGBA", (int(w * 0.9), int(w * 0.22)), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rectangle((4, 4, st.width - 4, st.height - 4), outline=RED, width=int(w * 0.014))
        sd.text((st.width / 2, st.height / 2), stamp, font=fit_font(stamp, st.width * 0.86, int(w * 0.16)), fill=RED, anchor="mm")
        z = 1 + 1.2 * (1 - eob(stamp_u)); st = st.resize((max(1, int(st.width * z)), max(1, int(st.height * z)))).rotate(14, expand=True)
        im.alpha_composite(st, (int(im.width / 2 - st.width / 2), int(im.height / 2 - st.height / 2)))
    return im


def sc_gcard(img, t, dur, label, a, b, sub, stamp=""):
    d = ImageDraw.Draw(img); vert = H > W; w = W * (0.82 if vert else 0.5)
    u = ease(t / min(1.8, dur * 0.6)); v = lerp(a, b, u)
    val = f"${v:,.2f}" if (b != int(b) or a != int(a)) else f"${v:,.0f}"
    su = (t - dur * 0.45) / 0.35 if stamp else 0
    cimg = _card_img(w, EMER, label, val, su, stamp)
    yb = math.sin(t * 1.6) * S(8); y = H * (0.42 if vert else 0.44) - cimg.height / 2 + yb + (1 - ease(t / 0.5)) * S(160)
    img.paste(cimg, (int(W / 2 - cimg.width / 2), int(y)), cimg)
    if sub:
        n = int(len(sub) * ease((t - 0.4) / 0.9)); fs = fi(S(46))
        for i, ln in enumerate(wrap(sub[:n], fs, W * 0.85)): text_c(d, (W / 2, y + cimg.height + S(60) + i * S(60)), ln, fs, CREAM)


def _person(d, x, y, s, col):
    d.ellipse((x - s * 0.22, y - s * 0.5, x + s * 0.22, y - s * 0.06), fill=col)
    d.rounded_rectangle((x - s * 0.36, y, x + s * 0.36, y + s * 0.55), radius=int(s * 0.2), fill=col)


def sc_people(img, t, dur, k, label, sub):
    d = ImageDraw.Draw(img); vert = H > W; cols = 10; rows = 10
    size = (W * 0.066) if vert else (H * 0.058); gx = size * 1.05; gy = size * 1.12
    x0 = W / 2 - gx * (cols - 1) / 2 - (0 if vert else W * 0.16); y0 = H * (0.25 if vert else 0.2)
    shown = int(100 * ease(t / 0.9)); on = int(k * ease((t - 0.8) / 1.2))
    for i in range(shown):
        r, c = divmod(i, cols); col = EMER if i < on else (58, 60, 68)
        _person(d, x0 + c * gx, y0 + r * gy + size * 0.5, size, col)
    text_c(d, (W / 2, H * (0.19 if vert else 0.11)), label, fit_font(label, W * 0.9, int(S(56)), lambda s: fi(s, True)), CREAM)
    big = f"{on}%"; fbg = fb(S(330))
    if vert: text_c(d, (W / 2, y0 + rows * gy + S(170)), big, fbg, EMER)
    else:
        text_c(d, (W * 0.8, H * 0.47), big, fbg, EMER)
        if sub: text_c(d, (W * 0.8, H * 0.66), sub, fit_font(sub, W * 0.3, int(S(44)), lambda s: fi(s)), CREAM)


def sc_bars2(img, t, dur, title, items, unit, hi):
    d = ImageDraw.Draw(img); vert = H > W; n = len(items)
    L, R = W * (0.08 if vert else 0.16), W * (0.92 if vert else 0.84); top, bot = H * (0.3 if vert else 0.24), H * (0.72 if vert else 0.8)
    vmax = max(v for _, v in items) * 1.15
    text_c(d, (W / 2, top - S(90)), title, fit_font(title, W * 0.9, int(S(44)), lambda s: fi(s, True)), CREAM)
    d.line((L, bot, R, bot), fill=GREY, width=2); bw = (R - L) / n * 0.62; per = max(0.35, (dur * 0.7) / n)
    for i, (lab, v) in enumerate(items):
        u = ease((t - i * per) / 0.6)
        if u <= 0: continue
        x = L + (R - L) * (i + 0.5) / n; h = (bot - top) * v / vmax * u
        c = GOLD if i == hi else mix(EMER, BG, 0.25)
        d.rectangle((x - bw / 2, bot - h, x + bw / 2, bot), fill=c)
        s = unit.replace("#", f"{v * u:,.1f}" if float(v) != int(v) else f"{v * u:,.0f}")
        text_c(d, (x, bot - h - S(50)), s, fb(S(80 if i == hi else 64)), c if i == hi else CREAM)
        text_c(d, (x, bot + S(45)), lab, fi(S(38), True), CREAM)


def sc_receipt2(img, t, dur, title, items, footer):
    d = ImageDraw.Draw(img); n = len(items)
    pw = S(900) if W > H else W * 0.86; ph = S(250) + n * S(115) + S(150)
    x0 = W / 2 - pw / 2; y0 = H / 2 - ph / 2 + (1 - ease(t / 0.5)) * H * 0.6
    d.rectangle((x0, y0, x0 + pw, y0 + ph), fill=(240, 236, 226))
    for k in range(0, int(pw), int(S(40))): d.polygon([(x0 + k, y0 + ph), (x0 + k + S(20), y0 + ph + S(20)), (x0 + k + S(40), y0 + ph)], fill=(240, 236, 226))
    text_c(d, (W / 2, y0 + S(80)), title, fit_font(title, pw * 0.9, int(S(84))), BG); d.line((x0 + S(40), y0 + S(150), x0 + pw - S(40), y0 + S(150)), fill=GREY, width=2)
    per = max(0.5, (dur - 1.6) / n)
    for i, (lab, val) in enumerate(items):
        yy = y0 + S(220) + i * S(115); d.text((x0 + S(50), yy), lab, font=fit_font(lab, pw * 0.58, int(S(48)), lambda s: fi(s, True)), fill=BG, anchor="lm")
        if t > 0.6 + i * per:
            u = eob((t - 0.6 - i * per) / 0.3); c = RED if val.startswith("-") else (20, 120, 80)
            text_c(d, (x0 + pw - S(50), yy), val, fb(S(80 * (2 - u))), c, "rm")
    if t > 0.6 + n * per:
        d.line((x0 + S(40), y0 + ph - S(120), x0 + pw - S(40), y0 + ph - S(120)), fill=GREY, width=2)
        text_c(d, (W / 2, y0 + ph - S(65)), footer, fit_font(footer, pw * 0.9, int(S(40)), lambda s: fi(s, True)), BG)


def sc_ledger(img, t, dur, ll, rl, total, moved, sub):
    d = ImageDraw.Draw(img); vert = H > W
    u = ease((t - 0.8) / max(0.8, dur * 0.45)) if moved else 0
    lv, rv = total - moved * u, moved * u
    bw, bh = (W * 0.8, H * 0.2) if vert else (W * 0.34, H * 0.46)
    if vert: bl = (W * .1, H * .14, W * .9, H * .33); br = (W * .1, H * .46, W * .9, H * .65)
    else: bl = (W * .1, H * .22, W * .44, H * .72); br = (W * .56, H * .22, W * .9, H * .72)
    for box, lab, val, col in ((bl, ll, lv, RED), (br, rl, rv, EMER)):
        d.rounded_rectangle(box, radius=int(S(26)), fill=(24, 25, 30), outline=col, width=int(S(6)))
        text_c(d, ((box[0] + box[2]) / 2, box[1] + (box[3] - box[1]) * 0.25), lab, fit_font(lab, (box[2] - box[0]) * 0.85, int(S(86))), CREAM)
        text_c(d, ((box[0] + box[2]) / 2, box[1] + (box[3] - box[1]) * 0.64), f"${val:,.0f}", fb(S(170)), col)
    if moved and 0 < u < 1:  # moeda viajando
        if vert: cx, cy = W / 2, lerp(bl[3], br[1], u)
        else: cx, cy = lerp(bl[2], br[0], u), H * 0.47 - math.sin(u * math.pi) * S(120)
        r = S(40); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD); text_c(d, (cx, cy), "$", fb(S(60)), BG)
    if sub: text_c(d, (W / 2, H * (0.72 if vert else 0.84)), sub, fit_font(sub, W * 0.9, int(S(46)), lambda s: fi(s)), GOLD)


def sc_dollar(img, t, dur, title, parts):
    d = ImageDraw.Draw(img); vert = H > W; L, R = W * 0.08, W * 0.92; y0, y1 = H * 0.42, H * (0.52 if vert else 0.58)
    text_c(d, (W / 2, H * (0.3 if vert else 0.25)), title, fit_font(title, W * 0.9, int(S(50)), lambda s: fi(s, True)), CREAM)
    u = ease(t / 1.2); x = L; tot = sum(p[1] for p in parts)
    for i, (lab, cents, cn) in enumerate(parts):
        w = (R - L) * cents / tot; col = COLS[cn]
        x1 = min(x + w, L + (R - L) * u)
        if x1 > x: d.rectangle((x, y0, x1, y1), fill=col)
        if u > 0.95:
            lv = f"{cents:g} CENTS"
            if i == 0: text_c(d, (x + S(20), y1 + S(70)), lab + " · " + lv, fi(S(42), True), col, "lm")
            else:
                pu = eob((t - 1.3) / 0.4); text_c(d, (R, y0 - S(70) * pu), lab + " · " + lv, fit_font(lab + " · " + lv, W * 0.8, int(S(64 * max(0.3, pu))), lambda s: fb(s)), col, "rm")
                if pu > 0.5: d.line((x + w / 2, y0 - S(8), x + w / 2, y0 - S(40) * pu), fill=col, width=int(S(4)))
        x += w


EXT = {"gcard": sc_gcard, "people": sc_people, "bars2": sc_bars2, "receipt2": sc_receipt2, "ledger": sc_ledger, "dollar": sc_dollar}
_render_scene_old = render_scene


def render_scene(img, spec, t, dur, extra=None):
    if spec[0] in EXT: return EXT[spec[0]](img, t, dur, *spec[1:])
    return _render_scene_old(img, spec, t, dur, extra)




# ---- v3 (10/12/2026): números editoriais (papel, marca-texto, anotações à mão) — gfx3.py
PAPER_BG = (238, 231, 216); ON_PAPER = False; PAPER_SCENES = set()
import gfx3 as _G3
_G3.install()
