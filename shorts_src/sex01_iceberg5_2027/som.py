# som: Ice Flow (frio, desce o iceberg) -> Despair and Triumph na subida; efeitos só nos momentos que importam
import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../../toolkit/common"); from som_vivo import Mix
d = json.load(open(H + "/dados.json")); S = d["segs"]
import re, unicodedata; nn = lambda s: re.sub("[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
def e(i, w, k=0): return [q[1] for q in d["words"] if q[2] == i and nn(q[0]).startswith(w)][k]
M = Mix("/home/claude/a_i5/narr_k.wav", d["total"])
M.trilha("Ice_Flow", 20); M.trilha("Despair_and_Triumph", 40, de=S[10][0] + 1.0)
M.ev("bass_hit", 0.02); M.ev("boom", e(0, "time")); M.ev("carimbo", e(0, "sem"), -2)
M.ev("whoosh", S[1][0] - .04); M.ev("riser", e(1, "desce"))
for i in (2, 3, 4, 5): M.ev("whoosh", S[i][0] - .04)
M.ev("tambor_impacto", e(2, "flamengo")); M.ev("tambor_impacto", e(2, "palmeiras")); M.ev("ding", e(2, "taca"))
M.ev("bass_hit", e(3, "41")); M.ev("brilho", e(3, "final"))
M.ev("pop", e(4, "9")); M.ev("pop", e(4, "5")); M.ev("carimbo", e(4, "8", 1))
M.ev("bass_hit", e(5, "3")); M.ev("pop", e(5, "internacional")); M.ev("pop", e(5, "botafogo")); M.ev("carimbo", e(5, "mesmo"))
M.abafa(e(1, "desce"), S[2][0] + .5); M.abafa(S[6][0], S[6][1]); M.ev("riser", S[7][0])
M.drop(S[7][0]); M.ev("boom", S[7][0] + .02); M.ev("tambor_impacto", e(7, "perde"), 2)
M.ev("bass_hit", e(8, "corinthians")); M.ev("whoosh", e(8, "6") + .3); M.ev("buzzer", e(8, "caia")); M.ev("ding", e(8, "botafogo"))
M.ev("boom", e(9, "9") - .1); M.ev("riser", S[10][0] + 1.2); M.ev("pop", e(10, "taca")); M.ev("pop", e(10, "susto")); M.ev("pop", e(10, "queda"))
M.render("/home/claude/a_i5/mix.wav"); print(M.relatorio())
