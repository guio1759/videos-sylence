import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w); R0, R1 = d["meta"]["replay"]
ev = [("tambor_impacto", e(0, "libertadores"), 2), ("carimbo", e(3, "prorrogacao"), 1), ("carimbo", e(5, "escorregou") + .05, 1), ("stinger_3", e(6, "gol"), 2), ("bass_hit", s[7][0], 1), ("ding", e(12, "proprio"), 1)] + [("whoosh_2", s[i][0] - .05, 0) for i in (1, 2, 3, 4, 5, 8, 12, 13)] + [("whoosh_2", R0, 1)]
mixa("/home/claude/qua23d/final_narr.wav", d, "Exhilarate", 4, ev, [], [("torcida_comemora", e(6, "gol") + .1)], nome="mix_d.wav")
