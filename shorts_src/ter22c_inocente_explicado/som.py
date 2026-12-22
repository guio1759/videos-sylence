"""python3 som.py <tipo> — som limpo pelo diretor_som, tempos lidos do dados.json."""
import json, sys, subprocess, numpy as np; from scipy.io import wavfile
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from diretor_som import Diretor; import sfx_encaixe as SE
def mixa(narr, dados, musica, ss, ev, tiques, clima=(), out="/home/claude/e3d", nome="mixn.wav"):
    SR = 44100; T = dados["total"]; N = int(T * SR); v = wavfile.read(narr)[1].astype(np.float32) / 32768; v = v.mean(1) if v.ndim > 1 else v
    vo = np.zeros(N, np.float32); vo[:min(N, len(v))] = v[:N]
    subprocess.run(f"ffmpeg -loglevel error -y -stream_loop 2 -ss {ss} -t {T+1} -i /home/claude/musica/{musica}.mp3 -ac 1 -ar 44100 {out}/m_{nome}", shell=True, check=True)
    m = wavfile.read(f"{out}/m_{nome}")[1].astype(np.float32) / 32768; m = np.pad(m, (0, max(0, N - len(m))))[:N]
    R = Diretor(vo, T, longo=False)
    for n, t, p in ev: R.add(n, max(0, t - SE.pico(n)), prio=p)
    for a, b in tiques: [R.add("tique", a + k * (b - a) / 3) for k in range(3)]
    for n, t in clima: R.add(n, t, clima=True)
    fx = R.render(); mu = R.musica(m, -21); mu[:6000] *= np.linspace(0, 1, 6000); f = int(.8 * SR); mu[-f:] *= np.linspace(1, 0, f)
    x = vo + mu + fx; x /= max(1, np.abs(x).max() / .98); wavfile.write(f"{out}/x_{nome}", SR, (x * 32767).astype(np.int16)); print(R.relatorio())
    subprocess.run(f"cd {out} && ffmpeg -loglevel error -y -i x_{nome} -af loudnorm=I=-14:TP=-1.5 -ar 44100 {nome}", shell=True, check=True)
def em(d, i, w):
    import unicodedata; n = lambda s: unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
    return next(q[1] for q in d["words"] if q[2] == i and n(q[0]).startswith(w))
if __name__ == "__main__":
    import os; d = json.load(open(os.path.dirname(os.path.abspath(__file__)) + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w)
    ev = [("tambor_impacto", e(0, "corinthians") - .4, 2), ("ding", e(1, "nunca"), 1)] + [("whoosh_2", s[i][0] - .05, 0) for i in (2, 5, 8, 11)] + [("ding", s[i][0], 2) for i in (3, 6, 9)]
    ev += [("carimbo", e(4, "palmeiras"), 0), ("carimbo", e(7, "nunca"), 0), ("bass_hit", e(10, "4"), 1)]
    mixa("/home/claude/ter22c/narr_k.wav", d, "Big_Rock", 0, ev, [(s[i][1] + .15, s[i + 1][0]) for i in (2, 5, 8)], [("torcida_comemora", e(10, "16"))], nome="mix_t.wav")
