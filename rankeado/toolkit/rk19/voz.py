import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("O Cristo Redentor tem trinta metros... e não chega nem PERTO do top dez! As dez estátuas mais altas do mundo!", 1.3),
 ("Décima: a Grande Kannon de Kita no Miyako, no Japão. Oitenta e oito metros!", 1.42),
 ("Nona: Sendai Daikannon, também no Japão. Noventa e dois metros, toda branca!", 1.42),
 ("Oitava: o Grande Buda da Tailândia. Noventa e três metros, todo dourado!", 1.42),
 ("Sétima: a Mãe de Toda a Ásia, nas Filipinas. Noventa e oito metros: é uma imagem de Maria!", 1.42),
 ("Sexta: a Guanyin de Guishan, na China. Noventa e nove metros, cheia de braços dourados!", 1.42),
 ("Quinta: o Grande Buda de Ushiku, no Japão. Cem metros cravados, e dá pra subir por dentro!", 1.42),
 ("Quarta: a Estátua da Crença, na Índia. Cento e seis metros: o deus Shiva sentado!", 1.42),
 ("Terceira: Laykyun Sekkya, em Mianmar. Cento e dezesseis metros, com um Buda gigante deitado na frente!", 1.42),
 ("Segunda: o Buda do Templo da Primavera, na China. Cento e vinte e oito metros! Com a base, passa de duzentos!", 1.38),
 ("E a primeira... a Estátua da Unidade, na Índia! Cento e oitenta e dois metros! Quase o dobro da Estátua da Liberdade com pedestal!", 1.32),
 ("E o nosso Cristo? Trinta metros. Cabem SEIS Cristos Redentores empilhados na Estátua da Unidade!", 1.3),
 ("Qual você queria visitar: o Cristo ou a Estátua da Unidade? Comenta aí! E segue o Rankeado BR!", 1.35),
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
