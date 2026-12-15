"""TER 15/12 19:30 — polêmica do dia: camisa comemorativa do "DECA" do Flamengo (Terra 14/12, loja oficial flamengo.com.br, Placar)
x 1987: STF manteve o Sport como único campeão de 1987 (STF notícias abr/2017, Conjur 19/04/2017; Gazeta Esportiva 03/2018 última instância).
Contagem: clube 10 (1980, 82, 83, 87, 92, 2009, 19, 20, 25, 26); pela Justiça 9; Palmeiras 12 (Revista Oeste 21/11/2026, Band)."""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/ter15b")
from extra import *
sys.modules.pop("scripts", None)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["fla"] = ((120, 10, 18), (12, 4, 6))
_G.PALETTE["blk"] = ((30, 30, 34), (6, 6, 8))
_G.PALETTE["stf"] = ((22, 30, 48), (5, 8, 14))
_G.PALETTE["pal"] = ((20, 120, 70), (4, 40, 22))
YEL = (255, 214, 0); GOLD = (240, 190, 60); FR = (200, 16, 32); PG = (16, 128, 66)
SEP = (238, 226, 200)


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=12, fn="anton"): return text_el(s, F(fn, size), col, st)


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def emo(img, name, x, y, t, t0, sz=150):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def grayify(im):
    return Image.merge("RGBA", (*im.convert("L").convert("RGB").split(), im.split()[3]))


@functools.lru_cache(4)
def fla_shirt(w=560, txt="DECA", gray=False):
    """camisa rubro-negra listrada (desenho próprio, sem marca) com patch dourado"""
    w = int(w); h = int(w * 1.05); im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    m = Image.new("L", (w, h), 0); dm = ImageDraw.Draw(m)
    body = [(w * .22, h * .12), (w * .38, h * .04), (w * .62, h * .04), (w * .78, h * .12), (w * 1.0, h * .30), (w * .88, h * .46),
            (w * .78, h * .40), (w * .78, h * .98), (w * .22, h * .98), (w * .22, h * .40), (w * .12, h * .46), (0, h * .30)]
    dm.polygon(body, fill=255)
    st = Image.new("RGBA", (w, h), (0, 0, 0, 255)); ds = ImageDraw.Draw(st)
    k = 0; y = 0
    while y < h:
        ds.rectangle((0, y, w, y + h * 0.085), fill=(FR if k % 2 == 0 else (14, 14, 16)) + (255,)); y += h * 0.085; k += 1
    im.paste(st, (0, 0), m)
    d = ImageDraw.Draw(im)
    d.polygon(body, outline=(0, 0, 0, 255), width=6)
    d.ellipse((w * .40, h * .0, w * .60, h * .10), fill=(0, 0, 0, 0))
    d.arc((w * .38, h * -0.03, w * .62, h * .13), 0, 180, fill=(10, 10, 10, 255), width=16)
    # patch dourado
    d.ellipse((w * .56, h * .20, w * .70, h * .34), fill=GOLD + (255,), outline=(120, 80, 10, 255), width=5)
    d.regular_polygon((w * .63, h * .27, w * .045), 5, fill=(160, 110, 20, 255))
    f = F("anton", int(w * 0.25)); d.text((w / 2, h * .62), txt, font=f, fill=GOLD + (255,), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0, 255))
    return grayify(im) if gray else im


def counter(code, n, col, sz=260, sub=None, star=False):
    p = Image.new("RGBA", (440, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((10, 10, 430, 610), 40, fill=(12, 12, 16, 235), outline=col + (255,), width=8)
    lg = logo(code, 170); p.alpha_composite(lg, (int(220 - lg.width / 2), 40))
    d.text((220, 380), str(n) + ("*" if star else ""), font=F("anton", sz), fill=WHITE, anchor="mm")
    if sub: d.text((220, 545), sub, font=font("blk", 34), fill=col, anchor="mm")
    return p


# ---------------- cenas ----------------
def s0(img, t, T):  # DECA x NOVE
    tj = wt(0, "justica", 1.9) - 0.1; td = wt(0, "deca", 1.26) - 0.05; tn = wt(0, "nove", 2.4) - 0.05
    img.alpha_composite(rays(W, H, cx, 820, T, (255, 120, 120), 14, 35))
    z = 1.0 + 0.35 * max(0, 1 - t * 4) + (0.10 * max(0, 1 - (t - td) * 5) if t > td else 0)
    g = t > tj
    paste(img, fla_shirt(600, "DECA", gray=g), cx + shake(t, tj, 18), 860, 1, z, -3)
    paste(img, logo("FLA", 150), 190, 470, 1, back(min(1, t / 0.25)))
    pop(img, big("DECA?", 190, GOLD if not g else (170, 170, 170), 14), cx, 360, t, -1, 0.2, -3)
    if t > tj:
        flash(img, t, tj, (255, 255, 255), 210, 0.14)
        pop(img, chip("A JUSTIÇA DIZ", 60, WHITE, INK), cx, 1170, t, tj, 0.18, 3)
    if t > tn:
        pop(img, stamp("NOVE", 190, RED), cx + 40 + shake(t, tn, 24), 900, t, tn, 0.18, -10)


def s1(img, t, T):  # 1987
    pop(img, chip("O PROBLEMA É", 58, WHITE, INK), cx, 430, t, 0.0, 0.2, -2)
    u = ease(min(1, t / 1.1)); yr = int(round(2026 - 39 * u))
    el = big(str(yr), 330, (60, 40, 20), 0, "anton")
    paste(img, el, cx + (shake(t, 1.1, 20) if t > 1.1 else 0), 680, 1, 1.0 + 0.12 * max(0, 1 - abs(t - 1.1) * 4))
    if t > 1.1:
        pop(img, newspaper(760, "1987", "COPA UNIÃO: FLAMENGO CAMPEÃO", "Módulo Verde, organizado pelo Clube dos 13", sepia=True, brand="JORNAL DA BOLA"),
            cx, 1180, t, 1.1, 0.3, 4)


def s2(img, t, T):  # Flamengo ganhou a Copa União mas não entrou em campo
    tn = wt(2, "nao", 1.6) - 0.1; ts = wt(2, "sport", 2.6) - 0.15; tg = wt(2, "guarani", 3.0) - 0.15
    paste(img, logo("FLA", 260), cx - 230, 560, 1, back(min(1, t / 0.3)) if t < 0.3 else 1.0)
    paste(img, trophy(220), cx + 200, 560, 1, back(min(1, (t - 0.1) / 0.3)) if t > 0.1 else 0.0, 5 * math.sin(t * 3))
    pop(img, chip("COPA UNIÃO 1987", 54, INK, GOLD), cx, 800, t, 0.15, 0.2, -2)
    if t > tn:
        p = panel(960, 470, (250, 246, 236, 255), 34, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((480, 60), "QUADRANGULAR FINAL DA CBF", font=font("blk", 44), fill=INK, anchor="mm")
        for k, (c, x) in enumerate((("FLA", 140), ("INT", 360), ("SPT", 600), ("GUA", 820))):
            lg = logo(c, 150)
            if c in ("FLA", "INT"): lg = grayify(lg)
            p.alpha_composite(lg, (int(x - lg.width / 2), 120))
            d.text((x, 330), "NÃO JOGOU" if c in ("FLA", "INT") else "JOGOU", font=font("blk", 30), fill=RED if c in ("FLA", "INT") else PG, anchor="mm")
        slide(img, p, cx, 1170, t, tn, 1000, 0.3)
        if t > ts: pop(img, stamp("AUSENTE", 96, RED), cx - 260 + shake(t, ts, 14), 1180, t, ts, 0.18, -12)


def s3(img, t, T):  # STF: Sport campeão de 87
    tc = wt(3, "campeao", 1.6) - 0.1; ts = wt(3, "sport", 2.8) - 0.15
    pop(img, chip("SUPREMO TRIBUNAL FEDERAL", 52, WHITE, (30, 50, 110)), cx, 330, t, 0.0, 0.2, -2)
    pop(img, newspaper(820, "ABRIL DE 2017", "STF MANTÉM O SPORT CAMPEÃO DE 1987", "1ª Turma rejeita recurso do Flamengo", brand="DIÁRIO DA BOLA"),
        cx, 760, t, 0.1, 0.3, -3)
    if t > ts:
        img.alpha_composite(rays(W, H, cx, 1150, T, (255, 220, 140), 14, 55))
        paste(img, logo("SPT", 260), cx - 130, 1140, 1, back(min(1, (t - ts) / 0.3)))
        paste(img, trophy(220), cx + 170, 1150, 1, back(min(1, (t - ts - 0.08) / 0.3)) if t > ts + 0.08 else 0)
        pop(img, chip("ÚNICO CAMPEÃO DE 87", 54, INK, YEL), cx, 1345, t, ts + 0.2, 0.2, 3)
    if tc < t < ts: flash(img, t, tc, (255, 255, 255), 120, 0.1)


def s4(img, t, T):  # mesmo com 10, atrás dos 12 do Palmeiras
    tp = wt(4, "palmeiras", 3.2) - 0.25; t10 = wt(4, "dez", 1.4) - 0.1; t12 = wt(4, "doze", 2.9) - 0.1
    pop(img, chip("PRESTA ATENÇÃO", 56, INK, YEL), cx, 360, t, 0.0, 0.18, -3)
    if t > t10 - 0.3:
        slide(img, counter("FLA", 10 if t > t10 else 9, FR, sub="* 9 PRA JUSTIÇA", star=t > t10), cx - 240, 900, t, t10 - 0.3, -900, 0.3)
    if t > t12 - 0.3:
        if t > tp: img.alpha_composite(rays(W, H, cx + 240, 900, T, (150, 255, 180), 14, 60))
        slide(img, counter("PAL", 12, (40, 220, 120), sz=280, sub="BRASILEIRÕES"), cx + 240, 900, t, t12 - 0.3, 900, 0.3)
        if t > tp: pop(img, big("AINDA ATRÁS", 110, YEL), cx + shake(t, tp, 14), 1330, t, tp, 0.2, -3)
        emo(img, "olhos", 900, 520, t, tp + 0.2, 140)


def s5(img, t, T):  # CTA DECA ou ENEA
    for k, (c, y, s_) in enumerate(((FR, 560, "DECA"), ((40, 40, 46), 1040, "ENEA"))):
        p = panel(980, 420, c + (255,), 44, (255, 255, 255, 120))
        u = ease(min(1, max(0, t - 0.06 * k) / 0.25)); dx = (1 - u) * (1200 if k else -1200)
        paste(img, p, cx + dx, y, 1)
        paste(img, big(s_, 200, GOLD if k == 0 else WHITE, 12), cx + dx - 120, y, 1, 1.0, -3 if k == 0 else 3)
        badge = Image.new("RGBA", (130, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(badge)
        d.ellipse((5, 5, 125, 125), fill=WHITE, outline=INK, width=6); d.text((65, 68), "AB"[k], font=F("anton", 86), fill=c, anchor="mm")
        paste(img, badge, 130 + dx, y - 150, 1)
        paste(img, logo("FLA", 170) if k == 0 else grayify(logo("FLA", 170)), cx + 330 + dx, y, 1)
    p = Image.new("RGBA", (190, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.ellipse((6, 6, 184, 184), fill=YEL, outline=INK, width=8); d.text((95, 99), "OU", font=F("anton", 84), fill=INK, anchor="mm")
    paste(img, p, cx, 800, 1, back(min(1, t / 0.25)), 6 * math.sin(t * 7))
    tm = wt(5, "comenta", 1.0) - 0.1
    if t > tm:
        c = panel(900, 170, (255, 255, 255, 255), 30, (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.ellipse((24, 35, 124, 135), fill=(200, 200, 205)); tx = "ENEA, e marquei o @..."
        n = int(len(tx) * min(1, max(0, t - tm) / 1.2)); d.text((150, 85), tx[:n] + ("|" if int(t * 4) % 2 else ""), font=font("blk", 50), fill=INK, anchor="lm")
        pop(img, c, cx, 1330, t, tm, 0.25)


import inspect as _ins, textwrap as _tw
_src = _tw.dedent(_ins.getsource(Short.caption)).replace("sp = 22", "sp = 36")
_ns = {}; exec(_src, globals(), _ns); Short.caption = _ns["caption"]

SC = [s0, s1, s2, s3, s4, s5]
PAL = ["fla", "sepia", "blk", "stf", "pal", "blk"]
S = Short("/home/claude/ter15b", NEWS, SC, "FLAMENGO DECA? • A POLÊMICA", PAL, "Spy_Glass", 0.0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    s = S.segs
    t0 = s[0][0]
    ev = [("whoosh_boom", 0.0, 0.3), ("pop_1", 0.05, 0.3), ("ding", wt(0, "deca", 1.26) - 0.05, 0.18),
          ("glitch_1", wt(0, "justica", 1.9) - 0.1, 0.3), ("tambor_impacto", wt(0, "nove", 2.4) - 0.05 - _SE.pico("tambor_impacto") + 0.05, 0.8),
          ("carimbo", wt(0, "nove", 2.4) - 0.05, 0.4)]
    ev += [("swipe_rapido", s[1][0] + 0.05, 0.3), ("tecla", s[1][0] + 0.4, 0.2), ("tambor_impacto", s[1][0] + 1.1, 0.4), ("obturador", s[1][0] + 1.15, 0.25)]
    ev += [("torcida_comemora", s[2][0] + 0.1, 0.18), ("pop_1", s[2][0] + 0.02, 0.45), ("swish_1", s[2][0] + wt(2, "nao", 1.6) - 0.1, 0.3),
           ("buzzer", s[2][0] + wt(2, "nao", 1.6), 0.13), ("carimbo", s[2][0] + wt(2, "sport", 2.6) - 0.15, 0.4)]
    ev += [("whoosh_boom", s[3][0] - _SE.pico("whoosh_boom"), 0.35), ("apito_juiz", s[3][0] + 0.05, 0.2), ("obturador", s[3][0] + 0.15, 0.25),
           ("riser", s[3][0] + wt(3, "sport", 2.8) - 0.15 - _SE.pico("riser"), 0.14), ("tambor_impacto", s[3][0] + wt(3, "sport", 2.8) - 0.15, 0.45),
           ("ding", s[3][0] + wt(3, "sport", 2.8) + 0.05, 0.15)]
    ev += [("pop_1", s[4][0] + 0.02, 0.3), ("swish_1", s[4][0] + wt(4, "dez", 1.4) - 0.3, 0.3), ("tique", s[4][0] + wt(4, "dez", 1.4) - 0.1, 0.35),
           ("swish_1", s[4][0] + wt(4, "doze", 2.9) - 0.3, 0.3), ("tambor_impacto", s[4][0] + wt(4, "palmeiras", 3.2) - 0.25, 0.45),
           ("torcida_grito_homens", s[4][0] + wt(4, "palmeiras", 3.2) - 0.2, 0.12)]
    ev += [("whoosh_boom", s[5][0] - _SE.pico("whoosh_boom") + 0.1, 0.4), ("pop_1", s[5][0] + 0.1, 0.25),
           ("digitando", s[5][0] + wt(5, "comenta", 1.0), 0.2), ("ding", s[5][1] - 0.2, 0.15)]
    main(S, extra=ev)
