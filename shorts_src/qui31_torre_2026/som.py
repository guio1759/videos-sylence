import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; d = {**d, "words": [[w["w"], w["t0"], w["s"]] for w in d["words"]], "total": d["total"] + .9}; e = lambda i, w: em(d, i, w)
ev = [("whoosh_boom", .85, 3), ("tambor_impacto", e(0, "maluco"), 3)] + [("ding", s[i][0] - .02, 3) for i in (2, 3, 4, 5)] + [("whoosh_grave", s[i][0] - .28, 1) for i in (8, 9)]
ev += [("pop_1", e(2, "38"), 0), ("carimbo", e(3, "eliminado"), 2), ("carimbo", e(4, "1990") - .2, 2), ("bass_hit", e(5, "casa"), 2), ("riser", s[6][0] + .6, 2), ("carimbo", e(6, "nenhuma"), 2), ("stinger_3", s[7][0], 3)]
ev += [("tambor_impacto", e(7, w) + .17, 1) for w in ("paulista", "libertadores", "copa", "derbi")] + [("bass_hit", e(9, "2027") - .1, 2)]
mixa("/home/claude/a_t/narr.wav", d, sys.argv[1], float(sys.argv[2]), ev, [], [("torcida_comemora", e(7, "primeira"))], nome="mix_torre.wav")
