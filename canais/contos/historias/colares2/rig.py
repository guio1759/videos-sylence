"""ESQUELETO: boneco pintado (ficha do FLUX) com ossos. Cada membro é uma camada; a dobra é suave (skinning inverso: cada ponto da tela pergunta a que osso pertence)."""
import numpy as np, cv2, math, os
R2 = "/home/claude/c2/"
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def seg_d(X, Y, a, b):
    vx, vy = b[0] - a[0], b[1] - a[1]; L = vx * vx + vy * vy + 1e-6; t = np.clip(((X - a[0]) * vx + (Y - a[1]) * vy) / L, 0, 1); return np.hypot(X - a[0] - t * vx, Y - a[1] - t * vy)
def capsule(X, Y, a, b, ra, rb):
    vx, vy = b[0] - a[0], b[1] - a[1]; L = vx * vx + vy * vy + 1e-6; t = np.clip(((X - a[0]) * vx + (Y - a[1]) * vy) / L, 0, 1); return np.hypot(X - a[0] - t * vx, Y - a[1] - t * vy) - (ra + (rb - ra) * t)
def cut(im, furos=True):
    """tira o fundo cinza liso (e a sombra) a partir das bordas"""
    h, w = im.shape[:2]; f = cv2.GaussianBlur(im, (0, 0), 1).astype(np.int16); sat = f.max(2) - f.min(2); v = f.mean(2); v0 = float(np.median(np.concatenate([v[0], v[:, 0], v[:, -1]]))); bg = ((sat < 16) & (np.abs(v - v0) < 16)).astype(np.uint8); n, lab = cv2.connectedComponents(bg); ids = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); m = np.isin(lab, ids[ids > 0]) & (bg > 0)
    st = cv2.connectedComponentsWithStats(((bg > 0) & ~m).astype(np.uint8))   # buracos de fundo cercados (entre braço e corpo)
    for i in range(1, st[0]):
        if furos and st[2][i, 4] > 900: m |= st[1] == i
    a = 1 - m.astype(np.float32); a = cv2.erode(a, np.ones((3, 3))); return cv2.GaussianBlur(a, (0, 0), .9)
class Sheet:
    """J = juntas em px da ficha original; LIMB = camada -> (lista de juntas em cadeia, raios); ordem de trás pra frente"""
    def __init__(s, name, J, limbs, order, bend=.16, lado=False):
        s.lado = lado
        p = R2 + f"rig/{name}.npz"; s.J = {k: (v[0] * 2.0, v[1] * 2.0) for k, v in J.items()}; s.limbs = limbs; s.order = order; s.bend = bend
        if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(R2 + f"ref/{name}.png"):
            import prep_up as PU; im = PU.up(cv2.imread(R2 + f"ref/{name}.png")[:, :, ::-1]); np.savez(p, im=im, a=(cut(im, name != 'mulher_dorme') * 255).astype(np.uint8))
        z = np.load(p); s.im = z["im"]; s.a = z["a"].astype(np.float32) / 255; h, w = s.a.shape; Y, X = np.mgrid[:h, :w].astype(np.float32); s.tex = {}; D = {}
        for k, (ch, rr) in limbs.items():
            if k == "corpo": continue
            D[k] = np.min([capsule(X, Y, s.J[a], s.J[b], ra * 2, rb * 2) for a, b, ra, rb in zip(ch, ch[1:], rr, rr[1:])], 0)
        ch, rr = limbs["corpo"]; D["corpo"] = np.min([capsule(X, Y, s.J[a], s.J[b], ra * 2, rb * 2) for a, b, ra, rb in zip(ch, ch[1:], rr, rr[1:])], 0); ks = list(D); lab = np.argmin(np.stack([D[k] for k in ks]), 0)
        for k in ks:
            if k == "corpo": continue
            m = (lab == ks.index(k)).astype(np.float32); c0 = s.J[limbs[k][0][0]]; r0 = limbs[k][1][0] * 2; m = np.maximum(m, (np.hypot(X - c0[0], Y - c0[1]) < r0).astype(np.float32) * (D[k] < 0)); n, l2, st, _ = cv2.connectedComponentsWithStats((m * s.a > .4).astype(np.uint8))
            if n > 2: m *= (l2 == 1 + int(np.argmax(st[1:, 4]))) | (l2 == 0)
            s.tex[k] = np.dstack([s.im, s.a * cv2.GaussianBlur(m, (0, 0), 1.0) * 255]).astype(np.uint8)
        bm = (lab == ks.index("corpo")).astype(np.float32)
        for k in ks:
            if k == "corpo" or (s.lado and k == "braco2"): continue
            c0 = s.J[limbs[k][0][0]]; bm = np.maximum(bm, (np.hypot(X - c0[0], Y - c0[1]) < limbs[k][1][0] * 2 * (1.40 if k[0] == 'b' else 1.12)) * 1.0) if False else np.maximum(bm, (np.hypot(X - c0[0], Y - c0[1]) < limbs[k][1][0] * 2 * (1.40 if k[0] == 'b' and not s.lado else 1.12)).astype(np.float32))
        n, l2, st, _ = cv2.connectedComponentsWithStats((bm * s.a > .4).astype(np.uint8)); bm *= (l2 == 1 + int(np.argmax(st[1:, 4]))) | (l2 == 0); s.body_fill(s.a * bm, D, X, Y)
    def body_fill(s, body, D, X, Y):
        """refaz o pedaço do corpo que ficava atrás do braço da frente e do quadril"""
        im = s.im.copy(); ch, rr = s.limbs["corpo"]; T = D["corpo"] < 0; tgt = np.maximum(body, (T & (s.a > .5)).astype(np.float32)); need = ((tgt > .3) & (body < .95)).astype(np.uint8)
        sm = cv2.resize(im, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); nm = cv2.dilate(cv2.resize(need, (sm.shape[1], sm.shape[0]), interpolation=cv2.INTER_NEAREST), np.ones((5, 5))); keep = cv2.resize(((body > .9)).astype(np.uint8), (sm.shape[1], sm.shape[0]), interpolation=cv2.INTER_NEAREST); nm[(keep == 0)] = 1
        fil = cv2.resize(cv2.inpaint(sm, nm, 5, cv2.INPAINT_TELEA), (im.shape[1], im.shape[0]), interpolation=cv2.INTER_CUBIC); w = cv2.GaussianBlur(need.astype(np.float32), (0, 0), 2)[..., None]; im = (im * (1 - w) + fil * w).astype(np.uint8); 
        if s.lado:
            pt = s.J["peito"]; z = (np.hypot(X - pt[0], Y - pt[1] - 90) < 110) & (body > .95); col = np.median(s.im[z], 0); q = ((D["braco2"] < 6) & (need > 0)) | ((D["braco2"] < 14) & (im.max(2) < 95) & (tgt > .3) & (D["braco2"] < D["braco1"])); w = cv2.GaussianBlur(q.astype(np.float32), (0, 0), 2.5)[..., None]; im = (im * (1 - w) + col * .93 * w).astype(np.uint8)
        if s.lado:   # contorno do peito onde o braço de trás foi tirado
            m = (tgt > .5).astype(np.uint8); bd = (m > 0) & (cv2.erode(m, np.ones((9, 9), np.uint8)) == 0) & (cv2.erode((s.a > .5).astype(np.uint8), np.ones((13, 13), np.uint8)) > 0) & (D["braco2"] < 40) & (D["braco2"] < D.get("braco1", D["braco2"] + 1)); w = cv2.GaussianBlur(bd.astype(np.float32), (0, 0), 1.0)[..., None].clip(0, 1); im = (im * (1 - w) + np.array((28, 26, 20)) * w).astype(np.uint8)
        s.tex["corpo"] = np.dstack([im, tgt * 255]).astype(np.uint8)
    def mip(s, k, lv):
        if not hasattr(s, "_m"): s._m = {}
        if (k, lv) not in s._m:
            t = s.tex[k].astype(np.float32); t[..., :3] *= t[..., 3:] / 255 * 0 + 1
            for _ in range(lv): t = cv2.resize(t, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
            s._m[(k, lv)] = t.astype(np.uint8)
        return s._m[(k, lv)]
    def pose(s, P):
        """P: dict junta->posição posada"""
        s.P = P
    def maps(s, k, X, Y):
        """X,Y = pontos no espaço posado -> pontos na ficha"""
        ch, rr = s.limbs[k]; bs = list(zip(ch, ch[1:])); ds = []; sx = []; sy = []; al_ = getattr(s, "alias", {}).get(k)
        for a, b in bs:
            dj = getattr(s, "don", {}).get(k); A, B = (dj[a[0]], dj[b[0]]) if dj else (s.J[a[0] + al_], s.J[b[0] + al_]) if al_ else (s.J[a], s.J[b]); a2, b2 = s.P[a], s.P[b]; ds.append(seg_d(X, Y, a2, b2)); r0 = math.atan2(B[1] - A[1], B[0] - A[0]); r1 = math.atan2(b2[1] - a2[1], b2[0] - a2[0]); th = r0 - r1; c, n = math.cos(th), math.sin(th); L0 = math.hypot(B[0] - A[0], B[1] - A[1]); L1 = max(1, math.hypot(b2[0] - a2[0], b2[1] - a2[1])); q = L0 / L1; dx, dy = X - a2[0], Y - a2[1]; u, v = c * dx - n * dy, n * dx + c * dy
            if abs(q - 1) > .01: e = (math.cos(r0), math.sin(r0)); al = u * e[0] + v * e[1]; u += (q - 1) * al * e[0]; v += (q - 1) * al * e[1]
            sx.append(A[0] + u); sy.append(A[1] + v)
        if len(bs) == 1: return sx[0], sy[0]
        r = max(rr) * 2 * s.bend; D = np.stack(ds); w = np.exp(-(D - D.min(0)) / r); w /= w.sum(0); return (w * np.stack(sx)).sum(0), (w * np.stack(sy)).sum(0)
def ik(h, t, l1, l2, side=1):
    """joelho/cotovelo: devolve a junta do meio e o alvo alcançável"""
    dx, dy = t[0] - h[0], t[1] - h[1]; d = math.hypot(dx, dy); m = (l1 + l2) * .999
    if d > m: dx, dy = dx * m / d, dy * m / d; d = m
    d = max(d, abs(l1 - l2) + 1); a = math.acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))); b = math.atan2(dy, dx) - side * a; return (h[0] + l1 * math.cos(b), h[1] + l1 * math.sin(b)), (h[0] + dx, h[1] + dy)
def dist(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
def off(p, ang, l): return (p[0] + l * math.cos(ang), p[1] + l * math.sin(ang))

ANT = {}
def antebraco(ficha, J, manga=False, espelha=False, larg=33):
    """peça ANTEBRAÇO+MÃO tirada de uma ficha (doadora). Tem uma ponta arredondada que gira DENTRO da manga: o cotovelo dobra sem derreter"""
    key = (ficha, tuple(J["c"]), manga, espelha)
    if key in ANT: return ANT[key]
    p = R2 + f"rig/{ficha}.npz"
    if not os.path.exists(p):
        import prep_up as PU; im = PU.up(cv2.imread(R2 + f"ref/{ficha}.png")[:, :, ::-1]); np.savez(p, im=im, a=(cut(im) * 255).astype(np.uint8))
    z = np.load(p); im = z["im"].copy(); al = z["a"].astype(np.float32) / 255; j = {k: (v[0] * 2.0, v[1] * 2.0) for k, v in J.items()}
    if espelha: w = im.shape[1]; im = im[:, ::-1].copy(); al = al[:, ::-1].copy(); j = {k: (w - 1 - v[0], v[1]) for k, v in j.items()}
    h, w = al.shape; Y, X = np.mgrid[:h, :w].astype(np.float32); c, pu, m, o = j["c"], j["p"], j["m"], j["o"]; L = dist(c, pu); ux, uy = (pu[0] - c[0]) / L, (pu[1] - c[1]) / L; t = (X - c[0]) * ux + (Y - c[1]) * uy; e = off(m, math.atan2(m[1] - pu[1], m[0] - pu[0]), 40); reg = np.minimum(capsule(X, Y, c, pu, 105, 84), capsule(X, Y, pu, e, 100, 130)) < 0
    piv = (c[0] + (o[0] - c[0]) * .07, c[1] + (o[1] - c[1]) * .07)   # o cotovelo fica um pouco pra dentro da manga
    f = im.astype(np.int16); pele = (f[..., 0] - f[..., 2] > 28) & (f[..., 0] > f[..., 1] + 8) & (f.max(2) > 95) & (f[..., 0] > 150)
    if not manga:
        k = (pele & reg & (al > .5) & (t > -70)).astype(np.uint8); k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(k); k = lb == 1 + int(np.argmax(st[1:, 4])); q = (cv2.dilate(k.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0) | (t > 85); ma = (q & reg).astype(np.float32); cor = np.median(im[k & (t > 10) & (t < 160)], 0)
    else: ma = (reg & (t > 0)).astype(np.float32); cor = np.array((232, 233, 240.))
    ma = cv2.GaussianBlur(ma, (0, 0), 1.0) * al; r = larg * 2; q2 = off(c, math.atan2(uy, ux), 40 if not manga else 26); d = capsule(X, Y, piv, q2, r, r * .98); base = np.clip(.5 - d / 2, 0, 1); lin = np.clip((d + 7) / 2, 0, 1)[..., None]; bc = cor * (1 - lin) + np.array((28, 24, 22.)) * lin; A = ma + base * (1 - ma); C = (im * ma[..., None] + bc * (base * (1 - ma))[..., None]) / np.maximum(A, 1e-3)[..., None]
    tex = np.dstack([np.clip(C, 0, 255), A * 255]).astype(np.uint8); ANT[key] = (tex, {"c": piv, "p": pu, "m": m}); return ANT[key]
def braco2pecas(sh, n, doador, larg=33):
    """troca o braço n da ficha por MANGA (com a cor/roupa do próprio boneco) + ANTEBRAÇO doador"""
    J = sh.J; o, c, p, m = (J[k + n] for k in "ocpm"); T = sh.tex["braco" + n]; h, w = T.shape[:2]; Y, X = np.mgrid[:h, :w].astype(np.float32); L = dist(c, p); t = ((X - c[0]) * (p[0] - c[0]) + (Y - c[1]) * (p[1] - c[1])) / L; manga = doador.get("manga", False); f = T[..., :3].astype(np.int16); a = T[..., 3].astype(np.float32) / 255
    if manga: k = (t < 0) | (np.hypot(X - c[0], Y - c[1]) < larg * 2 * .98)
    else:
        pele = (f[..., 0] - f[..., 2] > 50) & (f[..., 0] > f[..., 1] + 22) & (f[..., 0] > 170); pele = cv2.dilate(cv2.morphologyEx(pele.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), np.ones((3, 3), np.uint8)) > 0; k = (~pele) & (t < 95); k = cv2.morphologyEx(k.astype(np.uint8) * (a > .4), cv2.MORPH_OPEN, np.ones((19, 19), np.uint8)); n_, lb, st, _ = cv2.connectedComponentsWithStats(k); k = lb == 1 + int(np.argmax(st[1:, 4])); k = (cv2.dilate(k.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0) & ~pele & (t < 95)
    T = T.copy(); T[..., 3] = (a * cv2.GaussianBlur(k.astype(np.float32), (0, 0), 1.0) * 255).astype(np.uint8); sh.tex["manga" + n] = T; r0 = sh.limbs["braco" + n][1]; sh.limbs["manga" + n] = (("o" + n, "c" + n), (r0[0], 78)); tex, dj = antebraco(**{k_: v for k_, v in doador.items()}, larg=larg); q = L / dist(dj["c"], dj["p"]) * doador.get("k", 1.0) if False else None
    sh.tex["ante" + n] = tex; sh.limbs["ante" + n] = (("c" + n, "p" + n, "m" + n), (46, 44, 66)); sh.don = getattr(sh, "don", {}); sh.don["ante" + n] = dj
    # comprimentos do antebraço/mão seguem o doador (sem esticar)
    s_ = {}; s_["cp"] = dist(dj["c"], dj["p"]); s_["pm"] = dist(dj["p"], dj["m"]); sh.dl = getattr(sh, "dl", {}); sh.dl[n] = s_; piv = (c[0] + (o[0] - c[0]) * .07, c[1] + (o[1] - c[1]) * .07); J["c" + n] = piv
    sh.order = [x for y in sh.order for x in (("ante" + n, "manga" + n) if y == "braco" + n else (y,))]
def lim(A, lo, hi, el=(0, 118)):
    o, c, m = A[:3]; o2 = max(lo, min(hi, o)); return (o2, max(el[0], min(el[1], c + (o - o2))), max(-14, min(14, m)))
class Lado:
    """ficha de perfil: anda com o pé travado no chão, para, aponta, protege o rosto, recua"""
    ST = .58
    def __init__(s, sh):
        s.sh = sh; J = sh.J; s.L = {}; t = sh.tex["perna1"].copy(); t[..., :3] = (t[..., :3] * .74).astype(np.uint8); sh.tex["perna2"] = t; sh.alias = {"perna2": "1"}
        for n in "12": s.L[n] = (dist(J["q1"], J["j1"]), dist(J["j1"], J["t1"]), dist(J["t1"], J["d1"]), (dist(J["o" + n], J["c" + n]), dist(J["c" + n], J["p" + n]), dist(J["p" + n], J["m" + n])))
        for n in "12":
            if n in getattr(sh, "dl", {}): q = s.L[n]; s.L[n] = (*q[:3], (dist(J["o" + n], J["c" + n]), sh.dl[n]["cp"], sh.dl[n]["pm"]))
        s.leg = (s.L["1"][0] + s.L["1"][1] + s.L["2"][0] + s.L["2"][1]) / 2; s.torn = sh.torn * 2; s.f = math.atan2(sh.solaY * 2 - J["t1"][1], J["d1"][0] - J["t1"][0]) * .0 + math.radians(sh.pe); sh.H = s.leg + s.torn + J["q1"][1] - J["topo"][1]
    def pose(s, ph=0.0, amt=1.0, lean=2.5, arm=None, arm2=None, head=0.0, breath=0.0, crouch=0.0, stride=None):
        """ph = fase (1 = dois passos); amt 0 parado..1 andando. arm = (ombro, cotovelo, mão, peso): 0 = pra baixo, + = pra frente. chão em y=0"""
        J = s.sh.J; P = {}; ST = stride or s.ST; S = ST * s.leg; SF = .60; gy = -s.torn; HH = s.leg * (.995 - .028 * amt * (ST / .58) ** 2 - crouch); hy = gy - HH - math.cos(ph * 4 * math.pi) * -.012 * s.leg * amt
        for n, o in (("1", 0.0), ("2", .5)):
            l1, l2, pl, _ = s.L[n]; u = (ph + o) % 1.0
            if u < SF: v = u / SF; fx = S / 2 - S * v; lift = 0; rf = -(1 - v / .15) * 16 if v < .15 else 0 if v < .6 else ((v - .6) / .4) ** 1.3 * 38
            else: v = (u - SF) / (1 - SF); e = v * v * (3 - 2 * v); fx = -S / 2 + S * e; lift = math.sin(v * math.pi) * .07 * s.leg; rf = 38 * (1 - v) ** 1.2 - 16 * v ** 2
            fx *= amt; lift *= amt; rf *= amt; fx += (.05 if n == "1" else -.10) * s.leg * (1 - amt); r = math.radians(rf); hq = ((J["q" + n][0] - J["q1"][0]) * .5, hy); tx_ = fx + (pl * .75 * (1 - math.cos(r)) if rf > 0 else 0); ty_ = gy - lift - (pl * .75 * math.sin(r) if rf > 0 else 0)
            j, t = ik(hq, (tx_, ty_), l1, l2, 1); P["q" + n], P["j" + n], P["t" + n] = hq, j, t; P["d" + n] = off(t, s.f + r, pl)
        le = math.radians(lean); cx = (P["q1"][0] + P["q2"][0]) / 2 + (J["quadril"][0] - (J["q1"][0] + J["q2"][0]) / 2); q = (cx, hy + J["quadril"][1] - (J["q1"][1] + J["q2"][1]) / 2); P["quadril"] = q; base = J["quadril"]
        def tr(p, b0, b1, th): dx, dy = p[0] - b0[0], p[1] - b0[1]; return (b1[0] + dx * math.cos(th) - dy * math.sin(th), b1[1] + dx * math.sin(th) + dy * math.cos(th))
        for k in ("peito", "nuca", "o1", "o2"): p = tr(J[k], base, q, le); P[k] = (p[0], p[1] - breath)
        P["topo"] = tr(J["topo"], J["nuca"], P["nuca"], le * .3 + math.radians(head)); c = math.cos(ph * 2 * math.pi)
        for n, sg, ov in (("1", -1, arm), ("2", 1, arm2)):
            sw = sg * c; A = (1 + 20 * sw * amt, 10 + (8 + 10 * max(0, sw)) * amt, 6)
            if ov: A = tuple(x + (y - x) * ov[3] for x, y in zip(A, ov[:3]))
            A = lim(A, -38, 98); b = s.L[n][3]; a1 = math.radians(90 - A[0]) + le * .5; a2 = a1 - math.radians(A[1]); a3 = a2 - math.radians(A[2]); P["c" + n] = off(P["o" + n], a1, b[0]); P["p" + n] = off(P["c" + n], a2, b[1]); P["m" + n] = off(P["p" + n], a3, b[2])
        return P
    def passo(s, ST=None): return (ST or s.ST) * s.leg / .60
class Frente:
    """ficha de frente/costas em A: respira, joga o peso, gesticula, vira a cabeça; pés presos por IK. esq = lado esquerdo da TELA"""
    def __init__(s, sh):
        s.sh = sh; J = sh.J; s.L = {}
        for n in "12": s.L[n] = (dist(J["q" + n], J["j" + n]), dist(J["j" + n], J["t" + n]), (dist(J["o" + n], J["c" + n]), dist(J["c" + n], J["p" + n]), dist(J["p" + n], J["m" + n])))
        for n in "12":
            if n in getattr(sh, "dl", {}): q = s.L[n]; s.L[n] = (*q[:2], (dist(J["o" + n], J["c" + n]), sh.dl[n]["cp"], sh.dl[n]["pm"]))
        s.g = sh.solaY * 2; s.cx = (J["q1"][0] + J["q2"][0]) / 2; sh.H = s.g - J["topo"][1]
    def pose(s, arm1=(12, 8, 4), arm2=(12, 8, 4), hip=0.0, dy=0.0, lean=0.0, head=0.0, breath=0.0, feet=.84, nod=0.0):
        """arm = (abre o ombro, dobra o cotovelo, dobra a mão) em graus; 0 = pra baixo, 90 = na horizontal; cotovelo + = dobra pra cima/dentro; feet = abertura das pernas (1 = igual à ficha)"""
        J = s.sh.J; P = {}; X = lambda p: (p[0] - s.cx, p[1] - s.g); H0 = {n: X(J["q" + n]) for n in "12"}; drop = 0
        T = {n: (X(J["t" + n])[0] * feet, X(J["t" + n])[1]) for n in "12"}; leg = min(s.L[n][0] + s.L[n][1] for n in "12"); top = max(-math.sqrt(max(1, leg ** 2 * .998 - (T[n][0] - H0[n][0] - hip) ** 2)) + T[n][1] for n in "12"); hy = top + dy
        for n, sd in (("1", 1), ("2", -1)):
            h = (H0[n][0] + hip, hy + H0[n][1] - H0["1"][1]); j, t = ik(h, T[n], s.L[n][0], s.L[n][1], sd); P["q" + n], P["j" + n], P["t" + n] = h, j, t; d = X(J["d" + n]); q = X(J["t" + n]); P["d" + n] = (t[0] + d[0] - q[0], t[1] + d[1] - q[1])
        le = math.radians(lean); q0 = J["quadril"]; q1 = (q0[0] - s.cx + hip, hy + q0[1] - J["q1"][1]); P["quadril"] = q1
        def tr(p, b0, b1, th): dx, dy_ = p[0] - b0[0], p[1] - b0[1]; return (b1[0] + dx * math.cos(th) - dy_ * math.sin(th), b1[1] + dx * math.sin(th) + dy_ * math.cos(th))
        for k in ("peito", "nuca", "o1", "o2"): p = tr(J[k], q0, q1, le); P[k] = (p[0], p[1] - breath * (1 if k != "peito" else .7))
        t = tr(J["topo"], J["nuca"], P["nuca"], le * .4 + math.radians(head)); P["topo"] = (t[0], t[1] + nod)
        for n, sd, A in (("1", -1, arm1), ("2", 1, arm2)):
            A = lim(A, 5, 84, (-112, 112)); b = s.L[n][2]; a1 = math.radians(90 - sd * A[0]) + le * .4; a2 = a1 - sd * math.radians(A[1]); a3 = a2 - sd * math.radians(A[2]); P["c" + n] = off(P["o" + n], a1, b[0]); P["p" + n] = off(P["c" + n], a2, b[1]); P["m" + n] = off(P["p" + n], a3, b[2])
        return P
