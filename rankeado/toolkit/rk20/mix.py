import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk20")
import rkmix
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45)
    tp = WD.time_of(0, "não", 1.0)
    add("tambor_impacto", tp - 0.1, 0.6); add("carimbo", tp + 0.05, 0.6)
    add("pop_1", WD.time_of(0, "passageiro", 2.6), 0.5)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 1.2); add("whoosh_1", starts[k] - 0.05, 0.35)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        add("whoosh_grave", s + 0.1, 0.5); add("bass_hit", s + 0.62, 0.35)   # portas do hangar abrindo
        add("pop_1", s + 0.3, 0.35)                                          # ficha
        tn = max(0.8, WD.first_num(k, 1.2) - 0.1)
        add("whoosh_3", s + tn, 0.35)                                        # asas abrindo no campo
        add("ding", s + tn + 1.15, 0.22)
        if a[5]: add("carimbo", s + WD.time_of(k, a[5][1], 3) - 0.05, 0.6)
    add("riser", starts[10] - 1.3, 0.3)
    add("tambor_impacto", starts[10] + max(0.9, WD.time_of(10, "primeiro", 0.5) + 0.3) - 0.05, 0.6)
    tg = WD.time_of(11, "asa", 2.2) - 0.1
    add("whoosh_boom", starts[11] + tg, 0.35)
    add("carimbo", starts[11] + WD.time_of(11, "gol", tg + 1.0) - 0.05, 0.6)
    add("tambor_impacto", starts[11] + WD.time_of(11, "foguete", 5.0) - 0.15, 0.55)
    add("pop_1", starts[12] + WD.time_of(12, "a380", 0.1) - 0.1, 0.5); add("pop_1", starts[12] + WD.time_of(12, "stratolaunch", 0.8) - 0.1, 0.5)
    add("whoosh_2", starts[12] + WD.time_of(12, "comenta", 2.6) - 0.1, 0.8); add("ding", starts[12] + WD.time_of(12, "rankeado", 3.5) - 0.2, 0.6)
rkmix.build("/home/claude/rk20", "/home/claude/musica/Unity.mp3", mgain=0.08, events=ev)
rkmix.final("/home/claude/rk20", "sc", 13, "/home/claude/rk20/rankeado_20_avioes.mp4")
