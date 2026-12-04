"""Engine do longo 'Como foi o Brasileirão 2026' (16:9). Uso: python3 brs.py <cap> prev [t...] | part k K | final K"""
import sys, os, json, math, re, functools, subprocess, difflib, unicodedata
sys.path.insert(0, "/home/claude/ep1/v2"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); sys.path.insert(0, "/home/claude/doc")
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
from gfx import font, ease, back, paste, text_el, chip, stamp, AMB, WHITE, RED, GREEN, INK
from fonts import F
import fotos_cc
W, H, FPS = 1920, 1080, 30
LOG = "/home/claude/work/logos/"
NAVY = (12, 18, 32); BLUE = (60, 130, 245); ZRED = (210, 40, 50)
ROUNDS = json.load(open("/home/claude/doc/data/rounds2.json"))
CODE = {"Flamengo": "FLA", "Palmeiras": "PAL", "Cruzeiro": "CRU", "Fluminense": "FLU", "Bahia": "BAH", "Paranaense": "CAP", "Santos": "SAN",
        "Bragantino": "RBB", "Vasco da Gama": "VAS", "Mineiro": "CAM", "São Paulo": "SAO", "Corinthians": "COR", "Coritiba": "CFC", "Vitória": "VIT",
        "Mirassol": "MIR", "Grêmio": "GRE", "Botafogo": "BOT", "Internacional": "INT", "Clube do Remo": "REM", "Chapecoense": "CHA"}
NAME = {"FLA": "FLAMENGO", "PAL": "PALMEIRAS", "CRU": "CRUZEIRO", "FLU": "FLUMINENSE", "BAH": "BAHIA", "CAP": "ATHLETICO-PR", "SAN": "SANTOS",
        "RBB": "BRAGANTINO", "VAS": "VASCO", "CAM": "ATLÉTICO-MG", "SAO": "SÃO PAULO", "COR": "CORINTHIANS", "CFC": "CORITIBA", "VIT": "VITÓRIA",
        "MIR": "MIRASSOL", "GRE": "GRÊMIO", "BOT": "BOTAFOGO", "INT": "INTERNACIONAL", "REM": "REMO", "CHA": "CHAPECOENSE"}
DATES = {int(k): v["cut"] for k, v in ROUNDS.items()}
MES = ["", "JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]
FOT = "/home/claude/doc/fotos/"


def norm(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())


def rows(r):
    return [(CODE[t], p, j) for t, p, j, v, sg in ROUNDS[str(r)]["t"]]


def datestr(r):
    y, m, d = DATES[r].split("-"); return f"{int(d)} {MES[int(m)]} 2026"


# ---------------- imagens ----------------
@functools.lru_cache(64)
def logo(k, h):
    im = Image.open(LOG + k + ".png").convert("RGBA"); im = im.crop(im.getchannel("A").getbbox()); h = int(h)
    im = im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)
    if k == "CAP":  # escudo escuro: contorno claro para aparecer no fundo escuro
        a = im.getchannel("A").filter(ImageFilter.MaxFilter(5)); g = Image.new("RGBA", im.size, (235, 235, 235, 255)); g.putalpha(a); g.alpha_composite(im); im = g
    return im


def fotokey(k):
    d = FOT + k
    fs = sorted(f for f in os.listdir(d) if f.endswith(".jpg") and os.path.getsize(d + "/" + f) > 1000) if os.path.isdir(d) else []
    return d + "/" + fs[0] if fs else None


@functools.lru_cache(30)
def photo(path, mode="color"):
    im = Image.open(path).convert("RGB")
    if mode == "gray": im = ImageOps.grayscale(im).convert("RGB")
    else: im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.1)).enhance(1.06)
    return im


def cover(im, z=1.0, fx=0.5, fy=0.5, w=W, h=H):
    r = w / h; iw, ih = im.size
    if iw / ih > r: ch = ih / z; cw = ch * r
    else: cw = iw / z; ch = cw / r
    x0 = (iw - cw) * fx; y0 = (ih - ch) * fy
    return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((w, h), Image.BILINEAR)


@functools.lru_cache(8)
def vig(a):
    v = Image.new("L", (W, H), 0); d = ImageDraw.Draw(v); d.ellipse((-W * .25, -H * .35, W * 1.25, H * 1.35), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(220)); m = Image.new("RGBA", (W, H), (0, 0, 0, a))
    m.putalpha(Image.eval(v, lambda x: int((255 - x) * a / 255 + a * 0.45))); return m


def kb(img, key, t, dur, mode="color", z=(1.04, 1.16), dim=120, blur=0):
    p = fotokey(key)
    if not p: bg(img, "navy", t); return
    u = min(1, t / max(dur, 0.1)); zz = z[0] + (z[1] - z[0]) * u
    fr = cover(photo(p, mode), zz, 0.5, 0.5 - 0.05 * u)
    if blur: fr = fr.filter(ImageFilter.GaussianBlur(blur))
    img.paste(fr.convert("RGBA"), (0, 0))
    if dim: img.alpha_composite(vig(dim))
    S.cred = fotos_cc.credito(p)


PAL_ = {"navy": ((18, 30, 56), (6, 8, 16)), "green": ((16, 84, 50), (4, 20, 12)), "red": ((104, 18, 26), (18, 4, 6)), "gray": ((46, 48, 54), (10, 10, 12)),
        "gold": ((90, 66, 14), (18, 12, 4)), "blue": ((20, 50, 110), (6, 10, 26))}


@functools.lru_cache(16)
def _grad(key):
    top, bot = PAL_[key]; a = np.linspace(0, 1, H)[:, None, None]
    arr = (np.array(top)[None, None] * (1 - a) + np.array(bot)[None, None] * a).repeat(W, 1).astype(np.uint8)
    im = Image.fromarray(arr, "RGB").convert("RGBA"); d = ImageDraw.Draw(im)
    for k in range(-H, W, 90): d.line((k, H, k + H, 0), fill=top + (0,) if False else tuple(min(255, c + 8) for c in top), width=2)
    return im


def bg(img, key, T):
    img.paste(_grad(key), (0, 0)); img.alpha_composite(vig(90))


def tx(s, size, col=WHITE, f="anton", stroke=6):
    return text_el(s, F(f, size), col, stroke)


def pop(img, el, x, y, t, t0=0.0, dur=0.3, rot=0, alpha=1.0):
    if t < t0: return
    paste(img, el, x, y, alpha, 0.2 + 0.8 * back((t - t0) / dur), rot)


def slide(img, el, x, y, t, t0=0.0, dx=-600, dur=0.4):
    if t < t0: return
    u = ease((t - t0) / dur); paste(img, el, x + dx * (1 - u), y, u)


def shake(t, t0, amp=16, dur=0.3):
    return amp * (1 - (t - t0) / dur) * math.sin((t - t0) * 80) if t0 <= t <= t0 + dur else 0


# ---------------- elementos ----------------
def scorebox(a, b, ga, gb, sz=120, sub=None, top=None):
    w = int(sz * 6.4); hb = int(sz * 1.75); h = hb + (int(sz * 0.55) if sub else 0) + (int(sz * 0.5) if top else 0); oy = int(sz * 0.5) if top else 0
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 30, fill=(12, 14, 20, 238), outline=WHITE, width=5)
    if top: d.text((w / 2, oy * 0.62), top, font=font("blk", sz * 0.24), fill=(200, 200, 200), anchor="mm")
    la, lb = logo(a, sz * 1.05), logo(b, sz * 1.05)
    im.alpha_composite(la, (int(sz * 1.0 - la.width / 2), int(oy + hb / 2 - la.height / 2))); im.alpha_composite(lb, (int(w - sz * 1.0 - lb.width / 2), int(oy + hb / 2 - lb.height / 2)))
    d.text((w / 2, oy + hb / 2), f"{ga} x {gb}", font=F("anton", sz * 0.95), fill=WHITE, anchor="mm")
    if sub: d.text((w / 2, oy + hb + sz * 0.18), sub, font=font("blk", sz * 0.26), fill=AMB, anchor="mm")
    return im


def namecard(name, sub, club=None, w=720, col=(20, 120, 60)):
    h = 150; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 20, fill=(14, 16, 22, 240), outline=WHITE, width=4); d.rectangle((0, 0, 16, h), fill=col)
    x = 40
    if club: lg = logo(club, 110); im.alpha_composite(lg, (36, (h - lg.height) // 2)); x = 60 + lg.width
    d.text((x, 54), name, font=F("anton", 60), fill=WHITE, anchor="lm"); d.text((x, 114), sub, font=font("blk", 28), fill=AMB, anchor="lm")
    return im


def xmark(sz, ok=False):
    sz = int(sz); im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, sz, sz), fill=GREEN if ok else RED, outline=INK, width=4)
    if ok: d.line([(sz * .25, sz * .52), (sz * .43, sz * .7), (sz * .76, sz * .32)], fill=WHITE, width=int(sz * .12))
    else: d.line([(sz * .3, sz * .3), (sz * .7, sz * .7)], fill=WHITE, width=int(sz * .12)); d.line([(sz * .7, sz * .3), (sz * .3, sz * .7)], fill=WHITE, width=int(sz * .12))
    return im


def bignum(val, label, col=AMB, size=260):
    a = tx(val, size, col, "anton", 10); b = tx(label, int(size * 0.26), WHITE, "anton", 5)
    im = Image.new("RGBA", (max(a.width, b.width) + 20, a.height + b.height), (0, 0, 0, 0))
    im.alpha_composite(a, ((im.width - a.width) // 2, 0)); im.alpha_composite(b, ((im.width - b.width) // 2, a.height - 10)); return im


def crest_row(codes, h=110, gap=26):
    ls = [logo(c, h) for c in codes]; w = sum(l.width for l in ls) + gap * (len(ls) - 1)
    im = Image.new("RGBA", (w + 4, h + 4), (0, 0, 0, 0)); x = 0
    for l in ls: im.alpha_composite(l, (x, (h - l.height) // 2)); x += l.width + gap
    return im


def polaroid(key, w, rot=0):
    p = fotokey(key)
    if not p: return Image.new("RGBA", (10, 10), (0, 0, 0, 0))
    im = photo(p).copy(); im.thumbnail((w, int(w * 1.25))); b = int(w * 0.04)
    c = Image.new("RGBA", (im.width + 2 * b, im.height + 2 * b + int(b * 2.2)), (245, 245, 240, 255)); c.paste(im, (b, b))
    s = Image.new("RGBA", (c.width + 60, c.height + 60), (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((30, 40, c.width + 30, c.height + 40), fill=(0, 0, 0, 140))
    s = s.filter(ImageFilter.GaussianBlur(14)); s.alpha_composite(c, (30, 30)); return s


def build(spec):
    """spec -> imagem RGBA"""
    k = spec[0]
    if k == "score": return scorebox(*spec[1:5], sz=spec[5] if len(spec) > 5 else 110, sub=spec[6] if len(spec) > 6 else None, top=spec[7] if len(spec) > 7 else None)
    if k == "coach": return namecard(spec[1], spec[2], spec[3], spec[4] if len(spec) > 4 else 720, (200, 30, 40))
    if k == "card": return namecard(spec[1], spec[2], spec[3], spec[4] if len(spec) > 4 else 720)
    if k == "chip": return chip(spec[1], spec[2] if len(spec) > 2 else 46, spec[3] if len(spec) > 3 else INK, spec[4] if len(spec) > 4 else AMB)
    if k == "big": return tx(spec[1], spec[2] if len(spec) > 2 else 120, spec[3] if len(spec) > 3 else WHITE, "anton", 8)
    if k == "stamp": return stamp(spec[1], spec[2] if len(spec) > 2 else 120, spec[3] if len(spec) > 3 else RED)
    if k == "num": return bignum(spec[1], spec[2], spec[3] if len(spec) > 3 else AMB, spec[4] if len(spec) > 4 else 260)
    if k == "crests": return crest_row(spec[1], spec[2] if len(spec) > 2 else 110)
    if k == "logo": return logo(spec[1], spec[2] if len(spec) > 2 else 260)
    if k == "x": return xmark(spec[1] if len(spec) > 1 else 90)
    if k == "pol": return polaroid(spec[1], spec[2] if len(spec) > 2 else 520)
    raise ValueError(k)


# ---------------- tabela ----------------
def table(img, ra, rb, u, hl=(), x0=70, y0=112, rh=40, w=880, label=True, alpha=1.0, zoom_bottom=False):
    """tabela animada: interpola posições/pontos da rodada ra para rb (u 0..1)"""
    A = {c: (i, p, j) for i, (c, p, j) in enumerate(rows(ra))}; B = {c: (i, p, j) for i, (c, p, j) in enumerate(rows(rb))}
    e = ease(u); d = ImageDraw.Draw(img)
    pan = Image.new("RGBA", (w + 20, rh * 20 + 70), (0, 0, 0, 0)); pd = ImageDraw.Draw(pan)
    pd.rounded_rectangle((0, 0, w + 20, rh * 20 + 70), 22, fill=(8, 10, 18, 225), outline=(255, 255, 255, 60), width=2)
    pd.text((24, 34), "#", font=font("blk", 24), fill=(150, 150, 160), anchor="lm"); pd.text((150, 34), "CLUBE", font=font("blk", 24), fill=(150, 150, 160), anchor="lm")
    pd.text((w - 150, 34), "J", font=font("blk", 24), fill=(150, 150, 160), anchor="mm"); pd.text((w - 50, 34), "PTS", font=font("blk", 24), fill=(150, 150, 160), anchor="mm")
    for i in range(20):
        y = 60 + i * rh
        col = (40, 90, 200, 90) if i < 4 else ((200, 30, 40, 110) if i >= 16 else ((255, 255, 255, 14) if i % 2 else (0, 0, 0, 0)))
        pd.rectangle((6, y, w + 14, y + rh - 2), fill=col)
        pd.text((34, y + rh / 2), str(i + 1), font=F("anton", 28), fill=WHITE, anchor="mm")
    pd.rectangle((6, 60 + 4 * rh - 2, w + 14, 60 + 4 * rh + 1), fill=(90, 150, 255, 255)); pd.rectangle((6, 60 + 16 * rh - 2, w + 14, 60 + 16 * rh + 1), fill=(255, 70, 70, 255))
    order = sorted(B.keys(), key=lambda c: (c in hl))
    for c in order:
        ia, pa, ja = A[c]; ib, pb, jb = B[c]; yy = ia + (ib - ia) * e; p = int(round(pa + (pb - pa) * min(1, e * 1.3))); j = int(round(ja + (jb - ja) * e))
        y = 60 + yy * rh; on = c in hl; slot = int(round(yy))
        zc = (24, 40, 78) if slot < 4 else ((80, 22, 30) if slot >= 16 else ((22, 24, 32) if slot % 2 else (14, 16, 24)))
        pd.rectangle((56, y, w + 14, y + rh - 2), fill=zc + (255,))
        if on: pd.rounded_rectangle((56, y - 3, w + 16, y + rh + 1), 10, fill=(246, 178, 40, 70), outline=AMB, width=3)
        lg = logo(c, rh - 8); pan.alpha_composite(lg, (int(92 - lg.width / 2), int(y + 4)))
        pd.text((130, y + rh / 2), NAME[c], font=F("anton", 28), fill=AMB if on else WHITE, anchor="lm")
        pd.text((w - 150, y + rh / 2), str(j), font=F("anton", 28), fill=(200, 200, 210), anchor="mm")
        pd.text((w - 50, y + rh / 2), str(p), font=F("anton", 32), fill=AMB if on else WHITE, anchor="mm")
    if alpha < 1: pan.putalpha(Image.eval(pan.getchannel("A"), lambda v: int(v * alpha)))
    img.alpha_composite(pan, (x0, y0))
    if label:
        r = int(round(ra + (rb - ra) * e)) if rb != ra else rb
        paste(img, chip(f"RODADA {r}/38", 40, INK, AMB), x0 + 14, y0 - 52, alpha, center=False)
        paste(img, chip(datestr(r), 34, WHITE, (30, 34, 46)), x0 + 340, y0 - 49, alpha, center=False)


# ---------------- motor ----------------
SCN = {}; SPEC = {}
S = None


class Doc:
    def __init__(self, cid):
        from roteiro import CAPS
        c = next(x for x in CAPS if x[0] == cid)
        self.cid, self.music, self.moff, sents = c
        self.names = [s[0] for s in sents]; self.sents = [s[1] for s in sents]
        self.d = f"/home/claude/doc/{cid}"; j = json.load(open(self.d + "/words.json"))
        self.segs = j["segs"]; self.total = j["total"] + 0.6; ww = j["words"]; self.gaps = []
        for nm, loc, dur in GAPS.get(cid, []):
            i = self.names.index(nm); a = self.segs[i][0] + (self.segs[i][1] - self.segs[i][0] + 0.08 if loc == "end" else loc); self.gaps.append((a, dur))
            for x in ww:
                if x["t0"] >= a: x["t0"] += dur; x["t1"] += dur
            self.segs = [[s0 + (dur if s0 >= a else 0), s1 + (dur if s1 > a else 0)] for s0, s1 in self.segs]; self.total += dur
        if cid == "c7": self.total += 7.0  # tela final
        self.caps = self.align(ww); self.cred = None
        self.num = int(cid[1:]) if cid[1:].isdigit() else 0

    def align(self, ww):
        caps = []
        for i, (s0, s1) in enumerate(self.segs):
            sw = re.findall(r"\S+", self.sents[i]); wh = [w for w in ww if s0 - 0.15 <= w["t0"] < s1 + 0.05]
            a = [norm(x) for x in sw]; b = [norm(x["w"]) for x in wh]; tm = [None] * len(sw)
            for bl in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
                for k in range(bl.size): tm[bl.a + k] = (wh[bl.b + k]["t0"], wh[bl.b + k]["t1"])
            L = [max(1, len(norm(x))) for x in sw]; tot = sum(L); acc = 0
            for k in range(len(sw)):
                if tm[k] is None: st = s0 + (s1 - s0) * acc / tot; tm[k] = (st, st + (s1 - s0) * L[k] / tot)
                acc += L[k]
            for k in range(len(sw)): caps.append({"w": sw[k], "t0": max(s0, tm[k][0]), "t1": min(s1 + 0.2, tm[k][1]), "i": i})
        return caps

    def wt(self, i, w, nth=0, dflt=0.4):
        k = 0
        for c in self.caps:
            if c["i"] == i and norm(c["w"]).startswith(norm(w)):
                if k == nth: return c["t0"] - self.segs[i][0]
                k += 1
        return dflt

    def seg_at(self, T):
        for i in range(len(self.segs)):
            nxt = self.segs[i + 1][0] if i + 1 < len(self.segs) else 1e9
            if T < nxt - 0.12: return i
        return len(self.segs) - 1

    def caption(self, img, T):
        chunks, cur = [], []
        for k, w in enumerate(self.caps):
            cur.append(k)
            if len(cur) >= 4 or re.search(r"[.,!?:;…]$", w["w"]): chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        ch = next((c for c in chunks if self.caps[c[0]]["t0"] - 0.05 <= T < self.caps[c[-1]]["t1"] + 0.15), None)
        if not ch: return
        words = [re.sub(r"[.,!?:;…]+", "", self.caps[k]["w"]).upper() for k in ch]
        cur = max([k for k in ch if self.caps[k]["t0"] - 0.03 <= T] or [ch[0]])
        f = font("blk", 54); sp = 16; ws = [f.getlength(x) for x in words]; tot = sum(ws) + sp * (len(ws) - 1); x = W / 2 - tot / 2
        for k, wd, wl in zip(ch, words, ws):
            paste(img, text_el(wd, f, AMB if k == cur else WHITE, 7), x + wl / 2, H * 0.925, 1); x += wl + sp

    def frame(self, T):
        i = self.seg_at(T); s0 = self.segs[i][0] if i else 0.0
        dur = (self.segs[i + 1][0] if i + 1 < len(self.segs) else self.total) - s0
        img = Image.new("RGBA", (W, H), (0, 0, 0, 255)); self.cred = None; self.i = i; self.noz = False
        render_scene(img, self.names[i], max(0, T - s0), dur, T)
        z = 1.0 if self.noz else 1.0 + 0.025 * min(1, (T - s0) / max(dur, 1)); dx = 0 if self.noz else 6 * math.sin(T * 0.6)
        cw, chh = W / z, H / z; img = img.crop((int((W - cw) / 2 + dx), int((H - chh) / 2), int((W + cw) / 2 + dx), int((H + chh) / 2))).resize((W, H), Image.BILINEAR)
        if i and T - s0 < 0.1: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(70 * (1 - (T - s0) / 0.1)))))
        if not self.names[i].startswith("cap") and self.num and self.cid != "c7":
            el = chip(f"CAP. {self.num} • {TITLES.get(self.cid, '')}", 26, WHITE, (12, 14, 20)); paste(img, el, W - 40 - el.width / 2, 46, 0.9)
        if self.cred: paste(img, text_el(self.cred, font("sb", 20), (230, 230, 230), 3), 30, H - 30, 0.85, center=False)
        self.caption(img, T)
        return img.convert("RGB")

    def preview(self, ts, out):
        ims = [self.frame(T).resize((480, 270)) for T in ts]
        c = Image.new("RGB", (480 * 4, 270 * ((len(ims) + 3) // 4)))
        for k, im in enumerate(ims): c.paste(im, ((k % 4) * 480, (k // 4) * 270))
        c.save(out, quality=85)

    def render_part(self, a, b, out):
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
        for k in range(a, b): p.stdin.write(self.frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); os.rename(out + ".tmp.mp4", out)

    def mix(self):
        sys.path.insert(0, "/home/claude/work/sfx"); import sfxlib
        from scipy.io import wavfile
        SR = 44100; _, v = wavfile.read(self.d + "/narr.wav"); v = v.astype(np.float32) / 32768
        if v.ndim > 1: v = v.mean(1)
        for a, dur in sorted(self.gaps, reverse=True):
            k = int(a * SR); v = np.concatenate([v[:k], np.zeros(int(dur * SR), np.float32), v[k:]])
        N = int(self.total * SR); vo = np.zeros(N, np.float32); vo[:min(N, len(v))] = v[:N]
        subprocess.run(f"ffmpeg -loglevel error -y -ss {self.moff} -t {self.total + 1} -i /home/claude/ep1/music/{self.music}.mp3 -ac 1 -ar 44100 /tmp/mus_{self.cid}.wav", shell=True, check=True)
        _, m = wavfile.read(f"/tmp/mus_{self.cid}.wav"); m = m.astype(np.float32) / 32768
        if len(m) < N: m = np.concatenate([m, m[:N - len(m)]]) if len(m) > N // 2 else np.pad(m, (0, N - len(m)))
        m = m[:N]; m = m / (np.sqrt((m ** 2).mean()) + 1e-9) * 0.05
        env = np.sqrt(np.convolve(vo ** 2, np.ones(4410) / 4410, "same"))
        duck = np.convolve(np.where(env > 0.02, 0.5, 1.0).astype(np.float32), np.ones(8820) / 8820, "same"); m *= duck
        fi = int(0.8 * SR); m[:fi] *= np.linspace(0, 1, fi); fl = int(1.5 * SR); m[-fl:] *= np.linspace(1, 0, fl)
        fx = np.zeros(N, np.float32)
        def add(name, t, g):
            s = sfxlib.load(name) * g; k = int(max(0, t) * SR); e = min(N, k + len(s)); fx[k:e] += s[:e - k]
        for k, (s0, _) in enumerate(self.segs[1:]): add(("whoosh_1", "whoosh_2", "whoosh_3")[k % 3], s0 - 0.15, 0.10)
        SND = {"stamp": ("tambor_impacto", 0.28), "score": ("pop_1", 0.22), "num": ("ding", 0.2), "logo": ("swish_1", 0.15), "coach": ("swish_1", 0.15), "card": ("swish_1", 0.15)}
        for i, nm in enumerate(self.names):
            sp = SPEC.get(nm)
            if not sp: continue
            used = set()
            for it in sp.get("els", []):
                kw, spec = it[0], it[1]
                if spec[0] not in SND: continue
                if isinstance(kw, (int, float)): tt = kw
                else:
                    k2, nth = (kw.split("#") + ["0"])[:2]; tt = self.wt(i, k2, int(nth)) - 0.15
                if tt < 0.25 or round(tt, 1) in used: continue
                used.add(round(tt, 1)); snd, g = SND[spec[0]]; add(snd, self.segs[i][0] + tt, g)
        for nm, kw, snd, g in SFX.get(self.cid, []):
            i = self.names.index(nm); t = self.segs[i][0] + (self.wt(i, kw) if isinstance(kw, str) else kw); add(snd, t, g)
        mix = vo + m + fx; mix /= max(1.0, np.abs(mix).max() / 0.98)
        wavfile.write(self.d + "/mix.wav", SR, (mix * 32767).astype(np.int16))


TITLES = {"c1": "A LARGADA", "c2": "O REINADO", "c3": "A VIRADA", "c4": "O DESABAMENTO", "c5": "O TÍTULO", "c6": "A ÚLTIMA NOITE"}
GAPS = {"c6": [("g8", "end", 1.2)], "c0": [("o5", "end", 0.8)]}
SFX = {}


def render_scene(img, name, t, d, T):
    if name in SCN: SCN[name](img, t, d, T); return
    sp = SPEC[name]; i = S.i
    def kt(kw):
        if isinstance(kw, (int, float)): return kw
        nth = 0
        if "#" in kw: kw, nth = kw.split("#"); nth = int(nth)
        return S.wt(i, kw, nth) - 0.15
    b = sp.get("bg", "navy")
    if isinstance(b, tuple): kb(img, b[0], t, d, dim=b[1] if len(b) > 1 else 150, blur=b[2] if len(b) > 2 else 0)
    else: bg(img, b, T)
    if "tab" in sp:
        ra, rb = sp["tab"][:2]; hl = sp.get("hl", ())
        t0 = kt(sp["tab"][2]) if len(sp["tab"]) > 2 else 0.3; t1 = kt(sp["tab"][3]) if len(sp["tab"]) > 3 else max(t0 + 0.8, d * 0.75)
        u = (t - t0) / max(0.3, t1 - t0) if rb - ra > 1 else ((t - t0) / 1.3 if rb != ra else 1.0)
        tx0 = sp.get("tx", 70)
        if ra != rb and rb - ra > 1:  # passa rodada por rodada
            uu = max(0, min(1, u)) * (rb - ra); r = ra + int(uu); f = uu - int(uu)
            if r >= rb: r, f = rb - 1, 1.0
            table(img, r, r + 1, min(1, f * 1.4), hl, x0=tx0)
        else: table(img, ra, rb, max(0, min(1, u)), hl, x0=tx0)
    for it in sp.get("els", []):
        kw, spec, x, y = it[:4]; rot = it[4] if len(it) > 4 else 0; t0 = kt(kw)
        el = build(spec)
        if spec[0] == "stamp": x += shake(t, t0 + 0.1, 12)
        pop(img, el, x, y, t, t0, 0.3, rot)
    for it in sp.get("seq", []):  # times que vão aparecendo em sequência com X
        pass


if __name__ == "__main__":
    S = Doc(sys.argv[1])
    import scenes  # noqa: E402,F401  (registra SPEC/SCN)
    cmd = sys.argv[2]
    if cmd == "prev":
        ts = [float(x) for x in sys.argv[3:]] or [s0 + min(2.5, (s1 - s0) * 0.8) for s0, s1 in S.segs]
        S.preview(ts, S.d + "/sheet.jpg")
    elif cmd == "part":
        n = int(S.total * FPS); k, K = int(sys.argv[3]), int(sys.argv[4]); S.render_part(n * k // K, n * (k + 1) // K, f"{S.d}/p{k}.mp4")
    elif cmd == "final":
        S.mix(); K = int(sys.argv[3])
        open(S.d + "/l.txt", "w").write("".join(f"file 'p{k}.mp4'\n" for k in range(K)))
        subprocess.run(f"cd {S.d} && ffmpeg -loglevel error -y -f concat -safe 0 -i l.txt -c copy v.mp4 && ffmpeg -loglevel error -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest final.mp4", shell=True, check=True)
        print("ok", S.d + "/final.mp4")
