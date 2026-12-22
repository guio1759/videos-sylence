"""PINTURA VIVA — motor novo do Contos Sombrosos (21/12/2026): pintura (FLUX.2) em 2x + mapa de profundidade = câmera 3D de verdade; a pintura se mexe (respira, balança, água, fogo),
rostos vivos (LivePortrait), luz volumétrica que ilumina a cena, poeira, fumaça, brasas. Tudo em numpy/cv2; efeitos suaves em 1/4 da resolução.
Coordenadas = as da pintura (1344x768 ou 768x1344)."""
import numpy as np, cv2, math, os, json, functools
from eng import *
from boxes import B as FB, S as FS
cv2.setNumThreads(1); Q = 4
rng = np.random.default_rng(7)
def nz_tile(n=512, k=5, seed=1):
    r = np.random.default_rng(seed); o = np.zeros((n, n), np.float32); a = 1.0; f = 4
    for _ in range(k):
        g = r.normal(0, 1, (f, f)).astype(np.float32); g = np.pad(g, 2, mode="wrap"); m = int(round(n * (f + 4) / f)); b = cv2.resize(g, (m, m), interpolation=cv2.INTER_CUBIC); p = (m - n) // 2; o += a * b[p:p + n, p:p + n]; a *= .55; f *= 2
    o -= o.min(); return o / o.max()
NZ = nz_tile(); GR = [np.clip(rng.normal(0, float(os.environ.get("GRAO", 1.3)), (1200, 2000, 1)), -20, 20).astype(np.float32).repeat(3, 2) for _ in range(3)]
def noise(x, y): return cv2.remap(NZ, (x % 1 * 511).astype(np.float32), (y % 1 * 511).astype(np.float32), cv2.INTER_LINEAR)
def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
@functools.lru_cache(3)
def plate(k, mir=False):
    im = cv2.cvtColor(cv2.imread(D + f"pre/{k}.png"), cv2.COLOR_BGR2RGB); d = cv2.imread(D + f"pre/{k}_d.png", -1).astype(np.float32) / 65535; m = cv2.imread(D + f"pre/{k}_m.png", 0).astype(np.float32) / 255
    d = cv2.dilate(d, np.ones((11, 11))); d = cv2.GaussianBlur(d, (0, 0), 9); m = cv2.GaussianBlur(m, (0, 0), 3)
    if mir: im, d, m = im[:, ::-1].copy(), d[:, ::-1].copy(), m[:, ::-1].copy()
    return im, d, m
@functools.lru_cache(6)
def bank(name):
    p = D + f"pre/f_{name.replace('/', '-')}.npz"
    if not os.path.exists(p): return None
    z = np.load(p); n = z["n"].astype(np.float32); e = np.zeros((512, 512), np.float32); cv2.rectangle(e, (36, 36), (476, 476), 1, -1); e = cv2.GaussianBlur(e, (0, 0), 14)[..., None]; o = {"box": z["box"]}
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); ng = cv2.cvtColor(z["n"], cv2.COLOR_RGB2GRAY)
    for k in z.files:
        if k in ("n", "box"): continue
        if k in ("yl", "yr", "pu", "pd"): f = dis.calc(cv2.cvtColor(z[k], cv2.COLOR_RGB2GRAY), ng, None); f = cv2.GaussianBlur(f, (0, 0), 6); e2 = cv2.GaussianBlur(cv2.rectangle(np.zeros((512, 512), np.float32), (90, 90), (422, 422), 1, -1), (0, 0), 34)[..., None]; o[k] = f * e2
        elif k[0] == "k":   # boca: troca a região inteira (sem somar), senão a linha antiga aparece por baixo
            p = z[k].astype(np.float32); q = np.abs(p - n).max(2); q = (cv2.GaussianBlur(q, (0, 0), 2) > 9).astype(np.uint8); q[:215] = 0; q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); q = cv2.dilate(q, np.ones((15, 15), np.uint8)); q = cv2.GaussianBlur(q.astype(np.float32), (0, 0), 6)[..., None] * e; o[k] = np.dstack([p, q]).astype(np.float32)
        else: o[k] = (z[k].astype(np.float32) - n) * e
    return o
def blinkw(T, seed, per=3.4):
    """0..1 — pisca em intervalos irregulares"""
    x = T / per + seed * .37; i = math.floor(x); r = math.sin(i * 12.9898 + seed * 78.2) * 43758.5; r -= math.floor(r); q = (x - i) * per - r * (per - .6)
    return 0 if q < 0 or q > .26 else (q / .08 if q < .08 else 1 if q < .13 else 1 - (q - .13) / .13)
def wob(T, s, f=.5): return .6 * math.sin(T * f * 2.1 + s * 5.1) + .4 * math.sin(T * f * 3.7 + s * 2.3)
class G:
    """um quadro de uma tomada"""
    def __init__(s, sh, t, d, T, W=1920, H=1080):
        s.sh, s.t, s.d, s.T, s.W, s.H = sh, t, d, T, W, H; s.u = cl(t / max(d, .01)); s.im, s.dep, s.msk = plate(sh["k"], sh.get("mir", False)); h, w = s.im.shape[:2]; s.pw, s.ph = w / 2, h / 2
        s.cov = max(W / s.pw, H / s.ph); a, b = sh["a"], sh.get("b") or sh["a"]; e = sh.get("ease", 0); u = s.u if not e else ease(s.u); cx, cy, z = [a[i] + (b[i] - a[i]) * u for i in range(3)]
        if sh.get("cam"): cx, cy, z = sh["cam"](s, cx, cy, z)
        z = max(1.035, z); hh = sh.get("hand", 1.0); cx += wob(T, 1, .45) * 3.2 * hh / z; cy += wob(T, 2, .4) * 2.4 * hh / z; q = sh.get("shake", 0); q = q(s) if callable(q) else q
        cx += math.sin(T * 71) * q; cy += math.cos(T * 63) * q; s.z = z * s.cov; hw, hv = W / s.z / 2, H / s.z / 2; m = 5; cx = cl(cx, hw + m, s.pw - hw - m); cy = cl(cy, hv + m, s.ph - hv - m); s.cx, s.cy = cx, cy
        qw, qh = W // Q, H // Q; gx, gy = np.meshgrid((np.arange(qw, dtype=np.float32) + .5) * Q, (np.arange(qh, dtype=np.float32) + .5) * Q); s.z, cx, cy = float(s.z), float(cx), float(cy); s.cx, s.cy = cx, cy; s.X = (gx - W / 2) / s.z + cx; s.Y = (gy - H / 2) / s.z + cy; s.gx, s.gy = gx / W, gy / H
        s.dx = np.zeros((qh, qw), np.float32); s.dy = np.zeros((qh, qw), np.float32); amb = sh.get("amb", (1, 1, 1)); amb = amb(s) if callable(amb) else amb; s.L = np.ones((qh, qw, 3), np.float32) * np.array(amb, np.float32); s.A = np.zeros((qh, qw, 3), np.float32); s.post = []; s.fl = 0; s.black = 0
        s.De = cv2.remap(s.dep, s.X, s.Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); s.par()
        s.M = None
    def par(s):
        p = s.sh.get("par", 1.0); dv = s.De - .45; ax = (s.u - .5) * 2 * p * s.sh.get("dir", 1) * 11 + wob(s.T, 4, .3) * 2.5 * p; ay = wob(s.T, 5, .27) * 2.0 * p; dol = s.sh.get("dol", .035) * p * (s.u - .3)
        s.dx += dv * ax + dv * dol * (s.X - s.cx); s.dy += dv * ay + dv * dol * (s.Y - s.cy)
    def mask(s):
        if s.M is None: s.M = cv2.remap(s.msk, s.X, s.Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return s.M
    # ---- deformações (a pintura se mexe)
    def bl(s, x, y, rx, ry=None): ry = ry or rx; q = ((s.X - x) / rx) ** 2 + ((s.Y - y) / ry) ** 2; return np.exp(-q * 1.4)
    def move(s, x, y, rx, ry, mx, my): w = s.bl(x, y, rx, ry); s.dx -= w * mx; s.dy -= w * my
    def sway(s, x, y, rx, ry, ax, ay=0, f=.5, ph=0): s.move(x, y, rx, ry, ax * wob(s.T, ph, f), ay * wob(s.T, ph + 3, f))
    def breathe(s, x, y, rx, ry, amp=2.2, f=.32, ph=0): b = .5 + .5 * math.sin(s.T * f * 6.283 + ph); w = s.bl(x, y, rx, ry); s.dx -= w * (s.X - x) / rx * amp * b * .6; s.dy -= w * (-amp * b)
    def rot(s, x, y, r, ang, soft=.35):
        w = 1 - ss(r * (1 - soft), r, np.hypot(s.X - x, s.Y - y)); th = -ang * w; c, n = np.cos(th), np.sin(th); X, Y = s.X - x, s.Y - y; s.dx += (c * X - n * Y) - X; s.dy += (n * X + c * Y) - Y
    def water(s, y0, y1=9999, amp=1.6, m=True):
        w = ss(y0, y0 + 24, s.Y) * (1 - ss(y1 - 20, y1, s.Y)); w = w * (1 - s.mask()) if m else w; k = .35 + .65 * np.clip((s.Y - y0) / 200, 0, 1); s.dx += w * k * amp * (np.sin(s.Y * .22 + s.T * 2.1) + .6 * np.sin(s.Y * .11 - s.T * 1.3 + s.X * .02)); s.dy += w * k * amp * .5 * np.sin(s.X * .05 + s.T * 1.7)
    def fire(s, x, y, rx, ry, amp=9):
        """y = base do fogo"""
        v = np.clip((y - s.Y) / ry, 0, 1.3); w = np.exp(-(((s.X - x) / rx) ** 2) * 1.2) * ss(0, .18, v) * (1 - ss(1.0, 1.3, v)); n = noise(s.X / 260, s.Y / 330 + s.T * .95) - .5; n2 = noise(s.X / 330 + .4, s.Y / 300 + s.T * .7) - .5; s.dx += w * n * amp * 5.5 * (.3 + v); s.dy += w * n2 * amp * 6 * (.3 + v)
        f = .85 + .3 * float(NZ[int(s.T * 60) % 512, 40]); s.glow(x, y - ry * .3, rx * 2.4, (255, 120, 30), .20 * f); s.light(x, y - ry * .3, rx * 6, (.55, .30, .10), f)
    # ---- luz
    def light(s, x, y, r, col, g=1.0, ry=None): s.L += (s.bl(x, y, r, ry) * g)[..., None] * np.array(col, np.float32)
    def dim(s, x, y, rx, ry, a): s.L *= (1 - s.bl(x, y, rx, ry) * a)[..., None]
    def dimall(s, a, keep=None, r=200): m = np.full_like(s.X, a) if keep is None else 1 - (1 - a) * (1 - s.bl(*keep, r)); s.L *= m[..., None]
    def glow(s, x, y, r, col, a=1.0, ry=None): q = np.sqrt(((s.X - x) / r) ** 2 + ((s.Y - y) / (ry or r)) ** 2); s.A += ((np.clip(1 - q, 0, 1) ** 2.2) * a)[..., None] * np.array(col, np.float32)
    def ball(s, x, y, r, col=(90, 160, 255), a=1.0, lit=1.0, trail=None, flare=1.0):
        """bola de luz: núcleo branco + halo + clarão + luz na cena. r em unidades da pintura"""
        if a <= .01: return
        f = 1 + .06 * math.sin(s.T * 23) + .05 * math.sin(s.T * 37); a *= f
        for i, (tx, ty) in enumerate(trail or []): k = (1 - (i + 1) / (len(trail) + 1)); s.glow(tx, ty, r * 1.7 * k, col, .30 * a * k)
        s.glow(x, y, r * 9, col, .30 * a); s.glow(x, y, r * 3.4, col, .75 * a); s.glow(x, y, r * 1.5, (255, 255, 255), 1.3 * a)
        if flare: s.glow(x, y, r * 15 * flare, col, .55 * a, r * .55); s.glow(x, y, r * .5, col, .4 * a, r * 6 * flare)
        if lit: s.light(x, y, r * 26, np.array(col) / 255 * .9, a * lit)
        px, py = (x - s.cx) * s.z + s.W / 2, (y - s.cy) * s.z + s.H / 2; s.post.append((px, py, r * s.z * .62, a))
    def reflect(s, x, y0, w, col, a=1.0, y1=768):
        v = np.clip((s.Y - y0) / max(1, y1 - y0), 0, 1); k = (s.Y > y0) * np.exp(-((s.X - x - 7 * np.sin(s.Y * .19 + s.T * 3) * (v + .2)) / (w * (.35 + 1.1 * v))) ** 2) * (1 - v) ** 1.3 * (.35 + .65 * (np.sin(s.Y * .55 / (.4 + v) + s.T * 4 + 2 * np.sin(s.X * .06)) > -.1)); s.A += (k * a * (1 - s.mask() * .9))[..., None] * np.array(col, np.float32)
    def beam(s, x0, y0, x1, y1, w0, w1, col, a=1.0, pr=1.0, core=.5, end=.3, hard=2.2):
        """facho volumétrico de (x0,y0) a (x1,y1); pr = quanto já desceu"""
        if a <= .005 or pr <= 0: return
        ux, uy = x1 - x0, y1 - y0; Ln = math.hypot(ux, uy); ux, uy = ux / Ln, uy / Ln; q = ((s.X - x0) * ux + (s.Y - y0) * uy) / Ln; r = (s.X - x0) * -uy + (s.Y - y0) * ux; w = w0 + (w1 - w0) * np.clip(q, 0, 1.2)
        e = np.exp(-np.abs(r / w) ** hard); m = ss(-.02, .03, q) * (1 - ss(pr - .03, pr + .02, q)); n = .62 + .55 * noise(r / 420 + s.T * .012, q * Ln / 700 - s.T * .09); I = e * m * n * (1 - end * np.clip(q, 0, 1)) * a
        s.A += I[..., None] * np.array(col, np.float32) + (np.exp(-np.abs(r / (w * .42)) ** 2) * m * a * core * n)[..., None] * np.array([k * .5 + 127 for k in col], np.float32)
        tx, ty = x0 + ux * Ln * min(1, pr), y0 + uy * Ln * min(1, pr); s.light(tx, ty, max(60, w1 * 3.0), np.array(col) / 255 * 1.2, a)
    # ---- ar
    def _pts(s, n, seed, x0, x1, y0, y1): r = np.random.default_rng(seed); return r.uniform(x0, x1, n), r.uniform(y0, y1, n), r.uniform(0, 1, n), r.uniform(0, 6.28, n)
    def _spark(s, x, y, r, col, a):
        k = s.z / Q; px, py = (x - s.cx) * k + s.W / Q / 2 - .5, (y - s.cy) * k + s.H / Q / 2 - .5; R = max(1.0, r * k); n = int(R * 2.2) + 1; ix, iy = int(px), int(py); h, w = s.X.shape; X0, X1, Y0, Y1 = max(0, ix - n), min(w, ix + n + 1), max(0, iy - n), min(h, iy + n + 1)
        if X0 >= X1 or Y0 >= Y1: return
        yy, xx = np.mgrid[Y0:Y1, X0:X1]; s.A[Y0:Y1, X0:X1] += (np.exp(-((xx - px) ** 2 + (yy - py) ** 2) / (R * R * .55)) * a)[..., None] * np.array(col, np.float32)
    def dust(s, n=36, col=(190, 220, 230), a=.22, area=None):
        x0, y0, x1, y1 = area or (s.cx - s.W / s.z / 2, s.cy - s.H / s.z / 2, s.cx + s.W / s.z / 2, s.cy + s.H / s.z / 2); X, Y, r, p = s._pts(n, 5, 0, 1, 0, 1)
        for i in range(n): x = x0 + (X[i] + s.T * .006 * (r[i] - .4) + .01 * math.sin(s.T * .5 + p[i])) % 1 * (x1 - x0); y = y0 + (Y[i] + s.T * .010 * (r[i] - .3)) % 1 * (y1 - y0); s._spark(x, y, 1.0 + 2.2 * r[i] ** 3, col, a * (.4 + .6 * math.sin(s.T * 1.2 + p[i]) ** 2) * (.4 + r[i]))
    def flies(s, n=10, y0=.45): # vagalumes
        X, Y, r, p = s._pts(n, 9, 0, s.pw, s.ph * y0, s.ph)
        for i in range(n): s._spark(X[i] + 26 * math.sin(s.T * .4 + p[i]), Y[i] + 14 * math.sin(s.T * .63 + p[i] * 2), 1.7, (190, 240, 90), max(0, math.sin(s.T * 1.1 + p[i] * 3)) ** 3 * .9)
    def stars(s, y1, n=60):
        X, Y, r, p = s._pts(n, 13, 0, s.pw, 0, y1); im = s.im
        for i in range(n):
            if im[int(Y[i] * 2), min(int(X[i] * 2), im.shape[1] - 1)].max() < 90 and s.msk[int(Y[i]), int(X[i])] < .2: s._spark(X[i], Y[i], .8, (200, 225, 255), (.15 + .85 * max(0, math.sin(s.T * (1 + 2 * r[i]) + p[i])) ** 2) * (.25 + .6 * r[i] ** 2))
    def embers(s, x, y, w, h, n=46, col=(255, 150, 50)):
        X, Y, r, p = s._pts(n, 21, -1, 1, 0, 1)
        for i in range(n): q = (Y[i] + s.T * (.10 + .22 * r[i])) % 1; s._spark(x + X[i] * w * (.3 + q) + 14 * math.sin(s.T * 1.6 + p[i]), y - q * h, 1.0 + 1.2 * r[i], col, (1 - q) ** 1.2 * min(1, q * 12) * 1.0)
    def fog(s, y0, a=.3, col=(70, 100, 105), sp=1.0, y1=None, sc=700.):
        v = ss(y0, (y1 or s.ph), s.Y); n = noise(s.X / sc + s.T * .010 * sp, s.Y / sc * 1.7 + .02 * math.sin(s.T * .2)) * .6 + noise(s.X / sc * 1.9 - s.T * .014 * sp + .3, s.Y / sc * 2.6) * .4; q = np.clip((n - .36) * 2.4, 0, 1) * v * a; s.L *= (1 - q)[..., None]; s.A = s.A * (1 - q * .5)[..., None] + q[..., None] * np.array(col, np.float32)
    def smoke(s, x, y, w, h, a=.4, col=(90, 100, 100)):
        v = np.clip((y - s.Y) / h, 0, 1); e = np.exp(-((s.X - x - 18 * np.sin(v * 5 + s.T * .7) * v) / (w * (.25 + v))) ** 2) * ss(0, .1, v) * (1 - v); n = noise(s.X / 240, s.Y / 260 + s.T * .13); q = np.clip((n - .32) * 2.2, 0, 1) * e * a; s.L *= (1 - q)[..., None]; s.A += q[..., None] * np.array(col, np.float32)
    def flick(s, x, y, r, col=(.5, .3, .1), g=1.0): f = .75 + .5 * float(NZ[int(s.T * 45) % 512, int(x) % 512]); s.light(x, y, r, col, g * f)
    def vig(s, a=.55): q = np.hypot((s.gx - .5) * 1.05, (s.gy - .5) * 1.0); s.L *= (1 - a * ss(.34, .80, q))[..., None]; s.A *= (1 - a * .6 * ss(.4, .8, q))[..., None]
    def flash(s, col=(255, 255, 255), a=1.0): s.L *= 1 - cl(a); s.A = s.A * (1 - cl(a)) + np.array(col, np.float32) * cl(a)
    # ---- rostos
    def faces(s):
        """soma as poses na pintura; devolve cópia só da região do rosto"""
        cfg = s.sh.get("face", {}); names = [n for n in (*FB, *FS) if n.split("/")[0] == s.sh["k"]]; out = None
        if cfg is None or s.sh.get("mir"): return s.im
        for i, n in enumerate(names):
            b = bank(n)
            if b is None: continue
            c = cfg(s, n) if callable(cfg) else cfg; seed = i * 3 + len(n); cx, cy, Lf = b["box"]; ws = {}; bk = c.get("blink"); bk = blinkw(s.T, seed, c.get("per", 3.2)) if bk is None else bk
            if bk > .5: ws["b5"] = (1 - bk) * 2; ws["b1"] = bk * 2 - 1
            elif bk > 0: ws["b5"] = bk * 2
            px = c.get("px"); st = math.floor(s.T * .7 + seed * .31); r1 = math.sin(st * 91.7 + seed) ; px = (r1 * .55 if abs(r1) > .35 else 0) * ease((s.T * .7 + seed * .31 - st) / .10) if px is None else px
            if px: ws["xr" if px > 0 else "xl"] = abs(px) * (1 - bk)
            py = c.get("py", 0)
            if py and "yu" in b: ws["yu"] = py * (1 - bk)
            m = c.get("m", 0)
            if m < 0 and "m_" in b: ws["m_"] = -m
            elif m > 0 and "k0" in b: ws[f"k{min(11, int(round(m * 12)) - 1)}"] = 1 if m > .04 else 0   # 12 bocas prontas, sem mistura (não duplica o queixo)
            ws = {k: w for k, w in ws.items() if k != "k-1"}
            bk_ = next((k for k in ws if k[0] == "k" and ws[k] and k in b), None); ws = {k: w for k, w in ws.items() if k[0] != "k"}
            if ws or bk_:
                acc = sum(b[k] * w for k, w in ws.items() if w > .01 and k in b)
                if out is None: out = s.im.copy()
                x0, y0 = int(round((cx - Lf / 2) * 2)), int(round((cy - Lf / 2) * 2)); S_ = int(Lf * 2); h, w = out.shape[:2]; X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(w, x0 + S_), min(h, y0 + S_); reg = out[Y0:Y1, X0:X1].astype(np.float32); sl = (slice(Y0 - y0, Y1 - y0), slice(X0 - x0, X1 - x0))
                if not np.isscalar(acc): reg += cv2.resize(acc, (S_, S_), interpolation=cv2.INTER_CUBIC)[sl]
                if bk_:
                    p = b[bk_]; al = cv2.resize(p[..., 3], (S_, S_), interpolation=cv2.INTER_LINEAR)[sl][..., None].clip(0, 1); up = cv2.resize(p[..., :3], (S_, S_), interpolation=cv2.INTER_CUBIC); up = up + .8 * (up - cv2.GaussianBlur(up, (0, 0), 2.5)); reg = reg * (1 - al) + up[sl] * al
                out[Y0:Y1, X0:X1] = np.clip(reg, 0, 255).astype(np.uint8)
            if "yl" in b:
                yw = c.get("yaw", wob(s.T, seed, .33) * .55); pt = c.get("pitch", wob(s.T, seed + 2, .4) * .45); fl = b["yr" if yw > 0 else "yl"] * abs(yw) + b["pd" if pt > 0 else "pu"] * abs(pt); k = 512 / Lf; mx = ((s.X - cx) * k + 256).astype(np.float32); my = ((s.Y - cy) * k + 256).astype(np.float32); f = cv2.remap(fl.astype(np.float32), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); s.dx += f[..., 0] / k; s.dy += f[..., 1] / k
            else: s.sway(cx, cy, Lf * .42, Lf * .42, 1.3, .9, .5, seed)
        return s.im if out is None else out
    def out(s):
        src = s.faces(); w = s.sh.get("w")
        if w: w(s)
        fx = s.sh.get("fx")
        if fx: fx(s)
        s.vig(s.sh.get("vig", .55)); mx = cv2.resize(((s.X + s.dx) * 2 - .5).astype(np.float32), (s.W, s.H), interpolation=cv2.INTER_LINEAR); my = cv2.resize(((s.Y + s.dy) * 2 - .5).astype(np.float32), (s.W, s.H), interpolation=cv2.INTER_LINEAR); im = cv2.remap(src, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        if s.sh.get('act'): s.acts = []; s.sh['act'](s); [s.draw(im, *q) for q in s.acts]
        A = np.minimum(s.A, 255).astype(np.float32); s.L = s.L.astype(np.float32); M = np.clip(s.L - A / 255 * np.minimum(1, s.L), 0, 3); im = cv2.multiply(im, cv2.resize(M, (s.W, s.H), interpolation=cv2.INTER_LINEAR)); im = cv2.add(im, cv2.resize(A, (s.W, s.H), interpolation=cv2.INTER_LINEAR))
        for px, py, r, a in s.post:
            n = int(r * 2) + 2; X0, X1, Y0, Y1 = max(0, int(px) - n), min(s.W, int(px) + n), max(0, int(py) - n), min(s.H, int(py) + n)
            if X0 < X1 and Y0 < Y1: yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(np.float32); k = np.clip(1.25 - np.sqrt((xx - px) ** 2 + (yy - py) ** 2) / r, 0, 1)[..., None] * cl(a); im[Y0:Y1, X0:X1] = im[Y0:Y1, X0:X1] * (1 - k) + 255 * k
        i = int(s.T * 30); g = GR[i % 3]; oy, ox = (i * 37) % (1200 - 1080 if s.W > s.H else 1), (i * 53) % 80
        if s.H <= 1080: im = cv2.add(im, g[oy:oy + s.H, ox:ox + s.W])
        else: im = cv2.add(im, cv2.rotate(g, cv2.ROTATE_90_CLOCKWISE)[ox:ox + s.H, :s.W])
        return np.clip(im, 0, 255).astype(np.uint8)
    # ---- bonecos com esqueleto
    def actor(s, sh, P, wx, wy, h, flip=1, anc=None, tone=(.62, .66, .72), rim=None, hide=(), order=None, clip=None):
        """P = juntas posadas (px da ficha); anc = ponto da ficha que fica em (wx,wy) do cenário; h = altura em unidades da pintura para sh.H px; rim = (cor, dx, dy) luz de contorno; clip = máscara no espaço da tela/4"""
        s.acts.append((sh, dict(P), wx, wy, h / sh.H, flip, anc, tone, rim, hide, order, clip))
    def draw(s, im, sh, P, wx, wy, sc, flip, anc, tone, rim, hide, order, clip):
        k = s.z * sc; sh.P = P
        for ly in (order or sh.order):
            if ly in hide: continue
            ch, rr = sh.limbs[ly]; m = max(rr) * 2 * 1.9; xs = [P[c][0] for c in ch]; ys = [P[c][1] for c in ch]; q = [(wx + flip * (x - anc[0]) * sc, wy + (y - anc[1]) * sc) for x in (min(xs) - m, max(xs) + m) for y in (min(ys) - m, max(ys) + m)]
            px = [(a - s.cx) * s.z + s.W / 2 for a, b in q]; py = [(b - s.cy) * s.z + s.H / 2 for a, b in q]; X0, X1, Y0, Y1 = max(0, int(min(px))), min(s.W, int(max(px)) + 1), max(0, int(min(py))), min(s.H, int(max(py)) + 1)
            if X1 - X0 < 8 or Y1 - Y0 < 8: continue
            nx, ny = (X1 - X0) // 4 + 1, (Y1 - Y0) // 4 + 1; gx, gy = np.meshgrid(np.linspace(X0, X1 - 1, nx, dtype=np.float32), np.linspace(Y0, Y1 - 1, ny, dtype=np.float32)); ux = ((gx - s.W / 2) / s.z + s.cx - wx) / sc * flip + anc[0]; uy = ((gy - s.H / 2) / s.z + s.cy - wy) / sc + anc[1]
            mx, my = sh.maps(ly, ux, uy); gx1, gy1 = np.meshgrid(np.linspace(0, nx - 1, X1 - X0, dtype=np.float32), np.linspace(0, ny - 1, Y1 - Y0, dtype=np.float32)); mx = cv2.remap(mx.astype(np.float32), gx1, gy1, cv2.INTER_LINEAR); my = cv2.remap(my.astype(np.float32), gx1, gy1, cv2.INTER_LINEAR)
            lv = 0; T = sh.tex[ly]
            while k < .5 / 2 ** lv * 1.0 and lv < 3: lv += 1
            T = sh.mip(ly, lv); f = 1 / 2 ** lv; t = cv2.remap(T, mx * f, my * f, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(np.float32); a = t[..., 3:] / 255; c = t[..., :3] * np.array(tone, np.float32)
            if rim:
                col, dx, dy = rim; al = a[..., 0]; M = np.float32([[1, 0, -dx], [0, 1, -dy]]); jf = 1.0 if ly == 'corpo' else np.clip((np.hypot(mx - sh.J[ch[0] if not getattr(sh, 'alias', {}).get(ly) else ch[0][0] + sh.alias[ly]][0], my - sh.J[ch[0] if not getattr(sh, 'alias', {}).get(ly) else ch[0][0] + sh.alias[ly]][1]) - rr[0] * 2.3) / 60, 0, 1); al0 = al; al = al; e = (np.clip(al - cv2.warpAffine(cv2.GaussianBlur(al, (0, 0), 1.6), M, (al.shape[1], al.shape[0])), 0, 1) * jf)[..., None]; c = c + e * np.array(col, np.float32); wide = np.clip(al - cv2.warpAffine(cv2.GaussianBlur(al, (0, 0), abs(dx) + abs(dy) + 6), np.float32([[1, 0, -dx * 5], [0, 1, -dy * 5]]), (al.shape[1], al.shape[0])), 0, 1)[..., None] * (jf if np.isscalar(jf) else jf[..., None]); c = c + wide * np.array(col, np.float32) * .22
            if clip is not None: a = a * cv2.resize(clip, (s.W, s.H))[Y0:Y1, X0:X1, None]
            im[Y0:Y1, X0:X1] = im[Y0:Y1, X0:X1] * (1 - a) + c * a
    def shadow(s, x, y, rx, ry=None, a=.6): q = ((s.X - x) / rx) ** 2 + ((s.Y - y) / (ry or rx * .22)) ** 2; s.L *= (1 - a * np.exp(-q * 1.6))[..., None]
# ---------------- textos por cima
@functools.lru_cache(3000)
def tarr(t, font, size, col, stroke): return np.asarray(text_im(t, font, size, col, stroke)).astype(np.float32)
def blit(im, a, x, y, al=1.0, sc=1.0):
    """centro em x,y"""
    if al <= .01 or sc <= .02: return
    if abs(sc - 1) > .004: a = cv2.resize(a, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA if sc < 1 else cv2.INTER_LINEAR)
    h, w = a.shape[:2]; H, W = im.shape[:2]; x0, y0 = int(round(x - w / 2)), int(round(y - h / 2)); X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if X0 >= X1 or Y0 >= Y1: return
    p = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; k = p[..., 3:4] / 255 * al; im[Y0:Y1, X0:X1] = (im[Y0:Y1, X0:X1] * (1 - k) + p[..., :3] * k).astype(np.uint8)
def tx(im, t, size, x, y, col=WHITE, stroke=8, font="anton", a=1.0, sc=1.0, maxw=None):
    q = tarr(t, font, size, col, stroke)
    if maxw and q.shape[1] > maxw: sc *= maxw / q.shape[1]
    blit(im, q, x, y, a, sc)
def caption(im, ch, t, hot=YEL, y=None):
    cur = None; H, W = im.shape[:2]; port = H > W
    for c in ch:
        if c[0]["t0"] - .05 <= t < c[-1]["t1"] + .25: cur = c
    if not cur: return
    words = [re.sub(r"[.,!?…:]+$", "", w["w"]).upper() for w in cur]; ci = max([i for i, w in enumerate(cur) if w["t0"] - .03 <= t] or [0]); size = 80 if port else 58; y = y or (1470 if port else 985); items = list(enumerate(words)); rows = [items] if (not port or len(words) <= 2) else [items[:(len(words) + 1) // 2], items[(len(words) + 1) // 2:]]
    for r, row in enumerate(rows):
        S = size; mxw = W - (110 if port else 240); gap = 18; ms = lambda S: [fI(S).getlength(w) for _, w in row]; ws = ms(S); tot = sum(ws) + gap * (len(ws) - 1)
        if tot > mxw: S = int(S * mxw / tot); ws = ms(S); tot = sum(ws) + gap * (len(ws) - 1)
        x = W / 2 - tot / 2
        for (i, w), wl in zip(row, ws): tx(im, w, S, x + wl / 2, y + r * 94, hot if i == ci else WHITE, 9, "inter", sc=1.06 if i == ci else 1); x += wl + gap
