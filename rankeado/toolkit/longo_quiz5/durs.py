import json
from roteiro import S
from dados import P
vd = json.load(open("vdur.json")); D = []
for (tp, x, f, r), v in zip(S, vd):
    if tp == "q": d = v + 0.30 + P[x]["timer"]
    elif tp == "r": d = max(v + 0.12 + 0.95, 5.0)
    elif tp == "gancho": d = v + (0.25 if x < 3 else 0.6)
    elif tp == "ola": d = v + 0.6
    elif tp in ("fase", "meio"): d = v + 0.55
    elif tp == "treta": d = v + 0.6
    elif tp == "fim": d = v + 7.5
    else: d = v + 0.5
    D.append(round(d * 30) / 30)
json.dump(D, open("durs.json", "w")); print(round(sum(D), 1), len(D))
