# som novo (som_rankeado): modelo para QUIZ
import json, subprocess, sys, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from som_rankeado import Som
from scipy.io import wavfile
SR = 44100; T = json.load(open("tempo.json")); I, V, DT = T["ini"], T["vd"], T["dur"]; WD = json.load(open("words.json")); N = int(DT * SR); v = np.zeros(N, np.float32); wt = lambda k, p: I[k] + next(x[1] for x in WD[k] if x[0].lower().startswith(p))
for k in I: x = wavfile.read(f"v/{k}.wav")[1].astype(np.float32) / 32768; a = int(I[k] * SR); e = min(N, a + len(x)); v[a:e] += x[:e - a]
wavfile.write("voz_unica.wav", SR, (v * .9 / np.abs(v).max() * 32767).astype(np.int16)); M = Som("voz_unica.wav", DT)
M.trilha("Monkeys_Spinning_Monkeys"); M.trilha("Scheming_Weasel_faster", ss=0, de=I["q4"])
M.ev("lorota_vinheta", .05)
for t in (.5, 1.4): M.pulo(t)
c = wt("ini", "cinco"); [M.aparece(c + i * .4) for i in range(3)]; M.susto(wt("ini", "três")); M.ev("riser", wt("ini", "valendo")); M.ev("boom", wt("ini", "valendo") + .02)
for i, k in enumerate(["q1", "q2", "q3", "q4", "q5"]):
    r = f"r{i + 1}"; M.troca(I[k] - .1); M.pensar(I[r] - 3, 3); M.revela(I[r], forte=(i == 4)); M.aparece(I[r] + 1.15)
M.troca(I["q2"] + .85); M.ev("glitch_1", I["q4"] + .1)
for w in ("feijão", "cebola", "dendê", "camarão"): M.aparece(wt("q3", w) + .2)
M.aparece(wt("q5", "dessas")); M.carimba(wt("r4", "candidato")); M.troca(I["fim"] - .1); M.aparece(wt("fim", "biscoito")); M.pulo(wt("fim", "bolacha")); M.ev("ding", wt("fim", "comenta"))
M.render("mixn.wav"); print(M.relatorio())
subprocess.run("ffmpeg -loglevel error -y -i video.mp4 -i mixn.wav -map 0:v -map 1:a -c:v libx264 -crf 21 -maxrate 9M -bufsize 18M -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest final2.mp4", shell=True, check=True)
