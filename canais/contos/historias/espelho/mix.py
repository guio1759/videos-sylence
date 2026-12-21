"""Som do Espelho: voz + efeitos (CC0 + sintetizados: chuva, trovão, batida no vidro, pano) + base sem música + Kevin MacLeod só nas janelas de tensão."""
import json, subprocess, numpy as np, sys, os, soundfile as sf
sys.path.insert(0, "/home/claude/esp"); import eng as R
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
if __name__ == "__main__":
    a = lambda k: SEG[k][0]; b = lambda k: SEG[k][1]; v = rd("/home/claude/esp/narr.wav"); v = np.pad(v, (0, max(0, N - len(v))))[:N]; B = Bus(N); A = B.add
    # chuva, vento e drone
    B.rain(0, a("a1") - .2, .10); B.rain(a("STORM"), a("d3") + 3, .13); B.rain(a("d3") + 3, a("BOLT") + .6, .085); B.loop("vento", 0, a("TITLE"), .05); B.loop("vento", a("STORM"), a("BOLT"), .05)
    B.drone(0, a("a1"), .045); B.drone(a("a7"), a("a10"), .03); B.drone(a("a10"), a("b1"), .045, 46); B.drone(a("b3b"), a("b7"), .035, 49); B.drone(a("b10"), a("STORM"), .05, 46); B.drone(a("d3"), a("BOLT"), .045, 49); B.drone(a("g6"), a("DARK"), .045, 47); B.drone(a("REAL"), a("END") + 9, .025)
    B.loop("noite_grilos", a("a10"), a("b1"), .045); B.loop("noite_grilos", a("b3b"), a("b4"), .045); B.loop("noite_grilos", a("b10"), a("STORM"), .04)
    def banging(t0, t1, g, step=.36):
        t = t0; i = 0
        while t < t1: A("vidro" if i % 2 else "vidro2", t, g * (.8 + .2 * ((i * 7) % 3) / 2)); t += step * (1 + .25 * ((i * 5) % 3 - 1)); i += 1
    banging(.1, a("c3") - .3, .30); banging(a("JUMP") + .05, a("d11") - .4, .34); banging(a("d12") + 7.2, a("d12") + 8.5, .28); banging(a("g10") + .1, a("g10") + 3.7, .26); banging(a("GLASS"), a("GLASS") + 1.9, .28)
    E = [("trovao", 0, .75), ("trovao", 2.6, .5), ("stinger_3", a("c2"), .35), ("coracao_rapido", a("c3") - .2, .45, 3), ("trovao", a("JUMP0"), .9), ("grito", a("JUMP0") + .02, .45), ("tambor_impacto", a("JUMP0"), .9), ("stinger_3", a("JUMP0"), .6), ("trovao_longe", a("c4") + 1.8, .6),
         ("whoosh_boom", wt("c5", "voltar", 3) - .2, .4), ("tambor_impacto", a("TITLE") + .05, .7), ("trovao", a("TITLE") + 1.5, .6), ("stinger_3", a("TITLE") + 1.5, .5), ("tambor_impacto", a("TITLE") + 1.75, .8),
         ("passos", a("a1") + 1, .18, 6), ("rangido", a("a2") - .6, .45, 1.6), ("stinger", wt("a3", "olho", 6), .3), ("whoosh_grave", a("a4") - .1, .3), ("stinger", wt("a4", "um", 5.2, 2), .4), ("stinger", wt("a7", "segurou", 2.8), .6), ("tambor_impacto", wt("a7", "segurou", 2.8), .5), ("gelo", wt("a7", "gelada", 5), .7),
         ("trovao_longe", wt("a8", "raio", 3), .7), ("gelo", wt("a8", "reflexo", 6), .8), ("passos", a("a10") + .5, .28, 5), ("relogio", a("a10") + 1, .3, 4), ("respiracao", a("a11"), .35, 2.5), ("pano", a("TOC2") + .3, .8), ("stinger_3", a("TOC2") + .4, .55), ("vidro", a("TOC2") + .4, .4),
         ("galo", a("b1") - .1, .18, 2), ("stinger", wt("b3", "esquerda", 3), .35), ("passos", a("b3b") + 1.5, .3, 4.5), ("gelo", a("b3b") + 5.5, .8), ("stinger", a("b3b") + 6.2, .4), ("stinger", wt("b5", "outro", 2.5), .35), ("pop_1", a("b5") + .9, .25), ("pop_1", a("b5") + 3.0, .25), ("tambor_impacto", a("b6"), .8), ("stinger_3", a("b6"), .65),
         ("trovao_longe", wt("b8", "raio", 7), .8), ("pano", a("b9") + .1, .5), ("pano", a("b9") + 1.0, .5), ("trovao", wt("b9", "raio", 4.2), .5), ("ding", wt("b9", "guarda", 5), .2), ("relogio", a("b10"), .35, 4), ("rangido", a("b11") - .1, .5, 1.8), ("coracao", a("b11") + 2, .4, 6), ("riser", a("SMILE") - 1.0, .3), ("tambor_impacto", a("SMILE"), .9), ("stinger_3", a("SMILE"), .7),
         ("pano", a("b13") + .2, .6), ("respiracao", a("b13") + 1.0, .35, 3), ("trovao", a("STORM") + .5, .8), ("trovao_longe", a("STORM") + 1.9, .8), ("trovao_longe", a("d1") + 1.2, .7), ("tecla", wt("d1", "trancou", 4.2), .7), ("rangido", wt("d1", "amarrou", 6), .35, 1.5), ("trovao_longe", a("d1") + 5.6, .6),
         ("trovao", wt("d3", "um", 1.3) + .3, 1.0), ("glitch_1", wt("d3", "luz", 3.1), .3), ("whoosh_grave", wt("d3", "acabou", 3.4), .5), ("rangido", a("d5") + 2, .3, 1.5), ("passos", a("d5") + 1.5, .3, 5.5), ("rangido", a("d5") + 5.2, .4, 1.8), ("coracao", a("d5"), .35, 7), ("coracao_rapido", a("d6"), .45, 9),
         ("pano", a("d6") + 1.0, .6), ("pano", a("d6") + 2.8, .7), ("stinger", wt("d6", "uma", 5.9), .45), ("pano", wt("d6", "uma", 5.9), .8), ("stinger", wt("d6", "outra", 7), .5), ("pano", wt("d6", "outra", 7), .8), ("stinger_3", wt("d6", "um", 8.3), .75), ("sussurros", a("FACE"), .4, 2.4), ("riser", a("d7") + 2.5, .3), ("pano", a("PULL") + .1, 1.4), ("whoosh_3", a("PULL") + .1, .5),
         ("trovao", a("JUMP") - .05, 1.1), ("tambor_impacto", a("JUMP"), 1.0), ("grito", a("JUMP") + .05, .30, 1.2), ("stinger_3", a("JUMP"), .8), ("trovao_longe", a("d10") + 3.2, .6), ("pop_1", wt("d10", "olho", 6), .25), ("respiracao", a("d11") + .1, .5, 1.0), ("gelo", a("d11") + 6.2, .7), ("whoosh_grave", wt("d12", "um", 1.2) - .1, .35), ("trovao", wt("d12", "raio", 4), .85), ("zumbido", wt("d12", "raio", 4) + .1, .6), ("stinger", wt("d12", "e", 8.6, 2), .5),
         ("coracao_rapido", a("d13"), .5, 2), ("tambor_impacto", a("d14"), .7), ("stinger_3", a("d14"), .5), ("trovao", a("FALSE"), .8), ("tambor_impacto", a("FALSE") + .1, .8), ("stinger_3", a("FALSE") + .1, .7), ("trovao_longe", a("e1") + 2.6, .7), ("stinger", wt("e1", "eu", 5.7), .4), ("pano", a("e2") + .5, .9), ("pano", a("e2") + 1.6, .8), ("vidro", wt("e2", "encostou", 5), .35), ("ding", a("e3") + 1.7, .2),
         ("trovao_longe", wt("e4", "clareou", .4) + .5, .8), ("trovao", wt("e4", "clareou", 2.8, 2) + .2, .8), ("riser", a("e4") + 6.2, .5), ("whoosh_boom", wt("e5", "empurrou", .4), .7), ("vidro", wt("e5", "empurrou", .4) + .32, 1.0), ("tambor_impacto", wt("e5", "empurrou", .4) + .32, .8), ("vidro2", wt("e5", "bateu", 3.7), 1.0), ("stinger_3", wt("e5", "a", 3.4, 2), .6), ("coracao_rapido", a("e5") + 3.5, .4, 7),
         ("trovao", a("e6") + .8, .5), ("trovao", a("BOLT"), 1.5), ("explosao", a("BOLT") + .1, .6), ("tambor_impacto", a("BOLT") + .5, 1.0), ("grito", a("BOLT") + .55, .4, 1.4), ("zumbido", a("BOLT") + 1.4, 1.0),
         ("galo", a("g1") + .1, .25, 2.5), ("hum", a("g1") + 2.2, .32), ("hum", a("g2") + .1, .30, 4.5), ("hum", a("g7") + .5, .16), ("passos", a("g5") + .1, .3, 2.0), ("stinger", a("g6") + .2, .45), ("stinger_3", wt("g6", "nao", 3), .45), ("stinger", wt("g7", "contrario", 9.6), .5), ("passos", a("g8"), .5, 1.5), ("vidro", wt("g8", "bateu", 1.8), 1.2), ("gelo", wt("g8", "gelada", 4.2), .8), ("stinger_3", wt("g8", "vidro", 5.3), .6), ("trovao_longe", a("g9") + .1, .6),
         ("stinger", wt("g9", "as", 4.2), .4), ("hum", wt("g10", "a", 4) - .1, .22, 1.4), ("stinger_3", wt("g10", "ouviu", 7.6, 2), .5), ("passos", a("g11") + .2, .4, 3), ("pano", wt("g11", "lencol", 5.7), .8), ("stinger", wt("g11", "sorriu", 7.2), .5), ("pano", a("COVER") + .2, 1.5), ("whoosh_grave", a("COVER") + .3, .6), ("respiracao", a("g13") + .3, .3, 2), ("tambor_impacto", a("DARK") + .05, 1.0), ("grito", a("DARK") + .02, .35, .8), ("stinger_3", a("DARK"), .8),
         ("tambor_impacto", a("REAL") + .4, .5), ("ding", wt("r1", "ciencia", 8.6), .2), ("trovao", a("r1") + 12.2, .6), ("trovao_longe", a("h1") + .3, .6), ("vidro", a("h1") + 2.9, .5), ("vidro2", a("h1") + 3.2, .5), ("tambor_impacto", a("END") + .1, .5), ("trovao_longe", a("END") + 3, .5)]
    for i in range(3): E.append(("toc", a("TOC") + .25 + i * .85, 1.1))
    for i in range(0, 14):
        t = a("d4") + .87 + i / 2.3
        if t < a("d5") - .5: E.append(("porta_chute", t, .30)); E.append(("vidro2", t, .5))
    ev = sorted(e[1] for e in E); cuts = json.load(open("/home/claude/esp/cuts.json")) if os.path.exists("/home/claude/esp/cuts.json") else [a(k) for k, sp, *_ in R.SEGS]
    for i, c in enumerate(cuts):
        if not any(abs(c - x) < .22 for x in ev): E.append((("whoosh_1", "whoosh_2", "whoosh_3")[i % 3], c - .06, .22))
    for e in E: A(*e)
    m = mus(N, [("Darkness_Speaks", 0, a("TITLE") + 2.5, 0, 1.0, 1.5), ("Echoes_of_Time", a("a4"), a("a10"), 0, .7, 2), ("Ossuary_1_-_A_Beginning", a("a10") + 4, a("b1"), 0, .9, 1.5), ("Gathering_Darkness", a("b3"), a("b7") + 2, 0, .85, 2), ("Hiding_Your_Reality", a("b10"), a("STORM") + 1, 0, .9, 2),
                ("Apprehension", a("d4"), a("PULL") + 1, 0, 1.0, 2), ("Night_of_Chaos", a("JUMP"), a("d11") + 1, 0, .9, .6), ("Some_Amount_of_Evil", a("d12"), a("e4"), 0, .9, 2), ("Night_of_Chaos", a("e4"), a("BOLT") + .8, 20, 1.15, 1.5), ("Dreams_Become_Real", a("g1") + .5, a("g4") + 2.6, 0, .65, 2), ("Nowhere_Land", a("g6"), a("DARK") + .6, 0, 1.0, 2), ("Penumbra", a("r1"), R.TOTAL, 0, .6, 2)])
    d = duck(v); sf.write("/home/claude/esp/bed.wav", (B.x + m * d).astype(np.float32), SR); x = v * 1.0 + B.x + m * d
    q0 = int((a("BOLT") + 2.6) * SR); q1 = int(a("g1") * SR); x[q0:q1] *= np.linspace(1, .25, q1 - q0)
    x = np.tanh(x * .95) ; sf.write("/home/claude/esp/mix.wav", x, SR); subprocess.run("ffmpeg -loglevel error -y -i /home/claude/esp/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 /home/claude/esp/mixn.wav", shell=True, check=True); print("mix ok", len(E))
