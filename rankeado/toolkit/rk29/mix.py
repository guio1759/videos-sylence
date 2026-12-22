import sys; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit"); sys.path.insert(0, "/home/claude/rk29")
import rkmix
_D = rkmix.Diretor
class DP(_D):
    def add(self, nome, t, *a, clima=False, prio=0):
        return _D.add(self, nome, t, clima=clima, prio=(5 if nome == 'whoosh_2' else prio))
rkmix.Diretor = DP
sys.argv = ["x", "x"]
import render as R
WD = R.WD
def ev(add, starts):
    add("whoosh_boom", 0.0); add("tambor_impacto", 0.02)
    tn = WD.time_of(0, "noventa", 1.8) - 0.1
    for i in range(6): add("tique", tn + i * R.CNT / 6)
    add("ding", tn + R.CNT)
    tc = WD.time_of(0, "café!", 3.8) - 0.12
    add("buzzer", tc + 0.1); add("carimbo", tc + 0.1)
    for k in range(1, 11):
        s = starts[k]; a = R.A[k - 1]
        to = (WD.time_of(10, "nióbio!", 0.76) - 0.05) if k == 10 else 0.55
        add("swipe_rapido", s + to)             # portas abrindo
        t0 = WD.first_num(k, 1.0) - 0.1
        for i in range(3): add("tique", s + t0 + i * R.CNT / 3)
        if k in (1, 10): add("ding", s + t0 + R.CNT)
        tk = WD.time_of(k, a[5], 3) - 0.08
        if k == 9: tk = [w["t0"] for w in WD.W[9] if w["w"].lower().strip(",.:!") == "três"][0] - 0.08
        add("carimbo", s + tk)
    s = starts[10]; add("riser", s - 1.0); add("tambor_impacto", s + WD.time_of(10, "nióbio!", 0.76) - 0.05, clima=True)
    s = starts[11]; add("carimbo", s + WD.time_of(11, "forte:", 2.4) - 0.1)
    for w in ("carro", "turbina", "ressonância"): add("pop_1", s + WD.time_of(11, w, 3) - 0.08)
    s = starts[12]; tc = WD.time_of(12, "sim", 2.2) - 0.1
    add("pop_1", s + tc); add("pop_1", s + tc + 0.4); add("ding", s + WD.time_of(12, "segue", 3.2) - 0.1)
rkmix.build("/home/claude/rk29", "/home/claude/musica/Samba_Isobel.mp3", events=ev)
rkmix.final("/home/claude/rk29", "sc", 13, "/home/claude/rk29/rankeado_29_brasil_n1.mp4")
