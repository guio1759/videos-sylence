import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("O rio mais longo do mundo... pode ser brasileiro! Rankeei os dez maiores rios do planeta.", 1.10),
 ("Décimo: o Amur. Quatro mil, quatrocentos e quarenta e quatro quilômetros, separando a Rússia da China!", 1.14),
 ("Nono: o Congo. É o rio mais profundo do mundo, com mais de duzentos metros!", 1.12),
 ("Oitavo: o Paraná, o nosso! Quatro mil, oitocentos e oitenta quilômetros, e é nele que fica Itaipu!", 1.12),
 ("Sétimo: o Ob. Cinco mil, quatrocentos e dez quilômetros, e ele passa metade do ano congelado!", 1.14),
 ("Sexto: o Rio Amarelo. Ganhou esse nome por causa da lama que ele carrega!", 1.12),
 ("Quinto: o Ienissei. Cinco mil, quinhentos e quarenta quilômetros, cortando a Sibéria inteira!", 1.14),
 ("Quarto: o Mississippi. Quase seis mil quilômetros! E segura aí, que o top três é briga de gigante.", 1.10),
 ("Terceiro: o Yangtzé. Seis mil e trezentos quilômetros, e nele está a maior usina do mundo, a Três Gargantas!", 1.12),
 ("Segundo: o Amazonas. Seis mil e quatrocentos quilômetros... mas tem cientista que jura que ele é o maior de todos!", 1.06),
 ("E o número um... o Nilo! Seis mil, seiscentos e cinquenta quilômetros, atravessando onze países!", 1.02),
 ("Nilo ou Amazonas: qual é o maior de verdade? Comenta aí, e segue o Rankeado BR!", 1.10),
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
    durs.append(round(d + 0.35, 3))
print(durs, round(sum(durs), 1))
json.dump(durs, open("durs.json", "w"))
json.dump([t for t, _ in LINES], open("lines.json", "w"), ensure_ascii=False)
