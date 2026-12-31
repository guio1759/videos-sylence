# python3 filme.py tempos ; python3 filme.py 0 2 & python3 filme.py 1 2 ; python3 mix.py -> final.mp4
import json, subprocess, sys, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from som_rankeado import Som, credito_tela
from scipy.io import wavfile
SR = 44100; T = json.load(open("tempo.json")); I, DT = T["ini"], T["dur"]; WD = json.load(open("words.json")); Q = json.load(open("tempos.json")); N = int(DT * SR); v = np.zeros(N, np.float32); wt = lambda k, p, f=0: I[k] + next(x[1 + f] for x in WD[k] if x[0].lower().startswith(p)); S = Q["SEAM"]; TN = Q["TN"]
for k in I: x = wavfile.read(f"v/{k}.wav")[1].astype(np.float32) / 32768; a = int(I[k] * SR); e = min(N, a + len(x)); v[a:e] += x[:e - a]
wavfile.write("voz_unica.wav", SR, (v * .9 / np.abs(v).max() * 32767).astype(np.int16)); M = Som("voz_unica.wav", DT)
M.trilha("Spazzmatica_Polka"); M.trilha("Run_Amok", de=S[7])      # 2ª trilha entra na reta final (3ª posição)
M.ev("lorota_vinheta", .05); M.ev("explosao", .3, -7); M.ev("estouro_curto", .75, -6); M.ev("lorota_bolha", Q["TDEZ"]); M.ev("swipe_rapido", wt("ini", "décima")); M.troca(Q["TBR"] - .35); M.ev("tique", Q["TAC"] - .1); M.ev("explosao", Q["TAC"] + .3, -2)
BAT = ("batida_media_1", "tambor_impacto", "bass_hit", "batida_media_3")
for i, k in enumerate(TN):       # viagem + batida quando o nome estoura em fogos
    if i: M.troca(S[i] + .25)
    M.revela(TN[k], forte=False); M.evs[-2] = (TN[k], BAT[i % 4], -1); i % 2 and M.evs.pop()
M.pulo(wt("p10", "vilarejo")); M.ev("gongo", wt("p9", "sino"), -3); M.ev("toque_madeira_1", wt("p8", "crocodilo"), 0)
M.ev("estouro_curto", TN["p6"] + .55, -5); M.ev("lorota_nariz_3", wt("p4", "entorta")); M.ev("explosao", wt("p3", "fogos"), -6)
M.troca(S[9] + .25); M.pensar(I["p1"] - 2.4, 2.4); M.revela(Q["TEX"] + .06, forte=True); M.evs[-3] = (Q["TEX"] + .06, "explosao", 0)
M.ev("lorota_vento", Q["TEX"] + 1.3); M.carimba(Q["TNAT"])
M.troca(S[10] + .25); M.ev("pop", wt("vir", "noronha")); M.ev("batida_media_1", wt("vir", "noite") + .12, -3); M.ev("lorota_bolha", wt("vir", "acre") - .4); M.ev("ding", wt("vir", "acre") + .08)
M.troca(S[11] + .25); M.aparece(wt("fim", "ano")); M.ev("ding", wt("fim", "comenta")); M.ev("explosao", DT - .85, -6)
M.render("mixn.wav"); print(M.relatorio()); open("l.txt", "w").write("file 'p0.mp4'\nfile 'p1.mp4'\n")
if "som" in sys.argv: sys.exit()
subprocess.run("ffmpeg -loglevel error -y -f concat -safe 0 -i l.txt -i mixn.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -maxrate 9M -bufsize 18M -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4", shell=True, check=True)
