import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w)
ev = [("tambor_impacto", e(0, "tres"), 2), ("bass_hit", e(0, "cruel"), 1), ("bass_hit", e(7, "quatro"), 0), ("stinger_3", e(9, "perder"), 2)] + [("whoosh_2", s[i][0] - .05, 0) for i in (1, 3, 5, 7, 9, 11, 13)]
mixa("/home/claude/qua23c/narr_k.wav", d, "Clash_Defiant", 6, ev, [(s[i][1] + .15, s[i + 1][0]) for i in (4, 8, 12)], nome="mix_q.wav")
