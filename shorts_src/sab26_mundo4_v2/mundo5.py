"""SÁB 26/12 12:30 — NESSE MUNDO #4 v2: cenas ilustradas (FLUX.2 dev no Cloudflare, grátis: lote2..5.py), paralaxe 2.5D, escudos REAIS colados na cena.
Preparo: python3 build.py (voz) ; python3 prep_img.py (camadas). Uso: python3 mundo5.py prev t.. | part k K | final K  (pasta /home/claude/mundo5/m, motor /home/claude/w4)."""
import sys, os, functools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/w4"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from extra import *
import cv2, fonts
sys.modules.pop("scripts", None); sys.path.insert(0, HERE)
from scripts import MUNDO
cv2.setNumThreads(1)
L = "/home/claude/mundo5/l/"; LG = "/home/claude/videos-sylence/assets/logos/"; HD = "/home/claude/videos-sylence/assets/logos_hd/"
YEL = (255, 214, 10); INKB = (28, 60, 205); REDL = (255, 50, 50); GR = (18, 150, 80)
SW, SH = 768, 1344  # coordenadas da ilustração


def wt(i, w, d=0.5, k=0):
    h = [c["t0"] for c in S.caps if S.segs[i][0] - .05 <= c["t0"] <= S.segs[i][1] + .3 and norm(c["w"]).startswith(norm(w))]
    return h[k] - S.segs[i][0] if len(h) > k else d


def E(u): u = clamp(u); return u * u * (3 - 2 * u)
@functools.lru_cache(None)
def layer(k):
    fg = cv2.imread(L + k + "_fg.png", -1)
    if k not in PARA: return fg[..., :3].copy(), None  # máscara com falha: só câmera, sem separar camadas
    return cv2.imread(L + k + "_bg.png"), fg
PARA = {"braco", "gemeos", "pulseira", "mae", "juiz", "enfermeira", "final", "salto2"}
@functools.lru_cache(None)
def crest(k):
    im = Image.open((HD if os.path.exists(HD + k + ".png") else LG) + k + ".png").convert("RGBA"); return im.crop(im.getchannel("A").getbbox())
@functools.lru_cache(400)
def crestH(k, h): c = crest(k); return c.resize((max(1, int(c.width * h / c.height)), h), Image.LANCZOS)


def pen(h, u=1.0, col=INKB):
    """Escudo torto feito de caneta por criança; u = quanto já foi riscado."""
    q = 2; Hh = int(h * q); Ww = int(Hh * .9); im = Image.new("RGBA", (Ww, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lw = max(3, int(Hh * .035)); R = random.Random(5)
    P = lambda pts: [(x * Ww, y * Hh) for x, y in pts]
    st = [(.5 + (.12 if j % 2 == 0 else .05) * math.cos(-1.57 + j * .628), .27 + (.12 if j % 2 == 0 else .05) * math.sin(-1.57 + j * .628)) for j in range(11)]
    paths = [[(.10, .10), (.35, .13), (.62, .09), (.90, .12), (.92, .35), (.88, .58), (.74, .78), (.52, .95), (.28, .80), (.13, .60), (.08, .36), (.11, .08)],
             [(.12, .43), (.40, .41), (.66, .44), (.89, .41)], st, [(.40, .52), (.41, .80)], [(.40, .53), (.56, .52), (.60, .58), (.55, .64), (.41, .65), (.59, .67), (.62, .74), (.55, .80), (.41, .80)]]
    paths += [[(.17 + j * .07, .47 + (j % 2) * .02), (.14 + j * .06, .60 + j * .02)] for j in range(3)] + [[(.70 + j * .06, .47), (.67 + j * .05, .66 - j * .04)] for j in range(3)]
    n = u * len(paths)
    for j, p in enumerate(paths):
        f = clamp(n - j)
        if f <= 0: break
        pts = []
        for a, b in zip(p, p[1:]):
            for z in range(8): v = z / 8; pts.append((a[0] + (b[0] - a[0]) * v + .004 * math.sin(z * 2 + a[1] * 30), a[1] + (b[1] - a[1]) * v + .004 * math.cos(z * 2.3 + a[0] * 20)))
        pts.append(p[-1]); pts = P(pts[:max(2, int(len(pts) * f))]); d.line(pts, fill=col + (235,), width=lw if j < 5 else lw // 2 + 1, joint="curve")
        for x, y in (pts[0], pts[-1]): d.ellipse((x - lw / 2, y - lw / 2, x + lw / 2, y + lw / 2), fill=col + (235,))
    return im.resize((Ww // q, Hh // q), Image.LANCZOS)


def bgra(im): return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
def over(dst, src, x, y, a=1.0, mode="n"):
    """cola src BGRA centrado em (x,y) sobre dst BGR (ou BGRA), em pixels da camada"""
    h, w = src.shape[:2]; x0, y0 = int(x - w / 2), int(y - h / 2); X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(dst.shape[1], x0 + w), min(dst.shape[0], y0 + h)
    if X1 <= X0 or Y1 <= Y0: return
    s = src[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; al = s[..., 3:4].astype(np.float32) / 255 * a; D = dst[Y0:Y1, X0:X1]; c = s[..., :3].astype(np.float32)
    if mode == "tat": c = c * (.35 + .65 * D[..., :3].astype(np.float32) / 255)  # tatuagem: pega a sombra da pele
    D[..., :3] = (D[..., :3] * (1 - al) + c * al).astype(np.uint8)
    if D.shape[2] == 4: D[..., 3:4] = np.maximum(D[..., 3:4], (al * 255).astype(np.uint8))


def shot(name, cam, T, stick=(), par=1.0, tv=None, noise=True):
    """cam = (cx, cy, zoom) na ilustração 768x1344. stick = [(imgRGBA, x, y, altura, alpha, rot, camada 'f'|'b', modo)]. Devolve frame BGR 1080x1920."""
    bg, fg = layer(name); K = bg.shape[1] / SW; cx_, cy_, z = cam
    if noise: cx_ += 3 * math.sin(T * .9); cy_ += 3 * math.cos(T * .7)
    sticks = {"f": [], "b": []}
    for s in stick: sticks[s[6] if fg is not None else "b"].append(s)
    if sticks["b"] or tv: bg = bg.copy()
    if sticks["f"]: fg = fg.copy()
    for lay, D in (("b", bg), ("f", fg)):
        if D is None: continue
        for im, x, y, h, a, r, _, mode in sticks[lay]:
            e = im.resize((max(1, int(im.width * h * K / im.height)), max(1, int(h * K))), Image.LANCZOS)
            if r: e = e.rotate(r, expand=True, resample=Image.BICUBIC)
            over(D, bgra(e), x * K, y * K, a, mode)
    if tv is not None:
        for D in (bg, fg):
            if D is not None: tela(D, tv[0], tv[1], K)
    base = H / SH
    def M(zz, px, py):
        s = zz * base / K; hw, hh = W / 2 / (zz * base), H / 2 / (zz * base)
        X = min(max(px, hw), SW - hw) if SW > 2 * hw else SW / 2; Y = min(max(py, hh), SH - hh)
        return np.float32([[s, 0, W / 2 - X * K * s], [0, s, H / 2 - Y * K * s]])
    out = cv2.warpAffine(bg, M(max(1.0, z), cx_, cy_), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if fg is None: return out
    zf = max(1.0, z) * (1 + .035 * par * E((z - 1) * 2)); m = M(max(1.0, z), cx_, cy_); k = zf / max(1.0, z)
    # a frente anda um pouco mais que o fundo (paralaxe), ancorada no centro da câmera e na base
    dx = 9 * par * math.sin(T * .8); m2 = m.copy(); m2[0] = m[0] * k; m2[1] = m[1] * k; m2[0, 2] += W / 2 * (1 - k) + dx; m2[1, 2] += H * .62 * (1 - k)
    f = cv2.warpAffine(fg, m2, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    a = f[..., 3:4].astype(np.uint16); out = ((f[..., :3].astype(np.uint16) * a + out.astype(np.uint16) * (255 - a)) // 255).astype(np.uint8)
    return out


def tela(D, im, quad, K):
    """projeta im (PIL RGB) no quadrilátero, só onde a ilustração é verde-chroma"""
    s = bgra(im.convert("RGBA")); h, w = s.shape[:2]; P = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(quad) * K)
    q = np.array(quad) * K; x0, y0 = np.maximum(0, q.min(0) - 12).astype(int); x1, y1 = (q.max(0) + 12).astype(int); R = D[y0:y1, x0:x1]
    P = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]], float) @ P; wp = cv2.warpPerspective(s, P, (R.shape[1], R.shape[0]), borderMode=cv2.BORDER_REPLICATE)
    r = R[..., :3].astype(np.int16); g_ = r[..., 1] - np.maximum(r[..., 0], r[..., 2]); al = np.clip((g_ - 40) / 60.0, 0, 1).astype(np.float32); pm = np.zeros(al.shape, np.uint8); cv2.fillConvexPoly(pm, (cv2.convexHull(np.float32(q - (x0, y0)))).astype(np.int32), 1); al = al * cv2.dilate(pm, np.ones((9, 9))); al = cv2.GaussianBlur(cv2.dilate(al, np.ones((5, 5))), (0, 0), 1)[..., None]
    R[..., :3] = (R[..., :3] * (1 - al) + wp[..., :3] * al).astype(np.uint8)


def grade(f, sat=1.0, mul=(1, 1, 1), add=0):
    x = f.astype(np.float32); g_ = x.mean(2, keepdims=True); x = g_ + (x - g_) * sat; return np.clip(x * np.float32(mul[::-1]) + add, 0, 255).astype(np.uint8)
def vinh(f, k=.45):
    return np.clip(f * VIN[k], 0, 255).astype(np.uint8)
class _V(dict):
    def __missing__(s, k):
        y, x = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((x - W / 2) / (W * .75)) ** 2 + ((y - H * .47) / (H * .62)) ** 2); s[k] = (1 - k * np.clip(r - .45, 0, 1) * 1.6)[..., None].astype(np.float32); return s[k]
VIN = _V()
@functools.lru_cache(40)
def glowim(r, col):
    y, x = np.mgrid[-r:r, -r:r].astype(np.float32) / r; a = np.clip(1 - np.sqrt(x * x + y * y), 0, 1) ** 2; return a[..., None] * np.float32(col[::-1])
def glow(f, x, y, r, col=(255, 210, 90), k=.8):
    if k <= 0: return
    g_ = glowim(int(r) // 20 * 20 + 20, col); r = g_.shape[0] // 2; x, y = int(x), int(y); X0, Y0, X1, Y1 = max(0, x - r), max(0, y - r), min(W, x + r), min(H, y + r)
    if X1 > X0 and Y1 > Y0: f[Y0:Y1, X0:X1] = np.clip(f[Y0:Y1, X0:X1] + g_[Y0 - y + r:Y1 - y + r, X0 - x + r:X1 - x + r] * k, 0, 255).astype(np.uint8)
def faiscas(f, T, x, y, n=40, col=(255, 220, 110), spread=330, up=420, seed=2):
    R = random.Random(seed)
    for _ in range(n):
        a, b, c, v = R.random(), R.random(), R.random(), .3 + R.random() * .5; u = (T * v + a) % 1
        glow(f, x + (b - .5) * spread * 2 * (.4 + u) + 20 * math.sin(T * 2 + c * 9), y + 80 - u * up * (1 + c), 8 + 16 * c, col, math.sin(u * math.pi))
def chuva(f, T, n=90, a=.35):
    o = np.zeros_like(f); R = random.Random(4)
    for _ in range(n):
        v = 1.6 + R.random() * 1.2; l = 40 + R.random() * 60; y = ((T * v + R.random()) % 1) * (H + 200) - 100; x = R.random() * (W + 200) - 60 - y * .12; cv2.line(o, (int(x), int(y)), (int(x - l * .13), int(y + l)), (255, 240, 225), 2, cv2.LINE_AA)
    cv2.addWeighted(f, 1, o, a, 0, f)
def papel(f, T, n=80, cols=((80, 200, 255), (255, 255, 255), (60, 120, 255), (255, 214, 10))):
    R = random.Random(9)
    for _ in range(n):
        v = .16 + R.random() * .2; y = ((T * v + R.random()) % 1) * (H + 80) - 40; x = R.random() * W + 40 * math.sin(T * 2 + R.random() * 9); s = 8 + R.random() * 12; a = T * 4 + R.random() * 6
        p = np.array([[math.cos(a) * s, math.sin(a) * s], [-math.sin(a) * s * .4, math.cos(a) * s * .4], [-math.cos(a) * s, -math.sin(a) * s], [math.sin(a) * s * .4, -math.cos(a) * s * .4]]) + (x, y); cv2.fillConvexPoly(f, p.astype(np.int32), R.choice(cols)[::-1], cv2.LINE_AA)
def raios(f, x, y, T, col, k=.25, n=14):
    o = np.zeros((H // 4, W // 4, 3), np.uint8)
    for j in range(n):
        a = T * .25 + j * 6.283 / n; p = np.array([[x, y], [x + 2600 * math.cos(a - .09), y + 2600 * math.sin(a - .09)], [x + 2600 * math.cos(a + .09), y + 2600 * math.sin(a + .09)]]) / 4; cv2.fillConvexPoly(o, p.astype(np.int32), col[::-1], cv2.LINE_AA)
    cv2.addWeighted(f, 1, cv2.resize(cv2.GaussianBlur(o, (0, 0), 3), (W, H)), k, 0, f)
def treme(f, t, t0, amp=22, d=.4):
    if not t0 <= t < t0 + d: return f
    k = amp * (1 - (t - t0) / d) ** 2; return cv2.warpAffine(f, np.float32([[1, 0, k * math.sin(t * 95)], [0, 1, k * math.cos(t * 83)]]), (W, H), borderMode=cv2.BORDER_REFLECT)
def flash(f, t, t0, a=.8, d=.16):
    if t0 <= t < t0 + d: k = a * (1 - (t - t0) / d); np.copyto(f, (f * (1 - k) + 255 * k).astype(np.uint8))
def show(img, f): img.paste(Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)))
def cam(a, b, u): u = E(u); return tuple(p + (q - p) * u for p, q in zip(a, b))
def soco(t, t0, k=.10, d=.3): return k * (1 - clamp((t - t0) / d)) ** 2 if t >= t0 else 0
def halo(im, r=16, col=(255, 255, 255)):
    p = r * 2; o = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p), (0, 0, 0, 0)); a = Image.new("L", o.size, 0); a.paste(im.getchannel("A"), (p, p)); b = a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(r * .6)); o.paste(Image.new("RGBA", o.size, col + (255,)), (0, 0), b.point(lambda v: int(v * .85))); o.alpha_composite(im, (p, p)); return o
@functools.lru_cache(60)
def esc(k, h): return halo(crestH(k, h))
@functools.lru_cache(8)
def penH(h, col=INKB): return pen(h, 1, col)
def T1(s, size, col=WHITE, st=14): return text_el(s, fonts.F("anton", size), col, st)
def big(img, s, y, t, t0, size=130, col=WHITE, rot=0): pop(img, T1(s, size, col), W / 2, y, t, t0, .22, rot)


def tvim(fase, t):
    im = Image.new("RGB", (800, 520), (34, 140, 62)); d = ImageDraw.Draw(im)
    for j in range(8): d.rectangle((j * 100, 0, j * 100 + 50, 520), fill=(40, 156, 70))
    d.rectangle((180, 60, 620, 330), outline="white", width=10)
    for j in range(1, 11): d.line((180 + j * 40, 60, 180 + j * 40, 330), fill=(210, 230, 215), width=2)
    for j in range(1, 7): d.line((180, 60 + j * 39, 620, 60 + j * 39), fill=(210, 230, 215), width=2)
    d.line((0, 330, 800, 330), fill="white", width=8); u = clamp(t / .5); x, y, r = 120 + 400 * u, 470 - 300 * u, 38 - 12 * u; d.ellipse((x - r, y - r, x + r, y + r), fill="white", outline="black", width=5)
    if fase == 0 and t > .45: d.text((400, 430), "GOOOL!", font=fonts.F("anton", 130), fill=YEL, anchor="mm", stroke_width=8, stroke_fill="black")
    if fase == 1:
        im = Image.blend(im, Image.new("RGB", im.size, (30, 6, 10)), .7); d = ImageDraw.Draw(im); d.rounded_rectangle((250, 50, 550, 200), 20, fill=(16, 20, 32), outline="white", width=6); d.text((400, 122), "VAR", font=fonts.F("anton", 110), fill="white", anchor="mm")
        d.rectangle((0, 250, 800, 450), fill=(215, 25, 35)); d.text((400, 348), "GOL ANULADO", font=fonts.F("anton", 130), fill="white", anchor="mm")
    return im
TVQ = [(97, 149), (649, 40), (693, 437), (139, 501)]
def fone():
    im = Image.new("RGB", (360, 700), (18, 24, 44)); d = ImageDraw.Draw(im); d.text((180, 110), "21:47", font=fonts.F("anton", 90), fill="white", anchor="mm"); d.rounded_rectangle((16, 230, 344, 470), 34, fill=(245, 245, 250)); d.text((180, 290), "AMOR", font=fonts.F("anton", 58), fill=(230, 40, 90), anchor="mm"); d.text((180, 390), "TÁ NASCENDO!", font=fonts.F("anton", 60), fill=(20, 20, 30), anchor="mm"); return im
FQ = [(479, 756), (657, 777), (398, 978), (222, 939)]
def placar(a, b, clock, ka, kb, w=860):
    im = Image.new("RGBA", (w, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 20, w, 170), 26, fill=(10, 14, 24, 240), outline=(255, 255, 255, 220), width=5)
    for k, x in ((ka, 100), (kb, w - 100)): e = halo(penH(130, (90, 170, 255)), 6) if k == "PEN" else crestH(k, 130); im.alpha_composite(e, (int(x - e.width / 2), int(95 - e.height / 2)))
    d.text((w / 2, 92), f"{a}  x  {b}", font=fonts.F("anton", 120), fill="white", anchor="mm"); d.rounded_rectangle((w / 2 - 95, 150, w / 2 + 95, 226), 16, fill=(220, 30, 40)); d.text((w / 2, 187), clock, font=fonts.F("anton", 56), fill="white", anchor="mm"); return im


ROL = ["COR", "FLA", "SAO", "SAN", "VAS", "GRE", "FLU", "CAM", "CRU", "BAH", "INT", "PAL"]
BR = (392, 845)  # meio do antebraço do bebê


def s0(img, t, T):  # a regra: roleta de escudos reais no pulso, trava no Palmeiras
    te = wt(0, "escolhe", .95); tf = wt(0, "aparece", 4.6); tl = wt(0, "pulso", 5.5) + .1
    if t < tf - .1: k = ROL[int(t / .15) % 11] if t < te or t > te + .5 else ROL[int(te / .15) % 11]
    elif t < tl: k = ROL[int(max(0, t - tf) ** .7 / .16) % 11]
    else: k = "PAL"
    z = 1.32 - .22 * E(t / 1.2) + .3 * E((t - 1.6) / (tl - 1.6)) + soco(t, te, .16) + soco(t, tl, .2)
    f = shot("braco", (392, 800, z), T, [(crest(k), *BR, 225, .95, 0, "f", "tat")]); f = vinh(grade(f, 1.1), .55); y = H / 2 + (BR[1] - 800) * z * H / SH
    glow(f, 545, y, 420, k=.35 + .15 * math.sin(T * 9)); faiscas(f, T, 545, y, 46); flash(f, t, te, .55); flash(f, t, tl); show(img, treme(treme(f, t, te), t, tl, 26))
    if t < 2.6: big(img, "VOCÊ NÃO ESCOLHE", 370, t, -1, 118); big(img, "O SEU TIME", 505, t, -1, 128, YEL)
    else: big(img, "O ÚLTIMO GOL ESCOLHE", 380, t, wt(0, "último", 2.6), 104, YEL)


def s1(img, t, T):  # gêmeos: Palmeiras x Corinthians
    tp, tc, tn = wt(1, "palmeiras", 4), wt(1, "corinthians", 5), wt(1, "natal", 5.8)
    if t < tp - .15: c = cam((384, 700, 1.25), (384, 690, 1.02), t / tp)
    elif t < tc - .3: c = (235, 700, 1.5 + soco(t, tp, .15))
    elif t < tn - .1: c = (545, 700, 1.5 + soco(t, tc, .15))
    else: c = cam((384, 760, 1.12), (384, 700, 1.0), (t - tn) / 2)
    st = [(crest("PAL"), 262, 868, 66, 1, 0, "f", "n")] if t > tp else []; st += [(crest("COR"), 612, 868, 70, 1, 0, "f", "n")] if t > tc else []
    f = vinh(shot("gemeos", c, T, st), .4); flash(f, t, tp, .5); flash(f, t, tc, .5); show(img, treme(treme(f, t, tp), t, tc))
    if t < tp - .15: big(img, "10 MINUTOS", 380, t, wt(1, "dez", 1.6) - .1, 140, YEL); big(img, "DE DIFERENÇA", 510, t, wt(1, "minutos", 2) - .05, 100)
    elif t < tc - .3: pop(img, esc("PAL", 300), W / 2 + 220, 460, t, tp - .1, .25, 6)
    elif t < tn - .1: pop(img, esc("COR", 300), W / 2 - 220, 460, t, tc - .1, .25, -6)
    else:
        pop(img, esc("PAL", 230), 210, 470, t, tn - .1, .2, 8); pop(img, esc("COR", 230), 870, 470, t, tn - .1, .2, -8); big(img, "X", 470, t, tn, 170, REDL); big(img, "NATAL EM PAZ? NUNCA.", 1240, t, wt(1, "guerra", 7) - .15, 92, YEL, -3)


def s2(img, t, T):  # filho de vascaíno que nasceu Flamengo
    tv, tf, tm = wt(2, "vascaino", .9), wt(2, "flamengo", 1.9), wt(2, "munhequeira", 3)
    c = (384, 330, 1.7 + soco(t, .05, .1)) if t < tf - .35 else cam((384, 700, 1.0), (384, 1120, 1.75), (t - tf + .35) / .5)
    st = [(crest("VAS"), 545, 425, 92, 1, 0, "f", "n")]
    a = clamp((t - tf) / .25) * (1 if t < tm else .55 + .45 * math.sin(T * 8)); st += [(crest("FLA"), 384, 1138, 100, a, 0, "f", "tat")] if t > tf else []
    f = vinh(shot("pulseira", c, T, st), .5)
    if t > tf: glow(f, 540, 1130, 340, (255, 70, 50), .4 + .2 * math.sin(T * 8))
    flash(f, t, tf, .5); show(img, treme(f, t, tf))
    if t < tf - .35: pop(img, esc("VAS", 250), 850, 440, t, tv - .1, .25, 6)
    else: big(img, "ESCONDE ATÉ HOJE", 400, t, tm - .1, 112, YEL, -2)


def s3(img, t, T):  # Bento nasce no segundo do gol anulado
    tg, tv = wt(3, "gol", 2.4), wt(3, "var", 3)
    c = cam((384, 760, 1.35), (384, 640, 1.0), t / 2) if t < tv - .15 else cam((395, 270, 1.35), (395, 280, 1.5), (t - tv) / 2)
    tv0 = tvim(0, t - tg + .5) if t < tv - .1 else tvim(1, 1)
    f = shot("parto", c, T, tv=(tv0, TVQ)); f = vinh(grade(f, .9 if t > tv else 1), .5)
    if t > tv - .1: f = grade(f, 1, (1.1, .8, .8))
    flash(f, t, tg - .1, .4); flash(f, t, tv - .1, .6); show(img, treme(f, t, tv - .1, 30))
    if t < tv - .15: big(img, "BENTO", 1200, t, wt(3, "bento", 1) - .1, 170, YEL, -3)


def s4(img, t, T):  # pulso vazio
    f = shot("braco", cam((392, 800, 1.25), (392, 830, 1.5), t / 2.4), T); f = vinh(grade(f, .18, (.62, .74, 1.0)), .8); show(img, f); big(img, "VAZIO", 420, t, wt(4, "vazio", 1.2) - .1, 190)


def s5(img, t, T):  # escola
    c = cam((384, 420, 1.35), (384, 700, 1.0), t / 1.3); st = []
    for j, (k, x) in enumerate((("SAO", 140), ("SAN", 262), ("FLA", 384), ("GRE", 500), ("PAL", 612))): st.append((crest(k), x, 268 + (14 if j % 2 else 0) + 5 * math.sin(T * 4 + j), 92 * back(clamp((t - j * .09 + .2) / .25)) + 1, 1, 0, "b", "n"))
    show(img, vinh(shot("escola", c, T, st), .35))


def s6(img, t, T):  # desenha de caneta / a água leva
    te, tn, tl = wt(6, "escudo", 1.9), wt(6, "noite", 3.5), wt(6, "levava", 4.3)
    if t < te - .4: f = shot("desenha", cam((400, 760, 1.0), (300, 860, 1.35), t / 1.6), T)
    elif t < tn - .35:
        u = clamp((t - te + .4) / 1.15); f = shot("antebraco", cam((330, 780, 1.15), (330, 760, 1.35), (t - te) / 1.6), T, [(pen(300, u), 285, 800, 235, .92, -28, "f", "tat")])
        if u < 1:
            z = 1.2; d = ImageDraw.Draw(img); f = caneta(f, 545 + 90 * math.sin(t * 17) * (1 - u * .3), 800 + 260 * u + 60 * math.cos(t * 13))
    else: f = grade(shot("pia", cam((330, 760, 1.05), (420, 860, 1.5), (t - tn) / 2.4), T), .85, (.85, .95, 1.1))
    show(img, vinh(f, .45))
    if t < tn - .35: big(img, "TODA MANHÃ", 400, t, wt(6, "toda", .5) - .1, 130, YEL)
    else: big(img, "TODA NOITE", 400, t, tn - .3, 130, (150, 200, 255))


@functools.lru_cache(1)
def _can():
    im = Image.new("RGBA", (90, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.polygon([(45, 0), (62, 70), (28, 70)], fill=(225, 200, 150), outline=(20, 20, 30)); d.ellipse((39, 0, 51, 14), fill=INKB)
    d.rounded_rectangle((24, 66, 66, 600), 16, fill=(35, 80, 225), outline=(15, 20, 50), width=5); d.rectangle((32, 90, 40, 580), fill=(130, 170, 255)); d.rounded_rectangle((20, 560, 70, 616), 14, fill=(20, 40, 130), outline=(15, 20, 50), width=5); return im
def caneta(f, x, y):
    im = _can(); c = Image.new("RGBA", (1300, 1300), (0, 0, 0, 0)); c.paste(im, (650 - 45, 650)); over(f, bgra(c.rotate(38, resample=Image.BICUBIC)), x, y); return f


def s7(img, t, T):  # a mãe
    td, ti = wt(7, "desenhou", 2.2), wt(7, "nenhum", 4)
    tv = wt(7, "inventa", 5.4)
    if t < td - .1: f = shot("mae", cam((384, 700, 1.0), (384, 660, 1.14), t / td), T)
    elif t < ti - .5: f = shot("antebraco", cam((330, 800, 1.35), (330, 780, 1.2), (t - td) / 1.6), T, [(pen(300, clamp((t - td + .1) / 1.1)), 285, 800, 235, .95, -28, "f", "tat")]); f = grade(f, 1.1, (1.08, 1, .85)); f = caneta(f, 545 + 80 * math.sin(t * 15), 850 + 60 * math.cos(t * 12)) if t < td + 1 else f; glow(f, 520, 960, 420, k=.35 * clamp((t - td - .9) / .3))
    else: f = shot("mae", cam((400, 540, 1.45), (430, 520, 1.7), (t - ti) / 3), T)
    faiscas(f, T, 540, 1100, 22, (255, 210, 120), 520, 700, 5); show(img, vinh(f, .4))
    if t > tv - .15: big(img, "INVENTA", 390, t, tv - .1, 170, YEL); big(img, "O TEU.", 1190, t, wt(7, "teu", 6) - .1, 190, WHITE)


def s8(img, t, T):  # time da rua / 11 a 0
    tp = wt(8, "primeiro", 3.4) - .3; tz = wt(8, "onze", 4.7)
    if t < tp:
        f = shot("time", cam((384, 860, 1.4), (384, 740, 1.0), t / 2.6), T); f = vinh(f, .3); show(img, f); tj = wt(8, "juntou", 1) - .1
        if t > tj: pop(img, halo(penH(330, (30, 70, 220)), 22), W / 2, 460, t, tj, .3, 4 * math.sin(T * 2))
    else:
        f = shot("onze", cam((384, 720, 1.0), (384, 930, 1.45), (t - tp) / 2.6), T); flash(f, t, tz - .05, .4); show(img, treme(vinh(f, .35), t, tz)); pop(img, T1("0 x 11", 260, REDL, 20), W / 2, 420, t, tz - .05, .25, -4)


def s9(img, t, T):  # Maracanã, final contra o Flamengo
    tf, tn = wt(9, "final", 4) - .15, wt(9, "nove", 6)
    num = Image.new("RGBA", (300, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(num); d.text((150, 60), "BENTO", font=fonts.F("anton", 84), fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=(20, 60, 130)); d.text((150, 240), "9", font=fonts.F("anton", 260), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(20, 60, 130))
    c = cam((384, 900, 1.5), (384, 700, 1.0), t / 3.2) if t < tn - .5 else cam((384, 700, 1.05), (384, 740, 1.9), (t - tn + .5) / .5)
    f = shot("maraca", c, T, [(num, 386, 775, 210, .96, 0, "f", "n")]); papel(f, T, 50, ((230, 30, 40), (20, 20, 20), (255, 255, 255))); f = vinh(f, .4); flash(f, t, tf, .5); show(img, treme(f, t, tf + .1))
    if t < tf: big(img, "20 ANOS DEPOIS", 390, t, .05, 128, YEL, -2)
    elif t < tn - .3: k = back(clamp((t - tf) / .3)); put2(img, halo(penH(280, (40, 110, 255)), 20), 250 - 500 * (1 - k), 440); put2(img, esc("FLA", 280), 830 + 500 * (1 - k), 440); big(img, "X", 440, t, tf + .2, 190)
def put2(img, el, x, y): paste(img, el, x, y, 1, 1, 0)


def s10(img, t, T):  # 0 a 0, 93; o celular acende
    tc, tn = wt(10, "celular", 3) - .3, wt(10, "nascendo", 4.4)
    c = cam((384, 430, 1.5), (384, 480, 1.35), t / tc) if t < tc else cam((384, 600, 1.05), (440, 860, 1.75), (t - tc) / .9)
    im = fone() if t > tc + .35 else Image.new("RGB", (360, 700), (10, 12, 20)); f = shot("banco", c, T, tv=(im, FQ)); chuva(f, T)
    if t > tc + .35: glow(f, 560, 1000, 460, (120, 190, 255), .45 + .2 * math.sin(T * 14))
    show(img, treme(vinh(f, .5), t, tc + .4, 14, .5))
    if t < tc: pop(img, placar(0, 0, "93'", "PEN", "FLA"), W / 2, 420, t, .05, .25)
    else:
        if t > tn - .15: big(img, "TÁ NASCENDO!", 420, t, tn - .15, 150, YEL, -3)


@functools.lru_cache(1)
def bola():
    a = Image.open(HERE + "/img/salto2.jpg").convert("RGBA").crop((313, 134, 424, 246)); m = Image.new("L", a.size, 0); ImageDraw.Draw(m).ellipse((2, 2, a.width - 3, a.height - 3), fill=255); a.putalpha(m.filter(ImageFilter.GaussianBlur(1))); return a
def s11(img, t, T):  # escanteio, sobe, cabeceia, gol
    ts, tc, tg = wt(11, "sobe", 1.3) - .15, wt(11, "cabeceia", 2.6), wt(11, "gol", 3.2)
    if t < tc - .25:
        u = clamp((t - .1) / (tc - .35)); f = shot("salto", cam((384, 760, 1.0), (400, 520, 1.45), (t - ts + .6) / 1.8), T, [(esc("FLA", 200), 222, 772, 58, 1, 0, "f", "n"), (esc("FLA", 200), 600, 768, 58, 1, 0, "f", "n")], par=1.6)
        x, y = 1180 - 520 * u, 760 - 900 * u + 560 * u * u; e = bola().rotate(T * 700, resample=Image.BICUBIC); s = int(70 + 70 * u); e = e.resize((s, s), Image.LANCZOS)
        for k in range(5): over(f, bgra(e), x + 26 * k, y + (20 * k if u < .5 else -4 * k), .12)
        over(f, bgra(e), x, y); chuva(f, T)
    elif t < tg - .12:
        f = shot("salto2", cam((372, 400, 1.7), (372, 385, 1.85), (t - tc + .25) / 1.0), T, [(penH(200), 430, 590, 56, 1, 0, "f", "n")]); chuva(f, T * .35, 70, .5); raios(f, 540, 520, T, (255, 255, 220), .16); flash(f, t, tc - .02, .5)
    else:
        v = t - tg + .12; f = shot("rede", (330 - 100 * E(v / 2), 960 - 60 * E(v), 1.45 - .4 * E(v / 1.4) + soco(v, 0, .35, .4)), T); chuva(f, T); flash(f, v, 0, .9, .22); f = treme(f, v, 0, 40, .7)
    show(img, vinh(f, .35))
    if ts < t < tc - .25: pass
    if t > tg: pop(img, T1("GOOOL!", 290, YEL, 22), W / 2, 470, t, tg - .1, .25, -4)


def s12(img, t, T):  # o juiz leva a mão no ouvido
    tv = wt(12, "var", 2.6); f = shot("juiz", cam((384, 620, 1.05), (430, 600, 1.6), t / 2.8) if t < tv - .1 else (470, 640, 1.9 + soco(t, tv, .2)), T); chuva(f, T); f = vinh(grade(f, .45, (.8, .9, 1.1)), .7); show(img, treme(f, t, tv, 20)); big(img, "VAR", 430, t, tv - .08, 260, REDL)


def s13(img, t, T):  # o mesmo VAR
    td = wt(13, "pulso", 1.4) - .3
    if t < td: f = shot("parto", (395, 285, 1.35 + .1 * t), T, tv=(tvim(1, 1), TVQ))
    else: f = shot("braco", cam((392, 830, 1.3), (392, 830, 1.55), (t - td) / 1.6), T)
    show(img, vinh(grade(f, .15, (.8, .85, 1)), .8))
    if t < td: big(img, "O MESMO VAR", 1150, t, .1, 140)


def s14(img, t, T):  # confirmado!
    tg = wt(14, "gol", 1.0) - .05
    if t < tg: f = shot("juiz", (430, 600, 1.6 + .5 * E(t / tg)), T); chuva(f, T); f = vinh(grade(f, .3, (.8, .9, 1.1)), .85); show(img, f); return
    v = t - tg; f = shot("confirma", cam((384, 640, 1.18), (384, 672, 1.0), v / 1.6), T, [(penH(200), 470, 795, 46, 1, 0, "f", "n")], par=1.5); raios(f, 540, 900, T, (255, 220, 120), .22); papel(f, T, 110); f = vinh(grade(f, 1.15), .25); flash(f, v, 0, 1, .3); show(img, treme(f, v, 0, 36, .6))
    big(img, "GOL", 385, t, tg, 170, YEL); big(img, "CONFIRMADO!", 550, t, wt(14, "confirmado", 1.5) - .05, 150)


def s15(img, t, T):  # do outro lado da cidade
    tn = wt(15, "nasceu", 2.4); c = cam((300, 960, 1.75), (610, 560, 2.0), (t - .2) / 2.2); f = shot("cidade", c, T, noise=False); chuva(f, T, 60, .25)
    if t > tn: x = W / 2 + (610 - c[0]) * c[2] * H / SH; glow(f, 640, 900, 520, (255, 190, 90), .75 * clamp((t - tn) / .4)); faiscas(f, T, 640, 900, 24)
    show(img, vinh(f, .45)); big(img, "NASCEU A FILHA DELE", 420, t, tn - .1, 112, YEL)


def s16(img, t, T):  # a enfermeira / o escudo de caneta
    tr, tt = wt(16, "reconheceu", 2), wt(16, "torto", 3.3) - .35
    if t < tt:
        c = cam((384, 760, 1.05), (430, 640, 1.4), t / 2) if t < tr - .2 else cam((330, 500, 1.6), (330, 490, 1.75), (t - tr) / 1.5); f = vinh(shot("enfermeira", c, T), .4); show(img, f)
        if t > tr: pop(img, T1("?", 300, WHITE, 20), 860, 430, t, tr, .25, 10 * math.sin(T * 5))
        return
    v = t - tt; f = shot("braco", cam((392, 840, 1.25), (392, 840, 1.75), v / 3.6), T, [(pen(320, clamp(v / 2.3)), BR[0], BR[1], 215, .95, 5, "f", "tat")]); glow(f, 540, 960, 520, (110, 170, 255), .25 + .25 * clamp(v / 2.3)); faiscas(f, T, 540, 1000, 44, (150, 200, 255)); show(img, vinh(f, .55))
    big(img, "FEITO DE CANETA", 400, t, wt(16, "caneta", 5.6) - .2, 126, (170, 210, 255))


def s17(img, t, T):  # fecho
    tf = wt(17, "filha", 3.4) - .35; tc = S.total - 3.3 - S.segs[17][0]
    if t < tf: f = grade(shot("escola", cam((300, 900, 1.35), (290, 950, 1.7), t / tf), T), .3, (.8, .9, 1.05)); show(img, vinh(f, .7)); big(img, "NENHUM TIME ESCOLHEU ELE", 400, t, wt(17, "nenhum", 1.7) - .1, 92); return
    v = t - tf; f = shot("final", cam((350, 590, 1.22), (384, 672, 1.0), v / 4.5), T, [(penH(200), 300, 735, 56, 1, 0, "f", "n")]); glow(f, 1000, 380, 700, (255, 190, 90), .35); faiscas(f, T, 540, 1200, 40, (255, 215, 130), 540, 900, 6); flash(f, v, 0, .7, .4); show(img, vinh(f, .3))
    if t < tc: big(img, "TIME DO PAI", 400, t, wt(17, "torcendo", 4.4), 160, YEL); return
    big(img, "E NO SEU PULSO,", 350, t, tc, 116); big(img, "QUAL ESCUDO TÁ?", 475, t, tc + .15, 122, YEL)
    for j, k in enumerate(("PAL", "COR", "FLA", "SAO", "VAS")): pop(img, esc(k, 130), 170 + j * 185, 1390, t, tc + .3 + j * .1, .22)


SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17]
MUS = os.environ.get("MUS", "Despair_and_Triumph")
S = Short("/home/claude/mundo5/m", [(s, 1, 0) for s in MUNDO], SC, "NESSE MUNDO #4", "dark", MUS, 0)
S.MUSG = .07; S.DUCK = .5; S.WG = .22; S.DRIFT = False; S.CAPY = .725; S.soft = True; S.total += 3.2
if __name__ == "__main__":
    sg = S.segs; at = lambda i, w, d=1: sg[i][0] + wt(i, w, d)
    S.SWELL = [(sg[4][0], sg[7][0], .7), (sg[9][0], sg[10][0], 1.5), (sg[12][0], sg[14][0], .45), (at(14, "gol"), S.total, 2.3)]
    ev = [("tambor_impacto", at(0, "escolhe"), .3), ("carimbo", at(0, "pulso") + .1, .4), ("swish_1", at(1, "palmeiras") - .1, .25), ("swish_1", at(1, "corinthians") - .1, .25), ("buzzer", at(3, "var") - .1, .16), ("tecla", at(6, "escudo") - .3, .12),
          ("bass_hit", at(8, "onze"), .3), ("tambor_impacto", at(9, "final"), .35), ("coracao_batida", sg[10][0] + 1.2, .3), ("ding", at(10, "celular"), .2), ("whoosh_grave", at(11, "sobe") - .2, .25), ("chute_bola_1", at(11, "cabeceia"), .4),
          ("torcida_grita_gol", at(11, "gol") - .1, .34), ("bass_hit", at(12, "var"), .4), ("coracao_batida", sg[13][0] + .2, .3), ("riser", at(14, "gol") - 1.0, .15), ("torcida_comemora", at(14, "gol"), .32), ("ding", at(16, "caneta"), .18)]
    main(S, extra=ev)
