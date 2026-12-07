import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("O maior lago do mundo se chama mar... e dois lagos dessa lista são, na verdade, um só! Os dez maiores lagos do mundo.", 1.28),
 ("Décimo: Grande Lago do Escravo, no Canadá. Seiscentos e catorze metros de fundo!", 1.3),
 ("Nono: Lago Malawi, o recordista de espécies de peixe!", 1.3),
 ("Oitavo: Grande Lago do Urso, o maior inteirinho dentro do Canadá!", 1.3),
 ("Sétimo: Baikal, na Rússia. O mais fundo do mundo: mil seiscentos e quarenta e dois metros!", 1.3),
 ("Sexto: Tanganica, o lago de água doce mais comprido do planeta!", 1.3),
 ("Quinto: Lago Michigan, todinho nos Estados Unidos!", 1.3),
 ("Quarto: Lago Huron... guarda esse nome!", 1.3),
 ("Terceiro: Lago Vitória, o maior da África, onde nasce o Nilo!", 1.3),
 ("Segundo: Lago Superior, o maior de água doce... pelo menos no papel!", 1.3),
 ("Porque Huron e Michigan são ligados e têm o mesmo nível de água. Pra ciência, é um lago só: cento e dezessete mil quilômetros quadrados!", 1.27),
 ("E o número um... o Mar Cáspio! Chamam de mar, mas é um lago: mais de trezentos e setenta mil quilômetros quadrados de água salgada. Maior que o Mato Grosso do Sul!", 1.22),
 ("E aí, o Cáspio é lago ou é mar? Comenta: lago ou mar! E segue o Rankeado BR!", 1.28),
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
