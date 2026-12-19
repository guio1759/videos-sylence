# Linha do tempo dos eventos (roleta, gol, VAR, tabelas, vivos) casada com as palavras faladas. Usado por render.py e mix.py.
import json
from roteiro import S
from sim import torneio
SEED = 2618
T = torneio(SEED)
DUR = json.load(open("durs.json")); WD = json.load(open("words.json"))
ST = [sum(DUR[:i]) for i in range(len(DUR))]
OFF = 0.12  # a voz entra 0,12 s depois do início da cena (mix.py)
KEY = {"pop": "popula", "area": "tamanho", "pib": "econom", "pibpc": "riqueza", "vida": "expectativa", "ouro": "ouro", "alto": "montanha"}
def words(k): return [(w.lower().strip(".,!?…:;"), a + OFF, b + OFF) for w, a, b in WD.get(str(k), [])]
def find(k, pred, after=0.0, default=None):
    for w, a, b in words(k):
        if a >= after and pred(w): return a
    return default
def match(ref):
    if ref[0] == "G": return T["grupos"][ref[1]]["jogos"][ref[2]]
    return T["mata"][ref[1]][1][ref[2]]
def plan_jogo(k):
    tp, ref, _, _ = S[k]; m = match(ref); D = DUR[k]; final = ref[0] == "M" and ref[1] == 3
    items = [("var", q, None, 0) for q in m["anul"]] + [("gol", q, w, g) for q, w, g in m["lan"]]
    ws = words(k); cur = 0; ts = []
    for it in items:
        t = None
        for i in range(cur, len(ws)):
            if ws[i][0].startswith(KEY[it[1]]): t = ws[i][1]; cur = i + 1; break
        ts.append(t)
    out = []; prev = 0.0
    for i, (it, t) in enumerate(zip(items, ts)):
        if t is None: t = prev + 4.0
        t = max(t, prev + 1.0, 1.4)
        spin = 2.6 if (final and i == len(items) - 1) else 1.25
        e = {"kind": it[0], "q": it[1], "side": it[2], "g": it[3], "land": t, "spin0": max(0.25, prev + 0.3, t - spin), "cnt": 1.0}
        nxt = next((x for x in ts[i + 1:] if x is not None), None)
        lim = (nxt - 1.5) if nxt else D - 2.2
        if it[0] == "gol":
            gw = find(k, lambda w: w.startswith("gol") or w == "goleada", after=t + 0.6)
            tg = gw if (gw is not None and gw <= lim + 1.0 and gw - t < (15 if final else 9)) else min(t + 1.6, lim)
            e["goal"] = max(tg, t + 1.25)
            if final and i == len(items) - 1:
                tn = find(k, lambda w: w.startswith("3776") or w.startswith("3.776"), after=t)
                if tn: e["cnt"] = tn + 0.6 - t
            prev = e["goal"]
        else:
            tv = find(k, lambda w: w in ("var", "anulado", "anulado!", "anula"), after=t - 3.0)
            e["var"] = max(t + 0.8, min(tv if tv and tv > t - 0.5 else t + 1.0, t + 2.5)); prev = e["var"]
        out.append(e)
    fim = min(max(prev + 1.6, D - 3.0), D - 0.9)
    return {"items": out, "fim": fim, "a": m["a"], "b": m["b"], "ga": m["ga"], "gb": m["gb"], "win": m["win"], "mata": ref[0] == "M"}
def plan_grupo(k):
    D = DUR[k]; dl = (D - 3.4) / 6
    return {"show": [0.5 + j * dl for j in range(6)], "elim": 0.5 + 6 * dl + 0.2}
def beats(k, keys):
    out = []; after = 0.0
    for kk in keys:
        t = find(k, lambda w: w.startswith(kk), after=after)
        if t is None: t = (out[-1] + 2.0) if out else 0.5
        out.append(t); after = t + 0.05
    return out
P = {}
VIV = []  # (tempo global, delta)
for k, (tp, ref, _, _) in enumerate(S):
    if tp == "jogo":
        P[k] = plan_jogo(k)
        if ref[0] == "M": VIV.append((ST[k] + P[k]["fim"], -1))
    elif tp == "grupo":
        P[k] = plan_grupo(k); VIV.append((ST[k] + P[k]["elim"], -2))
    elif tp == "intro": P[k] = {"b": [0.0] + beats(k, ["copa", "ninguém", "números", "favorito", "argentina", "final", "pausa"])}
    elif tp == "regras": P[k] = {"b": beats(k, ["popula", "tamanho", "econom", "riqueza", "expectativa", "ouro", "montanha", "maior", "goleada", "var"])}
    elif tp == "sorteio": P[k] = {"bra": find(k, lambda w: w.startswith("brasil"), default=4.0)}
    elif tp == "campeao": P[k] = {"vice": find(k, lambda w: w == "vice", default=4.0)}
    else: P[k] = {}
def vivos(tg):
    return 32 + sum(d for t, d in VIV if t <= tg)
if __name__ == "__main__":
    for k, (tp, ref, _, _) in enumerate(S):
        if tp == "jogo":
            p = P[k]; print(k, ref, round(DUR[k], 1), [(e["kind"], e["q"], round(e["spin0"], 1), round(e["land"], 1), round(e.get("goal", e.get("var")), 1)) for e in p["items"]], "fim", round(p["fim"], 1))
        elif tp in ("intro", "regras"): print(k, tp, [round(x, 1) for x in P[k]["b"]])
    print("vivos fim", vivos(1e9))
