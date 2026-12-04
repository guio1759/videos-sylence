import json, subprocess, numpy as np, sys
sys.path.insert(0, "/home/claude/cad1"); import render as R
SR = 44100; J = json.load(open("words.json")); SEG = {k: (a, b) for k, a, b in J["segs"]}; N = int(R.TOTAL * SR)
def rd(p, mono=True):
    x = subprocess.run(f"ffmpeg -loglevel error -i '{p}' -f f32le -ac 1 -ar {SR} -", shell=True, capture_output=True).stdout
    return np.frombuffer(x, np.float32).copy()
W1 = "/home/claude/work/sfx/"; CS = "/home/claude/videos-sylence/contos/2026-12/sfx/"
def S(n): return rd((CS if n in ("bater_porta","cachorro","coracao","galo","noite_grilos","passos","rangido","relogio","respiracao","stinger","sussurro","vento","vibra") else W1) + n + ".wav")
v = rd("narr.wav"); v = np.pad(v, (0, max(0, N - len(v))))[:N]
fx = np.zeros(N, np.float32)
def add(n, t, g, maxdur=None):
    s = S(n) * g
    if maxdur: s = s[:int(maxdur * SR)]
    k = int(max(0, t) * SR); e = min(N, k + len(s)); fx[k:e] += s[:e - k]
wt = R.wt
tc = wt("N0", "chinelo", 2); tn = wt("N0", "nao", 4.2); tp = wt("N11", "parou", 2.4)
ev = [("stinger", 0.0, 0.5), ("whoosh_2", tc - 0.25, 0.3), ("tambor_impacto", tn - 0.15, 0.45), ("swish_1", SEG["N1"][0] - 0.1, 0.4),
      ("relogio", SEG["V2"][0], 0.2, 6.5), ("pop_1", SEG["V2"][0] + 3.2, 0.15), ("pop_1", SEG["N3"][0], 0.15), ("whoosh_3", SEG["M4"][0] - 0.1, 0.35), ("tambor_impacto", SEG["M4"][0] + 0.05, 0.3),
      ("whoosh_grave", SEG["N5"][0] - 0.2, 0.3), ("relogio", SEG["N5"][0], 0.18, 2.0), ("bater_porta", wt("N5", "bateram", 2) - 0.05, 0.9),
      ("stinger", SEG["M6"][0] - 0.05, 0.7), ("whoosh_grave", SEG["M6"][0] - 0.3, 0.4), ("respiracao", SEG["M6"][0] + 0.2, 0.25, 4.0),
      ("cachorro", SEG["N7"][0], 0.55, 3.0), ("whoosh_1", wt("N7", "cozinha", 4) - 0.25, 0.3), ("passos", SEG["M8"][0] - 0.3, 0.25, 2.0),
      ("riser", SEG["GAME"][0] - 1.6, 0.25), ("buzzer", wt("N10", "errado", 2), 0.3), ("tambor_impacto", wt("N10", "chinelo", 3.2) - 0.05, 0.45),
      ("ding", wt("N10", "chinelo", 3.2) + 0.25, 0.25), ("whoosh_2", SEG["N11"][0] - 0.2, 0.3), ("tambor_impacto", tp + 0.25, 0.35), ("galo", wt("N11", "manha", 4) - 0.15, 0.35, 3.0),
      ("stinger", SEG["M12"][0], 0.3), ("swish_1", SEG["N13"][0] - 0.1, 0.8), ("rangido", SEG["M12"][0] + 2.5, 0.3, 2.5), ("tambor_impacto", wt("N0", "acordar", 0.8) - 0.1, 0.25), ("ding", SEG["N13"][0] + 0.3, 0.2)]
g0, g1 = SEG["GAME"]
for i in range(5): ev.append(("tique", g0 + i * (g1 - g0) / 5, 0.6))
ev.append(("coracao", SEG["N9"][0], 0.35, (g1 - SEG["N9"][0])))
for e in ev: add(*e)
# grilos de noite (some no amanhecer) e silêncio no "a voz parou"
base = np.tile(S("noite_grilos"), 30)[:N] * 0.08
tm = wt("N11", "manha", 4); tp = wt("N11", "parou", 2.4)
env = np.ones(N, np.float32); env[int((tm - 0.3) * SR):] = 0
for k in ("N1", "V2", "N3", "M4"): env[int(SEG[k][0] * SR):int(SEG[k][1] * SR)] = 0.15
# música só em janelas de tensão
mus = rd("mus/Ghost_Story.mp3"); mus = np.tile(mus, 2)
m = np.zeros(N, np.float32)
def win(a, b, off, g):
    i0, i1 = int(a * SR), min(N, int(b * SR)); seg = mus[int(off * SR):int(off * SR) + (i1 - i0)] * g
    f = min(len(seg) // 3, int(1.5 * SR)); r = np.ones(len(seg), np.float32); r[:f] = np.linspace(0, 1, f); r[-f:] = np.linspace(1, 0, f)
    m[i0:i0 + len(seg)] += seg * r
win(0, SEG["N1"][0] + 0.4, 20, 0.5); win(SEG["N5"][0] + 1.5, SEG["N7"][0] + 1.0, 60, 0.5); win(SEG["N9"][0] - 0.5, SEG["N11"][0] + 1.0, 100, 0.45)
win(SEG["M12"][0] - 0.3, R.TOTAL, 140, 0.45)
cut = slice(int((tp + 0.25) * SR), int((tm - 0.25) * SR))
envv = np.sqrt(np.convolve(v ** 2, np.ones(4410) / 4410, "same")); duck = np.convolve(np.where(envv > 0.02, 0.45, 1.0).astype(np.float32), np.ones(4410) / 4410, "same")
mix = v + fx + base * env + m * duck
mix[cut] *= 0.0 + 0.0 * mix[cut]; mix[cut] = v[cut]  # silêncio total exceto voz
mix /= max(1.0, np.abs(mix).max() / 0.98)
import soundfile as sf; sf.write("mix.wav", mix, SR)
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 mixn.wav", shell=True, check=True)
subprocess.run("printf \"file 'a0.mp4'\\nfile 'a1.mp4'\\nfile 'a2.mp4'\\nfile 'a3.mp4'\\n\" > l.txt && ffmpeg -loglevel error -y -f concat -safe 0 -i l.txt -c copy va.mp4 && ffmpeg -loglevel error -y -i va.mp4 -i mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest final_anim.mp4", shell=True, check=True)
print("ok")
