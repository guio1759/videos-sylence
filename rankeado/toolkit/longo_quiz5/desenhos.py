"""ilustrações próprias (1920x1080, assunto no centro) para o que não tinha foto livre certa"""
from base import *
def ceu(c, a, b): grad(c, 0, 0, 0, H, a, 255, b, 255)
def guarana(c, t):
    ceu(c, "#0E7A4B", "#0A4F3A")
    for i in range(9): x = 120 + i * 220; oval(c, x, 140 + 40 * math.sin(t + i), 130, 60, "#1C9A5E")
    for (x, y) in ((560, 800), (1370, 820), (1480, 700)):
        oval(c, x, y, 78, 78, "#D9281E", 9); q = skia.Path(); q.addOval(skia.Rect.MakeXYWH(x - 46, y - 50, 92, 84)); blob(c, q, "#FFF9EE", 8); oval(c, x, y - 4, 27, 29, INK); c.drawCircle(x - 9, y - 14, 7, pt("#FFFFFF"))
    g = [(780, 260), (1140, 260), (1100, 920), (820, 920)]; c.drawPath(path(g), pt("#FFFFFF", 60)); c.save(); c.clipPath(path(g), True)
    c.drawRect(skia.Rect.MakeXYWH(700, 350 + 6 * math.sin(t * 2), 520, 600), pt("#E8932A")); c.drawRect(skia.Rect.MakeXYWH(700, 350, 520, 34), pt("#FFE9B8"))
    for i in range(26): u = (t * .35 + i * .137) % 1; c.drawCircle(830 + (i * 53) % 260 + 6 * math.sin(t * 3 + i), 920 - u * 540, 5 + i % 4 * 2, pt("#FFE3A6", 230))
    for i, (x, y) in enumerate(((900, 470), (1010, 520))):
        with At(c, x, y + 5 * math.sin(t * 2 + i), 1, 14 - 30 * i): rr(c, -62, -62, 124, 124, 20, "#FFFFFF", 120, 6, "#FFFFFF")
    c.restore(); c.drawPath(path(g), pt(INK, 255, True, 14)); c.drawLine(820, 330, 840, 800, pt("#FFFFFF", 150, True, 14))
def bb(c, t):
    ceu(c, "#8FD3F4", "#F9E7B2")
    for i in range(4): x = (i * 560 + t * 26) % 2300 - 200; oval(c, x, 180 + 50 * (i % 2), 130, 38, "#FFFFFF", a=220); oval(c, x + 60, 160 + 50 * (i % 2), 80, 46, "#FFFFFF", a=220)
    rr(c, 0, 870, W, 300, 0, "#B98A56", ow=9)
    rr(c, 560, 420, 800, 460, 8, "#F6E4B8", ow=12); poly(c, [(520, 420), (960, 210), (1400, 420)], pt("#EBCF8E")); poly(c, [(520, 420), (960, 210), (1400, 420)], pt(INK, 255, True, 12)); oval(c, 960, 346, 44, 44, SUN, 9); text(c, "$", 960, 346, "b", 62, INK)
    rr(c, 560, 420, 800, 84, 0, "#FFF3CF", ow=10); pass
    for i in range(6):
        if i in (2, 3): continue
        x = 600 + i * 136; rr(c, x, 510, 56, 370, 6, "#FFFDF2", ow=9)
    rr(c, 880, 590, 160, 290, 70, "#7A4A2A", ow=10); c.drawLine(960, 600, 960, 880, pt(INK, 255, True, 8)); c.drawCircle(940, 750, 8, pt(SUN)); c.drawCircle(980, 750, 8, pt(SUN))
    for i in range(3): rr(c, 530 - i * 30, 870 + i * 26, 860 + i * 60, 30, 4, "#E5D3A4", ow=8)
def camisa(c, t, cx, cy, fundo, corpo, listra, extra):
    ceu(c, *fundo)
    for i in range(7):
        a = math.radians(t * 5 + i * 360 / 7); poly(c, [(cx, cy), (cx + 1900 * math.cos(a), cy + 1900 * math.sin(a)), (cx + 1900 * math.cos(a + .42), cy + 1900 * math.sin(a + .42))], pt("#FFFFFF", 26))
    extra(c, t); c.drawLine(0, 215, W, 205, pt(INK, 255, True, 12))
    with At(c, cx, 212, 1, 3.5 * math.sin(t * 1.7)):
        for s in (-1, 1): rr(c, s * 150 - 13, -34, 26, 76, 8, "#C48A4E", ow=6)
        ps = [(-120, 10), (-60, 52), (60, 52), (120, 10), (190, 30), (330, 190), (232, 270), (190, 226), (196, 620 + 8 * math.sin(t * 3)), (-196, 620 - 8 * math.sin(t * 3)), (-190, 226), (-232, 270), (-330, 190), (-190, 30)]
        q = path(ps); c.drawPath(q, pt(corpo)); c.save(); c.clipPath(q, True)
        if listra: [c.drawRect(skia.Rect.MakeXYWH(-330 + i * 78, 0, 30, 660), pt(listra)) for i in range(9)]
        grad(c, 60, 0, 330, 0, INK, 0, INK, 46, skia.Rect.MakeXYWH(-340, 0, 700, 660)); c.restore(); c.drawPath(q, pt(INK, 255, True, 13)); c.drawPath(path([(-120, 10), (-60, 52), (60, 52), (120, 10)], False), pt(INK, 255, True, 26)); c.drawPath(path([(-120, 10), (-60, 52), (60, 52), (120, 10)], False), pt("#FFFFFF" if listra else "#DDE6F0", 255, True, 12))
def bola(c, x, y, r, a):
    with At(c, x, y, 1, a):
        oval(c, 0, 0, r, r, "#B5713A", 9)
        for i in (-.45, 0, .45): c.drawArc(skia.Rect.MakeXYWH(-r * (.4 + abs(i)), -r, r * (.8 + 2 * abs(i)), 2 * r), 90 if i <= 0 else -90, 180, False, pt("#6E3E1B", 255, True, 6))
        c.drawLine(-r * .96, 0, r * .96, 0, pt("#6E3E1B", 255, True, 6))
def corinthians(c, t):
    def ex(c, t):
        rr(c, 0, 890, W, 300, 0, "#4A4A57", ow=9); x = 1330; c.drawLine(x, 890, x, 430, pt(INK, 255, True, 22)); oval(c, x, 392, 110, 110, SUN, a=90); rr(c, x - 38, 340, 76, 100, 16, "#FFE28A", ow=9); bola(c, 640, 850 - 130 * abs(math.sin(t * 2.6)), 54, t * 120)
    camisa(c, t, 960, 480, ("#2C2A44", "#7E7A96"), "#FFFFFF", "#16131F", ex)
def santos(c, t):
    def ex(c, t):
        rr(c, 0, 700, W, 500, 0, "#2C8FD1", ow=0)
        for j in range(4): [c.drawArc(skia.Rect.MakeXYWH(i * 120 - 60 + (t * 40 + j * 50) % 120, 730 + j * 40, 120, 30), 20, 140, False, pt("#BFE6FF", 255, True, 7)) for i in range(-1, 17)]
        rr(c, 0, 890, W, 300, 0, "#F3D79B", ow=9); bola(c, 1290, 850 - 130 * abs(math.sin(t * 2.6)), 54, t * 120)
    camisa(c, t, 960, 480, ("#5CC3F2", "#CFF1FF"), "#FFFFFF", None, ex)
def asteca(c, t):
    ceu(c, "#FF9A5A", "#FFE1A0"); oval(c, 960, 360, 170, 170, "#FFF0B5"); poly(c, [(0, 640), (330, 380), (620, 600), (900, 430), (1300, 610), (1600, 360), (1920, 640)], pt("#B9607A"))
    c.drawRect(skia.Rect.MakeXYWH(0, 630, W, 500), pt("#2FA7A0"))
    for j in range(6): [c.drawLine(i * 210 + (t * (14 + j * 3) + j * 70) % 210 - 210, 690 + j * 62, i * 210 + (t * (14 + j * 3) + j * 70) % 210 - 120, 690 + j * 62, pt("#8FE0D2", 200, True, 7)) for i in range(12)]
    rr(c, 430, 690, 1060, 90, 44, "#6FAF4A", ow=10)
    for i in range(5): w = 760 - i * 120; rr(c, 960 - w / 2, 640 - i * 70, w, 76, 6, "#E8C79A" if i % 2 else "#F4DAB3", ow=10)
    poly(c, [(890, 360), (1030, 360), (1080, 716), (840, 716)], pt("#FBE9C8")); poly(c, [(890, 360), (1030, 360), (1080, 716), (840, 716)], pt(INK, 255, True, 9))
    for i in range(9): y = 384 + i * 38; c.drawLine(886 - i * 5, y, 1034 + i * 5, y, pt("#C79D68", 255, True, 7))
    for x, col in ((870, RED), (1050, BLUE)): rr(c, x - 70, 246, 140, 116, 4, "#FFF4DC", ow=9); rr(c, x - 84, 206, 168, 52, 6, col, ow=9); rr(c, x - 22, 290, 44, 72, 4, INK)
    for i, (x, y) in enumerate(((520, 866), (1420, 900))):
        xx = x + 60 * math.sin(t * .5 + i * 2)
        with At(c, xx, y + 5 * math.sin(t * 2 + i), 1, 2 * math.sin(t * 2)): q = skia.Path(); q.moveTo(-130, -20); q.quadTo(0, 60, 130, -20); q.quadTo(0, 6, -130, -20); q.close(); blob(c, q, "#8A5230", 8); oval(c, 0, -70, 20, 22, "#A4643C", 7); rr(c, -22, -50, 44, 52, 12, "#FFFFFF", ow=7); c.drawLine(40, -80, 62, 34, pt(INK, 255, True, 9))
def tetra(c, t):
    ceu(c, "#0A8F4D", "#04612F")
    for i in range(9): a = math.radians(t * 7 + i * 40); poly(c, [(960, 520), (960 + 1900 * math.cos(a), 520 + 1900 * math.sin(a)), (960 + 1900 * math.cos(a + .35), 520 + 1900 * math.sin(a + .35))], pt(SUN, 50))
    for i in range(70): r = random.Random(i); y = (r.random() * H + t * (90 + 90 * r.random())) % (H + 40) - 20; x = r.random() * W + 20 * math.sin(t * 2 + i); rr(c, x, y, 18, 12, 2, [SUN, "#FFFFFF", BLUE][i % 3])
    for i in range(4):
        e = bk((t - .1 - .14 * i) / .35); x = 960 + (i - 1.5) * 170; y = 250 + 26 * abs(i - 1.5)
        with At(c, x, y, e * (1 + .05 * math.sin(t * 5 + i)), 6 * math.sin(t * 2 + i)): ps = [(r * math.sin(math.radians(36 * j)), -r * math.cos(math.radians(36 * j))) for j in range(10) for r in [84 if j % 2 == 0 else 38]]; poly(c, ps, pt(SUN)); poly(c, ps, pt(INK, 255, True, 11))
    with At(c, 960, 860, 1, 2 * math.sin(t * 2)):      # taça genérica
        q = skia.Path(); q.moveTo(-130, -440); q.lineTo(130, -440); q.cubicTo(130, -250, 70, -210, 30, -190); q.lineTo(30, -90); q.lineTo(-30, -90); q.lineTo(-30, -190); q.cubicTo(-70, -210, -130, -250, -130, -440); q.close()
        for s in (-1, 1): c.drawArc(skia.Rect.MakeXYWH(s * 140 - 62, -420, 124, 140), 0, 360, False, pt(INK, 255, True, 36)); c.drawArc(skia.Rect.MakeXYWH(s * 140 - 62, -420, 124, 140), 0, 360, False, pt(SUN, 255, True, 16))
        blob(c, q, SUN, 12); c.drawLine(-84, -400, -70, -290, pt("#FFF2BE", 255, True, 18)); rr(c, -96, -92, 192, 54, 10, "#E0A415", ow=11); rr(c, -126, -42, 252, 60, 12, "#0C5A34", ow=11)
def nota200(c, t):
    ceu(c, "#5B8C9E", "#2F4A63")
    for i in range(10): x = 100 + i * 200; y = (i * 173 + t * 60) % 1300 - 110; rr(c, x - 60, y, 120, 60, 8, "#8FB0B5", 90)
    for j, rt in enumerate((-9, 5)):
        with At(c, 960 + (j - .5) * 30, 430 + j * 130, 1, rt + 1.5 * math.sin(t * 1.6 + j)):
            rr(c, -430, -190, 860, 380, 20, "#D9CFC0", ow=12, sh=14); rr(c, -400, -162, 800, 324, 12, "#C7BBAA", ow=5, oc="#8D8070")
            for i in range(9): c.drawArc(skia.Rect.MakeXYWH(-380 + i * 34, -140, 300, 280), 300, 120, False, pt("#AFA18F", 160, True, 4))
            text(c, "200", -250, -80, "b", 130, "#5C5347"); text(c, "REAIS", -250, 110, "b", 58, "#5C5347")
            with At(c, 150, 130, 1.0):        # lobo-guará
                P_, K = "#D9742F", INK
                for x in (-70, -40, 60, 92): c.drawLine(x, -90, x + 4, 24, pt(INK, 255, True, 26)); c.drawLine(x, -90, x + 4, 24, pt("#2A1F2E", 255, True, 14))
                q = skia.Path(); q.moveTo(-90, -130); q.cubicTo(-30, -170, 60, -160, 110, -140); q.cubicTo(140, -110, 110, -74, 60, -78); q.cubicTo(0, -70, -60, -66, -90, -84); q.close(); blob(c, q, P_, 9)
                oval(c, 138, -96, 24, 48, "#FFF3E0", 8)
                q = skia.Path(); q.moveTo(-60, -130); q.lineTo(-104, -214); q.lineTo(-136, -262); q.lineTo(-126, -206); q.lineTo(-212, -176); q.lineTo(-150, -160); q.lineTo(-104, -96); q.close(); blob(c, q, P_, 9); poly(c, [(-112, -214), (-96, -268), (-78, -204)], pt(P_)); poly(c, [(-112, -214), (-96, -268), (-78, -204)], pt(INK, 255, True, 8)); c.drawCircle(-138, -192, 7, pt(INK)); c.drawCircle(-210, -176, 9, pt(INK))
    text(c, "ilustração", 960, 800, "t", 30, "#FFFFFF", a=0)
def pix(c, t):
    ceu(c, "#16B8A6", "#0B6E77")
    for i in range(6): u = (t * .5 + i / 6) % 1; c.drawCircle(960, 500, 250 + 800 * u, pt("#FFFFFF", 90 * (1 - u), True, 10))
    with At(c, 960, 500, 1, 2.5 * math.sin(t * 1.5)):
        rr(c, -210, -400, 420, 800, 60, INK, sh=16); rr(c, -184, -368, 368, 736, 38, "#F3FBFA"); rr(c, -60, -354, 120, 22, 11, INK)
        k = bk((t - .25) / .4); text(c, "PIX", 0, -230, "b", 130, "#0E8F86")
        with At(c, 0, 0, max(.02, k)): oval(c, 0, -40, 92, 92, GREEN, 10); c.drawPath(path([(-44, -40), (-12, -8), (46, -74)], False), pt("#FFFFFF", 255, True, 24))
        text(c, "Transferência", 0, 110, "t", 40, INK); text(c, "feita agora", 0, 160, "t", 40, INK); rr(c, -130, 232, 260, 76, 38, "#0E8F86"); text(c, "OK", 0, 270, "b", 48, "#FFFFFF")
def ninho(c, t):
    """ovos de dinossauro: resposta final"""
    ceu(c, "#FFB35C", "#FFE7AE"); oval(c, 1450, 300, 130, 130, "#FFF3C9")
    poly(c, [(0, 700), (260, 470), (380, 560), (560, 360), (760, 640), (1100, 560), (1920, 700)], pt("#C9704F")); poly(c, [(500, 430), (560, 360), (616, 430), (560, 450)], pt("#FFE9C4"))
    with At(c, 1560 + 14 * math.sin(t * .9), 720, 1, 1.5 * math.sin(t)):      # pescoçudo
        G = "#4E8C6A"; nk = skia.Path(); nk.moveTo(-90, -110); nk.cubicTo(-230, -190, -190, -330, -230, -430 + 8 * math.sin(t * 2)); hy = -450 + 8 * math.sin(t * 2)
        c.drawPath(nk, pt(INK, 255, True, 98)); oval(c, 30, -90, 210, 130, G, 11); oval(c, -268, hy, 86, 46, G, 11); oval(c, -226, hy - 26, 46, 40, G, 11); c.drawPath(nk, pt(G, 255, True, 76)); oval(c, -226, hy - 22, 36, 32, G)
        c.drawCircle(-236, hy - 30, 15, pt("#FFFFFF")); c.drawCircle(-239, hy - 30, 9, pt(INK)); c.drawArc(skia.Rect.MakeXYWH(-340, hy - 20, 90, 44), 20, 100, False, pt(INK, 255, True, 8)); c.drawCircle(-336, hy - 10, 5, pt(INK))
        for i in range(4): oval(c, -40 + i * 50, -150 + 14 * (i % 2), 15, 12, "#3B7053")
    rr(c, 0, 690, W, 500, 0, "#7FB04B", ow=10)
    oval(c, 860, 800, 430, 110, "#9A6A3C", 12); oval(c, 860, 772, 350, 70, "#6C4524")
    for i, x in enumerate((640, 800, 960, 1090)):
        with At(c, x, 810 + 16 * (i % 2), .84, (i - 1.5) * 8 + (4 * math.sin(t * 13) if i == 1 and (t % 2) < .8 else 0)):
            q = ovo_path(96, 250); blob(c, q, ["#F6EBD0", "#E9F1D8", "#F9E3C6", "#EAF0E6"][i], 11)
            for j in range(7): c.drawCircle(-50 + (j * 37) % 104, -210 + (j * 53) % 170, 7 + j % 3 * 3, pt("#B79B6C"))
            if i == 1: rachadura(c, t / 3, 0, -246, 8)
    for i in range(26): x = 420 + i * 35; c.drawLine(x, 860 + 12 * math.sin(i * 1.7), x + 60, 826 + 16 * math.cos(i * 2.1), pt("#5A3A1C", 255, True, 12)); c.drawLine(x, 860 + 12 * math.sin(i * 1.7), x + 60, 826 + 16 * math.cos(i * 2.1), pt("#C89254", 255, True, 5))
BOCA = 0
def raios(c, t, a, b, cx=W / 2, cy=560, n=14):
    c.drawColor(C(a))
    for i in range(n): u = math.radians(t * 8 + i * 360 / n); v = math.radians(t * 8 + (i + .5) * 360 / n); poly(c, [(cx, cy), (cx + 2300 * math.cos(u), cy + 2300 * math.sin(u)), (cx + 2300 * math.cos(v), cy + 2300 * math.sin(v))], pt(b))
def d_ovo(c, t): raios(c, t, "#FFB92E", "#FFC957"); ovo(c, 960, 890, 1.8, t, "tenso" if not BOCA else "bravo", BOCA, (.9, -.1))
def d_gal(c, t): raios(c, t, "#E0473A", "#EA5C4F"); galinha(c, 975, 890, 1.72, t, "brava", (-.9, 0), "cintura")
D = dict(guarana=guarana, bb=bb, corinthians=corinthians, santos=santos, asteca=asteca, tetra=tetra, nota200=nota200, pix=pix, ovo=d_ovo, galinha=d_gal, ninho=ninho)
