import json, re
from roteiro import S
from dados import P, FASES
du = json.load(open("durs.json")); meta = json.load(open("fotos/meta.json"))
st = [0]; [st.append(st[-1] + d) for d in du]
def ts(x): x = int(x); return f"{x // 60}:{x % 60:02d}"
cap = [("0:00", "Começa o quiz: regras")]
nm = {1: "Fase 1 · Fácil", 2: "Fase 2 · Médio", 3: "Fase 3 · Só gênio acerta", 4: "Rodada bônus (vale 2)"}
for k, s in enumerate(S):
    if s[0] == "fase": cap.append((ts(st[k]), nm[s[1]]))
    if s[0] == "fim": cap.append((ts(st[k]), "Placar final"))
fontes = sorted({f.strip() for p in P for f in p[9].split(";")})
used = []
for p in P:
    for k in (p[1], p[2]):
        if k and k in meta and k not in used: used.append(k)
def clean(a): return re.sub(r"\.mw-parser-output.*?\}|©", "", a).replace("Unknown authorUnknown author", "autor desconhecido").strip()
txt = ("Chama um amigo e joga junto: 30 afirmações sobre RECORDES DO MUNDO. Verdade ou mentira? Cada um anota, quem acertar mais ganha. "
       "Tem guepardo, Maracanã, Muralha da China, o jogo que terminou 149 a 0 e a maior palavra do português.\n\n"
       "Quantos pontos você fez? Comenta o placar (eu 28 × 20 meu amigo)!\n\n"
       + "\n".join(f"{a} {b}" for a, b in cap) +
       "\n\nFontes dos dados: " + "; ".join(fontes) + ".\n\nFotos (Wikimedia Commons):\n" +
       "\n".join(f"• {meta[k]['file'].replace('_', ' ')[:60]} — {clean(meta[k]['artist'])[:40]} ({meta[k]['license'].strip()})" for k in used) +
       "\nIlustrações (pessoa mais alta, cronômetro, placar e palavras): Rankeado BR.\n\n#quiz #verdadeoumentira #recordes #curiosidades #rankeadobr")
open("descricao.txt", "w").write(txt); print(len(txt)); print(txt[:900])
