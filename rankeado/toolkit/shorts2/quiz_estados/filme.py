import sys, json, math, random
sys.path.insert(0, ".."); from lor import *
from scipy.ndimage import distance_transform_edt
from PIL import Image, ImageDraw
from roteiro import S, T
TM = json.load(open("tempo.json")); INI, VD, DUR = TM["ini"], TM["vd"], TM["dur"]; WD = json.load(open("words.json")); IDS = [s[0] for s in S]; FIM = {k: (INI[IDS[i + 1]] if i + 1 < len(IDS) else DUR) for i, k in enumerate(IDS)}
BOCA = {k: Boca(f"v/{k}.wav") for k in IDS}
# ---------- mapa ----------
G = json.load(open("br.geojson")); ST = {}
KX = math.cos(math.radians(14)); MS = 20.2; MX, MY = 540 + 54.6 * KX * MS, 852 - 14.6 * MS   # projeção -> tela
def proj(lon, lat): return MX + lon * KX * MS, MY - lat * MS
for f in G["features"]:
    g = f["geometry"]; ps = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    r = max((q[0] for q in ps), key=len); st = max(1, len(r) // 420); r = r[::st]; ST[f["properties"]["sigla"]] = [proj(*q[:2]) for q in r]
class Est:
    """um estado: forma centrada na origem, com o rosto no ponto mais 'gordo'"""
    def __init__(s, sg):
        p = ST[sg]; xs = [a for a, _ in p]; ys = [b for _, b in p]; s.cx, s.cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2; s.w, s.h = max(xs) - min(xs), max(ys) - min(ys)
        s.k = 700 / max(s.w, s.h); s.q = [((a - s.cx) * s.k, (b - s.cy) * s.k) for a, b in p]; s.W, s.H = s.w * s.k, s.h * s.k
        im = Image.new("L", (760, 760)); ImageDraw.Draw(im).polygon([(a + 380, b + 380) for a, b in s.q], fill=255); m = np.array(im) > 0; d = distance_transform_edt(m); i = np.unravel_index(d.argmax(), d.shape); s.fx, s.fy, s.fr = i[1] - 380, i[0] - 380, d.max()
        q = skia.Path(); q.moveTo(*s.q[0]); [q.lineTo(*z) for z in s.q[1:]]; q.close(); s.path = q
        s.pes = []      # onde nascem as pernas: borda de baixo perto do rosto
        for o in (-.5, .5):
            c = int(np.clip(s.fx + o * s.fr * 1.1 + 380, 0, 759)); col = np.where(m[:, c])[0]; s.pes.append((c - 380, (col.max() if len(col) else i[0]) - 380 - 14))
        s.maos = []
        for sg_ in (-1, 1):
            row = np.where(m[int(np.clip(s.fy + 30 + 380, 0, 759))])[0]; s.maos.append(((row.min() + 14 if sg_ < 0 else row.max() - 14) - 380, s.fy + 30))
E_ = {k: Est(k) for k in ("SP", "BA", "RS", "MG", "AL", "SE", "PB", "AM", "PA", "MT", "GO", "PR")}
CORE = {"SP": "#F0413A", "BA": "#FFC629", "RS": "#14B866", "MG": "#46BEE8", "AL": "#FF8A3D", "SE": "#E83E8C", "PB": "#9A5BE0", "AM": "#14B866", "PA": "#FF8A3D", "MT": "#9A5BE0", "GO": "#F0413A", "PR": "#E83E8C"}
MIST = ("AM", "PA", "MT", "GO", "PR")   # os mascarados da abertura (não são as respostas)
def olho(c, x, y, r, look, modo, t):
    if modo == "zonzo":
        c.drawCircle(x, y, r, pt("#FFFFFF")); c.drawCircle(x, y, r, pt(INK, 255, True, r * .22)); q = skia.Path(); q.moveTo(x, y)
        for i in range(1, 40): a = i * .42 + t * 14; q.lineTo(x + r * .8 * i / 40 * math.cos(a), y + r * .8 * i / 40 * math.sin(a))
        c.drawPath(q, pt(INK, 255, True, r * .17)); return
    if modo == "feliz": c.drawArc(skia.Rect.MakeXYWH(x - r, y - r * .6, 2 * r, 2 * r), 200, 140, False, pt(INK, 255, True, r * .38)); return
    if (t * .43 + x * .0001) % 1 > .96: c.drawLine(x - r, y, x + r, y, pt(INK, 255, True, r * .3)); return
    c.drawCircle(x, y, r, pt("#FFFFFF")); c.drawCircle(x, y, r, pt(INK, 255, True, r * .22)); px, py = x + look[0] * r * .4, y + look[1] * r * .4; c.drawCircle(px, py, r * .5, pt(INK)); c.drawCircle(px - r * .16, py - r * .18, r * .17, pt("#FFFFFF"))
def pers(c, sg, x, y, sc, t, rot=0., modo="normal", look=(0, 0), membros=1., extra=None, sx=1., so_olhos=False, braco="solto", contorno=11):
    e = E_[sg]; col = CORE[sg]; b = math.sin(t * 5.1)
    with At(c, x, y, sc * sx * (1 + .018 * b), rot, sc * (1 - .018 * b)):
        if not so_olhos:
            if membros > .02:
                for i, (px, py) in enumerate(e.pes):
                    sd = -1 if i == 0 else 1; L = 128 * membros; ky = 12 * math.sin(t * 5.1 + i * math.pi) if modo != "preso" else 0
                    limb(c, [(px, py), (px + sd * 16, py + L * .5), (px + sd * 10, py + L + ky)], 24, "#5A6B8C")
                    q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(px + sd * 22 - 48, py + L - 16 + ky, 96, 44), 22, 22); c.drawPath(q, pt("#FFFFFF")); c.drawPath(q, pt(INK, 255, True, 9))
                for i, (px, py) in enumerate(e.maos):
                    sd = -1 if i == 0 else 1; L = 105 * membros; w = math.sin(t * 8 + i * 2) * 26
                    hx, hy = {"solto": (px + sd * L * .8, py + L * .75 + w * .4), "alto": (px + sd * L * .8, py - L * 1.25 + w), "aponta": (px + sd * L, py - (L * .9 if sd > 0 else -L * .6) + w * .5)}[braco]
                    limb(c, [(px, py), (px + sd * L * .9, py + 6), (hx, hy)], 24, "#5A6B8C"); c.drawCircle(hx, hy, 29, pt(CREAM)); c.drawCircle(hx, hy, 29, pt(INK, 255, True, 9))
            c.save(); c.translate(9, 17); c.drawPath(e.path, pt(INK)); c.drawPath(e.path, pt(INK, 255, True, contorno * 2)); c.restore()
            c.drawPath(e.path, pt(INK, 255, True, contorno * 2)); c.drawPath(e.path, pt(col)); c.save(); c.clipPath(e.path, True)
            c.save(); c.translate(-16, -20); c.drawPath(e.path, pt("#FFFFFF", 70)); c.restore(); c.save(); c.translate(-2, -6); c.drawPath(e.path, pt(col)); c.restore()
            p = pt("#FFFFFF", 34)
            for i in range(-12, 13):
                for j in range(-12, 13): c.drawCircle(i * 44 + (22 if j % 2 else 0), j * 38, 7, p)
            c.restore()
        R = e.fr * .27; fx, fy = e.fx, e.fy - e.fr * .12
        for sd in (-1, 1): olho(c, fx + sd * R * 1.18, fy, R, look, modo if modo in ("zonzo", "feliz") else "n", t)
        if not so_olhos:
            my = fy + R * 1.45
            if modo == "feliz":
                q = skia.Path(); q.addArc(skia.Rect.MakeXYWH(fx - R * .9, my - R * .7, R * 1.8, R * 1.7), 0, 180); q.close(); c.drawPath(q, pt("#8E1B2E")); c.save(); c.clipPath(q, True); c.drawCircle(fx, my + R * .95, R * .6, pt("#FF7A8A")); c.restore(); c.drawPath(q, pt(INK, 255, True, R * .2))
            elif modo == "zonzo":
                q = skia.Path(); q.moveTo(fx - R * .8, my + R * .2); [q.lineTo(fx - R * .8 + i * R * .16, my + R * .2 + math.sin(i * 1.6 + t * 9) * R * .2) for i in range(1, 11)]; c.drawPath(q, pt(INK, 255, True, R * .2))
            elif modo == "susto": c.drawOval(skia.Rect.MakeXYWH(fx - R * .4, my - R * .1, R * .8, R * 1.0), pt("#8E1B2E")); c.drawOval(skia.Rect.MakeXYWH(fx - R * .4, my - R * .1, R * .8, R * 1.0), pt(INK, 255, True, R * .18))
            else: c.drawArc(skia.Rect.MakeXYWH(fx - R * .6, my - R * .5, R * 1.2, R * .9), 20, 140, False, pt(INK, 255, True, R * .22))
            for sd in (-1, 1): c.drawCircle(fx + sd * R * 2.15, my - R * .1, R * .34, pt("#FF5A7A", 150))
            if extra == "disfarce":
                for sd in (-1, 1): rr(c, fx + sd * R * 1.18 - R * 1.1, fy - R * .75, R * 2.2, R * 1.45, R * .5, "#1D2B4F", ow=9); c.drawLine(fx + sd * R * 1.18 - R * .5, fy - R * .35, fx + sd * R * 1.18 - R * .1, fy - R * .35, pt("#FFFFFF", 200, True, 10))
                c.drawLine(fx - R * .3, fy - R * .3, fx + R * .3, fy - R * .3, pt(INK, 255, True, 16))
                q = skia.Path(); q.moveTo(fx, my - R * .55); q.cubicTo(fx + R, my - R * 1.1, fx + R * 1.3, my, fx + R * 2, my - R * .7); q.cubicTo(fx + R * 1.7, my + R * .8, fx + R * .5, my + R * .5, fx, my - R * .05); q.cubicTo(fx - R * .5, my + R * .5, fx - R * 1.7, my + R * .8, fx - R * 2, my - R * .7); q.cubicTo(fx - R * 1.3, my, fx - R, my - R * 1.1, fx, my - R * .55)
                with At(c, 0, 0, 1, math.sin(t * 6) * 1.2): c.drawPath(q, pt("#5B2B14")); c.drawPath(q, pt(INK, 255, True, 8))
# ---------- cenário e interface ----------
CEN = {"ini": ("#FFBE1A", "#FFCD4A"), "q1": ("#FF8A3D", "#FF9D59"), "q2": ("#0E9F92", "#22B3A5"), "q3": ("#7D2F92", "#9140A6"), "q4": ("#FFBE1A", "#FFCD4A"), "q5": ("#2F6BFF", "#4C80FF"), "fim": ("#E8483F", "#F25F55")}
def chao(c, y, col="#21123B"):
    c.drawOval(skia.Rect.MakeXYWH(150, y - 34, 780, 74), pt(col, 60))
def pinos(c, n, t, ok):
    for j in range(5):
        x = 540 + (j - 2) * 104; at = j == n; k = 1 + (.13 * abs(math.sin(t * 4)) if at else 0)
        with At(c, x, 176, k, -5 if j % 2 else 5):
            c.drawCircle(3, 7, 39, pt(INK)); c.drawCircle(0, 0, 38, pt(OK if j < ok else (SUN if at else CREAM))); c.drawCircle(0, 0, 38, pt(INK, 255, True, 8))
            if j < ok: q = skia.Path(); q.moveTo(-16, 1); q.lineTo(-4, 14); q.lineTo(18, -13); c.drawPath(q, pt("#FFFFFF", 255, True, 11))
            else: text(c, str(j + 1), 0, 0, "b", 42, INK)
def balao(c, k, t, x=392, y=1262, w=610, h=196, quando=0):
    """a fala do Lorota aparece no balão, palavra por palavra, em blocos curtos"""
    ws = WD[k]; bl = []; cur = []
    for a in ws:
        cur.append(a)
        if a[0][-1] in ".!?:" or len(" ".join(z[0] for z in cur)) > 21 or (a[0][-1] == "," and len(cur) > 2): bl.append(cur); cur = []
    if cur: bl.append(cur)
    for i in range(len(bl) - 1, 0, -1):          # palavra órfã volta pro bloco anterior
        if len(bl[i]) == 1 and bl[i - 1][-1][0][-1] not in ".!?:": bl[i - 1] = bl[i - 1] + bl.pop(i)
    at = [b for b in bl if b[0][1] - .05 <= t]
    if not at: return
    b = at[-1]; t0 = b[0][1] - .05
    if t > VD[k] + .5: return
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
def pavio(c, r, tot):
    """o tempo é um pavio que queima até a bomba"""
    u = cl(1 - r / tot); X0, X1, Y = 512, 985, 1530; fy = lambda x: Y + 13 * math.sin(x * .021); xe = X0 + (X1 - X0) * u; n = max(1, math.ceil(tot - r - 1e-6)); e = bk(r / .25)
    q = skia.Path(); q.moveTo(X0 - 40, Y); [q.lineTo(x, fy(x)) for x in range(X0, int(xe) + 1, 8)]; c.drawPath(q, pt(INK, 255, True, 26)); c.drawPath(q, pt("#E9C08A", 255, True, 12))
    rg = random.Random(int(r * 30))
    if u > 0:
        for i in range(11): a = rg.uniform(0, 6.28); L = rg.uniform(20, 62); c.drawLine(xe + 9 * math.cos(a), fy(xe) + 9 * math.sin(a), xe + L * math.cos(a), fy(xe) + L * math.sin(a), pt(rg.choice(["#FFFFFF", SUN, "#FF6B2B"]), 255, True, 7))
        c.drawCircle(xe, fy(xe), 19, pt("#FFFFFF"))
    k = e * (1 + .13 * (1 - ez((r % 1) / .35)) + (.05 * math.sin(r * 40) if n == 1 else 0))
    with At(c, 452, Y + 4, k, math.sin(r * 22) * (5 if n == 1 else 1.5)): c.drawCircle(4, 9, 72, pt(INK)); c.drawCircle(0, 0, 70, pt(NO if n == 1 else "#2C2350")); c.drawCircle(0, 0, 70, pt(INK, 255, True, 9)); c.drawCircle(-26, -28, 12, pt("#FFFFFF", 170)); text(c, str(n), 0, 0, "b", 88, "#FFFFFF")
def faixa_t(c, u, cols, entra):
    for i in range(6):
        v = io(cl(u * 1.7 - i * .13)); y0 = i * H / 6; w = W + 300; x = -w - 100 + v * (w + 0) if entra else -100 + v * (w + 160)
        poly(c, [(x, y0), (x + w, y0), (x + w - 60, y0 + H / 6 + 1), (x - 60, y0 + H / 6 + 1)], pt([cols[0], cols[1], CREAM, INK, cols[1], cols[0]][i]))
# ---------- mapa com encaixe ----------
NOVO = {"r1": ["SP"], "r2": ["BA"], "r3": ["RS"], "r4": ["MG"], "r5": ["AL", "SE"]}; NOME = {"r1": "SÃO PAULO", "r2": "BAHIA", "r3": "RIO GRANDE DO SUL", "r4": "MINAS GERAIS", "r5": "SERGIPE"}
MP = {}
for sg, p in ST.items(): q = skia.Path(); q.moveTo(*p[0]); [q.lineTo(*z) for z in p[1:]]; q.close(); MP[sg] = q
def mapa(c, t, feitos, vaga):
    c.drawColor(C("#2AA7D6")); 
    for j in range(17):
        y = j * 120 + (t * 26) % 120 - 60; q = skia.Path(); q.moveTo(-20, y); [q.lineTo(x, y + 9 * math.sin(x * .03 + t * 2 + j)) for x in range(-20, 1110, 18)]; c.drawPath(q, pt("#FFFFFF", 40, True, 8))
    c.save(); c.translate(6, 22)
    for q in MP.values(): c.drawPath(q, pt(INK)); c.drawPath(q, pt(INK, 255, True, 22))
    c.restore()
    for q in MP.values(): c.drawPath(q, pt(INK, 255, True, 22))
    for sg, q in MP.items(): c.drawPath(q, pt(CORE[sg] if sg in feitos else "#FFF1D0")); c.drawPath(q, pt(INK if sg in feitos else "#CDB98E", 255, True, 5))
    for sg in vaga: c.drawPath(MP[sg], pt("#3A2A66")); c.drawPath(MP[sg], pt(SUN, 255, True, 6 + 4 * abs(math.sin(t * 9))))
POS = (540, 740)
def alvo(sg): e = E_[sg]; return e.cx, e.cy, 1 / e.k
def onda(c, x, y, u, col="#FFFFFF"):
    if 0 < u < 1: c.drawCircle(x, y, 60 + 420 * ez(u), pt(col, 255 * (1 - u), True, 30 * (1 - u) + 2))
# ---------- cenas ----------
def pergunta(c, k, t, g):
    n = int(k[1]) - 1; cols = CEN[k]; r = t - VD[k] - .05; tot = FIM[k] - INI[k] - VD[k] - .05; think = r >= 0
    rays(c, t * 2.2, cols, 540, 760); dots(c, t, INK, 26); sem = 1 if think and r > tot - 1 else 0
    if k == "q1":
        e = bk((t + .22) / .5, 1.5); z = 1.22 - .22 * io((t - .35) / .5); chao(c, 1190); pers(c, "SP", 540, 800 + (1 - e) * 300, 1.12 * z * (.55 + .45 * e), g, 4 * math.sin(g * 2.4), "normal", (math.sin(g * 2), -.1 + .5 * math.cos(g * 1.3)), braco="aponta" if t < 1.6 else "solto"); titulo(c, "QUE ESTADO", 540, 296, 118, CREAM, t + 2, -3); titulo(c, "É ESSE?", 540, 418, 118, SUN, t + 2, -3)
    elif k == "q2":
        a = 40 * t + 330 * max(0, t - .5) ** 1.02; titulo(c, "RODANDO!", 540, 305, 140, CREAM, t, 3)
        for i in range(3): c.drawArc(skia.Rect.MakeXYWH(540 - 375 - i * 30, 795 - 375 - i * 30, 750 + i * 60, 750 + i * 60), a * 1.0 + i * 120, 70, False, pt(CREAM, 190 - 40 * i, True, 16 - 3 * i))
        pers(c, "BA", 540, 795, .86 * bk(t / .4), g, a % 360, "zonzo", membros=1)
    elif k == "q3":
        sw = 9 * math.sin(g * 2.3) * (1 if t > .5 else 1.6); d = -900 * (1 - bk(t / .6, 1.2)); pass
        c.save(); c.translate(540, d); c.rotate(sw); e = E_["RS"]; sc = .98; cy = 830
        for px, py in e.pes: c.drawLine(-px * sc, -300, -px * sc, cy - (py + 110) * sc, pt(INK, 255, True, 30)); c.drawLine(-px * sc, -300, -px * sc, cy - (py + 110) * sc, pt("#E9C08A", 255, True, 14))
        pers(c, "RS", 0, cy, sc, g, 180, "susto", (0, .7), braco="alto"); c.restore(); titulo(c, "PONTA-CABEÇA!", 540, 305, 116, SUN, t - .15, -3)
    elif k == "q4":
        ta = 1.0; pers(c, "MG", 540, 810, 1.04, g, 0, "normal", (0, 0)); x = 540 + 330 * math.sin((t - ta) * 1.75); y = 800 + 225 * math.sin((t - ta) * 2.5 + .6); R = 172
        if t > ta - .35 and int(t * 22) % 2 == 0 or t > ta:
            hx, hy = 330, 1330; c.saveLayer(); c.drawColor(C("#120A24", 252)); p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut, Color=skia.ColorWHITE); c.drawCircle(x, y, R, p); an = math.atan2(y - hy, x - hx); nx, ny = -math.sin(an), math.cos(an); q = skia.Path(); [q.moveTo(hx + nx * 16, hy + ny * 16) if i == 0 else q.lineTo(*z) for i, z in enumerate([(0, 0), (x + nx * R, y + ny * R), (x - nx * R, y - ny * R), (hx - nx * 16, hy - ny * 16)])]; c.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut, Color=skia.Color(255, 255, 255, 46))); c.restore()
            c.drawCircle(x, y, R, pt(SUN, 255, True, 9)); dx, dy = cl((x - 540) / 300, -1, 1), cl((y - 800) / 250, -1, 1); pers(c, "MG", 540, 810, 1.04, g, 0, "normal", (dx, dy), so_olhos=True)
            with At(c, hx, hy, 1, math.degrees(an)): rr(c, -96, -23, 80, 46, 12, NO, ow=8); poly(c, [(-20, -25), (20, -42), (20, 42), (-20, 25)], pt("#5A6B8C")); poly(c, [(-20, -25), (20, -42), (20, 42), (-20, 25)], pt(INK, 255, True, 8))
        titulo(c, "SÓ NA LANTERNA!", 540, 305, 122, CREAM, t - ta, 0) if t > ta else None
    elif k == "q5":
        wA = next(w[1] for w in WD[k] if w[0].startswith("Alagoas")); chao(c, 1120); titulo(c, "QUAL É", 540, 290, 100, CREAM, t - .2, -2); titulo(c, "SERGIPE?", 540, 405, 142, SUN, t - .35, -2)
        for i, (sg, L) in enumerate((("AL", "A"), ("SE", "B"))):
            x = 285 + 510 * i; e = bk((t - .1 - .18 * i) / .45, 1.4); push = 14 * math.sin(g * 5); pers(c, sg, x + push + (-1 if i == 0 else 1) * 700 * (1 - e), 790, .62, g + i, 5 * math.sin(g * 3 + i * 3), "normal", (.9 if i == 0 else -.9, 0), braco="solto")
            tb = next((w[1] for w in WD[k] if w[0].strip(",.?") == L and w[1] > 3), VD[k]) ; a = bk((t - tb + .05) / .3, 2.6)
            if a > .02:
                with At(c, x + (40 if i == 0 else 0), 1046, a * (1 + .05 * math.sin(g * 6 + i * 3)), 0): c.drawCircle(5, 11, 80, pt(INK)); c.drawCircle(0, 0, 78, pt([NO, OK][0] if i == 0 else "#14B866")); c.drawCircle(0, 0, 78, pt(INK, 255, True, 10)); text(c, L, 0, 0, "b", 104, "#FFFFFF")
    pinos(c, n, g, n); esc = k == "q4" and t > 1.0
    robot(c, 200, 1640, .98, t, "tenso" if sem else ("pensa" if think else "sapeca"), BOCA[k](t), 18 * think, (math.sin(g * 2.2) * .9, -.8), "queixo" if think and not esc else "aponta", tg=g)
    if think: pavio(c, r, tot)
    else: balao(c, k, t)
def resposta(c, k, t, g):
    n = int(k[1]) - 1; D = FIM[k] - INI[k]; novos = NOVO[k]; ant = [s for q in ("r1", "r2", "r3", "r4", "r5") if q < k for s in NOVO[q]]; q0 = "q" + k[1]; cols = CEN[q0]; T1 = .62; T2 = 1.12; nm = NOME[k]
    u = io((t - T1) / .32)
    def palco():
        rays(c, t * 7 + 3, cols, 540, 760, 22); dots(c, t, INK, 26); chao(c, 1165)
    if u < 1: palco()
    if u > 0:
        c.save(); q = skia.Path(); q.addCircle(540, 760, 1450 * u); c.clipPath(q, True); mapa(c, g, ant + (novos if t > T2 else []), novos if t <= T2 else [])
        nx, ny, _ = alvo(novos[-1])
        for sg in ant: ax, ay, as_ = alvo(sg); z = 1.6 if sg == "SE" else 1.; pers(c, sg, ax, ay, as_ * z, g + ax, 2 * math.sin(g * 4 + ax), "feliz" if t > T2 + .1 and t < T2 + .9 else "normal", (cl((nx - ax) / 80, -1, 1), cl((ny - ay) / 80, -1, 1)), membros=0, contorno=15)
        c.restore()
        if u < 1: c.drawCircle(540, 760, 1450 * u, pt(CREAM, 255, True, 34))
    v = io((t - T1 - .08) / (T2 - T1 - .08)); b = bk((t - T2) / .35, 3) if t > T2 else 0
    ini = {"r1": (540, 800, 1.12), "r2": (540, 795, .86), "r3": (540, 830, .98), "r4": (540, 810, 1.04)}
    for sg in novos:
        tx, ty, ts = alvo(sg); x0, y0, s0 = ini.get(k, (285 if sg == "AL" else 795, 790, .62)); rot = {"r2": 25 * math.sin(t * 9) * (1 - ez(t / .8)), "r3": 180 * (1 - bk(t / .38, 1.6))}.get(k, 0)
        x, y, sc = x0 + (tx - x0) * v, y0 + (ty - y0) * v - 260 * math.sin(math.pi * v), s0 * (ts / s0) ** v
        if t < T2: pul = -50 * abs(math.sin(t * 9)) * (1 - v); pers(c, sg, x, y + pul, sc * (1 + .12 * math.sin(math.pi * cl(t / .25))), g, rot, "feliz" if t > .12 or k != "r2" else "zonzo", membros=1 - v, braco="alto", contorno=11 / max(.35, 1 - .65 * v))
        else:                       # encaixou: o estado cresce no mapa e fica piscando pra câmera
            z = 1 + (.55 if E_[sg].w * E_[sg].h < 9000 else .22) * max(0, math.sin(min(1, (t - T2) / .5) * math.pi)); big = 2.1 if sg == "SE" else (0 if sg == "AL" else 1); 
            if sg == "SE": z = 1 + 3.6 * bk((t - T2 - .05) / .3, 1.6) - 3.0 * io((t - T2 - .55) / .35)
            if sg != "AL": onda(c, tx, ty, (t - T2) / .55, SUN); pers(c, sg, tx, ty, ts * z, g, 2.5 * math.sin(g * 5), "feliz", membros=0, contorno=11 * (.5 / (ts * z)) ** .6)
    if t < T1 + .5: confete(c, t)
    zz = nm.split(" ") if len(nm) > 12 else [nm]; zz = ["RIO GRANDE", "DO SUL"] if k == "r3" else (["MINAS", "GERAIS"] if k == "r4" else zz); sel = 1 if len(zz) == 1 else 2
    for i, l in enumerate(zz): titulo(c, l, 540, (318 if sel == 1 else 284 + i * 112), 160 if sel == 1 else 112, "#FFFFFF", t - .02 - .1 * i, -3)
    pinos(c, -1, g, n + 1); robot(c, 200, 1640, .98, t, "festa" if t < 1.6 else "feliz", BOCA[k](t), 0, (.7, -.7), "alto" if t < 1.1 else "aponta", OK, g); balao(c, k, t)
def final(c, k, t, g):
    cols = CEN["fim"]; rays(c, t * 2.2, cols, 540, 760); dots(c, t, INK, 26); chao(c, 1150); tc = next(w[1] for w in WD[k] if w[0].startswith("Comenta")); tq = next(w[1] for w in WD[k] if w[0].startswith("quantos")); tn = next(w[1] for w in WD[k] if w[0].startswith("Esse"))
    e = bk((t + .05) / .45, 1.6); sx = math.sin(t * 2) ; pers(c, "PB", 540 + 30 * sx, 760, 1.1 * e, g, 5 * sx, "normal", extra="disfarce" if t > tn - .1 else None, look=(sx, 0), braco="aponta" if t > tc else "solto")
    if t < tc: titulo(c, "E ESSE AQUI?", 540, 310, 140, CREAM, t, -3)
    else: titulo(c, "COMENTA AÍ!", 540, 310, 150, SUN, t - tc, -3)
    if t > tq:
        a = bk((t - tq) / .3, 2.4)
        with At(c, 660, 1150, a, -2 + 1.5 * math.sin(t * 5)): rr(c, -350, -66, 700, 132, 40, CREAM, ow=9, sh=13); text(c, "ACERTOU", -170, 0, "b", 50, INK); text(c, "DE 5?", 218, 0, "b", 50, INK)
        with At(c, 660 + 62, 1150, a * (1 + .12 * abs(math.sin(t * 6))), 8): c.drawCircle(0, 0, 50, pt(SUN)); c.drawCircle(0, 0, 50, pt(INK, 255, True, 8)); text(c, "?", 0, 0, "b", 66, INK)
    pinos(c, -1, g, 5); robot(c, 200, 1640, .98, t, "sapeca", BOCA[k](t), 0, (.6, -.6), "tchau" if t > tc else "aponta", tg=g); balao(c, k, t)
def abertura(c, k, t, g):
    """explica o jogo: o que é, quantas rodadas, quanto tempo"""
    ac = lambda w: next(x[1] for x in WD[k] if x[0].lower().startswith(w)); t5, tf, t3, tv = ac("cinco") - .12, ac("só") - .05, ac("três") - .1, ac("valendo") - .05
    cols = CEN["ini"]; mx = 1.0
    if t < t5:
        z = 1.05 + .05 * math.sin(g * 2.2); mapa(c, g, list(MIST), [])
        for sg in MIST: ax, ay, as_ = alvo(sg); pers(c, sg, ax, ay, as_ * (1 + .06 * abs(math.sin(g * 5 + ax))), g + ax, 3 * math.sin(g * 4 + ax), "normal", (math.sin(g * 1.8), .3), membros=0, contorno=15)
        titulo(c, "VOCÊ CONHECE", 540, 250, 118, CREAM, t + 2, -3); titulo(c, "O BRASIL?", 540, 375, 150, SUN, t + 2, -3)
    else:
        rays(c, t * 3, cols, 540, 760); dots(c, t, INK, 26); u5 = t - t5
        for i, sg in enumerate(MIST):      # saltam do mapa e viram silhueta misteriosa
            x1, y1 = [(200, 660), (540, 660), (880, 660), (370, 965), (710, 965)][i]; ax, ay, as_ = alvo(sg); v = io((u5 - .05 * i) / .42); x, y = ax + (x1 - ax) * v, ay + (y1 - ay) * v - 200 * math.sin(math.pi * v); e = E_[sg]; sc = as_ + (.40 - as_) * v; pu = 1 + .10 * abs(math.sin(g * 6 + i))
            cor = CORE[sg]; CORE[sg] = hexm(cor, "#3A2A66", v); pers(c, sg, x, y, sc, g + i, 5 * math.sin(g * 3 + i), "normal", (math.sin(g * 2 + i), 0), membros=v, braco="alto" if t > tv else "solto", contorno=16); CORE[sg] = cor
        if t < t3: titulo(c, "5 ESTADOS", 540, 290, 160, CREAM, u5, -3); (titulo(c, "SÓ PELO FORMATO", 540, 430, 92, NO, t - tf, -3) if t > tf else None)
        elif t < tv:
            titulo(c, "3 SEGUNDOS", 540, 290, 150, CREAM, t - t3, -3); titulo(c, "PRA CADA UM", 540, 425, 100, NO, t - t3 - .3, -3); a = bk((t - t3) / .35, 2.4)
            with At(c, 540, 830, a * (1 + .05 * math.sin(g * 16)), 4 * math.sin(g * 9)): bomba(c, "3", g)
        else: titulo(c, "VALENDO!", 540, 330, 190, NO, t - tv, -4); confete(c, t - tv)
    robot(c, 200, 1640, .98, t, "festa" if t > tv else ("sapeca" if t < t5 else "feliz"), BOCA[k](t), 0, (.7, -.6), "alto" if t > tv else ("tchau" if t < 1.2 else "aponta"), tg=g); balao(c, k, t)
def hexm(a, b, u): f = lambda h: [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return "#%02X%02X%02X" % tuple(int(x + (y - x) * u) for x, y in zip(f(a), f(b)))
def bomba(c, s, g):
    c.drawCircle(10, 24, 208, pt(INK)); q = skia.Path(); q.moveTo(90, -170); q.quadTo(150, -290, 250, -250); c.drawPath(q, pt(INK, 255, True, 44)); c.drawPath(q, pt("#E9C08A", 255, True, 22)); rg = random.Random(int(g * 30))
    for i in range(12): a = rg.uniform(0, 6.28); L = rg.uniform(30, 92); c.drawLine(250, -250, 250 + L * math.cos(a), -250 + L * math.sin(a), pt(rg.choice(["#FFFFFF", SUN, "#FF6B2B"]), 255, True, 11))
    c.drawCircle(0, 0, 204, pt("#2C2350")); c.drawCircle(0, 0, 204, pt(INK, 255, True, 16)); c.drawOval(skia.Rect.MakeXYWH(-130, -140, 80, 54), pt("#FFFFFF", 150)); text(c, s, 0, 0, "b", 250, "#FFFFFF")
def fn(c, g):
    k = [i for i in IDS if INI[i] <= g + 1e-6][-1]; t = g - INI[k]; (final if k == "fim" else abertura if k == "ini" else pergunta if k[0] == "q" else resposta)(c, k, t, g)
    if k[0] in "qf" and t < .3: faixa_t(c, t / .3, CEN[k], False)
    if k[0] == "r" or k == "ini":
        f = FIM[k] - g; nx = IDS[IDS.index(k) + 1]
        if f < .26: faixa_t(c, 1 - f / .26, CEN[nx], True)
    if k[0] == "r" and t < .1: c.drawColor(C("#FFFFFF", 200 * (1 - t / .1)))
if __name__ == "__main__":
    if sys.argv[1] == "folha": folha(fn, [float(x) for x in sys.argv[2].split(",")], sys.argv[3])
    else: i, n = int(sys.argv[1]), int(sys.argv[2]); render(fn, DUR, f"p{i}.mp4", (i, n))
