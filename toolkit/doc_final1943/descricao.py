import json, os
tl = json.load(open('/home/claude/f43/out/timeline.json')); cr = json.load(open('/home/claude/f43/fotos/creditos.json'))
names = {0: "A conta que pode estar errada", 1: "1999: o ano em que virou guerra", 2: "2021: duas finais no mesmo ano", 3: "2023: 7 gols em Brasília", 4: "2025: a cabeçada de Lima", 5: "A guerra dos presidentes", 6: "1943: a final esquecida", 7: "O julgamento"}
caps = {}
for s in tl: caps.setdefault(s["cap"], s["t0"])
ch = "\n".join(f"{int(t//60)}:{int(t%60):02d} {names[c]}" for c, t in sorted(caps.items()))
use = {v["vis"][2]["key"] for v in tl if v["vis"][0] == "gfx" and v["vis"][1] == "foto"}
fotos = "\n".join(f"- {v['credit'].replace('Foto: ', '')} ({v['page']})" for k, v in cr.items() if k in use)
txt = f"""Flamengo 3 x 2 Palmeiras: esse é o placar das finais que quase todo mundo conhece. Só que existe uma decisão de 1943, no Pacaembu, campeão paulista contra campeão carioca, que terminou 3 a 0 pro Palmeiras. Se ela conta, tá 3 a 3. E a Supercopa de 24 de janeiro vira o desempate.

A final de 1943 CONTA? Comenta SIM ou NÃO e fala pra que time você torce 👇

CAPÍTULOS
{ch}

FONTES: site oficial do Palmeiras; Imortais do Futebol; Trivela; ESPN Brasil; Revista Oeste; VAVEL Brasil; Lance!; CNN Brasil; Gazeta Esportiva; Jornal de Brasília; Itatiaia; Rádio Pampa; Wikipédia; Nosso Palestra; Band; Terra. A Taça dos Campeões Estaduais é a edição de 1942, disputada em 3 de março de 1943.

CRÉDITOS DAS FOTOS (Wikimedia Commons):
{fotos}
Escudos: uso informativo, propriedade dos respectivos clubes.

Vídeo longo toda quarta 19h e domingo 12h.
#palmeiras #flamengo #supercopa #futebol"""
open(os.path.dirname(os.path.abspath(__file__)) + '/descricao.txt', 'w').write(txt); print(txt)
