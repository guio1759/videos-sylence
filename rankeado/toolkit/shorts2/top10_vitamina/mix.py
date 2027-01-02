# python3 filme.py tempos ; 0 2 & 1 2 ; python3 mix.py -> final.mp4   ("som" = só o áudio)
import json, subprocess, sys, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from som_rankeado import Som
from scipy.io import wavfile
SR = 44100; T = json.load(open("tempo.json")); I, DT = T["ini"], T["dur"]; WD = json.load(open("words.json")); Q = json.load(open("tempos.json")); N = int(DT * SR); v = np.zeros(N, np.float32); wt = lambda k, p, f=0: I[k] + next(x[1 + f] for x in WD[k] if x[0].lower().startswith(p)); SA, NM, NU, GA = (Q[k] for k in ("SA", "NOME", "NUM", "GAG"))
for k in I: x = wavfile.read(f"v/{k}.wav")[1].astype(np.float32) / 32768; a = int(I[k] * SR); e = min(N, a + len(x)); v[a:e] += x[:e - a]
wavfile.write("voz_unica.wav", SR, (v * .9 / np.abs(v).max() * 32767).astype(np.int16)); M = Som("voz_unica.wav", DT)
M.trilha("Merry_Go"); M.trilha("Scheming_Weasel_faster", de=SA["p3"])      # a 2ª entra no pódio
M.ev("lorota_vinheta", .05); M.troca(Q["TB"]); M.ev("lorota_nariz_3", Q["TB"] + .35); M.carimba(wt("ini", "fora")); M.troca(Q["TD"])
BAT = ("batida_media_1", "tambor_impacto", "bass_hit", "batida_media_3")
for i, k in enumerate(["p10", "p9", "p8", "p7", "p6", "p5", "p4", "p3", "p2"]):   # elevador sobe, sombra vira fruta (batida), piada rasga a tela
    M.troca(SA[k] + .2) if i % 2 else M.ev("swipe_rapido", SA[k] + .2); M.revela(NM[k]); M.evs[-2] = (NM[k], BAT[i % 4], -1); k not in ('p7', 'p4') and M.evs.pop()
P = {"p10": "lorota_nariz_2", "p9": "camera_click", "p8": "lorota_nariz_1", "p7": "swish_1", "p6": "lorota_bolha", "p5": "pop", "p4": "stinger_3", "p3": "whoosh_grave", "p2": "lorota_nariz_3"}
for k, n in P.items(): M.ev(n, GA[k] + .12)
M.troca(SA["chu"] + .2); M.pensar(Q["TR"] - 3, 3); M.revela(Q["TR"], forte=True)
M.troca(Q["TV"]); t3 = wt("vir", "três"); [M.ev(n, t3 - .1 + i * .5) for i, n in enumerate(("pop", "toque_madeira_1"))]; M.ev("ding", t3 + .95)
M.troca(Q["TF"]); M.aparece(wt("fim", "sim")); M.ev("batida_media_3", wt("fim", "nunca"), -3)
M.render("mixn.wav"); print(M.relatorio()); open("l.txt", "w").write("file 'p0.mp4'\nfile 'p1.mp4'\n")
if "som" in sys.argv: sys.exit()
subprocess.run("ffmpeg -loglevel error -y -f concat -safe 0 -i l.txt -i mixn.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -maxrate 9M -bufsize 18M -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4", shell=True, check=True)
