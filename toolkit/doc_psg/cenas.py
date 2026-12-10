"""Cenas desenhadas do longo PSG (identidade Sylence v1: toolkit/common/sylence_brand.py). Cada cena: f(img, t, dur, **args)."""
import sys, math, functools, random
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
from sylence_brand import *
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
LG = "/home/claude/work/logos/"
EVENTS = []  # (t0, som) registrados pelas cenas (efeitos sonoros automáticos)
NAMES = {"PSG": "PSG", "PAL": "PALMEIRAS", "FLA": "FLAMENGO", "ARS": "ARSENAL", "MON": "MONACO", "LEN": "LENS", "ROM": "ROMA",
         "BOT": "BOTAFOGO", "CHE": "CHELSEA", "MAM": "MAMELODI", "TOL": "TOLUCA", "INM": "INTER", "REN": "RENNES", "LIL": "LILLE", "GRE": "GRÊMIO", "EST": "ESTUDIANTES"}


def ease(u): u = max(0.0, min(1.0, u)); return 1 - (1 - u) ** 3
def back(u):
    u = max(0.0, min(1.0, u)); c = 1.70158; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2


@functools.lru_cache(64)
def L(k, h=200):
    try:
        im = Image.open(LG + k + ".png").convert("RGBA")
    except Exception:
        f = A(h * 0.4); s = NAMES.get(k, k); w = int(f.getlength(s) + h * 0.3); im = Image.new("RGBA", (w, int(h * 0.6)), (0, 0, 0, 0))
        d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, im.height - 1), 16, fill=CARVAO, outline=CREME, width=4); d.text((w / 2, im.height / 2), s, font=f, fill=CREME, anchor="mm"); return im
    im = im.crop(im.getchannel("A").getbbox()); im.thumbnail((h, h), Image.LANCZOS); return im


def put(img, el, x, y, t, t0=0.0, dur=0.32, rot=0, snd="pop_1", fade_only=False):
    """entra com escala 'back' + alpha; registra o evento sonoro."""
    if snd: EVENTS.append((round(t0, 2), snd))
    if t < t0: return
    u = (t - t0) / dur; a = min(1, u * 2.5); s = 1.0 if fade_only else 0.35 + 0.65 * back(u)
    e = el
    if rot: e = e.rotate(rot, expand=True, resample=Image.BICUBIC)
    if s != 1.0: e = e.resize((max(1, int(e.width * s)), max(1, int(e.height * s))), Image.BILINEAR)
    if a < 1: e = e.copy(); e.putalpha(e.getchannel("A").point(lambda v: int(v * a)))
    img.alpha_composite(e, (int(x - e.width / 2), int(y - e.height / 2)))


def flash(img, t, t0, col=CREME, a=150, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", img.size, col + (int(a * (1 - (t - t0) / d)),)))


def shake(t, t0, amp=16, dur=0.25):
    if t < t0 or t > t0 + dur: return 0
    return amp * (1 - (t - t0) / dur) * math.sin((t - t0) * 90)


def credit(img, s):
    d = ImageDraw.Draw(img); f = I(18, "Medium"); d.text((W - 24, H - 24), s, font=f, fill=(200, 200, 200), anchor="rs")


# ---------------- cenas ----------------
def versus(img, t, dur, final=False):
    put(img, title("A FINAL" if final else "QUARTA-FEIRA • CATAR", 70, VERDE), W / 2, 215, t, 0.0)
    put(img, crest_card(L("PAL", 280), "PALMEIRAS", "CAMPEÃO DA LIBERTADORES", None, 480, 540), W / 2 - 400, 560, t, 0.2, snd="whoosh_1")
    put(img, title("x", 160, CREME), W / 2, 560, t, 0.45)
    put(img, crest_card(L("PSG", 280), "PSG", "CAMPEÃO DA EUROPA", None, 480, 540), W / 2 + 400, 560, t, 0.6, snd="whoosh_2")
    put(img, pill("QUA 16/12 • 13H • AL RAYYAN", "info", 44), W / 2, 905, t, dur * 0.55, snd="ding")


def sangra(img, t, dur):
    put(img, L("PSG", 460), 470, 540, t, 0.0, snd="tambor_impacto")
    put(img, title("PARECE IMBATÍVEL.", 130, CREME), 1240, 400, t, 0.1)
    tm = dur * 0.5
    put(img, title("MAS NÃO É.", 220, CREME, ["NÃO"], VERMELHO), 1240 + shake(t, tm, 14), 620, t, tm, snd="tambor_impacto")
    flash(img, t, tm, VERMELHO, 90)


def promessa(img, t, dur):
    put(img, title("FICA ATÉ O FIM", 120, CREME, ["FIM"]), W / 2, 215, t, 0.0)
    items = [("ONDE O PSG SANGRA", 0.15), ("COMO O VERDÃO DERRUBA", 0.42), ("O JOGADOR MAIS PERIGOSO", 0.7)]
    for k, (s, f) in enumerate(items):
        c = card(1060, 160, VERDE if k < 2 else AMARELO); d = ImageDraw.Draw(c)
        d.text((44, 80), f"0{k + 1}", font=A(96), fill=VERDE if k < 2 else AMARELO, anchor="lm"); d.text((180, 80), s, font=A(82), fill=CREME, anchor="lm")
        put(img, c, 690, 400 + k * 210, t, dur * f, snd="whoosh_3")
    put(img, silhouette_reveal(620), 1560, 560, t, dur * 0.7, snd="coracao_batida")


def nao_dembele(img, t, dur):
    put(img, silhouette_reveal(800), W / 2, 520, t, 0.0, snd="coracao_batida")
    put(img, stamp("NÃO É O DEMBÉLÉ", 120, VERMELHO, -8), W / 2 + shake(t, 0.5, 14), 640, t, 0.5, snd="carimbo")


CAPS = ["QUEM É", "COMO JOGA", "ONDE SANGRA", "COMO DERRUBAR", "O PERIGOSO"]
CAP_T = {1: "QUEM É ESSE PSG", 2: "COMO ELE JOGA", 3: "ONDE O PSG SANGRA", 4: "COMO DERRUBAR O PSG", 5: "O MAIS PERIGOSO"}


def capitulo(img, t, dur, n):
    u = ease(t / 0.8)
    put(img, chapter(n, 5, CAP_T[n], 1400, u), W / 2, 470, t, 0.0, snd="whoosh_grave")
    put(img, progress(CAPS, n - 1, 1500), W / 2, H - 110, t, 0.3, snd=None, fade_only=True)


def estrelas(img, t, dur, fase=1):
    put(img, L("PSG", 150), 150, 215, t, 0.0, snd=None)
    if fase == 1: put(img, title("DESDE 2011 NAS MÃOS DO CATAR", 64, CREME, ["CATAR"]), 1050, 215, t, 0.1)
    for k, nm in enumerate(["NEYMAR", "MESSI", "MBAPPÉ"]):
        c = card(540, 380, AMARELO); d = ImageDraw.Draw(c); d.text((270, 150), nm, font=A(120), fill=CREME, anchor="mm")
        d.text((270, 290), "0 CHAMPIONS", font=I(44, "Black"), fill=VERMELHO, anchor="mm")
        x = 380 + k * 580
        if fase == 1: put(img, c, x, 590, t, 0.4 + 0.5 * k)
        else:
            u = ease((t - 0.2) / 0.8); c2 = c.copy(); c2.putalpha(c2.getchannel("A").point(lambda v: int(v * (1 - 0.65 * u))))
            img.alpha_composite(c2, (int(x - 270), int(590 - 190 + 60 * u)))
    if fase == 2:
        put(img, stamp("FORAM EMBORA", 110, VERMELHO, -4), W / 2, 850, t, 0.5, snd="carimbo")
        put(img, pill("AÍ VEIO A CHAMPIONS", "win", 56), 1050, 215, t, dur * 0.55, snd="ding")


def chamada(img, t, dur, txt, sub=None):
    img.alpha_composite(wave(1700, 200, ease(t / 0.6), 0.5, VERDE).resize((1700, 200)), (110, 760))
    put(img, callout(txt, sub, 120), W / 2, 470, t, 0.05, snd="whoosh_boom")


def resultados(img, t, dur, titulo, rows):
    put(img, title(titulo, 92, CREME, [w for w in titulo.split() if w in ("PERFEITO", "PÊNALTIS", "BRASILEIRO", "VENCER", "MONACO")]), W / 2, 215, t, 0.0)
    n = len(rows); y0 = 590 - (n - 1) * 105
    for k, (lg, a, b, kd) in enumerate(rows):
        put(img, result_row(L(lg, 120), a, b, kd, 1440, 170), W / 2, y0 + k * 210, t, 0.35 + k * max(0.35, dur * 0.18), snd="swipe_rapido")


def numero(img, t, dur, num, txt, nota, logo=None, foto=None):
    """número grande no centro + rótulo + anotação à mão; tudo entra no 1º segundo."""
    x0 = W / 2
    if foto:
        ph = foto_card(foto, 560); put(img, ph, 1450, 520, t, 0.0, snd=None); x0 = 700
    elif logo: put(img, L(logo, 200), 330, 470, t, 0.0, snd=None); x0 = 1080
    f = A(380); nw = f.getlength(num)
    if t > 0.1:
        u = ease((t - 0.1) / 0.4); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rectangle((x0 - nw / 2 - 30, 520, x0 - nw / 2 - 30 + (nw + 60) * u, 610), fill=AMARELO + (200,)); img.alpha_composite(lay)
    put(img, title(num, 380, CREME), x0, 450, t, 0.0, snd="bass_hit")
    put(img, title(txt, 96, VERDE), x0, 700, t, 0.3, snd=None)
    put(img, text_hand(nota, 62), x0, 810, t, 0.6, snd="tecla")


@functools.lru_cache(4)
def foto_card(path, w):
    im = Image.open(path).convert("RGB"); h = int(w * 1.15)
    sc = max(w / im.width, h / im.height); im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    cx_ = im.width // 2; y0 = max(0, (im.height - h) // 3); im = im.crop((max(0, cx_ - w // 2), y0, max(0, cx_ - w // 2) + w, y0 + h))
    c = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(c); d.rounded_rectangle((0, 0, w + 15, h + 15), 24, fill=VERDE)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 20, fill=255); c.paste(im, (8, 8), m); return c


def dembele(img, t, dur):
    put(img, title("TODO MUNDO OLHA PRO", 84, CREME), W / 2, 230, t, 0.0, snd=None)
    put(img, title("DEMBÉLÉ", 300, AMARELO), W / 2, 470, t, 0.15, snd="whoosh_boom")
    put(img, pill("BOLA DE OURO 2025", "info", 56), W / 2, 720, t, 0.5, snd="ding")


def tecnico(img, t, dur, fase=2):
    if fase == 1:
        put(img, foto_card("/home/claude/videos-sylence/toolkit/doc_psg/le_crop.png", 620), 1350, 520, t, 0.0, snd="obturador")
        put(img, title("O TÉCNICO", 110, VERDE), 560, 380, t, 0.1, snd=None); put(img, title("LUIS ENRIQUE", 150, CREME), 560, 540, t, 0.3, snd="bass_hit"); return
    put(img, foto_card("/home/claude/videos-sylence/toolkit/doc_psg/le_crop.png", 520), 1460, 520, t, 0.0, snd=None)
    put(img, title("LUIS ENRIQUE", 150, CREME), 640, 250, t, 0.0, snd=None)
    for k, (s_, kd) in enumerate([("TRÍPLICE COROA COM O BARCELONA • 2015", "win"), ("TÉCNICO DA SELEÇÃO DA ESPANHA", "dark"), ("BICAMPEÃO DA CHAMPIONS COM O PSG", "info")]):
        put(img, pill(s_, kd, 40), 640, 460 + k * 130, t, 0.4 + k * dur * 0.25, snd="swipe_rapido")


def revela(img, t, dur):
    flash(img, t, 0.0, AMARELO, 200, 0.2)
    put(img, foto_card("/home/claude/videos-sylence/toolkit/doc_psg/ferran_crop.png", 600), 1420, 560, t, 0.0, snd="bass_hit"); EVENTS.append((0.0, "obturador"))
    put(img, title("FERRAN", 230, CREME), 620, 430, t, 0.1, snd=None)
    put(img, title("TORRES", 230, VERDE), 620, 650, t, 0.2, snd=None)
    put(img, pill("O ARTILHEIRO DO PSG", "info", 48), 620, 860, t, 0.5, snd="ding")


def text_hand(s, size, col=AMARELO):
    f = C(size); w = int(f.getlength(s)) + 40; im = Image.new("RGBA", (w + 80, size + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((70, 10), s, font=f, fill=col); d.line([(8, size * 0.9), (40, size * 0.6)], fill=col, width=5); d.line([(40, size * 0.6), (28, size * 0.62)], fill=col, width=5)
    return im


def placar(img, t, dur, a, b, ga, gb, sub, nota=None):
    c = card(1500, 420, VERDE); d = ImageDraw.Draw(c)
    la, lb = L(a, 300), L(b, 300); c.alpha_composite(la, (int(240 - la.width / 2), int(210 - la.height / 2))); c.alpha_composite(lb, (int(1260 - lb.width / 2), int(210 - lb.height / 2)))
    d.text((750, 210), f"{ga} x {gb}", font=A(260), fill=CREME, anchor="mm")
    put(img, c, W / 2, 470, t, 0.0, snd="tambor_impacto")
    put(img, pill(sub, "dark", 46), W / 2, 770, t, 0.5)
    win = a if ga > gb else b
    if nota: put(img, pill(nota, "info", 44), W / 2, 880, t, 0.9, snd="ding"); return
    put(img, pill(NAMES.get(win, win) + " VENCEU", "win" if win in ("BOT", "PAL") else "info", 44), W / 2, 880, t, 0.9, snd="ding")


def desfalques(img, t, dur):
    put(img, title("FORA DA FINAL", 110, CREME, ["FORA"], VERMELHO), W / 2, 215, t, 0.0)
    for k, (nm, why) in enumerate([("DOUÉ", "LIGAMENTO DO JOELHO"), ("KVARATSKHELIA", "JOELHO • TEMPORADA ENCERRADA")]):
        c = card(760, 560, VERMELHO); d = ImageDraw.Draw(c); sil = silhouette_reveal(360, q=False); c.alpha_composite(sil, (int(380 - sil.width / 2), 10))
        f = A(96)
        while f.getlength(nm) > 700: f = A(f.size - 4)
        d.text((380, 440), nm, font=f, fill=CREME, anchor="mm"); d.text((380, 515), why, font=I(32, "Black"), fill=VERMELHO, anchor="mm")
        put(img, c, W / 2 - 420 + k * 840, 620, t, 0.2 + 0.3 * k)
        put(img, stamp("FORA", 90, VERMELHO, -10), W / 2 - 420 + k * 840 + 230, 400, t, 0.6 + 0.3 * k, snd="carimbo")


def reforcos(img, t, dur):
    put(img, title("OS REFORÇOS", 100, CREME, ["REFORÇOS"]), W / 2, 215, t, 0.0)
    for k, (nm, de, val) in enumerate([("FERRAN TORRES", "BARCELONA", "€ 48,5 MI"), ("AKLIOUCHE", "MONACO", "€ 50 MI")]):
        c = card(820, 460); d = ImageDraw.Draw(c); f = A(120)
        while f.getlength(nm) > 760: f = A(f.size - 4)
        d.text((410, 150), nm, font=f, fill=CREME, anchor="mm"); d.text((410, 280), "VEIO DO " + de, font=I(44, "Black"), fill=VERDE, anchor="mm")
        d.text((410, 375), val, font=C(80), fill=AMARELO, anchor="mm")
        put(img, c, W / 2 - 440 + k * 880, 600, t, 0.3 + 0.4 * k)


def tacas(img, t, dur):
    put(img, title("8 DIAS, 2 TAÇAS", 110, CREME, ["2", "TAÇAS"]), W / 2, 215, t, 0.0)
    put(img, crest_card(L("EST", 240), "LIBERTADORES", "28/11 • TETRA SOBRE O ESTUDIANTES", None, 560, 620), W / 2 - 340, 620, t, 0.4)
    put(img, crest_card(L("GRE", 240), "COPA DO BRASIL", "06/12 • 2 x 1 NO GRÊMIO • PENTA", None, 560, 620), W / 2 + 340, 620, t, dur * 0.5)


@functools.lru_cache(2)
def abel_cut():
    im = Image.open("/home/claude/videos-sylence/assets/fotos_cc/abel/cc_e1b75bde.jpg.cut.png").convert("RGBA"); im = im.crop(im.getchannel("A").getbbox())
    im.thumbnail((900, 960), Image.LANCZOS); return im


def abel(img, t, dur, fase=1):
    cut = abel_cut(); u = ease(t / 0.5)
    img.alpha_composite(cut, (int(1400 - cut.width / 2 + 80 * (1 - u)), int(H - cut.height)))
    if fase == 1:
        put(img, title("ABEL", 330, VERDE), 560, 430, t, 0.0, snd="whoosh_boom")
        put(img, title("FERREIRA", 120, CREME), 560, 640, t, 0.3, snd=None)
    else:
        put(img, title("13", 420, VERDE), 470, 420, t, 0.0, snd="tambor_impacto")
        put(img, title("TÍTULOS", 130, CREME), 470, 680, t, 0.25, snd=None)
        put(img, pill("O MAIS VENCEDOR DA HISTÓRIA DO PALMEIRAS", "win", 34), 560, 860, t, 0.7, snd="ding")
    credit(img, "Foto: NullReason / Wikimedia Commons, CC BY-SA 4.0")


def silhueta(img, t, dur, fase=1):
    put(img, title("O MAIS", 120, CREME), 480, 380, t, 0.0, snd=None)
    put(img, title("PERIGOSO", 190, AMARELO), 520, 540, t, 0.1, snd=None)
    s = silhouette_reveal(860); sc = 1 + (0.04 * math.sin(t * 6) if fase == 2 else 0)
    put(img, s.resize((int(s.width * sc), int(s.height * sc))), 1400, 600, t, 0.0, snd="coracao_batida", fade_only=True)
    put(img, pill("QUEM É?", "info", 48), 520, 760, t, 0.4, snd=None)


def resumo(img, t, dur):
    put(img, title("RESUMINDO", 100, CREME), W / 2, 215, t, 0.0)
    its = [("FAVORITO", "info"), ("SANGRA QUANDO PERDE A BOLA", "loss"), ("SEM DOUÉ E KVARATSKHELIA", "loss"), ("JÁ CAIU PRA UM BRASILEIRO", "win")]
    for k, (s, kd) in enumerate(its): put(img, pill(s, kd, 66), W / 2, 400 + k * 170, t, 0.3 + k * dur * 0.2, snd="pop_1")


def cta(img, t, dur):
    put(img, title("E AÍ, DÁ PRA GANHAR?", 110, CREME, ["GANHAR?"]), W / 2, 220, t, 0.0)
    put(img, comment_cta("DÁ PRA GANHAR", "COMENTA", "e deixa o seu placar", 1300).resize((1560, 276)), W / 2, 580, t, 0.4, snd="digitando")
    put(img, pill("PALMEIRAS ? x ? PSG", "info", 60), W / 2, 880, t, dur * 0.5)


def fim(img, t, dur):
    e = end_card(W, H); img.alpha_composite(e)
    EVENTS.append((0.0, "whoosh_boom"))


def chave(img, t, dur):
    put(img, title("O CAMINHO ATÉ A FINAL", 84, CREME, ["FINAL"]), W / 2, 215, t, 0.0)
    d = ImageDraw.Draw(img)
    put(img, crest_card(L("PAL", 200), "PALMEIRAS", "2 x 1 TOLUCA", None, 420, 480), 330, 600, t, 0.2)
    put(img, crest_card(L("MAM", 200), "MAMELODI", "CAMPEÃO DA ÁFRICA", None, 420, 480), 960, 600, t, dur * 0.45)
    put(img, crest_card(L("PSG", 200), "PSG", "JÁ ESPERA NA FINAL", None, 420, 480), 1590, 600, t, dur * 0.7)
    if t > 0.5:
        u = ease((t - 0.5) / 0.6); d.line((540, 600, 540 + 210 * u, 600), fill=VERDE, width=10)
    if t > dur * 0.6:
        u = ease((t - dur * 0.6) / 0.6); d.line((1170, 600, 1170 + 210 * u, 600), fill=CINZA, width=10)
    put(img, pill("SÁB 12/12 • 14H", "info", 40), 960, 870, t, dur * 0.55, snd=None)
    put(img, pill("QUA 16/12 • 13H", "dark", 40), 1590, 870, t, dur * 0.75, snd=None)


# ---------------- prancheta tática ----------------
PX0, PY0, PX1, PY1 = 345, 150, 1575, 900
def P(x, y): return (PX0 + (PX1 - PX0) * x, PY0 + (PY1 - PY0) * y)


def pitch(img):
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle((PX0 - 30, PY0 - 30, PX1 + 30, PY1 + 30), 26, fill=(14, 40, 28, 255))
    for k in range(10):
        if k % 2: d.rectangle((PX0 + (PX1 - PX0) * k / 10, PY0, PX0 + (PX1 - PX0) * (k + 1) / 10, PY1), fill=(16, 46, 32, 255))
    c = (190, 230, 205, 170); w = 4
    d.rectangle((PX0, PY0, PX1, PY1), outline=c, width=w); d.line((*P(0.5, 0), *P(0.5, 1)), fill=c, width=w)
    cx, cy = P(0.5, 0.5); r = (PY1 - PY0) * 0.13; d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c, width=w)
    for side in (0, 1):
        x0 = 0 if side == 0 else 1; s = 1 if side == 0 else -1
        d.rectangle((*sorted([P(x0, 0.2), P(x0 + s * 0.16, 0.8)])[0], *sorted([P(x0, 0.2), P(x0 + s * 0.16, 0.8)])[1]) if False else (min(P(x0, 0.2)[0], P(x0 + s * 0.16, 0.8)[0]), P(x0, 0.2)[1], max(P(x0, 0.2)[0], P(x0 + s * 0.16, 0.8)[0]), P(x0, 0.8)[1]), outline=c, width=w)
        d.rectangle((min(P(x0, 0.37)[0], P(x0 + s * 0.055, 0.63)[0]), P(x0, 0.37)[1], max(P(x0, 0.37)[0], P(x0 + s * 0.055, 0.63)[0]), P(x0, 0.63)[1]), outline=c, width=w)


def token(img, x, y, col, label=None, ring=None, r=30, glow=False):
    d = ImageDraw.Draw(img); X, Y = P(x, y)
    if glow:
        g = Image.new("RGBA", (r * 8, r * 8), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((r * 2, r * 2, r * 6, r * 6), fill=AMARELO + (200,)); g = g.filter(ImageFilter.GaussianBlur(r * 0.8))
        img.alpha_composite(g, (int(X - r * 4), int(Y - r * 4)))
    d.ellipse((X - r, Y - r, X + r, Y + r), fill=col, outline=ring or CREME, width=5)
    if label:
        f = I(24, "Black"); tw = f.getlength(label)
        d.rounded_rectangle((X - tw / 2 - 10, Y + r + 6, X + tw / 2 + 10, Y + r + 40), 8, fill=NOITE + (220,)); d.text((X, Y + r + 23), label, font=f, fill=CREME, anchor="mm")


def arrow(img, a, b, u, col=AMARELO, w=9, curve=0.15, dash=False):
    if u <= 0: return
    d = ImageDraw.Draw(img); (x0, y0), (x1, y1) = P(*a), P(*b)
    mx, my = (x0 + x1) / 2 + (y1 - y0) * curve, (y0 + y1) / 2 - (x1 - x0) * curve
    pts = []; n = 30
    for k in range(int(n * min(1, u)) + 1):
        s = k / n; pts.append(((1 - s) ** 2 * x0 + 2 * (1 - s) * s * mx + s * s * x1, (1 - s) ** 2 * y0 + 2 * (1 - s) * s * my + s * s * y1))
    if dash:
        for k in range(0, len(pts) - 1, 2): d.line(pts[k:k + 2], fill=col, width=w)
    elif len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")
    if u >= 1:
        ang = math.atan2(y1 - pts[-2][1], x1 - pts[-2][0])
        for da in (2.5, -2.5): d.line((x1, y1, x1 + 34 * math.cos(ang + da), y1 + 34 * math.sin(ang + da)), fill=col, width=w)


def zone(img, x0, y0, x1, y1, a, col=VERMELHO, label=None):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); (X0, Y0), (X1, Y1) = P(x0, y0), P(x1, y1)
    d.rounded_rectangle((X0, Y0, X1, Y1), 20, fill=col + (int(110 * a),), outline=col + (int(230 * a),), width=4)
    if label and a > 0.3: d.text(((X0 + X1) / 2, (Y0 + Y1) / 2), label, font=A(54), fill=CREME + (int(255 * a),), anchor="mm")
    img.alpha_composite(lay)


PSGC = (27, 42, 98); PALC = (18, 120, 60); BOTC = (30, 30, 30); OPC = (110, 116, 128)
PSG433 = {"GOL": (0.05, 0.5), "LE": (0.28, 0.13), "ZAG1": (0.2, 0.37), "MARQUINHOS": (0.2, 0.63), "HAKIMI": (0.28, 0.87),
          "M1": (0.42, 0.3), "VITINHA": (0.38, 0.5), "M3": (0.42, 0.7), "A1": (0.66, 0.18), "DEMBÉLÉ": (0.7, 0.5), "FERRAN": (0.66, 0.82)}
LBL = {"MARQUINHOS", "HAKIMI", "VITINHA", "DEMBÉLÉ", "FERRAN"}


def psg_tokens(img, shift=0.0, fb=0.0, glow=None, hide=()):
    for k, (x, y) in PSG433.items():
        if k in hide: continue
        xx = x + (shift if k != "GOL" else shift * 0.3)
        if k in ("LE", "HAKIMI"): xx += fb
        token(img, min(0.95, xx), y, PSGC, k if k in LBL else None, (220, 40, 50), glow=(k == glow))


def block442(img, col, x=0.8, labels=None, gap=0.09):
    pos = []
    for k, y in enumerate((0.2, 0.4, 0.6, 0.8)): pos.append((x + gap, y))
    for k, y in enumerate((0.18, 0.4, 0.6, 0.82)): pos.append((x, y))
    pos += [(x - gap, 0.4), (x - gap, 0.6), (0.96, 0.5)]
    for i, (a, b) in enumerate(pos): token(img, a, b, col, (labels or {}).get(i), CREME, r=26)
    return pos


def tatico(img, t, dur, modo):
    pitch(img); EVENTS.append((0.0, "whoosh_2"))
    for ta in {"psg_ataque": (0.5, 0.7), "transicao": (dur * 0.45, dur * 0.55), "botafogo": (dur * 0.45, dur * 0.55), "bola_parada": (0.8,), "pressao": (1.2,), "costas": (0.6,), "bloco": (1.4,)}.get(modo, ()):
        EVENTS.append((round(ta, 2), "swipe_rapido"))
    tag = {"psg_ataque": "COMO O PSG ATACA", "vitinha": "O CÉREBRO", "pressao": "PRESSÃO LÁ EM CIMA", "botafogo": "COMO O BOTAFOGO GANHOU",
           "costas": "ONDE ELE SANGRA", "bloco": "1 • BLOCO BAIXO", "transicao": "2 • TRANSIÇÃO", "bola_parada": "3 • BOLA PARADA"}[modo]
    put(img, pill(tag, "info" if modo in ("costas", "bloco", "transicao", "bola_parada") else "win", 34), W / 2, 80, t, 0.0, snd=None)
    u = ease((t - 0.4) / 1.4)
    if modo == "psg_ataque":
        psg_tokens(img, 0.12, 0.3 * u)
        arrow(img, (0.4, 0.87), (0.68, 0.87), (t - 0.5) / 0.8, AMARELO); arrow(img, (0.4, 0.13), (0.68, 0.13), (t - 0.7) / 0.8, AMARELO)
        for k, (a, b) in enumerate([("M1", "VITINHA"), ("VITINHA", "M3"), ("M3", "FERRAN"), ("VITINHA", "DEMBÉLÉ")]):
            pa, pb = PSG433[a], PSG433[b]; arrow(img, (pa[0] + 0.12, pa[1]), (pb[0] + 0.12, pb[1]), (t - dur * 0.45 - k * 0.35) / 0.4, CREME, 5, 0.05, True)
    elif modo == "vitinha":
        psg_tokens(img, 0.12, 0.3, glow="VITINHA")
        v = PSG433["VITINHA"]
        for k, o in enumerate(["M1", "M3", "DEMBÉLÉ", "HAKIMI", "LE"]):
            p = PSG433[o]; arrow(img, (v[0] + 0.12, v[1]), (p[0] + 0.12 + (0.3 if o in ("HAKIMI", "LE") else 0), p[1]), (t - 0.4 - k * 0.25) / 0.4, AMARELO, 5, 0.05, True)
    elif modo == "pressao":
        block442(img, OPC, 0.86, gap=0.05)
        psg_tokens(img, 0.04 + 0.06 * u, 0.2, hide=("A1", "DEMBÉLÉ", "FERRAN"))
        for k, (a, b) in enumerate([((0.88, 0.18), (0.95, 0.3)), ((0.88, 0.5), (0.95, 0.47)), ((0.84, 0.82), (0.93, 0.7))]):
            arrow(img, a, b, (t - 1.2 - 0.25 * k) / 0.4, VERMELHO, 7, 0.1)
    elif modo in ("botafogo", "bloco", "transicao"):
        col = BOTC if modo == "botafogo" else PALC
        lab = {7: "SOSA", 9: "FLACO"} if modo == "transicao" else None
        pos = block442(img, col, 0.84, lab, 0.06)
        psg_tokens(img, -0.02, 0.27, hide=("A1", "DEMBÉLÉ", "FERRAN"))
        if modo == "bloco":
            d = ImageDraw.Draw(img)
            for a, b in [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7)]:
                if t > 1.0: d.line((*P(*pos[a]), *P(*pos[b])), fill=VERDE, width=4)
            zone(img, 0.66, 0.12, 0.93, 0.88, min(1, max(0, (t - 1.4) / 0.6)) * 0.5, VERDE, "LINHAS JUNTAS")
        if modo in ("botafogo", "transicao"):
            zone(img, 0.3, 0.68, 0.55, 0.98, min(1, max(0, (t - 1.0) / 0.5)), VERMELHO, "ESPAÇO")
            arrow(img, (0.72, 0.75), (0.4, 0.86), (t - dur * 0.45) / 0.7, AMARELO, 10, 0.12)
            arrow(img, (0.72, 0.4), (0.3, 0.55), (t - dur * 0.55) / 0.7, AMARELO, 8, -0.1)
    elif modo == "costas":
        psg_tokens(img, 0.14, 0.34)
        a = min(1, max(0, (t - 0.6) / 0.6)) * (0.75 + 0.25 * math.sin(t * 5))
        zone(img, 0.3, 0.02, 0.58, 0.26, a, VERMELHO, "ESPAÇO"); zone(img, 0.3, 0.74, 0.58, 0.98, a, VERMELHO, "ESPAÇO")
    elif modo == "bola_parada":
        psg_tokens(img, -0.0, 0.0, hide=("A1", "FERRAN"))
        token(img, 0.1, 0.44, PALC, "GUSTAVO GÓMEZ", CREME, glow=True); token(img, 0.13, 0.6, PALC, None, CREME, r=26); token(img, 0.16, 0.36, PALC, None, CREME, r=26)
        d = ImageDraw.Draw(img); X, Y = P(0.0, 0.0); d.ellipse((X - 14, Y - 14, X + 14, Y + 14), fill=CREME)
        arrow(img, (0.0, 0.0), (0.1, 0.42), (t - 0.8) / 0.9, AMARELO, 9, 0.25)
        put(img, stamp("CABEÇA", 70, AMARELO, -8), *P(0.32, 0.45), t, 1.8, snd="carimbo")


SCENES = {k: v for k, v in globals().items() if callable(v) and k in (
    "versus", "sangra", "promessa", "nao_dembele", "capitulo", "estrelas", "chamada", "resultados", "numero", "placar", "desfalques",
    "reforcos", "tacas", "abel", "silhueta", "resumo", "cta", "fim", "chave", "tatico", "dembele", "revela", "tecnico")}
