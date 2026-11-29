"""Cenas do documentário (registradas em SCN). Assinatura: f(img, t, dur, T)."""
from __main__ import *  # noqa
import __main__ as M
cx, cy = W / 2, H / 2
def clamp(u, a=0.0, b=1.0): return max(a, min(b, u))
def fullclip(img, src):
    M.S.noz = True; clip(img, "/home/claude/doc/clips/sosafull", src, src0=0.0, credit="Imagens: transmissão")


def w(word, nth=0, d=0.4): return M.S.wt(M.S.i, word, nth, d)


# ============ CAPÍTULO 1 — 1968 (sépia) ============
@sc("cap1")
def _(img, t, d, T): chapter_card(img, t, T, 1, "A PRIMEIRA FERIDA", "centst", "sepia")

@sc("map68")
def _(img, t, d, T):
    bgc(img, "sepia", T); dr = ImageDraw.Draw(img)
    pts = {"SÃO PAULO": (1420, 330), "MONTEVIDÉU": (820, 760), "LA PLATA": (560, 690)}
    for k, (nm, (x, y)) in enumerate(pts.items()):
        u = ease((t - 0.3 - 0.35 * k) / 0.4)
        if u <= 0: continue
        r = 18 * u; dr.ellipse((x - r, y - r, x + r, y + r), fill=AMB, outline=INK, width=4)
        paste(img, tx(nm, 50, WHITE), x, y - 55, u)
    if t > 1.2:
        u = ease((t - 1.2) / 1.0); a, b = pts["SÃO PAULO"], pts["MONTEVIDÉU"]
        dr.line((a, (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)), fill=(255, 255, 255), width=6)
    pop(img, datestamp("MAIO • 1968", 56), 360, 170, t, 0.0)
    pop(img, tx("2ª FINAL DO PALMEIRAS", 90, WHITE), 1250, 900, t, w("segunda") - 0.2)

@sc("pal68")
def _(img, t, d, T):
    bgc(img, "sepia", T); pop(img, logo("PAL", 300), 330, 480, t, 0.0, 0.35)
    names = [("ADEMIR DA GUIA", "O DIVINO", "ademir"), ("DUDU", "VOLANTE", "dudu"), ("SERVÍLIO", "ATACANTE", "servílio"), ("TUPÃZINHO", "ARTILHEIRO DA LIBERTADORES", "tupãzinho")]
    for k, (nm, sub, kw) in enumerate(names):
        slide(img, namecard(nm, sub, 880), 1150, 220 + 180 * k, t, w(kw, d=0.6 + 0.8 * k) - 0.2, 600)

@sc("est68")
def _(img, t, d, T):
    kb(img, "laplata", t, d, "sepia", dim=170)
    pop(img, logo("EST", 330), 420, 500, t, 0.1, 0.35)
    pop(img, tx("ESTUDIANTES DE LA PLATA", 96, WHITE), 1180, 420, t, 0.4)
    pop(img, namecard("OSVALDO ZUBELDÍA", "TÉCNICO", 760, (200, 20, 30)), 1180, 620, t, w("zubeldía") - 0.3)

@sc("zubel")
def _(img, t, d, T):
    if t < w("juan") - 0.2:
        bgc(img, "red", T)
        for k, (s, kw) in enumerate((("MARCAÇÃO DURA", "marcação"), ("PROVOCAÇÃO", "provocação"), ("BOLA PARADA", "bola"))):
            pop(img, stamp(s, 100, (240, 230, 220)), cx + (k - 1) * 120, 260 + 210 * k, t, w(kw) - 0.15, 0.25, (-6, 4, -3)[k])
        pop(img, namecard("BILARDO", "MEIO-CAMPO", 560, (200, 20, 30)), 1500, 900, t, w("bilardo") - 0.2)
    else:
        u = t - (w("juan") - 0.2)
        kb(img, "brujas", u, d - w("juan"), "sepia", (1.05, 1.15), dim=140)
        pop(img, namecard("JUAN RAMÓN VERÓN", "ATACANTE • 1968", 860, (200, 20, 30)), 560, 260, u, 0.0)
        pop(img, stamp("LA BRUJA", 170, RED), cx + shake(t, w("bruja") , 14), 640, t, w("bruja") - 0.2, 0.3, -7)

@sc("ida")
def _(img, t, d, T):
    bgc(img, "sepia", T)
    pop(img, datestamp("IDA • LA PLATA • 02/05/1968", 44), cx, 120, t, 0.0)
    pop(img, pitch(900, 520, t, [(0.3, 0.6), (0.6, 0.35), (0.85, 0.55), (0.99, 0.5)], w("servílio") - 0.2, 1.0), 560, 560, t, 0.1)
    g = t > w("servílio") + 0.6
    pop(img, scorebox("EST", "PAL", 0, 1 if g else 0, 120), 1440, 460, t, 0.2)
    if g: pop(img, chip("SERVÍLIO ⚽", 50, INK, AMB) if False else chip("GOL: SERVÍLIO", 50, INK, AMB), 1440, 680, t, w("servílio") + 0.6)

@sc("ida2")
def _(img, t, d, T):
    bgc(img, "red", T); tv, tf = w("verón") - 0.2, w("flores") - 0.2
    pop(img, odometer(83 if t < tf else 87, 2, 200, t - (w("trinta") - 0.2), 0.7), 420, 520, t, w("trinta") - 0.2)
    pop(img, tx("MIN", 70, AMB), 420, 700, t, w("trinta"))
    ga = 2 if t > tf else (1 if t > tv else 0)
    pop(img, scorebox("EST", "PAL", ga, 1, 130), 1300 + shake(t, tv, 16) + shake(t, tf, 16), 440, t, 0.0)
    pop(img, chip("83' VERÓN", 54, WHITE, RED), 1150, 680, t, tv)
    pop(img, chip("87' FLORES", 54, WHITE, RED), 1470, 680, t, tf)

@sc("volta")
def _(img, t, d, T):
    bgc(img, "sepia", T)
    pop(img, datestamp("VOLTA • PACAEMBU • 07/05/1968", 44), cx, 120, t, 0.0)
    pop(img, scorebox("PAL", "EST", 3, 1, 140), cx, 420, t, w("responde") - 0.2)
    for k, (s, kw) in enumerate((("TUPÃZINHO 2x", "tupãzinho"), ("RINALDO", "rinaldo"))):
        pop(img, chip(s, 58, INK, AMB), cx - 250 + 500 * k, 700, t, w(kw) - 0.2, 0.3, (-3, 3)[k])

@sc("regra")
def _(img, t, d, T):
    bgc(img, "navy", T)
    pop(img, tx("REGULAMENTO DE 1968", 80, AMB), cx, 220, t, 0.0)
    pop(img, stamp("SEM SALDO DE GOLS", 120, RED), cx, 430, t, w("saldo") - 0.2, 0.3, -4)
    tb = w("terceiro") - 0.3
    pop(img, crest("PAL", 150), 520, 750, t, w("vitória") - 0.2); pop(img, tx("1 VITÓRIA", 60), 520, 880, t, w("vitória"))
    pop(img, crest("EST", 150), 1000, 750, t, w("vitória") + 0.2); pop(img, tx("1 VITÓRIA", 60), 1000, 880, t, w("vitória") + 0.3)
    pop(img, tx("= 3º JOGO", 110, AMB), 1480, 780, t, tb)

@sc("cent68")
def _(img, t, d, T):
    kb(img, "cent30", t, d, "sepia", (1.0, 1.15), (0.5, 0.55), (0.5, 0.45), dim=110)
    pop(img, datestamp("16 DE MAIO DE 1968", 60), cx, 200, t, w("dezesseis") - 0.2)
    pop(img, tx("ESTÁDIO CENTENÁRIO", 140, WHITE, "anton", 8), cx, 820, t, w("centenário") - 0.25)
    pop(img, tx("MONTEVIDÉU", 70, AMB), cx, 940, t, w("montevidéu") - 0.2)

@sc("des")
def _(img, t, d, T):
    kb(img, "centst", t, d, "sepia", dim=180, blur=4); tr, tv = w("ribaudo") - 0.2, w("verón") - 0.2
    ga = 2 if t > tv else (1 if t > tr else 0)
    pop(img, datestamp("JOGO DESEMPATE • CENTENÁRIO", 44), cx, 140, t, 0.0)
    pop(img, scorebox("EST", "PAL", ga, 0, 150), cx + shake(t, tr) + shake(t, tv), 440, t, 0.1)
    pop(img, chip("13' RIBAUDO", 56, WHITE, RED), cx - 260, 720, t, tr)
    pop(img, chip("82' VERÓN", 56, WHITE, RED), cx + 260, 720, t, tv)

@sc("ferida")
def _(img, t, d, T):
    bgc(img, "red", T); pop(img, logo("EST", 220), cx, 240, t, 0.0)
    for k, (y, kw, nth) in enumerate((("1968", "campeão", 0), ("1969", "sessenta", 0), ("1970", "setenta", 0))):
        x = cx + (k - 1) * 380; t0 = w(kw, nth) - 0.2 if k else w("campeão") - 0.2
        pop(img, trophy(240), x, 600, t, t0, 0.3, (-4, 0, 4)[k]); pop(img, chip(y, 56, INK, WHITE), x, 780, t, t0 + 0.1)
    pop(img, stamp("TRI SEGUIDO", 120, AMB), cx, 940, t, w("tricampeão") - 0.2, 0.3, -5)

@sc("ferida2")
def _(img, t, d, T):
    kb(img, "centw", t, d, "gray", dim=150)
    pop(img, tx("GUARDA ESSE NOME:", 80, WHITE), cx, 380, t, w("guarda") - 0.2)
    pop(img, stamp("CENTENÁRIO", 170, AMB), cx + shake(t, w("centenário"), 12), 560, t, w("centenário") - 0.2, 0.3, -5)


# ============ CAPÍTULO 2 ============
@sc("cap2")
def _(img, t, d, T): chapter_card(img, t, T, 2, "O ESTÁDIO MALDITO", "centw2", "gray")

def final_row(img, t, y0, items, t0s):
    for k, ((yr, opp, res, sub, ok), t0) in enumerate(zip(items, t0s)):
        x = 330 + 420 * k
        pop(img, tx(yr, 96, WHITE), x, y0, t, t0)
        pop(img, crest(opp, 150), x, y0 + 170, t, t0 + 0.1)
        pop(img, chip(res, 46, INK, AMB), x, y0 + 300, t, t0 + 0.2)
        pop(img, xmark(90, ok), x + 110, y0 + 110, t, t0 + 0.3)
        if sub: pop(img, tx(sub, 40, (220, 220, 220), "anton", 4), x, y0 + 380, t, t0 + 0.25)

@sc("t61")
def _(img, t, d, T):
    kb(img, "centw", t, d, "gray", dim=170)
    pop(img, tx("1961", 220, WHITE, "anton", 10), 520, 420, t, 0.0)
    pop(img, tx("1ª FINAL DO PALMEIRAS", 60, AMB), 520, 600, t, w("primeira") - 0.2)
    pop(img, scorebox("PEÑ", "PAL", 1, 0, 120, "NO CENTENÁRIO"), 1360, 520, t, w("peñarol") - 0.2)

@sc("tl")
def _(img, t, d, T):
    bgc(img, "gray", T)
    final_row(img, t, 260, [("1961", "PEÑ", "PEÑAROL", "CENTENÁRIO", False), ("1968", "EST", "ESTUDIANTES", "CENTENÁRIO", False)], [0.1, w("derrotas") - 0.2])
    pop(img, stamp("MONTEVIDÉU", 120, RED), 1400, 520, t, w("montevidéu") - 0.2, 0.3, -6)

@sc("t99")
def _(img, t, d, T):
    kb(img, "allianz", t, d, "color", dim=160)
    pop(img, tx("1999", 200, GOLD, "anton", 10), 480, 380, t, w("noventa") - 0.2)
    pop(img, trophy(300), 480, 700, t, w("título") - 0.1 if w("título") < 1 else 0.3)
    pop(img, namecard("FELIPÃO", "TÉCNICO", 600), 1300, 360, t, w("felipão") - 0.2)
    pop(img, chip("PÊNALTIS x DEPORTIVO CALI", 50, INK, AMB), 1300, 560, t, w("pênaltis") - 0.2)
    pop(img, stamp("CAMPEÃO", 120, GREEN), 1300, 760, t, w("cali") + 0.2, 0.3, -5)

@sc("t00")
def _(img, t, d, T):
    bgc(img, "navy", T)
    pop(img, tx("2000", 200, WHITE, "anton", 10), 480, 420, t, w("ano") - 0.2)
    pop(img, crest("BOC", 260), 1300, 400, t, w("boca") - 0.2)
    pop(img, chip("PÊNALTIS • MORUMBI", 56, WHITE, RED), 1300, 640, t, w("pênaltis") - 0.2)
    pop(img, xmark(140), 480, 700, t, w("dor") - 0.1)

@sc("t00b")
def _(img, t, d, T):
    kb(img, "torcida", t, d, "gray", dim=170)
    if t > w("vinte") - 0.3: pop(img, odometer(20, 2, 230, t - w("vinte") + 0.3, 0.8), cx - 150, 430, t, w("vinte") - 0.3)
    pop(img, tx("ANOS", 140, AMB), cx + 230, 430, t, w("anos") - 0.2)
    pop(img, tx("CHEGANDO PERTO...", 90, WHITE), cx, 700, t, w("perto") - 0.2)


# ============ CAPÍTULO 3 ============
@sc("cap3")
def _(img, t, d, T): chapter_card(img, t, T, 3, "O HOMEM QUE MUDOU TUDO", "abel2")

@sc("abel")
def _(img, t, d, T):
    kb(img, "abel2", t, d, "color", (1.05, 1.15), (0.5, 0.35), (0.48, 0.3), dim=120)
    pop(img, namecard("ABEL FERREIRA", "PORTUGAL • 41 ANOS • 2020", 820), 520, 860, t, w("abel") - 0.3)
    pop(img, chip("QUASE NINGUÉM CONHECIA", 46, INK, AMB), 1450, 200, t, w("ninguém") - 0.2, 0.3, 3)

@sc("t20")
def _(img, t, d, T):
    bgc(img, "green", T); tb = w("breno") - 0.25
    pop(img, datestamp("MARACANÃ • 30/01/2021", 44), cx, 110, t, 0.0)
    pop(img, scorebox("PAL", "SAN", 1 if t > tb else 0, 0, 130), 1300 + shake(t, tb), 400, t, 0.1)
    if t > w("noventa") - 0.3: pop(img, odometer(99, 2, 190, t - w("noventa") + 0.3, 0.6), 420, 420, t, w("noventa") - 0.3)
    pop(img, tx("MIN", 60, AMB), 420, 590, t, w("noventa"))
    pop(img, pitch(760, 420, t, [(0.55, 0.15), (0.86, 0.45), (0.995, 0.5)], tb, 0.8), 1300, 760, t, tb - 0.2)
    pop(img, chip("BRENO LOPES, DE CABEÇA", 46, INK, AMB), 420, 760, t, tb)
    pop(img, stamp("BICAMPEÃO", 110, GREEN), 420, 920, t, w("bicampeão") - 0.2, 0.3, -5)

@sc("t21")
def _(img, t, d, T):
    kb(img, "cent", t, d, "color", (1.0, 1.15), (0.5, 0.6), (0.5, 0.45), dim=110)
    pop(img, tx("ADIVINHA ONDE?", 110, WHITE), cx, 300, t, 0.2)
    pop(img, stamp("CENTENÁRIO", 170, AMB), cx + shake(t, w("centenário"), 14), 620, t, w("centenário") - 0.2, 0.3, -5)

@sc("t21b")
def _(img, t, d, T):
    kb(img, "centst", t, d, "color", dim=190, blur=5); tv, tg = w("raphael") - 0.2, w("gabigol") - 0.2
    pop(img, datestamp("27 DE NOVEMBRO DE 2021", 52), cx, 130, t, 0.0)
    pop(img, scorebox("PAL", "FLA", 1 if t > tv else 0, 1 if t > tg else 0, 140), cx + shake(t, tv) + shake(t, tg), 420, t, w("palmeiras") - 0.2)
    pop(img, chip("5' RAPHAEL VEIGA", 52, INK, AMB), cx - 300, 700, t, tv)
    pop(img, chip("GABIGOL", 52, WHITE, RED), cx + 300, 700, t, tg)

@sc("t21c")
def _(img, t, d, T):
    DEY = "/home/claude/doc/clips/dey"
    src = 9.0 + max(0.0, t - 0.5); tg = 0.5 + 9.0
    clip(img, DEY, min(src, 19.6), dim=0 if t > 0.5 else 120)
    if t < 0.9: pop(img, stamp("PRORROGAÇÃO", 130, AMB), cx, 480, t, 0.0, 0.3, -3)
    pop(img, chip("DEYVERSON", 56, INK, AMB), 1500, 200, t, w("deyverson") - 0.2, 0.3, 3)
    pop(img, chip("ROUBA DO ANDREAS PEREIRA", 40, WHITE, INK), 1500, 290, t, w("rouba") - 0.1)
    pop(img, scorebox("PAL", "FLA", 2 if t > tg else 1, 1, 80), 330 + shake(t, tg, 20), 980 - 40, t, 0.6)
    if tg <= t < tg + 0.15: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - (t - tg) / 0.15)))))
    pop(img, stamp("TRICAMPEÃO!", 150, GREEN), cx, 470, t, w("tricampeão") - 0.2, 0.3, -6)
    if t > tg: img.alpha_composite(confetti(W, H, t - tg, seed=5))

@sc("t21d")
def _(img, t, d, T):
    clip(img, "/home/claude/doc/clips/dey", min(31.0, 20.0 + 1.5 * t), dim=70)
    pop(img, tx("NO MESMO ESTÁDIO", 90, WHITE, "anton", 7), cx, 240, t, 0.1)
    pop(img, tx("A MALDIÇÃO", 140, WHITE, "anton", 8), cx, 520, t, w("maldição") - 0.3)
    pop(img, tx("VIROU CASA", 170, GREEN, "anton", 9), cx, 700, t, w("casa") - 0.3)

@sc("t25")
def _(img, t, d, T):
    bgc(img, "gray", T); tl = w("lima") - 0.2
    pop(img, tx("2025", 180, WHITE), 440, 380, t, w("vinte") - 0.2)
    pop(img, chip("3ª FINAL DO ABEL", 50, INK, AMB), 440, 560, t, w("terceira") - 0.2)
    pop(img, scorebox("PAL", "FLA", 0, 1, 130, "LIMA • GOL DE DANILO", True), 1300, 440, t, tl)
    pop(img, xmark(130), 440, 760, t, w("derrota") - 0.1)

@sc("t25b")
def _(img, t, d, T):
    kb(img, "abel1", t, d, "color", (1.05, 1.12), dim=150)
    pop(img, tx("A PERGUNTA:", 70, AMB), 1350, 300, t, w("pergunta") - 0.2)
    pop(img, tx("ELE APRENDEU", 110, WHITE), 1350, 470, t, w("aprendeu") - 0.3)
    pop(img, tx("A PERDER?", 130, WHITE), 1350, 620, t, w("perder") - 0.3)


# ============ CAPÍTULO 4 ============
@sc("cap4")
def _(img, t, d, T): chapter_card(img, t, T, 4, "O FANTASMA DE LA PLATA", "laplata")

@sc("e09")
def _(img, t, d, T):
    bgc(img, "red", T)
    pop(img, tx("O ESTUDIANTES NUNCA MORREU", 80, WHITE), cx, 170, t, 0.0)
    pop(img, tx("2009", 190, WHITE), 440, 400, t, w("dois") - 0.2)
    pop(img, trophy(220), 440, 680, t, w("quarta") - 0.2)
    pop(img, scorebox("CRU", "EST", 1, 2, 130, "MINEIRÃO • VIRADA"), 1300, 460, t, w("mineirão") - 0.2)
    pop(img, chip("4ª LIBERTADORES", 54, INK, AMB), 1300, 760, t, w("quarta") - 0.1)

@sc("veron")
def _(img, t, d, T):
    bgc(img, "red", T)
    pop(img, polaroid("veron", 520, "color", -4), 520, 540, t, w("juan") - 0.3, 0.35, -4)
    pop(img, namecard("JUAN SEBASTIÁN VERÓN", "CÉREBRO DO TÍTULO DE 2009", 900, (200, 20, 30)), 1350, 340, t, w("juan") - 0.2)
    pop(img, stamp("FILHO DA BRUXA", 110, AMB), 1350, 580, t, w("filho") - 0.2, 0.3, -5)
    pop(img, chip("DEPOIS: PRESIDENTE DO CLUBE", 46, WHITE, INK), 1350, 790, t, w("presidente") - 0.3)

@sc("e26")
def _(img, t, d, T):
    kb(img, "laplata", t, d, "color", dim=160)
    pop(img, logo("EST", 260), 460, 480, t, 0.1)
    pop(img, namecard("ALEXANDER MEDINA", "TÉCNICO URUGUAIO", 820, (200, 20, 30)), 1300, 400, t, w("alexander") - 0.3)
    pop(img, stamp("CASCA-GROSSA", 120, RED), 1300, 650, t, w("casca") - 0.2, 0.3, -5)

@sc("e26b")
def _(img, t, d, T):
    bgc(img, "navy", T)
    pop(img, scorebox("UC", "EST", 0, 3, 110, "OITAVAS • SANTIAGO"), 520, 330, t, w("atropela") - 0.2)
    pop(img, scorebox("COR", "EST", 0, 1, 110, "QUARTAS • ITAQUERA • 87'"), 1400, 330, t, w("corinthians") - 0.2)
    pop(img, chip("PÊNALTI DO MEMPHIS: PRA FORA", 54, WHITE, RED), 1400, 640, t, w("pênalti") - 0.2, 0.3, -3)
    pop(img, xmark(110), 1400, 790, t, w("isolado") - 0.1)

@sc("e26c")
def _(img, t, d, T):
    bgc(img, "red", T)
    pop(img, tx("SEMIFINAL", 90, AMB), cx, 150, t, 0.0)
    pop(img, scorebox("EST", "FLA", 0, 0, 110, "IDA • LA PLATA"), 520, 420, t, w("dois") - 0.2)
    pop(img, scorebox("FLA", "EST", 0, 0, 110, "VOLTA • MARACANÃ"), 1400, 420, t, w("dois", 1) - 0.2)
    pop(img, stamp("PÊNALTIS NO MARACANÃ", 110, WHITE), cx, 800, t, w("pênaltis") - 0.2, 0.3, -4)

@sc("mus")
def _(img, t, d, T):
    kb(img, "musuy", t, d, "color", (1.05, 1.15), (0.5, 0.3), (0.5, 0.25), dim=130)
    pop(img, namecard("FERNANDO MUSLERA", "GOLEIRO • URUGUAI • GALATASARAY", 900, (200, 20, 30)), 1350, 300, t, w("fernando") - 0.3)
    pop(img, tx("40 ANOS", 160, AMB, "anton", 9), 1350, 560, t, w("quarenta") - 0.3)

@sc("mus2")
def _(img, t, d, T):
    bgc(img, "red", T)
    n = sum(t > w(k) - 0.1 for k in ("jorginho", "paquetá", "bruno"))
    pop(img, pens(["JORGINHO", "PAQUETÁ", "BRUNO HENRIQUE"], [False] * 3, n, 980), 640, 450, t, w("jorginho") - 0.2)
    pop(img, tx("3", 300, AMB, "anton", 12), 1500, 400, t, w("três") - 0.2)
    pop(img, tx("DEFESAS", 90, WHITE), 1500, 600, t, w("defesas") - 0.2)
    pop(img, chip("COM UM A MENOS", 50, WHITE, INK), 1500, 790, t, w("menos") - 0.2)

@sc("mus3")
def _(img, t, d, T):
    kb(img, "cent", t, d, "color", (1.05, 1.2), dim=150)
    pop(img, crest("PAL", 230), 560, 440, t, w("palmeiras") - 0.2, 0.3, -5)
    pop(img, tx("x", 120, AMB), cx, 440, t, w("palmeiras"))
    pop(img, crest("EST", 230), 1360, 440, t, w("palmeiras") + 0.15, 0.3, 5)
    pop(img, stamp("58 ANOS DEPOIS", 140, AMB), cx, 760, t, w("cinquenta") - 0.2, 0.3, -4)


# ============ CAPÍTULO 5 ============
@sc("cap5")
def _(img, t, d, T): chapter_card(img, t, T, 5, "O CAMINHO MAIS SOFRIDO", "torcida")

def leg(img, t, a, b, ga, gb, sub, x, y, t0, sz=110):
    pop(img, scorebox(a, b, ga, gb, sz, sub), x, y, t, t0)

@sc("p1")
def _(img, t, d, T):
    bgc(img, "green", T); pop(img, tx("OITAVAS", 90, AMB), cx, 140, t, 0.0)
    leg(img, t, "PAL", "CER", 1, 1, "IDA • SÃO PAULO", 520, 450, w("cerro") - 0.2)
    leg(img, t, "CER", "PAL", 0, 1, "VOLTA • ASSUNÇÃO", 1400, 450, w("assunção") - 0.3)
    pop(img, chip("GOL: GUSTAVO GÓMEZ", 54, INK, AMB), 1400, 740, t, w("gustavo") - 0.2)

@sc("p2")
def _(img, t, d, T):
    bgc(img, "navy", T); pop(img, tx("QUARTAS", 90, AMB), cx, 140, t, 0.0)
    leg(img, t, "PAL", "LDU", 1, 0, "IDA • SÃO PAULO", 520, 450, w("ldu") - 0.2)
    leg(img, t, "LDU", "PAL", 3, 2, "VOLTA • QUITO (ALTITUDE)", 1400, 450, w("quito") - 0.2)
    pop(img, stamp("PÊNALTIS", 120, RED), cx, 820, t, w("pênaltis") - 0.2, 0.3, -4)

@sc("p3")
def _(img, t, d, T):
    bgc(img, "green", T)
    from gfx import INK as _I  # noqa
    pop(img, namecard("CARLOS MIGUEL", "GOLEIRO DO PALMEIRAS", 820), 560, 300, t, w("carlos") - 0.3)
    if t > w("dois") - 0.3:
        u = t - w("dois") + 0.3; dr = ImageDraw.Draw(img); hh = 520 * ease(u / 0.8)
        dr.line((260, 980, 260, 980 - hh), fill=WHITE, width=10)
        for k in range(0, int(hh), 52): dr.line((260, 980 - k, 300, 980 - k), fill=WHITE, width=5)
        pop(img, tx("2,04 m", 150, GREEN), 560, 760, t, w("dois") - 0.3)
    pop(img, pens(["DEFESA 1", "DEFESA 2"], [True, True], 2, 640), 1450, 520, t, w("duas") - 0.2)
    pop(img, chip("4 x 3 NOS PÊNALTIS", 54, INK, AMB), 1450, 820, t, w("quatro") - 0.2)

@sc("p4")
def _(img, t, d, T):
    bgc(img, "red", T); pop(img, tx("SEMIFINAL", 90, AMB), cx, 140, t, 0.0)
    leg(img, t, "FLU", "PAL", 1, 2, "IDA • MARACANÃ", 520, 450, w("dois") - 0.2)
    leg(img, t, "PAL", "FLU", 0, 1, "VOLTA • EM CASA", 1400, 450, w("volta") - 0.2)
    pop(img, chip("81' HÉRCULES", 56, WHITE, RED), 1400, 740, t, w("hércules") - 0.2)
    pop(img, stamp("PÊNALTIS DE NOVO", 110, AMB), cx, 900, t, w("pênaltis") - 0.2, 0.3, -4)

@sc("p5")
def _(img, t, d, T):
    bgc(img, "green", T)
    pop(img, pens(["NONATO (FLU)", "MARLON FREITAS (PAL)"], [False, True], 1 + (t > w("marlon") - 0.1), 980), 640, 430, t, w("nonato") - 0.3)
    pop(img, tx("5 x 3", 200, WHITE, "anton", 10), 1500, 430, t, w("cinco") - 0.2)
    pop(img, stamp("FINAL!", 160, GREEN), 1500 + shake(t, w("final")), 700, t, w("final") - 0.2, 0.3, -6)
    if t > w("final"): img.alpha_composite(confetti(W, H, t - w("final"), seed=2))

@sc("p6")
def _(img, t, d, T):
    bgc(img, "navy", T); tb = w("boca") - 0.3
    pop(img, tx("FINAIS DE LIBERTADORES", 70, AMB), cx, 150, t, 0.0)
    bars(img, [("PALMEIRAS", 8, (30, 160, 80)), ("PEÑAROL", 10, (230, 190, 20)), ("BOCA", 12, (30, 60, 160))], t, min(tb, w("oitava") - 0.2), 560, 360, 12, 980)
    pop(img, namecard("ABEL: 4ª FINAL", "11 TÍTULOS • O MAIOR DA HISTÓRIA DO CLUBE", 1000), cx, 920, t, w("quarta") - 0.3)

@sc("p7")
def _(img, t, d, T):
    kb(img, "cent", t, d, "color", (1.1, 1.25), (0.5, 0.55), (0.5, 0.45), dim=140)
    pop(img, polaroid("musgol", 380, "color", 4), 1500, 520, t, w("goleiros") - 0.3, 0.3, 5)
    pop(img, tx("DOIS GOLEIROS HERÓIS", 70, WHITE), 600, 300, t, w("goleiros") - 0.3)
    pop(img, tx("UM ESTÁDIO COM MEMÓRIA", 70, AMB), 600, 450, t, w("estádio") - 0.3)
    pop(img, stamp("TAVA TUDO PRONTO", 120, WHITE), 650, 750, t, w("pronto") - 0.4, 0.3, -4)


# ============ CAPÍTULO 0 — ABERTURA (final 2026) ============
GOALPATH = [(0.35, 0.75), (0.7, 0.3), (0.86, 0.42), (0.9, 0.52), (0.995, 0.48)]
@sc("o1")
def _(img, t, d, T):
    SO = "/home/claude/doc/clips/sosa"; tb = w("batendo", d=3.6)
    src = min(8.75, 4.0 + t * (4.6 / max(1.0, tb)))
    clip(img, SO, src, src0=4.0, credit="Imagens: transmissão")
    pop(img, datestamp("FINAL • 28/11/2026 • 52'", 46), cx, 110, t, 0.0)
    tg = w("um") - 0.1
    pop(img, scorebox("PAL", "EST", 1 if t > tg else 0, 0, 80), 1600 + shake(t, tg, 18), 960, t, 0.2)
    if tg <= t < tg + 0.15: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(170 * (1 - (t - tg) / 0.15)))))
    if t > tg:
        pop(img, namecard("RAMÓN SOSA", "PALMEIRAS • 52'", 620), 420, 960, t, tg)
        img.alpha_composite(confetti(W, H, t - tg, seed=8))

@sc("o2")
def _(img, t, d, T):
    CL = 13.95
    if T < CL: fullclip(img, T); return
    t = T - CL
    kb(img, "cent", t, d, "color", (1.05, 1.18), dim=130)
    pop(img, tx("MONTEVIDÉU", 80, AMB), cx, 260, t, 0.0)
    pop(img, tx("ESTÁDIO CENTENÁRIO", 120, WHITE), cx, 400, t, w("estádio") - 0.2)
    pop(img, scorebox("PAL", "EST", "", "", 110, sub="FINAL DA LIBERTADORES"), cx, 720, t, w("palmeiras") - 0.2)

@sc("o3")
def _(img, t, d, T):
    tv = w("voltar") - 0.2
    if t < tv: kb(img, "cent", t, d, "color", (1.18, 1.25), dim=150)
    else:
        u = clamp((t - tv) / 1.2); kb(img, "cent30", t, d, "sepia", (1.0, 1.12), dim=int(150 - 40 * u))
        if t - tv < 0.2: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - (t - tv) / 0.2)))))
        pt = w("cinquenta") - 0.3
        if t > pt: pop(img, odometer(58, 2, 220, t - pt, 0.9), cx - 130, 420, t, pt)
        pop(img, tx("ANOS", 130, WHITE), cx + 190, 420, t, pt + 0.2)
        pop(img, chip("MESMO ESTÁDIO", 54, INK, AMB), cx - 300, 720, t, w("estádio") - 0.2, 0.25, -3)
        pop(img, chip("MESMO ADVERSÁRIO", 54, WHITE, RED), cx + 300, 720, t, w("adversário") - 0.2, 0.25, 3)

@sc("o4")
def _(img, t, d, T):
    kb(img, "cent30", t, d, "sepia", (1.12, 1.2), dim=170, blur=3)
    pop(img, logo("PAL", 240), cx - 260, 430, t, 0.0, 0.3, -4); pop(img, tx("x", 110, WHITE), cx, 430, t, 0.1); pop(img, logo("EST", 240), cx + 260, 430, t, 0.2, 0.3, 4)
    pop(img, tx("A REVANCHE DE 58 ANOS", 130, WHITE, "anton", 8), cx, 720, t, w("revanche") - 0.3)


# ============ CAPÍTULO 6 — A FINAL ============
@sc("cap6")
def _(img, t, d, T): chapter_card(img, t, T, 6, "A FINAL", "cent", "color")

@sc("f1")
def _(img, t, d, T):
    kb(img, "cent", t, d, "color", (1.0, 1.12), dim=120)
    pop(img, datestamp("28/11/2026 • 17H", 54), cx, 160, t, 0.0)
    tv = w("vinte", 1, 2.5) - 0.3
    if t > tv: pop(img, odometer(22, 2, 200, t - tv, 0.8), cx - 230, 560, t, tv)
    pop(img, tx("MIL TORCEDORES DO EST", 70, WHITE), cx + 260, 560, t, tv + 0.2) if False else pop(img, tx("MIL", 120, WHITE), cx + 10, 560, t, tv + 0.2)
    pop(img, chip("TORCEDORES DO ESTUDIANTES ATRAVESSARAM O RIO DA PRATA", 40, WHITE, RED), cx, 760, t, tv + 0.4)

@sc("f2")
def _(img, t, d, T):
    bgc(img, "green", T)
    pop(img, tx("O ABEL MUDA O TIME", 90, AMB), 560, 150, t, 0.0)
    for k, (nm, sub, kw) in enumerate((("LUCAS EVANGELISTA", "MEIO-CAMPO", "lucas"), ("FLACO LÓPEZ", "ATACANTE", "flaco"), ("RAMÓN SOSA", "ATACANTE", "ramón"))):
        slide(img, namecard(nm, sub, 760), 560, 330 + 170 * k, t, w(kw, d=0.6 + 0.6 * k) - 0.2, -700)
    tm = w("muslera") - 0.3
    pop(img, polaroid("musuy", 470, "color", 4), 1460, 470, t, tm, 0.35, 4)
    pop(img, namecard("MUSLERA", "3 PÊNALTIS NO MARACANÃ", 600, (200, 20, 30)), 1460, 850, t, tm + 0.2)

@sc("f3")
def _(img, t, d, T):
    bgc(img, "red", T)
    pop(img, stamp("BOLA PARADA", 110, (240, 230, 220)), 560, 180, t, w("bola") - 0.2, 0.25, -4)
    pop(img, datestamp("9' • 1º TEMPO", 48), 1500, 180, t, w("nove") - 0.2)
    pop(img, pitch(1100, 600, t, [(0.99, 0.02), (0.88, 0.45), (0.97, 0.2)], w("escanteio") - 0.1, 1.4), cx, 640, t, 0.1)
    pop(img, chip("CARRILLO • POR CIMA", 52, WHITE, RED), cx, 300, t, w("travessão") - 0.3)

@sc("f4")
def _(img, t, d, T):
    bgc(img, "green", T)
    pop(img, datestamp("44' • 1º TEMPO", 48), 420, 140, t, 0.0)
    tt = w("trave") - 0.4
    pop(img, pitch(1100, 640, t, [(0.45, 0.5), (0.65, 0.48), (0.995, 0.43)], w("arrisca") - 0.2, max(0.6, tt - w("arrisca") + 0.2)), cx, 600, t, 0.1)
    pop(img, namecard("LUCAS EVANGELISTA", "CHUTE DE FORA", 700), 1450, 160, t, w("lucas") - 0.2)
    pop(img, stamp("NA TRAVE!", 140, AMB), cx + shake(t, tt + 0.3, 16), 600, t, tt + 0.3, 0.25, -6)

@sc("f5")
def _(img, t, d, T):
    tm = w("muslera") - 0.3
    if t < w("zero") - 0.3:
        bgc(img, "red", T)
        pop(img, datestamp("45+2' • 1º TEMPO", 48), cx, 140, t, 0.0)
        pop(img, namecard("MURILO", "CABECEIO", 560), 520, 460, t, w("murilo") - 0.2)
        pop(img, polaroid("musgs", 500, "color", 4), 1360, 520, t, tm, 0.35, 4)
        pop(img, stamp("DEFENDE", 120, RED), 1360, 900, t, w("defende") - 0.2, 0.25, -5)
    else:
        bgc(img, "navy", T)
        pop(img, tx("INTERVALO", 110, AMB), cx, 300, t, w("zero") - 0.3)
        pop(img, scorebox("PAL", "EST", 0, 0, 130), cx, 600, t, w("zero") - 0.2)

@sc("f6")
def _(img, t, d, T):
    CL = 15.45
    if t > d - CL: fullclip(img, 3.0 + (t - (d - CL))); return
    kb(img, "cent30", t, d, "sepia", (1.1, 1.2), dim=205, blur=4)
    pt = w("cinquenta") - 0.3
    if t > pt: pop(img, odometer(58, 2, 200, t - pt, 0.8), cx - 130, 420, t, pt)
    pop(img, tx("ANOS", 120, WHITE), cx + 180, 420, t, pt + 0.2)
    pop(img, tx("PESANDO NAS COSTAS", 90, (220, 210, 190)), cx, 620, t, w("pesando") - 0.2)
    pop(img, stamp("7 MINUTOS DEPOIS...", 100, AMB), cx, 860, t, w("sete") - 0.2, 0.25, -4)

@sc("f7")
def _(img, t, d, T):
    tb = w("batendo", d=4.6)
    if t < tb + 0.4:
        src = min(8.75, 4.0 + t * (4.6 / max(1.0, tb)))
        clip(img, "/home/claude/doc/clips/sosa", src, src0=4.0, credit="Imagens: transmissão")
        pop(img, datestamp("52' • 2º TEMPO", 46), cx, 100, t, 0.0)
        pop(img, chip("ARIAS AJEITA DE CABEÇA", 46, INK, AMB), 330, 250, t, w("arias") - 0.2, 0.25, -3)
        pop(img, chip("SOSA CHEGA BATENDO", 46, WHITE, GREEN), 1590, 250, t, w("ramón") - 0.2, 0.25, 3)
    else:
        u = t - tb - 0.4
        clip(img, "/home/claude/doc/clips/sosar", min(18.1, 15.0 + u * 0.75), src0=15.0, credit="Imagens: transmissão")
        pop(img, chip("REPLAY", 44, INK, AMB), 140, 100, u, 0.0)
        pop(img, chip("MULSERA NÃO ALCANÇA".replace("MULSERA", "MUSLERA"), 50, WHITE, RED), cx, 960, t, w("muslera") - 0.2, 0.25, -2)

@sc("f8")
def _(img, t, d, T):
    clip(img, "/home/claude/doc/clips/sosar", min(18.1, 16.4 + t * 0.4), src0=15.0, dim=90, credit="Imagens: transmissão")
    img.alpha_composite(rays(W, H, cx, 560, T, (150, 255, 170), 16, 45))
    if t < 0.15: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(230 * (1 - t / 0.15)))))
    pop(img, tx("GOOOOL!", 260, WHITE, "anton", 12), cx + shake(t, 0.0, 22, 0.5), 330, t, 0.0, 0.25, -4)
    pop(img, namecard("RAMÓN SOSA", "52' • JOGADA DE JHON ARIAS", 760), cx, 640, t, 0.3)
    pop(img, scorebox("PAL", "EST", 1, 0, 110), cx, 860, t, 0.5)
    img.alpha_composite(confetti(W, H, t, seed=11))

@sc("f9")
def _(img, t, d, T):
    tc = w("carlos") - 0.3
    if t < tc:
        bgc(img, "red", T)
        pop(img, namecard("CARRILLO", "ESTUDIANTES", 560, (200, 20, 30)), 560, 300, t, w("carrillo") - 0.2)
        pop(img, stamp("BICICLETA!", 150, AMB), cx + shake(t, w("bicicleta"), 14), 640, t, w("bicicleta") - 0.2, 0.25, -6)
    else:
        bgc(img, "green", T); img.alpha_composite(rays(W, H, cx, 560, T, (150, 255, 170), 14, 45))
        pop(img, tx("CARLOS MIGUEL", 200, WHITE, "anton", 10), cx, 520, t, tc, 0.3, -2)
        pop(img, chip("GOLEIRO • 2 METROS", 60, INK, AMB), cx, 740, t, tc + 0.3)

@sc("f10")
def _(img, t, d, T):
    bgc(img, "green", T)
    pop(img, tx("CARLOS MIGUEL", 90, AMB), cx, 120, t, 0.0)
    for k, (s, kw) in enumerate((("PÊNALTIS x LDU", "ldu"), ("PÊNALTIS x FLUMINENSE", "fluminense"))):
        pop(img, chip(s, 52, WHITE, INK), cx + (k * 2 - 1) * 400, 300, t, w(kw, d=1 + k) - 0.2, 0.25, (-3, 3)[k])
    for k, (s, kw) in enumerate((("DEFENDE A BICICLETA", "bicicleta"), ("DEFENDE O CETRÉ", "cetré"))):
        pop(img, stamp(s, 90, GREEN), cx, 540 + 220 * k, t, w(kw, d=3 + k) - 0.2, 0.25, (-4, 3)[k])

@sc("f11")
def _(img, t, d, T):
    bgc(img, "red", T)
    pop(img, tx("30 MINUTOS DE SOFRIMENTO", 100, WHITE), cx, 160, t, 0.0)
    for k, (s, kw) in enumerate((("CRUZAMENTO", "cruzamento"), ("REBOTE", "rebote"), ("BOLA PARADA", "bola"))):
        pop(img, stamp(s, 66, (240, 230, 220)), cx + (k - 1) * 580, 380, t, w(kw, d=1.5 + 0.5 * k) - 0.15, 0.25, (-5, 4, -3)[k])
    for k, (s, kw) in enumerate((("ZUBELDÍA", "zubeldía"), ("VERÓN", "verón"), ("BILARDO", "bilardo"))):
        pop(img, namecard(s, "O ESTUDIANTES DE SEMPRE", 520, (200, 20, 30)), cx + (k - 1) * 560, 700, t, w(kw, d=3.5 + 0.5 * k) - 0.2)

@sc("f12")
def _(img, t, d, T):
    kb(img, "cent", t, d, "color", (1.05, 1.15), dim=120)
    pop(img, tx("DESSA VEZ", 120, AMB), cx, 360, t, 0.1)
    pop(img, tx("O CENTENÁRIO NÃO TIROU NADA", 110, WHITE, "anton", 8), cx, 560, t, w("centenário") - 0.3)

@sc("f13")
def _(img, t, d, T):
    tf = w("apito") - 0.1
    kb(img, "torcida", t, d, "color", (1.0, 1.15), dim=110)
    if t > tf:
        img.alpha_composite(rays(W, H, cx, 520, T, (255, 230, 120), 16, 60))
        if t - tf < 0.15: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * (1 - (t - tf) / 0.15)))))
    pop(img, tx("APITO FINAL", 120, AMB), cx, 200, t, tf)
    pop(img, scorebox("PAL", "EST", 1, 0, 150), cx, 520, t, tf + 0.1)
    pop(img, taca(330), cx, 860, t, w("zero", d=3) - 0.2, 0.35)
    if t > tf: img.alpha_composite(confetti(W, H, t - tf, seed=14))


# ============ CAPÍTULO 7 — FECHAMENTO ============
@sc("z1")
def _(img, t, d, T):
    bgc(img, "green", T); img.alpha_composite(rays(W, H, cx, 520, T, (255, 230, 120), 16, 50))
    pop(img, tx("TETRACAMPEÃO DA AMÉRICA", 120, WHITE, "anton", 8), cx, 170, t, 0.0)
    for k, (y, kw) in enumerate((("1999", "noventa"), ("2020", "vinte"), ("2021", "vinte", ), ("2026", "seis"))):
        x = cx + (k - 1.5) * 400; t0 = w(kw, nth=(1 if (y == "2021") else 0), d=1.5 + 1.2 * k) - 0.3
        pop(img, taca(240), x, 560, t, t0, 0.3); pop(img, tx(y, 80, AMB if y == "2026" else WHITE), x, 850, t, t0 + 0.1)

@sc("z2")
def _(img, t, d, T):
    kb(img, "abel1", t, d, "color", (1.05, 1.15), dim=130)
    pop(img, namecard("ABEL FERREIRA", "TRICAMPEÃO DA LIBERTADORES", 820), 560, 260, t, 0.1)
    for k, y in enumerate(("2020", "2021", "2026")): pop(img, taca(200), 360 + 220 * k, 640, t, w("três", d=2) - 0.2 + 0.15 * k, 0.3); pop(img, tx(y, 60, WHITE), 360 + 220 * k, 860, t, w("três", d=2) + 0.15 * k)

@sc("z3")
def _(img, t, d, T):
    ta = w("agora") - 0.3
    if t < ta:
        kb(img, "centw", t, d, "gray", (1.0, 1.1), dim=150)
        pop(img, chip("1961 • PEÑAROL", 56, WHITE, INK), cx - 330, 420, t, w("sessenta") - 0.2, 0.25, -3)
        pop(img, chip("1968 • ESTUDIANTES", 56, WHITE, RED), cx + 330, 420, t, w("sessenta", 1, 1.5) - 0.2, 0.25, 3)
        pop(img, tx("O ESTÁDIO DA DOR", 130, (210, 210, 210)), cx, 680, t, w("dor") - 0.3)
    else:
        kb(img, "cent", t, d, "color", (1.0, 1.1), dim=110)
        for k, y in enumerate(("2021", "2026")): pop(img, taca(300), cx + (k * 2 - 1) * 260, 520, t, ta + 0.2 * k, 0.3); pop(img, tx(y, 80, AMB), cx + (k * 2 - 1) * 260, 820, t, ta + 0.2 * k + 0.1)

@sc("z4")
def _(img, t, d, T):
    u = clamp(t / max(1.0, d * 0.7))
    kb(img, "cent30", t, d, "sepia" if u < 0.5 else "color", (1.0, 1.12), dim=150)
    if 0.48 < u < 0.55: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 160)))
    pop(img, tx("1968", 150, (220, 210, 190)), cx - 330, 420, t, 0.1); pop(img, tx("2026", 150, AMB), cx + 330, 420, t, w("fechou") - 0.3)
    pop(img, tx("A FERIDA FECHOU", 140, WHITE, "anton", 8), cx, 680, t, w("fechou") - 0.2)

@sc("z5")
def _(img, t, d, T):
    bgc(img, "navy", T)
    pop(img, tx("QUEM FOI O HERÓI?", 130, WHITE, "anton", 8), cx, 170, t, 0.0)
    pop(img, namecard("RAMÓN SOSA", "O GOL DO TÍTULO", 640), cx - 420, 480, t, w("ramón") - 0.2)
    pop(img, namecard("CARLOS MIGUEL", "AS DEFESAS", 640), cx + 420, 480, t, w("carlos") - 0.2)
    pop(img, chip("COMENTA AÍ 👇".replace(" 👇", ""), 70, INK, AMB), cx, 720, t, w("comenta") - 0.2, 0.25, -3)
    if T > M.S.total - 6:
        cr = ["Músicas: Kevin MacLeod (incompetech.com) — CC BY 4.0", "Fotos: Wikimedia Commons (créditos na descrição) • Imagens de 2021: transmissão SBT"]
        for k, s in enumerate(cr): paste(img, text_el(s, font("sb", 26), (230, 230, 230), 3), cx, H - 210 + 36 * k, 0.9)
