from base import *
from shapely.geometry import Polygon, LineString
R = json.load(open("d/cem.json")); N = {r["nome"]: r for r in R.values()}; G = json.load(open("geo.json"))
REG = dict(zip("RO AC AM RR PA AP TO MA PI CE RN PB PE AL SE BA MG ES RJ SP PR SC RS MS MT GO DF".split(), ["N"]*7 + ["NE"]*9 + ["SE"]*4 + ["S"]*3 + ["CO"]*4))
RC = {"N": "#18A558", "NE": "#FF7A1A", "CO": "#F2B705", "SE": "#2F7BFF", "S": "#E8477E"}; RN = {"N": "NORTE", "NE": "NORDESTE", "CO": "CENTRO-OESTE", "SE": "SUDESTE", "S": "SUL"}
def reg(n): return REG[N[n]["uf"]]
LEG = .24; RIG = {}
for n, g in G.items():
    P = Polygon(g["pts"]); fx, fy, fr = g["face"]; fr = min(fr, .46); fr = max(fr, .30)
    def chao(x):
        I = P.intersection(LineString([(x, -9), (x, 9)])); return I.bounds[3] if not I.is_empty else fy + fr * .8
    def lado(y):
        I = P.intersection(LineString([(-9, y), (9, y)])); gs = list(getattr(I, "geoms", [I])); b = next((s.bounds for s in gs if not s.is_empty and s.bounds[0] - .02 <= fx <= s.bounds[2] + .02), (fx - fr, 0, fx + fr, 0)); return b[0], b[2]
    ax = lado(fy + fr * .45); I = P.intersection(LineString([(fx, -9), (fx, 9)]))
    RIG[n] = dict(f=(fx, fy, fr), leg=[(fx - fr * .5, chao(fx - fr * .5)), (fx + fr * .5, chao(fx + fr * .5))], arm=(ax[0], ax[1], fy + fr * .45), top=(I.bounds[1] if not I.is_empty else fy - fr), b=g["b"], path=path(g["pts"]), k=min(1., 1.32 / (g["b"][2] - g["b"][0]), 1.2 / -g["b"][1]), mx=(g["b"][0] + g["b"][2]) / 2)
TAM = [64, 120, 220, 380, 620]; _cor = {}
def corpo(n, px, cinza):
    s = next((t for t in TAM if t >= px), TAM[-1]); k = (n, s, cinza)
    if k not in _cor:
        g = RIG[n]; x0, y0, x1, y1 = g["b"]; m = .09; w, h = int((x1 - x0 + 2*m) * s) + 2, int((y1 - y0 + 2*m) * s) + 2; su = skia.Surface(w, h); c = su.getCanvas(); c.clear(0)
        c.scale(s, s); c.translate(m - x0, m - y0); col = "#9AA3AF" if cinza else RC[reg(n)]
        c.drawPath(g["path"], pt("#FFFFFF", 255, True, .11)); c.drawPath(g["path"], pt("#FFFFFF"))
        c.save(); c.clipPath(g["path"], doAntiAlias=True); fx, fy, fr = g["f"]
        c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((fx - .15, fy - .2), 1.15, [C(mixc(col, "#FFFFFF", .30)), C(col), C(mixc(col, "#14213D", .30))], [0, .45, 1])))
        q = pt(mixc(col, "#14213D", .35), 60)   # retícula de impresso
        st = .062
        for i in range(int((x1 - x0) / st) + 2):
            for j in range(int((y1 - y0) / st) + 2):
                X, Y = x0 + i * st + (j % 2) * st / 2, y0 + j * st; d = math.hypot(X - fx, Y - fy); r = cl((d - fr * 1.1) * .035, 0, .02)
                if r > .003: c.drawCircle(X, Y, r, q)
        c.drawPath(g["path"], pt(mixc(col, "#14213D", .45), 120, True, .05)); c.restore()
        _cor[k] = (su.makeImageSnapshot().withDefaultMipmaps(), m - x0, m - y0, s)
    return _cor[k]
def membro(c, ps, col, w):
    p = skia.Path(); p.moveTo(*ps[0]); p.quadTo(*ps[1], *ps[2]); c.drawPath(p, pt("#FFFFFF", 255, True, w + .05)); c.drawPath(p, pt(col, 255, True, w))
def chapeu(c, n, x, y, r, t):
    """adereço dos 12 finalistas; (x,y)=topo do corpo acima do rosto, r=raio do rosto"""
    c.save(); c.translate(x, y + .03); s = r / .4; c.scale(s, s); wo = lambda p: c.drawPath(p, pt("#FFFFFF", 255, True, .05))
    def f(ps, col): p = path(ps); wo(p); c.drawPath(p, pt(col))
    if n == "Petrolina":   # chapéu de couro
        p = skia.Path(); p.moveTo(-.44, .03); p.quadTo(-.36, -.17, 0, -.2); p.quadTo(.36, -.17, .44, .03); p.quadTo(0, -.09, -.44, .03); p.close(); q = skia.Path(); q.addOval(skia.Rect.MakeXYWH(-.24, -.36, .48, .34)); wo(q); c.drawPath(q, pt("#8A4B1F")); wo(p); c.drawPath(p, pt("#A55C28")); c.drawPath(p, pt("#6B3713", 255, True, .015))
        for a in (-.22, 0, .22): c.drawCircle(a, -.12 + abs(a) * .12, .03, pt("#FFD98A"))
    elif n == "Tarauacá":  # coroa de abacaxi
        for a in (-44, 44, -24, 24, 0):
            c.save(); c.rotate(a); p = skia.Path(); p.moveTo(-.08, .04); p.quadTo(-.1, -.2, 0, -.44 + abs(a) * .002); p.quadTo(.1, -.2, .08, .04); p.close(); wo(p); c.drawPath(p, pt("#2E8B3A" if a % 44 else "#56B04A")); c.restore()
    elif n == "São Paulo":  # prédios
        for X, h, w in ((-.27, .22, .15), (.13, .27, .15), (-.1, .44, .2)):
            f([(X, .06), (X, -h), (X + w, -h), (X + w, .06)], "#3A4A6B")
            for i in range(2):
                for j in range(int(h / .09)): c.drawRect(skia.Rect.MakeXYWH(X + .03 + i * (w - .09), -h + .035 + j * .09, .035, .04), pt("#FFE08A"))
    elif n == "Brasília":  # faixa + óculos no topo = congresso
        f([(-.36, .05), (-.36, -.03), (.36, -.03), (.36, .05)], "#E9EDF2"); f([(-.06, -.02), (-.06, -.4), (-.01, -.4), (-.01, -.02)], "#FFFFFF"); f([(.02, -.02), (.02, -.4), (.07, -.4), (.07, -.02)], "#FFFFFF")
        p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(-.34, -.14, .24, .24), 180, 180); p.close(); wo(p); c.drawPath(p, pt("#DDE3EA")); p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(.11, -.25, .24, .24), 0, 180); p.close(); wo(p); c.drawPath(p, pt("#DDE3EA"))
        for X in (-.035, .045): c.drawRect(skia.Rect.MakeXYWH(X - .012, -.36, .024, .3), pt("#9FB0C4"))
    elif n == "Curitiba":  # araucária
        f([(-.03, .05), (-.03, -.25), (.03, -.25), (.03, .05)], "#6B4423")
        for k, w in ((-.2, .3), (-.3, .22), (-.38, .12)): p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(-w, k - .05, 2*w, .1)); wo(p); c.drawPath(p, pt("#1F7A45"))
    elif n == "Manaus":    # cúpula do teatro
        f([(-.26, .05), (-.26, -.08), (.26, -.08), (.26, .05)], "#F2C5B5"); p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(-.22, -.33, .44, .5), 180, 180); p.close(); wo(p); c.drawPath(p, pt("#1B8F4D"))
        for k, a in enumerate((-.14, -.05, .05, .14)): c.drawRect(skia.Rect.MakeXYWH(a - .02, -.25 + abs(a) * .5, .04, .15), pt(["#FFDF00", "#1B4DB1", "#FFDF00", "#1B4DB1"][k]))
        c.drawCircle(0, -.35, .03, pt("#FFDF00"))
    elif n == "Fortaleza": # jangada
        f([(-.3, -.02), (.3, -.02), (.22, .07), (-.22, .07)], "#8A4B1F"); p = skia.Path(); p.moveTo(-.05, -.04); p.lineTo(.03, -.45); p.quadTo(.34, -.2, .26, -.04); p.close(); wo(p); c.drawPath(p, pt("#FFFFFF")); p.close(); c.drawPath(p, pt("#E5383B", 255, True, .02))
    elif n == "Três Lagoas": # três gotas
        for X, y0 in ((-.2, 0), (.2, 0), (0, -.14)): p = skia.Path(); p.moveTo(X, y0 - .24); p.cubicTo(X + .05, y0 - .12, X + .1, y0 - .08, X + .1, y0 - .01); p.cubicTo(X + .1, y0 + .09, X - .1, y0 + .09, X - .1, y0 - .01); p.cubicTo(X - .1, y0 - .08, X - .05, y0 - .12, X, y0 - .24); p.close(); wo(p); c.drawPath(p, pt("#35B5FF")); c.drawCircle(X - .03, y0 - .02, .02, pt("#FFFFFF"))
    elif n == "Dourados":  # folhas
        for a in (-50, -18, 18, 50): c.save(); c.rotate(a); p = skia.Path(); p.moveTo(0, .04); p.quadTo(-.14, -.15, 0, -.34); p.quadTo(.14, -.15, 0, .04); p.close(); wo(p); c.drawPath(p, pt("#3DA35D")); c.drawLine(0, 0, 0, -.27, pt("#1F6B3A", 255, True, .015)); c.restore()
    elif n == "Macapá":    # globo com linha do equador
        p = skia.Path(); p.addCircle(0, -.17, .2); wo(p); c.drawPath(p, pt("#35B5FF")); c.drawPath(path([(-.08, -.32), (.05, -.3), (.1, -.18), (0, -.03), (-.08, -.14)]), pt("#4CC26B")); c.drawLine(-.2, -.17, .2, -.17, pt("#E5383B", 255, True, .035))
    elif n == "Boa Vista": # leque
        p = skia.Path(); p.moveTo(0, .05); p.addArc(skia.Rect.MakeXYWH(-.36, -.34, .72, .72), 200, 140); p.lineTo(0, .05); p.close(); wo(p); c.drawPath(p, pt("#FFE08A"))
        for a in range(200, 341, 20): c.drawLine(0, .04, .35 * math.cos(math.radians(a)), .02 + .35 * math.sin(math.radians(a)), pt("#E58B00", 255, True, .015))
    elif n == "Vitória da Conquista": # touca
        p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(-.3, -.3, .6, .62), 180, 180); p.close(); wo(p); c.drawPath(p, pt("#C1121F")); f([(-.33, .05), (-.33, -.05), (.33, -.05), (.33, .05)], "#FFFFFF"); q = skia.Path(); q.addCircle(0, -.33, .07); wo(q); c.drawPath(q, pt("#FFFFFF")); c.drawCircle(0, -.33, .06, pt("#FFD6D6"))
    c.restore()
FINAL = "Tarauacá,Macapá,Boa Vista,Manaus,Petrolina,Vitória da Conquista,Fortaleza,Três Lagoas,Dourados,Brasília,São Paulo,Curitiba".split(",")
def boneco(c, n, x, y, px, t=0., hum="feliz", olha=(0, 0), br=None, anda=0., rot=0., sq=0., cinza=False, hat=True, pernas=True, som=True, sx=1, a=255, norm=True):
    """x = centro, y = chão (pés). px = pixels por unidade (área do corpo = px²). anda = fase da corrida (0 = parado)."""
    g = RIG[n]; px = px * g["k"] if norm else px; col = "#7B8494" if cinza else mixc(RC[reg(n)], "#14213D", .38); ph = (hash(n) % 97) / 7. if 0 else (sum(map(ord, n)) % 97) / 7.
    L = LEG if pernas else 0
    if som and pernas: c.drawOval(skia.Rect.MakeXYWH(x - px * .5, y - px * .05, px, px * .12), pt(INK, 46))
    c.save()
    if a < 255: c.saveLayerAlpha(None, int(a))
    c.translate(x, y); c.rotate(rot); resp = .018 * math.sin(t * 3 + ph); c.scale(px * sx * (1 + sq * .5 - resp * .5), px * (1 - sq + resp)); c.translate(-g["mx"], 0)
    fx, fy, fr = g["f"]; bob = -abs(math.sin(anda)) * .07 if anda else 0
    if pernas:
        for i, (lx, ly) in enumerate(g["leg"]):
            s = math.sin(anda + i * math.pi) * .2 if anda else 0; up = max(0, math.cos(anda + i * math.pi)) * .1 if anda else 0
            X, Y = lx + s - fx * 0, -up; membro(c, [(lx, ly - L - .03 + bob), (lx + s * .3, (ly - L) * .5 - .0), (X, Y - .05)], col, .07)
            p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(X - .08, Y - .1, .2, .12)); c.drawPath(p, pt("#FFFFFF", 255, True, .05)); c.drawPath(p, pt("#FFFFFF" if not cinza else "#D5DAE1")); c.drawPath(p, pt(INK, 255, True, .016))
    c.translate(0, -L + bob)
    b0, b1 = br if br else (20 + 8 * math.sin(t * 2.3 + ph), 20 + 8 * math.sin(t * 2.3 + ph + 1))
    if anda and not br: b0 = 25 + 35 * math.sin(anda); b1 = 25 - 35 * math.sin(anda)
    for sgn, X, an in ((-1, g["arm"][0], b0), (1, g["arm"][1], b1)):
        an = math.radians(an); Y = g["arm"][2]; X -= sgn * .05; ex, ey = X + sgn * .3 * math.cos(an - .0) , Y + .3 * -math.sin(an) + .0
        mx, my = X + sgn * .2, Y + .1 if an < .6 else Y - .02; membro(c, [(X, Y), (mx, my), (ex, ey)], col, .065); c.drawCircle(ex, ey, .082, pt("#FFFFFF")); c.drawCircle(ex, ey, .06, pt("#FFFFFF" if not cinza else "#D5DAE1")); c.drawCircle(ex, ey, .062, pt(INK, 255, True, .016))
    im, ox, oy, s = corpo(n, px, cinza); c.save(); c.scale(1 / s, 1 / s); c.drawImage(im, -ox * s, -oy * s, SMP); c.restore()
    if hat and n in FINAL and px > 60: chapeu(c, n, fx, max(g["top"] + .07, fy - fr * 1.15), fr, t)
    rosto(c, fx, fy, fr, hum, t + ph, olha, cinza)
    if a < 255: c.restore()
    c.restore()
def rosto(c, x, y, r, hum, t, olha, cinza=False):
    c.save(); c.translate(x, y); c.scale(r / .4, r / .4); pis = (t % 3.7) < .13 and hum not in ("uau", "morto"); ox, oy = cl(olha[0], -1, 1) * .045, cl(olha[1], -1, 1) * .045
    for s in (-1, 1):
        X = s * .15; Y = -.06
        if hum == "morto":
            p = pt(INK, 255, True, .035); c.drawLine(X - .06, Y - .06, X + .06, Y + .06, p); c.drawLine(X - .06, Y + .06, X + .06, Y - .06, p); continue
        R = .125 if hum != "uau" else .145
        if hum == "festa" : p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(X - .09, Y - .05, .18, .16), 190, 160); c.drawPath(p, pt("#FFFFFF", 255, True, .07)); c.drawPath(p, pt(INK, 255, True, .038)); continue
        c.drawOval(skia.Rect.MakeXYWH(X - R * .88, Y - R, R * 1.76, 2*R), pt("#FFFFFF")); c.drawOval(skia.Rect.MakeXYWH(X - R * .88, Y - R, R * 1.76, 2*R), pt(INK, 255, True, .02))
        if pis: c.drawOval(skia.Rect.MakeXYWH(X - R * .88, Y - R, R * 1.76, 2*R), pt("#E7D8C8" if not cinza else "#AAB2BD")); c.drawLine(X - R * .8, Y, X + R * .8, Y, pt(INK, 255, True, .026))
        else:
            pr = .068 if hum != "uau" else .05; c.drawCircle(X + ox, Y + oy, pr, pt(INK)); c.drawCircle(X + ox - .022, Y + oy - .026, pr * .36, pt("#FFFFFF"))
        sb = {"bravo": .07, "tenso": -.05, "choro": -.07}.get(hum, 0)
        if sb: c.drawLine(X - .09, Y - R - .035 - sb * s * -1 * 1, X + .09, Y - R - .035 + sb * s * -1 * 1, pt(INK, 255, True, .034))
    Y = .15; p = skia.Path()
    if hum in ("feliz",): p.addArc(skia.Rect.MakeXYWH(-.1, Y - .1, .2, .15), 20, 140); c.drawPath(p, pt(INK, 255, True, .03))
    elif hum in ("festa", "grito"):
        p.moveTo(-.12, Y - .03); p.quadTo(0, Y - .01, .12, Y - .03); p.quadTo(.11, Y + .13, 0, Y + .135); p.quadTo(-.11, Y + .13, -.12, Y - .03); p.close(); c.drawPath(p, pt("#6B1022")); c.save(); c.clipPath(p, doAntiAlias=True); c.drawCircle(0, Y + .15, .07, pt("#FF7B8A")); c.restore(); c.drawPath(p, pt(INK, 255, True, .022))
    elif hum == "uau": c.drawOval(skia.Rect.MakeXYWH(-.055, Y - .04, .11, .14), pt("#6B1022")); c.drawOval(skia.Rect.MakeXYWH(-.055, Y - .04, .11, .14), pt(INK, 255, True, .02))
    elif hum == "bravo": c.drawLine(-.08, Y + .03, .08, Y + .03, pt(INK, 255, True, .032))
    elif hum == "tenso":
        p.moveTo(-.1, Y + .03); [p.lineTo(-.1 + i * .05, Y + (.0 if i % 2 else .05)) for i in range(1, 5)]; c.drawPath(p, pt(INK, 255, True, .026)); c.drawOval(skia.Rect.MakeXYWH(.29, -.22 + (t % 1) * .12, .05, .08), pt("#7FD4FF"))
    else: p.addArc(skia.Rect.MakeXYWH(-.09, Y, .18, .14), 200, 140); c.drawPath(p, pt(INK, 255, True, .03))
    if hum == "choro":
        for s in (-1, 1): k = (t * 1.1 + (s > 0) * .5) % 1; c.drawOval(skia.Rect.MakeXYWH(s * .17 - .025, .04 + k * .25, .05, .08), pt("#7FD4FF", 255 * (1 - k)))
    c.restore()
def teste(f):
    su = skia.Surface(W, H); c = su.getCanvas(); grad(c, "#8BD3F7", "#DDF3FF"); hs = ["feliz", "bravo", "tenso", "uau", "festa", "choro", "grito", "feliz", "morto", "feliz", "bravo", "tenso"]
    for i, n in enumerate(FINAL): X, Y = 180 + (i % 6) * 310, 470 + (i // 6) * 500; boneco(c, n, X, Y, 230, 1.5, hs[i], (.5, 0), anda=0 if i % 3 else 1.1, cinza=i == 8); rua(c, n, X, Y + 32, 24, N[n]["uf"])
    su.makeImageSnapshot().save(f, skia.kJPEG, 90) if 0 else open(f, "wb").write(bytes(su.makeImageSnapshot().encodeToData(skia.kJPEG, 90)))
if __name__ == "__main__": teste("t.jpg")
