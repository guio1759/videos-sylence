import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("Itaipu NÃO é a maior usina do mundo... nem a segunda! As dez maiores hidrelétricas do planeta!", 1.4),
 ("Décimo: Xiangjiaba, na China. Seis vírgula quatro gigawatts: mais de três Angras!", 1.46),
 ("Nono: Grand Coulee, nos Estados Unidos. Seis vírgula oito: a maior usina dos Estados Unidos!", 1.46),
 ("Oitavo: Tucuruí, no Pará! Oito vírgula quatro gigawatts: a primeira brasileira da lista!", 1.46),
 ("Sétimo: Wudongde, na China. Dez vírgula dois gigawatts: cinco Angras!", 1.46),
 ("Sexto: Guri, na Venezuela. Também passa dos dez gigawatts, no rio Caroní!", 1.46),
 ("Quinto: Belo Monte, no Pará! Onze vírgula dois: a maior cem por cento brasileira!", 1.44),
 ("Quarto: Xiluodu, na China. Quase catorze gigawatts: sete Angras!", 1.44),
 ("Terceiro: ITAIPU, Brasil e Paraguai! Catorze gigawatts... e em dois mil e dezesseis bateu o RECORDE mundial de energia gerada num ano!", 1.42),
 ("Segundo: Baihetan, na China. Dezesseis gigawatts: ligada em dois mil e vinte e um, e já passou Itaipu!", 1.42),
 ("E a primeira... Três Gargantas, na China! Vinte e dois e meio gigawatts: onze Angras!", 1.38),
 ("Ela é tão grande que, segundo a NASA, deixou o dia da Terra um tiquinho mais longo! E o Brasil? Tem TRÊS no top dez!", 1.42),
 ("Itaipu ou Três Gargantas: qual você queria conhecer? Comenta e segue o Rankeado BR!", 1.42),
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
