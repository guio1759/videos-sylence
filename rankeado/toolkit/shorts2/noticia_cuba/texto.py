# textos e legenda da notícia, por cima do mundo 3D (skia)
import json, math, base64, subprocess, sys, numpy as np, skia
W, H = 1080, 1920; T = json.load(open("tempo.json")); WD = json.load(open("words.json")); I, V, DT = T["ini"], T["vd"], T["dur"]
TF = {k: skia.Typeface.MakeFromFile(f) for k, f in dict(a="ArchivoBlack-Regular.ttf", b="BarlowCondensed-Bold.ttf", x="BarlowCondensed-ExtraBold.ttf").items()}
def F(k, s): f = skia.Font(TF[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); return f
C = lambda h, a=1: skia.Color(int(h[1:3], 16), int(h[3:5], 16), int(h[5:], 16), int(255 * max(0, min(1, a)))); P = lambda h, a=1, **k: skia.Paint(AntiAlias=True, Color=C(h, a), **k)
cl = lambda x: max(0., min(1., x)); ez = lambda x: 1 - (1 - cl(x)) ** 3; bk = lambda x: 1 + 2.7 * (cl(x) - 1) ** 3 + 1.7 * (cl(x) - 1) ** 2
wt = lambda k, w: I[k] + next(x[1] for x in WD[k] if x[0].lower().startswith(w)); fq = lambda k: I[k] + V[k]
NAVY, RED, AMB, WHT, GRN, BLU = "#07182B", "#FF3B30", "#FFB020", "#FFFFFF", "#37B26A", "#5F9BFF"
def caixa(c, s, x, y, sz, t, fim, bg=NAVY, fg=WHT, k="a", al="c", rot=0., mw=960, op=1.):
    """faixa que abre da esquerda e o texto sobe de dentro dela"""
    if t < 0 or fim <= 0: return
    f = F(k, sz); w = f.measureText(s)
    if w > mw: sz *= mw / w; f = F(k, sz); w = f.measureText(s)
    p = ez(t / .28) * ez(fim / .16); h = sz * 1.28; ww = w + sz * .62; x0 = x - ww / 2 if al == "c" else x
    c.save(); c.rotate(rot, x, y); c.drawRect(skia.Rect.MakeXYWH(x0 + 7, y - h / 2 + 9, ww * p, h), P("#000000", .32)); r = skia.Rect.MakeXYWH(x0, y - h / 2, ww * p, h); c.drawRect(r, P(bg, op)); c.clipRect(r); c.drawString(s, x0 + sz * .31, y + sz * .35 + sz * 1.1 * (1 - ez((t - .08) / .26)), f, P(fg)); c.restore()
def carimbo(c, s, x, y, sz, t, fim, col=RED, rot=-7):
    if t < 0 or fim <= 0: return
    f = F("a", sz); w = f.measureText(s); e = 1 + 1.4 * (1 - ez(t / .16)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(e, e); a = cl(t / .08) * cl(fim / .15); R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 - 34, -sz * .74, w + 68, sz * 1.48), 14, 14); c.drawRRect(R, P("#FFFFFF", .94 * a)); c.drawRRect(R, P(col, a, Style=skia.Paint.kStroke_Style, StrokeWidth=11)); c.drawString(s, -w / 2, sz * .35, f, P(col, a)); c.restore()
def fonte(c, s, t, fim, y=1392):
    if t < 0 or fim <= 0: return
    f = F("b", 38); w = f.measureText(s); a = cl(t / .2) * cl(fim / .2); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(W / 2 - w / 2 - 20, y - 28, w + 40, 56), 28, 28), P("#000000", .55 * a)); c.drawString(s, W / 2 - w / 2, y + 13, f, P("#DDE7EE", a))
BL = []
def troca(ws):   # números na legenda
    o = []; i = 0; R = [(['F', 'trinta', 'e', 'cinco'], 'F-35'), (['cento', 'e', 'setenta'], '170')]
    while i < len(ws):
        for a, b in R:
            if [x[0] for x in ws[i:i + len(a)]] == a: o.append([b, ws[i][1], ws[i + len(a) - 1][2]]); i += len(a); break
        else: o.append(ws[i]); i += 1
    return o
for k in I:
    cur = []; bs = []
    for p, a, b in troca(WD[k]):
        cur.append((p, I[k] + a, I[k] + b)); s = " ".join(z[0] for z in cur)
        if p[-1] in ".!?:" or len(s) > 18 or (p[-1] == "," and len(cur) > 2): bs.append(cur); cur = []
    if cur: bs.append(cur)
    for i in range(len(bs) - 1, 0, -1):
        if len(bs[i]) == 1 and len(bs[i][0][0]) < 9 and bs[i - 1][-1][0][-1] not in ".!?:": bs[i - 1] += bs.pop(i)
    for i, b in enumerate(bs): BL.append((b, b[0][1] - .04, bs[i + 1][0][1] - .04 if i + 1 < len(bs) else fq(k) + .15))
def legenda(c, t, y=1498):
    b = next((x for x in BL if x[1] <= t < x[2]), None)
    if not b: return
    ws, a, z = b; sz = 82; f = F("x", sz); tw = lambda s: f.measureText(s.upper()); w = tw(" ".join(x[0] for x in ws))
    if w > 940: sz *= 940 / w; f = F("x", sz); w = tw(" ".join(x[0] for x in ws))
    x = W / 2 - w / 2; e = .9 + .1 * bk((t - a) / .14); c.save(); c.translate(W / 2, y); c.scale(e, e); c.translate(-W / 2, -y)
    for p, a0, b0 in ws:
        on = a0 - .04 <= t < max(b0, a0 + .18); p = p.upper(); u = f.measureText(p); o = P("#04101D", 1, Style=skia.Paint.kStroke_Style, StrokeWidth=16, StrokeJoin=skia.Paint.kRound_Join); c.drawString(p, x, y + 28, f, o); c.drawString(p, x, y + 28, f, P(AMB if on else WHT)); x += u + f.measureText(" ")
    c.restore()
SH = [skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 640)], [C("#03101E", .72), C("#03101E", 0)])), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 1920), (0, 1240)], [C("#03101E", .78), C("#03101E", 0)]))]
def desenha(c, t):
    c.drawRect(skia.Rect.MakeWH(W, 640), SH[0]); c.drawRect(skia.Rect.MakeXYWH(0, 1240, W, 680), SH[1]); fk = lambda k, d=-.02: fq(k) + d - t
    # 1 abertura
    e = wt("ini", "em") - .1; caixa(c, "EUA BOMBARDEIAM", W / 2, 300, 96, t + .4, e - t, RED); caixa(c, "CUBA", W / 2, 498, 190, t + .4, e - t, WHT, NAVY); 
    for i, (s, w, b, g) in enumerate([("O QUE ACONTECEU", "aconteceu", RED, WHT), ("O QUE AINDA É DÚVIDA", "ainda", AMB, NAVY), ("O QUE O BRASIL FALOU", "brasil", GRN, WHT)]):
        n = str(i + 1); a = wt("ini", w) - .2; caixa(c, n, 90, 270 + i * 128, 74, t - e - i * .1, fk("ini"), WHT, NAVY, al="l"); caixa(c, s, 186, 270 + i * 128, 74, t - a, fk("ini"), b, g, al="l", mw=780)
    # 2 onde
    caixa(c, "PORTO DE HAVANA", W / 2, 300, 92, t - wt("onde", "porto") + .1, fq("onde") - .25 - t, RED)
    a = wt("onde", "cerca") - .1
    if a < t < fq("onde") - .1: n = int(170 * ez((t - a) / 1.0)); caixa(c, f"{n} KM ATÉ A FLÓRIDA", W / 2, 440, 78, t - a, fq("onde") - .25 - t, WHT, NAVY)
    # 3 EUA
    caixa(c, "VERSÃO DOS EUA", W / 2, 270, 66, t - I["eua"] - .1, I["cuba"] - .2 - t, BLU, NAVY); caixa(c, "CAÇAS F-35", W / 2, 400, 112, t - wt("eua", "caças"), wt("eua", "estaleiro") - .1 - t); caixa(c, "“ESTALEIRO DE DRONES”", W / 2, 400, 80, t - wt("eua", "estaleiro"), I["cuba"] - .2 - t); fonte(c, "Animação ilustrativa  ·  Fonte: Trump e Hegseth", t - I["eua"] - .4, I["cuba"] - .2 - t)
    # 4 Cuba
    caixa(c, "VERSÃO DE CUBA", W / 2, 270, 66, t - I["cuba"] - .05, fk("cuba"), RED); carimbo(c, "CONFIRMADO", W / 2, 420, 88, t - wt("cuba", "confirma"), wt("cuba", "fala") - .05 - t, "#14905A", -4); caixa(c, "1 FERIDO", W / 2, 420, 124, t - wt("cuba", "um"), wt("cuba", "diz") - .1 - t, WHT, NAVY); carimbo(c, "“ACUSAÇÃO FALSA”", W / 2, 420, 78, t - wt("cuba", "falsa.") + .25, fk("cuba"), RED, -4); fonte(c, "Animação ilustrativa  ·  Fonte: presidente Díaz-Canel", t - I["cuba"] - .3, fk("cuba"))
    # 5 dúvida
    m = wt("duvida", "mas") - .1; caixa(c, "E A DÚVIDA?", W / 2, 285, 112, t - I["duvida"] - .1, wt("duvida", "fotos") - .25 - t, AMB, NAVY); caixa(c, "AS FOTOS DOS EUA", W / 2, 280, 84, t - wt("duvida", "fotos") + .2, m - t, BLU, NAVY); caixa(c, "2 DRONES + 1 SUBMERSÍVEL", W / 2, 412, 72, t - wt("duvida", "dois"), m - t, WHT, NAVY); caixa(c, "ERA AMEAÇA?", W / 2, 280, 112, t - m, fk("duvida"), AMB, NAVY); caixa(c, "“POUCAS PROVAS”", W / 2, 432, 88, t - wt("duvida", "poucas") + .1, fk("duvida"), WHT, NAVY); fonte(c, "Fonte: agência Associated Press (AP)", t - m, fk("duvida"))
    # 6 rompe
    r = wt("rompe", "rompeu"); caixa(c, "HORAS DEPOIS…", W / 2, 290, 88, t - I["rompe"] - .05, r - .05 - t, AMB, NAVY); caixa(c, "CUBA ROMPE", W / 2, 285, 112, t - r, fk("rompe", .1), RED); caixa(c, "RELAÇÕES COM OS EUA", W / 2, 425, 76, t - r - .25, fk("rompe", .1), WHT, NAVY)
    # 7 Brasil
    u = wt("brasil", "rússia") - .3; caixa(c, "BRASIL CONDENA", W / 2, 290, 104, t - I["brasil"] - .1, u - t, GRN); caixa(c, "“FLAGRANTE VIOLAÇÃO DO", W / 2, 1170, 66, t - wt("brasil", "flagrante"), u - t, WHT, NAVY); caixa(c, "DIREITO INTERNACIONAL”", W / 2, 1266, 66, t - wt("brasil", "flagrante") - .15, u - t, WHT, NAVY); fonte(c, "Fonte: nota do Itamaraty", t - wt("brasil", "flagrante"), u - t); caixa(c, "TAMBÉM CONDENAM", W / 2, 290, 92, t - u, fk("brasil"), WHT, NAVY)
    # 8 Congresso
    j = wt("congresso", "já") - .1; caixa(c, "EUA DIVIDIDOS", W / 2, 270, 104, t - I["congresso"] - .1, fk("congresso")); caixa(c, "A FAVOR", 285, 1240, 72, t - wt("congresso", "deputados"), fk("congresso"), RED); caixa(c, "CONTRA", 795, 1240, 72, t - j, fk("congresso"), BLU, NAVY); caixa(c, "SEM AVAL DO CONGRESSO", W / 2, 405, 72, t - wt("congresso", "congresso"), fk("congresso"), AMB, NAVY); fonte(c, "Fontes: Axios, AP e Euronews", t - I["congresso"] - .5, fk("congresso"), 1352)
    # 9 agora
    q = wt("agora", "cuba"); q2 = [x[1] for x in WD["agora"] if x[0].startswith("Cuba")][-1] + I["agora"] - .1; caixa(c, "E AGORA?", W / 2, 280, 128, t - I["agora"], wt("agora", "trump") + .2 - t, AMB, NAVY); tr = wt("agora", "trump") + .3
    caixa(c, "TRUMP", 90, 270, 84, t - tr, I["fim"] - .1 - t, BLU, NAVY, al="l"); caixa(c, "ATAQUE “MUITO MAIS FORTE”", 90, 378, 62, t - wt("agora", "ataque"), I["fim"] - .1 - t, WHT, NAVY, al="l", mw=880); caixa(c, "CUBA", 90, 510, 84, t - q2, I["fim"] - .1 - t, RED, al="l"); caixa(c, "SEM ESCALADA, MAS RESPONDE", 90, 618, 62, t - q2 - .3, I["fim"] - .1 - t, WHT, NAVY, al="l", mw=880)
    # 10 fim
    caixa(c, "PARA POR AQUI", W / 2, 290, 104, t - I["fim"] - .05, 9, GRN); caixa(c, "OU VAI PIORAR?", W / 2, 440, 104, t - wt("fim", "ou"), 9, RED); caixa(c, "COMENTA", W / 2, 1300, 92, t - wt("fim", "comenta"), 9, AMB, NAVY)
    if t > I["fim"]: m = "Música: Deep Haze, Kevin MacLeod (CC BY 4.0)"; g = F("b", 28); c.drawString(m, W / 2 - g.measureText(m) / 2, 1590, g, P("#DDE7EE", .7))
    s = "APURADO ATÉ 11H30 DE 28/12/2026"; f = F("b", 34); w = f.measureText(s); c.drawString(s, W / 2 - w / 2, 172, f, P("#DDE7EE", .85)); c.drawCircle(W / 2 - w / 2 - 22, 160, 9, P(RED, .55 + .45 * math.sin(t * 5))); legenda(c, t)
def quadro(im, t):
    from PIL import Image
    a = np.dstack([np.asarray(im), np.full((H, W), 255, np.uint8)]).copy(); S = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType); desenha(S.getCanvas(), t); S.flushAndSubmit(); return Image.fromarray(a[:, :, :3])
if __name__ == "__main__":
    open("l.txt", "w").write("file 'p0.mp4'\nfile 'p1.mp4'\n"); N = round(DT * 30); d = subprocess.Popen("ffmpeg -loglevel error -f concat -safe 0 -i l.txt -f rawvideo -pix_fmt rgba -".split(), stdout=subprocess.PIPE); o = subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s {W}x{H} -r 30 -i - -c:v libx264 -crf 19 -maxrate 11M -bufsize 22M -preset medium -pix_fmt yuv420p video.mp4".split(), stdin=subprocess.PIPE); u = None
    for i in range(N):
        b = d.stdout.read(W * H * 4); u = b if len(b) == W * H * 4 else u; a = np.frombuffer(u, np.uint8).reshape(H, W, 4).copy(); S = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType); desenha(S.getCanvas(), i / 30); S.flushAndSubmit(); o.stdin.write(a.tobytes())
    o.stdin.close(); o.wait(); print("ok", N)
