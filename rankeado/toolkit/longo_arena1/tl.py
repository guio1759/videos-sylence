import json
from roteiro import S
from stats import *
vd = json.load(open("vdur.json"))
r1 = sorted(A, key=lambda a: -a[3]); S1 = [a[0] for a in r1[:50]]; E1 = [a[0] for a in r1[50:]][::-1]
r2 = sorted(S1, key=lambda k: -PESO[k]); S2 = r2[:25]; E2 = r2[25:][::-1]
P3 = sorted(S2, key=lambda k: -VIDA[k]); S3 = P3[:12]
REV = ["onca", "hipopotamo", "crocodilo"]
P4 = sorted(S3 + REV, key=lambda k: -TAM[k]); S4 = P4[:6]
D = []
for (tp, p, f), v in zip(S, vd):
    pad = {"card": 1.7, "duo": 2.0, "onda": 1.4, "titulo": 1.6, "rank": 1.5, "vivo": 2.0, "abre": 3.4, "flash": 0.8, "regras": 1.6,
           "escolha": 5.6, "tease": 1.2, "final": 3.5, "fim": 9.0}[tp]
    d = v + pad
    if tp == "card": d = max(d, 5.2)
    if tp == "titulo": d = max(d, 6.0)
    if tp == "rank": d = max(d, 2.8 + 0.42 * 13 + 1.0)
    if tp == "abre": d = max(d, 7.0)
    D.append(round(d * 30) / 30)
dead = set(); fase = ""; TL = []
for i, ((tp, p, f), d) in enumerate(zip(S, D)):
    if tp == "titulo": fase = str(p["n"])
    seg = {"dead": sorted(dead), "ev": [], "fase": fase}
    ev = seg["ev"]
    if tp == "card" and p["st"] in ("x", "r"):
        t = round(min(2.2, d * 0.45), 3)
        if p["st"] == "x" and p["k"] not in dead: ev.append([t, p["k"], "x"])
        if p["st"] == "r": ev.append([t, p["k"], "r"])
    if tp == "duo":
        for j, (k, s) in enumerate(zip(p["ks"], p["st"])):
            if s == "x" and k not in dead:
                t = d * (0.42 if j == 0 else 0.6)
                if p.get("corte"): t = d * 0.8
                if p.get("fato"): t = d * 0.78
                ev.append([round(t, 3), k, "x"])
    if tp == "onda":
        L = (E1 if p["r"] == 1 else E2)[p["de"]:p["ate"]]
        L = [k for k in L if k not in dead and k != "humano"]
        t0, t1 = 0.8, d - 1.2
        for j, k in enumerate(L): ev.append([round(t0 + (t1 - t0) * j / max(1, len(L) - 1), 3), k, "x"])
    if tp == "rank":
        pool = P3 if p["r"] == 3 else P4; cut = 12 if p["r"] == 3 else 6
        seg["pool"] = pool; seg["cut"] = cut
        L = [k for k in pool[cut:] if k not in dead][::-1]
        t0, t1 = 2.6, d - 0.8
        for j, k in enumerate(L): ev.append([round(t0 + (t1 - t0) * j / max(1, len(L) - 1), 3), k, "x"])
    for t, k, ty in ev:
        (dead.add(k) if ty == "x" else dead.discard(k))
    seg["alive_after"] = [a[0] for a in A if a[0] not in dead]
    if tp == "vivo":
        # ordem: quem está vivo, na ordem da última prova
        order = {"1": S1, "2": S2, "3": S3, "R": S3 + REV, "4": S4, "5": ["baleia_azul", "tubarao_branco", "orca"]}[str(p["r"])]
        seg["alive_after"] = [k for k in order if k not in dead]
        if len(seg["alive_after"]) != 100 - len(dead): print("ERRO", i, set(k for k in [a[0] for a in A] if k not in dead) - set(seg["alive_after"]))
        #assert len(seg["alive_after"]) == 100 - len(dead), (i, len(seg["alive_after"]), 100 - len(dead))
    TL.append(seg)
    print(i, tp, round(d, 1), 100 - len(dead))
json.dump(D, open("durs.json", "w")); json.dump(TL, open("timeline.json", "w"))
print("total", round(sum(D), 1), "s =", round(sum(D) / 60, 2), "min")
