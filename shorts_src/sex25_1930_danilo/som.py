import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w)
ev = [("carimbo", e(0, "110") - .1, 2), ("carimbo", e(0, "129") - .1, 2), ("carimbo", e(1, "bicampeao"), 1), ("carimbo", e(2, "nottingham") + .25, 0),
      ("bass_hit", e(4, "caiu") + .05, 2), ("ding", e(5, "129") - .15, 1), ("carimbo", e(6, "nao"), 2), ("pop_1", e(7, "santos") - .15, 0), ("pop_1", e(7, "russia") - .15, 0)] + [("swish_1", s[i][0] - .1, 0) for i in (2, 5, 8, 9)]
mixa("/home/claude/dan/narr_k.wav", d, "Spy_Glass", 0, ev, [], [], nome="mix_dan.wav")
