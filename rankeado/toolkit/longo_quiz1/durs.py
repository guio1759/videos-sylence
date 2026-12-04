import json
from roteiro import S
vd = json.load(open("vdur.json")); D = []
for (tp, p, f, r), v in zip(S, vd):
    if tp == "perg": d = v + 0.35 + 5.0 + 0.35
    elif tp == "rev": d = max(v + 0.9, 4.8)
    elif tp == "fase": d = max(v + 0.8, 4.0)
    elif tp == "intro": d = max(v + 0.5, 9.0)
    elif tp == "fim": d = v + 6.0
    else: d = v + 0.6
    D.append(round(d * 30) / 30)
json.dump(D, open("durs.json", "w")); print(round(sum(D), 1), len(D))
