import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("Salvador foi a primeira capital do Brasil... mas NÃO é a capital mais antiga do país!", 1.45),
 ("Décimo: Manaus, de mil seiscentos e sessenta e nove. Nasceu de um forte no meio da floresta!", 1.5),
 ("Nono: Belém, mil seiscentos e dezesseis. Também começou num forte: o Forte do Presépio!", 1.5),
 ("Oitavo: São Luís, mil seiscentos e doze, a única capital fundada pelos franceses!", 1.5),
 ("Sétimo: Natal, mil quinhentos e noventa e nove. E tem esse nome porque nasceu num dia vinte e cinco de dezembro!", 1.5),
 ("Sexto: João Pessoa, mil quinhentos e oitenta e cinco, onde o sol nasce primeiro nas Américas!", 1.5),
 ("Quinto: Rio de Janeiro, mil quinhentos e sessenta e cinco. Foi capital do Brasil por quase duzentos anos!", 1.5),
 ("Quarto: São Paulo, mil quinhentos e cinquenta e quatro. Começou como um colégio de padres jesuítas!", 1.5),
 ("Terceiro: Vitória, mil quinhentos e cinquenta e um. O nome veio de uma batalha vencida!", 1.5),
 ("Segundo: Salvador, mil quinhentos e quarenta e nove, a primeira capital do Brasil!", 1.5),
 ("E a mais antiga de todas é o RECIFE! Mil quinhentos e trinta e sete: doze anos antes de Salvador, e já quase quinhentos anos de história!", 1.45),
 ("E a mais nova? Palmas, no Tocantins, de mil novecentos e oitenta e nove: mais nova que muita gente que tá vendo isso!", 1.5),
 ("A sua capital entrou na lista? Comenta SIM ou NÃO, e segue o Rankeado BR!", 1.5),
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
