# Base de dados da Copa do Mundo dos Países: cada quesito tem valor principal (fonte 1) e conferência (fonte 2).
import json, re
WB = json.load(open("/home/claude/videos-sylence/rankeado/toolkit/longo_copa1/wb.json"))
WP = json.load(open("/home/claude/videos-sylence/rankeado/toolkit/longo_copa1/wp.json"))
FB = json.load(open("/home/claude/videos-sylence/rankeado/toolkit/longo_copa1/fb.json"))
# nome pt, iso2 (bandeira), sigla de placar
PA = {"BRA":("Brasil","br","BRA"),"ARG":("Argentina","ar","ARG"),"URY":("Uruguai","uy","URU"),"CHL":("Chile","cl","CHI"),"COL":("Colômbia","co","COL"),
"MEX":("México","mx","MEX"),"USA":("Estados Unidos","us","EUA"),"CAN":("Canadá","ca","CAN"),"PRT":("Portugal","pt","POR"),"ESP":("Espanha","es","ESP"),
"FRA":("França","fr","FRA"),"ITA":("Itália","it","ITA"),"DEU":("Alemanha","de","ALE"),"GBR":("Reino Unido","gb","RUN"),"NLD":("Holanda","nl","HOL"),
"BEL":("Bélgica","be","BEL"),"HRV":("Croácia","hr","CRO"),"CHE":("Suíça","ch","SUI"),"NOR":("Noruega","no","NOR"),"RUS":("Rússia","ru","RUS"),
"TUR":("Turquia","tr","TUR"),"EGY":("Egito","eg","EGI"),"MAR":("Marrocos","ma","MAR"),"NGA":("Nigéria","ng","NGA"),"ZAF":("África do Sul","za","AFS"),
"SAU":("Arábia Saudita","sa","ARS"),"IND":("Índia","in","IND"),"CHN":("China","cn","CHN"),"JPN":("Japão","jp","JAP"),"KOR":("Coreia do Sul","kr","COR"),
"AUS":("Austrália","au","AUS"),"JAM":("Jamaica","jm","JAM")}
TOPEND = {"USA":1105,"GBR":298,"CHN":303,"FRA":239,"ITA":229,"DEU":213,"JPN":189,"AUS":182,"RUS":147,"NLD":110,"KOR":109,"CAN":80,"NOR":65,"CHE":54,"ESP":53,
"BEL":47,"TUR":41,"BRA":40,"JAM":27,"ZAF":28,"ARG":22,"HRV":16,"MEX":13,"IND":10,"EGY":9,"MAR":8,"PRT":6,"COL":5,"CHL":3,"NGA":3,"URY":2,"SAU":0}
def fbn(s):
    s = re.sub(r"\(.*?\)", "", s or "").replace(",", "")
    m = re.findall(r"\d+", s); return float(m[-1]) if m else None
# quesito: (nome na tela, unidade, fonte1, fonte2)
Q = {"pop": ("POPULAÇÃO", "habitantes", "Banco Mundial 2025", "ONU 2023 / CIA World Factbook"),
     "area": ("TAMANHO", "km²", "Wikipedia (ONU) ", "CIA World Factbook"),
     "pib": ("ECONOMIA (PIB)", "US$", "Banco Mundial 2025", "FMI 2026"),
     "pibpc": ("RIQUEZA POR PESSOA", "US$ por pessoa", "Banco Mundial 2025", "FMI 2026"),
     "vida": ("EXPECTATIVA DE VIDA", "anos", "Banco Mundial 2024", "ONU 2024 (Wikipedia)"),
     "ouro": ("OUROS OLÍMPICOS", "medalhas de ouro (Jogos de Verão)", "Wikipedia (tabela histórica)", "Topend Sports (até Paris 2024)"),
     "alto": ("MONTANHA MAIS ALTA", "metros", "Wikipedia (extremos de altitude)", "CIA World Factbook")}
V = {}; V2 = {}
for c in PA:
    w, p, f = WB[c], WP[c], FB[c]
    V[c] = {"pop": w["pop"][0], "area": p["area_wp"], "pib": w["pib"][0], "pibpc": w["pibpc"][0], "vida": w["vida"][0], "ouro": p["ouro_wp"][0], "alto": p["alto_wp"][0]}
    V2[c] = {"pop": p.get("pop_un23"), "area": fbn(f["area_fb"].split(";")[0]), "pib": p["pib_imf26"] * 1e6, "pibpc": p["pibpc_imf26"],
             "vida": p.get("vida_wp24"), "ouro": TOPEND[c], "alto": fbn(f["alto_fb"].split("(")[0]) if fbn(f["alto_fb"].split("(")[0]) else None}
V2["ITA"]["alto"] = 4806; V2["NLD"]["alto"] = 887; V2["CHN"]["alto"] = 8849; V2["ARG"]["alto"] = 6961; V2["SAU"]["alto"] = 3000; V2["FRA"]["alto"] = 4806
V2["USA"]["vida"] = None; V2["PRT"]["alto"] = 2351; V2["ESP"]["alto"] = 3718; V2["RUS"]["alto"] = 5642; V2["ZAF"]["alto"] = 3450
MONTE = {c: WP[c]["alto_nome"] for c in PA}
def duelo(a, b, q):
    """quem vence o quesito q: 'a', 'b' ou None (empate ou fontes discordam)."""
    x, y = V[a][q], V[b][q]; x2, y2 = V2[a][q], V2[b][q]
    if x is None or y is None or x == y: return None
    tol = {"vida": 0.5, "alto": 15}.get(q)
    if tol is not None and abs(x - y) < tol: return None
    if tol is None and abs(x - y) / max(x, y) < 0.03: return None
    w = "a" if x > y else "b"
    if x2 is not None and y2 is not None and (x2 > y2) != (x > y): return None
    return w
def gols(a, b, q):
    x, y = V[a][q], V[b][q]; hi, lo = max(x, y), min(x, y)
    return 2 if lo <= 0 or hi / lo >= 3 else 1
if __name__ == "__main__":
    for c in PA: print(c, {q: (V[c][q], V2[c][q]) for q in Q})
