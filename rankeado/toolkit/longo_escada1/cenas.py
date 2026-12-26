from objetos import *
CX = 1130
def piso(c, y=905, col="#B8743F"):
    c.drawRect(skia.Rect.MakeXYWH(0, y, W, H - y), pt(col)); c.drawRect(skia.Rect.MakeXYWH(0, y, W, 16), pt("#D9925A")); c.drawLine(0, y, W, y, pt(INK, 255, 7)); [c.drawLine(120 + i * 340, y + 60 + 40 * (i % 2), 330 + i * 340, y + 60 + 40 * (i % 2), pt("#8F5527", 200, 6)) for i in range(6)]
def chao(c, y=905, col="#5DBB63"): c.drawRect(skia.Rect.MakeXYWH(0, y, W, H - y), pt(col)); c.drawLine(0, y, W, y, pt(INK, 255, 7))
def palco(c, t, a, b): c.drawColor(C(a)); raios(c, CX, 560, b, t, 255, 16)
def pop(t, a, d=.32): return max(.001, bk((t - a) / d)) if t > a else .001
D = {}
def cena(f): D[f.__name__] = f; return f
# ------------ gancho ------------
@cena
def pilha1(c, t, d, v, g):
    sky(c, 1, g); piso(c); pessoa(c, 1130, 912, 620, t=t); h = 365 * ez((t + .1) / 1.6)
    coluna(c, 760, 912 - h, 250, 0, bot=909); c.drawLine(630, 912, 890, 912, pt(INK, 255, 7))
    if t > 1.5: seta(c, 560, 905, 560, 912 - 340, w=10); selo(c, "1 METRO", 420, 730, t - 1.5, 62, SUN, INK)
    text(c, "R$ 1 MILHÃO", 960, 130, "b", 150 * bk(min(1, .75 + t * .8)), "#FFFFFF", out=INK, ow=12); porco(c, 760, 912 - h - 20, .8, t, "feliz")
@cena
def pilha2(c, t, d, v, g):
    sky(c, 3e8, g, 400); chao(c, 940); e = io(t / 1.9); k = .72; burj(c, 1220, 944, 828 * k); h = 1000 * k * e
    for i in range(7): rr(c, 1360 + i * 84, 944 - 60 - 120 * rnd(i), 74, 70 + 120 * rnd(i), 4, "#7F9CC0", 6)
    coluna(c, 800, 944 - h, 120, -h, bot=941); porco(c, 800, 944 - h - 10, .5, t, "uau", pulo=0); text(c, "BURJ KHALIFA", 1430, 560, "t", 46, INK); text(c, "828 m", 1430, 612, "b", 60, INK)
    text(c, "R$ 1 BILHÃO", 330, 150, "b", 96, "#FFFFFF", out=INK, ow=10, mw=560); selo(c, "1 KM", 520, 330, t - 1.7, 70, SUN, INK)
@cena
def pilha3(c, t, d, v, g):
    c.drawColor(C("#120C36")); [c.drawRect(skia.Rect.MakeXYWH(rnd(i) * W, (rnd(i, 1) * 1500 + t * 2600) % 1500 - 300, 5, 240), pt("#58F0FF", 90)) for i in range(60)]
    coluna(c, 960, -40, 330, t * 3400); q = 1 + .06 * math.sin(t * 20) * max(0, 1 - t * 2); text(c, "E UM TRILHÃO?", 960, 540, "b", 230 * q, SUN, out=INK, ow=20, mw=1700)
@cena
def pilha4(c, t, d, v, g):
    sky(c, 1e12, g); r = 560; e = ez((t + .05) / .8); terra(c, 960, 1240, r, t); h = r * 1000 / 6371 * e; coluna(c, 960, 1240 - r - h, 34, 0, bot=1240 - r + 4); porco(c, 960, 1240 - r - h - 2, .52, t, "medo", "capacete")
    text(c, "ELA SAI DO PLANETA", 960, 190, "b", 150 * pop(t, .05), "#FFFFFF", out=INK, ow=14, mw=1600)
    if t > .7: text(c, "1.000 km de altura, em escala", 960, 320, "t", 56, SUN)
@cena
def rota(c, t, d, v, g):
    f = io(t / d); val = 10 ** (12 * f); sky(c, val, g, f * 6000); N = [("R$ 1", 0), ("R$ 100", 2), ("R$ 10 MIL", 4), ("R$ 1 MILHÃO", 6), ("R$ 100 MILHÕES", 8), ("R$ 10 BILHÕES", 10), ("R$ 1 TRILHÃO", 12)]; esp = 420; y0 = 640 + f * 12 * esp / 2
    coluna(c, 960, -40, 300, f * 5200)
    for i, (n, e) in enumerate(N):
        y = y0 - e / 2 * esp; sx = 1 if i % 2 else -1
        if -120 < y < 1200: ln(c, [(960 + sx * 150, y), (960 + sx * 260, y)], INK, 12); selo(c, n, 960 + sx * (290 + tw(n, "b", 76) / 2 + 40), y, 1, 76, SUN if i < 6 else RED, INK if i < 6 else "#FFFFFF", sx * 2)
    porco(c, 960, 660, 1.0, t, "feliz", olha=(.2, -.8)); 
def vs(c, t, a, b, ca, cb, la, lb, sinal=">", dx=0):
    xa, xb, xm = 480 + dx * 1.35, 1410 + dx * .45, 940 + dx * .9
    c.drawColor(C(ca)); c.drawPath(P((xm + 60, 0), (W, 0), (W, H), (xm - 60, H)), pt(cb)); ln(c, [(xm + 60, -20), (xm - 60, H + 20)], INK, 24); ln(c, [(xm + 60, -20), (xm - 60, H + 20)], CREAM, 10)
    with At(c, xa, 620, pop(t, .05) * (.86 if dx else 1)): a()
    with At(c, xb, 620, pop(t, .25) * (.86 if dx else 1)): b()
    text(c, la, xa, 930, "b", 82, "#FFFFFF", out=INK, ow=10, mw=600 if dx else 760); text(c, lb, xb, 930, "b", 82, "#FFFFFF", out=INK, ow=10, mw=600 if dx else 820)
    if sinal: ov(c, xm, 540, 92 * pop(t, .5), 92 * pop(t, .5), SUN, 10); text(c, sinal, xm, 540, "b", 110 * pop(t, .5), INK)
@cena
def celmoto(c, t, d, v, g): vs(c, t, lambda: celular(c, 0, -60, 1.0, t, -6), lambda: moto(c, 0, 60, 1.25, t), "#7A4FD0", "#22B5A5", "CELULAR", "MOTO")
@cena
def ola(c, t, d, v, g):
    palco(c, t, "#FFB02E", "#FFC24F"); coluna(c, 960, 800, 460, t * 60); porco(c, 960, 770, 2.1 * pop(t, 0, .4), t, "feliz", olha=(0, 0), pulo=60 * abs(math.sin(t * 5)) * max(0, 1 - t / 1.4)); text(c, "COFRINHO", 960, 160, "b", 200 * pop(t, .3), "#FFFFFF", out=INK, ow=16)
@cena
def ola2(c, t, d, v, g):
    palco(c, t, "#FFB02E", "#FFC24F"); coluna(c, 480, 800, 380, t * 60); porco(c, 480, 772, 1.7, t, "sonha", olha=(.8, -.5))
    text(c, "EM QUE VALOR", 1260, 300, "b", 130 * pop(t, .5), "#FFFFFF", out=INK, ow=14, mw=1100); text(c, "VOCÊ PARAVA?", 1260, 460, "b", 150 * pop(t, 1.0), INK, mw=1100); [selo(c, s, 1260 + dx, 660 + dy, t - 2.4 - i * .35, 60, cc, "#FFFFFF", r) for i, (s, dx, dy, cc, r) in enumerate((("R$ 100 MIL", -270, 0, "#22B573", -4), ("R$ 10 MILHÕES", 260, 20, "#4C86E0", 3), ("R$ 1 BILHÃO", -40, 160, "#7A4FD0", -2)))]
    if t > d - 1.15: selo(c, "VALENDO!", 1260, 590, t - d + 1.15, 190, RED, "#FFFFFF", -5)
# ------------ troco ------------
def pao(c, x, y, s=1, rot=0):
    with At(c, x, y, s, rot): ov(c, 0, 0, 100, 56, "#E7A34B", 7); sh(c, P((-64, -14), (0, -44, 64, -14), (0, 8, -64, -14)), "#F9D79A", 5)
@cena
def paes(c, t, d, v, g):
    sky(c, 1, g); piso(c)
    text(c, "1994", 760, 220, "b", 120, INK); moeda(c, 760, 360, 66, 0, math.cos(t * 3)); n = 11
    for i in range(n):
        a = 1.4 + i * .17
        if t > a: r = 0 if i < 4 else (1 if i < 8 else 2); k = i - (0, 4, 8)[r]; pao(c, 560 + k * 150 + r * 66, 860 - r * 88 - 200 * (1 - ez((t - a) / .25)), .74, -6 + 12 * rnd(i))
    ln(c, [(1190, 170), (1190, 860)], INK, 8); text(c, "2026", 1500, 220, "b", 120, INK); moeda(c, 1500, 360, 66, 0, math.cos(t * 3 + 1)); pao(c, 1500, 850, .95, 0)
@cena
def bilhete(c, t, d, v, g): palco(c, t, "#1FA35B", "#2DB76B"); (lambda: None)(); e = At(c, CX, 520 + (1 - ez(t / .5)) * 900, 2.5, -5 + 2 * math.sin(t * 2)); e.__enter__(); volante(c); e.__exit__()
@cena
def chance(c, t, d, v, g):
    c.drawColor(C("#0F6B3C")); n = int(ez(t / 1.6) * 46); k = 0
    for j in range(23):
        for i in range(46):
            if i <= n: c.drawCircle(420 + i * 33, 60 + j * 44, 11, pt("#2DB76B"))
    z = pop(t, 2.0, .4); c.drawCircle(1312, 676, 15 + 3 * math.sin(t * 9), pt(SUN)); 
    if t > 2: seta(c, 1500, 860, 1340, 700, RED, 14); text(c, "VOCÊ", 1590, 890, "b", 84, "#FFFFFF", out=INK, ow=10)
    selo(c, "1 EM 50 MILHÕES", CX, 340, t - .9, 130, SUN, INK)
@cena
def bilhete2(c, t, d, v, g): sky(c, 6, g); piso(c); selo(c, "GUARDA ESSE BILHETE", CX, 330, t - 1.8, 104, "#1FA35B"); [nota(c, 0, -500) for _ in ()]; e = At(c, 1130, 640, 1.3 * pop(t, .2), 6 * math.sin(t * 2.2)); e.__enter__(); volante(c); e.__exit__()
@cena
def botijao_(c, t, d, v, g): sky(c, 100, g); piso(c); botijao(c, 960, 890, 1.75 * pop(t, 0, .4), t)
D["botijao"] = botijao_
@cena
def umanota(c, t, d, v, g): sky(c, 100, g); piso(c); nota(c, 1130, 560 + 14 * math.sin(t * 2), 3.6 * pop(t, .2), -5 + 3 * math.sin(t * 1.4)); selo(c, "ALTURA: 0,1 MM", 1130, 300, t - 1.1, 92, SUN, INK)
@cena
def milimetro(c, t, d, v, g):
    c.drawColor(C("#FFE9B8")); [c.drawLine(420, 940 - i * 62, 520 + (70 if i % 5 == 0 else 0), 940 - i * 62, pt(INK, 255, 8 if i % 5 == 0 else 5)) for i in range(15)]; text(c, "régua (muito de perto)", 700, 200, "t", 48, INK, "l")
    n = int(16 * cl((t - .1) / 1.4)); [rr(c, 760 + (rnd(i) - .5) * 26, 908 - i * 26, 760, 24, 5, "#A9E2F3" if i % 2 else "#C6EEF8", 5) for i in range(n)]
    if t > 1.4: text(c, "16 NOTAS", 1140, 380, "b", 120, INK); selo(c, "1,6 MM", 1560, 480, t - 1.5, 92, RED)
@cena
def moto_(c, t, d, v, g):
    c.drawColor(C("#8ADCF5")); [nuvem(c, 1900 - (t * 60 + i * 520) % 2300, 200 + 70 * (i % 2), 1.3) for i in range(4)]; [rr(c, 2000 - (t * 220 + i * 260) % 2600, 520 - 180 * rnd(i), 210, 400, 6, "#6FB6D8", 6) for i in range(10)]; c.drawRect(skia.Rect.MakeXYWH(0, 800, W, 300), pt("#4B4F6B")); c.drawLine(0, 800, W, 800, pt(INK, 255, 8)); [rr(c, 2000 - (t * 900 + i * 420) % 2520, 900, 200, 22, 8, "#FFF4DC", 0) for i in range(6)]; moto(c, 900, 752, 1.32, t)
D["moto"] = moto_
@cena
def sobe(c, t, d, v, g):
    sky(c, 1e4, g, t * 1800); [nota(c, 480 + 1300 * rnd(i), (rnd(i, 1) * 1300 + t * 700 * (1 + rnd(i, 2))) % 1300 - 100, 1 + rnd(i, 3), -30 + 60 * rnd(i, 4) + t * 40) for i in range(16)]; text(c, "+ R$ 3 MIL", CX, 520, "b", 210 * pop(t, .1), "#FFFFFF", out=INK, ow=16, mw=1300)
@cena
def celular_(c, t, d, v, g): palco(c, t, "#7A4FD0", "#8C62E0"); celular(c, 960, 500 + (1 - ez(t / .45)) * 700, 1.45, t, -7 + 3 * math.sin(t * 1.6))
D["celular"] = celular_
@cena
def celmoto2(c, t, d, v, g):
    c.drawColor(C("#FF9F43")); raios(c, CX, 600, "#FFB163", t, 255); a = 9 * bk((t - .3) / .7, 2.5) if t > .3 else 0      # balança: o celular pesa mais
    sh(c, P((CX - 60, 960), (CX - 16, 400), (CX + 16, 400), (CX + 60, 960)), "#8B5E3C", 8)
    with At(c, CX, 420, 1, -a): rr(c, -520, -14, 1040, 28, 12, "#FFF4DC", 8)
    r = math.radians(-a)
    for sx, f in ((-1, 0), (1, 1)):
        x = CX + sx * 500 * math.cos(r); y = 420 + sx * 500 * math.sin(r); [ln(c, [(x, y), (x + q * 150, y + 330)], INK, 7) for q in (-1, 1)]; rr(c, x - 200, y + 324, 400, 34, 17, SUN, 8)
        if f == 0: celular(c, x, y + 190, .5, t)
        else: moto(c, x, y + 272, .56, 0)
    text(c, "R$ 21.999", CX - 420, 250, "b", 92, "#FFFFFF", out=INK, ow=10); text(c, "≈ R$ 19 MIL", CX + 440, 250, "b", 82, "#FFFFFF", out=INK, ow=10)
def rua(c, t, vel=700):
    c.drawColor(C("#8ADCF5")); [nuvem(c, 1900 - (t * 60 + i * 520) % 2300, 200 + 70 * (i % 2), 1.3) for i in range(4)]; [(ln(c, [(x, 800), (x, 640)], "#8B5E3C", 26), ov(c, x, 600, 90, 100, "#46C07A", 7)) for x in [2100 - (t * vel * .5 + i * 380) % 2700 for i in range(7)]]
    c.drawRect(skia.Rect.MakeXYWH(0, 800, W, 300), pt("#4B4F6B")); c.drawLine(0, 800, W, 800, pt(INK, 255, 8)); [rr(c, 2000 - (t * vel + i * 420) % 2520, 920, 200, 22, 8, "#FFF4DC", 0) for i in range(6)]
@cena
def carro(c, t, d, v, g): rua(c, t); hatch(c, 800, 850, 1.3, t)
@cena
def empate(c, t, d, v, g): vs(c, t, lambda: hatch(c, 0, 60, .95, t, "#F2433A"), lambda: hatch(c, 0, 60, .95, t, "#FFC93C"), "#4C86E0", "#22B573", "MOBI", "KWID", "=", 200)
@cena
def calendario(c, t, d, v, g):
    c.drawColor(C("#FFE9B8")); n = int(44 * cl((t - .2) / (d * .72)))
    for i in range(44):
        x = 500 + (i % 11) * 122; y = 250 + (i // 11) * 150; rr(c, x, y, 104, 120, 12, "#FFFFFF" if i >= n else "#FFD9D6", 6); c.drawRect(skia.Rect.MakeXYWH(x + 3, y + 3, 98, 30), pt(RED)); text(c, str(i % 12 + 1), x + 52, y + 78, "b", 46, INK)
        if i < n: ln(c, [(x + 20, y + 44), (x + 84, y + 108)], RED, 9); ln(c, [(x + 84, y + 44), (x + 20, y + 108)], RED, 9)
    selo(c, "44 SALÁRIOS MÍNIMOS", CX, 920, t - d * .62, 92, INK, SUN)
# ------------ estranhas ------------
@cena
def doismeloes(c, t, d, v, g): palco(c, t, "#F2433A", "#FF5B50"); [melao(c, CX + sx * 230, 560 - 40 * abs(math.sin(t * 6 + sx)) * max(0, 1 - t), 1.7 * pop(t, .05 + (sx > 0) * .18), sx * 5) for sx in (-1, 1)]
@cena
def trescarros(c, t, d, v, g):
    rua(c, t, 300); [melao(c, 600 + i * 190, 470, .75 * pop(t, .05 + i * .1)) for i in range(2)]; text(c, "≈", 1060, 450, "b", 190 * pop(t, .4), "#FFFFFF", out=INK, ow=12); [hatch(c, 640 + i * 430, 900, .8 * pop(t, .5 + i * .18), t, k) for i, k in enumerate(("#F2433A", "#FFC93C", "#4FC3EA"))]
# ------------ milhão ------------
def confete(c, t, n=90):
    for i in range(n):
        y = -80 + t * (380 + 340 * rnd(i, 1)) - 500 * rnd(i, 2); x = rnd(i) * W + 40 * math.sin(t * 3 + i)
        with At(c, x, y, 1, t * 200 + i * 30): c.drawRect(skia.Rect.MakeXYWH(-12, -7, 24, 14), pt((RED, SUN, PINK, "#22B573", "#4C86E0")[i % 5]))
def marco(c, t, g, v, l1, l2): sky(c, v, g, t * 500); raios(c, CX, 540, "#FFFFFF", t, 50); text(c, l1, CX, 380, "b", 330 * pop(t, .05, .4), SUN, out=INK, ow=20); text(c, l2, CX, 610, "b", 200 * pop(t, .3, .4), "#FFFFFF", out=INK, ow=16, mw=1250); confete(c, t)
@cena
def milhao(c, t, d, v, g): marco(c, t, g, 5e6, "1", "MILHÃO")
@cena
def cintura(c, t, d, v, g):
    sky(c, 1, g); piso(c); pessoa(c, 1290, 912, 640, "#22B573", t); coluna(c, 960, 912 - 376 * ez(t / .7), 250, 0, bot=909); c.drawLine(830, 912, 1090, 912, pt(INK, 255, 7))
    selo(c, "10.000 NOTAS", 860, 300, t - .4, 84, SUN, INK); selo(c, "≈ 10 KG", 1630, 330, t - 1.7, 84, "#4C86E0"); selo(c, "1 METRO", 1600, 560, t - 2.8, 84, RED)
@cena
def anos51(c, t, d, v, g):
    c.drawColor(C("#CFE9FF")); chao(c, 860, "#B8743F"); f = cl(t / (d * .8)); n = int(51 * f); pessoa(c, 1130, 868, 440, mix("#4C86E0", "#8A93A8", f), t); 
    if f > .6: ov(c, 1130, 868 - 414, 62, 32, "#EDEDED", 7, 255)      # cabelo branco
    text(c, f"{n} ANOS", 1130, 260, "b", 190, INK); text(c, "guardando R$ 1.621 por mês", 1130, 960, "t", 58, "#FFFFFF")
def relogio(c, x, y, r, t):
    ov(c, x, y, r, r, "#FFFFFF", 12); [ln(c, [(x + r * .8 * math.sin(a), y - r * .8 * math.cos(a)), (x + r * .9 * math.sin(a), y - r * .9 * math.cos(a))], INK, 8) for a in [i * math.pi / 6 for i in range(12)]]
    for k, l, w, cc in ((.4, .5, 16, INK), (5, .74, 10, RED)): ln(c, [(x, y), (x + r * l * math.sin(t * k), y - r * l * math.cos(t * k))], cc, w)
    c.drawCircle(x, y, 16, pt(INK))
def contas(c, t, L, bg="#2B1F66", r2="#35277A"):
    palco(c, t, bg, r2)
    for i, (a, b, t0, col) in enumerate(L):
        if t < t0: continue
        y = 330 + i * 255 - (45 if len(L) == 3 else 0) + (120 if len(L) == 1 else 0); e = ez((t - t0) / .35); rr(c, 470 - (1 - e) * 1700, y - 105, 1330, 210, 34, "#FFFFFF", 9); text(c, a, 510 - (1 - e) * 1700, y - 2, "t", 60, INK, "l", mw=620)
        text(c, b, 1760 - (1 - e) * 1700, y, "b", 92, col, "r", mw=600)
M1, B1, T1 = ("1 milhão de segundos", "11 DIAS E MEIO"), ("1 bilhão de segundos", "32 ANOS"), ("1 trilhão de segundos", "31.700 ANOS")
@cena
def seg1(c, t, d, v, g): palco(c, t, "#2B1F66", "#35277A"); relogio(c, CX, 420, 250, t * 6); text(c, "1 MILHÃO DE SEGUNDOS", CX, 760, "b", 96, "#FFFFFF", mw=1300); selo(c, "11 DIAS E MEIO", CX, 900, t - d + 1.5, 110, SUN, INK)
@cena
def seg1b(c, t, d, v, g): contas(c, t + 1, [(*M1, 0, "#22A06B")])
# ------------ milhões ------------
@cena
def ferrari(c, t, d, v, g): rua(c, t, 1900); esporte(c, 830, 850, 1.05, t); [c.drawLine(400 - 60 * i, 640 + i * 50, 640 - 60 * i, 640 + i * 50, pt("#FFFFFF", 200, 8)) for i in range(4)]
@cena
def teto(c, t, d, v, g):
    sky(c, 5e6, g); c.drawRect(skia.Rect.MakeXYWH(560, 330, 1240, 620), pt("#FFE3B3")); chao(c, 940); ln(c, [(560, 330), (560, 944)], INK, 14); ln(c, [(1800, 330), (1800, 944)], INK, 14); rr(c, 520, 296, 1320, 40, 6, "#D9925A", 9)
    rr(c, 1440, 690, 300, 160, 30, "#7A4FD0", 9); rr(c, 1410, 760, 360, 160, 30, "#8C62E0", 9); pessoa(c, 1230, 944, 392, "#4C86E0", t); h = 1000 * io(t / 1.3); coluna(c, 860, 944 - h, 190, -h, bot=941)
    if h > 640: [sh(c, P((860 + dx, 300), (860 + dx + 30, 262), (860 + dx + 52, 306)), "#D9925A", 7) for dx in (-160, 108)]
    selo(c, "TETO", 1500, 230, t - .2, 60, "#4C86E0"); selo(c, "4,4 M", 1090, 500, t - 1.3, 90, RED)
@cena
def fatias(c, t, d, v, g):
    palco(c, t, "#F2433A", "#FF5B50"); [esporte(c, 700 + (i % 2) * 700, 420 + (i // 2) * 270, .82 * pop(t, .1 + i * .14), 0, ("#C62F2F", "#FFC93C", "#4C86E0", "#22B573")[i]) for i in range(4)]
    if t > 1.7:
        for i in range(6): y = 880 - 40 * abs(math.sin(t * 5 + i)); x = 560 + i * 210; rr(c, x, y, 160, 62, 28, "#FFFFFF", 7); rr(c, x - 12, y - 34, 184, 48, 24, "#FF7A59", 7); [c.drawLine(x + 24 + q * 42, y - 28, x + 10 + q * 42, y + 8, pt("#FFD0C2", 255, 7)) for q in range(4)]
@cena
def bolsa_(c, t, d, v, g): palco(c, t, "#D9925A", "#E8A66E"); bolsa(c, 960, 900, 1.65 * pop(t, 0, .4), t)
D["bolsa"] = bolsa_
@cena
def bolsa2(c, t, d, v, g):
    palco(c, t, "#D9925A", "#E8A66E"); bolsa(c, 860, 960, 1.7 + .03 * t, t); selo(c, "A PRIMEIRA DE TODAS", 1360, 260, t - .3, 74, SUN, INK)
    if t > 2.6: seta(c, 1330, 700, 1120, 800, RED); selo(c, "MARCAS DE USO", 1500, 660, t - 2.7, 66)
def quiz(c, t, d, a, b, la, lb, ca, cb):
    vs(c, t - .4, a, b, ca, cb, la, lb, "?", 200); text(c, "O QUE CUSTA MAIS?", CX, 235, "b", 116 * pop(t, .1), "#FFFFFF", out=INK, ow=14)
    r = t - (d - 3.0)
    if r > 0: n = 3 - int(r); q = r % 1; x = 1120; ov(c, x, 540, 150, 150, RED, 12); c.drawArc(skia.Rect.MakeLTRB(x - 130, 410, x + 130, 670), -90, 360 * (1 - q), False, pt(SUN, 255, 20)); text(c, str(max(1, n)), x, 540, "b", 170 * (1.25 - .25 * ez(q * 3)), "#FFFFFF")
@cena
def quiz1(c, t, d, v, g): quiz(c, t, d, lambda: aviao(c, 0, -40, 1.05, -10 + 2 * math.sin(t * 2)), lambda: placa(c, 0, -40, .95, 4), "JATINHO", "PLACA DE CARRO", "#4FC3EA", "#FF9F43")
@cena
def quiz2(c, t, d, v, g):
    def f(): claquete_s(c, 0, -20, 1.0, t)
    quiz(c, t, d, lambda: aviao(c, 0, -40, 1.25, -8 + 2 * math.sin(t * 2)), f, "MAIOR AVIÃO", "UM FILME", "#4C86E0", "#7A4FD0")
def claquete_s(c, x, y, s, t):
    with At(c, x, y, s, -4):
        rr(c, -250, -110, 500, 300, 18, "#2B2450", 9, shd=12); text(c, "CENA 1", 0, -20, "b", 90, SUN); text(c, "AÇÃO!", 0, 100, "b", 80, "#FFFFFF")
        with At(c, -250, -118, 1, -14 - 10 * math.sin(t * 5)): rr(c, 0, -64, 500, 60, 8, "#FFFFFF", 9); [sh(c, P((20 + i * 100, -60), (66 + i * 100, -60), (36 + i * 100, -8), (-10 + i * 100 if i else 4, -8)), INK, 0) for i in range(5)]
@cena
def placa_(c, t, d, v, g): palco(c, t, "#FF9F43", "#FFB163"); placa(c, CX, 450, 1.75 * pop(t, 0, .4), -3 + 2 * math.sin(t * 2))
D["placa"] = placa_
@cena
def banheiros(c, t, d, v, g):
    c.drawColor(C("#BDEBFF")); [c.drawRect(skia.Rect.MakeXYWH(i * 120, j * 120, 116, 116), pt("#D8F4FF")) for i in range(16) for j in range(9)]
    for i in range(18):
        x, y = 560 + (i % 6) * 236, 420 + (i // 6) * 225; s = pop(t, .15 + i * .09, .25)
        with At(c, x, y, s): rr(c, -52, -96, 104, 70, 12, "#FFFFFF", 7); sh(c, P((-60, -26), (60, -26), (50, 60, 0, 62), (-50, 60, -60, -26)), "#FFFFFF", 7); ov(c, 0, -26, 62, 16, "#E3EDF5", 6); rr(c, -26, 56, 52, 40, 6, "#FFFFFF", 7)
    selo(c, "18 BANHEIROS", CX, 222, t - .9, 88, "#4C86E0")
@cena
def falcon(c, t, d, v, g):
    sky(c, 3e8, g, t * 1500); foguete(c, 1130 + 4 * math.sin(t * 40), 880 - 30 * t, 1.05, t); [ov(c, 1130 + (rnd(i) - .5) * 260, 1010 + 40 * rnd(i, 1), 90, 60, "#FFFFFF", 0, 190) for i in range(8)]; selo(c, "US$ 74 MILHÕES", 1530, 330, t - 1, 66, SUN, INK)
def regua(c, x, y0, h, m, unid="m", n=5):
    ln(c, [(x, y0), (x, y0 - h)], INK, 8); [(ln(c, [(x - 16, y0 - h * i / n), (x + 16, y0 - h * i / n)], INK, 7), text(c, f"{round(m * i / n):,}".replace(",", ".") + " " + unid, x + 30, y0 - h * i / n, "t", 34, INK, "l")) for i in range(1, n + 1)]
@cena
def eiffel_(c, t, d, v, g):
    sky(c, 4e8, g); chao(c, 950); k = 1.72; eiffel(c, 1330, 954, 330 * k); h = 420 * k * io(t / 1.8); coluna(c, 900, 954 - h, 150, -h, bot=951); text(c, "330 m", 1520, 470, "b", 74, INK); selo(c, "420 M", 1130, 250, t - 1.7, 84, RED)
    [rr(c, 1500 + i * 90, 954 - 90 - 40 * rnd(i), 80, 90 + 40 * rnd(i), 4, "#E8D7B0", 6) for i in range(4)]
D["eiffel"] = eiffel_
@cena
def burj_(c, t, d, v, g):
    sky(c, 9e8, g); chao(c, 960); k = .88; burj(c, 1330, 964, 828 * k); h = 828 * k * io(t / 2.2); coluna(c, 900, 964 - h, 150, -h, bot=961); [rr(c, 1470 + i * 90, 964 - 120 - 110 * rnd(i), 80, 120 + 110 * rnd(i), 4, "#7F9CC0", 6) for i in range(4)]
    if t > 2.2: c.drawPath(P((760, 964 - 828 * k), (1500, 964 - 828 * k), close=False), skia.Paint(AntiAlias=True, Color=C(RED), Style=skia.Paint.kStroke_Style, StrokeWidth=9, PathEffect=skia.DashPathEffect.Make([30, 20], 0))); selo(c, "828 M = 828 M", 1620, 380, t - 2.3, 64)
D["burj"] = burj_
# ------------ bilhão ------------
@cena
def bilhao(c, t, d, v, g): marco(c, t, g, 1e9, "1", "BILHÃO")
@cena
def elefantes(c, t, d, v, g):
    sky(c, 1e9, g); chao(c, 900); elefante(c, 780, 906, 1.25 * pop(t, .5), t); elefante(c, 1430, 906, 1.25 * pop(t, .8), t + 1); selo(c, "10 TONELADAS", CX, 270, t - .1, 120, SUN, INK)
@cena
def bilhete3(c, t, d, v, g): palco(c, t, "#1FA35B", "#2DB76B"); e = At(c, CX, 560, 2.7 * pop(t, .1, .4), 5 * math.sin(t * 3)); e.__enter__(); volante(c); e.__exit__()
@cena
def premio(c, t, d, v, g):
    palco(c, t, "#1FA35B", "#2DB76B")
    for i, n in enumerate(("?",) * 6): r = pop(t, .1 + i * .1); ov(c, 600 + i * 212, 330 + 12 * math.sin(t * 5 + i), 88 * r, 88 * r, "#FFFFFF", 9); text(c, n, 600 + i * 212, 332 + 12 * math.sin(t * 5 + i), "b", 100 * r, "#1FA35B")
    text(c, "PRÊMIO ESTIMADO", CX, 560, "t", 74, "#FFFFFF"); text(c, "R$ 1 BILHÃO", CX, 720, "b", 210 * pop(t, .8, .4), SUN, out=INK, ow=16, mw=1300); selo(c, "O MAIOR DA HISTÓRIA", CX, 910, t - d + 1.9, 70)
@cena
def confiante(c, t, d, v, g):
    sky(c, 1e9, g); rr(c, 760, 220, 740, 620, 36, "#FFFFFF", 12, shd=14); c.save(); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(768, 228, 724, 150), 28, 28), pt(RED)); c.restore(); text(c, "JANEIRO", CX, 306, "b", 96, "#FFFFFF"); text(c, "1", CX, 560, "b", 330 * pop(t, .2), INK); text(c, "às 11h", CX, 770, "t", 76, INK)
@cena
def seg2(c, t, d, v, g): contas(c, t, [(*M1, 1.0, "#22A06B"), (B1[0], "?", d - 2.6, RED)])
@cena
def seg2b(c, t, d, v, g): contas(c, t + 9, [(*M1, 0, "#22A06B"), (B1[0], B1[1], 0, RED)]); selo(c, "≈ 32 ANOS", CX, 900, t - .15, 130, RED)
@cena
def seg2c(c, t, d, v, g):
    c.drawColor(C("#2B1F66")); e = io(t / 1.6); text(c, "MILIONÁRIO", 470, 330, "t", 64, "#FFFFFF", "l"); rr(c, 470, 390, 9, 90, 3, "#22B573", 0); text(c, "BILIONÁRIO", 470, 620, "t", 64, "#FFFFFF", "l"); rr(c, 470, 680, 1340 * e, 90, 10, RED, 0); text(c, "11 dias", 510, 436, "b", 60, "#22B573", "l")
    if t > 1.2: text(c, "32 anos", 1780, 728, "b", 64, "#FFFFFF", "r"); text(c, "(em segundos)", 1810, 330, "t", 40, "#B9B0E0", "r")
@cena
def claquete_(c, t, d, v, g): palco(c, t, "#7A4FD0", "#8C62E0"); claquete(c, CX, 540, 1.75 * pop(t, 0, .35), t)
D["claquete"] = claquete_
@cena
def tunel(c, t, d, v, g):
    c.drawColor(C("#8ADCF5")); c.drawRect(skia.Rect.MakeXYWH(0, 420, W, 700), pt("#2F8FE0")); [c.drawArc(skia.Rect.MakeXYWH(i * 160 - (t * 60) % 160, 404, 160, 40), 0, 180, False, pt("#FFFFFF", 220, 7)) for i in range(14)]
    sh(c, P((0, 330), (520, 330), (640, 560, 760, 720), (0, 1090)), "#D9A566", 9); sh(c, P((W, 330), (1700, 330), (1600, 560, 1480, 720), (1480, 1090), (W, 1090)), "#D9A566", 9); c.drawRect(skia.Rect.MakeXYWH(0, 900, W, 200), pt("#C48E4F"))
    rr(c, 430, 740, 1420, 170, 30, "#B9C0D0", 10); rr(c, 460, 772, 1360, 106, 14, "#3A3F5C", 6); [rr(c, 480 + i * 130, 822, 70, 9, 4, "#FFF4DC", 0) for i in range(11)]
    for i, k in enumerate(("#F2433A", "#FFC93C", "#22B573")): x = 480 + (t * 330 + i * 460) % 1330; hatch(c, x, 872, .28, t, k)
    rr(c, 1010 - 60 * math.sin(t), 350, 330, 70, 16, "#F2433A", 8); rr(c, 1090 - 60 * math.sin(t), 270, 150, 84, 10, "#FFFFFF", 8); text(c, "SANTOS", 640, 250, "b", 74, INK); text(c, "GUARUJÁ", 1660, 250, "b", 74, INK, mw=360)
@cena
def everest(c, t, d, v, g):
    sky(c, 1.3e10, g); k = .092; montanha(c, 1330, 1000, 8849 * k, 470); h = 8500 * k * io(t / 2.6); coluna(c, 760, 1000 - h, 110, -h, bot=1000); c.drawRect(skia.Rect.MakeXYWH(0, 996, W, 90), pt("#7F8FB5")); burj(c, 960, 1000, 828 * k); text(c, "Burj", 960, 1044, "t", 40, "#FFFFFF"); text(c, "8.849 m", 1560, 250, "b", 66, "#FFFFFF", out=INK, ow=8); selo(c, "8,5 KM", 1010, 260, t - 2.4, 80, RED)
# ------------ espaço ------------
@cena
def karman(c, t, d, v, g):
    c.drawColor(C("#070B28")); [c.drawCircle(rnd(i) * W, rnd(i, 1) * 560, 1 + 2 * rnd(i, 2), pt("#FFFFFF", 200)) for i in range(110)]; ov(c, 960, 2300, 2300, 1560, "#8FD8FF", 0, 60); ov(c, 960, 2340, 2280, 1540, "#2F8FE0", 8); [nuvem(c, (i * 330 + t * 20) % 2200 - 100, 960 + 40 * (i % 2), 1.4, 200) for i in range(7)]
    y = 560; c.drawPath(P((0, y), (W, y), close=False), skia.Paint(AntiAlias=True, Color=C(SUN), Style=skia.Paint.kStroke_Style, StrokeWidth=10, PathEffect=skia.DashPathEffect.Make([46, 28], t * 60))); text(c, "ESPAÇO", 1560, y - 60, "b", 84, "#FFFFFF"); text(c, "TERRA", 1560, y + 66, "b", 84, "#FFFFFF"); selo(c, "100 KM", 960, 330, t - 1.3, 130, SUN, INK)
@cena
def tudo(c, t, d, v, g):
    c.drawColor(C("#1E2A6E")); raios(c, CX, 540, "#2A388A", t, 255); [nota(c, 470 + 1420 * rnd(i), 1200 - (t * (240 + 200 * rnd(i, 1)) + 1400 * rnd(i, 2)) % 1400, .8 + .8 * rnd(i, 3), -40 + 80 * rnd(i, 4)) for i in range(34)]; text(c, "R$ 365 BILHÕES", CX, 420, "b", 200 * pop(t, .2, .4), SUN, out=INK, ow=18, mw=1330)
@cena
def acabou(c, t, d, v, g):
    c.drawColor(C("#120C36")); f = ez((t - .7) / .9) if t > .7 else 0; [nota(c, 500 + 1300 * rnd(i) + 900 * f * (rnd(i, 1) - .5), 200 + 760 * rnd(i, 2) + 1300 * f * (.6 + rnd(i, 3)), 1.2, 60 * (rnd(i, 4) - .5) + 200 * f) for i in range(26)]; text(c, "ACABOU", CX, 540, "b", 300 * pop(t, .9, .4), RED, out="#FFFFFF", ow=14, mw=1300)
@cena
def holo(c, t, d, v, g):
    c.drawColor(C("#050B22")); [text(c, "".join("01"[int(rnd(i * 31 + k, int(t * 6)) * 2)] for k in range(3)), rnd(i) * W, (rnd(i, 1) * 1300 + t * 200) % 1300 - 100, "t", 34, "#58F0FF", a=70) for i in range(70)]; [nota(c, 700 + i * 290, 520 + 22 * math.sin(t * 2 + i), 1.35 * pop(t, .2 + i * .15), 6 * math.sin(t + i), holo=1) for i in range(4)]; selo(c, "SÓ EXISTE NA TELA", CX, 800, t - 2.6, 96, "#0F5E8C")
@cena
def falta(c, t, d, v, g): sky(c, 1e12, g, t * 2500); [c.drawRect(skia.Rect.MakeXYWH(rnd(i) * W, (rnd(i, 1) * 1500 + t * 2200) % 1500 - 300, 4, 200), pt("#58F0FF", 90)) for i in range(50)]; text(c, "R$ 1 TRILHÃO", CX, 520, "b", 150 + 40 * t, "#FFFFFF", out=INK, ow=14, a=255, mw=1300) if 0 else text(c, "QUASE...", CX, 520, "b", 220 + 14 * t, "#FFFFFF", out=INK, ow=14)
@cena
def trilhao(c, t, d, v, g): sky(c, 2e12, g, t * 300); raios(c, CX, 540, "#58F0FF", t, 34); text(c, "1", CX, 350, "b", 330 * pop(t, .0, .45), SUN, out=INK, ow=20); text(c, "TRILHÃO", CX, 600, "b", 240 * pop(t, .25, .45), "#FFFFFF", out=INK, ow=18, mw=1350); confete(c, t, 150)
@cena
def trilhao2(c, t, d, v, g):
    sky(c, 2e12, g); [selo(c, s, CX, 250 + i * 210, t - a, 110, cc, fg, r) for i, (s, a, cc, fg, r) in enumerate((("10 BILHÕES DE NOTAS", .1, SUN, INK, -2), ("1.000 KM DE ALTURA", d * .33, "#4C86E0", "#FFFFFF", 2), ("10 MIL TONELADAS", d * .66, RED, "#FFFFFF", -2)))]
@cena
def seg3(c, t, d, v, g): contas(c, t + 1, [(*M1, 0, "#22A06B"), (*B1, 0, RED), (T1[0], "?", 1.4, "#7A4FD0")])
@cena
def gastar(c, t, d, v, g):
    c.drawColor(C("#2B1F66")); raios(c, CX, 560, "#35277A", t, 255); n = int(2737 * io(t / (d * .85))); [nota(c, 480 + 1360 * rnd(i), (rnd(i, 1) * 1300 + t * 500) % 1300 - 100, .7, t * 90 + i * 40) for i in range(10)]; text(c, "R$ 1 MILHÃO POR DIA", CX, 250, "b", 100, SUN, out=INK, ow=14, mw=1300); text(c, f"{n:,}".replace(",", "."), CX, 540, "b", 340, "#FFFFFF", out=INK, ow=18); text(c, "ANOS GASTANDO", CX, 790, "b", 110, "#FFFFFF", out=INK, ow=12)
@cena
def dividir(c, t, d, v, g):
    c.drawColor(C("#22B573")); raios(c, CX, 560, "#2FC583", t, 255); K = ("#4C86E0", "#F2433A", "#FFC93C", "#7A4FD0", "#FF8FB1", "#22B5A5"); S_ = ("#B97A56", "#8A5636", "#E8B48C", "#6B3F26")
    for j in range(2): [pessoa(c, 500 + i * 185 + j * 90, 800 + j * 190, 270, K[(i + j * 3) % 6], t + i, i % 3 == 0, S_[(i * 3 + j) % 4]) for i in range(8 - j)]
    text(c, "R$ 4.668", CX, 275, "b", 200 * pop(t, d - 2.6, .4), "#FFFFFF", out=INK, ow=16); (text(c, "pra cada brasileiro", CX, 410, "t", 70, INK) if t > d - 2.3 else None)
def planeta(c, t, n, g):
    sky(c, 5e12, g); r = 330; x, y = 1130, 900; terra(c, x, y, r, t); return x, y, r
@cena
def cinco(c, t, d, v, g):
    x, y, r = planeta(c, t, 1, g); h1 = r * 1000 / 6371; coluna(c, x - 130, y - r * .92 - h1, 40, 0, bot=y - r * .9); text(c, "R$ 1 trilhão", x - 250, y - r - 60, "t", 46, "#FFFFFF", "r"); h = r * 4940 / 6371 * io((t - 3.2) / 2.4)
    if t > 3.2: coluna(c, x + 70, y - r * .97 - h, 40, -h, holo=True, bot=y - r * .95); text(c, "≈ R$ 5 trilhões", x + 140, y - r - h + 10, "b", 66, SUN, "l")
    if t > 5.6: text(c, "4.940 km, em escala", x + 140, y - r - h + 76, "t", 44, "#FFFFFF", "l")
@cena
def cinco2(c, t, d, v, g):
    palco(c, t, "#241A55", "#2F2370"); pessoa(c, 620, 900, 420, "#2B2450", t, pele="#E8B48C"); text(c, "=", 850, 640, "b", 170, SUN); [coluna(c, 1040 + i * 185, 940 - 600 * pop(t, .35 + i * .14, .3), 140, 0, bot=940) for i in range(5)]; c.drawLine(420, 940, 1880, 940, pt(CREAM, 255, 8)); text(c, "CINCO TRILHÕES", 1410, 225, "b", 110, "#FFFFFF", mw=900)
@cena
def cta(c, t, d, v, g):
    palco(c, t, "#FFB02E", "#FFC24F"); text(c, "EM QUE VALOR", CX, 255, "b", 120, "#FFFFFF", out=INK, ow=14); text(c, "VOCÊ PARAVA?", CX, 400, "b", 160 * pop(t, .5), INK)
    for i, (s, cc) in enumerate((("R$ 22 mil: o iPhone", "#7A4FD0"), ("R$ 505 mil: o apê", "#4C86E0"), ("R$ 1 bilhão: a Mega", "#1FA35B"), ("R$ 1 trilhão: tudo", RED))): selo(c, s, 800 + (i % 2) * 660, 610 + (i // 2) * 170, t - 1.6 - i * .3, 62, cc, "#FFFFFF", -2 + 4 * (i % 2), 620)
@cena
def cta2(c, t, d, v, g):
    palco(c, t, "#FFB02E", "#FFC24F"); rr(c, 620, 230, 1020, 270, 40, "#FFFFFF", 11, shd=14); text(c, "Eu parava em R$ ____", CX, 320, "t", 74, INK); text(c, "e comprava...", CX, 420, "t", 74, "#8A93A8")
    q = 1 + .06 * math.sin(t * 8) * (t > 1.6); e = pop(t, 1.2)
    with At(c, CX, 730, e * q): rr(c, -430, -95, 860, 190, 50, RED, 11, shd=12); text(c, "INSCREVA-SE", 0, 0, "b", 120, "#FFFFFF")
@cena
def desce(c, t, d, v, g):
    sky(c, 5e12, g); terra(c, 1560, 1500, 560, t); f = d - 8.3; coluna(c, 480, 640, 300, 0)
    porco(c, 480, 610, 1.35, t, "medo", "capacete", olha=(.6, 1), bilhete=1)
    if t < f: text(c, "COMO É QUE DESCE?", 1300, 300, "b", 110 * pop(t, 1.4), "#FFFFFF", out=INK, ow=14, mw=980)
    else:
        text(c, "RANKEADO BR", 1290, 120, "b", 96, SUN, out=INK, ow=10); rr(c, 890, 210, 800, 450, 26, "#120C36", 9, 210); text(c, "ASSISTE ESSE AGORA", 1290, 435, "b", 56, "#FFFFFF", a=150)
        text(c, "E comenta: em que valor você parava?", 1290, 730, "t", 50, "#FFFFFF"); text(c, "Música: HoliznaCC0 (CC0) e “Space Jazz”, Kevin MacLeod (incompetech.com), CC BY 4.0", 1290, 1040, "t", 27, "#FFFFFF", out=INK, ow=4)
@cena
def webb(c, t, d, v, g):
    sky(c, 1e12, g)
    with At(c, 990, 520 + 10 * math.sin(t * 1.3), .98 * pop(t, 0, .45), -7 + 2 * math.sin(t * .8)):
        for i in range(4): sh(c, P((-470 + i * 16, 250 + i * 26), (0, 170 + i * 26), (470 - i * 16, 250 + i * 26), (0, 350 + i * 26)), ("#D9B8E8", "#C7A2DC", "#B58CD0", "#A377C4")[i], 6)
        rr(c, -30, 150, 60, 120, 8, "#5B6172", 7); H_ = [(q, r_) for q in range(-2, 3) for r_ in range(-2, 3) if abs(q + r_) <= 2 and (q, r_) != (0, 0)]; R_ = 68
        for q, r_ in H_:
            x, y = R_ * 1.5 * q, R_ * 1.732 * (r_ + q / 2) - 60; sh(c, P(*[(x + R_ * .95 * math.cos(a), y + R_ * .95 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]]), mix("#FFC93C", "#FFE79A", .5 + .5 * math.sin(t * 2 + q + r_ * 2)), 6)
        ln(c, [(-150, 120), (0, -40), (150, 120)], INK, 13); ln(c, [(0, -240), (0, -40)], INK, 13); ov(c, 0, -46, 30, 30, "#3A3168", 7)
