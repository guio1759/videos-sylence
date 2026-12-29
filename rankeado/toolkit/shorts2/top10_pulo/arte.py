# kit PIXEL ART: desenha vetor sem antialias numa tela 270x480 (vira 1080x1920 com pixel 4x), com sombra/luz/contorno automáticos por peça
import math, numpy as np, skia, os
AQ = os.path.dirname(os.path.abspath(__file__)); W, H = 270, 480; pi = math.pi
hx = lambda h: (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16))
def mix(a, b, k): a, b = hx(a) if isinstance(a, str) else a, hx(b) if isinstance(b, str) else b; return tuple(int(round(x + (y - x) * k)) for x, y in zip(a, b))
def ramp(b, esc="#2A1440", cl="#FFF3C8", d=.34, l=.36): return (mix(b, esc, d + .32), mix(b, esc, d), mix(b, b, 0), mix(b, cl, l))   # linha, sombra, base, luz
def longe(r): return tuple(mix(c, "#2A1440", .3) for c in r[:3]) + (mix(r[2], "#2A1440", .3),)
clamp = lambda x, a=0., b=1.: max(a, min(b, x)); ease = lambda x: (lambda x: x * x * (3 - 2 * x))(clamp(x)); lerp = lambda a, b, k: a + (b - a) * k
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def eback(x, s=1.9): x = clamp(x) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2
# ---------- formas (lista de paths) ----------
def cir(x, y, rx, ry=None, a=0):
    ry = rx if ry is None else ry; p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-rx, -ry, rx, ry)); m = skia.Matrix(); m.setRotate(math.degrees(a)); m.postTranslate(x, y); p.transform(m); return [p]
def cap(x1, y1, r1, x2, y2, r2):
    d = math.hypot(x2 - x1, y2 - y1) or 1e-6; c = clamp((r1 - r2) / d, -.99, .99); th = math.atan2(y2 - y1, x2 - x1); b = math.acos(c); q = skia.Path(); P = [(x1 + r1 * math.cos(th + b), y1 + r1 * math.sin(th + b)), (x2 + r2 * math.cos(th + b), y2 + r2 * math.sin(th + b)), (x2 + r2 * math.cos(th - b), y2 + r2 * math.sin(th - b)), (x1 + r1 * math.cos(th - b), y1 + r1 * math.sin(th - b))]
    q.addPoly([skia.Point(*p) for p in P], True); return cir(x1, y1, r1) + cir(x2, y2, r2) + [q]
def pol(*P): q = skia.Path(); q.addPoly([skia.Point(*p) for p in P], True); return [q]
def blob(*P):
    n = len(P); q = skia.Path(); q.moveTo(*P[0])
    for i in range(n):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n]; q.cubicTo(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, *c)
    q.close(); return [q]
def ret(x, y, w, h, r=0): q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r); return [q]
# ---------- sprite ----------
class Spr:
    """tela transparente w x h; peça(): formas em coordenadas do bicho (metros), matriz M leva pra pixel"""
    def __init__(s, w=W, h=H): s.w, s.h = w, h; s.b = np.zeros((h, w, 4), np.uint8); s._m = np.zeros((h, w, 4), np.uint8); s._s = skia.Surface(s._m, colorType=skia.kRGBA_8888_ColorType); s._c = s._s.getCanvas(); s.M = skia.Matrix(); s._p = skia.Paint(AntiAlias=False, Color=0xFFFFFFFF); s.pilha = []
    def ponha(s, x, y, sc, rot=0, cx=0, cy=0, fx=1, sy=1):
        m = skia.Matrix(); m.preTranslate(x, y); m.preScale(sc * fx, sc * sy); m.preRotate(math.degrees(rot), cx, cy); s.M = m
    def sub(s, x, y, rot=0, sc=1, scy=None): m = skia.Matrix(); m.preConcat(s.M); s.pilha.append(m); s.M.preTranslate(x, y); s.M.preRotate(math.degrees(rot)); s.M.preScale(sc, scy or sc)
    def volta(s): s.M = s.pilha.pop()
    def _mask(s, fs):
        L = T = 1e9; R = B = -1e9; c = s._c; c.clear(0); c.setMatrix(s.M)
        for f in fs: c.drawPath(f, s._p); r = s.M.mapRect(f.computeTightBounds()); L, T, R, B = min(L, r.left()), min(T, r.top()), max(R, r.right()), max(B, r.bottom())
        s._s.flushAndSubmit(); x0, y0, x1, y1 = max(0, int(L) - 9), max(0, int(T) - 9), min(s.w, int(R) + 10), min(s.h, int(B) + 10)
        if x1 <= x0 + 2 or y1 <= y0 + 2: return None
        return s._m[y0:y1, x0:x1, 3] > 0, x0, y0, x1, y1
    def peca(s, fs, r, k=2, kl=1, linha=True, so=None):
        """fs formas, r = ramp (linha, sombra, base, luz) ou cor única; k = grossura da sombra; so = 'dentro' pinta só onde já tem sprite"""
        q = s._mask(fs)
        if q is None: return
        m, x0, y0, x1, y1 = q; b = s.b[y0:y1, x0:x1]
        if so == "dentro": m = m & (b[..., 3] > 0)
        if isinstance(r, str) or len(r) == 3 and isinstance(r[0], int): b[m] = (*(hx(r) if isinstance(r, str) else r), 255); return
        if linha:
            d = m.copy(); d[1:] |= m[:-1]; d[:-1] |= m[1:]; d[:, 1:] |= m[:, :-1]; d[:, :-1] |= m[:, 1:]; b[d & ~m & (b[..., 3] > 0)] = (*r[0], 255)
        b[m] = (*r[2], 255)
        if kl:
            z = np.zeros_like(m); z[kl:, kl:] = m[:-kl, :-kl]; b[m & ~z] = (*r[3], 255)
        if k:
            z = np.zeros_like(m); z[:-k, :-max(1, k // 2)] = m[k:, max(1, k // 2):]; b[m & ~z] = (*r[1], 255)
    def px(s, x, y, w, h, cor):   # retângulo em pixels, no ponto (x,y) do bicho
        p = s.M.mapXY(x, y); a, b = int(round(p.x() - w / 2)), int(round(p.y() - h / 2)); s.b[max(0, b):max(0, b + h), max(0, a):max(0, a + w)] = (*(hx(cor) if isinstance(cor, str) else cor), 255)
    def olho(s, x, y, w, h, pisca=0, branco=False):
        if pisca > .5: s.px(x, y, w + 1, max(1, h // 4), "#1B1020"); return
        if branco: s.px(x, y, w + 2, h + 2, "#FFFFFF")
        s.px(x, y, w, h, "#1B1020"); p = s.M.mapXY(x, y); a, b = int(round(p.x() - w / 2)), int(round(p.y() - h / 2)); g = max(1, w // 2)
        if 0 <= a < s.w and 0 <= b < s.h: s.b[b:b + g, a + w - g:a + w] = (255, 255, 255, 255)
    def contorno(s, cor="#1B1020"):
        a = s.b[..., 3] > 0; d = a.copy(); d[1:] |= a[:-1]; d[:-1] |= a[1:]; d[:, 1:] |= a[:, :-1]; d[:, :-1] |= a[:, 1:]; s.b[d & ~a] = (*hx(cor), 255); return s
    def cola(s, tela, dx=0, dy=0): cola(tela, s.b, dx, dy)
def cola(t, b, dx=0, dy=0, tinta=None, k=0):
    dx, dy = int(round(dx)), int(round(dy)); h, w = b.shape[:2]; X0, Y0 = max(0, dx), max(0, dy); X1, Y1 = min(t.shape[1], dx + w), min(t.shape[0], dy + h)
    if X1 <= X0 or Y1 <= Y0: return
    q = b[Y0 - dy:Y1 - dy, X0 - dx:X1 - dx]; m = q[..., 3] > 0; z = t[Y0:Y1, X0:X1]
    if tinta is None: z[m] = q[m][:, :3]
    else: z[m] = (q[m][:, :3] * (1 - k) + np.array(hx(tinta)) * k).astype(np.uint8)
# ---------- texto pixel ----------
_f = {}
def fonte(n, s):
    if (n, s) not in _f: F = skia.Font(skia.Typeface.MakeFromFile(f"{AQ}/{n}.ttf"), s); F.setEdging(skia.Font.Edging.kAlias); F.setHinting(skia.FontHinting.kNone); _f[n, s] = F
    return _f[n, s]
PS, JE, J2 = "press-start-2p", "jersey-10", "jersey-20"
tw = lambda tx, n, s: fonte(n, s).measureText(tx)
DES = {'\u0301': [(3, 0), (4, 0), (4, -1), (5, -1)], '\u0303': [(1, 0), (2, -1), (3, -1), (4, 0), (5, 0), (6, -1)], '\u0302': [(2, 0), (3, -1), (4, -1), (5, 0)], '\u0327': [(3, 9), (4, 9), (3, 10), (4, 11), (3, 11)]}
_tc = {}
def texto(tx, n, s, cor, borda="#1B1020", g=2, sombra=2, luz=None):
    """devolve sprite RGBA do texto com contorno g px e sombra dura embaixo"""
    k = (tx, n, s, cor, borda, g, sombra, luz)
    if k in _tc: return _tc[k]
    acentos = []
    if n == PS:
        q = [__import__("unicodedata").normalize("NFD", c) if c not in "º~" else c for c in tx]; acentos = [(i, c[1]) for i, c in enumerate(q) if len(c) > 1]; tx = "".join(c[0] for c in q)
    w = int(tw(tx, n, s)) + 2 * g + 4; h = int(s * 1.55) + 2 * g + sombra; b = np.zeros((h, w, 4), np.uint8); S = skia.Surface(b, colorType=skia.kRGBA_8888_ColorType); S.getCanvas().drawString(tx, g + 1, g + s * 1.2, fonte(n, s), skia.Paint(AntiAlias=False, Color=0xFFFFFFFF)); S.flushAndSubmit()
    if n == PS and acentos: u = s / 8; [b.__setitem__((slice(int(round(g + s * 1.2 - (9 - yy) * u)), int(round(g + s * 1.2 - (8 - yy) * u))), slice(int(round(g + 1 + i * s + xx * u)), int(round(g + 1 + i * s + (xx + 1) * u)))), 255) for i, c in acentos for xx, yy in DES[c]]
    m = b[..., 3] > 0; o = np.zeros((h, w, 4), np.uint8); d = np.zeros_like(m); ys, xs = np.nonzero(m)
    for i in range(-g, g + 1):
        for j in range(-g, g + 1 + sombra):
            if abs(i) + max(0, abs(j) - (sombra if j > 0 else 0)) <= g + 1: d[np.clip(ys + j, 0, h - 1), np.clip(xs + i, 0, w - 1)] = 1
    if g or sombra: o[d] = (*hx(borda), 255)
    o[m] = (*hx(cor), 255)
    if luz: z = m.copy(); z[int(g + s * .75):] = 0; o[z] = (*hx(luz), 255)
    yy = np.nonzero(o[..., 3].any(1))[0]; xx = np.nonzero(o[..., 3].any(0))[0]; o = o[yy[0]:yy[-1] + 1, xx[0]:xx[-1] + 1]; _tc[k] = o; return o
def escala(b, sx, sy=None):
    sy = sy or sx; h, w = b.shape[:2]; nh, nw = max(1, int(round(h * sy))), max(1, int(round(w * sx))); return b[(np.arange(nh) * h // nh)][:, (np.arange(nw) * w // nw)]
def cole_c(t, b, cx, cy, sc=1): b = escala(b, sc) if abs(sc - 1) > .01 else b; cola(t, b, cx - b.shape[1] / 2, cy - b.shape[0] / 2)
# ---------- céu com pontilhado ----------
BAY = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.
def ceu(w, h, cores, passos=5):
    t = np.linspace(0, len(cores) - 1.001, h)[:, None] * np.ones((1, w)); i = t.astype(int); f = (t - i) * passos; b = np.tile(BAY, (h // 4 + 1, w // 4 + 1))[:h, :w]; f = np.clip(np.floor(f + b), 0, passos) / passos; C = np.array([hx(c) for c in cores], float); return (C[i] * (1 - f[..., None]) + C[np.minimum(i + 1, len(cores) - 1)] * f[..., None]).astype(np.uint8)
