import json
from roteiro import S
from dados import TIMER
vd = json.load(open("vdur.json")); D = []
for (tp, p, f, r), v in zip(S, vd):
    if tp == "q": d = v + 0.3 + TIMER + 0.3
    elif tp == "r": d = max(v + 1.0, 5.5)
    elif tp == "start": d = v + 1.2
    elif tp == "fase": d = max(v + 0.8, 4.0)
    elif tp == "meio": d = v + 0.8
    elif tp == "intro": d = v + 0.6
    elif tp == "regras": d = v + 0.8
    elif tp == "fim": d = v + 6.0
    else: d = v + 0.6
    D.append(round(d * 30) / 30)
json.dump(D, open("durs.json", "w")); print(round(sum(D), 1), len(D))
