import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w)
ev = [("carimbo", e(0, "selecao") - .1, 1), ("bass_hit", e(0, "palmeiras"), 3), ("camera_click", e(1, "mineirao") - .15, 1), ("carimbo", e(2, "inedita"), 1), ("ding", e(3, "todo"), 1), ("carimbo", e(4, "divino"), 0),
      ("carimbo", e(6, "invicto"), 0), ("apito_juiz", e(7, "penalti") - .1, 2), ("chute_bola_1", e(7, "rinaldo") + .12, 2), ("chute_bola_2", e(8, "segundo") - .1, 1), ("bass_hit", e(9, "cbf"), 1), ("ding", e(10, "jogou"), 2)] + [("swish_1", s[i][0] - .1, 0) for i in (1, 3, 5, 9, 11)]
mixa("/home/claude/v65/narr_k.wav", d, "Lost_Frontier", 0, ev, [], [("torcida_comemora", next(q[1] for q in d["words"] if q[2] == 8 and q[0] == "3") + .1)], nome="mix_65.wav")
