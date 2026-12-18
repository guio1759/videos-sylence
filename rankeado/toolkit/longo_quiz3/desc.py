import json, html
from roteiro import S
from dados import P, FASES
from itens import IT
IT = dict(IT, torr=('Torrada da "Virgem Maria"', ''), ban=('Banana na parede (Cattelan)', ''))
du = json.load(open("durs.json")); meta = json.load(open("fotos/meta.json"))
st = [sum(du[:i]) for i in range(len(du))]
def ts(x): x = int(x); return f"{x//60}:{x%60:02d}"
cap = ["0:00 Mais caro ou mais barato?", f"{ts(st[1])} Regras"]
for i, s in enumerate(S):
    if s[0] == "fase": cap.append(f"{ts(st[i])} {FASES[s[1]][0].title()}: {FASES[s[1]][1].capitalize()}" if s[1] != 4 else f"{ts(st[i])} Rodada bônus (vale dobro)")
    if s[0] == "q" and s[1] == 26: cap.append(f"{ts(st[i])} A banana colada na parede")
cap.append(f"{ts(st[-1])} Placar final")
cap.sort(key=lambda c: int(c.split()[0].split(':')[0]) * 60 + int(c.split()[0].split(':')[1]))
SRC = {"salv": "Christie's 2017 (NPR, PBS)", "torr": "eBay 2004 (NBC News, Fox News)", "iph": "LCG Auctions 2023 (Fortune, MacRumors)", "gto": "RM Sotheby's 2023 (Fortune, Racer)",
       "mario": "Heritage 2021 (NPR, Rolling Stone)", "vang": "Christie's 2022 (The Art Newspaper, Fortune)", "apl1": "Bonhams 2014 (NBC News, MacRumors)",
       "pink": "Sotheby's 2017 (NPR, CNN)", "ein": "Christie's 2018 (CBS, CNBC)", "apex": "Sotheby's 2024 (CBS, Al Jazeera)", "deag": "Sotheby's 2021 (Al Jazeera, Smithsonian)",
       "cons": "Sotheby's 2021 (CNBC, PBS)", "fol": "Christie's 2020 (Smithsonian, CNN)", "w196": "RM Sotheby's 2025 (comunicado RM Sotheby's, Hagerty)",
       "magna": "Sotheby's 2007 (NPR, Al Jazeera)", "klim": "Sotheby's 2023 (Al Jazeera, Fortune)", "duz": "Gooding & Co. 2018 (Autoblog, Hagerty)",
       "gut": "Christie's 1987 (Wikipedia, Keio University)", "leic": "Christie's 1994 (Wikipedia, Business Insider)", "stan": "Christie's 2020 (NBC, National Geographic)",
       "ruby": "Heritage 2024 (NBC, NPR)", "sass": "Sotheby's 2023 (NPR, CBS)", "bay": "Sotheby's 2013 (CBS, VOA)", "f2003": "RM Sotheby's 2022 (Racer, Top Gear)",
       "bgm": "Sotheby's 2021 (Washington Times, artnet)", "db5": "RM Sotheby's 2019 (Top Gear, Hagerty)", "ban": "Sotheby's 2024 (NPR, Bloomberg)",
       "uhl": "RM Sotheby's 2022 (Fortune, Guinness)", "seur": "Christie's 2022 (Fortune, The Art Newspaper)", "mone": "Sotheby's 2019 (CBS, Bloomberg)"}
precos = [f"{IT[p[1]][0]}: {p[6].replace('MILHÕES','milhões').replace('MILHÃO','milhão').replace('MIL','mil')} — {SRC[p[1]]}" for p in P]
fotos = []
for p in P:
    k = p[1]
    if k in meta: fotos.append(f"{IT[k][0]}: {html.unescape(meta[k]["artist"]) or "autor no link"} ({meta[k]['license']})")
txt = f"""Uma banana colada na parede, uma torrada, um iPhone lacrado, um dinossauro... tudo isso foi vendido de verdade! Você sabe o que é MAIS CARO ou MAIS BARATO? 29 rodadas em corrente: eu mostro um item com o preço e você diz se o próximo custou mais ou menos. Chama um amigo, cada um anota o palpite e quem acertar mais ganha. 3 fases (fácil, médio e "só gênio acerta") + rodada bônus valendo dobro. Máximo: 32 pontos.

👉 Comenta seu placar (tipo "eu 25 × 18 meu amigo") e qual preço mais te chocou!

⏱️ Capítulos
""" + "\n".join(cap) + """

💰 Preços (valor final pago, com taxas, em dólar na data da venda; cada um conferido em 2 fontes)
""" + "\n".join(precos) + """

📷 Fotos: Wikimedia Commons
""" + "\n".join(fotos) + """
Ilustrações (torrada, Super Mario 64, Pink Star, carta de Einstein, banana): Rankeado BR. Fotos de "outro exemplar" indicadas na tela.

#quiz #maiscaroumaisbarato #leilão #curiosidades #rankeadobr"""
open("descricao.txt", "w").write(txt); print(len(txt)); print(txt[:1500])
