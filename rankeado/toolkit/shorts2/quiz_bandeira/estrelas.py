# descobre qual estrela da bandeira é qual (posições do SVG oficial x RA/Dec reais) e grava dados.json: estrelas + estados
import re, json, itertools, numpy as np
from shapely.geometry import shape; from shapely.ops import unary_union
svg = open("/home/claude/q30/9757.svg").read(); mag = {"o": 1, "p": 2, "r": 3, "q": 4, "s": 5}; P = []
for m in re.finditer(r'<use ([^>]*)href="#([oprqs])"', svg):
    g = lambda k: float((re.search(rf'\b{k}="(-?[\d.]+)"', m[1]) or [0, 0])[1]); P.append((g("x") / 210, g("y") / 210, mag[m[2]]))
print(len(P))
S = {"AM": (7.655, 5.2, 1), "MS": (9.46, -8.66, 2), "AC": (11.55, -31.86, 3), "MT": (6.752, -16.7, 1), "AP": (6.378, -17.96, 2), "RO": (7.063, -15.63, 4), "RR": (7.14, -26.39, 2), "TO": (6.977, -28.97, 3), "GO": (6.4, -52.7, 1),
 "BA": (12.52, -57.1, 2), "MG": (12.25, -58.75, 3), "ES": (12.356, -60.4, 4), "SP": (12.443, -63.1, 1), "RJ": (12.795, -59.69, 2), "PI": (16.49, -26.43, 1), "MA": (16.09, -19.8, 3), "CE": (16.836, -34.29, 2), "RN": (17.56, -37.1, 2), "PB": (17.708, -39.03, 3),
 "PE": (16.864, -38.05, 3), "AL": (17.622, -43.0, 2), "SE": (17.793, -40.13, 3), "PA": (13.42, -11.16, 1), "SC": (15.919, -63.43, 3), "RS": (16.811, -69.03, 2), "PR": (15.315, -68.68, 3), "DF": (21.146, -88.96, 5)}
from scipy.optimize import linear_sum_assignment, least_squares
def V(ra, de, L): h = np.radians(ra * 15 - L); d = np.radians(de); return h, d
K = list(S); R = np.array([S[k][:2] for k in K]); M = np.array([S[k][2] for k in K]); Q = np.array(P)
# projeção azimutal em volta do polo sul: raio = f(90+dec), ângulo = RA; ajusta rotação/escala/achatamento por afim
co = np.radians(90 + R[:, 1]); th = np.radians(R[:, 0] * 15); best = None
for a0 in np.arange(0, 360, 5):
  for sg in (1, -1):
    X = np.stack([np.tan(co / 2) * np.cos(sg * th + np.radians(a0)), np.tan(co / 2) * np.sin(sg * th + np.radians(a0))], 1); Y = X * 2.2 + [0, 2.74]
    for _ in range(40):
        C = np.linalg.norm(Y[:, None] - Q[None, :, :2], axis=2) + 1.5 * np.abs(M[:, None] - Q[None, :, 2]); i, j = linear_sum_assignment(C)
        A = np.c_[X, X[:, 0] ** 2, X[:, 1] ** 2, X[:, 0] * X[:, 1], np.ones(27)]; B = np.linalg.lstsq(A, Q[j, :2], rcond=None)[0]; Y = A @ B
    e = C[i, j].sum()
    if best is None or e < best[0]: best = (e, j.copy(), np.linalg.norm(Y - Q[j, :2], axis=1).max())
print("erro", best[0], best[2]); st = {K[i]: P[best[1][i]] for i in range(27)}
for k, v in st.items(): print(k, [round(z * 210) for z in v[:2]], v[2], S[k][2])
G = json.load(open("../quiz_estados/br.geojson")); est = {}
for f in G["features"]:
    g = shape(f["geometry"]); sg = f["properties"]["sigla"]; g = g.buffer(0); g = max(g.geoms, key=lambda z: z.area) if g.geom_type == "MultiPolygon" else g
    s = g.simplify(.12 if sg != "DF" else .03); c = g.representative_point() if sg in ("GO",) else g.centroid; est[sg] = {"p": [[round(x, 3), round(-y, 3)] for x, y in s.exterior.coords], "c": [round(c.x, 3), round(-c.y, 3)], "r": f["properties"]["regiao_id"]}
json.dump({"estrelas": st, "estados": est}, open("dados.json", "w"))
