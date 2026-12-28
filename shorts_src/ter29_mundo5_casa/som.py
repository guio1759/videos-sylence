"""python3 som.py [Musica] — narração + trilha emocional baixinha (cresce no vazio e no fim) + efeitos do diretor_som. Saída /home/claude/mundo7/mix.wav"""
import sys, json, os, subprocess, numpy as np; from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ["/home/claude/videos-sylence/toolkit/common", H + "/../ter22c_inocente_explicado"]
from diretor_som import Diretor; import sfx_encaixe as SE, unicodedata
d = json.load(open(H + "/src/dados.json")); s = d["segs"]; SR = 44100; T = d["total"] + 3.9; N = int(T * SR); M = sys.argv[1]; AF = "anull" if "usuario" in M else "silenceremove=start_periods=1:start_threshold=-45dB,dynaudnorm=f=400:g=15:p=.6:m=25"; D = "/home/claude/mundo7/"
n = lambda x: "".join(c for c in unicodedata.normalize("NFKD", x.lower()).encode("ascii", "ignore").decode() if c.isalnum())
def e(i, w, k=0): return [q["t0"] for q in d["words"] if q["s"] == i and n(q["raw"]).startswith(w)][k]
v = wavfile.read(D + "narr.wav")[1].astype(np.float32) / 32768; v = v.mean(1) if v.ndim > 1 else v; vo = np.zeros(N, np.float32); vo[:min(N, len(v))] = v[:N]
subprocess.run(f'ffmpeg -loglevel error -y -stream_loop 6 -t {T+1} -i /home/claude/musica/{M}.mp3 -af "{AF}" -ac 1 -ar {SR} {D}m.wav', shell=True, check=True); m = wavfile.read(D + "m.wav")[1].astype(np.float32)[:N] / 32768
R = Diretor(vo, T, longo=False)
ev = [("tambor_impacto", .85, 1), ("buzzer", e(0, "perde") - .1, 1), ("whoosh_2", e(0, "anda"), 0), ("apito_curto", e(2, "apitar") - .1, 2), ("swish_1", e(3, "acordou") - .1, 0), ("pop_1", e(4, "uruguai") - .1, 0), ("porta_chute", e(5, "rachada") - .1, 2), ("ding", e(5, "empate"), 0), ("pop_1", e(6, "ibis") - .1, 1), ("tambor_impacto", e(8, "perdeu"), 2), ("tambor_impacto", e(8, "perdeu", 1), 2), ("tambor_impacto", e(8, "perdeu", 2), 2), ("whoosh_3", e(9, "africa") - .5, 0), ("buzzer", e(13, "perdeu"), 2), ("coracao_batida", e(14, "andou"), 1), ("ding", e(14, "chegou"), 3), ("whoosh_boom", e(15, "redonda"), 2), ("pop_1", e(18, "calcou") + .3, 1), ("whoosh_2", d["total"] + .55, 1)]
for a, t, p in ev: R.add(a, max(0, t - SE.pico(a)), prio=p)
R.add("torcida_comemora", e(17, "estadio") - .1, clima=True)
fx = R.render(); mu = R.musica(m, -17)
# curva da trilha: some no "perdeu de novo", volta no "mais perto", cheia no estádio e no fim
P = [(0, 1), (s[12][0], 1), (s[13][0], .7), (e(13, "perdeu"), .25), (e(14, "chegou"), .4), (e(15, "redonda"), 1.25), (s[16][0], 1.1), (e(17, "estadio"), 1.7), (s[19][0], 1.25), (d["total"], 1.5), (d["total"] + .6, 3), (T - 1, 3), (T, 0)]
g = np.interp(np.arange(N) / SR, [p[0] for p in P], [p[1] for p in P]); x = vo + mu[:N] * g + fx; x /= max(1, np.abs(x).max() / .98); wavfile.write(D + "x.wav", SR, (x * 32767).astype(np.int16)); print(R.relatorio())
subprocess.run(f"ffmpeg -loglevel error -y -i {D}x.wav -af loudnorm=I=-14:TP=-1.5 -ar {SR} {D}mix.wav", shell=True, check=True)
