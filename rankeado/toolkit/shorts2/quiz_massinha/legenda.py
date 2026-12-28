# junta p0+p1, põe a legenda (tirinha de papel colada na mesa, palavra falada em destaque) a 30 qps -> video.mp4
import sys, json, subprocess, os, math, numpy as np, skia
W, H = 1080, 1920; T = json.load(open("tempo.json")); WD = json.load(open("words.json")); I, V, DT = T["ini"], T["vd"], T["dur"]
F = skia.Font(skia.Typeface.MakeFromFile("LilitaOne-Regular.ttf"), 78); F.setEdging(skia.Font.Edging.kAntiAlias); F.setSubpixel(True)
C = lambda h, a=255: skia.Color(int(h[1:3], 16), int(h[3:5], 16), int(h[5:], 16), a); P = lambda h, a=255: skia.Paint(AntiAlias=True, Color=C(h, a)); tw = lambda s: F.measureText(s)
BL = []
for k in I:
    cur = []; bs = []
    for p, a, b in WD[k]:
        cur.append((p, I[k] + a, I[k] + b)); s = " ".join(z[0] for z in cur)
        if p[-1] in ".!?:" or len(s) > 17 or (p[-1] == "," and len(cur) > 2): bs.append(cur); cur = []
    if cur: bs.append(cur)
    for i in range(len(bs) - 1, 0, -1):
        if len(bs[i]) == 1 and len(bs[i][0][0]) < 8 and bs[i - 1][-1][0][-1] not in ".!?:": bs[i - 1] += bs.pop(i)
    for i, b in enumerate(bs): BL.append((b, b[0][1] - .04, bs[i + 1][0][1] - .04 if i + 1 < len(bs) else I[k] + V[k] + .3))
def legenda(c, t, y=1478):
    b = next((x for x in BL if x[1] <= t < x[2]), None)
    if not b: return
    ws, a, z = b; q = min(1, (t - a) / .15); e = 1 + 2.9 * (q - 1) ** 3 + 1.9 * (q - 1) ** 2; tx = " ".join(w[0] for w in ws); w = tw(tx); s = min(1, 850 / w); ww = w * s + 84; hh = 132; n = int(a * 10)
    c.save(); c.translate(W / 2, y); c.rotate(((n % 5) - 2) * .5 + .25 * math.sin(int(t * 7.5) * 2.1)); c.scale(.8 + .2 * e, .8 + .2 * e)
    q = skia.Path(); N = 22   # borda recortada à mão
    r = lambda i: 5 * math.sin(i * 12.9 + n)
    pts = [(-ww / 2 + ww * i / N, -hh / 2 + r(i)) for i in range(N + 1)] + [(ww / 2 + r(40), 0)] + [(ww / 2 - ww * i / N, hh / 2 + r(i + 60)) for i in range(N + 1)] + [(-ww / 2 + r(90), 0)]
    q.moveTo(*pts[0]); [q.lineTo(*p) for p in pts[1:]]; q.close()
    sh = skia.Paint(AntiAlias=True, Color=C("#1B1230", 110), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)); c.save(); c.translate(8, 13); c.drawPath(q, sh); c.restore()
    c.drawPath(q, skia.Paint(AntiAlias=True, Color=C("#FFF8E8"), PathEffect=skia.CornerPathEffect.Make(16))); x = -w * s / 2; c.scale(s, s); x /= s
    for p, a0, b0 in ws:
        on = a0 - .04 <= t < max(b0, a0 + .18); u = tw(p)
        if on: c.drawRoundRect(skia.Rect.MakeXYWH(x - 12, -47, u + 24, 96), 20, 20, P("#FFD23C"))
        c.drawString(p, x, 28, F, P("#D9281E" if on else "#1B1230")); x += u + tw(" ")
    c.restore()
if __name__ == "__main__":
    open("l.txt", "w").write("file 'p0.mp4'\nfile 'p1.mp4'\n"); N = round(DT * 30)
    d = subprocess.Popen("ffmpeg -loglevel error -f concat -safe 0 -i l.txt -vf fps=30 -f rawvideo -pix_fmt rgba -".split(), stdout=subprocess.PIPE)
    o = subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s {W}x{H} -r 30 -i - -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p video.mp4".split(), stdin=subprocess.PIPE); ult = None
    for i in range(N):
        b = d.stdout.read(W * H * 4); ult = b if len(b) == W * H * 4 else ult; a = np.frombuffer(ult, np.uint8).reshape(H, W, 4).copy(); S = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType); legenda(S.getCanvas(), i / 30); S.flushAndSubmit(); o.stdin.write(a.tobytes())
    d.stdout.close(); o.stdin.close(); o.wait(); print("ok", N)
