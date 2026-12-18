import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("A praia mais longa do mundo é BRASILEIRA... e não fica no Nordeste! O top dez do planeta!", 1.46),
 ("Décimo: Tróia, em Portugal. Sessenta e cinco quilômetros: dá dezesseis Copacabanas!", 1.5),
 ("Nono: Playa Novillero, no México. Oitenta e dois quilômetros: a maior da América do Norte!", 1.5),
 ("Oitavo: Ninety Mile Beach, na Nova Zelândia. Oitenta e oito quilômetros, e ela é oficialmente uma estrada!", 1.5),
 ("Sétimo: a Grand Strand, nos Estados Unidos. Noventa e sete quilômetros de praia na Carolina do Sul!", 1.5),
 ("Sexto: o Istmo da Curlândia, entre Lituânia e Rússia. Noventa e oito quilômetros, e dunas gigantes!", 1.5),
 ("Quinto: Padre Island, no Texas. Cento e cinco quilômetros na ilha-barreira mais longa do mundo!", 1.5),
 ("Quarto: Cox's Bazar, em Bangladesh. Cento e vinte quilômetros: a praia mais longa da Ásia!", 1.5),
 ("Terceiro: a Ninety Mile Beach da Austrália. Cento e cinquenta e um quilômetros de areia!", 1.48),
 ("Segundo: Eighty Mile Beach, também na Austrália. Duzentos e vinte quilômetros, quase deserta!", 1.46),
 ("E a primeira... é a Praia do Cassino, no Rio Grande do Sul! Duzentos e cinquenta e quatro quilômetros, recorde no Guinness: sessenta e três Copacabanas!", 1.42),
 ("Ela vai do Cassino até o Chuí, na fronteira com o Uruguai. Dá pra andar de carro na areia... e tem um NAVIO encalhado lá desde mil novecentos e setenta e seis!", 1.48),
 ("Cassino ou Copacabana: em qual você passava o verão? Comenta e segue o Rankeado BR!", 1.46),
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
