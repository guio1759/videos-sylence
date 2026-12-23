import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w)
ev = [("bass_hit", e(0, "nao"), 2), ("ding", e(1, "quase"), 1), ("stinger_3", e(5, "dois"), 2), ("ding", e(7, "echevarrieta"), 2), ("tambor_impacto", e(7, "113"), 2), ("carimbo", e(8, "31"), 1)] + [("whoosh_2", s[i][0] - .05, 0) for i in (2, 3, 4, 6, 7)]
mixa("/home/claude/q24a/narr_k.wav", d, "Galactic_Rap", 0, ev, [], [("torcida_comemora", e(7, "113") + .2)], nome="mix_a.wav")
