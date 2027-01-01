import sys
from base import *
from dados import P, FASES, NQ, MAXP
from roteiro import S
import desenhos as DZ; raios = DZ.raios
DUR = json.load(open("durs.json")); VD = json.load(open("vdur.json")); WD = json.load(open("words.json"))
ST = [0]
for d in DUR: ST.append(ST[-1] + d)
FA = {1: ("#FF8A2B", "#FF9C48"), 2: ("#0B9C8E", "#1FB0A2"), 3: ("#6B35B5", "#7C48C6"), 4: ("#E9356B", "#F25484")}
AX, BX = 1040, 880          # divisória: topo → base
LA = [(-2400, -10), (AX, -10), (BX, H + 10), (-2400, H + 10)]; LB = [(AX, -10), (W + 2400, -10), (W + 2400, H + 10), (BX, H + 10)]
COR = {"a": RED, "b": BLUE}; ROT = {}
SC = {}
AVISO = {"aviao": "avião pioneiro, não o original", "carro": "carro antigo, não o de 1886", "whatsapp": "imagem ilustrativa", "youtube": "imagem ilustrativa", "samsung": "celular ilustrativo", "google": "imagem ilustrativa", "playstation": "controle atual", "telefone": "modelo do século 20", "fax": "aparelho moderno", "humano": "crânio de museu", "mamute": "modelo em tamanho real", "nintendo": "baralho ilustrativo", "titanic2": "ilustração", "iphone": "celular atual", "havaianas": "chinelo ilustrativo", "coca": "imagem ilustrativa", "radio": "rádio dos anos 1970", "tv": "TV de tubo", "titanic": "iceberg ilustrativo", "isqueiro": "isqueiro atual", "gravidade": "a maçã da história", "dino": "tiranossauro, em museu"}
def prep(k):
    SC.clear(); tp, x = S[k][:2]; ks = []
    if tp == "q": ks = [P[x]["a"]["m"], P[x]["b"]["m"]] + (["cleopatra"] if x == 26 else [])
    if tp == "r": ks = [P[x][P[x]["ok"]]["m"]]
    if tp == "gancho" and x: ks = GK[x][:2]
    if tp == "treta": ks = ["galinha", "ovo"]
    for m in ks:
        if not m.startswith("d:") and MI[m]["tipo"] == "v": SC[m] = Vid(m, 0 if tp != "gancho" else .5)
def still(m):
    p = f"thumbs/{m}.jpg"
    if not os.path.exists(p):
        os.makedirs("thumbs", exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "2", "-i", f"midia/{m}.mp4", "-frames:v", "1", "-vf", "scale=960:-1", "-q:v", "3", p], check=True)
    return img(p)
def midia(c, m, t, ox=0., z=1., desce=0):
    """desenha a mídia cobrindo 1920x1080, deslocada ox"""
    if m.startswith("d:"):
        c.save(); c.translate(ox, 0); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2); c.clipRect(skia.Rect.MakeWH(W, H)); DZ.D[m[2:]](c, t); c.restore(); return
    v = MI[m]; im = (SC[m].frame(int(round(t * FPS))) if m in SC else None) if v["tipo"] == "v" else img("midia/" + os.path.basename(v["arquivo"]))
    if im is None: im = still(m)
    s = max(W / im.width(), H / im.height()) * z * (1 + (.012 if v["tipo"] == "f" else .004) * t); w, h = im.width() * s, im.height() * s
    fx, fy = v["cx"], v["cy"]; x = ox + (W - w) * fx; y = (H - h) * fy
    if desce:      # desce o assunto para o título não tapar o rosto; o céu é esticado em cima
        y += desce; c.drawImageRect(im, skia.Rect.MakeXYWH(0, 0, im.width(), 6), skia.Rect.MakeXYWH(x, 0, w, y + 3), SMP, skia.Paint())
    c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), SMP)
DESCE = {"cristo": 290}
def foco(m): return .5 if m.startswith("d:") else MI[m]["cx"]
def metade(c, lado, m, t, dx=0.):
    c.save(); c.translate(dx, 0); c.clipPath(path(LA if lado == "a" else LB), True); cx = foco(m)
    ox = cl(490 - cx * W, AX - W, 0) if lado == "a" else cl(1440 - cx * W, 0, BX)
    midia(c, m, t, ox); grad(c, 0, 560, 0, H, INK, 0, INK, 190); grad(c, 0, 0, 0, 200, INK, 150, INK, 0, skia.Rect.MakeWH(W, 200)); c.restore()
def placa(c, x, y, s, col, e, mw=640, sz=104):
    if e <= .02: return
    z = fitsz(s, "b", sz, mw - 70); w = max(tw(s, "b", z) + 84, 260)
    with At(c, x, y, e): rr(c, -w / 2, -72, w, 144, 30, col, ow=10, sh=12); text(c, s, 0, 0, "b", z, "#FFFFFF", out=INK, ow=7)
def hud(c, i, t, feito):
    rr(c, 32, 30, 236, 64, 18, CREAM, ow=7, sh=6); text(c, "RANKEADO", 150, 62, "b", 42)
    g = 29; x0 = 560 - 0
    for j, p in enumerate(P):
        x = 300 + j * 26.5; on = j < feito; cur = j == i and not on; r = 10 if on else (11 if cur else 6)
        with At(c, x + 10, 62 - (6 * abs(math.sin(t * 4)) if cur else 0)): oval(c, 0, 0, r * .86 + 4, r + 4, INK); oval(c, 0, 0, r * .86, r, SUN if on else (RED if cur else "#FFFFFF"), a=255 if on or cur else 170)
    rr(c, 1086, 30, 176, 64, 18, INK); text(c, f"{i + 1} / {NQ}", 1174, 62, "b", 42, CREAM)
    for j, (n, a, b2) in enumerate((("TIME OVO", CREAM, INK), ("TIME GALINHA", "#C9552B", "#FFFFFF"))): w = (270, 320)[j]; x = (1290, 1572)[j]; rr(c, x, 30, w, 64, 18, a, ow=7, sh=6); text(c, n, x + w / 2, 62, "b", 42, b2)
def faixa_topo(c, s, t, y=158, col=INK, fg=CREAM, sz=50):
    e = bk(t / .35)
    if e > .02:
        w = tw(s, "b", sz) + 70
        with At(c, W / 2, y, e, 0): rr(c, -w / 2, -42, w, 84, 24, col, ow=6, oc=CREAM); text(c, s, 0, 0, "b", sz, fg)
def relogio_ovo(c, x, y, t, T):
    r = cl(T - t, 0, T); n = max(1, math.ceil(r - 1e-6)); hot = n <= 2; fr = t % 1; k = 1 + .16 * (1 - ez(fr / .3))
    with At(c, x, y, k, math.sin(t * (34 if hot else 9)) * (5 if hot else 2)):
        q = ovo_path(122, 300); c.save(); c.translate(8, 168); c.drawPath(q, pt(INK)); c.restore(); c.save(); c.translate(0, 152); c.drawPath(q, pt("#FFD0C4" if hot else CREAM)); c.drawPath(q, pt(INK, 255, True, 12)); rachadura(c, t / T, 0, -292, 9); c.restore()
        text(c, str(n), 0, 24, "b", 190, RED if hot else INK, out=CREAM, ow=8)
    if hot: c.drawRect(skia.Rect.MakeWH(W, H), pt(RED, 150 * (1 - fr), True, 40))
def ou(c, x, y, e, t):
    if e > .02:
        with At(c, x, y, e * (1 + .04 * math.sin(t * 6)), -6): c.drawCircle(6, 12, 92, pt(INK)); oval(c, 0, 0, 90, 90, SUN, 11); text(c, "OU", 0, 0, "b", 92, INK)
def divisoria(c, dx=0): c.drawLine(AX + dx, -10, BX + dx, H + 10, pt(INK, 255, True, 34)); c.drawLine(AX + dx, -10, BX + dx, H + 10, pt(CREAM, 255, True, 18))
def cortina(c, u, col, entra):
    """casca de ovo: dois lados em zigue-zague fecham/abrem"""
    u = io(u); d = (1 - u) * (H / 2 + 90) if entra else u * (H / 2 + 90)
    for s in (-1, 1):
        ps = [(-20, H / 2 + s * 1200), (-20, H / 2)] + [(i * 120, H / 2 + (46 if i % 2 else -46)) for i in range(17)] + [(W + 20, H / 2), (W + 20, H / 2 + s * 1200)]
        ps = [(x, y + s * d) for x, y in ps]; c.drawPath(path(ps), pt(CREAM if s < 0 else col)); c.drawPath(path(ps), pt(INK, 255, True, 12))
def tpal(k, alvo, pad=0.):
    """instante em que a palavra-alvo é falada"""
    for w in WD[k]:
        if w[0].lower().strip(".,!?:").startswith(alvo): return w[1] + VOFF
    return pad
def t_ou(k):
    a = [w[2] for w in WD[k] if w[0].lower().strip(".,!?") == "ou"]; return (a[-1] if a else VD[k] * .5) + VOFF - .08
GK = {1: ("tubarao", "arvore", "TUBARÃO", "ÁRVORE"), 2: ("fax", "telefone", "FAX", "TELEFONE"), 3: ("d:santos", "titanic2", "SANTOS", "TITANIC")}
TOPO = {26: "CLEÓPATRA VIVEU MAIS PERTO DE QUÊ?", 27: "MESMO DIA: O QUE ACONTECEU PRIMEIRO?", 28: "A BRIGA FINAL · VALE 2 PONTOS"}
TOPO.update({j: "MESMO ANO: QUAL VEIO PRIMEIRO?" for j in (23, 24, 25)}); TOPO.update({j: "RELÂMPAGO: 3 SEGUNDOS!" for j in (13, 14, 15)})
PLACAS = ["", "EU!", "DUVIDO", "SEI NÃO", "CÓ?!", "HUMPF", "FUI EU", "MENTIRA", "CÓÓÓ!"]
def sortea(x): return random.Random(x * 7 + 3)
def cena(k):
    tp, x, fala, _ = S[k]; D = DUR[k]; g0 = ST[k]
    if tp == "q":
        p = P[x]; fs = p["fase"]; T0 = VD[k] + .30; tb = t_ou(k); tm = p["timer"]
        ta = tpal(k, "construção", 2.) if x == 26 else (tpal(k, "fundação", 1.) if x == 27 else (tpal(k, "ovo", 2.) if x == 28 else .14))
        intro = x == 26; ti = ta - .35 if intro else 0
        def fn(c, t):
            DZ.BOCA = boca(k, t) if x == 28 else 0; c.drawColor(C(FA[fs][0])); r = t - T0
            if intro and t < ti + .45:
                midia(c, "cleopatra", t, 0, 1.03); grad(c, 0, 500, 0, H, INK, 0, INK, 200); placa(c, 1120, 850, "CLEÓPATRA", FA[4][0], bk((t - .2) / .35), 900, 170); text(c, "a rainha do Egito", 1120, 975, "t", 54, CREAM) if t > .7 else None
            tt = t - ti
            if tt >= 0:
                e = ez(tt / .32); sh = 14 * math.sin(tt * 70) * max(0, 1 - abs(tt - .36) / .2) if tt > .25 else 0
                metade(c, "a", p["a"]["m"], t if not intro else tt, -(1 - e) * 1150 + sh); metade(c, "b", p["b"]["m"], t if not intro else tt, (1 - e) * 1150 + sh)
                if e > .97: divisoria(c, sh)
            hud(c, x, t, x); faixa_topo(c, TOPO.get(x, "QUAL VEIO PRIMEIRO?"), t - .1, col=INK if x not in TOPO else FA[fs][0])
            md = ("feliz" if r < 0 else ("tenso" if r > tm - 2 else "pensa")); rd = sortea(x); gm = "brava" if x % 3 else ("choque" if r > tm - 2 else "feliz")
            if x != 28:
              ovo(c, 150, 1056, .84, t + g0, md, boca(k, t), (.8, -.5) if r < 0 else (math.sin(t * 2.2), -.3), "aponta" if r < 0 else "queixo")
              galinha(c, 1772, 1056, .84, t + g0, gm, (math.sin(t * 1.7 + 2), -.4), "idle" if r < 0 else "cintura", bico=abs(math.sin(t * 9)) if 0 < r < .7 else 0)
            if tt >= 0:
                wb = math.sin(t * 3) * 1.2 if r > 0 else 0
                for lado, xx, e0 in (("a", 590, bk((t - ta) / .3, 2.4)), ("b", 1330, bk((t - tb) / .3, 2.4))):
                    d = p[lado]; placa(c, xx, 868 + 4 * math.sin(t * 2.6 + (lado == "b")), d["nome"], COR[lado], e0, 660)
                if r < 0: ou(c, 960, 540, bk((t - tb + .15) / .25, 3), t)
                else: relogio_ovo(c, 960, 520, r, tm)
        return fn
    if tp == "r":
        p = P[x]; fs = p["fase"]; lw = p["ok"]; ll = "b" if lw == "a" else "a"; A_, B_ = p[lw], p[ll]; mw = A_["m"]; T1 = max(2.0, min(VD[k] * .42, 3.1)); T2 = max(T1 + 1.5, VD[k] * .72)
        if x == 28: mw = "d:ninho"
        perto = x == 26
        def fn(c, t):
            u = io(t / .42); dx = (1 if lw == "a" else -1) * u * 1250; cx = foco(mw)
            ox0 = (cl(490 - cx * W, AX - W, 0) if lw == "a" else cl(1440 - cx * W, 0, BX)); c.drawColor(C(FA[fs][0]))
            c.save(); z = path([(a + dx, b) for a, b in (LA if lw == "a" else LB)]); 
            if u < 1: c.clipPath(z, True)
            midia(c, mw, t, max(ox0 * (1 - u), min(0, AX + dx - W)) if lw == "a" else min(ox0 * (1 - u), max(0, BX + dx)), 1., DESCE.get(mw, 0) * u); grad(c, 0, 420, 0, H, INK, 0, INK, (40 if x == 28 else 90) if mw.startswith("d:") else 215); grad(c, 0, 0, 0, 420, INK, 150, INK, 0, skia.Rect.MakeWH(W, 420)); c.restore()
            if u < 1:       # o perdedor sai empurrado
                c.save(); c.translate(dx, 0); c.clipPath(path(LB if lw == "a" else LA), True); raios(c, t, "#5A4B78", "#675787"); c.restore(); divisoria(c, dx)
            if t < .1: c.drawRect(skia.Rect.MakeWH(W, H), pt("#FFFFFF", 190 * (1 - t / .1)))
            if t < 2.6: confete(c, t)
            hud(c, x, t, x + 1)
            # nome do vencedor: grande, depois sobe
            v = io((t - T1 + .2) / .45); nm = A_["nome"]; z0 = fitsz(nm, "b", 220, 1280)
            e = bk((t - .08) / .3, 2.8)
            if e > .02:
                with At(c, 960, 228, e * (.86 - .2 * v) * (1 + .012 * math.sin(t * 5)), -2.5 * (1 - v)):
                    text(c, nm, 0, 0, "b", z0, SUN, out=INK, ow=17)
                xp = 1330 if perto else 620; ep = bk((t - .3) / .3, 2.6)
                with At(c, xp, 505, max(ep, 1e-3) * (1 - io((t - T1) / .25)) * .8, -3):
                    if t < T1 + .25 and ep > .02: c.translate(0, -176); w = tw("VEIO PRIMEIRO!" if not perto else "MAIS PERTO!", "b", 66) + 70; rr(c, -w / 2, 130, w, 92, 26, GREEN, ow=8, sh=8); text(c, "VEIO PRIMEIRO!" if not perto else "MAIS PERTO!", 0, 176, "b", 66, "#FFFFFF")
            # etiqueta de ano: centro → alfinete esquerdo
            ea = bk((t - (.55 if x != 28 else 1.7)) / .35)
            xa, ya, sa = (1360 - 30 * (1 - v) if perto else 560 + 60 * (1 - v)), 710, .92 - .16 * v
            YB = 905
            vb = ez((t - T1) / .45)
            if vb > 0:      # fita do tempo
                x0, x1 = 360, 1560; rr(c, 960 - 620 * vb, YB - 26, 1240 * vb, 52, 26, INK, ow=6, oc=CREAM)
                c.save(); c.clipRect(skia.Rect.MakeXYWH(960 - 610 * vb, YB - 22, 1220 * vb, 44)); off = (t * 30) % 40
                for i in range(33): hh = 20 if i % 4 == 0 else 10; c.drawLine(340 + i * 40 - off, YB - hh / 2, 340 + i * 40 - off, YB + hh / 2, pt(CREAM, 150, True, 4))
                c.restore(); ug = io((t - T1 - .35) / .6)
                if ug > 0: c.drawLine(560, YB, 560 + 800 * ug, YB, pt(SUN, 255, True, 18))
                for xx, col, on in ((560, RED if perto else GREEN, 1), (1360, GREEN if perto else RED, ug > .95)):
                    if on: oval(c, xx, YB, 24, 24, col, 7)
                if perto and ug > .55:
                    oval(c, 1000, YB, 24, 24, FA[4][0], 7)
                    with At(c, 1000, 790, bk((ug - .55) / .3)): rr(c, -150, -58, 300, 104, 22, FA[4][0], ow=8, sh=8); text(c, "CLEÓPATRA", 0, -22, "b", 50, "#FFFFFF"); text(c, "69 a 30 a.C.", 0, 22, "t", 32, "#FFFFFF")
                    if ug > .9: text(c, "uns 2.500 anos", 780, YB - 46, "t", 34, CREAM, "c", INK, 5); text(c, "uns 2.050", 1180, YB - 46, "t", 34, CREAM, "c", INK, 5)
                eg = bk((t - T1 - .7) / .3, 2.6)
                if eg > .02:
                    s = p["dif"].upper(); z = fitsz(s, "b", 64, 900); w = tw(s, "b", z) + 64
                    with At(c, 960, YB + 88, eg): rr(c, -w / 2, -44, w, 88, 26, SUN, ow=8, sh=9); text(c, s, 0, 0, "b", z, INK)
            if ea > .02:
                fl = cl((t - .55) / .7); an = A_["ano"]; dig = "".join(ch if not ch.isdigit() or fl >= (j + 1) / len(an) else (str((int(t * 28) + j * 3) % 10) if j >= len(an.split()[0]) - 2 and j < len(an.split()[0]) else ch) for j, ch in enumerate(an)); z = fitsz(an, "b", 210, 550); w = max(tw(an, "b", z), 420) + 90
                mk = A_["marco"]
                with At(c, xa, ya, ea * sa, 2 * (1 - v)): rr(c, -w / 2, -140, w, 280, 36, CREAM, ow=11, sh=14); text(c, dig, 0, -34, "b", z, GREEN); text(c, mk, 0, 86, "t", fitsz(mk, "t", 54, w - 60), INK)
            eb = bk((t - T1 - .35) / .35)
            XP = 560 if perto else 1360
            if eb > .02:    # foto do perdedor + ano dele
                m = B_["m"]; an = B_["ano"]; z = fitsz(an, "b", 96, 400); w = max(tw(an, "b", z), 250) + 56; pol = t < T2 + 9
                with At(c, XP, 540 if perto else 560, eb, 4 + math.sin(t * 1.6)):
                    rr(c, -235, -225, 470, 340, 10, "#FFFFFF", ow=8, sh=14); c.save(); c.clipRect(skia.Rect.MakeXYWH(-215, -205, 430, 248)); c.translate(-215, -205)
                    if m.startswith("d:") and x != 28: c.scale(430 / W, 430 / W); DZ.D[m[2:]](c, t)
                    else: im = still("galinha" if x == 28 else m) if (x == 28 or MI[m]["tipo"] == "v") else img("midia/" + MI[m]["arquivo"].split("/")[-1]); s = max(430 / im.width(), 248 / im.height()); c.drawImageRect(im, skia.Rect.MakeXYWH((430 - im.width() * s) * (.5 if x == 28 else foco(m)), (248 - im.height() * s) * .5, im.width() * s, im.height() * s), SMP)
                    c.restore(); text(c, B_["nome"], 0, 80, "b", fitsz(B_["nome"], "b", 54, 420), INK)
                with At(c, XP, 735 if perto else 765, eb, -2): mk = B_["marco"]; w = max(w, 430); rr(c, -w / 2, -72, w, 150, 26, CREAM, ow=9, sh=10); text(c, an, 0, -24, "b", z, RED); text(c, mk, 0, 44, "t", fitsz(mk, "t", 34, w - 40), INK)
            en = bk((t - T2) / .35)
            if en > .02 and not perto:
                s = p["nota"]; z = fitsz(s, "t", 50, 830); w = tw(s, "t", z) + 80
                with At(c, 625 if x != 5 else 530, 430, en, -2): rr(c, -w / 2, -46, w, 92, 24, INK, ow=6, oc=SUN); text(c, s, 0, 0, "t", z, CREAM)
            av = AVISO.get(mw)
            if av and t > .5: text(c, av, W - 36, 134, "t", 36, CREAM, "r", INK, 4)
            ovo(c, 150, 1056, .84, t + g0 if t > 2.3 else t, "festa" if t < 2.3 else "feliz", boca(k, t), (.8, -.4), "alto" if t < 1.6 else ("aponta" if t < T2 + .8 else "abre"))
            pl = PLACAS[x % 9] if (x % 2 == 0 and T1 + .6 < t) else None
            galinha(c, 1772 if not pl else 1690, 1056, .84 if not pl else .8, t + g0, "choque" if t < 1.4 else ("brava" if x % 3 else "feliz"), (-.6, -.5), "cintura" if t > 1.4 else "alto", placa=pl, bico=abs(math.sin(t * 11)) if t < 1 else 0)
            if t > D - .24 and k + 1 < len(S): cortina(c, (t - D + .24) / .24, FA[S[k + 1][0] == "q" and P[S[k + 1][1]]["fase"] or min(4, fs + (S[k + 1][0] == "fase"))][0], True)
        return fn
    if tp == "gancho":
        def fn(c, t):
            if x == 0:
                c.save(); c.clipPath(path(LA), True); raios(c, t, "#FFB92E", "#FFC957", 480, 620); c.restore(); c.save(); c.clipPath(path(LB), True); raios(c, t, "#E0473A", "#EA5C4F", 1440, 620); c.restore(); divisoria(c)
                lo = math.sin(t * 2.4) * 16; z = 1 + .02 * t
                ovo(c, 470 + 30 * ez(t / 1.2), 985, 1.95 * z, t, "bravo" if t < 2.3 else "sapeca", boca(k, t), (1, 0), "cintura", lo * .2); galinha(c, 1470 - 30 * ez(t / 1.2), 985, 1.9 * z, t, "brava2", (-1, .1), "cintura", -lo * .2, bico=abs(math.sin(t * 8)) if t > 1.2 else 0)
                with At(c, 960, 140, 1 + .05 * max(0, 1 - t / .3), -2): text(c, "QUEM VEIO PRIMEIRO?", 0, 0, "b", 168, "#FFFFFF", out=INK, ow=17)
                for s, xx, al in (("OVO", 380, "ovo"), ("GALINHA", 1550, "galinha")): placa(c, xx, 975, s, COR["a"] if xx < 900 else COR["b"], bk((t - tpal(k, al, .8)) / .25, 3), 620, 120)
                e = bk((t - tpal(k, "ciência", 2.6)) / .3, 2.6)
                if e > .02:
                    with At(c, 960, 790, e, 4): rr(c, -310, -72, 620, 144, 36, GREEN, ow=10, sh=12); text(c, "TEM RESPOSTA!", 0, 0, "b", 84, "#FFFFFF")
                return
            a, b, na, nb = GK[x]; e = ez(t / .22); metade(c, "a", a, t, -(1 - e) * 1100); metade(c, "b", b, t, (1 - e) * 1100); divisoria(c) if e > .95 else None
            tb = t_ou(k); placa(c, 480, 830, na, COR["a"], bk((t - .12) / .25, 3), 760, 150); placa(c, 1430, 830, nb, COR["b"], bk((t - tb) / .25, 3), 760, 150); ou(c, 960, 480, bk((t - tb + .12) / .2, 3), t)
            if x == 3:
                e = bk((t - tpal(k, "mesmo", 2.5)) / .3, 2.6)
                if e > .02:
                    with At(c, 960, 190, e, -3): text(c, "NO MESMO DIA!", 0, 0, "b", 190, SUN, out=INK, ow=18)
        return fn
    if tp == "ola":
        tg = tpal(k, "essa", 1.6); tf = tpal(k, "briga", 3)
        def fn(c, t):
            raios(c, t, *FA[1], 960, 640); c.drawRect(skia.Rect.MakeXYWH(0, 980, W, 100), pt(INK)); u = bk((t - tg + .1) / .4, 1.4)
            br = t > tf
            ovo(c, 560 + (60 if br else 0), 985, 1.6, t, "bravo" if br else "feliz", boca(k, t), (1, 0) if t > tg else (.2, 0), "tchau" if t < tg else ("cintura" if br else "abre"), 5 if br else 0); galinha(c, 1380 + 900 * (1 - u) - (60 if br else 0), 985, 1.55, t, "brava2" if br else "brava", (-1, 0), "cintura", -5 if br else 0, bico=abs(math.sin(t * 9)) if br else 0)
            placa(c, 560, 210, "OVO", RED, bk((t - .5) / .3, 2.5), 700, 150); placa(c, 1380, 210, "GALINHA", BLUE, bk((t - tg - .4) / .3, 2.5), 760, 150)
            if br:
                for i in range(3): a = t * 9 + i * 2.1; r_ = 60 + 20 * math.sin(t * 13 + i); text(c, "!?#"[i], 970 + r_ * 1.3 * math.cos(a), 560 + r_ * math.sin(a), "b", 110, SUN, out=INK, ow=10)
            th = tpal(k, "hoje", 6); e = bk((t - th) / .3, 2.6)
            if e > .02:
                with At(c, 970, 900, e, -3): text(c, "HOJE ACABA!", 0, 0, "b", 200, "#FFFFFF", out=INK, ow=17)
            if t > D - .24: cortina(c, (t - D + .24) / .24, FA[2][0], True)
        return fn
    if tp == "regras":
        it = [(tpal(k, "vinte", 4), "29 DUELOS", "#FFFFFF"), (tpal(k, "primeiro", 6), "QUAL VEIO PRIMEIRO?", SUN), (tpal(k, "acertou", 7), "ACERTOU: 1 PONTO", "#7BE6AE"), (tpal(k, "bônus", 8), "NO BÔNUS: 2 PONTOS", "#FF9FBC"), (tpal(k, "perder", 10), "PERDEU: PAGA O LANCHE", "#FFB37A")]
        t1, t2 = tpal(k, "time", 2), tpal(k, "outro", 3); tl = tpal(k, "menos", 11)
        def fn(c, t):
            raios(c, t, *FA[2], 960, 700); c.drawRect(skia.Rect.MakeXYWH(0, 990, W, 90), pt(INK))
            ovo(c, 250, 995, 1.35, t + g0, "feliz" if t < tl else "tenso", boca(k, t), (.8, 0), "abre" if t < tl else "queixo"); galinha(c, 1670, 995, 1.35, t + g0, "feliz" if t < tl else "festa", (-.8, 0), "cintura")
            for n, s, xx, t0, co in (("JOGADOR 1", "TIME OVO", 480, t1, CREAM), ("JOGADOR 2", "TIME GALINHA", 1440, t2, "#C9552B")):
                e = bk((t - t0) / .32)
                if e > .02:
                    with At(c, xx, 150, e, 1.4 * math.sin(t * 2.4)): rr(c, -340, -96, 680, 192, 38, co, ow=11, sh=13); text(c, n, 0, -48, "t", 48, INK if co == CREAM else CREAM); text(c, s, 0, 30, "b", fitsz(s, "b", 104, 600), INK if co == CREAM else "#FFFFFF")
            for j, (t0, s, col) in enumerate(it):
                e = bk((t - t0) / .3)
                if e > .02:
                    with At(c, 960, 340 + j * 132, e): rr(c, -440, -54, 880, 108, 28, col, ow=9, sh=10); text(c, s, 0, 0, "b", fitsz(s, "b", 74, 820), INK)
            if t < .24: cortina(c, t / .24, FA[2][0], False)
            if t > D - .24: cortina(c, (t - D + .24) / .24, FA[1][0], True)
        return fn
    if tp == "fase":
        nome, dif = FASES[x]; nq = sum(p["fase"] == x for p in P)
        def fn(c, t):
            raios(c, t * 2.5, *FA[x], 960, 760, 18); off = t * 420        # os dois correm numa esteira do tempo
            c.drawRect(skia.Rect.MakeXYWH(0, 900, W, 180), pt(INK)); c.drawRect(skia.Rect.MakeXYWH(0, 900, W, 14), pt(CREAM))
            for i in range(16): xx = (i * 180 - off) % 2880 - 200; c.drawLine(xx, 914, xx, 914 + (56 if i % 2 else 32), pt(CREAM, 190, True, 8)); (text(c, ["1500 a.C.", "1096", "1843", "1930", "1969", "1994", "2020", ""][(i // 2) % 8], xx, 1020, "b", 54, SUN) if i % 2 else None)
            hp = abs(math.sin(t * 11)) * 26; ovo(c, 1075, 905 - hp, 1.15, t, "feliz", boca(k, t), (.8, -.1), "alto" if int(t * 5) % 2 else "abre", 9); galinha(c, 1610, 905 - abs(math.cos(t * 11)) * 26, 1.15, t, "brava", (1, 0), "alto", -9, flip=-1, bico=abs(math.sin(t * 9)))
            with At(c, 640, 290, bk(t / .32, 2.6), -4): text(c, nome, 0, 0, "b", fitsz(nome, "b", 230, 1100), "#FFFFFF", out=INK, ow=19)
            with At(c, 560, 520, bk((t - .28) / .3), 2): w = tw(dif, "b", 84) + 90; rr(c, -w / 2, -62, w, 124, 34, SUN, ow=10, sh=11); text(c, dif, 0, 0, "b", 84, INK)
            with At(c, 560, 690, bk((t - .5) / .3)): text(c, f"{nq} duelos", 0, 0, "t", 78, CREAM, out=INK, ow=7)
            if t < .24: cortina(c, t / .24, FA[x][0], False)
            if t > D - .24: cortina(c, (t - D + .24) / .24, FA[x][0], True)
        return fn
    if tp == "meio":
        fs = P[x]["fase"]
        def fn(c, t):
            if x == 13:
                raios(c, t * 8, "#2D4BFF", "#4A67FF", 960, 540, 20)
                for sx in (-1, 1):
                    with At(c, 960 + sx * 730, 420, bk(t / .3) * (1 + .06 * math.sin(t * 9)), sx * 10): q = [(20, -260), (-110, 40), (-10, 40), (-50, 270), (120, -50), (15, -50), (80, -260)]; poly(c, [(a + 10, b + 16) for a, b in q], pt(INK)); poly(c, q, pt(SUN)); poly(c, q, pt(INK, 255, True, 12))
                with At(c, 960 + 7 * math.sin(t * 40) * max(0, 1 - t), 250, bk(t / .3, 3), -3): text(c, "RELÂMPAGO", 0, 0, "b", 250, SUN, out=INK, ow=20)
                ovo(c, 780, 1040, 1.25, t, "tenso", boca(k, t), (0, 0), "alto"); galinha(c, 1170, 1040, 1.2, t, "choque", (-.5, 0), "alto")
                with At(c, 960, 470, bk((t - tpal(k, "três", 1)) / .3)): rr(c, -470, -66, 940, 132, 34, CREAM, ow=9, sh=11); text(c, "3 PERGUNTAS · 3 SEGUNDOS", 0, 0, "b", 74, INK)
            elif x == 23:
                raios(c, t * 2, *FA[3], 960, 600); tm = tpal(k, "mesmo", 3)
                for j, a in enumerate(("18", "19", "20")):
                    e = bk((t - .9 - .3 * j) / .3)
                    if e > .02:
                        with At(c, 420 + j * 540, 560, e, 2 * math.sin(t * 2 + j)): rr(c, -220, -140, 440, 280, 34, CREAM, ow=11, sh=14); c.drawRect(skia.Rect.MakeXYWH(-215, -136, 430, 54), pt([RED, GREEN, BLUE][j])); text(c, a + "??", 0, 28, "b", 160, INK)
                with At(c, 960, 210, bk((t - .05) / .3, 2.6), -2): text(c, "NO MESMO ANO!" if t > tm else "ATENÇÃO!", 0, 0, "b", 210, SUN, out=INK, ow=19)
                ovo(c, 690, 1060, .88, t, "sapeca", boca(k, t), (.5, -.6), "abre"); galinha(c, 1240, 1060, .86, t, "choque", (-.6, -.6), "cintura")
            elif x == 27:
                ceu = (DZ.ceu(c, "#101B45", "#2C5C86")); t1 = tpal(k, "catorze", 1.2); r0 = random.Random(3)
                for j in range(90): c.drawCircle(r0.random() * W, r0.random() * 560, 1.5 + 2 * r0.random(), pt("#FFFFFF", 70 + 130 * abs(math.sin(t * 1.5 + j))))
                c.drawRect(skia.Rect.MakeXYWH(0, 800, W, 300), pt("#123A5C")); poly(c, [(1320, 810), (1420, 560), (1500, 620), (1590, 430), (1700, 640), (1790, 810)], pt("#DDF2FF")); poly(c, [(1590, 430), (1700, 640), (1790, 810), (1600, 810)], pt("#A9D3EE")); poly(c, [(1320, 810), (1420, 560), (1500, 620), (1590, 430), (1700, 640), (1790, 810)], pt(INK, 255, True, 11))
                for j in range(5): [c.drawLine(i * 210 + (t * (20 + j * 4) + j * 70) % 210 - 210, 840 + j * 52, i * 210 + (t * (20 + j * 4) + j * 70) % 210 - 120, 840 + j * 52, pt("#5FA3C9", 200, True, 7)) for i in range(12)]
                e = bk((t - t1) / .35)
                if e > .02:
                    with At(c, 900, 560, e, -3 + math.sin(t * 2)): rr(c, -270, -290, 540, 580, 30, CREAM, ow=12, sh=18); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-264, -284, 528, 568), 26, 26), True); c.drawRect(skia.Rect.MakeXYWH(-270, -290, 540, 140), pt(RED)); c.restore(); text(c, "ABRIL", 0, -216, "b", 110, "#FFFFFF"); text(c, "14", 0, 20, "b", 330, INK); text(c, "1912", 0, 215, "b", 100, RED)
                e = bk((t - tpal(k, "mesmo", 5)) / .3, 2.6)
                if e > .02:
                    with At(c, 960, 140, e, -3): text(c, "NO MESMO DIA!", 0, 0, "b", 190, SUN, out=INK, ow=19)
                ovo(c, 260, 1040, 1.15, t, "tenso", boca(k, t), (.9, -.3), "queixo")
            else:
                c.drawColor(C("#150D2A")); z = io(t / 1.4)
                for xx, a in ((480, 1), (1440, -1)): poly(c, [(xx - 60, -20), (xx + 60, -20), (xx + 380, 1000), (xx - 380, 1000)], pt(SUN, 50 + 20 * math.sin(t * 5 + xx))); oval(c, xx, 985, 380, 60, SUN, a=60)
                ovo(c, 480 + 60 * z, 990, 1.75 + .1 * z, t, "bravo", boca(k, t), (1, 0), "cintura"); galinha(c, 1440 - 60 * z, 990, 1.7 + .1 * z, t, "brava2", (-1, 0), "cintura", bico=abs(math.sin(t * 9)) if t > 1.2 else 0)
                with At(c, 960, 130, bk((t - .2) / .3, 2.6), -2): text(c, "A BRIGA FINAL", 0, 0, "b", 190, "#FFFFFF", out=RED, ow=16)
            if t < .24: cortina(c, t / .24, FA[fs][0], False)
            if t > D - .24: cortina(c, (t - D + .24) / .24, FA[fs][0], True)
        return fn
    if tp == "treta":
        tq = tpal(k, "galinha", 2.5); ta = tpal(k, "aí", 3); te = tpal(k, "mas", 2.)
        def fn(c, t):
            if t < ta: (raios(c, t, *FA[4], 960, 600), ovo(c, 960, 1000, 2.0, t, "tenso", boca(k, t), (.3, 0), "abre")) if t < te else midia(c, "ovo" if t < te + 1.3 else "galinha", t, 0, 1.02); (grad(c, 0, 500, 0, H, INK, 0, INK, 210), placa(c, 960, 880, "E O PRIMEIRO OVO DE GALINHA?", FA[4][0], bk((t - te - .2) / .3), 1500, 110)) if t >= te else None
            else:
                u = t - ta; raios(c, t, *FA[4], 960, 600); c.drawRect(skia.Rect.MakeXYWH(0, 980, W, 100), pt(INK))
                with At(c, 960, 620, bk(u / .3) * (1 + .03 * math.sin(t * 20)), 5 * math.sin(t * 9)):       # nuvem de briga
                    for i in range(12): a = i * math.pi / 6; oval(c, 330 * math.cos(a), 220 * math.sin(a), 130, 120, CREAM, 10)
                    oval(c, 0, 0, 340, 230, CREAM)
                    for i in range(6): a = t * 7 + i * 1.05; text(c, "!*?#!*"[i], 240 * math.cos(a), 150 * math.sin(a), "b", 130, [RED, BLUE, SUN][i % 3], out=INK, ow=9)
                a = math.sin(t * 9); ovo(c, 480, 985, 1.15, t, "bravo", boca(k, t), (1, 0), "alto", 10 * a); galinha(c, 1440, 985, 1.15, t, "brava2", (-1, 0), "alto", -10 * a, bico=abs(a))
                with At(c, 960, 170, bk((u - .2) / .3, 2.6), -3): text(c, "A BRIGA CONTINUA!", 0, 0, "b", 190, SUN, out=INK, ow=19)
            if t < .24: cortina(c, t / .24, FA[4][0], False)
            if t > D - .24: cortina(c, (t - D + .24) / .24, FA[1][0], True)
        return fn
    if tp == "fim":
        cr = json.load(open("musica.json"))["credito"]; tc = tpal(k, "comenta", 3); tt_ = tpal(k, "time", 5); ts = tpal(k, "sábado", 7); E0 = D - 6.6
        def fn(c, t):
            raios(c, t, *FA[1], 960, 700); c.drawRect(skia.Rect.MakeXYWH(0, 990, W, 90), pt(INK)); up = ez((t - E0) / .4)
            bs = 995 - 75 * up
            ovo(c, 205, bs, 1.2, t, "festa" if t < 2 else "feliz", boca(k, t), (.7, 0), "alto" if t < 2 else ("tchau" if t > VD[k] - 2 else "abre")); galinha(c, 1725, bs, 1.2, t, "feliz", (-.7, 0), "alto" if t > VD[k] - 2 else "cintura")
            with At(c, 960, 130, bk(t / .3), -2): text(c, "FIM DE JOGO", 0, 0, "b", 190, "#FFFFFF", out=INK, ow=18)
            with At(c, 960, 320, bk((t - .5) / .3)): rr(c, -420, -70, 840, 140, 36, INK); text(c, f"VALIA {MAXP} PONTOS", 0, 0, "b", 92, SUN)
            with At(c, 960, 510, bk((t - tc) / .3)): rr(c, -410, -82, 820, 164, 36, CREAM, ow=10, sh=12); text(c, "COMENTA SEU PLACAR", 0, -32, "b", 74, INK); text(c, "ex.: time Ovo 26 × 21 time Galinha", 0, 38, "t", 42, RED)
            for s, xx, co, fg in (("TIME OVO", 715, CREAM, INK), ("TIME GALINHA", 1205, "#C9552B", "#FFFFFF")):
                with At(c, xx, 700, bk((t - tt_) / .3) * (1 + .03 * math.sin(t * 5 + xx)), 0): rr(c, -230, -62, 460, 124, 32, co, ow=10, sh=11); text(c, s, 0, 0, "b", fitsz(s, "b", 78, 400), fg)
            with At(c, 960, 850, bk((t - ts) / .3)): text(c, "Quiz novo todo sábado", 0, 0, "b", 70, "#FFFFFF", out=INK, ow=8)
            if t < 4: confete(c, t)
            if up > 0: rr(c, 0, H - 150 * up, W, 160, 0, INK); text(c, "Vídeos e fotos: Pixabay e NASA (autores na descrição) · Ilustrações e personagens: Rankeado BR", W / 2, H - 150 * up + 45, "t", 30, CREAM); text(c, cr, W / 2, H - 150 * up + 102, "t", fitsz(cr, "t", 28, 1820), CREAM)
            if t < .24: cortina(c, t / .24, FA[1][0], False)
        return fn
def render(k):
    prep(k); fn = cena(k); n = int(round(DUR[k] * FPS)); out = f"sc/{k:02d}.mp4"; arr = np.zeros((H, W, 4), np.uint8); sf = skia.Surface(arr); c = sf.getCanvas(); bg = skia.kN32_ColorType == skia.kBGRA_8888_ColorType
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-threads", "2", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    for i in range(n): c.save(); c.clear(0xFF000000); fn(c, i / FPS); c.restore(); sf.flushAndSubmit(); p.stdin.write(arr.tobytes())
    p.stdin.close(); [v.p.kill() for v in SC.values()]
    if p.wait() == 0: os.rename(out + ".tmp.mp4", out)
    return k
if __name__ == "__main__":
    os.makedirs("sc", exist_ok=True)
    if sys.argv[1] == "folha":      # folha saida.jpg colunas k@t k@t ...
        cols = int(sys.argv[3]); it = sys.argv[4:]; ww = 1920 // cols; hh = ww * 9 // 16; S2 = skia.Surface(ww * cols, hh * math.ceil(len(it) / cols)); cc = S2.getCanvas()
        for i, a in enumerate(it):
            k, t = a.split("@"); k = int(k); t = float(t); t = t if t >= 0 else DUR[k] + t; prep(k); cc.save(); cc.translate(i % cols * ww, i // cols * hh); cc.scale(ww / W, ww / W); cc.clipRect(skia.Rect.MakeWH(W, H)); cena(k)(cc, t); cc.restore(); [v.p.kill() for v in SC.values()]
        S2.makeImageSnapshot().save(sys.argv[2], skia.kJPEG, 88)
    else:
        from concurrent.futures import ProcessPoolExecutor
        ks = [int(z) for z in sys.argv[2:]] or range(len(S))
        with ProcessPoolExecutor(2, max_tasks_per_child=1) as ex:
            for k in ex.map(render, ks): print("ok", k, flush=True)
