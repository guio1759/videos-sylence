import json
from roteiro import S
from dados import P
vd = json.load(open("vdur.json")); D = []
for (tp, x, f, r), v in zip(S, vd):
    if tp == "q": d = v + 0.35 + P[x]["timer"]
    elif tp == "r": d = max(v + 0.12 + 0.75, 4.2)
    elif tp == "gancho": d = v + (0.25 if x < 3 else 0.7)
    elif tp == "ola": d = v + 1.1
    elif tp in ("fase", "meio"): d = v + 0.55
    elif tp == "dica": d = v + 0.4
    elif tp == "fim": d = v + 7.0
    else: d = v + 0.5
    D.append(round(d * 30) / 30)
json.dump(D, open("durs.json", "w")); print(round(sum(D), 1), len(D))
