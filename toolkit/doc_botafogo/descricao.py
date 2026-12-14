import json
tl = json.load(open('/home/claude/bot/out/timeline.json')); cr = json.load(open('/home/claude/bot/fotos/creditos.json'))
names = {0: "O Botafogo venceu o PSG… e caiu", 1: "O americano (2022–2023)", 2: "O ano perfeito (2024)", 3: "O desmanche (2025)", 4: "A guerra (2026)", 5: "A queda", 6: "A conta"}
caps = {}
for s in tl: caps.setdefault(s["cap"], s["t0"])
ch = "\n".join(f"{int(t//60)}:{int(t%60):02d} {names[c]}" for c, t in sorted(caps.items()))
fotos = "\n".join(f"- {v['credit'].replace('Foto: ', '')} ({v['page']})" for v in cr.values())
txt = f"""Dezessete meses depois de vencer o PSG no Mundial, e dois anos depois de ganhar Libertadores e Brasileirão, o Botafogo caiu pra Série B na última rodada. Como um campeão da América desmorona tão rápido? Do americano John Textor comprando a SAF até a noite na Vila Belmiro: o caso Botafogo completo, com os números que explicam a queda.

E aí: o Botafogo volta em 2027, como nas outras 3 vezes? Comenta SIM ou NÃO e me conta o porquê 👇

CAPÍTULOS
{ch}

FONTES: football-data.org (todos os resultados e a classificação de 2026); Estadão/Jornal de Brasília; Diário do Rio; Inside World Football; CNN Brasil; Gazeta Esportiva; ESPN; Lance!; Goal; A Bola; Band.

CRÉDITOS DAS FOTOS (Wikimedia Commons):
{fotos}
Escudos: uso informativo, propriedade dos respectivos clubes.

Vídeo longo toda quarta 19h e domingo 12h.
#botafogo #brasileirao #serieb #futebol"""
open('/home/claude/bot/descricao.txt', 'w').write(txt); print(txt)
