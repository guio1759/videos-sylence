"""linha do tempo + legendas (palavras com tempo)"""
import sys, json, re, math, difflib, unicodedata, functools, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
D = "/home/claude/col/"; sys.path.insert(0, D); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from fonts import F
FPS = 30
J = json.load(open(D + "words.json")); SEGS = [tuple(s) for s in J["segs"]]; SEG = {k: (a, b) for k, sp, a, b in SEGS}; SPK = {k: sp for k, sp, a, b in SEGS}
KEYS = [s[0] for s in SEGS]; TOTAL = J["total"]; TXT = J["txt"]; LIPS = json.load(open(D + "lips.json"))
RED = (214, 28, 36); YEL = (255, 214, 0); WHITE = (255, 255, 255); INK = (12, 12, 14)
def fI(s): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", s)
def cl(u, a=0., b=1.): return max(a, min(b, u))
def ease(u): u = cl(u); return u * u * (3 - 2 * u)
def back(u): u = cl(u); k = 1.7; return 1 + (k + 1) * (u - 1) ** 3 + k * (u - 1) ** 2
def norm(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
def lz(t, d, a, b): return a + (b - a) * ease(t / max(d, 1e-3))
def ln(t, d, a, b): return a + (b - a) * cl(t / max(d, 1e-3))
CAPS = []
for k, sp, a, b in SEGS:
    if sp == "S": continue
    sw = re.findall(r"\S+", TXT[k]); wh = [w for w in J["words"] if w["spk"] == k]
    A = [norm(x) for x in sw]; B = [norm(x["w"]) for x in wh]; tm = [None] * len(sw)
    for bl in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for i in range(bl.size): tm[bl.a + i] = (wh[bl.b + i]["t0"], wh[bl.b + i]["t1"])
    L = [max(1, len(x)) for x in A]
    for i in range(len(sw)):   # interpola o que não alinhou entre os vizinhos
        if tm[i] is None:
            p = next((tm[j][1] for j in range(i - 1, -1, -1) if tm[j]), a); n = next((tm[j][0] for j in range(i + 1, len(sw)) if tm[j]), b); tm[i] = (p, max(p + .1, min(n, p + .06 * L[i] + .1)))
    for i in range(1, len(sw)): tm[i] = (max(tm[i][0], tm[i - 1][0] + .04), max(tm[i][1], tm[i - 1][0] + .12))
    for i in range(len(sw)): CAPS.append({"w": sw[i], "t0": tm[i][0], "t1": tm[i][1], "k": k})
def chunk(ws, n=5):
    out = []; cur = []
    for i, w in enumerate(ws):
        cur.append(w)
        if len(cur) >= n or re.search(r"[.!?…:]$", w["w"]) or (len(cur) >= 3 and w["w"].endswith(",")) or i == len(ws) - 1 or ws[i + 1].get("k") != w.get("k"): out.append(cur); cur = []
    return out
CHUNKS = chunk(CAPS)
LABEL = {"C": (120, 230, 255), "O": (255, 190, 120), "N": YEL}
def wt(k, word, d=0.0, nth=1):
    for c in CAPS:
        if c["k"] == k and (norm(c["w"]) == norm(word) if len(norm(word)) <= 2 else norm(c["w"]).startswith(norm(word))):
            nth -= 1
            if nth == 0: return c["t0"]
    return SEG[k][0] + d
MS = {"A": (0, 1), "B": (.22, 1.05), "C": (.5, 1.0), "D": (.9, 1.05), "E": (.45, .8), "F": (.25, .65), "G": (.18, .95), "H": (.4, .95), "X": (0, 1)}
def lipm(k, T):
    for a, b, v in LIPS.get(k, []):
        if a <= T < b: return MS[v]
    return (0, 1)
@functools.lru_cache(4000)
def text_im(s, fname, size, fill, stroke, sc=INK):
    f = fI(size) if fname == "inter" else F(fname, size); bb = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textbbox((0, 0), s, font=f, stroke_width=stroke)
    
    if fname == "inter": q = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textbbox((0, 0), "ÃHÇ", font=f, stroke_width=stroke); bb = (bb[0], q[1], bb[2], q[3])
    im = Image.new("RGBA", (int(bb[2] - bb[0] + 8), int(bb[3] - bb[1] + 8)), (0, 0, 0, 0)); ImageDraw.Draw(im).text((4 - bb[0], 4 - bb[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc); return im
