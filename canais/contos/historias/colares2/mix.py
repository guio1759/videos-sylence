import json, subprocess, numpy as np, sys, os, soundfile as sf
sys.path.insert(0, "/home/claude/c2"); import film as R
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
    if n == "pe": t = tt(.22); return (band(len(t), 60, 420, 61) * np.exp(-t * 34) * .9 + band(len(t), 900, 5000, 62) * np.exp(-t * 60) * .25).astype(np.float32)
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
    a = lambda k: SEG[k][0]; b = lambda k: SEG[k][1]; v = rd("/home/claude/c2/narr.wav"); v = np.pad(v, (0, max(0, N - len(v))))[:N]; B = Bus(N); A = B.add; LO = lambda n, t0, t1, g: B.loop(n, t0, t1, g)
    PR = [(0, a("JUMP") + 1), (a("MONTA"), a("e3b") + 9), (a("e5"), a("SEDE") - .5), (wt("r1", "O", 5.6), a("END") + 9)]
    for t0, t1 in PR: LO("mar", t0, t1, .19); LO("noite_grilos", t0, t1, .035)
    for t0, t1, g in ((a("b5"), a("b5b"), .05), (a("c1") + 5, a("c3"), .05), (a("c5"), a("c9") + 3, .05), (a("d1"), a("POSTO"), .045), (a("h3"), a("r1"), .05), (a("g3b") + 2, a("g4"), .05)): LO("noite_grilos", t0, t1, g)
    LO("agua", a("BARCO") - .1, a("c1") + 4, .4); LO("agua", a("b5b") - .1, a("b6"), .3); LO("agua", a("h2"), a("h2") + 4, .3); LO("fogo", a("c2") - .1, a("CEU") - 1.2, .75); LO("fogo", a("d1") - .1, a("d1") + 5.2, .5); LO("lamp", a("POSTO"), a("d5") + 5, .28); LO("vento", 0, a("TITLE"), .05); LO("vento", a("c5"), a("c9") + 3, .06); LO("vento", a("h3"), a("r1"), .08)
    for t0, t1, g, f in ((0, a("JUMP") + 1, .05, 46), (a("TITLE"), a("b1"), .05, 49), (a("c4"), a("c9b"), .05, 46), (a("d3") + 4, a("d5"), .04, 49), (a("e3"), a("e4"), .045, 46), (a("RETORNO"), a("f5b"), .05, 46), (a("f6") + 5, a("SEDE") - 1, .055, 44), (a("h1") + 4, a("r1"), .05, 46)): B.drone(t0, t1, g, f)
    LO("zum", a("OLHA") - .2, a("f7") + 5, .34); LO("zum", a("f7") + 5, R.OFF, .52); LO("zum", a("PARA"), a("FURO") + 1.5, .13); LO("solda", a("a2"), a("a3"), .10); LO("solda", a("f1") + 4, a("f3"), .14)
    # passos sincronizados com quem anda (contato do pé)
    def pas(t0, n, g, dt=.54): [A("pe", t0 + i * dt, g * (.85 + .3 * ((i * 7) % 3) / 2)) for i in range(n)]
    pas(a("BEL") + .35, 3, .8); pas(a("BARCO") + .3, 10, .35); pas(a("c2") + .1, 6, .35); pas(a("c3") + .1, 4, .7); pas(a("POSTO") + .3, 4, .7); pas(a("MONTA") + .1, 5, .3); pas(a("SEDE") + .3, 3, .8); pas(wt("g4", "Mas", 6.8) + 3.5, 3, .8, .68); pas(a("h2") + .2, 6, .3, .64); pas(wt("b6", "E", 6.8, 2) + 3.4, 2, .6)
    J2 = a("a3") - .1; W2 = wt("f3", "E", 2.6)
    E = [("luz", .3, .7), ("tambor_impacto", 0, .6), ("coracao", a("a2") + 3, .4, 5), ("riser", J2 + .3, .6), ("whoosh_boom", J2 + 1.6, .8), ("tambor_impacto", J2 + 2.1, 1.1), ("grito", a("JUMP") + .15, .55, 1.4), ("stinger_3", a("JUMP") + .15, .9), ("explosao", J2 + 2.0, .5), ("tambor_impacto", a("TITLE") + .4, 1.0), ("stinger_3", a("TITLE") + .4, .6), ("tambor_impacto", a("TITLE") + 1.3, .5),
         ("tambor_impacto", a("b3") - .2, .4), ("relogio", b("b3") + .1, .5, 1.3), ("luz", a("b5") + 1.0, .7), ("facho", a("b5") + 3.7, .9), ("stinger", wt("b5", "chupa", 8), .4), ("tambor_impacto", wt("b5", "A", 9.5, 2), .5), ("carimbo", wt("b8", "Operacao", 1.6) - .05, .9), ("tambor_impacto", wt("b8", "Operacao", 1.6), .5),
         ("cachorro", a("c1") + 5.6, .2, 2.5), ("luz", a("c5") + .8, .7), ("luz", a("PARA") - .2, .8), ("tambor_impacto", a("PARA") - .2, .4), ("riser", a("c6") + 2.0, .35), ("facho", a("FURO") - .9, 1.1), ("tambor_impacto", a("FURO") + .15, .7), ("respiracao", a("c7") + .2, .35, 3), ("facho", wt("c7", "O", 2.8) - .1, .9), ("luz", wt("c7", "O", 2.8) + 1.5, .8), ("coracao", wt("c7", "O", 2.8), .45, 6), ("stinger_3", a("PEITO") + .1, .8), ("tambor_impacto", a("PEITO") + .1, 1.0), ("coracao_rapido", a("PEITO") + .3, .5, 3), ("respiracao", a("c8") + .3, .5, 2.5), ("grito", wt("c8", "gritar", 2.4) + .3, .18, 1.0), ("rangido", a("TRAVA") - 1.2, .35, 2), ("coracao_rapido", a("c8") + 3, .45, 4), ("desliga", a("c9") + .9, 1.0), ("whoosh_grave", a("c9") + 1.4, .7),
         ("fogo", a("c9b"), .3, 5), ("stinger", wt("c9b", "sangue", 5), .4), ("stinger", wt("d3", "dois", 6.5) - .05, .5), ("tambor_impacto", wt("d3", "um", 7.5) - .1, .4), ("stinger", wt("d4", "ceu", 6), .35), ("tambor_impacto", wt("d4", "viu", 6.8) - .3, .9), ("stinger_3", wt("d4", "viu", 6.8) - .3, .55), ("rangido", a("CIL") - .3, .28, 3),
         ("tecla", a("MONTA") + .9, .7), ("tecla", a("MONTA") + 1.9, .6), ("relogio", wt("e1", "Uma", 4), .45, 3), ("obturador", wt("e2", "Uma", 2.8), .8), ("ding", wt("e2", "era", 6.4), .25), ("luz", a("e3") + 3.0, .7), ("luz", a("e3") + 4.2, .5)]
    t1 = wt("e3", "luzes", 6.0) + .3
    for q in (1.0, 2.1, 3.2): E.append((("whoosh_2", "whoosh_3")[int(q) % 2], t1 + q, .75))
    E += [("whoosh_3", a("VIRA") + .3, .8), ("whoosh_2", a("VIRA") + 1.1, .8), ("riser", a("VIRA") + .7, .35), ("desliga", a("VIRA") + 1.95, .9), ("swish_1", wt("e3b", "Os", 4.6), .4), ("digitando", wt("e3b", "Os", 4.6) + .3, .25, 3), ("tambor_impacto", a("e5"), .4), ("luz", a("RETORNO") + .6, .9), ("tambor_impacto", wt("f1", "Azul", 5.6), .5), ("stinger", wt("f2", "ver", 6), .35), ("tambor_impacto", a("f3"), .8), ("coracao_rapido", a("f3"), .5, 4), ("whoosh_grave", wt("f3", "Faz", 1.6), .9), ("riser", W2 - .2, .7), ("solda", W2, .6), ("whoosh_boom", W2 + 1.4, .9), ("explosao", W2 + 1.7, .5), ("tambor_impacto", W2 + 1.8, 1.1), ("whoosh_3", a("f4") + .2, .7), ("whoosh_2", a("f4") + 1.5, .8), ("whoosh_3", a("f4") + 2.8, .8), ("whoosh_2", a("f4") + 4.1, .7), ("solda", a("f4"), .35), ("whoosh_grave", wt("f4", "vai", 5.6), .8), ("desliga", b("f4") + .2, .6),
          ("rangido", a("f6") + .3, .3, 1.5), ("tecla", wt("f6", "guardadas", 4), .8), ("coracao", wt("f6", "Ai", 5), .5, 5), ("respiracao", wt("f6", "Ai", 5), .35, 3), ("riser", a("OLHA") - 1.3, .5), ("tambor_impacto", a("OLHA") + .1, 1.0), ("stinger_3", a("OLHA") + 1.0, .9), ("trovao_longe", a("OLHA") + .9, .8), ("tambor_impacto", wt("f7", "Uns", 3.4) - .1, .6), ("luz", a("f8"), .8), ("riser", wt("f8", "E", 6) - 2.2, .5), ("whoosh_boom", wt("f8", "E", 6) - .15, .9), ("tambor_impacto", wt("f8", "E", 6), 1.0), ("coracao_rapido", a("CLARAO"), .45, 9), ("desliga", R.OFF - .02, 1.7), ("tambor_impacto", R.OFF, .9), ("respiracao", R.OFF + .6, .4, 2), ("whoosh_grave", wt("f9", "disco", 8.6) + .2, .7),
          ("swish_1", wt("g1", "com", 6), .4), ("carimbo", wt("g2", "encerrar", 2.4) + .5 + .92, 1.2), ("tambor_impacto", wt("g2", "encerrar", 2.4) + 1.42, .7), ("rangido", a("g3b"), .5, 1.8), ("tambor_impacto", a("VINTE") + .3, .5), ("tecla", wt("g5", "contou", 5.5), .6), ("coracao", wt("g6", "morreu", 2), .3, 3), ("lamp", a("ARQ"), .5), ("passos", a("ARQ") + .2, .2, 3), ("stinger", wt("h1", "ultimo", 6), .4), ("obturador", wt("h2", "O", 4.4), .5), ("tambor_impacto", wt("h2", "novembro", 5.8) - .05, 1.0), ("stinger_3", wt("h2", "novembro", 5.8), .6), ("coracao", b("h2"), .4, 5), ("luz", wt("h3", "A", 2.6) + .2, .9), ("facho", wt("h3", "A", 2.6) + 2.4, 1.0), ("tambor_impacto", wt("h3", "A", 2.6) + 3.1, .6), ("riser", wt("h3", "A", 2.6) + 2.9, .9), ("whoosh_boom", wt("h3", "A", 2.6) + 4.6, .9), ("explosao", wt("h3", "A", 2.6) + 5.0, .5), ("tambor_impacto", wt("h3", "A", 2.6) + 5.1, 1.2), ("grito", wt("h3", "A", 2.6) + 4.9, .3, .7),
          ("luz", wt("r1", "O", 5.6), .6), ("tambor_impacto", a("END") + .05, .6), ("luz", a("END") + .4, .5)]
    ev = sorted(e[1] for e in E)
    for i, c in enumerate(json.load(open("/home/claude/c2/cuts.json"))):
        if c > .5 and not any(abs(c - x) < .22 for x in ev): E.append((("whoosh_1", "whoosh_2", "whoosh_3")[i % 3], c - .06, .18))
    for e in E: A(*e)
    m = mus(N, [("Dark_Times", 0, a("JUMP") + .3, 0, .85, 1.0), ("Darkest_Child", a("TITLE"), a("BEL") + 2, 0, 1.0, .8), ("Dark_Fog", a("b4"), a("b7"), 0, .65, 2), ("Ghost_Story", a("c2"), a("c5"), 0, .7, 2), ("Interloper", a("c5") + .5, a("c9") + 2, 0, .9, 2), ("Lightless_Dawn", a("d3"), a("d5") + 3, 0, .8, 2), ("Dark_Fog", a("MONTA"), a("e3"), 40, .6, 2), ("Interloper", a("e3") + 1, a("e4") + 3, 40, .85, 2), ("Dark_Times", a("RETORNO"), wt("f3", "Faz", 1.6), 30, .85, 2), ("Darkest_Child", W2, a("f5") - .3, 30, 1.1, .5),
                ("Dark_Times", a("f6") + 5, a("f8"), 60, .9, 2), ("Darkest_Child", a("f8"), R.OFF, 60, 1.15, 1.0), ("Lightless_Dawn", a("g2"), a("h1"), 20, .7, 2), ("Dark_Times", a("h1") + 3, a("LUZ") + 3.5, 60, .95, 1.5), ("Ghost_Story", a("r1"), R.TOTAL, 20, .7, 2)])
    d = duck(v); v, bd = level(v, B.x + m * d, [(p, q) for k, sp, p, q in R.SEGS if sp != "S"]); x = v + bd; q0 = int(wt("h3", "A", 2.6) * SR + 5.35 * SR); q1 = int(a("r1") * SR)
    if q1 > q0: x[q0:q1] *= np.exp(-np.arange(q1 - q0) / SR * 5)
    x = np.tanh(x * .95); sf.write("/home/claude/c2/mix.wav", x, SR); subprocess.run("ffmpeg -nostdin -loglevel error -y -i /home/claude/c2/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 /home/claude/c2/mixn.wav", shell=True, check=True); print("mix ok", len(E))
