"""Vinheta Sylence FC (2,2 s): silêncio (linha reta) -> pico -> logo. python3 vinheta.py W H saida.mp4"""
import sys, subprocess, math
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); sys.path.insert(0, "/home/claude/work/sfx")
from sylence_brand import *
W, H, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; FPS = 30; N = 66
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "/tmp/vin_v.mp4"], stdin=subprocess.PIPE)
S = min(W, H)
for k in range(N):
    T = k / FPS; im = bg(W, H, T, (0.5, 0.45), VERDE, 0.08 + 0.2 * ease((T - 0.5) / 0.4))
    u = ease(T / 0.7); wv = wave(W * 0.85, S * 0.2, u, 0.5); s = 1 + 0.08 * max(0, 1 - abs(T - 0.75) / 0.15)
    y = H * (0.62 if W > H else 0.6) - 60 * ease((T - 0.8) / 0.4)
    wv = wv.resize((int(wv.width * s), int(wv.height * s))); im.alpha_composite(wv, (int(W / 2 - wv.width / 2), int(y - wv.height / 2)))
    if T > 0.75:
        a = ease((T - 0.75) / 0.35); wm = wordmark(S * (0.13 if W > H else 0.12))
        sc = 0.7 + 0.3 * a; wm = wm.resize((int(wm.width * sc), int(wm.height * sc)))
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); lay.alpha_composite(wm, (int(W / 2 - wm.width / 2), int(H * 0.4 - wm.height / 2)))
        if a < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
        im.alpha_composite(lay)
    if 0.75 <= T < 0.85: im.alpha_composite(Image.new("RGBA", im.size, VERDE + (int(120 * (1 - (T - 0.75) / 0.1)),)))
    p.stdin.write(im.convert("RGB").tobytes())
p.stdin.close(); p.wait()
import numpy as np, sfxlib
from scipy.io import wavfile
SR = 44100; n = int(N / FPS * SR); a = np.zeros(n, np.float32)
def add(nm, t, g):
    s = sfxlib.load(nm) * g; k = int(t * SR); e = min(n, k + len(s)); a[k:e] += s[:e - k]
add("riser", 0.0, 0.25); add("whoosh_boom", 0.25, 0.5); add("tambor_impacto", 0.72, 0.6); add("glitch_1", 0.74, 0.3)
a /= max(1, np.abs(a).max() / 0.95); wavfile.write("/tmp/vin_a.wav", SR, (a * 32767).astype(np.int16))
subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/vin_v.mp4 -i /tmp/vin_a.wav -c:v copy -c:a aac -b:a 192k -shortest {out}", shell=True, check=True); print(out)
