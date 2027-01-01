import json, subprocess, sys, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from som_rankeado import Som
from scipy.io import wavfile
SR = 44100; T = json.load(open("tempo.json")); I, V, DT = T["ini"], T["vd"], T["dur"]; WD = json.load(open("words.json")); N = int(DT * SR); v = np.zeros(N, np.float32); wt = lambda k, p: I[k] + next(x[1] for x in WD[k] if x[0].lower().startswith(p))
for k in I: x = wavfile.read(f"v/{k}.wav")[1].astype(np.float32) / 32768; a = int(I[k] * SR); e = min(N, a + len(x)); v[a:e] += x[:e - a]
wavfile.write("voz_unica.wav", SR, (v * .9 / np.abs(v).max() * 32767).astype(np.int16)); M = Som("voz_unica.wav", DT)
M.trilha("Carefree"); M.trilha("Hyperfun", ss=0, de=I["q4"] - .3)
M.ev("lorota_vinheta", .05); M.pulo(wt("ini", "onça")); M.aparece(wt("ini", "resto")); M.aparece(wt("ini", "cinco")); M.ev("lorota_bipe", wt("ini", "três")); M.ev("riser", wt("ini", "valendo")); M.ev("boom", wt("ini", "valendo") + .02)
for i in range(1, 6):
    q, r = f"q{i}", I[f"r{i}"]; M.troca(I[q] - .2); M.ev("lorota_bolha" if i % 2 else "pop", I[q] + .55); (M.pensar(r - 3, 3) if i != 4 else (M.abafa(r - 3, r - .05), [M.ev("tique", r - 3 + x, 0) for x in (0, 1, 2, 2.5)], M.ev("riser_suspense", r - .05, -6))); (M.revela(r, forte=i == 5) if i != 4 else (M.drop(r), M.ev("boom", r + .03, -7), M.ev("ding", r + .24, 0)))
M.ev("lorota_vento", I["r1"] + .35)                     # papagaio vai embora
M.ev("swish_1", I["r2"] + .1); M.pulo(I["r2"] + .6)      # folhas voam, mico cai
M.ev("carimbo", wt("r3", "votado") + .7); M.ev("camera_click", wt("r3", "só") + .1)
M.pulo(I["r4"] + 1.05); M.aparece(wt("r4", "beija"))
M.ev("lorota_bolha", wt("r5", "nasce")); M.ev("swipe_rapido", wt("r5", "depois") + .2)
M.ev("batida_grave_2", I["q5"] + .1, -3)                 # apaga a luz
M.troca(I["fim"] - .2); M.ev("brilho", wt("fim", "nota")); M.pulo(wt("fim", "capivara")); M.ev("pop", wt("fim", "caramelo")); M.ev("ding", wt("fim", "comenta"))
M.render("mixn.wav"); print(M.relatorio())
if len(sys.argv) < 2: subprocess.run("printf \"file 'p0.mp4'\\nfile 'p1.mp4'\\n\" > l.txt; ffmpeg -loglevel error -y -f concat -i l.txt -i mixn.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -maxrate 10M -bufsize 20M -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4", shell=True, check=True)
