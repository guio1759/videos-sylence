import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../../toolkit/common"); from som_vivo import Mix
d = json.load(open(H + "/dados.json")); S = d["segs"]
import unicodedata; nn = lambda s: unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
e = lambda i, w: next(q[1] for q in d["words"] if q[2] == i and nn(q[0]).startswith(w))
M = Mix("/home/claude/q24b/narr_k.wav", d["total"])
M.trilha("Covert_Affair", 0); M.abafa(S[5][0] - .05, e(5, "depois") - .1)     # "um detalhe": trilha abafada, volta no Mundial
mas = e(0, "mas") - .08; M.drop(mas)
for i in (1, 2, 3, 4, 5, 6): M.ev("whoosh", S[i][0] - .04)
M.ev("pop", 0.02); M.ev("brilho", e(0, "campeao")); M.ev("riser", mas); M.ev("whoosh", mas); M.ev("boom", e(0, "palmeiras")); M.ev("carimbo", e(0, "palmeiras") + .05, -3)
M.ev("pop", S[1][0] + .25); M.ev("pop", S[1][0] + .45); M.ev("pop", e(1, "colunistas")); M.ev("tambor_impacto", e(1, "72")); M.ev("torcida_comemora", e(1, "72") + .2); M.ev("bass_hit", e(1, "28"), -3)
M.ev("pop", e(2, "paulista")); M.ev("pop", e(2, "copa")); M.ev("bass_hit", e(2, "libertadores")); M.ev("brilho", e(2, "libertadores") + .3); M.ev("pop", e(2, "quarta"))
M.ev("pop", e(3, "brasileirao") + .4); M.ev("bass_hit", e(3, "82")); M.ev("pop", e(3, "7") + .1); M.ev("pop", e(3, "carioca"))
M.ev("pop", e(4, "vitoria")); M.ev("carimbo", e(4, "vitoria") + .25); M.ev("pop", e(4, "estudiantes")); M.ev("carimbo", e(4, "estudiantes") + .25)
M.ev("pop", e(5, "votacao")); M.ev("tick", e(5, "11")); M.ev("pop", e(5, "11") + .2); M.ev("whoosh", e(5, "depois") - .1); M.ev("buzzer", e(5, "penaltis"))
M.ev("pop", e(6, "palmeiras") - .1); M.ev("pop", e(6, "flamengo") - .1); M.ev("brilho", S[6][0] + .3)
M.render("/home/claude/e3d/vivo_b.wav"); print(M.relatorio())
