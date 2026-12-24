import sys; sys.path.insert(0, "/home/claude/vs/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk31")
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
    add("carimbo", WD.time_of(0, "maior", 0.8) - 0.08)
    add("pop_1", WD.time_of(0, "número", 2.6) - 0.08)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        tc = WD.time_of(k, a[10], 2.0) - 0.1
        if k in (1, 4, 7, 9): add(["carimbo", "bass_hit", "stinger_3"][k % 3], s + tc)
        if a[11] and k in (6, 10): add("pop_1", s + WD.time_of(k, a[12], 3) - 0.08)
    s = starts[10]; add("riser", s - 1.0); add("tambor_impacto", s + WD.time_of(10, "bélgica!", 4.0) - 0.1, clima=True)
    s = starts[11]; add("buzzer", s + WD.time_of(11, "top", 2.0) - 0.05); add("pop_1", s + WD.time_of(11, "vinte", 3) - 0.08)
    s = starts[12]; tc = WD.time_of(12, "sim", 2.2) - 0.1
    add("pop_1", s + tc); add("pop_1", s + tc + 0.4); add("ding", s + WD.time_of(12, "segue", 3.2) - 0.1)
rkmix.build("/home/claude/rk31", "/home/claude/musica/On_My_Way.mp3", events=ev)
rkmix.final("/home/claude/rk31", "sc", 13, "/home/claude/rk31/rankeado_31_parques_nacionais.mp4")
