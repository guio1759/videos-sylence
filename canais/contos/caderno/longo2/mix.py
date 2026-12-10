"""Som da Página 2: voz + efeitos CC0 + base sem música (grilos, vento, drone) + Kevin MacLeod só nas janelas de tensão."""
import json, subprocess, numpy as np, sys, os, soundfile as sf
sys.path.insert(0, "/home/claude/longo2"); import base as R
SR = 44100; SEG = R.SEG; wt = R.wt; N = int(R.TOTAL * SR)
def rd(p):
    x = subprocess.run(f"ffmpeg -loglevel error -i '{p}' -f f32le -ac 1 -ar {SR} -", shell=True, capture_output=True).stdout; return np.frombuffer(x, np.float32).copy()
DIRS = ["/home/claude/vs/assets/sfx/", "/home/claude/vs/contos/2026-12/sfx/"]; CACHE = {}
def S(n):
    if n not in CACHE:
        for d in DIRS:
            if os.path.exists(d + n + ".wav"): CACHE[n] = rd(d + n + ".wav"); break
        else: raise SystemExit(n)
    return CACHE[n]
v = rd("/home/claude/longo2/narr.wav"); v = np.pad(v, (0, max(0, N - len(v))))[:N]; fx = np.zeros(N, np.float32)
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
def scrape(t0, dur, g):   # madeira arrastando (ruído filtrado com tremor)
    L = int(dur * SR); rng = np.random.default_rng(int(t0 * 10)); x = rng.normal(0, 1, L).astype(np.float32)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(L, 1 / SR); X[(fr < 120) | (fr > 1400)] = 0; x = np.fft.irfft(X, L).astype(np.float32)
    tt = np.arange(L) / SR; x *= (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7 * tt))); x = x / np.abs(x).max() * g; f = int(.2 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    k = int(t0 * SR); fx[k:k + L] += x[:N - k]
def leaves(t0, dur, g):
    for j in range(3): scrape(t0 + j * dur / 3, dur / 3 * .8, g)
E = []
E += [("relogio", a("c1"), .3, 2.0), ("coracao", a("c2"), .4, 4), ("whoosh_grave", a("c3") - .3, .4), ("sussurros", a("c3") + .2, .15), ("vibra", wt("c4", "celular", 2.5), .55, 2.0),
      ("pop_1", a("c5") - .1, .4), ("stinger_3", wt("c6", "quem", 1), .45), ("whoosh_boom", wt("c6", "pra", 4) - .5, .5),
      ("tambor_impacto", a("TITLE") + .1, .6), ("stinger", a("TITLE") + 2.2, .4), ("digitando", a("TITLE") + .3, .25)]
for k in ("CH1", "CH2", "CH3", "CH4", "CH5", "REAL"): E += [("tambor_impacto", a(k) + .05, .55), ("whoosh_grave", a(k) - .3, .35)]
scrape(a("c1") + 1.6, 3.0, .25); scrape(a("c2") + .6, b("c2") - a("c2") - 1.2, .3); scrape(wt("g3", "virando", 6.5), 3.0, .32); scrape(wt("a9", "arrastou", 4.5), 1.3, .3); scrape(wt("a9", "virou", 6.5), 1.6, .25)
leaves(a("b1") + 3, 2.5, .12); leaves(a("b2"), 4.0, .18)
E += [("pop_1", wt("a1", "desvirava", 5) + 1.0, .4), ("cachorro", wt("a1", "caramelo", 9) + .3, .2, 1.2), ("ding", a("a2") + .5, .2), ("digitando", a("a4") + 4.5, .25), ("rangido", a("a4") + 3, .3, 1.5),
      ("digitando", a("a5"), .3), ("stinger_3", wt("a5", "defunto", 4), .4), ("swish_1", wt("a6", "reparou", 4) - .3, .4), ("buzzer", wt("a6", "jeito", 7), .25),
      ("whoosh_2", a("a9") + 4, .3), ("coracao", a("a11"), .5, 3.2), ("relogio", a("b1"), .3, 3), ("stinger", wt("b3", "chorou", 3), .35), ("cachorro", wt("b3", "chorou", 3), .12, 1.0),
      ("whoosh_3", a("b4") - .2, .35), ("stinger_3", a("b6"), .4), ("vibra", wt("d1", "apitou", 3.5), .5, 1.2), ("ding", wt("d1", "grupo", 5), .35), ("stinger_3", wt("d2", "morreu", 5), .5), ("whoosh_grave", wt("d2", "sua", 4.2) - .3, .4),
      ("pop_1", a("d3"), .4), ("sussurros", a("d3") + 1, .12), ("pop_1", a("d4") - .1, .4), ("vibra", a("d4") + .3, .3, 2.0), ("coracao", a("d7"), .35, 5), ("stinger", wt("d7", "virada", 5), .4),
      ("pop_1", wt("d10", "voce", 3.5), .4), ("ding", wt("d10", "santa", 5), .3), ("buzzer", wt("d10", "vinte", 6.5), .2), ("pop_1", wt("d11", "selfie", 2.5), .35),
      ("ding", a("GAME1"), .3), ("ding", wt("e1", "brincos", .3), .3), ("buzzer", wt("e1", "janela", 4.5), .3), ("stinger_3", wt("e1", "pele", 8), .55), ("whoosh_grave", a("e2") - .3, .5), ("sussurros", a("e2"), .25),
      ("cachorro", a("e3") + .2, .55, 2.5), ("stinger", wt("e3", "marcas", 5), .4),
      ("rangido", wt("f1", "fechou", 6), .4, 1.5), ("stinger_3", wt("f2", "lazaro", 2.5), .5), ("whoosh_boom", wt("f2", "lazaro", 2.5) - .5, .4), ("vento", wt("f2", "lazaro", 2.5), .2, 3.5),
      ("whoosh_grave", wt("f3", "enterraram", 3) - .3, .35), ("whoosh_grave", wt("f5", "puxa", 4.5) - .3, .4), ("stinger", wt("f5", "caixao", 9), .35), ("coracao", a("f6"), .4, 2.5), ("stinger_3", wt("f7", "veio", 6), .45),
      ("digitando", a("f8") + 1, .25), ("digitando", wt("f8", "cama", 6), .25), ("digitando", wt("f8", "olha", 11), .25), ("stinger", wt("f8", "sombra", 14), .35),
      ("pop_1", wt("g1", "sal", 4), .35), ("relogio", a("g2"), .3, 4), ("tambor_impacto", a("g3"), .8), ("relogio", a("g3"), .5, 1.2), ("sussurros", a("g4") + .3, .15), ("stinger_3", wt("g5", "ela", 7), .55),
      ("whoosh_boom", a("g6") + .4, .5), ("rangido", wt("g6", "porta", 5.5), .5, 1.5), ("stinger", a("g7"), .4), ("ding", wt("g8", "qual", 9), .3),
      ("ding", wt("g9", "do", 1.2), .35), ("buzzer", wt("g9", "da", 3.4), .45), ("whoosh_grave", wt("g9", "da", 3.4), .6),
      ("riser", a("JUMP") - .9, .4), ("grito", a("JUMP") + .2, 1.0), ("tambor_impacto", a("JUMP") + .2, .9), ("stinger_3", a("JUMP") + .2, .9),
      ("porta_chute", a("g10") + .3, .6), ("coracao_rapido", a("g10"), .6), ("whoosh_boom", wt("g11", "jogou", 5) - .4, .7), ("tambor_impacto", wt("g11", "jogou", 5), .7),
      ("cachorro", wt("g13", "caramelo", 4), .7, 2.0), ("passos", wt("g13", "sua", 7), .6, 3), ("vento", a("g14"), .3, 7), ("whoosh_grave", b("g14") - 1, .4),
      ("galo", a("h1") - .5, .4, 3), ("cachorro", a("h3") + 1, .15, 1.0), ("vibra", wt("h4", "apitou", 6), .5, 1.2), ("ding", wt("h4", "grupo", 9), .35), ("pop_1", a("h5") + .2, .4),
      ("stinger_3", wt("h6", "enviada", .2), .5), ("stinger_3", wt("h6", "virada", 5), .7), ("tambor_impacto", b("h6") - .4, .9), ("digitando", a("r1") + .2, .25), ("digitando", wt("r1", "corpo", 9), .25),
      ("ding", a("h7") + .5, .25), ("tambor_impacto", a("END") + .1, .5)]
for g in ("GAME1", "GAME2"):
    for k in range(6): E.append(("tique", a(g) + k * 1.0, .7))
    E.append(("coracao_rapido", a(g) + .5, .5))
for j in range(3): E += [("bater_porta", a("d8") + .9 + j * .28, .8)]
ev_t = sorted(e[1] for e in E)
PK = {"whoosh_1": .07, "whoosh_2": .05, "whoosh_3": .079}
if os.path.exists("/home/claude/longo2/cuts.json"):
    for i, ct in enumerate(json.load(open("/home/claude/longo2/cuts.json"))):
        if any(abs(ct - x) < .25 for x in ev_t): continue
        w = ("whoosh_1", "whoosh_2", "whoosh_3")[i % 3]; E.append((w, ct - PK[w], .32))
for e in E: add(*e)
loop("noite_grilos", a("c1"), a("TITLE"), .06); loop("noite_grilos", a("a4"), a("a5"), .05); loop("noite_grilos", a("b1"), a("b4"), .06); loop("noite_grilos", a("d1"), a("e3") + 6, .05)
loop("noite_grilos", a("g1"), a("g6"), .05); loop("vento", a("f2"), a("f5"), .08); loop("vento", a("g14"), a("CH5"), .1); loop("noite_grilos", a("h4"), a("REAL"), .05)
drone(a("c1"), a("TITLE"), .035); drone(a("b1"), a("CH2"), .03); drone(a("d1"), a("CH3"), .03, 49); drone(a("f2"), a("f9"), .03, 52); drone(a("CH4"), a("CH5"), .04, 46); drone(a("h4"), a("REAL"), .035)
mus = np.zeros(N, np.float32); MC = {}
def win(name, t0, t1, off, g, fade=2.0):
    if name not in MC: MC[name] = rd(f"/home/claude/ep1/music/{name}.mp3")
    m = MC[name]; i0, i1 = int(t0 * SR), min(N, int(t1 * SR)); seg = np.resize(m[int(off * SR):], i1 - i0).copy(); seg = seg / (np.sqrt((seg ** 2).mean()) + 1e-9) * 0.06 * g
    f = min(len(seg) // 3, int(fade * SR)); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f); mus[i0:i1] += seg
win("Ghost_Story", 0, a("TITLE") + 1, 30, 1.0); win("Heartbreaking", a("CH1"), a("a4"), 0, 1.0); win("Dark_Fog", a("b1"), b("b6") + 1, 20, .9)
win("Darkest_Child", wt("d2", "uma", .2), b("d3") + 1, 20, .9); win("Ghost_Story", a("d8"), a("CH3"), 100, 1.0); win("Lightless_Dawn", a("f2"), a("f6"), 30, .9)
win("Ghost_Story", a("g3"), a("JUMP") + .3, 150, 1.2, 1.0); win("Darkest_Child", a("g10"), b("g14") + 1, 120, 1.2, .5)
win("Heartbreaking", a("CH5"), a("h4"), 40, 1.1); win("Darkest_Child", a("h4"), b("h6") + .5, 60, 1.0); win("Dark_Fog", a("h7"), R.TOTAL, 80, .9)
env = np.sqrt(np.convolve(v ** 2, np.ones(4410) / 4410, "same")); duck = np.convolve(np.where(env > 0.02, 0.5, 1.0).astype(np.float32), np.ones(8820) / 8820, "same")
sf.write("/home/claude/longo2/bed.wav", (fx + mus * duck).astype(np.float32), SR)
mix = v + fx + mus * duck
j0, j1 = int((a("JUMP") + 1.0) * SR), int(b("JUMP") * SR); mix[j0:j1] *= 0.03
mix /= max(1.0, np.abs(mix).max() / 0.98); sf.write("/home/claude/longo2/mix.wav", mix, SR)
subprocess.run("ffmpeg -loglevel error -y -i /home/claude/longo2/mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 /home/claude/longo2/mixn.wav", shell=True, check=True); print("mix ok")
