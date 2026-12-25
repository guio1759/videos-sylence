import sys, json, subprocess, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from diretor_som import Diretor
from scipy.io import wavfile
SR = 44100; T = json.load(open("tempo.json")); I, V, DT = T["ini"], T["vd"], T["dur"]; WD = json.load(open("words.json")); N = int(DT * SR); voz = np.zeros(N, np.float32); IDS = list(I)
for k in I: _, v = wavfile.read(f"v/{k}.wav"); v = v.astype(np.float32) / 32768; a = int(I[k] * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= .9 / np.abs(voz).max()
b = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", "/home/claude/musica/New_Shoes.mp3", "-af", "highpass=f=45,equalizer=f=2600:t=q:w=1.1:g=-3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]); m = np.frombuffer(b, np.float32).copy(); ok = np.where(np.abs(m) > .01)[0]; m = m[ok[0]:][:N]; m = np.pad(m, (0, N - len(m))); m[-SR:] *= np.linspace(1, 0, SR)
D = Diretor(voz, DT, longo=False); nv = 0
D.add("lorota_vinheta", .02, prio=2)
P_ = lambda k, w: next(x[1] for x in WD[k] if x[0].startswith(w))
D.add("lorota_bolha", P_("ini", "top"), prio=2); D.add("whoosh_grave", P_("ini", "Segura"), prio=2)
for j, k in enumerate(IDS):
    s = I[k]
    if k[0] == "p" and k != "p1": D.add("lorota_vento" if j % 2 else "whoosh_grave", s, prio=1); D.add("lorota_bolha", s + .85, prio=2)
D.add("riser", I["p1"] - 1.0, prio=2); D.add("lorota_verdade_3", I["p1"] + P_("p1", "esse") - .05, prio=3); D.add("whoosh_grave", I["sac"], prio=1); D.add("lorota_nariz_2", I["sac"] + P_("sac", "sacola") - .3, prio=2)
D.add("lorota_bipe", I["fim"] + P_("fim", "SIM"), prio=2)
fx = D.render() * .65; print(D.relatorio()); mu = D.musica(m, db=-20); mix = voz + mu + fx; mix /= max(1, np.abs(mix).max() / .97); wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 mixn.wav && printf \"file 'p0.mp4'\\nfile 'p1.mp4'\\n\" > l.txt && ffmpeg -loglevel error -y -f concat -safe 0 -i l.txt -i mixn.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4", shell=True, check=True)
