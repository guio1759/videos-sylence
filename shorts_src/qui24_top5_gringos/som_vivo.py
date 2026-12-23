# som novo (23/12, "mais efeitos e musiquinhas"): toolkit/common/som_vivo.py
import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../../toolkit/common"); from som_vivo import Mix
d = json.load(open(H + "/dados.json")); S = d["segs"]
import unicodedata; nn = lambda s: unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
e = lambda i, w: next(q[1] for q in d["words"] if q[2] == i and nn(q[0]).startswith(w))
M = Mix("/home/claude/q24a/narr_k.wav", d["total"])
M.trilha("Galactic_Rap", 0); M.trilha("Achilles", 13, de=30.1)          # hip-hop leve no ranking; épico que cresce na parte histórica
ech = e(7, "echevarrieta") - .1; M.drop(ech)
for i in (1, 2, 3, 4, 6, 8, 9): M.ev("whoosh", S[i][0] - .04)
M.ev("pop", 0.02); M.ev("pop", e(0, "83") - .1); M.ev("boom", e(0, "nao")); M.ev("carimbo", e(0, "nao") + .05, -3)
M.ev("pop", S[1][0] + .4); M.ev("pop", S[1][0] + .8); M.ev("ding", e(1, "quase"))
M.ev("pop", S[2][0] + .2); M.ev("bass_hit", e(2, "55")); M.ev("pop", e(2, "73") - .1); M.ev("pop", e(2, "fim"))
M.ev("pop", S[3][0] + .2); M.ev("bass_hit", e(3, "57")); M.ev("pop", e(3, "lateral")); M.ev("pop", e(3, "campeao"))
M.ev("bass_hit", e(4, "83")); M.ev("pop", e(4, "26")); M.ev("brilho", e(4, "artilheiro"))
M.ev("riser", 30.12); M.ev("pop", e(5, "dois")); M.ev("pop", e(5, "dois") + .3); M.ev("ding", e(5, "80") - .3)
M.ev("bass_hit", e(6, "106")); M.ev("pop", e(6, "1917")); M.ev("whoosh", e(6, "palestra") - .1); M.ev("pop", e(6, "palestra") + .15)
M.ev("riser", ech); M.ev("boom", ech); M.ev("tambor_impacto", e(7, "113")); M.ev("torcida_comemora", e(7, "113") + .25); M.ev("pop", e(7, "128"))
M.ev("whoosh", e(7, "arrancada") - .1); M.ev("pop", e(7, "arrancada") + .3)
for k in range(6): M.ev("tick", S[8][0] + .3 + k * .23)
M.ev("bass_hit", e(8, "31")); M.ev("carimbo", e(8, "31") + .1, -3); M.ev("pop", e(8, "ritmo"))
M.ev("pop", e(9, "sim") - .1); M.ev("pop", e(9, "nao")); M.ev("brilho", S[9][0] + .3)
M.render("/home/claude/e3d/vivo_a.wav"); print(M.relatorio())
