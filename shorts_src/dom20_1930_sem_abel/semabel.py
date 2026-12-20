"""DOM 20/12 19:30 — notícia com debate de torcida sobre UMA pessoa: o Palmeiras começa o Paulistão 2027 sem o Abel
(férias prolongadas liberadas pela Leila) e, segundo o Portal do Palestra, sem titulares até a Supercopa — o clássico com o Santos (13/01) cai no meio.
Fontes: abcdoabc 13/12 (frase "Podem ter certeza absoluta de que eu não vou estar presente nos primeiros jogos do Paulistão"; formação alternativa),
CNN Brasil 14/12 (férias prolongadas concedidas pela Leila; estreia 10/01 x Capivariano; reapresentação 06/01),
Portal do Palestra (titulares só na Supercopa 24/01; base/reservas nas 3 primeiras rodadas), Gazeta Esportiva 25/11 (tabela FPF: 10/01 Capivariano x PAL,
13/01 PAL x Santos no Nubank Parque, 17/01 Primavera x PAL), Terra/A Bola 19/12 (4 títulos em 2026).
Foto: Commons "Abel-Ferreira-Palmeiras-Athletico-jul-2022" (SOCCER DIGITAL, CC BY-SA 4.0) — Abel SENTADO NO BANCO, ilustra a frase.
Visual: 1º frame NOVO = foto do Abel no banco em cartão + "CLÁSSICO" com PAL x SAN; tranco 0,85 s (flash + zoom seco); foto perde a cor e leva
X vermelho + carimbo "FORA DO BANCO"; citação em card; calendário com escudos reais (CPV, SAN, PRI) e a Supercopa; CTA CERTO/ERRADO."""
import sys, os, json, functools
from PIL import ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3/sab28b")
from extra import *
sys.modules.pop("scripts", None); sys.path.insert(0, HERE)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["blk"] = ((28, 28, 34), (6, 6, 8))
_G.PALETTE["pal"] = ((18, 112, 62), (4, 30, 16))
_G.PALETTE["san"] = ((40, 40, 46), (4, 4, 6))
_G.PALETTE["vs"] = ((70, 20, 26), (10, 4, 6))
_G._grad.cache_clear()
YEL = (255, 222, 40); PG = (22, 140, 74); FR = (200, 20, 30)
FOTO = "/home/claude/videos-sylence/assets/fotos_cc/abel/cc_e4571f8d.jpg"
CRED = "Foto: SOCCER DIGITAL / Wikimedia Commons, CC BY-SA 4.0"


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=14): return text_el(s, F("anton", size), col, st)


def emo(img, name, x, y, t, t0, sz=150):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


@functools.lru_cache(8)
def card(w, grey=False):
    """foto INTEIRA num cartão (borda branca + sombra), sem cortar o rosto"""
    im = Image.open(FOTO).convert("RGB"); h = int(w * im.height / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    if grey: im = ImageEnhance.Brightness(im.convert("L").convert("RGB")).enhance(0.75)
    pad = 16; o = Image.new("RGBA", (w + 2 * pad + 30, h + 2 * pad + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    d.rounded_rectangle((22, 26, w + 2 * pad + 22, h + 2 * pad + 26), 26, fill=(0, 0, 0, 140))
    d.rounded_rectangle((0, 0, w + 2 * pad, h + 2 * pad), 26, fill=(250, 250, 250, 255))
    o.paste(im, (pad, pad)); return o


@functools.lru_cache(4)
def face(sz, grey=False, ring=(255, 255, 255)):
    im = Image.open(FOTO).convert("RGB"); w, h = im.size; s = int(0.42 * w)
    x0, y0 = int(0.40 * w - s / 2), int(0.17 * h - s / 2); x0 = max(0, x0); y0 = max(0, y0)
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((sz, sz), Image.LANCZOS)
    if grey: im = im.convert("L").convert("RGB")
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255)
    o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    ImageDraw.Draw(o).ellipse((0, 0, sz - 1, sz - 1), outline=ring, width=12); return o


def credit(img, y, x=None):
    el = text_el(CRED, font("sb", 24), (235, 235, 235), 3); hw = el.width * 0.45 + 60
    x = cx if x is None else min(max(x, hw), W - hw); paste(img, el, x, y, 0.9)


def xmark(sz, col=(255, 40, 40)):
    sz = int(sz); im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im); w = int(sz * 0.14)
    for c, ww in ((INK, w + 12), (col, w)):
        d.line((sz * 0.1, sz * 0.1, sz * 0.9, sz * 0.9), fill=c, width=ww); d.line((sz * 0.9, sz * 0.1, sz * 0.1, sz * 0.9), fill=c, width=ww)
    return im


def calpage(w, day, mon="JAN", crest=None, col=(200, 20, 30), hl=False):
    w = int(w); h = int(w * 1.22); im = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((12, 14, w + 12, h + 14), 24, fill=(0, 0, 0, 120))
    d.rounded_rectangle((0, 0, w, h), 24, fill=(248, 246, 240), outline=YEL if hl else INK, width=12 if hl else 6)
    d.rounded_rectangle((0, 0, w, h * 0.24), 24, fill=col); d.rectangle((0, h * 0.14, w, h * 0.24), fill=col)
    d.text((w / 2, h * 0.12), mon, font=F("anton", int(h * 0.15)), fill=WHITE, anchor="mm")
    d.text((w / 2, h * 0.40), day, font=F("anton", int(h * 0.24)), fill=INK, anchor="mm")
    if crest:
        lg = logo(crest, int(h * 0.34)); im.alpha_composite(lg, (int(w / 2 - lg.width / 2), int(h * 0.58)))
    return im


def s0(img, t, T):  # gancho: Abel no banco -> FORA DO BANCO
    ta = wt(0, "abel", 1.3) - 0.1; tb = wt(0, "banco", 2.3) - 0.12; tz = 0.85
    grey = t > ta
    a = int(80 + 70 * abs(math.sin(t * 9)))
    ImageDraw.Draw(img).rectangle((0, 0, W - 1, H - 1), outline=(255, 40, 40, a), width=24)
    paste(img, big("CLÁSSICO", 200, YEL, 14), cx, 360, 1, 1.0 + 0.2 * max(0, 1 - t * 4), -2)
    pop(img, logo("PAL", 150), cx - 330, 545, t, 0.0, 0.2, -6)
    pop(img, logo("SAN", 150), cx + 330, 545, t, 0.05, 0.2, 6)
    pop(img, big("x", 90, WHITE, 10), cx, 545, t, 0.1, 0.2)
    zs = 1.0 + (0.16 * max(0, 1 - (t - tz) / 0.18) if t > tz else 0.04 * max(0, 1 - t * 3))
    paste(img, card(640, grey), cx + shake(t, tz, 14), 1060, 1, zs, -2 if t < tz else 1)
    flash(img, t, tz, (255, 255, 255), 190)
    if t > ta:
        flash(img, t, ta, (255, 40, 40), 150)
        pop(img, xmark(520), cx, 1060, t, ta, 0.18)
    if t > tb:
        pop(img, stamp("FORA DO BANCO", 88, RED), cx + shake(t, tb, 20, 0.3), 1210, t, tb, 0.18, -8)
    credit(img, 1440)


def s1(img, t, T):  # citação
    tc = wt(1, "certeza", 1.2) - 0.12; te = wt(1, "estar", 2.6) - 0.1
    pop(img, face(300), 230, 420, t, 0.0, 0.22, -4)
    pop(img, chip("ABEL FERREIRA", 56, WHITE, PG), 650, 380, t, 0.05, 0.2, 2)
    pop(img, chip("13/12 • ELE MESMO AVISOU", 40, INK, WHITE), 650, 470, t, 0.15, 0.2, -2)
    q = quote("Podem ter certeza absoluta: eu não vou estar presente nos primeiros jogos do Paulistão.", "ABEL FERREIRA", 960)
    pop(img, q, cx, 900, t, 0.1, 0.25, -1)
    if t > tc: pop(img, sticker2("CERTEZA ABSOLUTA", 64), cx + 120 + shake(t, tc, 10), 680, t, tc, 0.2, 5)
    if t > te:
        emo(img, "oculos", 860, 1230, t, te, 170)
        pop(img, chip("FÉRIAS PROLONGADAS", 58, INK, YEL), cx - 120, 1250, t, te + 0.05, 0.2, -3)
    credit(img, 590, 330)


def sticker2(s, size):
    el = text_el(s, F("anton", size), INK, 0); p = panel(el.width + 60, el.height + 30, YEL + (255,), 10, (0, 0, 0, 0))
    p.alpha_composite(el, (30, 15)); return p


def s2(img, t, T):  # calendário + Supercopa
    t1 = wt(2, "capivariano", 0.0) - 0.1; t2 = wt(2, "santos", 1.3) - 0.1; tt = wt(2, "titulares", 2.6) - 0.12; ts = wt(2, "supercopa", 3.3) - 0.12
    pop(img, big("PAULISTÃO 2027", 120, WHITE, 12), cx, 330, t, 0.0, 0.2, -2)
    if t < tt: pop(img, chip("SEM O ABEL", 52, WHITE, FR), cx, 455, t, 0.1, 0.2, 3)
    sc = 1.08 if t < tt else 0.78; y = 820 if t < tt else 640
    for k, (dd, cr, hl, tk) in enumerate([("10", "CPV", False, t1), ("13", "SAN", True, t2), ("17", "PRI", False, t2 + 0.55)]):
        if t > tk:
            x = cx + (k - 1) * 330
            pop(img, calpage(280 * sc, dd, "JAN", cr, (40, 40, 48), hl), x, y + (shake(t, tk, 8) if hl else 0), t, tk, 0.2, (-5, 0, 5)[k])
    if tt > t > t2 + 0.1: pop(img, chip("CLÁSSICO", 56, INK, YEL), cx, y + 250 * sc, t, t2 + 0.1, 0.2, -4)
    if t > tt:
        img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 70)))
        pop(img, big("TITULARES SÓ AQUI", 104, (90, 255, 140), 12), cx, 990, t, tt, 0.2, -2)
        pop(img, calpage(270, "24", "JAN", "FLA", (22, 140, 74), True), cx - 200, 1265, t, max(tt, ts) - 0.05, 0.22, -4)
        pop(img, trophy(260), cx + 170, 1250, t, max(tt, ts), 0.22)
        pop(img, chip("SUPERCOPA", 50, INK, YEL), cx + 170, 1430, t, max(tt, ts) + 0.1, 0.2, 3)
    paste(img, text_el("Fontes: CNN Brasil, Portal do Palestra, FPF", font("sb", 24), (230, 230, 230), 3), cx, 1665, 0.85)


def s3(img, t, T):  # CTA: CERTO x ERRADO
    tc = wt(3, "certo", 2.3) - 0.12; te = wt(3, "errado", 2.8) - 0.12; tm = wt(3, "comenta", 3.3) - 0.1
    pop(img, chip("13/01 • NUBANK PARQUE", 48, INK, YEL), cx, 300, t, 0.0, 0.2, -2)
    pop(img, logo("PAL", 210), cx - 300, 520, t, 0.05, 0.2, -6); pop(img, logo("SAN", 210), cx + 300, 520, t, 0.1, 0.2, 6)
    pop(img, big("x", 110, WHITE, 10), cx, 520, t, 0.1, 0.2)
    pop(img, face(260, True), cx, 800, t, 0.25, 0.2); pop(img, xmark(220), cx, 800, t, 0.45, 0.15)
    pop(img, chip("SEM ABEL • SEM TITULARES", 50, WHITE, FR), cx, 990, t, 0.5, 0.2, 2)
    if t > tc:
        pop(img, panel(440, 190, (22, 150, 74, 255), 30, (0, 0, 0, 0)), cx - 250, 1200, t, tc, 0.2, -4)
        pop(img, big("CERTO", 110, WHITE, 8), cx - 250, 1195, t, tc, 0.2, -4)
    if t > te:
        pop(img, panel(440, 190, (210, 24, 34, 255), 30, (0, 0, 0, 0)), cx + 250, 1200, t, te, 0.2, 4)
        pop(img, big("ERRADO", 110, WHITE, 8), cx + 250, 1195, t, te, 0.2, 4)
    if t > tm:
        p = panel(640, 110, (250, 250, 252, 255), 55, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((40, 55), "Comenta aqui...", font=font("bd", 46), fill=(110, 110, 120), anchor="lm")
        pop(img, p, cx, 1390, t, tm, 0.2); emo(img, "pensando", 930, 1290, t, tm + 0.1, 120)
    credit(img, 225)


SC = [s0, s1, s2, s3]
PAL = ["blk", "pal", "blk", "vs"]
MUS = os.environ.get("MUS", "Hustle")
S = Short("/home/claude/s20w", NEWS, SC, "PALMEIRAS • PAULISTÃO 2027", PAL, MUS, float(os.environ.get("MOFF", "0")))

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = [a for a, _ in S.segs]
    def at(i, w, d): return sg[i] + wt(i, w, d)
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.0, 0.3), ("pop_1", 0.05, 0.18), ("pop_1", 0.12, 0.18),
          ("glitch_1", 0.8, 0.45), ("tambor_impacto", 0.85, 0.35),
          ("buzzer", at(0, "abel", 1.3) - 0.1, 0.18), ("carimbo", at(0, "banco", 2.3) - 0.12, 0.45),
          ("pop_1", sg[1] + 0.02, 0.22), ("swish_1", sg[1] + 0.1, 0.2), ("tambor_impacto", at(1, "certeza", 1.2) - 0.12, 0.3), ("pop_1", at(1, "estar", 2.6) - 0.1, 0.25),
          ("whoosh_boom", sg[2] - _SE.pico("whoosh_boom"), 0.3), ("pop_1", at(2, "capivariano", 0.0) - 0.1, 0.25), ("tambor_impacto", at(2, "santos", 1.3) - 0.1, 0.35),
          ("pop_1", at(2, "santos", 1.3) + 0.45, 0.22), ("riser", at(2, "titulares", 2.6) - 0.12 - _SE.pico("riser"), 0.12), ("ding", at(2, "titulares", 2.6) - 0.12, 0.3),
          ("torcida_comemora", at(2, "supercopa", 3.3) - 0.1, 0.08),
          ("whoosh_boom", sg[3] - _SE.pico("whoosh_boom"), 0.35), ("tambor_impacto", sg[3] - 0.02, 0.45), ("pop_1", sg[3] + 0.25, 0.22), ("buzzer", sg[3] + 0.45, 0.12),
          ("ding", at(3, "certo", 2.3) - 0.12, 0.3), ("buzzer", at(3, "errado", 2.8) - 0.12, 0.2), ("digitando", at(3, "comenta", 3.3) - 0.1, 0.25)]
    ev += [("pop_1", a, 0.3) for a, _ in S.segs[1:]] + [("tambor_impacto", a, 0.2) for a, _ in S.segs[1:]]
    main(S, extra=ev)
