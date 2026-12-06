import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("No mapa, a Groenlândia parece do tamanho da África... mas o mapa mente! Essas são as dez maiores ilhas do mundo.", 1.2),
 ("Décimo: Ellesmere, no Canadá. Quase do tamanho do Paraná, e quase ninguém mora lá!", 1.22),
 ("Nono: a Grã-Bretanha, a ilha da Inglaterra, da Escócia e do País de Gales!", 1.22),
 ("Oitavo: a Ilha Vitória, também no Ártico canadense!", 1.22),
 ("Sétimo: Honshu, a maior ilha do Japão, com Tóquio e o Monte Fuji!", 1.22),
 ("Sexto: Sumatra, na Indonésia, com o maior lago vulcânico do mundo!", 1.22),
 ("Quinto: a Ilha de Baffin, no Canadá. Quase do tamanho da Bahia!", 1.22),
 ("Quarto: Madagascar... praticamente do tamanho de Minas Gerais!", 1.22),
 ("Terceiro: Bornéu, a única ilha dividida entre três países!", 1.22),
 ("Segundo: Nova Guiné, onde se falam cerca de mil línguas diferentes!", 1.22),
 ("E o número um... a Groenlândia! Dois milhões e cem mil quilômetros quadrados: um quarto do Brasil, e quase tudo coberto de gelo!", 1.16),
 ("Mas lembra do mapa? Na vida real, cabem catorze Groenlândias dentro da África!", 1.18),
 ("E aí, você achava que as duas eram do mesmo tamanho? Sim ou não? Comenta e segue o Rankeado BR!", 1.22),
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
