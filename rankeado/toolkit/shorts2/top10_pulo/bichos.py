from arte import *
# ---- quadrúpede genérico: olha pra direita, chão em y=0, metros ----
def corre(p, amp=1.):   # galope: ângulos (coxa, canela) por perna; 0 = reto pra baixo, + = pra frente
    def L(f, tr): s = math.sin(f); d = max(0, math.cos(f)); a = s * .75 * amp; return (a, a - (d * 1.5 * amp if not tr else -d * .3 * amp + d * 1.4 * amp))
    return [L(p + .5, 0), L(p, 0), L(p + 2.6, 1), L(p + 2.1, 1)]
PARADO = [(.06, .0), (-.03, -.03), (.3, -.3), (.22, -.3)]
AGACHA = [(.7, -.7), (.6, -.8), (.95, -.95), (.85, -1.05)]
SOBE = [(1.5, -.7), (1.25, -.9), (-.75, -.85), (-.95, -1.0)]
TOPO = [(1.35, -1.1), (1.15, -1.2), (-.95, -1.75), (-1.15, -1.9)]
DESCE = [(.75, .6), (.55, .4), (-.35, -1.8), (-.6, -2.0)]
def mp(A, B, k): return [(lerp(a, c, k), lerp(b, d, k)) for (a, b), (c, d) in zip(A, B)]
def quad(S, e, pernas, cab=0, rabo=0, pisca=0, extra=None):
    """e = espécie: L (ombro-quadril), HO altura do ombro, HQ altura do quadril, rs, rq raio peito/quadril, bar barriga, pe (coxa, canela, r1, r2, r3), pq, pesc (ângulo, comprimento, r1, r2), cor, cor2 (barriga), pata"""
    L = e["L"]; HO, HQ = e["HO"], e["HQ"]; c = e["cor"]; cl = longe(c); k = e.get("k", 3); xo, xq = L / 2, -L / 2
    def perna(x, y, a, d, r, pata):
        l1, l2, r1, r2, r3 = d; kx, ky = x + l1 * math.sin(a[0]), y + l1 * math.cos(a[0]); fx, fy = kx + l2 * math.sin(a[1]), ky + l2 * math.cos(a[1]); S.peca(cap(x, y, r1, kx, ky, r2), (r[1],) + tuple(r[1:]), k=max(1, k - 1), linha=e.get("lp", True)); rp = e.get("bota") or r
        S.peca(cap(kx, ky, r2, fx, fy - r3 * .4, r3), rp if r is c or not e.get("bota") else longe(rp), k=max(1, k - 1), linha=False); S.peca(cap(fx - r3 * .3, fy - r3 * .1, r3 * 1.12, fx + r3 * e.get("pl", .9), fy, r3 * .95), pata if r is c else longe(pata), k=1, linha=False)
    pt = e.get("pata") or c
    perna(xo - .03 * L, -HO + e["rs"] * .35, pernas[0], e["pf"], cl, pt); perna(xq + .05 * L, -HQ + e["rq"] * .3, pernas[2], e["pq"], cl, pt)
    if e.get("rabo"): e["rabo"](S, xq - e["rq"] * .8, -HQ, rabo, c, e)
    corpo = blob((xo + e["rs"] * .95, -HO), (xo + e["rs"] * .35, -HO - e["rs"] * .95), (0, -(HO + HQ) / 2 - (e["rs"] + e["rq"]) * e.get("dorso", .42)), (xq - e["rq"] * .2, -HQ - e["rq"] * .95), (xq - e["rq"], -HQ), (xq - e["rq"] * .2, -HQ + e["rq"] * .9), (0, -(HO + HQ) / 2 + e["bar"]), (xo + e["rs"] * .2, -HO + e["rs"] * .98))
    S.peca(corpo, c, k=k + 1, kl=e.get("kl", 2))
    if e.get("cor2"): S.peca(blob((xo + e["rs"] * .5, -HO + e["rs"] * .55), (0, -(HO + HQ) / 2 + e["bar"] * .45), (xq, -HQ + e["rq"] * .6), (0, -(HO + HQ) / 2 + e["bar"] * 1.3)), e["cor2"], k=1, kl=0, linha=False, so="dentro")
    if extra: extra(S, xo, xq, e)
    an, lp, r1, r2 = e["pesc"]; an += cab * .5; hxx, hyy = xo + e["rs"] * .35 + lp * math.sin(an), -HO - e["rs"] * .25 - lp * math.cos(an)
    cb = lambda: (S.sub(hxx, hyy, cab), e["cabeca"](S, e, pisca), S.volta())
    if e.get("atras"): e["atras"](S, hxx, hyy, cab, e)
    S.peca(cap(xo + e["rs"] * .2, -HO - e["rs"] * .05, r1, hxx, hyy, r2), c, k=k, linha=e.get("lpesc", False)); cb()
    perna(xq + .02 * L, -HQ + e["rq"] * .3, pernas[3], e["pq"], c, pt); perna(xo, -HO + e["rs"] * .35, pernas[1], e["pf"], c, pt)
    S.cab = S.M.mapXY(hxx, hyy)
R = ramp
# ---- cabeças e rabos ----
def cb_india(S, e, p):
    c = e["cor"]; S.peca(blob((-.05, -.045), (.02, -.055), (.075, -.015), (.085, .02), (.05, .045), (-.04, .045)), c, k=3, kl=2, linha=False); S.peca(blob((.0, -.055), (.045, -.045), (.085, .0), (.085, .022), (.05, .02), (.02, -.01)), e["br"], k=1, kl=1, linha=False, so="dentro")
    S.peca(cir(-.022, -.03, .026, .018, .5), R("#E88BA0"), k=1, linha=True); S.olho(.028, -.012, 7, 8, p); S.px(.086, .01, 5, 4, "#E07A92"); S.px(.05, .034, 6, 2, "#6B2D3C")
def ex_india(S, xo, xq, e): S.peca(blob((-.045, -.2), (.03, -.2), (.045, -.1), (.03, 0), (-.045, 0)), e["br"], k=3, kl=2, linha=False, so="dentro")
r0 = lambda f: (lambda S, x, y, w, c, e: f(S, x, y, w, c, e))
INDIA = dict(L=.11, HO=.068, HQ=.07, rs=.05, rq=.06, bar=.055, dorso=.62, cor=R("#C9702E"), br=R("#FFF1DC", d=.2), pf=(.02, .018, .016, .012, .01), pq=(.022, .02, .022, .013, .011), pesc=(1.1, .05, .05, .045), cabeca=cb_india, pata=R("#F2A3B0"), k=4, lp=False)
def cb_porco(S, e, p):
    c = e["cor"]; S.peca(pol((-.06, -.08), (-.03, -.17), (.04, -.1)), longe(c), k=1); S.peca(cir(0, 0, .115, .105), c, k=4, kl=2, linha=False); S.peca(pol((-.005, -.075), (.07, -.165), (.085, -.055)), c, k=2); S.peca(cap(.07, .02, .058, .125, .025, .05), R("#FFA9B8"), k=2); S.px(.12, .012, 3, 5, "#A03A55"); S.px(.152, .012, 3, 5, "#A03A55"); S.olho(.052, -.03, 5, 6, p); S.px(.07, .085, 9, 2, "#A03A55")
    S.peca(pol((-.075, -.085), (.075, -.105), (.085, -.07), (-.085, -.045)), R("#E8362E"), k=1); S.px(.03, -.085, 4, 3, "#FFFFFF")
def rb_porco(S, x, y, w, c, e):
    for i in range(9): a = i * .85 + w; S.peca(cir(x - .012 - i * .008, y - .02 + .03 * math.sin(a), .014), c, k=0, kl=0, linha=False)
PORCO = dict(L=.34, HO=.27, HQ=.27, rs=.15, rq=.16, bar=.19, dorso=.55, cor=R("#F58FA6"), pf=(.1, .1, .055, .042, .034), pq=(.1, .1, .065, .045, .036), pesc=(1.15, .13, .13, .11), cabeca=cb_porco, rabo=rb_porco, pata=R("#7A3A4C"), k=4, pl=.4)
def cb_coelho(S, e, p):
    c = e["cor"]; S.peca(cir(0, 0, .072, .062), c, k=3, kl=2, linha=False); S.peca(cir(.045, .016, .038, .032), e["cor2"], k=1, linha=False); S.olho(.028, -.014, 6, 8, p); S.px(.082, .004, 4, 3, "#E0708C"); S.px(.055, .034, 5, 2, "#7A5A62")
def at_coelho(S, x, y, cab, e):
    for i, (dx, r) in enumerate(((.012, longe(e["cor"])), (-.012, e["cor"]))): a = -.35 - e.get("orelha", 0) - i * .16; bx, by = x + dx - .015, y - .04; tx, ty = bx + .15 * math.sin(a), by - .15 * math.cos(a); S.peca(cap(bx, by, .017, tx, ty, .025), r, k=1); S.peca(cap(bx, by - .02, .007, tx, ty, .012), R("#F2A3B0"), k=0, kl=0, linha=False)
COELHO = dict(L=.16, HO=.15, HQ=.16, rs=.075, rq=.1, bar=.06, dorso=.6, cor=R("#A98B78"), cor2=R("#FFF4E6", d=.18), pf=(.05, .055, .03, .022, .018), pq=(.075, .075, .06, .03, .022), pesc=(.75, .085, .06, .055), cabeca=cb_coelho, atras=at_coelho, rabo=lambda S, x, y, w, c, e: S.peca(cir(x, y + .01, .04), R("#FFF8EE", d=.15), k=2), k=3, pl=1.6)
def cb_lhama(S, e, p):
    c = e["cor"]; S.peca(pol((-.05, -.07), (-.06, -.22), (.0, -.12)), longe(c), k=1); S.peca(cir(0, 0, .1, .1), c, k=3, kl=2, linha=False); S.peca(cap(.04, .03, .062, .15, .045, .045), R("#F6E3C4"), k=2); S.peca(pol((-.02, -.08), (-.005, -.24), (.045, -.1)), c, k=1)
    for a, b in ((-.05, -.085), (.0, -.115), (.05, -.09)): S.peca(cir(a, b, .045), R("#FFF8EA", d=.2), k=1, linha=False)
    S.olho(.05, -.02, 4, 5, p); S.px(.17, .035, 3, 3, "#5A3A3A"); S.px(.15, .075, 8, 2, "#5A3A3A")
def ex_lhama(S, xo, xq, e):
    S.peca(blob((-.24, -1.3), (.2, -1.3), (.24, -.72), (-.28, -.72)), R("#D93A5B"), k=2, linha=False, so="dentro")
    for i, cc in enumerate(("#FFC83D", "#2FA8A0", "#FFC83D")): S.peca(ret(-.4, -.93 + i * .055, .8, .03), cc, so="dentro") if abs(i - 1) else S.peca(ret(-.4, -.93 + i * .055, .8, .03), cc, so="dentro")
LHAMA = dict(L=.62, HO=1.0, HQ=1.0, rs=.24, rq=.25, bar=.22, dorso=.55, cor=R("#EFD9B4"), pf=(.36, .42, .1, .07, .05), pq=(.36, .42, .13, .075, .05), pesc=(.32, .62, .15, .1), cabeca=cb_lhama, pata=R("#6B4A3A"), rabo=lambda S, x, y, w, c, e: S.peca(cap(x + .03, y - .08, .07, x - .1, y - .02 + .05 * math.sin(w), .055), c, k=2), k=4, pl=.5)
def cb_cao(S, e, p):
    c = e["cor"]; S.peca(cir(0, 0, .075, .068), c, k=2, kl=1, linha=False); S.peca(cap(.03, .015, .048, .165, .035, .026), c, k=2, linha=False); S.px(.19, .025, 5, 4, "#1B1020"); S.peca(cap(-.03, -.045, .026, -.105, -.0, .02), longe(c), k=1); S.olho(.032, -.018, 4, 5, p); S.px(.13, .06, 9, 1, "#5A2A3A")
def rb_cao(S, x, y, w, c, e): S.peca(cap(x + .04, y - .02, .03, x - .16, y + .1 + .08 * math.sin(w), .016) + cap(x - .16, y + .1 + .08 * math.sin(w), .016, x - .27, y + .0 + .16 * math.sin(w), .01), c, k=1)
def ex_cao(S, xo, xq, e): S.peca(blob((xo + .17, -.62), (xo + .13, -.46), (xo - .02, -.38), (xo + .06, -.55)), R("#FFF4E6", d=.2), k=1, linha=False, so="dentro")
def at_cao(S, x, y, cab, e): pass
CAO = dict(L=.5, HO=.56, HQ=.6, rs=.155, rq=.125, bar=-.0, dorso=.5, cor=R("#5B7FB8"), pf=(.24, .26, .06, .036, .026), pq=(.26, .27, .1, .04, .027), pesc=(.7, .24, .08, .06), cabeca=cb_cao, rabo=rb_cao, k=3, pata=R("#FFF4E6", d=.2))
def cb_cavalo(S, e, p):
    c = e["cor"]; S.peca(pol((-.02, -.1), (.0, -.24), (.07, -.1)), c, k=1); S.peca(cir(0, 0, .13, .125), c, k=3, kl=2, linha=False); S.peca(cap(.04, .05, .11, .27, .22, .075), c, k=3, linha=False); S.peca(cap(.25, .2, .07, .3, .235, .066), R("#6B3A35"), k=2, linha=False); S.peca(cap(.05, -.06, .02, .2, .1, .016), "#FFF6E8", so="dentro")
    S.olho(.055, -.01, 4, 6, p); S.px(.32, .21, 3, 3, "#1B1020"); S.peca(cap(.17, .02, .012, .13, .22, .012) + cap(-.06, .09, .01, .16, .12, .01), "#D93A2E", so="dentro")
def at_cavalo(S, x, y, cab, e):
    for i in range(7): q = i / 6; S.peca(cir(lerp(x - .06, .42, q) - .05 - .02 * math.sin(i * 2 + e.get("vento", 0)), lerp(y - .08, -1.5, q), .085, .07), R("#3A1E2E"), k=1, linha=False)
def rb_cavalo(S, x, y, w, c, e): S.peca(cap(x + .06, y - .1, .06, x - .2, y - .06, .09) + cap(x - .2, y - .06, .09, x - .36, y + .28 + .08 * math.sin(w), .05), R("#3A1E2E"), k=3)
def ex_cavalo(S, xo, xq, e): S.peca(blob((-.2, -1.75), (.22, -1.75), (.2, -1.24), (-.16, -1.24)), R("#2F6FD0"), k=2, linha=False, so="dentro"); S.peca(cir(.0, -1.38, .07), "#FFD23C", so="dentro")
CAVALO = dict(L=1.0, HO=1.24, HQ=1.27, rs=.31, rq=.31, bar=.24, dorso=.52, cor=R("#A8502E"), pf=(.5, .52, .15, .075, .055), pq=(.5, .55, .2, .085, .058), pesc=(.62, .62, .23, .13), cabeca=cb_cavalo, atras=at_cavalo, rabo=rb_cavalo, k=4, pata=R("#3A1E2E"), bota=None, pl=.6)
def cb_impala(S, e, p):
    c = e["cor"]; S.peca(cap(-.05, -.03, .03, -.17, -.07, .02), longe(c), k=1); S.peca(cir(0, 0, .07, .066), c, k=2, kl=1, linha=False); S.peca(cap(.02, .02, .05, .13, .07, .032), c, k=1, linha=False); S.peca(cir(.12, .085, .035, .02), "#FFF4E6", so="dentro"); S.olho(.028, -.012, 4, 5, p); S.px(.155, .06, 3, 3, "#1B1020")
def at_impala(S, x, y, cab, e):
    for d, r in ((.03, R("#4A3A48")), (-.01, R("#6E5A60"))):
        P = [(x + d - .02, y - .04), (x + d - .1, y - .2), (x + d - .2, y - .32), (x + d - .17, y - .46), (x + d - .1, y - .56)]
        for i in range(4): S.peca(cap(*P[i], .022 - .004 * i, *P[i + 1], .018 - .004 * i), r, k=0, kl=1, linha=False)
def ex_impala(S, xo, xq, e): S.peca(blob((-.5, -.98), (0, -.92), (.5, -.98), (.6, -.6), (-.6, -.6)), R("#E9B878"), k=0, kl=0, linha=False, so="dentro"); S.peca(blob((-.36, -.66), (0, -.7), (.36, -.68), (.3, -.5), (-.3, -.5)), "#FFF4E6", so="dentro")
IMPALA = dict(L=.68, HO=.8, HQ=.82, rs=.18, rq=.18, bar=.12, dorso=.55, cor=R("#C8692E"), pf=(.34, .38, .075, .036, .024), pq=(.36, .4, .12, .04, .026), pesc=(.42, .42, .11, .06), cabeca=cb_impala, atras=at_impala, rabo=lambda S, x, y, w, c, e: S.peca(cap(x + .05, y - .02, .03, x - .07, y + .13 + .04 * math.sin(w), .02), c, k=1), k=3, pata=R("#2A1A24"), pl=.4)
def cb_onca(S, e, p):
    c = e["cor"]; S.peca(cir(-.055, -.1, .042), longe(c), k=1); S.peca(cir(0, 0, .125, .11), c, k=3, kl=2, linha=False); S.peca(cap(.06, .03, .062, .115, .035, .05), R("#FFF0DA", d=.2), k=2, linha=False); S.peca(cir(.0, -.1, .045), c, k=1); S.peca(cir(.002, -.095, .02), "#5A3040"); S.px(.145, .005, 5, 4, "#C2506A"); S.px(.125, .055, 8, 2, "#5A3040")
    if e.get("brilha"): S.px(.055, -.022, 6, 5, "#FFE14A"); S.px(.06, -.022, 2, 5, "#1B1020")
    else: S.olho(.055, -.022, 5, 6, p)
    S.peca(cap(.075, .0, .012, .06, .04, .01), "#7A4030", so="dentro")
def rb_onca(S, x, y, w, c, e):
    P = [(x + .08, y - .05)] + [(x - .1 - i * .13, y + .05 + .1 * math.sin(w + i * .7) + .03 * i) for i in range(5)]
    for i in range(5): S.peca(cap(*P[i], .05 - .004 * i, *P[i + 1], .046 - .004 * i), c if i < 4 else R("#5A3040"), k=1, linha=False)
ONCA = dict(L=.72, HO=.62, HQ=.64, rs=.21, rq=.2, bar=.14, dorso=.45, cor=R("#D98A45"), cor2=R("#FFF0DA", d=.2), pf=(.27, .27, .1, .07, .056), pq=(.28, .29, .15, .075, .058), pesc=(.95, .26, .15, .115), cabeca=cb_onca, rabo=rb_onca, k=4, pl=.9)
# ---- canguru: em pé, pula nas duas patas ----
def canguru(S, pose="pe", f=0, pisca=0, triste=0):
    c = R("#C4602F"); b = R("#F6D3A6"); lg = longe(c)
    if pose == "pe": tr, q, an = .12, [(1.15, -.95, 1.45)], 1.9
    elif pose == "agacha": tr, q, an = .5, [(1.5, -1.25, 1.5)], 1.5
    else: tr, q, an = .62, [(.1, -.75, .1)] if pose == "sobe" else [(1.35, -.6, 1.2)], 1.25
    H0 = .62 if pose == "pe" else .5 if pose == "agacha" else .62; hx0, hy0 = 0, -H0; sx, sy = hx0 + .62 * math.sin(tr), hy0 - .62 * math.cos(tr)
    P = [(hx0 - .08, hy0 + .06)]; a = -an
    for i in range(5): P.append((P[-1][0] + .19 * math.sin(a), P[-1][1] + .19 * math.cos(a) * (.9 if pose == "pe" else .4) + .02 * math.sin(f + i))); a += (.12 if pose == "pe" else -.08)
    for i in range(5): S.peca(cap(*P[i], .13 - .022 * i, *P[i + 1], .108 - .022 * i), c, k=2, linha=False)
    def perna(dx, r):
        a1, a2, a3 = q[0]; x, y = hx0 + dx, hy0 + .02; kx, ky = x + .3 * math.sin(a1), y + .3 * math.cos(a1); fx, fy = kx + .36 * math.sin(a2), ky + .36 * math.cos(a2); S.peca(cap(x, y, .17, kx, ky, .08), r, k=3); S.peca(cap(kx, ky, .07, fx, fy, .045), r, k=2, linha=False); S.peca(cap(fx, fy, .045, fx + .3 * math.sin(a3), min(fy + .3 * math.cos(a3), 0 if pose in ("pe", "agacha") else 9), .036), r, k=1, linha=False)
    perna(.05, lg); S.peca(cap(sx + .02, sy + .08, .05, sx + .24, sy + .24 + .05 * math.sin(f), .035), lg, k=1)
    S.peca(cap(hx0, hy0, .22, sx, sy, .13), c, k=4, kl=2); S.peca(cap(hx0 + .11, hy0 + .02, .12, sx + .07, sy + .06, .06), b, k=2, linha=False, so="dentro"); perna(-.02, c)
    nx, ny = sx + .1, sy - .24; S.peca(cap(sx, sy, .11, nx, ny, .08), c, k=2, linha=False)
    for d, r in ((.03, lg), (-.03, c)): S.peca(cap(nx + d - .02, ny - .06, .03, nx + d - .1 - triste * .12, ny - .27 + triste * .16, .036), r, k=1); S.peca(cap(nx + d - .035, ny - .1, .012, nx + d - .09 - triste * .1, ny - .24 + triste * .14, .015), "#F2A3B0")
    S.peca(cir(nx, ny, .1, .095), c, k=2, kl=1, linha=False); S.peca(cap(nx + .04, ny + .02, .065, nx + .17, ny + .055, .042), b, k=1, linha=False); S.px(nx + .205, ny + .04, 5, 4, "#1B1020"); S.olho(nx + .045, ny - .02, 5, 6, pisca)
    if triste: S.px(nx + .03, ny - .075, 7, 2, "#5A2A24")
    S.peca(cap(sx - .02, sy + .1, .05, sx + .17, sy + .3 + .05 * math.sin(f + 1), .036), c, k=1); S.peca(cir(sx + .19, sy + .32, .062), R("#E8362E"), k=2)
# ---- atleta (gente) ----
def gente(S, b1, b2, p1, p2, cab=0, pisca=0, feliz=0, tom="#B9764A", cam="#FFD23C", sh="#2456C8", cab_="#2A1A24"):
    """membros em ângulos (coxa, canela)/(braço, antebraço), 0 = pra baixo; quadril em (0,-.92)"""
    pele = R(tom); am = R(cam); az = R(sh); q = -.92; ox, oy = 0, q - .5
    def m(x, y, a, l1, l2, r1, r2, r3, c, c2=None): kx, ky = x + l1 * math.sin(a[0]), y + l1 * math.cos(a[0]); fx, fy = kx + l2 * math.sin(a[1]), ky + l2 * math.cos(a[1]); S.peca(cap(x, y, r1, kx, ky, r2), c2 or c, k=1); S.peca(cap(kx, ky, r2, fx, fy, r3), c, k=1, linha=False); return fx, fy
    m(ox, oy + .04, b1, .28, .27, .055, .045, .04, longe(pele)); fx, fy = m(0, q, p1, .43, .44, .09, .065, .045, longe(pele)); S.peca(cap(fx - .02, fy, .05, fx + .12, fy + .02, .045), longe(R("#FFFFFF")), k=1)
    S.peca(cap(0, q - .02, .115, ox, oy + .02, .145), am, k=3, kl=1); S.peca(cap(0, q + .03, .125, 0, q - .06, .12), az, k=2, linha=False); S.peca(ret(-.2, q - .34, .5, .05), "#1F9D55", so=None) if 0 else None
    fx, fy = m(0, q, p2, .43, .44, .095, .068, .046, pele); kx, ky = .22 * math.sin(p2[0]), q + .22 * math.cos(p2[0]); S.peca(cap(0, q, .11, kx, ky, .098), az, k=2, linha=False); S.peca(cap(fx - .02, fy, .052, fx + .12, fy + .02, .046), R("#FFFFFF"), k=1)
    S.sub(ox + .02, oy - .06, cab); S.peca(cap(0, 0, .055, .01, -.1, .055), pele, k=1, linha=False); S.peca(cir(.02, -.2, .115, .125), pele, k=2, linha=False); S.peca(blob((-.115, -.16), (-.12, -.28), (-.02, -.355), (.1, -.32), (.13, -.25), (.02, -.26), (-.05, -.2)), R(cab_), k=1, linha=False); S.olho(.075, -.2, 3, 5, pisca); S.px(.075, -.125, 6 if feliz else 4, 2, "#6B2A2A"); S.volta()
    m(ox, oy + .04, b2, .28, .27, .06, .048, .042, pele)
CORR = lambda f: dict(b1=(math.sin(f) * 1., math.sin(f) * 1. + 1.4), b2=(-math.sin(f) * 1., -math.sin(f) * 1. + 1.4), p1=(-math.sin(f) * .95, -math.sin(f) * .95 - max(0, math.cos(f + 3.14)) * 1.6 - .1), p2=(math.sin(f) * .95, math.sin(f) * .95 - max(0, math.cos(f)) * 1.6 - .1))
EMPE = dict(b1=(-.15, .05), b2=(.15, .3), p1=(-.1, -.12), p2=(.12, .08)); FESTA = dict(b1=(2.7, 2.9), b2=(-2.7, -2.9), p1=(-.2, -.22), p2=(.22, .18))
# ---- a pulga apresentadora (busto, coordenadas em px do retrato) ----
def pulga(S, boca=0, pisca=0, t=0, corpo=False, pern=0, humor="feliz"):
    c = R("#8E3B2E"); d = longe(c); b = R("#D9753E")
    if corpo:
        for r, x in ((d, -4), (c, -8)): kx, ky = x - 14 - 3 * pern, -6 + 16 * pern; S.peca(cap(x, 5, 4.2, kx, ky, 2.6), r, k=1); S.peca(cap(kx, ky, 2.6, kx - 3 + 2 * pern, 14 + 12 * pern, 1.8) + cap(kx - 3 + 2 * pern, 14 + 12 * pern, 1.8, kx + 5, 17 + 12 * pern, 1.6), r, k=1)
        for r, x in ((d, 6), (d, 13), (c, 1), (c, 9)): S.peca(cap(x, 6, 2, x + 5, 11, 1.6) + cap(x + 5, 11, 1.6, x + 3 + 3 * pern, 17 + 4 * pern, 1.3), r, k=1)
        S.peca(cir(-6, -1, 15, 12, -.25), c, k=4, kl=2)
        for x in (-14, -8, -2): S.peca(cap(x, -12, .9, x - 2, 11, .9), c[1], so="dentro")
        S.sub(12, -5, 0, .62)
    for s in (-1, 1): a = .18 * math.sin(t * 5 + s); S.peca(cap(s * 6, -14, 1.6, s * 10 + a * 6, -24, 1.3), c, k=0, kl=0, linha=False); S.peca(cir(s * 11 + a * 8, -26, 2.8), b, k=1)
    S.peca(blob((-17, -3), (-12, -15), (0, -18), (12, -15), (17, -3), (13, 12), (0, 17), (-13, 12)), c, k=4, kl=2); S.peca(cir(0, 8, 10, 7), b, k=2, linha=False)
    for s in (-1, 1):
        if pisca > .5: S.peca(cap(s * 7 - 4, -3, 1.2, s * 7 + 4, -3, 1.2), "#1B1020")
        else: S.peca(cir(s * 7, -4, 6, 6.6), "#FFFFFF"); S.peca(cir(s * 6.3 + .8, -3.4, 3.1, 3.8), "#1B1020"); S.peca(cir(s * 6.3 + 1.9, -5, 1.2), "#FFFFFF")
        if humor == "sapeca": S.peca(cap(s * 3, -11, 1.1, s * 11, -13.5, 1.1), "#3A1420")
    if boca > .12: S.peca(cir(0, 8.5, 4.2, 1.2 + 3.6 * boca), "#4A1020"); S.peca(cir(0, 9.5 + 2.4 * boca, 2.6, 1.2 * boca + .4), "#F06A7A")
    else: S.peca(cap(-3.5, 8, .9, 0, 9.4, .9) + cap(0, 9.4, .9, 3.5, 8, .9), "#4A1020")
    if corpo: S.volta()
