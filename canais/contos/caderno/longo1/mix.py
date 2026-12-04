import json, subprocess, numpy as np, sys, os, soundfile as sf
sys.path.insert(0, "/home/claude/longo1"); import film as R
SR = 44100; SEG = R.SEG; wt = R.wt; N = int(R.TOTAL * SR)
def rd(p):
    x = subprocess.run(f"ffmpeg -loglevel error -i '{p}' -f f32le -ac 1 -ar {SR} -", shell=True, capture_output=True).stdout; return np.frombuffer(x, np.float32).copy()
DIRS = ["/home/claude/videos-sylence/assets/sfx/", "/home/claude/videos-sylence/contos/2026-12/sfx/", "/home/claude/work/sfx/"]; CACHE = {}
def S(n):
    if n not in CACHE:
        for d in DIRS:
            if os.path.exists(d + n + ".wav"): CACHE[n] = rd(d + n + ".wav"); break
        else: raise SystemExit(n)
    return CACHE[n]
v = rd("narr.wav"); v = np.pad(v, (0, max(0, N - len(v))))[:N]; fx = np.zeros(N, np.float32)
def add(n, t, g, maxdur=None):
    s = S(n) * g
    if maxdur: s = s[:int(maxdur * SR)].copy(); f = min(len(s), int(.3 * SR)); s[-f:] *= np.linspace(1, 0, f)
    k = int(max(0, t) * SR); e = min(N, k + len(s)); fx[k:e] += s[:e - k]
a = lambda k: SEG[k][0]; b = lambda k: SEG[k][1]
def loop(n, t0, t1, g):
    s = S(n); L = int((t1 - t0) * SR); x = np.tile(s, L // len(s) + 1)[:L] * g; f = min(L // 3, int(1.0 * SR)); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); k = int(t0 * SR); fx[k:k + L] += x[:N - k]
def noise(t0, t1, g, lo=400, hi=6000):   # chuva
    L = int((t1 - t0) * SR); rng = np.random.default_rng(int(t0)); x = rng.normal(0, 1, L).astype(np.float32)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(L, 1 / SR); X[(fr < lo) | (fr > hi)] = 0; x = np.fft.irfft(X, L).astype(np.float32); x = x / np.abs(x).max() * g
    f = min(L // 3, int(1.5 * SR)); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); k = int(t0 * SR); fx[k:k + L] += x[:N - k]
E = []
for k in ("c1", "g4"):
    off = 1.7 if k == "c1" else 0
    for j in range(3): E.append(("bater_porta" if j == 0 else "porta_chute", a(k) + off + j * .3, .9 if j == 0 else .5))
E += [("relogio", a("c1"), .3, 1.6), ("sussurros", a("c2") + .2, .15), ("whoosh_grave", a("c3") - .3, .4), ("stinger_3", wt("c5", "so", 5), .45), ("whoosh_boom", wt("c5", "pra", 7.5) - .5, .5),
      ("tambor_impacto", a("TITLE") + .1, .6), ("stinger", a("TITLE") + 2.2, .4), ("digitando", a("TITLE") + .3, .25)]
for k in ("CH1", "CH2", "CH3", "CH4", "CH5"): E += [("tambor_impacto", a(k) + .05, .55), ("whoosh_grave", a(k) - .3, .35)]
E += [("cachorro", wt("a2", "caramelo", 3) - .2, .2, 1.5), ("rangido", a("a4") + 1, .3, 2), ("swish_1", wt("a4", "espelhos", 6.5) - .5, .4), ("rangido", wt("a5", "gaveta", .5), .35, 1.5), ("whoosh_2", wt("a5", "capa", 3.5) - .3, .35),
      ("digitando", a("a6") + .2, .3), ("stinger_3", b("a6") - .4, .4), ("digitando", wt("a7", "nao", 2), .2), ("swish_1", wt("a7", "primeira", 9) - .3, .4), ("digitando", a("a8") + .1, .3), ("tambor_impacto", wt("a8", "some", 2.5), .4),
      ("whoosh_3", wt("a9", "mas", 3.5) - .2, .35), ("stinger", wt("a9", "palida", 6), .3), ("coracao", a("a11"), .5, 3.2),
      ("whoosh_2", wt("b1", "virou", 3.2) - .3, .35), ("pop_1", wt("b1", "virou", 3.2) + .3, .5), ("galo", wt("b2", "ate", 1.6), .35, 2.5), ("stinger_3", wt("b3", "tambem", 3) - .4, .45),
      ("ding", a("b4"), .2), ("sussurros", a("b6") + 1.5, .2), ("stinger", wt("b6", "sem", 4), .35),
      ("cachorro", wt("d2", "rosnando", 5) - .5, .45, 2.5), ("relogio", wt("d3", "toda", 3), .3, 3), ("whoosh_grave", a("d5") - .3, .4), ("stinger_3", wt("d8", "dois", 3), .45), ("coracao", wt("d8", "dois", 3), .5, 4),
      ("pop_1", a("d9") - .1, .5), ("ding", wt("d9", "ponto", 3), .3), ("buzzer", wt("d9", "quarenta", 5.5), .2), ("vibra", a("d10"), .5, 2.5), ("pop_1", a("d11") - .1, .4),
      ("stinger_3", wt("d12", "voce", 2.5), .5), ("sussurros", a("d12") + 2.5, .25),
      ("swish_1", a("e1") + .2, .4), ("ding", a("GAME1"), .3), ("buzzer", wt("e2", "pinta", 3), .3), ("stinger_3", wt("e2", "aquilo", 6), .6), ("whoosh_grave", wt("e2", "aquilo", 6) - .3, .5),
      ("digitando", wt("f1", "nome", 3.5), .3), ("rangido", wt("f2", "fechou", 4), .4, 1.5), ("pop_1", wt("f2", "acendeu", 6), .4), ("stinger", wt("f3", "cuca", 3.5), .4), ("whoosh_grave", wt("f3", "toma", 9), .4),
      ("tique", wt("f4", "antes", 3), .5), ("pop_1", wt("f4", "desvira", 5) + .3, .5), ("stinger_3", wt("f4", "nem", 11), .4), ("sussurros", a("f5"), .2),
      ("whoosh_boom", a("g1") + .3, .6), ("tambor_impacto", a("g1") + .6, .5), ("whoosh_boom", wt("g1", "luz", 4.5) + .5, .7), ("tambor_impacto", wt("g1", "luz", 4.5) + .7, .7),
      ("stinger_3", wt("g2", "faltava", 6.5), .5), ("whoosh_boom", a("g2b") + 3.5, .5), ("stinger", wt("g2b", "vazia", 4), .35),
      ("tambor_impacto", a("g3"), .8), ("relogio", a("g3"), .5, 1.2), ("sussurros", a("g5") + .3, .15), ("riser", a("g6") - 1.0, .3),
      ("swish_1", wt("g7", "pegou", 2.3), .5), ("ding", wt("g7", "qual", 5.5), .3), ("ding", wt("g8", "pinta", .6) + .6, .3), ("buzzer", wt("g8", "porta", 2.5), .4), ("whoosh_grave", wt("g8", "porta", 2.5), .6),
      ("riser", a("JUMP") - .9, .4), ("grito", a("JUMP") + .2, 1.0), ("tambor_impacto", a("JUMP") + .2, .9), ("stinger_3", a("JUMP") + .2, .9),
      ("passos", a("g9"), .7, 4), ("coracao_rapido", a("g9"), .6), ("porta_chute", a("g9") + 1.5, .7), ("porta_chute", a("g9") + 2.6, .7), ("pop_1", wt("g9", "desvirou", 7), .7), ("whoosh_boom", wt("g9", "desvirou", 7), .7),
      ("galo", a("h1") - .5, .4, 3), ("cachorro", a("h3") + 3.2, .3, 1.2), ("swish_1", wt("h4", "dobrada", 3.5) + 1.3, .4), ("digitando", a("h5") + .1, .3), ("stinger_3", wt("h5", "fingir", 7), .5),
      ("rangido", a("h6") + 2.5, .35, 2), ("sussurros", a("h7") + .3, .2), ("whoosh_grave", wt("h8", "chinelo", 2.6) - .4, .5), ("tambor_impacto", wt("h8", "chinelo", 2.6) + 1.9, .9), ("stinger_3", wt("h8", "chinelo", 2.6) + 1.9, .8),
      ("ding", a("h9") + .5, .25), ("tambor_impacto", a("END") + .1, .5)]
for k in range(8): E += [("porta_chute", a("g6") + k * .42, 1.0), ("tambor_impacto", a("g6") + k * .42, .4)]
for g in ("GAME1", "GAME2"):
    for k in range(6): E.append(("tique", a(g) + k * 1.0, .7))
    E.append(("coracao_rapido", a(g) + .5, .5))
for i, t in enumerate((wt("g2", "quarto", 3), wt("g2", "banheiro", 4.2), wt("g2", "sala", 5.2))): E += [("pop_1", t - .2, .6), ("whoosh_1", t - .5, .3)]
for e in E: add(*e)
noise(a("a1") - .5, a("a2"), .05); noise(a("f6"), a("CH4"), .06); noise(a("g1"), wt("g9", "desvirou", 7) + .3, .09)
loop("noite_grilos", a("c1"), a("c5") + 6, .06); loop("noite_grilos", a("b1"), a("b2") + 1.5, .07); loop("noite_grilos", wt("d3", "toda", 3), a("d6"), .07); loop("noite_grilos", a("d12"), a("e3") + 2, .05)
loop("noite_grilos", a("f1"), a("f6"), .05); loop("noite_grilos", a("h6"), a("h9"), .06); loop("vento", a("d1"), a("d3"), .12)
mus = np.zeros(N, np.float32); MC = {}
def win(name, t0, t1, off, g, fade=2.0):
    p = f"/home/claude/ep1/music/{name}.mp3" if os.path.exists(f"/home/claude/ep1/music/{name}.mp3") else f"/tmp/{name}.mp3"
    if name not in MC: MC[name] = rd(p)
    m = MC[name]; i0, i1 = int(t0 * SR), min(N, int(t1 * SR)); seg = np.resize(m[int(off * SR):], i1 - i0).copy(); seg = seg / (np.sqrt((seg ** 2).mean()) + 1e-9) * 0.06 * g
    f = min(len(seg) // 3, int(fade * SR)); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f); mus[i0:i1] += seg
win("Ghost_Story", 0, a("TITLE") + 1, 30, 1.0); win("Heartbreaking", a("CH1"), a("a4") + 1, 0, 1.1); win("Dark_Fog", a("a4"), b("a11") + 1, 20, .9)
win("Lightless_Dawn", a("b1"), b("b6") + 1, 30, .9); win("Darkest_Child", a("CH2"), a("e1") + 1, 20, .9); win("Ghost_Story", a("e1"), a("CH3"), 100, 1.0)
win("Dark_Fog", a("CH3"), a("CH4"), 80, .9); win("Ghost_Story", a("CH4"), a("JUMP") + .3, 150, 1.2, 1.0); win("Darkest_Child", a("g9"), wt("g9", "desvirou", 7) + .4, 120, 1.3, .5)
win("Heartbreaking", a("CH5"), a("h4") + 1, 40, 1.2); win("Darkest_Child", a("h4"), R.TOTAL, 60, 1.0)
env = np.sqrt(np.convolve(v ** 2, np.ones(4410) / 4410, "same")); duck = np.convolve(np.where(env > 0.02, 0.5, 1.0).astype(np.float32), np.ones(8820) / 8820, "same")
mix = v + fx + mus * duck
j0, j1 = int((a("JUMP") + 1.0) * SR), int(b("JUMP") * SR); mix[j0:j1] *= 0.03
mix /= max(1.0, np.abs(mix).max() / 0.98); sf.write("mix.wav", mix, SR)
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 mixn.wav", shell=True, check=True); print("mix ok")
