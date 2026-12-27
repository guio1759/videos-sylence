import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../ter22c_inocente_explicado"); from som import mixa, em
d = json.load(open(H + "/dados.json")); s = d["segs"]; e = lambda i, w: em(d, i, w)
ev = [("stinger_3", .1, 1), ("ding", e(1, "5"), 1), ("whoosh_2", e(1, "3") - .1, 0)] + [("whoosh_3", s[i][0] - .05, 0) for i in (2, 4, 6)] + [("ding", s[i][0] + .05, 3) for i in (3, 5)] + [("bass_hit", s[7][0] + .05, 3), ("tambor_impacto", e(5, "3"), 2), ("pop_1", e(6, "dica"), 1), ("carimbo", e(7, "2002") - .2, 0), ("whoosh_grave", s[8][0] - .05, 0)]
for i, ws in ((2, "flamengo gremio benfica palmeiras corinthians"), (4, "vitoria flamengo palmeiras atletico bahia"), (6, "sao middlesbrough atletico vasco flamengo celtic palmeiras")): ev += [("swish_1" if k % 2 else "pop_1", e(i, w), 0) for k, w in enumerate(ws.split())]
for i in (2, 4, 6):
    a, b = s[i][1] + .12, s[i + 1][0] - .06; ev += [("tique", a + k * (b - a) / 5, 0) for k in range(5)]
mixa("/home/claude/a_seg28_quiz_tv/narr_k.wav", d, sys.argv[1], 0, ev, [], [("torcida_comemora", s[7][0] + .3)], nome="mix_quiz.wav")
