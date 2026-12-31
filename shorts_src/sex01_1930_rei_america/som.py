# som: Covert Affair (investigação) -> Heroic Age na soma; efeitos só nos momentos que importam
import sys, json, os, re, unicodedata; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../../toolkit/common"); from som_vivo import Mix
d = json.load(open(H + "/dados.json")); S = d["segs"]; nn = lambda s: re.sub("[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
def e(i, w, k=0): return [q[1] for q in d["words"] if q[2] == i and nn(q[0]).startswith(w)][k]
M = Mix("/home/claude/rei/narr_k.wav", d["total"]); M.trilha("Covert_Affair", 8); M.trilha("Heroic_Age", 20, de=e(5, "soma"))
M.ev("bass_hit", .02); M.ev("buzzer", e(0, "perdeu")); M.ev("carimbo", e(0, "proprio")); M.ev("whoosh", S[1][0]); M.ev("brilho", e(1, "250")); M.ev("carimbo", e(1, "resultado"))
M.ev("whoosh", S[2][0]); M.ev("pop", e(2, "41")); M.ev("tambor_impacto", e(2, "atras")); M.ev("whoosh", S[3][0]); M.ev("pop", e(3, "46")); M.ev("bass_hit", e(3, "gustavo")); M.ev("pop", e(3, "49"))
M.abafa(S[4][0], e(4, "paredes")); M.ev("riser", e(4, "paredes")); M.drop(e(4, "paredes")); M.ev("boom", e(4, "paredes") + .02); M.ev("torcida_aww", e(4, "70"))
M.ev("pop", e(5, "flaco")); M.ev("pop", e(5, "gomez")); M.ev("tambor_impacto", e(5, "95")); M.ev("bass_hit", e(5, "25")); M.ev("whoosh", S[6][0]); M.ev("ding", e(6, "6")); M.ev("carimbo", e(6, "185"))
M.ev("whoosh", S[7][0]); M.ev("brilho", e(7, "coroa")); M.ev("pop", e(7, "flaco")); M.ev("pop", e(7, "gomez")); M.render("/home/claude/rei/mix.wav"); print(M.relatorio())
