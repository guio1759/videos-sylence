import json, subprocess, sys, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from diretor_som import Diretor
from scipy.io import wavfile
SR = 44100; T = json.load(open("tempo.json")); I, V, DT = T["ini"], T["vd"], T["dur"]; WD = json.load(open("words.json")); N = int(DT * SR); voz = np.zeros(N, np.float32); IDS = list(I)
for k in I: _, v = wavfile.read(f"v/{k}.wav"); v = v.astype(np.float32) / 32768; a = int(I[k] * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= .9 / np.abs(voz).max()
b = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f"/home/claude/musica/{sys.argv[1]}.mp3", "-af", "highpass=f=45,equalizer=f=2600:t=q:w=1.1:g=-3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]); m = np.frombuffer(b, np.float32).copy(); ok = np.where(np.abs(m) > .01)[0]; m = m[ok[0]:][:N]; m = np.pad(m, (0, N - len(m))); m[-SR:] *= np.linspace(1, 0, SR)
D = Diretor(voz, DT, longo=False); wt = lambda k, p: I[k] + next(x[1] for x in WD[k] if x[0].lower().startswith(p)); nv = 0
D.add("lorota_bolha", .5, prio=1); D.add("lorota_nariz_2", wt("ini", "três"), prio=1); D.add("pop_1", wt("ini", "cinco"), prio=2); D.add("lorota_verdade_1", wt("ini", "valendo"), prio=3)
for i, k in enumerate(["q1", "q2", "q3", "q4", "q5", "fim"]):
    if k != "q4": D.add("lorota_vento" if i % 2 else "whoosh_1", I[k] - .25)
for j, k in enumerate(IDS):
    if k[0] == "q":
        r = I[IDS[j + 1]]
        for i in range(3): D.add(f"lorota_tempo_{i + 3}", r - 3 + i, prio=1)
    if k[0] == "r": nv += 1; D.add(f"lorota_verdade_{nv % 3 + 1}", I[k] + .02, prio=3)
D.add("lorota_bolha", wt("q1", "forma"), prio=1)
for w in ("feijão", "cebola", "dendê", "camarão"): D.add("lorota_bolha", wt("q3", w) + .15, prio=1)
D.add("whoosh_2", I["r3"] - .4, prio=2); D.add("lorota_nariz_1", I["q4"], prio=3); D.add("lorota_bolha", I["q5"] + .6, prio=1); D.add("lorota_nariz_2", wt("r5", "clássico"), prio=1)
D.add("lorota_bolha", wt("fim", "biscoito"), prio=1); D.add("lorota_bipe", wt("fim", "comenta"), prio=2)
fx = D.render() * .55; print(D.relatorio()); mix = voz + D.musica(m, db=-20) + fx; mix /= max(1, np.abs(mix).max() / .97); wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 mixn.wav && ffmpeg -loglevel error -y -i video.mp4 -i mixn.wav -map 0:v -map 1:a -c:v libx264 -crf 21 -maxrate 9M -bufsize 18M -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4", shell=True, check=True)
