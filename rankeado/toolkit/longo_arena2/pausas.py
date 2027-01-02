# abre espaço na narração para a roleta (suspense) e monta a linha do tempo
import json, re, numpy as np
from scipy.io import wavfile
from roteiro import S
WD = json.load(open("words.json")); SR = 44100; VOFF = .12
QN = {"Altitude": "alt", "Árvore na rua": "arv", "População": "pop", "Riqueza por morador": "pib", "Juventude": "jovem", "Idade": "antiga", "Tamanho": "area", "Mais a leste": "leste", "TAMANHO!": "area", "IDADE!": "antiga", "MAIS A LESTE!": "leste"}
W2, D2, T, Q = [], [], [0.], []
for k, (tp, x, txt, r, ps) in enumerate(S):
    sr, v = wavfile.read(f"v/v_{k:02d}.wav"); ws = [list(w) for w in WD[k]]; cut = []; toks = [w[0] for w in ws]; q = []
    if tp in ("duelo", "tres", "final"):
        for nm, cod in QN.items():
            p = nm.split(); 
            for i in range(len(toks) - len(p) + 1):
                seg = toks[i:i + len(p)]; f = " ".join(seg)
                if f.rstrip(":") == nm and (f.endswith(":") or nm.endswith("!")) or (tp == "final" and x < 5 and f.lower().rstrip(":.!,") == nm.lower()): q.append((i, cod))
        q = sorted(set(q)); cut = [(i, .95 if tp == "duelo" else (.9 if tp == "final" and x < 5 else 1.5)) for i, _ in q]
    if tp == "duelo" and x in (4,): cut += [(next(i for i, t in enumerate(toks) if t == "contra" and i > 30), .5)]
    out, pos, sh = [], 0, 0.
    for i, p in sorted(cut):
        m = (ws[i - 1][1] * 0 + ws[i - 1][2] + ws[i][1]) / 2 if i else 0; 
        # procura o ponto mais silencioso perto do corte
        a = int(max(0, ws[i - 1][2] - .12) * SR); b = int((ws[i][1] + .1) * SR); e = np.convolve(v[a:b].astype(float) ** 2, np.ones(600) / 600, "same") if b - a > 1300 else None
        c = a + int(np.argmin(e[600:-600])) + 600 if e is not None else int(m * SR)
        out += [v[pos:c], np.zeros(int(p * SR), v.dtype)]; pos = c
        for w in ws[i:]: w[1] += p; w[2] += p
    out.append(v[pos:]); v2 = np.concatenate(out); wavfile.write(f"v/p_{k:02d}.wav", SR, v2); d = len(v2) / SR
    W2.append(ws); Q.append([(c, round(ws[i][1], 3)) for i, c in q]); dur = round((d + VOFF + ps) * 30) / 30; D2.append(dur); T.append(T[-1] + dur)
    if q or tp in("duelo","tres","final"): print(k, tp, x, Q[-1], round(d, 1))
json.dump(dict(words=W2, durs=D2, q=Q, t0=T), open("linha.json", "w"), ensure_ascii=False); print("total", T[-1], divmod(T[-1], 60))
