import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w)
ev = [("whoosh_2", .05, 1), ("ding", e(2, "3"), 1), ("tambor_impacto", e(3, "9"), 1), ("tambor_impacto", e(5, "virou"), 2), ("riser", e(7, "13") - .1, 2), ("bass_hit", e(7, "13"), 3), ("whoosh_grave", e(8, "perde"), 1), ("carimbo", e(8, "9"), 2), ("ding", e(9, "supercopa"), 2), ("swish_1", s[10][0] - .1, 0)]
ev += [("pop_1", e(4, w), 0) for w in ("paulista", "carioca", "copa")] + [("pop_1", e(6, w) + .1, 0) for w in ("carioca", "brasileirao", "paulista", "copa", "libertadores")] + [("pop_1", e(5, w) + .1, 0) for w in ("ganhou", "libertadores", "brasileirao")]
mixa("/home/claude/bal/narr_k.wav", d, sys.argv[1], 0, ev, [], [("torcida_comemora", e(7, "13") + .1)], nome="mix_bal.wav")
