import subprocess, json
VF = "crop=2144:1206:239:0,scale=1920:1080:flags=lanczos,hqdn3d=1.5:1.5:6:6,unsharp=5:5:0.8,eq=saturation=1.06,fps=30"
C = {  # nome: (arquivo, [(ini, fim)], etiqueta)
 "01_fla_penalti_marcado": ("c_073757", [(0.0, 4.5)], "PSG 1 x 1 FLAMENGO • FINAL INTERCONTINENTAL 2025"),
 "02_fla_marquinhos": ("c_073757", [(5.0, 7.4)], "PSG 1 x 1 FLAMENGO • FINAL INTERCONTINENTAL 2025"),
 "03_fla_torcida": ("c_073757", [(7.5, 10.9)], "PSG 1 x 1 FLAMENGO • FINAL INTERCONTINENTAL 2025"),
 "04_fla_gol_jorginho": ("c_073757", [(11.5, 20.9)], "PSG 1 x 1 FLAMENGO • FINAL INTERCONTINENTAL 2025"),
 "05_fla_torcida_gol": ("c_073757", [(21.0, 24.3)], "PSG 1 x 1 FLAMENGO • FINAL INTERCONTINENTAL 2025"),
 "06_monaco_gol1": ("c_074141", [(0.0, 14.9)], "PSG 1 x 2 MONACO • LIGUE 1 • 04/09/2026"),
 "07_monaco_gol2": ("c_074209", [(0.0, 11.4)], "PSG 1 x 2 MONACO • LIGUE 1 • 04/09/2026"),
 "08_lens_gol": ("c_074556", [(2.0, 21.9)], "LENS 1 x 0 PSG • SUPERCOPA DA FRANÇA 2026"),
 "09_ferran_gol_a": ("c_074743", [(0.0, 6.4)], "FERRAN TORRES • LIGUE 1 2026/27"),
 "10_ferran_gol_b": ("c_074804", [(0.0, 11.9)], "FERRAN TORRES • LIGUE 1 2026/27"),
 "11_psg_gol_champions": ("c_074919", [(0.0, 8.9)], "PSG • CHAMPIONS 2026/27"),
 "12_pal_toluca_gol1": ("c_075407", [(2.0, 16.4)], "PALMEIRAS 2 x 1 TOLUCA • INTERCONTINENTAL 2026"),
 "13_pal_toluca_golaco_sosa": ("c_075516", [(2.0, 13.4)], "GOLAÇO DO SOSA • PALMEIRAS 2 x 1 TOLUCA"),
 "14_psg_trio_desfalques": ("c_075604", [(0.0, 3.3), (4.3, 7.3)], "KVARATSKHELIA E DOUÉ • FORA DA FINAL"),
}
for nm, (f, segs, lab) in C.items():
    parts = []
    for k, (a, b) in enumerate(segs):
        p = f"cut/_{nm}_{k}.mp4"
        subprocess.run(f"ffmpeg -loglevel error -y -ss {a} -to {b} -i {f}.mp4 -vf '{VF}' -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 160k -ar 44100 {p}", shell=True, check=True); parts.append(p)
    if len(parts) == 1: subprocess.run(f"mv {parts[0]} cut/{nm}.mp4", shell=True)
    else:
        open("cut/l.txt", "w").write("".join(f"file '{p.split('/')[-1]}'\n" for p in parts))
        subprocess.run(f"cd cut && ffmpeg -loglevel error -y -f concat -safe 0 -i l.txt -c copy {nm}.mp4 && rm _{nm}_*.mp4 l.txt", shell=True, check=True)
json.dump({k: v[2] for k, v in C.items()}, open("cut/etiquetas.json", "w"), ensure_ascii=False, indent=1)
print("ok")
