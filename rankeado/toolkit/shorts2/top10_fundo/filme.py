import sys, json, math, random
sys.path.insert(0, ".."); from lor import *
from roteiro import S
TM = json.load(open("tempo.json")); INI, VD, DUR = TM["ini"], TM["vd"], TM["dur"]; WD = json.load(open("words.json")); IDS = [s[0] for s in S]; BOCA = {k: Boca(f"v/{k}.wav") for k in IDS}
DEP = dict(ini=0, p10=332, p9=564, p8=1200, p7=1928, p6=2250, p5=2388, p4=2992, p3=3800, p2=6957, p1=8336, sac=10927, fim=10927)
NOME = dict(p10="MERGULHADOR", p9="PINGUIM-IMPERADOR", p8="TARTARUGA-DE-COURO", p7="TUBARÃO-BALEIA", p6="CACHALOTE", p5="ELEFANTE-MARINHO", p4="BALEIA-BICUDA", p3="TITANIC", p2="POLVO-DUMBO", p1="PEIXE-CARACOL", sac="SACOLA PLÁSTICA")
COR = [("#8FE3F2", "#46BEE8"), ("#46BEE8", "#2B9CD8"), ("#2B9CD8", "#1F78C2"), ("#1F78C2", "#1A4F9C"), ("#1A4F9C", "#1B3A80"), ("#1B3A80", "#1C2E6B"), ("#1C2E6B", "#1C2459"), ("#1C2459", "#1A1C49"), ("#1A1C49", "#17153B"), ("#17153B", "#130F30"), ("#130F30", "#0F0A26"), ("#0F0A26", "#0B071C")]
IN2 = dict(INI); IN2["p1"] -= .95   # a câmera chega antes no nº 1, pra sobrar suspense no "?"
PASSO = 1900.   # px de mundo entre uma parada e outra
def hexmix(a, b, u): f = lambda h: [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return "#%02X%02X%02X" % tuple(int(x + (y - x) * u) for x, y in zip(f(a), f(b)))
ac0 = lambda w: next(x[1] for x in WD["ini"] if x[0].lower().startswith(w)); TT, TF, TS = ac0("top") - .12, ac0("fundo.") - .1, ac0("segura") - .12
def onde(g):
    """posição contínua na lista de paradas (0 = superfície). A viagem nunca para de vez: só desacelera"""
    k = [i for i in IDS if IN2[i] <= g + 1e-6][-1]; j = min(IDS.index(k), 11)
    if k == "fim": return 11.035
    t = g - IN2[k]
    if j == 0: return .23 * io((t - TS) / (IN2["p10"] - TS))
    a = (.16 + .07) if j == 1 else j - 1 + .035; D = (IN2[IDS[j + 1]] - IN2[k]); u = io(t / (.85 if j < 10 else 1.1)) if j > 1 else 1 - (1 - cl(t / .9)) ** 2; return a + (j - .02 - a) * u + .055 * cl(t / D)
def prof(p):
    ks = [DEP[i] for i in IDS[:12]]; j = int(cl(p, 0, 10.999)); u = cl(p - j); return ks[j] + (ks[j + 1] - ks[j]) * cl(u / .97)
# ---------- moradores (olhando pra esquerda; ~700 px; t anima) ----------
def nada(t, amp=26, k=.008, w=5, x0=-60): return lambda x, y: (x, y + amp * math.sin(k * x - w * t) * max(0, (x - x0) / 320))
def fech(ps, f): return liso([f(*p) for p in ps])
def branco(c, x, y, r, look, t, modo="n"): olho(c, x, y, r, look, modo, t)
def mergulhador(c, t):
    for s, L in ((1, 0), (-1, 1)):
        a = math.sin(t * 7 + L * math.pi) * 34; limb(c, [(110, 20), (210, 26 + a * .4), (290, 30 + a)], 46, "#2C3F7A" if s > 0 else "#22315F"); q = liso([(278, 12 + a), (400, -22 + a * 1.5), (420, 40 + a * 1.6), (284, 52 + a)]); corpo(c, q, NO, 8, False)
    corpo(c, liso([(-60, -96), (100, -100), (128, -66), (100, -36), (-60, -36)]), SUN, 9); c.drawLine(-60, -66, -104, -66, pt(INK, 255, True, 20))
    corpo(c, liso([(-110, -46), (0, -62), (130, -30), (140, 44), (0, 66), (-110, 50)]), "#3550A0", 10, dentro=lambda c: c.drawRect(skia.Rect.MakeXYWH(-30, -90, 34, 200), pt("#FF8A3D")))
    limb(c, [(-60, 30), (-90, 110), (-190, 120 + 14 * math.sin(t * 3))], 40, "#3550A0"); c.drawCircle(-196, 120 + 14 * math.sin(t * 3), 27, pt("#C98B5E")); c.drawCircle(-196, 120 + 14 * math.sin(t * 3), 27, pt(INK, 255, True, 8))
    corpo(c, liso([(-190, -80), (-110, -70), (-90, 0), (-130, 66), (-210, 60), (-250, 0), (-240, -56)]), "#2C3F7A", 10); corpo(c, liso([(-236, -50), (-140, -56), (-130, 10), (-180, 20), (-246, 14)]), "#BDEBFF", 9, False)
    for s in (-1, 1): branco(c, -188 + s * 27, -20, 20, (-.3, .5), t)
    rr(c, -226, 26, 62, 36, 14, "#5A6B8C", ow=8)
    for i in range(6): u = (t * .8 + i / 6) % 1; c.drawCircle(-200 + 26 * math.sin(i * 2 + t * 3), 20 - 420 * u, 9 + 17 * u, pt("#FFFFFF", 200 * (1 - u), True, 6))
def pinguim(c, t):
    with At(c, 0, 0, 1, -38 + 4 * math.sin(t * 3)):
        for s in (-1, 1): corpo(c, liso([(s * 40 - 40, 210), (s * 40 + 40, 210), (s * 40 + 46, 262 + 8 * math.sin(t * 9 + s)), (s * 40 - 46, 262 + 8 * math.sin(t * 9 + s))]), "#FF8A3D", 9, False)
        a = 18 * math.sin(t * 6); corpo(c, liso([(104, -40), (210, 40 + a), (228, 130 + a * 2), (110, 90)]), "#1D2B4F", 9, False)
        def dentro(c): c.drawPath(liso([(-150, -60), (-30, -70), (56, 10), (60, 150), (0, 240), (-170, 240)]), pt("#FFFFFF")); c.drawPath(liso([(-150, -96), (-20, -96), (40, -50), (-20, -20), (-150, -40)]), pt(SUN)); c.drawPath(liso([(38, -150), (74, -110), (60, -50), (30, -90)]), pt("#FFB03A"))
        corpo(c, liso([(-20, -256), (76, -226), (110, -110), (140, 40), (110, 190), (0, 234), (-104, 190), (-130, 40), (-100, -110), (-90, -214)]), "#2B3A66", 11, dentro=dentro)
        corpo(c, liso([(-104, 20), (-196, 90 - a), (-206, 170 - a * 2), (-100, 120)]), "#1D2B4F", 9, False); corpo(c, liso([(-84, -190), (-170, -176), (-176, -160), (-84, -150)]), "#FF8A3D", 9, False)
        for s in (0, 1): branco(c, -58 + s * 66, -178, 24, (-.5, .4), t)
def tartaruga(c, t):
    a = math.sin(t * 2.6)
    corpo(c, liso([(90, 40), (190, 120 - 60 * a), (250, 190 - 110 * a), (150, 130 - 30 * a)]), "#33508F", 9, False)
    corpo(c, liso([(-150, -70), (-240, -104), (-320, -70), (-330, -10), (-250, 24), (-150, 10)]), "#4569B8", 10, dentro=lambda c: [c.drawCircle(-300 + i * 31, -86 + (i % 3) * 22, 7, pt("#FFFFFF", 130)) for i in range(6)])
    q = liso([(-190, -10), (-120, -110), (40, -140), (200, -80), (310, 10), (180, 60), (0, 76), (-130, 60)])
    def dentro(c):
        for i in range(5): yy = -120 + i * 42; w = liso([(-210, yy + 90), (-40, yy + 6), (150, yy + 24), (320, 10)], False); c.drawPath(w, pt("#6F92DE", 255, True, 11))
        for i in range(20): r = random.Random(i); c.drawCircle(r.uniform(-160, 260), r.uniform(-110, 60), r.uniform(4, 9), pt("#FFFFFF", 120))
    corpo(c, q, "#33508F", 11, dentro=dentro)
    corpo(c, liso([(-140, 20), (-60, 10), (-60 + 60, 170 + 120 * a), (30, 280 + 170 * a), (-70, 220 + 130 * a), (-150, 90 + 30 * a)]), "#4569B8", 10)
    branco(c, -282, -48, 25, (-.4, .3), t); c.drawArc(skia.Rect.MakeXYWH(-334, -30, 60, 36), 20, 120, False, pt(INK, 255, True, 8))
def tubarao(c, t):
    f = nada(t, 30, .008, 4.2)
    corpo(c, fech([(290, -14), (400, -190), (440, -180), (380, 0), (420, 110), (380, 110), (286, 30)], f), "#3C6FB0", 10); corpo(c, fech([(20, -110), (90, -210), (124, -200), (140, -90)], f), "#3C6FB0", 10, False)
    def dentro(c):
        c.drawPath(fech([(-460, 44), (-200, 66), (100, 50), (320, 16), (320, 220), (-460, 220)], f), pt("#E8F3FF"))
        for i in range(-8, 9):
            for j in range(-3, 2): x, y = f(i * 46 + (22 if j % 2 else 0), j * 38); c.drawCircle(x, y, 9, pt("#FFFFFF", 235))
    corpo(c, fech([(-420, -40), (-380, -92), (-200, -124), (60, -120), (220, -66), (310, -10), (220, 46), (40, 96), (-200, 110), (-390, 72), (-428, 20)], f), "#4C86CC", 11, dentro=dentro)
    corpo(c, fech([(-120, 70), (-20, 80), (30, 200 + 14 * math.sin(t * 3)), (-30, 206 + 14 * math.sin(t * 3))], f), "#3C6FB0", 10, False); c.drawPath(liso([(-424, 6), (-390, 30), (-300, 40)], False), pt(INK, 255, True, 9)); branco(c, -334, -20, 23, (-.4, .2), t)
    for i in range(3): c.drawLine(-240 + i * 26, -30, -248 + i * 26, 34, pt(INK, 170, True, 7))
def cachalote(c, t):
    f = nada(t, 34, .007, 3.4)
    corpo(c, fech([(300, -10), (380, -96), (450, -110), (420, -10), (450, 80), (380, 64)], f), "#6C6296", 10)
    corpo(c, fech([(-330, 96), (-160, 92), (-120, 130), (-300, 136)], f), "#C9BEDF", 9, False)
    def dentro(c):
        for i in range(9): x, y = f(20 + i * 34, -96 + 6 * (i % 3)); c.drawArc(skia.Rect.MakeXYWH(x, y, 40, 90), 90, 90, False, pt(INK, 60, True, 6))
        c.drawPath(fech([(-430, 84), (-100, 70), (200, 60), (200, 240), (-430, 240)], f), pt("#A69BC9"))
    corpo(c, fech([(-420, -130), (-200, -150), (60, -132), (220, -70), (320, -6), (200, 60), (0, 104), (-180, 106), (-400, 90), (-440, 0)], f), "#8478B3", 11, dentro=dentro)
    corpo(c, fech([(-60, 70), (40, 60), (70, 168 + 16 * math.sin(t * 3)), (10, 176 + 16 * math.sin(t * 3))], f), "#6C6296", 10, False); branco(c, -150, 32, 24, (-.6, .3), t); c.drawPath(liso([(-400, 74), (-270, 84), (-180, 76)], False), pt(INK, 255, True, 9))
    q = [(-430, 180), (-520, 150)]   # a lula fugindo
    with At(c, -430 + 24 * math.sin(t * 5), 250, .8, -160 + 8 * math.sin(t * 6)):
        [c.drawPath(liso([(40, -20 + i * 13), (110, -24 + i * 16 + 12 * math.sin(t * 9 + i)), (170, -26 + i * 18 - 12 * math.sin(t * 9 + i))], False), pt(INK, 255, True, 20)) for i in range(4)]; [c.drawPath(liso([(40, -20 + i * 13), (110, -24 + i * 16 + 12 * math.sin(t * 9 + i)), (170, -26 + i * 18 - 12 * math.sin(t * 9 + i))], False), pt("#FF7A6B", 255, True, 8)) for i in range(4)]
        corpo(c, liso([(-130, 0), (-60, -46), (50, -36), (60, 34), (-60, 46)]), "#FF7A6B", 9); c.scale(1, -1); branco(c, 22, 2, 18, (.5, 0), t)
def elefante(c, t):
    f = nada(t, 30, .009, 5)
    corpo(c, fech([(270, -20), (390, -100), (420, -60), (340, 6), (430, 60), (390, 100), (266, 40)], f), "#8A5A3C", 10)
    def dentro(c): c.drawPath(fech([(-330, 70), (-100, 60), (120, 60), (320, 30), (320, 240), (-330, 240)], f), pt("#D9A77F"))
    corpo(c, fech([(-330, -96), (-240, -140), (-120, -134), (80, -120), (220, -60), (300, 0), (200, 64), (40, 106), (-140, 110), (-270, 74), (-336, 20)], f), "#A8714D", 11, dentro=dentro)
    b = 10 * math.sin(t * 5); corpo(c, liso([(-300, -70), (-370, -74), (-424, -30 + b * .4), (-420, 50 + b), (-370, 62 + b), (-346, 20), (-296, 26)]), "#BD8259", 10, dentro=lambda c: [c.drawArc(skia.Rect.MakeXYWH(-410 + i * 22, -60, 40, 90), 90, 120, False, pt(INK, 120, True, 6)) for i in range(3)])
    corpo(c, fech([(-110, 60), (0, 56), (50, 190 + 18 * math.sin(t * 4)), (-30, 200 + 18 * math.sin(t * 4))], f), "#8A5A3C", 10, False)
    for s in (0, 1): branco(c, -282 + s * 62, -64, 24, (-.4, .4), t)
    for i in range(3): c.drawLine(-300, 34 + i * 12, -230, 28 + i * 18, pt(CREAM, 255, True, 5))
def bicuda(c, t):
    f = nada(t, 34, .008, 4)
    corpo(c, fech([(300, -6), (380, -90), (440, -96), (404, 0), (440, 84), (380, 70)], f), "#8C6F5C", 10); corpo(c, fech([(130, -84), (190, -150), (216, -140), (212, -56)], f), "#8C6F5C", 10, False)
    def dentro(c):
        c.drawPath(fech([(-460, -160), (-250, -150), (-190, -20), (-240, 140), (-460, 140)], f), pt("#F3E7D6")); r = random.Random(3)
        for i in range(12): x, y = f(r.uniform(-140, 240), r.uniform(-80, 60)); c.drawLine(x, y, x + r.uniform(30, 70), y + r.uniform(-26, 26), pt("#F3E7D6", 190, True, 6))
    corpo(c, fech([(-430, 14), (-350, -14), (-300, -86), (-180, -116), (40, -112), (210, -62), (314, 0), (200, 56), (20, 92), (-180, 94), (-330, 66), (-426, 44)], f), "#B08D74", 11, dentro=dentro)
    corpo(c, fech([(-110, 66), (-30, 66), (0, 158 + 14 * math.sin(t * 3)), (-50, 160 + 14 * math.sin(t * 3))], f), "#8C6F5C", 10, False); branco(c, -258, -18, 24, (-.5, .2), t); c.drawPath(liso([(-424, 30), (-340, 38), (-280, 24)], False), pt(INK, 255, True, 9))
def titanic(c, t):
    with At(c, 0, 0, 1, 7 + .6 * math.sin(t * 1.3)):
        for i, x in enumerate((60, 190)): corpo(c, liso([(x - 34, -260 + 40 * i), (x + 34, -262 + 40 * i), (x + 40, -110), (x - 40, -110)]), "#B8703F", 10, dentro=lambda c, x=x: c.drawRect(skia.Rect.MakeXYWH(x - 60, -300, 140, 74), pt("#3B2A3F")))
        c.drawLine(-240, -90, -262, -290, pt(INK, 255, True, 20)); c.drawLine(-240, -90, -262, -290, pt("#8A5A3C", 255, True, 7))
        q = skia.Path(); poly_ = [(-60, -160), (290, -160), (290, -90), (-60, -90)]; q.moveTo(*poly_[0]); [q.lineTo(*z) for z in poly_[1:]]; q.close(); corpo(c, q, "#D8C7A8", 10, dentro=lambda c: [c.drawRect(skia.Rect.MakeXYWH(-40 + i * 44, -140, 24, 26), pt("#3B2A3F")) for i in range(8)])
        q = skia.Path(); q.moveTo(-440, -120); q.lineTo(300, -96); q.lineTo(340, -40); q.lineTo(310, 20); q.lineTo(352, 60); q.lineTo(316, 130); q.lineTo(-330, 130); q.quadTo(-400, 20, -440, -120); q.close()
        def dentro(c):
            c.drawRect(skia.Rect.MakeXYWH(-460, 60, 860, 120), pt("#7A2E2A")); [c.drawCircle(-350 + i * 58, -30, 13, pt(SUN if (i * 7 + int(t * 2)) % 11 == 0 else "#1D1430")) for i in range(12)]
            for i in range(16): r = random.Random(i); x = r.uniform(-420, 320); c.drawLine(x, -110, x + r.uniform(-8, 8), -110 + r.uniform(40, 170), pt("#C96A35", 230, True, r.uniform(8, 17)))
        corpo(c, q, "#4A3D5E", 12, dentro=dentro); [c.drawLine(-430 + i * 48, -122 + i * 1.6, -430 + i * 48, -164 + i * 1.6, pt(INK, 255, True, 8)) for i in range(8)]; c.drawLine(-430, -162, -90, -152, pt(INK, 255, True, 8))
        text(c, "TITANIC", -196, 14, "t", 46, CREAM)
    corpo(c, liso([(-560, 190), (-300, 128), (0, 156), (300, 124), (640, 180), (660, 330), (420, 372), (160, 352), (-80, 398), (-340, 356), (-620, 392), (-640, 240)]), "#2A2050", 10, False)
def dumbo(c, t):
    a = math.sin(t * 5.4); br = 1 + .04 * math.sin(t * 5.4)
    def dentro(c): [c.drawPath(liso([(-150 + i * 60, 70), (-160 + i * 64, 150), (-170 + i * 68, 260)], False), pt("#E8703F", 255, True, 9)) for i in range(6)]
    for s in (-1, 1): corpo(c, liso([(s * 110, -120), (s * 230, -230 - 70 * a), (s * 300, -190 - 90 * a), (s * 270, -90 - 50 * a), (s * 130, -40)]), "#FFB07A", 11)
    n = 7; base = [(-215 + 430 * i / n, (250 if i % 2 else 170) + 26 * math.sin(t * 4 + i)) for i in range(n + 1)]
    corpo(c, liso([(-120, -190), (0, -236 * br), (120, -190), (160, -50), (210, 90)] + base[::-1] + [(-210, 90), (-160, -50)]), "#FF9A5C", 12, dentro=dentro)
    for s in (-1, 1): branco(c, s * 74, -44, 42, (-.3 + .3 * math.sin(t), .35), t); c.drawCircle(s * 126, 22, 17, pt("#FF5A7A", 170))
    c.drawArc(skia.Rect.MakeXYWH(-26, 4, 52, 36), 20, 140, False, pt(INK, 255, True, 9))
def caracol(c, t):
    f = nada(t, 44, .011, 6.5, -120)
    corpo(c, fech([(-60, -118), (60, -128), (220, -70), (400, -10), (220, 66), (40, 110), (-40, 90)], f), "#FFD3DE", 10, False)
    def dentro(c): c.drawCircle(-120, 60, 90, pt("#FFE6EC")); c.drawCircle(-60, 30, 40, pt("#F59AB2", 130))
    corpo(c, fech([(-330, 0), (-290, -90), (-180, -130), (-40, -104), (130, -44), (380, -8), (130, 40), (-40, 92), (-190, 116), (-300, 80)], f), "#FFB6C8", 12, dentro=dentro)
    a = math.sin(t * 8) * 26; corpo(c, liso([(-130, 40), (-60, 30), (10, 120 + a), (-50, 160 + a), (-120, 110 + a * .5)]), "#FFD3DE", 10, False)
    for s in (0, 1): branco(c, -262 + s * 92, -34, 30, (-.4, .4), t)
    c.drawArc(skia.Rect.MakeXYWH(-262, 10, 84, 46), 15, 150, False, pt(INK, 255, True, 9)); [c.drawCircle(x, 26, 16, pt("#FF5A7A", 150)) for x in (-300, -124)]
def sacola(c, t):
    a = math.sin(t * 1.7) * 9
    corpo(c, liso([(-620, 250), (-300, 210), (0, 236), (300, 206), (660, 246), (680, 1500), (-660, 1500)]), "#2A2050", 10, False)
    with At(c, 0, 10, 1, a):
        for s in (-1, 1): q = liso([(s * 40, -110), (s * 60, -240), (s * 130, -250), (s * 150, -110)], False); c.drawPath(q, pt(INK, 255, True, 58)); c.drawPath(q, pt("#F2F6FF", 255, True, 38))
        w = 12 * math.sin(t * 3); q = liso([(-160, -130), (0, -96), (160, -130), (190 + w, 30), (170, 190), (0, 206 + w), (-170, 190), (-190 - w, 30)]); corpo(c, q, "#F2F6FF", 12, dentro=lambda c: [c.drawLine(x, -80, x + 26 * math.sin(t + x), 200, pt("#B9C8E8", 255, True, 7)) for x in (-110, -40, 60, 120)])
        text(c, "OBRIGADO", 0, 20, "b", 46, NO); text(c, "VOLTE SEMPRE", 0, 74, "t", 34, NO)
BICHO = dict(p10=mergulhador, p9=pinguim, p8=tartaruga, p7=tubarao, p6=cachalote, p5=elefante, p4=bicuda, p3=titanic, p2=dumbo, p1=caracol, sac=sacola)
ESC = dict(p10=.98, p9=1.12, p8=1.12, p7=1.0, p6=.98, p5=1.0, p4=1.0, p3=.98, p2=1.05, p1=1.08, sac=1.05)
# ---------- submarino ----------
def sub(c, x, y, t, g, boca, humor, fundo, vel):
    ang = 5 * math.sin(g * 1.7) + 9 * vel; tr = (math.sin(g * 47) * 3.2 if fundo > 8.7 else 0)
    with At(c, x + tr, y + 12 * math.sin(g * 2.1), 1, ang):
        with At(c, -262, 34, 1, 0): h = 86 * math.cos(g * 16); c.drawLine(0, 0, 60, 0, pt(INK, 255, True, 26)); [c.drawOval(skia.Rect.MakeLTRB(-16, min(0, s * h), 16, max(0, s * h)), pt(CREAM)) or c.drawOval(skia.Rect.MakeLTRB(-16, min(0, s * h), 16, max(0, s * h)), pt(INK, 255, True, 9)) for s in (-1, 1)]
        q = skia.Path(); q.addCircle(6, -76, 172); c.save(); c.clipPath(q, True); c.drawPaint(pt("#123A5C")); c.drawCircle(6, 60, 190, pt("#1E5A86")); robot(c, 6, 190, .78, g, humor, boca, 0, (.9, -.7), "idle", None, g); c.restore()
        c.drawPath(q, pt("#BDEBFF", 34)); c.drawArc(skia.Rect.MakeXYWH(-140, -222, 292, 292), 196, 46, False, pt("#FFFFFF", 220, True, 16)); c.drawPath(q, pt(INK, 255, True, 14))
        if fundo > 9.4:             # a pressão trinca o vidro
            n = 2 + int(cl((fundo - 9.4) / 1.6) * 5); r = random.Random(4)
            for i in range(n):
                x0, y0 = 96, -180; p = skia.Path(); p.moveTo(x0, y0); aa = 1.5 + i * .42
                for j in range(4): x0 += math.cos(aa + r.uniform(-.5, .5)) * 34; y0 += math.sin(aa + r.uniform(-.5, .5)) * 30; p.lineTo(x0, y0)
                c.drawPath(p, pt("#FFFFFF", 235, True, 5))
        def dentro(c): c.drawRect(skia.Rect.MakeXYWH(-300, 92, 620, 100), pt("#F09A16")); [c.drawCircle(-190 + i * 76, 118, 7, pt(INK)) for i in range(7)]
        corpo(c, liso([(-262, 36), (-210, -8), (-60, 2), (120, 2), (226, -6), (270, 50), (220, 126), (60, 156), (-120, 152), (-230, 104)]), SUN, 12, dentro=dentro); text(c, "RANKEADO", 6, 66, "b", 54, INK)
        rr(c, 224, 6, 62, 78, 18, "#5A6B8C", ow=10); c.drawCircle(292, 45, 26, pt("#FFFBE0"))
    return x + 292, y + 45
def farol(c, x, y, tx, ty, a, R=430):
    if a <= 0: return
    an = math.atan2(ty - y, tx - x); nx, ny = -math.sin(an), math.cos(an); q = skia.Path(); q.moveTo(x + nx * 24, y + ny * 24); q.lineTo(tx + nx * R, ty + ny * R); q.arcTo(skia.Rect.MakeXYWH(tx - R, ty - R, 2 * R, 2 * R), math.degrees(an) + 90, -180, False); q.lineTo(x - nx * 24, y - ny * 24); q.close()
    c.drawPath(q, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x, y), (tx, ty)], [C("#FFF2B0", 150 * a), C("#FFF2B0", 58 * a)])))
PART = [(random.Random(i).random(), random.Random(i + 500).random(), random.Random(i + 900).uniform(.3, 1.3)) for i in range(80)]
def fn(c, g):
    k = [i for i in IDS if INI[i] <= g + 1e-6][-1]; t = g - INI[k]; p = onde(g); vel = (onde(g + .02) - onde(g - .02 if g > .02 else 0)) / .04; j = int(cl(p, 0, 10.999)); u = p - j
    A, B = COR[j], COR[j + 1]; c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [C(hexmix(A[0], B[0], u)), C(hexmix(A[1], B[1], u))]))); cam = p * PASSO; esc = cl((p - 1.6) / 2)
    # raios de sol perto da superfície
    if p < 2.4:
        for i in range(6): x = 100 + i * 190 + 40 * math.sin(g * .7 + i); al = 62 * (1 - p / 2.4); poly(c, [(x, -20), (x + 90, -20), (x - 200, H + 20), (x - 470, H + 20)], pt("#FFFFFF", al))
    if k == "ini":                  # uma sombra enorme passa lá embaixo
        c.saveLayer(None, skia.Paint(Alpha=70, ColorFilter=skia.ColorFilters.Blend(C(INK), skia.BlendMode.kSrcIn)))
        with At(c, 1650 - 330 * t, 1400 + 30 * math.sin(t), 1.5): cachalote(c, t)
        c.restore()
    # paredões do cânion em 2 camadas, com movimento diferente
    for cama, (f, cor, w0) in enumerate(((.55, .10, 90), (1.0, .32, 40))):
        col = hexmix(hexmix(A[1], B[1], u), INK, .22 + cor); 
        if p < .5: continue
        for s in (0, 1):
            q = skia.Path(); X = 0 if s == 0 else W; q.moveTo(X, -20); d = 1 if s == 0 else -1
            for yy in range(-20, H + 60, 52):
                wy = yy + cam * f; q.lineTo(X + d * (w0 + 34 * math.sin(wy * .0061 + s * 2 + cama) + 26 * math.sin(wy * .0173 + s + cama * 3)) * cl((p - .5) * 1.2), yy)
            q.lineTo(X, H + 60); q.close(); c.drawPath(q, pt(col))
    # vida ao fundo: cardumes perto da superfície, peixes com luz própria lá embaixo
    for i in range(12):
        r1, r2, r3 = (random.Random(i * 7 + z).random() for z in (1, 2, 3)); dr = 1 if i % 2 else -1; wy = (i + .5) * PASSO * .92 + 300 * r1; yb = wy - cam * .8
        if not -200 < yb < H + 200: continue
        for n in range(9 if i < 5 else 3):
            x = ((g * (150 + 70 * r2) * dr + n * 74 + r3 * 900) % (W + 900)) - 450; y = yb + 60 * math.sin(n * 2.4) + 18 * math.sin(g * 3 + n)
            with At(c, x, y, (.55 + .3 * r2) * (1 if i < 5 else 1.5)):
                c.scale(-dr, 1); wg = 9 * math.sin(g * 14 + n); q = liso([(-46, 0), (-14, -22), (26, -8), (56, -24 + wg), (50, 0), (56, 24 + wg), (26, 8), (-14, 22)])
                if i < 5: c.drawPath(q, pt(hexmix(A[1], "#FFFFFF", .35), 200))
                else: c.drawPath(q, pt("#3A2F6E", 230)); c.drawCircle(-24, -4, 5, pt("#FFFFFF")); c.drawLine(-30, -16, -62, -44, pt("#3A2F6E", 255, True, 5)); c.drawCircle(-62, -44, 24 + 5 * math.sin(g * 5 + n), pt("#7CF5D6", 60)); c.drawCircle(-62, -44, 9, pt("#C9FFF1"))
    # neve marinha / bolhas
    for i, (a, b, z) in enumerate(PART):
        y = (b * (H + 200) - cam * z * .9 - g * 20 * z) % (H + 200) - 100; x = (a * W + 24 * math.sin(g * .8 + i)) % W; L = min(150, abs(vel) * PASSO * z * .022)
        c.drawLine(x, y, x, y + L, pt("#FFFFFF", 60 + 70 * (z > .9), True, 3 + 4 * z)) if L > 12 else c.drawCircle(x, y, 2 + 3 * z, pt("#FFFFFF", 90))
    if p < .6:                      # superfície
        y0 = 560 - cam; 
        if y0 > -300:
            c.save(); q = skia.Path(); q.moveTo(-10, -10); q.lineTo(W + 10, -10); [q.lineTo(x, y0 + 22 * math.sin(x * .011 + g * 2.6)) for x in range(W + 10, -20, -20)]; q.close(); c.clipPath(q, True); rays(c, g * 2, ("#FF8A3D", "#FF9D59"), 800, y0 - 60); c.drawCircle(800, y0 - 60, 150, pt(SUN)); c.drawCircle(800, y0 - 60, 150, pt(INK, 255, True, 10)); c.restore(); q2 = liso([(x, y0 + 22 * math.sin(x * .011 + g * 2.6)) for x in range(-60, W + 90, 60)], False); c.drawPath(q2, pt("#FFFFFF", 255, True, 24)); c.drawPath(q2, pt(INK, 255, True, 0.1))
    sx, sy = 330 + 16 * math.sin(g * .9), 1400
    if k == "ini": v_ = io((t - TS) / 1.05); sx = 540 - 210 * v_ if t > TT - .4 else 540; sx = 540 + (300 - 540) * io((t - TT + .3) / .5) * 1. + (330 - 300) * v_; sy = 860 + 540 * v_
    al = cl((p - 2.2) / 1.2); jj = min(11, max(1, round(p))); ID = IDS[jj]; ty = 740 + (jj - p) * PASSO; e_ = cl(1 - abs(jj - p) * 5)
    hx, hy = sx + 292 * math.cos(math.radians(5 * math.sin(g * 1.7))), sy + 45 + 24 * math.sin(math.radians(5 * math.sin(g * 1.7))) ; farol(c, hx, hy, 560, 740, al * (.35 + .65 * e_))
    for n in (jj - 1, jj, jj + 1):
        if not 1 <= n <= 11: continue
        y = 740 + (n - p) * PASSO; i = IDS[n]
        if -500 < y < H + 500:
            esp = n == 10 and g < INI["p1"] + next(w[1] for w in WD["p1"] if w[0].startswith("esse")) - .1 or (n == 11 and g < INI["sac"] + next(w[1] for w in WD["sac"] if w[0].startswith("uma")) - .05); chega = io(1 - abs(n - p) * 2.2); dx = 560 * (1 - chega) * (1 if n % 2 else 1); z = ESC[i] * (1 + .05 * math.sin(g * 1.3))
            if i in ("p3", "sac"): dx = 0
            tt = g - INI[i]; pul = 1 + .10 * max(0, 1 - abs(tt - .95) / .16)
            if esp: 
                with At(c, 560, y, 1 + .06 * math.sin(g * 9), 6 * math.sin(g * 5)): titulo(c, "?", 0, 0, 430, SUN if n == 10 else CREAM, 9)
            else:
                with At(c, 560 + dx + 14 * math.sin(g * 1.1), y + 16 * math.sin(g * 1.6), z * pul, 2.5 * math.sin(g * 1.2)): BICHO[i](c, g)
            if al > 0 and not esp: pass
    # escuridão em volta da luz
    if al > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((560, 860), 1250, [C("#050212", 0), C("#050212", 40 * al), C("#050212", 225 * al)], [0, .5, 1])))
    fu = p; k == "fim" or sub(c, sx, sy, t, g, BOCA[k](t), "tenso" if p > 8.6 or (k == "p8" and t > 2.6) else ("sapeca" if k == "ini" and t < TT else "feliz"), fu, cl(vel * .6, 0, 1))
    for i in range(7):              # bolhas do submarino
        v = (g * .7 + i / 7) % 1; c.drawCircle(sx - 250 - 30 * math.sin(i * 3 + g * 2), sy - 10 - 520 * v - vel * 160 * v, 8 + 20 * v, pt("#FFFFFF", 190 * (1 - v), True, 6))
    if .02 < p < .45 and k == "ini": pass
    # placa de profundidade: um número só, gigante, que nunca para
    m = DEP[IDS[jj]] if abs(jj - p) < .06 and k != "ini" else prof(p); s = f"{int(round(m)):,}".replace(",", ".") + " m"; perto = k not in ("ini", "fim") and abs(jj - p) < .06 and not (k == "p2" and jj == 10); pu = 1 + .05 * abs(math.sin(g * 22)) * cl(vel)
    if k != "fim":
        if k == "ini":
            if t < TT: titulo(c, "QUEM CHEGA", 540, 240, 128, CREAM, t + 2, -3); titulo(c, "MAIS FUNDO?", 540, 380, 140, SUN, t + 2, -3)
            elif t < TS: titulo(c, "TOP 10", 540, 290, 220, SUN, t - TT, -3)
            else: titulo(c, "SEGURA!", 540, 290, 200, CREAM, t - TS, -3)
            if TT < t < TS + .5:    # a régua do ranking: do 10º (raso) ao 1º (fundo)
                sai = io((t - TS) / .4)
                for i in range(10):
                    a = bk((t - TT - .055 * i) / .28, 2.2); foco = cl(1 - abs((t - TT - .5) / max(.1, TF - TT) * 9 - i) / 1.2) if t < TF + .3 else 0; ult = i == 9; y = 515 + i * 112
                    if a > .02:
                        if i < 9: c.drawLine(830 + 400 * sai, y + 30, 830 + 400 * sai, y + 90, pt("#FFFFFF", 200, True, 10))
                        with At(c, 830 + 400 * sai, y, a * (1 + .28 * foco + (.35 + .06 * math.sin(g * 9) if ult and t > TF else 0)), (6 if i % 2 else -6)): c.drawCircle(4, 9, 47, pt(INK)); c.drawCircle(0, 0, 46, pt(SUN if ult else hexmix("#7FD8EE", "#1B2A66", i / 9))); c.drawCircle(0, 0, 46, pt(INK, 255, True, 9)); text(c, str(10 - i), 0, 0, "b", 52, INK if ult or i < 3 else "#FFFFFF")
                if not sai: text(c, "RASO", 690, 515, "b", 44, CREAM, out=INK, ow=8); (text(c, "FUNDO", 672, 1523, "b", 44, SUN, out=INK, ow=8) if t > TF else None)
        else:
            with At(c, 540, 262, pu): titulo(c, s, 0, 0, 176, SUN if perto else CREAM, 9, 0, onda=False, mw=900)
    if k in NOME and g < IN2[IDS[IDS.index(k) + 1]]:
        tn = {"p1": next(w[1] for w in WD["p1"] if w[0].startswith("Peixe")), "sac": next(w[1] for w in WD["sac"] if w[0].startswith("sacola"))}.get(k, .55); rk = k[1:]
        if t > tn: titulo(c, NOME[k], 560, 1062, 92, "#FFFFFF", t - tn, -2, mw=900)
        a = bk((t - .12) / .3, 2.6)
        if a > .02 and k != "sac":
            with At(c, 150, 500, a * (1 + .03 * math.sin(g * 5)), -10): 
                q = skia.Path(); R = 104; [q.moveTo(R, 0) if i == 0 else q.lineTo((R if i % 2 == 0 else R * .84) * math.cos(i * math.pi / 14), (R if i % 2 == 0 else R * .84) * math.sin(i * math.pi / 14)) for i in range(28)]; q.close(); c.save(); c.translate(5, 12); c.drawPath(q, pt(INK)); c.restore(); c.drawPath(q, pt(SUN if rk == "1" else NO)); c.drawPath(q, pt(INK, 255, True, 10)); z_ = 104 if len(rk) == 1 else 82; cc = INK if rk == "1" else "#FFFFFF"; w_ = tw(rk, "b", z_); text(c, rk, -14, 2, "b", z_, cc); text(c, "º", w_ / 2 + 4, -14, "t", 62, cc)
    if k == "p1":
        tq = next(w[1] for w in WD["p1"] if w[0].startswith("esse"))
        if tq < t < tq + 3: confete(c, t - tq)
    if k == "fim":
        c.drawRect(skia.Rect.MakeWH(W, H), pt("#0A0620", 214 * ez(t / .4))); titulo(c, "VOCÊ DESCERIA?", 540, 300, 130, CREAM, t, -3)
        for i, (lab, col, w) in enumerate((("SIM", OK, "SIM"), ("NÃO", NO, "NÃO"))):
            t0 = next(z[1] for z in WD["fim"] if z[0].startswith(w)); a = bk((t - t0 + .05) / .3, 2.4)
            if a > .02:
                with At(c, 300 + i * 480, 640, a * (1 + .04 * math.sin(g * 6 + i * 3)), -4 + 8 * i): rr(c, -205, -100, 410, 200, 50, col, ow=12, sh=17); text(c, lab, 0, 0, "b", 130, "#FFFFFF", out=INK, ow=9)
        sub(c, 540, 1230, t, g, BOCA[k](t), "tenso", fu, 0)
    fala(c, k, t)
def fala(c, k, t):
    """legenda em adesivo: um bloco curto por vez, palavra falada em destaque"""
    bl = []; cur = []
    for a in WD[k]:
        cur.append(a)
        if a[0][-1] in ".!?:" or len(" ".join(z[0] for z in cur)) > 19 or (a[0][-1] == "," and len(cur) > 2): bl.append(cur); cur = []
    if cur: bl.append(cur)
    for i in range(len(bl) - 1, 0, -1):          # palavra órfã volta pro bloco anterior
        if len(bl[i]) == 1 and bl[i - 1][-1][0][-1] not in ".!?:": bl[i - 1] = bl[i - 1] + bl.pop(i)
    at = [b for b in bl if b[0][1] - .05 <= t]
    if not at or t > VD[k] + .4: return
    b = at[-1]; t0 = b[0][1] - .05; tx = " ".join(z[0] for z in b); sz = min(66, 66 * 760 / tw(tx, "t", 66)); w = tw(tx, "t", sz) + 76; e = .84 + .16 * bk((t - t0) / .18, 3)
    with At(c, 540, 1672, e, -1.2):
        rr(c, -w / 2, -58, w, 116, 34, CREAM, ow=9, sh=12); xx = -w / 2 + 38
        for p, a, z in b: ww = tw(p, "t", sz); on = a - .04 <= t < max(z, a + .16); text(c, p, xx, 0, "t", sz, "#D9481C" if on else INK, "l"); xx += ww + tw(" ", "t", sz)
if __name__ == "__main__":
    if sys.argv[1] == "folha": folha(fn, [float(x) for x in sys.argv[2].split(",")], sys.argv[3])
    else: i, n = int(sys.argv[1]), int(sys.argv[2]); render(fn, DUR, f"p{i}.mp4", (i, n))
