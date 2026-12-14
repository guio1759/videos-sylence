"""Cenas do longo "O CASO BOTAFOGO" (identidade Sylence v1). Base: toolkit/doc_maldicao/v2_identidade/cenas2.py + doc_psg/cenas.py."""
import sys, os, json, math, functools
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/doc_psg"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import cenas as PC
from cenas import put, L, flash, shake, ease, EVENTS, numero, resultados, chamada, text_hand, NAMES
from sylence_brand import *
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from roteiro import CAP_T, CAPS_N

W, H = 1920, 1080
NAMES.update({"BOT": "BOTAFOGO", "SAN": "SANTOS", "CAM": "ATLÉTICO-MG", "SAO": "SÃO PAULO", "LYO": "LYON", "CIE": "CIENCIANO", "MIR": "MIRASSOL",
              "GRE": "GRÊMIO", "INT": "INTER", "REM": "REMO", "COR": "CORINTHIANS", "NFO": "NOTT. FOREST", "ZEN": "ZENIT", "PAL": "PALMEIRAS", "PSG": "PSG", "VIT": "VITÓRIA"})
FD = "/home/claude/bot/fotos"; FOTOS = {}
if os.path.exists(FD + "/creditos.json"):
    for k, v in json.load(open(FD + "/creditos.json")).items():
        if os.path.exists(f"{FD}/{k}.jpg"): FOTOS[k] = (f"{FD}/{k}.jpg", v["credit"])
ROD = json.load(open("/home/claude/bot/bot_rodadas.json"))
ACC = []
_a = 0
for r in range(1, 39): _a += ROD[str(r)]["p"]; ACC.append(_a)


def ftitle(s, size, col=CREME, hl=None, maxw=1700):
    while size > 30:
        im = title(s, int(size), col, tuple(hl) if hl else None)
        if im.width <= maxw: return im
        size *= 0.92
    return im


def credit(img, s):
    d = ImageDraw.Draw(img); d.text((W - 24, H - 18), s, font=I(18, "Medium"), fill=(200, 200, 200), anchor="rs")


@functools.lru_cache(32)
def fit_card(key, mw, mh):
    im = Image.open(FOTOS[key][0]).convert("RGB"); r = min(mw / im.width, mh / im.height)
    im = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    c = Image.new("RGBA", (im.width + 16, im.height + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, c.width - 1, c.height - 1), 22, fill=VERDE)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 18, fill=255); c.paste(im, (8, 8), m)
    return c


@functools.lru_cache(16)
def blur_bg(key):
    im = Image.open(FOTOS[key][0]).convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r) + 2, int(im.height * r) + 2)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(28)).convert("RGBA")
    return Image.blend(im, Image.new("RGBA", (W, H), NOITE + (255,)), 0.62)


def foto(img, t, dur, key, label, x=None, y=560, mw=1000, mh=700, t1=None, t2=None, hl=None, pills=(), st=None, st_col="VERMELHO", tag="FOTO", tx=None):
    if key not in FOTOS: return texto(img, t, dur, t1 or label, t2, hl, pills, st)
    img.alpha_composite(blur_bg(key))
    side = t1 is not None or pills or st
    x = x or (1350 if side else W / 2)
    c = fit_card(key, mw if not side else min(mw, 760), mh)
    s = 1.0 + 0.035 * min(1, t / max(1, dur)); c2 = c.resize((int(c.width * s), int(c.height * s)), Image.BILINEAR)
    put(img, c2, x, y, t, 0.0, snd="obturador", fade_only=True)
    lt = lower_third(label, tag); img.alpha_composite(lt, (40, 34))
    tx = tx or (560 if side else W / 2)
    mw_ = 1000 if side else 1700
    if t1: put(img, ftitle(t1, 110 if len(t1) < 14 else 90, CREME, hl, mw_), tx, 380, t, 0.15, snd=None)
    if t2: put(img, ftitle(t2, 64, VERDE, None, mw_), tx, 510, t, 0.35, snd=None)
    for k, (s_, kd) in enumerate(pills): put(img, pill(s_, kd, 38), tx, 640 + k * 100, t, 0.5 + k * max(0.4, dur * 0.18), snd="swipe_rapido")
    if st: put(img, stamp(st, 96, globals()[st_col], -8), tx + shake(t, dur * 0.55, 12), 860 if pills else 700, t, dur * 0.5, snd="carimbo")
    credit(img, FOTOS[key][1])


def texto(img, t, dur, t1, t2=None, hl=None, pills=(), st=None, logo=None, st_col="VERMELHO", y1=360, big=150):
    if logo: put(img, L(logo, 230), W / 2, 230, t, 0.0, snd="pop_1"); y1 = 470
    put(img, ftitle(t1, big if len(t1) < 16 else int(big * 0.7), CREME, hl), W / 2, y1, t, 0.05, snd="whoosh_boom" if not logo else None)
    if t2: put(img, ftitle(t2, 76, VERDE), W / 2, y1 + 150, t, 0.3, snd=None)
    for k, (s_, kd) in enumerate(pills): put(img, pill(s_, kd, 44), W / 2, y1 + 270 + k * 105, t, 0.5 + k * max(0.35, dur * 0.18), snd="swipe_rapido")
    if st: put(img, stamp(st, 110, globals()[st_col], -8), W / 2 + shake(t, dur * 0.5, 14), min(900, y1 + 300 + 105 * len(pills)), t, dur * 0.5, snd="carimbo")


def placar2(img, t, dur, a, b, ga, gb, sub, nota=None, kind="loss", st=None, st_col="VERMELHO", top=None):
    if top: put(img, title(top, 70, VERDE), W / 2, 150, t, 0.0, snd=None)
    c = card(1500, 400, VERDE); d = ImageDraw.Draw(c)
    la, lb = L(a, 280), L(b, 280); c.alpha_composite(la, (int(240 - la.width / 2), int(200 - la.height / 2))); c.alpha_composite(lb, (int(1260 - lb.width / 2), int(200 - lb.height / 2)))
    d.text((750, 200), f"{ga} x {gb}", font=A(240), fill=CREME, anchor="mm")
    put(img, c, W / 2 + shake(t, 0.1, 10), 450, t, 0.0, snd="tambor_impacto")
    put(img, pill(sub, "dark", 42), W / 2, 740, t, 0.45, snd=None)
    if nota: put(img, pill(nota, kind, 44), W / 2, 850, t, 0.9, snd="ding")
    if st: put(img, stamp(st, 110, globals()[st_col], -8), W / 2 + 560, 210, t, dur * 0.45, snd="carimbo")


def capitulo(img, t, dur, n):
    put(img, chapter(n, 6, CAP_T[n], 1400, ease(t / 0.8)), W / 2, 470, t, 0.0, snd="whoosh_grave")
    put(img, progress(CAPS_N, n - 1, 1600), W / 2, H - 110, t, 0.3, snd=None, fade_only=True)


def versus(img, t, dur, a, b, top, sa, sb, bottom=None, xout=False, st=None):
    put(img, title(top, 70, VERDE), W / 2, 200, t, 0.0, snd=None)
    put(img, crest_card(L(a, 280), NAMES.get(a, a), sa, None, 480, 540), W / 2 - 400, 560, t, 0.15, snd="whoosh_1")
    put(img, title("x", 160, CREME), W / 2, 560, t, 0.35, snd=None)
    put(img, crest_card(L(b, 280), NAMES.get(b, b), sb, None, 480, 540), W / 2 + 400, 560, t, 0.5, snd="whoosh_2")
    if bottom: put(img, pill(bottom, "loss", 44), W / 2, 905, t, dur * 0.6, snd="ding")
    if st: put(img, stamp(st, 110, VERMELHO, -6), W / 2, 900, t, dur * 0.6, snd="carimbo")


def gancho(img, t, dur):
    """1º frame: BOT 1 x 0 PSG gigante + EI, VOCÊ; depois o carimbo SÉRIE B."""
    EVENTS.append((0.0, "bass_hit"))
    lb, lp = L("BOT", 300), L("PSG", 300)
    for el, x, y in ((lb, 330, 390), (lp, W - 330, 390), (title("1 x 0", 330, CREME), W / 2, 390), (callout("EI, VOCÊ", None, 80), 330, 110),
                     (pill("MUNDIAL DE CLUBES • 20/06/2025", "dark", 44), W / 2, 640)):
        img.alpha_composite(el, (int(x - el.width / 2), int(y - el.height / 2)))
    put(img, pill("PSG: CAMPEÃO DA EUROPA", "info", 44), W / 2, 740, t, 0.9, snd="swipe_rapido")
    put(img, stamp("17 MESES DEPOIS: SÉRIE B", 80, VERMELHO, -4), W / 2 + shake(t, dur * 0.72, 14), 860, t, dur * 0.72, snd="carimbo")


def abertura(img, t, dur):
    put(img, title("O CASO", 150, CREME), 640, 330, t, 0.05, snd="whoosh_boom")
    put(img, title("BOTAFOGO", 190, VERDE), 640, 500, t, 0.3, snd=None)
    put(img, pill("2022: O AMERICANO COMPRA O CLUBE", "info", 36), 640, 680, t, dur * 0.35, snd="swipe_rapido")
    put(img, pill("2026: A NOITE NA VILA", "loss", 36), 640, 780, t, dur * 0.7, snd="swipe_rapido")
    if "textor" in FOTOS:
        put(img, fit_card("textor", 520, 720), 1450, 540, t, 0.1, snd="obturador", fade_only=True)
        img.alpha_composite(lower_third("JOHN TEXTOR", "FOTO"), (40, 34)); credit(img, FOTOS["textor"][1])
    else:
        put(img, L("BOT", 520), 1450, 540, t, 0.1, snd="obturador")


def promessa(img, t, dur):
    put(img, callout("FICA ATÉ O FIM", "O NÚMERO QUE EXPLICA A QUEDA", 110), W / 2, 330, t, 0.0, snd="whoosh_boom")
    put(img, silhouette_reveal(440, q=True).resize((300, 440)), W / 2, 720, t, 0.3, snd="coracao_batida", fade_only=True)


def rede(img, t, dur):
    put(img, title("EAGLE FOOTBALL", 100, CREME, ["EAGLE"]), W / 2, 190, t, 0.0, snd=None)
    put(img, pill("A REDE DE CLUBES DO TEXTOR", "info", 40), W / 2, 300, t, 0.2, snd=None)
    put(img, crest_card(L("BOT", 240), "BOTAFOGO", "BRASIL", None, 460, 500), W / 2 - 330, 640, t, 0.4, snd="whoosh_1")
    put(img, crest_card(L("LYO", 240), "LYON", "FRANÇA", None, 460, 500), W / 2 + 330, 640, t, dur * 0.5, snd="whoosh_2")
    if t > 0.7:
        d = ImageDraw.Draw(img); u = ease((t - 0.7) / 0.5); d.line((W / 2 - 330, 370, W / 2 - 330, 370 + 20 * u), fill=VERDE, width=8)
        if t > dur * 0.5: d.line((W / 2 + 330, 370, W / 2 + 330, 390), fill=VERDE, width=8); d.line((W / 2 - 330, 370, W / 2 + 330, 370), fill=VERDE, width=8)


def trio(img, t, dur):
    put(img, title("O ATAQUE DE 2024", 92, CREME, ["2024"]), W / 2, 160, t, 0.0, snd=None)
    its = [("luizh", "LUIZ HENRIQUE"), ("almada", "THIAGO ALMADA"), (None, "IGOR JESUS")]
    for k, (key, nm) in enumerate(its):
        x = 400 + k * 560; t0 = 0.2 + k * dur * 0.22
        if key in FOTOS: el = fit_card(key, 400, 560)
        else:
            el = card(400, 560, VERDE); l = L("BOT", 260); el.alpha_composite(l, (int(200 - l.width / 2), 120))
        put(img, el, x, 560, t, t0, snd="swipe_rapido")
        put(img, pill(nm, "win", 38), x, 900, t, t0 + 0.2, snd=None)
    cr = [FOTOS[k][1] for k, _ in its if k in FOTOS]
    if cr: d = ImageDraw.Draw(img); d.text((W - 24, H - 18), "  •  ".join(cr), font=I(16, "Medium"), fill=(200, 200, 200), anchor="rs")


def vendas(img, t, dur, rows):
    put(img, title("O DESMANCHE", 110, CREME, ["DESMANCHE"]), W / 2, 200, t, 0.0, snd=None)
    for k, (lg, nm, dst) in enumerate(rows):
        y = 470 + k * 240; t0 = 0.4 + k * dur * 0.35
        c = card(1400, 200, VERMELHO); d = ImageDraw.Draw(c)
        lb = L("BOT", 140); c.alpha_composite(lb, (40, int(100 - lb.height / 2)))
        d.text((220, 100), nm, font=A(80), fill=CREME, anchor="lm")
        d.text((1000, 100), "→", font=A(90), fill=AMARELO, anchor="mm")
        if lg: l2 = L(lg, 140); c.alpha_composite(l2, (1220, int(100 - l2.height / 2)))
        put(img, c, W / 2, y, t, t0, snd="swipe_rapido")
        put(img, pill(dst, "loss", 32), W / 2 + 420, y + 105, t, t0 + 0.2, snd=None)


GASTOS = [("DANILO", 23.0), ("ARTHUR CABRAL", 12.0), ("MATHEUS MARTINS", 10.0), ("VITINHO", 8.0), ("MONTORO", 7.9)]


def gastos(img, t, dur):
    put(img, title("O ELENCO QUE CAIU", 92, CREME, ["CAIU"]), W / 2, 150, t, 0.0, snd=None)
    put(img, pill("CONTRATAÇÕES MAIS CARAS (EM EUROS)", "dark", 36), W / 2, 250, t, 0.2, snd=None)
    for k, (nm, v) in enumerate(GASTOS):
        t0 = 0.4 + k * 0.35; y = 340 + k * 95
        if t < t0: continue
        u = ease((t - t0) / 0.6); d = ImageDraw.Draw(img)
        d.text((560, y), nm, font=A(56), fill=CREME, anchor="rm")
        w = 820 * v / 23 * u; d.rounded_rectangle((600, y - 34, 600 + max(10, w), y + 34), 14, fill=VERMELHO if k == 0 else VERDE)
        d.text((620 + w, y), f"€ {v:g} MI".replace(".", ","), font=A(52), fill=AMARELO, anchor="lm")
        if abs(t - t0) < 0.04: EVENTS.append((round(t0, 2), "pop_1"))
    put(img, callout("R$ 467 MILHÕES", "NO TOTAL, SEGUNDO O DIÁRIO DO RIO", 80), W / 2, 880, t, dur * 0.6, snd="bass_hit")


def curva(img, t, dur, upto=22, split=False, reveal=False):
    x0, x1, y0, y1 = 220, 1700, 830, 250; vmax = 60
    X = lambda r: x0 + (x1 - x0) * (r - 1) / 37; Y = lambda v: y0 - (y0 - y1) * v / vmax
    d = ImageDraw.Draw(img)
    put(img, title("PONTOS DO BOTAFOGO • RODADA A RODADA", 64, CREME, ["BOTAFOGO"]), W / 2, 120, t, 0.0, snd=None)
    for v in (0, 20, 40, 60):
        d.line((x0, Y(v), x1, Y(v)), fill=(60, 70, 80), width=2); d.text((x0 - 20, Y(v)), str(v), font=I(28, "Bold"), fill=CINZA, anchor="rm")
    for r in (1, 10, 20, 30, 38): d.text((X(r), y0 + 22), f"R{r}", font=I(26, "Bold"), fill=CINZA, anchor="mm")
    # linha da salvação (44)
    d.line((x0, Y(44), x1, Y(44)), fill=AMARELO, width=3); d.text((x1 + 10, Y(44)), "44 = SALVO", font=I(26, "Black"), fill=AMARELO, anchor="lm")
    start = 1 if not reveal else 22
    a0 = 0.15; prog = ease((t - a0) / max(0.8, dur * 0.55))
    if reveal: shown = 22 + (upto - 22) * prog
    else: shown = 1 + (upto - 1) * prog
    pts = [(X(r), Y(ACC[r - 1])) for r in range(1, 39)]
    def seg(ra, rb, col, w=10):
        rb2 = min(rb, shown)
        if rb2 <= ra: return
        P = [pts[r - 1] for r in range(ra, int(rb2) + 1)]
        fr = rb2 - int(rb2)
        if fr > 0 and int(rb2) < 38:
            p0, p1 = pts[int(rb2) - 1], pts[int(rb2)]; P.append((p0[0] + (p1[0] - p0[0]) * fr, p0[1] + (p1[1] - p0[1]) * fr))
        if len(P) > 1: d.line(P, fill=col, width=w, joint="curve")
    seg(1, 22, VERDE)
    if upto > 22: seg(22, 38, VERMELHO)
    if shown >= 21.9:
        px, py = pts[21]; d.ellipse((px - 14, py - 14, px + 14, py + 14), fill=VERDE)
        put(img, pill("R22: 5º LUGAR • 33 PTS", "win", 34), px, py - 70, t, a0 + max(0.8, dur * 0.55) * (0.95 if not reveal else 0), snd="ding")
    if split:
        d.line((X(22), y1, X(22), y0), fill=(120, 130, 140), width=2)
        put(img, pill("33 PTS EM 22 RODADAS", "win", 36), (x0 + X(22)) / 2, 900, t, 0.4, snd=None)
    if reveal and shown >= 37.9:
        px, py = pts[37]; d.ellipse((px - 14, py - 14, px + 14, py + 14), fill=VERMELHO)
        put(img, pill("43 PTS • 17º", "loss", 34), px - 90, py + 70, t, a0 + max(0.8, dur * 0.55), snd="buzzer")
        put(img, pill("10 PTS EM 16 RODADAS", "loss", 36), (X(22) + x1) / 2, 900, t, a0 + max(0.8, dur * 0.55) + 0.3, snd="tambor_impacto")
        # projeção no ritmo do começo
        u = ease((t - dur * 0.75) / 0.6)
        if u > 0:
            ex, ey = X(22) + (X(38) - X(22)) * u, Y(33 + 24 * u)
            for k in range(0, 40, 2):
                a_, b_ = k / 40, (k + 1) / 40
                if b_ > u: break
                d.line((X(22) + (X(38) - X(22)) * a_, Y(33 + 24 * a_), X(22) + (X(38) - X(22)) * b_, Y(33 + 24 * b_)), fill=CREME, width=4)
            if u > 0.95: d.text((ex + 10, ey), "57", font=A(56), fill=CREME, anchor="lm")


def gols3(img, t, dur):
    c = card(1500, 330, VERDE); d = ImageDraw.Draw(c)
    la, lb = L("SAN", 230), L("BOT", 230); c.alpha_composite(la, (int(220 - la.width / 2), int(165 - la.height / 2))); c.alpha_composite(lb, (int(1280 - lb.width / 2), int(165 - lb.height / 2)))
    marks = [(0.05, "4'"), (0.33, "17'"), (0.62, "27'")]; n = sum(1 for f, _ in marks if t >= dur * f)
    d.text((750, 165), f"{n} x 0", font=A(220), fill=CREME, anchor="mm")
    img.alpha_composite(c, (int(W / 2 - c.width / 2), 170))
    for k, (f, m) in enumerate(marks):
        if t >= dur * f:
            EVENTS.append((round(dur * f, 2), "tambor_impacto"))
            put(img, pill(f"{m}  EVERTON CEBOLINHA", "loss", 46), W / 2, 620 + k * 110, t, dur * f, snd=None)
            if t - dur * f < 0.12: flash(img, t, dur * f, VERMELHO, 90)


def tabela(img, t, dur):
    rows = [(14, "VIT", "VITÓRIA", 44), (15, "MIR", "MIRASSOL", 44), (16, "GRE", "GRÊMIO", 44), (17, "BOT", "BOTAFOGO", 43), (18, "INT", "INTERNACIONAL", 41)]
    put(img, title("CLASSIFICAÇÃO FINAL • BRASILEIRÃO 2026", 70, CREME, ["FINAL"]), W / 2, 130, t, 0.0, snd=None)
    for k, (p, lg, nm, pts) in enumerate(rows):
        y = 280 + k * 140; t0 = 0.3 + k * 0.25; z4 = p >= 17
        c = card(1300, 120, VERMELHO if z4 else (60, 70, 80)); d = ImageDraw.Draw(c)
        d.text((60, 60), f"{p}º", font=A(64), fill=VERMELHO if z4 else CREME, anchor="mm")
        l = L(lg, 90); c.alpha_composite(l, (140, int(60 - l.height / 2)))
        d.text((270, 60), nm, font=A(60), fill=AMARELO if lg == "BOT" else CREME, anchor="lm")
        d.text((1240, 60), f"{pts} PTS", font=A(60), fill=CREME, anchor="rm")
        put(img, c, W / 2 + (shake(t, dur * 0.6, 12) if lg == "BOT" else 0), y, t, t0, snd="swipe_rapido")
    put(img, pill("Z-4", "loss", 40), W / 2 - 760, 280 + 3.5 * 140, t, 1.6, snd=None)
    put(img, stamp("1 PONTO", 100, AMARELO, -8), W / 2 + 520, 280 + 3 * 140, t, dur * 0.6, snd="carimbo")


def tecnicos(img, t, dur):
    put(img, title("2026: 4 TÉCNICOS", 100, CREME, ["4"]), W / 2, 140, t, 0.0, snd=None)
    its = [("anselmi", "ANSELMI", "MARÇO: DEMITIDO"), (None, "BELLÃO", "INTERINO"), (None, "FRANCLIM", "AGOSTO: DEMITIDO"), ("tite", "TITE", "REBAIXADO")]
    for k, (key, nm, sub) in enumerate(its):
        x = 300 + k * 440; t0 = 0.3 + k * dur * 0.15
        if key in FOTOS: el = fit_card(key, 340, 420)
        else:
            el = card(340, 420, CINZA); l = L("BOT", 200); el.alpha_composite(l, (int(170 - l.width / 2), 90))
        put(img, el, x, 520, t, t0, snd="swipe_rapido")
        put(img, pill(nm, "dark", 40), x, 780, t, t0 + 0.15, snd=None)
        put(img, pill(sub, "loss" if k != 1 else "info", 28), x, 860, t, t0 + 0.3, snd=None)
    put(img, pill("+ UM DONO AFASTADO • DÍVIDA DE R$ 2,7 BI • ELENCO CAMPEÃO VENDIDO", "loss", 32), W / 2, 265, t, dur * 0.7, snd="ding")
    cr = [FOTOS[k][1] for k, _, _ in its if k in FOTOS]
    if cr: ImageDraw.Draw(img).text((24, H - 14), "  •  ".join(cr), font=I(16, "Medium"), fill=(200, 200, 200), anchor="ls")


def cta(img, t, dur):
    put(img, title("VOLTA EM 2027?", 130, CREME, ["2027?"]), W / 2, 200, t, 0.0, snd=None)
    put(img, pill("NAS OUTRAS 3 QUEDAS, VOLTOU NO ANO SEGUINTE", "info", 44), W / 2, 360, t, 0.4, snd="pop_1")
    put(img, comment_cta("SIM", "COMENTA", "ou NÃO, e me conta o porquê", 1300).resize((1500, 265)), W / 2, 640, t, dur * 0.4, snd="digitando")


MUS = ["Night Vigil", "Covert Affair", "Atlantean Twilight", "Mining by Moonlight", "Hiding Your Reality", "Anguish", "Lost Frontier"]


def fim(img, t, dur):
    img.alpha_composite(end_card(W, H)); EVENTS.append((0.0, "whoosh_boom"))
    if t > 0.6:
        d = ImageDraw.Draw(img); f = I(19, "Medium")
        for k, s_ in enumerate(["Músicas: Kevin MacLeod (incompetech.com), CC BY 4.0 — " + ", ".join(MUS),
                                "Fotos: Wikimedia Commons (autores na tela e na descrição) • Dados: football-data.org • Escudos: uso informativo"]):
            d.text((W / 2, H * 0.82 + k * 34), s_, font=f, fill=(200, 200, 200), anchor="mm")


def numero(img, t, dur, num, txt, nota, logo=None, foto=None):
    """número grande (encolhe para caber) + rótulo + anotação à mão."""
    x0 = W / 2; maxw = 1700
    if logo and len(num) <= 4: put(img, L(logo, 220), 380, 470, t, 0.0, snd=None); x0 = 1060; maxw = 1100
    elif logo: put(img, L(logo, 150), W / 2, 150, t, 0.0, snd=None)
    el = ftitle(num, 340, CREME, None, maxw)
    if t > 0.1:
        u = ease((t - 0.1) / 0.4); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rectangle((x0 - el.width / 2 - 30, 540, x0 - el.width / 2 - 30 + (el.width + 60) * u, 600), fill=AMARELO + (190,)); img.alpha_composite(lay)
    put(img, el, x0, 450, t, 0.0, snd="bass_hit")
    put(img, ftitle(txt, 96, VERDE, None, maxw), x0, 700, t, 0.3, snd=None)
    put(img, text_hand(nota, 62), x0, 815, t, 0.6, snd="tecla")


SCENES = dict(foto=foto, texto=texto, placar=placar2, capitulo=capitulo, versus=versus, gancho=gancho, abertura=abertura, promessa=promessa, rede=rede,
              trio=trio, vendas=vendas, gastos=gastos, curva=curva, gols3=gols3, tabela=tabela, tecnicos=tecnicos, cta=cta, fim=fim,
              numero=numero, resultados=resultados, chamada=chamada)
