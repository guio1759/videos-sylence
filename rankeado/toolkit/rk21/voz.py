import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("O Titanic já foi o MAIOR navio do mundo... e hoje não chega nem a um quinto do número um! Dez navios que já foram o maior do mundo!", 1.4),
 ("Décimo: Great Eastern. Dezenove mil toneladas, e ninguém bateu por mais de quarenta anos!", 1.5),
 ("Nono: Lusitania. Trinta e dois mil toneladas... e foi afundado por um submarino.", 1.5),
 ("Oitavo: o Titanic. Quarenta e seis mil toneladas... e afundou na primeira viagem.", 1.5),
 ("Sétimo: Normandie. Setenta e nove mil toneladas, o orgulho da França... destruído por um incêndio.", 1.5),
 ("Sexto: Queen Elizabeth. Oitenta e quatro mil toneladas, e segurou o recorde por cinquenta e seis anos!", 1.5),
 ("Quinto: Carnival Destiny. O primeiro a passar de cem mil toneladas!", 1.5),
 ("Quarto: Voyager of the Seas. Cento e trinta e sete mil, com pista de PATINAÇÃO no gelo!", 1.5),
 ("Terceiro: Queen Mary 2. Cento e quarenta e nove mil: o maior transatlântico já construído!", 1.48),
 ("Segundo: Oasis of the Seas. Duzentas e vinte e cinco mil toneladas, com um parque de árvores de verdade lá dentro!", 1.46),
 ("E o primeiro... Icon of the Seas! Quase duzentas e cinquenta mil toneladas! Leva até sete mil e seiscentos passageiros!", 1.4),
 ("Cabem mais de CINCO Titanics dentro dele! E nem tá sozinho: os irmãos Star e Legend of the Seas têm o mesmo tamanho.", 1.42),
 ("Titanic ou Icon: em qual você embarcava? Comenta e segue o Rankeado BR!", 1.42),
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
