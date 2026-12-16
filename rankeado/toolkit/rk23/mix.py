import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk23")
import rkmix
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45)
    tn = WD.time_of(0, "não", 0.9)
    add("tambor_impacto", tn - 0.1, 0.6); add("buzzer", tn - 0.05, 0.25)
    add("carimbo", WD.time_of(0, "segunda", 1.8) - 0.08, 0.6)
    add("pop_1", WD.time_of(0, "dez", 2.6) - 0.2, 0.5)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 1.5); add("whoosh_1", starts[k] - 0.05, 0.4)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        add("bass_hit", s + 0.3, 0.35)                                   # placa assenta
        add("whoosh_grave", s + 0.35, 0.35); add("riser", s + 0.3, 0.12, maxlen=0.6)   # comporta sobe
        tn = max(0.8, WD.first_num(k, 1.3) - 0.1)
        if a[0] == 4: tn = max(0.8, WD.time_of(k, "quase", 1.3) - 0.05)
        if a[0] == 6: tn = max(0.8, WD.time_of(k, "passa", 1.3) - 0.05)
        for i in range(6): add("tecla", s + tn + i * 0.16, 0.22)        # LED contando
        tc = WD.time_of(k, a[6], 3) - 0.08
        add("carimbo", s + tc - 0.03, 0.6)
    add("ding", starts[8] + WD.time_of(8, "recorde", 4) + 0.5, 0.4)
    add("riser", starts[10] - 1.3, 0.3)
    add("tambor_impacto", starts[10] + max(0.9, WD.time_of(10, "gargantas", 0.9)) - 0.05, 0.6)
    add("pop_1", starts[11] + WD.time_of(11, "nasa", 1.4) - 0.1, 0.5)
    add("carimbo", starts[11] + WD.time_of(11, "tiquinho", 2.6) - 0.1, 0.6)
    tb = WD.time_of(11, "brasil", 3.6) - 0.15; add("whoosh_2", starts[11] + tb - 0.1, 0.6)
    tt = WD.time_of(11, "três", tb + 0.6) - 0.1
    for i in range(3): add("pop_1", starts[11] + tt + i * 0.22, 0.5)
    add("ding", starts[11] + tt + 0.5, 0.4)
    add("pop_1", starts[12] + WD.time_of(12, "itaipu", 0.1) - 0.15, 0.5); add("pop_1", starts[12] + WD.time_of(12, "gargantas", 1.0) - 0.15, 0.5)
    add("whoosh_2", starts[12] + WD.time_of(12, "comenta", 2.4) - 0.1, 0.8); add("ding", starts[12] + WD.time_of(12, "rankeado", 3.0) - 0.2, 0.6)
rkmix.build("/home/claude/rk23", "/home/claude/musica/Raving_Energy.mp3", mgain=0.08, events=ev)
rkmix.final("/home/claude/rk23", "sc", 13, "/home/claude/rk23/rankeado_23_hidreletricas.mp4")
