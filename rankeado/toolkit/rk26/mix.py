import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk26")
import rkmix
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45); add("riser", 0.2, 0.15, maxlen=1.2)
    tm = WD.time_of(0, "mais", 1.0) - 0.1
    add("carimbo", tm, 0.6); add("tambor_impacto", tm + 0.02, 0.45)
    add("pop_1", WD.time_of(0, "brasil", 3.0) - 0.1, 0.5)
    tt = WD.time_of(0, "teleférico", 4.0) - 0.15
    add("whoosh_2", tt - 0.05, 0.5); add("pop_1", tt, 0.4)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 1.5); add("whoosh_1", starts[k] - 0.05, 0.4)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        add("whoosh_2", s + 0.05, 0.35)               # cabine chegando
        add("swipe_rapido", s + 0.4, 0.45)            # portas abrindo
        tn = max(0.7, WD.first_num(k, 1.4) - 0.4)
        add("riser", s + tn, 0.10, maxlen=1.6)        # altímetro subindo
        add("ding", s + tn + 1.65, 0.28)              # selo Neblina
        add("carimbo", s + WD.time_of(k, a[6], 3) - 0.08, 0.6)
    add("riser", starts[10] - 1.3, 0.3)
    add("tambor_impacto", starts[10] + WD.time_of(10, "primeira", 0.3) + 0.4, 0.6)
    s = starts[11]
    add("carimbo", s + WD.time_of(11, "maior", 1.5) - 0.1, 0.6)
    tv = WD.time_of(11, "vilarejo", 3.4) - 0.2
    add("whoosh_2", s + tv, 0.6); add("swipe_rapido", s + tv + 0.35, 0.4)
    tc = WD.time_of(11, "cinco", 5.0) - 0.5
    add("riser", s + tc, 0.15, maxlen=1.0); add("carimbo", s + tc + 1.0, 0.6); add("tambor_impacto", s + tc + 1.0, 0.4)
    add("pop_1", starts[12] + WD.time_of(12, "sim", 1.8) - 0.15, 0.5); add("pop_1", starts[12] + WD.time_of(12, "não", 2.2) - 0.15, 0.5)
    add("whoosh_2", starts[12] + WD.time_of(12, "comenta", 2.8) - 0.1, 0.8); add("ding", starts[12] + WD.time_of(12, "rankeado", 3.4) - 0.2, 0.6)
rkmix.build("/home/claude/rk26", "/home/claude/musica/Inspired.mp3", mgain=0.09, events=ev)
rkmix.final("/home/claude/rk26", "sc", 13, "/home/claude/rk26/rankeado_26_cidades_altas.mp4")
