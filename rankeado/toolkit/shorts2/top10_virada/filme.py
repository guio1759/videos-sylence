# AS 10 PRIMEIRAS VIRADAS em xilogravura de cordel. python3 filme.py folha 0,1,5 x.png [colunas] | python3 filme.py i n -> p{i}.mp4
import subprocess, sys
from lugares import *; import lugares
from scipy.io import wavfile
T = json.load(open(AQ + "/tempo.json")); I, DUR, DT = T["ini"], T["vd"], T["dur"]; WD = json.load(open(AQ + "/words.json"))
def w(k, p, f=0): return I[k] + next(x[1 + f] for x in WD[k] if x[0].lower().startswith(p))
env = np.zeros(int(DT * FPS) + 30)
for k in I:
    x = wavfile.read(f"{AQ}/v/{k}.wav")[1].astype(float); n = 44100 // FPS; a = int(I[k] * FPS)
    for i in range(len(x) // n): env[a + i] = max(env[a + i], np.sqrt((x[i * n:(i + 1) * n] ** 2).mean()))
env /= np.percentile(env[env > 0], 95); env = np.convolve(env, [.25, .5, .25], "same")
def boca(t): v = env[min(len(env) - 1, int(t * FPS + .01))]; return 0 if v < .1 else 1 if v < .38 else 2 if v < .75 else 3
# parada: chave, ordinal, nome, país, palavra do nome, palavra final da hora, minutos do relógio de Brasília, céu
PAR = [("p10", "10ª", "EUCLA", "AUSTRÁLIA", "eucla", "quinze", 735, "#D9582B"), ("p9", "9ª", "JAPÃO", None, "japão", "meio", 720, "#8E1B34"), ("p8", "8ª", "DARWIN", "AUSTRÁLIA", "darwin", "meia", 690, "#1C6B52"),
    ("p7", "7ª", "BRISBANE", "AUSTRÁLIA", "brisbane", "onze", 660, "#5B3A8E"), ("p6", "6ª", "ADELAIDE", "AUSTRÁLIA", "adelaide", "meia", 630, "#C23A6B"), ("p5", "5ª", "SYDNEY", "AUSTRÁLIA", "sydney", "dez", 600, "#123B7A"),
    ("p4", "4ª", "FIJI", None, "fiji", "nove", 540, "#0E7F86"), ("p3", "3ª", "NOVA ZELÂNDIA", None, "nova", "oito", 480, "#7A2E8A"), ("p2", "2ª", "ILHAS CHATHAM", "NOVA ZELÂNDIA", "chatham", "sete", 435, "#2D4A8C")]
KS = [p[0] for p in PAR]; SEAM = [I[k] - .24 for k in KS] + [I["chu"] - .2, I["vir"] - .24, I["fim"] - .24]; TS = .56
TN = {p[0]: w(p[0], p[4]) for p in PAR}; TP1 = w("p1", "kiri"); TNAT = w("p1", "natal"); TIL = w("p1", "ilha"); TAC = w("ini", "acende"); TDEZ = w("ini", "dez"); TBR = w("ini", "brasília")
CEU = ["#1E2A5A"] + [p[7] for p in PAR] + ["#1B1412", "#1C6B52", "#B3282E"]; LUA0 = 1440
def rot_mundo(t):   # em paradas
    r = 0.
    for i, s in enumerate(SEAM):
        u = (t - s) / TS
        if u > 0: r = i + (1 + 0 if u >= 1 else bk(u, 1.1))
    return r
def seam(t): i = sum(t >= s for s in SEAM); return i, (t - SEAM[i - 1]) / TS if i else 9.
# relógio (minutos): sempre girando na viagem, trava na palavra da hora
KEY = [(0, 1440), (TAC + .35, 1440)]
for p in PAR: k = p[0]; KEY += [(max(SEAM[KS.index(k)], KEY[-1][0]), None), (w(k, p[5]) + .1, p[6])]
KEY += [(I["chu"], None), (w("p1", "sete") + .1, 420), (SEAM[10], None), (w("vir", "noronha") + .15, 1380), (w("vir", "onze", 1) + .5, None), (w("vir", "duas") + .15, 1560), (SEAM[11], None), (SEAM[11] + .8, 1440), (99, 1440)]
for i, (a, b) in enumerate(KEY):
    if b is None: KEY[i] = (a, KEY[i - 1][1])
def relog(t):
    for (a, x), (b, y) in zip(KEY, KEY[1:]):
        if a <= t < b: return x + (y - x) * io((t - a) / (b - a))
    return KEY[-1][1]
def hora(m): m = int(round(m)) % 1440; return f"{m // 60:02d}:{m % 60:02d}"
# câmera do planeta: abertura = globo inteiro; depois raio 1300
def cam(t):
    u = io((t - TAC - .1) / .75); R = 300 + 1000 * u; yt = 860 + (1400 - 860) * u; return R, yt + R
def lua(c, t, m, y=440, r=205, s=1.):
    with At(c, 540, y, s, bal(t, 1.5, .4)):
        xi(c, circ(0, 0, r), AM, 13, 9, 0); xi(c, circ(0, 0, r - 34), PP, 8, 0, 0); talhos(c, skia.Op(circ(0, 0, r - 5), circ(0, 0, r - 32), skia.PathOp.kDifference_PathOp), PT, .4, 14, 5, (.3, .9), 1, 5, 190)
        for i in range(12):
            a = i * math.pi / 6; b = i % 3 == 0; c.drawPath(poli(cunha(math.sin(a) * (r - 44), -math.cos(a) * (r - 44), math.sin(a) * (r - (84 if b else 66)), -math.cos(a) * (r - (84 if b else 66)), 20 if b else 11)), P(PT))
        for ang, L, ww, col in ((m / 720 * 360, r * .48, 30, PT), (m / 60 * 360, r * .68, 22, VM)):
            c.save(); c.rotate(ang); q = tosco(poli([(-ww * .3, 26), (-ww * .62, -L * .55), (0, -L), (ww * .62, -L * .55), (ww * .3, 26)])); c.drawPath(q, P(PT, 255, 8)); c.drawPath(q, P(col)); c.restore()
        c.drawCircle(0, 0, 15, P(PT)); c.drawCircle(0, 0, 6, P(AM))
def placa_hora(c, t, m, y, s=1., gira=False):
    with At(c, 540, y, s, bal(t, .8, .7)):
        z = 78; h = hora(m); xi(c, poli([(-265, -52), (265, -52), (240, 0), (265, 52), (-265, 52), (-240, 0)]), VM, 9, 7); c.drawString(h, -tw(h, "a", z) / 2, 13, F("a", z), P(PP)); e = "31/12, EM BRASÍLIA" if 0 < seam(t)[0] < 11 else "EM BRASÍLIA"; c.drawString(e, -tw(e, "b", 31) / 2, 43, F("b", 31), P(PP))
def ceu(c, i, t, cor, luaY):
    c.drawRect(skia.Rect.MakeWH(W, H), P(cor)); q = skia.Path(); n = 26; f = t * .05 + i; r = random.Random(i)
    for k in range(n):
        a = f + k * 2 * math.pi / n; r0, r1 = 250 + 40 * (k % 3), r.uniform(700, 1500); p = cunha(540 + math.cos(a) * r0, luaY + math.sin(a) * r0, 540 + math.cos(a) * r1, luaY + math.sin(a) * r1, 54); q.moveTo(*p[0]); [q.lineTo(*z) for z in p[1:]]; q.close()
    c.drawPath(tosco(q, 40, 2), P(mix(cor, PP, .15)))
    for k in range(16):
        x, y = r.uniform(30, 1050), r.uniform(60, 1250); s = r.uniform(9, 19) * (1 + .3 * math.sin(t * 5 + k)); raio(c, x, y, 0, s, 8, mix(cor, PP, .75), s * .5, k, .45, k)
def explode(c, v): e = ez(v / .5); raio(c, 540, 760, 120, 1500 * e, 30, VM, 120, v * .12, .3, 3); raio(c, 540, 760, 90, 1150 * e, 30, AM, 84, v * .12 + .1, .3, 5); raio(c, 540, 760, 60, 700 * e, 22, PP, 46, -v * .15, .3, 7)
def nuvem(c, x, y, s, cor): q = une(circ(x - 70 * s, y, 42 * s), circ(x, y - 22 * s, 58 * s), circ(x + 72 * s, y + 2 * s, 44 * s), ret(x - 104 * s, y, 212 * s, 44 * s, 20 * s)); xi(c, q, cor, 7, 5, 0); talhos(c, q, PT, 0, 15 * s, 5 * s, (.2, .6), 1, 3)
def planeta(c, t, R, cy, rt):
    q = circ(540, cy, R); xi(c, q, "#1F6FA0", 14, 9, 0)
    if R > 900: c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 1300, W, H))
    c.save(); c.translate(540, cy); c.rotate(-rt * 30); k = R / 1300; r = random.Random(5)
    for a in range(0, 360, 5):
        for j in range(4):
            rr = R - (46 + j * 108 + r.uniform(-20, 20)) * (k if k > .5 else .5); L = r.uniform(2.2, 4.4); aa = a + r.uniform(0, 3); q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(-rr, -rr, rr, rr), aa, L)
            if R > 900 and abs(((aa - rt * 30 + 90 + 180) % 360) - 180) > 32: continue
            c.drawPath(q, P(PP, 200, max(2.5, 8 * k)))
    for i in range(24):     # manchas de terra
        a = math.radians(i * 15 + 8); rr = R - (150 + 95 * (i % 3)) * max(k, .42); 
        if R > 900 and abs(((i * 15 + 8 - rt * 30 + 90 + 180) % 360) - 180) > 34: continue
        with At(c, math.cos(a) * rr, math.sin(a) * rr, max(k, .3), i * 15 + 98): xi(c, cur2([(-120, 0), (-70, -42), (10, -34), (80, -52), (128, 4), (60, 40), (-40, 34)]), "#3E8F55", 9, 4, seed=i)
    c.restore(); R > 900 and c.restore()
def rojao(c, x, y, s, rot, t, boca_=0, ol=(.4, -.2), pavio=1., fogo_=0., suja=False, braco=0, alegre=0):
    with At(c, x, y, s, rot):
        linha(c, [(0, 110), (0, 330)], PT, 21, 5); linha(c, [(0, 110), (0, 330)], "#D8B77A", 11)
        if pavio > 0:   # pavio que encurta até o nº 1
            n = max(2, int(3 + 11 * pavio)); ps = [(44 + 13 * math.sin(i * .9 + t * 7) + i * 4, 108 + i * 15) for i in range(n)]; linha(c, ps, PT, 15, 4); linha(c, ps, PP, 6); a, b = ps[-1]; raio(c, a, b, 4, 42 + 14 * math.sin(t * 31), 10, PT, 20, t * 9, .4, int(t * 12)); raio(c, a, b, 0, 36 + 14 * math.sin(t * 31), 10, AM, 13, t * 9, .4, int(t * 12)); c.drawCircle(a, b, 9, P(VM))
        if fogo_ > 0:
            for k, (cor, z) in enumerate(((PT, 1.12), (VM, 1.), (AM, .66), (PP, .34))): L = (150 + 40 * math.sin(t * 40 + k)) * fogo_ * z; c.drawPath(tosco(poli([(-52 * z, 104), (-66 * z, 104 + L * .5), (-24 * z, 104 + L * .55), (0, 104 + L * 1.25), (26 * z, 104 + L * .6), (62 * z, 104 + L * .7), (52 * z, 104)]), 12, 3), P(cor))
        for sg in (-1, 1): xi(c, poli([(sg * 62, 40), (sg * 122, 122), (sg * 58, 108)]), AZ, 9)
        q = ret(-68, -116, 136, 230, 16); cor = "#5A4B45" if suja else VM; xi(c, q, cor, 11, 7); c.save(); c.clipPath(q, doAntiAlias=True); z = [(-80 + i * 27, 62 + (17 if i % 2 else -5)) for i in range(7)]; c.drawPath(poli(z + [(90, 130), (-90, 130)]), P(PT)); c.drawPath(poli([(a, b + 10) for a, b in z] + [(90, 130), (-90, 130)]), P(AM if not suja else "#8A7A5A")); c.restore(); talhos(c, ret(-68, -116, 136, 166, 16), PP, 1.57, 15, 6, (.12, .3), 1, 4)
        for sg in (-1, 1):
            a = [(sg * 66, 0), (sg * 112, 30 + bal(t, 7, 1.6, sg)), (sg * 138, -4 - alegre * 80 + bal(t, 12, 2.2, sg))]
            linha(c, a, PT, 25, 4); linha(c, a, cor, 12); xi(c, circ(*a[-1], 19), PP, 8, 3, 0)
        olho(c, -27, -52, 25, ol, t); olho(c, 29, -52, 25, ol, t)
        xi(c, cur2([(0, -16), (28, -26), (62, -12), (70, -30), (48, 4), (0, -2), (-48, 4), (-70, -30), (-62, -12), (-28, -26)]), PT, 3, 3); boquinha(c, 0, 20, 27, boca_)
        # chapéu de couro
        q = cur([(-150, -72), (-128, -168), (-64, -222), (0, -236), (64, -222), (128, -168), (150, -72), (84, -104), (0, -112), (-84, -104)]); xi(c, q, "#A85A22", 11, 7); talhos(c, q, PP, 1.35, 21, 6, (.15, .35), 1, 8); linha(c, [(-118, -112), (-60, -134), (0, -140), (60, -134), (118, -112)], PT, 8)
        for sx, sy, r in ((0, -182, 27), (-74, -160, 17), (74, -160, 17)): q = poli([(sx + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), sy - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]); c.drawPath(q, P(PT, 255, 6)); c.drawPath(q, P(AM))
def bandeirinha(c, x, y, s, n, rot, u):
    if u <= .02: return
    with At(c, x, y, s * u, rot): linha(c, [(0, 8), (0, -92)], PT, 12, 4); xi(c, poli([(0, -150), (104, -118), (0, -84)]), AM if n % 2 else PP, 8, 5, 0); z = 44; c.drawString(str(n), 8, -102, F("a", z), P(VM if n != 1 else PT))
# ---- mapa do Brasil em 4 fusos (contorno real dos estados)
_D = json.load(open(AQ + "/../quiz_bandeira/dados.json"))["estados"]; FUSO = {"AC": 3, "AM": 2, "RR": 2, "RO": 2, "MT": 2, "MS": 2}
def _polis(e): v = e["p"] if isinstance(e, dict) else e; return v if isinstance(v[0][0], (list, tuple)) else [v]
def mapa(c, t):
    k = 19.; X, Y = lambda a: (a + 54.5) * k, lambda b: (b - 14.5) * k; N = [(w("vir", "noronha"), 0), (w("vir", "noite") + .12, 1), (w("vir", "acre") - .45, 2), (w("vir", "acre") + .05, 3)]; COR = [AM, VD, LR, VM]
    for f in (1, 2, 3):
        on = t >= N[f][0]; u = (t - N[f][0]) / .4; pu = 1 + (.05 * math.sin(math.pi * cl(u)) if on else 0); q = skia.Path()
        for uf, e in _D.items():
            if FUSO.get(uf, 1) != f: continue
            for po in _polis(e): q.addPath(poli([(X(a), Y(b)) for a, b in po]))
        c.save(); c.scale(pu, pu); xi(c, q, COR[f] if on else "#BFA982", 7, 6 if f == 1 else 0, 3, f, .8); on and talhos(c, q, PP, .8, 22, 6, (.1, .3), 1, f); c.drawPath(q, P(PT, 255, 3)); c.restore()
    return X, Y, N
def blocos(k):
    L, b = [], []
    for z in WD[k]:
        b.append(z); n = sum(len(q[0]) + 1 for q in b)
        if z[0][-1] == ":" or z[0][-1] in "!?." and n > 9 or (z[0][-1] == "," and n > 12) or n > 38: L.append(b); b = []
    b and L.append(b); return L
BL = [(k, b, I[k] + b[0][1]) for k in I for b in blocos(k)]; BL = [x for x in BL if x[2] > .9]
def legenda(c, t):
    at = None
    for i, (k, b, t0) in enumerate(BL):
        f = min(I[k] + DUR[k] + .3, BL[i + 1][2] if i + 1 < len(BL) else 99)
        if t0 - .05 <= t < f: at = (k, b, t0)
    if not at: return
    k, b, t0 = at; y = 1690 if k == "ini" else 1572; sz, mx = 64, 760; lin, x = [[]], 0
    for z in b:
        a = tw(z[0] + " ", "b", sz)
        if x + a > mx and lin[-1]: lin.append([]); x = 0
        lin[-1].append(z); x += a
    ww = max(sum(tw(z[0] + " ", "b", sz) for z in l) for l in lin) + 64; hh = len(lin) * 74 + 40; u = .88 + .12 * bk((t - t0 + .05) / .18, 2.5)
    with At(c, 510, y, u, random.Random(int(t0 * 100)).uniform(-1.3, 1.3)):
        xi(c, ret(-ww / 2, -hh / 2, ww, hh, 4), PP, 9, 0, 0)
        for j, l in enumerate(lin):
            lw = sum(tw(z[0] + " ", "b", sz) for z in l) - tw(" ", "b", sz); xx = -lw / 2; yy = -hh / 2 + 20 + 37 + j * 74 + sz * .34
            for z in l:
                on = I[k] + z[1] - .04 <= t < I[k] + z[2] + .05; a = tw(z[0], "b", sz)
                if on: c.drawPath(tosco(ret(xx - 8, yy - 54, a + 16, 70)), P(VM))
                c.drawString(z[0], xx, yy, F("b", sz), P(PP if on else PT)); xx += tw(z[0] + " ", "b", sz)
def titulo_parada(c, t, k, n, nome, pais, tn, sai):
    if t > sai: return
    zn = 128; wn = tw(n, "a", zn); u = bk((t - I[k] - .05) / .28, 2.4); y = 800
    if u <= .02: return
    tm = min(112, 112 * (900 - wn) / max(1, tw(nome, "a", 112))); wm = tw(nome, "a", tm); tot = wn + 26 + wm; d = io((t - tn + .12) / .2); xn = 540 - tot / 2 * d + (wn / 2) * d
    with At(c, xn, y, u): letras(c, n, 0, 0, zn, AM)
    if t > tn - .05: letras(c, nome, 540 + tot / 2 - wm / 2, y + 4, tm, PP, dt=tn - .05, t=t); 
    tp = w("p6", "país", 1) + .1 if k == "p6" else tn + .3
    if pais and t > tp:
        v = bk((t - tp) / .25)
        with At(c, 540, y + 102, v, -1.5): z = 44; a = tw(pais, "b", z); xi(c, ret(-a / 2 - 26, -30, a + 52, 60), PT, 5, 5); c.drawString(pais, -a / 2, 15, F("b", z), P(PP))
CRED = open(AQ + "/credito.txt").read() if os.path.exists(AQ + "/credito.txt") else ""
TB = SEAM[9] + .0; TEX_ = TP1 - .12    # explosão do rojão = nº 1
def quadro(c, t):
    BOIL[0] = int(t * 8) % 3; i, u = seam(t); R, cy = cam(t); topo = cy - R; ab = io((t - TAC - .1) / .75); rt = rot_mundo(t); m = relog(t)
    tr = 0 < u < 1; sh = 0.
    for te in (TEX_, *[TN[k] for k in KS]): v = (t - te) / .35; sh += (22 if te == TEX_ else 7) * (1 - v) if 0 < v < 1 else 0
    c.save(); c.translate(sh * math.sin(t * 90), sh * math.cos(t * 77))
    ly = 440 if ab > 0 else 440
    ceu(c, i, t, CEU[i] if not (i == 10 and t > TEX_) else "#16275E", ly)
    if tr and i:   # a cor nova entra em onda
        c.save(); q = skia.Path(); q.addCircle(1300, 1350, 60 + 2300 * io(u * 1.25)); c.clipPath(q, skia.ClipOp.kDifference, True); ceu(c, i - 1, t, CEU[i - 1] if i != 11 else "#16275E", ly); i == 11 and explode(c, t - TEX_); c.restore()
    # explosão gigante do nº 1 atrás de tudo
    if t > TEX_ and i == 10:
        explode(c, t - TEX_)
    for k in range(3): x = (k * 520 + 300 - rt * 700 - t * 14) % 1560 - 240; ab > .5 and nuvem(c, x, (300, 1010, 170)[k] + 30 * k, (.8, .7, .6)[k], mix(CEU[i], PP, .55))
    # fogos em volta quando o lugar vira o ano
    for a, p in enumerate(PAR):
        k = p[0]; t0 = TN[k]
        for j, (x, y, r) in enumerate(((170, 330, 170), (915, 380, 190), (900, 1010, 150), (150, 640, 120), (930, 650, 130))): fogo(c, t, t0 + .02 + j * .21, x, y, r, (AM, PP, VM if p[7] not in ("#D9582B", "#8E1B34", "#C23A6B") else TQ)[(a + j) % 3], (PP, AM, AM)[(a + j) % 3], 14 + 2 * (j % 3), a * 5 + j)
    if t < 4:
        for j, (x, y) in enumerate(((150, 660), (930, 640), (160, 1420), (930, 1430), (880, 760), (200, 780), (120, 1500), (960, 1500))): fogo(c, t, -.22 + j * .47, x, y, 175, (AM, VM, PP, TQ)[j % 4], (PP, AM, TQ, PP)[j % 4], 16, j)
    if i == 12:
        for j in range(9): fogo(c, t, SEAM[11] + .3 + j * .37, (170, 910, 540, 200, 880)[j % 5], (330, 300, 200, 980, 1040)[j % 5], 190, (AM, PP, TQ)[j % 3], PP, 16, j)
    # lua-relógio
    if t < TBR - .78: ls = 0
    else: ls = bk((t - TBR + .78) / .4) if t < 9 else 1
    zo = io((t - TAC - .1) / .6); ini_y = 282 + 158 * zo; lz = .74 + .26 * zo
    if ls > .02 and i < 11: lua(c, t, m, ini_y, 205 if ab > .3 else 205, ls * lz)
    planeta(c, t, R, cy, rt)
    esc = R / 1300
    # lugares em pé no planeta
    for s in range(0, 13):
        d = (s - rt) * 30
        if abs(d) > 40 and ab > .6: continue
        c.save(); c.translate(540, cy); c.rotate(d); c.translate(0, -R)
        if ab < 1 and 1 <= s <= 10: bandeirinha(c, 0, 4, (.86 if ab == 0 else .86 + ab), 11 - s, 0, bk((t - TDEZ - .02 - (s - 1) * .075) / .25, 2.6) * (1 + .45 * math.sin(math.pi * cl((t - w("ini", "décima") - (s - 1) * .085) / .3))) * (1 - io((ab - .55) / .3)))
        if s in (0, 12): c.scale(max(esc, .55), max(esc, .55)); base(c, t, 0)
        elif s == 11: pass
        elif i >= s and i <= s + 1:
            v = bk((t - SEAM[s - 1] - .16) / .42, 1.7) * (1 - io((u - .35) / .5) if i == s + 1 else 1)
            if v > .02:
                c.scale(1 * v, v); c.translate(60 if s != 10 else 40, 6)
                if s == 10: (interroga if t < TEX_ else natal)(c, t, t - TEX_)
                else:
                    if s == 7: pass
                    LUG[s](c, t, t - TN[KS[s - 1]]); s == 7 and fiji_linha(c, t, (t - w("p4", "entorta")) / .45)
        c.restore()
    # ------- letreiros
    if t < TAC + .3:
        k = io((t - TBR + .75) / .3); q = 1 - io((t - TAC) / .3)
        if q > 0:
            with At(c, 540, 330 - 700 * k, 1): letras(c, "QUEM VIRA", 0, -96, 170, PP, dt=-1, t=t, maxw=960); letras(c, "O ANO PRIMEIRO?", 0, 74, 130, AM, dt=-1, t=t, maxw=960)
        if t < TDEZ + .12: letras(c, "?", 540 + bal(t, 10, .9), 1170 + bal(t, 14, 1.3), 330 * (1 - io((t - TDEZ) / .12)) + 4, AM)
        if TDEZ < t < TAC + .1: letras(c, "10", 540, 1105, 270, AM, dt=TDEZ, t=t); letras(c, "VIRADAS", 540, 1262, 108, PP, dt=w("ini", "viradas") - .05, t=t)
    if t > TBR - .6: ls > .5 and i < 11 and placa_hora(c, t, m, 456 + 222 * zo, bk((t - TBR + .5) / .3) * (.8 + .2 * zo))
    for a, p in enumerate(PAR): t >= I[p[0]] - .1 and titulo_parada(c, t, p[0], p[1], p[2], p[3], TN[p[0]], SEAM[a + 1] + .08)
    if I["chu"] <= t < TEX_:
        letras(c, "E A 1ª?", 540, 815, 150, AM, dt=I["chu"] + .1, t=t); cd = t - (I["p1"] - 2.4)
        if cd > 0: n = 3 - int(cd / .8); f = (cd % .8) / .8; n > 0 and letras(c, str(n), 880, 1080, 190 * (1.25 - .25 * ez(f * 3)), PP)
    if TEX_ <= t < SEAM[10] + .08:
        if t < TNAT - .1: letras(c, "1ª", 540, 800, 128, AM, dt=TEX_, t=t) if t < TP1 else (letras(c, "1ª", 175, 812, 120, AM), letras(c, "KIRITIMATI", 610, 812, 104, PP, dt=TP1, t=t, maxw=650)); 
        else: letras(c, "= ILHA DO NATAL!", 540, 850, 116, PP, dt=TNAT - .1, t=t, maxw=930); letras(c, "KIRITIMATI", 540, 765, 62, AM, talha=False)
        if w("p1", "kiribati") < t < TNAT - .1:
            with At(c, 610, 905, bk((t - w("p1", "kiribati")) / .25), -1.5): z = 44; a = tw("KIRIBATI", "b", z); xi(c, ret(-a / 2 - 26, -30, a + 52, 60), PT, 5, 5); c.drawString("KIRIBATI", -a / 2, 15, F("b", z), P(PP))
    if i == 11 or (i == 12 and u < 1):
        sai = io(u) if i == 12 else 0; v0 = bk((t - SEAM[10] - .12) / .45, 1.4)
        with At(c, 540 - 1200 * sai, 850 + (1 - v0) * 500, v0, bal(t, .8, .5) - 20 * sai): X, Y, N = mapa(c, t); il = cur2([(X(-32.4) - 24, Y(3.85) + 8), (X(-32.4) - 6, Y(3.85) - 16), (X(-32.4) + 24, Y(3.85) - 6), (X(-32.4) + 10, Y(3.85) + 16)]); xi(c, il, AM if t > N[0][0] else "#BFA982", 7, 6)
        t0 = I["vir"]; i == 11 and (letras(c, "O BRASIL", 540, 235, 120, PP, dt=t0 + .05, t=t), letras(c, "VIRA 4 VEZES!", 540, 370, 128, AM, dt=w("vir", "vira") - .05, t=t, maxw=940))
        if i == 11:
            for j, (h, nome, x, y, a, b) in enumerate((("23h", "NORONHA", 890, 505, -32.4, 3.85), ("00h", "BRASÍLIA", 880, 1120, -47.9, 15.8), ("01h", "MANAUS", 300, 520, -60., 3.1), ("02h", "ACRE", 165, 950, -70., 9.4))):
                v = bk((t - N[j][0]) / .28, 2.3); ex, ey = 540 + X(a), 850 + Y(b)
                if v > .02:
                    fogo(c, t, N[j][0] + .05, ex, ey, 210, (PP, AM, PP, AM)[j], PP, 16, j); linha(c, [(x, y), (ex, ey)], PT, 9, 4); c.drawCircle(ex, ey, 16, P(PT)); c.drawCircle(ex, ey, 9, P(AM))
                    with At(c, x, y, v * 1.08, (-2, 2, -1, 1)[j]): xi(c, ret(-118, -56, 236, 112), (AM, PP, PP, AM)[j], 9, 6, 0); c.drawString(h, -tw(h, "a", 62) / 2, 2, F("a", 62), P(VM)); c.drawString(nome, -tw(nome, "b", 38) / 2, 42, F("b", 38), P(PT))
    if i == 12:
        t0 = I["fim"]; letras(c, "VOCÊ VIRA O ANO", 540, 400, 130, PP, dt=t0 - .05, t=t, maxw=940); letras(c, "EM QUE ESTADO?", 540, 550, 140, AM, dt=w("fim", "ano") - .1, t=t, maxw=960)
        if t > w("fim", "comenta"): v = bk((t - w("fim", "comenta")) / .3, 2.3) * (1 + .03 * math.sin(t * 9)); letras(c, "FELIZ 2027!", 540, 262, 84, "#8FD6D0", dt=w("fim", "comenta") + .35, t=t)
        else: v = 0
        if v > .02:
            with At(c, 540, 760, v, -2): xi(c, poli([(-330, -66), (330, -66), (330, 60), (40, 60), (0, 118), (-50, 60), (-330, 60)]), VM, 11, 8); s = "COMENTA AÍ!"; c.drawString(s, -tw(s, "a", 84) / 2, 27, F("a", 84), P(PP))
    # ------- o Rojão
    b = boca(t); pav = 1 - .97 * cl((t - TAC) / (TEX_ - TAC)); fl = 0
    if t < TAC + .15: Y = topo - 205 - 26 * abs(math.sin(t * 6)) * (t < .9); rojao(c, 540, Y - 22 * math.sin(math.pi * cl((t - w('ini', 'bora')) / .3)), .62, bal(t, 3, .8), t, b, (.1, -.5) if t < 1.5 else (0, .5) if t < 4 else (.1, -.7), 1 if t < TAC - .1 else 1, 0, alegre=.8 if t < 1 or t > TAC - .1 else .2)
    elif t < TEX_:
        k = io((t - TAC - .15) / .7); x0, y0 = 540, topo - 205; vi = math.sin(math.pi * cl(u)) if tr and i > 0 else 0; ts = i == 10; tre = 6 * math.sin(t * 60) if ts and t > I["p1"] - 1.2 else 0
        x1, y1 = 176 + 90 * vi + bal(t, 7, .7), 1130 - 60 * vi + bal(t, 16, .55)
        if ts: x1, y1 = 176 + tre, 1130 + bal(t, 9, 1.2)
        z = io((t - TEX_ + .38) / .36); x1 += (540 - x1) * z; y1 += (760 - y1) * z
        rojao(c, 540 + (x1 - 540) * k, (860 - 205) * (1 - k) + y1 * k - 170 * math.sin(math.pi * k), .62 + .1 * k + .25 * z, (12 + 48 * vi) * k + bal(t, 3, .6) + 720 * z * z * 0, t, b, (.8, -.1) if not ts else (.7, -.5), pav, max(vi, math.sin(math.pi * k), z) * 1.1 + .22 * (k > .9), alegre=.9 * (0 < min([t - TN[q] for q in KS if t >= TN[q]] or [9]) < 1.2))
    elif i == 10:   # volta de paraquedas, chamuscado
        v = ez((t - TEX_ - .7) / 1.1); 
        if v > 0:
            x, y = 158 + bal(t, 14, .4) * (1 - v), -300 + 1440 * v; 
            if v < .995:
                with At(c, x, y - 250, .8, bal(t, 8, .5)): linha(c, [(-120, -20), (0, 170)], PT, 6); linha(c, [(120, -20), (0, 170)], PT, 6); q = cur([(-150, 0), (-120, -100), (0, -150), (120, -100), (150, 0), (75, -24), (0, 0), (-75, -24)]); xi(c, q, VM, 9); talhos(c, q, PP, 1.57, 30, 14, (.4, .8), 1, 3)
            rojao(c, x, y, .72, bal(t, 5, .5), t, b, (.7, -.2), 0, 0, True, alegre=.8)
    elif i == 11: rojao(c, 175 + (0 if u > 1 else (io(u) - 1) * 17), 1195 + bal(t, 8, .5), .58, bal(t, 4, .6), t, b, (.7, .3), 0, 0, True, alegre=.3)
    elif i == 12:
        k = io(u); rojao(c, 175 + (540 - 175) * k, 1195 - 200 * math.sin(math.pi * k) - 34 * abs(math.sin(t * 6.3)) * (u > 1), .58 + .28 * k, 360 * k + bal(t, 4, .8) * k, t, b, (0, -.2), 0, 0, k < .5, alegre=1)
    legenda(c, t)
    if t > DT - 4.2 and CRED: z = min(27, 27 * 900 / tw(CRED, "b", 27)); a = tw(CRED, "b", z); c.drawPath(tosco(ret(540 - a / 2 - 16, 1752, a + 32, 42)), P(PT, 210)); c.drawString(CRED, 540 - a / 2, 1782, F("b", z), P(PP))
    c.restore()
    c.drawImageRect(TEX[BOIL[0]], skia.Rect.MakeWH(W, H), skia.SamplingOptions(skia.FilterMode.kLinear))
    b = P(PP, 255, 26); c.drawPath(tosco(ret(-4, -4, W + 8, H + 8), 24, 4, 3), b)
def png(t): s = skia.Surface(W, H); quadro(s.getCanvas(), t); return s.makeImageSnapshot()
if __name__ == "__main__":
    if sys.argv[1] == "folha":
        ts = [float(x) for x in sys.argv[2].split(",")]; n = min(len(ts), int(sys.argv[4]) if len(sys.argv) > 4 else 6); ww = 1080 if len(ts) == 1 else 1960 // n; hh = ww * 16 // 9; s = skia.Surface(ww * n, hh * ((len(ts) + n - 1) // n)); c = s.getCanvas()
        for i, t in enumerate(ts): x, y = i % n * ww, i // n * hh; c.drawImageRect(png(t), skia.Rect.MakeXYWH(x, y, ww, hh), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); c.drawString(f"{t:.1f}", x + 6, y + 22, F("b", 24), P("#ffffff"))
        s.makeImageSnapshot().save(sys.argv[3], skia.kPNG)
    elif sys.argv[1] == "tempos": json.dump({"SEAM": SEAM, "TN": TN, "TEX": TEX_, "TNAT": TNAT, "TAC": TAC, "TDEZ": TDEZ, "TBR": TBR}, open(AQ + "/tempos.json", "w"), indent=1)
    else:
        i, n = int(sys.argv[1]), int(sys.argv[2]); N = round(DT * FPS); a, b = N * i // n, N * (i + 1) // n
        p = subprocess.Popen(f"ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgba -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p p{i}.mp4", shell=True, stdin=subprocess.PIPE); s = skia.Surface(W, H)
        for f in range(a, b): c = s.getCanvas(); quadro(c, f / FPS); p.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait()
