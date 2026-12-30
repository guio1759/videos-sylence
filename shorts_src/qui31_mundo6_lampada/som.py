"""python3 som.py [Musica] — narração + trilha emocional baixinha (cresce no vazio e no fim) + efeitos do diretor_som. Saída /home/claude/a_m/mix.wav"""
import sys, json, os, subprocess, numpy as np; from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ["/home/claude/videos-sylence/toolkit/common", H + "/../ter22c_inocente_explicado"]
from diretor_som import Diretor; import sfx_encaixe as SE, unicodedata
d = json.load(open(H + "/src/dados.json")); s = d["segs"]; SR = 44100; T = d["total"] + 3.9; N = int(T * SR); M = sys.argv[1]; AF = "anull" if "usuario" in M else "silenceremove=start_periods=1:start_threshold=-45dB,dynaudnorm=f=400:g=15:p=.6:m=25"; D = "/home/claude/a_m/"
n = lambda x: "".join(c for c in unicodedata.normalize("NFKD", x.lower()).encode("ascii", "ignore").decode() if c.isalnum())
def e(i, w, k=0): return [q["t0"] for q in d["words"] if q["s"] == i and n(q["raw"]).startswith(w)][k]
v = wavfile.read(D + "narr.wav")[1].astype(np.float32) / 32768; v = v.mean(1) if v.ndim > 1 else v; vo = np.zeros(N, np.float32); vo[:min(N, len(v))] = v[:N]
subprocess.run(f'ffmpeg -loglevel error -y -stream_loop 6 -t {T+40} -i /home/claude/musica/{M}.mp3 -af "{AF}" -ac 1 -ar {SR} {D}m.wav', shell=True, check=True); m = wavfile.read(D + "m.wav")[1].astype(np.float32)[:N] / 32768
R = Diretor(vo, T, longo=False)
ev = [("ding", .42, 2), ("whoosh_boom", .85, 2), ("pop_1", e(0, "lampada"), 0), ("glitch_1", e(0, "trocar"), 2), ("swish_1", e(1, "oculos"), 0), ("carimbo", e(2, "ninguem") + .1, 1), ("pop_1", e(3, "quarta"), 0), ("coracao_batida", e(4, "meia"), 1), ("glitch_1", e(4, "nenhuma"), 1), ("whoosh_boom", e(4, "some"), 2), ("pop_1", e(5, "vagalume"), 0), ("obturador", e(5, "avo"), 1), ("glitch_1", e(6, "luzes"), 1), ("ding", e(7, "alto"), 1), ("whoosh_2", s[8][0], 0), ("coracao_batida", e(8, "faltando"), 1), ("swish_1", e(12, "escrito"), 1), ("ding", s[13][0] - .1, 3), ("tambor_impacto", s[17][0] + .1, 2), ("glitch_1", e(18, "terceira") - .15, 1), ("ding", e(18, "terceira"), 3), ("ding", d["total"] + .5, 1)]
for a, t, p in ev: R.add(a, max(0, t - SE.pico(a)), prio=p)
fx = R.render(); mu = R.musica(m, -17)
# curva da trilha: some no nome escondido, volta no "Vô Tonho", cresce em "morrer" e na meia-noite
P = [(0, 1), (s[9][0], 1), (s[11][0], 1.15), (e(12, "naquela"), .8), (s[13][0] - .3, .2), (s[13][1] + .2, .5), (s[14][0], 1.0), (s[16][0], 1.2), (s[16][1], 1.7), (s[17][0], 1.5), (e(18, "terceira"), 1.8), (d["total"], 1.6), (d["total"] + .6, 3), (T - 1, 3), (T, 0)]
g = np.interp(np.arange(N) / SR, [p[0] for p in P], [p[1] for p in P]); x = vo + mu[:N] * g + fx; x /= max(1, np.abs(x).max() / .98); wavfile.write(D + "x.wav", SR, (x * 32767).astype(np.int16)); print(R.relatorio())
subprocess.run(f"ffmpeg -loglevel error -y -i {D}x.wav -af loudnorm=I=-14:TP=-1.5 -ar {SR} {D}mix.wav", shell=True, check=True)
