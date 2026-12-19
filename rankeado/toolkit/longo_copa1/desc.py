import json
from plan import ST
from roteiro import S
from dados import PA
from itens import IT
def mmss(t): t = int(t); return f"{t//60}:{t%60:02d}"
idx = lambda pred: next(i for i, s in enumerate(S) if pred(s))
cap = [(0, "32 países, 1 Copa: as regras do jogo"), (ST[1], "Os 7 quesitos, a goleada e o VAR"), (ST[2], "Sorteio dos grupos"),
       (ST[3], "Brasil × Japão na estreia"), (ST[idx(lambda s: s[0] == "grupo" and s[1] == "B")], "Fase de grupos (a Argentina cai!)"),
       (ST[idx(lambda s: s[0] == "fase" and s[1] == 0)], "Oitavas: o favorito cai"), (ST[idx(lambda s: s[0] == "fase" and s[1] == 1)], "Quartas de final"),
       (ST[idx(lambda s: s[0] == "fase" and s[1] == 2)], "Semifinais: Brasil × Alemanha"), (ST[idx(lambda s: s[0] == "fase" and s[1] == 3)], "A grande final"),
       (ST[idx(lambda s: s[0] == "campeao")], "O campeão")]
m = json.load(open("fotos/meta.json"))["sel"]
pix = sorted({v["user"] for k, v in m.items() if v["src"] == "Pixabay"})
txt = f"""32 países numa Copa do Mundo… mas aqui ninguém chuta bola: cada jogo é decidido por NÚMEROS REAIS. A roleta sorteia 3 de 7 quesitos (população, tamanho, economia, riqueza por pessoa, expectativa de vida, ouros olímpicos e montanha mais alta); quem tem o número maior faz o gol, e se for 3 vezes maior é goleada (2 gols). Empate técnico ou fontes que discordam = VAR anula o quesito. O favorito disparado cai nas oitavas, a Argentina não passa dos grupos… e a final tem o Brasil!

👉 Qual país você escolheu no começo e em que fase ele caiu? Comenta! E fala qual tema você quer na próxima Copa.

⏱️ Capítulos
""" + "\n".join(f"{mmss(t)} {n}" for t, n in cap) + """

📊 Dados (cada número conferido em 2 fontes; quando as fontes discordam sobre quem é maior, ou a diferença é mínima (empate técnico), o quesito é anulado pelo "VAR")
População: Banco Mundial 2025 · conferido com ONU (World Population Prospects) e CIA World Factbook
Tamanho (área total): Wikipedia/ONU · conferido com CIA World Factbook (EUA × China divergem entre as fontes)
Economia (PIB nominal, US$): Banco Mundial 2025 · conferido com FMI 2026
Riqueza por pessoa (PIB per capita): Banco Mundial 2025 · conferido com FMI 2026
Expectativa de vida: Banco Mundial 2024 · conferido com ONU 2024
Ouros olímpicos (Jogos de Verão, código atual do país): Wikipedia (quadro histórico) · conferido com Topend Sports (até Paris 2024)
Montanha mais alta: Wikipedia (extremos de altitude) · conferido com CIA World Factbook
A ordem dos quesitos foi sorteada por computador (semente 2618); os resultados vêm só dos números.

📷 Fotos
Pixabay (licença Pixabay): """ + ", ".join(pix) + """
Zuma Rock (Nigéria): Jeff Attaway, CC BY 2.0, via Wikimedia Commons
Pico da Neblina: Força Aérea Brasileira, CC BY 3.0, via Wikimedia Commons
Bandeiras: flag-icons (MIT)

#copadomundo #curiosidades #paises #brasil #japao #rankeadobr"""
open("descricao.txt", "w").write(txt); print(len(txt)); print(txt[:1600])
