import json
from roteiro import S
vd = json.load(open("vdur.json")); D = []
for (tp, p, f, r), v in zip(S, vd):
    if tp == "jogo": d = v + (4.0 if p[0] == "M" and p[1] == 3 else 2.6)
    elif tp == "grupo": d = max(v + 1.2, 15.5)
    elif tp == "fase": d = max(v + 1.0, 3.2)
    elif tp == "intro": d = v + 0.8
    elif tp == "campeao": d = v + 2.5
    elif tp == "fim": d = v + 6.5
    else: d = v + 1.0
    D.append(round(d * 30) / 30)
json.dump(D, open("durs.json", "w")); print(round(sum(D), 1), len(D))
