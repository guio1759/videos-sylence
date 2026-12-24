import sys, json, os, unicodedata; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../../common"); from som_vivo import Mix
d = json.load(open(H + "/dados.json")); S = d["segs"]; nn = lambda s: unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
e = lambda i, w: next(q[1] for q in d["words"] if q[2] == i and nn(q[0]).startswith(w)); X0 = S[6][0] - .1; TK = X0 + 3.3; TP = TK + 1; TE = TP + 1.5
M = Mix("/home/claude/ese/audio/narr_k.wav", d["total"] + 6.2)
M.trilha("Eastern_Thought", 30); M.trilha("Rocket", 0, de=S[3][0]); M.trilha("Crusade", 20, de=X0); M.abafa(S[5][0], e(5, "lugar")); M.drop(e(4, "vermelhos")); M.drop(X0 + .55)
for t, n, k in [(.2, "boom", 0), (.55, "whoosh", 0), (e(0, "brasileirao") - .6, "pop", 0), (e(0, "15"), "brilho", 2), (e(0, "15") + .3, "ding", 0), (S[1][0], "whoosh", 0), (e(1, "vila") - .3, "whoosh", 0), (e(1, "vila") + .8, "boom", -2), (e(1, "vila") + 1.05, "carimbo", 0), (e(1, "goiania"), "ding", 0),
  (S[2][0], "whoosh", 0), (e(2, "flamengo"), "pop", 0), (e(2, "fortaleza"), "pop", 0), (e(2, "salvador"), "pop", 0), (e(2, "caxias"), "pop", 0), (e(2, "6"), "carimbo", 0), (S[3][0] + .5, "riser", 0), (e(3, "cubo"), "pop", 0), (e(4, "dourados"), "brilho", 0), (e(4, "vermelhos"), "riser", 0), (e(4, "vermelhos") + .02, "boom", 0), (e(4, "nao"), "carimbo", 1),
  (e(5, "esse"), "whoosh", 0), (e(5, "lugar"), "boom", 0), (e(5, "ultima"), "carimbo", 0), (X0 + .5, "riser", 0), (X0 + .55, "boom", 1), (X0 + 1.2, "pop", 0), (TK, "chute_bola_1", 4), (TP, "tambor_impacto", 3), (TP + .35, "torcida_aww", 4), (TE, "whoosh", 0), (TE + .4, "boom", 0)]: M.ev(n, t, k)
M.render("/home/claude/ese/mix.wav"); print(M.relatorio())
