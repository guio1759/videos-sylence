import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk22")
import rkmix
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45)
    tn = WD.time_of(0, "não", 0.9)
    add("tambor_impacto", tn - 0.1, 0.6); add("buzzer", tn - 0.05, 0.25); add("pop_1", tn + 0.2, 0.5)
    ta = WD.time_of(0, "cabem", 2.0) - 0.1
    for i in range(12): add("tecla", ta + i * 0.13, 0.35)
    add("ding", ta + 1.65, 0.4)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 1.5); add("whoosh_1", starts[k] - 0.05, 0.4)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        add("bass_hit", s + 0.3, 0.35)                                       # placa assenta
        add("whoosh_3", s + 0.2, 0.25)                                       # foto entra
        tn = max(0.8, WD.first_num(k, 1.3) - 0.1)
        if a[0] == 5: tn = max(0.8, WD.time_of(k, "quase", 1.3) - 0.05)
        for i in range(6): add("tecla", s + tn + i * 0.15, 0.22)           # hodômetro
        tc = WD.time_of(k, a[10], 3) - 0.1
        add("carimbo", s + tc - 0.03, 0.6)
    add("riser", starts[10] - 1.3, 0.3)
    add("tambor_impacto", starts[10] + max(0.9, WD.time_of(10, "altamira", 0.9)) - 0.05, 0.6)
    for key in ("rio", "espírito", "alagoas", "sergipe", "distrito"):
        add("pop_1", starts[11] + WD.time_of(11, key, 1) - 0.1, 0.5)
    add("carimbo", starts[11] + WD.time_of(11, "juntos", 3.5) - 0.08, 0.6)
    add("pop_1", starts[12] + WD.time_of(12, "sim", 1.6) - 0.1, 0.5); add("pop_1", starts[12] + WD.time_of(12, "não", 2.0) - 0.1, 0.5)
    add("whoosh_2", starts[12] + WD.time_of(12, "comenta", 2.4) - 0.1, 0.8); add("ding", starts[12] + WD.time_of(12, "rankeado", 3.0) - 0.2, 0.6)
rkmix.build("/home/claude/rk22", "/home/claude/musica/Stay_the_Course.mp3", mgain=0.08, events=ev)
rkmix.final("/home/claude/rk22", "sc", 13, "/home/claude/rk22/rankeado_22_municipios.mp4")
