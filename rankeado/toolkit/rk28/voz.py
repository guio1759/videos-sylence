import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("O verão começou AGORA! E o recorde de calor do Brasil, quarenta e quatro vírgula oito graus, nem chega PERTO do top dez do mundo!", 1.5),
 ("Décimo: Jedá, na Arábia Saudita. Cinquenta e dois graus, e na beira do mar!", 1.5),
 ("Nono: Emirados Árabes. Cinquenta e dois vírgula um, no meio do deserto!", 1.5),
 ("Oitavo: Turpan, na China. Cinquenta e dois vírgula dois, do lado das Montanhas Flamejantes!", 1.5),
 ("Sétimo: Turbat, no Paquistão. Cinquenta e três vírgula sete, e ainda era maio!", 1.5),
 ("Sexto: Basra, no Iraque. Cinquenta e três vírgula nove, na margem de um rio!", 1.5),
 ("Quinto: Mitribah, no Kuwait. Cinquenta e três vírgula nove também: recorde oficial da Ásia!", 1.5),
 ("Quarto: Ahvaz, no Irã. Cinquenta e quatro graus, na cidade das pontes!", 1.5),
 ("Terceiro: Tirat Zvi, em Israel. Cinquenta e quatro graus, numa vila agrícola, lá em mil novecentos e quarenta e dois!", 1.52),
 ("Segundo: Kebili, na Tunísia. Cinquenta e cinco graus num oásis, na porta do Saara!", 1.5),
 ("E o primeiro NÃO é no Saara: é nos Estados Unidos! Vale da Morte, na Califórnia: cinquenta e seis vírgula sete graus!", 1.42),
 ("E isso é na SOMBRA! O chão de lá já bateu noventa e três vírgula nove graus: quase água fervendo!", 1.48),
 ("E aí, quantos graus tá fazendo na sua cidade agora? Comenta a cidade e a temperatura, e segue o Rankeado BR!", 1.5),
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
