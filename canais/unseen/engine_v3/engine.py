"""THE UNSEEN STORY — engine v2 (estilo 'case file' cinematográfico, 03/12/2026).
Uso: python3 engine.py build            -> timeline.json (tempos das frases e palavras)
     python3 engine.py prev t1 t2 ...    -> sheet.jpg
     python3 engine.py part k K          -> parts/pK.mp4
"""
import sys, os, json, math, re, functools, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BASE)
W, H, FPS = int(os.environ.get("W", 1920)), int(os.environ.get("H", 1080)), 25
VERT = H > W
SC = min(W, H) / 1080  # escala de fontes
INK = (8, 8, 10); BONE = (238, 228, 208); RED = (214, 32, 40); AMB = (255, 196, 70); GREEN = (90, 255, 150)
FD = "/home/claude/videos-sylence/assets/fonts/"
IMG = BASE + "/img/"
CRED = json.loads(open(IMG + "creditos.json").read().replace("Unknown authorUnknown author", "Unknown author").replace('"? /', '"Unknown author /'))
import importlib
CFG = getattr(importlib.import_module(os.environ.get("SCR", "script")), "CFG", {})


@functools.lru_cache(64)
def F(name, size):
    p = {"anton": FD + "Anton-Regular.ttf", "bebas": FD + "BebasNeue-Regular.ttf", "black": "/usr/share/fonts/opentype/inter/Inter-Black.otf",
         "bold": "/usr/share/fonts/opentype/inter/Inter-Bold.otf", "mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
         "semi": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", "caveat": FD + "Caveat-Bold.ttf"}[name]
    return ImageFont.truetype(p, int(size))


def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def eout(u): u = max(0.0, min(1.0, u)); return 1 - (1 - u) ** 3
def back(u):
    u = max(0.0, min(1.0, u)); c = 1.9; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2


@functools.lru_cache(256)
def text_el(s, fname, size, col, stroke=0, scol=INK, track=0):
    f = F(fname, size)
    if track:
        ws = [f.getlength(ch) + track for ch in s]; w = int(sum(ws) - track + 2 * stroke + 10)
    else: w = int(f.getlength(s) + 2 * stroke + 10)
    asc, desc = f.getmetrics(); h = asc + desc + 2 * stroke + 10
    im = Image.new("RGBA", (max(w, 2), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if track:
        x = stroke + 5
        for ch, cw in zip(s, ws): d.text((x, stroke + 5), ch, font=f, fill=col, stroke_width=stroke, stroke_fill=scol); x += cw
    else: d.text((stroke + 5, stroke + 5), s, font=f, fill=col, stroke_width=stroke, stroke_fill=scol)
    return im


def paste(img, el, x, y, alpha=1.0, scale=1.0, rot=0, center=True):
    if alpha <= 0.01 or scale <= 0.01: return
    e = el
    if scale != 1.0: e = e.resize((max(1, int(e.width * scale)), max(1, int(e.height * scale))), Image.BILINEAR)
    if rot: e = e.rotate(rot, expand=True, resample=Image.BILINEAR)
    if alpha < 1: a = e.getchannel("A").point(lambda v: int(v * alpha)); e = e.copy(); e.putalpha(a)
    px, py = (int(x - e.width / 2), int(y - e.height / 2)) if center else (int(x), int(y))
    img.alpha_composite(e, (max(0, px), max(0, py)), (max(0, -px), max(0, -py)))


# ---------------- imagens ----------------
@functools.lru_cache(48)
def photo(key, mode="color"):
    p = next(IMG + f for f in os.listdir(IMG) if f.rsplit(".", 1)[0] == key)
    im = Image.open(p).convert("RGB")
    if VERT and key in CFG.get("vcrop", {}):  # recorte vertical seguro: (centro x, proporção) com o assunto inteiro
        cx, ar = CFG["vcrop"][key]; cw = min(im.width, int(im.height * ar)); x0 = int(min(max(0, cx * im.width - cw / 2), im.width - cw)); im = im.crop((x0, 0, x0 + cw, im.height))
    if key == "full": im = im.rotate(90, expand=True)  # o sudário deitado (horizontal)
    if key in ("face", "facepn"):
        hw = im.width // 2; im = im.crop((0, 0, hw - 8, im.height)) if mode == "pos" else im.crop((hw + 30, 0, im.width, im.height))
        mode = "color"
    if mode == "sepia": g = ImageOps.grayscale(im); im = ImageOps.colorize(g, (24, 16, 10), (240, 220, 180))
    elif mode == "gray": im = ImageOps.grayscale(im).convert("RGB")
    elif mode == "fire":
        g = ImageOps.grayscale(im); im = ImageOps.colorize(g, (20, 4, 0), (255, 170, 60))
    elif mode == "red": g = ImageOps.grayscale(im); im = ImageOps.colorize(g, (10, 0, 0), (255, 120, 110))
    elif mode == "night": g = ImageOps.grayscale(im); im = ImageEnhance.Brightness(ImageOps.colorize(g, (2, 4, 14), (120, 150, 200))).enhance(0.62)
    else: im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.08)
    return im


def cover(im, z=1.0, fx=0.5, fy=0.5, w=None, h=None):
    w = w or W; h = h or H; r = w / h; iw, ih = im.size
    if iw / ih > r: ch = ih / z; cw = ch * r
    else: cw = iw / z; ch = cw / r
    x0 = (iw - cw) * fx; y0 = (ih - ch) * fy
    return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((w, h), Image.BILINEAR)


@functools.lru_cache(32)
def blurbg(key, mode="color"):
    im = cover(photo(key, mode), 1.1).filter(ImageFilter.GaussianBlur(30)).convert("RGBA")
    return Image.blend(im, Image.new("RGBA", (W, H), (0, 0, 0, 255)), 0.55)


@functools.lru_cache(8)
def vig(a):
    v = Image.new("L", (W // 4, H // 4), 0); d = ImageDraw.Draw(v)
    d.ellipse((-W * .06, -H * .1, W * .31, H * .35), fill=255); v = v.filter(ImageFilter.GaussianBlur(min(W, H) // 16)).resize((W, H))
    m = Image.new("RGBA", (W, H), (0, 0, 0, a)); m.putalpha(ImageOps.invert(v).point(lambda x: int(x * a / 255))); return m


@functools.lru_cache(6)
def grain(k):
    rng = np.random.default_rng(k); a = rng.integers(0, 22, (H // 3, W // 3), dtype=np.uint8)
    g = Image.fromarray(a, "L").resize((W, H)); m = Image.new("RGBA", (W, H), (255, 240, 220, 0)); m.putalpha(g); return m


def credit(key):
    S.cred = CRED.get(key, {}).get("credit")


def kb(img, key, t, dur, mode="color", z=(1.04, 1.14), f0=(.5, .5), f1=(.5, .42), dim=90):
    im = photo(key, mode); ar = im.width / im.height
    u = min(1, t / max(dur, .1)); zz = z[0] + (z[1] - z[0]) * ease(u)
    if key in CFG.get('card', ()) or (not VERT and ar < 1.3) or (VERT and ar > 0.8):  # cartão no centro com fundo desfocado
        img.alpha_composite(blurbg(key, mode))
        if VERT: cw = int(W * 0.92); chh = int(cw / ar)
        else: chh = int(H * 0.84); cw = int(chh * ar)
        card = im.resize((int(cw * zz / 1.04), int(chh * zz / 1.04)), Image.BILINEAR).convert("RGBA")
        sh = Image.new("RGBA", (card.width + 80, card.height + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((40, 50, card.width + 40, card.height + 50), fill=(0, 0, 0, 200))
        sh = sh.filter(ImageFilter.GaussianBlur(18)); paste(img, sh, W / 2, H / 2 + 6); paste(img, card, W / 2, H / 2)
    else:
        fy = CFG.get('focus', {}).get(key)
        if fy is not None: f0 = (f0[0], fy); f1 = (f1[0], fy)
        fr = cover(im, zz, f0[0] + (f1[0] - f0[0]) * u, f0[1] + (f1[1] - f0[1]) * u)
        img.paste(fr.convert("RGBA"), (0, 0))
    if dim: img.alpha_composite(vig(dim))
    credit(key)


def pan(img, key, t, dur, mode="color", vertical=False):
    im = photo(key, mode); u = ease(t / max(dur, .1))
    if not vertical:
        hh = H; ww = int(im.width * hh / im.height); big = im.resize((ww, hh), Image.BILINEAR)
        x = int((ww - W) * (0.08 + 0.84 * u)) if ww > W else 0; fr = big.crop((x, 0, x + W, H))
    else:
        ww = W; hh = int(im.height * ww / im.width); big = im.resize((ww, hh), Image.BILINEAR)
        y = int((hh - H) * (0.1 + 0.8 * u)) if hh > H else 0; fr = big.crop((0, y, W, y + H))
    img.paste(fr.convert("RGBA"), (0, 0)); img.alpha_composite(vig(110)); credit(key)


def flash(img, t, t0, dur=0.18, col=(255, 255, 255), a=200):
    if t0 <= t < t0 + dur: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / dur)),)))


def glitch(img, amt):
    if amt <= 0: return img
    a = np.array(img); rng = np.random.default_rng(int(amt * 1000) % 97)
    for _ in range(int(6 * amt) + 2):
        y = rng.integers(0, H - 40); hh = rng.integers(8, 60); dx = int(rng.integers(-60, 60) * amt)
        a[y:y + hh] = np.roll(a[y:y + hh], dx, axis=1)
    sh = int(14 * amt); a[..., 0] = np.roll(a[..., 0], sh, axis=1); a[..., 2] = np.roll(a[..., 2], -sh, axis=1)
    return Image.fromarray(a, "RGBA")


def redbar(img, x, y, w, h, u):
    if u <= 0: return
    ImageDraw.Draw(img).rectangle((x, y, x + w * ease(u), y + h), fill=RED)


@functools.lru_cache(4)
def darkbg(kind):
    if kind == "red":
        a = np.linspace(0, 1, H)[:, None, None]; arr = (np.array((70, 6, 10)) * (1 - a) + np.array((12, 0, 2)) * a).repeat(W, 1)
    else:
        a = np.linspace(0, 1, H)[:, None, None]; arr = (np.array((26, 24, 22)) * (1 - a) + np.array((6, 6, 7)) * a).repeat(W, 1)
    im = Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")
    # textura de linho (trama)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 7): d.line((x, 0, x, H), fill=(255, 255, 255, 6))
    for y in range(0, H, 9): d.line((0, y, W, y), fill=(0, 0, 0, 22))
    return im


# ---------------- cenas ----------------
SCN = {}
def sc(name):
    def deco(f): SCN[name] = f; return f
    return deco


@sc("photo")
def s_photo(img, t, dur, a):
    key = a[0]; m = a[1] if len(a) > 1 else ""
    if key == "full": pan(img, "full", t, dur, "color"); return
    if m == "up": kb(img, key, t, dur, z=(1.05, 1.18), f0=(.5, .65), f1=(.5, .3))
    elif m in ("night", "gray", "sepia"): kb(img, key, t, dur, m, z=(1.04, 1.14))
    else:
        r = (hash(key) % 4)
        f0, f1 = [((.42, .5), (.58, .45)), ((.6, .5), (.4, .5)), ((.5, .6), (.5, .4)), ((.5, .45), (.5, .5))][r]
        kb(img, key, t, dur, z=(1.04, 1.16), f0=f0, f1=f1)


@sc("zoom")
def s_zoom(img, t, dur, a):
    kb(img, a[0], t, dur, z=(1.0, 1.0)); key = a[0]
    im = photo(key); u = eout(t / max(dur, .1)); zz = 1.0 + 1.5 * u; u = 0.6 + 0.4 * u
    fx = float(a[1]) if len(a) > 1 else 0.5; fy = float(a[2]) if len(a) > 2 else 0.42
    iw, ih = im.size; r = W / H
    cw = iw / zz if iw / ih <= r else ih * r / zz; chh = cw / r
    def pos(c, full, win): return min(1, max(0, (c * full - win / 2) / max(1, full - win)))
    fr = cover(im, zz, pos(0.5 + (fx - 0.5) * u, iw, cw), pos(0.5 + (fy - 0.5) * u, ih, chh)); img.paste(fr.convert("RGBA"), (0, 0)); img.alpha_composite(vig(120)); credit(key)


@sc("neg")
def s_neg(img, t, dur, a):
    key = a[0]; tsw = min(1.2, dur * 0.35)
    if t < tsw:
        kb(img, key, t, dur, "pos", z=(1.0, 1.08), f0=(.5, .45), f1=(.5, .4))
    else:
        u = (t - tsw) / max(dur - tsw, .1); kb(img, key, t, dur, "neg", z=(1.12 - 0.05 * u, 1.25), f0=(.5, .42), f1=(.5, .38))
        flash(img, t, tsw, 0.25)
    S.glitch = max(S.glitch, 1 - abs(t - tsw) / 0.12) if abs(t - tsw) < 0.12 else S.glitch
    if len(a) > 1:
        cy = H * (0.3 if VERT else 0.4)
        paste(img, text_el(a[1], "anton", 150 if VERT else 170 * SC, BONE, 8), W / 2, cy, 1, max(0.8, back(t / 0.3)))
        if len(a) > 2:
            e = text_el(a[2], "anton", 110 if VERT else 120 * SC, BONE, 0); bg = Image.new("RGBA", (e.width + 40, e.height), RED + (255,)); bg.alpha_composite(e, (20, 0))
            paste(img, bg, W / 2, cy + (170 if VERT else 170 * SC), 1, 1 + 0.35 * (1 - eout(t / 0.25)), -3)


@sc("fire")
def s_fire(img, t, dur, a):
    key = a[0]
    if key == "full": pan(img, "full", t, dur, "fire")
    else: kb(img, key, t, dur, "fire", z=(1.06, 1.2))
    fl = 0.55 + 0.25 * math.sin(t * 13) + 0.2 * math.sin(t * 29 + 1)
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for k in range(10): d.rectangle((0, H - (k + 1) * H * .06, W, H), fill=(255, 90, 0, int(10 * fl)))
    img.alpha_composite(g)
    rng = random.Random(7); d = ImageDraw.Draw(img)
    for k in range(70):
        x0 = rng.random() * W; sp = 120 + rng.random() * 260; ph = rng.random() * 10
        y = H - ((t * sp + ph * 200) % (H * 1.1)); x = x0 + 30 * math.sin(t * 2 + k)
        r = 2 + rng.random() * 4 * SC; al = int(255 * max(0, min(1, y / H)))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 170 + rng.randint(0, 60), 60, al))
    if len(a) > 1:
        e = text_el(a[1], "anton", 190 * SC if not VERT else 150, BONE, 0); bg = Image.new("RGBA", (e.width + 40, e.height), RED + (255,)); bg.alpha_composite(e, (20, 0))
        paste(img, bg, W / 2, H * 0.4, 1, max(0.85, back(t / 0.3)), -3)


@sc("burn")
def s_burn(img, t, dur, a):
    pan(img, "full", t * 0.25, dur, "color"); u = t / max(dur, .1)
    d = ImageDraw.Draw(img); rng = random.Random(3)
    for line_y in (H * 0.33, H * 0.66):
        for k in range(14):
            tk = 0.1 + k * 0.05
            if u < tk: continue
            x = W * (0.06 + k * 0.067) + rng.random() * 20; r = (18 + rng.random() * 26) * SC * min(1, (u - tk) / 0.1)
            d.ellipse((x - r * 1.6, line_y - r, x + r * 1.6, line_y + r), fill=(40, 16, 6, 230), outline=(255, 120, 30, 200), width=4)
    if VERT: return


@sc("dark")
def s_dark(img, t, dur, a):
    img.alpha_composite(darkbg("red")); u = ease(t / max(dur, .1))
    tw, th = (int(W * .62), int(H * .66)) if not VERT else (int(W * .84), int(H * .5))
    tray = Image.new("RGBA", (tw, th), (30, 4, 6, 255)); d = ImageDraw.Draw(tray); d.rectangle((0, 0, tw - 1, th - 1), outline=(120, 20, 20), width=10)
    neg = cover(photo("face", "neg"), 1.0, .5, .35, tw - 80, th - 80).convert("RGBA")
    neg.putalpha(int(200 * u)); tray.alpha_composite(neg, (40, 40))
    paste(img, tray, W / 2, H / 2 + 20 * math.sin(t * 1.3))
    paste(img, text_el("DARKROOM · 28 MAY 1898", "mono", 34 * SC, (255, 120, 110)), W / 2, H * (0.1 if not VERT else 0.2), 0.9)


@sc("grid")
def s_grid(img, t, dur, a):
    img.alpha_composite(darkbg("dark")); items = [x.split("=") for x in a[0].split(",")]; keys = [x[0] for x in items]; lab = {x[0]: (x[1] if len(x) > 1 else x[0].upper()) for x in items}; n = len(keys)
    cols = 4 if (n == 4 and not VERT) else (3 if (n == 3 and not VERT) else 2); rows = math.ceil(n / cols)
    cw = (W * (0.9 if not VERT else 0.9)) / cols - 24; chh = cw * 1.05
    x0 = W / 2 - (cols * (cw + 24) - 24) / 2; y0 = H / 2 - (rows * (chh + 60)) / 2
    step = (dur * 0.8) / n
    for k, key in enumerate(keys):
        tk = 0.05 + k * step
        if t < tk: continue
        u = back((t - tk) / 0.35); cx = x0 + (k % cols) * (cw + 24) + cw / 2; cy = y0 + (k // cols) * (chh + 60) + chh / 2
        card = cover(photo(key), 1.0, .5, .5, int(cw), int(chh)).convert("RGBA"); ImageDraw.Draw(card).rectangle((0, 0, card.width - 1, card.height - 1), outline=BONE, width=6)
        paste(img, card, cx, cy, 1, 0.4 + 0.6 * u, (k % 2 * 2 - 1) * 2)
        paste(img, text_el(lab[key], "anton", 64 * SC, BONE, 5), cx, cy + chh / 2 + 10, 1, u)
        flash(img, t, tk, 0.1, a=90)
    if any(k in ("maize", "peanut") for k in keys) and "cat" not in keys:
        pass
    S.cred = None


@sc("stamp")
def s_stamp(img, t, dur, a):
    key, txt = a[0], a[1]
    if key == "dark": img.alpha_composite(darkbg("red"))
    else: kb(img, key, t, dur, z=(1.02, 1.1))
    u = (t - 0.6) / 0.25
    if u > 0:
        el = Image.new("RGBA", (int(780 * SC), int(200 * SC)), (0, 0, 0, 0)); d = ImageDraw.Draw(el)
        d.rounded_rectangle((6, 6, el.width - 6, el.height - 6), 18, outline=RED, width=int(14 * SC))
        fs = 120 * SC if len(txt) <= 11 else 120 * SC * 11 / len(txt); d.text((el.width / 2, el.height / 2), txt, font=F("anton", fs), fill=RED, anchor="mm")
        paste(img, el, W / 2, H * (0.5 if not VERT or key == "dark" else 0.65), 0.92, 1 + 1.2 * (1 - eout(u)), -8)
        if u < 1.4: S.shake = max(S.shake, 1 - (u - 1) / 0.4 if u > 1 else 0)


@functools.lru_cache(2)
def paperbg():
    rng = np.random.default_rng(4); a = rng.normal(0, 1, (H // 2, W // 2)); n = Image.fromarray(np.clip(128 + a * 26, 0, 255).astype(np.uint8), "L").resize((W, H)).filter(ImageFilter.GaussianBlur(1.2))
    arr = np.array(n).astype(np.float32)[..., None] - 128; base = np.array((232, 220, 194), np.float32) + arr * 0.35
    yy, xx = np.mgrid[0:H, 0:W]; v = 1 - 0.32 * (((xx / W - .5) * 2) ** 2 + ((yy / H - .5) * 2) ** 2) / 2
    im = Image.fromarray(np.clip(base * v[..., None], 0, 255).astype(np.uint8), "RGB").convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    for y in range(int(H * .08), H, int(64 * SC)): d.line((0, y, W, y), fill=(90, 110, 150, 34), width=2)
    d.line((W * .075, 0, W * .075, H), fill=(200, 60, 60, 80), width=3)
    return im


def handline(d, x0, y0, x1, y1, u, col=RED, w=9, seed=1):
    r = random.Random(seed); n = 26; pts = [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n + math.sin(k * .7 + seed) * 5 + r.uniform(-2, 2)) for k in range(n + 1)]; m = max(1, int(n * u))
    if u > 0.02: d.line(pts[:m + 1], fill=col, width=int(w), joint="curve")


@sc("bigtext")
def s_big(img, t, dur, a):
    """número escrito num caderno de campo: marca-texto, sublinhado à mão e anotação manuscrita (regra do CANAIS.md)."""
    img.paste(paperbg(), (0, 0)); big = a[0]; m = re.match(r"^([$]?)([\d,]+)([%+]?)$", big)
    fs = 380 * SC; full = big; maxw = W * (0.8 if not VERT else 0.8)
    while F("anton", fs).getlength(full) > maxw: fs *= 0.95
    if m:
        num = int(m.group(2).replace(",", "")); v = int(num * eout(t / 0.9)); big = m.group(1) + (f"{v:,}" if "," in m.group(2) else str(v)) + m.group(3)
    x0 = W * 0.12; cy = H * (0.4 if not VERT else 0.34); w = F("anton", fs).getlength(full); d = ImageDraw.Draw(img, "RGBA")
    um = eout((t - 0.5) / 0.5)
    if t > 0.5: o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(o).polygon([(x0 - 24, cy + fs * .06), (x0 - 24 + (w + 60) * um, cy + fs * .01), (x0 - 24 + (w + 60) * um, cy + fs * .42), (x0 - 24, cy + fs * .46)], fill=(255, 214, 40, 175)); img.alpha_composite(o)
    d.text((x0, cy), big, font=F("anton", fs), fill=(24, 20, 20), anchor="lm")
    if t > 0.9: handline(d, x0 - 6, cy + fs * .58, x0 + w * 1.02, cy + fs * .55, eout((t - 0.9) / 0.5), RED, 11 * SC)
    cf = 112 * SC
    for k, ln in enumerate(a[1:]):
        tk = 0.45 + 0.35 * k; f = cf
        while F("caveat", f).getlength(ln) > W * 0.8: f *= 0.95
        n = int(len(ln) * min(1, max(0, (t - tk) / 0.5))); d.text((x0 + 10, cy + fs * .58 + 95 * SC + k * 115 * SC), ln[:n], font=F("caveat", f), fill=RED if k == len(a) - 2 else (40, 40, 60), anchor="lm")
    S.cred = None


@sc("develop")
def s_develop(img, t, dur, a):
    """develop:foto|RÓTULO — bandeja de revelação sob luz vermelha: a foto real aparece no papel e depois enche a tela (motivo recorrente)."""
    key = a[0]; tz = max(1.5, dur * 0.5); im = photo(key); ar = im.width / im.height
    if t >= tz:
        s_photo(img, t - tz, dur - tz, [key]); flash(img, t, tz, 0.3, (255, 60, 50), 210)
        if len(a) > 1: _lab(img, a[1], 1)
        return
    img.alpha_composite(darkbg("red")); tw = int(W * (.66 if not VERT else .94)); th = int(tw / ar) + int(90 * SC)
    if th > H * .78: th = int(H * .78); tw = int((th - 90 * SC) * ar) + int(90 * SC)
    tray = Image.new("RGBA", (tw, th), (34, 5, 7, 255)); d = ImageDraw.Draw(tray); d.rectangle((0, 0, tw - 1, th - 1), outline=(150, 26, 26), width=int(16 * SC))
    pw = tw - int(80 * SC); ph = int(pw / ar); g = ImageOps.colorize(ImageOps.grayscale(im).resize((pw, ph)), (40, 0, 2), (255, 128, 112))
    u = ease((t + .15) / tz); blank = Image.new("RGB", (pw, ph), (255, 128, 112)); arr = np.array(g).astype(np.float32); bl = np.array(blank).astype(np.float32)
    dk = 1 - arr[..., 1:2] / 128.0; al = np.clip(u * 1.9 - (1 - dk) * 0.75, 0, 1); pic = Image.fromarray((bl * (1 - al) + arr * al).astype(np.uint8), "RGB").convert("RGBA")
    rip = np.array(pic); yy = (np.arange(ph) + 5 * np.sin(np.arange(ph) / 23 + t * 4)).astype(int).clip(0, ph - 1); pic = Image.fromarray(rip[yy], "RGBA")
    tray.alpha_composite(pic, ((tw - pw) // 2, (th - ph) // 2)); o = Image.new("RGBA", tray.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(o)
    for q in range(5):
        x = (t * 90 + q * tw / 5) % (tw * 1.2) - tw * .1; dd.line([(x + 40 * math.sin(k * .5 + t * 2 + q), th * k / 14) for k in range(15)], fill=(255, 200, 190, 26), width=int(26 * SC))
    tray.alpha_composite(o.filter(ImageFilter.GaussianBlur(9 * SC)))
    paste(img, tray, W / 2, H * (.5 if not VERT else .44), 1, 1.0 + 0.04 * u, 1.2 * math.sin(t * 1.4)); img.alpha_composite(vig(150))
    if len(a) > 1: _lab(img, a[1], eout(t / .3))
    credit(key)


def _lab(img, s, al):
    fs = 62 * SC if not VERT else 74
    while F("bebas", fs).getlength(s) + 60 > W * .9: fs *= .95
    e = text_el(s, "bebas", fs, BONE, 0, track=3); bg = Image.new("RGBA", (e.width + 36, e.height), RED + (235,)); bg.alpha_composite(e, (18, 2)); paste(img, bg, W / 2, H * (.13 if not VERT else .17), al)


@sc("title")
def s_title(img, t, dur, a):
    kb(img, CFG.get("title_bg", "uboat"), t, dur, "gray", z=(1.05, 1.15), dim=0); img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 190)))
    paste(img, text_el(a[0], "anton", 130 * SC, BONE, 0, track=int(10 * (1 - eout(t / 1.5)) * SC)), W / 2, H * 0.44, eout(t / 0.4))
    redbar(img, W / 2 - 300 * SC, H * 0.54, 600 * SC, 8, (t - 0.3) / 0.5)
    paste(img, text_el(a[1], "bebas", 70 * SC, BONE, 0, track=6), W / 2, H * 0.62, eout((t - 0.5) / 0.4))


@sc("chapter")
def s_chapter(img, t, dur, a):
    n, title = a[0], a[1]
    img.alpha_composite(darkbg("dark"))
    u = eout(t / 0.45); d = ImageDraw.Draw(img)
    d.polygon([(-200 + (W + 600) * u - 400, 0), ((W + 600) * u - 200, 0), ((W + 600) * u - 500, H), (-200 + (W + 600) * u - 700, H)], fill=RED)
    paste(img, text_el(f"CHAPTER  0{n}", "bebas", 70 * SC, BONE, 0, track=12), W / 2, H * 0.38, eout((t - 0.2) / 0.3))
    tsz = 150 * SC if len(title) < 18 else 118 * SC
    if VERT: tsz = min(tsz, 96)
    paste(img, text_el(title, "anton", tsz, BONE, 0), W / 2, H * 0.52, 1, 0.6 + 0.4 * back((t - 0.35) / 0.4) if t > 0.35 else 0)
    if 0.3 < t < 0.45: S.glitch = 0.8
    S.cred = None


YEARS = {}
@sc("year")
def s_year(img, t, dur, a):
    y = int(a[0]); prev = YEARS.get(S.i, y - 40)
    img.alpha_composite(darkbg("dark"))
    u = ease(t / 1.1); cur = prev + (y - prev) * u
    # régua
    ppy = (W / 260) if not VERT else (W / 140); cy = H * (0.62 if not VERT else 0.6); d = ImageDraw.Draw(img)
    d.line((0, cy, W, cy), fill=(120, 110, 100), width=3)
    for yr in range(int(cur) - 200, int(cur) + 200):
        if yr % 10: continue
        x = W / 2 + (yr - cur) * ppy
        if 0 <= x <= W:
            big = yr % 50 == 0; d.line((x, cy - (26 if big else 12), x, cy + (26 if big else 12)), fill=(160, 150, 140), width=3 if big else 2)
            if yr % 100 == 0: d.text((x, cy + 54), str(yr), font=F("bebas", 40 * SC), fill=(140, 130, 120), anchor="mm")
    for ev, lab in CFG.get("years", []):
        x = W / 2 + (ev - cur) * ppy
        if ev <= y and 0 <= x <= W:
            d.ellipse((x - 9, cy - 9, x + 9, cy + 9), fill=RED)
            if ev == max([e for e, _ in CFG.get("years", []) if e <= y] or [ev]): d.text((x, cy + 110 * SC), lab, font=F("bebas", 58 * SC), fill=RED, anchor="mm")
    d.polygon([(W / 2 - 16, cy - 70), (W / 2 + 16, cy - 70), (W / 2, cy - 40)], fill=BONE)
    paste(img, text_el(str(int(round(cur))), "anton", 260 * SC, BONE, 0), W / 2, H * 0.33)
    S.cred = None


METER = {}
@sc("meter")
def s_meter(img, t, dur, a):
    v = float(a[0]); prev = METER.get(S.i, 0.5)
    pan(img, "fullneg", 0, 1, "gray") if False else None
    img.alpha_composite(blurbg(CFG.get("meter_bg", "uboat"), "gray")); img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
    R = int(min(W, H) * 0.36); cx, cy = W / 2, H * (0.68 if not VERT else 0.55); d = ImageDraw.Draw(img)
    for k in range(60):
        a0 = 180 + k * 3; col = (int(214 - 120 * k / 60), int(32 + 150 * k / 60), int(40 + 40 * k / 60))
        d.arc((cx - R, cy - R, cx + R, cy + R), a0, a0 + 3.2, fill=col, width=int(36 * SC))
    for k in range(11):
        ang = math.radians(180 + k * 18); d.line((cx + (R - 60) * math.cos(ang), cy + (R - 60) * math.sin(ang), cx + (R - 30) * math.cos(ang), cy + (R - 30) * math.sin(ang)), fill=BONE, width=4)
    u = t / 1.2; uu = 1 - math.exp(-5 * u) * math.cos(9 * u) if u < 3 else 1
    val = prev + (v - prev) * uu; ang = math.radians(180 + 180 * val)
    d.line((cx, cy, cx + (R - 50) * math.cos(ang), cy + (R - 50) * math.sin(ang)), fill=BONE, width=int(12 * SC)); d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=BONE)
    ml = CFG.get("meter", ("FORGERY", "REAL", "THE VERDICT"))
    paste(img, text_el(ml[0], "anton", 70 * SC, RED, 5), cx - R * 0.95 + (60 if VERT else 0), cy + 70 * SC)
    paste(img, text_el(ml[1], "anton", 70 * SC, (120, 220, 140), 5), cx + R * 0.95 - (60 if VERT else 0), cy + 70 * SC)
    paste(img, text_el(ml[2], "bebas", 60 * SC if not VERT else 90, BONE, 0, track=10), W / 2, H * (0.14 if not VERT else 0.3))
    S.cred = None


@sc("quote")
def s_quote(img, t, dur, a):
    img.alpha_composite(blurbg(CFG.get("quote_bg", "uboat"), "gray")); pw, ph = (int(W * .7), int(H * .55)) if not VERT else (int(W * .9), int(H * .36))
    p = Image.new("RGBA", (pw, ph), BONE + (255,)); d = ImageDraw.Draw(p)
    for y in range(0, ph, 6): d.line((0, y, pw, y), fill=(220, 208, 186), width=1)
    d.text((40, 0), "“", font=F("serif", 220 * SC), fill=RED)
    txt = " ".join(a); n = int(len(txt) * min(1, t / max(0.8, min(1.4, dur * 0.3))))
    shown = txt[:n]; l1 = a[0][:min(n, len(a[0]))]; l2 = shown[len(a[0]) + 1:] if n > len(a[0]) else ""
    fs = 76 * SC if not VERT else 58
    while max(F("mono", fs * 0.8).getlength(a[0]), F("mono", fs * 0.8).getlength(" ".join(a[1:]))) > pw * 0.88 and fs > 20: fs *= 0.95
    d.text((pw / 2, ph * 0.45), l1, font=F("mono", fs * 0.8), fill=INK, anchor="mm"); d.text((pw / 2, ph * 0.66), l2, font=F("mono", fs * 0.8), fill=RED, anchor="mm")
    paste(img, p, W / 2, H / 2, 1, 0.9 + 0.1 * eout(t / 0.4), -1.5)
    S.cred = None


@sc("hook")
def s_hook(img, t, dur, a):
    img.alpha_composite(darkbg("dark"))
    paste(img, text_el(a[0], "anton", 120 * SC, BONE, 0), W / 2, H * 0.4, eout(t / 0.3))
    if t > 0.6:
        u = (t - 0.6) / 0.2; paste(img, text_el(a[1], "anton", 170 * SC, RED, 0), W / 2, H * 0.58, 1, 1 + 0.8 * (1 - eout(u)))
        if u < 1.6: S.shake = max(S.shake, max(0, 1 - abs(u - 1) / 0.6))
    S.cred = None


@sc("num")
def s_num(img, t, dur, a):
    img.alpha_composite(blurbg("ams")); img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
    y0, y1 = [int(x) for x in a[0].split("-")]; u = eout(t / 1.3)
    v0 = int(2026 - (2026 - y0) * u); v1 = int(2026 - (2026 - y1) * u)
    paste(img, text_el(f"{v0}  –  {v1}", "anton", 250 * SC if not VERT else 150, BONE, 0), W / 2, H * 0.45)
    if t > 1.3:
        paste(img, text_el("A.D.  ·  RADIOCARBON  ·  95% CONFIDENCE", "bebas", 60 * SC if not VERT else 46, AMB, 0, track=4), W / 2, H * 0.62, eout((t - 1.3) / 0.4))
    S.cred = None


@sc("list")
def s_list(img, t, dur, a):
    """lista escrita à mão no caderno de campo, um item por vez."""
    img.paste(paperbg(), (0, 0)); n = len(a); step = dur * 0.8 / n; gap = min((190 if VERT else 175) * SC, H * .66 / n); d = ImageDraw.Draw(img)
    y0 = H * (.44 if not VERT else .4) - gap * (n - 1) / 2; x0 = W * .13
    for k, w in enumerate(a):
        tk = 0.05 + k * step
        if t < tk: continue
        fs = gap * .86
        while F("caveat", fs).getlength(w) > W * .76: fs *= .96
        y = y0 + k * gap; handline(d, x0 - 8 * SC, y + 4, x0 + 44 * SC, y - 2, eout((t - tk) / .15), RED, 10 * SC, k + 1)
        m = int(len(w) * min(1, (t - tk) / .35)); d.text((x0 + 74 * SC, y), w[:m], font=F("caveat", fs), fill=(28, 26, 44), anchor="lm")
    S.cred = None


@sc("dates")
def s_dates(img, t, dur, a):
    img.alpha_composite(blurbg("linen")); img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 110)))
    for k, s in enumerate(a):
        tk = 0.3 + k * dur * 0.35
        if t < tk: continue
        u = eout((t - tk) / 0.4); x = W / 2 + (k - 0.5) * W * 0.42 if not VERT else W / 2; y = H / 2 if not VERT else H * (0.38 + 0.25 * k)
        c = Image.new("RGBA", (int(700 * SC if not VERT else 900), int(300 * SC if not VERT else 360)), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.rounded_rectangle((0, 0, c.width - 1, c.height - 1), 20, fill=(14, 12, 12, 230), outline=AMB, width=5)
        d.text((c.width / 2, c.height * 0.3), f"THREAD {k + 1}", font=F("bebas", 56 * SC if not VERT else 64), fill=AMB, anchor="mm")
        d.text((c.width / 2, c.height * 0.64), s, font=F("anton", 120 * SC if not VERT else 130), fill=BONE, anchor="mm")
        paste(img, c, x, y + 60 * (1 - u), u)
    S.cred = None


DNA_ROWS = None
@sc("dna")
def s_dna(img, t, dur, a):
    global DNA_ROWS
    img.alpha_composite(darkbg("dark"))
    if DNA_ROWS is None:
        rng = random.Random(11); DNA_ROWS = ["".join(rng.choice("ACGT") for _ in range(90)) for _ in range(60)]
    f = F("mono", 26 * SC); d = ImageDraw.Draw(img); lh = 34 * SC; off = (t * 90) % lh
    cols = {"A": (90, 255, 150), "C": (90, 180, 255), "G": (255, 196, 70), "T": (255, 90, 90)}
    x0 = W * 0.04 if not VERT else W * 0.05
    for r in range(int(H / lh) + 2):
        row = DNA_ROWS[(r + int(t * 90 / lh)) % 60]; y = r * lh - off
        n = 34 if not VERT else 26
        for k, ch in enumerate(row[:n]): d.text((x0 + k * 22 * SC, y), ch, font=f, fill=cols[ch] + (90,))
    # dupla hélice
    hx = W * 0.72 if not VERT else W * 0.5; amp = 150 * SC
    for k in range(0, int(H), 8):
        ph = k / 70 + t * 2.2; xa = hx + amp * math.sin(ph); xb = hx - amp * math.sin(ph); dep = math.cos(ph)
        if k % 40 == 0: d.line((xa, k, xb, k), fill=(200, 200, 200, 120), width=3)
        r = 8 * SC
        d.ellipse((xa - r, k - r, xa + r, k + r), fill=RED if dep > 0 else (120, 20, 26)); d.ellipse((xb - r, k - r, xb + r, k + r), fill=BONE if dep < 0 else (130, 120, 110))
    img.alpha_composite(vig(140))
    pr = min(1, t / max(dur, .1))
    bw = W * 0.4 if not VERT else W * 0.8; bx = W * 0.06 if not VERT else W * 0.1; by = H * 0.14 if not VERT else H * 0.16
    d = ImageDraw.Draw(img); d.rectangle((bx, by, bx + bw, by + 18), outline=BONE, width=2); d.rectangle((bx, by, bx + bw * pr, by + 18), fill=GREEN)
    paste(img, text_el(f"SEQUENCING SAMPLE 1978-TS …  {int(pr * 100)}%", "mono", 30 * SC if not VERT else 34, GREEN), bx, by + 26, center=False)
    if a and a[0]:
        img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 70)))
        cx = W * 0.34 if not VERT else W / 2; cy = H * 0.46 if not VERT else H * 0.42
        paste(img, text_el(a[0], "anton", (110 if not VERT else 96) * SC if not VERT else 96, BONE, 6), cx, cy - 115 * SC, 1, max(0.8, back(t / 0.3)))
        if len(a) > 1:
            e = text_el(a[1], "anton", 170 if VERT else 190 * SC, BONE, 0); bg = Image.new("RGBA", (e.width + 40, e.height), RED + (255,)); bg.alpha_composite(e, (20, 0))
            paste(img, bg, cx, cy + 90 * SC if not VERT else cy + 140, 1, 1 + 0.35 * (1 - eout(t / 0.25)), -3)
    S.cred = None


@sc("end")
def s_end(img, t, dur, a):
    e = CFG["end"]; kb(img, e["bg"], t, dur, "gray", z=(1.1, 1.2), dim=170); img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 150)))
    w1, w2, w3 = e["words"]
    paste(img, text_el(w1, "anton", 190 * SC, RED, 0), W / 2 - 430 * SC, H * 0.38, 1, back(t / 0.4))
    paste(img, text_el(w2, "bebas", 110 * SC, BONE, 0), W / 2 - 90 * SC, H * 0.39, eout((t - 0.3) / 0.3))
    paste(img, text_el(w3, "anton", 190 * SC, (120, 220, 140), 0), W / 2 + 300 * SC, H * 0.38, 1, back((t - 0.5) / 0.4) if t > 0.5 else 0)
    if t > 1.5:
        b = Image.new("RGBA", (int(560 * SC), int(110 * SC)), (0, 0, 0, 0)); ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), 20, fill=RED)
        ImageDraw.Draw(b).text((b.width / 2, b.height / 2), "SUBSCRIBE", font=F("anton", 70 * SC), fill=BONE, anchor="mm")
        paste(img, b, W / 2, H * 0.6, 1, back((t - 1.5) / 0.4))
    if t > max(2.0, dur - 8):
        for k, l in enumerate(e["credits"]): paste(img, text_el(l, "semi", 22 * SC, (210, 210, 210)), W / 2, H * (0.78 + 0.04 * k), 0.9)
    S.cred = None


@sc("cta")
def s_cta(img, t, dur, a):
    kb(img, a[0] if a else CFG.get("cta_bg", "uboat"), t, dur, "gray", z=(1.15, 1.3), dim=170); img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
    paste(img, text_el("FULL STORY", "anton", 150, BONE, 0), W / 2, H * 0.36, 1, back(t / 0.35))
    e = text_el("ON THE CHANNEL", "anton", 110, BONE, 0); bg = Image.new("RGBA", (e.width + 40, e.height), RED + (255,)); bg.alpha_composite(e, (20, 0))
    paste(img, bg, W / 2, H * 0.45, 1, back((t - 0.25) / 0.35) if t > 0.25 else 0, -3)
    paste(img, text_el("THE UNSEEN STORY", "bebas", 70, BONE, 0, track=10), W / 2, H * 0.56, eout((t - 0.5) / 0.4))
    paste(img, text_el(os.environ.get("MUSCRED", ""), "semi", 26, (210, 210, 210)), W / 2, H * 0.9, 0.9)
    S.cred = None


MONTHS = ["JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"]
@sc("date")
def s_date(img, t, dur, a):
    """date:MM-DD-YYYY|linha extra (hora/lugar). Calendário de mesa que vira a folha."""
    img.alpha_composite(darkbg("dark")); mo, dd, yy = [int(x) for x in a[0].split("-")]
    cw, chh = (int(560 * SC), int(640 * SC)) if not VERT else (700, 800)
    cx, cy = W / 2, H * (0.47 if not VERT else 0.4)
    def page(m, d_, y_):
        p = Image.new("RGBA", (cw, chh), BONE + (255,)); dr = ImageDraw.Draw(p)
        dr.rectangle((0, 0, cw, chh * 0.24), fill=RED)
        dr.text((cw / 2, chh * 0.12), MONTHS[m - 1], font=F("anton", chh * 0.13), fill=BONE, anchor="mm")
        dr.text((cw / 2, chh * 0.6), str(d_), font=F("anton", chh * 0.5), fill=INK, anchor="mm")
        dr.text((cw / 2, chh * 0.92), str(y_), font=F("bebas", chh * 0.09), fill=(90, 80, 70), anchor="mm")
        for k in range(6): dr.ellipse((cw * (0.15 + k * 0.14) - 8, 10, cw * (0.15 + k * 0.14) + 8, 26), fill=INK)
        return p
    sh = Image.new("RGBA", (cw + 80, chh + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((40, 54, cw + 40, chh + 54), fill=(0, 0, 0, 200)); sh = sh.filter(ImageFilter.GaussianBlur(16))
    paste(img, sh, cx, cy + 10)
    pg = page(mo, dd, yy); u = eout(t / 0.45)
    paste(img, pg, cx, cy, 1, 1.0 + 0.25 * (1 - u), -2 * (1 - u) + 1.5)
    if t < 0.45:  # folha anterior voando
        old = page(mo, max(1, dd - 1), yy); paste(img, old, cx + W * 0.6 * u, cy - H * 0.5 * u, 1 - u, 1, 25 * u)
    if len(a) > 1 and t > 0.5:
        paste(img, text_el(a[1], "bebas", 64 * SC if not VERT else 80, AMB, 0, track=5), W / 2, cy + chh / 2 + (70 * SC if not VERT else 90), eout((t - 0.5) / 0.4))
    if t < 0.08: S.glitch = 0.5
    S.cred = None


@sc("dossier")
def s_dossier(img, t, dur, a):
    """dossier:key|NOME|linha1|linha2|...|!CARIMBO  — ficha do FBI com foto presa no clipe."""
    img.alpha_composite(darkbg("dark")); key = a[0]; name = a[1]; lines = [x for x in a[2:] if not x.startswith("!")]; st = [x[1:] for x in a[2:] if x.startswith("!")]
    fw, fh = (int(W * 0.66), int(H * 0.78)) if not VERT else (int(W * 0.92), int(H * 0.6))
    f = Image.new("RGBA", (fw, fh), (214, 186, 132, 255)); d = ImageDraw.Draw(f)
    d.rectangle((0, 0, fw - 1, fh - 1), outline=(150, 120, 70), width=6); d.rectangle((fw * 0.62, -2, fw * 0.95, fh * 0.07), fill=(196, 166, 112))
    d.text((fw * 0.05, fh * 0.07), CFG.get("dossier_head", "FEDERAL BUREAU OF INVESTIGATION"), font=F("mono", fh * 0.035), fill=(70, 50, 30))
    d.line((fw * 0.05, fh * 0.13, fw * 0.95, fh * 0.13), fill=(110, 80, 50), width=3)
    pw = int(fw * (0.36 if not VERT else 0.5)); im = photo(key, "gray"); ph = int(pw * im.height / im.width)
    if ph > fh * (0.62 if not VERT else 0.5): ph = int(fh * (0.62 if not VERT else 0.5)); pw = int(ph * im.width / im.height)
    pic = im.resize((pw, ph), Image.BILINEAR).convert("RGBA"); fr = Image.new("RGBA", (pw + 24, ph + 24), (245, 240, 230, 255)); fr.alpha_composite(pic, (12, 12))
    f.alpha_composite(fr.rotate(-3, expand=True, resample=Image.BILINEAR), (int(fw * 0.05), int(fh * 0.18)))
    d = ImageDraw.Draw(f); tx = fw * 0.05 + pw + 70
    if VERT: tx = fw * 0.06
    ty = fh * 0.2 if not VERT else fh * 0.18 + ph + 70
    nf = fh * 0.055
    while F("mono", nf).getlength(name) > fw - tx - 30: nf *= 0.92
    n = len(name) * min(1, t / 0.6)
    d.text((tx, ty), name[:int(n)], font=F("mono", nf), fill=INK)
    for k, ln in enumerate(lines):
        tk = 0.5 + k * 0.45
        if t < tk: continue
        nn = int(len(ln) * min(1, (t - tk) / 0.4)); d.text((tx, ty + fh * (0.1 + 0.075 * k)), ln[:nn], font=F("mono", fh * 0.038), fill=(40, 30, 20))
    paste(img, f, W / 2, H / 2 + (0 if not VERT else -H * 0.04), 1, 0.92 + 0.08 * eout(t / 0.35), 1.2)
    if st:
        tk = min(dur - 0.6, 0.6 + len(lines) * 0.45); u = (t - tk) / 0.25
        if u > 0:
            txt = st[0]; el = Image.new("RGBA", (int(720 * SC), int(180 * SC)), (0, 0, 0, 0)); dd = ImageDraw.Draw(el)
            dd.rounded_rectangle((6, 6, el.width - 6, el.height - 6), 18, outline=RED, width=int(13 * SC))
            fs = 110 * SC if len(txt) <= 11 else 110 * SC * 11 / len(txt); dd.text((el.width / 2, el.height / 2), txt, font=F("anton", fs), fill=RED, anchor="mm")
            paste(img, el, W * (0.62 if not VERT else 0.5), H * (0.7 if not VERT else 0.36), 0.93, 1 + 1.2 * (1 - eout(u)), -10)
            if u < 1.4: S.shake = max(S.shake, 1 - (u - 1) / 0.4 if u > 1 else 0)
    S.cred = CRED.get(key, {}).get("credit")


@sc("snow")
def s_snow(img, t, dur, a):
    """snow:TEXTO|SUB — noite azul, neve caindo, pegadas aparecendo uma a uma vindo do mar."""
    arr = np.linspace(0, 1, H)[:, None, None]; bg = (np.array((12, 20, 38)) * (1 - arr) + np.array((40, 52, 70)) * arr).repeat(W, 1)
    img.paste(Image.fromarray(bg.astype(np.uint8), "RGB").convert("RGBA"), (0, 0))
    d = ImageDraw.Draw(img); hz = H * (0.42 if not VERT else 0.5)
    d.rectangle((0, hz, W, H), fill=(200, 210, 225))
    for k in range(40): d.line((0, hz + k * 3, W, hz + k * 3), fill=(150, 165, 190, 120 - 3 * k))
    d.rectangle((0, hz - 18, W, hz), fill=(20, 30, 50))  # linha do mar
    rt = random.Random(9)
    for k in range(70):
        x = rt.random() * W; hh = (30 + rt.random() * 90) * SC
        if abs(x - W / 2) < W * 0.12: continue
        d.polygon([(x, hz - 18 - hh), (x - hh * 0.28, hz - 18), (x + hh * 0.28, hz - 18)], fill=(8, 14, 26))
    # pegadas: do horizonte (mar) até perto da câmera, em perspectiva
    u = t / max(dur, .1); nsteps = 18
    for k in range(nsteps):
        if k / nsteps > 0.25 + u * 1.2: break
        z = k / nsteps; y = hz + 30 + (H - hz - 60) * (z ** 1.6); sc_ = 0.25 + 1.6 * z ** 1.4
        side = 1 if k % 2 else -1; x = W / 2 + side * 26 * sc_ + 40 * math.sin(z * 3)
        r1, r2 = 16 * sc_ * SC * (1.4 if VERT else 1), 34 * sc_ * SC * (1.4 if VERT else 1)
        d.ellipse((x - r1, y - r2, x + r1, y + r2), fill=(85, 98, 128))
        d.ellipse((x - r1 * 0.8, y - r2 * 0.75, x + r1 * 0.8, y + r2 * 0.55), fill=(55, 66, 92))
    rng = random.Random(5)
    for k in range(260):
        x0 = rng.random() * W; sp = 40 + rng.random() * 120; ph = rng.random() * 50; s_ = 1 + rng.random() * 4 * SC
        y = (t * sp + ph * 40) % (H + 20) - 10; x = x0 + 20 * math.sin(t * 1.5 + k)
        d.ellipse((x - s_, y - s_, x + s_, y + s_), fill=(240, 245, 255, 200))
    img.alpha_composite(vig(130))
    if a and a[0]:
        paste(img, text_el(a[0], "anton", 120 * SC if not VERT else 110, BONE, 6), W / 2, H * (0.2 if not VERT else 0.24), eout(t / 0.4))
        if len(a) > 1:
            e = text_el(a[1], "anton", 90 * SC if not VERT else 90, BONE, 0); bg2 = Image.new("RGBA", (e.width + 40, e.height), RED + (255,)); bg2.alpha_composite(e, (20, 0))
            paste(img, bg2, W / 2, H * (0.31 if not VERT else 0.31), 1, back((t - 0.3) / 0.35) if t > 0.3 else 0, -2)
    S.cred = None


@sc("sonar")
def s_sonar(img, t, dur, a):
    """sonar:TEXTO|SUB — tela de sonar de varredura lateral; o casco aparece no meio do ruído."""
    rng = np.random.default_rng(int(t * 8) % 5)
    w2, h2 = W // 4, H // 4; base = rng.random((h2, w2)) * 0.35
    yy = np.linspace(0, 1, h2)[:, None]; xx = np.linspace(0, 1, w2)[None, :]
    base += 0.25 * np.exp(-((xx - 0.5) ** 2) / 0.002)  # trilha central
    reveal = min(1, 0.35 + t / max(1.2, dur * 0.5))
    ship = np.exp(-(((xx - 0.62) / 0.16) ** 2 + ((yy - 0.5) / 0.05) ** 2) * 3) * 1.1
    shadow = np.exp(-(((xx - 0.82) / 0.12) ** 2 + ((yy - 0.52) / 0.05) ** 2) * 3)
    base = base + ship * reveal - shadow * 0.3 * reveal
    scan = (yy < (0.55 + t * 0.35) % 1.4) if t * 0.35 < 0.85 else (yy < 2)
    v = np.clip(base * scan, 0, 1); col = np.stack([v * 255, v * 190, v * 70], -1).astype(np.uint8)
    im = Image.fromarray(col, "RGB").resize((W, H), Image.BILINEAR).convert("RGBA"); img.paste(im, (0, 0))
    d = ImageDraw.Draw(img)
    for k in range(1, 6): d.line((0, H * k / 6, W, H * k / 6), fill=(255, 196, 70, 40))
    d.text((W * 0.04, H * 0.07), f"SIDE-SCAN SONAR · GULF OF MAINE · DEPTH {int(380 + 20 * min(1, t / 1.5))} FT", font=F("mono", 30 * SC if not VERT else 30), fill=AMB)
    if reveal > 0.8:
        bx, by = W * 0.62, H * 0.5; r = 1 + 0.08 * math.sin(t * 8)
        d.rectangle((bx - W * 0.16 * r, by - H * 0.1 * r, bx + W * 0.16 * r, by + H * 0.1 * r), outline=RED, width=5)
        d.text((bx, by - H * 0.13), "CONTACT", font=F("bebas", 50 * SC if not VERT else 50), fill=RED, anchor="mm")
    img.alpha_composite(vig(120))
    if a and a[0]:
        paste(img, text_el(a[0], "anton", 120 * SC if not VERT else 110, BONE, 6), W / 2, H * (0.25 if not VERT else 0.28), 1 if S.i == 0 else eout(t / 0.4))
        if len(a) > 1:
            e = text_el(a[1], "anton", 90 * SC if not VERT else 90, BONE, 0); bg2 = Image.new("RGBA", (e.width + 40, e.height), RED + (255,)); bg2.alpha_composite(e, (20, 0))
            paste(img, bg2, W / 2, H * (0.36 if not VERT else 0.36), 1, 1 if S.i == 0 else (back((t - 0.3) / 0.35) if t > 0.3 else 0), -2)
    S.cred = None


# ---------------- mapa da rota (motivo recorrente, ilustrativo) ----------------
def _rp(x, y):
    if VERT: return (W * (0.10 + 0.80 * x), H * (0.13 + 0.55 * y))
    return (W * (0.18 + 0.64 * x), H * (0.08 + 0.84 * y))
RB = (0.16, 0.14); RC = (0.74, 0.92)
def _lerp(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
RP = _lerp(RC, RB, 0.10)                      # salto ~16 mi antes do avião
RD = (RP[0] - 0.22, RP[1] - 0.20)                # 78 mi a pé (NNO)
RE = (RD[0] - 0.12, RD[1] - 0.10)                # os 3 que seguiram (100+ mi)
RW = (RC[0] + 0.10, RC[1] + 0.01)               # Woravka, ~12 mi a NE do avião
DUNE_Y = RD[1] + 0.03

@functools.lru_cache(2)
def _mapbase():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    try:
        bgp = cover(photo("libya", "sepia"), 1.15).convert("RGBA"); bgp = Image.blend(bgp, Image.new("RGBA", (W, H), (20, 14, 8, 255)), 0.55); im.alpha_composite(bgp)
    except Exception: pass
    d = ImageDraw.Draw(im, "RGBA")
    # mar no topo + costa
    cy = [_rp(x / 20, 0)[1] + (H * 0.06 if not VERT else H * 0.04) * (0.6 + 0.4 * math.sin(x * 1.3)) for x in range(21)]
    pts = [_rp(x / 20, 0)[0] for x in range(21)]
    poly = [(0, 0), (W, 0), (W, cy[-1])] + [(pts[k], cy[k]) for k in range(20, -1, -1)] + [(0, cy[0])]
    d.polygon(poly, fill=(18, 40, 70, 235))
    d.line([(pts[k], cy[k]) for k in range(21)], fill=BONE + (200,), width=4)
    d.text((W / 2, cy[10] - (40 * SC if not VERT else 50)), "MEDITERRANEAN SEA", font=F("bebas", 44 * SC if not VERT else 54), fill=(150, 180, 220), anchor="mm")
    # mar de areia (hachura)
    y0 = _rp(0, DUNE_Y)[1]; y1 = _rp(0, RE[1] - 0.06)[1]
    for k in range(40):
        x = W * k / 40; d.arc((x - 40, y1 + (k % 3) * 18, x + 40, y1 + 60 + (k % 3) * 18), 200, 340, fill=(230, 190, 120, 90), width=3)
        d.arc((x - 30, y0 - 50 - (k % 2) * 20, x + 30, y0 - (k % 2) * 20), 200, 340, fill=(230, 190, 120, 90), width=3)
    d.text(_rp(0.02, RE[1] - 0.02), "CALANSCIO SAND SEA", font=F("bebas", 36 * SC if not VERT else 44), fill=(240, 200, 130), anchor="lm")
    d.text((W - 24, H - (60 if not VERT else 300)), "ILLUSTRATIVE MAP · NOT TO SCALE", font=F("bebas", 26 * SC if not VERT else 32), fill=(200, 190, 170), anchor="rm")
    return im

def _dash(d, a, b, u, col, w=6, dash=22):
    (x0, y0), (x1, y1) = a, b; L = math.hypot(x1 - x0, y1 - y0) * u; n = int(L / dash)
    for k in range(0, n, 2):
        p = k * dash / max(1, math.hypot(x1 - x0, y1 - y0)); q = min(L, (k + 1) * dash) / max(1, math.hypot(x1 - x0, y1 - y0))
        d.line((x0 + (x1 - x0) * p, y0 + (y1 - y0) * p, x0 + (x1 - x0) * q, y0 + (y1 - y0) * q), fill=col, width=w)

def _pin(d, p, lab, col, side="r", r=None):
    r = r or (12 * SC if not VERT else 14); x, y = p
    d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline=INK, width=3)
    f = F("bebas", 40 * SC if not VERT else 46)
    if lab:
        if side == "r": d.text((x + r + 12, y), lab, font=f, fill=BONE, anchor="lm", stroke_width=4, stroke_fill=INK)
        else: d.text((x - r - 12, y), lab, font=f, fill=BONE, anchor="rm", stroke_width=4, stroke_fill=INK)

@sc("route")
def s_route(img, t, dur, a):
    st = int(a[0]); img.alpha_composite(_mapbase()); d = ImageDraw.Draw(img, "RGBA")
    u = eout(t / max(0.6, min(2.2, dur * 0.6)))
    B, C, P, D, E, Wo = [_rp(*q) for q in (RB, RC, RP, RD, RE, RW)]
    top = _rp(RB[0] + 0.06, -0.25)
    _pin(d, B, "SOLUCH (BASE)", AMB)
    if st == 0:
        _pin(d, C, "LADY BE GOOD", RED); paste(img, text_el("?", "anton", 160 * SC, RED, 6), C[0] - 120 * SC, C[1] - 60 * SC, 0.6 + 0.4 * math.sin(t * 5) ** 2)
        d.text(((B[0] + C[0]) / 2 + 30, (B[1] + C[1]) / 2), "~400 MILES", font=F("anton", 56 * SC if not VERT else 64), fill=AMB, anchor="lm", stroke_width=5, stroke_fill=INK)
        _dash(d, B, C, u, AMB + (220,), 4)
    if st >= 1:
        _dash(d, top, B, 1.0 if st > 1 else min(1, u * 2), (200, 220, 255, 230), 6)
        _dash(d, B, P, 1.0 if st > 1 else max(0, u * 2 - 1), RED + (240,), 7)
        if st == 1:
            pl = _lerp(B, P, max(0, u * 2 - 1)); paste(img, text_el("✈" if False else "▼", "black", 54 * SC, RED, 4), pl[0], pl[1])
            d.text((B[0] + 30, B[1] + (H * 0.12 if not VERT else H * 0.08)), "SHOULD HAVE LANDED HERE", font=F("bebas", 40 * SC if not VERT else 46), fill=AMB, anchor="lm", stroke_width=4, stroke_fill=INK)
            d.text(((B[0] + P[0]) / 2 + 30, (B[1] + P[1]) / 2), "2 HOURS SOUTH", font=F("anton", 56 * SC if not VERT else 60), fill=RED, anchor="lm", stroke_width=5, stroke_fill=INK)
    if st >= 2:
        _pin(d, P, "BAILOUT · 2 AM", BONE, "r")
        _dash(d, P, C, 1.0 if st > 2 else u, (255, 255, 255, 200), 4)
        if st > 2 or u > 0.8: _pin(d, C, "THE PLANE", RED, "l")
        if st == 2: d.text((C[0] - 30, C[1] + 60), "16 MILES ON ITS OWN", font=F("bebas", 40 * SC if not VERT else 46), fill=AMB, anchor="rm", stroke_width=4, stroke_fill=INK)
    if st >= 3:
        uu = 1.0 if st > 3 else u
        q = _lerp(P, D, uu); d.line((P[0], P[1], q[0], q[1]), fill=AMB + (255,), width=8)
        n = int(6 * uu)
        for k in range(1, n + 1):
            r = _lerp(P, D, k / 6.5); d.polygon([(r[0], r[1] - 14), (r[0] - 9, r[1] + 6), (r[0] + 9, r[1] + 6)], fill=BONE)
        if st == 3: d.text(((P[0] + D[0]) / 2 + (-30 if VERT else 30), (P[1] + D[1]) / 2), "78 MILES ON FOOT", font=F("anton", 56 * SC if not VERT else 60), fill=AMB, anchor="rm" if VERT else "lm", stroke_width=5, stroke_fill=INK)
        if st > 3 or uu > 0.95: _pin(d, D, "THE FIVE" if st == 4 else "", BONE, "r")
    if st >= 4:
        uu = 1.0 if st > 4 else u; q = _lerp(D, E, uu); _dash(d, D, q, 1.0, BONE + (255,), 6)
        if st == 4: d.text((E[0] + 30, E[1]), "THE THREE", font=F("anton", 56 * SC if not VERT else 60), fill=BONE, anchor="lm", stroke_width=5, stroke_fill=INK)
    if st >= 5:
        _pin(d, D, "5 FOUND · 1960", BONE, "l" if VERT else "r")
        _pin(d, _lerp(D, E, 0.6), "RIPSLINGER", BONE, "l"); _pin(d, E, "SHELLEY", BONE, "l")
        _pin(d, Wo, "WORAVKA", BONE, "r")
        m = (E[0] - 0.04 * W, E[1] - 0.07 * H); d.text(m, "MOORE ?", font=F("anton", 64 * SC if not VERT else 70), fill=RED, anchor="mm", stroke_width=5, stroke_fill=INK)
        _dash(d, E, m, 1.0, RED + (200,), 4)
    S.cred = None



CLOCK = {}
def _secs(x):
    h, m, z = [int(v) for v in x.split(":")]; return h * 3600 + m * 60 + z
@sc("clock")
def s_clock(img, t, dur, a):
    """clock:H:MM:SS|TEXTO — relógio digital âmbar que corre do relógio anterior até este; com CFG clock_zero mostra a contagem até a explosão."""
    v = _secs(a[0]); prev = CLOCK.get(S.i, v - 60)
    bgk = CFG.get("clock_bg")
    if bgk: img.alpha_composite(blurbg(bgk, "gray")); img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 165)))
    else: img.alpha_composite(darkbg("dark"))
    u = eout(t / 1.1); cur = prev + (v - prev) * u
    h = int(cur // 3600); m = int(cur % 3600 // 60); z = int(cur % 60)
    fs = 300 * SC if not VERT else 210; cy = H * (0.45 if not VERT else 0.42)
    paste(img, text_el(f"{h}:{m:02d}:{z:02d}", "mono", fs, AMB, 0), W / 2, cy)
    paste(img, text_el("AM" if h < 12 else "PM", "bebas", 80 * SC if not VERT else 80, AMB, 0, track=6), W / 2, cy + (190 * SC if not VERT else 150))
    zero = CFG.get("clock_zero")
    if zero:
        zz = _secs(zero); st = _secs(CFG.get("clock_start", "8:46:00")); left = max(0, zz - cur); fr = min(1, max(0, (cur - st) / (zz - st)))
        bw = W * (0.6 if not VERT else 0.8); bx = W / 2 - bw / 2; by = cy + (270 * SC if not VERT else 230); d = ImageDraw.Draw(img)
        d.rectangle((bx, by, bx + bw, by + 22 * SC), outline=BONE, width=3); d.rectangle((bx + 4, by + 4, bx + 4 + (bw - 8) * fr, by + 22 * SC - 4), fill=RED)
        lab = "DETONATION" if left <= 0 else (f"{int(left // 60)} MIN {int(left % 60):02d} SEC TO DETONATION" if cur >= st else "")
        if lab: paste(img, text_el(lab, "bebas", 58 * SC if not VERT else 62, RED if left <= 0 or left < 300 else BONE, 0, track=4), W / 2, by + (75 * SC if not VERT else 80))
    if len(a) > 1 and a[1] and t > 0.3:
        e = text_el(a[1], "anton", 90 * SC if not VERT else 84, BONE, 0); b2 = Image.new("RGBA", (e.width + 40, e.height), RED + (255,)); b2.alpha_composite(e, (20, 0))
        paste(img, b2, W / 2, H * (0.17 if not VERT else 0.22), 1, back((t - 0.3) / 0.35), -2)
    S.cred = None


@sc("shock")
def s_shock(img, t, dur, a):
    """shock:foto|TEXTO|SUB — a foto treme, clarão branco e onda de choque em anel."""
    key = a[0]; mode = "color"
    kb(img, key, t, dur, mode, z=(1.22, 1.06), f0=(.5, .5), f1=(.5, .45))
    tb = 0.12
    if t > tb:
        u = t - tb; lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for q in range(3):
            r = (u * 1.4 - q * 0.12) * max(W, H)
            al = int(max(0, 230 * (1 - u / 1.3)) / (q + 1))
            if r > 0 and al > 0: d.ellipse((W / 2 - r, H * 0.55 - r * 0.55, W / 2 + r, H * 0.55 + r * 0.55), outline=(255, 236, 210, al), width=int(26 * SC) if not VERT else 26)
        img.alpha_composite(lay)
    flash(img, t, tb, 0.6, a=255)
    if t < 1.4: S.shake = max(S.shake, 1.2 * (1 - t / 1.4))
    if len(a) > 1 and t > 0.5:
        cy = H * (0.3 if VERT else 0.38)
        paste(img, text_el(a[1], "anton", 150 if VERT else 170 * SC, BONE, 8), W / 2, cy, 1, max(0.8, back((t - 0.5) / 0.3)))
        if len(a) > 2:
            e = text_el(a[2], "anton", 100 if VERT else 110 * SC, BONE, 0); b2 = Image.new("RGBA", (e.width + 40, e.height), RED + (255,)); b2.alpha_composite(e, (20, 0))
            paste(img, b2, W / 2, cy + (160 if VERT else 165 * SC), 1, 1 + 0.35 * (1 - eout((t - 0.5) / 0.25)), -3)

# ---------------- motor ----------------
class Story:
    def __init__(self, tl):
        j = json.load(open(tl)); self.segs = j["segs"]; self.words = j["words"]; self.total = j["total"]; self.cred = None
        self.chap = j.get("chap", {}); self.glitch = 0; self.shake = 0; self.i = 0
        # valores anteriores para year/meter
        py, pm, pc = None, 0.5, None
        for i, s in enumerate(self.segs):
            k, a = s["kind"], s["args"]
            if k == "year": YEARS[i] = py if py else int(a[0]) - 60; py = int(a[0])
            if k == "meter": METER[i] = pm; pm = float(a[0])
            if k == "clock": CLOCK[i] = pc if pc is not None else _secs(a[0]) - 60; pc = _secs(a[0])

    def seg_at(self, T):
        for i, s in enumerate(self.segs):
            if T < s["end"]: return i
        return len(self.segs) - 1

    def caption(self, img, T):
        ws = [w for w in self.words if w["t0"] - 0.02 <= T <= w["t1"] + 0.25]
        if not ws: return
        cur = ws[-1]; ch = [w for w in self.words if w["c"] == cur["c"]]
        words = [re.sub(r"[“”\"]", "", w["w"]).upper() for w in ch]
        f = F("black", (52 if not VERT else 64) * SC if not VERT else 64); sp = 20
        wl = [f.getlength(x) for x in words]; tot = sum(wl) + sp * (len(words) - 1); x = W / 2 - tot / 2; y = H * (0.9 if not VERT else 0.78)
        d = ImageDraw.Draw(img)
        for w, s, l in zip(ch, words, wl):
            on = w["t0"] - 0.02 <= T
            if w is cur or (on and T <= w["t1"]):
                d.rounded_rectangle((x - 10, y - f.size * 0.62, x + l + 10, y + f.size * 0.62), 10, fill=RED)
            d.text((x, y), s, font=f, fill=BONE if on else (150, 150, 150), anchor="lm", stroke_width=4, stroke_fill=INK)
            x += l + sp

    def frame(self, T):
        i = self.seg_at(T); s = self.segs[i]; t = max(0.0, T - s["start"]); dur = s["end"] - s["start"]
        if i == 0: off = 1.6 if s["kind"] in ("quote", "bigtext", "dossier", "list") else 0.6; t += off; dur += off  # frame 0 já com o texto do gancho na tela
        img = Image.new("RGBA", (W, H), (0, 0, 0, 255)); self.cred = None; self.i = i; self.glitch = 0; self.shake = 0
        SCN[s["kind"]](img, t, dur, s["args"])
        if t < 0.12 and i: self.glitch = max(self.glitch, 0.6 * (1 - t / 0.12))
        img = glitch(img, self.glitch)
        if self.shake > 0:
            dx = int(18 * self.shake * math.sin(T * 90)); dy = int(12 * self.shake * math.cos(T * 77)); img = img.transform(img.size, Image.AFFINE, (1, 0, dx, 0, 1, dy))
        img.alpha_composite(grain(int(T * 12) % 6))
        if not VERT:
            d = ImageDraw.Draw(img); d.rectangle((0, 0, W, 34), fill=(0, 0, 0)); d.rectangle((0, H - 34, W, H), fill=(0, 0, 0))
        ch = self.chap_at(T)
        if ch and s["kind"] not in ("chapter", "end"):
            paste(img, text_el(ch, "bebas", 32 * SC, BONE, 3, track=4), 48, 56 if not VERT else 120, 0.85, center=False)
        if self.cred: paste(img, text_el(self.cred, "semi", 20 * SC if not VERT else 24, (225, 225, 225), 2), 44, H - 76 if not VERT else H * 0.8, 0.85, center=False)
        h0 = CFG.get("hook0")
        if h0 and i == 0:
            a0 = 1.0 if T < s["end"] - 0.35 else max(0.0, (s["end"] - T) / 0.35)
            hs = 150 * SC if not VERT else 130
            while F("anton", hs).getlength(h0[0]) > W * .92: hs *= .97
            paste(img, text_el(h0[0], "anton", hs, BONE, 8), W / 2, H * (0.2 if not VERT else CFG.get("hook0_y", (0.22, 0.31))[0]), a0)
            if len(h0) > 1:
                e = text_el(h0[1], "anton", (84 if not VERT else 80) * SC if not VERT else 80, BONE, 0); b2 = Image.new("RGBA", (e.width + 40, e.height), RED + (255,)); b2.alpha_composite(e, (20, 0))
                paste(img, b2, W / 2, H * (0.33 if not VERT else CFG.get("hook0_y", (0.22, 0.31))[1]), a0, 1, -2)
        if s["kind"] not in ("chapter", "end", "cta"): self.caption(img, T)
        return img.convert("RGB")

    def chap_at(self, T):
        lab = None
        for a, l in sorted(self.chap.items(), key=lambda x: float(x[0])):
            if T >= float(a): lab = l
        return lab

    def render(self, a, b, out):
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
        for k in range(a, b): p.stdin.write(self.frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); os.rename(out + ".tmp.mp4", out)


S = None
if __name__ == "__main__":
    tl = os.environ.get("TL", BASE + "/timeline.json")
    S = Story(tl); cmd = sys.argv[1]; outd = os.environ.get("OUT", BASE + "/parts")
    os.makedirs(outd, exist_ok=True)
    if cmd == "prev":
        ts = [float(x) for x in sys.argv[2:]]; ims = [S.frame(T).resize((480, int(480 * H / W))) for T in ts]
        th = ims[0].height; c = Image.new("RGB", (480 * 4, th * ((len(ims) + 3) // 4)))
        for k, im in enumerate(ims): c.paste(im, ((k % 4) * 480, (k // 4) * th))
        c.save(outd + "/sheet.jpg", quality=85); print(outd + "/sheet.jpg")
    elif cmd == "part":
        n = int(S.total * FPS); k, K = int(sys.argv[2]), int(sys.argv[3]); S.render(n * k // K, n * (k + 1) // K, f"{outd}/p{k}.mp4")
