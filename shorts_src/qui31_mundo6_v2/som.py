"""python3 som.py [Musica] — narração + trilha emocional baixinha (cresce no vazio e no fim) + efeitos do diretor_som. Saída /home/claude/a_m2/mix.wav"""
import sys, json, os, subprocess, numpy as np; from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ["/home/claude/videos-sylence/toolkit/common", H + "/../ter22c_inocente_explicado"]
from diretor_som import Diretor; import sfx_encaixe as SE, unicodedata
d = json.load(open(H + "/src/dados.json")); s = d["segs"]; SR = 44100; T = d["total"] + 5.1; N = int(T * SR); M = sys.argv[1]; AF = "anull" if "usuario" in M else "silenceremove=start_periods=1:start_threshold=-45dB,dynaudnorm=f=400:g=15:p=.6:m=25"; D = "/home/claude/a_m2/"
n = lambda x: "".join(c for c in unicodedata.normalize("NFKD", x.lower()).encode("ascii", "ignore").decode() if c.isalnum())
def e(i, w, k=0): return [q["t0"] for q in d["words"] if q["s"] == i and n(q["raw"]).startswith(w)][k]
v = wavfile.read(D + "narr.wav")[1].astype(np.float32) / 32768; v = v.mean(1) if v.ndim > 1 else v; vo = np.zeros(N, np.float32); vo[:min(N, len(v))] = v[:N]
subprocess.run(f'ffmpeg -loglevel error -y -stream_loop 6 -t {T+40} -i /home/claude/musica/{M}.mp3 -af "{AF}" -ac 1 -ar {SR} {D}m.wav', shell=True, check=True); m = wavfile.read(D + "m.wav")[1].astype(np.float32)[:N] / 32768
R = Diretor(vo, T, longo=False)
HIT = s[20][0] - .02; PI = e(21, "piscou"); FIMF = s[22][0] + 1.75
ev = [("ding", .42, 2), ("whoosh_boom", 1.0, 2), ("glitch_1", e(0, "apaga"), 2), ("swish_1", e(1, "oculos"), 0), ("carimbo", e(2, "ninguem") + .1, 1), ("glitch_1", e(3, "pisca"), 0), ("whoosh_2", e(4, "mais"), 0), ("chute_bola_1", s[5][0] + .9, 1), ("ding", s[5][0] + 1.55, 1), ("chute_bola_2", e(5, "defesa") - .3, 1), ("ding", e(5, "piscava") + .15, 1), ("tambor_impacto", e(9, "morreu"), 1), ("chute_bola_1", e(11, "defesa") - .2, 0), ("chute_bola_2", e(11, "defesa") + .52, 0), ("whoosh_boom", e(12, "final"), 1), ("apito_juiz", e(13, "penalti") - .05, 3), ("glitch_1", e(14, "desistiu"), 1), ("glitch_1", e(15, "uma"), 1), ("bass_hit", e(15, "escuro") + .1, 3)]
ev += [("coracao_batida", s[16][0] + .1, 3), ("coracao_batida", e(16, "batedor", 0) + .1, 2), ("coracao_batida", s[16][1] + .1, 2), ("ding", e(17, "sobrou") + .1, 4), ("chute_bola_1", e(19, "bola") - .15, 3), ("tambor_impacto", HIT, 5), ("ding", PI + .22, 4), ("ding", PI + .77, 4), ("whoosh_boom", FIMF + .1, 2)]
for a, t, p in ev: R.add(a, max(0, t - SE.pico(a)), prio=p)
R.add("torcida_comemora", FIMF + .3, clima=True)
fx = R.render(); mu = R.musica(m, -13)
# curva da trilha: some no nome escondido, volta no "Vô Tonho", cresce em "morrer" e na meia-noite
P = [(0, .9), (s[6][0], .9), (s[8][0] - .1, .65), (s[8][1] + .1, .8), (s[9][0], 1.1), (s[10][1], 1.1), (s[12][0], 1.15), (s[14][0], .9), (e(15, "uma"), .6), (e(15, "escuro"), .02), (e(17, "sobrou"), .02), (e(17, "sobrou") + .5, .6), (s[19][0], .9), (HIT - .5, .55), (HIT - .1, .12), (HIT + .05, 1.7), (s[21][0], 1.3), (s[21][1], 1.5), (s[22][0] - .1, .9), (s[22][1], 1.0), (FIMF, 3.4), (T - 1.2, 3.4), (T, 0)]
g = np.interp(np.arange(N) / SR, [p[0] for p in P], [p[1] for p in P]); x = vo + mu[:N] * g + fx; x /= max(1, np.abs(x).max() / .98); wavfile.write(D + "x.wav", SR, (x * 32767).astype(np.int16)); print(R.relatorio())
# ganho FIXO + limitador (o loudnorm de 1 passada achata o silêncio do apagão e a subida final)
import re; L = float(re.findall(r"I:\s+(-[\d.]+) LUFS", subprocess.run(f"ffmpeg -i {D}x.wav -af ebur128 -f null -", shell=True, capture_output=True, text=True).stderr)[-1])
subprocess.run(f"ffmpeg -loglevel error -y -i {D}x.wav -af volume={-13.8 - L}dB,alimiter=limit=.84:level=false -ar {SR} {D}mix.wav", shell=True, check=True); print("LUFS antes", L)
