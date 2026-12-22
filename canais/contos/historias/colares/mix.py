import json, subprocess, numpy as np, sys, os, soundfile as sf
sys.path.insert(0, "/home/claude/col"); import eng as R
SR = 44100; SEG = R.SEG; wt = R.wt; N = int(R.TOTAL * SR)
def rd(p):
    x = subprocess.run(f"ffmpeg -loglevel error -i '{p}' -f f32le -ac 1 -ar {SR} -", shell=True, capture_output=True).stdout; return np.frombuffer(x, np.float32).copy()
DIRS = ["/home/claude/vs/assets/sfx/", "/home/claude/vs/contos/2026-12/sfx/"]; CACHE = {}
def band(n, lo, hi, seed, soft=True):
    x = np.random.default_rng(seed).normal(0, 1, n).astype(np.float32); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR); X *= 1 / (1 + (f / hi) ** 6) * (1 - 1 / (1 + (f / max(lo, 1)) ** 4)); x = np.fft.irfft(X, n).astype(np.float32); return x / (np.abs(x).max() + 1e-9)
def tt(d): return np.arange(int(d * SR)) / SR
def verb(x, ds=((.031, .4), (.067, .3), (.113, .22), (.19, .14), (.31, .08))):
    o = np.concatenate([x, np.zeros(int(.5 * SR), np.float32)]); b = o.copy()
    for d, g in ds: k = int(d * SR); o[k:] += b[:-k] * g
    return o
def syn(n):
    if n == "trovao": t = tt(4.5); x = band(len(t), 20, 140, 1) * np.exp(-t * .8) * (1 + .6 * np.sin(t * 9) * np.sin(t * 3.1)) * 1.1 + band(len(t), 300, 5000, 2) * np.exp(-t * 14) * .9; return np.tanh(verb(x.astype(np.float32)) * 1.4) * .8
    if n == "trovao_longe": t = tt(4.0); x = band(len(t), 20, 90, 4) * np.minimum(1, t / .5) * np.exp(-t * .75); return (x * .8).astype(np.float32)
    if n in ("vidro", "vidro2"): t = tt(.5); f = 150 if n == "vidro" else 128; x = np.sin(2 * np.pi * f * t * (1 - .2 * t)) * np.exp(-t * 26) + .28 * np.sin(2 * np.pi * 1180 * t) * np.exp(-t * 30) + .16 * np.sin(2 * np.pi * 2630 * t) * np.exp(-t * 38) + .5 * band(len(t), 80, 900, 7) * np.exp(-t * 45); return verb(x.astype(np.float32)) * .75
    if n == "toc": t = tt(.3); x = np.sin(2 * np.pi * 235 * t) * np.exp(-t * 40) + .6 * np.sin(2 * np.pi * 540 * t) * np.exp(-t * 60) + .4 * band(len(t), 200, 2500, 8) * np.exp(-t * 90); return verb(x.astype(np.float32)) * .8
    if n == "pano": t = tt(.8); return (band(len(t), 500, 5000, 9) * np.sin(np.pi * np.clip(t / .8, 0, 1)) ** 2 * (.6 + .4 * np.sin(t * 40)) * .5).astype(np.float32)
    if n == "zumbido": t = tt(4.0); return ((np.sin(2 * np.pi * 3150 * t) + .5 * np.sin(2 * np.pi * 3163 * t)) * np.minimum(1, t / .05) * np.exp(-t * .9) * .22).astype(np.float32)
    if n == "gelo": t = tt(2.6); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * (2 + i * .6)) * np.minimum(1, t / .3) for i, f in enumerate((1310, 1387, 1963, 2094))).astype(np.float32) * .16
    if n == "hum":   # cantarolar próprio, sem letra (melodia original)
        notes = [(392, .5), (440, .5), (494, .8), (440, .4), (392, .5), (330, .9), (294, .4), (330, .5), (392, 1.1)]; o = []
        for f, d in notes: t = tt(d); v = f * .5 * (1 + .011 * np.sin(2 * np.pi * 5.2 * t)); p = 2 * np.pi * np.cumsum(v) / SR; o.append((np.sin(p) + .45 * np.sin(2 * p) + .16 * np.sin(3 * p)) * np.minimum(1, t / .07) * np.minimum(1, (d - t) / .09))
        return (np.concatenate(o) * .35).astype(np.float32)
_syn = syn
def syn(n):
    r = np.random.default_rng(3)
    if n == "zum":   # zumbido do disco: ar-condicionado grave, com batimento
        t = tt(8.0); x = sum(g * np.sin(2 * np.pi * f * t + i) for i, (f, g) in enumerate(((58, 1), (60.4, .9), (116, .55), (120.6, .5), (181, .28), (242, .16), (363, .08)))) * (.8 + .2 * np.sin(2 * np.pi * .5 * t)) + band(len(t), 150, 1200, 31) * .8; return (x * .22).astype(np.float32)
    if n == "luz":   # a luz chega: tom de vidro que sobe
        t = tt(3.2); e = np.minimum(1, t / 1.4) * np.minimum(1, (3.2 - t) / 1.2); x = sum(np.sin(2 * np.pi * (f + 3 * i * np.sin(2 * np.pi * .7 * t)) * t * (1 + .012 * t)) * g for i, (f, g) in enumerate(((523, .5), (527, .5), (784, .35), (1175, .25), (1568, .12)))); return verb((x * e * .16).astype(np.float32))
    if n == "facho": # feixe descendo: sopro com sub
        t = tt(2.6); e = np.sin(np.pi * np.clip(t / 2.6, 0, 1)) ** 1.2; return ((band(len(t), 900, 5200, 41) * .35 * (.6 + .4 * np.sin(t * 60)) + np.sin(2 * np.pi * (70 - 8 * t) * t) * .7) * e * .5).astype(np.float32)
    if n == "solda": t = tt(3.0); g = np.repeat((r.random(150) > .45) * r.random(150), len(t) // 150 + 1)[:len(t)]; return ((band(len(t), 1800, 9000, 43) * g * .6 + np.sin(2 * np.pi * 120 * t) * .22 * (.5 + .5 * g)) * np.minimum(1, t / .2) * np.minimum(1, (3 - t) / .5) * .6).astype(np.float32)
    if n == "raio_v": t = tt(1.6); x = np.sin(2 * np.pi * (1400 * np.exp(-t * 5) + 90) * t) * np.exp(-t * 3) + band(len(t), 500, 7000, 44) * np.exp(-t * 7) * .8; return np.tanh(verb(x.astype(np.float32)) * 1.5) * .7
    if n == "fogo":
        t = tt(7.0); x = band(len(t), 60, 900, 45) * .35; k = r.integers(0, len(t) - 900, 150)
        for i in k: m = r.integers(120, 800); x[i:i + m] += band(m, 700, 6000, int(i)) * np.exp(-np.arange(m) / m * 6) * r.uniform(.2, 1)
        return (x * .5).astype(np.float32)
    if n.startswith("panela"):
        f0 = {"panela1": 620, "panela2": 830, "panela3": 540}[n]; t = tt(.6); x = sum(np.sin(2 * np.pi * f0 * k * t) * np.exp(-t * d) * g for k, d, g in ((1, 9, .6), (1.51, 12, .5), (2.32, 14, .45), (3.17, 18, .35), (4.6, 24, .25))) + band(len(t), 1500, 8000, 46) * np.exp(-t * 90) * .7; return verb((x * .35).astype(np.float32))
    if n == "mar":
        t = tt(12.0); e = (.35 + .65 * np.clip(np.sin(2 * np.pi * t / 6.0 + .5), 0, 1) ** 1.5); return (band(len(t), 180, 3200, 47) * e * .5).astype(np.float32)
    if n == "agua": t = tt(6.0); return (band(len(t), 250, 1600, 48) * (.3 + .7 * np.clip(np.sin(2 * np.pi * t / 1.5), 0, 1) ** 2) * .4).astype(np.float32)
    if n == "foguete": t = tt(2.2); a_ = band(len(t), 1200, 6000, 49) * np.clip(1 - t / .4, 0, 1) * .25; k = int(.42 * SR); b_ = np.zeros(len(t)); q = tt(2.2 - .42)[:len(t) - k]; b_[k:] = (band(len(q), 40, 1800, 50) * np.exp(-q * 7) * 1.6 + band(len(q), 2500, 8000, 51) * np.exp(-q * 2.6) * .25 * (np.random.default_rng(5).random(len(q)) > .6)); return verb((a_ + b_).astype(np.float32)) * .7
    if n == "desliga": t = tt(1.4); return (np.sin(2 * np.pi * (120 * np.exp(-t * 2.2) + 25) * t) * np.exp(-t * 2) * .9).astype(np.float32)
    if n == "lamp": t = tt(5.0); return ((np.sin(2 * np.pi * 120 * t) + .5 * np.sin(2 * np.pi * 240 * t) + .3 * np.sin(2 * np.pi * 360 * t)) * .10 * (.85 + .15 * (np.sin(t * 29) > -.6))).astype(np.float32)
    return _syn(n)
def S(n):
    if n not in CACHE:
        x = syn(n)
        if x is None:
            for d in DIRS:
                if os.path.exists(d + n + ".wav"): x = rd(d + n + ".wav"); break
            else: raise SystemExit("falta " + n)
        CACHE[n] = x
    return CACHE[n]
class Bus:
    def __init__(s, L): s.L = L; s.x = np.zeros(L, np.float32)
    def add(s, n, t, g, md=None):
        q = S(n) * g
        if md: q = q[:int(md * SR)].copy(); f = min(len(q), int(.3 * SR)); q[-f:] *= np.linspace(1, 0, f)
        k = int(max(0, t) * SR); e = min(s.L, k + len(q))
        if e > k: s.x[k:e] += q[:e - k]
    def put(s, y, t0, fade=1.0):
        f = min(len(y) // 3, int(fade * SR)); y = y.copy(); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); k = int(t0 * SR); e = min(s.L, k + len(y)); s.x[k:e] += y[:e - k]
    def loop(s, n, t0, t1, g): q = S(n); L = int((t1 - t0) * SR); s.put(np.tile(q, L // len(q) + 1)[:L] * g, t0)
    def rain(s, t0, t1, g, lo=700, hi=6500):
        L = int((t1 - t0) * SR); b = 6 * SR; y = np.zeros(L + b, np.float32); w = np.sin(np.linspace(0, np.pi, b)) ** 2; w = w.astype(np.float32); nz = band(b * 2, lo, hi, 11)
        for i, k in enumerate(range(0, L, b // 2)): o = (i * 7919) % b; q = nz[o:o + b] * w; y[k:k + b] += q[:len(y) - k]
        s.put(y[:L] * g, t0)
    def drone(s, t0, t1, g, f0=52):
        L = int((t1 - t0) * SR); t = np.arange(L) / SR; y = (np.sin(2 * np.pi * f0 * t) + .5 * np.sin(2 * np.pi * f0 * 1.5 * t + .3) + .3 * np.sin(2 * np.pi * f0 * 2.02 * t)) * (.7 + .3 * np.sin(2 * np.pi * .13 * t)); s.put((y / 1.8 * g).astype(np.float32), t0, 2.0)
MC = {}
def mus(L, wins):
    m = np.zeros(L, np.float32)
    for name, t0, t1, off, g, fade in wins:
        if name not in MC: MC[name] = rd(f"/home/claude/musica/{name}.mp3")
        i0, i1 = int(t0 * SR), min(L, int(t1 * SR)); q = np.resize(MC[name][int(off * SR):], i1 - i0).copy(); q = q / (np.sqrt((q ** 2).mean()) + 1e-9) * .06 * g; f = min(len(q) // 3, int(fade * SR)); q[:f] *= np.linspace(0, 1, f); q[-f:] *= np.linspace(1, 0, f); m[i0:i1] += q
    return m
def duck(v): e = np.sqrt(np.convolve(v ** 2, np.ones(4410) / 4410, "same")); return np.convolve(np.where(e > .02, .5, 1.).astype(np.float32), np.ones(8820) / 8820, "same")
def level(v, bed, spans, tgt=-19.5, snr=9.0):
    """nivela cada fala e abaixa a cama só onde ela disputa com a voz"""
    r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-6); g = np.ones(len(v), np.float32); q = np.ones(len(v), np.float32)
    for t0, t1 in spans:
        i, j = int(t0 * SR), int(t1 * SR); k = np.clip(tgt - r(v[i:j]), -4, 14); g[max(0, i - 2000):j + 2000] = 10 ** (k / 20); d = snr - (r(v[i:j]) + k - r(bed[i:j])); q[i:j] = 10 ** (-np.clip(d, 0, 15) / 20)
    w = int(.16 * SR); q = np.convolve(np.pad(q, w, mode="edge"), np.ones(w) / w, "same")[w:-w].astype(np.float32); return v * g, bed * q
if __name__ == "__main__":
    a = lambda k: SEG[k][0]; b = lambda k: SEG[k][1]; v = rd("/home/claude/col/narr.wav"); v = np.pad(v, (0, max(0, N - len(v))))[:N]; B = Bus(N); A = B.add; LO = lambda n, t0, t1, g: B.loop(n, t0, t1, g)
    vi = wt("a1", "Em", 5.0, 2)
    # ---- ambientes
    for t0, t1, g in ((0, a("JUMP"), .05), (vi, a("a3"), .05), (a("a6"), a("a7") - .3, .04), (a("a8"), a("a9") - .3, .03), (a("a9b"), a("a10"), .045), (wt("b4", "Ele", 3.6), a("b5") - .2, .04), (wt("b7b", "Luzes", 3.6), a("b11"), .035), (a("PRAIA"), a("OLHA"), .035), (a("e4"), a("e5") - .5, .04), (a("e10"), a("REAL"), .05), (a("h1"), a("END") + 9, .035)): LO("noite_grilos", t0, t1, g)
    for t0, t1, g in ((wt("a1", "noite", 7.6), wt("a2", "Paravam", 5.4), .16), (wt("b6", "De", 7.5, 3), a("b7") + 2, .18), (wt("b7b", "Luzes", 3.6), a("b9"), .18), (a("b10") - .3, a("DEZ") - .5, .19), (a("e10"), a("REAL"), .10)): LO("mar", t0, t1, g)
    LO("agua", a("a9") - .3, a("a9b"), .35); LO("vento", 0, a("TITLE") + 5, .05); LO("vento", a("a4b"), a("a6"), .04); LO("vento", a("e10"), a("REAL"), .07)
    LO("fogo", a("a4") - .1, a("VAMP") - 1.3, .28); LO("fogo", wt("a8", "Acendiam", 4.6), wt("a8", "Soltavam", 6), .7); LO("fogo", wt("a8", "Batiam", 7.4), wt("a8", "pra", 9.6), .6); LO("lamp", a("a10"), a("a12") - .1, .30); LO("lamp", wt("e3", "E", 5, 2), a("e3b") - .1, .35)
    for t0, t1, g, f in ((0, a("JUMP"), .05, 46), (a("TITLE"), a("a1"), .05, 49), (a("a2"), a("a4"), .04, 46), (a("a4b"), a("a8"), .045, 49), (a("a9b"), a("a10"), .045, 46), (a("a11"), a("a13"), .045, 49), (a("b7b"), a("b9"), .035, 49), (a("b10"), a("b14"), .05, 46), (a("d2"), a("PULSA") + 2, .055, 44), (a("e8"), a("REAL"), .05, 46)): B.drone(t0, t1, g, f)
    LO("zum", a("OLHA") - .2, a("d3"), .30); LO("zum", a("d3"), a("d4"), .38); LO("zum", a("d4") + 1.0, a("PULSA") + 2.0, .52)
    LO("zum", a("c4"), a("JUMP") + .5, .16)
    E = [("tambor_impacto", 0, .7), ("stinger_3", 0, .45), ("facho", a("c2") - .1, .5), ("luz", wt("c2", "E", 3.6) - .1, .8), ("facho", wt("c2", "E", 3.6) + .8, .6), ("coracao", a("c2") + 3, .4, 6), ("respiracao", a("c3") + .3, .5, 2.4), ("coracao_rapido", a("c3") + 1.5, .45, 4), ("riser", a("JUMP") - 1.6, .4), ("whoosh_boom", a("JUMP"), .6), ("tambor_impacto", a("JUMP") + .3, 1.1), ("grito", a("JUMP") + .5, .62, 1.7), ("stinger_3", a("JUMP") + .5, .9), ("explosao", a("JUMP") + .35, .5),
         ("tambor_impacto", a("c5"), .5), ("tambor_impacto", a("TITLE") + .5, 1.0), ("stinger_3", a("TITLE") + .5, .7), ("luz", a("TITLE") + .3, .8), ("tambor_impacto", a("TITLE") + 1.4, .5),
         ("cachorro", vi + .6, .14, 2.5), ("luz", wt("a2", "luzes", 1.6) - .4, .7), ("luz", wt("a2", "Vinham", 2.8) + .2, .6), ("luz", wt("a2", "Paravam", 5.4), .7), ("facho", a("DESCE") + .8, 1.0), ("tambor_impacto", a("DESCE") + 1.6, .6), ("riser", a("DESCE") - .5, .25), ("facho", a("a3"), .7), ("stinger", wt("a3", "O", 5.2) - .1, .4), ("coracao", wt("a3", "O", 5.2), .4, 3), ("stinger", wt("a4", "chupa", 5), .35), ("tambor_impacto", wt("a4", "A", 6), .7), ("stinger_3", a("VAMP") - 1.2, .5), ("luz", a("VAMP") - 1.0, .7),
         ("rangido", a("a4b") + 1.5, .3, 1.6), ("facho", wt("a4b", "A", 5, 3) - .2, 1.0), ("stinger_3", wt("a4b", "A", 5, 3) - .1, .6), ("tambor_impacto", wt("a4b", "A", 5, 3) - .1, .7), ("tecla", wt("a5", "espingarda", 2.4), .8), ("luz", a("a5") + 2.0, .6), ("raio_v", wt("a5", "Veio", 4) - .02, 1.2), ("tambor_impacto", wt("a5", "Veio", 4), 1.0), ("porta_chute", wt("a5", "Ele", 6) - .1, .9), ("coracao", wt("a5", "Ele", 6) + .3, .4, 3),
         ("relogio", a("a6"), .3, 3), ("luz", wt("a6", "e", 5.6, 2) - .3, 1.0), ("whoosh_boom", wt("a6", "e", 5.6, 2) - .1, .5), ("stinger_3", wt("a6", "toda", 6.4), .5), ("solda", a("AZUL"), .35), ("respiracao", a("AZUL") + .2, .45, 2.0), ("solda", a("a7") - .1, .4), ("stinger", wt("a7", "O", 3.5), .4),
         ("coracao", a("a8"), .35, 4), ("foguete", wt("a8", "Soltavam", 6) - .35, .8), ("foguete", wt("a8", "Soltavam", 6) - .02, .7), ("foguete", wt("a8", "Soltavam", 6) + .38, .7), ("cachorro", wt("a8", "pra", 9.6) - .1, .5, 2.4), ("rangido", a("a9") - .2, .25, 1.5),
         ("respiracao", a("a9b"), .18, 3), ("facho", wt("a9b", "quando", 3.6), .8), ("luz", wt("a9b", "quando", 3.6) + .3, .8), ("stinger", wt("a9b", "Ela", 7.2, 2) - .1, .4), ("coracao_rapido", wt("a9b", "Ela", 7.2, 2), .4, 3), ("pano", wt("a9b", "colocou", 10.5), .5), ("desliga", a("MAO") - .3, .8), ("whoosh_grave", a("MAO") - .4, .6),
         ("stinger", wt("a11", "dois", 6.4) - .05, .45), ("tambor_impacto", wt("a11", "Pequenos", 8.2) - .3, .5), ("stinger", wt("a12", "e", 5.6, 2) - .1, .4), ("tambor_impacto", wt("a12", "Um", 7.4) - .1, .9), ("stinger_3", wt("a12", "Um", 7.4) - .1, .6), ("rangido", a("CIL") + .2, .25, 2.4), ("pop_1", a("a13") + .3, .15),
         ("passos", a("BELEM") - .1, .35, 3), ("tambor_impacto", a("b2") - .25, .4), ("relogio", b("b2") + .1, .5, 1.3), ("carimbo", wt("b3", "Operacao", 2.4) - .05, .9), ("agua", a("b4") - .1, .3), ("obturador", a("b6") + 1.6, .5), ("galo", wt("b6", "De", 5, 2), .14, 2), ("obturador", wt("b7", "Uma", 2.6), .7), ("ding", wt("b7", "Era", 6), .25), ("digitando", a("b7b"), .5, 3.5), ("luz", wt("b7b", "Luzes", 3.6) + .4, .7), ("luz", wt("b7b", "Luzes", 3.6) + 1.4, .5),
         ("luz", a("b8"), .6), ("whoosh_2", wt("b8", "Virava", 2.2) + .60, .5), ("whoosh_3", wt("b8", "Virava", 2.2) + 1.6, .5), ("whoosh_2", wt("b8", "Virava", 2.2) + 2.5, .5), ("whoosh_3", a("VIRA") + .35, .8), ("whoosh_2", a("VIRA") + 1.1, .8), ("riser", a("VIRA") + .6, .3), ("desliga", a("VIRA") + 1.9, .9), ("luz", wt("b10", "E", 4.8) + .2, .9), ("solda", wt("b10", "Azul", 7) - .1, .7), ("tambor_impacto", wt("b10", "Azul", 7) - .1, .5), ("solda", a("b11"), .15), ("stinger", a("PEDIU"), .4), ("solda", a("PEDIU"), .4),
         ("tambor_impacto", a("b12"), .8), ("coracao_rapido", a("b12"), .5, 4), ("whoosh_grave", wt("b12", "Fez", 1.7), .9), ("stinger_3", wt("b12", "E", 3.0) - .1, .6), ("riser", a("VEIO") - .3, .7), ("solda", a("VEIO"), .7), ("whoosh_boom", a("VEIO") + 1.5, .9), ("explosao", a("VEIO") + 1.75, .5), ("tambor_impacto", a("VEIO") + 1.8, 1.1), ("whoosh_3", a("b13") + .3, .7), ("whoosh_2", a("b13") + 1.4, .8), ("whoosh_3", a("b13") + 2.5, .8), ("whoosh_2", a("b13") + 3.6, .7), ("solda", a("b13"), .4), ("solda", a("b13") + 2.6, .4), ("whoosh_grave", a("SOME") - .4, .8), ("desliga", a("SOME") + .8, .6),
         ("tecla", wt("d1", "guardadas", 5), .8), ("respiracao", a("d2"), .4, 3), ("coracao", a("d2") + .5, .5, 3), ("riser", a("OLHA") - 1.4, .5), ("tambor_impacto", a("OLHA") + .05, 1.0), ("stinger_3", a("OLHA") + .9, .9), ("trovao_longe", a("OLHA") + .8, .8), ("tambor_impacto", wt("d3", "Uns", 3.6) - .1, .6), ("luz", a("d5"), .8), ("riser", wt("d5", "E", 5.2) - 2.0, .5), ("whoosh_boom", wt("d5", "E", 5.2) - .15, .8), ("tambor_impacto", wt("d5", "E", 5.2) - .05, 1.0), ("coracao_rapido", a("d6"), .45, 10), ("respiracao", b("d6") - 2, .4, 2),
         ("riser", a("PULSA") + .2, .8), ("explosao", a("PULSA") + 1.7, .6), ("tambor_impacto", a("PULSA") + 1.75, 1.0), ("desliga", a("PULSA") + 1.95, 1.4), ("obturador", wt("d7", "foto", 5.5), .5),
         ("passos", a("DEZ") - .4, .3, 2.5), ("carimbo", wt("e1", "E", 7, 2) - .1 + .92, 1.2), ("tambor_impacto", wt("e1", "E", 7, 2) + .82, .7), ("swish_1", a("e3"), .4), ("stinger", wt("e3", "medo", 3.8), .3), ("stinger", wt("e3b", "Ela", 4.4) - .1, .4), ("tambor_impacto", a("e5"), .5), ("tecla", a("e6") + 1.8, .6), ("coracao", wt("e6", "Poucos", 7.2), .35, 4),
         ("lamp", a("e7"), .5), ("passos", a("e7") + .2, .25, 3), ("rangido", wt("e8", "Mas", 6) - .1, .5, 1.8), ("stinger", wt("e8", "ultimo", 6.6), .4), ("tambor_impacto", wt("e9", "novembro", 1.4) - .05, 1.0), ("stinger_3", wt("e9", "novembro", 1.4), .6), ("coracao", a("e9") + 1.8, .4, 5), ("obturador", a("DATA") - .2, .5), ("luz", a("VOLTA") + .2, .9), ("facho", a("VOLTA") + 1.0, .8), ("riser", a("VOLTA") + .9, .9), ("whoosh_boom", a("VOLTA") + 3.0, .9), ("tambor_impacto", a("VOLTA") + 3.55, 1.2), ("grito", a("VOLTA") + 3.3, .35, .9), ("explosao", a("VOLTA") + 3.5, .5),
         ("luz", wt("r1", "O", 6.8, 3), .5), ("facho", a("h1") + 2.5, .7), ("tambor_impacto", a("END") + .05, .6), ("luz", a("END") + .4, .5)]
    t = wt("a8", "Batiam", 7.4) - .1; i = 0
    while t < wt("a8", "pra", 9.6) + .8: A(("panela1", "panela2", "panela3")[i % 3], t, .55 if t < wt("a8", "pra", 9.6) else .2); t += .167 if i % 3 else .334; i += 1
    ev = sorted(e[1] for e in E)
    for i, c in enumerate(json.load(open("/home/claude/col/cuts.json"))):
        if c > .5 and not any(abs(c - x) < .22 for x in ev): E.append((("whoosh_1", "whoosh_2", "whoosh_3")[i % 3], c - .06, .20))
    for e in E: A(*e)
    m = mus(N, [("Dark_Times", 0, a("JUMP") + .3, 0, .9, 1.0), ("Darkest_Child", a("c5"), a("a1") + 1, 0, 1.0, 1.2), ("Ghost_Story", a("a2"), a("a5") + 3.5, 0, .75, 2), ("Interloper", a("a6"), a("a9b"), 0, .85, 2), ("Lightless_Dawn", a("a9b") + 3, a("a13"), 0, .85, 2), ("Dark_Fog", a("b1"), a("b7") + 2, 0, .7, 2), ("Interloper", a("b7b"), a("PEDIU") + 1, 40, .85, 2), ("Darkest_Child", a("b12") + 1.5, a("SOME"), 30, 1.1, .5),
                ("Dark_Times", a("d2"), a("d5"), 30, .85, 2), ("Darkest_Child", a("d5"), a("PULSA") + 1.95, 60, 1.15, 1.0), ("Dark_Fog", a("e1"), a("e4") + 2, 30, .65, 2), ("Lightless_Dawn", a("e5"), a("e8"), 20, .7, 2), ("Dark_Times", a("e8"), a("VOLTA") + 3.7, 60, .95, 1.5), ("Ghost_Story", a("r1"), R.TOTAL, 20, .7, 2)])
    d = duck(v); v, bd = level(v, B.x + m * d, [(p, q) for k, sp, p, q in R.SEGS if sp != "S"]); x = v + bd; sf.write("/home/claude/col/bed.wav", bd, SR); sf.write("/home/claude/col/voz.wav", v, SR)
    q0, q1 = int((a("VOLTA") + 3.75) * SR), int(a("REAL") * SR); x[q0:q1] *= np.exp(-np.arange(q1 - q0) / SR * 5)
    x = np.tanh(x * .95); sf.write("/home/claude/col/mix.wav", x, SR); subprocess.run("ffmpeg -nostdin -loglevel error -y -i /home/claude/col/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 /home/claude/col/mixn.wav", shell=True, check=True); print("mix ok", len(E))
