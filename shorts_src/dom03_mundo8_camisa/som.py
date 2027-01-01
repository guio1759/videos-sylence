"""python3 som.py — narração + trilha do usuário (Viral_Historia) com curva + efeitos do diretor_som. Saída /home/claude/m8/mix.wav"""
import sys, json, os, re, subprocess, numpy as np; from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ["/home/claude/videos-sylence/toolkit/common"]
from diretor_som import Diretor; import sfx_encaixe as SE, unicodedata
d = json.load(open(H + "/src/dados.json")); s = d["segs"]; SR = 44100; T = d["total"] + 4.6; N = int(T * SR); M = (sys.argv[1:] or ["Viral_Historia_usuario"])[0]; D = "/home/claude/m8/"
n = lambda x: "".join(c for c in unicodedata.normalize("NFKD", x.lower()).encode("ascii", "ignore").decode() if c.isalnum())
def e(i, w, k=0): return [q["t0"] for q in d["words"] if q["s"] == i and n(q["raw"]).startswith(w)][k]
v = wavfile.read(D + "narr.wav")[1].astype(np.float32) / 32768; vo = np.zeros(N, np.float32); vo[:min(N, len(v))] = v[:N]
subprocess.run(f'ffmpeg -loglevel error -y -stream_loop 8 -t {T+2} -i /home/claude/musica/{M}.mp3 -ac 1 -ar {SR} {D}m.wav', shell=True, check=True); m = wavfile.read(D + "m.wav")[1].astype(np.float32)[:N] / 32768
R = Diretor(vo, T, longo=False); CA = e(23, "camisas"); CH = e(23, "chao"); AB = e(23, "abracaram"); KB = e(19, "bateu"); G0 = e(16, "ganhou") - .15
ev = [("whoosh_boom", .95, 1), ("bass_hit", 1.12, 4), ("pop_1", e(0, "gruda") + .2, 2), ("pop_1", e(1, "torcedor") + .1, 3), ("ding", e(1, "torcedor") + .25, 1), ("carimbo", e(2, "pijama") - .1, 2), ("digitando", e(3, "parcelou"), 1), ("tambor_impacto", e(3, "estadio") + .13, 4), ("pop_1", e(4, "ja"), 0), ("pop_1", e(4, "12"), 1), ("whoosh_boom", e(4, "virou") + .33, 3), ("swish_1", s[7][0] + 1.2, 0), ("ding", e(7, "palmeiras"), 0), ("whoosh_grave", s[11][0], 1), ("bass_hit", e(12, "com") - .08, 4), ("porta_chute", s[13][0] + .15, 4), ("chute_bola_1", G0 - .32, 3), ("apito_curto", s[16][0] + .1, 0), ("bass_hit", e(17, "grudou"), 3), ("porta_chute", KB, 4), ("tambor_impacto", CH, 2), ("pop_1", CA, 3), ("glitch_1", s[25][0], 1), ("carimbo", e(25, "pijama") - .1, 2), ("ding", d["total"] + .55, 2)]
for a, t, p in ev: R.add(a, max(0, t - SE.pico(a)), prio=p)
R.add("torcida_comemora", G0 + .05, clima=True)
fx = R.render(); mu = R.musica(m, -14)
# chuva sintetizada (ruído filtrado) nas cenas de chuva e com a porta aberta
rg = np.random.default_rng(3); w = rg.standard_normal(N).astype(np.float32); W = np.fft.rfft(w); f = np.fft.rfftfreq(N, 1 / SR); W *= (f > 500) * np.exp(-f / 5200); ch = np.fft.irfft(W, N).astype(np.float32); ch /= np.abs(ch).max()
k = np.arange(N) / SR; env = np.interp(k, [s[13][0] - .1, s[13][0] + .2, s[14][0] - .2, s[14][0] + .1, s[19][0] - .1, s[19][0] + .2, e(19, "alguem") - .1, e(19, "alguem") + .1, s[20][0] - .1, s[20][0] + .4, AB, s[24][1], s[25][0] - .3, s[25][0]], [0, 1, 1, 0, 0, 1, .9, .3, .3, .75, .5, .32, .2, 0]); chv = ch * env * .11
P = [(0, 1.0), (s[6][0] - .5, 1.0), (s[6][0], .85), (s[10][0], 1.0), (s[11][0], .8), (e(12, "com") - .25, .6), (e(12, "com") - .05, .0), (s[12][1], .0), (s[13][0] + .6, .7), (s[14][0], 1.0), (s[15][0], 1.15), (s[15][1], 1.4), (s[16][0], 1.0), (s[19][0], .8), (KB - .3, .35), (KB + 1.1, .15), (s[20][0] + .5, .7), (s[21][0], .8), (e(21, "pai", 1) - .2, .45), (s[21][1], .4), (s[22][0], .6), (s[22][1], 1.0), (AB + .1, 1.5), (CA, 1.8), (CH, 1.8), (s[24][0], 1.1), (s[24][1] - .2, 1.5), (s[24][1] + .5, 3.0), (s[25][0] - .5, 3.0), (s[25][0] - .1, .0), (s[25][1], .0), (d["total"] + .5, .1), (d["total"] + .8, 2.0), (T - 1.0, 2.2), (T, 0)]
g = np.interp(k, [p[0] for p in P], [p[1] for p in P]); x = vo + mu[:N] * g + fx + chv; x /= max(1, np.abs(x).max() / .98); wavfile.write(D + "x.wav", SR, (x * 32767).astype(np.int16)); print(R.relatorio())
L = float(re.findall(r"I:\s+(-[\d.]+) LUFS", subprocess.run(f"ffmpeg -i {D}x.wav -af ebur128 -f null -", shell=True, capture_output=True, text=True).stderr)[-1])
subprocess.run(f"ffmpeg -loglevel error -y -i {D}x.wav -af volume={-13.8 - L}dB,alimiter=limit=.84:level=false -ar {SR} {D}mix.wav", shell=True, check=True); print("LUFS antes", L)
