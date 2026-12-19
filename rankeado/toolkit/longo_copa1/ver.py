import sys
from sim import torneio
from dados import PA, Q
T = torneio(int(sys.argv[1]))
s = lambda c: PA[c][2]
def m2s(m):
    l = " ".join(f"{q}:{s(m['a'] if w=='a' else m['b'])}+{g}" for q, w, g in m["lan"])
    p = f" PEN {m['pen'][0][0]}->{s(m['win'])}" if m["pen"] else ""
    return f"{s(m['a'])} {m['ga']}x{m['gb']} {s(m['b'])}  [{l}] anul={m['anul']}{p}"
for g, d in T["grupos"].items():
    print("GRUPO", g, [(s(t), d["tab"][t][0], d["tab"][t][2]) for t in d["ordem"]])
    for m in d["jogos"]: print("   ", m2s(m))
for n, ms in T["mata"]:
    print(n)
    for m in ms: print("   ", m2s(m))
print("CAMPEAO", T["campeao"])
