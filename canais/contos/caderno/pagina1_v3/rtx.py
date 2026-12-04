import sys, json, re, math, difflib, unicodedata, subprocess, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from fonts import F
sys.path.insert(0, "/home/claude/cad2"); from txt import TXT
W, H, FPS = 1080, 1920, 30
J = json.load(open("/home/claude/cad2/words.json")); SEG = {k: (a, b) for k, a, b in J["segs"]}; TOTAL = J["total"]
RED = (214, 28, 36); WHITE = (255, 255, 255); INK = (12, 12, 14); CYAN = (90, 230, 255); YEL = (255, 214, 0)
INTER = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
from PIL import ImageFont
def fI(s): return ImageFont.truetype(INTER, s)
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def back(u):
    u = max(0, min(1, u)); c = 1.7; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def norm(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())

# ---------- legenda ----------
CAPS = []
for k, (a, b) in SEG.items():
    if k in ("GAME", "JUMP"): continue
    sw = re.findall(r"\S+", TXT[k]); wh = [w for w in J["words"] if w["spk"] == k]
    A = [norm(x) for x in sw]; B = [norm(x["w"]) for x in wh]; tm = [None] * len(sw)
    for bl in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for i in range(bl.size): tm[bl.a + i] = (wh[bl.b + i]["t0"], wh[bl.b + i]["t1"])
    L = [max(1, len(norm(x))) for x in sw]; tot = sum(L); acc = 0
    for i in range(len(sw)):
        if tm[i] is None: st = a + (b - a) * acc / tot; tm[i] = (st, st + (b - a) * L[i] / tot)
        acc += L[i]
    # monotônico
    for i in range(1, len(sw)): tm[i] = (max(tm[i][0], tm[i - 1][0] + 0.05), max(tm[i][1], tm[i - 1][0] + 0.15))
    for i in range(len(sw)): CAPS.append({"w": sw[i], "t0": tm[i][0], "t1": tm[i][1], "k": k})
CHUNKS = []; cur = []
for i, c in enumerate(CAPS):
    cur.append(i); end = re.search(r"[.,!?…]$", c["w"]) is not None
    nxt = CAPS[i + 1] if i + 1 < len(CAPS) else None
    if len(cur) >= 3 or end or not nxt or nxt["k"] != c["k"]: CHUNKS.append(cur); cur = []
LABEL = {"M3": ("MÃE", (240, 120, 160)), "M8": ("NA PORTA", CYAN), "M10": ("NA COZINHA", (240, 120, 160)), "M11": ("NA PORTA", RED), "M15": ("MÃE", (240, 120, 160)), "M17": ("…", CYAN), "V5": ("VÓ CIDA", YEL)}

def text_el(s, f, fill, stroke=10, sc=INK):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); bb = d.textbbox((0, 0), s, font=f, stroke_width=stroke)
    im = Image.new("RGBA", (bb[2] - bb[0] + 8, bb[3] - bb[1] + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - bb[0], 4 - bb[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc); return im
def paste(img, el, x, y, a=1.0, sc=1.0, rot=0):
    if sc != 1: el = el.resize((max(1, int(el.width * sc)), max(1, int(el.height * sc))), Image.LANCZOS)
    if rot: el = el.rotate(rot, Image.BICUBIC, expand=True)
    if a < 1: el = el.copy(); el.putalpha(el.getchannel("A").point(lambda v: int(v * a)))
    img.alpha_composite(el, (int(x - el.width / 2), int(y - el.height / 2)))

def caption(img, T):
    ch = None
    if T >= SEG['N18'][0] - 0.1: return
    for c in CHUNKS:
        if CAPS[c[0]]["t0"] - 0.05 <= T < CAPS[c[-1]]["t1"] + 0.2: ch = c
    if not ch: return
    k = CAPS[ch[0]]["k"]; words = [re.sub(r"[.,!?…]+", "", CAPS[i]["w"]).upper() for i in ch]
    curi = max([i for i in ch if CAPS[i]["t0"] - 0.03 <= T] or [ch[0]])
    f = fI(82); sp = 22; ws = [f.getlength(w) for w in words]; tot = sum(ws) + sp * (len(ws) - 1)
    if tot > W - 90: f = fI(int(82 * (W - 90) / tot)); ws = [f.getlength(w) for w in words]; tot = sum(ws) + sp * (len(ws) - 1)
    x = W / 2 - tot / 2; y = H * 0.70; sc = 0.86 + 0.14 * back((T - CAPS[ch[0]]["t0"]) / 0.14)
    hot = CYAN if k in ("M8", "M17") else (RED if k != "M11" else YEL)
    for i, w, wl in zip(ch, words, ws):
        paste(img, text_el(w, f, hot if i == curi else WHITE, 11), x + wl / 2, y, 1, sc * (1.08 if i == curi else 1))
        x += wl + sp
    if k in LABEL:
        s, col = LABEL[k]; lab = Image.new("RGBA", (int(fI(40).getlength(s) + 40), 64), col + (255,))
        ImageDraw.Draw(lab).text((20, 8), s, font=fI(40), fill=INK if col in (CYAN, YEL) else WHITE); paste(img, lab, W / 2, y - 100)

# ---------- imagens ----------
@functools.lru_cache(32)
def load(name, dim=1.0, red=0.0):
    im = Image.open(f"/home/claude/cad2/img/{name}.jpg").convert("RGB")
    if name == "manha2": im = im.crop((0, 0, im.width, int(im.height * 0.93)))
    if dim != 1: im = ImageEnhance.Brightness(im).enhance(dim)
    if red:
        r = Image.new("RGB", im.size, (120, 0, 0)); im = Image.blend(im, r, red)
    return im
def cover(name, t, dur, z0=1.0, z1=1.12, fx=0.5, fy=0.5, dim=1.0, red=0.0, shake=0.0):
    im = load(name, dim, red); s = H / im.height * (z0 + (z1 - z0) * ease(t / max(dur, 1e-3)))
    w, h = int(im.width * s), int(im.height * s); r = im.resize((w, h), Image.BILINEAR)
    x = (w - W) * fx + (math.sin(t * 61) * shake); y = (h - H) * fy + (math.cos(t * 53) * shake)
    return r.crop((int(x), int(y), int(x) + W, int(y) + H)).convert("RGBA")
@functools.lru_cache(4)
def framed(name, t, dur, z0, z1, shake=0.0, cy=1010):
    im = load(name); bg = cover(name, 0, 1, 1.0, 1.0).filter(ImageFilter.GaussianBlur(30)); bg.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 120)))
    z = z0 + (z1 - z0) * ease(t / max(dur, 1e-3)); s = int(1180 * z); fg = im.resize((s, s), Image.BILINEAR).convert('RGBA')
    bg.alpha_composite(fg, (int(W / 2 - s / 2 + math.sin(t * 61) * shake), int(cy - s / 2 + math.cos(t * 53) * shake))); return bg
@functools.lru_cache(4)
def vignette():
    v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse((-W * 0.35, -H * 0.15, W * 1.35, H * 1.15), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(160)); out = Image.new("RGBA", (W, H), (0, 0, 0, 0)); out.putalpha(ImageOps.invert(v).point(lambda a: int(a * 0.8))); return out
def flash(img, t, t0, col=(255, 255, 255), dur=0.12, a=220):
    if t0 <= t < t0 + dur: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / dur)),)))
def wt(k, word, d=0.0):
    for c in CAPS:
        if c["k"] == k and norm(c["w"]).startswith(norm(word)): return c["t0"]
    return SEG[k][0] + d

# ---------- caderno ----------
@functools.lru_cache(1)
def paper():
    rng = np.random.default_rng(3); a = np.full((H, W, 3), (236, 222, 180), np.float32)
    a += rng.normal(0, 7, (H, W, 1)); im = Image.fromarray(np.clip(a, 0, 255).astype("uint8")).convert("RGBA")
    d = ImageDraw.Draw(im)
    for y in range(420, H - 150, 92): d.line((60, y, W - 60, y), fill=(140, 160, 200, 150), width=3)
    d.line((150, 300, 150, H - 120), fill=(210, 90, 90, 170), width=4)
    st = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(st).ellipse((640, 1250, 960, 1520), outline=(150, 100, 50, 90), width=26)
    im.alpha_composite(st.filter(ImageFilter.GaussianBlur(3)))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, H), outline=(90, 60, 20, 120), width=60)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(40))); return im
def caderno(img, T):
    a, _ = SEG["N1"]; t = T - a
    img.alpha_composite(paper())
    d = ImageDraw.Draw(img); f1 = F("caveat", 120); f2 = F("caveat", 104)
    d.text((190, 300), "Página 1", font=f1, fill=(30, 40, 110))
    va, vb = SEG["V2"]; lines = ["Chinelo virado,", "a mãe some.", "Desvira antes", "de dormir."]
    full = sum(len(l) for l in lines); u = max(0, min(1, (T - va) / max(0.1, (vb - va) * 0.92))); n = int(full * u)
    y = 520
    for l in lines:
        s = l[:max(0, n)]; n -= len(l); d.text((190, y), s, font=f2, fill=(25, 25, 60)); y += 184
    if T > vb - 0.6:
        f3 = F("caveat", 70); d.text((560, 1330), "— Vó Cida", font=f3, fill=(120, 30, 30))
    # foto da vó (polaroid) entrando no N1
    if t < (va - a) + 1.6:
        vo = load("vo").resize((430, 430)); pol = Image.new("RGBA", (470, 540), (250, 250, 246, 255)); pol.paste(vo, (20, 20))
        ImageDraw.Draw(pol).text((235, 495), "vó Cida", font=F("caveat", 50), fill=(40, 40, 40), anchor="mm")
        u2 = ease(t / 0.4); paste(img, pol, 760, 1350 + (1 - u2) * 500, 1 - max(0, (t - (va - a) - 1.2) / 0.4), 1.0, -6)

# ---------- jogo ----------
@functools.lru_cache(2)
def moms():
    im = Image.open("/home/claude/cad2/img/mae_game.jpg").convert("RGB"); d = ImageDraw.Draw(im)
    d.ellipse((579, 399, 593, 413), fill=(70, 40, 30))
    real = im.crop((256, 120, 768, 1010))
    fake = ImageOps.mirror(im); d2 = ImageDraw.Draw(fake)
    for (x0, x1) in ((1024 - 516, 1024 - 426), (1024 - 616, 1024 - 526)):
        xa, xb = min(x0, x1), max(x0, x1)
        d2.rounded_rectangle((xa + 6, 940, xb - 6, 992), 22, fill=(40, 90, 190), outline=(10, 20, 50), width=5)
        for k in range(5): d2.line((xa + 16 + k * 14, 948, xa + 10 + k * 14, 984), fill=(120, 170, 240), width=4)
    fake = fake.crop((256, 120, 768, 1010))
    return real, fake
def jogo(img, T):
    a = SEG["N9"][0]; g0, g1 = SEG["GAME"]; r0 = SEG["N10"][0]
    img.alpha_composite(Image.new("RGBA", (W, H), (24, 10, 14, 255)))
    d = ImageDraw.Draw(img)
    paste(img, text_el("QUAL É A", F("anton", 110), WHITE, 10), W / 2, 250, 1, back((T - a) / 0.3))
    paste(img, text_el("SUA MÃE?", F("anton", 170), RED, 12), W / 2, 400, 1, back((T - a - 0.15) / 0.3))
    real, fake = moms(); cw, ch = 420, int(420 * real.height / real.width)
    for i, (im, lab) in enumerate(((fake, "A"), (real, "B"))):
        x = 275 + 530 * i; y = 1000; u = ease((T - a - 0.3 - 0.15 * i) / 0.35)
        card = Image.new("RGBA", (cw + 24, ch + 24), (255, 255, 255, 255)); card.paste(im.resize((cw, ch)), (12, 12))
        paste(img, card, x, y + (1 - u) * 900, 1, 1, (-2, 2)[i])
        paste(img, text_el(lab, F("anton", 110), YEL, 10), x - cw / 2 + 50, y - ch / 2 + 50, 1 if u > 0.5 else 0)
    # timer
    if g0 <= T < g1:
        left = 5 - int((T - g0) / ((g1 - g0) / 5)); frac = ((T - g0) % ((g1 - g0) / 5)) / ((g1 - g0) / 5)
        cx, cy, R = W / 2, 1600, 90
        d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(10, 10, 12), outline=WHITE, width=8)
        d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * (1 - frac), fill=RED, width=14)
        paste(img, text_el(str(max(1, left)), F("anton", 110), WHITE, 6), cx, cy - 4, 1, 1.0 + 0.25 * max(0, 1 - frac * 5))
    if T >= r0:
        t = T - r0; real_x, fake_x = 805, 275
        pin = wt("N10", "pinta", 0.6); pe = wt("N10", "errado", 2.0); pc = wt("N10", "chinelo", 3.2)
        if T > pin:   # círculos na pinta (B certa, A errada)
            fy = 1000 - ch / 2 + (405 - 120) * ch / 890; fxA = fake_x - cw / 2 + (1024 - 586 - 256) * cw / 512; fxB = real_x - cw / 2 + (586 - 256) * cw / 512
            d.ellipse((fxB - 30, fy - 30, fxB + 30, fy + 30), outline=(60, 220, 90), width=7)
            if T > pe: d.ellipse((fxA - 34, fy - 34, fxA + 34, fy + 34), outline=RED, width=9)
        if T > pc:
            fyy = 1000 - ch / 2 + (966 - 120) * ch / 890
            d.ellipse((fake_x - 120, fyy - 50, fake_x + 120, fyy + 50), outline=RED, width=9)
            paste(img, text_el("NÃO É ELA", F("anton", 120), WHITE, 10, RED), fake_x, 1600, 1, back((T - pc) / 0.25), -6)
            paste(img, text_el("SUA MÃE", fI(64), (60, 220, 90), 8), real_x, 1600, 1, back((T - pc - 0.2) / 0.25))
        flash(img, T, pe, RED, 0.15, 150)

# ---------- cenas ----------
def frame(T):
    k = next((k for k, a, b in reversed(J["segs"]) if T >= a), "N0")
    if k == "N0":
        tc = wt("N0", "chinelo", 2.0); tn = wt("N0", "nao", 4.2)
        if T < tc - 0.1: img = framed("hook2", T, 2.0, 1.15, 1.0)
        elif T < tn - 0.15: img = cover("chinelo", T - tc, 2, 1.0, 1.15, 0.5, 0.6)
        else: img = framed("hook2", T - tn, 1.6, 1.25, 1.4, shake=12 if T - tn < 0.4 else 0, cy=1150)
        flash(img, T, tn - 0.15, RED, 0.15, 170)
        paste(img, text_el("CHINELO VIRADO?", F("anton", 118), WHITE, 12), W / 2, 250, 1, 1 + 0.12 * max(0, 1 - T * 6), -2)
        band = Image.new("RGBA", (700, 170), RED + (255,)); ImageDraw.Draw(band).text((350, 80), "NÃO ABRA.", font=F("anton", 140), fill=WHITE, anchor="mm")
        paste(img, band, W / 2, 410, 1, 1 + 0.12 * max(0, 1 - T * 6), 2)
    elif k in ("N1", "V2"):
        img = Image.new("RGBA", (W, H)); caderno(img, T)
        flash(img, T, SEG["N1"][0], (255, 240, 200), 0.15)
    elif k in ("N3", "M4"):
        a = SEG["N3"][0]; tm = SEG["M4"][0]
        img = cover("mae_brava", T - a, 5, 1.0, 1.1, 0.5, 0.35, shake=14 if 0 <= T - tm < 0.5 else 0)
        flash(img, T, a, (255, 255, 230), 0.15)
        if T > tm:
            b = Image.new("RGBA", (760, 150), (255, 255, 255, 255)); dd = ImageDraw.Draw(b); dd.rounded_rectangle((0, 0, 759, 149), 40, outline=INK, width=8)
            dd.text((380, 75), "DESVIRA ESSE CHINELO!", font=F("anton", 76), fill=RED, anchor="mm"); paste(img, b, W / 2, 330, 1, back((T - tm) / 0.25), -3)
    elif k == "N5":
        a, b = SEG["N5"]; tb = wt("N5", "bateram", 2.0)
        if T < tb - 0.1: img = cover("cama", T - a, 3, 1.0, 1.1, 0.5, 0.4, dim=0.85)
        else: img = cover("porta2", T - tb, 2, 1.1, 1.25, 0.5, 0.5, shake=12 if (T - tb) % 0.5 < 0.15 else 0)
        tag = Image.new("RGBA", (360, 90), RED + (255,)); ImageDraw.Draw(tag).text((180, 45), "03:00", font=F("anton", 70), fill=WHITE, anchor="mm")
        paste(img, tag, W / 2, 300, 1, back((T - wt("N5", "tres", 1.0)) / 0.25))
    elif k == "M6":
        a, b = SEG["M6"]; img = cover("fresta2", T - a, b - a, 1.05, 1.35, 0.5, 0.4, dim=0.95)
        flash(img, T, a, (0, 0, 0), 0.25, 255)
    elif k == "N7":
        a = SEG["N7"][0]; tz = wt("N7", "cozinha", 4.0)
        if T < tz - 0.2: img = cover("dog", T - a, 3, 1.15, 1.0, 0.55, 0.5, shake=8 if T - a < 1.2 else 0)
        else: img = cover("cozinha", T - tz, 3, 1.0, 1.1, 0.5, 0.35, dim=0.9)
    elif k == "M8":
        img = cover("cozinha", T - SEG["N7"][0], 6, 1.1, 1.2, 0.5, 0.35, dim=0.9)
    elif k in ("N9", "GAME", "N10"):
        img = Image.new("RGBA", (W, H)); jogo(img, T); flash(img, T, SEG["N9"][0], RED, 0.15, 200)
    elif k == "N11":
        a, b = SEG["N11"]; tp = wt("N11", "parou", 2.4); tm = wt("N11", "manha", 4.0)
        if T < tp + 0.3: img = cover("chinelo", T - a, 2.5, 1.2, 1.0, 0.5, 0.6)
        elif T < tm - 0.2: img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        else: img = cover("manha2", T - tm, b - tm + 3, 1.0, 1.12, 0.5, 0.3)
        if T >= tm - 0.2: flash(img, T, tm - 0.2, (255, 250, 220), 0.3, 255)
        if T > tm:
            tag = Image.new("RGBA", (420, 90), YEL + (255,)); ImageDraw.Draw(tag).text((210, 45), "07:10 · MANHÃ", font=F("anton", 62), fill=INK, anchor="mm")
            paste(img, tag, W / 2, 300, 1, back((T - tm) / 0.25))
    elif k == "M12":
        a, b = SEG["M12"]; u = (T - a) / (b - a)
        img = cover("manha2", T - a, b - a, 1.25, 1.7, 0.62, 0.22, red=0.25 * u)
    else:  # N13 CTA
        a = SEG["N13"][0]; t = T - a
        img = Image.new("RGBA", (W, H)); img.alpha_composite(paper())
        paste(img, text_el("O CADERNO DA VÓ", F("anton", 104), WHITE, 10, INK), W / 2, 330, 1, back(t / 0.3))
        paste(img, text_el("Página 1 · Chinelo virado", F("caveat", 90), (30, 40, 110), 0), W / 2, 470, 1, back((t - 0.1) / 0.3))
        b = Image.new("RGBA", (860, 260), (255, 255, 255, 255)); dd = ImageDraw.Draw(b); dd.rounded_rectangle((0, 0, 859, 259), 30, outline=INK, width=6)
        dd.text((430, 80), "VOCÊ ACERTOU?", font=F("anton", 90), fill=INK, anchor="mm"); dd.text((430, 190), "comenta  A  ou  B", font=fI(56), fill=RED, anchor="mm")
        paste(img, b, W / 2, 760, 1, back((t - 0.3) / 0.3), -2)
        paste(img, text_el("a página completa tá no canal", fI(50), WHITE, 8), W / 2, 1000, min(1, max(0, (t - 1.0) / 0.3)))
        flash(img, T, a, (255, 255, 255), 0.15)
    img.alpha_composite(vignette())
    hd = text_el("O CADERNO DA VÓ · PÁGINA 1", fI(34), WHITE, 5); paste(img, hd, W / 2, 120, 0.9)
    caption(img, T)
    paste(img, text_el("história fictícia baseada no folclore · narração IA", fI(26), (230, 230, 230), 3), W / 2, H - 90, 0.8)
    if T > TOTAL - 2.6: paste(img, text_el("Música: Kevin MacLeod (incompetech.com) CC BY 4.0", fI(24), (230, 230, 230), 3), W / 2, H - 140, 0.8)
    return img.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "prev":
        ts = [float(x) for x in sys.argv[2:]]; ims = [frame(t).resize((270, 480)) for t in ts]
        c = Image.new("RGB", (270 * min(6, len(ims)), 480 * ((len(ims) + 5) // 6)))
        for i, im in enumerate(ims): c.paste(im, ((i % 6) * 270, (i // 6) * 480))
        c.save("/tmp/claude-0/cad_prev.jpg", quality=85)
    else:
        k, K = int(sys.argv[2]), int(sys.argv[3]); n = int(TOTAL * FPS); a, b = n * k // K, n * (k + 1) // K
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", f"/home/claude/cad2/p{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait()
