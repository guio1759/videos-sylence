"""monta cada boneco a partir de juntas.json (detectadas) — 1 = braço/perna do lado esquerdo da tela (perfil: o de perto)"""
from rig import *
import json, functools
Z = json.load(open(R2 + "juntas.json"))
def mid(a, b, t=.5): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
def base(n, topY, sh=(46, 56, 40, 60), lg=(88, 78, 58, 62), tr=(112, 122, 62, 118), lado=False, near=(14, 16, 20), far=(13, 15, 17), pe=8, neck=.0, ob=.22):
    z = [tuple(p[:2]) for p in Z[n]]; L = (6, 8, 10, 124) if z[6][0] < z[5][0] else (5, 7, 9, 103); R = (5, 7, 9, 103) if z[6][0] < z[5][0] else (6, 8, 10, 124); o1, c1, p1, m1 = (z[i] for i in L); o2, c2, p2, m2 = (z[i] for i in R); ms = mid(o1, o2); J = {}
    if lado: hl, hr = (12, 11)
    else: hl, hr = (12, 11) if z[12][0] < z[11][0] else (11, 12)
    q1, q2 = z[hl], z[hr]; mh = mid(q1, q2); J.update(o1=mid(o1, c1, .10) if not lado else (o1[0] + 8, o1[1] + 6), c1=c1, p1=p1, m1=m1, o2=mid(o2, c2, .10), c2=c2, p2=p2, m2=m2, quadril=(mh[0], mh[1] - 14), peito=(mid(ms, mh, .06)))
    hd = mid(z[3], z[4]); J["nuca"] = (ms[0] * .6 + hd[0] * .4, ms[1] - 68 + neck); J["topo"] = (hd[0] if not lado else hd[0] + 10, topY)
    if lado: kn, kf = near, far; J.update(q1=mid(q1, q2, .75), j1=z[kn[0]], t1=(z[kn[1]][0], z[kn[1]][1] - 34), d1=z[kn[2]], q2=mid(q1, q2, .2), j2=z[kf[0]], t2=(z[kf[1]][0] + 8, z[kf[1]][1] - 34), d2=z[kf[2]])
    else:
        a, b_ = ((14, 16), (13, 15)) if z[14][0] < z[13][0] else ((13, 15), (14, 16)); T = [((z[i][0] + (0), z[i][1])) for i in (17, 18, 20, 21)]; xl = min(T, key=lambda p: p[0]); xr = max(T, key=lambda p: p[0]); J.update(q1=q1, j1=z[a[0]], t1=(z[a[1]][0], z[a[1]][1] - 40), d1=(mid(z[a[1]], xl, .6)[0], xl[1] - 6), q2=q2, j2=z[b_[0]], t2=(z[b_[1]][0], z[b_[1]][1] - 40), d2=(mid(z[b_[1]], xr, .6)[0], xr[1] - 6))
    limbs = {"braco2": (("o2", "c2", "p2", "m2"), sh), "perna2": (("q2", "j2", "t2", "d2"), lg), "perna1": (("q1", "j1", "t1", "d1"), lg), "corpo": (("quadril", "peito", "nuca", "topo"), tr), "braco1": (("o1", "c1", "p1", "m1"), sh)}
    s = Sheet(n, J, limbs, ["braco2", "perna2", "perna1", "corpo", "braco1"] if lado else ["perna1", "perna2", "corpo", "braco1", "braco2"]); a = s.a; ys = np.where(a.max(1) > .5)[0]; s.solaY = ys[-1] / 2; s.torn = 96 if lado else 0; s.pe = pe; return s
SL = (52, 56, 40, 62); TL = (104, 98, 58, 112)
@functools.lru_cache(None)
def E_(n):
    if n == "cap": return Lado(base("cl_a", 60, SL, (80, 76, 60, 56), TL, True))
    if n == "sol": return Lado(base("sol_lado", 78, SL, (80, 76, 60, 56), TL, True))
    if n == "dra": return Lado(base("dra_lado", 82, (50, 52, 38, 62), (84, 74, 52, 50), (150, 104, 56, 112), True, near=(13, 15, 17), far=(14, 16, 20)))
    f = {"cap_f": ("cap_34", 48), "cap_c": ("cap_costas", 46), "sol_f": ("sol_34", 50), "sol_c": ("sol_costas", 50), "dra_f": ("dra_34", 60), "cor_f": ("cor_34", 44), "vel_f": ("velho_34", 50)}[n]
    kw = {}
    if n == "dra_f": kw = dict(tr=(150, 116, 56, 112), sh=(42, 54, 38, 60))
    if n == "vel_f": kw = dict(tr=(128, 120, 62, 150))
    return Frente(base(f[0], f[1], **kw))
