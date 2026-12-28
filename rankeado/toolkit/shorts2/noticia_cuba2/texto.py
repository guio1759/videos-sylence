# letreiros e legenda por cima dos personagens (skia)
import json, math, subprocess, sys, os, numpy as np, skia
W, H, Q = 1080, 1920, 24; T = json.load(open("tempo.json")); WD = json.load(open("words.json")); I, V, DT = T["ini"], T["vd"], T["dur"]
TF = {k: skia.Typeface.MakeFromFile(f) for k, f in dict(t="TitanOne-Regular.ttf", l="LilitaOne-Regular.ttf").items()}
def F(k, s): f = skia.Font(TF[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); return f
C = lambda h, a=1: skia.Color(int(h[1:3], 16), int(h[3:5], 16), int(h[5:], 16), int(255 * max(0, min(1, a)))); P = lambda h, a=1, **k: skia.Paint(AntiAlias=True, Color=C(h, a), **k); cl = lambda x: max(0., min(1., x)); bk = lambda x, k=2.2: 1 + (k + 1) * (cl(x) - 1) ** 3 + k * (cl(x) - 1) ** 2
wt = lambda k, w, n=0: I[k] + [x[1] for x in WD[k] if x[0].lower().startswith(w)][n]; INK, AMA, VER, BRA, VD, AZ = "#14122B", "#FFD23C", "#FF3B45", "#FFFFFF", "#22B455", "#3F8BFF"
def titulo(c, s, x, y, sz, t, fim, col=BRA, mw=960, rot=-2.):
    """letras gordas que pulam uma a uma, contorno grosso e sombra sólida"""
    if t < 0 or fim <= 0: return
    f = F("t", sz); w = f.measureText(s); sz = sz if w <= mw else sz * mw / w; f = F("t", sz); w = f.measureText(s); xx = x - w / 2; q = 1 - (1 - cl(fim / .14)) ** 2; c.save(); c.translate(x, y); c.rotate(rot + .6 * math.sin(t * 3)); c.scale(q, q); c.translate(-x, -y); L = []
    for j, ch in enumerate(s): u = f.measureText(ch); L.append((ch, xx, u, bk((t - j * .022) / .26))); xx += u
    for m in (0, 1, 2):
        for ch, a, u, e in L:
            if ch == " " or e <= .02: continue
            c.save(); c.translate(a + u / 2, y); c.scale(e, e); o = sz * .36
            if m == 0: c.drawString(ch, -u / 2, o + sz * .085, f, P(INK, 1, Style=skia.Paint.kStroke_Style, StrokeWidth=sz * .24, StrokeJoin=skia.Paint.kRound_Join))
            elif m == 1: c.drawString(ch, -u / 2, o, f, P(INK, 1, Style=skia.Paint.kStroke_Style, StrokeWidth=sz * .24, StrokeJoin=skia.Paint.kRound_Join))
            else: c.drawString(ch, -u / 2, o, f, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, o - sz * .75), (0, o)], [C("#FFFFFF") if col != BRA else C(BRA), C(col) if col != BRA else C("#D5DDF5")], [0., .55])) if col != BRA else P(BRA))
            c.restore()
    c.restore()
def etq(c, s, x, y, sz, t, fim, bg=INK, fg=BRA):
    if t < 0 or fim <= 0: return
    f = F("l", sz); w = f.measureText(s); e = bk(t / .24) * cl(fim / .12); c.save(); c.translate(x, y); c.scale(e, e); h = sz * 1.45; r = skia.Rect.MakeXYWH(-w / 2 - sz * .55, -h / 2, w + sz * 1.1, h); c.save(); c.translate(0, 7); c.drawRoundRect(r, h / 2, h / 2, P("#000000", .3)); c.restore(); c.drawRoundRect(r, h / 2, h / 2, P(bg)); c.drawString(s, -w / 2, sz * .34, f, P(fg)); c.restore()
def troca(ws):
    o = []; i = 0; R = [(["F", "trinta", "e", "cinco"], "F-35"), (["trinta", "e", "duas"], "32")]
    while i < len(ws):
        for a, b in R:
            if [x[0] for x in ws[i:i + len(a)]] == a: o.append([b, ws[i][1], ws[i + len(a) - 1][2]]); i += len(a); break
        else: o.append(ws[i]); i += 1
    return o
BL = []
for k in I:
    cur = []; bs = []
    for p, a, b in troca(WD[k]):
        cur.append((p, I[k] + a, I[k] + b)); s = " ".join(z[0] for z in cur)
        if p[-1] in ".!?:" or len(s) > 13 or (p[-1] == "," and len(cur) > 1): bs.append(cur); cur = []
    if cur: bs.append(cur)
    for i in range(len(bs) - 1, 0, -1):
        if len(bs[i]) == 1 and len(bs[i][0][0]) < 8 and bs[i - 1][-1][0][-1] not in ".!?:" and len(" ".join(z[0] for z in bs[i - 1])) < 16: bs[i - 1] += bs.pop(i)
    BL += bs
BL = [(b, b[0][1] - .04, min(BL[i + 1][0][1] - .04, b[-1][2] + .5) if i + 1 < len(BL) else b[-1][2] + .5) for i, b in enumerate(BL)]
def legenda(c, t, y=1475):
    b = next((x for x in BL if x[1] <= t < x[2]), None)
    if not b: return
    ws, a, z = b; sz = 92; tx = [w[0].rstrip(".,:").replace("...", "").upper() for w in ws]; f = F("t", sz); esp = sz * .3; w = sum(f.measureText(p) for p in tx) + esp * (len(tx) - 1)
    if w > 930: sz *= 930 / w; f = F("t", sz); esp = sz * .3; w = sum(f.measureText(p) for p in tx) + esp * (len(tx) - 1)
    x = W / 2 - w / 2; IT = []
    for p, (_, a0, b0) in zip(tx, ws): u = f.measureText(p); on = a0 - .04 <= t < max(b0, a0 + .2); IT.append((p, x, u, on, a0)); x += u + esp
    for m in (0, 1):
        for p, x, u, on, a0 in IT:
            e = 1 + (.1 * (1 - cl((t - a0) / .16)) if on else 0); c.save(); c.translate(x + u / 2, y); c.scale(e, e)
            if m == 0: c.drawString(p, -u / 2, sz * .36 + 8, f, P(INK, 1, Style=skia.Paint.kStroke_Style, StrokeWidth=sz * .25, StrokeJoin=skia.Paint.kRound_Join)); c.drawString(p, -u / 2, sz * .36, f, P(INK, 1, Style=skia.Paint.kStroke_Style, StrokeWidth=sz * .25, StrokeJoin=skia.Paint.kRound_Join))
            else: c.drawString(p, -u / 2, sz * .36, f, P(AMA if on else BRA))
            c.restore()
VIN = skia.Paint(Shader=skia.GradientShader.MakeRadial((W / 2, H * .5), 1250, [C("#000000", 0), C("#000000", 0), C("#05030F", .42)], [0., .58, 1.]))
def desenha(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), VIN); f1 = lambda k: I[k] - .12 - t
    bo, at = wt("boom", "explosões"), wt("boom", "os")
    titulo(c, "2H DA MANHÃ", W / 2, 330, 120, t + .5, bo - t); etq(c, "Havana, Cuba", W / 2, 455, 52, t + .3, bo - t)
    titulo(c, "EXPLOSÕES!", W / 2, 345, 170, t - bo, at - .1 - t, AMA, rot=-6); titulo(c, "EUA ATACAM", W / 2, 285, 140, t - wt("boom", "estados"), f1("eua"), BRA); titulo(c, "CUBA", W / 2, 450, 190, t - wt("boom", "cuba"), f1("eua"), VER)
    etq(c, "O QUE OS EUA DIZEM", W / 2, 235, 54, t - I["eua"], f1("cuba"), AZ); titulo(c, "CAÇAS F-35", W / 2, 370, 132, t - wt("eua", "caças"), wt("eua", "lançaram") - t); lb = wt("eua", "lançaram"); n = min(32, max(0, int((t - lb) / .03))); titulo(c, f"{n} BOMBAS", W / 2, 370, 142, t - lb, wt("eua", "num") - .05 - t, AMA); titulo(c, "ESTALEIRO DE DRONES", W / 2, 370, 100, t - wt("eua", "estaleiro"), f1("cuba"))
    etq(c, "O QUE CUBA DIZ", W / 2, 235, 54, t - I["cuba"], f1("prova"), VER); titulo(c, "É MENTIRA!", W / 2, 390, 145, t - wt("cuba", "é"), wt("cuba", "não") - .1 - t, AMA); titulo(c, "1 PESSOA FERIDA", W / 2, 390, 112, t - wt("cuba", "uma"), f1("prova"))
    so, pv = wt("prova", "só"), wt("prova", "poucas"); titulo(c, "AS FOTOS DOS EUA", W / 2, 300, 105, t - wt("prova", "mostraram"), so - .05 - t); titulo(c, "POUCAS PROVAS?", W / 2, 300, 118, t - pv, f1("corte"), AMA); etq(c, "segundo a agência AP", W / 2, 425, 48, t - wt("prova", "segundo"), f1("corte"))
    titulo(c, "CUBA CORTOU", W / 2, 285, 128, t - wt("corte", "cortou") - .1, f1("mundo"), VER); titulo(c, "RELAÇÕES COM OS EUA", W / 2, 420, 94, t - wt("corte", "relações"), f1("mundo"))
    ru = wt("mundo", "rússia") - .12; titulo(c, "BRASIL CONDENOU", W / 2, 285, 116, t - wt("mundo", "condenou"), ru - t, AMA); titulo(c, "“FLAGRANTE VIOLAÇÃO”", W / 2, 415, 92, t - wt("mundo", "flagrante"), ru - t); etq(c, "nota do Itamaraty", W / 2, 520, 44, t - wt("mundo", "flagrante") - .3, ru - t)
    titulo(c, "RÚSSIA, CHINA E IRÃ", W / 2, 285, 104, t - ru, f1("racha")); etq(c, "também condenaram", W / 2, 405, 54, t - wt("mundo", "também"), f1("racha"), VER)
    t2 = wt("racha", "teve", 1) - .1; titulo(c, "E NOS EUA?", W / 2, 300, 140, t - I["racha"] - .1, wt("racha", "teve") - .05 - t); titulo(c, "UNS COMEMORARAM", W / 2, 300, 108, t - wt("racha", "teve"), t2 - t); titulo(c, "OUTROS CRITICARAM", W / 2, 285, 106, t - t2, f1("aviso"), AMA); etq(c, "o Congresso não autorizou", 370, 405, 46, t - wt("racha", "congresso"), f1("aviso"))
    c2 = wt("aviso", "cuba", 1) - .1; etq(c, "O AVISO DE TRUMP", W / 2, 235, 54, t - I["aviso"] - .1, c2 - t, AZ); titulo(c, "SE REVIDAR…", W / 2, 370, 130, t - wt("aviso", "se"), wt("aviso", "muito") - .1 - t); titulo(c, "“MUITO MAIS FORTE”", W / 2, 370, 108, t - wt("aviso", "muito"), c2 - t, AMA); etq(c, "A RESPOSTA DE CUBA", W / 2, 235, 54, t - c2, f1("fim"), VER); titulo(c, "NÃO QUER ESCALADA", W / 2, 370, 104, t - wt("aviso", "não"), wt("aviso", "mas") - t); titulo(c, "MAS VAI RESPONDER", W / 2, 370, 104, t - wt("aviso", "mas"), f1("fim"), AMA)
    me = wt("fim", "isso") - .1; titulo(c, "E AGORA?", W / 2, 330, 170, t - I["fim"] - .1, me - t, AMA); titulo(c, "PARA POR AQUI", W / 2, 280, 118, t - me, 9, BRA); titulo(c, "OU VAI PIORAR?", W / 2, 425, 118, t - wt("fim", "ou"), 9, VER); etq(c, "Comenta aqui embaixo", W / 2, 1475, 62, t - I["fim"] - V["fim"] - .5, 9, AMA, INK)
    s = "Animação ilustrativa  ·  apurado até 11h45 de 28/12/2026"; f = F("l", 30); c.drawString(s, W / 2 - f.measureText(s) / 2, 148, f, P("#000000", .4)); c.drawString(s, W / 2 - f.measureText(s) / 2, 146, f, P(BRA, .85))
    if t > I["fim"] + V["fim"] - .4: m = "Música: Ether Vox, Kevin MacLeod (CC BY 4.0)"; g = F("l", 26); c.drawString(m, W / 2 - g.measureText(m) / 2, 1580, g, P(BRA, .75))
    legenda(c, t)
def quadro(im, t):
    from PIL import Image
    a = np.dstack([np.asarray(im), np.full((H, W), 255, np.uint8)]).copy(); S = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType); desenha(S.getCanvas(), t); S.flushAndSubmit(); return Image.fromarray(a[:, :, :3])
if __name__ == "__main__":
    n = len([x for x in os.listdir(".") if x[0] == "p" and x[1].isdigit() and x.endswith(".mp4")]); open("l.txt", "w").write("".join(f"file 'p{i}.mp4'\n" for i in range(n))); N = round(DT * Q); d = subprocess.Popen("ffmpeg -loglevel error -f concat -safe 0 -i l.txt -f rawvideo -pix_fmt rgba -".split(), stdout=subprocess.PIPE); o = subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s {W}x{H} -r {Q} -i - -c:v libx264 -crf 18 -maxrate 11M -bufsize 22M -preset medium -pix_fmt yuv420p video.mp4".split(), stdin=subprocess.PIPE); u = None
    for i in range(N):
        b = d.stdout.read(W * H * 4); u = b if len(b) == W * H * 4 else u; a = np.frombuffer(u, np.uint8).reshape(H, W, 4).copy(); S = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType); desenha(S.getCanvas(), i / Q); S.flushAndSubmit(); o.stdin.write(a.tobytes())
    o.stdin.close(); o.wait(); print("ok", N)
