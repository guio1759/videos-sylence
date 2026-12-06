"""plan3.json: linha do tempo única (imagem + som). Cada cena tem t0/dur, início de cada fala (vt), revelação (rv), nocaute (ko)
e a lista global de eliminações ev = [[T, k, rodada]] (o HUD e os placares contam a partir dela)."""
import json, random
from roteiro3 import S
E = {e["k"]: e for e in json.load(open("especies3.json"))}
T = json.load(open("torneio3.json"))["rodadas"]
VD = json.load(open("vdur3.json"))
PICK = [k for k in E if E[k]["pick"]]
FPS = 30
q = lambda x: round(x * FPS) / FPS
EVN = {"luta": "LUTA", "fuga": "LUTA", "corrida": "CORRIDA", "folego": "FOLEGO", "forca": "FORCA"}

def find(r, a, b):
    for d in T[r - 1]["duelos"] + [l for t in T[r - 1]["trios"] for l in t["lutas"]]:
        if {d["a"], d["b"]} == {a, b}: return d
    raise KeyError((r, a, b))
def orient(d, a):  # duelo com 'a' do roteiro à esquerda
    x = dict(d)
    if d["a"] != a:
        x["a"], x["b"] = d["b"], d["a"]
        if "va" in d: x["va"], x["vb"] = d["vb"], d["va"]
        x["pf"] = round(1 - d["pf"], 4)
    return x

# duelos mostrados explicitamente em cada rodada
shown = {r: set() for r in range(1, 7)}
for tp, p, _ in S:
    if tp in EVN: shown[p["r"]].add(frozenset((p["a"], p["b"])))
    if tp == "quedas": [shown[1].add(frozenset(x)) for x in p["ks"]]
    if tp == "trio": [shown[p["r"]].add(frozenset((l["a"], l["b"]))) for l in T[p["r"] - 1]["trios"][0]["lutas"]]

ev = []; cenas = []; t = 0.0
for i, ((tp, p, falas), vd) in enumerate(zip(S, VD)):
    durs = [x[1] for x in vd]; c = dict(i=i, tipo=tp, p=p, voz=[x[0] for x in vd])
    def seq(pre, gap):
        vt = []; s = pre
        for d in durs: vt.append([q(s), d]); s += d + gap
        return vt, s - gap
    if tp in ("gancho", "teaser"): vt, end = seq(0.15, 0); D = end + 0.45
    elif tp == "regras": vt, end = seq(0.4, 0.45); D = end + 1.0
    elif tp == "escolha": vt, end = seq(0.4, 0); c["cd"] = q(end + 0.3); D = end + 5.6
    elif tp == "titulo": vt, end = seq(0.7, 0); D = max(end + 1.1, 4.8)
    elif tp == "pancadaria": vt, end = seq(0.9, 0); D = max(end + 3.5, 11)
    elif tp in ("fuga", "luta", "corrida", "folego", "forca"):
        rap = p.get("rapido", False); pre = 1.25 if rap else 1.55
        gap = (0.9 if tp in ("corrida", "folego", "forca") else 0.6) if not rap else 0.7
        vt, end = seq(pre, gap); c["roleta"] = q(pre - 0.15)
        d = orient(find(p["r"], p["a"], p["b"]), p["a"]); c["d"] = d
        v2 = vt[1][0]
        if tp in ("luta", "fuga") and d.get("modo") == "esconde":
            c["fuga"] = q(v2 + 0.35); c["t30"] = q(v2 + 1.6); c["ko"] = q(v2 + 0.74 * vt[1][1]); c["rv"] = c["fuga"]
        elif tp == "luta":
            c["rv"] = q(v2 + (0.9 if p.get("final") else 0.3)); c["ko"] = q(c["rv"] + 0.55)
        else:
            c["rv"] = q(v2 - gap + 0.15); c["ko"] = q(c["rv"] + (1.6 if tp != "folego" else 2.6))
        ev.append([0, d["l"], p["r"], i, c["ko"]])
        D = end + (2.8 if p.get("final") else 1.8)
    elif tp == "trio":
        vt, end = seq(1.55, 0.6); c["roleta"] = 1.4
        tr = T[p["r"] - 1]["trios"][0]; c["lutas"] = [orient(l, l["w"] if l["w"] == "rinoceronte" else l["a"]) for l in tr["lutas"]]
        c["rvs"] = [q(vt[0][0] + 0.55 * vt[0][1]), q(vt[1][0] + 0.25)]; c["kos"] = [q(x + 1.6) for x in c["rvs"]]
        for l, ko in zip(c["lutas"], c["kos"]): ev.append([0, l["l"], p["r"], i, ko])
        D = end + 1.4
    elif tp == "quedas":
        vt, end = seq(0.5, 0); n = len(p["ks"]); c["calls"] = []
        for j, (w, l) in enumerate(p["ks"]):
            t1 = q(0.6 + (end - 0.6) * j / n); c["calls"].append([t1, w, l]); ev.append([0, l, 1, i, q(t1 + 0.5)])
        D = end + 1.6
    elif tp == "resultados":
        r = p["r"]; rest = [orient(d, d["w"]) for d in T[r - 1]["duelos"] + [l for tt in T[r - 1]["trios"] for l in tt["lutas"]]
                             if frozenset((d["a"], d["b"])) not in shown[r]]
        rest.sort(key=lambda d: (not (E[d["w"]]["pick"] or E[d["l"]]["pick"]), E[d["w"]]["nome"]))
        pages = [rest[k:k + 12] for k in range(0, len(rest), 12)]; c["pages"] = pages
        vt, end = seq(0.5, 0); per = 2.7; c["per"] = per; c["p0"] = 0.3
        D = max(end + 0.8, 0.3 + per * len(pages) + 0.4)
        if r > 1:
            for pi, pg in enumerate(pages):
                for j, d in enumerate(pg): ev.append([0, d["l"], r, i, q(0.3 + per * pi + 0.25 + 0.05 * j)])
        c["n"] = len(rest)
    elif tp == "placar20": vt, end = seq(0.5, 0); D = max(end + 1.9, 6.5)
    elif tp == "campeao": vt, end = seq(1.3, 0); D = end + 3.2
    elif tp == "cta": vt, end = seq(0.4, 0); D = end + 2.2
    elif tp == "fim": vt, end = seq(0.3, 0); D = 7.0
    else: raise ValueError(tp)
    c["vt"] = vt; c["t0"] = q(t); c["dur"] = q(D); cenas.append(c); t += c["dur"]

# pancadaria da R1: os perdedores não mostrados em destaque caem durante a pancadaria
pc = next(c for c in cenas if c["tipo"] == "pancadaria")
r1 = [d for d in T[0]["duelos"] if frozenset((d["a"], d["b"])) not in shown[1]]
pc["pares"] = [[d["a"], d["b"]] for d in r1]; pc["kos"] = {}
for j, d in enumerate(r1):
    ko = q(1.8 + (pc["dur"] - 2.6) * j / max(1, len(r1) - 1)); pc["kos"][d["l"]] = ko; ev.append([0, d["l"], 1, pc["i"], ko])
# tempo absoluto
for e in ev: e[0] = q(cenas[e[3]]["t0"] + e[4])
ev = sorted([e[:3] for e in ev]); assert len(ev) == 99, len(ev); assert len({e[1] for e in ev}) == 99
for c in cenas:
    T0 = c["t0"]; dead = {k for (te, k, r) in ev if te < T0 + 1e-6}
    c["vivos0"] = 100 - len(dead); c["vivos20"] = [k for k in PICK if k not in dead]
    c["r"] = c["p"].get("r", 0)
# rodada em que cada escolhível caiu (placar final / CTA)
caiu = {k: r for (te, k, r) in ev}
json.dump(dict(total=round(t, 3), cenas=cenas, ev=ev, caiu=caiu, pick=PICK), open("plan3.json", "w"), ensure_ascii=False)
print("total", round(t, 1), "s =", round(t / 60, 2), "min")
for c in cenas: print(f"{c['i']:2d} {c['tipo']:10s} {c['t0']:7.1f} {c['dur']:5.1f} vivos0={c['vivos0']} 20={len(c['vivos20'])}")
