import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w)
ev = [("tambor_impacto", e(1, "76"), 2), ("bass_hit", e(2, "57"), 1), ("ding", e(3, "5"), 2), ("stinger_3", e(5, "18"), 2), ("carimbo", e(6, "titular"), 0)] + [("whoosh_2", s[i][0] - .05, 0) for i in range(1, 7)] + [("camera_click", e(4, k), 0) for k in ("74", "71", "70", "68")]
mixa("/home/claude/ter22n/narr_k.wav", d, "Take_a_Chance", 4, ev, [], [("torcida_comemora", e(1, "76") + .2)], nome="mix_n.wav")
