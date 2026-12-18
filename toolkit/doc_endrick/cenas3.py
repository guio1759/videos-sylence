"""Cenas do longo "ENDRICK: de 72 MILHÕES a 160 MINUTOS" (identidade Sylence v1). Base: toolkit/doc_maldicao/v2_identidade/cenas2.py + doc_psg/cenas.py."""
import sys, os, json, math, functools
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/doc_psg"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import cenas as PC
from cenas import put, L, flash, shake, ease, EVENTS, numero, resultados, chamada, text_hand, NAMES
from sylence_brand import *
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from roteiro import CAP_T, CAPS_N

W, H = 1920, 1080
NAMES.update({"SEL": "BRASIL", "NOR": "NORUEGA", "LYO": "LYON", "LIL": "LILLE", "CFC": "CORITIBA", "CAP": "ATHLETICO", "RMA": "REAL MADRID", "MIL": "MILAN", "SEV": "SEVILLA", "MET": "METZ", "BOT": "BOTAFOGO", "SAN": "SANTOS", "CAM": "ATLÉTICO-MG", "SAO": "SÃO PAULO", "LYO": "LYON", "CIE": "CIENCIANO", "MIR": "MIRASSOL",
              "GRE": "GRÊMIO", "INT": "INTER", "REM": "REMO", "COR": "CORINTHIANS", "NFO": "NOTT. FOREST", "ZEN": "ZENIT", "PAL": "PALMEIRAS", "PSG": "PSG", "VIT": "VITÓRIA"})
FD = "/home/claude/end/fotos"; FOTOS = {}
if os.path.exists(FD + "/creditos.json"):
    for k, v in json.load(open(FD + "/creditos.json")).items():
        if os.path.exists(f"{FD}/{k}.jpg"): FOTOS[k] = (f"{FD}/{k}.jpg", v["credit"])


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
    py0 = min(y1 + (270 if t2 else 170), 900 - (len(pills) - 1) * 95)
    for k, (s_, kd) in enumerate(pills): put(img, pill(s_, kd, 44), W / 2, py0 + k * 95, t, 0.5 + k * max(0.35, dur * 0.18), snd="swipe_rapido")
    if st: put(img, stamp(st, 110, globals()[st_col], -8), W / 2 + shake(t, dur * 0.5, 14), min(900, y1 + 350 + 105 * len(pills)), t, dur * 0.5, snd="carimbo")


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
    put(img, progress(CAPS_N, n - 1, 1600), W / 2, H - 110, t, 0.3, snd=None, fade_only=True)


def versus(img, t, dur, a, b, top, sa, sb, bottom=None, xout=False, st=None):
    put(img, title(top, 70, VERDE), W / 2, 200, t, 0.0, snd=None)
    put(img, crest_card(L(a, 280), NAMES.get(a, a), sa, None, 480, 540), W / 2 - 400, 560, t, 0.15, snd="whoosh_1")
    put(img, title("x", 160, CREME), W / 2, 560, t, 0.35, snd=None)
    put(img, crest_card(L(b, 280), NAMES.get(b, b), sb, None, 480, 540), W / 2 + 400, 560, t, 0.5, snd="whoosh_2")
    if bottom: put(img, pill(bottom, "loss", 44), W / 2, 905, t, dur * 0.6, snd="ding")
    if st: put(img, stamp(st, 110, VERMELHO, -6), W / 2, 900, t, dur * 0.6, snd="carimbo")



from cenas import pitch, token, arrow, P
from PIL import ImageFilter as _IF


def gancho(img, t, dur, fase=0, rec=False):
    """prancheta: BRASIL 0 x 0 NORUEGA. fase 0 = placar; 1 = Endrick cara a cara; 2 = chute pra fora."""
    if fase == 0 and not rec: EVENTS.append((0.0, "bass_hit"))
    pitch(img); d = ImageDraw.Draw(img)
    # placar no topo
    sc = card(760, 110, VERDE); ds = ImageDraw.Draw(sc)
    ds.text((380, 55), "BRASIL  0 x 0  NORUEGA", font=A(70), fill=CREME, anchor="mm")
    img.alpha_composite(sc, (int(W / 2 - 380), 18))
    if fase == 0 and not rec:
        put(img, callout("EI, VOCÊ", None, 80), 330, 230, t, 0.0, snd=None)
        put(img, pill("OITAVAS • 05/07/2026", "dark", 34), 300, 73, t, 0.3, snd=None)
        for k, (x, y) in enumerate([(0.62, 0.3), (0.7, 0.55), (0.66, 0.75), (0.82, 0.4), (0.84, 0.62), (0.96, 0.5)]):
            token(img, x, y, (200, 30, 45), None, r=24)
        for k, (x, y) in enumerate([(0.45, 0.35), (0.5, 0.6), (0.38, 0.5), (0.55, 0.8)]):
            token(img, x, y, AMARELO, None, r=24)
        return
    # fase 1/2: ataque do Brasil pela direita do gol norueguês (direita da tela)
    gx, gy = 1.0, 0.5
    u = ease(t / max(0.6, dur * 0.7)) if fase == 1 else 1.0
    ex, ey = 0.70 + 0.16 * u, 0.62 - 0.08 * u
    for (x, y) in [(0.80, 0.30), (0.78, 0.70), (0.88, 0.62)]: token(img, x, y, (200, 30, 45), None, r=24)
    token(img, 0.985, 0.5, (90, 90, 90), "NYLAND", r=26)
    token(img, ex, ey, AMARELO, "ENDRICK", r=32, glow=True)
    put(img, pill("ENTROU AOS 58'", "info", 34), 1640, 73, t, 0.2, snd=None)
    if fase == 1:
        if t > dur * 0.6: put(img, callout("CARA A CARA", None, 70), 520, 230, t, dur * 0.6, snd="riser")
        return
    # fase 2: chute pra fora
    v = ease((t - 0.25) / 0.45)
    if v > 0:
        arrow(img, (ex, ey), (1.03, 0.30), v, VERMELHO, 9, 0.05)
        bx, by = P(ex + (1.03 - ex) * v, ey + (0.30 - ey) * v); ImageDraw.Draw(img).ellipse((bx - 12, by - 12, bx + 12, by + 12), fill=CREME)
        if abs(t - 0.7) < 0.04: EVENTS.append((0.7, "torcida_aww"))
    put(img, stamp("PRA FORA", 120, VERMELHO, -8), W / 2 + shake(t, 0.75, 16), 560, t, 0.75, snd="carimbo")


@functools.lru_cache(4)
def cutout(key, h):
    im = Image.open(FOTOS[key][0]).convert("RGB"); r = h / im.height
    return im.resize((int(im.width * r), h), Image.LANCZOS)


def abertura(img, t, dur):
    key = next((k for k in ("e_pal23", "endrick", "e_liv3") if k in FOTOS), None)
    if key:
        put(img, fit_card(key, 640, 820), 1420, 540, t, 0.0, snd="obturador", fade_only=True)
        img.alpha_composite(lower_third("ENDRICK NO PALMEIRAS", "FOTO"), (40, 34)); credit(img, FOTOS[key][1])
    else: put(img, L("PAL", 520), 1420, 540, t, 0.0, snd="obturador")
    put(img, title("ENDRICK", 210, VERDE), 620, 330, t, 0.05, snd="whoosh_boom")
    put(img, pill("VENDIDO POR ATÉ € 72 MILHÕES", "win", 44), 620, 540, t, dur * 0.3, snd="swipe_rapido")
    put(img, pill("“O NOVO RONALDO”", "info", 44), 620, 650, t, dur * 0.55, snd="swipe_rapido")
    put(img, pill("HOJE: 160 MINUTOS NA TEMPORADA", "loss", 44), 620, 760, t, dur * 0.75, snd="swipe_rapido")


LINHA = [("2006", "TAGUATINGA"), ("2022", "PALMEIRAS"), ("2024", "REAL MADRID"), ("2026", "LYON"), ("2026", "COPA"), ("2027?", "MILAN?")]


def linha(img, t, dur, fim=False):
    put(img, title("A HISTÓRIA INTEIRA" if not fim else "TUDO ISSO ANTES DOS 20 ANOS", 96, CREME, ["INTEIRA", "20"]), W / 2, 200, t, 0.0, snd=None)
    d = ImageDraw.Draw(img); x0, x1, y = 200, 1720, 560
    u = ease(t / max(0.8, dur * 0.7)); d.line((x0, y, x0 + (x1 - x0) * u, y), fill=VERDE, width=8)
    for k, (a, b) in enumerate(LINHA):
        x = x0 + (x1 - x0) * k / (len(LINHA) - 1); tk = 0.2 + k * max(0.8, dur * 0.7) / len(LINHA)
        if t < tk: continue
        col = AMARELO if k == len(LINHA) - 1 else (VERMELHO if b == "COPA" else VERDE)
        d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=col, outline=CREME, width=4)
        put(img, title(a, 70, CREME), x, y - 90, t, tk, snd="pop_1")
        put(img, pill(b, "dark", 32), x, y + 90, t, tk + 0.1, snd=None)


def promessa(img, t, dur):
    put(img, callout("FICA ATÉ O FIM", "O NÚMERO QUE QUASE NINGUÉM OLHA", 110), W / 2, 330, t, 0.0, snd="whoosh_boom")
    put(img, silhouette_reveal(440, q=True).resize((300, 440)), W / 2, 720, t, 0.3, snd="coracao_batida", fade_only=True)


def frase(img, t, dur, txt, who):
    ws = txt.split(); lines, cur = [], ""
    for w in ws:
        if len(cur) + len(w) > 26: lines.append(cur.strip()); cur = ""
        cur += w + " "
    lines.append(cur.strip()); n = len(lines); y0 = 520 - (n - 1) * 62
    for k, ln in enumerate(lines):
        put(img, ftitle(ln, 110, CREME if k else CREME, None, 1700), W / 2, y0 + k * 124, t, 0.1 + k * 0.25, snd="tecla" if k == 0 else None)
    put(img, text_hand("— " + who.lower(), 60), W / 2, y0 + n * 124 + 40, t, 0.2 + n * 0.25, snd=None)


def barras(img, t, dur, titulo, itens):
    put(img, title(titulo, 84, CREME), W / 2, 170, t, 0.0, snd=None)
    mx = max(v for _, v, _ in itens); n = len(itens); y0 = 560 - (n - 1) * 80
    col = {"win": VERDE, "loss": VERMELHO, "info": CREME}
    for k, (nm, v, kd) in enumerate(itens):
        t0 = 0.3 + k * 0.4; y = y0 + k * 160
        if t < t0: continue
        u = ease((t - t0) / 0.7); d = ImageDraw.Draw(img)
        d.text((640, y), nm, font=A(64), fill=CREME, anchor="rm")
        w = 950 * v / mx * u; d.rounded_rectangle((680, y - 44, 680 + max(12, w), y + 44), 16, fill=col[kd])
        d.text((700 + w, y), str(round(v * u)), font=A(80), fill=AMARELO, anchor="lm")
        if abs(t - t0) < 0.04: EVENTS.append((round(t0, 2), "pop_1"))


def hattrick(img, t, dur):
    c = card(1500, 330, VERDE); d = ImageDraw.Draw(c)
    la, lb = L("LYO", 200), L("MET", 200); c.alpha_composite(la, (int(220 - la.width / 2), int(165 - la.height / 2))); c.alpha_composite(lb, (int(1280 - lb.width / 2), int(165 - lb.height / 2)))
    d.text((750, 165), "5 x 2", font=A(220), fill=CREME, anchor="mm")
    img.alpha_composite(c, (int(W / 2 - c.width / 2), 150))
    put(img, pill("LIGUE 1 • 25/01/2026", "dark", 40), W / 2, 540, t, 0.2, snd=None)
    for k in range(3):
        f = 0.15 + k * 0.22
        if t >= dur * f:
            EVENTS.append((round(dur * f, 2), "tambor_impacto"))
            put(img, title("⚽" if False else "GOL", 120, AMARELO), W / 2 - 360 + k * 360, 700, t, dur * f, snd=None)
            if t - dur * f < 0.12: flash(img, t, dur * f, VERDE, 80)
    put(img, stamp("HAT-TRICK", 110, AMARELO, -8), W / 2 + shake(t, dur * 0.82, 14), 830, t, dur * 0.82, snd="carimbo")


def gols_nor(img, t, dur):
    c = card(1500, 330, VERMELHO); d = ImageDraw.Draw(c)
    la, lb = L("SEL", 200), L("NOR", 200); c.alpha_composite(la, (int(220 - la.width / 2), int(165 - la.height / 2))); c.alpha_composite(lb, (int(1280 - lb.width / 2), int(165 - lb.height / 2)))
    marks = [(0.08, "79'  HAALAND", "loss", (0, 1)), (0.38, "89'  HAALAND", "loss", (0, 2)), (0.68, "90+7'  NEYMAR (PÊNALTI)", "info", (1, 2))]
    sc = (0, 0)
    for f, m, kd, s_ in marks:
        if t >= dur * f: sc = s_
    d.text((750, 165), f"{sc[0]} x {sc[1]}", font=A(220), fill=CREME, anchor="mm")
    img.alpha_composite(c, (int(W / 2 - c.width / 2), 150))
    for k, (f, m, kd, _) in enumerate(marks):
        if t >= dur * f:
            EVENTS.append((round(dur * f, 2), "tambor_impacto"))
            put(img, pill(m, kd, 48), W / 2, 600 + k * 115, t, dur * f, snd=None)
            if t - dur * f < 0.12: flash(img, t, dur * f, VERMELHO if kd == "loss" else CREME, 80)


def comentarios(img, t, dur):
    put(img, title("A NOITE NA INTERNET", 90, CREME, ["INTERNET"]), W / 2, 170, t, 0.0, snd=None)
    its = [("“PIPOQUEIRO”", 0.25, -4), ("“NA PRÓXIMA, FICA EM CASA”", 0.55, 3)]
    for k, (s_, f, rot) in enumerate(its):
        c = card(1200, 170, VERMELHO); d = ImageDraw.Draw(c)
        d.ellipse((30, 45, 110, 125), fill=CINZA); d.text((140, 85), s_, font=A(76), fill=CREME, anchor="lm")
        put(img, c, W / 2 + (k * 120 - 60), 430 + k * 250, t, dur * f, rot=rot, snd="swipe_rapido")
    put(img, pill("COMENTÁRIOS REPRODUZIDOS PELA IMPRENSA", "dark", 30), W / 2, 960, t, 0.4, snd=None)


def cta(img, t, dur):
    put(img, title("E EM JANEIRO?", 120, CREME, ["JANEIRO?"]), W / 2, 150, t, 0.0, snd=None)
    for k, (lg, nm) in enumerate([("MIL", "MILAN"), ("RMA", "REAL"), ("PAL", "PALMEIRAS")]):
        x = W / 2 + (k - 1) * 460
        put(img, crest_card(L(lg, 200), nm, "COMENTA " + nm, None, 400, 400), x, 470, t, 0.3 + k * 0.3, snd="whoosh_1")
    put(img, comment_cta("MILAN, REAL OU PALMEIRAS", "COMENTA", "e me fala o porquê", 1300).resize((1400, 247)), W / 2, 880, t, dur * 0.45, snd="digitando")


MUS = ["Ouroboros", "Sad Trio", "Rynos Theme", "Hidden Agenda", "Raving Energy", "Despair and Triumph", "Malicious", "Unity"]


def fim(img, t, dur):
    img.alpha_composite(end_card(W, H)); EVENTS.append((0.0, "whoosh_boom"))
    if t > 0.6:
        d = ImageDraw.Draw(img); f = I(19, "Medium")
        for k, s_ in enumerate(["Músicas: Kevin MacLeod (incompetech.com), CC BY 4.0 — " + ", ".join(MUS),
                                "Fotos: Wikimedia Commons (autores na tela e na descrição) • Escudos: uso informativo"]):
            d.text((W / 2, H * 0.82 + k * 34), s_, font=f, fill=(200, 200, 200), anchor="mm")


def numero(img, t, dur, num, txt, nota, logo=None, foto=None):
    x0 = W / 2; maxw = 1700
    if foto and foto in FOTOS:
        put(img, fit_card(foto, 560, 760), 1450, 540, t, 0.0, snd="obturador", fade_only=True); x0 = 680; maxw = 1000
        img.alpha_composite(lower_third("ENDRICK", "FOTO"), (40, 34)); credit(img, FOTOS[foto][1])
    elif logo and len(num) <= 4: put(img, L(logo, 220), 380, 470, t, 0.0, snd=None); x0 = 1060; maxw = 1100
    elif logo: put(img, L(logo, 150), W / 2, 150, t, 0.0, snd=None)
    el = ftitle(num, 340, CREME, None, maxw)
    if t > 0.1:
        u = ease((t - 0.1) / 0.4); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rectangle((x0 - el.width / 2 - 30, 540, x0 - el.width / 2 - 30 + (el.width + 60) * u, 600), fill=AMARELO + (190,)); img.alpha_composite(lay)
    put(img, el, x0, 450, t, 0.0, snd="bass_hit")
    put(img, ftitle(txt, 96, VERDE, None, maxw), x0, 700, t, 0.3, snd=None)
    put(img, text_hand(nota, 62), x0, 815, t, 0.6, snd="tecla")


SCENES = dict(foto=foto, texto=texto, placar=placar2, capitulo=capitulo, versus=versus, gancho=gancho, abertura=abertura, promessa=promessa,
              linha=linha, frase=frase, barras=barras, hattrick=hattrick, gols_nor=gols_nor, comentarios=comentarios, cta=cta, fim=fim,
              numero=numero, resultados=resultados, chamada=chamada)
