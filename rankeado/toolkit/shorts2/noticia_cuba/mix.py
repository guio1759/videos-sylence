import json, subprocess, sys, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from diretor_som import Diretor
from scipy.io import wavfile
SR = 44100; T = json.load(open("tempo.json")); I, V, DT = T["ini"], T["vd"], T["dur"]; WD = json.load(open("words.json")); N = int(DT * SR); voz = np.zeros(N, np.float32)
for k in I: _, v = wavfile.read(f"v/{k}.wav"); v = v.astype(np.float32) / 32768; a = int(I[k] * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= .9 / np.abs(voz).max(); b = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f"/home/claude/musica/{sys.argv[1]}.mp3", "-af", "highpass=f=45,equalizer=f=2600:t=q:w=1.1:g=-3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]); m = np.frombuffer(b, np.float32).copy(); ok = np.where(np.abs(m) > .01)[0]; m = m[ok[0]:][:N]; m = np.pad(m, (0, N - len(m))); m[-SR:] *= np.linspace(1, 0, SR)
D = Diretor(voz, DT, longo=False); wt = lambda k, p: I[k] + next(x[1] for x in WD[k] if x[0].lower().startswith(p))
D.add("bass_hit", .03, prio=3); D.add("explosao", wt("eua", "destruíram") - .15, clima=True)
for k in ("onde", "eua", "cuba", "duvida", "rompe", "brasil", "congresso", "agora"): D.add("whoosh_2", I[k] - .2)
D.add("tambor_impacto", wt("rompe", "rompeu"), prio=3); D.add("carimbo", wt("cuba", "confirma"), prio=1); D.add("camera_click", wt("duvida", "fotos"), prio=1); D.add("whoosh_grave", wt("congresso", "já"), prio=1); D.add("riser", I["agora"] - .1); D.add("ding", wt("fim", "comenta"))
fx = D.render() * .8; print(D.relatorio()); mix = voz + D.musica(m, db=-20) + fx; mix /= max(1, np.abs(mix).max() / .97); wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 mixn.wav && ffmpeg -loglevel error -y -i video.mp4 -i mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4", shell=True, check=True)
