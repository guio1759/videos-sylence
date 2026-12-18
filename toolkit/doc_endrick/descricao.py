import json, os
tl = json.load(open('/home/claude/end/out/timeline.json')); cr = json.load(open('/home/claude/end/fotos/creditos.json'))
names = {0: "A noite contra a Noruega", 1: "O menino de Taguatinga", 2: "O fenômeno (2022–2024)", 3: "O banco do Real (2024–2025)", 4: "A volta por cima no Lyon (2026)",
         5: "A noite em Nova Jersey", 6: "O pedido de saída", 7: "O número"}
caps = {}
for s in tl: caps.setdefault(s["cap"], s["t0"])
ch = "\n".join(f"{int(t//60)}:{int(t%60):02d} {names[c]}" for c, t in sorted(caps.items()))
fotos = "\n".join(f"- {v['credit'].replace('Foto: ', '')} ({v['page']})" for k, v in cr.items() if "credit" in v and os.path.exists(f"/home/claude/end/fotos/{k}.jpg"))
txt = f"""O Palmeiras vendeu o Endrick por até 72 milhões de euros. Ele virou o garoto de Wembley, quebrou recorde do Ronaldo na França, foi pra Copa… e hoje soma 160 minutos em 8 jogos no Real Madrid e pediu pra sair. Da fome em Taguatinga ao pedido para o Mourinho: a história inteira do Endrick, e o número que quase ninguém olha.

Em janeiro, o Endrick tem que ir pro MILAN, ficar no REAL ou voltar pro PALMEIRAS? Comenta 👇

CAPÍTULOS
{ch}

FONTES: Wikipedia; Observador; Trivela; Metrópoles; Correio Braziliense; CBF; Itatiaia; Estado de Minas/UAI; Band; beIN Sports; Fox Sports; Revista Oeste (com Cadena SER, La Gazzetta dello Sport e UOL); LiveScore. Valores de transferência para o Milan são de imprensa, sem acordo oficial.

CRÉDITOS DAS FOTOS (Wikimedia Commons):
{fotos}
Escudos: uso informativo, propriedade dos respectivos clubes.

Vídeo longo toda quarta 19h e domingo 12h.
#endrick #palmeiras #realmadrid #futebol"""
open('/home/claude/end/descricao.txt', 'w').write(txt); print(txt)
