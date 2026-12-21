"""Motor do ESPELHO: tudo em cairo num quadro só; mundo quadrado 1920x1920 (cenário) e câmera que serve 16:9 e 9:16 nativo."""
import sys, json, re, math, difflib, unicodedata, functools, random
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
D = "/home/claude/esp/"; sys.path.insert(0, D); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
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
LABEL = {"V": (190, 150, 255), "A": (255, 190, 120), "K": (120, 230, 255), "N": YEL}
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
# ---------------- cairo <-> PIL
def surf(im):
    a = np.asarray(im.convert("RGBA")).astype(np.float32); al = a[:, :, 3:4] / 255; b = np.dstack([a[:, :, 2:3] * al, a[:, :, 1:2] * al, a[:, :, 0:1] * al, a[:, :, 3:4]]).astype(np.uint8).copy(order="C")
    s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, im.width, im.height); return s
GRADE = {  # (saturação, multiplicador rgb, ganho)
 "dia": (1.0, (1.0, .98, .93)), "manha": (1.05, (1.06, 1.0, .88)), "tarde": (.95, (1.02, .86, .72)), "noite": (.55, (.24, .30, .50)), "noite2": (.6, (.34, .40, .62)), "breu": (.5, (.12, .15, .27)),
 "raio": (.45, (1.05, 1.15, 1.45)), "vela": (.8, (.50, .38, .30)), "vidro": (.35, (.30, .42, .50)), "vidrodia": (.5, (.70, .84, .88)), "vermelho": (.4, (.7, .16, .16)), "frio": (.5, (.62, .72, .86))}
@functools.lru_cache(60)
def bgs(name, grade="dia", blur=0, mirror=False):
    im = Image.open(D + f"bg/{name}.jpg").convert("RGB")
    if name == "ceu": im = im.crop((40, 20, 984, 964))
    im = im.resize((1920, 1920), Image.LANCZOS)
    if mirror: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    sat, mul = GRADE[grade]; im = ImageEnhance.Color(im).enhance(sat)
    im = Image.fromarray((np.asarray(im).astype(np.float32) * np.array(mul, np.float32)).clip(0, 255).astype(np.uint8))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    return surf(im)
@functools.lru_cache(4000)
def text_im(s, fname, size, fill, stroke, sc=INK):
    f = fI(size) if fname == "inter" else F(fname, size); bb = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textbbox((0, 0), s, font=f, stroke_width=stroke)
    
    if fname == "inter": q = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textbbox((0, 0), "ÃHÇ", font=f, stroke_width=stroke); bb = (bb[0], q[1], bb[2], q[3])
    im = Image.new("RGBA", (int(bb[2] - bb[0] + 8), int(bb[3] - bb[1] + 8)), (0, 0, 0, 0)); ImageDraw.Draw(im).text((4 - bb[0], 4 - bb[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc); return im
@functools.lru_cache(4000)
def text_s(*a): im = text_im(*a); return surf(im), im.width, im.height
class V:
    """quadro: v.c = contexto em coordenadas do MUNDO depois de cam(); v.s = contexto em pixels da tela"""
    def __init__(s, T, W=1920, H=1080):
        s.T = T; s.W, s.H = W, H; s.port = H > W; s.sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); s.c = cairo.Context(s.sf); s.z = 1; s.cx = s.cy = 960; s.flash = 0
        s.c.set_source_rgb(0, 0, 0); s.c.paint()
    def cam(s, cx, cy, z, p=None, shake=0.0, free=False):
        """p = (cx,cy,z) próprio do 9:16. free = não prende a câmera dentro do cenário (cenas desenhadas)"""
        if s.port: cx, cy, z = p if p else (cx, cy, z * .9)
        zmin = max(s.W, s.H) / 1920
        if not free: z = max(zmin, z)
        w, h = s.W / z, s.H / z; cx += math.sin(s.T * 63) * shake / z; cy += math.cos(s.T * 57) * shake / z
        cx += math.sin(s.T * .5) * 5 / z; cy += math.cos(s.T * .37) * 4 / z   # respiração da câmera
        if not free: cx = cl(cx, w / 2, 1920 - w / 2); cy = cl(cy, h / 2, 1920 - h / 2)
        s.z, s.cx, s.cy = z, cx, cy; c = s.c; c.identity_matrix(); c.translate(s.W / 2, s.H / 2); c.scale(z, z); c.translate(-cx, -cy); return s
    def bg(s, name, grade="dia", grade2=None, u=0.0, blur=0, mirror=False):
        c = s.c; c.set_source_surface(bgs(name, grade, blur, mirror), 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()
        if grade2 and u > .004: c.set_source_surface(bgs(name, grade2, blur, mirror), 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(cl(u))
        return s
    def px(s): s.c.identity_matrix(); return s.c
    def glow(s, x, y, r, col, a, op=cairo.OPERATOR_ADD):
        c = s.c; g = cairo.RadialGradient(x, y, 0, x, y, r); k = [v / 255 for v in col]; g.add_color_stop_rgba(0, *k, a); g.add_color_stop_rgba(.5, *k, a * .35); g.add_color_stop_rgba(1, *k, 0); c.save(); c.set_operator(op); c.set_source(g); c.paint(); c.restore()
    def vig(s, a=.6, cx=.5, cy=.5, r0=.25, r1=.75, col=(0, 0, .02)):
        c = s.c; c.save(); c.identity_matrix(); R = math.hypot(s.W, s.H) / 2 * 1.0; x, y = s.W * cx, s.H * cy; g = cairo.RadialGradient(x, y, R * r0 * 1.2, x, y, R * r1 * 1.6); g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(1, *col, a); c.set_source(g); c.paint(); c.restore()
    def wash(s, col, a):
        if a > .003: c = s.c; c.save(); c.identity_matrix(); c.set_source_rgba(*[v / 255 for v in col], cl(a)); c.paint(); c.restore()
    def tx(s, t, size, x, y, col=WHITE, stroke=8, font="anton", a=1.0, sc=1.0, rot=0.0, maxw=None):
        su, w, h = text_s(t, font, size, col, stroke)
        if maxw and w > maxw: sc *= maxw / w
        if a <= .003 or sc <= .003: return
        c = s.c; c.save(); c.identity_matrix(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); c.set_source_surface(su, -w / 2, -h / 2); c.paint_with_alpha(cl(a)); c.restore()
    def out(s):
        s.sf.flush(); return np.ndarray((s.H, s.sf.get_stride() // 4, 4), np.uint8, s.sf.get_data())[:, :s.W, 2::-1]
from contextlib import contextmanager
@contextmanager
def tint(c, col, a, a2=1.0):
    """desenha num grupo e aplica cor de luz por cima só do desenho"""
    c.push_group(); yield
    c.save(); c.identity_matrix(); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(*col, cl(a)); c.paint(); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(cl(a2))
def caption(v, ch, t, hot=YEL, y=None):
    cur = None
    for c in ch:
        if c[0]["t0"] - .05 <= t < c[-1]["t1"] + .25: cur = c
    if not cur: return
    words = [re.sub(r"[.,!?…:]+$", "", w["w"]).upper() for w in cur]; ci = max([i for i, w in enumerate(cur) if w["t0"] - .03 <= t] or [0])
    size = 78 if v.port else 60; y = y or (1500 if v.port else 975); items = list(enumerate(words))
    rows = [items] if (not v.port or len(words) <= 2) else [items[:(len(words) + 1) // 2], items[(len(words) + 1) // 2:]]
    for r, row in enumerate(rows):
        S = size; mx = v.W - (110 if v.port else 240); gap = 18
        def ms(S): f = fI(S); ws = [f.getlength(w) for _, w in row]; return ws, sum(ws) + gap * (len(ws) - 1)
        ws, tot = ms(S)
        if tot > mx: S = int(S * mx / tot); ws, tot = ms(S)
        x = v.W / 2 - tot / 2
        for (i, w), wl in zip(row, ws): v.tx(w, S, x + wl / 2, y + r * 92, hot if i == ci else WHITE, 9, "inter"); x += wl + gap
