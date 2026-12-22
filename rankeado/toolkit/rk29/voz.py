import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("Tem uma coisa que o mundo inteiro compra do Brasil: noventa e quatro por cento de tudo! E NÃO é café!", 1.45),
 ("Décimo: algodão. Vinte e oito por cento de tudo que o mundo exporta sai daqui!", 1.5),
 ("Nono: celulose, de eucalipto. Vinte e nove por cento: é o papel do mundo!", 1.5),
 ("Oitavo: fumo. Trinta e um por cento do planeta, quase tudo plantado no Sul!", 1.5),
 ("Sétimo: carne bovina. Trinta e um por cento, e o Brasil virou o maior produtor também!", 1.5),
 ("Sexto: o café, que todo mundo chuta... é só o sexto! Trinta e um por cento.", 1.45),
 ("Quinto: frango. Trinta e seis por cento: um em cada três frangos vendidos no mundo!", 1.5),
 ("Quarto: açúcar. Cinquenta e seis por cento: mais da metade do mundo!", 1.5),
 ("Terceiro: soja. Cinquenta e nove por cento: quase seis de cada dez grãos!", 1.5),
 ("Segundo: suco de laranja. Setenta e quatro por cento: três de cada quatro litros vendidos no mundo!", 1.5),
 ("E o primeiro é o NIÓBIO! Noventa e quatro por cento de todo o nióbio do planeta sai do Brasil, a maior parte de Araxá, em Minas!", 1.45),
 ("E pra que serve? Um pouquinho dele deixa o aço muito mais forte: tá em carro, ponte, gasoduto, turbina de avião e até em ressonância magnética!", 1.5),
 ("E aí, você sabia do nióbio? Comenta SIM ou NÃO, e segue o Rankeado BR!", 1.5),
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
