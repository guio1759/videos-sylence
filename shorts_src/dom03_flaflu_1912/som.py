import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w)
k = lambda i, w, n: [q[1] for q in d["words"] if q[2] == i and q[0].lower().startswith(w)][n]
ev = [("carimbo", e(0, "flamengo"), 1), ("carimbo", e(0, "fluminense"), 2), ("bass_hit", e(0, "briga"), 3), ("carimbo", e(3, "barrou"), 2), ("bass_hit", e(3, "briga"), 1), ("ding", e(4, "carioca"), 0), ("whoosh_2", e(4, "embora") - .1, 2), ("ding", e(5, "aceitou"), 2),
      ("camera_click", e(6, "quadriculada") + .15, 1), ("whoosh_1", e(6, "papagaio") - .2, 1), ("carimbo", e(7, "primeiro"), 1), ("apito_juiz", s[9][0] + .05, 2), ("chute_bola_1", e(9, "1") - .3, 1), ("chute_bola_2", e(9, "empatou") - .3, 1), ("chute_bola_1", e(9, "outro") - .3, 1), ("chute_bola_2", k(9, "empatou", 1) - .3, 1), ("chute_bola_1", e(10, "3") - .4, 2), ("bass_hit", e(11, "194"), 1), ("ding", e(12, "pai"), 2)]
mixa("/home/claude/vff/narr_k.wav", d, "Hep_Cats", 0, ev, [], [("torcida_comemora", e(10, "3") + .05)], nome="mix_ff.wav")
