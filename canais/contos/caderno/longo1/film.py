"""O CADERNO DA VÓ — Página 1 (LONGO 16:9). Cenários do usuário (bgu/), elenco vetorial (chars.py), câmera, luz, legendas."""
import sys, json, re, math, difflib, unicodedata, subprocess, functools, random
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont, ImageOps
sys.path.insert(0, "/home/claude/longo1"); sys.path.insert(0, "/home/claude/cad1"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import chars as C, pup
from fonts import F
D = "/home/claude/longo1/"; W, H, FPS = 1920, 1080, 30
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
LBL_K = {"c2": ("NA PORTA", CYAN), "g4": ("NA PORTA", CYAN), "c4": ("DA COZINHA", (240, 130, 170)), "g5": ("DA COZINHA", (240, 130, 170)), "d4": ("NA COZINHA…", CYAN),
         "d7": ("DO QUINTAL", (240, 130, 170)), "d11": ("NO TELEFONE", (240, 130, 170)), "b4": ("“MÃE”", CYAN), "h7": ("MÃE?", CYAN), "g6": ("NA PORTA", RED)}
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
@functools.lru_cache(40)
def bgim(name, dim=1.0, tint=None, mirror=False, sat=1.0):
    im = Image.open(D + f"bgu/{name}.png").convert("RGB").resize((W, H), Image.LANCZOS)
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

# ---------------- cenas ----------------
def two_faces(F_, T, monA=None, lunge=0.0, mirrors=False, flipB=False):
    F_.blank((6, 4, 8)); img = F_.img; img.paste(Image.new("RGB", (W // 2, H), (40, 6, 8)), (0, 0)); img.paste(Image.new("RGB", (W // 2, H), (8, 14, 30)), (W // 2, 0))
    if mirrors:
        d = ImageDraw.Draw(img)
        for cx in (480, 1440): d.ellipse((cx - 330, 110, cx + 330, 870), fill=(30, 34, 44), outline=(150, 110, 50), width=22)
    eA = monA if monA is not None else "neutro"; s = 2.5 * (1 + 2.4 * lunge); xa = 480 + 480 * min(1, lunge * 1.4)
    F_.ch("rose", 1440, 470, 2.5, "inquieto" if mirrors else "neutro", flip=flipB, body=not mirrors or True, off=1.3)
    F_.ch("rose", xa + (math.sin(T * 90) * 30 * lunge), 470 + 120 * lunge, s, eA, blink=monA is None, off=0.2)
    F_.flush((.95, .85, .85))
    if mirrors:
        m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
        for cx in (480, 1440): d.ellipse((cx - 320, 120, cx + 320, 860), fill=255)
        if lunge == 0: img.paste(Image.new("RGB", (W, H), (6, 4, 8)), (0, 0), ImageOps.invert(m)); d2 = ImageDraw.Draw(img); [d2.ellipse((cx - 330, 110, cx + 330, 870), outline=(150, 110, 50), width=22) for cx in (480, 1440)]
    dark(img, .6, 960, 520, 500, 1300)
def S(k):
    def deco(f): SC[k] = f; return f
    return deco
SC = {}
@S("c1")
def _(F_, T, t, d):
    kn = knocks(t, 1.7); F_.bg("porta", lz(t, d, 1.15, 1.5), 839, 560, shake=10 if kn else 0, dim=.7); dark(F_.img, .8, 960, 560, 300, 1000)
    if t > .2: tag(F_.img, "03:00", t - .2)
    for j in range(3):
        if t > 1.7 + j * .3: paste(F_.img, Tx("TOC", 130), 700 + j * 260, 330 - j * 30, 1, 1, (-8, 6, -4)[j])
@S("c2")
def _(F_, T, t, d):
    F_.bg("porta", lz(t, d, 1.5, 1.9), 839, 600, dim=.7); d2 = ImageDraw.Draw(F_.img, "RGBA")
    for sx in (-1, 1): x = 960 + sx * 70 * F_.z / 1.5; y = 540 + (832 - F_.cy) * F_.z; d2.ellipse((x - 60, y - 12, x + 60, y + 12), fill=(0, 0, 0, 200))
    dark(F_.img, .8, 960, 600, 300, 1000)
@S("c3")
def _(F_, T, t, d): F_.bg("corredor", lz(t, d, 1.0, 1.3), 999, 482, dim=.8); dark(F_.img, .7, 999, 480, 300, 1100)
@S("c4")
def _(F_, T, t, d):
    F_.bg("corredor", lz(t, d, 1.3, 1.9), 999, 500, dim=.8); glow(F_.img, 960, 500, 420, (255, 190, 120), .25); F_.ch("rose", 999, 421, .3, "medo", talk="c4", long=True); F_.flush(NIGHT); dark(F_.img, .7, 999, 480, 300, 1100)
@S("c5")
def _(F_, T, t, d):
    tr = wt("c5", "pra", 7.5)
    if T < tr - .1:
        g = ease((T - wt("c5", "so", 5)) / 1.5) if T > wt("c5", "so", 5) else 0; two_faces(F_, T, monA=ex("neutro", "disf1", g) if g > 0 else None)
        paste(F_.img, Tx("SÓ UMA É A SUA MÃE", 110), W / 2, 120, min(1, max(0, (T - wt("c5", "so", 5)) / .3)))
    else:
        u = T - tr; F_.blank((0, 0, 0)); wash(F_.img, (255, 255, 255), max(0, 1 - u / .25))
        paste(F_.img, Tx("UMA SEMANA ANTES", 170), W / 2, 540, min(1, u / .4), 1 + .04 * u)
@S("TITLE")
def _(F_, T, t, d):
    F_.blank(); cover(F_.img, T, ["O Caderno", "da Vó"], SEG["TITLE"][0] + .2, SEG["TITLE"][0] + 1.6, z=lz(t, d, .95, 1.05))
    paste(F_.img, Tx("PÁGINA 1", 80, YEL, 8, "bebas"), W / 2, 90, min(1, max(0, (t - 1.8) / .4))); paste(F_.img, Tx("CHINELO VIRADO", 120, WHITE, 10), W / 2, 990, min(1, max(0, (t - 2.2) / .4)))
for k, (a, b, sub) in {"CH1": ("CAPÍTULO 1", "O CADERNO", None), "CH2": ("CAPÍTULO 2", "A SEMANA", None), "CH3": ("CAPÍTULO 3", "DONA ZEFA", None),
                       "CH4": ("CAPÍTULO 4", "TRÊS DA MANHÃ", None), "CH5": ("EPÍLOGO", "DE MANHÃ", None)}.items():
    SC[k] = (lambda a, b, sub: lambda F_, T, t, d: (F_.blank(), card(F_.img, T, t, a, b, sub)))(a, b, sub)
@S("a1")
def _(F_, T, t, d):
    td = wt("a1", "domingo", 4.5)
    if T < td - .2:
        F_.blank((14, 10, 10)); im = F_.img; d2 = ImageDraw.Draw(im); d2.ellipse((960 - 300, 80, 960 + 300, 900), fill=(70, 52, 40), outline=(120, 84, 40), width=26)
        F_.ch("vo", 960, 430, lz(t, 5, 2.0, 2.15), "leve", blink=False); F_.flush((.95, .8, .62))
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse((960 - 288, 92, 960 + 288, 888), fill=255); bgc = Image.new("RGB", (W, H), (14, 10, 10)); im.paste(bgc, (0, 0), ImageOps.invert(m))
        d2 = ImageDraw.Draw(im); d2.ellipse((960 - 300, 80, 960 + 300, 900), outline=(120, 84, 40), width=26); d2.polygon([(660, 240), (860, 80), (900, 110), (680, 290)], fill=(8, 8, 8))
        glow(im, 1500, 700, 600, (255, 170, 80), .2 + flick(T)); dark(im, .7, 960, 500, 500, 1200); rain(im, T, 80, 50)
    else:
        u = T - td + .2; F_.bg("estrada", lz(u, 6, 1.0, 1.25), 1100, 520, sat=.8, dim=.85); rain(F_.img, T, 200, 80); tag(F_.img, "INTERIOR DE MINAS · DOMINGO", u, INK, WHITE)
@S("a2")
def _(F_, T, t, d): F_.bg("casa", lz(t, d, 1.0, 1.7), lz(t, d, 960, 520), lz(t, d, 540, 790))
@S("a3")
def _(F_, T, t, d):
    F_.bg("casa", 1.15, 1000, 520); F_.ch("kid", 560, 600, 1.75, "triste", look=(.6, -.2)); F_.ch("rose", 1330, 520, 2.0, ex("triste", "leve", t / 2), talk="a3", look=(-.5, .1)); F_.flush(DAY)
@S("a4")
def _(F_, T, t, d):
    te = wt("a4", "espelhos", 6.5)
    if T < te - .4: F_.bg("coz_dia", lz(t, 7, 1.25, 1.05), lz(t, 7, 600, 1100), 520)
    else:
        u = T - te + .4; F_.bg("sala_cob", lz(u, 3.5, 1.0, 1.6), 1290, 480, dim=.9); wash(F_.img, (0, 0, 0), max(0, .5 - u))
@S("a5")
def _(F_, T, t, d):
    tc = wt("a5", "capa", 3.5)
    if T < tc - .2: F_.bg("coz_dia", lz(t, 4, 1.2, 1.35), 900, 600); F_.ch("kid", 760, 600, 2.0, ex("neutro", "inquieto", (t - 1.5) / 1.5), look=(.5, .6)); F_.flush(DAY)
    else: F_.blank(); cover(F_.img, T, None, z=lz(T - tc, 3, .9, 1.0))
@S("a6")
def _(F_, T, t, d): F_.blank(); a, b = SEG["a6"]; cover(F_.img, T, ["Não deixe", "a sua mãe", "ler isso."], a + .2, b - .3, z=lz(t, d, 1.0, 1.12))
@S("a7")
def _(F_, T, t, d):
    a, b = SEG["a7"]; t1 = wt("a7", "nao", 2); t2 = wt("a7", "primeira", 9)
    if T < t2 - .2: F_.blank(); page(F_.img, T, "Crendices", ["Não assobiar de noite.", "Não varrer a casa depois", "   que escurece.", "Cobrir o espelho", "   quando relampeja."], t1, t2 - .6, (25, 25, 60), 104)
    else: F_.blank(); page(F_.img, T, "Página 1", [], 0, 1)
@S("a8")
def _(F_, T, t, d): a, b = SEG["a8"]; F_.blank(); page(F_.img, T, "Página 1", ["Chinelo virado,", "a mãe some.", "Desvira antes das três."], a + .1, b - .2, under="a mãe some.", sign="— Vó Cida")
@S("a9")
def _(F_, T, t, d):
    tm = wt("a9", "mas", 3.5)
    if T < tm - .1: F_.bg("coz_dia", 1.4, 700, 560); F_.ch("kid", 900, 560, 2.2, "sorrindo"); F_.flush(DAY)
    else:
        u = T - tm; F_.bg("coz_dia", lz(u, 3.5, 1.3, 1.6), 1300, 480); F_.ch("rose", 1250, 520, 1.8, ex("neutro", "medo", (u - .8) / 1.2), look=(-.6, .5)); F_.flush(DAY)
@S("a10")
def _(F_, T, t, d): F_.bg("coz_dia", 1.6, 1300, 480); F_.ch("rose", 1250, 520, 1.8, ex("medo", "brava", (T - wt("a10", "guarda", 3)) / .6), talk="a10", look=(-.5, .3)); F_.flush(DAY)
@S("a11")
def _(F_, T, t, d): F_.bg("coz_dia", lz(t, d, 1.6, 2.0), 1300, 440); F_.ch("rose", 1250, 520, lz(t, d, 1.8, 2.0), "medo", look=(0, .6)); F_.flush(DAY); dark(F_.img, .35 * ease(t / 3), 960, 500, 400, 1200)
@S("b1")
def _(F_, T, t, d):
    tv = wt("b1", "virou", 3.2)
    if T < tv - .3: F_.bg("quarto", lz(t, 4, 1.0, 1.25), 760, 600); F_.ch("kid", 1420, 640, 1.7, "leve", look=(-.6, .6)); F_.flush(NIGHT)
    else: F_.blank(); chinelos(F_.img, T, ease((T - tv) / .5), s=lz(T - tv, 4, .9, 1.05), hand=max(0, 1 - (T - tv) / .8) if T - tv < .8 else 0); glow(F_.img, 600, 300, 900, (120, 140, 255), .12); dark(F_.img, .8, 960, 600, 300, 1000)
@S("b2")
def _(F_, T, t, d):
    tm = wt("b2", "ate", 1.6)
    F_.bg("quarto", 1.1, 900, 520, dim=1.0 if T < tm else 1.0)
    if T < tm: dark(F_.img, .6 + .3 * ease(t / 1.5), 960, 540, 200, 900)
    else: wash(F_.img, (255, 240, 210), max(0, .9 - (T - tm) * 1.2) + .12)
@S("b3")
def _(F_, T, t, d):
    tv = wt("b3", "tambem", 3)
    if T < tv - .5: F_.bg("coz_dia", lz(t, 3, 1.0, 1.5), 1700, 760)
    else: F_.blank(); chinelos(F_.img, T, 1.0, s=lz(T - tv, 4, .95, 1.1), floor=(150, 96, 62)); wash(F_.img, (255, 220, 150), .1); dark(F_.img, .45, 960, 600, 400, 1200)
@S("b4")
def _(F_, T, t, d): F_.bg("coz_dia", 1.25, 1150, 500); F_.ch("rose", 1150, 500, 2.0, "disf0", talk="b4", blink=False); F_.flush(DAY)
@S("b5")
def _(F_, T, t, d):
    F_.bg("coz_dia", lz(t, d, 1.15, 1.3), 900, 520); F_.ch("rose", 1420, 470, 1.7, "disf0", blink=False, look=(-.8, .2)); F_.ch("kid", 600, 600, 2.1, ex("neutro", "inquieto", t / 2), look=(.7, 0)); F_.flush(DAY)
@S("b6")
def _(F_, T, t, d):
    F_.bg("coz_dia", lz(t, d, 1.3, 1.9), 1150, 440, sat=lz(t, d, 1, .6)); F_.ch("rose", 1150, 480, lz(t, d, 1.9, 2.1), ex("disf0", "disf1", (t - 2.5) / 2.5), blink=False); F_.flush(DAY); dark(F_.img, .5 * ease(t / 4), 1150, 480, 350, 1100)
@S("d1")
def _(F_, T, t, d): F_.bg("quintal", lz(t, d, 1.0, 1.15), 960, 540, dim=.7, sat=.7); dark(F_.img, .4, 960, 540, 400, 1200)
@S("d2")
def _(F_, T, t, d): F_.bg("quintal", lz(t, d, 1.15, 2.2), lz(t, d, 900, 517), lz(t, d, 560, 740), dim=.75, sat=.7, shake=lz(t, d, 0, 3)); dark(F_.img, .5, 960, 560, 350, 1100)
@S("d3")
def _(F_, T, t, d):
    tn = wt("d3", "toda", 3)
    if T < tn - .2: F_.bg("coz_dia", 1.5, 1300, 760, sat=.5, dim=.85)
    else: F_.bg("coz_noite", lz(T - tn, 5, 1.0, 1.2), 960, 500); dark(F_.img, .5, 960, 500, 400, 1200); tag(F_.img, "00:47", T - tn)
@S("d4")
def _(F_, T, t, d):
    F_.bg("coz_noite", lz(t, d, 1.2, 1.6), 700, 480); F_.ch("rose", 560, 520, 1.6, "disf1", talk="d4", blink=False, tilt=.1 * math.sin(T * 1.2), look=(.8, 0)); F_.flush((.16, .13, .16)); dark(F_.img, .55, 700, 480, 350, 1100)
@S("d5")
def _(F_, T, t, d): F_.bg("corredor", 1.3, 700, 560, dim=.8); F_.ch("kid", 760, 620, 2.3, "medo", look=(.8, -.2)); F_.flush(NIGHT); dark(F_.img, .6, 760, 500, 350, 1100)
@S("d6")
def _(F_, T, t, d): F_.bg("banheiro", lz(t, d, 1.0, 1.2), 1000, 540); F_.ch("kid", 1150, 640, 1.8, "neutro", look=(-.3, .3)); F_.flush(WARM); tag(F_.img, "QUARTA-FEIRA", t, INK)
@S("d7")
def _(F_, T, t, d): F_.bg("banheiro", 1.2, 1000, 540); F_.ch("kid", 1150, 640, 1.8, ex("neutro", "leve", t / 1), look=(.9, -.4)); F_.flush(WARM)
@S("d8")
def _(F_, T, t, d):
    tp = wt("d8", "por", 1)
    if T < tp + .5: F_.bg("banheiro", 1.2, 1000, 540); F_.ch("kid", 1150, 640, 1.8, ex("leve", "inquieto", (T - tp) / .5), look=(-.9, .8)); F_.flush(WARM)
    else:
        u = T - tp - .5; F_.bg("porta", lz(u, 5, 1.6, 2.4), 839, 760, dim=.75); d2 = ImageDraw.Draw(F_.img, "RGBA"); y = 540 + (832 - F_.cy) * F_.z
        for sx in (-1, 1): x = 960 + (839 + sx * 60 - F_.cx) * F_.z; d2.ellipse((x - 45 * F_.z / 1.6, y - 14, x + 45 * F_.z / 1.6, y + 14), fill=(0, 0, 0, 230))
        dark(F_.img, .7, 960, 620, 300, 1000)
@S("d9")
def _(F_, T, t, d): F_.bg("banheiro", 1.4, 1000, 540, dim=.4); phone(F_.img, T, "loc", T - wt("d9", "ponto", 3) + 1.2)
@S("d10")
def _(F_, T, t, d): F_.bg("banheiro", 1.4, 1000, 540, dim=.4); phone(F_.img, T, "ring", t)
@S("d11")
def _(F_, T, t, d): F_.bg("banheiro", 1.4, 1000, 540, dim=.4); phone(F_.img, T, "call", t)
@S("d12")
def _(F_, T, t, d):
    F_.bg("coz_noite", lz(t, d, 1.1, 1.7), 760, 470); u = ease((t - 2.5) / 2); F_.ch("rose", 620, 520, 1.7, ex("neutro", "disf2", u), blink=False, look=(lz(t - 2.5, 1.5, -.9, .9), 0), tilt=.12 * u); F_.flush((.3 + .2 * u, .24, .27)); dark(F_.img, .5, 700, 480, 350, 1100)
MIR = (1322, 440)
def mirror_scene(F_, T, z, refl, real="neutro", circ=0):
    F_.bg("sala_esp", z, 1050, 470, dim=.95); c = F_.ctx(); c.save(); c.rectangle(1196, 222, 258, 430); c.clip(); c.set_source_rgb(.16, .12, .1); c.paint()
    F_.ch("rose", MIR[0], MIR[1] + 20, 1.05, refl, blink=False, off=.7); c.restore(); F_.flush((.8, .68, .6))
    F_.ch("rose", 560, 560, 2.2, real, look=(.7, -.1)); F_.flush(WARM)
@S("e1")
def _(F_, T, t, d): mirror_scene(F_, T, lz(t, d, 1.0, 1.12), "neutro"); tag(F_.img, "QUINTA-FEIRA", t, INK)
@S("GAME1")
def _(F_, T, t, d):
    mirror_scene(F_, T, 1.12, "disf0"); paste(F_.img, Tx("O QUE TEM DE ERRADO?", 120, WHITE, 10), W / 2, 110, 1, back(t / .3)); timer(F_.img, T, *SEG["GAME1"])
@S("e2")
def _(F_, T, t, d):
    ta = wt("e2", "aquilo", 6); u = ease((T - ta) / 1.2) if T > ta else 0
    mirror_scene(F_, T, lz(t, d, 1.12, 1.5 if True else 1.12), ex("disf0", "disf2", u)); im = F_.img; d2 = ImageDraw.Draw(im)
    def scr(x, y): return 960 + (x - F_.cx) * F_.z, 540 + (y - F_.cy) * F_.z
    if T > wt("e2", "pinta", 3):
        for (x, y, r, col) in ((560 - 50 * 2.2, 560 + 22 * 2.2, 46, (60, 230, 90)), (MIR[0] - 50 * 1.05, MIR[1] + 20 + 22 * 1.05, 30, RED)):
            sx, sy = scr(x, y); r *= F_.z; d2.ellipse((sx - r, sy - r, sx + r, sy + r), outline=col, width=9)
        paste(im, Tx("A PINTA NÃO TROCOU DE LADO", 90, YEL, 9), W / 2, 110, 1, back((T - wt("e2", "pinta", 3)) / .3))
    if u > 0: dark(im, .55 * u, *scr(*MIR), 250, 900)
@S("e3")
def _(F_, T, t, d): F_.bg("sala_esp", 1.4, 700, 560, dim=.7); F_.ch("kid", 760, 620, 1.8, "medo"); F_.flush(NIGHT)
@S("f1")
def _(F_, T, t, d): F_.blank(); cover(F_.img, T, ["Não deixe", "a sua mãe", "ler isso."], 0, .1, corner="Zefa" if T > wt("f1", "nome", 3.5) - .3 else None, z=lz(t, d, 1.0, 1.25))
@S("f2")
def _(F_, T, t, d):
    F_.bg("zefa", lz(t, d, 1.0, 1.2), 960, 520); F_.ch("zefa", 1250, 520, 1.9, ex("neutro", "serio", (T - wt("f2", "quando", 3)) / 1), look=(-.6, .2)); F_.ch("kid", 520, 640, 1.8, "inquieto", look=(.7, -.1)); F_.flush(WARM); wash(F_.img, (0, 0, 0), flick(T, .08))
def zefa_close(F_, T, t, d, k, e0, e1, z0=1.3, z1=1.6):
    F_.bg("zefa", lz(t, d, z0, z1), 1150, 470); F_.ch("zefa", 1100, 500, lz(t, d, 1.7, 1.8), ex(e0, e1, t / d), talk=k, look=(-.3, .1)); F_.flush(WARM); wash(F_.img, (0, 0, 0), flick(T, .1)); dark(F_.img, .5, 1050, 480, 400, 1200)
SC["f3"] = lambda F_, T, t, d: zefa_close(F_, T, t, d, "f3", "serio", "inquieto")
SC["f3b"] = lambda F_, T, t, d: zefa_close(F_, T, t, d, "f3b", "triste", "triste", 1.6, 1.7)
@S("f4")
def _(F_, T, t, d):
    tn = wt("f4", "nao", 9)
    if wt("f4", "antes", 3) - .2 < T < wt("f4", "todos", 7) + 1.2: F_.blank(); chinelos(F_.img, T, 1 - ease((T - wt("f4", "desvira", 5)) / .5), floor=(70, 44, 32)); glow(F_.img, 1400, 300, 900, (255, 170, 80), .15 + flick(T)); dark(F_.img, .75, 960, 600, 300, 1000); tag(F_.img, "ANTES DAS 3:00", T - wt("f4", "antes", 3))
    else: zefa_close(F_, T, t, d, "f4", "brava", "medo", 1.5, 1.9)
SC["f5"] = lambda F_, T, t, d: (zefa_close(F_, T, t, d, "f5", "serio", "serio", 1.9, 2.3), dark(F_.img, .4, 1050, 480, 300, 900))
@S("f6")
def _(F_, T, t, d): F_.bg("estrada", lz(t, d, 1.3, 1.0), 1100, 520, dim=lz(t, d, .6, .3), tint=(.8, .8, 1.1)); rain(F_.img, T, 120, 60)
def storm(img, T): rain(img, T, 320, 120); wash(img, (220, 230, 255), .75 if (T * 1.0 % 4.3) < .08 or 0.2 < (T % 4.3) < .26 else 0)
@S("g1")
def _(F_, T, t, d):
    tl = wt("g1", "luz", 4.5) + .5
    F_.bg("casa", lz(t, d, 1.0, 1.2), 900, 500, dim=.35 if T < tl else .16, tint=(.7, .8, 1.25)); storm(F_.img, T)
    if T < tl: glow(F_.img, 1010, 560, 150, (255, 190, 110), .3)
    tag(F_.img, "02:50", T - wt("g1", "duas", 3), INK)
@S("g2")
def _(F_, T, t, d):
    ts = [wt("g2", "quarto", 3), wt("g2", "banheiro", 4.2), wt("g2", "sala", 5.2)]; tf = wt("g2", "faltava", 6.5)
    if T < ts[0] - .5: F_.bg("quarto", 1.3, 800, 600, dim=.3, tint=(.7, .8, 1.2)); F_.ch("kid", 900, 620, 2.2, "medo"); F_.flush(DARKT); glow(F_.img, 960, 700, 500, (255, 240, 200), .2)
    elif T < tf - .2:
        n = sum(1 for x in ts if T >= x - .5); t0 = ts[n - 1] - .5; F_.blank(); chinelos(F_.img, T, 1 - ease((T - t0 - .25) / .35), floor=((60, 40, 30), (70, 66, 62), (80, 40, 34))[n - 1], hand=1)
        glow(F_.img, 960, 600, 520, (255, 240, 200), .22); dark(F_.img, .92, 960, 600, 260, 700); paste(F_.img, Tx(f"{n}/4", 150, YEL, 10), 1650, 170); wash(F_.img, (255, 255, 255), max(0, .5 - (T - t0) * 4))
    else: F_.blank(); F_.ch("kid", 960, 560, 3.0, "pavor"); F_.flush(DARKT); glow(F_.img, 960, 900, 600, (255, 240, 200), .18); dark(F_.img, .8, 960, 520, 300, 900); paste(F_.img, Tx("3/4", 150, RED, 10), 1650, 170)
@S("g2b")
def _(F_, T, t, d):
    F_.bg("quarto", lz(t, d, 1.0, 1.5), lz(t, d, 960, 700), 620, dim=.32, tint=(.7, .8, 1.2), mirror=True); fx = 600 + 500 * math.sin(t * .8); glow(F_.img, fx, 650, 420, (255, 240, 200), .3); dark(F_.img, .85, fx, 650, 250, 800)
    if int(T * 1.0 % 4.3 * 10) == 0: wash(F_.img, (200, 215, 255), .5)
@S("g3")
def _(F_, T, t, d):
    F_.blank((2, 2, 4)); im = F_.img; d2 = ImageDraw.Draw(im); d2.rounded_rectangle((560, 330, 1360, 750), 50, fill=(18, 18, 22), outline=(60, 60, 66), width=10); glow(im, 960, 540, 600, (255, 30, 10), .35)
    paste(im, text_el("3:00", "anton", 330, (255, 40, 24), 0), 960, 540)
@S("g4")
def _(F_, T, t, d):
    kn = knocks(t, .0); F_.bg("porta", lz(t, d, 1.4, 1.8), 839, 600, shake=10 if kn else 0, dim=.55, tint=(.85, .85, 1.1)); d2 = ImageDraw.Draw(F_.img, "RGBA"); y = 540 + (832 - F_.cy) * F_.z
    for sx in (-1, 1): x = 960 + (839 + sx * 60 - F_.cx) * F_.z; d2.ellipse((x - 50, y - 14, x + 50, y + 14), fill=(0, 0, 0, 230))
    dark(F_.img, .8, 960, 600, 300, 1000)
    for j in range(3):
        if t > j * .3 and t < 1.6: paste(F_.img, Tx("TOC", 130), 700 + j * 260, 300 - j * 30, 1, 1, (-8, 6, -4)[j])
@S("g5")
def _(F_, T, t, d):
    F_.bg("corredor", lz(t, d, 1.4, 2.0), 999, 500, dim=.55, tint=(.85, .85, 1.1)); glow(F_.img, 960, 500, 380, (255, 190, 120), .3); F_.ch("rose", 999, 421, .3, "pavor", talk="g5", long=True); F_.flush(NIGHT); dark(F_.img, .75, 999, 480, 280, 1000)
@S("g6")
def _(F_, T, t, d):
    bang = any(0 <= t - k * .42 < .18 for k in range(8)); F_.bg("porta", 1.6 + .03 * math.sin(T * 40), 839, 600, shake=34 if bang else 5, dim=.6, tint=(1.3, .55, .5)); im = F_.img; d2 = ImageDraw.Draw(im, "RGBA")
    glow(im, 960, 880, 700, (255, 20, 10), .5); rnd = random.Random(1)
    for k in range(min(7, int(t / .42) + 1)):
        x, y = rnd.uniform(700, 1200), rnd.uniform(250, 800); pts = [(x, y)] + [(x + rnd.uniform(-90, 90), y + rnd.uniform(-110, 110)) for _ in range(3)]; d2.line(pts, fill=(8, 3, 3, 255), width=8)
        paste(im, Tx("BAM!", 150, RED, 10), (420, 1500, 520, 1400, 960, 300, 1600)[k], (300, 380, 780, 760, 200, 560, 600)[k], 1, 1, (-10, 8, -5, 12, 0, 6, -8)[k])
    dark(im, .6, 960, 600, 400, 1100)
@S("g7")
def _(F_, T, t, d):
    tq = wt("g7", "qual", 5.5)
    if T < wt("g7", "pegou", 2.3):
        F_.bg("quarto", 1.5, 800, 600, dim=.3, tint=(.7, .8, 1.2)); F_.ch("kid", 900, 620, 2.4, "pavor"); F_.flush(DARKT); wash(F_.img, (255, 0, 0), .08 + .08 * math.sin(T * 12))
    elif T < tq - .2:
        F_.blank((6, 4, 8)); im = F_.img; d2 = ImageDraw.Draw(im); u = ease((T - wt("g7", "pegou", 2.3)) / .5); cy = 500 + (1 - u) * 600
        d2.rounded_rectangle((920, cy + 300, 1000, cy + 700), 30, fill=(110, 80, 40)); d2.ellipse((960 - 340, cy - 340, 960 + 340, cy + 340), fill=(40, 46, 60), outline=(150, 110, 50), width=26)
        d2.ellipse((960 - 250, cy - 280, 960 - 60, cy - 120), fill=(70, 80, 100)); glow(im, 960, 500, 800, (255, 240, 200), .12)
    else: two_faces(F_, T, mirrors=True, flipB=True)
    if T >= tq - .2: gm_over(F_.img, T, tq - .2)
def gm_over(img, T, t0):
    paste(img, Tx("QUAL É A SUA MÃE?", 110, WHITE, 10), W / 2, 70, 1, back((T - t0) / .3))
    for x, s in ((480, "A · NA PORTA"), (1440, "B · NA COZINHA")): paste(img, Tx(s, 50, YEL, 7), x, 902)
@S("GAME2")
def _(F_, T, t, d): two_faces(F_, T, mirrors=True, flipB=True); gm_over(F_.img, T, 0); timer(F_.img, T, *SEG["GAME2"], cy=560)
@S("g8")
def _(F_, T, t, d):
    tn = wt("g8", "porta", 2.5); u = ease((T - tn) / .7) if T > tn else 0; two_faces(F_, T, monA=ex("neutro", "monstro", u) if u > 0 else None, mirrors=True, flipB=True); im = F_.img; gm_over(im, T, 0); d2 = ImageDraw.Draw(im)
    if T > wt("g8", "pinta", .6):
        x, y = 1440 + 50 * 2.5, 470 + 22 * 2.5; d2.ellipse((x - 60, y - 60, x + 60, y + 60), outline=(60, 230, 90), width=10); paste(im, Tx("TROCOU", 60, (60, 230, 90), 8), x + 20, y + 110)
    if T > tn - .5:
        x, y = 480 - 50 * 2.5, 470 + 22 * 2.5; d2.ellipse((x - 60, y - 60, x + 60, y + 60), outline=RED, width=12); paste(im, Tx("NÃO TROCOU!", 80, WHITE, 10), 480, 770, 1, back((T - tn + .5) / .25), -5)
    wash(im, (255, 0, 0), .25 * max(0, 1 - (T - tn) * 4) if T > tn else 0)
@S("JUMP")
def _(F_, T, t, d):
    if t < 1.0:
        F_.blank((60, 0, 0)); F_.ch("rose", 960 + math.sin(T * 90) * 30, 420 + 160 * ease(t / .3), 2.5 + 3.8 * ease(t / .3), "monstro_grito", blink=False, tilt=.15); F_.flush(); wash(F_.img, (255, 255, 255), max(0, 1 - abs(t - .28) * 10)); dark(F_.img, .5, 960, 540, 500, 1200)
    else: F_.blank()
@S("g9")
def _(F_, T, t, d):
    tc = wt("g9", "achou", 4.5); td = wt("g9", "desvirou", 7)
    if T < tc - .2: F_.bg("corredor", 1.2 + (t * .9 % 1.2), 999, 500, shake=22, dim=.45, tint=(1.1, .7, .75)); dark(F_.img, .8, 960, 500, 250, 900)
    else:
        F_.blank(); chinelos(F_.img, T, 1 - ease((T - td + .1) / .3), floor=(46, 32, 28), hand=ease((T - tc) / .6), s=lz(T - tc, 3, .9, 1.1)); glow(F_.img, 960, 600, 520, (255, 240, 200), .22); dark(F_.img, .92, 960, 600, 260, 760)
        wash(F_.img, (255, 255, 255), max(0, 1 - (T - td) * 3) if T > td else 0); paste(F_.img, Tx("4/4", 150, (60, 230, 90), 10), 1650, 170, 1 if T > td else 0)
@S("g10")
def _(F_, T, t, d): F_.bg("quarto", lz(t, d, 1.3, 1.0), 900, 560, dim=lz(t, d, .12, .3), tint=(.7, .8, 1.2), mirror=True); dark(F_.img, .7, 960, 540, 300, 1100)
@S("h1")
def _(F_, T, t, d):
    F_.bg("quarto", lz(t, d, 1.2, 1.4), 1100, 700, tint=(1.15, 1.1, 1.0), dim=1.15, mirror=True, sat=.8); F_.ch("kid", 1000, 760, 2.2, "dormindo", tilt=.5); F_.flush(DAY); wash(F_.img, (255, 240, 200), .15 + max(0, .7 - t))
@S("h2")
def _(F_, T, t, d):
    F_.bg("quarto", lz(t, d, 1.4, 1.6), 1000, 560, tint=(1.15, 1.1, 1.0), dim=1.15, mirror=True, sat=.8); F_.ch("kid", 1150, 640, 1.6, ex("inquieto", "alivio", t / 1.5), look=(-.8, -.1), tilt=-.1)
    F_.ch("rose", 830, 540, 1.75, "chorando", talk="h2", look=(.7, .2), tilt=.1); F_.flush(DAY); wash(F_.img, (255, 240, 200), .12)
@S("h3")
def _(F_, T, t, d):
    F_.bg("coz_dia", lz(t, d, 1.0, 1.15), 900, 620); x = lz(t - 2.2, 2.2, 2300, 1300); F_.ch("kid", 560, 620, 1.9, "sorrindo", look=(.8, .5)); F_.flush(DAY); dg = DOG(); paste(F_.img, dg, x, 760 + abs(math.sin(T * 9)) * 22 * (1 if t < 4.6 else .3), 1, 1.0, 3 * math.sin(T * 9))
@S("h4")
def _(F_, T, t, d):
    tp = wt("h4", "dobrada", 3.5)
    if T < tp + 1.5: F_.bg("sala_cob", lz(t, 5, 1.0, 2.0), 1290, 500)
    else: F_.blank(); page(F_.img, T, None, [], 0, 1)
@S("h5")
def _(F_, T, t, d):
    a, b = SEG["h5"]; F_.blank(); page(F_.img, T, None, ["A Cuca não morre.", "Ela só troca de casa.", "E da próxima vez…", "ela vai fingir que é você."], a + .1, b - .2, size=124); wash(F_.img, (120, 0, 0), .25 * ease((T - wt("h5", "fingir", 7)) / 1))
@S("h6")
def _(F_, T, t, d):
    F_.bg("quarto", lz(t, d, 1.0, 1.15), 900, 540, dim=.8); F_.ch("rose", 1500, 520, 1.8, "leve", look=(-.7, .2)); F_.flush(NIGHT); dark(F_.img, .5, 900, 540, 400, 1200)
@S("h7")
def _(F_, T, t, d):
    F_.bg("quarto", lz(t, d, 1.15, 1.5), 1400, 480, dim=.8); F_.ch("rose", 1500, 520, lz(t, d, 1.8, 2.2), ex("leve", "disf0", t / 2), talk="h7", blink=False, look=(-.7, .2)); F_.flush(NIGHT); dark(F_.img, .55, 1400, 500, 350, 1100)
@S("h8")
def _(F_, T, t, d):
    tc = wt("h8", "chinelo", 2.6)
    if T < tc - .3: F_.bg("quarto", 1.5, 1400, lz(t, 2.4, 480, 900), dim=.8); F_.ch("rose", 1500, 520, 2.2, "disf0", blink=False, look=(-.7, .2)); F_.flush(NIGHT); dark(F_.img, .6, 1400, 500, 350, 1100)
    else:
        F_.blank(); chinelos(F_.img, T, 1.0, floor=(60, 40, 34), s=lz(T - tc, 3, .9, 1.15)); glow(F_.img, 500, 300, 900, (120, 140, 255), .12); dark(F_.img, .8, 960, 600, 300, 1000)
        if T > tc + 1.9: F_.blank(); F_.ch("rose", 960, 480, 4.2, "disf2", blink=False); F_.flush((.5, .3, .3)); dark(F_.img, .7, 960, 440, 250, 800)
@S("h9")
def _(F_, T, t, d):
    F_.blank(); page(F_.img, T, "Página 2", ["…"], SEG["h9"][0] + 2, SEG["h9"][0] + 3); paste(F_.img, Tx("QUEM A CUCA VAI FINGIR SER AGORA?", 96, WHITE, 10), W / 2, 620, 1, back(t / .3)); paste(F_.img, Tx("COMENTA AÍ", 110, YEL, 10), W / 2, 780, 1, back((t - .5) / .3))
@S("END")
def _(F_, T, t, d):
    F_.blank(); cover(F_.img, T, ["O Caderno", "da Vó"], 0, .1, z=.8); im = F_.img
    paste(im, Tx("PÁGINA 2 EM BREVE", 110, WHITE, 10), W / 2, 110, min(1, t / .4)); b = Image.new("RGBA", (620, 120), RED + (255,)); ImageDraw.Draw(b).text((310, 56), "INSCREVA-SE", font=F("anton", 84), fill=WHITE, anchor="mm"); paste(im, b, W / 2, 985, 1, back((t - .6) / .3))
    paste(im, text_el("história fictícia baseada no folclore · narração por IA · cenários e roteiro: Contos Sombrosos", "inter", 26, (220, 220, 220), 3), W / 2, 1060)
    paste(im, text_el("Música: Kevin MacLeod (incompetech.com) — CC BY 4.0", "inter", 26, (220, 220, 220), 3), 400, 40)

NOCAP = {"TITLE", "CH1", "CH2", "CH3", "CH4", "CH5", "GAME1", "GAME2", "JUMP", "END"}
HARD = {"c3", "TITLE", "a1", "a5", "b1", "b3", "d1", "d3", "d6", "d9", "e1", "f1", "f2", "g1", "g3", "g4", "g7", "g9", "h1", "h4", "h6"}
def frame(T):
    i = max([n for n, s in enumerate(SEGS) if T >= s[2]] or [0]); k, sp, a, b = SEGS[i]; nx = SEGS[i + 1][2] if i + 1 < len(SEGS) else TOTAL
    F_ = Fr(T); SC[k](F_, T, T - a, nx - a); F_.flush(); img = F_.img
    if k in HARD or k.startswith("CH"): wash(img, (0, 0, 0), max(0, 1 - (T - a) / .2))
    if nx - T < .15 and (SEGS[min(i + 1, len(SEGS) - 1)][0] in HARD or SEGS[min(i + 1, len(SEGS) - 1)][0].startswith("CH")): wash(img, (0, 0, 0), 1 - (nx - T) / .15)
    if k not in NOCAP: caption(img, T)
    return img.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "prev":
        ts = [float(x) for x in sys.argv[2:]]; ims = [frame(t).resize((480, 270)) for t in ts]; n = len(ims); c = Image.new("RGB", (480 * min(4, n), 270 * ((n + 3) // 4)))
        for i, im in enumerate(ims): c.paste(im, ((i % 4) * 480, (i // 4) * 270))
        c.save("/tmp/claude-0/film_prev.jpg", quality=80)
    else:
        k, K = int(sys.argv[2]), int(sys.argv[3]); n = int(TOTAL * FPS); a, b = n * k // K, n * (k + 1) // K
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", D + f"p{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait()
