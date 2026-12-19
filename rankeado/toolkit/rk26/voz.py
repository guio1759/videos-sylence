import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("Essas dez cidades ficam MAIS ALTO que o Pico da Neblina, o ponto mais alto do Brasil! Sobe no teleférico!", 1.52),
 ("Décimo: Shangri-La, na China. Três mil cento e sessenta metros, e o nome veio de um livro!", 1.57),
 ("Nono: Cusco, no Peru. Quase três mil e quatrocentos metros: era a capital do Império Inca!", 1.57),
 ("Oitavo: La Paz, na Bolívia. Três mil seiscentos e quarenta metros: a sede de governo mais alta do mundo!", 1.57),
 ("Sétimo: Lhasa, no Tibete. Três mil seiscentos e cinquenta e oito metros, aos pés do Palácio de Potala!", 1.57),
 ("Sexto: Oruro, na Bolívia. Três mil e setecentos metros, e um carnaval que é patrimônio da UNESCO!", 1.57),
 ("Quinto: Puno, no Peru. Três mil oitocentos e dezenove metros, na beira do Lago Titicaca!", 1.57),
 ("Quarto: Juliaca, também no Peru. Três mil oitocentos e vinte e cinco metros, a cidade dos ventos!", 1.57),
 ("Terceiro: Shigatse, no Tibete. Três mil oitocentos e trinta e seis metros: a segunda maior cidade tibetana!", 1.55),
 ("Segundo: Potosí, na Bolívia. Quatro mil e noventa metros, e uma montanha de PRATA que enriqueceu a Espanha!", 1.52),
 ("E a primeira... é El Alto, na Bolívia! Quatro mil cento e cinquenta metros e mais de um milhão de pessoas!", 1.42),
 ("Pra ir até La Paz, o povo usa o maior teleférico urbano do mundo! E o vilarejo La Rinconada, no Peru, fica ainda mais alto: cinco mil e cem metros!", 1.55),
 ("Você aguentaria morar a quatro mil metros? Sim ou não? Comenta e segue o Rankeado BR!", 1.52),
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
