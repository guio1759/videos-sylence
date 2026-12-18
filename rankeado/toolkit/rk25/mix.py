import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk25")
import rkmix
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45)
    add("riser", 0.2, 0.15, maxlen=1.2)
    tb = WD.time_of(0, "brasileira", 1.6) - 0.1
    add("carimbo", tb, 0.6); add("tambor_impacto", tb + 0.02, 0.45)
    tn = WD.time_of(0, "nordeste", 2.6) - 0.1
    add("pop_1", tn, 0.4); add("buzzer", tn + 0.25, 0.22)
    add("pop_1", WD.time_of(0, "top", 3.4) - 0.15, 0.5)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 1.5); add("whoosh_1", starts[k] - 0.05, 0.4)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        add("bass_hit", s + 0.25, 0.35)               # torre do posto cai
        add("whoosh_2", s + 0.15, 0.35)               # onda revelando a foto
        tn = max(0.7, WD.first_num(k, 1.4) - 0.4)
        add("riser", s + tn, 0.10, maxlen=1.6)        # copacabômetro enchendo
        add("ding", s + tn + 1.6, 0.25)
        add("carimbo", s + WD.time_of(k, a[6], 3) - 0.11, 0.6)
    add("riser", starts[10] - 1.3, 0.3)
    add("tambor_impacto", starts[10] + WD.time_of(10, "cassino", 1.2) - 0.05, 0.6)
    s = starts[11]
    add("pop_1", s + WD.time_of(11, "carro", 3.2) - 0.1, 0.4)
    tv = WD.time_of(11, "navio", 4.8) - 0.12
    add("whoosh_2", s + tv - 0.1, 0.6); add("carimbo", s + tv + 0.05, 0.6); add("tambor_impacto", s + tv + 0.05, 0.4)
    add("pop_1", s + WD.time_of(11, "mil", 5.6) - 0.1, 0.5); add("ding", s + WD.time_of(11, "mil", 5.6) + 0.1, 0.4)
    add("pop_1", starts[12] + WD.time_of(12, "cassino", 0.1) - 0.15, 0.5); add("pop_1", starts[12] + WD.time_of(12, "copacabana", 1.0) - 0.15, 0.5)
    add("whoosh_2", starts[12] + WD.time_of(12, "comenta", 2.4) - 0.1, 0.8); add("ding", starts[12] + WD.time_of(12, "rankeado", 3.0) - 0.2, 0.6)
rkmix.build("/home/claude/rk25", "/home/claude/musica/Bossa_Antigua.mp3", mgain=0.09, events=ev)
rkmix.final("/home/claude/rk25", "sc", 13, "/home/claude/rk25/rankeado_25_praias.mp4")
