import sys; sys.path.insert(0, "/home/claude/vs/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk32")
import rkmix
_D = rkmix.Diretor
class DP(_D):
    def add(self, nome, t, *a, clima=False, prio=0):
        return _D.add(self, nome, t, clima=clima, prio=(9 if nome == "whoosh_2" else (10 if nome in ("carimbo", "bass_hit", "stinger_3", "tambor_impacto") else prio)))
rkmix.Diretor = DP
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0)
    add("carimbo", WD.time_of(0, "não", 1.4) - 0.05)
    add("buzzer", WD.time_of(0, "pódio!", 3.4) - 0.1)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        if a[9] and k in (1, 4, 7, 8): add("pop_1", s + WD.time_of(k, a[10], 3) - 0.08)
    s = starts[5]; add("bass_hit", s + WD.time_of(5, "sexto!", 3.5) - 0.08)
    s = starts[9]; add("stinger_3", s + WD.time_of(9, "inaugurada", 3.0) - 0.08)
    s = starts[10]; add("riser", s - 1.0); add("tambor_impacto", s + WD.time_of(10, "cinquenta", 4.0) - 0.15, clima=True)
    s = starts[11]; add("carimbo", s + WD.time_of(11, "nordeste", 0.5) - 0.1); add("pop_1", s + WD.time_of(11, "ceará", 2.2) - 0.1)
    s = starts[12]; add("pop_1", s + WD.time_of(12, "redentor", 2.0) - 0.1); add("pop_1", s + WD.time_of(12, "rita?", 2.6) - 0.1)
    add("ding", s + WD.time_of(12, "natal", 3.8) - 0.1)
rkmix.build("/home/claude/rk32", "/home/claude/musica/Jingle_Bells_Calm.mp3", events=ev)
rkmix.final("/home/claude/rk32", "sc", 13, "/home/claude/rk32/rankeado_32_estatuas_religiosas.mp4")
