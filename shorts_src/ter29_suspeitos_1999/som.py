import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w); d["total"] += .5
ev = [("obturador", .1, 1), ("tambor_impacto", e(0, "sao") - .08, 2), ("carimbo", e(1, "suspeitos") - .1, 1), ("carimbo", e(3, "provas") - .12, 1), ("obturador", e(4, "flagrante") - .1, 2), ("carimbo", e(4, "culpado"), 2), ("carimbo", e(5, "culpados"), 2), ("whoosh_grave", s[6][0] - .05, 0), ("carimbo", e(7, "culpado"), 2), ("carimbo", e(8, "culpado"), 2), ("ding", e(9, "alex") - .05, 3), ("chute_bola_1", e(10, "chapeu"), 1), ("whoosh_2", s[11][0] - .05, 0)]
ev += [("camera_click" if k % 2 else "obturador", e(1, w) - .1, 0) for k, w in enumerate("evair cesar euller alex".split())]
a, b = s[2][1] + .15, s[3][0] - .06; ev += [("tique", a + k * (b - a) / 5, 1) for k in range(5)]
mixa("/home/claude/a_ter29a/narr_k.wav", d, sys.argv[1], 0, ev, [], [("torcida_comemora", e(10, "golaco"))], nome="mix_ter29a.wav")
# trilha usada: Investigations com dynaudnorm e +8 dB só nos 5 s do relógio (ffmpeg -af "dynaudnorm=f=400:g=15:p=.6:m=20,volume='if(between(t,15.0,20.2),2.6,1)':eval=frame")
