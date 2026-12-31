# XILOGRAVURA DE CORDEL: bloco de madeira entintado: borda irregular, contorno preto grosso, talhos em cunha, cor fora de registro, papel aparecendo. skia.
import json, math, random, os, numpy as np, skia
AQ = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 1080, 1920, 30
PT, PP, VM, AM, AZ, VD, LR, TQ, RX = "#1B1412", "#F7E8C6", "#D9382A", "#F6B81F", "#1F56A8", "#1F7F4E", "#E8702A", "#17979A", "#6A3E97"
def C(h, a=255): h = h.lstrip("#"); return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(max(0, min(255, a))))
def cl(x, a=0., b=1.): return max(a, min(b, x))
def io(x): x = cl(x); return x * x * (3 - 2 * x)
def ez(x): x = cl(x); return 1 - (1 - x) ** 3
def bk(x, k=1.9): x = cl(x); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
def mix(a, b, k): k = cl(k); f = lambda s, i: int(s.lstrip("#")[i:i + 2], 16); return "#" + "".join("%02x" % round(f(a, i) * (1 - k) + f(b, i) * k) for i in (0, 2, 4))
TF = {"a": skia.Typeface.MakeFromFile(AQ + "/AlfaSlabOne-Regular.ttf"), "b": skia.Typeface.MakeFromFile(AQ + "/BreeSerif-Regular.ttf")}; _f = {}
def F(k, s):
    s = round(s * 2) / 2
    if (k, s) not in _f: f = skia.Font(TF[k], max(4, s)); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); _f[(k, s)] = f
    return _f[(k, s)]
def tw(s, k, sz): return F(k, sz).measureText(s)
def P(col, a=255, st=0):
    p = skia.Paint(AntiAlias=True, Color=C(col, a))
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(st); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
BOIL = [0]    # troca 8x por segundo: a gravura "respira"
def poli(ps, fecha=True):
    q = skia.Path(); q.moveTo(*ps[0]); [q.lineTo(*z) for z in ps[1:]]; fecha and q.close(); return q
def cur(ps, fecha=True, k=.5):   # curva lisa por pontos (Catmull-Rom)
    n = len(ps); q = skia.Path(); q.moveTo(*ps[0]); g = (lambda i: ps[i % n]) if fecha else (lambda i: ps[max(0, min(n - 1, i))])
    for i in range(n if fecha else n - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); q.cubicTo(b[0] + (c[0] - a[0]) * k / 3, b[1] + (c[1] - a[1]) * k / 3, c[0] - (d[0] - b[0]) * k / 3, c[1] - (d[1] - b[1]) * k / 3, *c)
    fecha and q.close(); return q
def cur2(ps, fecha=True): return cur(ps, fecha, 1.)
def circ(x, y, r, ry=None): q = skia.Path(); ry = ry or r; q.addOval(skia.Rect.MakeLTRB(x - r, y - ry, x + r, y + ry)); return q
def ret(x, y, w, h, r=0): q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r); return q
def une(*qs):
    o = qs[0]
    for q in qs[1:]: o = skia.Op(o, q, skia.PathOp.kUnion_PathOp)
    return o
def tosco(path, seg=15, dev=1.5, seed=0):
    p = skia.Paint(PathEffect=skia.DiscretePathEffect.Make(seg, dev, abs(int(seed)) * 7 + BOIL[0] + 1)); o = skia.Path(); p.getFillPath(path, o); return o
class At:
    def __init__(s, c, x, y, sc=1., rot=0., sy=None): s.a = (c, x, y, sc, rot, sy)
    def __enter__(s): c, x, y, sc, r, sy = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(sc if abs(sc) > 1e-3 else 1e-3, (sy if sy is not None else sc) or 1e-3); return c
    def __exit__(s, *e): s.a[0].restore()
def xi(c, path, cor, esp=9, halo=7, reg=4, seed=0, dev=1.5):
    """forma de xilogravura: halo de papel, bloco preto, cor levemente fora de registro"""
    q = tosco(path, 15, dev, seed)
    if halo: c.drawPath(q, P(PP, 255, esp + halo * 2))
    c.drawPath(q, P(PT, 255, esp)); c.drawPath(q, P(PT if reg else cor))
    if cor != PT: c.save(); c.clipPath(q, doAntiAlias=True); c.translate(reg, reg * .7); c.drawPath(q, P(cor)); c.restore()
def cunha(x0, y0, x1, y1, w):   # talho da goiva: começa fino, engorda, termina fino
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L * w / 2, dx / L * w / 2; mx, my = x0 + dx * .38, y0 + dy * .38; return [(x0, y0), (mx + nx, my + ny), (x1, y1), (mx - nx, my - ny)]
def talhos(c, path, cor=PP, ang=0., passo=16, w=7, comp=(.35, .9), lado=1, seed=0, a=255):
    """linhas talhadas dentro da forma, partindo de um lado (luz)"""
    b = path.computeTightBounds(); cx, cy = b.centerX(), b.centerY(); R = math.hypot(b.width(), b.height()) / 2; r = random.Random(seed); q = skia.Path(); co, si = math.cos(ang), math.sin(ang); y = -R
    while y < R:
        L = r.uniform(*comp) * 2 * R; x0 = -R * lado; x1 = x0 + L * lado; f = lambda x, z: (cx + x * co - z * si, cy + x * si + z * co); p = cunha(*f(x0, y), *f(x1, y + r.uniform(-2, 2)), w); q.moveTo(*p[0]); [q.lineTo(*z) for z in p[1:]]; q.close(); y += passo * r.uniform(.85, 1.15)
    c.save(); c.clipPath(path, doAntiAlias=True); c.drawPath(q, P(cor, a)); c.restore()
def linha(c, ps, cor=PT, w=9, halo=0, liso=True): q = tosco(cur2(ps, False) if liso else poli(ps, False), 18, 1.2); halo and c.drawPath(q, P(PP, 255, w + halo * 2)); c.drawPath(q, P(cor, 255, w))
_gl = {}
def glifo(ch, k, sz):
    if (ch, k, sz) not in _gl: f = F(k, sz); g = f.textToGlyphs(ch)[0]; q = f.getPath(g) or skia.Path(); _gl[(ch, k, sz)] = (q, f.measureText(ch))
    return _gl[(ch, k, sz)]
def letras(c, s, x, y, sz=110, cor=PP, dt=None, t=9., maxw=960, som=None, rot=2.2, ex=None, talha=True, al="c", passo=.025):
    """tipo de madeira: letra a letra, bloco preto deslocado atrás; (x, y) = centro da linha"""
    w = tw(s, "a", sz)
    if w > maxw: sz *= maxw / w
    sz = round(sz); w = tw(s, "a", sz); X = x - w / 2 if al == "c" else x; cap = sz * .72; ex = ex or max(5, sz * .085); r = random.Random(len(s) * 3 + ord(s[0])); G = []
    for i, ch in enumerate(s):
        q, a = glifo(ch, "a", sz); u = 1. if dt is None else bk((t - dt - i * passo) / .24, 2.3); ro = r.uniform(-rot, rot); dy = r.uniform(-1, 1) * sz * .02
        if u > .02 and ch != " ": G.append((q, a, X + a / 2, y + dy, u, ro))
        X += a
    for f in (0, 1, 2):
        for q, a, gx, gy, u, ro in G:
            with At(c, gx, gy, u, ro):
                c.translate(-a / 2, cap / 2); z = tosco(q, 11, 1.1, 3)
                if f == 0: c.drawPath(z, P(PP if som is None else som, 255, ex * 2.6)); c.translate(ex, ex); c.drawPath(z, P(PP if som is None else som, 255, ex * 2.6))
                elif f == 1: c.drawPath(z, P(PT, 255, ex * 1.1)); [(c.translate(ex / 4, ex / 4), c.drawPath(z, P(PT, 255, ex * .9))) for _ in range(4)]
                else:
                    c.drawPath(z, P(cor))
                    if talha: talhos(c, z, mix(cor, PT, .26), .5, sz * .115, sz * .032, (.18, .36), -1, int(gx) % 7)
    return w
def raio(c, x, y, r0, r1, n, cor, w=26, fase=0., var=.25, seed=0):
    r = random.Random(seed); q = skia.Path()
    for i in range(n):
        a = fase + 2 * math.pi * i / n; R = r1 * (1 - var * (i % 2)) * r.uniform(.93, 1.07); ca, sa = math.cos(a), math.sin(a); p = [(x + ca * r0, y + sa * r0), (x + ca * R * .72 - sa * w / 2, y + sa * R * .72 + ca * w / 2), (x + ca * R, y + sa * R), (x + ca * R * .72 + sa * w / 2, y + sa * R * .72 - ca * w / 2)]
        q.moveTo(*p[0]); [q.lineTo(*z) for z in p[1:]]; q.close()
    c.drawPath(q, P(cor))
def fogo(c, t, t0, x, y, R=190, cor=AM, cor2=PP, n=16, seed=0):   # fogos talhados
    u = (t - t0) / .95
    if not 0 < u < 1: return
    e = ez(u); f = io((u - .35) / .65); raio(c, x, y, R * (.12 + .86 * f) * e, R * e, n, PT, 32 * (1 - f * .6), .1 * seed, .3, seed); raio(c, x, y, R * (.15 + .86 * f) * e, R * e * .97, n, cor, 19 * (1 - f * .7), .1 * seed, .3, seed); raio(c, x, y, R * (.1 + .5 * f) * e, R * .55 * e, n // 2, cor2, 12 * (1 - f), .1 * seed + .2, .2, seed)
    for i in range(n): a = 2 * math.pi * i / n + .1 * seed; c.drawCircle(x + math.cos(a) * R * e * 1.13, y + math.sin(a) * R * e * 1.13 + 40 * f * f, 8 * (1 - f), P(cor2))
def olho(c, x, y, r, ol=(0, 0), t=0., fe=False, seed=0, tam=.52):
    pis = ((t + seed * .7) % 2.9) < .12 or fe
    if pis: q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(x - r, y - r * .6, x + r, y + r * .9), 190, 160); c.drawPath(q, P(PT, 255, r * .34)); return
    c.drawPath(tosco(circ(x, y, r), 12, .8), P(PT, 255, r * .3)); c.drawCircle(x, y, r, P(PP)); c.drawCircle(x + ol[0] * r * .42, y + ol[1] * r * .42, r * tam, P(PT)); c.drawCircle(x + ol[0] * r * .42 + r * .18, y + ol[1] * r * .42 - r * .2, r * .17, P(PP))
def boquinha(c, x, y, w, v, cor=VM):   # v 0..3
    if v == 0: q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(x - w, y - w * .9, x + w, y + w * .5), 20, 140); c.drawPath(q, P(PT, 255, w * .24)); return
    h = w * (0, .55, .95, 1.4)[v]; q = skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(x - w, y - w * .15, x + w, y - w * .15 + h), w * .9, min(w * .9, h / 2)); c.drawPath(q, P(PT, 255, w * .16)); c.drawPath(q, P(PT)); c.save(); c.clipPath(q, doAntiAlias=True); c.drawCircle(x, y + h, w * .62, P(cor)); c.drawRect(skia.Rect.MakeLTRB(x - w, y - w, x + w, y + w * .06), P(PP)); c.restore()
def chapeu(c, x, y, s, rot=0., cor=VM, cor2=AM):   # chapéu de festa
    with At(c, x, y, s, rot):
        q = poli([(-38, 6), (0, -98), (38, 6)]); xi(c, q, cor, 7, 5); c.save(); c.clipPath(q); [c.drawPath(poli([(-60, yy), (60, yy - 26), (60, yy - 8), (-60, yy + 18)]), P(cor2)) for yy in (-6, -46, -86)]; c.restore(); c.drawPath(q, P(PT, 255, 6)); xi(c, circ(0, -100, 14), PP, 6, 3, 0)
# ---- textura da impressão (grão da madeira + falhas de tinta), 3 versões que se revezam
def _tex(seed):
    r = np.random.default_rng(seed); g = np.zeros((960, 540)); fy = np.fft.fftfreq(960)[:, None]; fx = np.fft.fftfreq(540)[None]
    for sy, sx, w in ((.8, 14, 1.), (.5, .5, .55), (14, 30, .8)): z = np.real(np.fft.ifft2(np.fft.fft2(r.normal(0, 1, (960, 540))) * np.exp(-2 * np.pi ** 2 * ((fy * sy) ** 2 + (fx * sx) ** 2)))); g += w * z / z.std()
    g /= g.std(); a = np.clip((g - 1.75) * 150, 0, 105); b = np.clip((-g - 1.5) * 60, 0, 46); m = np.zeros((960, 540, 4), np.uint8); al = np.maximum(a, b); cr = np.array([247, 232, 198.]); pr = np.array([27, 20, 18.]); q = (a >= b)[..., None]; m[..., :3] = (np.where(q, cr, pr) * (al / 255)[..., None]).astype(np.uint8); m[..., 3] = al
    return skia.Image.fromarray(m, colorType=skia.kRGBA_8888_ColorType)
TEX = [_tex(i) for i in range(3)]
