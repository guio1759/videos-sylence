import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk19")
import rkmix
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ease2(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def crossings(val, t0, dur):
    """momentos em que a barra do cristômetro passa por cada múltiplo de 30 m (um Cristo completo)"""
    out = []; n = int(val // 30)
    for i in range(1, n + 1):
        lo, hi = 0.0, 1.0
        for _ in range(30):
            m = (lo + hi) / 2
            if ease2(m) * val < i * 30: lo = m
            else: hi = m
        out.append(t0 + lo * dur)
    return out
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45)
    add("pop_1", starts[0] + 0.35, 0.4)
    tp = WD.time_of(0, "perto", 2.0)
    add("tambor_impacto", starts[0] + tp - 0.1, 0.6); add("carimbo", starts[0] + tp + 0.05, 0.6)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 1.2); add("whoosh_1", starts[k] - 0.05, 0.35)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        add("whoosh_3", s + 0.1, 0.45)          # véu caindo
        add("ding", s + 0.6, 0.25)              # revelação
        add("pop_1", s + 0.3, 0.35)             # placa
        tn = max(0.7, WD.first_num(k, 1.2) - 0.1)
        for c in crossings(a[4], tn, 1.4): add("pop_1", s + c, 0.3)
        if a[6]: add("carimbo", s + WD.time_of(k, a[6][1], 3) - 0.05, 0.6)
    add("riser", starts[10] - 1.3, 0.3)
    add("tambor_impacto", starts[10] + max(0.9, WD.time_of(10, "primeira", 0.5) + 0.3) - 0.05, 0.6)
    tc = WD.time_of(11, "cabem", 1.8) - 0.15
    add("carimbo", starts[11] + WD.time_of(11, "trinta", 1.0) - 0.05, 0.55)
    add("whoosh_boom", starts[11] + tc - 0.1, 0.35)
    for c in crossings(182, tc + 0.1, 2.2): add("pop_1", starts[11] + c, 0.4)
    add("tambor_impacto", starts[11] + WD.time_of(11, "seis", tc + 0.6) - 0.1, 0.6)
    add("pop_1", starts[12] + WD.time_of(12, "cristo", 1.2) - 0.1, 0.5); add("pop_1", starts[12] + WD.time_of(12, "unidade", 2) - 0.1, 0.5)
def ev2(add, starts):
    ev(add, starts)
    add("whoosh_2", starts[12] + WD.time_of(12, "comenta", 2.6) - 0.1, 0.8); add("pop_1", starts[12] + WD.time_of(12, "comenta", 2.6) + 0.1, 0.6); add("ding", starts[12] + WD.time_of(12, "rankeado", 3.5) - 0.2, 0.6)
rkmix.build("/home/claude/rk19", "/home/claude/musica/Heroic_Age.mp3", mgain=0.08, events=ev2)
rkmix.final("/home/claude/rk19", "sc", 13, "/home/claude/rk19/rankeado_19_estatuas.mp4")
