"""monta cada boneco a partir de juntas.json (detectadas) — 1 = braço/perna do lado esquerdo da tela (perfil: o de perto)"""
from rig import *
import json, functools
Z = json.load(open(R2 + "juntas.json"))
ZR = json.load(open(R2 + "juntas_r.json"))
def D_(f, lado, manga=False, espelha=False):
    """antebraço doador: lado "e" = o da esquerda da imagem"""
    z = [tuple(p[:2]) for p in ZR[f]]; i = ((6, 8, 10, 124) if (z[6][0] < z[5][0]) == (lado == "e") else (5, 7, 9, 103)); return dict(ficha=f, J=dict(o=z[i[0]], c=z[i[1]], p=z[i[2]], m=z[i[3]]), manga=manga, espelha=espelha)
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
    if n == 'dra_34': J['quadril'] = mid(mh, mid(J['j1'], J['j2']), .42); J['q1'] = mid(J['q1'], J['j1'], .52); J['q2'] = mid(J['q2'], J['j2'], .52)
    if n == 'mul_34':   # saia comprida: as pernas só começam na barra
        k = mid(J['j1'], J['j2']); J['quadril'] = (mh[0], k[1] - 60)
        for i in '12': a_ = J['t' + i]; q0 = J['j' + i]; J['q' + i] = (q0[0] + (a_[0] - q0[0]) * .3, q0[1] + (a_[1] - q0[1]) * .3); J['j' + i] = (q0[0] + (a_[0] - q0[0]) * .72, q0[1] + (a_[1] - q0[1]) * .72)
    limbs = {"braco2": (("o2", "c2", "p2", "m2"), sh), "perna2": (("q2", "j2", "t2", "d2"), lg), "perna1": (("q1", "j1", "t1", "d1"), lg), "corpo": (("quadril", "peito", "nuca", "topo"), tr), "braco1": (("o1", "c1", "p1", "m1"), sh)}
    s = Sheet(n, J, limbs, ["braco2", "perna2", "perna1", "corpo", "braco1"] if lado else ["perna1", "perna2", "corpo", "braco1", "braco2"], lado=lado); a = s.a; ys = np.where(a.max(1) > .5)[0]; s.solaY = ys[-1] / 2; s.torn = 96 if lado else 0; s.pe = pe; return s
SL = (52, 56, 40, 62); TL = (104, 98, 58, 112)
def com(s, d1, d2, larg=33): braco2pecas(s, "1", d1, larg); braco2pecas(s, "2", d2, larg); [s.tex.pop(k, None) for k in ("braco1", "braco2")]; s.im = None; return s
@functools.lru_cache(None)
def E_(n):
    LD = (D_("r_cor_34", "d"), D_("r_cor_34", "d")); FR = (D_("r_cor_34", "e"), D_("r_cor_34", "d"))
    if n == "cap": return Lado(com(base("cl_a", 60, SL, (80, 76, 60, 56), TL, True), *LD))
    if n == "sol": return Lado(com(base("sol_lado", 78, SL, (80, 76, 60, 56), TL, True), *LD))
    if n == "hom": return Lado(com(base("hom_lado", 84, SL, (80, 76, 60, 56), TL, True), *LD))
    if n == "hom_f": return Frente(com(base("hom_34", 88), *FR))
    if n == "hom_c": return Frente(com(base("hom_costas", 84), *FR))
    if n == "mul_f": return Frente(base("mul_34", 82, sh=(44, 40, 34, 58), tr=(215, 130, 56, 108), lg=(60, 50, 44, 66)))
    f = {"cap_f": ("cap_34", 48), "cap_c": ("cap_costas", 46), "sol_f": ("sol_34", 50), "sol_c": ("sol_costas", 50), "dra_f": ("dra_34", 60), "cor_f": ("cor_34", 44), "vel_f": ("velho_34", 50)}[n]
    if n == "dra_f": return Frente(com(base(*f, tr=(165, 116, 56, 112), sh=(42, 54, 38, 60), lg=(62, 70, 58, 62)), D_("r_dra_34", "d", True, True), D_("r_dra_34", "d", True), 31))
    if n == "vel_f": return Frente(com(base(*f, tr=(128, 120, 62, 150)), *FR))
    return Frente(com(base(*f), *FR))
