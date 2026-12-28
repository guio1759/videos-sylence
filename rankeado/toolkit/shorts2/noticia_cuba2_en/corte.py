# tira o Brasil: corta a fala no voz.wav e desloca os tempos (deslocamento = nº inteiro de quadros de 24 qps)
import json, shutil, numpy as np
from scipy.io import wavfile
sr, v = wavfile.read("voz.wav"); shutil.copy("voz.wav", "voz_com_brasil.wav"); T = json.load(open("tempo.json")); W = json.load(open("words.json")); json.dump(T, open("tempo_velho.json", "w")); m = T["ini"]["mundo"]; rm = lambda a, b: np.sqrt((v[int(a * sr):int(b * sr)].astype(float) ** 2).mean())
def vale(a, b):  # ponto mais silencioso
    ts = np.arange(a, b, .01); return float(min(ts, key=lambda t: rm(t - .02, t + .02)))
w = {i: x for i, x in enumerate(W["mundo"])}; ru = next(x for x in W["mundo"] if x[0].startswith("Russia")); it = next(x for x in W["mundo"] if x[0] == "it"); too = next(x for x in W["mundo"] if x[0].startswith("too"))
t1 = vale(m + w[2][2], m + w[3][1] + .06) ; t2 = vale(m + ru[1] - .25, m + ru[1] + .03); t3 = vale(m + too[1] - .1, m + too[1] + .1); t4 = vale(m + too[2] - .05, T["ini"]["racha"] - .02); print("cortes", t1, t2, t3, t4, [round(rm(x - .02, x + .02)) for x in (t1, t2, t3, t4)])
gap = .18; d = (t2 - t1) + (t4 - t3); n = int((d - gap) * 24); sil = d - n / 24; f = int(.012 * sr)
def fd(a, i, o): a = a.astype(float).copy(); a[:f] *= np.linspace(0, 1, f) if i else 1; a[-f:] *= np.linspace(1, 0, f) if o else 1; return a
A = np.concatenate([fd(v[:int(t1 * sr)], 0, 1), fd(v[int(t2 * sr):int(t3 * sr)], 1, 1), np.zeros(int(sil * sr)), fd(v[int(t4 * sr):], 1, 0)]); wavfile.write("voz.wav", sr, A.astype(np.int16)); d1 = t2 - t1; N = []
for p, a, b in W["mundo"]:
    if m + b <= t1 + .1: N.append([p, a, b])
    elif t2 - .05 <= m + a < t3 - .02: N.append([p + ("." if p == "it" else ""), round(a - d1, 3), round(b - d1, 3)])
W["mundo"] = N; ks = list(T["ini"]); j = ks.index("mundo")
for k in ks[j + 1:]: T["ini"][k] = round(T["ini"][k] - n / 24, 4)
T["vd"]["mundo"] = N[-1][2]; T["dur"] -= n / 24; json.dump(T, open("tempo.json", "w")); json.dump(W, open("words.json", "w"), ensure_ascii=False); json.dump({"n": n}, open("corte.json", "w")); print(N, n, T)
