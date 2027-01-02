from gente import *
from sim import ALT, ANO
V20 = ["Manaus","Belém","Palmas","Rio Branco","Salvador","Fortaleza","Recife","Natal","Brasília","Goiânia","Cuiabá","Campo Grande","São Paulo","Rio de Janeiro","Belo Horizonte","Vitória","Curitiba","Porto Alegre","Florianópolis","Londrina"]
P1 = sorted(N, key=lambda n: -N[n]["cres"]); V1 = P1[:50]; F1 = P1[50:]
P2 = sorted(V1, key=lambda n: -N[n]["bike"]); V2 = P2[:25]; F2 = P2[25:]
P3 = sorted(V2, key=lambda n: -N[n]["area"]); V3 = P3[:7]; F3 = P3[7:]
REP = [("Manaus","Belém"),("São Paulo","Rio de Janeiro"),("Curitiba","Porto Alegre"),("Brasília","Goiânia"),("Fortaleza","Salvador")]
D12 = V3 + [a for a, _ in REP]; assert set(D12) == set(FINAL)
DU = [("Três Lagoas","Petrolina"),("Fortaleza","Curitiba"),("Boa Vista","Brasília"),("Dourados","Tarauacá"),("Macapá","São Paulo"),("Vitória da Conquista","Manaus"),("Petrolina","Curitiba"),("Brasília","Tarauacá"),("São Paulo","Manaus"),("Petrolina","São Paulo")]
def val(n, q):
    r = N[n]; return dict(pop=r["pop"], area=r["area"], pib=r["pibpc"], arv=r["arv"], alt=ALT.get(n), jovem=-r["idm"], antiga=-ANO.get(n, 0), leste=r["lon"])[q]
def mil(x): return f"{x:,.0f}".replace(",", ".")
def br1(x, d=1): return f"{x:.{d}f}".replace(".", ",")
def fmt(n, q):
    v = val(n, q); return dict(pop=lambda: mil(v) + " hab.", area=lambda: mil(v) + " km²", pib=lambda: "R$ " + mil(round(v / 1000) * 1000), arv=lambda: f"{v:.0f}%", alt=lambda: mil(round(v, -1)) + " m", jovem=lambda: f"{-v:.0f} anos", antiga=lambda: f"{-v}", leste=lambda: br1(-v) + "° O")[q]()
NQ = dict(pop="POPULAÇÃO", area="TAMANHO", pib="RIQUEZA POR MORADOR", arv="ÁRVORE NA RUA", alt="ALTITUDE", jovem="JUVENTUDE", antiga="IDADE DA CIDADE", leste="MAIS A LESTE")
SQ = dict(pop="Censo 2022 · mais gente vence", area="IBGE · o maior vence", pib="PIB 2023 ÷ moradores · o maior vence", arv="endereços em rua com árvore · Censo 2022", alt="altitude da sede · a mais alta vence", jovem="idade mediana · a mais jovem vence", antiga="fundação ou criação · a mais antiga vence", leste="vale a longitude no mapa")
FT = {"São Paulo":"sao_paulo","Rio de Janeiro":"rio","Salvador":"salvador","Belo Horizonte":"belo_horizonte","Brasília":"brasilia","Curitiba":"curitiba","Fortaleza":"fortaleza","Manaus":"manaus","Florianópolis":"florianopolis","Recife":"recife","Porto Alegre":"porto_alegre","Petrolina":"petrolina"}
LG = {"São Paulo":"Avenida Paulista, São Paulo","Rio de Janeiro":"Pão de Açúcar, Rio de Janeiro","Salvador":"Elevador Lacerda, Salvador","Belo Horizonte":"Igreja da Pampulha, Belo Horizonte","Brasília":"Congresso Nacional, Brasília","Curitiba":"Jardim Botânico, Curitiba","Fortaleza":"Estátua de Iracema, Fortaleza","Manaus":"Teatro Amazonas, Manaus","Florianópolis":"Ponte Hercílio Luz, Florianópolis","Recife":"Marco Zero, Recife","Porto Alegre":"Orla do Guaíba, Porto Alegre","Petrolina":"Parreiral em Petrolina"}
if __name__ == "__main__":
    print("bal top", [(n, br1(N[n]["cres"])) for n in P1[:4] + P1[48:52] + P1[-4:]]); print("tarauacá bike pos", P2.index("Tarauacá") + 1, "área 8ª", P3[7]); print([v for v in V20 if v in V1], [v for v in V20 if v in V2], [v for v in V20 if v in V3])
    for r in REP: print(r, [N[x]["pop"] for x in r])
