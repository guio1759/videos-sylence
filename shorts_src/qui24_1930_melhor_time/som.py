import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w)
ev = [("whoosh_2", e(0, "mas") - .08, 1), ("carimbo", e(0, "palmeiras"), 2), ("tambor_impacto", e(1, "72"), 2), ("bass_hit", e(3, "82"), 1), ("carimbo", e(4, "vitoria") + .25, 0), ("carimbo", e(4, "estudiantes") + .25, 0), ("buzzer", e(5, "penaltis"), 2)] + [("whoosh_2", s[i][0] - .05, 0) for i in (2, 3, 5, 6)]
mixa("/home/claude/q24b/narr_k.wav", d, "Covert_Affair", 0, ev, [], [], nome="mix_b.wav")
