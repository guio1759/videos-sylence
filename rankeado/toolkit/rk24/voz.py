import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("A árvore mais alta do mundo tem cento e dezesseis metros... e o endereço dela é SEGREDO! O top dez do planeta!", 1.46),
 ("Décimo: o abeto-nobre, nos Estados Unidos. Oitenta e nove vírgula nove metros: trinta andares!", 1.5),
 ("Nono: o eucalipto-manna, na Tasmânia, Austrália. Noventa e um metros!", 1.5),
 ("Oitavo: o eucalipto-azul, também na Tasmânia. Noventa e dois metros: parente do eucalipto do Brasil!", 1.5),
 ("Sétimo: o Centurion, mais um eucalipto. Noventa e seis metros, e sobreviveu a um incêndio!", 1.5),
 ("Sexto: a sequoia-gigante, na Califórnia. Noventa e seis metros, e é a MAIOR árvore do mundo em volume!", 1.5),
 ("Quinto: o Menara, em Bornéu. Quase noventa e oito metros: a árvore tropical mais alta do mundo!", 1.5),
 ("Quarto: o abeto-de-douglas, no Oregon. Noventa e nove metros e meio: quase cem!", 1.5),
 ("Terceiro: o espruce-de-sitka, na Califórnia. Cem metros, e só foi achado em dois mil e vinte e um!", 1.48),
 ("Segundo: um cipreste do Tibete. Cento e dois metros: a árvore mais alta da Ásia!", 1.46),
 ("E a primeira... Hyperion, uma sequoia-vermelha da Califórnia! Cento e dezesseis metros: quase trinta e nove andares!", 1.4),
 ("O lugar é secreto: chegar perto dá multa de cinco mil dólares! E o Brasil? O angelim-vermelho, da Amazônia: oitenta e oito metros e meio... décimo primeiro, por um metro e meio!", 1.48),
 ("Hyperion ou o angelim da Amazônia: qual você queria ver de perto? Comenta e segue o Rankeado BR!", 1.48),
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
