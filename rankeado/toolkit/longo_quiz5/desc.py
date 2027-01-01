import json
from roteiro import S
from dados import P, MAXP
D = json.load(open("durs.json")); T = [0]
for d in D: T.append(T[-1] + d)
f = lambda s: f"{int(s) // 60}:{int(s) % 60:02d}"
i = lambda tp, x=None: T[next(k for k, s in enumerate(S) if s[0] == tp and (x is None or s[1] == x))]
M = json.load(open("midia/midia.json")); us = {p[l]["m"] for p in P for l in "ab"} | {"cleopatra", "ovo", "galinha"}
au = sorted({M[m]["autor"] for m in us if m in M and "Pixabay" in M[m]["fonte"]}, key=str.lower)
F = [s for s in json.load(open("fatos.json"))]; lid = []
for x in F:
    if x.get("reserva"): continue
    for s in x["fontes"]:
        if s["lido"].startswith("abri"): lid.append(s["url"].split("//")[1].split("/")[0].replace("www.", "").split(":")[0])
lid += ["fcc.gov", "history.com", "historiadomundo.com.br", "istoe.com.br", "forbes.com.br", "pbs.org", "ebsco.com", "revistapesquisa.fapesp.br", "coca-colacompany.com"]
t = f"""O ovo ou a galinha? O fax ou o telefone? O Santos ou a batida do Titanic? São 29 duelos e você só precisa dizer QUAL VEIO PRIMEIRO. Chama alguém pra jogar: um é time Ovo, o outro é time Galinha. Vale {MAXP} pontos!

Comenta quantos pontos você fez e se você é TIME OVO ou TIME GALINHA 👇

CAPÍTULOS
0:00 O ovo ou a galinha?
{f(i('ola'))} Regras do jogo
{f(i('fase', 1))} Fase 1: aquecimento
{f(i('fase', 2))} Fase 2: esquentou
{f(i('meio', 13))} Duelo relâmpago
{f(i('fase', 3))} Fase 3: só gênio
{f(i('meio', 23))} No mesmo ano!
{f(i('fase', 4))} Bônus: vale 2 pontos
{f(i('meio', 27))} No mesmo dia!
{f(i('meio', 28))} A briga final
{f(i('treta'))} E o primeiro ovo de galinha?

SOBRE OS DADOS
Datas antigas são aproximadas. Rádio = transmissão da KDKA em 1920, considerada a primeira comercial; TV = demonstração pública de 1926. Futebol e basquete = primeiras regras. Flores e dinossauros = fósseis conhecidos (há estudos que sugerem flores mais antigas). Tubarões = primeiros da linhagem. Telefone, fax e mala de rodinhas = patentes. Oxford = já havia aulas em 1096. Nintendo = data oficial. Pix = lançamento completo. Santos x Titanic = reunião marcada para as 14h de Santos e batida às 23h40 na hora do navio. Ovo = qualquer ovo de animal terrestre, não só o de galinha. Algumas imagens são ilustrativas ou de modelos mais novos.

Páginas consultadas: {', '.join(sorted(set(lid)))}.

CRÉDITOS DE IMAGEM
Vídeos e fotos do Pixabay: {', '.join(au)}. Homem na Lua: NASA. Ilustrações e personagens: Rankeado BR.

#quiz #curiosidades #rankeadobr"""
assert "<" not in t and ">" not in t; open("descricao.txt", "w").write(t); print(t, len(t))
