import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk24")
import rkmix
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45)
    add("riser", 0.2, 0.15, maxlen=1.2)
    add("carimbo", WD.time_of(0, "segredo", 2.6) - 0.12, 0.6); add("tambor_impacto", WD.time_of(0, "segredo", 2.6) - 0.1, 0.45)
    add("pop_1", WD.time_of(0, "top", 3.6) - 0.15, 0.5)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 1.5); add("whoosh_1", starts[k] - 0.05, 0.4)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        add("bass_hit", s + 0.3, 0.35)                 # placa de madeira
        add("pop_1", s + 0.25, 0.35)                   # ficha entra
        tn = max(0.6, WD.first_num(k, 1.4) - 0.5) + 0.3
        add("riser", s + tn, 0.10, maxlen=1.6)         # árvore crescendo / escalador subindo
        add("ding", s + tn + 1.6, 0.25)
        add("carimbo", s + WD.time_of(k, a[6], 3) - 0.11, 0.6)
    add("riser", starts[10] - 1.3, 0.3)
    add("tambor_impacto", starts[10] + max(0.9, WD.time_of(10, "hyperion", 0.9)) - 0.05, 0.6)
    s = starts[11]
    add("buzzer", s + WD.time_of(11, "multa", 1.6) - 0.1, 0.25); add("tambor_impacto", s + WD.time_of(11, "multa", 1.6) - 0.1, 0.4)
    tb = WD.time_of(11, "brasil", 3.6) - 0.15; add("whoosh_2", s + tb - 0.1, 0.6); add("swish_1", s + tb + 0.04, 1.5)
    ty = WD.time_of(11, "décimo", 5.5) - 0.1; add("carimbo", s + ty - 0.03, 0.6)
    add("pop_1", s + WD.time_of(11, "por", ty + 1.0) - 0.05, 0.5); add("ding", s + WD.time_of(11, "por", ty + 1.0) + 0.1, 0.4)
    add("pop_1", starts[12] + WD.time_of(12, "hyperion", 0.1) - 0.15, 0.5); add("pop_1", starts[12] + WD.time_of(12, "angelim", 1.0) - 0.15, 0.5)
    add("whoosh_2", starts[12] + WD.time_of(12, "comenta", 2.4) - 0.1, 0.8); add("ding", starts[12] + WD.time_of(12, "rankeado", 3.0) - 0.2, 0.6)
rkmix.build("/home/claude/rk24", "/home/claude/musica/Prelude_and_Action.mp3", mgain=0.08, events=ev)
rkmix.final("/home/claude/rk24", "sc", 13, "/home/claude/rk24/rankeado_24_arvores.mp4")
