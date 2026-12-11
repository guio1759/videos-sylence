import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("Qual é o aeroporto mais movimentado do mundo? Aposto que você vai errar! Os dez aeroportos mais movimentados do planeta!", 1.33),
 ("Décimo: Denver, nos Estados Unidos. Oitenta e dois milhões de passageiros em um ano!", 1.43),
 ("Nono: Guangzhou, na China. Oitenta e três milhões e meio!", 1.43),
 ("Oitavo: Istambul. Antes da pandemia era o vigésimo oitavo... hoje, oitenta e quatro milhões!", 1.43),
 ("Sétimo: Londres Heathrow. Oitenta e quatro milhões e meio: o maior da Europa!", 1.43),
 ("Sexto: Chicago O'Hare. Oitenta e quatro milhões e oitocentos mil, e o campeão mundial de pousos e decolagens!", 1.43),
 ("Quinto: Xangai Pudong. Oitenta e cinco milhões! Foi o que mais subiu: do décimo pro quinto lugar!", 1.43),
 ("Quarto: Dallas Fort Worth. Oitenta e cinco milhões e setecentos mil, num aeroporto maior que a ilha de Manhattan!", 1.43),
 ("Terceiro: Tóquio Haneda. Noventa e um milhões e setecentos mil: o mais movimentado da Ásia!", 1.43),
 ("Segundo: Dubai! Noventa e cinco milhões, e o campeão absoluto de voos internacionais!", 1.35),
 ("E o primeiro... Atlanta, nos Estados Unidos! Cento e seis milhões de passageiros! Mais de duzentas e noventa mil pessoas POR DIA!", 1.32),
 ("E o Brasil? Guarulhos é o número um da América Latina, com quarenta e sete milhões... nem METADE de Atlanta!", 1.33),
 ("Você chutava Dubai ou Atlanta? Comenta aí! E segue o Rankeado BR!", 1.35),
]
AF = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
      "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,"
      "highpass=f=80,equalizer=f=3000:t=q:w=1:g=3,equalizer=f=150:t=q:w=1:g=2,"
      "acompressor=ratio=3:threshold=-20dB:attack=5:release=80")
durs = []
for i, (t, r) in enumerate(LINES):
    raw = f"raw_{i:02d}.wav"
    open(raw, "wb").write(gvoz.synth_chunk(t, "Sadaltager", r))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", AF, "-ar", "44100", "-ac", "1", f"v_{i:02d}.wav"], check=True)
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"v_{i:02d}.wav"]))
    durs.append(round(round((d + 0.28) * 30) / 30, 4))
print(durs, round(sum(durs), 1))
json.dump(durs, open("durs.json", "w"))
json.dump([t for t, _ in LINES], open("lines.json", "w"), ensure_ascii=False)
