import os, sys, subprocess, json, math, numpy as np, skia
from base import *; from objetos import etiqueta; import cenas; from linha import PL, TOTAL, HUD0, HOLO, BIL, valor
CR = json.load(open("cred.json")); FIT = {"n:campo": .5, "n:f9": .62, "f:pao_7": .5, "n:lua": .52, "f:everest_1": .42, "f:burj_0": .5, "f:nelore_6": .1, "f:nelore_1": 0., "f:nelore_0": .1, "f:mamute_4": .45, "f:taca_3": .5, "f:bebe_1": .5, "f:atum2_1": .55, "f:atum2_3": .6, "f:melao_4": .5}
FX = {"f:nelore_0": .85, "f:nelore_1": .4, "f:a380_0": .5, "f:jatinho_4": .8, "f:porta_7": .4, "f:taca_3": .4, "f:mamute_4": .3}
class Vid:
    def __init__(s, k, t0=0.):
        s.n = -1; s.im = None; d = CR["v:" + k]["dur"]
        vf = f"fps=30,scale=2112:1188:force_original_aspect_ratio=increase:flags=bicubic,crop={W}:{H}:(iw-2112)/2:(ih-{H})/2"
        s.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-stream_loop", "3", "-i", f"vid/{k}.mp4", "-an", "-vf", vf, "-pix_fmt", "rgba", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, bufsize=W * H * 8)
    def frame(s, n):
        while s.n < n:
            b = s.p.stdout.read(W * H * 4); s.n += 1
            if len(b) == W * H * 4: s.im = b
            else: break
        return skia.Image.fromarray(np.frombuffer(s.im, np.uint8).reshape(H, W, 4), skia.ColorType.kRGBA_8888_ColorType, copy=True)
_v, _i = {}, {}
def plano(c, p, t, g, v):
    """desenha a cena do plano p em t segundos do plano"""
    tp, k = p["cena"].split(":")
    if tp == "d": cenas.D[k](c, t, p["d"] + .25, v, g)
    elif tp == "v":
        key = p["i"]
        if key not in _v: _v[key] = Vid(k)
        c.drawImage(_v[key].frame(max(0, int(round((t + .3) * 30)))), 0, 0)
    else:
        if k not in _i: _i[k] = skia.Image.open(f"fotos/{k}.jpg")
        im = _i[k]; iw, ih = im.width(), im.height(); z = 1.10 + .013 * t if p["i"] % 2 else 1.18 - .011 * t; s = max(W / iw, H / ih) * max(1.10, z); fy = FIT.get(p["cena"], .5); x = -(iw * s - W) * FX.get(p["cena"], .12); y = -(ih * s - H) * fy
        c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, iw * s, ih * s), SMP)
    if tp != "d":       # sombra só onde vai a pilha
        g_ = skia.GradientShader.MakeLinear([(0, 0), (560, 0)], [C(INK, 175), C(INK, 0)]); c.drawRect(skia.Rect.MakeWH(560, H), skia.Paint(Shader=g_)); g_ = skia.GradientShader.MakeLinear([(0, 0), (0, 200)], [C(INK, 120), C(INK, 0)]); c.drawRect(skia.Rect.MakeWH(W, 200), skia.Paint(Shader=g_))
    o = p["o"]; tv = t - (p["voz"] - p["t0"])
    if "nota" in o:
        w = tw(o["nota"], "t", 30) + 40; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(470, 1022, w, 44), 14, 14), pt(INK, 190)); text(c, o["nota"], 490, 1045, "t", 30, CREAM, "l")
    if "st" in o: cenas.selo(c, o["st"], 1130, o.get("sy", 250), tv - min(1.2, p["vd"] * .4), 92, RED, "#FFFFFF", -3, 1250)
    if "tag" in o: etiqueta(c, *o["tag"], o.get("tx", 1490), 850, tv - .25)
def fmt(v):
    if v < 100: return "R$ " + f"{v:.2f}".replace(".", ",")
    return "R$ " + f"{int(round(v)):,}".replace(",", ".")
def alt(v):
    m = v / 100 * .0001
    for u, s in ((1000, "km"), (1, "m"), (.01, "cm"), (0, "mm")):
        if m >= u * (1 if u != 1000 else 1): x = m / (u or .001); return (f"{x:.1f}" if x < 10 else f"{x:,.0f}").replace(",", "#").replace(".", ",").replace("#", ".") + " " + s
def contador(c, v, e, cinco=False):
    s = fmt(v); sz = 84 if len(s) < 19 else 74; dg = max(tw(d, "b", sz) for d in "0123456789"); W_ = [dg if ch.isdigit() else tw(ch, "b", sz) for ch in s]; w = sum(W_); x = 1130 - w / 2; y = 84 - (1 - e) * 200
    rr(c, x - 44, y - 58, w + 88, 116, 34, INK, 0, 235); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 44, y - 58, w + 88, 116), 34, 34), pt(SUN, 255, 6))
    for ch, cw in zip(s, W_): text(c, ch, x + cw / 2, y, "b", sz, SUN if ch.isdigit() else "#FFFFFF"); x += cw
MARC = [(0, "1"), (3, "mil"), (6, "milhão"), (9, "bilhão"), (12, "trilhão")]
def trilho(c, v, a):
    l = min(12.7, math.log10(max(1, v))); x = 1878; y0, y1 = 1010, 180; yy = lambda e: y0 + (y1 - y0) * min(1, e / 12); ln(c, [(x, y0), (x, y1)], INK, 18, a); ln(c, [(x, y0), (x, y1)], CREAM, 8, a); ln(c, [(x, y0), (x, yy(l))], SUN, 8, a)
    for e, n in MARC: ov(c, x, yy(e), 10, 10, SUN if l >= e else CREAM, 5, a)
    ov(c, x, yy(l), 19, 19, PINK, 6, a)
_off = [0.]
def quadro(c, n):
    g = n / FPS; i = next(j for j, p in enumerate(PL) if g < p["t0"] + p["d"] - 1e-6) if g < TOTAL - 1e-6 else len(PL) - 1; p = PL[i]; v = valor(g); TR = .40
    u = None      # transição: metade antes, metade depois do início do plano
    if i + 1 < len(PL) and g > PL[i + 1]["t0"] - TR / 2: A, B, u = p, PL[i + 1], (g - (PL[i + 1]["t0"] - TR / 2)) / TR
    elif i and g < p["t0"] + TR / 2: A, B, u = PL[i - 1], p, (g - (p["t0"] - TR / 2)) / TR
    vel = 0
    if u is None: plano(c, p, g - p["t0"], g, v)
    else:
        f = io(u); hh = H + 46
        for q, dy in ((A, f * hh), (B, (f - 1) * hh)): c.save(); c.translate(0, dy); c.clipRect(skia.Rect.MakeWH(W, H)); plano(c, q, g - q["t0"], g, v); c.restore()
        y = f * hh - 46; c.drawRect(skia.Rect.MakeXYWH(0, y, W, 46), pt(CREAM)); c.drawRect(skia.Rect.MakeXYWH(0, y, W, 46), pt(INK, 255, 8))
        [c.drawLine(j * 60, y + 6, j * 60, y + (26 if j % 5 else 40), pt(INK, 255, 5)) for j in range(33)]
    e = ez((g - HUD0) / .5)
    if g > HUD0 - .1:
        nova = p["cena"] in ("d:cinco2", "d:desce", "d:cta2", "d:cta") and False
        fim = p["cena"] == "d:desce"
        if not fim: hud(c, g, i, p, v, max(0.001, e), u)
def hud(c, g, i, p, v, e, u):
    l = math.log10(max(1, v)); x = 236; f = cl((l - 2) / 3.2); top = 905 - 285 * io(f) if l >= 2 else 905; off = l * 2600 + g * 36; holo = g > HOLO or ('solta' if v < 2e5 else False)
    if u is not None and f > .5: off += 0
    dx = 4 * math.sin(g * 1.1) if f > .9 else 0
    # transição de plano: a pilha dispara para cima
    off += 1126 * sum(io((g - (q["t0"] - .2)) / .4) for q in PL[max(0, i - 1):i + 2]) + 1126 * max(0, i - 1)
    if l < 2:
        n = max(1, min(6, int(v))); [(sh(c, P((x - 70, 1000 - 26 * j - 0), (x + 70, 1000 - 26 * j)), None, 0), rr(c, x - 72 + 5 * math.sin(j * 2), 986 - 26 * j, 144, 26, 9, "#E8B53A", 6)) for j in range(n)]; top = 990 - 26 * n
        if p["cena"][0] != "d": rr(c, 40, 1010, 400, 90, 20, "#B8743F", 8)
    else:
        if f < .55: 
            y = 1010 + 600 * f
            if y < H and p["cena"][0] != "d": rr(c, 30, y, 420, 200, 20, "#B8743F", 8)
            hb = 1012 + 600 * f; top = min(top + 85 * (1 - f / .55), hb - 12); coluna(c, x, top, 290, off, holo, bot=min(H + 10, hb))
        else: coluna(c, x + dx, top, 290, off, holo)
    # plaquinha de altura presa na pilha
    a = alt(v); yy = min(1050, top + 150)
    if l >= 2: w = max(210, tw(a, "b", 50) + 50); rr(c, x + dx - w / 2, yy - 48, w, 100, 18, CREAM if holo is not True else "#58F0FF", 7); text(c, "ALTURA", x + dx, yy - 24, "t", 26, INK); text(c, a, x + dx, yy + 18, "b", 50, INK)
    rp = "cachecol" if 3e8 < v < 8.4e9 else ("mascara" if 8.4e9 <= v < 9.6e10 else ("capacete" if v >= 9.6e10 else ("oculos" if 4e6 < v < 3e8 and p["est"] in ("ferrari", "bolsa", "jato", "placa", "mansao") else "")))
    md = "feliz"; q = g - p["t0"]
    if p["est"] in ("empate", "foguete", "burj", "karman", "fim", "cafe", "melao", "atum", "musk") or p["novo"] and q < 1.2: md = "uau"
    if p["est"] in ("fim",) and p["j"] >= 3 or p["est"] == "burj" and p["j"] == 1: md = "medo"
    if p["est"] in ("salario", "gas", "remedio", "bolsaf"): md = "serio" if p["est"] != "remedio" else "sonha"
    pulo = 46 * abs(math.sin((g - p["t0"] + .2) / .4 * math.pi)) if p["novo"] and -.2 < g - p["t0"] < .2 else (30 * math.sin(math.pi * cl(q / .35)) if p["novo"] and q < .35 else 0)
    bi = 0
    if 0 < g - BIL < 9 or p["est"] == "bilhao" and p["j"] in (2, 3, 4): bi = cl((g - BIL) / .4) if g - BIL < 9 else 1
    porco(c, x + dx - 14, top - (18 if l >= 2 else 0) + (1 - e) * -700, .98, g, md, rp, (.8, -.2 + .3 * math.sin(g * .7)), bi, 0, pulo)
    if "d:cinco" not in p["cena"] or True: contador(c, v, e)
    trilho(c, v, 255 * e)
def abre(n0, n1, out):
    arr = np.zeros((H, W, 4), np.uint8); sf = skia.Surface(arr, colorType=skia.kBGRA_8888_ColorType) ; c = sf.getCanvas()
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-threads", "2", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    for n in range(n0, n1):
        c.save(); c.clear(0xFF000000); quadro(c, n); c.restore(); sf.flushAndSubmit() if hasattr(sf, "flushAndSubmit") else None; pr.stdin.write(arr.tobytes())
        for k in [k for k in _v if PL[k]["t0"] + PL[k]["d"] + 1 < n / FPS]: _v[k].p.kill(); del _v[k]
    pr.stdin.close(); pr.wait(); os.rename(out + ".tmp.mp4", out)
def still(ts, pref):
    for g in ts:
        for k in list(_v): _v[k].p.kill(); del _v[k]
        sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(0xFF000000); quadro(c, int(g * FPS)); sf.makeImageSnapshot().save(f"{pref}{g:07.2f}.jpg", skia.kJPEG, 85)
if __name__ == "__main__":
    if sys.argv[1] == "still": still([float(x) for x in sys.argv[3:]], sys.argv[2])
    elif sys.argv[1] == "folha":      # meio de cada plano
        a, b = int(sys.argv[3]), int(sys.argv[4]); still([PL[i]["t0"] + PL[i]["d"] * .72 for i in range(a, min(b, len(PL)))], sys.argv[2])
    else:                             # render: pedaços de 20 s, 2 processos
        os.makedirs("sc", exist_ok=True); N = int(round(TOTAL * FPS)); T = [(a, min(N, a + 600)) for a in range(0, N, 600)]; w = int(sys.argv[2])
        for j, (a, b) in enumerate(T):
            o = f"sc/{j:03d}.mp4"
            if j % 2 == w and not os.path.exists(o): abre(a, b, o); print("ok", j, flush=True)
