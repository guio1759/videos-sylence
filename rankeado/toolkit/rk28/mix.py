import sys; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk28")
import rkmix
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45); add("tambor_impacto", 0.02, 0.35); add("ding", 0.1, 0.3)
    tr = WD.time_of(0, "recorde", 1.2) - 0.1; tb = WD.time_of(0, "quarenta", 2.3) - 0.15; tp = WD.time_of(0, "nem", 3.9) - 0.1
    add("swipe_rapido", tr, 0.6); add("swish_1", tr, 1.0)
    for i in range(8): add("tique", tb + i * 0.11, 0.3)
    add("pop_1", tb + 0.9, 0.5)
    add("buzzer", tp, 0.25); add("whoosh_grave", tp, 0.4); add("carimbo", WD.time_of(0, "perto", 4.3) - 0.05, 0.6)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 1.5); add("whoosh_1", starts[k] - 0.05, 0.4)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]; tn = R.tnum(k)
        if k < 10: add("swipe_rapido", s + 0.1, 0.5)          # anúncio rolando
        for i in range(8): add("tique", s + tn + i * R.CNT / 8, 0.28)
        add("riser", s + tn - 0.1, 0.10, maxlen=1.1)
        add("ding", s + tn + R.CNT, 0.3); add("pop_1", s + tn + R.CNT + 0.05, 0.4)
        if k < 10: add("carimbo", s + WD.time_of(k, a[6], 3) - 0.08, 0.6)
    s = starts[10]
    add("riser", s - 1.2, 0.25); add("tambor_impacto", s, 0.5)
    add("buzzer", s + WD.time_of(10, "não", 0.7) - 0.05, 0.3)
    te = [w["t0"] for w in WD.W[10] if w["w"].lower() == "é"][1] - 0.1
    add("swipe_rapido", s + te, 0.6); add("whoosh_grave", s + te, 0.4); add("carimbo", s + WD.time_of(10, "estados", 1.7) - 0.08, 0.6)
    tn = R.tnum(10); add("tambor_impacto", s + tn + R.CNT, 0.65); add("carimbo", s + tn + R.CNT + 0.1, 0.5)
    s = starts[11]
    add("carimbo", s + WD.time_of(11, "sombra", 0.6) - 0.08, 0.6); add("swipe_rapido", s + WD.time_of(11, "chão", 1.0) - 0.1, 0.6)
    tn = WD.time_of(11, "noventa", 1.9) - 0.2; add("riser", s + tn, 0.25, maxlen=1.1); add("tambor_impacto", s + tn + 1.1, 0.7); add("whoosh_grave", s + tn + 1.1, 0.4)
    for i in range(9): add("tique", s + tn + i * 0.12, 0.3)
    add("carimbo", s + WD.time_of(11, "água", 3.8) - 0.1, 0.6)
    s = starts[12]; tc = WD.time_of(12, "comenta", 2.1) - 0.1
    for i in range(8): add("tique", s + 0.2 + i * 0.2, 0.22)
    for x in (0, 0.35, 0.75): add("pop_1", s + tc + x, 0.5)
    add("ding", s + WD.time_of(12, "segue", 3.6) - 0.1, 0.5)
rkmix.build("/home/claude/rk28", "/home/claude/musica/Desert_City.mp3", mgain=0.09, events=ev)
rkmix.final("/home/claude/rk28", "sc", 13, "/home/claude/rk28/rankeado_28_quentes.mp4")
