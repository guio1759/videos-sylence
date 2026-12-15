import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("A maior cidade do Brasil NÃO é São Paulo... e cabem cento e cinco São Paulos dentro dela! As dez maiores cidades do Brasil em tamanho!", 1.4),
 ("Décimo: Lábrea, no Amazonas. Sessenta e oito mil quilômetros quadrados: maior que a Lituânia!", 1.48),
 ("Nono: Jutaí, no Amazonas. Sessenta e nove mil: maior que o Sri Lanka!", 1.48),
 ("Oitavo: Almeirim, no Pará. Setenta e três mil: maior que a Irlanda!", 1.48),
 ("Sétimo: Atalaia do Norte, na fronteira com o Peru. Setenta e seis mil: maior que o Panamá!", 1.48),
 ("Sexto: São Félix do Xingu, no Pará. Oitenta e quatro mil: maior que a Áustria!", 1.48),
 ("Quinto: Tapauá, no Amazonas. Quase oitenta e cinco mil: maior que a República Tcheca!", 1.48),
 ("Quarto: Oriximiná, no Pará. Cento e oito mil: maior que a Islândia!", 1.46),
 ("Terceiro: São Gabriel da Cachoeira, na Cabeça do Cachorro. Cento e nove mil: maior que a Coreia do Sul!", 1.46),
 ("Segundo: Barcelos, no Amazonas. Cento e vinte e dois mil: maior que a Coreia do NORTE!", 1.44),
 ("E a primeira... Altamira, no Pará! Cento e cinquenta e nove mil quilômetros quadrados! Maior que a Grécia!", 1.4),
 ("E mais: cabem o Rio de Janeiro, o Espírito Santo, Alagoas, Sergipe e o Distrito Federal, JUNTOS, dentro dela!", 1.42),
 ("Você já tinha ouvido falar de Altamira? Sim ou não? Comenta e segue o Rankeado BR!", 1.42),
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
