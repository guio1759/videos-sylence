"""Som do Lobisomem: voz + efeitos CC0 + uivo/arranhado sintetizados + base sem música (grilos, vento, drone) + Kevin MacLeod só nas janelas de tensão."""
import json, subprocess, numpy as np, sys, os, soundfile as sf
sys.path.insert(0, "/home/claude/lobi"); import base as R
SR = 44100; SEG = R.SEG; wt = R.wt; N = int(R.TOTAL * SR)
def rd(p):
    x = subprocess.run(f"ffmpeg -loglevel error -i '{p}' -f f32le -ac 1 -ar {SR} -", shell=True, capture_output=True).stdout; return np.frombuffer(x, np.float32).copy()
DIRS = ["/home/claude/vs/assets/sfx/", "/home/claude/vs/contos/2026-12/sfx/"]; CACHE = {}
def howl_syn(dur=3.2, f0=380, seed=0):
    t = np.arange(int(dur * SR)) / SR; u = t / dur; rng = np.random.default_rng(seed)
    f = f0 * (1 + .55 * np.sin(np.pi * np.clip(u * 1.25, 0, 1)) ** 1.5 - .15 * u) * (1 + .012 * np.sin(2 * np.pi * 5.5 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sin(ph) + .35 * np.sin(2 * ph) + .15 * np.sin(3 * ph)
    x += rng.normal(0, .08, len(t)); env = np.minimum(1, t / .35) * np.minimum(1, (dur - t) / 1.0) ** 1.2; x = (x * env).astype(np.float32)
    out = x.copy()
    for dly, g in ((.11, .45), (.23, .3), (.41, .2), (.67, .12)): k = int(dly * SR); out[k:] += x[:-k] * g
    return out / np.abs(out).max() * .8
def growl_syn(dur=2.0, seed=1):
    t = np.arange(int(dur * SR)) / SR; rng = np.random.default_rng(seed); x = rng.normal(0, 1, len(t)).astype(np.float32)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); X[(fr < 60) | (fr > 600)] = 0; x = np.fft.irfft(X, len(x)).astype(np.float32)
    x *= (.5 + .5 * np.abs(np.sin(2 * np.pi * 23 * t))) * np.minimum(1, t / .2) * np.minimum(1, (dur - t) / .4); return x / np.abs(x).max() * .8
def S(n):
    if n not in CACHE:
        if n == "uivo": CACHE[n] = howl_syn()
        elif n == "uivo_longe": CACHE[n] = howl_syn(3.6, 330, 3) * .5
        elif n == "rosnado": CACHE[n] = growl_syn()
        else:
            for d in DIRS:
                if os.path.exists(d + n + ".wav"): CACHE[n] = rd(d + n + ".wav"); break
            else: raise SystemExit(n)
    return CACHE[n]
v = rd("/home/claude/lobi/narr.wav"); v = np.pad(v, (0, max(0, N - len(v))))[:N]; fx = np.zeros(N, np.float32)
def add(n, t, g, maxdur=None):
    s = S(n) * g
    if maxdur: s = s[:int(maxdur * SR)].copy(); f = min(len(s), int(.3 * SR)); s[-f:] *= np.linspace(1, 0, f)
    k = int(max(0, t) * SR); e = min(N, k + len(s)); fx[k:e] += s[:e - k]
a = lambda k: SEG[k][0]; b = lambda k: SEG[k][1]
def loop(n, t0, t1, g):
    s = S(n); L = int((t1 - t0) * SR); x = np.tile(s, L // len(s) + 1)[:L] * g; f = min(L // 3, int(1.0 * SR)); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); k = int(t0 * SR); fx[k:k + L] += x[:N - k]
def drone(t0, t1, g, f0=55):
    L = int((t1 - t0) * SR); tt = np.arange(L) / SR; x = (np.sin(2 * np.pi * f0 * tt) + .5 * np.sin(2 * np.pi * f0 * 1.5 * tt + .3) + .3 * np.sin(2 * np.pi * f0 * .5 * tt)) * (0.7 + 0.3 * np.sin(2 * np.pi * .13 * tt))
    x = (x / 1.8 * g).astype(np.float32); f = min(L // 3, int(2 * SR)); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); k = int(t0 * SR); fx[k:k + L] += x[:N - k]
def scrape(t0, dur, g, lo=900, hi=4000, rate=3):
    L = int(dur * SR); rng = np.random.default_rng(int(t0 * 10)); x = rng.normal(0, 1, L).astype(np.float32)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(L, 1 / SR); X[(fr < lo) | (fr > hi)] = 0; x = np.fft.irfft(X, L).astype(np.float32)
    tt = np.arange(L) / SR; x *= (0.2 + 0.8 * np.abs(np.sin(np.pi * rate * tt)) ** 3); x = x / np.abs(x).max() * g; f = int(.1 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    k = int(t0 * SR); fx[k:k + L] += x[:N - k]
E = []
# cold open
scrape(wt("c1", "alguma", 2.5), 4.0, .22); scrape(a("c2"), 4.5, .25); scrape(a("c3"), 2.0, .15)
E += [("coracao", a("c2"), .35, 6), ("stinger_3", wt("c4", "pes", 6), .4), ("whoosh_grave", wt("c4", "mas", 3.2) - .2, .35), ("rosnado", a("c5") + .3, .5), ("stinger", wt("c5", "patas", 1.6), .6),
      ("uivo", a("c6") + .2, .45), ("whoosh_boom", a("TITLE") - .3, .5), ("tambor_impacto", a("TITLE") + .1, .7), ("rosnado", a("TITLE") + 1.0, .5), ("stinger_3", a("TITLE") + 1.2, .5)]
for k in ("CH1", "CH2", "CH3", "CH4", "REAL"): E += [("tambor_impacto", a(k) + .05, .55), ("whoosh_grave", a(k) - .3, .35)]
E += [("galo", a("a1") + .5, .25, 2.5), ("stinger", wt("a3c", "bicho", 1.5), .35), ("ding", wt("a6", "setimo", 1), .3), ("pop_1", a("a6") + 1.5, .3), ("stinger_3", wt("a6", "meio", 5), .45),
      ("uivo_longe", wt("a7", "vira", 6), .6), ("stinger", wt("a7", "vira", 6), .5), ("ding", wt("a9", "cacula", 3), .35), ("stinger_3", wt("a10", "nem", 5), .45),
      ("rosnado", wt("a11", "machucar", 3), .3), ("stinger", wt("a11", "ferida", 6), .4),
      ("cachorro", a("b1"), .5, 3.5), ("uivo_longe", a("b1") + 1.0, .5), ("whoosh_3", a("b2") - .1, .3), ("stinger_3", wt("b2", "pegadas", 6), .5), ("stinger", wt("b4", "braco", 2.5), .4),
      ("passos", wt("d1", "toda", 5), .3, 3.0), ("stinger", wt("d3", "virou", 1), .4), ("stinger_3", wt("d5", "dois", 3), .6), ("rosnado", a("EYES"), .55), ("whoosh_boom", a("EYES") - .2, .5),
      ("stinger", wt("d8", "cheirou", 3), .4), ("respiracao", wt("d8", "cheirou", 3), .4, 1.5),
      ("uivo_longe", a("MOON") + .2, .5), ("whoosh_grave", wt("e2", "trancou", 5) - .2, .35), ("tecla", wt("e2", "fora", 6), .8), ("stinger_3", wt("e3", "nem", 6), .45), ("stinger", wt("e4", "mesma", 2), .45),
      ("relogio", a("e5"), .4, 3.5), ("uivo_longe", wt("e6", "uivo", 2), .6), ("uivo", wt("e6", "duas", 4) + 2.0, .55), ("uivo", a("HOWL") + .1, .8), ("relogio", a("e7"), .35, 2),
      ("rangido", wt("e7", "varanda", 3), .5, 2.0), ("passos", wt("e7", "madeira", 4), .45, 2.0), ("respiracao", a("SCRATCH"), .5, 3), ("coracao_rapido", a("e9"), .45, 8),
      ("stinger_3", wt("e10", "voz", 2), .5), ("stinger", wt("e10b", "olho", 6), .6), ("whoosh_boom", a("KEYHOLE") - .2, .6), ("tambor_impacto", a("KEYHOLE"), .6),
      ("rosnado", a("e11") + 2.5, .7)]
scrape(wt("e7", "arranhar", 6), 3.2, .3); scrape(a("SCRATCH"), 3.0, .35); scrape(a("e8"), 6.5, .18)
for j in range(3): E.append(("porta_chute", a("BANG") + j * .8, .7))
for j, w in enumerate(("uma", "duas", "tres")): E.append(("porta_chute", wt("f1", w, 1.5 + j * .5), .6))
E += [("passos", a("f2"), .45, 5), ("rosnado", a("f3") + 1, .35), ("rangido", wt("f3", "entrou", 4), .4, 1.5), ("coracao_rapido", a("HAND"), .5, 4), ("swish_1", wt("f4", "desceu", 6), .7),
      ("riser", a("JUMP") - 1.0, .4), ("uivo", a("JUMP") + .1, 1.0), ("grito", a("JUMP") + .15, .8), ("tambor_impacto", a("JUMP") + .15, .9), ("stinger_3", a("JUMP") + .15, .8),
      ("galo", a("DAWN") + .3, .5, 3), ("rangido", a("g1"), .4, 1.5), ("stinger", wt("g2", "arranhao", 4), .4), ("ding", wt("g4", "quem", 7), .35),
      ("pop_1", wt("g5", "palma", 2), .5), ("pop_1", wt("g5", "palma", 2) + .25, .5), ("stinger_3", wt("g5", "enfaixada", 6), .55), ("stinger", wt("g7", "tufo", 3), .55),
      ("whoosh_grave", a("g8") + 1, .4), ("rosnado", a("SMILE") + .4, .6), ("stinger_3", a("SMILE") + .5, .7), ("uivo_longe", wt("g9", "noite", 6), .5),
      ("ding", a("h1") + .3, .25), ("tambor_impacto", a("END") + .1, .5), ("rosnado", a("END") + 1, .3)]
cuts = [a(k) for k, sp, t0, t1 in R.SEGS if sp != "S"]
ev_t = sorted(e[1] for e in E)
for i, ct in enumerate(cuts):
    if any(abs(ct - x) < .3 for x in ev_t): continue
    E.append((("whoosh_1", "whoosh_2", "whoosh_3")[i % 3], ct - .08, .22))
for i, ct in enumerate((54.57, 99.10, 148.03, 264.97, 270.57, 374.13, 395.80, 409.37, 430.00, 440.60)): E.append((("whoosh_1", "whoosh_2", "whoosh_3")[i % 3], ct - .08, .3))
for e in E: add(*e)
loop("noite_grilos", a("c1"), a("TITLE"), .05); loop("vento", a("c1"), a("TITLE"), .05); loop("noite_grilos", a("a3b"), a("a4"), .05); loop("noite_grilos", a("b1"), a("b2"), .05)
loop("noite_grilos", a("d1") + 4, a("d6"), .05); loop("vento", a("e1"), a("e5"), .06); loop("vento", a("e5"), a("DAWN"), .07); loop("noite_grilos", a("g9") + 4, a("REAL"), .04)
drone(a("c1"), a("TITLE"), .04); drone(a("a7"), a("a11") + 4, .03); drone(a("d2"), a("CH3"), .035, 49); drone(a("e5"), a("DAWN"), .045, 46); drone(a("g5"), a("REAL"), .04, 52)
mus = np.zeros(N, np.float32); MC = {}
def win(name, t0, t1, off, g, fade=2.0):
    if name not in MC: MC[name] = rd(f"/home/claude/ep1/music/{name}.mp3")
    m = MC[name]; i0, i1 = int(t0 * SR), min(N, int(t1 * SR)); seg = np.resize(m[int(off * SR):], i1 - i0).copy(); seg = seg / (np.sqrt((seg ** 2).mean()) + 1e-9) * 0.06 * g
    f = min(len(seg) // 3, int(fade * SR)); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f); mus[i0:i1] += seg
win("Crypto", 0, a("TITLE") + 2, 5, 1.0); win("Deep_Haze", a("a7"), a("b2"), 0, .9); win("Penumbra", a("d2"), a("d8") + 3, 10, 1.0)
win("Ether_Vox", a("e5"), a("e10b"), 0, .9); win("Long_Note_Three", a("e10b"), a("JUMP") + .2, 0, 1.1, 1.0); win("Long_Note_Four", a("g5"), b("g9") + 1, 0, 1.0)
win("Private_Reflection", a("h1"), R.TOTAL, 0, .7)
env = np.sqrt(np.convolve(v ** 2, np.ones(4410) / 4410, "same")); duck = np.convolve(np.where(env > 0.02, 0.5, 1.0).astype(np.float32), np.ones(8820) / 8820, "same")
sf.write("/home/claude/lobi/bed.wav", (fx + mus * duck).astype(np.float32), SR)
mix = v + fx + mus * duck
j0, j1 = int((a("JUMP") + 2.3) * SR), int(b("JUMP") * SR); mix[j0:j1] *= 0.05
mix /= max(1.0, np.abs(mix).max() / 0.98); sf.write("/home/claude/lobi/mix.wav", mix, SR)
subprocess.run("ffmpeg -loglevel error -y -i /home/claude/lobi/mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 /home/claude/lobi/mixn.wav", shell=True, check=True); print("mix ok")
