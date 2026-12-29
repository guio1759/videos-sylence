# python3 filme.py tempos ; python3 mix.py -> final.mp4
import json, subprocess, sys, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from som_rankeado import Som
from scipy.io import wavfile
SR = 44100; T = json.load(open("tempo.json")); I, DT = T["ini"], T["dur"]; WD = json.load(open("words.json")); Q = json.load(open("tempos.json")); N = int(DT * SR); v = np.zeros(N, np.float32); wt = lambda k, p, f=0: I[k] + next(x[1 + f] for x in WD[k] if x[0].lower().startswith(p))
for k in I: x = wavfile.read(f"v/{k}.wav")[1].astype(np.float32) / 32768; a = int(I[k] * SR); e = min(N, a + len(x)); v[a:e] += x[:e - a]
wavfile.write("voz_unica.wav", SR, (v * .9 / np.abs(v).max() * 32767).astype(np.int16)); M = Som("voz_unica.wav", DT)
M.trilha("Pixelland"); M.trilha("Hall_of_the_Mountain_King", ss=76, de=Q["seam"]["p3"])   # acelera no pódio
M.ev("lorota_vinheta", .05); M.pulo(wt("ini", "eu") + .1); M.aparece(wt("ini", "dez") - .1); M.erro(wt("ini", "chão") - .08); M.ev("boom", wt("ini", "valendo"))
pouso = {"p9": "lorota_bolha"}
for i, k in enumerate(Q["tp"]):
    tp, ar = Q["tp"][k], Q["ar"][k]; M.troca(Q["seam"][k]); M.revela(tp, forte=False)
    if i % 3: M.evs[-2] = (tp, ("batida_media_1", "tambor_impacto", "bass_hit")[i % 3], -1)   # batida muda a cada posição
    if k in ("p10", "p9", "p5", "p2"): M.pulo(tp - ar / 2)
    if k in pouso: M.ev(pouso[k], tp + ar / 2)
M.ev("camera_click", wt("p5", "trave") + .05); M.ev("lorota_nariz_2", wt("p3", "cesta") + .1); M.ev("torcida_aww", wt("p2", "achou") + .4)
M.troca(Q["seam"]["chu"]); M.pensar(Q["CD"][0], I["p1"] - Q["CD"][0]); M.susto(I["p1"]); M.revela(Q["TPO"], forte=True); M.aparece(wt("p1", "aqui") - .05)
M.troca(I["vir"]); M.ev("riser", wt("vir", "altura", 1)); M.troca(Q["TC"] + .05); M.troca(I["fim"] + .02); M.ev("ding", wt("fim", "comenta"))
M.render("mixn.wav"); print(M.relatorio()); open("l.txt", "w").write("file 'p0.mp4'\nfile 'p1.mp4'\n")
subprocess.run("ffmpeg -loglevel error -y -f concat -safe 0 -i l.txt -i mixn.wav -map 0:v -map 1:a -c:v libx264 -crf 17 -maxrate 14M -bufsize 28M -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4", shell=True, check=True)
