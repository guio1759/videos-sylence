import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w); d["total"] += .4
ev = [("whoosh_boom", .82, 3), ("carimbo", e(0, "verdade") - .06, 2), ("stinger_3", e(1, "cruel") - .06, 2), ("carimbo", e(2, "gol") - .06, 2), ("carimbo", e(3, "valeu") - .08, 2), ("carimbo", e(5, "2") - .06, 2), ("bass_hit", e(6, "caiu"), 3), ("carimbo", e(8, "4") - .06, 2), ("tambor_impacto", e(9, "corinthians") - .08, 3)]
ev += [("whoosh_2", e(i, w) - .1, 0) for i in (4, 7, 10) for w in ("fogo", "gelo")] + [("whoosh_grave", s[i][0] - .05, 0) for i in (2, 5, 8)] + [("pop_1", e(11, "fogo"), 1)]
mixa("/home/claude/a_p/narr_k.wav", d, sys.argv[1], float(sys.argv[2]), ev, [(s[i][1] + .12, s[i + 1][0] - .06) for i in (4, 7, 10)], [("torcida_comemora", e(9, "rival"))], nome="mix_pactos.wav")
