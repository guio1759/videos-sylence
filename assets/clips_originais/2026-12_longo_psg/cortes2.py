import subprocess, json
VF = "crop=2144:1206:239:0,scale=1920:1080:flags=lanczos,hqdn3d=1.5:1.5:6:6,unsharp=5:5:0.8,eq=saturation=1.06,fps=30"
C = {
 "15_ars_penalti_1": ("c_073547", [(0.0, 7.9)], "PSG 1 x 1 ARSENAL • FINAL DA CHAMPIONS 2026"),
 "16_ars_psg_batedores": ("c_073547", [(10.0, 17.9)], "PSG 1 x 1 ARSENAL • FINAL DA CHAMPIONS 2026"),
 "17_ars_tensao": ("c_073547", [(18.0, 23.9)], "PSG 1 x 1 ARSENAL • FINAL DA CHAMPIONS 2026"),
 "18_ars_penalti_decisivo": ("c_073547", [(24.0, 33.9)], "PSG 1 x 1 ARSENAL • 4 x 3 NOS PÊNALTIS"),
 "19_ars_tristeza": ("c_073547", [(34.0, 39.9)], "PSG 1 x 1 ARSENAL • FINAL DA CHAMPIONS 2026"),
 "20_ars_torcidas": ("c_073547", [(40.0, 47.9)], "PSG 1 x 1 ARSENAL • FINAL DA CHAMPIONS 2026"),
 "21_marquinhos_taca": ("c_073547", [(48.0, 55.9)], "MARQUINHOS • BICAMPEÃO DA CHAMPIONS"),
 "22_comissao_festa": ("c_073547", [(56.0, 61.9)], "PSG • BICAMPEÃO DA CHAMPIONS 2026"),
 "23_psg_levanta_taca": ("c_073547", [(62.0, 73.6)], "PSG • BICAMPEÃO DA CHAMPIONS 2026"),
 "24_fla_vitinha": ("c_073844", [(0.0, 11.4)], "PSG x FLAMENGO • PÊNALTIS • INTERCONTINENTAL 2025"),
 "25_fla_cobranca_a": ("c_073844", [(16.5, 23.9)], "PSG x FLAMENGO • PÊNALTIS • INTERCONTINENTAL 2025"),
 "26_fla_jogador_reacao": ("c_073844", [(24.0, 27.9)], "PSG x FLAMENGO • PÊNALTIS • INTERCONTINENTAL 2025"),
 "27_fla_cobranca_b": ("c_073844", [(65.0, 69.9)], "PSG x FLAMENGO • PÊNALTIS • INTERCONTINENTAL 2025"),
 "28_fla_pedro_cobranca": ("c_073844", [(70.0, 75.4)], "PSG x FLAMENGO • PÊNALTIS • INTERCONTINENTAL 2025"),
 "29_fla_juiz": ("c_073844", [(75.5, 81.9)], "PSG x FLAMENGO • PÊNALTIS • INTERCONTINENTAL 2025"),
 "30_fla_cobranca_c": ("c_073844", [(88.0, 101.9)], "PSG x FLAMENGO • PÊNALTIS • INTERCONTINENTAL 2025"),
 "31_fla_aflicao": ("c_073844", [(102.0, 106.4)], "PSG x FLAMENGO • PÊNALTIS • INTERCONTINENTAL 2025"),
 "32_fla_cobranca_d": ("c_073844", [(108.5, 116.9)], "PSG x FLAMENGO • PÊNALTIS • INTERCONTINENTAL 2025"),
 "33_fla_ultimo_batedor": ("c_073844", [(117.0, 121.4)], "PSG x FLAMENGO • PÊNALTIS • INTERCONTINENTAL 2025"),
 "34_psg_campeao_mundo": ("c_073844", [(121.5, 123.9)], "PSG CAMPEÃO • INTERCONTINENTAL 2025"),
 "35_psg_toque_de_bola": ("c_075055", [(0.0, 7.4), (12.0, 25.4), (28.0, 39.4), (44.0, 59.9), (60.0, 74.9)], "PSG • COMO JOGA"),
 "36_psg_trio_ataque": ("c_075621", [(0.0, 21.4), (24.0, 71.4)], "KVARATSKHELIA, DOUÉ E DEMBÉLÉ"),
 "37_psg_gols_luis_enrique": ("c_075749", [(0.0, 39.9)], "PSG • GOLS 2025/26"),
}
for nm, (f, segs, lab) in C.items():
    parts = []
    for k, (a, b) in enumerate(segs):
        p = f"cut/_{nm}_{k}.mp4"
        subprocess.run(f"ffmpeg -loglevel error -y -ss {a} -to {b} -i {f}.mp4 -vf '{VF}' -c:v libx264 -preset veryfast -crf 19 -c:a aac -b:a 160k -ar 44100 {p}", shell=True, check=True); parts.append(p)
    if len(parts) == 1: subprocess.run(f"mv {parts[0]} cut/{nm}.mp4", shell=True)
    else:
        open("cut/l.txt", "w").write("".join(f"file '{p.split('/')[-1]}'\n" for p in parts))
        subprocess.run(f"cd cut && ffmpeg -loglevel error -y -f concat -safe 0 -i l.txt -c copy {nm}.mp4 && rm _{nm}_*.mp4 l.txt", shell=True, check=True)
et = json.load(open("cut/etiquetas.json")); et.update({k: v[2] for k, v in C.items()}); json.dump(et, open("cut/etiquetas.json", "w"), ensure_ascii=False, indent=1)
print("ok")
