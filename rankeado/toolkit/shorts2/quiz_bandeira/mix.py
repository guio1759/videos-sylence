# python3 filme.py 0 2 & python3 filme.py 1 2 ; python3 mix.py -> final.mp4
import json, subprocess, sys, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from som_rankeado import Som, credito_tela
from scipy.io import wavfile
SR = 44100; T = json.load(open("tempo.json")); I, V, DT = T["ini"], T["vd"], T["dur"]; WD = json.load(open("words.json")); N = int(DT * SR); v = np.zeros(N, np.float32); wt = lambda k, p: I[k] + next(x[1] for x in WD[k] if x[0].lower().startswith(p))
for k in I: x = wavfile.read(f"v/{k}.wav")[1].astype(np.float32) / 32768; a = int(I[k] * SR); e = min(N, a + len(x)); v[a:e] += x[:e - a]
wavfile.write("voz_unica.wav", SR, (v * .9 / np.abs(v).max() * 32767).astype(np.int16)); M = Som("voz_unica.wav", DT)
F1, F2 = "Fluffing_a_Duck", "Scheming_Weasel_faster"; open("credito.txt", "w").write(credito_tela(F1, F2)); 
if "credito" in sys.argv: sys.exit()
M.trilha(F1); M.trilha(F2, de=I["q4"] - .1)
M.ev("lorota_vinheta", .05); M.ev("swish_1", .42); M.ev("carimbo", 1.45)                    # peças da bandeira abrem e batem
M.pulo(wt("ini", "eu")); M.aparece(wt("ini", "cinco") - .05); M.ev("swipe_rapido", wt("ini", "três") - .05); M.ev("boom", wt("ini", "valendo"))
for i in range(5):
    q, r = f"q{i + 1}", f"r{i + 1}"; M.troca(I[q] - .1) if i else M.ev("whoosh_grave", I[q] - .02, 3); M.pensar(I[r] - 3, 3); M.revela(I[r], forte=i == 4)
    M.evs[-3 if i == 4 else -2] = (I[r], ("batida_media_1", "tambor_impacto", "bass_hit", "batida_media_3", "batida_grave_2")[i], 0 if i == 4 else -1)
M.aparece(wt("q1", "sobe")); M.pulo(wt("q1", "desce")); M.ev("swish_1", I["r1"] + .72)       # a faixa errada gira e conserta
M.ev("brilho", I["r2"] + 1.4); M.aparece(wt("r2", "distrito"))
for p in ("preto", "azul", "verde"): M.aparece(wt("q3", p) - .06)
M.ev("lorota_bolha", I["r3"] + .5)
M.aparece(I["q4"] + 1.3); M.pulo(I["r4"] + .1); M.ev("pop", wt("r4", "distrito") - .05)
M.aparece(wt("q5", "noite")); M.ev("swipe_rapido", wt("r5", "oito")); M.carimba(wt("r5", "proclam"))
M.troca(I["fim"] - .1); M.aparece(wt("fim", "comenta")); M.ev("ding", wt("fim", "quantas"))
M.render("mixn.wav"); print(M.relatorio()); open("l.txt", "w").write("file 'p0.mp4'\nfile 'p1.mp4'\n")
subprocess.run("ffmpeg -loglevel error -y -f concat -safe 0 -i l.txt -i mixn.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -maxrate 12M -bufsize 24M -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4", shell=True, check=True)
