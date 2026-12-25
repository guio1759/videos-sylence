# LOROTA kit: linguagem visual dos shorts novos do Rankeado (25/12/2026). 9:16, skia. Herdado do longo_quiz4/v2.
import json, os, sys, math, random, subprocess, wave, numpy as np, skia
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30; BPM = 81.0; VOFF = 0.10
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def C(h, a=255): h = h.lstrip("#"); return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16), int(max(0, min(255, a))))
INK, CREAM, OK, NO, SUN, SKY = "#21123B", "#FFF6E3", "#14B866", "#F0413A", "#FFC629", "#46BEE8"
TF = {k: skia.Typeface.MakeFromFile(os.path.join(HERE, "fonts", f)) for k, f in {"b": "BowlbyOne.ttf", "t": "Bricolage-ExtraBold.ttf"}.items()}
_f = {}
def F(k, s):
    s = round(max(6, s) * 2) / 2
    if (k, s) not in _f: f = skia.Font(TF[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); _f[(k, s)] = f
    return _f[(k, s)]
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ez(x): x = cl(x); return 1 - (1 - x) ** 3
def io(x): x = cl(x); return x * x * (3 - 2 * x)
def bk(x, k=1.9): x = cl(x); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
def pt(col, a=255, st=None, w=0):
    p = skia.Paint(AntiAlias=True, Color=C(col, a))
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def tw(s, k, sz): return F(k, sz).measureText(s)
def text(c, s, x, y, k="t", sz=60, col=INK, al="c", out=None, ow=0, a=255):
    f = F(k, sz); w = f.measureText(s); x = x - w / 2 if al == "c" else (x - w if al == "r" else x)
    y = y + (0.36 if k == "t" else 0.37) * sz
    if out: c.drawString(s, x, y, f, pt(out, a, True, ow * 2))
    c.drawString(s, x, y, f, pt(col, a)); return w
def fitsz(s, k, sz, mw):
    w = tw(s, k, sz); return sz if w <= mw else sz * mw / w
def rr(c, x, y, w, h, r, col, a=255, ow=0, oc=INK, sh=0):
    R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    if sh: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + sh * .4, y + sh, w, h), r, r), pt(INK, a))
    c.drawRRect(R, pt(col, a))
    if ow: c.drawRRect(R, pt(oc, a, True, ow))
def poly(c, ps, p):
    q = skia.Path(); q.moveTo(*ps[0]); [q.lineTo(*z) for z in ps[1:]]; q.close(); c.drawPath(q, p)
class At:
    def __init__(s, c, x, y, sc=1., rot=0., sy=None): s.a = (c, x, y, sc, rot, sy)
    def __enter__(s): c, x, y, sc, r, sy = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(max(sc, 1e-3), max(sy if sy is not None else sc, 1e-3)); return c
    def __exit__(s, *e): s.a[0].restore()

def rays(c, t, cols, cx=W / 2, cy=H * .55, n=16, sp=7):
    c.drawColor(C(cols[0])); a0 = t * sp
    for i in range(n):
        a = math.radians(a0 + i * 360 / n); b = math.radians(a0 + (i + .5) * 360 / n); R = 2400
        poly(c, [(cx, cy), (cx + R * math.cos(a), cy + R * math.sin(a)), (cx + R * math.cos(b), cy + R * math.sin(b))], pt(cols[1]))
def dots(c, t, col, a=60, y0=0):
    p = pt(col, a)      # retícula de impressão, subindo devagar
    for j in range(12):
        r = 3 + 1.9 * j; y = H - 40 * (11 - j) - (t * 10) % 40 + 20
        for i in range(50): c.drawCircle(i * 40 + (20 if j % 2 else 0), y, max(1, r), p)
# ---------- LOROTA ----------
def limb(c, pts, w, col):
    q = skia.Path(); q.moveTo(*pts[0]); q.quadTo(*pts[1], *pts[2]); c.drawPath(q, pt(INK, 255, True, w + 10)); c.drawPath(q, pt(col, 255, True, w))
def robot(c, x, y, sc, t, mood="feliz", mouth=0., nose=0., look=(0, 0), arms="idle", lamp=None, tg=None, rot=0.):
    """origem = chão entre os pés. mood: feliz, pensa, festa, culpado, sapeca, tenso"""
    tg = t if tg is None else tg; beat = tg * BPM / 60; b = abs(math.sin(math.pi * beat)); bob = -b * 9
    sq = 1 + .02 * (1 - b); jump = 0
    if mood == "festa": jump = -abs(math.sin(t * 7)) * 46 * max(0, 1 - t / 2.2)
    shake = math.sin(t * 60) * 3 if mood == "tenso" else 0
    c.drawOval(skia.Rect.MakeXYWH(x - 130 * sc, y - 16 * sc, 260 * sc, 34 * sc), pt(INK, 90))
    with At(c, x + shake * sc, y + jump * sc, sc, rot + math.sin(math.pi * beat) * 1.6, sc * sq):
        for s in (-1, 1):     # pernas e botas
            limb(c, [(s * 46, -110), (s * 56, -60), (s * 52, -22)], 20, "#5A6B8C")
            q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(s * 58 - 46, -34, 92, 40), 20, 20); c.drawPath(q, pt(NO)); c.drawPath(q, pt(INK, 255, True, 7))
        with At(c, 0, bob, 1):
            # braços
            wv = math.sin(t * 9) * 22
            A = {"idle": [(-150, -120), (150, -120)], "alto": [(-190, -350 + wv), (190, -350 - wv)], "aponta": [(-150, -120), (205, -265 + wv * .3)],
                 "queixo": [(-150, -120), (70, -232)], "tchau": [(-150, -120), (185, -360 + wv)], "culpa": [(-78, -205), (78, -205)], "abre": [(-215, -230 + wv * .3), (215, -230 - wv * .3)]}[arms]
            front = arms in ("queixo", "culpa")
            def braco(i):
                s = -1 if i == 0 else 1; hx, hy = A[i]; el = (s * 165, -170) if arms in ("idle", "queixo", "culpa") else (s * 160, -190)
                limb(c, [(s * 82, -205), el, (hx, hy)], 20, "#5A6B8C"); c.drawCircle(hx, hy, 27, pt(CREAM)); c.drawCircle(hx, hy, 27, pt(INK, 255, True, 7))
            if not front: braco(0); braco(1)
            else: braco(0) if arms == "queixo" else None
            # corpo
            q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-92, -248, 184, 152), 44, 44); c.drawPath(q, pt(SKY)); c.save(); c.clipPath(q, True); c.drawRect(skia.Rect.MakeXYWH(52, -260, 60, 200), pt("#2B9CC9")); c.restore(); c.drawPath(q, pt(INK, 255, True, 8))
            c.drawCircle(0, -166, 43, pt(CREAM)); c.drawCircle(0, -166, 43, pt(INK, 255, True, 7))     # mostrador na barriga
            ang = {"festa": -55, "culpado": 55}.get(mood, math.sin(t * (13 if mood == "tenso" else 3.1)) * 42)
            c.drawArc(skia.Rect.MakeXYWH(-30, -194, 60, 60), 190, 75, False, pt(OK, 255, True, 9)); c.drawArc(skia.Rect.MakeXYWH(-30, -194, 60, 60), 275, 75, False, pt(NO, 255, True, 9))
            r = math.radians(ang - 90); c.drawLine(0, -160, 27 * math.cos(r), -160 + 27 * math.sin(r), pt(INK, 255, True, 7)); c.drawCircle(0, -160, 7, pt(INK))
            # cabeça: televisãozinha
            tilt = {"pensa": -6, "sapeca": 7, "culpado": -4}.get(mood, 0) + math.sin(beat * math.pi / 2) * 2
            with At(c, 0, -262, 1, tilt):
                lc = lamp or (SUN if math.sin(t * 6) > 0 else "#FFE79A")
                c.drawLine(0, -210, 0, -262, pt(INK, 255, True, 16)); c.drawLine(0, -210, 0, -262, pt("#5A6B8C", 255, True, 6))
                if lamp: c.drawCircle(0, -280, 44, pt(lamp, 90))
                c.drawCircle(0, -280, 24, pt(lc)); c.drawCircle(0, -280, 24, pt(INK, 255, True, 7)); c.drawCircle(-7, -287, 6, pt("#FFFFFF", 220))
                for s in (-1, 1): rr(c, s * 152 - 17, -142, 34, 74, 12, SUN, ow=7)
                q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-146, -214, 292, 210), 62, 62); c.drawPath(q, pt(SKY)); c.save(); c.clipPath(q, True); c.drawRect(skia.Rect.MakeXYWH(-160, -34, 320, 50), pt("#2B9CC9")); c.drawOval(skia.Rect.MakeXYWH(-120, -212, 150, 34), pt("#FFFFFF", 110)); c.restore(); c.drawPath(q, pt(INK, 255, True, 9))
                rr(c, -118, -184, 236, 148, 42, "#1D2B4F", ow=7)
                bl = (t * .37) % 1 > .965 and mood not in ("festa",)
                for s in (-1, 1):
                    ex, ey = s * 58, -124
                    if mood == "festa": c.drawArc(skia.Rect.MakeXYWH(ex - 27, ey - 20, 54, 50), 200, 140, False, pt(CREAM, 255, True, 13))
                    elif bl: c.drawLine(ex - 24, ey, ex + 24, ey, pt(CREAM, 255, True, 10))
                    else:
                        hh = {"tenso": 74, "culpado": 60}.get(mood, 66); c.drawOval(skia.Rect.MakeXYWH(ex - 29, ey - hh / 2, 58, hh), pt(CREAM))
                        px, py = ex + cl(look[0], -1, 1) * 13, ey + cl(look[1], -1, 1) * 14; pr = 11 if mood == "tenso" else 15
                        c.drawCircle(px, py, pr, pt(INK)); c.drawCircle(px - 5, py - 5, 5, pt("#FFFFFF"))
                        if mood == "sapeca" and s == 1: c.drawRect(skia.Rect.MakeXYWH(ex - 32, ey - 36, 64, 30), pt("#1D2B4F"))
                        if mood in ("culpado", "pensa"): c.drawLine(ex - 26, ey - 42 + (-s * 9 if mood == "culpado" else s * 6), ex + 26, ey - 42 + (s * 9 if mood == "culpado" else -s * 6), pt(CREAM, 255, True, 9))
                for s in (-1, 1): c.drawCircle(s * 92, -84, 13, pt("#FF7A8A", 200))
                mo = cl(mouth); mw = 34 + 10 * (1 - mo)
                if mo > .12: rrh = 8 + 34 * mo; rr(c, -mw / 2 - 6, -66 - 4, mw + 12, rrh, min(16, rrh / 2), "#FF5A5F", ow=5, oc=CREAM)
                elif mood == "culpado": c.drawArc(skia.Rect.MakeXYWH(-26, -62, 52, 30), 200, 140, False, pt(CREAM, 255, True, 8))
                else: c.drawArc(skia.Rect.MakeXYWH(-28, -82, 56, 34), 20, 140, False, pt(CREAM, 255, True, 8))
                # nariz: antena telescópica
                L = nose; seg = 4; x0, y0 = 0, -88
                with At(c, x0, y0, 1, -tilt * .9 - 3 + math.sin(t * 24) * min(4, nose / 120)):
                    for i in range(seg if L > 12 else 0):
                        a, b2 = L * i / seg, L * (i + 1) / seg; th = 26 - i * 4
                        rr(c, a, -th / 2, b2 - a + 3, th, 5, "#FFB03A" if i % 2 == 0 else "#FF9320", ow=6)
                    c.drawCircle(L, 0, 20, pt(NO)); c.drawCircle(L, 0, 20, pt(INK, 255, True, 7)); c.drawCircle(L - 6, -7, 5.5, pt("#FFFFFF", 200))
            if front: braco(1); (braco(0) if arms == "culpa" else None)
            if mood == "tenso":
                for i in range(3): u = (t * 1.3 + i / 3) % 1; c.drawCircle(150 + 26 * u * (i - .5), -430 + 120 * u * u - 30 * u, 9 * (1 - u) + 2, pt("#BDEBFF", 235))

CONF = [(random.Random(i).random(), random.Random(i + 999).random(), random.Random(i + 77).random()) for i in range(130)]
def confete(c, t, a=1.):
    for i, (r1, r2, r3) in enumerate(CONF):
        side = -1 if i % 2 else 1; x0 = W / 2 - side * (W / 2 + 20); vx = side * (420 + 1250 * r1); vy = -(900 + 950 * r2); k = 1 - math.exp(-1.5 * t)
        x = x0 + vx * k / 1.1; y = H * .8 + vy * k / 1.2 + 460 * t * t
        if y > H + 30: continue
        with At(c, x, y, 1, r3 * 360 + t * 420 * (r1 - .5), abs(math.cos(t * 9 * r2 + r3 * 6)) + .08): c.drawRect(skia.Rect.MakeXYWH(-12, -9, 24, 18), pt([OK, SUN, NO, SKY, "#E83E8C", CREAM][i % 6]))

class Boca:
    """abre a boca do mascote pelo volume da narração"""
    def __init__(s, wav):
        w = wave.open(wav); sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; n = sr // 30
        e = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, max(1, len(a) - n), n)]); s.e = e / (np.percentile(e[e > .02], 85) + 1e-6)
    def __call__(s, t):
        i = int(t * 30)
        return 0. if i < 0 or i >= len(s.e) or s.e[i] < .13 else cl(s.e[i] * .85) * (.75 + .25 * math.sin(t * 38))
def titulo(c, s, x, y, sz, col=CREAM, t=9., rot=0., ow=None, onda=True, mw=980):
    """letras gigantes que saltam uma a uma"""
    sz = fitsz(s, "b", sz, mw); xx = x - tw(s, "b", sz) / 2; ow = ow or sz * .075
    with At(c, x, y, 1, rot):
        c.translate(-x, -y); its = []
        for j, ch in enumerate(s):
            w = tw(ch, "b", sz); a = bk((t - .025 * j) / .24, 2.6)
            if a > .02 and ch != " ": its.append((ch, xx + w / 2, y + (sz * .035 * math.sin(t * 7 + j * .8) if onda else 0), a))
            xx += w
        for fase in (0, 1, 2):
            for ch, px, py, a in its:
                with At(c, px, py + (sz * .06 if fase == 0 else 0), a): text(c, ch, 0, 0, "b", sz, INK if fase < 2 else col, out=INK if fase < 2 else None, ow=ow)
def render(fn, dur, out, part=None):
    """fn(c, t). part=(i, n) divide o filme pra renderizar em paralelo"""
    N = round(dur * FPS); a, b = (0, N) if part is None else (N * part[0] // part[1], N * (part[0] + 1) // part[1])
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    S = skia.Surface(W, H)
    for i in range(a, b): fn(S.getCanvas(), i / FPS); p.stdin.write(S.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); p.wait()
def folha(fn, ts, out, w=270, cols=8):
    from PIL import Image
    S = skia.Surface(W, H); h = w * H // W; R = -(-len(ts) // cols); im = Image.new("RGB", (w * min(cols, len(ts)), h * R))
    for i, t in enumerate(ts): fn(S.getCanvas(), t); im.paste(Image.fromarray(S.toarray(colorType=skia.kRGBA_8888_ColorType)).convert("RGB").resize((w, h), Image.LANCZOS), ((i % cols) * w, (i // cols) * h))
    im.save(out)
def olho(c, x, y, r, look, modo, t):
    if modo == "zonzo":
        c.drawCircle(x, y, r, pt("#FFFFFF")); c.drawCircle(x, y, r, pt(INK, 255, True, r * .22)); q = skia.Path(); q.moveTo(x, y)
        for i in range(1, 40): a = i * .42 + t * 14; q.lineTo(x + r * .8 * i / 40 * math.cos(a), y + r * .8 * i / 40 * math.sin(a))
        c.drawPath(q, pt(INK, 255, True, r * .17)); return
    if modo == "feliz": c.drawArc(skia.Rect.MakeXYWH(x - r, y - r * .6, 2 * r, 2 * r), 200, 140, False, pt(INK, 255, True, r * .38)); return
    if (t * .43 + x * .0001) % 1 > .96: c.drawLine(x - r, y, x + r, y, pt(INK, 255, True, r * .3)); return
    c.drawCircle(x, y, r, pt("#FFFFFF")); c.drawCircle(x, y, r, pt(INK, 255, True, r * .22)); px, py = x + look[0] * r * .4, y + look[1] * r * .4; c.drawCircle(px, py, r * .5, pt(INK)); c.drawCircle(px - r * .16, py - r * .18, r * .17, pt("#FFFFFF"))
def balao(c, ws, vd, t, x=392, y=1262, w=610, h=196, quando=0):
    """a fala do Lorota aparece no balão, palavra por palavra, em blocos curtos"""
    bl = []; cur = []
    for a in ws:
        cur.append(a)
        if a[0][-1] in ".!?:" or len(" ".join(z[0] for z in cur)) > 21 or (a[0][-1] == "," and len(cur) > 2): bl.append(cur); cur = []
    if cur: bl.append(cur)
    for i in range(len(bl) - 1, 0, -1):          # palavra órfã volta pro bloco anterior
        if len(bl[i]) == 1 and bl[i - 1][-1][0][-1] not in ".!?:": bl[i - 1] = bl[i - 1] + bl.pop(i)
    at = [b for b in bl if b[0][1] - .05 <= t]
    if not at: return
    b = at[-1]; t0 = b[0][1] - .05
    if t > vd + .5: return
    e = .86 + .14 * bk((t - t0) / .2, 3); ls = []; sz = 70; txt = [z[0] for z in b]
    n = len(txt); best = min(range(1, n + 1), key=lambda i: max(tw(" ".join(txt[:i]), "t", sz), tw(" ".join(txt[i:]), "t", sz) if i < n else 0)); tt = " ".join(txt)
    ls = [b] if tw(tt, "t", sz) < w - 70 else [b[:best], b[best:]]; sz = min(sz, sz * (w - 60) / max(tw(" ".join(z[0] for z in l), "t", sz) for l in ls))
    with At(c, x + 20, y + h, e):
        c.translate(-x - 20, -y - h); q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), 44, 44); r = skia.Path(); r.moveTo(x + 40, y + h - 50); r.lineTo(x - 46, y + h + 34); r.lineTo(x + 120, y + h - 8); r.close(); q = skia.Op(q, r, skia.kUnion_PathOp)
        c.save(); c.translate(5, 12); c.drawPath(q, pt(INK)); c.restore(); c.drawPath(q, pt(CREAM)); c.drawPath(q, pt(INK, 255, True, 9))
        for i, l in enumerate(ls):
            xx = x + w / 2 - tw(" ".join(z[0] for z in l), "t", sz) / 2; yy = y + h / 2 + (i - (len(ls) - 1) / 2) * sz * 1.12
            for p, a, z in l:
                ww = tw(p, "t", sz); on = a - .04 <= t < max(z, a + .16); 
                if t >= a - .05:
                    with At(c, xx + ww / 2, yy, .7 + .3 * bk((t - a + .05) / .14, 3)): text(c, p, 0, 0, "t", sz, "#D9481C" if on else INK)
                xx += ww + tw(" ", "t", sz)

def liso(ps, fecha=True):
    """curva suave (Catmull-Rom) passando pelos pontos: base dos bichos desenhados"""
    n = len(ps); q = skia.Path(); q.moveTo(*ps[0])
    for i in range(n if fecha else n - 1):
        g = lambda j: ps[j % n] if fecha else ps[max(0, min(n - 1, j))]
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2); q.cubicTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if fecha: q.close()
    return q
def corpo(c, q, col, ow=10, sombra=True, luz=None, dentro=None):
    """forma com contorno grosso, sombra interna e detalhe recortado dentro (dentro(c))"""
    c.drawPath(q, pt(INK, 255, True, ow * 2)); c.drawPath(q, pt(col)); c.save(); c.clipPath(q, True)
    if dentro: dentro(c)
    if sombra: c.saveLayer(None, skia.Paint(Alpha=46)); c.drawPath(q, pt(INK)); c.translate(-6, -26); c.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut)); c.restore()
    c.restore()
