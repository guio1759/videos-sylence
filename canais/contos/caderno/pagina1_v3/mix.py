import json, subprocess, numpy as np, sys, soundfile as sf
sys.path.insert(0, "/home/claude/cad2"); import rtx as R
SR = 44100; SEG = R.SEG; wt = R.wt; N = int(R.TOTAL * SR)
def rd(p):
    x = subprocess.run(f"ffmpeg -loglevel error -i '{p}' -f f32le -ac 1 -ar {SR} -", shell=True, capture_output=True).stdout
    return np.frombuffer(x, np.float32).copy()
import os
DIRS = ["/home/claude/videos-sylence/assets/sfx/", "/home/claude/videos-sylence/contos/2026-12/sfx/", "/home/claude/work/sfx/"]
def S(n):
    for d in DIRS:
        if os.path.exists(d + n + ".wav"): return rd(d + n + ".wav")
    raise SystemExit(n)
v = rd("narr.wav"); v = np.pad(v, (0, max(0, N - len(v))))[:N]; fx = np.zeros(N, np.float32)
def add(n, t, g, maxdur=None):
    s = S(n) * g
    if maxdur: s = s[:int(maxdur * SR)]
    k = int(max(0, t) * SR); e = min(N, k + len(s)); fx[k:e] += s[:e - k]
a = lambda k: SEG[k][0]; b = lambda k: SEG[k][1]
ev = [("stinger_3", 0.0, 0.6), ("grito", b("N0") - 0.22, 0.6, 0.3), ("tambor_impacto", b("N0") - 0.22, 0.5),
      ("whoosh_2", a("N1") - 0.2, 0.25), ("camera_click", b("M3") + 0.12, 0.7),
      ("vento", a("N4"), 0.25, 3.5), ("sussurros", a("V5"), 0.18), ("stinger", b("V5") - 0.1, 0.4),
      ("rangido", a("N6") + 0.9, 0.6, 1.6), ("relogio", a("N7"), 0.3, 0.6), ("whoosh_grave", a("N7") + 0.5, 0.4),
      ("bater_porta", a("M8") - 0.05, 1.0), ("rangido", a("N9") + 1.2, 0.4, 1.2), ("cachorro", wt("N9", "caramelo", 2.6) - 0.2, 0.7, 3.0),
      ("sussurros", a("M10") + 0.3, 0.12), ("riser", a("M11") - 1.0, 0.25),
      ("coracao_rapido", a("N12"), 0.5), ("coracao_rapido", a("GAME") + 1.0, 0.55), ("ding", wt("N13", "direito", 1.2), 0.3),
      ("buzzer", wt("N13", "errado", 2.5), 0.35), ("whoosh_grave", wt("N13", "errado", 2.5) + 0.1, 0.5), ("riser", a("JUMP") - 0.9, 0.35),
      ("grito", a("JUMP") + 0.22, 1.0), ("tambor_impacto", a("JUMP") + 0.22, 0.8), ("stinger_3", a("JUMP") + 0.22, 0.8),
      ("whoosh_1", a("N14") + 0.4, 0.3), ("stinger_3", wt("N16", "esquerdo", 2.6) - 0.05, 0.55), ("sussurros", a("M17") + 0.2, 0.2), ("ding", a("N18") + 0.3, 0.25), ("whoosh_grave", wt("N9", "caramelo", 2.6) - 0.35, 0.4), ("whoosh_grave", a("M17") - 0.3, 0.45), ("swish_1", a("M15") - 0.1, 0.3)]
for k in range(6): ev.append(("porta_chute", a("M11") + k * 0.42, 1.0))
for k in range(6): ev.append(("tambor_impacto", a("M11") + k * 0.42, 0.35))
for k in range(5): ev.append(("tique", a("GAME") + k * 1.0, 0.7))
for e in ev: add(*e)
mus = np.zeros(N, np.float32)
def win(file, t0, t1, off, g, fade=1.2):
    m = rd(file); i0, i1 = int(t0 * SR), min(N, int(t1 * SR)); seg = m[int(off * SR):int(off * SR) + (i1 - i0)] * g
    f = min(len(seg) // 3, int(fade * SR)); r = np.ones(len(seg), np.float32); r[:f] = np.linspace(0, 1, f); r[-f:] = np.linspace(1, 0, f)
    mus[i0:i0 + len(seg)] += seg * r
HB = "/home/claude/ep1/music/Heartbreaking.mp3"; GS = "/home/claude/cad1/mus/Ghost_Story.mp3"
win(GS, 0, a("N1") + 0.3, 30, 0.45, 0.4)
win(HB, a("N1") - 0.1, b("M3") + 0.2, 0, 0.55)
win(GS, a("N4"), a("M11") + 0.2, 60, 0.42)
win(GS, a("N12"), a("JUMP") + 0.25, 120, 0.5, 0.5)
win(HB, a("M15") - 0.3, a("N16") + 2.0, 40, 0.55)
win(GS, wt("N16", "esquerdo", 2.6), R.TOTAL, 160, 0.5)
env = np.sqrt(np.convolve(v ** 2, np.ones(4410) / 4410, "same")); duck = np.convolve(np.where(env > 0.02, 0.45, 1.0).astype(np.float32), np.ones(4410) / 4410, "same")
mix = v + fx + mus * duck
j0, j1 = int((a("JUMP") + 0.9) * SR), int(b("JUMP") * SR); mix[j0:j1] *= 0.05   # silêncio pós-susto
mix /= max(1.0, np.abs(mix).max() / 0.98); sf.write("mix.wav", mix, SR)
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 mixn.wav", shell=True, check=True)
subprocess.run("printf \"file 'a0.mp4'\\nfile 'a1.mp4'\\nfile 'a2.mp4'\\nfile 'a3.mp4'\\n\" > l.txt && ffmpeg -loglevel error -y -f concat -safe 0 -i l.txt -c copy v.mp4 && ffmpeg -loglevel error -y -i v.mp4 -i mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest final.mp4", shell=True, check=True)
print("ok")
