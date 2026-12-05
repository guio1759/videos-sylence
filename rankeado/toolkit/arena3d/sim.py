"""Torneio 100 → 50 → 25 → 12 → 6 → 3 → 1 com chances pelos dados reais + sorte (zebra).
força F = peso^0.45 × arma × (1 + vel/150); P(A vence B) = Fa^k / (Fa^k + Fb^k), k = 1.6.
Pequenos (< 1 kg) têm piso de 25% de chance (se escondem, picam, o grandão tropeça) = a barata pode ir longe.
Rodada 3 (25 → 12): 11 duelos + 1 TRIO (só 1 sai). Final: TRIO todos contra todos.
uso: python3 sim.py busca  → testa sementes e grava a melhor em torneio.json"""
import json, random, sys, math
E = {e["k"]: e for e in json.load(open("especies.json"))}
K = 1.6
def F(k):
    e = E[k]; return max(e["peso"], 0.0005) ** 0.45 * e["arma"] * (1 + e["vel"] / 150)
def p_win(a, b):
    fa, fb = F(a) ** K, F(b) ** K; p = fa / (fa + fb)
    if E[a]["peso"] < 1: p = max(p, 0.25)
    if E[b]["peso"] < 1: p = min(p, 0.75)
    return p
def duelo(a, b, rnd):
    p = p_win(a, b); w, l = (a, b) if rnd.random() < p else (b, a)
    return dict(a=a, b=b, w=w, l=l, p=round(p if w == a else 1 - p, 3))
def trio(ks, rnd):
    vivos = list(ks); lutas = []
    while len(vivos) > 1:
        a, b = rnd.sample(vivos, 2); d = duelo(a, b, rnd); lutas.append(d); vivos.remove(d["l"])
    return dict(trio=ks, lutas=lutas, w=vivos[0])
def torneio(seed):
    rnd = random.Random(seed); vivos = list(E); rnd.shuffle(vivos); R = []
    for n in (100, 50, 25, 12, 6, 3):
        rnd.shuffle(vivos)
        if n == 3:
            t = trio(vivos, rnd); R.append(dict(n=3, duelos=[], trios=[t], vivos=[t["w"]])); vivos = [t["w"]]; break
        if n == 25:
            ds = [duelo(vivos[2 * i], vivos[2 * i + 1], rnd) for i in range(11)]; t = trio(vivos[22:25], rnd)
            nv = [d["w"] for d in ds] + [t["w"]]; R.append(dict(n=25, duelos=ds, trios=[t], vivos=nv)); vivos = nv; continue
        ds = [duelo(vivos[2 * i], vivos[2 * i + 1], rnd) for i in range(n // 2)]
        nv = [d["w"] for d in ds]; R.append(dict(n=n, duelos=ds, trios=[], vivos=nv)); vivos = nv
    return R
def rodada_saida(R, k):
    for i, r in enumerate(R):
        if k not in r["vivos"]: return i + 1
    return 7  # campeão
def nota(R):
    picks = [k for k in E if E[k]["pick"]]; camp = R[-1]["vivos"][0]; s = 0
    if not E[camp]["pick"]: return -99
    s += 3 if camp not in ("elefante",) else 1          # campeão não óbvio vale mais
    s += 2.5 * min(rodada_saida(R, "barata"), 5)        # barata indo longe = piada recorrente
    finais = R[-2]["vivos"]; s += 2 * sum(E[k]["pick"] for k in finais)
    seis = R[-3]["vivos"]; s += sum(E[k]["pick"] for k in seis)
    zebras = [d for r in R for d in r["duelos"] if d["p"] < 0.3 and (E[d["w"]]["pick"] or E[d["l"]]["pick"])]
    s += min(len(zebras), 5) * 1.5
    if rodada_saida(R, "leao") <= 2 or rodada_saida(R, "tigre") <= 2: s += 2   # "o rei cai cedo"
    if rodada_saida(R, "macaco") >= 3: s += 1
    return s
if __name__ == "__main__":
    best = max(range(5000), key=lambda sd: nota(torneio(sd)))
    R = torneio(best); json.dump(dict(seed=best, rodadas=R), open("torneio.json", "w"), ensure_ascii=False, indent=1)
    print("semente", best, "nota", round(nota(R), 1), "campeão", R[-1]["vivos"][0])
    for i, r in enumerate(R):
        pk = [k for k in r["vivos"] if E[k]["pick"]]
        print(f"R{i+1} {r['n']}→{len(r['vivos'])}  dos 20 vivos: {len(pk)} {pk}")
    print("barata cai na rodada", rodada_saida(R, "barata"))
    for i, r in enumerate(R):
        for d in r["duelos"]:
            if E[d['a']]['pick'] or E[d['b']]['pick']: print(f"  R{i+1} {E[d['a']]['nome']} x {E[d['b']]['nome']} → {E[d['w']]['nome']} ({int(d['p']*100)}%)")
        for t in r["trios"]:
            print(f"  R{i+1} TRIO {[E[k]['nome'] for k in t['trio']]} → {E[t['w']]['nome']}", [(E[l['w']]['nome'], E[l['l']]['nome'], int(l['p']*100)) for l in t['lutas']])
