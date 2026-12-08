import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("A maior cachoeira do mundo tá escondida onde ninguém imagina... Mas antes: as dez mais altas da Terra!", 1.28),
 ("Décima: Browne, Nova Zelândia. Oitocentos e trinta e seis metros: mais alta que o Burj Khalifa!", 1.32),
 ("Nona: James Bruce, Canadá. Oitocentos e quarenta!", 1.32),
 ("Oitava: Puukaôku, Havaí. Empatada!", 1.32),
 ("Sétima: Baláifossen, Noruega. Nem foto livre tem!", 1.32),
 ("Sexta: Vínufossen, Noruega. Água direto de uma geleira!", 1.32),
 ("Quinta: Yumbilla, Peru, no meio da selva amazônica!", 1.32),
 ("Quarta: Olôupena, Havaí. Só dá pra ver de barco ou helicóptero!", 1.32),
 ("Terceira: Tres Hermanas, Peru. Três quedas: Três Irmãs!", 1.32),
 ("Segunda: Tugela, África do Sul. Novecentos e quarenta e oito metros!", 1.32),
 ("E a primeira: Salto Ángel, Venezuela, vizinha do Brasil! Novecentos e setenta e nove metros: quase doze Cataratas do Iguaçu empilhadas!", 1.27),
 ("Mas a maior do mundo não tá na lista... ela fica debaixo do mar! Entre a Groenlândia e a Islândia, a água despenca três mil e quinhentos metros, com vinte vezes a vazão do rio Amazonas!", 1.24),
 ("Salto Ángel ou a cachoeira debaixo do mar: qual você queria ver? Comenta! E segue o Rankeado BR!", 1.3),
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
