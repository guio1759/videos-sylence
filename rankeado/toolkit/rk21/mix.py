import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk21")
import rkmix
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45)
    tq = WD.time_of(0, "quinto", 2.4)
    add("tambor_impacto", tq - 0.1, 0.6); add("carimbo", tq - 0.05, 0.6)
    for i in range(1, 6): add("pop_1", tq + 0.08 * i, 0.3)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 1.5); add("whoosh_1", starts[k] - 0.05, 0.4)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        add("whoosh_grave", s + 0.08, 0.5)                                   # vigia abrindo
        add("pop_1", s + 0.3, 0.35)                                          # ficha
        tn = 0.9 if a[0] == 5 else max(0.8, WD.first_num(k, 1.2) - 0.1)
        add("whoosh_3", s + tn, 0.3)                                         # titanômetro
        add("ding", s + tn + 1.15, 0.22)
        if a[6]: add("carimbo", s + WD.time_of(k, a[6][1], 3) - 0.05, 0.6)
    add("riser", starts[10] - 1.3, 0.3)
    add("tambor_impacto", starts[10] + max(0.9, WD.time_of(10, "primeiro", 0.5) + 0.3) - 0.05, 0.6)
    add("whoosh_3", starts[11] + 0.15, 0.35)
    add("carimbo", starts[11] + WD.time_of(11, "cinco", 0.6) + 0.1, 0.6)
    add("whoosh_boom", starts[11] + WD.time_of(11, "sozinho", 2.6) - 0.1, 0.35)
    add("pop_1", starts[12] + WD.time_of(12, "titanic", 0.1) - 0.1, 0.5); add("pop_1", starts[12] + WD.time_of(12, "icon", 0.6) - 0.1, 0.5)
    add("whoosh_2", starts[12] + WD.time_of(12, "comenta", 2.2) - 0.1, 0.8); add("ding", starts[12] + WD.time_of(12, "rankeado", 3.0) - 0.2, 0.6)
rkmix.build("/home/claude/rk21", "/home/claude/musica/Achilles.mp3", mgain=0.08, events=ev)
rkmix.final("/home/claude/rk21", "sc", 13, "/home/claude/rk21/rankeado_21_navios.mp4")
