import sys; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk30")
import rkmix
_D = rkmix.Diretor
class DP(_D):
    def add(self, nome, t, *a, clima=False, prio=0):
        return _D.add(self, nome, t, clima=clima, prio=(9 if nome == "whoosh_2" else (10 if nome in ("carimbo", "bass_hit", "stinger_3") else prio)))
rkmix.Diretor = DP
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0)
    tp = WD.time_of(0, "primeira", 0.6) - 0.08; add("carimbo", tp)
    tn = WD.time_of(0, "não", 2.2) - 0.08; add("buzzer", tn + 0.1)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        ty = WD.first_num(k, 1.0) - 0.1
        add(["carimbo", "bass_hit", "stinger_3"][k % 3], s + ty)
        if k in (1, 10): add("ding", s + ty + R.CNT)
        tk = WD.time_of(k, a[6], 3) - 0.08
        if k in (4, 10): add("pop_1", s + tk)
    s = starts[10]; add("riser", s - 1.0); add("tambor_impacto", s + max(0.0, WD.time_of(10, "recife!", 1.4) - 0.35), clima=True)
    s = starts[11]; add("carimbo", s + WD.first_num(11, 2.0) - 0.1); add("pop_1", s + WD.time_of(11, "muita", 4) - 0.08)
    s = starts[12]; tc = WD.time_of(12, "sim", 2.2) - 0.1
    add("pop_1", s + tc); add("pop_1", s + tc + 0.4); add("ding", s + WD.time_of(12, "segue", 3.2) - 0.1)
rkmix.build("/home/claude/rk30", "/home/claude/musica/Wholesome.mp3", events=ev)
rkmix.final("/home/claude/rk30", "sc", 13, "/home/claude/rk30/rankeado_30_capitais_antigas.mp4")
