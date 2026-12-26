# linha do tempo: cada fala vira um plano; a câmera só sobe (empurrão vertical), nunca corta
import json, math
from roteiro import S
VZ = json.load(open("voz.json")); PL = []; t = 0.0; k = 0; FPS = 30
for est, val, falas in S:
    for j, (fala, cena, o) in enumerate(falas):
        h, d = VZ[k]; pre = .42 if j == 0 and k else .16; dur = round((pre + d + .12 + o.get("gap", 0)) * FPS) / FPS
        PL.append(dict(i=k, est=est, j=j, cena=cena, o=o, t0=t, d=dur, voz=t + pre, h=h, vd=d, val=o.get("v", None if j else val) or (PL[-1]["val"] if PL else val), novo=j == 0, fala=fala)); t = round((t + dur) * FPS) / FPS; k += 1
TOTAL = t
HUD0 = next(p["t0"] for p in PL if p["est"] == "pao"); HOLO = next(p["t0"] for p in PL if p["cena"] == "d:holo"); BIL = next(p["t0"] for p in PL if p["cena"] == "d:bilhete2") + 1.0
# contador: chega no valor no começo do plano e segue rastejando pra cima até o próximo
K = [(0., 0.)]
for a, p in enumerate(PL):
    lv = math.log10(p["val"])
    if lv > K[-1][1] + 1e-9 or p["est"] == "cta" and K[-1][1] != lv:
        ini = p["t0"] - .25; K.append((ini, K[-1][1] + (min(.012, (lv - K[-1][1]) * .06) if K[-1][1] > 2 else 0))); K.append((p["voz"] + .75, lv)); K.append((p["voz"] + 2.2, lv))
K.append((TOTAL + 1, K[-1][1]))
def valor(t):
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b:
            f = max(0, min(1, (t - a) / max(1e-6, b - a))); f = f * f * (3 - 2 * f); return 10 ** (x + (y - x) * f)
    return 10 ** K[-1][1]
if __name__ == "__main__":
    print(round(TOTAL, 1), len(PL)); [print(f"{int(p['t0'])//60}:{int(p['t0'])%60:02d}", p["est"], valor(p["voz"] + 1)) for p in PL if p["novo"]]
