# A LARANJA SOBE O EDIFÍCIO VITAMINA C (HQ animada) | python3 filme.py tempos ; folha 0,1,5 x.png ; quadro 3.2 x.png ; 0 2 & 1 2
import json, sys, subprocess, re, numpy as np
from frutas import *
from scipy.io import wavfile
T = json.load(open("tempo.json")); I, VD, DT = T["ini"], T["vd"], T["dur"]; WD = json.load(open("words.json")); FPS = 30
def wt(k, p, n=0, f=0): return I[k] + [x for x in WD[k] if re.sub(r"\W", "", x[0].lower()).startswith(p)][n][1 + f]
ENV = {}
for k in I: a = wavfile.read(f"v/{k}.wav")[1].astype(np.float32) / 32768; h = 1470; e = np.sqrt([float((a[i:i + h] ** 2).mean()) for i in range(0, len(a), h)]); ENV[k] = e / (np.percentile(e, 92) + 1e-6)
def fala(t):
    for k in I:
        if I[k] <= t < I[k] + VD[k]: i = int((t - I[k]) * 30); return float(cl(ENV[k][min(i, len(ENV[k]) - 1)] * 1.05 - .08))
    return 0.
P = ["p10", "p9", "p8", "p7", "p6", "p5", "p4", "p3", "p2", "chu"]
INF = {"p10": ("10º", "CARAMBOLA", 61, "#ffe23a", "#ff8a00", "carambola", "sessenta"), "p9": ("9º", "MORANGO", 64, "#ff5b6b", "#c20f3c", "morango", "sessenta"), "p8": ("8º", "MANGA", 66, "#ffc21a", "#f0461f", "manga", "sessenta"), "p7": ("7º", "KIWI", 71, "#a8e04a", "#3c8a2c", "kiwi", "setenta"),
       "p6": ("6º", "MAMÃO", 82, "#ffa03a", "#e8431a", "mamão", "oitenta"), "p5": ("5º", "GOIABA", 99, "#d4ee5a", "#5f9a2a", "goiaba", "noventa"), "p4": ("4º", "MEXERICA", 112, "#ff9a3a", "#e8350c", "mexerica", "cento"), "p3": ("3º", "CAJU", 219, "#ffd23a", "#f02c1d", "caju", "duzentos"),
       "p2": ("2º", "ACEROLA", 941, "#ff5050", "#a00b2c", "acerola", "novecentos"), "p1": ("1º", "CAMU-CAMU", 2000, "#ff6fae", "#8a1160", "camucamu", "passa")}
ROT = {"p5": "BRANCA", "p8": "PALMER", "p6": "PAPAIA", "p4": "RIO"}
NOME = {k: wt(k, INF[k][5]) for k in INF}; NUM = {k: wt(k, INF[k][6]) for k in INF}
GAG = {"p10": wt("p10", "me") - .2, "p9": wt("p9", "semente"), "p8": wt("p8", "com") - .05, "p7": wt("p7", "e", 1), "p6": wt("p6", "com") - .05, "p5": wt("p5", "e", 1), "p4": wt("p4", "minha") - .05, "p3": wt("p3", "de") - .02, "p2": wt("p2", "desse") - .06}
SA = {k: I[k] - .44 for k in P}; DU = .5            # a câmera sobe
TB, TC, TD = wt("ini", "ué") - .08, wt("ini", "vou") - .05, wt("ini", "e", 0) + .02   # abertura: prédio, "vou subir", elevador
TD = wt("ini", "ver") - .1; TR = I["p1"] + .02; TV = I["vir"] - .12; TF = I["fim"] - .15
# ---------- legenda em balão
CH = []
for k in I:
    b = []
    for w, a, e in WD[k]:
        b.append([w.upper(), I[k] + a, I[k] + e])
        if re.search(r"[.!?:]$", w) and not (w.endswith(":") and len(b) < 2) or (w.endswith(",") and len(b) >= 3): CH.append([k, b]); b = []
    if b: CH.append([k, b])
for i, q in enumerate(CH): q.append(min(CH[i + 1][1][0][1] - .07 if i + 1 < len(CH) else 99, q[1][-1][2] + .55))
def leg(c, t, cx, cy, ponta, lim=760, grito=None):
    for k, b, f in CH:
        if b[0][1] - .06 <= t < f:
            ws = [[w if t >= a - .05 else "\u2007" * 0 + w, a, e] for w, a, e in b]; vis = [w for w in ws if t >= w[1] - .05] or ws[:1]
            g = grito if grito is not None else any("?!" in w[0] or w[0] == "FORA" for w in b); balao(c, _mask(ws, t), t, cx, cy, ponta, t - b[0][1] + .06, lim, g)
def _mask(ws, t): return [M_(w[0], w[1], w[2], t if any(abs(w[1] - NOME[k]) < .02 or (k == "p1" and abs(w[1] - TR) < 1.3 and w[1] < NUM["p1"] - .3) for k in INF) else 99) for w in ws]
class M_(tuple):
    def __new__(s, w, a, e, t): return tuple.__new__(s, (w if t >= a else H_(w), a, e))
class H_(str): pass
import arte
_txt = arte.txt
arte.txt = lambda c, t, *a, **k: None if isinstance(t, H_) else _txt(c, t, *a, **k)
txt = arte.txt
# ---------- peças
def selo(c, pos, x, y, s, t0=9): k = el(t0 / .2, 2.4); c.save(); c.translate(x, y); c.scale(k, k); estouro(c, 0, 0, s, "#ffffff", "#ffd21f", 13, .78, .2, 9, 7); txt(c, pos, 0, s * .28, s * .86, "#e8262b", "b"); c.restore()
def trava(c, k, t, y=1400, rot=-2.5):   # posição + nome + mg contando
    pos, nm, mg, a, b, _, _ = INF[k]; t1 = t - NOME[k]; t2 = t - NUM[k]
    c.save(); c.translate(540, y); c.rotate(rot); c.translate(-540, -y)
    if t1 > 0: letra(c, nm + "!", 620, y, 176, a, b, t1 + .06, mw=760, cont="#ffffff")
    if t2 > 0:
        q = cl(t2 / .55); v = mg * (1 - (1 - q) ** 3); tx = (f"+{int(v):,}".replace(",", ".") if mg == 2000 else f"{round(v)}") + " mg"; g = el(t2 / .18, 2.6) * (1 + .05 * math.sin(t * 30) * (q < 1)); s = 104 if mg < 900 else 128
        c.save(); c.translate(600, y + 118); c.scale(g, g); letra(c, tx, 0, 0, s, "#ffffff", "#9be3ff", f="l", pulo=False, mw=620); c.restore()
        if k in ROT and t2 > .25: w = larg(ROT[k], "c", 38) + 40; c.save(); c.translate(905, y + 84); c.rotate(4); ink(c, ret_(-w / 2, -32, w, 52, 12), "#ffffff", None, 6, 4, 5); txt(c, ROT[k], 0, 8, 38); c.restore()
    c.restore(); selo(c, pos, 130, y + 18, 124 if k != "p1" else 140, t - I[k] + .05)
def grade(c, r, col, w, d):   # azulejo
    x0, y0, x1, y1 = r
    for x in range(int(x0), int(x1), d): c.drawLine(x, y0, x, y1, ps(col, w, boil=False))
    for y in range(int(y0), int(y1), d): c.drawLine(x0, y, x1, y, ps(col, w, boil=False))
def quadro(c, x, y, w, h, col="#ffb400", rot=0, fn=None): c.save(); c.translate(x, y); c.rotate(rot); ink(c, ret_(-w / 2, -h / 2, w, h, 8), col, mix(col, K, .35), 8, 5, 6); ink(c, ret_(-w / 2 + 20, -h / 2 + 20, w - 40, h - 40), "#bfeaf5", None, 6, 0, 0); fn and fn(); c.restore()
def halter(c, x, y, L, r, rot=0): c.save(); c.translate(x, y); c.rotate(rot); ink(c, ret_(-L, -9, 2 * L, 18, 8), "#d5dbe8", None, 7, 2, 3); [ink(c, ret_(s * L - 20 + s * q, -r * f, 40, 2 * r * f, 9), "#3a3350", "#0c0914", 8, 3, 4) for s in (-1, 1) for q, f in ((0, 1), (38, .74))]; c.restore()
PAR = {"ter": ("#8fd8ee", "#3b9fd6"), "p10": ("#3d2f9e", "#171052"), "p9": ("#ff9ecb", "#ff5aa5"), "p8": ("#8ff0e0", "#2fb9b0"), "p7": ("#ffdf70", "#ff9a3a"), "p6": ("#cdb8ff", "#9a74f0"), "p5": ("#ffc9a3", "#f58a5c"), "p4": ("#9be36b", "#3fa64a"), "p3": ("#7fd0ff", "#2f7fe0"), "p2": ("#ffd21f", "#ff7a1a")}
def moveis(c, k, t):
    if k == "ter":
        ink(c, ret_(520, 560, 460, 690, 14), "#e8453c", "#8f1230", 10); ink(c, ret_(570, 620, 360, 630, 8), "#2b2347", "#0c0914", 8, 0, 0); txt(c, "TÉRREO", 750, 540, 84, K, "b")
    if k == "p10":
        for i in range(26): faisca(c, 440 + (i * 197) % 620, 90 + (i * 311) % 780, 9 + 7 * math.sin(t * 4 + i * 2), "#ffe23a")
        for i, h in enumerate(("#ff5aa5", "#22d3e6", "#ffe23a")): a = math.sin(t * 2 + i * 2.1) * 260; c.drawPath(poli([(740, 0), (620 + a, 1250), (860 + a, 1250)]), pf(h, .22))
        for i in range(6): ink(c, ret_(400 + i * 116, 1180, 116, 70), ("#ff5aa5", "#22d3e6", "#ffe23a")[(i + int(t * 4)) % 3], None, 6, 0, 0)
    if k == "p9":
        ink(c, ret_(560, 420, 380, 620, 190), "#ff3f93", "#a3145b", 9); ink(c, ret_(600, 462, 300, 540, 150), "#ffe3f0", "#ffb3d4", 7, 0, 0)
        for i in range(11): a = math.pi * (1 + i / 10); ink(c, ell(750 + math.cos(a) * 172, 620 + math.sin(a) * 172, 17), "#fff3a8" if (i + int(t * 6)) % 2 else "#ffb400", None, 6, 0, 0)
    if k == "p8": grade(c, (400, 60, 1080, 1250), "#4fcabf", 5, 92); ink(c, ret_(470, 430, 560, 360, 26), "#eafcff", "#a7e6f2", 10); ink(c, ret_(440, 1010, 640, 90, 30), "#ffffff", "#a9cfe0", 9); ink(c, ret_(680, 1100, 130, 150), "#ffffff", "#a9cfe0", 9); ink(c, ret_(480, 920, 80, 96, 10), "#ff5aa5", "#a3145b", 8); [ink(c, ret_(494 + i * 26, 850, 14, 90, 6), h, None, 5, 0, 0) for i, h in enumerate(("#ffd21f", "#2b57d8"))]
    if k == "p7":
        for x in range(430, 1080, 130): c.drawRect(skia.Rect.MakeXYWH(x, 60, 56, 1190), pf("#ff9a3a", .45))
        ink(c, ret_(446, 560, 84, 470, 40), "#ffffff", None, 9); c.save(); c.clipPath(ret_(446, 600, 84, 390), skia.ClipOp.kIntersect, True)
        for i in range(-2, 9): y = 600 + i * 66 - (t * 90) % 132; c.drawPath(poli([(446, y + 60), (530, y), (530, y + 33), (446, y + 93)]), pf(("#e8262b", "#2b57d8")[i % 2])) 
        c.restore(); ink(c, ret_(438, 560, 100, 44, 12), "#d5dbe8", "#7c88a6", 8, 0, 0); ink(c, ret_(438, 986, 100, 44, 12), "#d5dbe8", "#7c88a6", 8, 0, 0); ink(c, ret_(580, 640, 400, 470, 60), "#d4263a", "#7c0d2c", 10); ink(c, ret_(720, 1110, 110, 140), "#aab4cc", "#5c6788", 9)
    if k == "p6":
        for i in range(5): a = math.sin(t * 1.6 + i) * 14; c.drawLine(480 + i * 130, 60, 480 + i * 130 + a, 470 + (i % 2) * 70, ps(K, 6)); faisca(c, 480 + i * 130 + a, 480 + (i % 2) * 70, 44, ("#ffe23a", "#ff7ab0", "#7fe0ff")[i % 3])
        for i, (q, h) in enumerate((("A", "#ff5a5a"), ("B", "#3aa0ff"), ("C", "#ffd21f"))): ink(c, ret_(430 + i * 96, 1160 - (i == 1) * 0, 88, 88, 10), h, mix(h, K, .4), 8); txt(c, q, 474 + i * 96, 1230, 76, "#ffffff", "b")
    if k == "p5": ink(c, ret_(520, 470, 420, 780, 10), "#7a4bd0", "#3a1b80", 10); ink(c, ret_(566, 520, 328, 260, 8), "#9a6df0", "#5a2fb0", 7, 0, 0); ink(c, ell(890, 900, 20), "#ffd21f", None, 7, 0, 0)
    if k == "p4":
        for x, y, r in ((500, 560, -5), (1000, 600, 6)): quadro(c, x, y, 190, 230, "#ffb400", r, lambda: laranja(c, 0, 14, .6, t + x, "feliz", pe=False))
        ink(c, ret_(440, 940, 620, 250, 50), "#d83a8c", "#7c145b", 10); ink(c, ret_(410, 1040, 120, 200, 44), "#ef5aa5", "#9a1f68", 9); ink(c, ret_(970, 1040, 120, 200, 44), "#ef5aa5", "#9a1f68", 9)
    if k == "p3":   # sala toda presa no teto
        c.save(); c.translate(0, 1310); c.scale(1, -1); ink(c, ret_(440, 1010, 600, 190, 40), "#ff7a1a", "#a8330c", 10); ink(c, ret_(410, 1090, 110, 160, 36), "#ff9a3a", "#c24a12", 9); ink(c, ret_(970, 1090, 110, 160, 36), "#ff9a3a", "#c24a12", 9); c.restore()
        c.drawLine(1010, 1250, 1010, 1000, ps(K, 10)); ink(c, poli([(940, 1000), (1080, 1000), (1046, 900), (974, 900)]), "#ffe23a", "#f0a000", 8)
    if k == "p2": halter(c, 560, 1196, 90, 50); ink(c, ret_(930, 380, 120, 420, 50), "#d4263a", "#7c0d2c", 10); c.drawLine(990, 60, 990, 380, ps(K, 12)); [ink(c, ret_(450, 470 + i * 130, 200, 22), "#8a4a1c", None, 7) or halter(c, 550, 436 + i * 130, 62, 30) for i in range(2)]
PL = ["ter"] + P
def pagina(c, k, t, so_movel=False):   # um andar = uma tela
    if k == "chu": return cobertura(c, t)
    a, b = PAR[k]; c.drawRect(skia.Rect.MakeXYWH(0, 0, W, 1260), pf(a)); c.drawRect(skia.Rect.MakeXYWH(0, 0, W, 1260), ret(b, (740, 760), (740, 1900) if k != "p10" else (740, 1500), 20, 1, 1.)); moveis(c, k, t)
    ink(c, ret_(396, 1244, 720, 42), "#8a4a1c", "#4a2008", 9, 0, 0); ink(c, ret_(-20, -24, 1120, 84), "#fff6df", "#c9b48a", 9, 0, 0)
    fch = mix(b, K, .35); c.drawRect(skia.Rect.MakeXYWH(0, 1286, W, 640), pf(fch))
    for j in range(8):
        for i in range(-1, 7): ink(c, ret_(i * 190 + (j % 2) * 95, 1290 + j * 80, 182, 72, 8), mix(fch, "#ffffff", .1), fch, 5, 0, 0, .5)
    c.drawRect(skia.Rect.MakeXYWH(0, 1286, W, 640), ret(K, (0, 1400), (0, 2150), 18, 0, 1.)); poco(c)
def poco(c): ink(c, ret_(-20, -10, 416, 1940), "#2b2347", "#0c0914", 10, 0, 0, .3); [c.drawLine(x, 0, x, 1920, ps("#6a5cb0", 9)) for x in (36, 362)]; [c.drawLine(36, y, 362, y, ps("#4a3e86", 7)) for y in range(60, 1920, 160)]
def cabine(c, t, humor, olha, sobe=0., dy=0., br=None, rot=0, cr=False, pulo=0.):
    c.save(); c.translate(0, dy); c.drawLine(200, -200, 200, 650, ps("#aab4cc", 12)); ink(c, ret_(40, 690, 320, 560, 10), "#ffd86b", "#f08a1a", 10, 6, 8); [c.drawLine(x, 700, x, 1240, ps("#c26a08", 7)) for x in range(80, 350, 48)]
    laranja(c, 200, 1068 - pulo, 1.3, t, humor, olha, fala(t), rot, 1 - sobe * .08, 1 + sobe * .12, br=br or [((-104, 62), "aberta", 18), ((104, 62), "aberta", -18)], cr=cr); ink(c, poli([(20, 700), (60, 636), (340, 636), (380, 700)]), "#e8262b", "#8f1230", 10); ink(c, ell(200, 630, 34), "#ffd21f", "#f08a00", 8); ink(c, ret_(20, 1228, 360, 44, 8), "#e8262b", "#8f1230", 10); c.restore()
def morador(c, k, t, x, y, s, **q):
    n = {"p10": carambola, "p9": morango, "p8": manga, "p7": kiwi, "p6": mamao, "p5": goiaba, "p4": mexerica, "p3": caju, "p2": acerola}[k]; t1 = t - NOME[k]
    if t1 < 0:   # só a sombra antes do nome
        p = skia.Paint(ColorFilter=skia.ColorFilters.Blend(cor(K), skia.BlendMode.kSrcIn)); c.saveLayer(None, p); n(c, x, y, s, t, pisca=False, **q); c.restore(); txt(c, "?", x, y + s * 62, s * 170, "#ffffff", "b")
    else:
        e = mola(t1 * 1.5 + .12); raios(c, x, y, "#ffffff", 14, t * .5, .5 * (1 - cl(t1 / .5))); n(c, x, y + (1 - e) * 60, s * lerp(.7, 1, e), t, **q)
def sala(c, k, t, mov=True):
    u = t - SA[k]; e = sm(u / DU); i = PL.index(k)
    if e < 1: c.save(); c.translate(0, e * H); pagina(c, PL[i - 1], t); so(c, PL[i - 1], t); c.restore(); c.save(); c.translate(0, (e - 1) * H); pagina(c, k, t); so(c, k, t); c.restore()
    else: pagina(c, k, t); so(c, k, t)
    v = math.sin(math.pi * cl(u / DU)) if u < DU else 0
    if v > .05: R = random.Random(int(t * 30)); [c.drawLine(x, y, x, y + 300 * v, ps("#ffffff", R.uniform(4, 11), .75, False)) for x, y in [(R.uniform(0, W), R.uniform(-100, H)) for _ in range(26)]]
    # a coroa foge na frente
    cy = lerp(1100, 190, el(cl(u / .7), 1.2)) if u < .9 else 190 - sm((t - (SA[k] + 1.15)) / .3) * 420
    if k != "chu" and cy > -150: coroa(c, 200, cy + 250, 50, math.sin(t * 8) * 10, t)
    hm = {"p10": "choque", "p9": "bravo", "p8": "feliz", "p7": "choque", "p6": "feliz", "p5": "choque", "p4": "choque", "p3": "choque", "p2": "choque", "chu": "feliz"}[k]; t1 = t - NOME.get(k, 99); q = math.sin(cl(t1 / .3) * math.pi) * 46 if 0 < t1 < .3 else 0
    cabine(c, t, hm if t1 > 0 else "bravo" if k != "chu" else "choque", (.9, -.1) if t > I[k] - .05 else (0, -1), v, -v * 26 + (mola(u - DU + .05) - 1) * 24 * (u > DU), pulo=q, rot=-6 * math.sin(t * 9) * (t1 > 0) * (t1 < .8))
def so(c, k, t):   # morador no lugar dele
    if k in ("chu", "ter"): return
    if k == "p3": return morador(c, k, t, 740, 560 + math.sin(t * 2.6) * 10, 1.9, rot=180 + math.sin(t * 2.2) * 4, fala=.6 + .3 * math.sin(t * 8))
    if k == "p2": halter(c, 740, 690 + math.sin(t * 5) * 26, 190, 92)
    y = {"p10": 950, "p9": 930, "p8": 930, "p7": 870, "p6": 900, "p5": 950, "p4": 930, "p2": 980}[k]; q = {"p7": dict(perna=False), "p9": {}, "p10": dict(rot=math.sin(t * 3) * 9), "p2": dict(forte=True, br=[((-128, -128 + math.sin(t * 5) * 14), "punho", -44), ((128, -128 + math.sin(t * 5) * 14), "punho", 44)])}.get(k, {})
    s = {"p6": 1.75, "p7": 2.1, "p2": 1.7, "p4": 1.9}.get(k, 2.); morador(c, k, t, 740, y - abs(math.sin(t * 4)) * 10, s, olha=(-.8, .1), **q)
# ---------- quadros de piada, cada um com enquadramento próprio
def fundo(c, a, b, x=540, y=960, rq=1500, n=0, rot=0, al=.35): c.drawPaint(pf(a)); n and raios(c, x, y, b, n, rot, al); c.drawPaint(ret(b, (x, y), (x, y + rq), 22, 1, 1.))
def espia(c, t, x, y, r, humor, olha, col="#ffd21f", s=1.): c.save(); ink(c, ell(x, y, r), col, "#ff8a1a", 12, 7, 9); c.clipPath(ell(x, y, r - 5), skia.ClipOp.kIntersect, True); laranja(c, x, y + r * .22, r / 118 * s, t, humor, olha, fala(t), math.sin(t * 9) * 3, pe=False, br=[]); c.restore(); c.drawPath(ell(x, y, r), ps(K, 12))
def tag(c, k, x, y, rot=-4): tx = f"{INF[k][0]} · {INF[k][2]} mg"; w = larg(tx, "l", 62) + 60; c.save(); c.translate(x, y); c.rotate(rot); ink(c, ret_(-w / 2, -58, w, 84, 16), "#ffe23a", "#ffae1a", 8, 6, 7); txt(c, tx, 0, 8, 62, K, "l"); c.restore()
def piada(c, k, t, u):
    if k == "p10":   # parede de medir altura
        fundo(c, "#ffe9b8", "#ffc46b", 540, 300); ink(c, ret_(470, 420, 140, 1000, 6), "#ffffff", None, 9)
        for i in range(21): y = 1400 - i * 48; c.drawLine(470, y, 470 + (100 if i % 5 == 0 else 50), y, ps(K, 7, boil=False))
        c.drawRect(skia.Rect.MakeXYWH(0, 1420, W, 500), pf("#b5651d")); c.drawRect(skia.Rect.MakeXYWH(0, 1420, W, 500), ret("#5b2a0c", (0, 1420), (0, 2000), 20)); c.drawLine(0, 1420, W, 1420, ps(K, 12))
        laranja(c, 262, 1120 - abs(math.sin(t * 7)) * 14, 2., t, "bravo", (.9, -.5), fala(t), br=[((-100, 60), "punho", 16), ((100, 60), "punho", -16)]); carambola(c, 790, 1076, 2.2, t, "metido", (-.8, 0), br=[((-96, 64), "punho", 30), ((94, -84), "joia", 24)])
        ya = 1120 - 2 * 100; yb = 1076 - 2.2 * 122; q = sm(u / .3); c.drawLine(40, ya, 40 + 560 * q, ya, ps("#e8262b", 12)); c.drawLine(1040 - 560 * q, yb, 1040, yb, ps("#2b9a3a", 12)); txt(c, "57", 110, ya - 22, 92, "#e8262b", "l"); txt(c, "61", 966, yb - 22, 92, "#2b9a3a", "l")
        if u > .22: k_ = el((u - .22) / .2, 2.5); c.save(); c.translate(540, 720); c.scale(k_, k_); estouro(c, 0, 0, 150, "#ff3b4e", "#a80a35", 13); letra(c, "SÓ 4!", 0, 30, 104, "#ffffff", "#ffe27a", pulo=False); c.restore()
        leg(c, t, 540, 330, (300, 880), 820)
    if k == "p9":   # passarela
        fundo(c, "#2a1458", "#0c0524", 540, 1000, 1000); [c.drawPath(poli([(x, -50), (540 - 330 + s_ * 60, 1560), (540 + 330 + s_ * 60, 1560)]), pf(h, .25)) for x, h, s_ in ((140, "#ff5aa5", math.sin(t * 2)), (940, "#22d3e6", math.cos(t * 2)))]
        ink(c, poli([(380, 700), (700, 700), (1020, 1960), (60, 1960)]), "#ff5aa5", "#b01f78", 12, 0, 0); [c.drawLine(540 + s_ * (160 + q * 320), 700 + q * 1260, 540 + s_ * (160 + q * 320), 700 + q * 1260, ps("#fff3a8", 26, boil=False)) for s_ in (-1, 1) for q in [((j / 8 + t * .5) % 1) ** 1.6 for j in range(8)]]
        for i in range(8): x = (i % 2) * 860 + 110 + (i * 37) % 60 - 30; y = 1180 + i // 2 * 120; ink(c, ell(x, y, 58), "#140a30", None, 8, 0, 0)
        R = random.Random(int(t * 7)); [faisca(c, R.choice((R.uniform(60, 240), R.uniform(840, 1020))), R.uniform(980, 1300), R.uniform(40, 90)) for _ in range(3)]
        g = sm(u / 2.); morango(c, 540 + math.sin(t * 5.2) * 26, lerp(980, 1060, g), lerp(2.3, 3.1, g), t, "metido", rot=math.sin(t * 5.2) * 6, oculos=True, anda=.8, br=[((-112, 70), "punho", 40), ((112, 70), "punho", -40)])
        if u < 1.45 and u > .25: s_ = lerp(2.3, 3.1, g); txt(c, "SEMENTE!", 205, 800, 70, "#ffe27a", "b"); q = skia.Path(); q.moveTo(215, 822); q.quadTo(230, 920, 540 - 74 * s_ - 6, 1020 - 30 * s_ + 20); c.drawPath(q, ps(K, 20)); c.drawPath(q, ps("#ffe27a", 9))
        espia(c, t, 890, 740, 128, "bravo", (-.8, .4)); leg(c, t, 540, 350, (880, 620), 800); tag(c, k, 300, 1540)
    if k == "p8":   # sorriso com fiapo
        fundo(c, "#9af2e6", "#2fb9b0", 540, 900); grade(c, (0, 0, W, H), "#62d5c9", 6, 135); z = mola(u * 1.3 + .1); manga(c, 540, 1060, 4.6 * lerp(.8, 1, z), t, "choque" if u < .35 else "feliz", (math.sin(t * 9) * .3, .9), perna=False, rot=math.sin(t * 8) * 2.5, br=[])
        d = math.sin(t * 15) * 60; q = skia.Path(); q.moveTo(-20, 1120 - d); q.quadTo(540, 1480 + abs(d) * .4, 1100, 1120 + d); c.drawPath(q, ps(K, 17, boil=False)); c.drawPath(q, ps("#ffffff", 9, boil=False)); luva(c, 62, 1180 - d, 92, "punho", -60); luva(c, 1018, 1180 + d, 92, "punho", -120)
        espia(c, t, 170, 690, 118, "feliz", (.6, .7)); leg(c, t, 560, 330, (210, 590), 800); tag(c, k, 790, 1560)
    if k == "p7":   # barbearia
        fundo(c, "#ffe48a", "#ff9a3a", 540, 900); [c.drawRect(skia.Rect.MakeXYWH(x, 0, 64, H), pf("#e8262b", .16)) for x in range(0, W, 150)]; ink(c, ret_(130, 700, 820, 1300, 90), "#d4263a", "#7c0d2c", 12); g = cl((u - .25) / .8)
        kiwi(c, 540, 1010, 3.5, t, "choque", (.5, .5), perna=False, espuma=cl(u / .25) * (1 - g * .6), raspado=g, br=[]); ink(c, poli([(150, 1290), (540, 1236), (930, 1290), (1080, 1960), (0, 1960)]), "#ffffff", "#a9cfe0", 11, 0, 0)
        R = random.Random(8)
        for i in range(34): t_ = u - .3 - i * .018; a = R.uniform(-.4, 1.2); v = R.uniform(300, 900); t_ > 0 and c.drawLine(820 + math.cos(a) * v * t_, 1000 - math.sin(a) * v * t_ + 900 * t_ * t_, 820 + math.cos(a) * v * t_ + 22, 1000 - math.sin(a) * v * t_ + 900 * t_ * t_ + 26, ps("#3a230c", 9, boil=False))
        c.save(); a = g * 1.5 - .5; c.translate(540 + math.cos(a) * 400, 1010 + math.sin(a) * 370); c.rotate(math.degrees(a) + 90 + math.sin(t * 40) * 3); ink(c, ret_(-30, -60, 60, 46, 8), "#d5dbe8", "#7c88a6", 9); ink(c, ret_(-13, -14, 26, 190, 12), "#2b57d8", "#101f6b", 9); c.restore(); luva(c, 540 + math.cos(a) * 400 - math.sin(a) * -60, 1010 + math.sin(a) * 370 + 150, 74, "punho", 180)
        letra(c, "NA RÉGUA!", 590, 1500, 150, "#ffe23a", "#ff6a00", u - .5, mw=560, rot=-3); espia(c, t, 176, 660, 120, "choque", (.8, .5)); leg(c, t, 560, 330, (210, 556), 800); tag(c, k, 300, 1620)
    if k == "p6":   # creche
        fundo(c, "#e3d5ff", "#a884f5", 540, 800); ink(c, ret_(-20, 1210, 1120, 800), "#ffd1e6", "#f08ab8", 12, 0, 0); [faisca(c, 110 + i * 215, 560 + 40 * math.sin(t * 2 + i), 34, ("#ffe23a", "#ff7ab0", "#7fe0ff")[i % 3]) for i in range(5)]
        mamao(c, 600, 900, 2.5, t, "feliz", (0, .8), .5, sem=False, br=[((-136, -44), "aberta", -24), ((136, -44), "aberta", 24)])
        for i in range(11): r = i // 4; e = mola(u * 1.4 - i * .05); x = 130 + (i % 4) * 268 + (r == 1) * 110 - (r == 2) * 20; semente(c, x, 1270 + r * 130 + (1 - e) * 500, 58 + r * 8, t, i, "feliz")
        espia(c, t, 166, 740, 122, "feliz", (.6, .8)); leg(c, t, 540, 330, (200, 630), 820)
    if k == "p5":   # aluga-se
        fundo(c, "#ffd9b8", "#f5855c", 540, 900, 1500, 16, t * .15, .3); goiaba(c, 470, 1030, 4.1, t, "sono" if u < .4 else "choque", (.9, .5), verme=0, perna=False, br=[]); q = mola(u * 1.3 - .15, 2.2, 4.5)
        if q > 0: c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1196)); bicho(c, 724, 1204, 2.5, t, max(.05, q), .5 + .5 * math.sin(t * 9)); c.restore(); g = skia.Path(); g.moveTo(590, 1186); g.quadTo(724, 1330, 859, 1186); c.drawPath(g, pf("#fff3c7")); c.drawPath(g, ps(K, 26))
        e = mola(u * 1.3 - .12); c.save(); c.translate(250, lerp(1900, 1420, e)); c.rotate(-7 + 4 * math.sin(t * 5)); ink(c, ret_(-16, 30, 32, 400), "#8a4a1c", None, 9); ink(c, ret_(-210, -110, 420, 170, 14), "#ffffff", "#ffe27a", 11, 8, 10, .6); letra(c, "ALUGA-SE", 0, -12, 112, "#ff3b4e", "#a80a35", pulo=False, mw=380); txt(c, "quarto com vista", 0, 40, 42); c.restore()
        espia(c, t, 160, 640, 116, "choque", (.8, .5)); leg(c, t, 540, 320, (200, 536), 820); tag(c, k, 820, 1560, 4)
    if k == "p4":   # primas
        fundo(c, "#ffb3d4", "#ff5aa5", 540, 950, 1500, 18, t * .3, .35); ink(c, ret_(70, 560, 940, 860, 26), "#ffc21a", "#c26a08", 14, 9, 12); c.save(); pr = ret_(128, 618, 824, 744, 8); ink(c, pr, "#bff0ff", "#5ab8ea", 10, 0, 0); c.clipPath(pr, skia.ClipOp.kIntersect, True)
        a = math.sin(t * 10) * 8 * (1 - cl((u - .5) / .6)); mexerica(c, 712 - a, 1060, 2.25, t, "feliz", (-.9, 0), .6, perna=False, rot=-9, br=[((-168, 62), "aberta", 46), ((110, 90), "aberta", -20)]); laranja(c, 362 + a, 1040, 2.3, t, "choque", (.9, .1), fala(t), 7, .94, 1.04, pe=False, br=[((-92, 90), "aberta", 20), ((96, 100), "aberta", -10)]); luva(c, 330 + a, 1222, 64, "aberta", 200); c.restore(); c.drawPath(pr, ps(K, 10))
        R = random.Random(4)
        for i in range(9): x = 90 + i * 112; y = 1500 - ((t * 190 + i * 340) % 1150); s_ = 30 + i % 3 * 12; ink(c, liso([(x, y + s_), (x - s_, y), (x - s_ * .9, y - s_ * .7), (x - s_ * .4, y - s_ * .8), (x, y - s_ * .35), (x + s_ * .4, y - s_ * .8), (x + s_ * .9, y - s_ * .7), (x + s_, y)]), "#ff2e5f", "#a80a35", 7) if i not in (3, 4, 5) else None
        letra(c, "FAMÍLIA", 540, 1480, 104, "#ffffff", "#ffd1e6", u - .1); leg(c, t, 540, 330, (380, 760), 820); tag(c, k, 840, 1580, 4)
    if k == "p2":   # lupa
        fundo(c, "#ffe14a", "#ff7a1a", 420, 1180, 1500, 20, t * .4, .45); laranja(c, 700, 860, 4.3, t, "choque", (-.9, .8), fala(t), -8, pe=False, br=[]); ink(c, ret_(-20, 1470, 1120, 500), "#3a3350", "#0c0914", 12, 0, 0)
        by = 1290 - abs(math.sin(t * 6)) * 24; ink(c, ell(300, 1270, 214), "#eafcff", "#8fdcf2", 12); halter(c, 300, by - 98, 130, 58); acerola(c, 300, by + 56, .95, t, "bravo", (0, -.4), .4, forte=True, br=[((-112, -132), "punho", -44), ((112, -132), "punho", 44)]); c.drawPath(ell(300, 1270, 214), ps(K, 40, boil=False)); c.drawPath(ell(300, 1270, 214), ps("#d5dbe8", 18, boil=False)); brilho(c, 190, 1120, 34); c.drawLine(458, 1424, 690, 1660, ps(K, 64, boil=False)); c.drawLine(458, 1424, 690, 1660, ps("#e8262b", 40, boil=False)); luva(c, 640, 1610, 88, "punho", 220)
        tag(c, k, 790, 1420, 5); leg(c, t, 540, 330, (640, 700), 820)
def diag(c, q, fn, inv=False):   # o quadrinho novo entra rasgando na diagonal com calha branca
    if q >= 1: return fn()
    x = lerp(-700, W + 500, q); p = poli([(-900, -50), (x + 300, -50), (x - 300, H + 50), (-900, H + 50)]) if not inv else poli([(x + 300, -50), (W + 900, -50), (W + 900, H + 50), (x - 300, H + 50)])
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); fn(); c.restore(); c.drawLine(x + 300, -50, x - 300, H + 50, ps(K, 64, boil=False)); c.drawLine(x + 300, -50, x - 300, H + 50, ps("#ffffff", 36, boil=False))
def andar(c, k, t):
    g = GAG[k]; fim_ = SA[P[P.index(k) + 1]]
    if k == "p3":   # o mundo vira
        a = (mola((t - g) * .9, 1.1, 5) * 180) if t > g else 0; z = 1 + .18 * math.sin(math.pi * cl((t - g) / .7)); c.drawPaint(pf("#1d4f9e")); c.drawPaint(ret("#0c1f52", (540, 960), (540, 2100), 22, 1)); c.save(); c.translate(540, 960); c.rotate(a); c.scale(z, z); c.translate(-540, -960); sala(c, k, t); c.restore(); leg(c, t, 620 if t < g else 560, 250 if t < g else 225, (290, 800) if t < g else (880, 760), 700)
        if t < g or t > g + .25: trava(c, k, t, 1400 if t < g else 560, 2.5)
        return
    if g <= t < fim_ - .02: q = sm((t - g) / .2); sala(c, k, t) if q < 1 else None; diag(c, q, lambda: piada(c, k, t, t - g)); return
    z = 1 + .05 * math.exp(-max(0, t - NOME[k]) * 9) * (t > NOME[k]); c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900); sala(c, k, t); c.restore()
    if t > I[k] - .06: trava(c, k, t, 1400, (-2.5, 2)[P.index(k) % 2])
    leg(c, t, 610, 250, (250, 850), 740)
# ---------- cobertura = igapó
def cobertura(c, t):
    L = cl((t - TR) / .12); a, b = mix("#1a1446", "#ffb45c", L), mix("#070416", "#ff5a7a", L); c.drawRect(skia.Rect.MakeWH(W, H), pf(a)); c.drawRect(skia.Rect.MakeWH(W, H), ret(b, (540, 1000), (540, -500), 20, 0, 1.)); raios(c, 690, 860, "#fff3a8", 18, t * .35, .55 * L)
    vd, ve = mix("#15233f", "#2fa64a", L), mix("#070d1e", "#14613a", L)
    for i, (x, h) in enumerate(((455, 760), (1010, 700), (590, 900), (900, 930))):
        ink(c, liso([(x - 20, h), (x + 20, h), (x + 26, 1180), (x + 74, 1330), (x - 74, 1330), (x - 26, 1180)]), mix("#1a1430", "#8a4a1c", L), mix("#0a0716", "#4a2008", L), 9); [ink(c, ell(x + dx, h + dy + math.sin(t * 1.5 + i) * 5, r, r * .72), vd, ve, 9) for dx, dy, r in ((-70, 10, 90), (74, 6, 92), (0, -56, 104))] if i < 2 else None
    ag = mix("#101a4a", "#22a7d8", L); ink(c, liso([(-60, 1236), (200, 1224), (460, 1238), (760, 1222), (1140, 1238), (1140, 2000), (-60, 2000)]), ag, mix("#070b26", "#0d5a9c", L), 11, 0, 0)
    for i in range(9): x = (i * 263 + t * 60) % 1200 - 60; y = 1290 + i * 62; c.drawPath(liso([(x - 60, y), (x - 20, y - 12), (x + 20, y), (x + 60, y - 10)], False), ps("#ffffff", 8, .25 + .45 * L))
    ink(c, ell(700, 1242, 262, 54), mix("#16304a", "#4fc24a", L), mix("#070d1e", "#1d7a3a", L), 11); ink(c, ell(700, 1230, 226, 36), mix("#1d3d58", "#8be05a", L), None, 6, 0, 0); poco(c)
def topo(c, t):   # chute e revelação
    u = t - TR; sala(c, "chu", t) if t < TR else (cobertura(c, t), cabine(c, t, "choque", (.9, -.2), pulo=abs(math.sin(t * 9)) * 24, rot=math.sin(t * 12) * 4, br=[((-96, -70), "aberta", -20), ((104, -70), "aberta", 20)]))
    dy = lerp(-H, 0, sm((t - SA["chu"]) / DU))
    if t < TR:
        c.save(); c.translate(0, dy); x = 700; p = skia.Paint(ColorFilter=skia.ColorFilters.Blend(cor("#05030f"), skia.BlendMode.kSrcIn)); c.saveLayer(None, p); camu(c, x, 940, 2., t, cr=False, pisca=False); c.restore(); coroa(c, x + 4, 940 - 176, 100, 5, t); faisca(c, x - 60, 700, 46 * abs(math.sin(t * 3)), "#fff3a8")
        txt(c, "?", x, 1080, 380, "#ffe23a", "b"); c.restore(); t0 = TR - 3
        if t > I["chu"] + 1.35:
            letra(c, "CHUTA AÍ!", 560, 1500, 210, "#ffe23a", "#ff6a00", t - I["chu"] - 1.35, rot=-4)
        if t > t0:
            n = TR - t; d = min(3, max(1, math.ceil(n))); f = (3 - n) % 1; s = lerp(1.5, 1, el(f / .3)); c.save(); c.translate(560, 330); c.scale(s, s); estouro(c, 0, 0, 170, ("#ff3b4e", "#ff8a1a", "#22b8e6")[d - 1], "#3a0a4a", 15); letra(c, str(d), 0, 80, 250, "#ffffff", "#ffe27a", pulo=False, f="l"); c.restore()
        else: leg(c, t, 620, 250, (250, 850), 720)
        return
    e = mola(u * 1.4 + .1, 2.4, 5); camu(c, 700, 940 - abs(math.sin(t * 5)) * 16, 2. * lerp(1.5, 1, e), t, "metido", (-.7, .2), .3 if u < .4 else 0)
    R = random.Random(2); [c.save() or c.translate(700 + math.cos(a) * v * (1 - math.exp(-u * 3)), 940 + math.sin(a) * v * (1 - math.exp(-u * 3)) + 260 * u * u) or c.rotate(u * 300 + i * 40) or c.drawRect(skia.Rect.MakeXYWH(-13, -8, 26, 16), pf(h)) or c.restore() for i, (a, v, h) in enumerate([(R.uniform(0, 6.28), R.uniform(200, 900), R.choice(("#ffe23a", "#22d3e6", "#ff5aa5", "#ffffff"))) for _ in range(70)])]
    trava(c, "p1", t, 1400, -2.5); leg(c, t, 620, 250, (250, 850), 740)
    if u < .1: c.drawPaint(pf("#ffffff", 1 - u / .1))
def balanca(c, t):
    u = t - TV; fundo(c, "#8ff0c8", "#1f9f8a", 540, 900, 1500, 16, t * .2, .28); ink(c, ret_(-20, 1430, 1120, 560), "#c2702a", "#6a3210", 12, 0, 0); tk = wt("vir", "três") - TV; n = int(cl((u - tk + .25) / .95) * 20); tot = n / 20
    a = (-13 * (1 - tot) + 2.5 * math.sin(t * 7) * (1 - cl((u - tk - .9) / .5))); ink(c, poli([(500, 760), (580, 760), (640, 1430), (440, 1430)]), "#e8262b", "#8f1230", 12); ra = math.radians(a); X1, Y1, X2, Y2 = 540 - 300 * math.cos(ra), 780 - 300 * math.sin(ra), 540 + 300 * math.cos(ra), 780 + 300 * math.sin(ra)
    c.drawLine(X1, Y1, X2, Y2, ps(K, 50, boil=False)); c.drawLine(X1, Y1, X2, Y2, ps("#ffd21f", 28, boil=False)); ink(c, ell(540, 780, 50), "#ffffff", "#ffd21f", 11)
    for x, y, w_ in ((X1, Y1, 150), (X2, Y2, 196)):
        for s_ in (-1, 1): c.drawLine(x, y, x + s_ * w_, y + 360, ps(K, 8, boil=False))
    for i, (dx, dy) in enumerate([(-80, 0), (-30, 0), (20, 0), (70, 0), (-56, -42), (-6, -44), (44, -42), (-28, -84), (20, -84), (-4, -122)]): q = mola(u * 1.6 - i * .03); ink(c, ell(X1 + dx, Y1 + 322 + dy - (1 - q) * 400, 27), "#b3164e", "#4b0f4f", 7, 2, 3); brilho(c, X1 + dx - 9, Y1 + 312 + dy - (1 - q) * 400, 7)
    PL_ = [(i - (5 - r - 1) / 2, r) for r in range(5) for i in range(5 - r)] + [(-1.5, 1.15), (1.5, 1.15), (0, 2.2), (-.9, 2.9), (.9, 2.9)]
    for i in range(n): dx, r = PL_[i % 20]; q = cl((u - tk + .25 - i * .0475) / .22); laranja(c, X2 + dx * 76, Y2 + 312 - r * 62 - (1 - q) * 700, .42, t, "choque", (0, .4), 0, pe=False, br=[]) if i < 20 else None
    for x, y, w_ in ((X1, Y1, 170), (X2, Y2, 216)): ink(c, liso([(x - w_, y + 352), (x + w_, y + 352), (x + w_ * .72, y + 420), (x - w_ * .72, y + 420)]), "#d5dbe8", "#7c88a6", 10)
    c.save(); c.translate(X1, Y1 + 520); letra(c, "100 g", 0, 0, 108, "#ff6fae", "#8a1160", u - .1, f="l"); c.restore()
    if tot > 0: letra(c, f"{3.5 * tot:.1f} kg".replace(".", ","), X2 - 6, Y2 + 530, 124 if tot < 1 else 136, "#ffb31a", "#f0461f", f="l", pulo=False)
    if u > .35: letra(c, "MESMA VITAMINA C!", 540, 1560, 118, "#ffffff", "#9be3ff", u - .35, mw=940, rot=-2)
    laranja(c, 540, 640, 1.15, t, "triste" if tot < .6 else "choque", (-.8, .7) if tot < .4 else (.8, .6), fala(t), br=[((-106, 44), "aberta", 20), ((106, 44), "aberta", -20)], pe=False); leg(c, t, 540, 300, (560, 560), 860)
# ---------- prédio visto da rua (abertura e fim)
CAMP = [("camu", "p1"), ("acerola", "p2"), ("caju", "p3"), ("mexerica", "p4"), ("goiaba", "p5"), ("mamao", "p6"), ("kiwi", "p7"), ("manga", "p8"), ("morango", "p9"), ("carambola", "p10")]
def predio(c, t, aceso, gente=False, x=430, w=570, y0=420, h=103):
    for i, (q, hh) in enumerate(((20, 700), (190, 980), (930, 820))): ink(c, ret_(q - 40, 1480 - hh, 210, hh + 10), mix("#5a8fd8", "#3b6fc0", i % 2), "#2a4f9a", 9, 0, 0); [ink(c, ret_(q - 14 + a * 84, 1520 - hh + b * 110, 50, 64), "#ffe27a" if (a * 3 + b + i) % 3 else "#2a4f9a", None, 5, 0, 0) for a in range(2) for b in range(hh // 130)]
    ink(c, ret_(x - 24, y0 - 24, w + 48, h * 10 + 70, 10), "#e8453c", "#8f1230", 12, 10, 12)
    for i in range(10):   # i=0 é a cobertura
        y = y0 + i * h; on = aceso(10 - i); ink(c, ret_(x, y, w, h - 12, 6), "#ffe27a" if on else "#2b2347", "#ffae1a" if on else "#0c0914", 8, 0, 0); txt(c, f"{i + 1}º", x + 62, y + 70, 74 if i else 84, K if on else "#ffffff", "b")
        if gente: c.save(); c.clipRect(skia.Rect.MakeLTRB(x + 120, y - (70 if i == 0 else 0), x + w, y + h - 12)); n = CAMP[i][0]; globals()[n](c, x + 196, y + 56, .38 if n != "mamao" else .33, t + i * .7, "feliz", (-.6, .4), br=[((-128, -50), "aberta", -20), ((132, -54 + 30 * math.sin(t * 9 + i)), "aberta", 20)], perna=False, **({"oculos": True} if n == "morango" else {})) ; txt(c, INF[CAMP[i][1]][1], x + 408, y + 64, min(66, 66 * 296 / larg(INF[CAMP[i][1]][1], "b", 66)), K, "b"); c.restore()
        else: [txt(c, "?", x + 210 + j * 130, y + 74, 80, K if on else "#6a5cb0", "b") for j in range(3)]
    ink(c, ret_(-20, 1472, 1120, 500), "#9aa3b8", "#5c6788", 12, 0, 0); ink(c, ret_(-20, 1660, 1120, 400), "#3a3350", "#1a1430", 12, 0, 0)
def abre(c, t):
    if t < TB:   # gancho: pergunta já no quadro 0
        fundo(c, "#ffd21f", "#ff7a1a", 540, 1150, 1500, 20, t * .45, .5); te = wt("ini", "eu"); z = mola((t - te) * 1.3 + .05) if t > te else 0; s = 3.1 * (1 + .1 * z); laranja(c, 540, 1190 + math.sin(t * 7) * 8, s, t, "feliz" if t < te else "metido", (math.sin(t * 3) * .4, -.8) if t < te else (0, 0), fala(t), math.sin(t * 5) * 3, br=[((-132, -40), "aberta", -22), ((132, -40), "aberta", 22)] if t < te else [((-132, 52), "punho", 40), ((134, -64), "joia", 26)], cr=True)
        if t < te - .05: [letra(c, l, 540, y, s_, a, b, mw=980, rot=-3) for l, y, s_, a, b in (("QUE FRUTA TEM", 320, 190, "#ffffff", "#9be3ff"), ("MAIS VITAMINA C?", 520, 220, "#ff5b6b", "#c20f3c"))]
        else: leg(c, t, 540, 380, (540, 760 - 60), 820, True)
        return
    c.drawPaint(pf("#8fe0f5")); c.drawPaint(ret("#3b9fd6", (540, 1500), (540, -300), 22, 0, 1.)); k10, k1 = wt("ini", "décimo"), wt("ini", "primeiro") + .25
    def ac(p): return t >= lerp(k10, k1, (10 - (11 - p)) / 9) if t > TC else False     # p = 1 (térreo do ranking) .. 10 (cobertura)
    z = 1 + .05 * sm((t - TC) / 2); c.save(); c.translate(540, 1000); c.scale(z, z); c.translate(-540, -1000); predio(c, t, lambda p: t > TC and t >= lerp(k10, k1, (p - 1) / 9))
    u = t - TB; yc = lerp(1090, 360, sm((u - .28) / .55)); tf = wt("ini", "fora"); hm = "choque" if t < TC else "bravo"; j = abs(math.sin(t * 9)) * 30 if t > TC else 0; laranja(c, 205, 1290 - j, 1.5, t, hm, (.6, -1) if t < tf + .3 else (.9, -.6), fala(t), br=[((-96, -72), "aberta", -20), ((108, -66), "aberta", 20)] if t < TC else [((-104, 60), "punho", 18), ((118, -84), "aponta", 24)])
    coroa(c, lerp(200, 900, sm((u - .28) / .55)), yc + 40 if yc > 360 else 398, 54, math.sin(t * 6) * 8, t)
    c.save(); c.translate(205, 1530); c.rotate(-3); ink(c, ret_(-170, -56, 340, 128, 14), "#ffffff", "#ffe27a", 10, 7, 9, .6); txt(c, "11º", -108, 2, 66, "#e8262b", "b"); txt(c, "LARANJA", 50, 2, 66, "#e8262b", "b"); txt(c, "57 mg", 0, 56, 54, K, "l"); c.restore()
    if tf < t < TC + .12: q = lerp(2.4, 1, el((t - tf) / .18, 1.2)); c.save(); c.translate(690, 1010); c.rotate(-12); c.scale(q, q); ink(c, ret_(-330, -130, 660, 220, 20), "#ff3b4e", "#a80a35", 14, 10, 12); letra(c, "FORA DO TOP 10!", 0, 32, 150, "#ffffff", "#ffe27a", pulo=False, mw=600); c.restore()
    c.restore(); ink(c, ret_(90, 1640, 900, 96, 20), "#ffffff", "#ffe27a", 9, 6, 8, .7); txt(c, "mg de vitamina C em 100 g de fruta", 540, 1706, 54); leg(c, t, 470, 260, (225, 1130) if t > TC else (225, 1120), 760)
def abre2(c, t):
    if t < TD: return abre(c, t)
    def f(): pagina(c, "ter", t); cabine(c, t, "bravo", (0, -1), pulo=abs(math.sin((t - TD) * 9)) * 40, br=[((-104, 62), "punho", 18), ((100, -96), "aponta", 20)]); coroa(c, 200, lerp(300, -200, sm((t - TD) / .5)), 50, 0, t); veloz(c, 300, 900, 900, t, 40, "#ffffff", .8); leg(c, t, 620, 250, (260, 850), 720); letra(c, "SUBINDO!", 690, 1500, 190, "#ffe23a", "#ff6a00", t - TD, mw=700, rot=-4)
    q = sm((t - TD) / .2); abre(c, t) if q < 1 else None; diag(c, q, f)
def fecha(c, t):
    u = t - TF; c.drawPaint(pf("#ffcf7a")); c.drawPaint(ret("#ff6a8a", (540, 1500), (540, -200), 22, 0, 1.)); raios(c, 700, 420, "#fff3a8", 18, t * .25, .5); predio(c, t, lambda p: True, True)
    laranja(c, 205, 1290 - abs(math.sin(t * 6)) * 14, 1.5, t, "feliz", (0, 0) if u < 1.8 else (0, -.3), fala(t), br=[((-118, -76 + 20 * math.sin(t * 9)), "aberta", -20), ((104, 60), "aberta", -18)]); ink(c, poli([(120, 1142), (128, 1096), (282, 1096), (290, 1142)]), "#2b57d8", "#101f6b", 9); ink(c, ret_(104, 1136, 202, 22, 10), K, None, 6, 0, 0); txt(c, "PORTARIA", 205, 1130, 36, "#ffd21f", "b")
    ts, tn = wt("fim", "sim"), wt("fim", "nunca"); leg(c, t, 470, 260, (225, 1100), 780) if t < ts - .1 else None
    if t > ts - .1: c.save(); g = mola((t - ts + .1) * 1.4); c.translate(300, 260); c.scale(g, g); c.rotate(-4 + math.sin(t * 5) * 2); estouro(c, 0, 0, 200, "#39c463", "#14713a", 15, .8, sq=.72); letra(c, "SIM!", 0, 46, 170, "#ffffff", "#fff3a8", pulo=False); c.restore()
    if t > tn - .1: c.save(); g = mola((t - tn + .1) * 1.4); c.translate(735, 250); c.scale(g, g); c.rotate(4 - math.sin(t * 5) * 2); estouro(c, 0, 0, 250, "#ff3b4e", "#a80a35", 17, .8, sq=.6); letra(c, "NUNCA VI!", 0, 40, 150, "#ffffff", "#fff3a8", pulo=False, mw=390); c.restore()
    if t > tn + .1: letra(c, "COMENTA!", 540, 1600, 150, "#ffe23a", "#ff6a00", t - tn - .1, mw=700)
    txt(c, open("credito.txt").read().strip(), 540, 1712, 29, "#ffffff", "c") 
def quadro_(c, t):
    BOIL[0] = int(t * 8) % 5; c.save(); tr = 0
    for x, f in HIT:
        if 0 <= t - x < .3: tr = max(tr, f * (1 - (t - x) / .3))
    if tr: c.translate(540, 960); c.scale(1.03, 1.03); c.translate(-540 + math.sin(t * 91) * tr, -960 + math.cos(t * 77) * tr)
    if t < SA["p10"]: abre2(c, t)
    elif t >= TF: q = sm((t - TF) / .22); balanca(c, t) if q < 1 else None; diag(c, q, lambda: fecha(c, t))
    elif t >= TV: q = sm((t - TV) / .2); topo(c, t) if q < 1 else None; diag(c, q, lambda: balanca(c, t))
    elif t >= SA["chu"]: topo(c, t)
    else:
        k = [q for q in P if SA[q] <= t][-1]; andar(c, k, t)
    c.restore()
HIT = [(wt("ini", "fora"), 22), (wt("ini", "eu"), 8)] + [(NOME[k], 12 if k not in ("p4", "p2") else 20) for k in P[:-1]] + [(TR, 30)]
if __name__ == "__main__":
    sf = skia.Surface(W, H); c = sf.getCanvas(); a = sys.argv[1]
    if a == "tempos": json.dump(dict(NOME=NOME, NUM=NUM, GAG=GAG, SA=SA, TB=TB, TC=TC, TD=TD, TR=TR, TV=TV, TF=TF), open("tempos.json", "w"), indent=1)
    elif a == "folha":
        ts = [float(x) for x in sys.argv[2].split(",")] if "," in sys.argv[2] else list(np.arange(0, DT, float(sys.argv[2]))); n = 8; e = 270 / W; fo = skia.Surface(270 * min(n, len(ts)), 480 * ((len(ts) + n - 1) // n)); q = fo.getCanvas()
        for i, t in enumerate(ts): c.clear(0xff000000); quadro_(c, t); im = sf.makeImageSnapshot(); q.drawImageRect(im, skia.Rect.MakeXYWH(i % n * 270, i // n * 480, 268, 478), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); txt(q, f"{t:.1f}", i % n * 270 + 6, i // n * 480 + 30, 26, "#ff00ff", "l", 0)
        fo.makeImageSnapshot().save(sys.argv[3])
    elif a == "quadro": quadro_(c, float(sys.argv[2])); sf.makeImageSnapshot().save(sys.argv[3])
    else:
        p, n = int(a), int(sys.argv[2]); N = round(DT * FPS); a0, a1 = N * p // n, N * (p + 1) // n; ff = subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p p{p}.mp4", shell=True, stdin=subprocess.PIPE)
        for i in range(a0, a1): c.clear(0xff000000); quadro_(c, i / FPS); ff.stdin.write(sf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        ff.stdin.close(); ff.wait()
