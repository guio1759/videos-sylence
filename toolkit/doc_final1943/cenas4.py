"""Cenas do longo "FLAMENGO 3 x 2 PALMEIRAS?" (identidade Sylence v1). Base: toolkit/doc_endrick/cenas3.py (só o que é genérico) + doc_psg/cenas.py."""
import sys, os, json, math, functools
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/doc_psg"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from cenas import put, L, flash, shake, ease, EVENTS, text_hand, NAMES, pitch, token, arrow, P
from sylence_brand import *
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from roteiro import CAP_T, CAPS_N

W, H = 1920, 1080
RUBRO = (214, 32, 44)
NAMES.update({"PAL": "PALMEIRAS", "FLA": "FLAMENGO", "SAO": "SÃO PAULO"})
FD = "/home/claude/f43/fotos"; FOTOS = {}
for k, v in json.load(open(FD + "/creditos.json")).items():
    if os.path.exists(f"{FD}/{k}.jpg"): FOTOS[k] = (f"{FD}/{k}.jpg", v["credit"])
if "pacaembu" not in FOTOS and "pacaembu2" in FOTOS: FOTOS["pacaembu"] = FOTOS["pacaembu2"]


def ftitle(s, size, col=CREME, hl=None, maxw=1700):
    while size > 30:
        im = title(s, int(size), col, tuple(hl) if hl else None)
        if im.width <= maxw: return im
        size *= 0.92
    return im


_stamp = stamp
def stamp(txt, size=60, col=VERMELHO, rot=-12):
    """carimbo com fundo escuro (lê bem por cima de qualquer coisa)."""
    s0 = _stamp(txt, size, col, 0); bgk = Image.new("RGBA", s0.size, (0, 0, 0, 0)); ImageDraw.Draw(bgk).rounded_rectangle((2, 2, s0.width - 3, s0.height - 3), 14, fill=NOITE + (238,))
    bgk.alpha_composite(s0); return bgk.rotate(rot, expand=True, resample=Image.BICUBIC)


def fpill(s, kd, size, maxw=1000):
    while size > 20:
        im = pill(s, kd, int(size))
        if im.width <= maxw: return im
        size *= 0.93
    return im


def credit(img, s):
    ImageDraw.Draw(img).text((W - 24, H - 10), s, font=I(18, "Medium"), fill=(200, 200, 200), anchor="rs")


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


def foto(img, t, dur, key, label, t1=None, t2=None, hl=None, pills=(), st=None, st_col="VERMELHO", logo=None):
    if key not in FOTOS: return texto(img, t, dur, t1 or label, t2, hl, pills, st, logo)
    img.alpha_composite(blur_bg(key))
    c = fit_card(key, 900, 760); s = 1.0 + 0.045 * min(1, t / max(1, dur)); c = c.resize((int(c.width * s), int(c.height * s)), Image.BILINEAR)
    x = W - 70 - fit_card(key, 900, 760).width / 2
    put(img, c, x, 545, t, 0.0, snd="obturador", fade_only=True)
    lt = lower_third(label, "FOTO"); img.alpha_composite(lt, (40, 116))
    lw = x - fit_card(key, 900, 760).width / 2 - 110; tx = 60 + lw / 2; mw_ = int(lw - 20)
    if t1: put(img, ftitle(t1, 130, CREME, hl, mw_), tx, 400, t, 0.15, snd=None)
    if t2: put(img, ftitle(t2, 70, VERDE, None, mw_), tx, 540, t, 0.35, snd=None)
    for k, (s_, kd) in enumerate(pills): put(img, fpill(s_, kd, 40, mw_), tx, 670 + k * 100, t, 0.5 + k * max(0.4, dur * 0.18), snd="swipe_rapido")
    credit(img, FOTOS[key][1])


def texto(img, t, dur, t1, t2=None, hl=None, pills=(), st=None, logo=None, st_col="VERMELHO"):
    y1 = 370
    if logo: put(img, L(logo, 210), W / 2, 225, t, 0.0, snd="pop_1"); y1 = 440
    put(img, ftitle(t1, 180, CREME, hl), W / 2, y1, t, 0.05, snd="whoosh_boom" if not logo else None)
    if t2: put(img, ftitle(t2, 80, VERDE), W / 2, y1 + 165, t, 0.3, snd=None)
    for k, (s_, kd) in enumerate(pills): put(img, fpill(s_, kd, 48, 1500), W / 2, y1 + 285 + k * 100, t, 0.5 + k * max(0.35, dur * 0.3), snd="swipe_rapido")
    if st: put(img, stamp(st, 110, globals()[st_col], -8), W / 2 + shake(t, dur * 0.5, 14), y1 + 360, t, dur * 0.5, snd="carimbo")


def scorebox(img, a, b, ga, gb, y=300, h=330, w=1500, bump=0.0):
    c = card(w, h, VERDE); d = ImageDraw.Draw(c)
    la, lb = L(a, int(h * 0.72)), L(b, int(h * 0.72))
    c.alpha_composite(la, (int(220 - la.width / 2), int(h / 2 - la.height / 2))); c.alpha_composite(lb, (int(w - 220 - lb.width / 2), int(h / 2 - lb.height / 2)))
    d.text((w / 2, h / 2), f"{ga} x {gb}", font=A(int(h * 0.66 * (1 + 0.16 * bump))), fill=CREME, anchor="mm")
    img.alpha_composite(c, (int(W / 2 - w / 2), int(y - h / 2)))


def placar(img, t, dur, a, b, ga, gb, sub, nota=None, kind="loss"):
    if t < 0.25: EVENTS.append((0.0, "tambor_impacto"))
    u = ease(t / 0.35); scorebox(img, a, b, round(ga * u), round(gb * u), 440, 400, bump=max(0, 1 - t / 0.5))
    put(img, fpill(sub, "dark", 46, 1500), W / 2, 730, t, 0.3, snd=None)
    if nota: put(img, fpill(nota, kind, 50, 1500), W / 2, 840, t, 0.8, snd="ding")


def gols(img, t, dur, a, b, sub, marks, ini=(0, 0), st=None, st_col="VERMELHO"):
    """placar que muda a cada gol; marks = [[fração, texto, tipo, [ga, gb]]]"""
    sc = list(ini); last = -9
    for f, m, kd, s_ in marks:
        if t >= dur * f:
            if s_ != sc: last = dur * f
            sc = s_
    scorebox(img, a, b, sc[0], sc[1], 330, 340, bump=max(0, 1 - (t - last) / 0.45))
    put(img, fpill(sub, "dark", 40, 1500), W / 2, 555, t, 0.1, snd=None)
    n = len(marks); prev = list(ini); y0, dy = (642, 95) if st and n > 1 else (665, 108)
    for k, (f, m, kd, s_) in enumerate(marks):
        g = s_ != prev; prev = s_
        if t >= dur * f:
            EVENTS.append((round(dur * f, 2), "tambor_impacto" if g else "swipe_rapido"))
            put(img, fpill(m, kd, 52, 1300), W / 2, y0 + k * dy, t, dur * f, snd=None)
            if g and t - dur * f < 0.14: flash(img, t, dur * f, VERDE if kd == "win" else RUBRO, 90)
    if st: put(img, stamp(st, 84 if n > 1 else 104, globals()[st_col], -3 if n > 1 else -7), W / 2 + shake(t, dur * 0.72, 14), 858 if n > 1 else 820, t, dur * 0.72, snd="carimbo")


def capitulo(img, t, dur, n):
    put(img, chapter(n, 7, CAP_T[n], 1400, ease(t / 0.8)), W / 2, 470, t, 0.0, snd="whoosh_grave")
    put(img, progress(CAPS_N, n - 1, 1600), W / 2, H - 110, t, 0.3, snd=None, fade_only=True)


def versus(img, t, dur, a, b, top, sa, sb, bottom=None):
    put(img, ftitle(top, 84, VERDE), W / 2, 185, t, 0.0, snd=None)
    put(img, crest_card(L(a, 280), NAMES[a], "", None, 560, 480), W / 2 - 430, 500, t, 0.12, snd="whoosh_1")
    put(img, title("x", 160, CREME), W / 2, 500, t, 0.35, snd=None)
    put(img, fpill(sa, "win" if a == "PAL" else "loss", 46, 760), W / 2 - 430, 785, t, 0.45, snd=None); put(img, fpill(sb, "win" if b == "PAL" else "loss", 46, 760), W / 2 + 430, 785, t, max(0.5, dur * 0.3) + 0.3, snd=None)
    put(img, crest_card(L(b, 280), NAMES[b], "", None, 560, 480), W / 2 + 430, 500, t, max(0.5, dur * 0.3), snd="whoosh_2")
    if bottom: put(img, fpill(bottom, "info", 44, 1500), W / 2, 890, t, dur * 0.6, snd="ding")


def chamada(img, t, dur, txt, sub=None):
    img.alpha_composite(wave(1700, 200, ease(t / 0.6), 0.5, VERDE).resize((1700, 200)), (110, 740))
    put(img, callout(txt, sub, 130), W / 2, 460, t, 0.05, snd="whoosh_boom")


def frase(img, t, dur, txt, who):
    ws = txt.split(); lines, cur = [], ""
    for w in ws:
        if len(cur) + len(w) > 26: lines.append(cur.strip()); cur = ""
        cur += w + " "
    lines.append(cur.strip()); n = len(lines); y0 = 500 - (n - 1) * 66
    for k, ln in enumerate(lines): put(img, ftitle(ln, 116, CREME), W / 2, y0 + k * 132, t, 0.1 + k * 0.25, snd="tecla")
    put(img, text_hand("— " + who, 62), W / 2, y0 + n * 132 + 20, t, 0.2 + n * 0.25, snd=None)


def numero(img, t, dur, num, txt, nota, logo=None):
    if logo: put(img, L(logo, 160), W / 2, 175, t, 0.0, snd=None)
    el = ftitle(num, 330, CREME, None, 1600); x0 = W / 2
    if t > 0.1:
        u = ease((t - 0.1) / 0.4); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rectangle((x0 - el.width / 2 - 30, 560, x0 - el.width / 2 - 30 + (el.width + 60) * u, 620), fill=AMARELO + (190,)); img.alpha_composite(lay)
    put(img, el, x0, 470, t, 0.0, snd="bass_hit")
    put(img, ftitle(txt, 96, VERDE, None, 1600), x0, 725, t, 0.3, snd=None)
    put(img, text_hand(nota, 62), x0, 845, t, 0.6, snd="tecla")


# ---------------- cenas novas ----------------
def gancho(img, t, dur, fase=0):
    """1º frame: 3 x 2 gigante com os 2 escudos. Fase 1: o placar treme e ganha '?'."""
    if fase == 0: EVENTS.append((0.0, "bass_hit"))
    z = 1.0 + (0.10 * max(0, 1 - t / 0.35) if fase == 0 else 0)
    lf, lp = L("FLA", 380), L("PAL", 380); sh = shake(t, 0.05 if fase == 0 else dur * 0.35, 22, 0.4)
    for el, x in ((lf, 330), (lp, W - 330)):
        img.alpha_composite(el, (int(x - el.width / 2 + sh), int(470 - el.height / 2)))
    n = title("3 x 2", int(400 * z), CREME); img.alpha_composite(n, (int(W / 2 - n.width / 2 - sh), int(450 - n.height / 2)))
    if fase == 0:
        c = callout("EI, OLHA ISSO", None, 76); img.alpha_composite(c, (90, 40))
        put(img, fpill("O PLACAR DAS FINAIS", "info", 56), W / 2, 790, t, 0.45, snd="swipe_rapido")
    else:
        if t < dur * 0.35: put(img, fpill("O PLACAR DAS FINAIS", "info", 56), W / 2, 790, t, -1, snd=None)
        flash(img, t, dur * 0.35, VERMELHO, 120)
        put(img, stamp("FALTA UMA?", 210, VERMELHO, -6), W / 2 + shake(t, dur * 0.35, 18), 640, t, dur * 0.35, snd="carimbo")


def misterio(img, t, dur):
    put(img, title("A FINAL ESQUECIDA", 130, AMARELO), W / 2, 190, t, 0.0, snd="whoosh_boom")
    its = [("PACAEMBU", "O ESTÁDIO", 0.08), ("CAMPEÃO x CAMPEÃO", "O CONFRONTO", 0.3), ("3 x 0", "O PLACAR", 0.55)]
    for k, (a, b, f) in enumerate(its):
        c = card(540, 420, AMARELO); d = ImageDraw.Draw(c)
        d.text((270, 80), b, font=I(38, "Black"), fill=CINZA, anchor="mm"); fs = 150
        while A(fs).getlength(a) > 480: fs -= 4
        d.text((270, 240), a, font=A(fs), fill=CREME, anchor="mm")
        put(img, c, 380 + k * 580, 560, t, dur * f, snd="tambor_impacto")
    put(img, stamp("QUASE NINGUÉM LEMBRA", 90, VERMELHO, -5), W / 2 + shake(t, dur * 0.78, 14), 850, t, dur * 0.78, snd="carimbo")


FIN = [("1999", "MERCOSUL", "FLA", "7 x 6 NO TOTAL"), ("ABR/2021", "SUPERCOPA", "FLA", "6 x 5 PÊNALTIS"), ("NOV/2021", "LIBERTADORES", "PAL", "2 x 1"),
       ("2023", "SUPERCOPA", "PAL", "4 x 3"), ("2025", "LIBERTADORES", "FLA", "1 x 0"), ("24/01/2027", "SUPERCOPA", None, "?")]


def finais(img, t, dur, n, foco=None, extra=None, pergunta=False):
    """linha das finais: cards com ano, taça e escudo de quem ganhou. n = quantas já decididas; extra='1943' põe o card esquecido na frente."""
    cards = ([("1943", "TAÇA DOS CAMPEÕES", "PAL", "3 x 0")] if extra else []) + FIN
    N = len(cards); gap = 18; cw = int((1760 - gap * (N - 1)) / N); ch = 430
    fl = sum(1 for c in FIN[:n] if c[2] == "FLA"); pl = sum(1 for c in FIN[:n] if c[2] == "PAL")
    te = dur * 0.3 if extra else 0
    if extra and t >= te: pl += 1
    y = 640
    for k, (yr, tp, win, sc) in enumerate(cards):
        x = 80 + cw / 2 + k * (cw + gap); isx = extra and k == 0
        idx = k - (1 if extra else 0); dec = isx or idx < n; foc = (foco == 6 and isx) or (not isx and foco == idx)
        c = card(cw, ch, AMARELO if (isx or foc) else ((60, 70, 80) if not dec else VERDE)); d = ImageDraw.Draw(c)
        fs = 60
        while A(fs).getlength(yr) > cw - 30: fs -= 2
        d.text((cw / 2, 52), yr, font=A(fs), fill=AMARELO if (isx or foc) else CREME, anchor="mm")
        fs = 30
        while I(fs, "Black").getlength(tp) > cw - 24: fs -= 1
        d.text((cw / 2, 110), tp, font=I(fs, "Black"), fill=(175, 185, 195), anchor="mm")
        if dec:
            l = L(win, min(180, cw - 60)); c.alpha_composite(l, (int(cw / 2 - l.width / 2), int(235 - l.height / 2)))
        else: d.text((cw / 2, 235), "?", font=A(170), fill=AMARELO if foc else (90, 100, 112), anchor="mm")
        if dec:
            fs = 40
            while A(fs).getlength(sc) > cw - 24: fs -= 2
            d.text((cw / 2, 375), sc, font=A(fs), fill=CREME, anchor="mm")
        t0 = te if isx else (0.0 if not foc else 0.35)
        put(img, c, x, y + (0 if not foc else 8 * math.sin(t * 5)), t, t0 if (isx or foc) else -1, snd=("tambor_impacto" if isx else ("ding" if foc else None)))
        if isx and t - te < 0.14: flash(img, t, te, AMARELO, 110)
    # placar no topo
    s = f"FLAMENGO {fl} x {pl} PALMEIRAS"; put(img, ftitle(s, 150, CREME, [str(fl), str(pl)], 1500), W / 2, 270, t, te if extra and t >= te else (0.35 if foco is not None and foco < n else -1), snd=None)
    if pergunta: put(img, stamp("6ª OU 7ª?", 110, AMARELO, -8), W / 2 + shake(t, dur * 0.7, 14), 640, t, dur * 0.7, snd="carimbo")


def promessa(img, t, dur):
    put(img, callout("FICA ATÉ O FIM", "VOCÊ VAI SER O JUIZ", 120), W / 2, 300, t, 0.0, snd="whoosh_boom")
    c = card(560, 420, AMARELO); d = ImageDraw.Draw(c); d.text((280, 95), "1943", font=A(120), fill=AMARELO, anchor="mm")
    d.text((280, 270), "?", font=A(240), fill=CREME, anchor="mm")
    put(img, c, W / 2, 690, t, dur * 0.35, snd="coracao_batida")
    put(img, pill("CONTA", "win", 64), 400, 690, t, dur * 0.65, snd="pop_1"); put(img, pill("NÃO CONTA", "loss", 64), W - 400, 690, t, dur * 0.75, snd="pop_1")


def penaltis(img, t, dur):
    put(img, ftitle("OS PÊNALTIS", 110, CREME, ["PÊNALTIS"]), W / 2, 175, t, 0.0, snd=None)
    for k, (lg, nm, nd, vs, f) in enumerate([("PAL", "WEVERTON", 2, "DEFESAS", 0.02), ("FLA", "DIEGO ALVES", 3, "DEFESAS", 0.22)]):
        c = card(780, 440, VERDE if k == 0 else RUBRO); d = ImageDraw.Draw(c); l = L(lg, 150); c.alpha_composite(l, (40, 40))
        d.text((220, 115), nm, font=A(84), fill=CREME, anchor="lm")
        d.text((200, 300), str(nd), font=A(230), fill=AMARELO, anchor="mm"); d.text((330, 310), vs, font=A(90), fill=CREME, anchor="lm")
        put(img, c, W / 2 - 420 + k * 840, 500, t, dur * f, snd="tambor_impacto")
    put(img, fpill("O ÚLTIMO: RODRIGO CAIO", "info", 60, 1500), W / 2, 830, t, dur * 0.52, snd="riser")
    if t >= dur * 0.88: flash(img, t, dur * 0.88, RUBRO, 110); EVENTS.append((round(dur * 0.88, 2), "torcida_comemora"))


VPAL, VFLA = (18, 150, 78), RUBRO


def campo(img, t, dur, modo, fase=0):
    pitch(img); d = ImageDraw.Draw(img)
    img.alpha_composite(lower_third("POSIÇÕES ILUSTRATIVAS", "PRANCHETA"), (40, 116))
    def bola(x, y):
        X, Y = P(x, y); ImageDraw.Draw(img).ellipse((X - 15, Y - 15, X + 15, Y + 15), fill=CREME, outline=NOITE, width=3)
    if modo == "deyverson":
        token(img, 0.965, 0.5, (240, 190, 30), "DIEGO ALVES", r=28)
        for x, y in ((0.60, 0.22), (0.55, 0.78)): token(img, x, y, VFLA, None, r=26)
        for x, y in ((0.42, 0.3), (0.45, 0.72), (0.36, 0.5)): token(img, x, y, VPAL, None, r=26)
        if fase == 0:
            u = ease(t / max(0.5, dur * 0.55)); token(img, 0.71, 0.64, VFLA, "ANDREAS", r=34)
            token(img, 0.50 + 0.15 * u, 0.50 - 0.02 * u, VPAL, "DEYVERSON", r=34, glow=True); bola(0.70 - 0.02 * u, 0.585 - 0.075 * u)
            put(img, stamp("ERROU!", 130, VERMELHO, -8), W / 2 + shake(t, dur * 0.35, 16), 330, t, dur * 0.35, snd="buzzer")
        else:
            u = ease(t / max(0.5, dur * 0.5)); token(img, 0.71, 0.66, VFLA, "ANDREAS", r=34)
            x, y = 0.68 + 0.17 * u, 0.50 - 0.04 * u; token(img, x, y, VPAL, "DEYVERSON", r=34, glow=True)
            v = ease((t - dur * 0.52) / 0.3)
            if v <= 0: bola(x + 0.025, y + 0.02)
            else: arrow(img, (0.87, 0.47), (1.02, 0.42), v, AMARELO, 10, 0.03); bola(0.87 + 0.15 * v, 0.47 - 0.05 * v)
            tg = dur * 0.52 + 0.25; put(img, title("GOL!", 260, AMARELO), W / 2 - 120, 330, t, tg, snd="torcida_grita_gol"); flash(img, t, tg, VERDE, 130)
    else:
        token(img, 0.965, 0.5, (240, 190, 30), None, r=28)
        for x, y in ((0.90, 0.34), (0.90, 0.66), (0.86, 0.5), (0.80, 0.4)): token(img, x, y, VPAL, None, r=26)
        for x, y in ((0.84, 0.26), (0.83, 0.70)): token(img, x, y, VFLA, None, r=26)
        token(img, 0.985, 0.015, VFLA, "ARRASCAETA", r=30)
        u = ease(t / max(0.5, dur * 0.6)) if fase == 0 else 1.0
        dx, dy = 0.76 + 0.115 * u, 0.62 - 0.05 * u; token(img, dx, dy, VFLA, "DANILO", r=36, glow=True)
        if fase == 0:
            v = ease((t - dur * 0.55) / max(0.4, dur * 0.4)); arrow(img, (0.985, 0.03), (0.885, 0.53), v, AMARELO, 9, -0.12, True)
            put(img, fpill("22' DO 2º TEMPO", "info", 40), 560, 250, t, 0.2, snd="pop_1")
        else:
            v = ease((t - 0.35) / 0.3); arrow(img, (0.885, 0.555), (1.02, 0.44), v, AMARELO, 10, 0.03); bola(0.885 + 0.135 * max(0, v), 0.555 - 0.115 * max(0, v))
            put(img, title("GOL!", 260, AMARELO), W / 2 - 200, 330, t, 0.65, snd="torcida_grita_gol"); flash(img, t, 0.65, RUBRO, 130)


BRS = [("2016", "PAL"), ("2017", "COR"), ("2018", "PAL"), ("2019", "FLA"), ("2020", "FLA"), ("2021", "CAM"), ("2022", "PAL"), ("2023", "PAL"), ("2024", "BOT"), ("2025", "FLA"), ("2026", "FLA")]


def brs(img, t, dur):
    put(img, ftitle("11 BRASILEIRÕES", 110, CREME, ["11"]), W / 2, 180, t, 0.0, snd=None)
    for k, (y_, lg) in enumerate(BRS):
        x = 130 + k * 166; t0 = 0.2 + k * dur * 0.045; big = lg in ("PAL", "FLA"); dim = t > dur * 0.62 and not big
        c = card(150, 270, VERDE if lg == "PAL" else (RUBRO if lg == "FLA" else CINZA)); d = ImageDraw.Draw(c); l = L(lg, 112)
        c.alpha_composite(l, (int(75 - l.width / 2), int(110 - l.height / 2))); d.text((75, 225), y_, font=A(46), fill=CREME, anchor="mm")
        if dim: c.putalpha(c.getchannel("A").point(lambda v: int(v * 0.3)))
        put(img, c, x, 450, t, t0, snd="pop_1" if k % 3 == 0 else None)
    put(img, fpill("PALMEIRAS: 4", "win", 66), W / 2 - 330, 730, t, dur * 0.8, snd="tambor_impacto")
    put(img, fpill("FLAMENGO: 4", "loss", 66), W / 2 + 330, 730, t, dur * 0.86, snd="tambor_impacto")


def nome(img, t, dur):
    put(img, ftitle("PALESTRA ITÁLIA", 190, CREME), W / 2, 380, t, 0.0, snd="tecla")
    tx = dur * 0.62; el = ftitle("PALESTRA ITÁLIA", 190, CREME)
    u = ease((t - tx) / 0.35)
    if u > 0:
        ImageDraw.Draw(img).line((W / 2 - el.width / 2 - 20, 395, W / 2 - el.width / 2 - 20 + (el.width + 40) * u, 365), fill=VERMELHO, width=20)
        if abs(t - tx) < 0.05: EVENTS.append((round(tx, 2), "swipe_rapido"))
    put(img, stamp("NOME PROIBIDO", 120, VERMELHO, -6), W / 2 + shake(t, tx + 0.3, 14), 650, t, tx + 0.3, snd="carimbo")


def juri(img, t, dur, lado):
    top = "CONTA!" if lado == 0 else "NÃO CONTA!"; lg = "PAL" if lado == 0 else "FLA"; kd = "win" if lado == 0 else "loss"
    its = ["CAMPEÃO x CAMPEÃO", "VALIA TAÇA", "JOGO ÚNICO"] if lado == 0 else ["ERA UM JOGO SÓ", "TORNEIO SEM CALENDÁRIO FIXO", "FLA SEM DOMINGOS E JURANDYR"]
    fr = (0.25, 0.42, 0.55) if lado == 0 else (0.2, 0.36, 0.6)
    put(img, L(lg, 470), 400, 540, t, 0.0, snd="whoosh_1")
    put(img, ftitle(top, 200, VERDE if lado == 0 else VERMELHO, None, 1000), 1220, 280, t, 0.1, snd="tambor_impacto")
    for k, s_ in enumerate(its): put(img, fpill(s_, kd, 60, 1050), 1220, 490 + k * 135, t, dur * fr[k], snd="swipe_rapido")


def duas(img, t, dur):
    put(img, ftitle("A MESMA HISTÓRIA, 2 PLACARES", 96, CREME, ["2"]), W / 2, 185, t, 0.0, snd=None)
    for k, (a, b, f, col) in enumerate([("LISTA 1", "FLA 3 x 2 PAL", 0.22, RUBRO), ("LISTA 2", "FLA 3 x 3 PAL", 0.48, VERDE)]):
        c = card(840, 440, col); d = ImageDraw.Draw(c); d.text((420, 80), a, font=I(48, "Black"), fill=CINZA, anchor="mm")
        d.text((420, 225), b, font=A(136), fill=CREME, anchor="mm"); d.text((420, 365), "SEM 1943" if k == 0 else "COM 1943", font=I(46, "Black"), fill=AMARELO, anchor="mm")
        put(img, c, W / 2 - 450 + k * 900, 530, t, dur * f, snd="tambor_impacto")
    put(img, text_hand("VAVEL Brasil conta 5 finais • Imortais do Futebol conta 6", 50), W / 2, 830, t, dur * 0.65, snd="tecla")


def cenario(img, t, dur, conta):
    put(img, ftitle("SE 1943 CONTA" if conta else "SE 1943 NÃO CONTA", 130, VERDE if conta else VERMELHO), W / 2, 190, t, 0.0, snd="whoosh_boom")
    s = "3 x 3" if conta else "3 x 2"
    c = card(700, 250, AMARELO); d = ImageDraw.Draw(c); lf, lp = L("FLA", 170), L("PAL", 170)
    c.alpha_composite(lf, (30, int(125 - lf.height / 2))); c.alpha_composite(lp, (670 - lp.width, int(125 - lp.height / 2))); d.text((350, 125), s, font=A(150), fill=CREME, anchor="mm")
    put(img, c, W / 2, 400, t, 0.1, snd="tambor_impacto")
    put(img, pill("SUPERCOPA • 24/01/2027", "dark", 44), W / 2, 580, t, dur * 0.3, snd=None)
    alt = [("PAL", "PALMEIRAS VENCE", "4 x 3 PRO VERDÃO" if conta else "EMPATA: 3 x 3"), ("FLA", "FLAMENGO VENCE", "4 x 3 PRO MENGÃO" if conta else "ABRE 4 x 2")]
    for k, (lg, a, b) in enumerate(alt):
        c = card(820, 230, VERDE if k == 0 else RUBRO); d = ImageDraw.Draw(c); l = L(lg, 160); c.alpha_composite(l, (30, int(115 - l.height / 2)))
        d.text((220, 70), a, font=I(38, "Black"), fill=CINZA, anchor="lm"); d.text((220, 150), b, font=A(82), fill=CREME, anchor="lm")
        put(img, c, W / 2 - 430 + k * 860, 765, t, dur * (0.45 + 0.25 * k), snd="swipe_rapido")


def duplo(img, t, dur):
    put(img, ftitle("DESDE 1929", 120, CREME, ["1929"]), W / 2, 185, t, 0.0, snd="whoosh_boom")
    for k, (lg, sc, sub, f) in enumerate([("PAL", "7 x 1", "PALMEIRAS • RIO-SP DE 1951", 0.28), ("FLA", "6 x 2", "FLAMENGO • BRASILEIRÃO DE 1980", 0.5)]):
        c = card(820, 420, VERDE if k == 0 else RUBRO); d = ImageDraw.Draw(c); l = L(lg, 230); c.alpha_composite(l, (50, int(180 - l.height / 2)))
        d.text((550, 180), sc, font=A(190), fill=CREME, anchor="mm"); d.text((410, 365), sub, font=I(38, "Black"), fill=AMARELO, anchor="mm")
        put(img, c, W / 2 - 435 + k * 870, 520, t, dur * f, snd="tambor_impacto")
    put(img, stamp("1999: VIROU GUERRA", 100, VERMELHO, -5), W / 2 + shake(t, dur * 0.8, 14), 850, t, dur * 0.8, snd="carimbo")


def barras(img, t, dur, titulo, itens):
    put(img, ftitle(titulo, 110, CREME, ["2025"]), W / 2, 210, t, 0.0, snd=None)
    for k, (nm, v, lab) in enumerate(itens):
        t0 = dur * (0.18 + 0.36 * k); y = 440 + k * 230
        if t < t0: continue
        u = ease((t - t0) / 0.8); lg = "FLA" if nm == "FLAMENGO" else "PAL"; put(img, L(lg, 170), 230, y, t, t0, snd="tambor_impacto")
        d = ImageDraw.Draw(img); w = 1000 * v / 2.0 * u; d.rounded_rectangle((360, y - 62, 360 + max(20, w), y + 62), 20, fill=RUBRO if k == 0 else (18, 170, 90))
        d.text((385 + w, y), lab, font=A(90), fill=AMARELO, anchor="lm")
    put(img, fpill("OS 2 CLUBES MAIS RICOS DO BRASIL", "dark", 48), W / 2, 860, t, dur * 0.8, snd="ding")


def cta(img, t, dur):
    put(img, ftitle("A FINAL DE 1943 CONTA?", 140, CREME, ["1943"]), W / 2, 200, t, 0.0, snd="whoosh_boom")
    for k, (s_, lg, col) in enumerate([("SIM", "3 x 3", VERDE), ("NÃO", "FLA 3 x 2", VERMELHO)]):
        c = card(700, 300, col); d = ImageDraw.Draw(c); d.text((350, 115), s_, font=A(170), fill=col, anchor="mm"); d.text((350, 245), lg, font=I(50, "Black"), fill=CREME, anchor="mm")
        put(img, c, W / 2 - 390 + k * 780, 470, t, dur * (0.3 + 0.12 * k), snd="tambor_impacto")
    put(img, comment_cta("SIM OU NÃO", "COMENTA", "e fala o seu time", 1150), W / 2, 790, t, dur * 0.55, snd="digitando")


MUS = ["Crusade", "Galactic Rap", "Mesmerize", "Rocket", "Eastern Thought", "Covert Affair", "Moorland", "Achilles"]


def fim(img, t, dur):
    img.alpha_composite(end_card(W, H)); EVENTS.append((0.0, "whoosh_boom"))
    if t > 0.6:
        d = ImageDraw.Draw(img); f = I(22, "Medium")
        for k, s_ in enumerate(["Músicas: Kevin MacLeod (incompetech.com), CC BY 4.0 — " + ", ".join(MUS),
                                "Fotos: Wikimedia Commons (autores na tela e na descrição) • Escudos: uso informativo"]):
            d.text((W / 2, H * 0.8 + k * 40), s_, font=f, fill=(210, 210, 210), anchor="mm")


@functools.lru_cache(8)
def _hud(f, p):
    im = Image.new("RGBA", (440, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 439, 69), 16, fill=NOITE + (230,), outline=VERDE, width=3)
    d.text((20, 35), "FINAIS", font=I(26, "Black"), fill=VERDE, anchor="lm"); lf, lp = L("FLA", 48), L("PAL", 48)
    im.alpha_composite(lf, (150, int(35 - lf.height / 2))); im.alpha_composite(lp, (370, int(35 - lp.height / 2))); d.text((284, 34), f"{f} x {p}", font=A(46), fill=CREME, anchor="mm")
    return im


SCENES = dict(duplo=duplo, barras=barras, foto=foto, texto=texto, placar=placar, gols=gols, capitulo=capitulo, versus=versus, gancho=gancho, misterio=misterio, finais=finais, promessa=promessa,
              penaltis=penaltis, campo=campo, brs=brs, nome=nome, juri=juri, duas=duas, cenario=cenario, cta=cta, fim=fim, numero=numero, chamada=chamada, frase=frase)
