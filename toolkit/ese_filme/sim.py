"""MOTOR DE SIMULAÇÃO do quadro "E SE…?" — python3 sim.py [n]
Força de cada clube = gols pró/contra REAIS do Brasileirão 2026 (football-data.org). Quem subiu (sem dados na A) = média dos 5 últimos de 2026.
Clube de fora = Flamengo 2026 + SUPREMACIA (hipótese declarada no vídeo), com desgaste de viagem fora de casa. Gols = Poisson. Saída: sim.json"""
import json, urllib.request, os, sys
import numpy as np
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10000; H = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(2027)
K = open(os.path.expanduser("~/.secrets/football_key")).read().strip()
j = json.load(urllib.request.urlopen(urllib.request.Request("https://api.football-data.org/v4/competitions/BSA/standings?season=2026", headers={"X-Auth-Token": K})))
T = {t["team"]["shortName"]: (t["goalsFor"], t["goalsAgainst"]) for t in j["standings"][0]["table"]}; print(T)
M = {"Flamengo": "FLA", "Palmeiras": "PAL", "Cruzeiro": "CRU", "Fluminense": "FLU", "Bahia": "BAH", "Paranaense": "CAP", "Santos": "SAN", "Bragantino": "RBB", "Vasco da Gama": "VAS", "Mineiro": "CAM", "São Paulo": "SAO", "Corinthians": "COR", "Coritiba": "CFC", "Vitória": "VIT", "Mirassol": "MIR", "Grêmio": "GRE"}
avg = sum(v[0] for v in T.values()) / (20 * 38); f = {}
low = sorted(T.values(), key=lambda v: v[0] - v[1])[:5]; lw = (np.mean([v[0] for v in low]), np.mean([v[1] for v in low]))
for n, c in M.items(): f[c] = (T[n][0] / 38 / avg, T[n][1] / 38 / avg)
for c in ("JUV", "FOR", "NOV"): f[c] = (lw[0] / 38 / avg, lw[1] / 38 / avg)
SUP, VIAGEM = 0.45, 0.88   # hipóteses: +0,45 gol por jogo sobre o Flamengo 2026; fora de casa rende 88%
f["RMA"] = (f["FLA"][0] + SUP / 2 / avg, max(.35, f["FLA"][1] - SUP / 2 / avg))
C = list(f); I = {c: i for i, c in enumerate(C)}; A = np.array([f[c][0] for c in C]); D = np.array([f[c][1] for c in C]); r = I["RMA"]
# tabela REAL da CBF 2027 do Vila Nova-GO (o clube que cede a vaga): adversário, casa?
TAB = [("FLA",1),("FOR",0),("VIT",0),("CAP",1),("JUV",0),("VAS",1),("FLU",0),("PAL",1),("CFC",0),("BAH",1),("COR",0),("CAM",0),("SAO",1),("NOV",0),("GRE",1),("RBB",0),("MIR",1),("SAN",0),("CRU",1),("FLA",0),("FOR",1),("VIT",1),("CAP",0),("JUV",1),("VAS",0),("FLU",1),("PAL",0),("CFC",1),("BAH",0),("COR",1),("CAM",1),("SAO",0),("NOV",1),("GRE",0),("RBB",1),("MIR",0),("SAN",1),("CRU",0)]
assert len(TAB) == 38 and len(set(TAB)) == 38
hs = np.array([[A[h] * D[a] * avg * 1.18 for a in range(20)] for h in range(20)]); as_ = np.array([[A[a] * D[h] * avg * .85 for a in range(20)] for h in range(20)])
as_[:, r] *= VIAGEM; hs[:, r] /= VIAGEM
gh = rng.poisson(hs[None], (N, 20, 20)); ga = rng.poisson(as_[None], (N, 20, 20)); e = np.eye(20, dtype=bool); gh[:, e] = 0; ga[:, e] = 0
hw, dr = (gh > ga), (gh == ga) & ~e; P = 3 * hw.sum(2) + dr.sum(2) + 3 * (ga > gh).sum(1) + dr.sum(1); GD = (gh - ga).sum(2) + (ga - gh).sum(1); V = hw.sum(2) + (ga > gh).sum(1)
key = P * 1e6 + V * 1e4 + GD + rng.random(P.shape) * .1; pos = (-key).argsort(1).argsort(1) + 1; pr = pos[:, r]
print("RMA campeão %.1f%% | G4 %.1f%% | fora do G4 %.1f%% | Z4 %d | pts méd %.1f min %d max %d" % ((pr == 1).mean() * 100, (pr <= 4).mean() * 100, (pr > 4).mean() * 100, (pr >= 17).sum(), P[:, r].mean(), P[:, r].min(), P[:, r].max()))
print("pior posição", pr.max(), "invictos", int(((pr > 0) & ((gh[:, r] < ga[:, r]).sum(1) + (ga[:, :, r] < gh[:, :, r]).sum(1) == 0)).sum()))
for c in sorted(C, key=lambda c: -(pos[:, I[c]] == 1).mean())[:6]: print(c, round((pos[:, I[c]] == 1).mean() * 100, 1), round(P[:, I[c]].mean(), 1))
def camp(s):
    o = []
    for c, h in TAB: k = I[c]; o.append([c, h, int(gh[s, r, k] if h else ga[s, k, r]), int(ga[s, r, k] if h else gh[s, k, r])])
    return o
json.dump({"n": N, "pos": pr.tolist(), "pts": P[:, r].tolist(), "campeao": [C[i] for i in pos.argmin(1)]}, open(H + "/sim.json", "w"))
np.savez_compressed("/home/claude/ese/sim.npz", gh=gh.astype(np.int8), ga=ga.astype(np.int8), P=P, pos=pos)
json.dump(C, open("/home/claude/ese/clubes.json", "w"))
s = int(P[:, r].argmin()); print("pior temporada", s, pr[s], P[s, r], camp(s)[:12])
