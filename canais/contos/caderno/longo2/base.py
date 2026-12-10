"""O CADERNO DA VÓ — Página 1 (LONGO 16:9). Cenários do usuário (bgu/), elenco vetorial (chars.py), câmera, luz, legendas."""
import sys, json, re, math, difflib, unicodedata, subprocess, functools, random
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont, ImageOps
sys.path.insert(0, "/home/claude/longo2"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import chars as C, pup
from fonts import F
D = "/home/claude/longo2/"; W, H, FPS = 1920, 1080, 30
J = json.load(open(D + "words.json")); SEGS = [(k, sp, a, b) for k, sp, a, b in J["segs"]]; SEG = {k: (a, b) for k, sp, a, b in SEGS}; SPK = {k: sp for k, sp, a, b in SEGS}
TOTAL = J["total"]; TXT = J["txt"]; LIPS = json.load(open(D + "lips.json"))
RED = (214, 28, 36); YEL = (255, 214, 0); WHITE = (255, 255, 255); INK = (12, 12, 14); CYAN = (90, 230, 255)
def fI(s): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", s)
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def back(u):
    u = max(0, min(1, u)); c = 1.7; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def norm(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
def lz(t, d, a, b): return a + (b - a) * ease(t / max(d, 1e-3))

# ---------------- legendas ----------------
CAPS = []
for k, sp, a, b in SEGS:
    if sp == "S": continue
    sw = re.findall(r"\S+", TXT[k]); wh = [w for w in J["words"] if w["spk"] == k]
    A = [norm(x) for x in sw]; B = [norm(x["w"]) for x in wh]; tm = [None] * len(sw)
    for bl in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for i in range(bl.size): tm[bl.a + i] = (wh[bl.b + i]["t0"], wh[bl.b + i]["t1"])
    L = [max(1, len(norm(x))) for x in sw]; tot = sum(L); acc = 0
    for i in range(len(sw)):
        if tm[i] is None: s0 = a + (b - a) * acc / tot; tm[i] = (s0, s0 + (b - a) * L[i] / tot)
        acc += L[i]
    for i in range(1, len(sw)): tm[i] = (max(tm[i][0], tm[i - 1][0] + 0.04), max(tm[i][1], tm[i - 1][0] + 0.12))
    for i in range(len(sw)): CAPS.append({"w": sw[i], "t0": tm[i][0], "t1": tm[i][1], "k": k})
CHUNKS = []; cur = []
for i, c in enumerate(CAPS):
    cur.append(i); end = re.search(r"[.!?…:]$", c["w"]) is not None; nxt = CAPS[i + 1] if i + 1 < len(CAPS) else None
    if len(cur) >= 5 or end or (len(cur) >= 3 and c["w"].endswith(",")) or not nxt or nxt["k"] != c["k"]: CHUNKS.append(cur); cur = []
LABEL = {"M": ("MÃE", (240, 130, 170)), "Z": ("DONA ZEFA", YEL), "V": ("VÓ CIDA · caderno", YEL), "C": ("???", RED)}
LBL_K = {"c3": ("NA PORTA", CYAN), "g4": ("NA PORTA", CYAN), "c5": ("ÁUDIO DA MÃE", (240, 130, 170)), "d3": ("ÁUDIO · VÓ CIDA", YEL), "d5": ("NO TELEFONE", (240, 130, 170)),
         "d7": ("NO TELEFONE", (240, 130, 170)), "d9": ("NA JANELA", CYAN), "e2": ("NA JANELA", RED), "g12": ("???", RED), "g7": ("NO CORREDOR", (240, 130, 170))}
def wt(k, word, d=0.0):
    for c in CAPS:
        if c["k"] == k and norm(c["w"]).startswith(norm(word)): return c["t0"]
    return SEG[k][0] + d
@functools.lru_cache(4000)
def text_el(s, fname, size, fill, stroke=8, sc=INK):
    f = fI(size) if fname == "inter" else F(fname, size)
    bb = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textbbox((0, 0), s, font=f, stroke_width=stroke)
    im = Image.new("RGBA", (bb[2] - bb[0] + 8, bb[3] - bb[1] + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - bb[0], 4 - bb[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc); return im
def Tx(s, size, col=WHITE, st=8, font="anton"): return text_el(s, font, size, col, st)
def paste(img, el, x, y, a=1.0, sc=1.0, rot=0):
    if sc != 1: el = el.resize((max(1, int(el.width * sc)), max(1, int(el.height * sc))), Image.BILINEAR)
    if rot: el = el.rotate(rot, Image.BICUBIC, expand=True)
    if a < 1: el = el.copy(); el.putalpha(el.getchannel("A").point(lambda v: int(v * max(0, a))))
    img.alpha_composite(el, (int(x - el.width / 2), int(y - el.height / 2)))
def caption(img, T):
    ch = None
    for c in CHUNKS:
        if CAPS[c[0]]["t0"] - 0.05 <= T < CAPS[c[-1]]["t1"] + 0.25: ch = c
    if not ch: return
    k = CAPS[ch[0]]["k"]; sp = SPK[k]; words = [re.sub(r"[.,!?…:]+$", "", CAPS[i]["w"]).upper() for i in ch]
    curi = max([i for i in ch if CAPS[i]["t0"] - 0.03 <= T] or [ch[0]])
    size = 60; f = fI(size); gap = 18; ws = [f.getlength(w) for w in words]; tot = sum(ws) + gap * (len(ws) - 1)
    if tot > W - 240: size = int(60 * (W - 240) / tot); f = fI(size); ws = [f.getlength(w) for w in words]; tot = sum(ws) + gap * (len(ws) - 1)
    x = W / 2 - tot / 2; y = 965; hot = YEL if sp in ("N",) else LBL_K.get(k, LABEL.get(sp, ("", YEL)))[1]
    for i, w, wl in zip(ch, words, ws):
        paste(img, text_el(w, "inter", size, hot if i == curi else WHITE, 9), x + wl / 2, y); x += wl + gap
    lab = LBL_K.get(k) or LABEL.get(sp)
    if lab:
        s, col = lab; el = Image.new("RGBA", (int(fI(30).getlength(s) + 30), 46), col + (255,)); ImageDraw.Draw(el).text((15, 5), s, font=fI(30), fill=INK); paste(img, el, W / 2, y - 66)

# ---------------- imagens / luz ----------------
BOX = {"quarto": ("quarto_noite", 0, 230, 1024), "quarto_mae": ("quarto_mae", 0, 300, 1024), "corredor": ("corredor", 170, 200, 854), "coz_dia": ("cozinha_dia", 0, 170, 1024),
       "coz_noite": ("cozinha_noite", 0, 300, 1024), "quintal": ("quintal", 0, 330, 1024), "zefa": ("zefa", 0, 230, 1024), "estrada": ("estrada", 0, 260, 1024),
       "porta": ("porta_quarto", 40, 460, 944), "janela": ("janela", 40, 150, 900), "pasto": ("pasto", 0, 250, 1024), "hospital": ("hospital", 0, 220, 1024),
       "sala": ("sala_espelho", 0, 300, 1024), "porta_ab": ("porta_aberta", 0, 200, 1024), "parede": ("parede", 0, 250, 1024), "corr2": ("corredor2", 0, 180, 1024), "coz_porta": ("cozinha_porta", 0, 300, 1024), "casa": ("tempestade", 0, 330, 1024)}
@functools.lru_cache(40)
def bgim(name, dim=1.0, tint=None, mirror=False, sat=1.0):
    f, x0, y0, w = BOX[name]; h = int(w * 9 / 16)
    im = Image.open(D + f"bg/{f}.jpg").convert("RGB").crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.LANCZOS)
    if mirror: im = ImageOps.mirror(im)
    if sat != 1: im = ImageEnhance.Color(im).enhance(sat)
    if dim != 1: im = ImageEnhance.Brightness(im).enhance(dim)
    if tint: im = Image.fromarray((np.asarray(im).astype(np.float32) * np.array(tint, np.float32)).clip(0, 255).astype(np.uint8))
    return im
@functools.lru_cache(64)
def radial(cx, cy, r0, r1):
    yy, xx = np.mgrid[0:H:4, 0:W:4]; dd = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2); a = np.clip((dd - r0) / max(1, r1 - r0), 0, 1)
    return Image.fromarray((a * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
def dark(img, strength=0.8, cx=960, cy=540, r0=250, r1=1100, col=(0, 0, 4)):
    m = radial(int(cx / 20) * 20, int(cy / 20) * 20, r0, r1).point(lambda v: int(v * strength)); img.paste(Image.new("RGB", (W, H), col), (0, 0), m)
def glow(img, cx, cy, r, col, a):
    m = ImageOps.invert(radial(int(cx / 20) * 20, int(cy / 20) * 20, 0, r)).point(lambda v: int(v * a)); img.paste(Image.new("RGB", (W, H), col), (0, 0), m)
def wash(img, col, a):
    if a > 0.003: img.paste(Image.blend(img.convert("RGB"), Image.new("RGB", (W, H), col), min(1, a)), (0, 0))
def rain(img, T, n=260, a=110):
    rnd = random.Random(int(T * 30)); d = ImageDraw.Draw(img, "RGBA")
    for _ in range(n):
        x = rnd.uniform(-200, W); y = rnd.uniform(-100, H); l = rnd.uniform(40, 110); d.line((x, y, x + l * .25, y + l), fill=(200, 215, 255, a), width=2)
def flick(T, amt=0.1): return amt * (0.5 + 0.5 * math.sin(T * 23) * math.sin(T * 7.3))
@functools.lru_cache(1)
def paper():
    rng = np.random.default_rng(3); a = np.full((H, W, 3), (232, 218, 178), np.float32); a += rng.normal(0, 6, (H, W, 1)); im = Image.fromarray(np.clip(a, 0, 255).astype("uint8")).convert("RGBA")
    d = ImageDraw.Draw(im)
    for y in range(250, H - 60, 100): d.line((120, y, W - 120, y), fill=(140, 160, 200, 150), width=3)
    d.line((300, 60, 300, H - 40), fill=(210, 90, 90, 170), width=4)
    s2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(s2).ellipse((1380, 640, 1680, 900), outline=(150, 100, 50, 90), width=24); im.alpha_composite(s2.filter(ImageFilter.GaussianBlur(3)))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, H), outline=(70, 45, 15, 160), width=90); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(60))); return im
def page(img, T, title, lines, t0, t1, col=(110, 12, 12), size=118, under=None, sign=None):
    img.paste(paper().convert("RGB"), (0, 0)); d = ImageDraw.Draw(img)
    if title: d.text((340, 70), title, font=F("caveat", 110), fill=(30, 40, 110))
    full = sum(len(l) for l in lines); n = int(full * max(0, min(1, (T - t0) / max(.1, t1 - t0)))); y = 250 if title else 180
    for l in lines:
        s = l[:max(0, n)]; n -= len(l); d.text((340, y), s, font=F("caveat", size), fill=col)
        if under and l == under and n >= 0:
            w = F("caveat", size).getlength(l)
            for k in range(3): d.line((340, y + size + 6 + k * 9, 340 + w, y + size + 2 + k * 9), fill=col, width=5)
        y += int(size * 1.42)
    if sign and T > t1: d.text((1250, 900), sign, font=F("caveat", 76), fill=(40, 40, 70))
    wash(img, (60, 30, 0), 0.10 + flick(T, .06))
def cover(img, T, text=None, t0=0, t1=1, corner=None, z=1.0):
    img.paste(bgim("coz_noite", 0.35).filter(ImageFilter.GaussianBlur(8)) if False else Image.new("RGB", (W, H), (26, 16, 12)), (0, 0))
    cv = Image.new("RGBA", (760, 960), (0, 0, 0, 0)); d = ImageDraw.Draw(cv)
    d.rounded_rectangle((0, 0, 759, 959), 26, fill=(98, 28, 26), outline=(40, 10, 10), width=8)
    d.rectangle((0, 0, 70, 959), fill=(60, 16, 16)); d.rounded_rectangle((110, 40, 720, 920), 14, outline=(150, 90, 60), width=3)
    for k in range(18): d.line((35, 30 + k * 52, 35, 56 + k * 52), fill=(190, 150, 90), width=5)
    d.rounded_rectangle((150, 230, 690, 620), 10, fill=(236, 224, 190), outline=(60, 30, 20), width=4)
    if text:
        full = sum(len(l) for l in text); n = int(full * max(0, min(1, (T - t0) / max(.1, t1 - t0)))); y = 260
        for l in text: d.text((180, y), l[:max(0, n)], font=F("caveat", 96), fill=(110, 12, 12)); n -= len(l); y += 112
    if corner: d.text((500, 840), corner, font=F("caveat", 64), fill=(220, 190, 150))
    paste(img_rgba(img), cv, 960, 560, 1, z, 4)
    glow(img, 1300, 300, 900, (255, 170, 80), 0.16 + flick(T, .08)); dark(img, 0.85, 960, 540, 380, 1150)
def img_rgba(img): return img
def chinelos(img, T, flip, cx=960, cy=620, s=1.0, floor=(92, 60, 42), hand=0.0):
    img.paste(Image.new("RGB", (W, H), floor), (0, 0)); d = ImageDraw.Draw(img)
    for k in range(-2, 14): d.line((k * 190, 0, k * 190 - 240, H), fill=tuple(int(v * .78) for v in floor), width=6)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    pup.chinelo(c, cx - 190 * s, cy + 10, 520 * s, -0.22, 0.0); pup.chinelo(c, cx + 190 * s, cy, 520 * s, 0.25, flip)
    if hand > 0:
        hx = 1900 - 620 * hand; pup.limb(c, [(2100, 1000), (hx + 80, cy + 60)], pup.rgb((36, 30, 34)), 110); pup.ell(c, hx + 40, cy + 40, 62, 56); pup.fs(c, (222 / 255, 172 / 255, 132 / 255), 7)
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy(); img.paste(Image.fromarray(a[:, :, [2, 1, 0, 3]], "RGBA"), (0, 0), Image.fromarray(a[:, :, 3]))
def phone(img, T, mode, t):
    ph = Image.new("RGBA", (540, 1000), (0, 0, 0, 0)); d = ImageDraw.Draw(ph); d.rounded_rectangle((0, 0, 539, 999), 60, fill=(14, 14, 16), outline=(70, 70, 76), width=6)
    d.rounded_rectangle((22, 22, 517, 977), 44, fill=(232, 236, 240) if mode == "loc" else (18, 22, 30))
    if mode == "loc":
        for k in range(9): d.line((22, 120 + k * 95, 517, 90 + k * 95), fill=(205, 212, 220), width=14 if k % 3 == 0 else 5)
        for k in range(6): d.line((60 + k * 90, 22, 100 + k * 90, 977), fill=(205, 212, 220), width=14 if k % 2 else 5)
        d.rounded_rectangle((40, 40, 500, 110), 20, fill=(255, 255, 255)); d.text((270, 75), "Localização da família", font=fI(30), fill=(40, 40, 50), anchor="mm")
        r = 20 + 8 * math.sin(t * 6); px, py = 330, 420; d.ellipse((px - 60 - r, py - 60 - r, px + 60 + r, py + 60 + r), fill=(214, 28, 36, 60))
        d.polygon([(px - 34, py - 30), (px + 34, py - 30), (px, py + 44)], fill=RED); d.ellipse((px - 40, py - 84, px + 40, py - 4), fill=RED); d.ellipse((px - 16, py - 60, px + 16, py - 28), fill=WHITE)
        d.ellipse((110, 800, 150, 840), fill=(40, 110, 240), outline=WHITE, width=5); d.text((165, 808), "Você · sítio", font=fI(24), fill=(40, 40, 50))
        if t > 1.2:
            d.rounded_rectangle((40, 560, 500, 760), 24, fill=(255, 255, 255), outline=(200, 200, 205), width=3)
            d.text((60, 580), "Mãe", font=fI(44), fill=(20, 20, 26)); d.text((60, 640), "Padaria do Centro", font=fI(30), fill=(70, 70, 80)); d.text((60, 690), "40 km de você · agora", font=fI(30), fill=RED)
    else:
        d.ellipse((190, 150, 350, 310), fill=(128, 30, 32)); d.text((270, 230), "M", font=F("anton", 100), fill=WHITE, anchor="mm")
        d.text((270, 380), "Mãe", font=fI(64), fill=WHITE, anchor="mm")
        if mode == "ring": d.text((270, 450), "chamando" + "." * (1 + int(t * 3) % 3), font=fI(32), fill=(170, 175, 185), anchor="mm")
        else:
            d.text((270, 450), f"00:{int(t):02d}", font=fI(34), fill=(120, 230, 140), anchor="mm")
            for k in range(21): hh = 10 + 60 * abs(math.sin(t * 9 + k * 0.9)) * (0.4 + 0.6 * abs(math.sin(k * 1.7))); d.rounded_rectangle((70 + k * 19, 610 - hh, 82 + k * 19, 610 + hh), 6, fill=(120, 230, 140))
        d.ellipse((215, 800, 325, 910), fill=RED)
    paste(img, ph, 960, 560, 1, 1.0, -3)

# ---------------- quadro ----------------
MS = {"A": (0, 1), "B": (.22, 1.05), "C": (.5, 1.0), "D": (.9, 1.05), "E": (.45, .8), "F": (.25, .65), "G": (.18, .95), "H": (.4, .95), "X": (0, 1)}
def lipm(k, T):
    for a, b, v in LIPS.get(k, []):
        if a <= T < b: return MS[v]
    return None
class Fr:
    def __init__(s, T): s.T = T; s.img = None; s.surf = None; s.z = 1; s.cx = 960; s.cy = 540
    def bg(s, name, z=1.0, cx=960, cy=540, shake=0, **kw):
        z = max(1.0, z); w, h = W / z, H / z; cx = min(max(cx, w / 2), W - w / 2) + math.sin(s.T * 63) * shake / z; cy = min(max(cy, h / 2), H - h / 2) + math.cos(s.T * 57) * shake / z
        cx = min(max(cx, w / 2), W - w / 2); cy = min(max(cy, h / 2), H - h / 2); s.z, s.cx, s.cy = z, cx, cy
        s.img = bgim(name, **kw).crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((W, H), Image.BILINEAR).convert("RGBA"); return s
    def blank(s, col=(0, 0, 0)): s.img = Image.new("RGBA", (W, H), col + (255,)); s.z, s.cx, s.cy = 1, 960, 540; return s
    def ctx(s):
        if s.surf is None:
            s.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); s.c = cairo.Context(s.surf); s.c.translate(W / 2, H / 2); s.c.scale(s.z, s.z); s.c.translate(-s.cx, -s.cy)
        return s.c
    def ch(s, name, x, y, sc, expr, talk=None, tilt=0, long=False, flip=False, blink=True, look=None, body=True, off=0.0):
        p = dict(C.EXP[expr]) if isinstance(expr, str) else dict(expr)
        if blink and p["glint"] < .3 and p["monster"] < .5 and p["eye_open"] > .3:
            u = (s.T + off + hash(name) % 7 * .37) % 3.6
            if u < .16: p["eye_open"] *= abs(u - .08) / .08
        if look: p["look_x"], p["look_y"] = look
        C.draw(s.ctx(), name, p, x, y, sc, s.T + off, lipm(talk, s.T) if talk else None, tilt, long, flip, body)
    def dog(s, x, y, sc, growl=0.0, wag=0.0, look=1): pup.caramelo(s.ctx(), x, y, sc, s.T, growl, wag, look)
    def flush(s, tint=(1, 1, 1)):
        if s.surf is None: return
        a = np.ndarray((H, W, 4), np.uint8, s.surf.get_data()).copy(); rgb = a[:, :, [2, 1, 0]]
        if tint != (1, 1, 1): rgb = (rgb.astype(np.float32) * np.array(tint, np.float32)).clip(0, 255).astype(np.uint8)
        s.img.alpha_composite(Image.fromarray(np.dstack([rgb, a[:, :, 3]]), "RGBA")); s.surf = None
def ex(a, b, u): return C.lerp(C.EXP[a] if isinstance(a, str) else a, C.EXP[b] if isinstance(b, str) else b, ease(u))
WARM = (1.0, .9, .8); NIGHT = (.72, .6, .58); DARKT = (.5, .46, .55); DAY = (1, .98, .94)
def tag(img, s, t, col=RED, fg=WHITE, y=120):
    el = Image.new("RGBA", (int(F("anton", 56).getlength(s) + 60), 84), col + (255,)); ImageDraw.Draw(el).text((30, 6), s, font=F("anton", 56), fill=fg); paste(img, el, W / 2, y, 1, back(t / .25))
def timer(img, T, g0, g1, cy=930):
    left = 6 - int((T - g0) / ((g1 - g0) / 6)); frac = ((T - g0) % 1.0); d = ImageDraw.Draw(img); cx, R = W / 2, 70
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(10, 10, 12), outline=WHITE, width=7); d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * (1 - frac), fill=RED, width=12)
    paste(img, Tx(str(max(1, left)), 96, WHITE, 5), cx, cy - 4, 1, 1.0 + 0.25 * max(0, 1 - frac * 5))
def card(img, T, t, small, big, sub=None):
    img.paste(Image.new("RGB", (W, H), (10, 8, 8)), (0, 0)); d = ImageDraw.Draw(img)
    paste(img, Tx(small, 64, (200, 190, 170), 0, "bebas"), W / 2, 400, min(1, t / .4)); w = int(700 * ease(t / .6)); d.rectangle((W / 2 - w / 2, 452, W / 2 + w / 2, 458), fill=RED)
    paste(img, Tx(big, 150, WHITE, 0), W / 2, 570, min(1, max(0, (t - .3) / .4)))
    if sub: paste(img, Tx(sub, 70, (200, 60, 60), 0, "caveat"), W / 2, 720, min(1, max(0, (t - .7) / .4)))
@functools.lru_cache(1)
def DOG():
    im = Image.open(D + "dogcut.png").convert("RGBA"); return im.resize((int(im.width * 620 / im.height), 620), Image.LANCZOS)
def knocks(t, t0, n=3, gap=.3): return any(0 <= t - t0 - k * gap < .12 for k in range(n))
