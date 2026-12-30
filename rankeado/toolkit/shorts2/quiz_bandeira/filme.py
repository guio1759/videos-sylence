# QUIZ DA BANDEIRA em papel recortado. python3 filme.py folha 0,1,5 x.png | python3 filme.py i n  -> p{i}.mp4
import json, math, random, subprocess, sys, numpy as np, skia
from arte import *
from scipy.io import wavfile
T = json.load(open(AQ + "/tempo.json")); I, VD, DT = T["ini"], T["vd"], T["dur"]; WD = json.load(open(AQ + "/words.json"))
def w(k, p, f=0): return I[k] + next(x[1 + f] for x in WD[k] if x[0].lower().startswith(p))
QS, RS = ["q1", "q2", "q3", "q4", "q5"], ["r1", "r2", "r3", "r4", "r5"]
CD = [I[q] + VD[q] for q in QS]; RV = [I[r] for r in RS]   # começo dos 3 s e revelação
CORT = [I[q] - .12 for q in QS] + [I["fim"] - .12]          # rasgos de papel
env = np.zeros(int(DT * QPS) + 30)
for k in I:
    x = wavfile.read(f"{AQ}/v/{k}.wav")[1].astype(float); n = 44100 // QPS; a = int(I[k] * QPS)
    for i in range(len(x) // n): env[a + i] = max(env[a + i], np.sqrt((x[i * n:(i + 1) * n] ** 2).mean()))
env /= np.percentile(env[env > 0], 95)
def boca(t): v = env[min(len(env) - 1, int(t * QPS + .01))]; return 0 if v < .1 else 1 if v < .38 else 2 if v < .75 else 3
def bal(t, a, f=1., s=0): return a * math.sin(t * f * 2 * math.pi + s)
_pic = {}
def cache(nome, fn):    # cenário parado vira imagem
    if nome not in _pic: s = skia.Surface(W + 80, H + 80); c = s.getCanvas(); c.translate(40, 40); fn(c); _pic[nome] = s.makeImageSnapshot()
    return _pic[nome]
def bota(c, nome, fn, dx=0, dy=0): c.drawImage(cache(nome, fn), -40 + dx, -40 + dy)
def onda(y, amp, per, fase=0, base=H + 60): return poli([(-60, base)] + [(x, y + amp * math.sin(x / per * 2 * math.pi + fase)) for x in range(-60, W + 80, 20)] + [(W + 60, base)])
def chao(c, cols, y=1640):
    for i, k in enumerate(cols): pap(c, torto(onda(y + i * 62, 16, 520 - i * 90, i * 2.1), 60, 2, i + 3), k, 12)
def raios(c, a, b, cx=W / 2, cy=860, n=14):
    c.drawRect(skia.Rect.MakeXYWH(-40, -40, W + 80, H + 80), P(a)); pap(c, ret(-40, -40, W + 80, H + 80, 0, 1, 0), a, 0, 0)
    for i in range(n): x, y = 2 * math.pi * i / n, 2 * math.pi * (i + .5) / n; pap(c, torto(poli([(cx, cy), (cx + 1700 * math.cos(x), cy + 1700 * math.sin(x)), (cx + 1700 * math.cos(y), cy + 1700 * math.sin(y))]), 80, 2.5, i), b, 8, .5)
def nuvem(c, x, y, s, col="#FFFFFF"):
    q = circ(x, y, 60 * s)
    for dx, dy, r in ((-75, 18, 45), (72, 16, 50), (-30, -30, 46), (35, -26, 52)): q = skia.Op(q, circ(x + dx * s, y + dy * s, r * s), skia.PathOp.kUnion_PathOp)
    q = skia.Op(q, ret(x - 120 * s, y + 10 * s, 242 * s, 52 * s, 24 * s, 1, 0), skia.PathOp.kUnion_PathOp); pap(c, q, col, 12 * s)
def cartao(c, x, y, ww, hh, col, rot=0., sc=1., e=9, seed=1):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); pap(c, ret(-ww / 2, -hh / 2, ww, hh, 6, seed), col, e)
def etiqueta(c, s, x, y, sz=54, bg="#FFF8E4", col="#22163A", rot=0., sc=1., k="b", pad=26):
    if sc < .02: return
    ww = tw(s, k, sz); cartao(c, x, y, ww + pad * 2, sz * 1.25, bg, rot, sc, 7, len(s)); c.drawString(s, -ww / 2, sz * .345, F(k, sz), P(col)); c.restore()
def carimbo_x(c, x, y, s, a=1.):
    with At(c, x, y, s, -8):
        for r in (45, -45): c.save(); c.rotate(r); pap(c, ret(-105, -19, 210, 38, 4, 3), "#E5322D", 9); c.restore()
# ---------- timer: a tesoura corta a tira
def tira(c, t, t0, y=1330, dur=3.0, ent=None):
    ent = t0 - .9 if ent is None else ent
    if t < ent or t > t0 + dur + .5: return
    u = bk((t - ent) / .3, 1.4); k = cl((t - t0) / dur); fora = cl((t - t0 - dur) / .4); x0, x1 = 140, 960; sx = x0 + (x1 - x0) * k; dx0 = (1 - u) * 1100
    for lado in (-1, 1):
        c.save(); c.translate(dx0, fora ** 2 * 700 * (1 if lado > 0 else .8)); c.rotate(lado * fora * 9, 540, y)
        for parte in ((0,) if k <= 0 else (1,) if k >= 1 else (0, 1)):
            c.save()
            if parte == 0: c.clipRect(skia.Rect.MakeLTRB(sx, y - 90 if lado < 0 else y, 1100, y if lado < 0 else y + 110)); off = 0; r = 0
            else: c.clipRect(skia.Rect.MakeLTRB(0, y - 140, sx + 2, y + 160)); off = lado * 9; r = lado * min(2.2, k * 3)
            if parte: c.rotate(r, sx, y); c.translate(0, off); c.clipRect(skia.Rect.MakeLTRB(0, y - 140 if lado < 0 else y, sx + 2, y if lado < 0 else y + 160))
            pap(c, ret(x0, y - 46, x1 - x0, 92, 6, 4), "#FFD93B", 9)
            for i, n in enumerate("321"):
                cx = x0 + (x1 - x0) * (i + .5) / 3; on = t0 + i * dur / 3 <= t < t0 + (i + 1) * dur / 3; sz = 96 if on else 76; c.drawString(n, cx - tw(n, "b", sz) / 2, y + sz * .345, F("b", sz), P("#E5322D" if on else "#22163A"))
            c.restore()
        c.restore()
    if k < 1 and u > .9:
        for x in range(int(sx) + 100, x1 - 8, 34): c.drawLine(x, y, x + 17, y, P("#22163A", 170, 4))
    if fora < 1: tesoura(c, sx - 26 + fora * 500 - dx0, y, 1.12, 4 + 13 * abs(math.sin((t - t0) * 9)) if 0 < k < 1 else 13, 0)
# ---------- varal de bandeirinhas (placar)
CB = ["#F2562E", "#1F6FE0", "#FFC21F", "#E0469B", "#22A65A"]
def varal(c, t, ent):
    if t < ent[0] - .3: return
    d = (1 - ez((t - ent[0] + .3) / .3)) * -250; fy = lambda x: 112 + 38 * (1 - ((x - 540) / 600) ** 2) + d
    q = skia.Path(); q.moveTo(-20, fy(-20)); [q.lineTo(x, fy(x)) for x in range(0, W + 40, 20)]; c.save(); c.translate(3, 7); c.drawPath(q, P("#160b22", 70, 5)); c.restore(); c.drawPath(q, P("#FFF8E4", 255, 6))
    for i in range(5):
        u = bk((t - ent[i]) / .3, 2.6)
        if u <= .02: continue
        x = 150 + i * 195; ok = t >= RV[i]; g = cl((t - RV[i]) / .35); vir = abs(math.cos(math.pi * g)) if 0 < g < 1 else 1; agora = I[QS[i]] <= t < RV[i]
        with At(c, x, fy(x) - 4, u * (1.12 if agora else 1), bal(t, 4, .5, i * 1.3), u * (1.12 if agora else 1)):
            c.scale(max(.05, vir), 1); pap(c, torto(poli([(-58, 0), (58, 0), (58, 138), (0, 102), (-58, 138)]), 40, 1.5, i), CB[i] if g > .5 else "#D9B27C", 9)
            if g > .5: visto(c, -3, 58, 1.35)
            else: c.drawString(str(i + 1), -tw(str(i + 1), "b", 82) / 2, 86, F("b", 82), P("#22163A"))
            c.drawPath(ret(-7, -16, 14, 38, 3, 1, 0), P("#A8743E"))
# ---------- balão com a fala
def blocos(k):
    L, b = [], []
    for z in WD[k]:
        b.append(z); n = sum(len(q[0]) + 1 for q in b)
        if z[0][-1] in "!?.:" or (z[0][-1] == "," and n > 10) or n > 34: L.append(b); b = []
    b and L.append(b); return L
BL = [(k, b, I[k] + b[0][1]) for k in I for b in blocos(k)][1:]   # a 1ª frase já é o título
def balao(c, t, tx=250, ty=1535, y=1548):
    at = None
    for i, (k, b, t0) in enumerate(BL):
        fim = min(I[k] + VD[k] + (.45 if k[0] != "q" else 2.99), BL[i + 1][2] if i + 1 < len(BL) else 99)
        if t0 - (0 if k[0] == 'r' else .06) <= t < fim: at = (k, b, t0)
    if not at: return
    k, b, t0 = at; sz, mx = 60, 625; lin, x = [[]], 0
    for z in b:
        a = tw(z[0] + " ", "r", sz)
        if x + a > mx and lin[-1]: lin.append([]); x = 0
        lin[-1].append(z); x += a
    ww = max(sum(tw(z[0] + " ", "r", sz) for z in l) for l in lin) + 60; hh = len(lin) * 68 + 44; u = .86 + .14 * bk((t - t0 + .06) / .2, 2.5); X = 350 + ww / 2; r = random.Random(int(t0 * 100)).uniform(-1.4, 1.4)
    with At(c, X, y, u, r):
        q = skia.Op(ret(-ww / 2, -hh / 2, ww, hh, 26, 2, 1.6), poli([(-ww / 2 + 30, -10), (tx - X, ty - y), (-ww / 2 + 30, 34)]), skia.PathOp.kUnion_PathOp); pap(c, q, "#FFFDF5", 11)
        for j, l in enumerate(lin):
            lw = sum(tw(z[0] + " ", "r", sz) for z in l) - tw(" ", "r", sz); xx = -lw / 2; yy = -hh / 2 + 22 + 34 + j * 68 + sz * .345
            for z in l:
                on = I[k] + z[1] - .04 <= t < I[k] + z[2] + .06; a = tw(z[0] + " ", "r", sz)
                if on: c.drawPath(ret(xx - 7, yy - 50, a, 62, 10, 1, 0), P("#FFD93B"))
                c.drawString(z[0], xx, yy, F("r", sz), P("#22163A")); xx += a
NEU = "#A9A89C"    # letras cinza até a rodada da cor (não entregar a resposta)
# ================= CENAS
def titulo(c, t, t0, l1, l2=None, dest=None, y=338, sz=118, sai=99):
    if t > sai: return
    letras(c, l1, 540, y if l2 else y + 24, sz, dt=t0, t=t, dest=dest if dest and dest in l1 else None, seed=3)
    if l2: letras(c, l2, 540, y + 108, sz, dt=t0 + .2, t=t, dest=dest if dest and dest in l2 else None, seed=5)
TEU, TCI, TTR, TVA = w("ini", "eu"), w("ini", "são"), w("ini", "três"), w("ini", "valendo")
def c_ini(c, t):
    bota(c, "ini", lambda c: (raios(c, "#F2654B", "#F87F5F"), chao(c, ["#2AA79B", "#1C8A86", "#14706F"])))
    ab = math.sin(math.pi * cl((t - .35) / 1.15)) if t < 1.5 else 0; k = io((t - TCI + .15) / .35); m = (47 + 5 * max(0, 1 - t / .2)) * (1 - k * .32); y = 900 - k * 270 + bal(t, 5, .4)
    fora = TEU - .05 < t
    with At(c, 540, y, 1, -3 + bal(t, 1.5, .35) + k * 3): bandeira(c, m, t, ab, zs=2.3, brilho=1, buraco="PA" if fora else None, col=NEU, rot=-16 + 16 * math.sin(t * 5.2)); fora and c.drawPath(estrela(228 / 210 * m, -228 / 210 * m, .34 * m), P("#0F2766"))
    if t < TCI + .1:
        s = (1 + .1 * max(0, 1 - t / .15)) * (1 - ez((t - TCI + .1) / .2))
        if s > .02:
            with At(c, 540, 400, s, 0): c.translate(-540, -400); letras(c, "VOCÊ CONHECE MESMO", 540, 292, 118, seed=1); letras(c, "A BANDEIRA DO BRASIL?", 540, 420, 132, seed=2, dest="BRASIL?")
    if t > TCI:
        u = bk((t - w("ini", "cinco") + .05) / .28); 
        if u > .02:
            cartao(c, 540, 1010, 700, 150, "#FFF8E4", -2, u); letras(c, "5 PERGUNTAS", 0, 0, 116, "#22163A", e=3, maxw=610, dest="5", cd="#E5322D"); c.restore()
        u = bk((t - TTR + .05) / .28)
        if u > .02: cartao(c, 540, 1185, 700, 130, "#FFD93B", 1.5, u); letras(c, "3 SEGUNDOS CADA", 0, 0, 96, "#22163A", e=3, maxw=620, dest="3", cd="#E5322D"); c.restore(); u > .9 and tesoura(c, 215 + 660 * io((t - TTR - .2) / .9), 1262, 1., 14 * abs(math.sin(t * 10)))
    if t > TVA - .05:
        u = bk((t - TVA + .05) / .22, 3)
        with At(c, 540, 860, u, -6): pap(c, estrela(0, 0, 560, .82, 0, 18), "#E5322D", 18); letras(c, "VALENDO!", 0, 0, 230, "#FFF8E4", maxw=820, e=10)
def mastro(c, x, y0, y1): pap(c, ret(x - 9, y0, 18, y1 - y0, 6, 2, 0), "#8A6240", 7); pap(c, circ(x, y0 - 6, 17), "#FFC21F", 6)
def c1(c, t):
    def f(c):
        pap(c, ret(-40, -40, W + 80, H + 80, 0, 1, 0), "#7CCBEF", 0, 0); pap(c, onda(620, 30, 700, 1), "#96D9F5", 8); pap(c, onda(1050, 34, 620, 3), "#B4E6F8", 8); chao(c, ["#6DBE4B", "#4FA53F", "#3A8A38"], 1600)
    bota(c, "c1", f); nuvem(c, 880 - t * 9 % 300, 560, 1.); nuvem(c, 170 + t * 7 % 200, 1000, .8); t0 = I["q1"]; rv = RV[0]
    titulo(c, t, t0, "QUAL É A CERTA?", dest="CERTA?", sai=rv + .1)
    if t > rv + .1: titulo(c, t, rv + .1, "A FAIXA DESCE!", dest="DESCE!")
    m = 28.5
    for i, (mx, y, lt) in enumerate(((150, 640, "A"), (360, 1070, "B"))):
        u = bk((t - t0 - .15 - i * .22) / .4, 1.5); X = mx + 9 + 10 * m
        if u < .02: continue
        c.save(); c.translate((1 - u) * (-700 if i == 0 else 800), 0); mastro(c, mx, y - 222, 1720)
        c.save(); c.translate(mx, y); c.rotate(bal(t, 1.1, .45, i * 2)); c.skew(0, .022 * math.sin(t * 2.6 + i)); c.translate(X - mx, 0)
        if i == 0: g = bk((t - rv - .55) / .5, 1.6) if t > rv + .55 else 0; bandeira(c, m, t, 0, zs=1.7, col=NEU, rot=-31.8 * (1 - g), lift=26 * math.sin(math.pi * cl((t - rv - .55) / .5)))
        else: bandeira(c, m, t, 0, zs=1.7, col=NEU)
        c.restore()
        falou = t > w("q1", "sobe" if i == 0 else "desce") - .05; s = 1 + (.25 * max(0, 1 - (t - w("q1", "sobe" if i == 0 else "desce")) / .4) if falou else 0)
        with At(c, X + (300 if i == 0 else -300), y - 150, s, -6 + i * 12): pap(c, circ(0, 0, 58), "#FFF8E4" if t < rv or i == 0 else "#22A65A", 10); letras(c, lt, 0, 0, 96, "#22163A" if t < rv or i == 0 else "#FFFFFF", e=2)
        if t > rv:
            if i == 0 and t < rv + .6: carimbo_x(c, X, y, bk((t - rv) / .18, 3))
            if i == 1: s = bk((t - rv - .05) / .25, 3); (s > .02) and (lambda: (c.save(), c.translate(X + 262, y - 150), c.scale(s, s), pap(c, circ(0, 0, 66), "#22A65A", 11), visto(c, -4, 4, 1.7), c.restore()))()
        c.restore()
    if t > rv + 1.: u = io((t - rv - 1.) / .5); flecha(c, 470, 985, 870, 1090, u)
def flecha(c, x0, y0, x1, y1, u, col="#E5322D"):
    if u < .05: return
    a = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0) * u
    with At(c, x0, y0, 1, math.degrees(a)): pap(c, poli([(0, -13), (L - 48, -13), (L - 48, -40), (L, 0), (L - 48, 40), (L - 48, 13), (0, 13)]), col, 9)
CR = {"1": "#FF9F43", "2": "#F2562E", "3": "#2FB574", "4": "#3C8DF0", "5": "#E0469B"}
_ex = [p for e in D["estados"].values() for p in e["p"]]; _x0, _x1, _y0, _y1 = min(p[0] for p in _ex), max(p[0] for p in _ex), min(p[1] for p in _ex), max(p[1] for p in _ex); ME = 800 / (_y1 - _y0)
def mp(p, cx=540, cy=880): return (cx + (p[0] - (_x0 + _x1) / 2) * ME, cy + (p[1] - (_y0 + _y1) / 2) * ME)
SIG = list(EST)
def c2(c, t):
    def f(c):
        pap(c, ret(-40, -40, W + 80, H + 80, 0, 1, 0), "#4B2E83", 0, 0)
        for i, r in enumerate((980, 800, 640, 500)): pap(c, torto(circ(540, 850, r), 70, 5, i), ("#573696", "#6540A8", "#744BBB", "#8459CC")[i], 14)
        chao(c, ["#F2A03D", "#E5862A", "#CC6E1E"])
    bota(c, "c2", f); t0, rv = I["q2"], RV[1]; g = cl((t - rv) / .45)
    n = int(27 * cl((t - rv + .1) / 1.35)) if t > rv else 0
    if t < rv: titulo(c, t, t0, "QUANTAS ESTRELAS?", dest="QUANTAS")
    else: letras(c, f"{max(1, n)} ESTRELAS" if n < 27 else "27 ESTRELAS!", 540, 375, 150 if n >= 27 else 136, dest=str(max(1, n)), seed=2)
    m = 118; ent = bk((t - t0) / .4, 1.4); y = 850 + (1 - ent) * 900 + 1300 * io((g - .15) / .85); rot = bal(t, 2, .3)
    if g < 1:
        with At(c, 540, y, 1 - .3 * g, rot): disco(c, m, t, zs=1.75, com_faixa=True, e=16, col=NEU, brilho=1.3, some=SIG if t > rv else ())
    if t > rv:
        for i, (sg, e) in enumerate(D["estados"].items()):
            u = bk((t - rv - .12 - i * .018) / .3, 1.8)
            if u > .02: x, y2 = mp(e["c"]); c.save(); c.translate(x, y2 + (1 - min(1, u)) * 500); c.scale(u, u); c.translate(-x, -y2); pap(c, poli([mp(p) for p in e["p"]]), CR[e["r"]] if sg != "DF" else "#FFF8E4", 7); c.restore()
        for i, sg in enumerate(sorted(SIG, key=lambda z: z == "DF")):
            x, yy, gz = EST[sg]; a = (540 + x * m, 850 + yy * m); b = mp(D["estados"][sg]["c"]); u = io((t - rv - .1 - i * .035) / .5); r = 24 + 10 * math.sin(math.pi * u); df = sg == "DF" and t > w("r2", "distrito") - .05
            X, Y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - 160 * math.sin(math.pi * u)
            if df: q = 1 + .5 * abs(math.sin((t - w("r2", "distrito")) * 5)); r = 30 * q; X, Y = b
            with At(c, X, Y, 1, u * 360): pap(c, estrela(0, 0, r), "#FFFDF0" if not df else "#FFD93B", 5, .3)
        if t > w("r2", "distrito") - .05: etiqueta(c, "DISTRITO FEDERAL", 790, 1310, 50, "#FFD93B", rot=-3, sc=bk((t - w("r2", "distrito") + .05) / .25)); b = mp(D["estados"]["DF"]["c"]); c.drawLine(b[0] + 16, b[1] + 30, 760, 1272, P("#FFD93B", 255, 7))
    elif t > t0 + .8:     # lupa passeando
        x, yy = 540 + 230 * math.sin(t * 1.5), 880 + 210 * math.cos(t * 2.1); u = ez((t - t0 - .8) / .3); 
        with At(c, x, yy + (1 - u) * 900, 1, 0): c.save(); c.rotate(-38); pap(c, ret(-15, 118, 30, 170, 10, 1), "#8A3B1E", 10); c.restore(); pap(c, skia.Op(circ(0, 0, 126), circ(0, 0, 100), skia.PathOp.kDifference_PathOp), "#FFC21F", 12); c.drawPath(circ(0, 0, 100), P("#FFFFFF", 38))
def c3(c, t):
    def f(c):
        pap(c, ret(-40, -40, W + 80, H + 80, 0, 1, 0), "#FFC928", 0, 0); pap(c, torto(circ(540, 820, 650), 80, 4, 2), "#2A50B8", 16); pap(c, torto(circ(540, 820, 570), 80, 4, 3), "#1F3F9A", 12); r = random.Random(4)
        for i in range(16): a = r.uniform(0, 6.28); d = r.choice((350, 430, 500, 545)); 820 + d * .9 * math.sin(a) > 1010 and pap(c, estrela(540 + d * math.cos(a), 820 + d * .9 * math.sin(a), r.uniform(14, 30)), "#FFFDF0", 4, 0)
        chao(c, ["#1EA25A", "#178A4B", "#10733D"])
    bota(c, "c3", f); t0, rv = I["q3"], RV[2]
    if t < rv + .1: titulo(c, t, t0, "QUE COR SÃO", "AS LETRAS?", dest="COR", sz=112)
    else: letras(c, "VERDE!", 540, 385, 200, "#FFF8E4", dt=rv + .1, t=t, e=9)
    for j, (pal, y, sz, wd) in enumerate((("ORDEM E", 640, 190, 800), ("PROGRESSO", 880, 190, 960))):
        u = bk((t - t0 - .15 - j * .15) / .4, 1.4)
        if u < .02: continue
        with At(c, 540 + (1 - u) * (-1100 if j == 0 else 1100), y, 1, (2.2 if j == 0 else 3) + bal(t, .6, .4, j)):
            hh = 214; q = skia.Path(); q.moveTo(-wd / 2 - 40, -hh / 2 - 14); q.quadTo(0, -hh / 2 + 22, wd / 2 + 40, -hh / 2 - 14); q.lineTo(wd / 2 + 40, hh / 2 - 14); q.quadTo(0, hh / 2 + 22, -wd / 2 - 40, hh / 2 - 14); q.close(); pap(c, torto(q, 60, 1.5, j), BRAN, 16)
            tot = tw(pal, "f", sz) + 6 * len(pal); esc = min(1, (wd - 30) / tot); X = -tot * esc / 2
            for i, ch in enumerate(pal):
                q, a, cap = glifo(ch, "f", sz); a += 6; cx = X + a * esc / 2; X += a * esc
                if ch == " ": continue
                g = cl((t - rv - .12 - (i + j * 7) * .045) / .3); vv = abs(math.cos(math.pi * g)); cor = "#0E8A43" if g > .5 else "#D8CBB4"
                with At(c, cx, 0 + 8 * (1 - (2 * cx / wd) ** 2) - 24 * math.sin(math.pi * g), esc * max(.06, vv), 0, esc): c.translate(-(a - 6) / 2, cap / 2); pap(c, q, cor, 8 if g > .5 else 4); (g <= .5) and c.drawPath(q, P("#8D7B5E", 255, 4))
    for i, (lt, nm, cor) in enumerate((("A", "PRETO", "#26222E"), ("B", "AZUL", "#2C6BEA"), ("C", "VERDE", "#12A150"))):
        k = ("preto", "azul", "verde")[i]; tk = w("q3", k) - .06; u = bk((t - tk) / .3, 2.2); cai = ez((t - rv) / .5) if t > rv and i < 2 else 0
        if u < .02: continue
        x = 220 + i * 320; pul = -60 * abs(math.sin((t - rv) * 7)) * max(0, 1 - (t - rv) / 1.4) if i == 2 and t > rv else 0; e = 1.18 if i == 2 and t > rv else 1
        with At(c, x, 1160 + pul + cai * 900, u * e, cai * (-60 if i == 0 else 60)):
            pap(c, ret(-115, -78, 230, 160, 22, i), "#F3EEE2", 12); pap(c, ret(-126, -104, 252, 44, 10, i + 3), "#CFC6B2", 7); q = skia.Path(); q.moveTo(-110, -86); q.lineTo(110, -86); q.lineTo(110, -20); q.quadTo(88, 26, 66, -18); q.quadTo(40, -34, 20, 6); q.quadTo(-6, 34, -30, -14); q.quadTo(-60, -34, -78, 2); q.quadTo(-98, 14, -110, -30); q.close(); pap(c, q, cor, 6)
            s = f"{lt} {nm}"; sz = 58; c.drawString(s, -tw(s, "b", sz) / 2, 66, F("b", sz), P("#22163A"))
    if t > rv:   # respingos verdes
        r = random.Random(9); q = t - rv
        for i in range(26):
            a, v = r.uniform(-2.6, -.5), r.uniform(500, 1300); x = 860 + v * math.cos(a) * q; y = 1090 + v * math.sin(a) * q + 1100 * q * q
            if y < 1700: pap(c, circ(x, y, r.uniform(9, 24)), r.choice(("#12A150", "#0E8A43", "#3CC878")), 5)
def silh(c, sg, x, y, s, col, e=8, sc=1.):
    ps = D["estados"][sg]["p"]; X = [p[0] for p in ps]; Y = [p[1] for p in ps]; k = s / max(max(X) - min(X), max(Y) - min(Y)); a, b = (max(X) + min(X)) / 2, (max(Y) + min(Y)) / 2; pap(c, poli([(x + (p[0] - a) * k * sc, y + (p[1] - b) * k * sc) for p in ps]), col, e)
M4, C4 = 93, (540, 812); HX, HY = C4[0] + 228 / 210 * M4, C4[1] - 228 / 210 * M4
def c4(c, t):
    def f(c):
        pap(c, ret(-40, -40, W + 80, H + 80, 0, 1, 0), "#0F8E93", 0, 0)
        for i in range(9): pap(c, torto(onda(170 + i * 175, 38, 360, i * 1.7), 60, 2, i), mix("#17A3A6", "#0C7A83", i / 9), 9)
        chao(c, ["#F47C9B", "#E25C81", "#C9476D"])
    bota(c, "c4", f); t0, rv = I["q4"], RV[3]
    if t < rv + .1: titulo(c, t, t0, "DE QUEM É ESSA?", dest="QUEM")
    else: letras(c, "PARÁ!", 540, 365, 160, dt=rv + .1, t=t, dest="PARÁ!", e=9)
    u = bk((t - t0) / .4, 1.3)
    with At(c, C4[0], C4[1] + (1 - u) * 1200, 1, 0):
        pap(c, circ(0, 0, 3.72 * M4), "#FFD21F", 16); disco(c, M4, t, zs=1.7, e=10, brilho=.5, buraco="PA")
        q = 1 + .16 * math.sin(t * 7)
        if t < rv + .42:
            c.save(); c.translate(HX - C4[0], HY - C4[1]); c.drawPath(estrela(0, 0, 46), P("#0C1E52")); p = P("#FFD93B", 255, 7); p.setPathEffect(skia.DashPathEffect.Make([22, 14], t * 40)); c.drawCircle(0, 0, 74 * q, p); c.drawString("?", -tw("?", "b", 62) / 2, 22, F("b", 62), P("#FFD93B")); c.restore()
        if t > w("r4", "distrito") - .1:
            p = P("#FF6F9C", 255, 8); c.drawCircle(0, 575 / 210 * M4, 34 * q, p); etiqueta(c, "DF", 118, 575 / 210 * M4 + 10, 56, "#FF6F9C", "#FFFFFF", 4, bk((t - w("r4", "distrito") + .1) / .22))
    for i, (sg, nm) in enumerate((("DF", "DF"), ("SP", "SÃO PAULO"), ("PA", "PARÁ"))):
        u = bk((t - t0 - 1.3 - i * .2) / .28, 2); g = cl((t - rv) / .5)
        if u < .02: continue
        x, y, sc, rot = 200 + i * 340, 1218, u, (-3, 1.5, 3)[i]
        if t > rv: y += (1100 * g * g if i < 2 else 0); rot += (0 if i == 2 else (-40 + i * 80) * g); sc = u * (1 + .42 * bk((t - rv) / .4)) if i == 2 else u; x += (540 - x) * io((t - rv) / .4) if i == 2 else 0; y += 60 * io((t - rv) / .4) if i == 2 else 0
        cartao(c, x, y, 318, 112, "#22A65A" if i == 2 and t > rv else "#FFF8E4", rot, sc, 10, i); silh(c, sg, -108, 0, 78, ("#E5322D", "#1F6FE0", "#F2A03D")[i], 4); c.restore()
        with At(c, x, y, sc, rot): s = "ABC"[i]; cc = "#FFFFFF" if i == 2 and t > rv else "#22163A"; c.drawString(s, -58, 30, F("b", 80), P("#E5322D" if cc == "#22163A" else "#FFFFFF")); z = min(70, 70 * 145 / tw(nm, "b", 70)); c.drawString(nm, 0, z * .36, F("b", z), P(cc))
def c5(c, t):
    t0, rv = I["q5"], RV[4]; d = io((t - rv - .05) / .7); N = lambda a, b: mix(a, b, d)
    c.drawColor(C(N("#0E1440", "#58B9EE")))
    for i, r in enumerate((900, 720, 540, 380)): pap(c, torto(circ(540, 1130, r), 90, 5, i), N(("#131B52", "#1A2566", "#22307B", "#2B3C90")[i], ("#74C8F2", "#96D7F6", "#BCE6FA", "#FFE9A8")[i]), 12)
    SL = bk((t - rv - .05) / .8, 1.1)   # sol sobe / lua desce
    if d < 1: 
        with At(c, 860, 610 + d * 900, 1, -12): pap(c, skia.Op(circ(0, 0, 84), circ(38, -18, 74), skia.PathOp.kDifference_PathOp), "#FFF3C4", 10)
    if d > 0:
        with At(c, 560 + 280 * SL, 1500 - 890 * SL, .84, t * 14): pap(c, estrela(0, 0, 215, .78, 0, 16), "#FF9F1F", 14)
        with At(c, 560 + 280 * SL, 1500 - 890 * SL, .84, 0): pap(c, circ(0, 0, 146), "#FFCB2E", 8)
    m, u = 128, ez((t - t0) / .5)
    for i, (sg, (x, y, gz)) in enumerate(EST.items()):
        X, Y = 540 + x * m * 1.08, 800 + y * m * .92 - (1 - bk((t - t0 - i * .02) / .3)) * 260; b = 1 + .22 * math.sin(t * 5 + i * 2)
        with At(c, X, Y, b, 8 * math.sin(t * 3 + i)): pap(c, estrela(0, 0, 13 + (5 - gz) * 5.5), "#FFFDF0", 5, .2)
    # baía e Pão de Açúcar (sem Cristo: é 1889)
    pap(c, torto(poli([(-60, 1500), (-60, 1300), (90, 1235), (210, 1290), (330, 1215), (470, 1300), (600, 1330), (640, 1500)]), 50, 3, 2), N("#1B2A5E", "#4C9A63"), 12)
    q = skia.Path(); q.moveTo(600, 1500); q.cubicTo(640, 1330, 690, 1160, 790, 1160); q.cubicTo(880, 1160, 900, 1330, 935, 1385); q.cubicTo(985, 1330, 1040, 1320, 1140, 1370); q.lineTo(1140, 1500); q.close(); pap(c, torto(q, 40, 2.5, 5), N("#101B45", "#2F7D4E"), 16)
    for i in range(3): pap(c, torto(onda(1405 + i * 62, 13, 190 + i * 30, i * 2 + t * (1.2 if i % 2 else -1.2)), 60, 1, i), N(("#1D3C86", "#19347A", "#142B69")[i], ("#2FA8C9", "#2296BB", "#1784AB")[i]), 10)
    bx = 200 + (t - t0) * 26
    with At(c, bx + 250, 1400, 1, bal(t, 4, .5)): pap(c, poli([(-56, 0), (56, 0), (36, 32), (-38, 32)]), "#C9552F", 7); pap(c, poli([(-4, -8), (-4, -104), (52, -8)]), N("#C9C3DA", "#FFFFFF"), 6); pap(c, poli([(-12, -8), (-12, -86), (-46, -8)]), N("#A8A2C4", "#FFE27A"), 6)
    pap(c, torto(onda(1640, 14, 480, 1), 60, 2, 3), N("#D9A24A", "#F6CF7A"), 12); pap(c, torto(onda(1730, 14, 430, 3), 60, 2, 4), N("#BC8636", "#E8B758"), 10)
    if t < rv + .1: titulo(c, t, t0, "ESSE CÉU É DE", "DIA OU NOITE?", dest="DIA OU NOITE?", sz=112)
    else: letras(c, "DE DIA!", 540, 385, 190, dt=rv + .1, t=t, e=9, col="#FFF8E4", dest="DIA!", cd="#FFD93B")
    for i, (nm, k) in enumerate((("A  DIA", "dia,"), ("B  NOITE", "noite"))):
        u = bk((t - w("q5", k) + .06) / .28, 2.2) * (1 - ez((t - rv) / .2) if t > rv else 1); etiqueta(c, nm, 330 + i * 420, 1225, 92, ("#FFC21F", "#6B57D6")[i], ("#22163A", "#FFFFFF")[i], -2 + i * 4, u, pad=40)
    th = w("r5", "oito") - .05
    if t > th:
        u = bk((t - th) / .3, 2)
        with At(c, 250, 1130, u, -4):
            pap(c, circ(0, 0, 140), "#8A3B1E", 14); pap(c, circ(0, 0, 118), "#FFF8E4", 5)
            for i in range(12): a = i * math.pi / 6; c.drawCircle(98 * math.sin(a), -98 * math.cos(a), 8 if i % 3 == 0 else 5, P("#22163A"))
            g = ez((t - th) / .8); mn = 30 + 360 * 2 * (1 - g)     # ponteiros correm até 8h30
            for L, a, ww in ((60, (8.5 * 30) - (1 - g) * 60, 15), (90, mn * 6 % 360 if g < 1 else 180, 10)): c.save(); c.rotate(a); pap(c, ret(-ww / 2, -L, ww, L + 12, 5, 1, 0), "#E5322D" if L == 60 else "#22163A", 4); c.restore()
            c.drawCircle(0, 0, 10, P("#22163A"))
        etiqueta(c, "8h30 DA MANHÃ", 690, 1100, 72, "#FFF8E4", rot=2, sc=bk((t - w("r5", "manhã") + .4) / .25))
    tp = w("r5", "proclam") - .05
    if t > tp: etiqueta(c, "15 NOV 1889", 700, 1215, 84, "#E5322D", "#FFFFFF", -2, bk((t - tp) / .25, 2.4))
def c6(c, t):
    bota(c, "c6", lambda c: (raios(c, "#8A63D2", "#9B78E0", cy=780), chao(c, ["#F2A03D", "#E5862A", "#CC6E1E"]))); t0 = I["fim"]
    letras(c, "QUAL É A ESTRELA", 540, 338, 124, dt=t0, t=t, seed=1); letras(c, "DO SEU ESTADO?", 540, 452, 136, dt=t0 + .35, t=t, seed=2, dest="SEU ESTADO?")
    u = bk((t - t0 - .05) / .45, 1.3); m = 49
    with At(c, 540, 868 + (1 - u) * 1200, 1, bal(t, 1.6, .35)):
        bandeira(c, m, t, 0, zs=2.3, brilho=1.4)
        r = random.Random(3); ks = r.sample([k for k in SIG if k != "DF"], 9)
        for i, k in enumerate(ks):
            q = t - t0 - 1.2 - i * .33
            if 0 < q < 1.1: x, y, _ = EST[k]; letras(c, "?", x * m, y * m - 26 - 60 * ez(q), 74 * bk(q / .2), "#FFD93B", e=5)
    tc = w("fim", "comenta") - .05
    if t > tc:
        cartao(c, 540, 1285, 860, 130, "#FFF8E4", -1.5, bk((t - tc) / .28), 12); letras(c, "COMENTA: ESTADO + PLACAR", 0, 0, 86, "#22163A", e=2, dest="COMENTA:", cd="#E5322D", maxw=800); c.restore()
        u = bk((t - w("fim", "quantas") + .1) / .28, 2.3); (u > .02) and etiqueta(c, "?/5", 890, 1143, 100, "#E5322D", "#FFFFFF", 8, u)
CENAS = [c_ini, c1, c2, c3, c4, c5, c6]
CRED = open(AQ + "/credito.txt").read().strip() if os.path.exists(AQ + "/credito.txt") else ""
def rasgo(c, u, antes, depois, seed):
    """a folha velha rasga ao meio de cima a baixo e cai para os lados"""
    depois(c); r = random.Random(seed); ps = [(540 + 70 * math.sin(i * .9 + seed) + r.uniform(-34, 34), -60 + i * 58) for i in range(36)]; e = io(u) * 1.0
    im = skia.Surface(W, H); antes(im.getCanvas()); im = im.makeImageSnapshot()
    for sg in (-1, 1):
        lado = poli([(sg * 1200 + 540, -60)] + ps + [(sg * 1200 + 540, ps[-1][1])]); br = torto(poli([(sg * 1200 + 540, -60)] + [(x - sg * 16, y) for x, y in ps] + [(sg * 1200 + 540, ps[-1][1])]), 12, 5, seed)
        with At(c, 540 + sg * (e * 860), H + e * 160, 1, sg * e * 24): c.translate(-540, -H); pap(c, br, "#FFFDF5", 26, 0, som=130); c.save(); c.clipPath(lado, doAntiAlias=True); c.drawImage(im, 0, 0); c.restore()
THO = RV[3] + .42    # a estrela encaixa no buraco
def apresenta(c, t):
    b = boca(t); X, Y, S = 205, 1545, .92; kq = next((i for i in range(5) if I[QS[i]] - .12 <= t < CORT[i + 1]), None); pens = any(cd <= t < rv for cd, rv in zip(CD, RV)); sai = CORT[4]
    if t < TEU - .05:
        k = io((t - TCI) / .35); a = 47 * 228 / 210; ab = 0
        if t > 1.5: with_y = 900 + bal(t, 5, .4); figura(c, 540 + a, with_y - a, .17 + .05 * math.sin(t * 9), t, 0, "feliz", corpo=False)
        return
    if t < TEU + .5:
        u = cl((t - TEU + .05) / .5); a = 47 * 228 / 210; x0, y0 = 540 + a, 900 - a; figura(c, x0 + (X - x0) * u, y0 + (Y - y0) * u - 330 * math.sin(math.pi * u), .2 + (S * 1.0 - .2) * u + .5 * math.sin(math.pi * u), t, b, "uau", braco="festa", rot=-360 * io(u)); return
    if RV[3] <= t < CORT[4] + .25:     # vai morar no buraco
        u = cl((t - RV[3] - .05) / .37); x, y = X + (HX - X) * u, Y + (HY - Y) * u - 200 * math.sin(math.pi * u); s = S + (.56 - S) * u
        if u >= 1 and t < CORT[4]:
            for i in range(10):
                a = i * math.pi / 5 + t * .6; L = 125 + 12 * math.sin(t * 8 + i * 2)
                with At(c, HX, HY, bk((t - THO) / .25), math.degrees(a)): pap(c, poli([(-9, -94), (9, -94), (4, -L), (-4, -L)]), "#FFD93B", 4)
            s *= 1 + .5 * max(0, 1 - (t - THO) / .3)
        if t > CORT[4]: v = io((t - CORT[4]) / .25); x, y, s = HX + (X - HX) * v, HY + (Y - HY) * v - 120 * math.sin(math.pi * v), .56 + (S - .56) * v
        figura(c, x, y, s, t, b, "uau" if t < THO + .5 else "ri" if b == 0 else "feliz", braco="festa", rot=360 * io(u) if u < 1 else bal(t, 5, .8)); return
    if t > sai and t < sai + .25: return
    hum, br, ol = "feliz", "solto", (.3, -.5)
    if pens: hum, br, ol = ("sapeca", "assobia", (.9, -.8 + 1.2 * (int(t * 1.6) % 2))) if kq == 3 else ("pensa", "pensa", (math.sin(t * 2.4), -.9))
    elif kq is not None and t >= RV[kq]: q = t - RV[kq]; hum, br = ("uau", "festa") if q < 1 else ("feliz", "aponta"); Y -= 90 * abs(math.sin(q * 7)) * max(0, 1 - q / .9)
    elif kq == 3: hum, br = "sapeca", "ombro"
    elif t > TVA - .1 and t < I["q1"]: hum, br = "uau", "festa"
    elif b and int(t * .8) % 2: br = "aponta"
    elif b: br = "ombro"
    if t > w("fim", "quantas") + .6: hum, br = "ri" if b == 0 else "feliz", "festa"
    figura(c, X, Y - 6 * abs(math.sin(t * 4.4)), S, t, b, hum, ol, br, bal(t, 3, .55), sq=.02 * math.sin(t * 8.8))
VENT = [w("ini", "cinco") - .05 + i * .11 for i in range(5)]
def quadro(c, t):
    t = math.floor(t * QPS + 1e-6) / QPS; i = sum(t >= x for x in CORT); u = (t - CORT[i - 1]) / .42 if i else 9
    r = random.Random(int(t * QPS)); c.save(); c.translate(r.uniform(-1, 1), r.uniform(-1, 1))
    if u < 1: rasgo(c, u, lambda k: CENAS[i - 1](k, CORT[i - 1] - .001), lambda k: CENAS[i](k, t), i)
    else: CENAS[i](c, t)
    varal(c, t, VENT)
    for a, b in zip(CD, QS): tira(c, t, a, y=1345, ent=max(a - 1.1, I[b] + .4))
    noburaco = RV[3] <= t < CORT[4]
    if not noburaco: apresenta(c, t)
    if t < TEU - .05: balao(c, t, 540 + 60, 1000, 1548) if t > 1.6 else None
    else: balao(c, t, *((268, 1520) if not noburaco else (560, 1430)))
    if noburaco: apresenta(c, t)
    if t > DT - 4.2 and CRED: s = CRED; z = min(27, 27 * 900 / tw(s, "r", 27)); c.drawString(s, 540 - tw(s, "r", z) / 2, 1775, F("r", z), P("#22163A", 230))
    c.restore(); l = r.uniform(-1, 1)     # luz da mesa oscila um tiquinho, como em stop-motion
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((430, 700), 1500, [C("#ffffff", 14 + 3 * l), C("#000000", 0), C("#1a0a26", 92)], [0, .45, 1])))
def png(t): s = skia.Surface(W, H); quadro(s.getCanvas(), t); return s.makeImageSnapshot()
if __name__ == "__main__":
    if sys.argv[1] == "folha":
        ts = [float(x) for x in sys.argv[2].split(",")]; n = min(len(ts), int(sys.argv[4]) if len(sys.argv) > 4 else 6); ww = 1080 if len(ts) == 1 else 1900 // n; hh = ww * 16 // 9; s = skia.Surface(ww * n, hh * ((len(ts) + n - 1) // n)); c = s.getCanvas()
        for i, t in enumerate(ts): x, y = i % n * ww, i // n * hh; c.drawImageRect(png(t), skia.Rect.MakeXYWH(x, y, ww, hh), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); c.drawString(f"{t:.1f}", x + 6, y + 22, F("r", 24), P("#ffffff"))
        s.makeImageSnapshot().save(sys.argv[3], skia.kPNG)
    else:
        i, n = int(sys.argv[1]), int(sys.argv[2]); N = round(DT * QPS); a, b = N * i // n, N * (i + 1) // n
        p = subprocess.Popen(f"ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgba -s {W}x{H} -r {QPS} -i - -r {FPS} -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p p{i}.mp4", shell=True, stdin=subprocess.PIPE); s = skia.Surface(W, H)
        for f in range(a, b): c = s.getCanvas(); quadro(c, f / QPS); p.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait()
