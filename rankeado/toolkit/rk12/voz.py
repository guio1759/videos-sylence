import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("As dez montanhas mais altas do mundo estão na zona da morte... e a maior de verdade nem está nessa lista!", 1.2),
 ("Décimo: o Annapurna, no Nepal. Oito mil e noventa e um metros, uma das mais perigosas do planeta!", 1.22),
 ("Nono: o Nanga Parbat, no Paquistão, apelidado de montanha assassina!", 1.22),
 ("Oitavo: o Manaslu, a montanha do espírito!", 1.22),
 ("Sétimo: o Dhaulagiri, que quer dizer montanha branca!", 1.22),
 ("Sexto: o Cho Oyu, a deusa turquesa, na fronteira com a China!", 1.22),
 ("Quinto: o Makalu, quase uma pirâmide perfeita!", 1.22),
 ("Quarto: o Lhotse, grudado no Everest. Oito mil quinhentos e dezesseis!", 1.22),
 ("Terceiro: o Kangchenjunga. Até mil oitocentos e cinquenta e dois, acharam que ele era o mais alto do mundo!", 1.22),
 ("Segundo: o K2, a montanha selvagem. Só foi escalado no inverno em dois mil e vinte e um!", 1.22),
 ("E o número um... o Everest! Oito mil oitocentos e quarenta e nove metros. Quase três Picos da Neblina!", 1.14),
 ("Mas, medindo do pé ao topo, o Mauna Kea, no Havaí, passa dos dez mil metros... e mais da metade está debaixo do mar!", 1.2),
 ("Pra você, qual é a maior: Everest ou Mauna Kea? Comenta e segue o Rankeado BR!", 1.22),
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
