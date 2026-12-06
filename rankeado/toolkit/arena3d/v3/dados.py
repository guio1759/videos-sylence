# V3: acrescenta FÔLEGO (min sem respirar) e FORÇA (tração estimada, kg) aos 100 animais de ../especies.json
# FÔLEGO: valor real citado quando existe; "~" = estimativa grosseira (mamíferos/aves terrestres ~1–2 min).
# FORÇA DE TRAÇÃO ESTIMADA = peso × fator do corpo (1 padrão; tração/animais de carga 1,5; grandes primatas 1,5;
#   insetos/aracnídeos puxam dezenas de vezes o próprio peso — mas o total é em gramas).
import json
E = json.load(open("../especies.json"))
# chave: (minutos, aproximado?)
F = {
 "barata": (40, 0),            # Terminix / PestWorld: segura a respiração ~40 min
 "preguica": (40, 0),          # bicho-preguiça: até 40 min (desacelera o coração)
 "escorpiao": (2880, 0),       # até 48 h submerso (pulmões foliáceos) — California Academy of Sciences
 "crocodilo": (60, 0),         # mergulhos típicos curtos, mas aguenta 1 h+ parado
 "jacare": (45, 1),
 "hipopotamo": (5, 0),         # adulto 3–5 min (PBS Nature)
 "elefante_marinho": (100, 0), # mergulhos de até ~100 min (UCSD)
 "morsa": (30, 0), "foca": (30, 0), "leao_marinho": (10, 0),
 "sucuri": (10, 0), "piton": (30, 1), "jiboia": (20, 1), "naja": (15, 1), "mamba": (15, 1), "cascavel": (15, 1),
 "iguana": (30, 0),            # iguana-verde: até ~30 min
 "komodo": (5, 1),
 "tartaruga": (10, 1), "jabuti": (10, 1),
 "capivara": (5, 0),           # até 5 min submersa
 "castor": (15, 0), "lontra": (5, 1), "ornitorrinco": (10, 0), "tatu": (6, 0), "rato": (3, 0),
 "pinguim": (20, 0),           # pinguim-imperador ~20 min (recorde 27)
 "urso_polar": (3, 0),         # recorde filmado 3 min 10 s
 "humano": (2, 0),             # pessoa comum ~1–2 min
 "tigre": (2, 1), "onca": (2, 1), "urso_pardo": (2, 1), "urso_negro": (2, 1), "anta": (2, 1),
 "tarantula": (30, 1), "formiga": (60, 1), "besouro": (30, 1),
}
FAT = {k: 1.5 for k in ("elefante", "cavalo", "touro", "bufalo", "bisao", "camelo", "vaca", "gorila", "orangotango", "macaco", "rinoceronte", "rinoceronte_n", "alce", "lhama")}
FAT.update({"barata": 50, "formiga": 50, "besouro": 100, "escorpiao": 20, "tarantula": 20})
VEL = {"crocodilo": 17, "jacare": 17}  # arrancada curta em terra (o 29 km/h antigo é exagerado)
for e in E:
    e["vel"] = VEL.get(e["k"], e["vel"])
    m, ap = F.get(e["k"], (1, 1))
    e["folego"] = m; e["folego_aprox"] = bool(ap)
    e["forca"] = round(e["peso"] * FAT.get(e["k"], 1.0), 4)
json.dump(E, open("especies3.json", "w"), ensure_ascii=False, indent=0)
print("ok", len(E))
