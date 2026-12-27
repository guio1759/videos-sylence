import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w)
ev = [("whoosh_2", .05, 1), ("tambor_impacto", e(0, "volta"), 1), ("buzzer", e(0, "vaga"), 3), ("whoosh_3", s[1][0] - .05, 0), ("whoosh_1", s[3][0] - .05, 0), ("ding", e(3, "america"), 2), ("bass_hit", e(4, "109"), 2), ("carimbo", e(5, "veiga") + .25, 2), ("whoosh_2", s[6][0] - .05, 0), ("carimbo", e(6, "evangelista") + .7, 0), ("whoosh_grave", e(7, "nao"), 0), ("pop_1", e(7, "banco"), 1), ("tambor_impacto", e(8, "supercopa"), 2), ("swish_1", s[9][0], 0)]
ev += [("pop_1" if k % 2 else "porta_chute", e(2, w), 0) for k, w in enumerate("murilo gomez barboza giay piquerez marlon evangelista arias flaco sosa".split())]
mixa("/home/claude/a_seg28_1930_prancheta_veiga/narr_k.wav", d, sys.argv[1], 0, ev, [], [], nome="mix_veiga.wav")
