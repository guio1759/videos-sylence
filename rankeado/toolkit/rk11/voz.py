import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("O maior deserto do mundo não é o Saara... e nele cabe mais de um Brasil e meio!", 1.22),
 ("Décimo: a Grande Bacia, nos Estados Unidos. Quatrocentos e noventa mil quilômetros quadrados!", 1.22),
 ("Nono: o Deserto Sírio. Meio milhão, entre a Síria, a Jordânia e o Iraque!", 1.22),
 ("Oitavo: o Grande Vitória, na Austrália, cheio de lagos de sal!", 1.22),
 ("Sétimo: a Patagônia, aqui do lado, na Argentina! Puro vento e frio!", 1.22),
 ("Sexto: o Kalahari. Quase um milhão de quilômetros quadrados, e tem girafa!", 1.22),
 ("Quinto: o Gobi, onde acharam ovos de dinossauro!", 1.22),
 ("Quarto: a Arábia. Dois milhões e trezentos mil! E segura, que o top três é outro nível.", 1.22),
 ("Terceiro: o Saara! Maior que o Brasil inteiro... e é só o terceiro!", 1.22),
 ("Segundo: o Ártico! Deserto não é areia: é onde quase não chove nem neva.", 1.22),
 ("E o número um... a Antártida! Quatorze milhões de quilômetros quadrados de gelo!", 1.12),
 ("Você sabia que a Antártida é um deserto? Sim ou não? Comenta e segue o Rankeado BR!", 1.22),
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
    durs.append(round(d + 0.28, 3))
print(durs, round(sum(durs), 1))
json.dump(durs, open("durs.json", "w"))
json.dump([t for t, _ in LINES], open("lines.json", "w"), ensure_ascii=False)
