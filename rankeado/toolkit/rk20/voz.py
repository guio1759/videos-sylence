import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("O maior avião do mundo NÃO é o A380... e nunca levou passageiro! Os dez aviões de maior asa do mundo!", 1.34),
 ("Décimo: Airbus A350. Sessenta e cinco metros de asa!", 1.45),
 ("Nono: C-5 Galaxy. Sessenta e oito metros, e carrega tanque de guerra!", 1.45),
 ("Oitavo: Boeing 747-8. Sessenta e oito metros, o jumbo mais comprido!", 1.45),
 ("Sétimo: o B-36, bombardeiro dos anos quarenta. Setenta metros e dez motores!", 1.45),
 ("Sexto: Boeing 777X. Setenta e dois metros, e a ponta da asa DOBRA!", 1.45),
 ("Quinto: Antonov An-124. Setenta e três metros de puro cargueiro!", 1.45),
 ("Quarto: Airbus A380. Oitenta metros: o maior de passageiros, com dois andares!", 1.45),
 ("Terceiro: Antonov An-225, o Mriya. Oitenta e oito metros! Era único... e foi destruído na guerra.", 1.42),
 ("Segundo: o Hughes H-4. Noventa e oito metros, feito de MADEIRA... e voou uma única vez!", 1.4),
 ("E o primeiro... Stratolaunch Roc! Cento e dezessete metros! Duas fuselagens e seis motores de jumbo!", 1.34),
 ("Um campo de futebol oficial tem cento e cinco metros. A asa dele passa de um gol ao outro! E não leva gente: lança foguete!", 1.38),
 ("A380 ou Stratolaunch: qual você queria ver de perto? Comenta e segue o Rankeado BR!", 1.4),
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
