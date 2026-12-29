# python3 filme.py folha 0,1,5 x.png [COLS=8 LW=270] | python3 filme.py 0 2 (parte i de n) -> p{i}.mp4 ; juntar em mix.py
import sys, json, subprocess, time
from cenas import *
from scipy.io import wavfile
T = json.load(open("tempo.json")); WD = json.load(open("words.json")); I, VD, DT = T["ini"], T["vd"], T["dur"]
wt = lambda k, p, f=0: I[k] + next(x[1 + f] for x in WD[k] if x[0].lower().startswith(p))
boca = np.zeros(int(DT * 30) + 40)
for k in I:
    v = wavfile.read(f"v/{k}.wav")[1].astype(float) / 32768; e = np.array([np.sqrt((v[i:i + 1470] ** 2).mean()) for i in range(0, max(1, len(v) - 1470), 1470)]); e /= np.percentile(e[e > .02], 88); a = int(I[k] * 30); boca[a:a + len(e)] = np.where(e < .18, 0, np.clip(e, 0, 1))
# S px/m; h altura; xl/xb/xr = x do impulso, da barra e da queda; hh altura do bicho (pra câmera)
Z = {
 "p10": dict(bg=z10, S=280, e=INDIA, ex=ex_india, h=.267, tx="26,7 cm", num=lambda q: f"{q * 100:.1f} cm".replace(".", ","), nome=["PORQUINHO", "DA ÍNDIA"], xl=62, xb=138, xr=206, hh=.14, ar=.95, w="sete", wn="porq"),
 "p9": dict(bg=z9, S=125, e=PORCO, ex=None, h=.70, tx="70 cm", num=lambda q: f"{q * 100:.0f} cm", nome=["PORCO"], xl=62, xb=138, xr=212, hh=.5, ar=1.0, w="centí", wn="porco"),
 "p8": dict(bg=z8, S=140, e=COELHO, ex=None, h=1.0, tx="~1 metro", num=lambda q: f"{q:.2f} m".replace(".", ","), nome=["COELHO"], xl=70, xb=140, xr=208, hh=.45, ar=.95, w="metro", wn="coelho"),
 "p7": dict(bg=z7, S=84, e=LHAMA, ex=ex_lhama, h=1.30, tx="1,30 m", num=None, nome=["LHAMA"], xl=58, xb=140, xr=204, hh=1.9, ar=1.1, w="trinta", wn="lhama"),
 "p6": dict(bg=z6, S=84, e=CAO, ex=ex_cao, h=1.917, tx="1,91 m", num=None, nome=["CACHORRO"], xl=62, xb=140, xr=214, hh=.9, ar=1.15, w="um.", wn="cachorro"),
 "p5": dict(bg=z5, S=80, e="gente", ex=None, h=2.45, tx="2,45 m", num=None, nome=["A GENTE!"], xl=76, xb=150, xr=222, hh=.75, ar=1.15, w="cinco", wn="gente"),
 "p4": dict(bg=z4, S=68, e=CAVALO, ex=ex_cavalo, h=2.47, tx="2,47 m", num=None, nome=["CAVALO"], xl=52, xb=140, xr=190, hh=2.0, ar=1.2, w="gente", wn="cavalo"),
 "p3": dict(bg=z3, S=66, e=IMPALA, ex=ex_impala, h=3.0, tx="~3 m", num=lambda q: f"{q:.2f} m".replace(".", ","), nome=["IMPALA"], xl=54, xb=138, xr=200, hh=1.75, ar=1.15, w="metros", wn="impala"),
 "p2": dict(bg=z2, S=64, e="canguru", ex=None, h=3.1, tx="~3,1 m", num=lambda q: f"{q:.2f} m".replace(".", ","), nome=["CANGURU"], xl=58, xb=136, xr=202, hh=1.5, ar=1.15, w="dez", wn="canguru")}
KS = list(Z); hant = 0
for n, k in enumerate(KS):
    z = Z[k]; z["rk"] = 10 - n; z["tp"] = wt(k, z["w"], z["w"] in ("sete", "dez", "trinta", "um.")) + (.0 if k != "p4" else .0); z["hant"] = hant; hant = z["h"]; z["num"] = z["num"] or (lambda q: f"{q:.2f} m".replace(".", ",")); z["fim"] = I[KS[n + 1]] if n < 8 else I["chu"]; z["tn"] = wt(k, z["wn"])
Z["p8"]["tp"] = wt("p8", "metro", 1) - .05
OE = dict(ONCA); OE["brilha"] = 1; S1 = 66; TPO = wt("p1", "meio", 1) + .1; ARO = 1.5; TL1 = TPO - ARO * .56
SEAM = {k: I[k] - .08 for k in KS + ["chu"]}; TV = I["vir"]; TF = I["fim"]; TC = TV + next(x[1] for x in WD["vir"] if x[0].startswith("Igual")) - .08; CD = [I["p1"] - 2.76 + .92 * i for i in range(3)]
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "tempos": json.dump(dict(tp={k: z["tp"] for k, z in Z.items()}, ar={k: z["ar"] for k, z in Z.items()}, tn={k: z["tn"] for k, z in Z.items()}, seam=SEAM, TPO=TPO, TL1=TL1, ARO=ARO, TC=TC, CD=CD), open("tempos.json", "w"), indent=1); print({k: round(z["tp"] - z["ar"] / 2 - I[k], 2) for k, z in Z.items()}); sys.exit()
_bg = {}
def fundo(z, f):
    if f not in _bg: _bg[f] = f()
    return _bg[f]
def cenario(t, f, x0, cx, cy, tt, quad=0):   # t = tela; x0 desloca a zona; cx,cy câmera
    a, L = fundo(None, f); y = V - int(cy * .22); xa, xb = max(0, int(x0)), min(W, int(x0) + W)
    if xb <= xa: return None
    s = t[:, xa:xb]; s[:] = a[y:y + H, xa - int(x0) + int(cx * .1):][:, :xb - xa]
    for b, p in L: b = b[int(tt * 5) % 2] if isinstance(b, list) else b; cola(s, b, int(x0) - xa - int(cx * p), -V + int(cy * p))
    return s
def part(t, x, y, q, n, cor, g=1., s0=0, vx=60, vy=90, tam=3, dur=.7):   # estilhaço: q = tempo desde o evento
    if not 0 <= q < dur: return
    r = rnd(s0 + 77)
    for i in range(n):
        a = r.uniform(-1, 1); px, py = x + a * vx * q * (1.2 - q * .3), y - r.uniform(.3, 1) * vy * q + 190 * g * q * q; c = cor[i % len(cor)]; s = max(1, int(tam * (1 - q / dur) + 1)); a0, b0 = int(px), int(py)
        if 0 <= a0 < t.shape[1] - 4 and 0 <= b0 < H - 4: t[b0:b0 + s, a0:a0 + s] = hx(c)
CONF = ["#FFD23C", "#FF5A7A", "#3EC6FF", "#5BE07A", "#FFFFFF", "#B06CFF"]
def confete(t, q, s0=0, n=46):
    if not 0 <= q < 1.8: return
    r = rnd(s0)
    for i in range(n):
        x = r.uniform(0, W) + 9 * math.sin(q * 7 + i); y = -20 - r.uniform(0, 120) + q * r.uniform(190, 330); w = 3 if int(q * 12 + i) % 2 else 5
        if 0 <= x < W - 6 and 0 <= y < H - 6: t[int(y):int(y) + 7 - w + 1, int(x):int(x) + w] = hx(CONF[i % 6])
def poste(t, S, x, y0, hb, topo, dy, cor=("#E8362E", "#FFFFFF")):   # régua listrada
    un = next(u for u in (.05, .1, .25, .5) if u * S >= 11); n = int(topo / un) + 1; yb = int(y0 + dy)
    for i in range(n): a, b = int(yb - (i + 1) * un * S), int(yb - i * un * S); a2, b2 = max(0, a), min(H, b); t[a2:b2, x - 1:x + 5] = hx("#1B1020") if b2 > a2 else 0; t[a2:b2, x:x + 4] = hx(cor[i % 2]); t[a2:b2, x + 3:x + 4] = mix(cor[i % 2], "#2A1440", .3)
def barra(t, S, x, hb, cy, treme=0, frente=False):
    y = int(GY - hb * S + cy); d = int(treme)
    if frente:
        for i in range(27): yy = y - 5 + i // 3 + d; t[max(0, yy):max(0, yy + 4), x - 11 + i] = hx("#FFD23C" if (i // 5) % 2 else "#1B1020") if 0 <= yy < H else 0
def placa(t, tx, x, y, cor, sc=1., bg="#1E2A5A"):
    esc_ = cor == "#1B1020"; b = texto(tx, PS, 16, cor, "#FFE98A" if esc_ else "#0C1230", 1, 0 if esc_ else 1); w, h = b.shape[1] + 12, b.shape[0] + 10; p = np.zeros((h + 3, w, 4), np.uint8); p[:h + 3] = (*hx("#0C1230"), 255); p[1:h - 1, 1:w - 1] = (*hx("#FFFFFF"), 255); p[3:h - 3, 3:w - 3] = (*hx(bg), 255); cola(p, b, 0, 0) if 0 else None
    q = p[..., :3].copy(); cola(q, b, 6, 5); p[..., :3] = q; p = escala(p, sc) if abs(sc - 1) > .01 else p; cola(t, p, max(min(x, 3), x - (p.shape[1] - w) / 2), y - p.shape[0] / 2); return w
def titulo(t, ln, x, y, q, cor="#FFFFFF", sz=16, passo=None, luz=None, sai=0):   # letras pulando uma a uma
    for j, s in enumerate(ln):
        xx = x
        for i, ch in enumerate(s):
            k = clamp((q - i * .025 - j * .08) / .22)
            if k > 0 and ch != " ": b = texto(ch, PS, sz, cor, "#1B1020", 2, 3, luz); e = eback(k); cola(t, b, xx, y + j * (sz + 9) + (sz - b.shape[0]) * 0 + (1 - e) * -26 + base(ch, sz))
            xx += passo or sz
def base(ch, sz):   # alinha pela linha de base da fonte
    c = ch if ch in "º~" else __import__("unicodedata").normalize("NFD", ch)[0]; f = fonte(PS, sz); return sz + 5 - texto(ch, PS, sz, "#FFFFFF").shape[0] + round(f.getBounds([f.unicharToGlyph(ord(c))])[0].bottom()) + (round(sz * 3 / 8) if ch == "Ç" else 0)
def totem(t, x, rk):   # pilar de pedra com o número da próxima fase
    x = int(x) - 34; S = Spr(68, H); S.peca(ret(2, -10, 64, 500), R("#7C6AA8", d=.25), k=7, kl=4); [S.peca(ret(2 + (i % 2) * 26, i * 34, 40, 2), R("#7C6AA8")[1], so="dentro") for i in range(15)]; S.peca(cir(34, 176, 27), R("#FFD23C"), k=4, kl=3); S.contorno(); s = str(rk) if rk > 1 else "?"; cola(t, S.b, x, 0); cole_c(t, texto(s, PS, 24 if len(s) > 1 or rk < 1 else 32, "#5A1E6B", "#FFF3C8", 0, 0), x + 35, 177)
# ---------- atleta de uma fase ----------
def atleta(z, k, t, S, cx, cy):
    tp, ar = z["tp"], z["ar"]; tl, tq = tp - ar / 2, tp + ar / 2; sc = z["S"]; h = z["h"]; xl, xr = z["xl"], z["xr"]; e = z["e"]; ent = I[k] + .02; pis = 1 if (t * 1.7 + z["rk"]) % 3 < .16 else 0; up = 0; r = {}
    if t < tl:
        q = clamp((t - ent) / (tl - .13 - ent)); x = lerp(-75, xl, q); f = (t - ent) * (17 if sc > 100 else 14); fase = "corre" if q < 1 else "agacha"
    elif t < tq: u = (t - tl) / ar; s = 2 * u - 1; ss = math.copysign(abs(s) ** 1.45, s); up = h * 1.02 * (1 - ss * ss); x = lerp(xl, xr, u); fase = "ar"
    else: x = xr; fase = "chao"
    q3 = t - tq; X = x - cx; Y = GY + 3 + cy; pul = abs(math.sin((t - tq) * 7)) * .04 * (fase == "chao") * (.3 < q3 < 1.6)
    if e == "gente":
        mat = 27
        if fase in ("corre", "agacha"): p = CORR(f) if fase == "corre" else dict(b1=(-1, -.6), b2=(-1.1, -.7), p1=(.5, -.5), p2=(.7, -.6)); S.ponha(X, Y - (3 * abs(math.sin(f)) if fase == "corre" else 0), sc, .12); gente(S, **p, pisca=pis)
        elif fase == "ar":
            th = lerp(.1, 1.95, ease(clamp(u * 1.35))); hq = up + lerp(.92, .3, ease(u * 1.6)) if u < .5 else lerp(h + .3, .62, 1 - (1 - ss * ss)); S.ponha(X, Y - hq * sc + .92 * sc, sc, -th if u > .12 else 0, 0, -.92, fx=-1 if u > .12 else 1); a = ease((u - .3) * 2.2); gente(S, b1=(-.4, -.2), b2=(-.6, -.3), p1=(lerp(.3, -.5, a), lerp(-.7, -1.7, a)), p2=(lerp(.9, -.35, a), lerp(-.5, -1.6, a)), cab=-.25)
        else:
            if q3 < .3: S.ponha(X, Y - mat - .13 * sc + .92 * sc, sc, -1.62, 0, -.92, fx=-1); gente(S, b1=(-1.2, -1.2), b2=(-1.4, -1.2), p1=(.5, -.4), p2=(.7, -.3))
            else: S.ponha(X, Y - mat + 4 - abs(math.sin(q3 * 8)) * 8, sc, fx=1); gente(S, **FESTA, feliz=1)
        return x, up + .3
    if e == "canguru":
        if fase == "corre": pj = abs(math.sin(f * .42)); S.ponha(X, Y - pj * 20, sc, .1); canguru(S, "salta" if pj > .35 else "agacha", f, pis)
        elif fase == "agacha": S.ponha(X, Y, sc); canguru(S, "agacha", t * 6)
        elif fase == "ar": S.ponha(X, Y - up * sc, sc, lerp(-.4, .35, u), 0, -.7); canguru(S, "sobe" if u < .3 else "salta", t * 8)
        else: tr = clamp((t - wt("p2", "achou") - .1) / .3); S.ponha(X, Y, sc); canguru(S, "agacha" if q3 < .15 else "pe", t * 5, pis, triste=ease(tr))
        return x, up
    rot = 0; ps = PARADO; cab = 0; bo = 0
    if fase == "corre": ps = corre(f, .75 if e in (INDIA, PORCO, LHAMA) else 1); rot = .07 * math.sin(f + .6); bo = abs(math.sin(f / 1)) * .05 * e["HO"]; cab = .08 * math.sin(f)
    elif fase == "agacha": ps = AGACHA; bo = -.17 * e["HO"]; rot = -.1
    elif fase == "ar":
        ps = mp(SOBE, TOPO, ease(u / .5)) if u < .5 else mp(TOPO, DESCE, ease((u - .5) / .35)); mx = .5 if e is not LHAMA else .38; rot = lerp(-mx, mx * .9, ease(u)); cab = -rot * .45
    else: d = clamp(q3 / .16); ps = mp(AGACHA, PARADO, ease(d)); bo = (-.17 * (1 - ease(d)) + pul * 3) * e["HO"] * (1 if d < 1 else 1); cab = .06 * math.sin(t * 5)
    ee = dict(e); ee["orelha"] = .5 * (fase in ("ar", "corre")) + .1 * math.sin(t * 9); ee["vento"] = t * 9; S.ponha(X, Y - (up + bo) * sc, sc, rot, 0, -e["HO"]); quad(S, ee, ps, cab=cab, rabo=t * (12 if e is CAO else 7), pisca=pis, extra=z["ex"]); return x, up
def reacao(tela, k, z, t, cx, cy, atras):
    q = t - z["tp"] - z["ar"] / 2; y0 = GY + cy
    if k == "p6" and atras:   # gente na fila que o cachorro pula por cima
        for i, (x, c) in enumerate(((104, "#E8463C"), (134, "#2FAE62"), (166, "#8A5AD8"))): S = Spr(); vs = dict(cam=c, tom=("#8A5236", "#E0A47C", "#5E3626")[i], sh=("#3A4660", "#5A3A6B", "#2A6B5A")[i], cab_=("#2A1A24", "#8A4A24", "#1B1020")[i]); g = clamp((t - z["seam"] - .2) / .3); S.ponha(x - cx, y0 + 2 + (1 - eback(g)) * 170, z["S"] * (.95 + .03 * i)); gente(S, **(FESTA if q > 0 else dict(b1=(-.1, .1), b2=(.1, .2), p1=(-.06, -.06), p2=(.06, .06))), cab=-.35, feliz=q > 0, **vs); S.contorno(); S.b[GY + 8 + int(cy):] = 0; cola(tela, S.b, tinta="#3E5A8C", k=.12)
    if k == "p5" and atras:   # trave 2,44 m
        g = eback((t - wt("p5", "trave") + .25) / .35)
        if g > 0:
            S = Spr(); x = lerp(-120, 0, g); y = GY - 2.44 * z["S"]; S.ponha(x - cx, cy, 1); [S.peca(cap(a, y + 4, .6, a - 12, GY, .6), "#DDE6F5") for a in range(14, 128, 9)]; [S.peca(ret(6, b, 118, 1), "#DDE6F5") for b in range(int(y) + 12, GY, 10)]; S.peca(ret(6, y, 122, 6) + ret(6, y, 6, GY - y) + ret(122, y, 6, GY - y), R("#FFFFFF"), k=2); S.contorno(); cola(tela, S.b); q2 = t - wt("p5", "trave"); q2 > .1 and placa(tela, "2,44 m", 24 - cx, y + cy + 34, "#FFFFFF", bg="#1F8A4C")
    if k == "p3" and atras:   # cesta 3,05 m
        g = eback((t - wt("p3", "cesta") + .3) / .35)
        if g > 0: S = Spr(); y = GY - 3.05 * z["S"]; S.ponha(lerp(-130, 0, g) - cx, cy, 1); S.peca(ret(14, y - 30, 7, GY - y + 30), R("#5A5A78"), k=2); S.peca(ret(20, y - 50, 8, 56), R("#FFFFFF"), k=2); [S.peca(cap(32 + i * 7, y + 2, .8, 38 + i * 4, y + 26, .8), "#FFFFFF") for i in range(6)]; S.peca(cap(28, y, 2.4, 70, y, 2.4), R("#FF6A2A"), k=1); b = (t - wt("p3", "cesta")) / .5; by = y - 46 + 60 * clamp(b) ** 2 * 1.0 if b < 1 else min(GY - 9, y + 14 + (b - 1) ** 2 * 170); S.peca(cir(50, by, 9), R("#F08A2A"), k=2); S.peca(cap(42, by, .7, 58, by, .7) + cap(50, by - 8, .7, 50, by + 8, .7), "#6B2A1A", so="dentro"); S.contorno(); cola(tela, S.b)
    if k == "p9" and not atras: part(tela, z["xr"] - cx, y0 + 4, q, 34, ["#5E3626", "#8A5A3C", "#3E2218"], s0=2, vx=120, vy=170, tam=5, dur=.8)
    if k == "p7" and not atras and t > wt("p7", "sem"): g = 1 + .3 * (1 - eout((t - wt("p7", "sem")) / .2)); [cole_c(tela, texto(a, PS, 16, "#5BE07A", "#12301E", 2, 3), 192, 62 + i * 22, g) for i, a in enumerate(("NEM", "ENCOSTOU!"))]
    if k == "p4" and t > wt("p4", "por") - .1:
        if atras: g = eout((t - wt("p4", "por") + .1) / .25); yy = int(GY - 2.45 * z["S"] + cy); a = int(130 * g); tela[yy + 5:yy + 7, 0:a:1][:, ::1] = hx("#3EC6FF"); placa(tela, "GENTE 2,45", 8 - 180 * (1 - g) - cx, yy + 33, "#FFFFFF", bg="#1C6FB8")
    if k == "p2" and not atras and t > wt("p2", "achou") + .3: s = clamp((t - wt("p2", "achou") - .3) / .6); x, y = z["xr"] + 9 - cx, y0 - 112 + 30 * s * s; [tela.__setitem__((slice(int(y) + i, int(y) + i + 1), slice(int(x) - w, int(x) + w)), hx("#6FD0FF")) for i, w in ((0, 1), (1, 1), (2, 2), (3, 3), (4, 3), (5, 2))]
def cam(z, up): return max(0., 118 - (GY - (up + z["hh"]) * z["S"])) if up > 0 else 0
for k in KS: Z[k]["seam"] = SEAM[k]
def fase(t, k, tela, x0):
    z = Z[k]; sc = z["S"]; D = z["fim"] - I[k]; cx = 14 * ease((t - I[k]) / D) if x0 == 0 else (0 if x0 > 0 else 14); tl = z["tp"] - z["ar"] / 2; u = clamp((t - tl) / z["ar"]); s = 2 * u - 1; ss = abs(s) ** 1.45; up0 = z["h"] * 1.02 * (1 - ss * ss) if 0 < u < 1 else 0; cy = cam(z, up0); tq = tl + z["ar"]
    if 0 <= t - tq < .22: cy += 4 * math.sin((t - tq) * 90) * (1 - (t - tq) / .22)
    loc = np.zeros((H, W, 3), np.uint8); cenario(loc, z["bg"], 0, cx, cy, t); xb = int(z["xb"] - cx); reacao(loc, k, z, t, cx, cy, True)
    b0, b1 = I[k] + .15, min(tl - .05, I[k] + 1.0); hb = lerp(z["hant"], z["h"], ease((t - b0) / (b1 - b0))) if k != "p10" else z["h"] * ease((t - b0) / (b1 - b0)); topo = z["h"] + max(.2, 26 / sc) + (.15 if k == "p6" else 0)
    poste(loc, sc, xb - 12, GY - 5, 0, topo, cy); y = int(GY - hb * sc + cy); fe = clamp((t - z["tp"] + .04) / .12) if t < z["tp"] + .08 else 1 - .0; ok = t > z["tp"] - .02
    if ok: loc[max(0, y):max(0, y + 2), 0:xb - 12:1] = hx("#FFF3B0")
    sp = 1 + .35 * (1 - eout((t - z["tp"]) / .3)) if ok else 1; tx = z["tx"] if t > z["tp"] - .3 else "?" * (1 + int(t * 9) % 3); pw = placa(loc, tx, 8, y - (0 if y > 130 else 0), "#1B1020" if ok else "#FFD23C", sp, "#FFD23C" if ok else "#1E2A5A")
    S = Spr(); x, up = atleta(z, k, t, S, cx, cy); S.contorno(); sx = int(x - cx); w = int(max(6, 26 * (1 - up / 4))); yy = int(GY + 6 + cy)   # sombra no chão
    if yy < H - 4: loc[yy:yy + 3, max(0, sx - w):max(0, sx + w)] = (loc[yy:yy + 3, max(0, sx - w):max(0, sx + w)] * .6).astype(np.uint8)
    S.cola(loc); poste(loc, sc, xb + 14, GY + 6, 0, topo, cy); barra(loc, sc, xb, hb, cy, frente=True); 
    for tt, xx, n in ((tl, z["xl"], 14), (tq, z["xr"], 20)): part(loc, xx - cx, GY + cy, t - tt, n, ["#FFFFFF", "#E8DCC8", "#C8B49A"], .3, 5, 90, 45, 4, .5)
    q = t - z["tp"]
    if 0 <= q < .35:
        for i in range(12): a = i * pi / 6 + .2; r1, r2 = 24 + 200 * q, 34 + 260 * q; [loc.__setitem__((slice(int(yy), int(yy) + 2), slice(int(xx), int(xx) + 2)), hx("#FFFFFF")) for m in np.linspace(0, 1, 6) for xx, yy in [(xb + (r1 + (r2 - r1) * m) * math.cos(a), GY - z["h"] * sc + cy - 14 + (r1 + (r2 - r1) * m) * math.sin(a))] if 0 <= xx < W - 2 and 0 <= yy < H - 2]
    reacao(loc, k, z, t, cx, cy, False); q = t - I[k]
    titulo(loc, [f"{z['rk']}º"], 12, 52, q - .02, "#FFD23C", 24, luz="#FFF3B0"); titulo(loc, z["nome"], 14, 84, t - z["tn"] + .1, "#FFFFFF", 16)
    if k == "p10": confete(loc, t - wt("p10", "recorde"), 4)
    if k == "p5": confete(loc, t - z["tp"] - .2, 6)
    a, b = max(0, int(x0)), min(W, int(x0) + W)
    if b > a: tela[:, a:b] = loc[:, a - int(x0):b - int(x0)]
# ---------- nº 1 ----------
MAPA = mapa()
def noite(t, tela, x0):
    c0 = I["chu"]; p = I["p1"]; loc = np.zeros((H, W, 3), np.uint8); top = 158 - (GY - 6.15 * S1); q = t - p
    u = clamp((t - TL1) / ARO); sobe = t > TL1
    if t < p: cy = top * ease((t - c0 - .35) / .85) * (1 - ease((t - c0 - 1.65) / .55))
    elif not sobe: cy = 0
    else: cy = top * ease(u / .62)
    if 0 < t - TL1 - ARO * .9 < .25: cy += 4 * math.sin(t * 90) * (1 - (t - TL1 - ARO * .9) / .25)
    cx = 0; cenario(loc, z1, 0, 0, cy, t); xb = 116; hb = lerp(3.1, 5.5, ease((t - c0 - .35) / .85)); poste(loc, S1, xb - 12, GY - 5, 0, 5.9, cy); y = int(GY - hb * S1 + cy); ok = t > TPO - .02; seg = t > p - .05
    esc = 0 if t >= p else ease((t - c0 - 1.7) / .5) * .72
    if ok: loc[max(0, y):max(0, y + 2), 0:xb - 12] = hx("#FFF3B0")
    if -30 < y < H + 30: placa(loc, "5,5 m" if ok else "?,? m", 8, y, "#1B1020" if ok else "#FFD23C", 1 + (.45 * (1 - eout((t - TPO) / .3)) if ok else .06 * math.sin(t * 12)), "#FFD23C" if ok else "#1E2A5A")
    for i in range(16): a = t * .7 + i * 1.9; xx, yy = int((i * 53 + 22 * math.sin(a)) % W), int(120 + (i * 37) % 170 + 14 * math.cos(a * 1.3) + cy * .8); (0 <= yy < H - 3 and math.sin(t * 3 + i) > -.2) and loc.__setitem__((slice(yy, yy + 2), slice(xx, xx + 2)), hx("#E8FF8A"))
    if t >= p - .02:   # a onça
        S = Spr(); f = q * 13
        if t < TL1 - .2: k = clamp(q / (TL1 - .2 - p)); x = lerp(28, 58, eout(k * 1.5)); S.ponha(x, GY + 3 + cy, S1 * 1.18, 0, 0, -ONCA["HO"]); quad(S, dict(ONCA), mp(PARADO, corre(f, .5), clamp(1 - k * 1.6)), cab=-.12 * ease(k * 2), rabo=t * 6)
        elif t < TL1: x = 58; S.ponha(x, GY + 14 + cy, S1 * 1.18, -.18, 0, -ONCA["HO"]); quad(S, ONCA, AGACHA, cab=-.25, rabo=t * 14)
        elif u < .9:
            v = u / .9; s = 2 * v - 1; x = lerp(58, 188, v ** 1.1); up = 5.75 * (1 - (1 - min(1, v / .72)) ** 2.1) if v < .72 else lerp(5.75, 5.36, ease((v - .72) / .28)); S.ponha(x, GY + 3 - up * S1 + cy, S1 * 1.18, lerp(-1.05, .2, ease(v * 1.05)), 0, -ONCA["HO"]); quad(S, ONCA, mp(SOBE, TOPO, ease(v * 1.6)) if v < .62 else mp(TOPO, DESCE, ease((v - .62) / .3)), cab=.2 * (1 - v), rabo=t * 9)
        else: d = ease((t - TL1 - ARO * .9) / .2); S.ponha(188, GY + 3 - 5.36 * S1 + cy + 9 * (1 - d), S1 * 1.18, 0, 0, -ONCA["HO"]); quad(S, ONCA, mp(AGACHA, PARADO, d), cab=.06 * math.sin(t * 4), rabo=t * 5, pisca=1 if (t * 1.3) % 2 < .12 else 0)
        S.contorno(); S.cola(loc)
    poste(loc, S1, xb + 14, GY + 6, 0, 5.9, cy); barra(loc, S1, xb, hb, cy, frente=True); part(loc, 58, GY + cy, t - TL1, 24, ["#FFFFFF", "#9AD0B0", "#C8B49A"], .3, 5, 120, 60, 5, .5); part(loc, 188, GY - 5.36 * S1 + cy, t - TL1 - ARO * .9, 20, ["#2F9A5C", "#7AD08A"], .8, 3, 100, 60, 4, .8)
    if esc > 0:
        loc[:] = (loc * (1 - esc)).astype(np.uint8); g = ease((t - c0 - 2.0) / .3); ab = 0 if (t - c0) % 1.15 < .1 else 1
        for dx in (0, 25):   # olhos no escuro
            if g > .3:
                for rx, ry, cor in ((13, 11, "#4A3C10"), (10, 8, "#FFD23C"), (8, 6, "#FFF08A"), (2.2, 7, "#1B1020")): m = ((_xx - 58 - dx * 1.12) / rx) ** 2 + ((_yy - 266 - (_xx - 58 - dx * 1.12) * (.25 if dx else -.25) * 0) / max(.8, ry * g * ab)) ** 2 < 1; loc[m] = hx(cor)
        for i, tc in enumerate(CD):
            if tc <= t < tc + .92: v = (t - tc) / .92; cole_c(loc, texto(str(3 - i), PS, 96, "#FFD23C", "#1B1020", 4, 6, "#FFF3B0"), 160, 190, 1 + .5 * (1 - eout(v * 4))); a = int(200 * (1 - v)); loc[316:322, 35:235] = hx("#1B1020"); loc[318:320, 35:35 + a] = hx("#FFD23C")
        titulo(loc, ["QUEM É", "O Nº 1?"], 26, 58, t - wt("chu", "número") + .1, "#FFFFFF", 16) if t > wt("chu", "número") else 0
    if t >= p:
        titulo(loc, ["1º"], 12, 52, q, "#FFD23C", 24, luz="#FFF3B0"); titulo(loc, ["ONÇA-PARDA"], 14, 84, t - wt("p1", "onça") + .12, "#FFFFFF", 16)
        if q < .18: loc[:] = (loc * (q / .18) + 255 * (1 - q / .18)).astype(np.uint8)
        confete(loc, t - TPO - .1, 9, 60); g = eback((t - wt("p1", "aqui") + .2) / .35)
        if g > .02: cole_c(loc, MAPA, 62, 250, g * (1 + .03 * math.sin(t * 9))); cole_c(loc, texto("BRASIL", PS, 8, "#FFD23C", "#12301E", 2, 1), 62, 306) if g > .9 else 0
    a, b = max(0, int(x0)), min(W, int(x0) + W); tela[:, a:b] = loc[:, a - int(x0):b - int(x0)]
# ---------- abertura ----------
_yy, _xx = np.mgrid[0:H, 0:W]
def raios(t, c1, c2, cx=135, cy=250, n=9): a = (np.arctan2(_yy - cy, _xx - cx) / (2 * pi) * n + t * .35) % 1; return np.where((a < .5)[..., None], np.array(hx(c1), np.uint8), np.array(hx(c2), np.uint8))
def mini(k, tam=27):
    S = Spr(160, 160)
    if k == "p1": e, x, s = ONCA, None, 60
    else: z = Z[k]; e, x, s = z["e"], z["ex"], z["S"] * .8
    S.ponha(70, 130, s)
    if e == "gente": gente(S, **FESTA)
    elif e == "canguru": canguru(S)
    else: quad(S, e, PARADO, extra=x)
    b = S.b; yy = np.nonzero(b[..., 3].any(1))[0]; xx = np.nonzero(b[..., 3].any(0))[0]; b = b[yy[0]:yy[-1] + 1, xx[0]:xx[-1] + 1]; b = escala(b, min(tam / b.shape[1], 34 / b.shape[0])); o = np.zeros((b.shape[0] + 2, b.shape[1] + 2, 4), np.uint8); o[1:-1, 1:-1] = b; m = o[..., 3] > 0; o[m] = (*hx("#2A1440"), 255); return o
MINI = [mini(k) for k in KS + ["p1"]]
def abertura(t, tela, x0):
    loc = raios(t, "#FF9A3C", "#FFB44A") if t < 5.2 else raios(t, "#2F9BD8", "#48B0E8"); loc = loc.copy(); t1 = wt("ini", "eu"); t2 = wt("ini", "dez") - .25; t3 = wt("ini", "só") - .12; t4 = wt("ini", "valendo") - .05; te = wt("ini", "do") - .05
    if t < t2 + .4:   # bichos pulando de trás do chão
        sai = ease((t - t1 + .15) / .3) * 260
        for i, (k, x, per, h) in enumerate((("p2", 52, 1.15, 140), ("p8", 92, .8, 170), ("p4", 208, 1.3, 132), ("p9", 150, .95, 145), ("p3", 118, 1.25, 132), ("p6", 246, .9, 165), ("p5", 20, 1.05, 134))):
            z = Z[k]; v = ((t + (.5, .3, .28, .5, .25, .42, .3)[i]) % per) / per; y = 372 - h * (1 - (2 * v - 1) ** 2) + sai; S = Spr(); r = lerp(-.4, .4, v); s = {"p4": 48, "p3": 56, "p2": 62, "p5": 56, "p9": 120, "p8": 130, "p6": 66}[k]
            if z["e"] == "gente": S.ponha(x, y, s); gente(S, **FESTA, feliz=1)
            elif z["e"] == "canguru": S.ponha(x, y, s, r * .6, 0, -.7); canguru(S, "salta", t * 8)
            else: S.ponha(x, y, s, r, 0, -z["e"]["HO"]); quad(S, z["e"], mp(SOBE, TOPO, ease(v * 2)) if v < .5 else mp(TOPO, DESCE, ease(v * 2 - 1)), rabo=t * 8, extra=z["ex"])
            S.contorno(); S.cola(loc)
    C = Spr(); C.M = skia.Matrix(); C.p = C.peca; chd = lambda y: (loc.__setitem__((slice(y, H), slice(0, W)), hx("#5A2E7A")), loc.__setitem__((slice(y, y + 6), slice(0, W)), hx("#7C4AA8")), loc.__setitem__((slice(y - 1, y), slice(0, W)), hx("#1B1020")))
    if t2 - .1 < t < t3 + .3:   # escada 10 -> 1
        for i in range(10):
            g = eback((t - t2 - i * .055) / .3) * (1 - ease((t - t3) / .25)); hh = int((52 + 17.5 * i) * g); x = i * 27; y = GY + 10 - hh
            if hh > 2: c = R(["#FF5A7A", "#FF8A3C", "#FFD23C", "#5BC86A", "#3EB6E8", "#8A6AE8"][i % 6]); loc[y:GY + 10, x:x + 27] = hx("#1B1020"); loc[y + 1:GY + 10, x + 1:x + 26] = c[2]; loc[y + 1:y + 4, x + 1:x + 26] = c[3]; loc[y + 1:GY + 10, x + 22:x + 26] = c[1]; s = str(10 - i); cole_c(loc, texto(s, PS, 8 if i == 0 else 16, "#FFFFFF", "#1B1020", 1, 1), x + 14, y + 18); m = MINI[i]; cola(loc, m, x + 14 - m.shape[1] / 2, y - m.shape[0] + 1) if i < 9 else cole_c(loc, texto("?", PS, 24, "#FFD23C", "#1B1020", 2, 2), x + 13, y - 18 - 3 * abs(math.sin(t * 6)))
    chd(GY + 10)
    sy = -150 * ease((t - t1 - .05) / .3) if t < t2 else 0
    if t < t1 + .4:
        for j, s in enumerate(("QUEM PULA", "MAIS ALTO?")):
            for i, ch in enumerate(s): ch != " " and cola(loc, texto(ch, PS, 26, "#FFFFFF" if j == 0 else "#FFD23C", "#2A1440", 3, 4, None if j == 0 else "#FFF3B0"), (18 if j == 0 else 4) + i * 26, 56 + j * 38 + base(ch, 26) + 5 * math.sin(t * 9 - i * .6 - j) + sy)
    if t1 - .1 < t < t3 + .1:   # a pulga
        if t < t2: v = clamp((t - t1 + .1) / .55); S = Spr(); y = lerp(420, 268, eout(v)) - 60 * math.sin(pi * v); S.ponha(135, y, 3.0 * (1 + .03 * math.sin(t * 14))); pulga(S, boca[int(t * 30)], 0, t, True, .9 * (v < .8), "sapeca"); S.contorno(); S.cola(loc); v >= 1 and cole_c(loc, texto("EU, A PULGA!", PS, 16, "#FFFFFF", "#2A1440", 2, 3), 135, 100, eback((t - t1 - .42) / .25))
        else:
            v = clamp((t - t2) / .35); n = clamp((t - te) / (t3 - .1 - te)) * 9; i = int(min(n, 8)); f = min(1, n - i); X = [i * 27 + 13 for i in range(10)]; Y = [GY + 10 - (52 + 17.5 * i) - 52 for i in range(10)]; x, y = lerp(X[i], X[i + 1], f), lerp(Y[i], Y[i + 1], f) - 30 * math.sin(pi * f); x, y = lerp(135, x, ease(v)), lerp(268, y, ease(v)); S = Spr(); S.ponha(x, y, lerp(3.0, 1.0, ease(v))); pulga(S, boca[int(t * 30)], 0, t, True, .9 * math.sin(pi * f)); S.contorno(); S.cola(loc)
            cole_c(loc, texto("TOP 10", PS, 24, "#FFD23C", "#2A1440", 3, 4, "#FFF3B0"), 92, 74, max(.05, eback((t - t2 - .05) / .3)))
    if t >= t3:   # regra: sair do chão
        q = t - t3; S = Spr(); S.ponha(0, 0, 1); y = GY + 10; g = eback(q / .3); v = clamp((q - .15) / .75); fx, fy = lerp(70, 158, v), y - 40 - 150 * (1 - (2 * v - 1) ** 2) * 1.0 if v < .55 else y - 40 - 150 * (1 - (.1) ** 2)
        if v >= .55: fx = lerp(70, 158, .55)
        S.sub(fx + 20, fy + 26, lerp(-.9, .1, clamp(v / .55)), 1.9); az = R("#FF7A4A"); S.peca(pol((-18, 0), (-34, -12), (-31, 0), (-34, 12)), az, k=2); S.peca(blob((-22, 0), (-6, -13), (14, -10), (24, 0), (14, 10), (-6, 13)), az, k=3, kl=2); S.peca(pol((-6, -11), (2, -20), (8, -10)), az, k=1); S.olho(14, -2, 5, 6, 0, True); S.peca(cap(20, 5, 1, 24, 3, 1), "#5A1E2A"); S.volta()
        S.peca(pol((26, y - 44 * g), (102, y - 44 * g), (94, y), (34, y)), R("#9AB4D0"), k=5, kl=3); S.peca(cir(64, y - 44 * g, 38, 7), R("#2F8FE0"), k=2); S.contorno(); S.cola(loc); part(loc, 64, y - 44, q - .15, 22, ["#9AE0FF", "#FFFFFF", "#3EB6F0"], 1, 4, 110, 170, 5, .8); t5 = wt("ini", "chão") - .1
        titulo(loc, ["SÓ VALE", "DO CHÃO!"], 71, 58, t - t3, "#FFFFFF", 16)
        if t > t5: k = 1 + .8 * (1 - eout((t - t5) / .15)); X = Spr(); X.ponha(fx + 20, fy + 26, k); [X.peca(cap(-s * 38, -34, 6, s * 38, 34, 6), R("#E8262E"), k=3) for s in (1, -1)]; X.contorno("#FFFFFF"); X.contorno(); X.cola(loc)
        if t > t4: k = 1 + .6 * (1 - eout((t - t4) / .18)); loc[:] = (loc * .55).astype(np.uint8); cole_c(loc, texto("VALENDO!", PS, 32, "#FFD23C", "#2A1440", 3, 5, "#FFF3B0"), 135, 190, k)
    a, b = max(0, int(x0)), min(W, int(x0) + W); tela[:, a:b] = loc[:, a - int(x0):b - int(x0)]
# ---------- virada ----------
ALTO = ceu(W, 1700, ["#120C3A", "#2A2A7A", "#3E7FD8", "#7FC4F0", "#CFF1F4", "#FFF1C8"], 7)
def virada(t, tela):
    q = t - TV; a = boca[int(t * 30)]
    if t < TC:
        tl = wt("vir", "eu") + .25; tz = wt("vir", "altura", 1) + .1; u = clamp((t - tl) / (tz - tl)); n = 50 * (1 - (1 - u) ** 1.6); P = 26; up = n * P; cy = max(0, up - 40); y0 = 1700 - H - int(cy * .85 * .98); tela[:] = ALTO[max(0, y0):max(0, y0) + H]
        for i in range(12): yy = int((i * 151 + 60) - 1500 + cy * .9); -30 < yy < H and cola(tela, NUV, (i * 97) % 260 - 20, yy)
        g = Spr(); 
        if cy < 200: g.ponha(0, 0, 1); yy = GY + cy; g.peca(ret(-2, yy, W + 4, 300), R("#8A5A3C"), k=0, kl=0); g.peca(ret(-2, yy, W + 4, 12), R("#6CC85A"), k=3, kl=2); [g.peca(cap(x, yy + 1, 2, x + 6 * math.sin(x), yy - 26 - x % 13, 1), R("#4DB15C"), k=1) for x in range(0, W, 13)]; g.contorno(); g.cola(tela)
        for i in range(max(0, int((cy - 170) / P)), min(50, int((cy + 330) / P) + 1)):
            yy = int(GY + cy - i * P)
            if i < n: cola(tela, FANT, 40, yy - 24)
            tela[max(0, yy - 1):max(0, yy + 1), 30:36] = hx("#FFFFFF")
            if (i + 1) % 10 == 0 and i < n: cole_c(tela, texto(f"{i + 1}x", PS, 16, "#FFD23C", "#1B1020", 2, 2), 98, yy - P // 2)
        S = Spr(); S.ponha(188, GY - 30 + cy - up, 1.75 * (1 + .04 * math.sin(t * 20))); pulga(S, a, 0, t, True, .9 if 0 < u < 1 else 0, "sapeca"); S.contorno(); S.cola(tela)
        if 0 < u < 1: r = rnd(int(t * 30)); [tela.__setitem__((slice(yy, yy + 26), slice(xx, xx + 1)), hx("#FFFFFF")) for xx, yy in ((r.randrange(150, 230), r.randrange(300, 440)) for _ in range(7))]
        if u > 0: cole_c(tela, texto(f"+{int(n)}x" if n >= 49.9 else f"{int(n)}x", PS, 40, "#FFD23C", "#1B1020", 3, 5, "#FFF3B0"), 150, 86, 1 + .35 * (n >= 49.9) * (1 - eout((t - tz) / .25))); cole_c(tela, texto("A MINHA ALTURA", PS, 8, "#FFFFFF", "#1B1020", 2, 2), 150, 120) if u >= .9 else 0
    else:
        q = t - TC; tl = wt("vir", "pular") + .1; tz = TF - .25; u = clamp((t - tl) / (tz - tl)); s = 2 * u - 1; up = 268 * (1 - abs(s) ** 2.2); x = lerp(52, 226, u); cy = 52 * ease(math.sin(pi * clamp(u)) * 1.1); cenario(tela, zcid, 0, 0, cy, t); nf = clamp((t - tl) / (wt("vir", "cinco") + .1 - tl)) * 25
        for i in range(25):
            yy = int(GY - 4 - (i + 1) * 8.8 + cy)
            if 0 <= yy < H: [tela.__setitem__((slice(yy, yy + 5), slice(xx, xx + 6)), hx("#FFF6C8" if i < nf else "#A86A3A")) for xx in (117, 128, 139)]
        placa(tela, f"{int(nf)} andares" if 0 else f"{int(nf)}", 196, GY - 9 - nf * 8.8 + cy, "#1B1020" if nf >= 25 else "#FFD23C", 1, "#FFD23C" if nf >= 25 else "#1E2A5A") if u > 0 else 0
        if nf >= 25: cole_c(tela, texto("ANDARES", PS, 8, "#FFFFFF", "#1B1020", 2, 2), 218, GY - 225 + cy + 24)
        S = Spr(); S.ponha(x, GY + 2 + cy - up, 23, lerp(-.3, .3, u) if 0 < u < 1 else 0, 0, -.9)
        gente(S, **(EMPE if u <= 0 else FESTA)); S.contorno(); S.cola(tela); cole_c(tela, texto("VOCÊ", PS, 8, "#FFD23C", "#1B1020", 2, 1), x, GY - 51 + cy - up + 2 * math.sin(t * 10))
        for i in range(1, 9):
            v = u - i * .03
            if 0 < v < 1: xx, yy = int(lerp(52, 226, v)), int(GY - 18 + cy - 268 * (1 - abs(2 * v - 1) ** 2.2)); 0 < yy < H - 3 and tela.__setitem__((slice(yy, yy + 3), slice(xx, xx + 3)), (255, 255, 255))
_n = Spr(80, 40); _n.M = skia.Matrix(); nuvem(type("N", (), {"p": _n.peca})(), 36, 20); NUV = _n.b
_f = Spr(40, 30); _f.ponha(20, 14, .56); pulga(_f, corpo=True); _f.contorno(); FANT = _f.b.copy(); FANT[..., :3] = (FANT[..., :3] * .45 + np.array(hx("#FFFFFF")) * .55).astype(np.uint8)
# ---------- final ----------
def final(t, tela):
    q = t - TF; g = eback(q / .35, 1.1); a = fundo(None, z1); esq = np.zeros((H, W, 3), np.uint8); cenario(esq, z1, 0, 40, 0, t); dr = raios(t, "#FFB43C", "#FFD25A", 200, 250).copy(); lin = 135 + (240 - _yy) * .16; d = int((1 - g) * 150); m = _xx < lin; esq = np.roll(esq, -d, 1); dr = np.roll(dr, d, 1); tela[:] = np.where(m[..., None], esq, dr); b = np.abs(_xx - lin) < 3; tela[b] = 255
    to, tp2 = wt("fim", "onça"), wt("fim", "pulga"); ko = 1 + .1 * max(0, 1 - abs(t - to - .15) / .25); kp = 1 + .12 * max(0, 1 - abs(t - tp2 - .15) / .25); S = Spr(); S.ponha(60 - d, 306, 70 * ko, 0, 0, 0); quad(S, ONCA, PARADO, cab=.07 * math.sin(t * 4), rabo=t * 5, pisca=1 if (t * 1.3) % 2 < .12 else 0); S.contorno(); S.cola(tela)
    S = Spr(); S.ponha(206 + d, 262 - 16 * abs(math.sin(t * 5)), 2.35 * kp); pulga(S, boca[int(t * 30)], 1 if (t * 1.1) % 2 < .1 else 0, t, True, .2, "sapeca"); S.contorno(); S.cola(tela)
    for L, n, x, c, tt in (("A", "ONÇA", 62, "#5BE07A", to), ("B", "PULGA", 205, "#FF5A7A", tp2)): k = eback((t - tt + .1) / .25) if t > tt - .1 else 0; cole_c(tela, texto(L, PS, 40, c, "#1B1020", 3, 4), x + (-d if L == "A" else d), 96, 1 + .15 * (t > tt) * abs(math.sin((t - tt) * 5)) * (t < tt + .7)); k > .02 and cole_c(tela, texto(n, PS, 16, "#FFFFFF", "#1B1020", 2, 3), x, 138, k)
    k = eback((q - .25) / .3)
    if k > .02: S = Spr(); S.ponha(137, 190, k); S.peca(pol(*[((27 if i % 2 else 19) * math.cos(i * pi / 9 + t), (27 if i % 2 else 19) * math.sin(i * pi / 9 + t)) for i in range(18)]), R("#E8262E"), k=2); S.contorno(); S.cola(tela); cole_c(tela, texto("VS", PS, 16, "#FFFFFF", "#5A0E1E", 1, 1), 138, 190)
    tela[418:444] = (tela[418:444] * .3).astype(np.uint8)
    for i, s in enumerate(CRED): b = texto(s, JE, 10, "#FFFFFF", "#1B1020", 0, 0); cola(tela, b, 135 - b.shape[1] / 2, 421 + i * 11)
CRED = ["Música: Pixelland / Hall of the Mountain King,", "Kevin MacLeod (CC BY 4.0)"]
# ---------- caixa de fala (RPG) ----------
BL = []
def quebra(ws, sz, mx): ln = [[]]; [ln.append([w]) if ln[-1] and tw(" ".join(x[0] for x in ln[-1] + [w]), JE, sz) > mx else ln[-1].append(w) for w in ws]; return ln
for k in I:
    ws = [(p, I[k] + a, I[k] + b) for p, a, b in WD[k]]; ws = sum([[w] if not w[0].startswith('porquinho-') else [('porquinho-', w[1], (w[1] + w[2]) / 2), (w[0][10:], (w[1] + w[2]) / 2, w[2])] for w in ws], []); fr = [[]]; bs = []; cabe = lambda q: len(quebra(q, 30, 176)) <= 2
    for w in ws: fr[-1].append(w); w[0][-1] in ".!?" and fr.append([])
    for f in fr:
        g = [[]]
        for w in f:
            if g[-1] and not cabe(g[-1] + [w]): g.append([])
            g[-1].append(w)
        for i in range(len(g) - 1, 0, -1):
            while len(g[i - 1]) > len(g[i]) + 1 and cabe([g[i - 1][-1]] + g[i]): g[i].insert(0, g[i - 1].pop())
        bs += [x for x in g if x]
    for i, b in enumerate(bs): BL.append((k, b, b[0][1] - .05, bs[i + 1][0][1] - .05 if i + 1 < len(bs) else I[k] + VD[k] + .22))
_t0 = CD[0] - .02; BL[:] = [(k, b, x, min(z_, _t0) if k == "chu" else z_) for k, b, x, z_ in BL]; BL.append(("chu", [(w, _t0 + i * .12, _t0 + i * .12 + .12) for i, w in enumerate("Comenta o seu chute antes!".split())], _t0, I["p1"] - .06))
BL[-2 if BL[-1][0] == 'chu' else -1] = (*BL[-2 if BL[-1][0] == 'chu' else -1][:3], DT + 1)
CX = None
def caixa(tela, t):
    global CX
    if CX is None:
        CX = np.zeros((72, 252, 4), np.uint8); CX[2:70, 0:252] = CX[0:72, 2:250] = (*hx("#0C1230"), 255); CX[3:67, 2:250] = (255, 255, 255, 255); CX[2:68, 4:248] = (255, 255, 255, 255); CX[5:65, 4:248] = (*hx("#23307A"), 255); CX[5:9, 4:248] = (*hx("#3446A0"), 255); CX[7:63, 6:62] = (*hx("#FFD23C"), 255); CX[9:61, 8:60] = (*hx("#7FD0F0"), 255); CX[45:61, 8:60] = (*hx("#6CC85A"), 255)
    y = 345; cola(tela, CX, 9, y); S = Spr(56, 52); hum = "sapeca" if t > I["chu"] else "feliz"; b = boca[min(len(boca) - 1, int(t * 30))]; S.ponha(28, 33 - 2 * b, 1.18); pulga(S, b, 1 if (t * .9 + 1) % 2.3 < .12 else 0, t, humor=hum); S.contorno(); cola(tela, S.b[:, 2:54], 17, y + 9)
    B_ = next((x for x in BL if x[2] <= t < x[3]), None)
    if B_:
        _, ws, a, _ = B_; sz = 30 if max(tw(w[0], JE, 30) for w in ws) <= 176 else 20; ln = quebra(ws, sz, 178); yy = y + 36 - (len(ln) - 1) * (13 if sz == 30 else 11)
        for i, l in enumerate(ln):
            x = 77
            for w, a0, b0 in l:
                if t >= a0 - .07: on = t < max(b0, a0 + .16); s = texto(w, JE, sz, "#FFD23C" if on else "#FFFFFF", "#0C1230", 1, 1); cap_ = texto("H", JE, sz, "#FFFFFF", "#0C1230", 1, 1).shape[0]; al = texto(w, JE, sz, "#FFFFFF", "#0C1230", 1, 1); cola(tela, s, x, yy + i * 26 - cap_ / 2 - sobe(w, sz) - (2 if on else 0))
                x += int(tw(w + " ", JE, sz))
_sb = {}
def sobe(w, sz):   # quanto a palavra passa acima da altura do H (acento), pra alinhar pela base
    if (w, sz) not in _sb:
        f = fonte(JE, sz); g = [f.getBounds([f.unicharToGlyph(ord(c))])[0].top() for c in w]; _sb[w, sz] = max(0, round(f.getBounds([f.unicharToGlyph(ord("H"))])[0].top() - min(g))) if min(g) < f.getBounds([f.unicharToGlyph(ord("H"))])[0].top() else -round(min(g) - f.getBounds([f.unicharToGlyph(ord("H"))])[0].top())
    return _sb[w, sz]
def iris(tela, r, cx, cy): m = (_xx - cx) ** 2 + (_yy - cy) ** 2 > r * r; tela[m] = hx("#1B1020")
LT = .42
def quadro(t):
    tela = np.zeros((H, W, 3), np.uint8); ordem = ["ini"] + KS + ["chu"]; ft = lambda k, x: abertura(t, tela, x) if k == "ini" else noite(t, tela, x) if k == "chu" else fase(t, k, tela, x)
    if t >= TF: final(t, tela)
    elif t >= TV: virada(t, tela)
    else:
        at = [k for k in ordem if k == "ini" or SEAM[k] - LT / 2 <= t][-1]
        if at != "ini" and t < SEAM[at] + LT / 2: q = ease((t - SEAM[at] + LT / 2) / LT); bx = lerp(W + 36, -36, q); an = ordem[ordem.index(at) - 1]; ft(an, bx - W if bx < W else 0) if bx > 0 else None; ft(at, max(bx, 0)) if bx < W else None; totem(tela, bx, Z[at]["rk"] if at in Z else 1)
        else: ft(at, 0)
    for tr, x, y in ((TV, 188, GY - 30), (TC, 52, GY - 16)):
        d = t - tr
        if -.14 < d < .3: iris(tela, max(0, (-d / .14) * 330 if d < 0 else eout(d / .3) * 330), *((150, 200) if d < 0 else (x, y)))
    caixa(tela, t); return tela
def img(t): return np.repeat(np.repeat(quadro(t), 4, 0), 4, 1)
if __name__ == "__main__":
    if sys.argv[1] == "folha":
        from PIL import Image; ts = [float(x) for x in sys.argv[2].split(",")]; w = int(os.environ.get("LW", 270)); cs = int(os.environ.get("COLS", 8)); h = w * 16 // 9; im = Image.new("RGB", (w * min(cs, len(ts)), h * -(-len(ts) // cs))); t0 = time.time()
        for j, t in enumerate(ts): im.paste(Image.fromarray(quadro(t)).resize((w, h), Image.NEAREST if w % 270 == 0 else Image.LANCZOS), (j % cs * w, j // cs * h))
        im.save(sys.argv[3]); print("s/quadro", round((time.time() - t0) / len(ts), 3))
    else:
        a, n = int(sys.argv[1]), int(sys.argv[2]); N = round(DT * 30); f = subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=1080:1920:flags=neighbor -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p p{a}.mp4".split(), stdin=subprocess.PIPE)
        for i in range(N * a // n, N * (a + 1) // n): f.stdin.write(quadro(i / 30).tobytes())
        f.stdin.close(); f.wait(); print("ok", a)
