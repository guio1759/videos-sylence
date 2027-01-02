import json, os, math, random, numpy as np, skia
W, H, FPS = 1920, 1080, 30; VOFF = .12
def C(h, a=255): h = h.lstrip("#"); return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16), int(max(0, min(255, a))))
def mixc(a, b, k):
    a, b = a.lstrip("#"), b.lstrip("#"); return "#" + "".join("%02x" % int(int(a[i:i+2], 16) * (1 - k) + int(b[i:i+2], 16) * k) for i in (0, 2, 4))
INK, CREAM, GREEN, BLUE, YEL, RED = "#14213D", "#FFF8E8", "#0B7A4B", "#1B4DB1", "#FFC629", "#E5383B"
TF = {"b": skia.Typeface.MakeFromFile("fonts/Bungee-Regular.ttf")}
TF["t"] = skia.Typeface.MakeFromFile("fonts/Inter800.ttf")
_f = {}
def F(k, s):
    s = round(max(6, s) * 2) / 2
    if (k, s) not in _f: f = skia.Font(TF[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); _f[(k, s)] = f
    return _f[(k, s)]
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ez(x): x = cl(x); return 1 - (1 - x) ** 3
def io(x): x = cl(x); return x * x * (3 - 2 * x)
def bk(x, k=1.9): x = cl(x); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
def lp(a, b, k): return a + (b - a) * k
def pt(col, a=255, st=None, w=0):
    p = skia.Paint(AntiAlias=True, Color=C(col, a))
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def tw(s, k, sz): return F(k, sz).measureText(s)
def fitsz(s, k, sz, mw): w = tw(s, k, sz); return sz if w <= mw else sz * mw / w
def text(c, s, x, y, k="t", sz=60, col=INK, al="c", out=None, ow=0, a=255):
    f = F(k, sz); w = f.measureText(s); x = x - w / 2 if al == "c" else (x - w if al == "r" else x); y += .35 * sz
    if out: c.drawString(s, x, y, f, pt(out, a, True, ow * 2))
    c.drawString(s, x, y, f, pt(col, a)); return w
def rr(c, x, y, w, h, r, col, a=255, ow=0, oc="#FFFFFF", sh=0):
    R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    if sh: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + sh * .3, y + sh, w, h), r, r), pt(INK, a * .28))
    c.drawRRect(R, pt(col, a))
    if ow: c.drawRRect(R, pt(oc, a, True, ow))
def path(ps, close=True):
    p = skia.Path(); p.moveTo(*ps[0]); [p.lineTo(*q) for q in ps[1:]]
    if close: p.close()
    return p
def grad(c, c0, c1, x=0, y=0, w=W, h=H):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(x, y), (x, y + h)], [C(c0), C(c1)])); c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), p)
# placa verde de estrada (títulos), placa azul de rua (nomes), losango amarelo (aviso)
def placa(c, s, x, y, sz=64, col=GREEN, k="b", sub=None, rot=0, esc=1, a=255, pad=44, fc="#FFFFFF"):
    w = max(tw(s, k, sz), tw(sub, "t", sz * .44) if sub else 0) + pad * 2; h = sz * (1.55 if not sub else 2.05)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(esc, esc); rr(c, -w/2, -h/2, w, h, 18, col, a, sh=10); rr(c, -w/2 + 8, -h/2 + 8, w - 16, h - 16, 12, col, a, 5)
    text(c, s, 0, -sz * .22 if sub else 0, k, sz, fc, a=a)
    if sub: text(c, sub, 0, sz * .58, "t", sz * .44, fc, a=a)
    c.restore(); return w
_rua = {}
def rua(c, nome, x, y, sz=26, uf=None, a=255, col=BLUE, esc=1):
    s = nome.upper(); w = tw(s, "t", sz) + sz * 1.1 + (sz * 1.5 if uf else 0); h = sz * 1.5
    c.save(); c.translate(x, y); c.scale(esc, esc); rr(c, -w/2, -h/2, w, h, sz * .22, col, a, sz * .1, sh=sz * .12)
    text(c, s, -(sz * .75 if uf else 0), 0, "t", sz, "#FFFFFF", a=a)
    if uf: rr(c, w/2 - sz * 1.75, -h/2 + sz * .22, sz * 1.5, h - sz * .44, sz * .14, "#FFFFFF", a); text(c, uf, w/2 - sz, 0, "t", sz * .8, col, a=a)
    c.restore(); return w
def losango(c, x, y, r, s, sz, rot=0, esc=1, col=YEL):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(esc, esc); c.save(); c.rotate(45); rr(c, -r, -r, 2*r, 2*r, r * .18, col, sh=8); rr(c, -r + 9, -r + 9, 2*r - 18, 2*r - 18, r * .14, col, 255, 7, INK); c.restore(); text(c, s, 0, 0, "b", sz, INK); c.restore()
def raio(c, x, y, R, col, a, n=14, ph=0):
    p = skia.Path()
    for i in range(n):
        t0 = ph + i * 2 * math.pi / n; t1 = t0 + math.pi / n; p.moveTo(x, y); p.lineTo(x + R * math.cos(t0), y + R * math.sin(t0)); p.lineTo(x + R * math.cos(t1), y + R * math.sin(t1)); p.close()
    c.drawPath(p, pt(col, a))
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); _im = {}
def img(f):
    if f not in _im: _im[f] = skia.Image.open(f).makeRasterImage().withDefaultMipmaps()
    return _im[f]
def cover(c, f, x, y, w, h, z=1., fx=.5, fy=.5):
    im = img(f); iw, ih = im.width(), im.height(); s = min(iw / w, ih / h) / z; sw, sh = w * s, h * s
    c.drawImageRect(im, skia.Rect.MakeXYWH((iw - sw) * fx, (ih - sh) * fy, sw, sh), skia.Rect.MakeXYWH(x, y, w, h), SMP, skia.Paint(AntiAlias=True))
def postal(c, f, x, y, w, leg, rot=0, esc=1, z=1., fx=.5, fy=.5, h=None):
    h = h or w * .62; b = w * .035; c.save(); c.translate(x, y); c.rotate(rot); c.scale(esc, esc)
    rr(c, -w/2 - b, -h/2 - b, w + 2*b, h + 2*b + w * .085, 8, "#FFFFFF", sh=14); cover(c, f, -w/2, -h/2, w, h, z, fx, fy)
    text(c, leg, 0, h/2 + w * .045, "t", fitsz(leg, "t", w * .052, w * .96), INK); c.restore()
CONF = ["#009C3B", "#FFDF00", "#1B4DB1", "#FF7F11", "#E5383B", "#FFFFFF"]
def confete(c, t, n=160, sd=1, a=255):
    rn = random.Random(sd)
    for i in range(n):
        x = rn.uniform(0, W); v = rn.uniform(180, 420); y = -60 - rn.uniform(0, 900) + v * t; r = rn.uniform(0, 6)
        if y > H + 40: y = (y % (H + 100)) - 40
        if y < -40: continue
        c.save(); c.translate(x + 40 * math.sin(t * 2 + r), y); c.rotate(math.degrees(r + t * 4)); c.scale(1, abs(math.cos(t * 5 + r)) * .9 + .1); c.drawRect(skia.Rect.MakeXYWH(-10, -6, 20, 12), pt(CONF[i % 6], a)); c.restore()
