import sys, json, subprocess
sys.path.insert(0, "/home/claude/vs/toolkit/common")
import gvoz
LINES = [
 ("Cada parque desses é MAIOR que um país inteiro... e o número um, você nunca ouviu falar!", 1.45),
 ("Décimo: Serra do Divisor, no Acre. Maior que Trinidad e Tobago!", 1.5),
 ("Nono: Jamanxim, no Pará. Cabem três Luxemburgos lá dentro!", 1.5),
 ("Oitavo: Acari, no Amazonas. Maior que Brunei, o país do sultão!", 1.5),
 ("Sétimo: Campos Amazônicos. Maior que o Chipre!", 1.5),
 ("Sexto: Parque Nacional da Amazônia, no Pará. Maior que o Líbano!", 1.5),
 ("Quinto: Mapinguari, que tem nome de monstro do folclore! Maior que o Timor-Leste!", 1.5),
 ("Quarto: Juruena, quase vinte mil quilômetros quadrados. Maior que o Kuwait!", 1.5),
 ("Terceiro: Pico da Neblina, onde fica o ponto mais alto do Brasil. Maior que a Eslovênia!", 1.5),
 ("Segundo: Jaú, no Amazonas, patrimônio da humanidade. Maior que El Salvador!", 1.5),
 ("E o número um: Montanhas do Tumucumaque, no Amapá! Trinta e oito mil quilômetros quadrados: maior que a BÉLGICA! É o maior parque de floresta tropical do mundo!", 1.45),
 ("E o mais famoso, o Iguaçu? Nem entra no top dez: é mais de vinte vezes menor que o Tumucumaque!", 1.5),
 ("Você já visitou algum parque nacional? Comenta SIM ou NÃO, e segue o Rankeado BR!", 1.5),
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
