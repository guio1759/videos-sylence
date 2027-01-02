# KIT HQ ANIMADA: nanquim grosso com sombra pesada, retícula (pontinhos) que cresce, letreiro de gibi, balão, braço de borracha com luva
import skia, math, random
W, H = 1080, 1920
FT = {k: skia.Typeface.MakeFromFile(f"f/{v}.ttf") for k, v in {"b": "Bangers-Regular", "c": "ComicNeue-Bold", "l": "LuckiestGuy-Regular"}.items()}
K = "#16121f"; PAP = "#fff6df"
_h = {}
def cor(h, a=1.):
    h = h.lstrip("#"); return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(255 * max(0, min(1, a))))
def mix(a, b, k): a, b = a.lstrip("#"), b.lstrip("#"); return "#" + "".join(f"{int(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k):02x}" for i in (0, 2, 4))
cl = lambda x, a=0., b=1.: max(a, min(b, x))
sm = lambda x: (lambda x: x * x * (3 - 2 * x))(cl(x))
def el(x, k=1.9): x = cl(x); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2        # passa do ponto e volta
def mola(x, f=3.2, d=5.): return 0 if x <= 0 else 1 - math.exp(-d * x) * math.cos(f * 2 * math.pi * x)
lerp = lambda a, b, k: a + (b - a) * k
FX = skia.RuntimeEffect.MakeForShader("""
uniform float4 col; uniform float2 a; uniform float2 b; uniform float cel; uniform float modo; uniform float mx;
half4 main(float2 p){ float2 d=b-a; float t = modo<.5 ? dot(p-a,d)/dot(d,d) : length(p-a)/length(d); t=clamp(t,0.,1.)*mx;
 float2 q=float2(p.x*.7071-p.y*.7071,p.x*.7071+p.y*.7071); float2 g=q-cel*(floor(q/cel)+.5); float r=cel*.72*sqrt(t);
 float k=smoothstep(r+.9,r-.9,length(g))*step(.004,t)*col.a; return half4(half3(col.rgb)*half(k),half(k)); }""")
FX = FX[0] if isinstance(FX, tuple) else getattr(FX, "effect", FX)
def ret(col, a, b, cel=15, modo=0, mx=1., al=1.):
    B = skia.RuntimeShaderBuilder(FX); h = col.lstrip("#"); B.setUniform("col", [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)] + [al]); B.setUniform("a", list(map(float, a))); B.setUniform("b", list(map(float, b)))
    B.setUniform("cel", float(cel)); B.setUniform("modo", float(modo)); B.setUniform("mx", float(mx)); return skia.Paint(Shader=B.makeShader(), AntiAlias=True)
BOIL = [0]
def pf(c, a=1.): return skia.Paint(Color=cor(c, a), AntiAlias=True)
def ps(c, w, a=1., boil=True):
    p = skia.Paint(Color=cor(c, a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    if boil: p.setPathEffect(skia.DiscretePathEffect.Make(13, .9, BOIL[0]))
    return p
def ell(x, y, rx, ry=None): return skia.Path().addOval(skia.Rect.MakeLTRB(x - rx, y - (ry or rx), x + rx, y + (ry or rx)))
def ret_(x, y, w, h, r=0): return skia.Path().addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r)
def poli(pts, f=True): p = skia.Path(); p.addPoly([skia.Point(*q) for q in pts], f); return p
def liso(pts, f=True, rot=0):
    if rot: q = math.radians(rot); pts = [(x * math.cos(q) - y * math.sin(q), x * math.sin(q) + y * math.cos(q)) for x, y in pts]
    n = len(pts); p = skia.Path(); p.moveTo(*pts[0]); g = (lambda i: pts[i % n]) if f else (lambda i: pts[max(0, min(n - 1, i))])
    for i in range(n if f else n - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); p.cubicTo(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, *c)
    if f: p.close()
    return p
def ink(c, p, col, s=None, w=9, dx=5, dy=7, ini=.25, cel=14, mx=.85):   # bloco de nanquim: sombra preta, cor, retícula para baixo/direita, contorno
    b = p.computeTightBounds() if hasattr(p, "computeTightBounds") else p.getBounds()
    if dx or dy: c.save(); c.translate(dx, dy); c.drawPath(p, pf(K)); c.drawPath(p, ps(K, w)); c.restore()
    c.drawPath(p, pf(col))
    if s:
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); L, T, R, B = b.left(), b.top(), b.right(), b.bottom()
        c.drawRect(b, ret(s, (lerp(L, R, ini), lerp(T, B, ini)), (R, B), cel, 0, mx)); c.restore()
    c.drawPath(p, ps(K, w))
def brilho(c, x, y, r, a=-35): c.save(); c.translate(x, y); c.rotate(a); c.drawOval(skia.Rect.MakeLTRB(-r, -r * .42, r, r * .42), pf("#ffffff", .9)); c.drawCircle(r * 1.5, r * .25, r * .22, pf("#ffffff", .9)); c.restore()
def larg(t, f, s): return skia.Font(FT[f], s).measureText(t)
def txt(c, t, x, y, s, col=K, f="c", al=.5, a=1.):
    if f in "bl" and t.endswith("º"):   # a fonte não tem o ordinal: número + "o" pequeno, alto e sublinhado
        f = "l"; s *= .88; n = t[:-1]; w = larg(n, "l", s); o = s * .5; w2 = larg("o", "c", o); x -= (w + w2) * al; txt(c, n, x, y, s, col, f, 0, a); txt(c, "o", x + w + s * .02, y - s * .36, o, col, "c", 0, a); c.drawRect(skia.Rect.MakeXYWH(x + w + s * .04, y - s * .29, w2 * .9, s * .055), pf(col, a)); return
    fo = skia.Font(FT[f], s); fo.setSubpixel(True); c.drawString(t, x - fo.measureText(t) * al, y, fo, pf(col, a))
def letra(c, t, x, y, s, col, col2, t0=9., f="b", al=.5, ext=.1, pulo=True, mw=None, rot=0, esp=1.04, cont=None):   # letreiro de gibi com bloco preto em profundidade; letras pulam uma a uma
    fo = skia.Font(FT[f], s); ws = [fo.measureText(q) * esp for q in t]; tot = sum(ws)
    if mw and tot > mw: return letra(c, t, x, y, s * mw / tot, col, col2, t0, f, al, ext, pulo, None, rot, esp, cont)
    c.save(); c.translate(x, y); c.rotate(rot); X = -tot * al; G = []
    for i, q in enumerate(t):
        k = el((t0 - i * .022) / .2) if pulo else 1
        if k > .02: G.append((q, X + ws[i] / 2, k, (math.sin(i * 2.1) * .018) * s))
        X += ws[i]
    e = s * ext; pe = skia.Path()
    def L(fn):
        for q, xx, k, dy in G:
            c.save(); c.translate(xx, dy); c.scale(k, k); pth = fo.getPath(fo.unicharToGlyph(ord(q)))
            if pth: c.translate(-fo.measureText(q) / 2, 0); fn(pth)
            c.restore()
    for j in (1., .66, .33): c.save(); c.translate(e * j, e * j); L(lambda p: (c.drawPath(p, pf(K)), c.drawPath(p, ps(K, s * .13, boil=False)))); c.restore()
    L(lambda p: c.drawPath(p, ps(K, s * .13, boil=False)))
    if cont: L(lambda p: c.drawPath(p, ps(cont, s * .085, boil=False)))
    def F(p):
        c.drawPath(p, pf(col)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawRect(skia.Rect.MakeLTRB(-s, -s * 1.1, s * 2, s * .3), ret(col2, (0, -s * .72), (0, s * .05), max(7, s * .07), 0, .95)); c.restore()
    L(F); c.restore()
def estouro(c, x, y, r, col, col2=None, n=14, k=.72, rot=0, w=10, dx=8, sq=1.):   # POW!
    R = random.Random(int(n * 7)); p = []
    for i in range(n * 2): a = i * math.pi / n + rot; q = r * (1 + R.uniform(-.1, .12)) if i % 2 == 0 else r * k * (1 + R.uniform(-.06, .06)); p.append((x + math.cos(a) * q, y + math.sin(a) * q * sq))
    ink(c, poli(p), col, col2, w, dx, dx)
def raios(c, x, y, col, n=16, rot=0., a=1., r=2300):
    p = skia.Path()
    for i in range(n): b = i * 2 * math.pi / n + rot; d = math.pi / n * .55; p.moveTo(x, y); p.lineTo(x + math.cos(b - d) * r, y + math.sin(b - d) * r); p.lineTo(x + math.cos(b + d) * r, y + math.sin(b + d) * r); p.close()
    c.drawPath(p, pf(col, a))
def veloz(c, x, y, r0, t, n=46, col=K, a=.9):   # linhas de foco de mangá
    R = random.Random(int(t * 12)); p = skia.Path()
    for i in range(n): b = R.uniform(0, 6.283); q = r0 * R.uniform(.95, 1.3); d = R.uniform(.004, .016); p.moveTo(x + math.cos(b) * q, y + math.sin(b) * q * 1.3); p.lineTo(x + math.cos(b - d) * 2200, y + math.sin(b - d) * 2200); p.lineTo(x + math.cos(b + d) * 2200, y + math.sin(b + d) * 2200); p.close()
    c.drawPath(p, pf(col, a))
def luva(c, x, y, r, tipo="aberta", ang=0, fl=1):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(fl, 1); k = r / 30
    def d(a, L, w=11): return liso([(0, -w * k), (L * k * .6, -w * k), (L * k, -w * .7 * k), (L * k + 7 * k, 0), (L * k, w * .7 * k), (L * k * .6, w * k), (0, w * k)], rot=a)
    ds = {"aberta": [(-52, 40), (-18, 48), (16, 48), (50, 38)], "aponta": [(0, 62), (62, 26)], "punho": [], "joia": [(-90, 48)]}[tipo]
    for a, L in ds: ink(c, d(a, L), "#ffffff", None, 7 * k, 0, 0)
    ink(c, ell(0, 0, 30 * k, 27 * k), "#ffffff", "#b9c4e6", 7 * k, 0, 0)
    for a, L in ds: c.drawPath(d(a, L * .8, 7.5), pf("#ffffff"))
    if tipo in ("punho", "joia", "aponta"):
        for i in (-10, 2, 14): c.drawLine(8 * k, i * k, 24 * k, i * k, ps(K, 4 * k, boil=False))
    c.restore()
def braco(c, a, b, curva=40, w=17, tipo="aberta", r=34, ang=None, fl=1, col=K):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]; q = math.hypot(dx, dy) or 1; cx, cy = mx - dy / q * curva, my + dx / q * curva
    p = skia.Path(); p.moveTo(*a); p.quadTo(cx, cy, *b); c.drawPath(p, ps(K, w, boil=False))
    if col != K: c.drawPath(p, ps(col, w * .5, boil=False))
    luva(c, *b, r, tipo, math.degrees(math.atan2(b[1] - cy, b[0] - cx)) if ang is None else ang, fl)
def pernas(c, x, y, h, t, ab=46, col="#e8262b", anda=0, r=1.):
    for s in (-1, 1):
        f = math.sin(t * 13 + (s > 0) * math.pi) * anda; px, py = x + s * ab + f * 46, y + h - max(0, f) * 30; p = skia.Path(); p.moveTo(x + s * ab * .7, y); p.quadTo(x + s * ab * 1.35, y + h * .5, px, py - 12 * r); c.drawPath(p, ps(K, 16 * r, boil=False))
        ink(c, liso([(px - 26 * r, py + 8 * r), (px - 24 * r, py - 18 * r), (px + s * 6 * r, py - 28 * r), (px + s * 30 * r, py - 14 * r), (px + s * 44 * r, py + 2 * r), (px + s * 40 * r, py + 12 * r), (px, py + 14 * r)]), col, mix(col, K, .5), 7 * r, 0, 0)
def olhos(c, x, y, r, t, humor="feliz", olha=(0, 0), sep=.86, pisca=True, est=1.12, seed=0, cil=False):
    b = (t + seed * 1.37) % 3.1; fe = 1 - max(0, 1 - abs(b - 2.9) / .09) if pisca else 1; ab = {"choque": 1.18, "sono": .5, "metido": .62, "bravo": .86}.get(humor, 1.) * max(.08, fe); pu = {"choque": .26, "bravo": .4}.get(humor, .46)
    for s in (-1, 1):
        X = x + s * r * sep; o = ell(X, y, r * .84, r * est); c.save(); c.clipRect(skia.Rect.MakeLTRB(X - r * 1.3, y + r * est * (1 - 2 * ab) - 4, X + r * 1.3, y + r * 2)) if ab < .99 else None
        c.drawPath(o, pf("#ffffff")); gx, gy = X + olha[0] * r * .36 - s * r * .1, y + olha[1] * r * .5; c.save(); c.clipPath(o, skia.ClipOp.kIntersect, True); c.drawPath(ell(gx, gy, r * pu, r * pu * 1.3), pf(K)); c.drawCircle(gx - r * .14, gy - r * .24, r * .15, pf("#ffffff")); c.restore(); c.drawPath(o, ps(K, r * .15, boil=False)); c.restore()
        if ab < .99: yy = y + r * est * (1 - 2 * ab); q = r * .84 * math.sqrt(max(0, 1 - ((yy - y) / (r * est)) ** 2)) + r * .06; c.drawLine(X - q, yy, X + q, yy, ps(K, r * .18, boil=False))
        sy = {"bravo": (-.55, -1.15), "choque": (-1.75, -1.6), "metido": (-1.1, -1.25), "triste": (-1.5, -1.0), "sono": (-.9, -.7)}.get(humor, (-1.38, -1.48))
        c.drawLine(X - s * r * .55, y + sy[0] * r * 1.05, X + s * r * .62, y + sy[1] * r * 1.05, ps(K, r * .26, boil=False))
        if cil:
            for i in (0, 1, 2): a = math.radians(-20 - i * 26); c.drawLine(X + s * math.cos(a) * r * .84, y + math.sin(a) * r * est, X + s * math.cos(a) * r * 1.16, y + math.sin(a) * r * est * 1.3, ps(K, r * .12, boil=False))
def boca(c, x, y, r, a=0., humor="feliz"):   # a = quanto abre (0 a 1)
    if a < .1:
        d = {"bravo": -.34, "triste": -.38, "choque": -.1, "metido": .22}.get(humor, .42); p = skia.Path(); p.moveTo(x - r * .8, y - d * r * .3); p.quadTo(x + (r * .3 if humor == "metido" else 0), y + d * r * 1.4, x + r * .8, y - d * r * .3 - (r * .2 if humor == "metido" else 0)); c.drawPath(p, ps(K, r * .2, boil=False)); return
    h = r * (.35 + .95 * a); w = r * (.95 - .2 * a); up = -.25 if humor in ("bravo", "triste", "choque") else .12
    p = liso([(x - w, y - up * h), (x - w * .5, y - h * .35), (x, y - h * .38), (x + w * .5, y - h * .35), (x + w, y - up * h), (x + w * .72, y + h * .6), (x, y + h), (x - w * .72, y + h * .6)]); c.drawPath(p, pf("#5a0f22")); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawPath(ell(x, y + h * .95, w * .62, h * .5), pf("#ff6f7d")); c.drawRect(skia.Rect.MakeLTRB(x - w, y - h, x + w, y - h * .1), pf("#ffffff")); c.restore(); c.drawPath(p, ps(K, r * .17, boil=False))
def folha(c, x, y, r, ang, col="#3fae49"): c.save(); c.translate(x, y); c.rotate(ang); ink(c, liso([(0, 0), (r * .35, -r * .34), (r * .8, -r * .28), (r * 1.15, 0), (r * .75, r * .24), (r * .3, r * .22)]), col, "#1d6b3a", 7, 2, 3); c.drawLine(r * .1, 0, r * .9, -r * .02, ps(K, 4)); c.restore()
def coroa(c, x, y, r, ang=0, t=0): 
    c.save(); c.translate(x, y); c.rotate(ang); ink(c, poli([(-r, 0), (-r * 1.12, -r * .95), (-r * .5, -r * .42), (0, -r * 1.25), (r * .5, -r * .42), (r * 1.12, -r * .95), (r, 0)]), "#ffd21f", "#f08a00", 8, 4, 5); ink(c, ret_(-r, -r * .12, r * 2, r * .34, 5), "#ffb400", None, 7, 0, 0)
    for i, q in ((-1.12, -.98), (0, -1.3), (1.12, -.98)): ink(c, ell(i * r, q * r, r * .15), "#ff3b4e", None, 5, 0, 0)
    for i in (-.55, 0, .55): c.drawPath(ell(i * r, r * .05, r * .1), pf("#22b8e6"))
    k = (t * .7) % 1; c.restore(); faisca(c, x - r * .5 + k * r, y - r * .7, r * .5 * math.sin(k * math.pi))
def faisca(c, x, y, r, col="#ffffff"):
    if r < 2: return
    p = poli([(x + math.cos(i * math.pi / 4) * (r if i % 2 == 0 else r * .2), y + math.sin(i * math.pi / 4) * (r if i % 2 == 0 else r * .2)) for i in range(8)]); c.drawPath(p, ps(K, 6, boil=False)); c.drawPath(p, pf(col))
def quebra(ws, lim):   # palavras -> linhas
    L = [[]]; x = 0
    for w in ws:
        q = larg(w[0] + " ", "c", SB)
        if x + q > lim and L[-1]: L.append([]); x = 0
        L[-1].append(w); x += q
    return L
SB = 62
def balao(c, ws, tl, cx, cy, ponta, t0=9., lim=760, grito=False, cor_="#e8262b"):   # ws=[(PALAVRA, ini, fim)], palavra falada em destaque; ponta = boca de quem fala
    L = quebra(ws, lim); lw = max(sum(larg(w[0] + " ", "c", SB) for w in l) for l in L) - larg(" ", "c", SB); h = len(L) * 70; k = el(t0 / .16, 2.2)
    c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-cx, -cy); w2, h2 = lw / 2 + 52, h / 2 + 34; a = math.atan2(ponta[1] - cy, ponta[0] - cx)
    d_ = math.hypot(ponta[0] - cx, ponta[1] - cy); m_ = h2 + 120; ponta = ponta if abs(ponta[1] - cy) < m_ else (cx + (ponta[0] - cx) * lerp(m_ / abs(ponta[1] - cy), 1, .35), cy + (m_ if ponta[1] > cy else -m_))
    bx = cl(ponta[0], cx - w2 * .55, cx + w2 * .55); s = 1 if ponta[1] > cy else -1; tail = poli([(bx - 34, cy + s * h2 * .7), ponta, (bx + 34, cy + s * h2 * .7)])
    if grito: R = random.Random(3); n = 15; corpo = poli([(cx + math.cos(i * math.pi / n) * w2 * (1.24 if i % 2 == 0 else 1.02) * (1 + R.uniform(-.03, .05)), cy + math.sin(i * math.pi / n) * h2 * (1.52 if i % 2 == 0 else 1.14)) for i in range(n * 2)])
    else: corpo = ret_(cx - w2, cy - h2, 2 * w2, 2 * h2, min(h2, 74))
    p = skia.Op(corpo, tail, skia.PathOp.kUnion_PathOp) or corpo; ink(c, p, "#ffffff", None, 9, 7, 9)
    y = cy - h / 2 + 54
    for l in L:
        x = cx - (sum(larg(w[0] + " ", "c", SB) for w in l) - larg(" ", "c", SB)) / 2
        for w in l: on = w[1] - .03 <= tl < w[2] + .05; txt(c, w[0], x, y, SB, cor_ if on else K if tl >= w[1] - .05 else "#b9b3c6", "c", 0); x += larg(w[0] + " ", "c", SB)
        y += 70
    c.restore()
