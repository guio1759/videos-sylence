import json, io, contextlib
from cenas import S, I, L, N, V20
T0 = L["t0"]; cap = [("gancho",0,"Só 1 sai"),("escolha",0,"Escolhe a sua cidade"),("balao",0,"Prova 1: o balão"),("bici",0,"Prova 2: a bicicleta"),("terreno",0,"Prova 3: o tamanho"),("cabo",0,"Repescagem: o cabo de guerra"),("duelo",0,"Mata-mata: 12 viram 6"),("duelo",6,"Mata-mata: 6 viram 3"),("tres",0,"Sobraram três"),("final",0,"A grande final"),("campea",0,"A campeã"),("cta",0,"E a sua, caiu onde?")]
ts = lambda s: f"{int(s)//60}:{int(s)%60:02d}"; C = "\n".join(f"{ts(T0[I[(a,b)]])} {t}" for a, b, t in cap)
cr = json.load(open("fotos/creditos.json")); us = ["sao_paulo","salvador","recife","porto_alegre","belo_horizonte","rio","florianopolis","bicicleta_ciclovia","abacaxi","manga","petrolina","fortaleza","curitiba","brasilia","manaus"]
D = f"""100 cidades do Brasil entram na arena e só 1 sai! A maior do país cai cedo, as 20 mais famosas ficam fora ao mesmo tempo e uma cidade de 43 mil moradores no interior do Acre derruba gigante. Cada prova usa um número REAL: população, tamanho, ciclovia, árvore na rua, altitude, idade da cidade e até quem fica mais a leste no mapa.

Comenta a SUA cidade e em que prova ela caiu: balão, bicicleta, tamanho ou mata-mata 👇

CAPÍTULOS
{C}

COMO FUNCIONA
Participam as 27 capitais, as duas maiores cidades não capitais de cada estado e as maiores do país até fechar 100. Os números são reais, mas é uma brincadeira: nenhuma prova diz que uma cidade é melhor que outra. As provas e os sorteios da roleta foram simulados antes, e escolhemos a sequência que deu a disputa mais emocionante. As "20 mais famosas" foram escolhidas por nós (quatro por região).

SOBRE OS DADOS
População e crescimento: Censos 2010 e 2022 (IBGE). Bicicleta e árvore na rua: percentual de domicílios em via com sinalização para bicicleta ou com árvore, nas áreas pesquisadas pelo Censo 2022 (a conta por moradores dá valores um pouco diferentes). Riqueza por morador: PIB dos Municípios 2023 dividido pela população de 2022, arredondado. Tamanho: área oficial. Juventude: idade mediana. Altitude: valor aproximado da sede. Idade: fundação, vila ou criação do município (Petrolina virou vila em 1870 e cidade em 1895; Tarauacá, município instalado em 1913; Vitória da Conquista, vila em 1840). Mais a leste: longitude da cidade. Os personagens usam o contorno real de cada município.

Fontes: IBGE (SIDRA tabelas 4714, 4709, 9584, 9515 e 5938, malhas municipais e Cidades), Wikidata (altitudes e datas). Outras páginas consultadas: ver a lista em github.com/guio1759/videos-sylence (rankeado/toolkit/longo_arena2/pesquisa.md).

CRÉDITOS DE IMAGEM
Fotos do Pixabay: {", ".join(dict.fromkeys(cr[u]["autor"] for u in us))}. Fotos da bicicleta, do abacaxi e da manga são ilustrativas. Personagens e animação: Rankeado BR.

#cidadesdobrasil #brasil #rankeadobr"""
assert "<" not in D and ">" not in D and len(D) < 4900, len(D)
open("descricao.txt", "w").write(D); print(len(D)); print(C)
