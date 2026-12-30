"""python3 som.py [Musica] — narração + trilha emocional baixinha (cresce no vazio e no fim) + efeitos do diretor_som. Saída /home/claude/a_m3/mix.wav"""
import sys, json, os, subprocess, numpy as np; from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ["/home/claude/videos-sylence/toolkit/common", H + "/../ter22c_inocente_explicado"]
from diretor_som import Diretor; import sfx_encaixe as SE, unicodedata
d = json.load(open(H + "/src/dados.json")); s = d["segs"]; SR = 44100; T = d["total"] + 5.4; N = int(T * SR); M = sys.argv[1]; AF = "anull" if "usuario" in M else "silenceremove=start_periods=1:start_threshold=-45dB,dynaudnorm=f=400:g=15:p=.6:m=25"; D = "/home/claude/a_m3/"
n = lambda x: "".join(c for c in unicodedata.normalize("NFKD", x.lower()).encode("ascii", "ignore").decode() if c.isalnum())
def e(i, w, k=0): return [q["t0"] for q in d["words"] if q["s"] == i and n(q["raw"]).startswith(w)][k]
v = wavfile.read(D + "narr.wav")[1].astype(np.float32) / 32768; v = v.mean(1) if v.ndim > 1 else v; vo = np.zeros(N, np.float32); vo[:min(N, len(v))] = v[:N]
subprocess.run(f'ffmpeg -loglevel error -y -stream_loop 6 -t {T+40} -i /home/claude/musica/{M}.mp3 -af "{AF}" -ac 1 -ar {SR} {D}m.wav', shell=True, check=True); m = wavfile.read(D + "m.wav")[1].astype(np.float32)[:N] / 32768
R = Diretor(vo, T, longo=False)
HIT = s[19][0] - .02; FIMF = d["total"] + 1.75; K = e(18, "e") - .25
ev = [("ding", .42, 2), ("whoosh_boom", 1.0, 2), ("glitch_1", e(0, "desistir") + .25, 3), ("swish_1", e(1, "oculos"), 0), ("glitch_1", e(2, "pisca"), 0), ("ding", e(3, "uma"), 2), ("whoosh_2", s[4][0], 0), ("glitch_1", e(6, "escuro"), 2), ("chute_bola_1", e(7, "goleira") - .1, 1), ("chute_bola_2", e(7, "noite") - .1, 0), ("glitch_1", e(8, "morreu") + .1, 2), ("chute_bola_1", e(9, "defendendo") - .1, 0), ("chute_bola_2", e(9, "jogo"), 0), ("chute_bola_1", e(9, "cidade") + .2, 0), ("whoosh_boom", e(10, "primeira"), 1), ("apito_juiz", e(11, "penalti") - .05, 3), ("glitch_1", e(12, "desistiu"), 1), ("bass_hit", e(13, "escuro") + .1, 3)]
ev += [("coracao_batida", s[14][0] + .1, 3), ("coracao_batida", e(14, "nao") + .1, 2), ("coracao_batida", s[14][1] + .1, 2), ("ding", e(15, "ainda") + .1, 4), ("ding", e(18, "iluminou"), 1), ("chute_bola_1", K, 3), ("tambor_impacto", HIT, 5), ("ding", d["total"] - .1, 1), ("whoosh_boom", FIMF + .1, 1)]
for a, t, p in ev: R.add(a, max(0, t - SE.pico(a)), prio=p)
R.add("torcida_comemora", s[20][0] + .5, clima=True)
fx = R.render(); mu = R.musica(m, -13)
# curva da trilha: some no nome escondido, volta no "Vô Tonho", cresce em "morrer" e na meia-noite
P = [(0, .9), (s[3][0], .9), (s[5][0], .8), (s[6][0], .7), (s[7][0], 1.0), (e(8, "morreu"), .8), (s[8][1], 1.1), (s[10][0], 1.25), (s[11][0], 1.1), (s[12][0], .9), (e(13, "uma"), .6), (e(13, "escuro"), .02), (e(15, "ainda"), .02), (e(15, "ainda") + .6, .6), (s[17][1], 1.0), (HIT - .7, .7), (HIT - .1, .12), (HIT + .05, 1.7), (s[20][0], 1.9), (s[20][1], 1.8), (s[21][0] + .6, 1.0), (s[22][0], .75), (d["total"], .9), (d["total"] + 1.0, 2.2), (FIMF + .3, 3.4), (T - 1.2, 3.4), (T, 0)]
g = np.interp(np.arange(N) / SR, [p[0] for p in P], [p[1] for p in P]); x = vo + mu[:N] * g + fx; x /= max(1, np.abs(x).max() / .98); wavfile.write(D + "x.wav", SR, (x * 32767).astype(np.int16)); print(R.relatorio())
# ganho FIXO + limitador (o loudnorm de 1 passada achata o silêncio do apagão e a subida final)
import re; L = float(re.findall(r"I:\s+(-[\d.]+) LUFS", subprocess.run(f"ffmpeg -i {D}x.wav -af ebur128 -f null -", shell=True, capture_output=True, text=True).stderr)[-1])
subprocess.run(f"ffmpeg -loglevel error -y -i {D}x.wav -af volume={-13.8 - L}dB,alimiter=limit=.84:level=false -ar {SR} {D}mix.wav", shell=True, check=True); print("LUFS antes", L)
