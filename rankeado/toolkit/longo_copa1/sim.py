import random, json, sys
from dados import PA, Q, V, duelo, gols
QS = list(Q)
GR = {"A": ["BRA", "JPN", "NGA", "HRV"], "B": ["ARG", "FRA", "SAU", "KOR"], "C": ["USA", "MAR", "NLD", "JAM"], "D": ["CHN", "PRT", "URY", "CAN"],
      "E": ["RUS", "ESP", "COL", "AUS"], "F": ["IND", "DEU", "CHL", "EGY"], "G": ["ITA", "MEX", "CHE", "ZAF"], "H": ["GBR", "TUR", "NOR", "BEL"]}
def jogo(r, a, b, mata=False, nq=3):
    pool = QS[:]; r.shuffle(pool); lan = []; anul = []
    while len(lan) < nq and pool:
        q = pool.pop(); w = duelo(a, b, q)
        if w is None: anul.append(q); continue
        lan.append((q, w, gols(a, b, q)))
    ga = sum(g for q, w, g in lan if w == "a"); gb = sum(g for q, w, g in lan if w == "b")
    pen = []
    if mata and ga == gb:
        pool2 = [q for q in QS if q not in [l[0] for l in lan]]; r.shuffle(pool2)
        for q in pool2:
            w = duelo(a, b, q)
            if w: pen.append((q, w)); break
    return {"a": a, "b": b, "lan": lan, "anul": anul, "ga": ga, "gb": gb, "pen": pen,
            "win": (a if ga > gb else b if gb > ga else (a if pen and pen[0][1] == "a" else b if pen else None))}
def torneio(seed):
    r = random.Random(seed); T = {"grupos": {}, "mata": []}
    cl = {}
    for g, ts in GR.items():
        tab = {t: [0, 0, 0, 0, 0, 0] for t in ts}  # pts, j, sg, gp, v, e
        js = []
        for i, j in [(0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2)]:
            m = jogo(r, ts[i], ts[j]); js.append(m)
            for t, gf, gc in ((ts[i], m["ga"], m["gb"]), (ts[j], m["gb"], m["ga"])):
                tab[t][1] += 1; tab[t][2] += gf - gc; tab[t][3] += gf
                tab[t][0] += 3 if gf > gc else 1 if gf == gc else 0
        ordem = sorted(ts, key=lambda t: (-tab[t][0], -tab[t][2], -tab[t][3], r.random()))
        T["grupos"][g] = {"jogos": js, "tab": tab, "ordem": ordem}; cl[g] = ordem
    oit = [(cl["A"][0], cl["B"][1]), (cl["C"][0], cl["D"][1]), (cl["E"][0], cl["F"][1]), (cl["G"][0], cl["H"][1]),
           (cl["B"][0], cl["A"][1]), (cl["D"][0], cl["C"][1]), (cl["F"][0], cl["E"][1]), (cl["H"][0], cl["G"][1])]
    fase = oit
    for nome in ["OITAVAS", "QUARTAS", "SEMIFINAL", "FINAL"]:
        ms = [jogo(r, a, b, True) for a, b in fase]; T["mata"].append((nome, ms))
        w = [m["win"] for m in ms]; fase = [(w[i], w[i + 1]) for i in range(0, len(w) - 1, 2)]
    T["campeao"] = T["mata"][-1][1][0]["win"]; return T
FORCA = {c: sum(sorted([V[c][q] for c2 in PA for q in []]) or [0]) for c in PA}
def nota(T):
    s = 0; fin = T["mata"][-1][1][0]; semi = T["mata"][2][1]; qua = T["mata"][1][1]
    semis = [m["a"] for m in semi] + [m["b"] for m in semi]
    if "BRA" in semis: s += 6
    if "BRA" in (fin["a"], fin["b"]): s += 3
    if T["campeao"] == "BRA": s -= 2
    if abs(fin["ga"] - fin["gb"]) <= 1: s += 3
    if fin["pen"]: s += 2
    npen = sum(1 for _, ms in T["mata"] for m in ms if m["pen"]); s += min(npen, 3)
    if {"USA", "CHN"} <= set(semis): s -= 1
    peq = {"JAM", "URY", "HRV", "CHE", "NOR", "BEL", "PRT", "NLD"}
    s += 2 * len([t for t in semis + [m["a"] for m in qua] + [m["b"] for m in qua] if t in peq]) / 2
    if T["campeao"] in ("USA",): s -= 1
    return s
if __name__ == "__main__":
    best = sorted(((nota(torneio(sd)), sd) for sd in range(3000)), reverse=True)[:12]
    for n, sd in best:
        T = torneio(sd); f = T["mata"]
        print(sd, n, "camp", T["campeao"], "| final", f[3][1][0]["a"], f[3][1][0]["ga"], f[3][1][0]["gb"], f[3][1][0]["b"], f[3][1][0]["pen"] and "pen",
              "| semis", [(m["a"], m["b"]) for m in f[2][1]], "| quartas", [(m["a"], m["b"]) for m in f[1][1]])
