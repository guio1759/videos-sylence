from dados import *
from roteiro import S
L = json.load(open("linha.json")); WD, DU_, QT, T0 = L["words"], L["durs"], L["q"], L["t0"]
import unicodedata
nz = lambda s: "".join(ch for ch in unicodedata.normalize("NFD", s.lower()) if ch.isalnum())
def w(k, p, n=0):
    l = [x[1] for x in WD[k] if nz(x[0]).startswith(nz(p))]; return (l[n] if len(l) > n else (l[-1] if l else .5)) + VOFF
I = {}
for i, s in enumerate(S): I.setdefault((s[0], s[1]), i)
def nuvem(c, x, y, s, a=255):
    for dx, dy, r in ((-60, 10, 38), (-20, -12, 52), (34, -4, 44), (74, 14, 30)): c.drawCircle(x + dx * s, y + dy * s, r * s, pt("#FFFFFF", a))
    rr(c, x - 98 * s, y + 8 * s, 200 * s, 38 * s, 19 * s, "#FFFFFF", a)
def morro(c, y, amp, per, col, ph=0, x0=0, x1=W, yb=None):
    p = skia.Path(); p.moveTo(x0, (yb or H) + 20); X = x0
    while X <= x1 + 40: p.lineTo(X, y + amp * math.sin(X / per + ph) + amp * .4 * math.sin(X / per * 2.3 + ph * 2)); X += 40
    p.lineTo(x1 + 40, (yb or H) + 20); p.close(); c.drawPath(p, pt(col))
def ceu(c, t, a="#5EC3F2", b="#DFF6FF", chao="#7CCB5E", yc=800, esc="#4FA84A"):
    grad(c, a, b); rn = random.Random(3)
    for i in range(7): nuvem(c, (rn.uniform(0, W + 400) + t * (8 + i * 3)) % (W + 400) - 200, rn.uniform(60, 420), rn.uniform(.5, 1.2), 210)
    morro(c, yc - 60, 46, 210, mixc(esc, b, .35), 1); morro(c, yc, 26, 300, chao, 2.2)
def noite(c, t, cor="#2B2F77"):
    grad(c, "#0E1338", cor); rn = random.Random(5)
    for i in range(70): c.drawCircle(rn.uniform(0, W), rn.uniform(0, 560), rn.uniform(1, 3), pt("#FFFFFF", 120 + 100 * math.sin(t * 2 + i)))
    for i in range(4):
        x = 240 + i * 480; a = math.radians(90 + 16 * math.sin(t * .7 + i * 1.7)); p = path([(x, -20), (x + 1300 * math.cos(a) - 170, 1200), (x + 1300 * math.cos(a) + 170, 1200)]); c.drawPath(p, pt("#FFF3B0", 26))
    c.drawOval(skia.Rect.MakeXYWH(-200, 800, W + 400, 620), pt("#2F8F4E")); c.drawOval(skia.Rect.MakeXYWH(-200, 800, W + 400, 620), pt("#FFFFFF", 90, True, 8))
def nome(c, n, x, y, sz=26, **k): return rua(c, n, x, y, sz, N[n]["uf"], **k)
ORD = [n for r in ("N", "NE", "CO", "SE", "S") for n in sorted([m for m in N if reg(m) == r], key=lambda m: (N[m]["uf"], -N[m]["pop"]))]
# ---------- mapa do Brasil
UF = json.load(open("d/uf.json"))["features"]
def proj(lon, lat, s=24., cx=W/2, cy=H/2): return cx + (lon + 53.5) * s, cy - (lat + 14.2) * s * 1.02
_mp = {}
def mapa(s, cx, cy):
    k = (round(s, 2), round(cx), round(cy))
    if k not in _mp:
        L_ = []
        for f in UF:
            g = f["geometry"]; P = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]; p = skia.Path()
            for po in P:
                an = [q for q in po[0] if q[0] > -35.2 or 1] 
                if max(q[0] for q in an) > -33 and len(an) < 200: continue
                for i, q in enumerate(an): (p.moveTo if i == 0 else p.lineTo)(*proj(q[0], q[1], s, cx, cy))
                p.close()
            L_.append((p, {"1":"N","2":"NE","3":"SE","4":"S","5":"CO"}[f["properties"]["codarea"][0]]))
        _mp[k] = L_
    return _mp[k]
def brasil(c, s=24., cx=W/2, cy=H/2, a=255, sh=True, col=None):
    M = mapa(s, cx, cy)
    if sh: c.save(); c.translate(6, 16); [c.drawPath(p, pt(INK, 60)) for p, _ in M]; c.restore()
    for p, r in M: c.drawPath(p, pt("#FFFFFF", a, True, 12))
    for p, r in M: c.drawPath(p, pt(col or mixc(RC[r], "#FFFFFF", .45), a)); c.drawPath(p, pt("#FFFFFF", a, True, 2.5))
# ---------- HUD
VIV = {("balao", 7): (100, 50), ("bici", 4): (50, 25), ("terreno", 3): (25, 7)}
def vivos(k, t):
    """nº de sobreviventes e conjunto por região naquele instante"""
    tp, x = S[k][0], S[k][1]; o = [s[0:2] for s in S]
    def dep(a): return k > I[a]
    if tp == "duelo" or tp in ("seis", "tres", "final", "campea", "cta"):
        v = list(D12); 
        for j in range(9):
            kk = I[("duelo", j)]; a, b = DU[j]; g = DU_G[j]; per = a if g == b else b
            if k > kk or (k == kk and t > ptos(j)[-1][1] + .5): v.remove(per)
        if k > I[("tres", 1)] or (k == I[("tres", 1)] and t > w(k, "acabou")): v.remove("Tarauacá")
        if k >= I[("campea", 0)]: v.remove("São Paulo")
        return v
    v = list(N)
    if dep(("balao", 7)) or (k == I[("balao", 7)] and t > 1.2): v = list(V1)
    if dep(("bici", 4)) or (k == I[("bici", 4)] and t > w(k, "passa")): v = list(V2)
    if dep(("terreno", 3)) or (k == I[("terreno", 3)] and t > w(k, "fora")): v = list(V3)
    if tp in ("cabo", "doze"):
        for j, (a, b) in enumerate(REP):
            if dep(("cabo", j + 1)) or (k == I[("cabo", j + 1)] and t > DU_[k] - .9): v.append(a)
    return v
def ptos(j):
    """[(quesito, instante em que o ponto sai, vencedor)] do duelo j (9 = final)"""
    if j == 9:
        R_ = []
        for x in range(1, 6): kk = I[("final", x)]; q, t0 = QT[kk][0]; R_.append((q, {1: w(kk, "um"), 2: w(kk, "dois"), 3: w(kk, "TRÊS"), 4: w(kk, "setenta"), 5: 99}[x], None))
    else:
        kk = I[("duelo", j)]; q = QT[kk]; R_ = []
        prx = [q[i + 1][1] - .95 for i in range(len(q) - 1)] + [WD[kk][-1][1]]
        R_ = [(a, (b + VOFF) + max(.9, (prx[i] + VOFF - b - VOFF) * .62) if i < len(q) - 1 else prx[i] + VOFF - .25, None) for i, (a, b) in enumerate(q)]
        fw = {0: "passa", 1: "vira", 2: "passa", 3: "acre", 4: "escapa", 5: "passa", 6: "passa", 8: "passa"}
        if j in fw: R_[2] = (R_[2][0], w(kk, fw[j], 9) - .25, None)
        if j == 7: R_[2] = (R_[2][0], w(kk, "TARAUACÁ", 2), None)
    a, b = DU[j]; return [(q, t, a if val(a, q) > val(b, q) else b) for q, t, _ in R_]
DU_G = []
for j in range(10):
    P_ = ptos(j); DU_G.append(P_[-1][2])
assert DU_G == ["Petrolina","Curitiba","Brasília","Tarauacá","São Paulo","Manaus","Petrolina","Tarauacá","São Paulo","Petrolina"], DU_G
_hist = {}; T_ = [0.]
def hud(c, k, t, prova=None, esc=1.):
    v = vivos(k, t); n = len(v); ch = (k, n); 
    if _hist.get("n") != n: _hist["ant"] = _hist.get("n", n); _hist["n"] = n; _hist["t"] = T0[k] + t
    d = T0[k] + t - _hist.get("t", -9); pu = 1 + .35 * math.exp(-max(0, d) * 4) if d < 1.5 and d >= 0 else 1
    x, y = W - 30, 24; c.save(); c.translate(x, y); rr(c, -330, 0, 330, 92, 16, GREEN, sh=7); rr(c, -323, 7, 316, 78, 11, GREEN, 255, 4); text(c, "VIVAS NA", -306, 33, "t", 25, "#FFFFFF", "l"); text(c, "ARENA", -306, 61, "t", 25, "#FFFFFF", "l")
    c.save(); c.translate(-88, 47); c.scale(pu, pu); text(c, str(n), 0, 0, "b", 66, YEL if d < 1.5 else "#FFFFFF"); c.restore()
    for i, r in enumerate(("N", "NE", "CO", "SE", "S")):
        q = sum(reg(m) == r for m in v); X = -330 + i * 67; rr(c, X, 101, 62, 36, 9, RC[r] if q else "#8A93A3", 255, 3); text(c, f"{r} {q}", X + 31, 119, "t", 20 if q < 10 else 18, "#FFFFFF")
    c.restore()
    if prova: sz = 34; wd = tw(prova, "b", sz) + 56; rr(c, 30, 24, wd, 66, 14, GREEN, sh=7); rr(c, 37, 31, wd - 14, 52, 9, GREEN, 255, 4); text(c, prova, 30 + wd / 2, 57, "b", sz, "#FFFFFF")
# ================= CENAS
def c_gancho(c, k, x, t, d):
    if x == 0:
        ceu(c, t, yc=900); z = 1.12 - .1 * io(t / d); c.save(); c.translate(W/2, H/2); c.scale(z, z); c.translate(-W/2, -H/2)
        rn = random.Random(9); P = []
        for i, n in enumerate(ORD):
            X, Y = proj(N[n]["lon"], N[n]["lat"], 33, W/2 - 60, H/2 + 60); P.append([n, X, Y, i])
        brasil(c, 33, W/2 - 60, H/2 + 30)
        for n, X, Y, i in sorted(P, key=lambda p: p[2]):
            u = cl(t * 2.4 + .55 - (i * 37 % 100) / 100 * .9); 
            if u <= 0: continue
            b = bk(u); boneco(c, n, X + rn.uniform(-14, 14), Y + 50 - (1 - b) * 500, 62, t, ["feliz", "festa", "bravo"][i % 3], anda=t * 12 + i if u >= 1 else 0, hat=False, som=u >= 1)
        c.restore(); placa(c, "100 CIDADES", W/2 - 430, 120, 84, esc=bk(.55 + t * 2.5)); tu = w(k, "só")
        if t > tu - .1: placa(c, "SÓ 1 SAI", W/2 + 470, 940, 110, RED, esc=bk((t - tu + .1) * 4), rot=-3)
    elif x == 1:
        ceu(c, t); tc = w(k, "cair"); u = cl((t - tc) * 1.6); cover(c, "fotos/sao_paulo.jpg", 0, 0, W, H, 1.02 + .05 * t / d)
        c.drawRect(skia.Rect.MakeWH(W, H), pt(INK, 60)); Y = 960 + 900 * u * u; boneco(c, "São Paulo", W/2, Y, 560, t, "feliz" if t < tc - .2 else "uau", rot=70 * u * u, anda=0)
        placa(c, "A MAIOR DO PAÍS", W/2, 120, 76, esc=bk(t * 3)); 
        if t > w(k, "primeira") - .1: placa(c, "FORA NA 1ª PROVA?", W/2, 940, 84, RED, rot=-2, esc=bk((t - w(k, "primeira") + .1) * 4))
    elif x == 2:
        ceu(c, t, "#0E7C66", "#BFF0C8", "#3E9B4F", 860, "#1F6B4A"); td = w(k, "derrubar"); u = cl((t - td) * 2.2); boneco(c, "Tarauacá", 560 + 260 * io(u), 960, 430, t, "bravo" if t > td - .6 else "feliz", (1, 0), br=(20, 20 + 30 * u), anda=t * 10 if 0 < u < 1 else 0)
        for i, n in enumerate(("Joinville", "Serra", "Campinas")): v = cl((t - td - .15 - i * .12) * 1.5); boneco(c, n, 1180 + i * 270 + v * 500, 950 - math.sin(v * 3.1) * 260, 250, t, "uau" if v else "feliz", rot=v * 200, cinza=True) if v < 1 else None; text(c, "?", 1180 + i * 270, 470, "b", 130, "#FFFFFF", out=INK, ow=10) if not v else None
        placa(c, "43 MIL MORADORES", 560, 150, 62, esc=bk((t - .4) * 3), sub="Tarauacá, Acre")
    else:
        if t < w(k, "decisão") - .5:
            noite(c, t); tf = w(k, "fora")
            for i, n in enumerate(V20): X = 190 + (i % 10) * 171; Y = 520 + (i // 10) * 330; boneco(c, n, X, Y, 140, t, "feliz" if t < tf else "choro", cinza=t > tf + (i * 7 % 20) * .03); nome(c, n, X, Y + 24, fitsz(n.upper(), "t", 19, 110))
            placa(c, "AS 20 MAIS FAMOSAS", W/2, 130, 78)
            if t > tf: placa(c, "FORA!", W/2, 560, 190, RED, rot=-6, esc=bk((t - tf) * 4))
        else:
            tt = t - w(k, "decisão") + .5; noite(c, tt, "#7A1F5C"); raio(c, W/2, 560, 1300, "#FFFFFF", 22, ph=tt * .3); placa(c, "DECIDIDO NO", W/2, 330, 100, esc=bk(tt * 3)); placa(c, "ÚLTIMO PONTO", W/2, 560, 170, RED, rot=-2, esc=bk((tt - .3) * 3.5)); c.save(); c.translate(W/2, 830); [c.drawCircle(-240 + i * 120, 0, 42, pt("#FFFFFF" if i < 4 or int(tt * 5) % 2 else YEL)) for i in range(5)]; c.restore() if 1 else 0
def c_regras(c, k, x, t, d):
    ceu(c, t, yc=860)
    if x == 0:
        pr = [("balao", "BALÃO", "crescimento da população"), ("bike", "BICICLETA", "ruas com ciclovia"), ("area", "TAMANHO", "quilômetros quadrados"), ("vs", "MATA-MATA", "a roleta decide")]
        for i, (ic, a, b) in enumerate(pr):
            u = bk((t - .35 - i * .42) * 3); X = 270 + i * 460
            if u <= .01: continue
            c.save(); c.translate(X, 500); c.scale(max(.01, u), max(.01, u)); rr(c, -200, -250, 400, 500, 30, CREAM, sh=14); rr(c, -200, -250, 400, 320, 30, ["#8FD6FF", "#B8E986", "#FFD98A", "#D9B8FF"][i]); icone(c, ic, 0, -90, 210, t); text(c, a, 0, 125, "b", fitsz(a, "b", 50, 350), INK); text(c, b, 0, 190, "t", fitsz(b, "t", 30, 350), INK); c.restore()
        if t > w(k, "ficou"): placa(c, "FICOU PRA TRÁS? SAI DO MAPA!", W/2, 890, 66, RED, rot=-1.5, esc=bk((t - w(k, "ficou")) * 3.5))
        placa(c, "COMO FUNCIONA", W/2, 120, 70, esc=bk(t * 3))
    else:
        ta, tb, tc = w(k, "todas"), w(k, "duas"), w(k, "maiores"); brasil(c, 27, 620, 560); caps = {n for n in N if N[n]["cap"]}
        by = {}
        for n in sorted(N, key=lambda n: -N[n]["pop"]): by.setdefault(N[n]["uf"], []).append(n)
        d2 = {n for u in by.values() for n in [m for m in u if m not in caps][:2]}
        for i, n in enumerate(ORD):
            t1 = ta if n in caps else (tb if n in d2 else tc); u = bk((t - t1 - (i * 37 % 100) / 160) * 4)
            if u > .02: X, Y = proj(N[n]["lon"], N[n]["lat"], 27, 620, 560); R_ = 17 if n in caps else 12; c.drawCircle(X, Y, (R_ + 4) * u, pt("#FFFFFF")); c.drawCircle(X, Y, R_ * u, pt(RC[reg(n)])); 
        for i, (tt, a, b) in enumerate(((ta, "27", "capitais"), (tb, "+52", "duas de cada estado"), (tc, "+21", "as maiores do país"))): 
            if t > tt: placa(c, a, 1450, 290 + i * 215, 92, sub=b, esc=bk((t - tt) * 3.5), col=[GREEN, BLUE, "#B5179E"][i])
        if t > tc + .9: placa(c, "= 100", 1450, 935, 90, RED, esc=bk((t - tc - .9) * 3.5))
def icone(c, ic, x, y, s, t=0):
    c.save(); c.translate(x, y); k = s / 200; c.scale(k, k); st = lambda col, wd: pt(col, 255, True, wd)
    if ic == "balao": c.drawOval(skia.Rect.MakeXYWH(-62, -95, 124, 145), pt(RED)); c.drawOval(skia.Rect.MakeXYWH(-38, -74, 30, 42), pt("#FFFFFF", 120)); c.drawPath(path([(0, 48), (-13, 66), (13, 66)]), pt(RED)); p = skia.Path(); p.moveTo(0, 66); p.cubicTo(24, 84, -20, 96, 4, 118); c.drawPath(p, st(INK, 5))
    elif ic == "bike":
        for X in (-62, 62): c.drawCircle(X, 35, 46, st(INK, 10)); [c.drawLine(X, 35, X + 44 * math.cos(t * 5 + a), 35 + 44 * math.sin(t * 5 + a), st("#7B8494", 3)) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.2)]
        c.drawPath(path([(-62, 35), (-24, -30), (36, -30), (4, 35)]), st(RED, 11)); c.drawLine(62, 35, 30, -58, st(RED, 11)); c.drawLine(30, -58, 54, -62, st(INK, 10)); c.drawLine(-24, -30, -30, -50, st(RED, 9)); c.drawLine(-50, -52, -10, -52, st(INK, 13))
    elif ic == "area":
        c.drawPath(path([(-85, -50), (-20, -75), (30, -55), (85, -75), (85, 50), (30, 72), (-20, 52), (-85, 75)]), pt("#4CAF50")); c.drawPath(path([(-85, -50), (-20, -75), (30, -55), (85, -75), (85, 50), (30, 72), (-20, 52), (-85, 75)]), st("#FFFFFF", 7)); c.drawLine(-20, -75, -20, 52, st("#FFFFFF", 5)); c.drawLine(30, -55, 30, 72, st("#FFFFFF", 5)); c.drawCircle(8, -14, 18, pt(RED)); c.drawCircle(8, -14, 7, pt("#FFFFFF"))
    elif ic == "vs": text(c, "VS", 0, 0, "b", 130, RED, out="#FFFFFF", ow=8)
    elif ic == "pop":
        for X, Y, r in ((-48, 6, 24), (48, 6, 24), (0, -18, 32)): c.drawCircle(X, Y - 24, r, pt(INK)); p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(X - r * 1.5, Y + r * .3 - 10, r * 3, r * 3.4), 180, 180); p.close(); c.drawPath(p, pt(INK)); c.drawPath(p, st("#FFFFFF", 4))
    elif ic == "pib": 
        for i in range(4): c.drawOval(skia.Rect.MakeXYWH(-62, 40 - i * 30, 124, 46), pt("#C98A00")); c.drawOval(skia.Rect.MakeXYWH(-62, 32 - i * 30, 124, 46), pt("#FFD23F")); c.drawOval(skia.Rect.MakeXYWH(-62, 32 - i * 30, 124, 46), st("#8A5A00", 4))
        text(c, "R$", 0, -36, "t", 32, "#8A5A00")
    elif ic == "arv": rr(c, -13, 10, 26, 76, 6, "#7A4A21"); [c.drawCircle(a, b, r, pt("#2E9E4F")) for a, b, r in ((-36, 0, 38), (36, 0, 38), (0, -36, 46), (0, 8, 36))]; c.drawCircle(-14, -42, 12, pt("#7ED957"))
    elif ic == "alt": c.drawPath(path([(-95, 75), (-20, -70), (55, 75)]), pt("#6C7A99")); c.drawPath(path([(0, 75), (48, -18), (96, 75)]), pt("#8C9AB8")); c.drawPath(path([(-20, -70), (-47, -18), (-28, -30), (-14, -12), (2, -30), (7, -16)]), pt("#FFFFFF"))
    elif ic == "jovem": rr(c, -62, 0, 124, 66, 12, "#FF8FB1"); rr(c, -62, 0, 124, 24, 12, "#FFFFFF"); [(rr(c, a - 6, -44, 12, 46, 4, "#35B5FF"), c.drawOval(skia.Rect.MakeXYWH(a - 9, -72, 18, 28), pt("#FFB703"))) for a in (-34, 0, 34)]
    elif ic == "antiga": rr(c, -56, -66, 112, 132, 8, "#F3DDAE"); rr(c, -70, -84, 140, 26, 13, "#D9B76E"); rr(c, -70, 58, 140, 26, 13, "#D9B76E"); [c.drawLine(-36, a, 36, a, st("#8A5A00", 6)) for a in (-32, -8, 16)]; c.drawCircle(26, 40, 13, pt(RED))
    elif ic == "leste":
        c.drawCircle(0, 0, 84, pt(INK)); c.drawCircle(0, 0, 70, pt("#FFF8E8")); c.drawPath(path([(-52, 0), (0, -17), (0, 17)]), pt("#9AA3AF")); c.drawPath(path([(58, 0), (0, -19), (0, 19)]), pt(RED)); c.drawCircle(0, 0, 9, pt(INK)); text(c, "L", 46, -38, "t", 34, INK); text(c, "O", -46, -38, "t", 30, "#9AA3AF")
    c.restore()
def c_escolha(c, k, x, t, d):
    grad(c, "#1B4DB1", "#0E2A66"); raio(c, W/2, H/2, 1400, "#FFFFFF", 10, ph=t * .08); pv = ["norte", "nordeste", "centrooeste", "sudeste", "sul"]; kk = I[("escolha", 0)]; tt = [w(kk, p) for p in pv]; ativo = -1
    if x == 0: ativo = sum(t >= a for a in tt) - 1
    for i, r in enumerate(("N", "NE", "CO", "SE", "S")):
        X0 = 30 + i * 374; u = bk((t - tt[i] + .25) * 3) if x == 0 else 1
        if u <= .02: continue
        c.save(); c.translate(X0 + 182, 620); s = u * (1.03 if i == ativo and x == 0 else 1); c.scale(s, s); c.translate(-182, -620); rr(c, 0, 172, 364, 890, 26, mixc(RC[r], "#FFFFFF", .72), sh=10); rr(c, 0, 172, 364, 62, 26, RC[r]); text(c, RN[r], 182, 204, "b", 34, "#FFFFFF")
        for j in range(4):
            n = V20[i * 4 + j]; XX = 182; YY = 395 + j * 212
            tn = 0
            if x == 0: ap = {"Rio de Janeiro": "Rio", "Belo Horizonte": "Beagá", "Florianópolis": "Floripa"}.get(n, n.split()[0]); tn = w(kk, ap, {"Rio Branco": 0, "Rio de Janeiro": 1}.get(n, 0))
            v = math.exp(-max(0, t - tn) * 3) if x == 0 and t > tn else 0
            boneco(c, n, XX + 96, YY + 6, 118 + 26 * v, t, "festa" if v > .3 else "feliz", som=False); sz = fitsz(n.upper(), "t", 31, 170); ls = ["FLORIA-", "NÓPOLIS"] if n == "Florianópolis" else n.upper().split() if len(n) > 11 and " " in n else [n.upper()]
            if len(ls) == 3: ls = ["RIO DE", "JANEIRO"]
            sz = min(33, min(fitsz(q, "t", 33, 178) for q in ls))
            for m, q in enumerate(ls): text(c, q, XX - 166, YY - 66 + (m - (len(ls) - 1) / 2) * sz * 1.1, "t", sz, INK, "l")
            rr(c, XX - 166, YY - 36 + (len(ls) - 1) * 12, 50, 32, 7, RC[r]); text(c, N[n]["uf"], XX - 141, YY - 20 + (len(ls) - 1) * 12, "t", 21, "#FFFFFF")
            if j < 3: c.drawLine(18, YY + 22, 346, YY + 22, pt(RC[r], 90, True, 3))
        c.restore()
    placa(c, "ESCOLHE A SUA CIDADE", W/2, 88, 68, esc=bk(t * 3) if x == 0 else 1)
    if x == 1:
        t5 = w(k, "segundos") + .55; n = 5 - int(max(0, t - t5))
        if t > t5 - .5 and n > 0: u = (t - t5) % 1 if t > t5 else 0; losango(c, W - 130, 84, 56, str(n), 78, esc=1 + .25 * math.exp(-u * 6))
        losango(c, 145, 92, 62, "!", 92, esc=bk((t - .2) * 3)); 
def c_todas(c, k, x, t, d):
    grad(c, "#FFF8E8", "#FFE7B3"); rs = ("N", "NE") if x == 0 else ("CO", "SE", "S"); L_ = [n for r in rs for n in ORD if reg(n) == r]; cols = 8; rows = math.ceil(len(L_) / cols); cw = (W - 60) / cols; ch = 920 / rows; y0 = 142
    for i, n in enumerate(L_):
        X = 30 + cw * (i % cols + .5); Y = y0 + ch * (i // cols + 1) - 46; u = bk((t - .1 - i * .018) * 3.5)
        if u <= .02: continue
        r = RC[reg(n)]; c.save(); c.translate(X, Y); c.scale(u, u); rr(c, -cw/2 + 6, -ch + 52, cw - 12, ch - 10, 14, mixc(r, "#FFFFFF", .7)); boneco(c, n, 0, 6, min(78, ch * .47), t, "feliz", hat=False, som=False); rr(c, -cw/2 + 6, 8, cw - 12, 36, 10, r); s = (ABR.get(n, n) if len(n) > 17 else n).upper(); text(c, s, -20, 26, "t", fitsz(s, "t", 22, cw - 66), "#FFFFFF"); text(c, N[n]["uf"], cw/2 - 14, 26, "t", 18, "#FFFFFF", "r"); c.restore()
    placa(c, "NORTE E NORDESTE" if x == 0 else "CENTRO-OESTE, SUDESTE E SUL", W/2, 76, 58, esc=bk(t * 3))
    if x == 1 and t > w(k, "valendo") - .1: placa(c, "VALENDO!", W/2, 560, 210, RED, rot=-4, esc=bk((t - w(k, "valendo") + .1) * 4))
# ---- PROVA 1
rn = random.Random(21); _x = list(range(100)); rn.shuffle(_x); BX = {n: 60 + _x[i] * 42 for i, n in enumerate(sorted(N))}
def troca(a, x):
    b = min((m for m in BX if m not in FIX), key=lambda m: abs(BX[m] - x)); BX[a], BX[b] = BX[b], BX[a]; FIX.add(a)
FIX = set(); [troca(a, x) for a, x in (("Santo André", 2050), ("São José dos Campos", 2250), ("São José de Ribamar", 1300), ("Boa Vista", 1750), ("São Paulo", 2150), ("Salvador", 1000), ("Belém", 400), ("Natal", 3400), ("Porto Alegre", 2700), ("Recife", 1500), ("Belo Horizonte", 3050), ("Rio de Janeiro", 3800), ("Goiânia", 2500))]
def by(n, g): h = N[n]["cres"]; return -max(0, h) * 47 * g if h > 2 else -max(0, h) * 12 * g
def c_balao(c, k, x, t, d):
    T = T0[k] + t; ini = T0[I[("balao", 1)]] + w(I[("balao", 1)], "encher"); g = io((T - ini) / 3.4); kc = I[("balao", 7)]; caiu = T - T0[kc] - 1.0 if k >= kc else -1
    hh = [by(n, 1) for n in P1[49:51]]; yc = (hh[0] + hh[1]) / 2; G0 = (2130, -330, .46)
    def alvo(n, z, dy=-60): return (BX[n], by(n, g if x == 2 else 1) + dy, z)
    K = [(0, (2130, -760, .46))]
    if x == 0: K = [(0, (900, -230, 1.5)), (2.6, (3300, -230, 1.5)), (2.7, G0)] if 0 else [(0, (1000, -200, 1.25)), (d, (3000, -200, 1.25))]
    if x == 1: K = [(0, G0), (w(k, "encher"), G0), (d, (2130, -640, .46))]
    if x == 2: K = [(0, alvo("São José de Ribamar", 1.1)), (.35, alvo("São José de Ribamar", 1.9)), (w(k, "boa") - .3, alvo("São José de Ribamar", 2.05)), (w(k, "boa") + .2, alvo("Boa Vista", 1.9)), (d, alvo("Boa Vista", 2.05))]
    if x == 3: K = [(0, (1400, -1500, .9)), (1.1, (1150, -120, 1.9)), (d, (1150, -120, 2.1))]
    if x == 4:
        cs = [("Belém", "belém"), ("Natal", "natal"), ("Porto Alegre", "porto"), ("Recife", "recife"), ("Belo Horizonte", "beagá"), ("Rio de Janeiro", "rio")]; ts = [w(k, b) - .15 for _, b in cs]; ci = max(0, sum(t >= a for a in ts) - 1); K = [(0, (BX[cs[ci][0]] + 150, -120, 2. + .1 * (t - ts[ci])))]
    if x == 5: K = [(0, (BX["São Paulo"] + 110, -150, 1.9)), (d, (BX["São Paulo"] + 110, -150, 2.1))]
    if x == 6: K = [(0, (2150, yc - 40, 1.2)), (1., (2150, yc - 50, 2.4)), (d, (2150, yc - 50, 2.7))]
    if x == 7: K = [(0, (2130, -900, .46)), (d, (2130, -700, .46))]
    cx, cy, z = K[0][1]
    for (a, A), (b, B) in zip(K, K[1:]):
        if t >= b: cx, cy, z = B
        elif t >= a: u = io((t - a) / (b - a)); cx, cy, z = [lp(p, q, u) for p, q in zip(A, B)]; break
    f = cl(-cy / 2600); grad(c, mixc("#5EC3F2", "#3E5BD9", f), mixc("#E4F8FF", "#8CC7FF", f))
    c.save(); c.translate(W/2, H/2 + 120); c.scale(z, z); c.translate(-cx, -cy); rq = random.Random(4)
    for i in range(46): nuvem(c, -800 + (rq.uniform(0, 5800) + T * 9) % 5800, rq.uniform(-2900, -260), rq.uniform(.8, 1.9), 170)
    morro(c, -40, 50, 260, "#9ADB84", 1, -1400, 5800, 1600); morro(c, 2, 5, 340, "#6FC356", 2, -1400, 5800, 1600)
    for i in range(0, 52, 10):
        if g > .05: c.drawLine(-1300, -i * 47, 5600, -i * 47, pt("#FFFFFF", 70, True, 4)); [text(c, f"+{i}%", X, -i * 47 - 26, "t", 40, "#FFFFFF", a=170) for X in range(0, 4300, 700)] if i and z < 1 else 0
    if x >= 1 and g > .3 or x > 1:
        c.drawLine(-1300, yc, 5600, yc, pt(RED, 255, True, 7 / max(z, .6))); 
        if z < 1: [placa(c, "LINHA DE CORTE · 50ª VAGA", X, yc, 46, RED, k="t") for X in (700, 3560)]
    vis = W / 2 / z + 150
    FO = {2: ("São José de Ribamar",) if t < w(k, "boa") - .1 else ("Boa Vista",), 3: ("Salvador",), 4: (cs[ci][0],) if x == 4 else (), 5: ("São Paulo",), 6: ("Santo André", "São José dos Campos")}.get(x, ()); veu = False; gz = cl(.75 / z, 1, 1.75)
    for n in sorted(N, key=lambda n: (n in FO, by(n, 1))):
        X = BX[n]; 
        if n in FO and not veu and x > 2: veu = True; c.drawRect(skia.Rect.MakeXYWH(cx - 3000, cy - 2500, 6000, 5000), pt("#16306B", 150 * (cl(t * 2 - .5) if x != 4 else 1)))
        if abs(X - cx) > vis: continue
        cr = N[n]["cres"]; Y = by(n, g) + 7 * math.sin(T * 1.7 + X); inf = g * cl(cr / 50, 0, 1); vivo = n in V1; px = (62 * (1 + .55 * inf) if cr > 2 else 62) * gz * (1.5 if n in FO and x in (3, 4, 5) else 1)
        mur = g if cr < 0 else 0; cz = False; rot = 4 * math.sin(T * 1.3 + X) * g; a = 255
        if caiu > 0 and not vivo: u = caiu - (X % 97) / 200; cz = u > 0; rot += max(0, u) * 160; Y = Y + max(0, u) ** 2 * 900; 
        if Y > 1500: continue
        if g > .02 and cr > 2 and not cz: # balão em cima
            r = (34 + 46 * inf + 10 * g) * gz; yy = Y - px * 1.75 - r; c.drawLine(X, Y - px * 1.1, X, yy + r, pt("#FFFFFF", 220, True, 3)); c.drawOval(skia.Rect.MakeXYWH(X - r * .86, yy - r, r * 1.72, 2 * r), pt(RC[reg(n)])); c.drawOval(skia.Rect.MakeXYWH(X - r * .86, yy - r, r * 1.72, 2 * r), pt("#FFFFFF", 255, True, 4)); c.drawOval(skia.Rect.MakeXYWH(X - r * .5, yy - r * .65, r * .4, r * .55), pt("#FFFFFF", 130))
        elif mur: c.drawOval(skia.Rect.MakeXYWH(X + 34, 2, 46, 16), pt(RC[reg(n)])); c.drawOval(skia.Rect.MakeXYWH(X + 34, 2, 46, 16), pt("#FFFFFF", 255, True, 3))
        boneco(c, n, X, Y, px, T, ("choro" if mur > .5 else ("tenso" if cr < 10.7 and g > .6 else ("festa" if cr > 30 and g > .5 else "feliz"))) if not cz else "uau", rot=rot, sq=.34 * mur, cinza=cz or mur > .8, hat=False, som=Y > -12)
        if n in FO and x in (3, 4, 5): yy = Y - 125 + 6 * math.sin(T * 6); c.drawPath(path([(X - 16, yy - 20), (X + 16, yy - 20), (X, yy)]), pt("#FFFFFF", 255, True, 7)); c.drawPath(path([(X - 16, yy - 20), (X + 16, yy - 20), (X, yy)]), pt(YEL))
        if z > 1.1 and not cz and x != 0: nome(c, n, X, Y + 13 + (abs(hash_(n)) % 2) * (17 if z < 1.7 and Y > -12 else 0), 11 if z > 1.7 else 12)
    c.restore(); hud(c, k, t, "PROVA 1 · BALÃO")
    if x == 0:
        if t < 2.2: c.drawRect(skia.Rect.MakeWH(W, H), pt(INK, 110 * cl((2.2 - t) * 3))); titulo(c, "PROVA 1", "O BALÃO", "balao", t)
        elif t > w(k, "censo"): placa(c, "CENSO 2010  →  CENSO 2022", 1130, 225, 54, BLUE, esc=bk((t - w(k, "censo")) * 3))
        ud = bk((t - w(k, "quem")) * 2.5); ts_, te_ = w(k, "sobe"), w(k, "encolheu"); sb = io((t - ts_) / 1.3); mu = io((t - te_ - .2) / .9)
        if ud > .02:
            yb = 940 - 330 * sb + 10 * math.sin(T * 2); rb = (20 + 105 * io((t - w(k, "quem")) / 2)) * ud
            c.drawLine(520, yb - 330, 520, yb - 380, pt("#FFFFFF", 255, True, 7)); c.drawOval(skia.Rect.MakeXYWH(520 - rb * .86, yb - 380 - 2 * rb, rb * 1.72, 2 * rb), pt(RC["N"])); c.drawOval(skia.Rect.MakeXYWH(520 - rb * .86, yb - 380 - 2 * rb, rb * 1.72, 2 * rb), pt("#FFFFFF", 255, True, 9)); boneco(c, "Boa Vista", 520, yb, 250 * ud, t, "festa" if sb > .1 else "feliz", br=(70, 70) if sb > .1 else None)
            boneco(c, "Natal", 1400, 940, 250 * ud, t, "choro" if mu > .1 else "feliz", sq=.45 * mu, cinza=mu > .7)
        if t > w(k, "sobe"): placa(c, "CRESCEU = SOBE", 940, 400, 54, esc=bk((t - w(k, "sobe")) * 3.5))
        if t > w(k, "encolheu"): placa(c, "ENCOLHEU = MURCHA", 1400, 540, 54, RED, esc=bk((t - w(k, "encolheu")) * 3.5))
    if x == 1 and t < w(k, "encher"): placa(c, "50 SOBEM · 50 CAEM", W/2, 300, 84, esc=bk(t * 3))
    def num(n, t0, X, Y, foto=None, fx=None):
        u = ez((t - t0) * 1.6); v = N[n]["cres"] * u; placa(c, f"{'+' if v > 0 else '−'}{br1(abs(v))}%", X, Y, 120, GREEN if v > 10.7 else RED, sub=n, esc=bk((t - t0) * 3.5))
        if foto: postal(c, f"fotos/{FT[n]}.jpg", *fx, LG[n], rot=3, esc=bk((t - t0 - .15) * 3), z=1.04 + .03 * (t - t0))
    if x == 2: num("São José de Ribamar", 1., 480, 500) if t < w(k, "boa") - .2 else num("Boa Vista", w(k, "boa"), 480, 500)
    if x == 3: num("Salvador", w(k, "salvador"), 1380, 850) ; postal(c, "fotos/salvador.jpg", 1400, 395, 680, LG["Salvador"], 3, bk((t - w(k, "salvador") - .1) * 3), 1.04 + .01 * t) if t > w(k, "salvador") else 0
    if x == 4:
        i = ci; n = cs[i][0]; num(n, ts[i], 1420, 860)
        if n in FT: postal(c, f"fotos/{FT[n]}.jpg", 1420, 400, 670, LG[n], [3, -3][i % 2], bk((t - ts[i]) * 4), 1.04 + .02 * (t - ts[i]))
    if x == 5: num("São Paulo", w(k, "só"), 1420, 860) if t > w(k, "só") else 0; postal(c, "fotos/sao_paulo.jpg", 1420, 400, 670, LG["São Paulo"], -3, bk(t * 3), 1.04 + .01 * t)
    if x == 6:
        for n, X, p in (("Santo André", 470, "dez"), ("São José dos Campos", 1450, "dez")):
            tt = w(k, p, 0 if X < 900 else 1)
            if t > tt: placa(c, "+" + br1(N[n]["cres"], 2) + "%", X, 950, 84, GREEN if X < 900 else RED, sub=n, esc=bk((t - tt) * 3.5))
        if t > w(k, "passou"): placa(c, "PASSOU!", 470, 250, 100, YEL, fc=INK, rot=-5, esc=bk((t - w(k, "passou")) * 4))
    if x == 7 and t > 1.: placa(c, "50 ELIMINADAS", W/2, lp(560, 300, io((t - 2.) * 1.6)), 150, RED, rot=-3, esc=bk((t - 1.) * 4))
    if x == 7:
        for i, (n, p) in enumerate((("São Paulo", "são"), ("Rio de Janeiro", "rio"), ("Salvador", "salvador"), ("Brasília", "brasília"), ("Fortaleza", "fortaleza"))):
            tt = w(k, p)
            if t > tt: boneco(c, n, 300 + i * 330, 1000, 190 * bk((t - tt) * 4), t, "choro", cinza=True); nome(c, n, 300 + i * 330, 1030, 24)
def hash_(s): return sum(ord(a) * (i + 3) for i, a in enumerate(s))
def titulo(c, a, b, ic, t):
    u = bk(t * 2.6); c.save(); c.translate(W/2, H/2); c.scale(max(.01, u), max(.01, u)); rr(c, -620, -210, 1240, 420, 34, GREEN, sh=20); rr(c, -604, -194, 1208, 388, 24, GREEN, 255, 10); c.drawCircle(-420, 0, 150, pt("#FFFFFF")); icone(c, ic, -420, 0, 230, t); text(c, a, -210, -88, "b", 62, YEL, "l"); text(c, b, -210, 50, "b", fitsz(b, "b", 150, 780), "#FFFFFF", "l"); c.restore()
def c_status(c, k, x, t, d):
    grad(c, "#1B4DB1", "#0E2A66"); raio(c, W/2, H/2, 1400, "#FFFFFF", 10, ph=t * .08); V = V1 if x == 0 else V2; nov = F1 if x == 0 else F2
    for i, n in enumerate(V20):
        X = 190 + (i % 5) * 300 - 20; Y = 385 + (i // 5) * 222; r = RC[reg(n)]; viv = n in V; ap = {"Florianópolis": "Floripa"}.get(n, n.split()[0]); tn = w(k, ap) if viv else 99; u = bk((t - i * .02) * 4)
        c.save(); c.translate(X, Y - 70); c.scale(u, u); v = math.exp(-max(0, t - tn) * 2.5) if t > tn else 0; c.scale(1 + .1 * v, 1 + .1 * v); rr(c, -140, -120, 280, 208, 20, mixc(r, "#FFFFFF", .7) if viv else "#5B6784", sh=8)
        if t > tn: rr(c, -140, -120, 280, 208, 20, YEL, 0, 9, YEL)
        boneco(c, n, 0, 42, 104, t, "festa" if t > tn else ("feliz" if viv else "morto"), cinza=not viv, som=False); rr(c, -140, 48, 280, 40, 12, r if viv else "#3B4560"); text(c, n.upper(), 0, 68, "t", fitsz(n.upper(), "t", 24, 262), "#FFFFFF" if viv else "#AEB7C8")
        if not viv: c.drawLine(-50, -95, 50, 30, pt(RED, 230, True, 13)); c.drawLine(50, -95, -50, 30, pt(RED, 230, True, 13))
        c.restore()
    q = 5 if x == 0 else 2; placa(c, "A SUA TÁ VIVA?", 760, 104, 74, esc=bk(t * 3)); hud(c, k, t)
    if t > w(k, "vinte", 0 if x == 0 else 1): tt = w(k, "vinte", 0 if x == 0 else 1); placa(c, f"{q} DE 20", 1690, 600, 92, RED, sub="famosas vivas", esc=bk((t - tt) * 3.5), rot=-3)
# ---- PROVA 2
LN = {}; _l = [n for n in P2]; 
for i, n in enumerate(_l): LN[n] = i * 3 % 7
LN["Petrolina"], LN["Santo André"] = 1.6, 4.85; LN["Joinville"], LN["Florianópolis"] = 2, 4; LN["Tarauacá"] = 3; LN["Manaus"] = 3; LN["Cuiabá"] = 1; LN["Campo Grande"] = 5
def bxx(n): return 1150 * math.sqrt(N[n]["bike"])
def ciclista(c, n, X, Y, px, T, v, hum, cz=False):
    a = T * 9 * v; col = "#7B8494" if cz else mixc(RC[reg(n)], "#14213D", .2); s = px / 100; c.save(); c.translate(X, Y); c.scale(s, s); c.drawOval(skia.Rect.MakeXYWH(-100, -8, 200, 18), pt(INK, 50)); q = lambda cc, wd: pt(cc, 255, True, wd)
    for XX in (-62, 62): c.drawCircle(XX, -38, 38, q("#FFFFFF", 15)); c.drawCircle(XX, -38, 38, q(INK, 8)); [c.drawLine(XX, -38, XX + 35 * math.cos(a + b), -38 + 35 * math.sin(a + b), q("#AEB7C8", 2.5)) for b in (0, 1.57, 3.14, 4.71)]
    for cc, wd in (("#FFFFFF", 17), (col, 10)): c.drawPath(path([(-62, -38), (-26, -84), (40, -84), (4, -38)]), q(cc, wd)); c.drawLine(62, -38, 38, -112, q(cc, wd)); c.drawLine(38, -112, 60, -118, q(cc, wd))
    c.restore(); boneco(c, n, X - 6 * s, Y - 84 * s + 3 * math.sin(T * 9 + X) * v, px * .98, T, hum, (1, 0), br=(-10, -12), pernas=False, som=False, cinza=cz, hat=px > 130)
def c_bici(c, k, x, t, d):
    T = T0[k] + t; ini = T0[I[("bici", 0)]] + w(I[("bici", 0)], "vai"); g = T - ini; kc = I[("bici", 4)]; caiu = T - T0[kc] - w(kc, "passa") if k >= kc else -1; cut = (bxx("Petrolina") + bxx("Santo André")) / 2
    def pos(n): f = bxx(n); v = 620.; u = max(0, g) * v; return min(f, u) if u < f * .8 else f - (f * .2) * math.exp(-(u - f * .8) / (f * .2 + 1))
    def par(n): return pos(n) > bxx(n) * .985
    K = [(0, (0, 1.))]
    if x == 0: tv = w(k, "vai"); K = [(0, (350, .9)), (tv, (350, .9)), (d, (bxx("Serra") * .75, .8))]
    if x == 1: K = [(0, (pos("Joinville") - 250, 1.15)), (d, (bxx("Joinville") - 260, 1.35))]
    if x == 2: K = [(0, (bxx("Tarauacá") - 100, 1.2)), (1., (bxx("Tarauacá") + 130, 1.5)), (d, (bxx("Tarauacá") + 130, 1.65))]
    if x == 3: K = [(0, (bxx("Manaus") + 260, 1.3)), (w(k, "ficou"), (bxx("Manaus") + 260, 1.4)), (w(k, "cuiabá") - .1, (bxx("Cuiabá") + 220, 1.35)), (d, (bxx("Cuiabá") + 220, 1.45))]
    if x == 4: K = [(0, (cut - 60, 1.3)), (1.2, (cut, 1.55)), (w(k, "passa"), (cut, 1.7)), (w(k, "passa") + .9, (cut - 100, .75)), (d, (cut - 100, .75))]
    cx, z = K[0][1]
    for (a, A), (b, B) in zip(K, K[1:]):
        if t >= b: cx, z = B
        elif t >= a: u = io((t - a) / (b - a)); cx, z = lp(A[0], B[0], u), lp(A[1], B[1], u); break
    if x == 1: cx = max(cx, min(bxx("Joinville"), pos("Joinville")) - 260) if not par("Joinville") else cx
    grad(c, "#FFB36B", "#FFE9C7"); c.drawCircle(1400 - cx * .03, 300, 120, pt("#FFF3B0"))
    for m, (col, yy, am, pa) in enumerate((("#E89A6A", 470, 50, .15), ("#C97B63", 520, 34, .3))): c.save(); c.translate(-cx * pa, 0); morro(c, yy, am, 200, col, m, cx * pa - 60, cx * pa + W + 60); c.restore()
    c.save(); c.translate(W/2, 0); pa = .55; ox = cx * pa; rq = random.Random(8)
    for i in range(60):   # prédios e árvores ao fundo
        X = i * 130 - 800 - ox; 
        if abs(X) > W/2 + 200: rq.random(); rq.random(); continue
        h = 90 + 170 * rq.random(); r = rq.random()
        if r < .55: rr(c, X, 600 - h, 90, h + 20, 6, ["#8E5A6B", "#A56B70", "#7A4E68"][i % 3]); [c.drawRect(skia.Rect.MakeXYWH(X + 14 + a * 24, 615 - h + b * 32, 13, 17), pt("#FFD98A", 190)) for a in range(3) for b in range(int(h / 36))]
        else: rr(c, X + 40, 540, 14, 70, 4, "#6B4423"); c.drawCircle(X + 47, 525, 44, pt("#5C9E4A"))
    c.restore()
    c.save(); c.translate(W/2, 830); c.scale(z, z); c.translate(-cx, 0); c.drawRect(skia.Rect.MakeXYWH(cx - 2000, -270 / max(z, 1), 4000, 900), pt("#B5413B"))
    for i in range(8): yl = -210 + i * 62; yl > -262 / max(z, 1) and [c.drawLine(X, yl, X + 50, yl, pt("#FFFFFF", 110, True, 4)) for X in range(int((cx - 1400) // 120) * 120, int(cx + 1400), 120)]
    c.drawRect(skia.Rect.MakeXYWH(-30, -270, 22, 560), pt("#FFFFFF")); xc = cut + 92
    for i in range(22):
        for j in range(3): c.drawRect(skia.Rect.MakeXYWH(xc + j * 11, -268 / max(z, 1) + i * 26, 11, 26), pt("#FFFFFF" if (i + j) % 2 else INK))
    FO = {2: ("Tarauacá",), 3: ("Manaus",) if t < w(k, "cuiabá") - .1 else ("Cuiabá", "Campo Grande")}.get(x, ()); veu = False
    for n in sorted(V1, key=lambda n: (n in FO, LN[n], n)):
        if n in FO and not veu: veu = True; c.drawRect(skia.Rect.MakeXYWH(cx - 2000, -900, 4000, 1600), pt("#3A1420", 165 * cl(t * 2 - .6)))
        X = pos(n); 
        if abs(X - cx) > W / 2 / z + 200: continue
        Y = -165 + LN[n] * 62; viv = n in V2; cz = caiu > .2 and not viv; pa_ = par(n); foc = (x == 4 and n in ("Petrolina", "Santo André")); al = 255
        if x == 4 and not foc and 1. < t < w(k, "passa") + .5: continue
        if foc and z > 1.2: X += (9 if n == "Petrolina" else -9) * cl((z - 1.2) * 4)
        ciclista(c, n, X, Y, 92, T, 0 if pa_ else 1, "choro" if pa_ and not viv else ("festa" if pa_ else "bravo"), cz); 
        if z > 1.05 and not foc: nome(c, n, X, Y + 9, 14)
        if n in FO and t > .8: yy = Y - 205 + 8 * math.sin(T * 6); c.drawPath(path([(X - 20, yy - 26), (X + 20, yy - 26), (X, yy)]), pt("#FFFFFF", 255, True, 9)); c.drawPath(path([(X - 20, yy - 26), (X + 20, yy - 26), (X, yy)]), pt(YEL))
    if z < 1.5 and x in (0, 4): placa(c, "CORTE · 25ª", xc + 10, -330, 38, RED, k="t")
    c.restore(); hud(c, k, t, "PROVA 2 · BICICLETA")
    def num(n, t0, X=500, Y=330): placa(c, br1(N[n]["bike"] * ez((t - t0) * 1.8), 2 if N[n]["bike"] < 2 else 1) + "%", X, Y, 110, GREEN if n in V2 else RED, sub=n, esc=bk((t - t0) * 3.5)) if t > t0 else 0
    if x == 0:
        if t < 2.: c.drawRect(skia.Rect.MakeWH(W, H), pt(INK, 110 * cl((2. - t) * 3))); titulo(c, "PROVA 2", "BICICLETA", "bike", t)
        elif t > w(k, "ciclovia") - .3: postal(c, "fotos/bicicleta_ciclovia.jpg", 420, 330, 420, "foto ilustrativa", -4, bk((t - w(k, "ciclovia") + .3) * 3)); placa(c, "% DE ENDEREÇOS EM RUA", 1060, 250, 48, BLUE, sub="com ciclovia ou faixa sinalizada · Censo 2022", esc=bk((t - w(k, "ciclovia") + .1) * 3))
    if x == 1: num("Joinville", w(k, "treze"), 480, 300); num("Florianópolis", w(k, "floripa"), 1150, 300)
    if x == 2: num("Tarauacá", w(k, "tarauacá"), 480, 300); placa(c, "8º LUGAR!", 1130, 290, 90, YEL, fc=INK, rot=-3, esc=bk((t - w(k, "oitavo")) * 3.5)) if t > w(k, "oitavo") else 0
    if x == 3: num("Manaus", w(k, "menos")) if t < w(k, "cuiabá") - .1 else (num("Cuiabá", w(k, "cuiabá"), 430, 300), num("Campo Grande", w(k, "campo"), 1080, 300))
    if x == 4:
        num("Petrolina", w(k, "petrolina"), 480, 300); num("Santo André", w(k, "santo"), 1360, 300)
        tc = w(k, "centésimo") - .3
        if tc < t < tc + .5: c.drawRect(skia.Rect.MakeWH(W, H), pt("#FFFFFF", 255 * (1 - (t - tc) / .5)))
        if t > tc: placa(c, "POR 1 CENTÉSIMO!", 1520, 850, 62, YEL, fc=INK, esc=bk((t - tc) * 3.5), rot=-2)
# ---- PROVA 3 (contornos em escala real)
SG = next(f for f in UF if f["properties"]["codarea"] == "28")["geometry"]
def silh(c, n, x, y, kmpx, col=None, a=255, lw=6):
    """contorno do município em escala real: kmpx = pixels por km; (x,y) = centro"""
    g = RIG[n]; s = math.sqrt(N[n]["area"]) * kmpx; b = g["b"]; c.save(); c.translate(x, y); c.scale(s, s); c.translate(-g["mx"], -b[1] / 2); c.drawPath(g["path"], pt("#FFFFFF", a, True, lw / s * 2)); c.drawPath(g["path"], pt(col or RC[reg(n)], a)); c.restore()
def grade(c, kmpx, ox=0, oy=0):
    grad(c, "#F4E4C1", "#E8CF9A"); p = pt("#C9A96A", 120, True, 3); g = 50 * kmpx; X = W/2 % g
    while g < 30: g *= 2
    i = 0
    while i * g < W: c.drawLine(W/2 + i * g, 0, W/2 + i * g, H, p); c.drawLine(W/2 - i * g, 0, W/2 - i * g, H, p); c.drawLine(0, H/2 + i * g, W, H/2 + i * g, p); c.drawLine(0, H/2 - i * g, W, H/2 - i * g, p); i += 1
def vivoesc(c, n, x, y, kmpx, t, hum="feliz", cz=False, **q):
    s = math.sqrt(N[n]["area"]) * kmpx; boneco(c, n, x, y, s, t, hum, cinza=cz, norm=False, **q)
def c_terreno(c, k, x, t, d):
    if x == 0:
        grade(c, 3); u = io((t - 2) / .8); rk = P3
        for i, n in enumerate(rk): X = 130 + (i % 9) * 207; Y = 400 + (i // 9) * 290; boneco(c, n, X, Y, 130, t, "tenso" if i % 2 else "bravo"); nome(c, n, X, Y + 24, min(18, fitsz(n.upper(), "t", 18, 140)))
        if t < 2.: c.drawRect(skia.Rect.MakeWH(W, H), pt(INK, 110 * cl((2. - t) * 3))); titulo(c, "PROVA 3", "TAMANHO", "area", t)
        if t > w(k, "sete"): placa(c, "25 ENTRAM · SÓ 7 FICAM", W/2, 560, 100, RED, rot=-2, esc=bk((t - w(k, "sete")) * 3.5))
    elif x == 1:
        km = 13; grade(c, km); vivoesc(c, "Florianópolis", 560, 800, km, t, "festa"); nome(c, "Florianópolis", 560, 850, 34); placa(c, "675 km²", 560, 950, 60, k="t", esc=bk((t - .8) * 3)); tj = w(k, "joinville") - .15
        postal(c, "fotos/florianopolis.jpg", 1330, 520, 720, LG["Florianópolis"], 3, bk((t - .3) * 3)) if t < tj else 0
        if t > tj: u = bk((t - tj) * 3); vivoesc(c, "Joinville", 1330, 800, km * u, t, "festa"); nome(c, "Joinville", 1330, 850, 34); placa(c, "1.128 km²", 1330, 950, 60, k="t", esc=bk((t - tj - .3) * 3))
        placa(c, "MESMA ESCALA", 190, 135, 34, BLUE); hud(c, k, t, "PROVA 3 · TAMANHO"); return
    elif x == 2:
        tt = w(k, "tarauacá") - .25; u = io((t - .15) / .9); km = lp(13, 3.9, u); grade(c, km); tc, ts = w(k, "cabem") - .2, w(k, "sergipe") - .9; X0 = lp(760, 560, io((t - tc + .2) * 1.5))
        v = bk((t - tt) * 2.2); 
        if v > .01: vivoesc(c, "Tarauacá", X0, 820, km * v, t, "bravo" if t < tc else "festa"); nome(c, "Tarauacá", X0, 880, 40); placa(c, "20.169 km²", X0, 985, 76, k="t", esc=bk((t - w(k, "vinte")) * 3)) if t > w(k, "vinte") else 0
        for i, n in enumerate(("Florianópolis", "Joinville")): vivoesc(c, n, lp([560, 1330][i], [1480, 1760][i], u), lp(800, 800, u), km, t, "uau") if t < tc else 0
        if tc < t < ts:
            text(c, "SÃO PAULO ×", 1230, 215, "b", 52, INK); q = int(cl((t - tc) * 9, 1, 13)); text(c, str(q), 1530, 215, "b", 110, RED)
            for i in range(q): uu = bk((t - tc - i / 9) * 4); silh(c, "São Paulo", 1075 + (i % 5) * 166, 400 + (i // 5) * 200, km * max(.01, uu))
        if t >= ts:
            uu = bk((t - ts) * 3); sk = km * 111.; pts = SG["coordinates"][0] if SG["type"] == "Polygon" else SG["coordinates"][0][0]; c.save(); c.translate(1420, 560); c.scale(uu, uu); p = path([((a + 37.45) * sk * .98, -(b + 10.55) * sk) for a, b in pts]); c.drawPath(p, pt("#FFFFFF", 255, True, 14)); c.drawPath(p, pt("#8E7CC3")); text(c, "SERGIPE", 0, 0, "b", 62, "#FFFFFF"); text(c, "estado inteiro", 0, 52, "t", 34, "#FFFFFF"); c.restore()
        placa(c, "MESMA ESCALA", 190, 135, 34, BLUE)
    else:
        km = 2.9; grade(c, km); tp = w(k, "palmas") - .1; X = 0; ks = {"Três Lagoas": "três", "Macapá": "macapá", "Boa Vista": "boa", "Petrolina": "petrolina", "Dourados": "dourados", "Vitória da Conquista": "vitória", "Tarauacá": None, "Palmas": "palmas"}
        Xs = [240, 590, 845, 1045, 1210, 1405, 1572, 1800]; tf = w(k, "fora")
        for i, n in enumerate(P3[:8]):
            tn = 0 if not ks[n] else w(k, ks[n]) - .1; u = bk((t - tn) * 3.5)
            if u < .02: continue
            f = cl((t - tf) * 1.3) if n == "Palmas" else 0; boneco(c, n, Xs[i], 800, max(1, math.sqrt(N[n]["area"]) * km * (.78 if i == 0 else .95) * u), t, "festa" if n != "Palmas" else ("tenso" if not f else "choro"), sq=.25 * f, cinza=f > .1, norm=False)
            if 1: y = 850 + (i % 2) * 62; nome(c, n, Xs[i], y, 23 if n != "Vitória da Conquista" else 16); text(c, f"{i + 1}º", Xs[i], 960 + 0 * i, "b", 46, GREEN if i < 7 else RED)
        c.drawLine(1690, 300, 1690, 1040, pt(RED, 255, True, 8)); text(c, "CORTE", 1690, 275, "b", 34, RED)
        if t > tf: placa(c, "POR 1 POSIÇÃO!", 1130, 215, 76, RED, rot=-3, esc=bk((t - tf) * 3.5))
    hud(c, k, t, "PROVA 3 · TAMANHO")
def c_zero(c, k, x, t, d):
    noite(c, t, "#3A1747"); tf = w(k, "fora") ; tz = w(k, "zero")
    for i, n in enumerate(V20): X = 190 + (i % 10) * 171; Y = 560 + (i // 10) * 340; boneco(c, n, X, Y, 140, t, "choro" if i % 3 else "morto", cinza=True); nome(c, n, X, Y + 24, fitsz(n.upper(), "t", 19, 110), col="#4B5568")
    placa(c, "AS 20 MAIS FAMOSAS", 720, 130, 74, esc=bk((t - w(k, "vinte") + .1) * 3)) if t > w(k, "vinte") - .1 else 0
    if tf < t < tz - .1: placa(c, "TODAS FORA", W/2, 590, 190, RED, rot=-5, esc=bk((t - tf) * 4))
    if t >= tz - .1: c.drawRect(skia.Rect.MakeWH(W, H), pt(INK, 150)); text(c, "0", W/2, 560, "b", 620 * max(.01, bk((t - tz + .1) * 3.5)), YEL, out=INK, ow=22); text(c, "DE 20", W/2, 960, "b", 110, "#FFFFFF")
    hud(c, k, t)
# ---- REPESCAGEM
def c_cabo(c, k, x, t, d):
    T = T0[k] + t
    if x == 0:
        ceu(c, T, "#FFB84D", "#FFF1D0", "#7CCB5E", 830); placa(c, "REPESCAGEM!", W/2, 190, 150, RED, rot=-2, esc=bk((t - w(k, "repescagem") + .1) * 3.5)) if t > w(k, "repescagem") - .1 else 0
        for i, (a, b) in enumerate(REP): X = 200 + i * 380; r = reg(a); [boneco(c, m, X + (j - .5) * 170, 800, 120, t, "festa" if t > w(k, "uma") else "choro", cinza=t < w(k, "repescagem") + .15 * i) for j, m in enumerate((a, b))]; placa(c, RN[r], X, 860, 36, RC[r], esc=bk((t - w(k, "região") - i * .08) * 3)) if t > w(k, "região") else 0
        if t > w(k, "força"): placa(c, "FORÇA = MORADORES", W/2, 980, 64, BLUE, esc=bk((t - w(k, "força")) * 3.5))
        hud(c, k, t); return
    a, b = REP[x - 1]; r = reg(a); pa, pb = N[a]["pop"], N[b]["pop"]; tv = d - 1.25 if x != 5 else w(k, "só"); td = t - tv; cores = {"N": ("#4CAF7A", "#D8F5E0"), "SE": ("#6FA8FF", "#E4EEFF"), "S": ("#F79AB9", "#FFEAF1"), "CO": ("#FFD24D", "#FFF6D6"), "NE": ("#FF9E4D", "#FFEBD6")}[r]; ceu(c, T, cores[0], cores[1], "#8A5A33", 850, mixc(cores[0], INK, .15))
    c.drawOval(skia.Rect.MakeXYWH(W/2 - 210, 880, 420, 120), pt("#5B3A1E")); c.drawOval(skia.Rect.MakeXYWH(W/2 - 180, 895, 360, 84), pt("#6E4726"))
    osc = 26 * math.sin(T * 6) * (1 if td < 0 else 0) + (40 * math.sin(T * 1.9) if x == 5 and td < 0 else 0); pux = -430 * io(td * 1.3) if td > 0 else 0; off = osc + pux; yr = 690
    c.drawLine(330 + off, yr, 1590 + off, yr, pt("#FFFFFF", 255, True, 26)); c.drawLine(330 + off, yr, 1590 + off, yr, pt("#C48A4A", 255, True, 17)); [c.drawLine(340 + i * 34 + off, yr - 7, 352 + i * 34 + off, yr + 7, pt("#8A5A2B", 255, True, 4)) for i in range(37)]; c.drawPath(path([(W/2 + off - 20, yr), (W/2 + off + 20, yr), (W/2 + off, yr + 66)]), pt(RED))
    ho = td > .5; cai = cl((td - .25) * 1.4); boneco(c, a, 430 + off * .5, 930, 330, t, "festa" if ho else "bravo", (1, 0), br=(20, 6) if not ho else None, rot=-9 if td < .4 else 0); boneco(c, b, 1490 + off * (1. if td > 0 else .5) , 930 + 20 * cai, 330, t, "uau" if 0 < td else "bravo", (-1, 0), br=(6, 20), rot=9 - 70 * cai, cinza=td > .9)
    nome(c, a, 430, 1000, 42); nome(c, b, 1490, 1000, 42); n1 = w(k, {1: "dois", 2: "onze", 5: "dois"}.get(x, a.split()[0])); n2 = w(k, {1: "um", 2: "seis", 5: "dois"}.get(x, b.split()[0]), 2 if x == 5 else 0)
    if x == 5: n2 = w(k, "contra", 1) + .3
    for m, tt, X, P in ((a, n1, 430, pa), (b, n2, 1490, pb)):
        if t > tt - .1: placa(c, mil(P * ez((t - tt + .1) * 1.5)), X, 250, 92, RC[r], sub="moradores", esc=bk((t - tt + .1) * 3.5))
    placa(c, RN[r], W/2, 130, 74, esc=bk(t * 4))
    if x == 5 and w(k, "onze") < t < w(k, "fortaleza", 1): placa(c, "SÓ 11.030 DE DIFERENÇA", W/2, 420, 76, YEL, fc=INK, rot=-2, esc=bk((t - w(k, "onze")) * 3.5))
    if td > .45 and (x != 5 or t > w(k, "fortaleza", 1)): placa(c, "VOLTOU!", W/2, 430, 130, GREEN, rot=-5, esc=bk((td - .45) * 3.5 if x != 5 else (t - w(k, "fortaleza", 1)) * 3.5))
    hud(c, k, t)
def c_doze(c, k, x, t, d):
    noite(c, t)
    if x == 0:
        o = V3 + [a for a, _ in REP]; tv = w(k, "cinco")
        for i, n in enumerate(o): X = (190 + i * 257) if i < 7 else 330 + (i - 7) * 315; Y = 550 if i < 7 else 985; u = bk((t - (.2 + i * .1 if i < 7 else tv + (i - 7) * .1)) * 3); boneco(c, n, X, Y, 178 * max(.01, u), t, "feliz" if i < 7 else "bravo"); nome(c, n, X, Y + 28, 24 if len(n) < 14 else 19) if u > .5 else 0
        placa(c, "AS 12 FINALISTAS", 700, 120, 84, esc=bk(t * 3))
    else:
        ts = w(k, "roleta") - .2; placa(c, "MATA-MATA", W/2, 150, 130, RED, rot=-2, esc=bk(t * 3.5)) if t < ts + 9 else 0
        roleta(c, W/2, 640, 330, t * 220, None) if t > ts else [boneco(c, n, 480 + 960 * i, 930, 330, t, "bravo", (1 - 2 * i, 0)) for i, n in enumerate(("São Paulo", "Tarauacá"))]
        if t > w(k, "melhor"): placa(c, "FEZ 2 PONTOS, PASSOU", 1500, 930, 50, BLUE, esc=bk((t - w(k, "melhor")) * 3.5), k="t"); placa(c, "MELHOR DE 3", 420, 930, 70, esc=bk((t - w(k, "melhor")) * 3.5))
    hud(c, k, t)
QS = ["pop", "area", "pib", "arv", "alt", "jovem", "antiga", "leste"]; CQ = ["#FF7A1A", "#18A558", "#E5383B", "#F2B705", "#7B5CD6", "#FF8FB1", "#A5682A", "#2F9BFF"]
def roleta(c, x, y, r, ang, alvo, t=0):
    c.save(); c.translate(x, y); c.drawCircle(6, 14, r + 16, pt(INK, 80)); c.drawCircle(0, 0, r + 16, pt("#FFFFFF")); c.drawCircle(0, 0, r + 8, pt(INK)); c.save(); c.rotate(ang)
    for i, q in enumerate(QS): p = skia.Path(); p.moveTo(0, 0); p.arcTo(skia.Rect.MakeXYWH(-r, -r, 2*r, 2*r), -90 - 22.5 + i * 45, 45, False); p.close(); c.drawPath(p, pt(CQ[i])); c.drawPath(p, pt("#FFFFFF", 255, True, r * .018)); c.save(); c.rotate(i * 45); c.translate(0, -r * .67); c.drawCircle(0, 0, r * .235, pt("#FFFFFF")); icone(c, q, 0, 0, r * .36); c.restore()
    c.restore(); c.drawCircle(0, 0, r * .17, pt("#FFFFFF")); c.drawCircle(0, 0, r * .12, pt(RED)); p = path([(-r * .11, -r * 1.14), (r * .11, -r * 1.14), (0, -r * .86)]); c.drawPath(p, pt("#FFFFFF", 255, True, 10)); c.drawPath(p, pt(RED)); c.restore()
def giro(q, u, sd): i = QS.index(q); fim = -i * 45 + 360 * 4; return fim - (1 - (1 - (1 - u) ** 3)) * 1500 - sd * 0
HID = {(1, 2): ("Fortaleza", "sessenta", 0), (2, 2): ("Boa Vista", "quarenta", 0), (3, 2): ("Tarauacá", "treze", 0), (4, 2): ("São Paulo", "cinquenta", 1), (5, 2): ("Manaus", "seiscentos", 0), (6, 2): ("Curitiba", "trinta", 1), (7, 2): ("Brasília", "cinco", 0), (4, 1): ("São Paulo", "trinta", 0), (7, 1): ("Brasília", "empate", 0)}
def rev(k, j, i, n):
    """instante em que o número da cidade n pode aparecer na prova i do duelo"""
    if j == 9: return w(k, {1: "vinte", 2: "trezentos", 4: "setenta"}[S[k][1]]) if (S[k][1], n) in ((1, "Petrolina"), (2, "Petrolina"), (4, "Petrolina")) else (w(k, "sessenta") if S[k][1] == 4 else 0)
    if (j, i, n) == (7, 1, "Tarauacá"): return w(k, "vinte", 0)
    h = HID.get((j, i)); return w(k, h[1], h[2]) if h and h[0] == n else 0
CEN = [("#F7A072", "#9BD1E5"), ("#FFC371", "#F5B5CF"), ("#7BC8A4", "#FFE08A"), ("#FFDF6B", "#8FD19E"), ("#8FD19E", "#9CC2FF"), ("#FFB48A", "#7BC8A4"), ("#F7A072", "#F5B5CF"), ("#FFDF6B", "#7BC8A4"), ("#9CC2FF", "#7BC8A4"), ("#F79256", "#5E8BFF")]
def visual(c, q, a, b, us, uw, t, win):
    """a prova acontecendo: devolve deslocamento dos pés e escala de cada lado"""
    XS = (430, 1490); m = max(abs(val(a, q)), abs(val(b, q))); R_ = []; 
    for i, n in enumerate((a, b)):
        v = abs(val(n, q)); f = v / m; X = XS[i]; dy = 0; e = 1.; u = us[i]
        if q == "alt": h = 24 + 235 * f * ez(u); dy = -h; e = lp(1, .72, ez(u)); c.drawPath(path([(X - 250, 965), (X - 130, 955 - h), (X + 130, 955 - h), (X + 250, 965)]), pt("#FFFFFF", 255, True, 12)); c.drawPath(path([(X - 250, 965), (X - 130, 955 - h), (X + 130, 955 - h), (X + 250, 965)]), pt("#7C8AA8")); c.drawPath(path([(X - 250, 965), (X - 130, 955 - h), (X - 60, 955 - h), (X - 110, 965)]), pt("#98A6C2"))
        if q == "arv":
            k_ = 10
            for j in range(k_):
                XX = X - 330 + j * 73; on = j < round(v / 10); g = bk((u * 1.5 - j * .05) * 2); YY = 830 - (j % 2) * 46
                if g > .02: rr(c, XX - 7, YY - 20 * g, 14, 60, 4, "#7A4A21"); c.drawCircle(XX, YY - 52 * g, 42 * g, pt("#2E9E4F" if on else "#C9B79A")); c.drawCircle(XX - 12, YY - 64 * g, 11 * g, pt("#7ED957" if on else "#DCCDB5"))
        if q == "pop":
            k_ = max(1, round(90 * f)); rq = random.Random(i + 3)
            for j in range(int(k_ * ez(u))): XX = X - 360 + (j * 53 % 720); YY = 700 + (j % 5) * 38; col = mixc(RC[reg(n)], "#FFFFFF" if j % 2 else INK, .3); c.drawCircle(XX, YY - 24, 13, pt(col)); rr(c, XX - 16, YY - 10, 32, 50, 14, col)
        if q == "pib":
            k_ = max(1, round(13 * f * ez(u))); 
            for j in range(k_): XX = X + (255 if i == 0 else -255); YY = 940 - j * 26; c.drawOval(skia.Rect.MakeXYWH(XX - 72, YY - 20, 144, 46), pt("#C98A00")); c.drawOval(skia.Rect.MakeXYWH(XX - 72, YY - 30, 144, 46), pt("#FFD23F")); c.drawOval(skia.Rect.MakeXYWH(XX - 72, YY - 30, 144, 46), pt("#8A5A00", 255, True, 4))
        if q == "area": e = lp(1, max(.22, math.sqrt(f)) * 1.12, ez(u))
        R_.append((dy, e))
    return R_
def palco(c, j, T):
    if j == 1:   # praia
        ceu(c, T, "#48B8E8", "#D6F4FF", "#F6DFA6", 850, "#2F9E6E"); c.drawRect(skia.Rect.MakeXYWH(0, 700, W, 130), pt("#1C93C9")); [c.drawLine(X0 + 30 * math.sin(T + i), 725 + i % 3 * 34, X0 + 90 + 30 * math.sin(T + i), 725 + i % 3 * 34, pt("#FFFFFF", 130, True, 6)) for i, X0 in enumerate(range(0, W, 150))]; morro(c, 840, 10, 300, "#F6DFA6", T * .3); return
    if j == 2:   # savana à noite com refletores
        noite(c, T, "#0F6B6B"); return
    if j == 3:   # mata
        ceu(c, T, "#2FA084", "#D9F5D0", "#4E9B47", 850, "#1F6B4A"); rq = random.Random(2)
        for i in range(26): X = i * 78 + rq.uniform(-20, 20); h = rq.uniform(150, 330); rr(c, X - 9, 860 - h, 18, h, 4, "#5B3A1E"); c.drawCircle(X, 860 - h, rq.uniform(55, 90), pt(["#2E8B4E", "#3BA35D", "#1F7A45"][i % 3]))
        c.drawRect(skia.Rect.MakeXYWH(0, 850, W, 240), pt("#4E9B47")); return
    if j == 4:   # cidade no fim de tarde
        grad(c, "#FF9E6D", "#FFE3B8"); c.drawCircle(960, 560, 210, pt("#FFF0B0", 200)); rq = random.Random(6)
        for i in range(24): h = rq.uniform(160, 480); X = i * 84 - 20; rr(c, X, 870 - h, 78, h, 5, ["#6B4A7A", "#85557E", "#563C6B"][i % 3]); [c.drawRect(skia.Rect.MakeXYWH(X + 12 + a * 21, 885 - h + b_ * 34, 12, 18), pt("#FFD98A", 200 if (i * 7 + a * 3 + b_ * 5) % 4 else 40)) for a in range(3) for b_ in range(int(h / 38))]
        c.drawRect(skia.Rect.MakeXYWH(0, 860, W, 230), pt("#4A3B5C")); return
    if j == 5:   # serra
        ceu(c, T, "#8FB8FF", "#F3F7FF", "#7CCB5E", 860, "#5B8FB0"); c.drawPath(path([(-100, 870), (420, 380), (900, 870)]), pt("#8C9AB8")); c.drawPath(path([(420, 380), (320, 475), (390, 455), (430, 500), (480, 450), (525, 485)]), pt("#FFFFFF")); c.drawPath(path([(900, 870), (1480, 440), (2050, 870)]), pt("#7C8AA8")); morro(c, 850, 12, 300, "#7CCB5E", 1); return
    if j == 7:   # estádio em chamas de cor
        noite(c, T, "#A12A3A"); raio(c, W/2, 560, 1400, "#FFC629", 34, ph=T * .2); return
    A, B = CEN[j]; c.drawRect(skia.Rect.MakeWH(W, H), pt(B)); c.drawPath(path([(0, 0), (1060, 0), (860, H), (0, H)]), pt(A)); c.save(); c.clipPath(path([(0, 0), (1060, 0), (860, H), (0, H)])); raio(c, 430, 640, 1300, "#FFFFFF", 40, ph=T * .12); c.restore(); c.save(); c.clipPath(path([(1060, 0), (W, 0), (W, H), (860, H)])); raio(c, 1490, 640, 1300, "#FFFFFF", 40, ph=-T * .12); c.restore(); c.drawLine(1060, -10, 860, H + 10, pt("#FFFFFF", 255, True, 14))
    c.drawPath(path([(0, 950), (W, 950), (W, H), (0, H)]), pt(INK, 40))
def c_duelo(c, k, j, t, d, P=None, alvo=2, pre=(0, 0), modo=None):
    T = T0[k] + t; a, b = DU[j]; P = ptos(j) if P is None else P; qs = QT[k]; pt0 = pre; 
    if j == 9: noite(c, T, "#5B2A86"); c.save(); c.clipPath(path([(1060, 0), (W, 0), (W, H), (860, H)])); c.drawRect(skia.Rect.MakeWH(W, H), pt("#2F7BFF", 90)); c.restore(); c.save(); c.clipPath(path([(0, 0), (1060, 0), (860, H), (0, H)])); c.drawRect(skia.Rect.MakeWH(W, H), pt("#FF7A1A", 90)); c.restore(); c.drawLine(1060, -10, 860, H + 10, pt("#FFFFFF", 200, True, 10))
    else: palco(c, j, T)
    s = [pre[0], pre[1]]; cur = None; lastw = None; lt = -9
    SP_ = .95 if j != 9 else .9; SP_ = qs[0][1] + VOFF - w(k, "roleta") + .2 if j == 9 and qs and len(P) == 1 and P[0][0] == "leste" else SP_
    for i, (q, tp_, win) in enumerate(P):
        q0 = qs[i][1] + VOFF
        if t >= q0 - SP_: cur = (i, q, q0, tp_, win)
        if t >= tp_: s[0 if win == a else 1] += 1; lastw, lt = win, tp_
    fim = (max(s) >= alvo and j != 9) or (j == 9 and max(s) >= 3); tf = t - lt; R_ = [(0, 1.), (0, 1.)]; u = 0
    if cur:
        i, q, q0, tp_, win = cur; u = cl((t - q0) / .9)
        if t > q0 - .05 and q != "leste": us = [cl((t - max(q0, rev(k, j, i, m) - .15)) / .9) for m in (a, b)]; R_ = visual(c, q, a, b, us, 0, t, win)
    if j == 7 and not cur: visual(c, "pop", a, b, [cl((t - w(k, "dois")) / 1.5), cl((t - w(k, "quarenta")) / 1.5)], 0, t, None) if t > w(k, "dois") else 0
    for i, n in enumerate((a, b)):
        X = (430, 1490)[i]; dy, e = R_[i]; sgn = 1 if i == 0 else -1; hum = "bravo"; rot = 0; cz = False; dx = 0; sq = 0
        if tf < .5 and lastw: 
            if lastw == n: dx = sgn * 70 * math.sin(cl(tf / .5) * math.pi); hum = "festa"
            else: dx = -sgn * 60 * math.sin(cl(tf / .5) * math.pi); hum = "uau"; rot = -sgn * 14 * math.sin(cl(tf / .5) * math.pi)
        elif lastw and not fim: hum = "festa" if lastw == n and tf < (1.3 if j != 9 else 9) else ("tenso" if s[1 - i] == alvo - 1 and s[i] < alvo else "bravo")
        if fim and tf > .25:
            g = DU_G[j]; 
            if n == g: hum = "festa"; dy += -60 * abs(math.sin(t * 5)) * (q != "alt")
            else: uu = cl((tf - .25) * 1.1); dx = -sgn * 900 * uu * uu; dy += -260 * math.sin(uu * 2.6); rot = -sgn * 300 * uu; cz = True; hum = "uau"
        ent = bk(t * 2.2 - .15 * i) if j != 9 else 1; X = X - sgn * 700 * (1 - ent) if modo is None else X
        boneco(c, n, X + dx, 955 + dy, 330 * e, t, hum, (sgn, 0), rot=rot, cinza=cz)
        if not cz: nome(c, n, X, 1022, 38 if len(n) < 15 else 32)
        for z in range(alvo if cur or j == 9 or fim else 0): XX = X + (z - (alvo - 1) / 2) * 62; on = s[i] > z; ww = on and lastw == n and z == s[i] - 1; rs = 24 * (1 + .8 * math.exp(-max(0, tf) * 5) if ww else 1); c.drawCircle(XX, 262, rs + 6, pt("#FFFFFF")); c.drawCircle(XX, 262, rs, pt(YEL if on else "#8A93A3")); text(c, "★", XX, 262, "t", 0.1) if 0 else 0
    if cur:
        i, q, q0, tp_, win = cur
        if t < q0 + .05: uu = cl((t - q0 + SP_) / (SP_ - .1)); roleta(c, W/2, 590, 250 * bk((t - q0 + SP_) * 5), giro(q, uu, i), q)
        else:
            if q == "leste": sol(c, a, b, cl((t - q0) / max(.6, tp_ - q0 - .05)), 560, 430, 15.2)
            z = bk((t - q0) * 4); wn = NQ[q]; placa(c, wn, W/2, 120, 62 if len(wn) < 14 else 48, esc=z, sub=SQ[q]); 
            if q != "leste": c.save(); c.translate(W/2, 330); c.scale(z, z); c.drawCircle(0, 0, 92, pt("#FFFFFF")); icone(c, q, 0, 0, 140, t); c.restore()
            for n, X in ((a, 430), (b, 1490)):
                vis = t > q0 + .25; 
                if vis: gw = t >= tp_ and win == n; col = GREEN if gw else (INK if t < tp_ else "#7B8494"); rv = rev(k, j, i, n); placa(c, fmt(n, q) if t >= rv - .1 else "?", X, 165, 60, col, k="t", esc=bk((t - (q0 + .25 if t < rv - .1 or not rv else rv - .1)) * 4) * (1 + .12 * math.exp(-max(0, t - tp_) * 4) if gw else 1))
    elif j != 9 or modo == "abre":
        c.save(); c.translate(W/2, 560); z = bk((t - .35) * 3); c.scale(max(.01, z), max(.01, z)); text(c, "VS", 0, 0, "b", 190, RED, out="#FFFFFF", ow=16); c.restore()
        if j in (1, 2): placa(c, "RELÂMPAGO!", W/2, 800, 84, YEL, fc=INK, rot=-4, esc=bk((t - .1) * 3.5))
        if j == 7:
            for m, p_, X in ((a, "dois", 430), (b, "quarenta", 1490)):
                tt = w(k, p_) - .1
                if t > tt: placa(c, mil(N[m]["pop"] * ez((t - tt) * 1.3)), X, 190, 104, RC[reg(m)] if m != a else "#C98A00", sub="moradores", esc=bk((t - tt) * 3.5))
        elif j < 9 and a in FT and t > .5: postal(c, f"fotos/{FT[a]}.jpg", 330, 190, 430, LG[a], -4, bk((t - .5) * 3))
        if j < 9 and j != 7 and b in FT and t > .5: postal(c, f"fotos/{FT[b]}.jpg", 1590, 190, 430, LG[b], 4, bk((t - .7) * 3)) 
    if fim and j != 9 and tf > .5: placa(c, f"{DU_G[j].upper()} PASSA!", W/2 + (130 if DU_G[j] == DU[j][0] else -130), 560, 72, RED if j == 7 else GREEN, rot=-3, esc=bk((tf - .5) * 3.5))
    if j == 7 and fim and tf < .35: c.drawRect(skia.Rect.MakeWH(W, H), pt("#FFFFFF", 220 * (1 - tf / .35)))
    fs = "MATA-MATA · 12 → 6" if j < 6 else ("MATA-MATA · 6 → 3" if j < 9 else "GRANDE FINAL"); hud_d(c, k, t, fs)
def hud_d(c, k, t, fs):
    n = len(vivos(k, t)); s = f"{fs}  ·  VIVAS: {n}"; wd = tw(s, "t", 26) + 40; rr(c, W/2 - wd/2, 1026, wd, 44, 12, GREEN, 255, 4); text(c, s, W/2, 1048, "t", 26, "#FFFFFF")
def sol(c, a, b, u, yy, cx_h, s, big=False, cx=W/2):
    """mapa com a linha do nascer do sol vindo do leste (direita) para o oeste"""
    la, lb = N[a]["lon"], N[b]["lon"]; l1 = max(la, lb); ini = -33.0; lon = lp(ini, l1 - .6, io(u)) if u < 1 else l1 - .6
    R_ = 15 * s * 1.5; c.save()
    if not big: q = skia.Path(); q.addCircle(cx, yy + 20, 285); c.drawCircle(cx, yy + 20, 300, pt("#FFFFFF")); c.clipPath(q, doAntiAlias=True); c.drawRect(skia.Rect.MakeWH(W, H), pt("#123A6B"))
    brasil(c, s, cx, yy, sh=False, col="#3C5A8A"); xl, _ = proj(lon, 0, s, cx, yy); c.save(); c.clipRect(skia.Rect.MakeLTRB(xl, 0, W, H)); c.drawRect(skia.Rect.MakeWH(W, H), pt("#FFD98A")); brasil(c, s, cx, yy, sh=False, col="#8FD14F"); c.restore()
    c.drawLine(xl, -200, xl, H + 200, pt("#FFD23F", 90, True, 44 + 22 * math.sin(u * 60 + T_[0] * 7))); c.drawLine(xl, 0, xl, H, pt("#FF9F1C", 255, True, 9)); c.drawLine(xl, 0, xl, H, pt("#FFF3B0", 255, True, 3))
    for n in (a, b):
        X, Y = proj(N[n]["lon"], N[n]["lat"], s, cx, yy); on = N[n]["lon"] >= lon
        if big: boneco(c, n, X, Y, 130, u * 9, "festa" if on else "tenso", (1, 0), br=(70, 70) if on else None); nome(c, n, X - 10, Y + 24, 24)
        else: c.drawCircle(X, Y, 15, pt("#FFFFFF")); c.drawCircle(X, Y, 10, pt(RED if on else INK)); text(c, n.upper() if n.split()[0] != "Vitória" else "CONQUISTA", X, Y + 30, "t", 21, INK if on else "#FFFFFF")
    c.restore()
def c_seis(c, k, x, t, d):
    noite(c, t, "#1F5F8B")
    for i, n in enumerate(("Petrolina", "Curitiba", "Brasília", "Tarauacá", "São Paulo", "Manaus")): tt = w(k, n.split()[0]); u = bk((t - tt + .1) * 3.5); X = 190 + i * 308; boneco(c, n, X, 840, max(1, 245 * u), t, "festa" if t - tt < .8 else "bravo", br=(60, 60) if t - tt < .6 else None) if u > .02 else 0; nome(c, n, X, 890, 31) if u > .5 else 0
    placa(c, "12 VIRARAM 6", 700, 150, 104, esc=bk(t * 3)); hud(c, k, t)
    if t > w(k, "quem"): placa(c, "QUEM LEVA?", W/2, 1000, 72, YEL, fc=INK, esc=bk((t - w(k, "quem")) * 3.5))
def c_tres(c, k, x, t, d):
    noite(c, t, "#7A1F5C"); o = ["São Paulo", "Petrolina", "Tarauacá"]; X3 = (360, 960, 1560)
    if x == 0:
        sub = {"São Paulo": "caiu na 1ª prova e voltou", "Petrolina": "passou por 1 centésimo", "Tarauacá": "43 mil moradores"}
        for i, n in enumerate(o):
            tt = w(k, n.split()[0]) - .1; u = bk((t - tt) * 3)
            if u < .02: continue
            boneco(c, n, X3[i], 850, 350 * u, t, "bravo" if i < 2 else "feliz"); nome(c, n, X3[i], 915, 46); text(c, sub[n], X3[i], 985, "t", 36, "#FFFFFF")
        if t > w(k, "abacaxi"): postal(c, "fotos/abacaxi.jpg", 1260, 205, 430, "abacaxi · foto ilustrativa", 4, bk((t - w(k, "abacaxi")) * 3), fx=.7); placa(c, "ATÉ 15 KG", 1680, 205, 70, YEL, fc=INK, esc=bk((t - w(k, "quinze")) * 3.5)) if t > w(k, "quinze") else 0
        placa(c, "SOBRARAM 3", 560, 130, 104, esc=bk(t * 3)); hud_d(c, k, t, "SEMIFINAL"); return
    q0 = QT[k][0][1] + VOFF; tf = w(k, "acabou"); yr = {"São Paulo": ("1554", w(k, "mil", 0)), "Petrolina": ("1870", w(k, "mil", 1)), "Tarauacá": ("1913", w(k, "mil", 2))}
    for i, n in enumerate(o):
        f = cl((t - tf - .6) * .9) if i == 2 else 0; boneco(c, n, X3[i] + f * 560, 900, 310, t, ("feliz" if i == 2 else "festa") if t > tf else "tenso", anda=t * 9 if f else 0, br=(20, 80 + 20 * math.sin(t * 12)) if f or (i == 2 and t > tf) else None); nome(c, n, X3[i], 945, 42) if not f else 0
        if t > yr[n][1] - .1: placa(c, yr[n][0], X3[i], 300, 96, (GREEN if i < 2 else RED) if t > tf else INK, esc=bk((t - yr[n][1] + .1) * 3.5))
    if q0 - 1.5 < t < q0 + .05: roleta(c, W/2, 560, 320 * bk((t - q0 + 1.5) * 4), giro("antiga", cl((t - q0 + 1.5) / 1.4), 0), "antiga")
    elif t >= q0: placa(c, "IDADE DA CIDADE", W/2, 105, 66, sub="a mais nova sai", esc=bk((t - q0) * 4))
    else: placa(c, "A PIOR SAI", W/2, 200, 110, RED, esc=bk(t * 3))
    if t > tf + .3: placa(c, "TCHAU, TARAUACÁ! VALEU!", W/2, 1036, 42, YEL, fc=INK, esc=bk((t - tf - .3) * 3)); confete(c, t - tf, 60, 3, 190)
    else: hud_d(c, k, t, "SEMIFINAL")
def c_final(c, k, x, t, d):
    if x == 0:
        if t < w(k, "maior") - .2: noite(c, t, "#5B2A86"); raio(c, W/2, H/2, 1400, "#FFFFFF", 24, ph=t * .3); placa(c, "GRANDE FINAL", W/2, 540, 200, RED, rot=-2, esc=bk(t * 3)); return
        c_duelo(c, k, 9, t, d, [], 3, modo="abre"); tr = w(k, "rio") - .5
        if t > w(k, "sertão") - .2 and t < w(k, "agora"): postal(c, "fotos/petrolina.jpg", 430, 215, 520, LG["Petrolina"], -3, bk((t - w(k, "sertão") + .2) * 3))
        if t > w(k, "maior") and t < w(k, "agora"): postal(c, "fotos/sao_paulo.jpg", 1490, 215, 520, LG["São Paulo"], 3, bk((t - w(k, "maior")) * 3))
        if t > w(k, "melhor"): placa(c, "MELHOR DE 5", W/2, 300, 92, YEL, fc=INK, esc=bk((t - w(k, "melhor")) * 3.5))
        return
    pre = {1: (0, 0), 2: (0, 1), 3: (0, 2), 4: (1, 2), 5: (2, 2)}[x]; P = [ptos(9)[x - 1]]
    if x < 5:
        c_duelo(c, k, 9, t, d, P, 3, pre, modo="x")
        if t > P[0][1] + .3: s = [pre[0] + (P[0][2] == "Petrolina"), pre[1] + (P[0][2] == "São Paulo")]; placa(c, f"{s[0]} × {s[1]}", W/2, 590, 190, INK, esc=bk((t - P[0][1] - .3) * 3.5))
        if x == 2 and t > w(k, "falta"): placa(c, "FALTA 1 PONTO!", 1490, 400, 64, RED, rot=3, esc=bk((t - w(k, "falta")) * 3.5))
        return
    q0 = QT[k][0][1] + VOFF
    if t < q0 + .1: c_duelo(c, k, 9, t, d, P, 3, pre, modo="x"); placa(c, "ÚLTIMA PROVA", W/2, 110, 92, RED, esc=bk(t * 3)); return
    grad(c, "#0B1F4B", "#1D3F7A"); ta = w(k, "vence"); u = cl((t - ta) / (d - ta)) * .80; zz = 1 + .07 * io((t - q0) / (d - q0)); c.save(); c.translate(1150, 420); c.scale(zz, zz); c.translate(-1150, -420); sol(c, "Petrolina", "São Paulo", u, 560, 0, 42 if 0 else 46, True, cx=760); c.restore(); placa(c, "MAIS A LESTE", 400, 100, 64, sub="vale a longitude no mapa", esc=bk((t - q0) * 4)); placa(c, "2 × 2", 1700, 110, 90, INK)
def c_campea(c, k, x, t, d):
    T = t if x == 0 else t + 9
    if x == 0 and t < .75:
        grad(c, "#0B1F4B", "#1D3F7A"); sol(c, "Petrolina", "São Paulo", .80 + .2 * ez(t / .5), 560, 0, 46, True, cx=760); 
        if t > .45: c.drawRect(skia.Rect.MakeWH(W, H), pt("#FFFFFF", 255 * (t - .45) / .3))
        return
    grad(c, "#FFD23F", "#FF8A2B"); raio(c, W/2, 620, 1400, "#FFFFFF", 70, ph=T * .25)
    if x == 0:
        boneco(c, "Petrolina", W/2, 1040 - 30 * abs(math.sin(t * 5)), 450, t, "festa", br=(75, 75)); confete(c, t + 1, 220); placa(c, "PETROLINA", W/2, 130, 150, esc=bk((t - .75) * 3)); placa(c, "CAMPEÃ!", 1560, 560, 110, RED, rot=7, esc=bk((t - w(k, "campeã")) * 3.5)) if t > w(k, "campeã") else 0; placa(c, "3 × 2", 350, 560, 120, INK, rot=-6, esc=bk((t - 1.4) * 3))
        if t < 1.: c.drawRect(skia.Rect.MakeWH(W, H), pt("#FFFFFF", 255 * (1 - (t - .75) / .25)))
    else:
        tm = w(k, "nove") - .3; postal(c, "fotos/petrolina.jpg", 1330, 480, 960, LG["Petrolina"], 2, bk(t * 3), 1.03 + .012 * t); postal(c, "fotos/manga.jpg", 1330, 480, 960, "manga · foto ilustrativa", -2, bk((t - tm) * 3), 1.03) if t > tm else 0; boneco(c, "Petrolina", 400, 960, 400, t, "festa", br=(30, 60)); nome(c, "Petrolina", 400, 1015, 44)
        if t > w(k, "nove"): placa(c, "9 DE CADA 10 MANGAS", 1330, 950, 74, RED, sub="exportadas pelo Brasil saem do Vale do São Francisco", esc=bk((t - w(k, "nove")) * 3.5))
        confete(c, T, 90, 4)
ABR = {"São José dos Campos": "S. José Campos", "São José do Rio Preto": "S. J. Rio Preto", "São Bernardo do Campo": "São Bernardo", "Jaboatão dos Guararapes": "Jaboatão", "Campos dos Goytacazes": "Campos (RJ)", "Vitória da Conquista": "V. da Conquista", "São José de Ribamar": "S. J. Ribamar", "Nossa Senhora do Socorro": "N. S. Socorro", "Aparecida de Goiânia": "Ap. de Goiânia", "São João de Meriti": "S. J. de Meriti", "Duque de Caxias": "D. de Caxias", "Laranjal do Jari": "Lar. do Jari", "Juazeiro do Norte": "Juaz. do Norte", "Campina Grande": "C. Grande (PB)", "Feira de Santana": "Feira de S.", "Belo Horizonte": "B. Horizonte"}
RPS = [a for a, _ in REP]
GR = [("BALÃO", [n for n in P1[50:] if n not in RPS], "balao", RED), ("BICICLETA", [n for n in F2 if n not in RPS], "bike", BLUE), ("TAMANHO", list(F3), "area", "#B5179E"), ("MATA-MATA", [n for n in ("São Paulo", "Tarauacá", "Curitiba", "Brasília", "Manaus", "Três Lagoas", "Fortaleza", "Boa Vista", "Dourados", "Macapá", "Vitória da Conquista")], "vs", INK)]
assert sum(len(g[1]) for g in GR) == 99
def c_cta(c, k, x, t, d):
    fimc = x == 1 and t > d - 5.
    if fimc:
        tt = t - d + 5; grad(c, "#0B7A4B", "#07472D"); raio(c, W/2, 500, 1400, "#FFFFFF", 14, ph=t * .1)
        for i, n in enumerate(("Tarauacá", "Petrolina", "São Paulo")): boneco(c, n, 220 + i * 250, 940, 210 + 50 * (i == 1), t, "festa", br=(50, 80 + 15 * math.sin(t * 10)))
        placa(c, "SE INSCREVE!", 480, 250, 96, RED, esc=bk(tt * 3)); placa(c, "DOMINGO TEM MAIS", 480, 420, 60, BLUE, esc=bk((tt - .2) * 3)); rr(c, 1010, 180, 800, 450, 24, "#FFFFFF", 40, 6); text(c, "PRÓXIMO VÍDEO", 1410, 405, "b", 50, "#FFFFFF", a=170)
        text(c, "Dados: IBGE (Censos 2010 e 2022, PIB dos Municípios 2023, áreas e malhas)", 1410, 740, "t", 22, "#FFFFFF"); text(c, "Fotos: Pixabay (autores na descrição) · Desenhos: Rankeado BR", 1410, 780, "t", 22, "#FFFFFF")
        for i, s in enumerate(CREDM): text(c, s, 1410, 830 + i * 32, "t", 20, "#FFFFFF", a=220)
        return
    grad(c, "#FFF8E8", "#FFE7B3"); XS = [(24, 900, 4), (938, 464, 2), (1416, 480, 2), (1416, 480, 2)]; Y0 = [150, 150, 150, 610]; RH = [72, 72, 42, 52]
    for g, (tt, ns, ic, col) in enumerate(GR):
        x0, wd, cols = XS[g]; y0 = Y0[g]; rows = math.ceil(len(ns) / cols); h = [906, 906, 444, 446][g]; tn = w(I[("cta", 0)], ["balão", "bicicleta", "tamanho", "mata"][g]); hi = x == 0 and t > tn and t < tn + 1.1
        u = bk((t - g * .12) * 3) if x == 0 else 1; c.save(); c.translate(x0 + wd/2, y0 + h/2); q = max(.01, u) * (1.02 if hi else 1); c.scale(q, q); c.translate(-wd/2, -h/2); rr(c, 0, 0, wd, h, 20, "#FFFFFF", sh=8, ow=7, oc=YEL if hi else col); rr(c, 0, 0, wd, 62, 20, col); text(c, f"CAIU: {tt}", wd/2, 32, "b", 32, "#FFFFFF")
        rh = (h - 76) / rows; cw = wd / cols
        for i, n in enumerate(ns): X = (i // rows) * cw; Y = 70 + (i % rows) * rh + rh/2; bs = min(rh * .62, 44); boneco(c, n, X + 34, Y + bs * .62, bs, t, "feliz", hat=False, som=False, pernas=False); nn = ABR.get(n, n); text(c, nn, X + 58, Y, "t", fitsz(nn, "t", 23, cw - 62), INK, "l")
        c.restore()
    placa(c, "ONDE A SUA CAIU?" if x == 0 else "QUAL PROVA SALVARIA A SUA?", W/2, 76, 62, esc=bk(t * 3)); 
CREDM = json.load(open("musica.json"))["creditos"] if os.path.exists("musica.json") else []
CEN_F = dict(gancho=c_gancho, regras=c_regras, escolha=c_escolha, todas=c_todas, balao=c_balao, status=c_status, bici=c_bici, terreno=c_terreno, zero=c_zero, cabo=c_cabo, doze=c_doze, duelo=c_duelo, seis=c_seis, tres=c_tres, final=c_final, campea=c_campea, cta=c_cta)
def troca_cena(c, u, sd):
    """cortina de placas de estrada: fecha (u<0) e abre (u>0)"""
    k = 1 - abs(u); col = [GREEN, BLUE, YEL, RED][sd % 4]
    for i in range(6): h = H / 6; v = cl(k * 1.5 - i * .08); wd = (W + 200) * v; X = -100 if u < 0 else W + 100 - wd; c.drawRect(skia.Rect.MakeXYWH(X, i * h - 1, wd, h + 2), pt(mixc(col, "#FFFFFF" if i % 2 else INK, .1)))
NOVA = {i for i in range(1, len(S)) if S[i][0] != S[i - 1][0] or S[i][0] in ("duelo",) or (S[i][0] == "cabo" and i > I[("cabo", 1)] - 1)} - {I[("campea", 0)]}
def quadro(c, k, t):
    T_[0] = t; d = DU_[k]; c.save(); CEN_F[S[k][0]](c, k, S[k][1], t, d); c.restore(); X = .2
    if k in NOVA and t < X: troca_cena(c, t / X, k)
    if k + 1 in NOVA and t > d - X: troca_cena(c, (t - d) / X, k + 1)
