import sys, json, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import gvoz
LINES = [
 ("O lugar mais chuvoso do mundo NÃO é a Amazônia! Lá chove quatro vezes mais que em Manaus. Liga o limpador!", 1.5),
 ("Décimo: Monte Emei, na China. Oito metros de chuva por ano, e templos acima das nuvens!", 1.55),
 ("Nono: Puu Kukui, no Havaí. Mais de nove metros de chuva no alto da ilha de Maui!", 1.55),
 ("Oitavo: Monte Waialeale, também no Havaí. Quase dez metros, e as cachoeiras formam o Muro das Lágrimas!", 1.55),
 ("Sétimo: Big Bog, no Havaí de novo! Dez metros e trinta, num pântano no meio da montanha!", 1.55),
 ("Sexto: Debundscha, em Camarões. Também dez metros e trinta, numa vila de frente pro mar, aos pés de um vulcão!", 1.55),
 ("Quinto: Ureca, na ilha de Bioko, Guiné Equatorial. Dez metros e meio, e tartarugas marinhas desovam na praia!", 1.55),
 ("Quarto: Cropp River, na Nova Zelândia. Onze metros e meio de chuva por ano num rio de montanha!", 1.55),
 ("Terceiro: Tutunendo, na Colômbia. Quase doze metros, no meio da selva do Chocó!", 1.53),
 ("Segundo: Cherrapunji, na Índia. Onze metros e setecentos, e tem até placa dizendo que é o mais chuvoso do planeta!", 1.52),
 ("E o primeiro... é Mawsynram, a quinze quilômetros dali! Onze metros e novecentos: quase quatro andares de água por ano!", 1.42),
 ("Mas o recorde de um ano só é de Cherrapunji: vinte e seis metros de chuva! Por isso lá as pontes são feitas de raízes vivas, que não apodrecem!", 1.52),
 ("Você moraria num lugar onde chove quase todo dia? Sim ou não? Comenta e segue o Rankeado BR!", 1.52),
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
