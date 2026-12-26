import json
from linha import PL
cr = json.load(open("cred.json")); T = lambda e: next(p["t0"] for p in PL if p["est"] == e); f = lambda t: f"{int(t)//60}:{int(t)%60:02d}"
cap = [("0:00", "Até onde chega a pilha?")] + [(f(T(e)), n) for e, n in (("pao", "De R$ 1 a R$ 100 mil: do pãozinho ao carro zero"), ("cafe", "R$ 171 mil: as coisas ficam estranhas"), ("milhao", "R$ 1 milhão"), ("atum", "R$ 18 milhões por um peixe"), ("jato", "O que custa mais? Jatinho ou placa"), ("mansao", "R$ 220 milhões: a mansão que derrubaram"), ("bilhao", "R$ 1 bilhão e o bilhete da Mega"), ("aviao", "Avião ou filme?"), ("burj", "R$ 8,5 bilhões: mais alto que os prédios"), ("karman", "R$ 100 bilhões: no espaço"), ("fim", "O dinheiro do Brasil acaba aqui"), ("trilhao", "R$ 1 trilhão"), ("musk", "Falta uma última altura"))]
usados = list(dict.fromkeys(p["cena"] for p in PL)); fo = list(dict.fromkeys(cr[c]["user"] for c in usados if c[0] == "f")); vi = list(dict.fromkeys(cr[c]["user"] for c in usados if c[0] == "v"))
t = ("""Uma pilha de notas de R$ 100, um cofrinho em cima e uma subida sem parar: do pãozinho de R$ 1 até R$ 1 trilhão, com o que dá pra comprar em cada altura. No caminho: um celular mais caro que uma moto, um peixe que vale quatro Ferraris e o ponto exato em que o dinheiro do Brasil acaba.

Em que valor VOCÊ parava a pilha, e o que comprava primeiro? Comenta!

""" + "\n".join(f"{a} {b}" for a, b in cap) + """

COMO FIZEMOS A CONTA
Cada nota tem cerca de 0,1 mm e 1 g (medida usada pelo Banco do Japão para cédulas), então R$ 1 milhão em notas de R$ 100 dá cerca de 1 metro. Preços em moeda estrangeira convertidos pelo câmbio do Banco Central de 24/12/2026 (US$ 1 = R$ 5,68; € 1 = R$ 6,08). Valores de leilão e de obra são os da época, sem correção. Preços mudam: confira antes de comprar. A Mega da Virada é jogo de azar, só para maiores de 18 anos.

FONTES
Pão: DIEESE · Ônibus: Prefeitura de São Paulo · Mega: CNN Brasil · Gás: ANP · iPhone: Apple Brasil · Moto e Ferrari: Tabela FIPE · Mobi e Kwid: Mais Goiás · Café: World Coffee Index · Melões: Nippon.com · Apê: FipeZAP nov/2026 · Zolgensma: Agência Gov · Atum: CBS News · Viatina-19: InvestNews · Birkin: Irish Times · Phenom 300: Forbes Brasil (Forecast International) · Placa P 7: Guinness · Mansão: Alô Alô Bahia e BNews · Prêmio da Copa: Exame · Falcon 9: NewsBytes · Burj Khalifa: ICE · Filme: Wikipedia (List of most expensive films) · A380: Business Travel News Europe (tabela 2018) · Neymar: FootballTransfers · Túnel Santos-Guarujá: Agência GBC · Bolsa Família: Agência Gov · Linha 6: Agência iNFRA · Artemis II: Olhar Digital · James Webb: Planetary Society · Gerald Ford: National Interest · Dinheiro em circulação (R$ 365,2 bi, fev/2026): Banco Central, via O Povo · Petrobras: Portal IN · Estação Espacial: Guinness e SlashGear · População: IBGE 2026 · Fortuna: Forbes, 1º/12/2026

IMAGENS
Fotos: NASA; NASA/ESA/CSA/STScI (campo profundo do Webb); Pixabay: """ + ", ".join(fo) + ".\nVídeos (Pixabay): " + ", ".join(vi) + """.
Cofrinho, animações e ilustrações: Rankeado BR. Algumas imagens são ilustrativas (avisado na tela).

#dinheiro #curiosidades #comparação""")
open("descricao.txt", "w").write(t); print(len(t)); print(t)
