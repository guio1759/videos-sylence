import sys, json, subprocess
sys.path.insert(0, "/home/claude/vs/toolkit/common")
import gvoz
LINES = [
 ("Hoje é Natal! E o Cristo Redentor NÃO é a maior estátua religiosa do Brasil... nem chega no pódio!", 1.45),
 ("Décimo: Cristo Luz, em Balneário Camboriú. Trinta e três metros, e à noite ele acende!", 1.5),
 ("Nono: o Buda gigante de Ibiraçu, no Espírito Santo. Trinta e cinco metros!", 1.5),
 ("Oitavo: Cristo Rei, em Colatina, também no Espírito Santo. Trinta e cinco e meio!", 1.5),
 ("Sétimo: Frei Bruno, em Joaçaba, Santa Catarina. Trinta e sete metros!", 1.5),
 ("Sexto: o Cristo Redentor! Trinta e oito metros com o pedestal. O mais famoso do mundo... só em sexto!", 1.5),
 ("Quinto: o Cristo de Elói Mendes, em Minas Gerais. Trinta e nove e meio!", 1.5),
 ("Quarto: Cristo Protetor, em Encantado, no Rio Grande do Sul. Quarenta e três e meio, e de braços mais abertos que o Redentor!", 1.5),
 ("Terceiro: Nossa Senhora Aparecida, toda de aço inox, em Aparecida. Cinquenta metros!", 1.5),
 ("Segundo: Nossa Senhora de Fátima, no Crato, Ceará. Cinquenta e quatro metros, inaugurada em dois mil e vinte e cinco!", 1.5),
 ("E o número um: Santa Rita de Cássia, em Santa Cruz, no sertão do Rio Grande do Norte! Cinquenta e seis metros: quase um Redentor e meio!", 1.45),
 ("E o Nordeste ficou com as duas maiores! Só o Ceará tem pelo menos oito santos gigantes.", 1.5),
 ("Qual você queria visitar: Cristo Redentor ou Santa Rita? Comenta aqui, e feliz Natal do Rankeado BR!", 1.5),
]
AF = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
      "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,"
      "highpass=f=80,equalizer=f=3000:t=q:w=1:g=3,equalizer=f=150:t=q:w=1:g=2,"
      "acompressor=ratio=3:threshold=-20dB:attack=5:release=80")
only = [int(x) for x in sys.argv[1:]]
try: durs = json.load(open("durs.json"))
except Exception: durs = [0] * len(LINES)
for i, (t, r) in enumerate(LINES):
    if only and i not in only: continue
    raw = f"raw_{i:02d}.wav"
    open(raw, "wb").write(gvoz.synth_chunk(t, "Sadaltager", r))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", AF, "-ar", "44100", "-ac", "1", f"v_{i:02d}.wav"], check=True)
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"v_{i:02d}.wav"]))
    durs[i] = round(round((d + 0.28) * 30) / 30, 4)
print(durs, round(sum(durs), 1))
json.dump(durs, open("durs.json", "w"))
json.dump([t for t, _ in LINES], open("lines.json", "w"), ensure_ascii=False)
