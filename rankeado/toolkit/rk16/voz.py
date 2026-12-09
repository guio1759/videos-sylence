import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("Existe lua MAIOR que um planeta... e a nossa Lua nem chega no pódio! As dez maiores luas do sistema solar!", 1.33),
 ("Décima: Oberon, lua de Urano. Mil quinhentos e vinte e três quilômetros!", 1.37),
 ("Nona: Reia, de Saturno. Mil quinhentos e vinte e sete: quase empatada!", 1.37),
 ("Oitava: Titânia, a maior lua de Urano. Mil quinhentos e setenta e oito!", 1.37),
 ("Sétima: Tritão, de Netuno. Gira ao contrário do planeta: deve ser um astro capturado!", 1.37),
 ("Sexta: Europa, de Júpiter. Esconde um oceano inteiro debaixo do gelo!", 1.37),
 ("Quinta: a nossa Lua! Três mil quatrocentos e setenta e cinco quilômetros: nem cobre o Brasil de ponta a ponta!", 1.35),
 ("Quarta: Io, de Júpiter. O lugar com mais vulcões ativos do sistema solar!", 1.37),
 ("Terceira: Calisto, de Júpiter. Quase do tamanho de Mercúrio, e lotada de crateras!", 1.37),
 ("Segunda: Titã, de Saturno. Tem atmosfera mais grossa que a da Terra, e lagos de metano!", 1.37),
 ("E a primeira: Ganimedes, de Júpiter! Cinco mil, duzentos e sessenta e oito quilômetros: mais largo que o Brasil inteiro!", 1.33),
 ("Agora a virada: Mercúrio, que é um PLANETA, tem quatro mil, oitocentos e setenta e nove. Ganimedes e Titã são maiores que um planeta!", 1.32),
 ("Ganimedes devia virar planeta? Comenta SIM ou NÃO! E segue o Rankeado BR!", 1.37),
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
