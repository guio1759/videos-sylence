# som: Ouroboros (sombrio, desce o iceberg) -> Lasting Hope na virada (Leila renovou); efeitos só nos momentos que importam
import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../../toolkit/common"); from som_vivo import Mix
d = json.load(open(H + "/dados.json")); S = d["segs"]
import unicodedata; nn = lambda s: unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
def e(i, w, k=0): return [q[1] for q in d["words"] if q[2] == i and nn(q[0]).startswith(w)][k]
M = Mix("/home/claude/s25a/narr_k.wav", d["total"])
M.trilha("Ouroboros", 0); M.trilha("Lasting_Hope", 0, de=e(9, "paulista") - .6)
M.ev("bass_hit", 0.02); M.ev("boom", e(0, "fora")); M.ev("carimbo", e(0, "fora") + .05, -3)
M.ev("whoosh", S[1][0] - .04); M.ev("riser", e(1, "desce"))
for i in (2, 3, 4, 5): M.ev("whoosh", S[i][0] - .04)
M.ev("bass_hit", e(2, "99")); M.ev("torcida_comemora", e(2, "99") + .15)
M.ev("bass_hit", e(3, "48")); M.ev("pop", e(3, "22")); M.ev("pop", e(3, "penafiel"))
M.ev("pop", e(4, "296")); M.ev("bass_hit", e(4, "7")); M.ev("pop", e(4, "gols", 1))
M.ev("carimbo", e(5, "brigado")); M.ev("whoosh", e(5, "braga") - .1)
M.abafa(e(1, "desce"), S[2][0] + .5); M.abafa(S[6][0], S[6][1]); M.ev("riser", S[7][0])
M.drop(S[7][0]); M.ev("boom", S[7][0] + .02); M.ev("tambor_impacto", e(7, "corinthians")); M.ev("buzzer", e(7, "fora")); M.ev("carimbo", e(7, "fora") + .1, -3)
M.ev("tambor_impacto", e(8, "flamengo")); M.ev("carimbo", e(8, "nenhum"))
M.ev("brilho", e(9, "paulista")); M.ev("pop", e(9, "libertadores")); M.ev("pop", e(9, "copa")); M.ev("tambor_impacto", e(9, "13")); M.ev("ding", e(9, "ninguem"))
M.ev("pop", e(10, "sim") - .1); M.ev("pop", e(10, "nao"))
M.render("/home/claude/e3d/vivo_g.wav"); print(M.relatorio())
