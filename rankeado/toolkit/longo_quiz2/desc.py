import json
from roteiro import S
from dados import P, FASES
from itens import IT
du = json.load(open("durs.json")); meta = json.load(open("fotos/meta.json"))
st = [sum(du[:i]) for i in range(len(du))]
def ts(x): x = int(x); return f"{x//60}:{x%60:02d}"
cap = ["0:00 Adivinhe o país em 3 dicas", f"{ts(st[1])} Regras: comida 3, cartão-postal 2, bandeira 1"]
for i, s in enumerate(S):
    if s[0] == "fase": cap.append(f"{ts(st[i])} {FASES[s[1]][0].title()}: {FASES[s[1]][1].capitalize()}" if s[1] != 4 else f"{ts(st[i])} Rodada bônus (vale dobro)")
cap.append(f"{ts(st[-1])} Placar final")
fotos = []
for p in P:
    for s, nm in (("c", None), ("m", None)):
        k = f"{p[1]}_{s}"; m = meta[k]
        fotos.append(f"{IT[k][0]}: {m['artist'] or 'autor no link'} ({m['license']})")
txt = f"""Você consegue adivinhar o país com só 3 dicas? Primeiro a COMIDA (3 pontos), depois o CARTÃO-POSTAL (2 pontos) e por último a BANDEIRA (1 ponto). Chama um amigo, cada um anota o palpite e quem fizer mais pontos ganha! São 12 países em 3 fases + rodada bônus valendo dobro. Máximo: 48 pontos.

👉 Comenta seu placar (tipo "eu 30 × 22 meu amigo") e qual país te pegou!

⏱️ Capítulos
""" + "\n".join(cap) + """

📷 Fotos: Wikimedia Commons
""" + "\n".join(fotos) + """
Bandeiras: Wikimedia Commons (domínio público). Mapa-múndi: Strebe, Wikimedia Commons (CC BY-SA 3.0).

#quiz #adivinheopaís #paises #geografia #rankeadobr"""
open("descricao.txt", "w").write(txt); print(len(txt)); print(txt)
