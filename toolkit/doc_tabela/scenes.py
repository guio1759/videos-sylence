"""Cenas do longo Brasileirão 2026. SPEC = layout declarativo; SCN = cenas especiais."""
from __main__ import *  # noqa
import __main__ as M
RX = 1450  # centro do painel direito (quando a tabela está à esquerda)
cx, cy = W / 2, H / 2


def sc(name):
    def deco(f): SCN[name] = f; return f
    return deco


def w(word, nth=0, d=0.4): return M.S.wt(M.S.i, word, nth, d)


def chapter(img, t, n, title, sub, key):
    kb(img, key, t, 4, "color", (1.12, 1.2), dim=175, blur=3)
    pop(img, tx(f"CAPÍTULO {n}", 64, AMB, "anton", 5), cx, H * 0.33, t, 0.05, 0.35)
    if t > 0.35:
        u = ease((t - 0.35) / 0.5); ImageDraw.Draw(img).rectangle((cx - 420 * u, H * 0.41, cx + 420 * u, H * 0.41 + 6), fill=AMB)
    pop(img, tx(title, 150, WHITE, "anton", 8), cx, H * 0.53, t, 0.45, 0.35)
    pop(img, chip(sub, 40, WHITE, (20, 24, 34)), cx, H * 0.69, t, 0.8)


# ================= COLD OPEN =================
@sc("o1")
def _(img, t, d, T):
    kb(img, "mineirao", t, d, dim=150)
    pop(img, chip("2 DE DEZEMBRO • 21H30", 50, INK, AMB), cx, 190, t, 0.1)
    pop(img, tx("MINEIRÃO", 150, WHITE, "anton", 8), cx, 420, t, w("mineirão") - 0.2)
    pop(img, tx("90+2'", 220, AMB, "anton", 10), cx, 660, t, w("quarenta") - 0.2)

SPEC["o2"] = dict(bg=("mineirao", 190, 6), els=[(0.0, ("score", "CRU", "INT", 2, 2, 140, "MINEIRÃO • 38ª RODADA"), cx, 330),
                                               ("wesley", ("score", "CRU", "INT", 3, 2, 140, "90+2' WESLEY"), cx, 330),
                                               ("rebaixado", ("stamp", "REBAIXADO", 150, RED), cx, 700, -5),
                                               ("segunda", ("chip", "2ª QUEDA DA HISTÓRIA", 50, WHITE, (30, 30, 36)), cx, 880)])
SPEC["o3"] = dict(bg=("vila", 175, 4), els=[(0.0, ("chip", "VILA BELMIRO • MESMA HORA", 46, INK, AMB), cx, 150),
                                           ("botafogo", ("logo", "BOT", 220), 420, 520), ("campeão", ("chip", "CAMPEÃO DA LIBERTADORES 2024", 40, INK, AMB), 420, 760),
                                           ("quatro", ("score", "SAN", "BOT", 4, 0, 130), 1300, 520)])


@sc("o4")
def _(img, t, d, T):
    bg(img, "navy", T)
    qs = [("BOT", "CAMPEÃO DA AMÉRICA", "NA SÉRIE B?", "libertadores"), ("PAL", "19 RODADAS LÍDER", "E NÃO FOI CAMPEÃO?", "palmeiras"), ("COR", "8 DERROTAS SEGUIDAS", "E ESCAPOU?", "corinthians")]
    for k, (c, a, b, kw) in enumerate(qs):
        x = 360 + 600 * k; t0 = w(kw) - 0.4
        if t < t0: continue
        u = back((t - t0) / 0.35)
        card = Image.new("RGBA", (540, 640), (0, 0, 0, 0)); dd = ImageDraw.Draw(card)
        dd.rounded_rectangle((0, 0, 540, 640), 30, fill=(10, 12, 20, 235), outline=AMB, width=5)
        lg = logo(c, 230); card.alpha_composite(lg, ((540 - lg.width) // 2, 50))
        dd.text((270, 380), a, font=F("anton", 52), fill=WHITE, anchor="mm"); dd.text((270, 460), b, font=F("anton", 52), fill=AMB, anchor="mm")
        dd.text((270, 570), "?", font=F("anton", 90), fill=AMB, anchor="mm")
        paste(img, card, x, 470, 1, 0.2 + 0.8 * u)


@sc("o5")
def _(img, t, d, T):
    bg(img, "navy", T)
    u = max(0, min(1, (t - 0.4) / max(1, d - 1.6))); uu = u * 37; r = 1 + int(uu); f = uu - int(uu)
    if r >= 38: r, f = 37, 1.0
    table(img, r, r + 1, min(1, f * 1.5), ("PAL", "FLA", "BOT", "INT", "COR"), x0=70)
    pop(img, tx("A TABELA", 120, WHITE), RX, 330, t, 0.2)
    pop(img, tx("RODADA POR RODADA", 80, AMB), RX, 460, t, 0.5)
    pop(img, chip("1ª → 38ª", 60, INK, AMB), RX, 600, t, w("primeira") - 0.2)
    pop(img, tx("BRASILEIRÃO 2026", 70, WHITE), RX, 760, t, 0.8)


# ================= CAP 1 =================
@sc("cap1")
def _(img, t, d, T): chapter(img, t, 1, "A LARGADA", "RODADAS 1 A 8", "nilton2")

SPEC["a1"] = dict(tab=(1, 1), hl=("BOT",), els=[("botafogo", ("logo", "BOT", 260), RX, 380), ("botafogo", ("big", "PRIMEIRO LÍDER", 110, AMB), RX, 640)])
SPEC["a2"] = dict(tab=(1, 1), hl=("BOT", "CRU"), els=[(0.0, ("score", "BOT", "CRU", 4, 0, 115, "1ª RODADA • 29/01"), RX, 400),
                                                      ("jamais", ("chip", "GUARDA ESSA IMAGEM", 46, INK, AMB), RX, 650, -3)])
SPEC["a3"] = dict(tab=(1, 38, "terminar", "terceiro"), hl=("BOT", "CRU"), els=[("terceiro", ("chip", "CRUZEIRO: 3º LUGAR", 64, INK, AMB), RX, 380),
                                                                                ("botafogo", ("chip", "BOTAFOGO: ?", 64, WHITE, (160, 20, 30)), RX, 560)])
SPEC["a4"] = dict(bg="red", els=[(0.0, ("num", "21", "TÉCNICOS DEMITIDOS", AMB, 200), 500, 420), ("terceira", ("chip", "3ª RODADA", 46, INK, AMB), 1350, 240),
                                ("sampaoli", ("coach", "SAMPAOLI", "ATLÉTICO-MG", "CAM", 680), 1350, 420), ("três", ("score", "CAM", "REM", 3, 3, 90), 1350, 700),
                                ("sampaoli", ("stamp", "DEMITIDO", 90, RED), 1500, 540, -8)])
SPEC["a5"] = dict(bg="red", els=[(0.0, ("chip", "COMEÇO DE MARÇO", 46, INK, AMB), cx, 120), ("filipe", ("coach", "FILIPE LUÍS", "FLAMENGO", "FLA", 700), 520, 330),
                                ("oito", ("big", "8 x 0 NO MADUREIRA", 70, WHITE), 520, 500), ("dia", ("stamp", "DEMITIDO", 100, RED), 520, 640, -6),
                                ("português", ("card", "LEONARDO JARDIM", "NOVO TÉCNICO • PORTUGAL", "FLA", 760), 1380, 420), ("jardim", ("pol", "jardim", 330), 1380, 760, 3)])
SPEC["a6"] = dict(bg="red", els=[(0.0, ("coach", "TITE", "CRUZEIRO", "CRU", 600), 500, 330), ("seis", ("big", "6 JOGOS • 0 VITÓRIAS", 66, WHITE), 500, 500),
                                ("embora", ("stamp", "DEMITIDO", 100, RED), 500, 650, -6), ("português", ("card", "ARTUR JORGE", "NOVO TÉCNICO • PORTUGAL", "CRU", 720), 1380, 420),
                                ("tite", ("pol", "tite", 320), 1380, 780, -3)])
SPEC["a7"] = dict(bg="navy", els=[(0.0, ("num", "21", "DEMISSÕES NO ANO", AMB, 240), cx, 300), ("cinco", ("big", "SÓ 5 MANTIVERAM O TÉCNICO", 70), cx, 560),
                                 ("cinco", ("crests", ["PAL", "BAH", "RBB", "MIR", "CAP"], 120), cx, 720), ("abel", ("chip", "PALMEIRAS • ABEL FERREIRA", 44, INK, AMB), cx, 860)])
SPEC["a8"] = dict(bg="green", els=[(0.0, ("num", "56", "JOGOS SEGUIDOS COM GOL", AMB, 260), cx, 340), ("nenhum", ("stamp", "NENHUM 0 x 0", 110, WHITE), cx, 640, -4),
                                  ("recorde", ("chip", "RECORDE HISTÓRICO", 50, INK, AMB), 700, 830), ("anterior", ("chip", "ANTERIOR: 1964", 50, WHITE, (30, 34, 46)), 1220, 830)])
SPEC["a9"] = dict(tab=(6, 7, "perde", "assume"), hl=("PAL", "SAO"), els=[("assume", ("logo", "PAL", 240), RX, 400), ("assume", ("big", "NOVO LÍDER", 110, AMB), RX, 640)])
SPEC["a10"] = dict(tab=(7, 8), hl=("CRU",), els=[("lanterna", ("stamp", "LANTERNA", 120, RED), RX, 380, -5), ("quatro", ("big", "4 PONTOS EM 8 JOGOS", 70), RX, 600)])
SPEC["a11"] = dict(tab=(8, 8), hl=("PAL",), els=[("liderança", ("logo", "PAL", 200), RX, 340), ("seis", ("big", "QUASE 6 MESES", 110, AMB), RX, 560),
                                                   ("seis", ("chip", "NO TOPO", 50, INK, AMB), RX, 700)])

# ================= CAP 2 =================
@sc("cap2")
def _(img, t, d, T): chapter(img, t, 2, "O REINADO", "RODADAS 7 A 18", "allianz")

SPEC["b1"] = dict(bg="green", els=[(0.0, ("pol", "arias", 440), 560, 480, -3), ("arias", ("card", "JHON ARIAS", "WOLVERHAMPTON → PALMEIRAS", "PAL", 760), 1330, 380),
                                  ("vinte", ("num", "€25 mi", "VALOR ESTIMADO", AMB, 200), 1330, 660)])
SPEC["b2"] = dict(bg="red", els=[(0.0, ("pol", "paqueta", 440), 560, 480, 3), ("paquetá", ("card", "LUCAS PAQUETÁ", "WEST HAM → FLAMENGO", "FLA", 760), 1330, 330),
                                ("quarenta", ("num", "€42 mi", "", AMB, 220), 1330, 580), ("história", ("stamp", "RECORDE NO BRASIL", 80, WHITE), 1330, 820, -4)])
SPEC["b3"] = dict(tab=(9, 11), hl=("PAL",), els=[("ninguém", ("logo", "PAL", 220), RX, 380), ("técnico", ("chip", "NEM SEM O TÉCNICO", 50, INK, AMB), RX, 620)])
SPEC["b4"] = dict(bg="navy", els=[(0.0, ("pol", "abel", 380), 470, 480, -3), ("suspendeu", ("big", "ABEL FERREIRA", 100), 1300, 260),
                                 ("oito", ("stamp", "SUSPENSO: 8 JOGOS", 90, RED), 1300, 460, -4), ("sete", ("chip", "RECURSO → 7 JOGOS", 50, INK, AMB), 1300, 650),
                                 ("ganhando", ("big", "E O TIME SEGUIU LÍDER", 64, GREEN), 1300, 800)])
SPEC["b5"] = dict(bg=("itaquera", 175, 4), els=[(0.0, ("score", "COR", "PAL", 0, 0, 115, "ITAQUERA • 12/04"), cx, 290), ("confusão", ("stamp", "CONFUSÃO", 110, RED), cx, 560, -4),
                                                ("injúria", ("chip", "INJÚRIA RACIAL CONTRA CARLOS MIGUEL", 44, WHITE, (160, 20, 30)), cx, 730),
                                                ("punido", ("chip", "CORINTHIANS PUNIDO NO TRIBUNAL", 44, INK, AMB), cx, 840)])
SPEC["b6"] = dict(tab=(1, 18, "depois", "corridos"), hl=("CHA",), els=[("santos", ("score", "CHA", "SAN", 4, 2, 90, "ESTREIA"), RX, 300),
                                                                           ("vinte", ("num", "21", "JOGOS SEM VENCER", RED, 220), RX, 600), ("pior", ("chip", "PIOR SEQUÊNCIA DOS PONTOS CORRIDOS", 34, WHITE, (160, 20, 30)), RX, 830)])
SPEC["b7"] = dict(bg=("maracana2", 175, 4), els=[(0.0, ("chip", "23 DE MAIO • MARACANÃ", 50, INK, AMB), cx, 170), ("atropela", ("score", "FLA", "PAL", 0, 3, 140, "17ª RODADA"), cx, 470),
                                                ("flaco", ("chip", "FLACO LÓPEZ", 46, INK, AMB), cx - 380, 780), ("allan", ("chip", "ALLAN", 46, INK, AMB), cx, 780), ("paulinho", ("chip", "PAULINHO", 46, INK, AMB), cx + 340, 780)])
SPEC["b7b"] = dict(bg="navy", els=[(0.0, ("score", "PAL", "CHA", 1, 0, 110, "31/05 • 18ª RODADA"), cx, 230), ("anulou", ("chip", "VAR ANULA GOL DA CHAPE NOS ACRÉSCIMOS", 44, WHITE, (160, 20, 30)), cx, 450),
                                   ("pênalti", ("chip", "PÊNALTI PRA CHAPE: BOLASIE PERDE", 44, INK, AMB), cx, 560), ("admitiu", ("stamp", "CBF ADMITE ERRO", 110, RED), cx, 740, -4)])
SPEC["b8"] = dict(tab=(17, 18, 0.3, "congela"), hl=("PAL", "FLA"), els=[("copa", ("stamp", "PAUSA: COPA DO MUNDO", 52, BLUE), RX + 20, 260, -3),
                                                                         ("palmeiras", ("big", "PALMEIRAS 41", 100, GREEN), RX, 450), ("flamengo", ("big", "FLAMENGO 34", 100, RED), RX, 590),
                                                                         ("sete", ("chip", "+7 PONTOS", 60, INK, AMB), RX, 750)])
SPEC["b9"] = dict(tab=(18, 18), hl=("PAL",), els=[(0.0, ("num", "46", "DIAS DE PAUSA", AMB, 200), RX, 320), ("vinte", ("chip", "FALTAVAM 20 RODADAS", 50, WHITE, (30, 34, 46)), RX, 560),
                                                  ("obsessão", ("big", "MAS…", 140, AMB), RX, 740)])

# ================= CAP 3 =================
@sc("cap3")
def _(img, t, d, T): chapter(img, t, 3, "A VIRADA", "RODADAS 19 A 28", "maracana2")

SPEC["d1"] = dict(tab=(18, 21, "volta", "oito"), hl=("PAL", "FLA"), els=[(0.0, ("chip", "VOLTA: 16 DE JULHO", 50, INK, AMB), RX, 300), ("oito", ("big", "+8 PONTOS", 130, GREEN), RX, 520)])
SPEC["d2"] = dict(tab=(21, 25, "calendário", "beiradas"), hl=("PAL", "FLA"), els=[("libertadores", ("chip", "LIBERTADORES", 46, INK, AMB), RX, 260), ("copa", ("chip", "COPA DO BRASIL", 46, INK, AMB), RX, 360),
                                                                                  ("brasileirão", ("chip", "BRASILEIRÃO", 46, INK, AMB), RX, 460), ("jardim", ("pol", "jardim", 300), RX, 720, 3)])
SPEC["d2b"] = dict(tab=(23, 24, 0.3, "volta"), hl=("CHA",), els=[(0.0, ("chip", "23 DE AGOSTO", 50, INK, AMB), RX, 260), ("um", ("score", "CHA", "SAO", 1, 0, 100), RX, 450),
                                                              ("vinte", ("big", "FIM DO JEJUM: 21 JOGOS", 70, GREEN), RX, 680)])
SPEC["d3"] = dict(bg="navy", els=[(0.0, ("chip", "6 DE SETEMBRO • 26ª RODADA", 50, INK, AMB), cx, 140), ("remo", ("score", "REM", "FLA", 0, 1, 120, "GOL: SAMUEL LINO"), cx, 400),
                                 ("empata", ("score", "BOT", "PAL", 0, 0, 120), cx, 730)])
SPEC["d4"] = dict(tab=(25, 26, 0.2, "líder"), hl=("PAL", "FLA"), els=[("líder", ("logo", "FLA", 220), RX, 320), ("líder", ("big", "NOVO LÍDER", 110, RED), RX, 540),
                                                                     ("dezenove", ("chip", "PALMEIRAS: 19 RODADAS NA PONTA", 40, INK, AMB), RX, 690), ("todas", ("chip", "FLAMENGO ATÉ O FIM", 44, WHITE, (160, 20, 30)), RX, 790)])
SPEC["d5"] = dict(bg="gray", els=[(0.0, ("logo", "BOT", 240), 480, 400), ("textor", ("card", "JOHN TEXTOR", "AFASTADO DA SAF • ABRIL", "BOT", 760), 1300, 330),
                                 ("dívida", ("num", "R$ 3,5 bi", "DE DÍVIDA", RED, 190), 1300, 620)])
SPEC["d6"] = dict(bg="gray", els=[(0.0, ("big", "CIENCIANO 6 x 1 BOTAFOGO", 80, RED), cx, 170),
                                 ("franclim", ("coach", "FRANCLIM CARVALHO", "AGOSTO", "BOT", 780), 560, 430), ("demitido", ("stamp", "DEMITIDO", 100, RED), 560, 620, -6),
                                 ("tite", ("card", "TITE", "NOVO TÉCNICO • SETEMBRO", "BOT", 620), 1380, 430), ("tite", ("pol", "tite", 300), 1380, 760, 3)])
SPEC["d7"] = dict(tab=(8, 32, "caminho", "g-4"), hl=("CRU",), els=[("artur", ("logo", "CRU", 200), RX, 300), ("lanterna", ("chip", "MARÇO: LANTERNA", 50, WHITE, (160, 20, 30)), RX, 520),
                                                                   ("g-4", ("big", "→ G-4", 140, AMB), RX, 700)])
SPEC["d8"] = dict(tab=(28, 28), hl=("COR",), els=[("corinthians", ("logo", "COR", 260), RX, 420), ("louca", ("big", "A HISTÓRIA MAIS LOUCA", 70, AMB), RX, 700)])

# ================= CAP 4 =================
@sc("cap4")
def _(img, t, d, T): chapter(img, t, 4, "O DESABAMENTO", "RODADAS 23 A 35", "itaquera")

LOSS = [("CRU", "1x2", "cruzeiro"), ("CFC", "2x1", "coritiba"), ("SAN", "0x1", "santos"), ("CHA", "1x2", "chapecoense"), ("FLA", "2x1", "flamengo"), ("FLU", "1x3", "fluminense"), ("INT", "2x1", "internacional"), ("PAL", "4x1", "quatro")]


def losses(img, t, n_kw):
    for k, (c, sc_, kw) in enumerate(LOSS[:n_kw]):
        x = 150 + 232 * k; t0 = w(kw) - 0.2 if isinstance(kw, str) else kw
        if t < t0: continue
        u = back((t - t0) / 0.3); paste(img, logo(c, 120), x, 360, 1, 0.2 + 0.8 * u)
        paste(img, chip(sc_, 40, WHITE, (40, 40, 48)), x, 470, 1, 0.2 + 0.8 * u)
        paste(img, xmark(70), x + 60, 300, 1, 0.2 + 0.8 * back((t - t0 - 0.15) / 0.3)) if t > t0 + 0.15 else None


@sc("e1")
def _(img, t, d, T):
    bg(img, "gray", T); pop(img, logo("COR", 160), cx, 150, t, 0.0); losses(img, t, 1)
    pop(img, chip("16 DE AGOSTO • EM CASA", 46, INK, AMB), cx, 620, t, 0.2); pop(img, tx("UMA DERROTA.", 90), cx, 760, t, w("uma") - 0.2)


@sc("e2")
def _(img, t, d, T):
    bg(img, "gray", T); pop(img, logo("COR", 160), cx, 150, t, 0.0)
    for k, (c, sc_, kw) in enumerate(LOSS[:7]):
        x = 150 + 232 * k; t0 = -1 if k == 0 else w(kw) - 0.2
        if t < t0: continue
        u = back((t - t0) / 0.3) if k else 1
        paste(img, logo(c, 120), x, 360, 1, 0.2 + 0.8 * u); paste(img, chip(sc_, 40, WHITE, (40, 40, 48)), x, 470, 1, 0.2 + 0.8 * u)
        paste(img, xmark(70), x + 60, 300, 1, 1)
    n = sum(1 for k, (c, s_, kw) in enumerate(LOSS[:7]) if k == 0 or t >= w(kw) - 0.2)
    paste(img, tx(f"{n} DERROTA{'S' if n > 1 else ''}", 120, RED), cx, 700, 1)


@sc("e3")
def _(img, t, d, T):
    bg(img, "red", T)
    for k, (c, sc_, kw) in enumerate(LOSS[:7]):
        x = 150 + 232 * k; paste(img, logo(c, 100), x, 240, 0.8); paste(img, xmark(60), x + 50, 190, 1)
    pop(img, tx("7 DERROTAS SEGUIDAS", 110, WHITE), cx, 450, t, 0.0)
    pop(img, namecard("FERNANDO DINIZ", "CORINTHIANS", "COR", 760, (200, 30, 40)), cx, 680, t, w("diniz") - 0.2)
    pop(img, stamp("DEMITIDO • 07/10", 90, RED), cx + 200, 820, t, w("demitido") - 0.15, 0.3, -6)


@sc("e4")
def _(img, t, d, T):
    bg(img, "red", T)
    for k, (c, sc_, kw) in enumerate(LOSS[:8]):
        x = 150 + 232 * k
        if k == 7 and t < w("oitava") - 0.2: continue
        u = 1 if k < 7 else back((t - w("oitava") + 0.2) / 0.3)
        paste(img, logo(c, 100), x, 200, 0.85, 0.2 + 0.8 * u); paste(img, xmark(60), x + 50, 150, 1, 0.2 + 0.8 * u)
    pop(img, scorebox("PAL", "COR", 4, 1, 120, "30ª RODADA • 11/10"), cx, 480, t, w("quatro") - 0.2)
    pop(img, stamp("PIOR SEQUÊNCIA DA HISTÓRIA", 80, WHITE), cx, 800, t, w("pior") - 0.2, 0.3, -3)

SPEC["e5"] = dict(bg="navy", els=[(0.0, ("pol", "seedorf", 400), 520, 500, -3), ("seedorf", ("card", "CLARENCE SEEDORF", "NOVO TÉCNICO • 11/10", "COR", 760), 1320, 380),
                                 ("quatro", ("num", "4x", "CAMPEÃO DA CHAMPIONS", AMB, 200), 1320, 660)])
SPEC["e6"] = dict(tab=(31, 32, 0.3, "zona"), hl=("COR",), els=[("zona", ("logo", "COR", 200), RX, 340), ("zona", ("stamp", "Z-4", 200, RED), RX, 600, -6)])
SPEC["e7"] = dict(tab=(33, 34, 0.3, "primeiro"), hl=("CHA",), els=[(0.0, ("score", "CHA", "MIR", 1, 2, 100, "03/11 • GOL CONTRA DO GOLEIRO"), RX, 300),
                                                                   ("primeiro", ("stamp", "REBAIXADO", 105, RED), RX + 20, 560, -4), ("quatro", ("chip", "1º REBAIXADO • 4 RODADAS ANTES", 40, INK, AMB), RX, 760)])
SPEC["e8"] = dict(tab=(28, 33, "inter", "cair"), hl=("INT",), els=[("pezzolano", ("coach", "PEZZOLANO", "DEMITIDO • SETEMBRO", "INT", 760), RX, 300),
                                                                   ("eduardo", ("card", "EDUARDO BAPTISTA", "MISSÃO: NÃO CAIR", "INT", 760), RX, 520), ("cair", ("stamp", "NÃO CAIR", 110, RED), RX, 760, -4)])
SPEC["e8b"] = dict(bg="blue", els=[(0.0, ("logo", "CRU", 200), cx, 200), ("palmeiras", ("score", "CRU", "PAL", 2, 1, 100, "18/11"), cx, 460),
                                  ("sete", ("num", "7", "VITÓRIAS SEGUIDAS • RECORDE DA EDIÇÃO", AMB, 200), cx, 760)])
SPEC["e9"] = dict(tab=(35, 35), hl=("FLA", "PAL"), els=[("título", ("big", "UM TÍTULO", 120, AMB), RX, 380), ("casa", ("chip", "NA CASA DO PALMEIRAS", 54, INK, AMB), RX, 580)])

# ================= CAP 5 =================
@sc("cap5")
def _(img, t, d, T): chapter(img, t, 5, "O TÍTULO", "RODADAS 36 E 37", "allianz")

SPEC["f1"] = dict(bg=("allianz", 175, 4), els=[(0.0, ("chip", "21 DE NOVEMBRO • NUBANK PARQUE", 50, INK, AMB), cx, 170), ("palmeiras", ("score", "PAL", "FLA", 0, 0, 140, "36ª RODADA"), cx, 470),
                                               ("perdesse", ("chip", "SE O FLAMENGO NÃO PERDER = CAMPEÃO", 46, WHITE, (160, 20, 30)), cx, 780)])
SPEC["f2"] = dict(bg=("allianz", 175, 4), els=[(0.0, ("score", "PAL", "FLA", 1, 0, 140, "11' JHON ARIAS"), cx, 400), ("arias", ("pol", "arias", 300), 1620, 720, 4)])
SPEC["f3"] = dict(bg=("allianz", 175, 4), els=[(0.0, ("score", "PAL", "FLA", 1, 0, 140, "11' JHON ARIAS"), cx, 400), ("quatro", ("chip", "CARLOS MIGUEL: 4 DEFESAS", 46, INK, AMB), cx, 680),
                                               ("lino", ("score", "PAL", "FLA", 1, 1, 140, "75' SAMUEL LINO"), cx, 400)])
SPEC["f4"] = dict(tab=(35, 36, 0.2, "campeão"), hl=("FLA",), els=[("campeão", ("logo", "FLA", 230), RX, 330), ("campeão", ("stamp", "CAMPEÃO", 115, AMB), RX + 20, 580, -5),
                                                                 ("duas", ("chip", "2 RODADAS ANTES DO FIM", 50, INK, AMB), RX, 780)])
SPEC["f5"] = dict(bg="red", els=[(0.0, ("num", "5", "TÍTULOS NOS PONTOS CORRIDOS", AMB, 240), cx, 280), ("ninguém", ("chip", "2009 • 2019 • 2020 • 2025 • 2026", 50, INK, AMB), cx, 500),
                                ("português", ("card", "LEONARDO JARDIM", "5 DOS ÚLTIMOS 8 COM PORTUGUESES", "FLA", 900), cx, 720)])
SPEC["f5b"] = dict(bg="red", els=[(0.0, ("num", "19", "TÍTULOS PELO FLAMENGO", AMB, 240), cx, 330), ("arrascaeta", ("chip", "ARRASCAETA", 54, INK, AMB), cx - 260, 640),
                                 ("bruno", ("chip", "BRUNO HENRIQUE", 54, INK, AMB), cx + 260, 640), ("maiores", ("big", "OS MAIORES CAMPEÕES DO CLUBE", 70), cx, 800)])
SPEC["f6"] = dict(tab=(35, 36, 0.2, "rebaixado"), hl=("REM",), els=[(0.0, ("score", "CAP", "REM", 4, 2, 100, "22/11"), RX, 290), ("rebaixado", ("stamp", "REBAIXADO", 105, RED), RX + 20, 540, -4),
                                                                   ("trinta", ("chip", "VOLTOU DEPOIS DE 31 ANOS", 46, INK, AMB), RX, 720), ("durou", ("chip", "DUROU 1 TEMPORADA", 46, WHITE, (160, 20, 30)), RX, 820)])
SPEC["f7"] = dict(bg="green", els=[(0.0, ("score", "CHA", "PAL", 3, 0, 105, "24/11 • 14 DA BASE"), 560, 330), ("final", ("chip", "28/11 • FINAL DA LIBERTADORES", 44, INK, AMB), 1360, 230),
                                  ("tetracampeão", ("logo", "PAL", 250), 1360, 470), ("tetracampeão", ("stamp", "TETRA DA AMÉRICA", 90, AMB), 1360, 700, -4)])
SPEC["f8"] = dict(tab=(37, 37), hl=("MIR", "COR", "BOT", "INT", "GRE"), els=[("duas", ("num", "2", "VAGAS NA SÉRIE B", RED, 220), RX, 330), ("cinco", ("crests", ["MIR", "COR", "BOT", "INT", "GRE"], 110), RX, 620)])

# ================= CAP 6 =================
@sc("cap6")
def _(img, t, d, T): chapter(img, t, 6, "A ÚLTIMA NOITE", "RODADA 38 • 02/12", "mineirao")

SPEC["g1"] = dict(tab=(37, 37), hl=("MIR", "COR", "BOT", "INT", "GRE"), els=[("mirassol", ("big", "MIR 44 • COR 44", 80, WHITE), RX, 320), ("botafogo", ("big", "BOT 43", 100, AMB), RX, 480),
                                                                             ("internacional", ("big", "INT 41 • GRE 41", 80, RED), RX, 640)])


@sc("g2")
def _(img, t, d, T):
    bg(img, "navy", T)
    games = [("REM", "COR"), ("SAN", "BOT"), ("CRU", "INT"), ("GRE", "MIR")]
    for k, (a, b) in enumerate(games):
        pop(img, scorebox(a, b, 0, 0, 100), 520 + 880 * (k % 2), 330 + 280 * (k // 2), t, 0.2 + 0.2 * k)
    pop(img, chip("QUARTA • 21H30 • 10 JOGOS AO MESMO TEMPO", 50, INK, AMB), cx, 860, t, w("quarta") - 0.2)


def board(img, t, st, hi=None, tshake=None):
    """placar simultâneo: st = {(a,b): (ga,gb,sub)}"""
    games = [("REM", "COR"), ("SAN", "BOT"), ("CRU", "INT"), ("GRE", "MIR")]
    for k, g in enumerate(games):
        ga, gb, sub = st[g]; x = 520 + 880 * (k % 2); y = 300 + 300 * (k // 2)
        el = scorebox(g[0], g[1], ga, gb, 100, sub)
        if hi and g != hi: el = Image.blend(Image.new("RGBA", el.size, (0, 0, 0, 0)), el, 0.45)
        paste(img, el, x + (shake(t, tshake, 12) if g == hi and tshake is not None else 0), y, 1)


SC0 = {("REM", "COR"): (0, 0, None), ("SAN", "BOT"): (0, 0, None), ("CRU", "INT"): (0, 0, None), ("GRE", "MIR"): (0, 0, None)}


@sc("g3")
def _(img, t, d, T):
    bg(img, "navy", T); st = dict(SC0); te = w("três") - 0.2
    if t > te: st[("REM", "COR")] = (0, 3, "2º TEMPO")
    board(img, t, st, ("REM", "COR"), te); pop(img, stamp("SALVO", 110, GREEN), 520, 160, t, w("salvo") - 0.2, 0.3, -5)


@sc("g4")
def _(img, t, d, T):
    bg(img, "navy", T); st = dict(SC0); st[("REM", "COR")] = (0, 3, "2º TEMPO"); te = w("intervalo") - 0.2
    if t > te: st[("SAN", "BOT")] = (3, 0, "INTERVALO")
    board(img, t, st, ("SAN", "BOT"), te); pop(img, chip("SE VENCER, ESTÁ SALVO", 44, INK, AMB), 1400, 120, t, w("vencesse") - 0.2)


@sc("g5")
def _(img, t, d, T):
    bg(img, "navy", T); st = dict(SC0); st[("REM", "COR")] = (0, 0, "1º TEMPO"); st[("SAN", "BOT")] = (3, 0, "INTERVALO"); te = w("abriu") - 0.2
    if t > te: st[("CRU", "INT")] = (0, 1, "24' ALERRANDRO")
    board(img, t, st, ("CRU", "INT"), te)
    pop(img, chip("NO INTERVALO, CAINDO: GRÊMIO", 50, WHITE, (160, 20, 30)), cx, 120, t, w("intervalo") - 0.2)


@sc("g6")
def _(img, t, d, T):
    bg(img, "navy", T); st = dict(SC0); st[("REM", "COR")] = (0, 3, "2º TEMPO"); st[("SAN", "BOT")] = (3, 0, "2º TEMPO"); st[("CRU", "INT")] = (0, 1, "24' ALERRANDRO"); te = w("faz") - 0.2
    if t > te: st[("GRE", "MIR")] = (1, 0, "2º TEMPO")
    board(img, t, st, ("GRE", "MIR"), te); pop(img, chip("GRÊMIO SOBE PRA 44", 50, INK, AMB), cx, 120, t, w("quarenta") - 0.2)


@sc("g7")
def _(img, t, d, T):
    bg(img, "navy", T); st = dict(SC0); st[("REM", "COR")] = (0, 3, "2º TEMPO"); st[("SAN", "BOT")] = (3, 0, "2º TEMPO"); st[("GRE", "MIR")] = (1, 0, "2º TEMPO")
    t1, t2, t3 = w("rojas") - 0.2, w("kaio") - 0.2, w("carbonero") - 0.2
    sc_ = (0, 1, "24' ALERRANDRO")
    if t > t1: sc_ = (1, 1, "60' G. ROJAS")
    if t > t2: sc_ = (2, 1, "68' KAIO JORGE")
    if t > t3: sc_ = (2, 2, "77' CARBONERO")
    st[("CRU", "INT")] = sc_; last = max([x for x in (t1, t2, t3) if t > x] or [t1])
    board(img, t, st, ("CRU", "INT"), last)
    pop(img, chip("EMPATE NÃO SERVIA PRO INTER", 50, WHITE, (160, 20, 30)), cx, 120, t, w("empate") - 0.2)


@sc("g8")
def _(img, t, d, T):
    kb(img, "mineirao", t, d, dim=200, blur=6); te = w("três") - 0.2
    pop(img, tx("90+2'", 200, AMB, "anton", 10), cx, 260, t, 0.0)
    pop(img, scorebox("CRU", "INT", 3 if t > te else 2, 2, 150, "WESLEY" if t > te else None), cx + shake(t, te, 20), 620, t, 0.2)


SPEC["g9"] = dict(tab=(37, 38, 0.2, "cai"), hl=("INT",), els=[("cai", ("logo", "INT", 220), RX, 320), ("cai", ("stamp", "REBAIXADO", 105, RED), RX + 20, 560, -4),
                                                           ("dez", ("chip", "2ª QUEDA • 2016 E 2026", 50, INK, AMB), RX, 760)])
SPEC["g10"] = dict(tab=(38, 38), hl=("BOT",), els=[(0.0, ("score", "SAN", "BOT", 4, 0, 80, "FINAL"), RX, 180), (0.0, ("logo", "BOT", 140), RX, 360), ("quarta", ("stamp", "QUARTA QUEDA", 100, RED), RX + 20, 520, -4),
                                                    ("dois", ("chip", "2002 • 2014 • 2020 • 2026", 48, INK, AMB), RX, 680), ("libertadores", ("chip", "CAMPEÃO DA AMÉRICA EM 2024", 44, WHITE, (30, 34, 46)), RX, 790)])


@sc("g11")
def _(img, t, d, T):
    bg(img, "navy", T); table(img, 38, 38, 1, ("FLA", "PAL", "BOT", "INT", "REM", "CHA"), x0=70)
    pop(img, tx("TABELA FINAL", 120, WHITE), RX, 300, t, 0.1)
    pop(img, crest_row(["FLA"], 160), RX - 160, 520, t, 0.3); pop(img, tx("CAMPEÃO", 60, AMB), RX + 90, 520, t, 0.4)
    pop(img, crest_row(["BOT", "INT", "REM", "CHA"], 100), RX, 720, t, 0.6); pop(img, tx("SÉRIE B 2027", 60, RED), RX, 840, t, 0.7)

# ================= FECHAMENTO =================
SPEC["z1"] = dict(bg="navy", els=[(0.0, ("num", "1.011", "GOLS", AMB, 200), 420, 330), ("vinte", ("num", "21", "TÉCNICOS DEMITIDOS", RED, 200), 1500, 330),
                                 ("pedro", ("card", "PEDRO", "FLAMENGO • 21 GOLS", "FLA", 640), 520, 720), ("viveros", ("card", "KEVIN VIVEROS", "ATHLETICO • 21 GOLS", "CAP", 680), 1400, 720)])
SPEC["z1b"] = dict(bg="navy", els=[(0.0, ("card", "KEVIN VIVEROS", "ATHLETICO-PR • 21 GOLS", "CAP", 760), cx, 330), ("vendido", ("stamp", "VENDIDO AO CSKA", 110, RED), cx, 600, -4)])
SPEC["z2"] = dict(bg="navy", els=[(0.0, ("logo", "CRU", 180), 480, 300), ("terceiro", ("chip", "DA LANTERNA AO 3º", 54, INK, AMB), 480, 520), ("oito", ("chip", "8 VITÓRIAS SEGUIDAS NO FIM", 40, WHITE, (30, 34, 46)), 480, 640),
                                 ("palmeiras", ("logo", "PAL", 180), 1420, 300), ("dezenove", ("chip", "19 RODADAS LÍDER", 44, INK, AMB), 1420, 500), ("vice", ("chip", "VICE", 50, WHITE, (40, 40, 48)), 1420, 600),
                                 ("tetra", ("stamp", "TETRA DA AMÉRICA", 80, AMB), 1420, 740, -4)])


@sc("z3")
def _(img, t, d, T):
    bg(img, "green", T)
    pop(img, logo("PAL", 200), cx, 200, t, 0.0)
    pop(img, tx("PRIORIZAR A LIBERTADORES", 100, WHITE), cx, 420, t, w("priorizar") - 0.3)
    pop(img, tx("FOI CERTO?", 120, AMB), cx, 560, t, w("libertadores") - 0.1)
    pop(img, chip("A) SIM, TETRA VALE MAIS", 50, INK, AMB), cx - 420, 760, t, w("ou") - 0.2)
    pop(img, chip("B) DAVA PRA GANHAR OS DOIS", 50, WHITE, (160, 20, 30)), cx + 420, 760, t, w("dois") - 0.2)
    if t > d - 7.2:  # tela final com créditos
        u = ease((t - (d - 7.2)) / 0.6); img.alpha_composite(Image.new("RGBA", (W, H), (8, 10, 16, int(252 * u))))
        if u > 0.5:
            paste(img, tx("SYLENCE FC", 120, AMB), cx, 230, 1); paste(img, tx("SE INSCREVE PRA NÃO PERDER O PRÓXIMO", 56), cx, 360, 1)
            L = ["Fotos: Wikimedia Commons (autores e licenças na descrição) • Escudos: marcas dos clubes, uso informativo",
                 "Dados: football-data.org e imprensa esportiva (conferidos em 2 fontes)",
                 "Música: Kevin MacLeod (incompetech.com), licença CC BY 4.0", TRACKS,
                 "Efeitos sonoros: CC0 • Narração: voz sintética"]
            for k, s in enumerate(L): paste(img, text_el(s, font("sb", 28), (225, 225, 230), 3), cx, 540 + 58 * k, 1)

TRACKS = "Gathering Darkness, Movement Proposition, Rising Game, Volatile Reaction, The Descent, Aggressor, Hero Down, Dreamer"
SPEC["z3"] = None
del SPEC["z3"]

SFX["c0"] = [("o1", 0.0, "riser", 0.2), ("o2", "wesley", "torcida_grita_gol", 0.3), ("o2", "wesley", "tambor_impacto", 0.3), ("o3", "quatro", "whoosh_boom", 0.25),
             ("o4", "libertadores", "pop_1", 0.2), ("o4", "palmeiras", "pop_1", 0.2), ("o4", "corinthians", "pop_1", 0.2)]
SFX["c4"] = [("e1", "cruzeiro", "buzzer", 0.15), ("e2", "coritiba", "buzzer", 0.12), ("e2", "santos", "buzzer", 0.12), ("e2", "chapecoense", "buzzer", 0.12),
             ("e2", "flamengo", "buzzer", 0.12), ("e2", "fluminense", "buzzer", 0.12), ("e2", "internacional", "buzzer", 0.12), ("e3", "demitido", "tambor_impacto", 0.28), ("e4", "quatro", "tambor_impacto", 0.3)]
SFX["c6"] = [("g2", "quarta", "apito_juiz", 0.3), ("g3", "três", "torcida_grita_gol", 0.2), ("g4", "intervalo", "torcida_aww", 0.2), ("g5", "abriu", "torcida_grita_gol", 0.2),
             ("g6", "faz", "torcida_grita_gol", 0.25), ("g7", "rojas", "torcida_grita_gol", 0.2), ("g7", "kaio", "torcida_grita_gol", 0.2), ("g7", "carbonero", "torcida_reacao_gol", 0.2),
             ("g8", 0.0, "riser", 0.22), ("g8", "três", "torcida_grita_gol", 0.35), ("g8", "três", "tambor_impacto", 0.35)]
SFX["c5"] = [("f2", "onze", "torcida_grita_gol", 0.25), ("f3", "lino", "torcida_reacao_gol", 0.25), ("f4", "campeão", "torcida_comemora", 0.25)]
