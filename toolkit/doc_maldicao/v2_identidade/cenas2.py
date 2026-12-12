"""Cenas do longo "A MALDIÇÃO do Mundial do Palmeiras" na identidade Sylence v1 (seções 19/20 do PLAYBOOK).
Reaproveita os componentes de toolkit/doc_psg/cenas.py (put, L, placar, numero, resultados, chamada, pitch/token/arrow...)."""
import sys, os, json, math, functools
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/doc_psg"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import cenas as PC
from cenas import put, L, flash, shake, ease, EVENTS, numero, resultados, chamada, pitch, token, arrow, zone, P, text_hand, NAMES
from sylence_brand import *
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
NAMES.update({"MUN": "MAN. UNITED", "TIG": "TIGRES", "AHL": "AL AHLY", "JUV": "JUVENTUS", "VAS": "VASCO", "CAL": "DEP. CALI", "SAN": "SANTOS", "FLA": "FLAMENGO", "BOT": "BOTAFOGO"})
FOTOS = {}
for d_ in ("/home/claude/long13/fotos", "/home/claude/long13/fotos2"):
    cr = json.load(open(d_ + "/creditos.json"))
    for k, v in cr.items():
        if not v.get("missing") and not k.startswith("logo_") and os.path.exists(f"{d_}/{k}"): FOTOS[k[:-4]] = (f"{d_}/{k}", v["credit"])

CAPS7 = ["1951", "TÓQUIO", "CATAR", "ABU DHABI", "FILADÉLFIA", "DOHA", "A CONTA"]
CAP_T = {1: "A TAÇA QUE NÃO CONTA", 2: "TÓQUIO • 1999", 3: "O PRIMEIRO CATAR • 2021", 4: "ABU DHABI • 2022", 5: "FILADÉLFIA • 2025", 6: "DOHA • 2026", 7: "A CONTA"}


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
    """foto INTEIRA (sem cortar) num card com borda verde."""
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
    """imagem real inteira + etiqueta verde FOTO + crédito; textos opcionais ao lado."""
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
    if st: put(img, stamp(st, 110, globals()[st_col], -8), W / 2 + shake(t, dur * 0.5, 14), min(880, y1 + 300 + 105 * len(pills)), t, dur * 0.5, snd="carimbo")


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
    put(img, chapter(n, 7, CAP_T[n], 1400, ease(t / 0.8)), W / 2, 470, t, 0.0, snd="whoosh_grave")
    put(img, progress(CAPS7, n - 1, 1600), W / 2, H - 110, t, 0.3, snd=None, fade_only=True)


def versus(img, t, dur, a, b, top, sa, sb, bottom=None, xout=False, st=None):
    put(img, title(top, 70, VERDE), W / 2, 200, t, 0.0, snd=None)
    put(img, crest_card(L(a, 280), NAMES.get(a, a), sa, None, 480, 540), W / 2 - 400, 560, t, 0.15, snd="whoosh_1")
    put(img, title("x", 160, CREME), W / 2, 560, t, 0.35, snd=None)
    put(img, crest_card(L(b, 280), NAMES.get(b, b), sb, None, 480, 540), W / 2 + 400, 560, t, 0.5, snd="whoosh_2")
    if xout and t > dur * 0.45:
        u = ease((t - dur * 0.45) / 0.3); d = ImageDraw.Draw(img); r = 360 * u
        d.line((W / 2 - r, 560 - r * 0.8, W / 2 + r, 560 + r * 0.8), fill=VERMELHO, width=26); d.line((W / 2 + r, 560 - r * 0.8, W / 2 - r, 560 + r * 0.8), fill=VERMELHO, width=26)
        if u > 0.9: EVENTS.append((round(dur * 0.45, 2), "buzzer"))
    if bottom: put(img, pill(bottom, "info", 44), W / 2, 905, t, dur * 0.6, snd="ding")
    if st: put(img, stamp(st, 110, VERMELHO, -6), W / 2, 900, t, dur * 0.6, snd="carimbo")


def anos(img, t, dur):
    put(img, title("NÃO É NOVIDADE", 110, CREME, ["NOVIDADE"]), W / 2, 200, t, 0.0, snd=None)
    its = [("1999", "TÓQUIO", "MUN"), ("2021", "CATAR", "TIG"), ("2022", "ABU DHABI", "CHE"), ("2025", "FILADÉLFIA", "CHE"), ("2026", "DOHA", "MAM")]
    for k, (y, c, lg) in enumerate(its):
        t0 = 0.4 + k * dur * 0.15; x = 260 + k * 350
        put(img, crest_card(L(lg, 150), y, c, None, 300, 380), x, 560, t, t0, snd="swipe_rapido")
        put(img, stamp("ELIMINADO" if k != 2 else "VICE", 56, VERMELHO, -8), x, 800, t, t0 + 0.35, snd="carimbo")


def promessa(img, t, dur):
    put(img, callout("FICA ATÉ O FIM", "O NÚMERO QUE EXPLICA A MALDIÇÃO", 110), W / 2, 330, t, 0.0, snd="whoosh_boom")
    put(img, silhouette_reveal(440, q=True).resize((300, 440)), W / 2, 720, t, 0.3, snd="coracao_batida", fade_only=True)


def abertura(img, t, dur):
    put(img, title("A MALDIÇÃO", 190, CREME, ["MALDIÇÃO"]), 640, 380, t, 0.05, snd="whoosh_boom")
    put(img, title("DO MUNDIAL", 130, VERDE), 640, 560, t, 0.3, snd=None)
    put(img, pill("1951: O TÍTULO QUE A FIFA NÃO CONTA", "info", 36), 640, 720, t, dur * 0.35, snd="swipe_rapido")
    put(img, pill("2026: O GOLEIRO DE HOJE", "loss", 36), 640, 820, t, dur * 0.7, snd="swipe_rapido")
    if "rio_taca" in FOTOS:
        put(img, fit_card("rio_taca", 480, 700), 1450, 540, t, 0.1, snd="obturador", fade_only=True)
        img.alpha_composite(lower_third("TAÇA DA COPA RIO 1951", "FOTO"), (40, 34)); credit(img, FOTOS["rio_taca"][1])


def gancho(img, t, dur):
    """1º frame: número gigante já na tela + EI, VOCÊ."""
    EVENTS.append((0.0, "bass_hit"))
    for el, x, y in ((title("120", 420, CREME), W / 2, 330), (title("MINUTOS SEM GOL", 110, VERDE), W / 2, 590), (callout("EI, VOCÊ", None, 80), 360, 140)):
        img.alpha_composite(el, (int(x - el.width / 2), int(y - el.height / 2)))
    tp = dur * 0.25; put(img, stamp("PÊNALTIS", 110, AMARELO, -6), W / 2, 780, t, tp, snd="carimbo")
    tu = dur * 0.6; put(img, pill("ÚLTIMA COBRANÇA: DEFENDIDA", "loss", 44), W / 2, 905, t, tu, snd="buzzer")


SHOOT = [("RAYNERS", True, "M"), ("VITOR ROQUE", True, "P"), ("KHOZA", True, "M"), ("GUSTAVO GÓMEZ", False, "P"), ("MVALA", True, "M"), ("MAURÍCIO", True, "P"),
         ("ARTHUR SALES", False, "M"), ("ANDREAS PEREIRA", True, "P"), ("ZWANE", True, "M"), ("MARLON FREITAS", True, "P"), ("ALLENDE", True, "M"), ("FELIPE ANDERSON", False, "P")]


def mark(sz, ok):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, sz - 1, sz - 1), fill=VERDE if ok else VERMELHO)
    if ok: d.line([(sz * .27, sz * .52), (sz * .44, sz * .7), (sz * .75, sz * .33)], fill=NOITE, width=int(sz * .12))
    else: d.line([(sz * .3, sz * .3), (sz * .7, sz * .7)], fill=BRANCO, width=int(sz * .12)); d.line([(sz * .7, sz * .3), (sz * .3, sz * .7)], fill=BRANCO, width=int(sz * .12))
    return im


def penaltis(img, t, dur, n0, n1, msgs=(), st=None):
    c = card(1500, 380, VERDE); d = ImageDraw.Draw(c)
    c.alpha_composite(L("PAL", 120), (30, 40)); c.alpha_composite(L("MAM", 120), (30, 215))
    n = n0 if t < dur * 0.35 else n1; pk = mk = 0
    for k, (nm, ok, tm) in enumerate(SHOOT[:n]):
        x = 220 + (k // 2) * 160; y = 100 if tm == "P" else 275
        c.alpha_composite(mark(100, ok), (x, y - 50)); pk += ok and tm == "P"; mk += ok and tm == "M"
    d.text((1450, 100), str(pk), font=A(130), fill=CREME, anchor="rm"); d.text((1450, 275), str(mk), font=A(130), fill=CREME, anchor="rm")
    img.alpha_composite(c, (int(W / 2 - c.width / 2), 170))
    if n1 > n0: EVENTS.append((round(dur * 0.35, 2), "buzzer" if not SHOOT[n1 - 1][1] else "pop_1"))
    for k, (s_, kd) in enumerate(msgs): put(img, pill(s_, kd, 44), W / 2, 680 + k * 105, t, 0.3 + k * dur * 0.3, snd=None)
    if st: put(img, stamp(st, 110, VERMELHO, -6), W / 2, 880, t, dur * 0.5, snd="carimbo")


def caminho(img, t, dur):
    put(img, title("O CAMINHO EM DOHA", 84, CREME, ["DOHA"]), W / 2, 200, t, 0.0, snd=None)
    for k, (lg, l1, l2) in enumerate([("TOL", "TOLUCA", "ESTREIA"), ("MAM", "MAMELODI", "SEMIFINAL"), ("PSG", "PSG", "FINAL")]):
        put(img, crest_card(L(lg, 200), l1, l2, None, 420, 480), 330 + 630 * k, 600, t, 0.2 + k * dur * 0.25)
    d = ImageDraw.Draw(img)
    if t > 0.6: d.line((540, 600, 540 + 210 * ease((t - 0.6) / 0.5), 600), fill=VERDE, width=10)
    if t > dur * 0.6: d.line((1170, 600, 1170 + 210 * ease((t - dur * 0.6) / 0.5), 600), fill=CINZA, width=10)


def giggs(img, t, dur):
    pitch(img); EVENTS.append((0.0, "whoosh_2"))
    put(img, pill("35' • O GOL DE TÓQUIO", "info", 34), W / 2, 80, t, 0.0, snd=None)
    for (x, y, lb) in [(0.965, 0.5, "MARCOS"), (0.88, 0.3, None), (0.88, 0.66, None), (0.8, 0.8, "JÚNIOR BAIANO")]: token(img, x, y, (18, 120, 60), lb, (230, 230, 230))
    u = ease((t - 0.3) / 1.2); gx = 0.6 + 0.26 * u
    token(img, gx, 0.9, (200, 30, 40), "GIGGS", (240, 200, 40), glow=True)
    arrow(img, (0.6, 0.93), (0.86, 0.93), (t - 0.3) / 1.0, AMARELO, 8, 0.0)
    arrow(img, (0.87, 0.88), (0.79, 0.5), (t - dur * 0.45) / 0.6, CREME, 7, -0.2, True)
    token(img, 0.76, 0.46, (200, 30, 40), "ROY KEANE", (240, 200, 40), glow=t > dur * 0.6)
    if t > dur * 0.62: zone(img, 0.86, 0.38, 0.99, 0.6, min(1, (t - dur * 0.62) / 0.4), VERMELHO, "GOL")


def jogos6(img, t, dur, hl=(), extra=None):
    put(img, title("OS 6 JOGOS DA MALDIÇÃO", 84, CREME, ["MALDIÇÃO"]), W / 2, 170, t, 0.0, snd=None)
    G = [("MUN", "0 x 1", "1999", "loss"), ("TIG", "0 x 1", "2021", "loss"), ("AHL", "0 x 0", "2021 • PÊN.", "loss"), ("CHE", "1 x 2", "2022", "loss"), ("CHE", "1 x 2", "2025", "loss"), ("MAM", "0 x 0", "2026 • PÊN.", "loss")]
    for k, (lg, sc, yr, kd) in enumerate(G):
        c = card(270, 360, VERDE if k in hl else CINZA); d = ImageDraw.Draw(c); l = L(lg, 130); c.alpha_composite(l, (int(135 - l.width / 2), 30))
        d.text((135, 220), sc, font=A(76), fill=AMARELO if k in hl else CREME, anchor="mm"); d.text((135, 290), yr, font=I(24, "Black"), fill=CINZA, anchor="mm")
        p = pill("DERROTA", "loss", 20); c.alpha_composite(p, (int(135 - p.width / 2), 318))
        put(img, c, 205 + k * 302, 470, t, 0.2 + 0.12 * k, snd="swipe_rapido")
    if extra: put(img, title(extra, 150, VERMELHO), W / 2, 820, t, dur * 0.6, snd="tambor_impacto")


def cta(img, t, dur):
    put(img, title("QUAL DOEU MAIS?", 120, CREME, ["DOEU"]), W / 2, 200, t, 0.0, snd=None)
    for k, s_ in enumerate(["TÓQUIO 99", "ABU DHABI 22", "FILADÉLFIA 25", "DOHA 26"]):
        put(img, pill(s_, "dark" if k < 3 else "info", 50), 330 + k * 420, 380, t, 0.4 + k * dur * 0.12, snd="pop_1")
    put(img, comment_cta("DOHA", "COMENTA", "ou a eliminação que mais doeu", 1300).resize((1500, 265)), W / 2, 680, t, dur * 0.55, snd="digitando")


def fim(img, t, dur):
    img.alpha_composite(end_card(W, H)); EVENTS.append((0.0, "whoosh_boom"))
    if t > 0.6:
        d = ImageDraw.Draw(img); f = I(22, "Medium")
        for k, s_ in enumerate(["Músicas: Kevin MacLeod (incompetech.com), CC BY 4.0 — Long Note Four, Achilles, Nowhere Land, Myst on the Moor, Heavy Interlude,",
                                "Return of Lazarus, Clean Soul, Healing • Fotos: Wikimedia Commons (autores na tela e na descrição) • Escudos: uso informativo"]):
            d.text((W / 2, H * 0.82 + k * 34), s_, font=f, fill=(200, 200, 200), anchor="mm")


SCENES = dict(foto=foto, texto=texto, placar=placar2, capitulo=capitulo, versus=versus, anos=anos, promessa=promessa, abertura=abertura, gancho=gancho,
              penaltis=penaltis, caminho=caminho, giggs=giggs, jogos6=jogos6, cta=cta, fim=fim, numero=numero, resultados=resultados, chamada=chamada)
