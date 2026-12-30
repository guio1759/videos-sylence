# PAPEL RECORTADO: folhas de papel cartão com sombra, fibra, borda branca do corte e leve torto de tesoura. skia.
import json, math, random, os, numpy as np, skia
AQ = os.path.dirname(os.path.abspath(__file__)); W, H, FPS, QPS = 1080, 1920, 30, 15
def C(h, a=255): h = h.lstrip("#"); return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(max(0, min(255, a))))
def cl(x, a=0., b=1.): return max(a, min(b, x))
def io(x): x = cl(x); return x * x * (3 - 2 * x)
def ez(x): x = cl(x); return 1 - (1 - x) ** 3
def bk(x, k=1.9): x = cl(x); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
def mix(a, b, k): k = cl(k); f = lambda s, i: int(s.lstrip("#")[i:i + 2], 16); return "#" + "".join("%02x" % round(f(a, i) * (1 - k) + f(b, i) * k) for i in (0, 2, 4))
TF = {"b": skia.Typeface.MakeFromFile(AQ + "/LondrinaSolid-Black.ttf"), "r": skia.Typeface.MakeFromFile(AQ + "/LondrinaSolid-Regular.ttf"), "f": skia.FontMgr().makeFromFile(AQ + "/LeagueSpartan-XB.ttf")}
_f = {}
def F(k, s):
    s = round(s * 2) / 2
    if (k, s) not in _f: f = skia.Font(TF[k], max(4, s)); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); _f[(k, s)] = f
    return _f[(k, s)]
def tw(s, k, sz): return F(k, sz).measureText(s)
# ---- fibra do papel
_r = np.random.default_rng(7); _n = _r.normal(0, 1, (640, 640)); _g = np.zeros((640, 640))
for sh, w in (((1, 1), .5), ((1, 5), .7), ((5, 1), .7), ((12, 12), 2.2)):
    k = np.fft.fft2(_n if sh != (12, 12) else _r.normal(0, 1, (640, 640))); y = np.fft.fftfreq(640)[:, None]; x = np.fft.fftfreq(640)[None]; z = np.real(np.fft.ifft2(k * np.exp(-2 * np.pi ** 2 * ((y * sh[0] * .6) ** 2 + (x * sh[1] * .6) ** 2)))); _g += w * z / z.std()
_g = np.clip(128 + _g / _g.std() * 17, 0, 255).astype(np.uint8); _im = skia.Image.fromarray(np.dstack([_g, _g, _g, np.full_like(_g, 255)]), colorType=skia.kRGBA_8888_ColorType)
FIB = _im.makeShader(skia.TileMode.kMirror, skia.TileMode.kMirror, skia.SamplingOptions(skia.FilterMode.kLinear))
_bl = {}
def blur(s):
    s = max(.6, round(s * 2) / 2)
    if s not in _bl: _bl[s] = skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s)
    return _bl[s]
def P(col, a=255, st=0): 
    p = skia.Paint(AntiAlias=True, Color=C(col, a))
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(st); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def torto(path, seg=26, dev=1.6, seed=1):   # corte de tesoura / rasgo
    p = skia.Paint(PathEffect=skia.DiscretePathEffect.Make(seg, dev, seed)); o = skia.Path(); p.getFillPath(path, o); return o
def pap(c, path, col, e=8, borda=1., a=255, fib=150, som=95):
    if e and som:
        p = P("#160b22", som * a / 255); p.setMaskFilter(blur(e * .8)); c.save(); c.translate(e * .45, e); c.drawPath(path, p); c.restore()
        p = P("#160b22", som * .55 * a / 255); c.save(); c.translate(e * .12, e * .28); c.drawPath(path, p); c.restore()
    c.drawPath(path, P(col, a))
    if fib: p = skia.Paint(AntiAlias=True, Shader=FIB, BlendMode=skia.BlendMode.kSoftLight, Alphaf=fib / 255 * a / 255); c.drawPath(path, p)
    if borda: c.drawPath(path, P("#ffffff", 105 * borda * a / 255, 2.2))
def poli(ps, fecha=True):
    q = skia.Path(); q.moveTo(*ps[0]); [q.lineTo(*z) for z in ps[1:]]; fecha and q.close(); return q
def redondo(path, r):
    p = skia.Paint(PathEffect=skia.CornerPathEffect.Make(r)); o = skia.Path(); p.getFillPath(path, o); return o
def ret(x, y, w, h, r=0, seed=1, dev=1.5):
    q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r); return torto(q, 40, dev, seed) if dev else q
def circ(x, y, r): q = skia.Path(); q.addCircle(x, y, r); return q
def estrela(x, y, r, k=.42, rot=0., n=5): return poli([(x + (r if i % 2 == 0 else r * k) * math.sin(math.pi * i / n + rot), y - (r if i % 2 == 0 else r * k) * math.cos(math.pi * i / n + rot)) for i in range(2 * n)])
class At:
    def __init__(s, c, x, y, sc=1., rot=0., sy=None): s.a = (c, x, y, sc, rot, sy)
    def __enter__(s): c, x, y, sc, r, sy = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(sc if abs(sc) > 1e-3 else 1e-3, (sy if sy is not None else sc) or 1e-3); return c
    def __exit__(s, *e): s.a[0].restore()
_gl = {}
def glifo(ch, k, sz):
    if (ch, k, sz) not in _gl: f = F(k, sz); g = f.textToGlyphs(ch)[0]; q = f.getPath(g) or skia.Path(); _gl[(ch, k, sz)] = (q, f.measureText(ch), f.getMetrics().fCapHeight)
    return _gl[(ch, k, sz)]
def letras(c, s, x, y, sz=110, col="#FFF8E4", k="b", e=6, dt=None, t=9., seed=0, dest=None, cd="#FFC72C", maxw=940, borda=.6, solta=3.):
    """palavra em letras recortadas, centro (x, y); dt = instante de entrada (pulam uma a uma); dest = trecho em outra cor"""
    w = tw(s, k, sz) + sz * .035 * len(s)
    if w > maxw: sz *= maxw / w; w = maxw
    sz = round(sz); X = x - w / 2; i0 = s.find(dest) if dest else -1; r = random.Random(seed + len(s))
    for i, ch in enumerate(s):
        q, a, cap = glifo(ch, k, sz); rot, dy = r.uniform(-solta, solta), r.uniform(-1, 1) * sz * .025; a += sz * .035
        u = 1. if dt is None else bk((t - dt - i * .022) / .26, 2.4)
        if u > .02 and ch != " ":
            with At(c, X + a / 2, y + dy - (1 - min(1, u)) * 30, u, rot): c.translate(-a / 2 + sz * .017, cap / 2); pap(c, q, cd if dest and i0 <= i < i0 + len(dest) else col, e, borda, fib=110)
        X += a
    return w
# ---- BANDEIRA nas medidas da Lei 5.700 (módulo = largura/20; origem no centro)
D = json.load(open(AQ + "/dados.json")); EST = D["estrelas"]; DIAM = {1: .30, 2: .25, 3: .20, 4: 1 / 7, 5: .10}
VERDE, AMAR, AZUL, BRAN, LV = "#12904A", "#FFD21F", "#1F3F9A", "#FFFDF5", "#0E8A43"
LET = list(zip("ORDEMEPROGRESSO", (-7, -4, -1, 2, 5, 9.75, 14.5, 17.5, 20.5, 23.5, 26.5, 29.5, 32.5, 35.5, 38.5)))
_bd = {}
def faixa_path(m):
    if m not in _bd:
        a = skia.Path(); a.addCircle(-2 * m, 7 * m, 8.5 * m); b = skia.Path(); b.addCircle(-2 * m, 7 * m, 8 * m); q = skia.Op(a, b, skia.PathOp.kDifference_PathOp); d = skia.Path(); d.addCircle(0, 0, 3.5 * m); _bd[m] = skia.Op(q, d, skia.PathOp.kIntersect_PathOp)
    return _bd[m]
def faixa(c, m, rot=0., col=LV, e=5, letras_=True, lift=0.):
    c.save(); c.rotate(rot); lift and c.translate(0, -lift); pap(c, faixa_path(m), BRAN, e + lift * .5, .3)
    if letras_:
        for ch, a in LET:
            sz = (.30 if a == 9.75 else .333) * m / .70; f = F("f", sz); c.save(); c.translate(-2 * m, 7 * m); c.rotate(a); w = f.measureText(ch); c.drawString(ch, -w / 2, -8.083 * m, f, P(col)); c.restore()
    c.restore()
def disco(c, m, t=0., zs=1.3, rot=0., com_faixa=True, e=7, buraco=None, some=(), brilho=0., col=LV, lift=0., cor=AZUL, dentro=True):
    """disco azul com as 27 estrelas; buraco = quem está faltando; zs = exagero do tamanho das estrelas"""
    pap(c, circ(0, 0, 3.5 * m), cor, e, .5)
    if com_faixa: faixa(c, m, rot, col, max(2, e * .6), lift=lift)
    for i, (k, (x, y, g)) in enumerate(EST.items()):
        if k in some: continue
        r = DIAM[g] / 2 * m * zs; b = 1 + brilho * .28 * math.sin(t * 6 + i * 2.1)
        if k == buraco: continue
        with At(c, x * m, y * m, b, brilho * 9 * math.sin(t * 4 + i)): pap(c, estrela(0, 0, r), "#FFFDF0", max(1.5, r * .16), 0, fib=0)
def bandeira(c, m, t=0., ab=0., **k):
    """ab = 0 montada; 1 = peças abertas (explodidas) no ar"""
    w, h = 20 * m, 14 * m; e = max(5, m * .16); a = ab
    with At(c, -a * 1.5 * m, a * 2.2 * m, 1, -a * 5): pap(c, ret(-w / 2, -h / 2, w, h, 2, 3, 1.2), VERDE, e * 1.4)
    with At(c, a * 1.8 * m, -a * .4 * m, 1 + a * .04, a * 7): pap(c, torto(poli([(-8.3 * m, 0), (0, -5.3 * m), (8.3 * m, 0), (0, 5.3 * m)]), 60, 1.2, 5), AMAR, e + a * 14)
    with At(c, -a * .6 * m, -a * 2.6 * m, 1 + a * .06, -a * 10): disco(c, m, t, e=e + a * 20, lift=a * 1.3 * m + k.pop("lift", 0), **k)
# ---- ESTRELA apresentadora (é a Spica, a do Pará)
_co = redondo(estrela(0, 0, 150, .60), 46); _co2 = redondo(estrela(0, 0, 128, .60), 40)
def sanfona(c, a, b, w, col, n=5):   # perna/braço de papel sanfonado
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L; ps = [(a[0] + dx * i / n + nx * (w * .28 if i % 2 else -w * .28), a[1] + dy * i / n + ny * (w * .28 if i % 2 else -w * .28)) for i in range(n + 1)]
    q = poli(ps, False); p = P("#160b22", 70, w); p.setMaskFilter(blur(4)); c.save(); c.translate(3, 7); c.drawPath(q, p); c.restore()
    for i in range(n): c.drawLine(*ps[i], *ps[i + 1], P(col if i % 2 else mix(col, "#000000", .16), 255, w))
def figura(c, x, y, s, t, boca=0, humor="feliz", olha=(0, 0), braco="solto", rot=0., corpo=True, sq=0.):
    pis = (t * .9) % 3.1 < .13; g = math.sin(t * 5)
    with At(c, x, y, s * (1 + sq), rot, s * (1 - sq)):
        A = {"solto": ((-150, 60 + 8 * g), (165, 60 - 8 * g)), "aponta": ((-148, 60), (205, -70 + 8 * g)), "festa": ((-185, -120 + 22 * g), (185, -120 - 22 * g)), "pensa": ((-165, 70), (60, 78 + 3 * g)), "ombro": ((-190, -20 + 5 * g), (190, -20 - 5 * g)), "assobia": ((-120, 110), (120, 110))}[braco]
        if corpo:
            for sg in (-1, 1): sanfona(c, (sg * 42, 88), (sg * 52, 172), 17, "#F26B3A", 4); q = skia.Path(); q.addArc(skia.Rect.MakeXYWH(sg * 52 - 34 + sg * 10, 150, 68, 58), 180, 180); q.close(); pap(c, q, "#D8342F", 5)
            if braco != "pensa": sanfona(c, (-112, 0), A[0], 15, "#F26B3A"); sanfona(c, (112, 0), A[1], 15, "#F26B3A")
        pap(c, _co, "#FFB81C", 12); pap(c, _co2, "#FFF9E6", 5, .4)
        for sg in (-1, 1): c.drawCircle(sg * 66, 34, 17, P("#FF8E7A", 200))
        for sg in (-1, 1):
            ex = sg * 36
            if pis or humor == "ri": q = skia.Path(); q.addArc(skia.Rect.MakeXYWH(ex - 17, -16, 34, 30), 190, 160); c.drawPath(q, P("#22163A", 255, 8))
            else: pap(c, circ(ex, -4, 24), "#FFFFFF", 2.5, 0, fib=0); c.drawCircle(ex + olha[0] * 9, -4 + olha[1] * 9, 14, P("#22163A")); c.drawCircle(ex + olha[0] * 9 + 5, -9 + olha[1] * 9, 5, P("#FFFFFF"))
            by = {"feliz": -40, "sapeca": -38 + sg * 7, "pensa": -42 - sg * 6, "uau": -52, "ri": -40}.get(humor, -40); tl = {"sapeca": sg * 14, "pensa": -14}.get(humor, sg * 6); c.save(); c.translate(ex, by); c.rotate(tl); c.drawPath(ret(-18, -4, 36, 9, 4, 1, 0), P("#22163A")); c.restore()
        if humor == "assobia" or braco == "assobia": pap(c, circ(4, 42, 11), "#7A1430", 0, 0)
        elif boca == 0: q = skia.Path(); q.addArc(skia.Rect.MakeXYWH(-26, 12, 52, 42), 20, 140); c.drawPath(q, P("#22163A", 255, 8))
        else:
            hh = (0, 20, 34, 50)[boca]; q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-27 + boca * 2, 26, 54 - boca * 4, hh), 22, min(22, hh / 2)); c.drawPath(q, P("#7A1430")); c.save(); c.clipPath(q, doAntiAlias=True); c.drawCircle(0, 26 + hh + 4, 17, P("#FF6F7D")); c.drawRect(skia.Rect.MakeXYWH(-30, 22, 60, 11), P("#FFFFFF")); c.restore()
        if corpo and braco == "pensa": sanfona(c, (-112, 0), A[0], 15, "#F26B3A"); sanfona(c, (112, 10), A[1], 15, "#F26B3A")
        if corpo:
            for h in A: pap(c, circ(h[0], h[1], 21), "#FFF9E6", 5, .5)
            for sg in (-1, 1): pap(c, poli([(0, 100), (sg * 34, 84), (sg * 34, 118)]), "#1F6FE0", 4)
            pap(c, circ(0, 101, 8), "#154FA8", 2)
def tesoura(c, x, y, s, ab, rot=0.):
    with At(c, x, y, s, rot):
        for sg in (-1, 1):
            c.save(); c.rotate(sg * ab)
            q = skia.Path(); q.moveTo(-10, -9 * sg); q.lineTo(95, 0); q.lineTo(-10, 9 * sg); q.close(); pap(c, q, "#C9D3DF" if sg < 0 else "#E3EAF2", 6)
            o = skia.Path(); o.addOval(skia.Rect.MakeXYWH(-104, -sg * 36 - 26 if 0 else sg * 34 - 26, 72, 50)); i = skia.Path(); i.addOval(skia.Rect.MakeXYWH(-88, sg * 34 - 13, 42, 24)); L = poli([(-46, sg * 26), (-36, sg * 8), (4, -7), (4, 7), (-30, sg * 34)]); pap(c, skia.Op(skia.Op(o, L, skia.PathOp.kUnion_PathOp), i, skia.PathOp.kDifference_PathOp), "#F2562E" if sg < 0 else "#D8431D", 6); c.restore()
        c.drawCircle(0, 0, 7, P("#8893A3"))
def visto(c, x, y, s, col="#FFFFFF"): pap(c, poli([(x - 26 * s, y), (x - 14 * s, y - 13 * s), (x - 4 * s, y), (x + 20 * s, y - 28 * s), (x + 32 * s, y - 17 * s), (x - 4 * s, y + 24 * s)]), col, 4 * s, .3)
