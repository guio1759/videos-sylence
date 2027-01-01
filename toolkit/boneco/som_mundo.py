"""som do NESSE MUNDO: from som_mundo import Som; s=Som(H); s.e(frase,palavra,k); s.mix(eventos, curva_trilha, clima=[], chuva=[(t,v)...])"""
import sys, json, os, re, subprocess, numpy as np; from scipy.io import wavfile
sys.path[:0] = ["/home/claude/videos-sylence/toolkit/common"]
from diretor_som import Diretor; import sfx_encaixe as SE, unicodedata
SR = 44100; n = lambda x: "".join(c for c in unicodedata.normalize("NFKD", x.lower()).encode("ascii", "ignore").decode() if c.isalnum())
class Som:
    def __init__(s, H): s.H = H; s.D = "/home/claude/nm/" + os.path.basename(H) + "/"; s.d = json.load(open(H + "/src/dados.json")); s.s = s.d["segs"]; s.fim = s.d["total"]; s.T = s.fim + 4.6
    def e(s, i, w, k=0): return [q["t0"] for q in s.d["words"] if q["s"] == i and n(q["raw"]).startswith(w)][k]
    def mix(s, ev, P, clima=(), chuva=None, musica="Viral_Historia_usuario", base=-14, gch=.11):
        D, T = s.D, s.T; N = int(T * SR); v = wavfile.read(D + "narr.wav")[1].astype(np.float32) / 32768; vo = np.zeros(N, np.float32); vo[:min(N, len(v))] = v[:N]
        subprocess.run(f'ffmpeg -loglevel error -y -stream_loop 8 -t {T+2} -i /home/claude/musica/{musica}.mp3 -ac 1 -ar {SR} {D}m.wav', shell=True, check=True); m = wavfile.read(D + "m.wav")[1].astype(np.float32)[:N] / 32768
        R = Diretor(vo, T, longo=False)
        for a, t, p in ev: R.add(a, max(0, t - SE.pico(a)), prio=p)
        for a, t in clima: R.add(a, t, clima=True)
        fx = R.render(); mu = R.musica(m, base); k = np.arange(N) / SR; x = vo + mu[:N] * np.interp(k, [p[0] for p in P], [p[1] for p in P]) + fx
        if chuva:
            w = np.random.default_rng(3).standard_normal(N).astype(np.float32); W = np.fft.rfft(w); f = np.fft.rfftfreq(N, 1 / SR); W *= (f > 500) * np.exp(-f / 5200); c = np.fft.irfft(W, N).astype(np.float32); x = x + c / np.abs(c).max() * np.interp(k, [q[0] for q in chuva], [q[1] for q in chuva]) * gch
        x /= max(1, np.abs(x).max() / .98); wavfile.write(D + "x.wav", SR, (x * 32767).astype(np.int16)); print(R.relatorio())
        L = float(re.findall(r"I:\s+(-[\d.]+) LUFS", subprocess.run(f"ffmpeg -i {D}x.wav -af ebur128 -f null -", shell=True, capture_output=True, text=True).stderr)[-1])
        subprocess.run(f"ffmpeg -loglevel error -y -i {D}x.wav -af volume={-13.8 - L}dB,alimiter=limit=.84:level=false -ar {SR} {D}mix.wav", shell=True, check=True); print("LUFS antes", L)
