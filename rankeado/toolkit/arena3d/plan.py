"""Gera plano.json: cada cena com t0/dur e todos os eventos (golpes, quedas, contador) — fonte única para imagem e som."""
import json, random
from roteiro import S
E = {e["k"]: e for e in json.load(open("especies.json"))}
T = json.load(open("torneio.json"))["rodadas"]
vd = json.load(open("vdur.json"))
rnd = random.Random(5)
PICK = [k for k in E if E[k]["pick"]]

def find_duel(r, a, b):
    for d in T[r - 1]["duelos"]:
        if {d["a"], d["b"]} == {a, b}: return d
    for t in T[r - 1]["trios"]:
        for d in t["lutas"]:
            if {d["a"], d["b"]} == {a, b}: return d
    raise KeyError((r, a, b))

# quem já foi mostrado/resolvido explicitamente em cada rodada
shown = {r: set() for r in range(1, 7)}
for tp, p, _ in S:
    if tp == "duelo": shown[p["r"]].add(frozenset((p["a"], p["b"])))
    if tp == "rapidos":
        for a, b in p["ks"]: shown[p["r"]].add(frozenset((a, b)))
    if tp == "trio": shown[p["r"]].add("trio")

dead = set(); t = 0.0; cenas = []
def pad(tp, v, p):
    if tp == "duelo": return max(v + 6.0, 17.0)
    if tp == "pancadaria": return v + 17.0
    if tp == "rapidos": return max(v + 3.0, 4.8 * len(p["ks"]) + 2.5)
    if tp == "trio": return max(v + 5.0, 18.0) if p.get("final") else max(v + 4.0, 14.0)
    if tp == "placar20": return v + 2.5
    if tp == "titulo": return max(v + 1.6, 5.5)
    if tp == "escolha": return v + 6.5
    if tp == "entrada": return v + 4.0
    if tp == "abre": return v + 2.5
    if tp == "campeao": return v + 5.0
    if tp == "fim": return v + 9.0
    return v + 1.5

r_atual = 0
for i, ((tp, p, fala), v) in enumerate(zip(S, vd)):
    D = round(pad(tp, v, p) * 30) / 30
    c = dict(i=i, tipo=tp, t0=round(t, 3), dur=D, voz=round(v, 3), p=p, ev=[], dead0=sorted(dead))
    if tp == "titulo": r_atual = p["r"]
    c["r"] = r_atual
    if tp == "duelo":
        d = find_duel(p["r"], p["a"], p["b"]); c["duelo"] = d
        # golpes: 3 trocas + golpe decisivo em câmera lenta
        c["golpes"] = [[round(D * f, 3), (p["a"], p["b"])[j % 2]] for j, f in enumerate((0.36, 0.47, 0.58))]
        c["decisivo"] = round(D * 0.74, 3); c["slow"] = [round(D * 0.69, 3), round(D * 0.79, 3)]
        c["ko"] = round(D * 0.8, 3); c["ev"].append([c["ko"], d["l"]]); dead.add(d["l"])
    elif tp == "trio":
        tr = next(x for x in T[p["r"] - 1]["trios"]); c["trio"] = tr
        n = len(tr["lutas"]); c["lutas"] = []
        for j, l in enumerate(tr["lutas"]):
            a0 = D * (0.25 + 0.65 * j / n); ko = round(a0 + D * 0.65 / n * 0.75, 3)
            c["lutas"].append(dict(l, t0=round(a0, 3), ko=ko)); c["ev"].append([ko, l["l"]]); dead.add(l["l"])
    elif tp == "rapidos":
        c["lista"] = []; n = len(p["ks"]); seg = (D - 1.0) / n
        for j, (a, b) in enumerate(p["ks"]):
            d = find_duel(p["r"], a, b); ko = round(1.0 + seg * j + seg * 0.7, 3)
            c["lista"].append(dict(d, t0=round(1.0 + seg * j, 3), dur=round(seg, 3), ko=ko)); c["ev"].append([ko, d["l"]]); dead.add(d["l"])
        # os outros duelos da rodada (não mostrados) se resolvem no painel "OUTROS RESULTADOS"
        r = p["r"]; resto = [d for d in T[r - 1]["duelos"] if frozenset((d["a"], d["b"])) not in shown[r] and d["l"] not in dead]
        if r > 1:
            c["outros"] = []
            for j, d in enumerate(resto):
                ko = round(0.8 + (D - 1.6) * j / max(1, len(resto) - 1), 3); c["outros"].append(dict(d, ko=ko)); c["ev"].append([ko, d["l"]]); dead.add(d["l"])
    elif tp == "pancadaria":
        r = p["r"]; resto = [d for d in T[r - 1]["duelos"] if frozenset((d["a"], d["b"])) not in shown[r] and d["l"] not in dead]
        parte = p["parte"]; meio = len(resto) // 2
        meus = resto[:meio] if parte == 0 else resto
        c["pares"] = [[d["a"], d["b"]] for d in T[r - 1]["duelos"] if d["l"] not in dead or d in meus]
        for j, d in enumerate(meus):
            ko = round(2.0 + (D - 3.0) * j / max(1, len(meus) - 1), 3); c["ev"].append([ko, d["l"]]); dead.add(d["l"])
        c["kos"] = {d["l"]: [x[0] for x in c["ev"] if x[1] == d["l"]][0] for d in meus}
    elif tp == "placar20":
        c["vivos20"] = [k for k in PICK if k not in dead]
    c["ev"].sort(); c["dead1"] = sorted(dead); c["vivos"] = 100 - len(dead)
    cenas.append(c); t += D
json.dump(dict(total=round(t, 3), cenas=cenas), open("plano.json", "w"), ensure_ascii=False, indent=0)
print("total", round(t, 1), "s =", round(t / 60, 2), "min")
for c in cenas: print(f"{c['i']:2d} {c['tipo']:10s} {c['t0']:7.1f} {c['dur']:5.1f}  vivos={c['vivos']}")
