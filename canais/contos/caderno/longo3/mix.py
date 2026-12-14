"""Som da Página 2: voz + efeitos CC0 + base sem música (grilos, vento, drone) + Kevin MacLeod só nas janelas de tensão."""
import json, subprocess, numpy as np, sys, os, soundfile as sf
sys.path.insert(0, "/home/claude/longo3"); import base as R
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
v = rd("/home/claude/longo3/narr.wav"); v = np.pad(v, (0, max(0, N - len(v))))[:N]; fx = np.zeros(N, np.float32)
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
E += [("relogio", a("c1"), .25, 2.0), ("coracao", a("c2"), .4, 4), ("whoosh_grave", a("c3") - .3, .4), ("sussurros", a("c3") + .2, .12), ("vibra", wt("c4", "celular", 2.5), .55, 2.0),
      ("pop_1", a("c5") - .1, .4), ("stinger_3", wt("c6", "quem", 1), .45), ("whoosh_boom", wt("c6", "pra", 4) - .5, .5),
      ("tambor_impacto", a("TITLE") + .1, .6), ("stinger", a("TITLE") + 2.2, .4)]
for k in ("CH1", "CH2", "CH3", "CH4", "CH5", "REAL"): E += [("tambor_impacto", a(k) + .05, .55), ("whoosh_grave", a(k) - .3, .35)]
def knock(t, g=.55): E.append(("bater_porta", t, g, .5))
for t in (wt("c1", "toc", 2) + .05, wt("c1", "toc", 2) + 1.3): knock(t, .7)
b5 = wt("b5", "toc", .2) + .05
for t in (b5, b5 + .75, b5 + 1.2, a("b5") + 4.5, a("b5") + 5.3): knock(t, .6)
for t in (wt("g1", "toc", 1.5) + .05, wt("g1", "toc", 1.5) + 1.3): knock(t, .7)
tp = wt("e4", "pedras", 3)
for k in range(8): knock(tp + .1 + k * .7, .5)
scrape(wt("g1", "madeira", 7), 2.0, .3); scrape(a("g2") + .2, 1.6, .25)
E += [("whoosh_2", wt("a1", "foto", 1), .3), ("stinger_3", wt("a2", "vazia", 4.5), .45), ("stinger", wt("a3", "mentia", 8), .45),
      ("tecla", wt("a4", "crec", 7.5), .9), ("pop_1", wt("a4", "crec", 7.5) + .35, .5), ("ding", wt("a5", "canino", 2.5), .3),
      ("rangido", a("a8") + 2.5, .3, 1.5), ("digitando", a("a9"), .3), ("stinger_3", wt("a9", "gente", 9), .4), ("digitando", a("a10"), .25),
      ("swish_1", wt("b1", "jogou", 5.5), .5), ("pop_1", a("b2") + .6, .3), ("pop_1", a("b2") + 1.2, .25), ("stinger", wt("b2", "riu", 6), .45), ("sussurros", a("b3"), .15),
      ("relogio", a("b4") + 3, .3, 2.5), ("cachorro", a("b6"), .7, 4.0), ("whoosh_3", a("b7") - .2, .35),
      ("pop_1", wt("b7", "pedrinha", 3.5), .4), ("pop_1", wt("b7", "osso", 5), .4), ("stinger_3", wt("b7", "seu", 7.5), .5), ("galo", a("b7") - .3, .3, 2.5),
      ("stinger", wt("b9", "devolvido", 3), .35),
      ("vibra", wt("d1", "apitou", 3.5), .5, 1.2), ("ding", wt("d1", "grupo", 5), .35), ("stinger_3", wt("d2", "celular", 3), .5), ("camera_click", wt("d2", "foto", 6), .5),
      ("stinger", wt("d3", "tirada", 5), .45), ("pop_1", a("d4") + .3, .4), ("pop_1", a("d5"), .4), ("whoosh_grave", a("d6") - .2, .35), ("pop_1", a("d7") - .1, .4), ("vibra", a("d7") + .3, .3, 2.0),
      ("ding", wt("d7", "video", 4.5), .3), ("ding", a("GAME1"), .3), ("ding", wt("e1", "celular", 1.5), .3), ("buzzer", wt("e1", "janela", 3), .35), ("stinger_3", wt("e1", "nunca", 4), .55),
      ("whoosh_grave", a("e2") + 1, .4), ("stinger", wt("e2", "risada", 3.5), .4), ("sussurros", a("e3"), .25), ("whoosh_boom", a("e4") - .2, .4),
      ("rangido", a("f1") + 2, .3, 1.5), ("stinger_3", wt("f2", "romaozinho", 1.8), .5), ("whoosh_boom", wt("f2", "romaozinho", 1.8) - .5, .4), ("vento", wt("f2", "romaozinho", 1.8), .2, 3.5),
      ("whoosh_grave", wt("f3", "roca", 3.5) - .3, .35), ("stinger", wt("f3", "entregou", 9), .4), ("stinger_3", wt("f4", "mentiu", 2.5), .5), ("coracao", a("f5"), .35, 4), ("stinger_3", wt("f5", "naquela", 3.5) + 1.8, .5),
      ("digitando", wt("f6", "voce", 3), .25), ("vento", a("f7"), .25, 5), ("stinger", wt("f8", "lugar", 9), .4), ("whoosh_grave", wt("f8", "voce", 13) - .3, .4),
      ("digitando", wt("f9", "voz", 3), .25), ("digitando", wt("f9", "aguenta", 6), .25), ("digitando", wt("f9", "romao", 11), .25), ("stinger", b("f9") - .5, .35),
      ("tambor_impacto", a("g1"), .8), ("relogio", a("g1"), .5, 1.2), ("stinger_3", a("g3"), .45), ("stinger", a("g4"), .45), ("ding", wt("g5", "qual", 8), .3),
      ("ding", a("GAME2") , .3), ("ding", wt("g6", "pinta", .3), .35), ("buzzer", wt("g6", "do", 5.5), .45), ("whoosh_grave", wt("g6", "do", 5.5), .6),
      ("riser", a("JUMP") - .9, .4), ("grito", a("JUMP") + .2, 1.0), ("tambor_impacto", a("JUMP") + .2, .9), ("stinger_3", a("JUMP") + .2, .9),
      ("porta_chute", a("g7") + .65, .6), ("coracao_rapido", a("g8"), .6, 6), ("whoosh_grave", wt("g8", "apagou", 1.2), .5), ("stinger_3", a("g9"), .45),
      ("stinger", wt("g10", "corredor", 4), .5), ("ding", a("GAME3"), .3), ("ding", wt("g13", "dente", .3), .35), ("buzzer", wt("g13", "esquerda", 4.5), .45),
      ("cachorro", wt("g13", "caramelo", 7.5), .5, 2.0), ("coracao", a("g14"), .45, 4), ("whoosh_grave", a("g15") - .2, .4), ("stinger", b("g15"), .4),
      ("whoosh_grave", a("g16") + 2, .4), ("passos", wt("g18", "saiu", 2.5), .5, 3), ("vento", wt("g18", "estrada", 4), .3, 5),
      ("galo", a("h1") - .5, .4, 3), ("ding", wt("h1", "cem", 6), .3), ("stinger_3", wt("h5", "sumido", 1.5), .45), ("stinger_3", wt("h5", "leite", 6), .6),
      ("stinger_3", wt("h6", "jura", 2), .5), ("tambor_impacto", b("h6") - .4, .9), ("digitando", a("r1") + .2, .25), ("digitando", wt("r1", "romaozinho", 9), .25),
      ("ding", a("h7") + .5, .25), ("tambor_impacto", a("END") + .1, .5)]
for g in ("GAME1", "GAME2", "GAME3"):
    for k in range(6): E.append(("tique", a(g) + k * 1.0, .7))
    E.append(("coracao_rapido", a(g) + .5, .5))
for j in range(3): E += [("bater_porta", wt("d9", "bateram", 2) + j * .28, .8)]
for k in ("c4", "a2", "a4", "a8", "b1", "b4", "b7", "d1", "d7", "d9", "f1", "f7", "g2", "g10", "h1", "h4"): E.append((("whoosh_1", "whoosh_2", "whoosh_3")[hash(k) % 3], a(k) - .08, .28))
ev_t = sorted(e[1] for e in E)
PK = {"whoosh_1": .07, "whoosh_2": .05, "whoosh_3": .079}
if os.path.exists("/home/claude/longo3/cuts.json"):
    for i, ct in enumerate(json.load(open("/home/claude/longo3/cuts.json"))):
        if any(abs(ct - x) < .25 for x in ev_t): continue
        w = ("whoosh_1", "whoosh_2", "whoosh_3")[i % 3]; E.append((w, ct - PK[w], .32))
for e in E: add(*e)
loop("noite_grilos", a("c1"), a("TITLE"), .06); loop("noite_grilos", a("b4"), a("b7"), .06); loop("noite_grilos", a("d1"), a("f1"), .05)
loop("noite_grilos", a("g1"), a("h1"), .05); loop("vento", a("f7"), a("f8"), .08); loop("vento", wt("g18", "saiu", 2.5), a("CH5"), .1); loop("noite_grilos", a("h4"), a("REAL"), .04)
drone(a("c1"), a("TITLE"), .035); drone(a("b4"), a("b9"), .03); drone(a("d1"), a("CH3"), .03, 49); drone(a("f2"), a("f10"), .03, 52); drone(a("CH4"), a("CH5"), .04, 46); drone(a("h4"), a("REAL"), .035)
mus = np.zeros(N, np.float32); MC = {}
def win(name, t0, t1, off, g, fade=2.0):
    if name not in MC: MC[name] = rd(f"/home/claude/ep1/music/{name}.mp3")
    m = MC[name]; i0, i1 = int(t0 * SR), min(N, int(t1 * SR)); seg = np.resize(m[int(off * SR):], i1 - i0).copy(); seg = seg / (np.sqrt((seg ** 2).mean()) + 1e-9) * 0.06 * g
    f = min(len(seg) // 3, int(fade * SR)); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f); mus[i0:i1] += seg
win("Moorland", 0, a("TITLE") + 1, 10, 1.0); win("Comfortable_Mystery_4", a("CH1"), a("a8"), 0, .8); win("Dark_Walk", a("b4"), b("b9") + 1, 15, .9)
win("Nerves", a("d1"), a("e1"), 10, .9); win("Night_of_Chaos", a("d9"), a("CH3"), 20, 1.0); win("Ossuary_5_-_Rest", a("f2"), a("f8"), 0, .9)
win("Malicious", a("g1"), a("JUMP") + .3, 10, 1.1, 1.0); win("Ouroboros", a("g8"), b("g15") + .5, 30, 1.0, .5); win("Lasting_Hope", a("g16"), b("g18") + 1, 0, 1.0)
win("Wholesome", a("CH5"), a("h4"), 20, .8); win("Rites", a("h4"), b("h6") + .5, 10, 1.0); win("Ice_Flow", a("h7"), R.TOTAL, 20, .9)
env = np.sqrt(np.convolve(v ** 2, np.ones(4410) / 4410, "same")); duck = np.convolve(np.where(env > 0.02, 0.5, 1.0).astype(np.float32), np.ones(8820) / 8820, "same")
sf.write("/home/claude/longo3/bed.wav", (fx + mus * duck).astype(np.float32), SR)
mix = v + fx + mus * duck
j0, j1 = int((a("JUMP") + 1.0) * SR), int(b("JUMP") * SR); mix[j0:j1] *= 0.03
mix /= max(1.0, np.abs(mix).max() / 0.98); sf.write("/home/claude/longo3/mix.wav", mix, SR)
subprocess.run("ffmpeg -loglevel error -y -i /home/claude/longo3/mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 /home/claude/longo3/mixn.wav", shell=True, check=True); print("mix ok")
