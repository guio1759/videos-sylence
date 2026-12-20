import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk27")
import rkmix
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45); add("tambor_impacto", 0.02, 0.35)
    tn = WD.time_of(0, "não", 0.9) - 0.05
    add("carimbo", tn, 0.6); add("buzzer", tn + 0.02, 0.25)
    tq = WD.time_of(0, "quatro", 2.6) - 0.1
    add("pop_1", tq, 0.5); add("riser", tq - 0.1, 0.1, maxlen=0.8)
    tl = WD.time_of(0, "limpador", 4.2) - 0.2
    add("tambor_impacto", tl, 0.5); add("whoosh_grave", tl, 0.4); add("swipe_rapido", tl + 0.2, 0.5)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 1.5); add("whoosh_1", starts[k] - 0.05, 0.4)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        add("swipe_rapido", s + 0.42, 0.5); add("swish_1", s + 0.62, 0.5)   # limpador vai e volta
        tn = max(0.7, WD.first_num(k, 1.4) - 0.4)
        add("riser", s + tn, 0.10, maxlen=1.6)
        add("ding", s + tn + 1.65, 0.28)
        add("carimbo", s + WD.time_of(k, a[6], 3) - 0.08, 0.6)
    add("riser", starts[10] - 1.3, 0.3)
    add("tambor_impacto", starts[10], 0.55); add("whoosh_grave", starts[10], 0.4)
    add("tambor_impacto", starts[10] + WD.time_of(10, "primeiro", 0.3) + 0.5, 0.6)
    s = starts[11]
    add("carimbo", s + WD.time_of(11, "recorde", 1.0) - 0.1, 0.6)
    tv = WD.time_of(11, "vinte", 2.4) - 0.3
    add("riser", s + tv, 0.2, maxlen=1.4); add("tambor_impacto", s + tv + 1.4, 0.6); add("whoosh_grave", s + tv + 1.4, 0.4)
    tp = WD.time_of(11, "pontes", 4.0) - 0.2
    add("swipe_rapido", s + tp + 0.2, 0.5); add("carimbo", s + tp + 0.9, 0.55)
    add("pop_1", starts[12] + WD.time_of(12, "sim", 2.2) - 0.15, 0.5); add("pop_1", starts[12] + WD.time_of(12, "não", 2.6) - 0.15, 0.5)
    add("whoosh_2", starts[12] + WD.time_of(12, "comenta", 3.0) - 0.1, 0.8); add("ding", starts[12] + WD.time_of(12, "rankeado", 3.6) - 0.2, 0.6)
rkmix.build("/home/claude/rk27", "/home/claude/musica/Atlantean_Twilight.mp3", mgain=0.09, events=ev)
rkmix.final("/home/claude/rk27", "sc", 13, "/home/claude/rk27/rankeado_27_chuvosos.mp4")
