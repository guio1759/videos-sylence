import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("Cada estado desse top dez é maior que um PAÍS inteiro! Os dez maiores estados do Brasil!", 1.33),
 ("Décimo: Tocantins. Duzentos e setenta e sete mil quilômetros quadrados: maior que o Reino Unido!", 1.37),
 ("Nono: Rio Grande do Sul. Duzentos e oitenta e um mil: maior que a Nova Zelândia!", 1.37),
 ("Oitavo: Maranhão. Trezentos e vinte e nove mil: maior que a Itália inteira!", 1.37),
 ("Sétimo: Goiás. Trezentos e quarenta mil: maior que o Vietnã!", 1.37),
 ("Sexto: Mato Grosso do Sul. Trezentos e cinquenta e sete mil: cabe uma Alemanha, quase certinha!", 1.37),
 ("Quinto: Bahia. Quinhentos e sessenta e quatro mil: maior que a Espanha!", 1.37),
 ("Quarto: Minas Gerais. Quinhentos e oitenta e seis mil: maior que a França!", 1.37),
 ("Terceiro: Mato Grosso. Novecentos e três mil: maior que o Chile!", 1.37),
 ("Segundo: Pará. Um milhão, duzentos e quarenta e cinco mil: maior que a Colômbia!", 1.35),
 ("E o primeiro: Amazonas! Um milhão, quinhentos e cinquenta e oito mil quilômetros quadrados: maior que o Peru!", 1.33),
 ("Agora a virada: junta o Sul INTEIRO com o Sudeste INTEIRO... e o Amazonas, sozinho, ainda é maior!", 1.3),
 ("Seu estado entrou no top dez? Comenta SIM ou NÃO, e o nome do seu estado! Segue o Rankeado BR!", 1.37),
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
