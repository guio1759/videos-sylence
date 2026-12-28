import json, subprocess, sys, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from diretor_som import Diretor
from scipy.io import wavfile
SR = 44100; T = json.load(open("tempo.json")); I, V, DT = T["ini"], T["vd"], T["dur"]; WD = json.load(open("words.json")); N = int(DT * SR); _, v = wavfile.read("voz.wav"); voz = np.zeros(N, np.float32); v = v.astype(np.float32)[:N] / 32768; voz[:len(v)] = v; voz *= .9 / np.abs(voz).max()
b = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f"/home/claude/musica/{sys.argv[1]}.mp3", "-af", "highpass=f=45,equalizer=f=2600:t=q:w=1.1:g=-3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]); m = np.frombuffer(b, np.float32).copy(); ok = np.where(np.abs(m) > .01)[0]; m = m[ok[0]:][:N]; m = np.pad(m, (0, N - len(m))); m[-SR:] *= np.linspace(1, 0, SR)
D = Diretor(voz, DT, longo=False)
AL = json.load(open("alias.json"))
def wt(k, w, n=0): a, b = AL.get(f"{k}|{w}|{n}", (w, n)); return I[k] + [x[1] for x in WD[k] if x[0].lower().startswith(a)][b]

D.add("explosao", wt("boom", "explosões"), clima=True); D.add("bass_hit", wt("boom", "os") + .37, prio=3); D.add("whoosh_grave", wt("eua", "caças"), prio=1); D.add("tambor_impacto", wt("eua", "bombas") + .1, prio=1); D.add("carimbo", wt("cuba", "nenhuma"), prio=1); D.add("pop_1", wt("cuba", "ferida") - .3); D.add("ding", wt("prova", "certo"))
for w in ("dois", "submersível"): D.add("camera_click", wt("prova", w), prio=1)
D.add("swipe_rapido", wt("corte", "cortou") + .1, prio=3); D.add("whoosh_2", wt("corte", "mandou") + .4); D.add("whoosh_boom", wt("mundo", "o", 1) + .35, prio=1)
for w in ("rússia", "irã"): D.add("pop_1", wt("mundo", w))
D.add("torcida_comemora", wt("racha", "comemorando"), clima=True); D.add("carimbo", wt("racha", "congresso")); D.add("bass_hit", wt("aviso", "forte"), prio=3); D.add("coracao_batida", wt("fim", "próximo"), prio=2); D.add("ding", wt("fim", "ou"))
for k in ("eua", "cuba", "prova", "corte", "mundo", "racha", "aviso"): D.add("whoosh_2", I[k] - .15)
fx = D.render() * .85; print(D.relatorio()); mix = voz + D.musica(m, db=-19) + fx; mix /= max(1, np.abs(mix).max() / .97); wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 mixn.wav && ffmpeg -loglevel error -y -i video.mp4 -i mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4", shell=True, check=True)
