"""QUI 17/12 12:30 — quadro de quinta: TOP 5 "maiores brasileiros da Libertadores" (gancho: 4 x 4 Palmeiras e Flamengo; desempate = finais).
Dados: Flashscore (ranking após o tetra, 28/11/2026: Palmeiras e Flamengo 4; Grêmio, Santos, São Paulo 3), Soccerway (todas as finais 1960–2024),
Buenos Aires Herald / palmeiras.com.br (Palmeiras 1x0 Estudiantes, Montevidéu, 28/11/2026, gol de Sosa), Flamengo 1x0 Palmeiras em Lima (29/11/2025).
Finais: PAL 1961 V, 1968 V, 1999 C, 2000 V, 2020 C, 2021 C, 2025 V, 2026 C = 8 | FLA 1981, 2019, 2021 V, 2022, 2025 = 5 |
SAO 1974 V, 1992, 1993, 1994 V, 2005, 2006 V = 6 | SAN 1962, 1963, 2003 V, 2011, 2020 V = 5 | GRE 1983, 1984 V, 1995, 2007 V, 2017 = 5."""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/qui17")
from extra import *
sys.modules.pop("scripts", None)
from scripts import TOP
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["blk"] = ((26, 26, 30), (6, 6, 8))
_G.PALETTE["gre"] = ((20, 110, 190), (4, 22, 50))
_G.PALETTE["san"] = ((70, 70, 76), (8, 8, 10))
_G.PALETTE["sao"] = ((190, 30, 40), (24, 4, 6))
_G.PALETTE["fla"] = ((170, 20, 30), (30, 4, 6))
_G.PALETTE["pal"] = ((20, 120, 66), (4, 36, 18))
_G.PALETTE["gold"] = ((120, 90, 20), (24, 16, 4))
_G.PALETTE["est"] = ((150, 20, 30), (20, 4, 6))
_G._grad.cache_clear()
YEL = (255, 222, 40); PG = (22, 140, 74); FR = (200, 24, 36); GLD = (255, 205, 60)

# (seg, rank, clube, títulos, vices, adesivo, palavra troféus, palavra finais, palavra adesivo)
ITEMS = [(2, 5, "GRE", [1983, 1995, 2017], [1984, 2007], "ÚLTIMO: 2017", "tres", "ultimo", "dezessete"),
         (3, 4, "SAN", [1962, 1963, 2011], [2003, 2020], "2 COM PELÉ", "tres", "tambem", "pele"),
         (4, 3, "SAO", [1992, 1993, 2005], [1974, 1994, 2006], "6 FINAIS", "tres", "seis", "finais"),
         (6, 2, "FLA", [1981, 2019, 2022, 2025], [2021], "VENCEU O VERDÃO EM LIMA", "quatro", "cinco", "lima"),
         (7, 1, "PAL", [1999, 2020, 2021, 2026], [1961, 1968, 2000, 2025], "8 FINAIS • RECORDE", "quatro", "oito", "nenhum")]
ORDER = ["GRE", "SAN", "SAO", "FLA", "PAL"]


def emo(img, name, x, y, t, t0, sz=150):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=14): return text_el(s, F("anton", size), col, st)
def sticker(s, size=74): return chip(s, size, INK, YEL, "blk", 0.5, 0.25)


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def progress(img, cur, t, hide_cur=False):
    pw, gap = 176, 14; x0 = W / 2 - (5 * pw + 4 * gap) / 2 + pw / 2
    for k in range(5):
        x = x0 + k * (pw + gap); y = 300
        on = k == cur; done = k < cur
        col = YEL if on else ((48, 52, 64) if not done else (235, 235, 240))
        p = panel(pw, 96, col + (255,), 48, (255, 255, 255, 90)); d = ImageDraw.Draw(p)
        d.text((44, 48), f"{5 - k}º", font=F("anton", 52), fill=INK if (on or done) else WHITE, anchor="mm")
        if done or (on and not hide_cur):
            lg = logo(ORDER[k], 70); p.alpha_composite(lg, (int(pw - 44 - lg.width / 2), int(48 - lg.height / 2)))
        else:
            d.text((pw - 50, 48), "?", font=F("anton", 56), fill=(200, 200, 210), anchor="mm")
        paste(img, p, x, y + (shake(t, 0.0, 10, 0.3) if on else 0), 1, 1.08 if on else 1.0)


def finals_row(img, wins, losses, t, t0, y, step=0.12, hl=None):
    """linha do tempo das finais: pílula dourada = campeão, cinza = vice (ordem cronológica)."""
    fs = sorted([(a, True) for a in wins] + [(a, False) for a in losses])
    n = len(fs); pw = min(200, int((W - 100 - (n - 1) * 12) / n)); x0 = W / 2 - (n * pw + (n - 1) * 12) / 2 + pw / 2
    for k, (a, w) in enumerate(fs):
        tk = t0 + k * step
        if t < tk: continue
        u = min(1, (t - tk) / 0.2)
        p = panel(pw, 120, (GLD if w else (70, 72, 80)) + (255,), 22, (255, 255, 255, 120)); d = ImageDraw.Draw(p)
        d.text((pw / 2, 44), str(a), font=F("anton", 46 if pw > 120 else 38), fill=INK if w else WHITE, anchor="mm")
        d.text((pw / 2, 92), "CAMPEÃO" if w else "VICE", font=font("blk", 22 if pw > 120 else 18), fill=INK if w else (210, 210, 215), anchor="mm")
        sc = 0.4 + 0.6 * back(u) + (0.12 if (hl and a == hl) else 0)
        paste(img, p, x0 + k * (pw + 12), y, 1, sc)
    return fs


def trophies(img, n, t, t0, y, h=130, step=0.14):
    tw = h * 0.8 + 26; x0 = W / 2 - (n * tw) / 2 + tw / 2
    for k in range(n):
        tk = t0 + k * step
        if t < tk: continue
        pop(img, trophy(h, GLD), x0 + k * tw, y, t, tk, 0.22, (-6, 4, -3, 6)[k % 4])


def s0(img, t, T):  # gancho: tela dividida verde x vermelho, 4 x 4
    d = ImageDraw.Draw(img)
    sl = 60 * math.sin(T * 1.3)
    d.polygon([(0, 0), (W / 2 + 140 + sl, 0), (W / 2 - 140 + sl, H), (0, H)], fill=(18, 110, 60))
    d.polygon([(W / 2 + 140 + sl, 0), (W, 0), (W, H), (W / 2 - 140 + sl, H)], fill=(160, 18, 28))
    d.line([(W / 2 + 140 + sl, 0), (W / 2 - 140 + sl, H)], fill=WHITE, width=10)
    tq = max(0.25, min(0.42, wt(0, "quatro", 0.0) + 0.3))
    paste(img, logo("PAL", 330), 250 + shake(t, tq, 24, 0.35), 640, 1, 1.0 + 0.25 * max(0, 1 - t * 5))
    paste(img, logo("FLA", 330), W - 250 + shake(t, tq, 24, 0.35), 640, 1, 1.0 + 0.25 * max(0, 1 - t * 5))
    paste(img, big("4", 300, YEL, 16), 250, 980, 1, 1.0 + 0.3 * max(0, 1 - t * 6))
    paste(img, big("4", 300, YEL, 16), W - 250, 980, 1, 1.0 + 0.3 * max(0, 1 - t * 6))
    pop(img, big("x", 150, WHITE, 12), cx, 980, t, 0.0, 0.15)
    pop(img, chip("TÍTULOS DA LIBERTADORES", 54, INK, WHITE), cx, 1180, t, 0.05, 0.2, -2)
    flash(img, t, tq, (255, 255, 255), 210)
    tn = wt(0, "numero", 1.6) - 0.1
    if t > tn:
        pop(img, sticker("SÓ 1 NÚMERO DESEMPATA", 70), cx + shake(t, tn, 14, 0.3), 1330, t, tn, 0.22, -4)
        pop(img, big("?", 200, YEL, 12), cx, 430, t, tn + 0.1, 0.22, 8)


def s1(img, t, T):
    progress(img, -1, t)
    img.alpha_composite(rays(W, H, cx, 760, T, (255, 220, 120), 14, 45))
    pop(img, big("TOP 5", 320, YEL, 16), cx + shake(t, 0.0, 16, 0.3), 690, t, 0.0, 0.25, -3)
    pop(img, chip("MAIORES DO BRASIL", 70, WHITE, PG), cx, 950, t, 0.2, 0.25, 2)
    pop(img, chip("NA LIBERTADORES", 70, INK, WHITE), cx, 1060, t, wt(1, "libertadores", 1.2) - 0.1, 0.25, -2)
    tf = wt(1, "fica", 1.8) - 0.1
    pop(img, chip("FICA ATÉ O 1º", 56, INK, YEL), cx + 220, 1220, t, tf, 0.22, -5)
    emo(img, "olhos", 200, 1220, t, tf + 0.1, 130)


def make_item(it):
    i, rank, cl, wins, losses, stk, wtr, wfi, wst = it

    def sc(img, t, T):
        progress(img, 5 - rank, t)
        if cl == "PAL": img.alpha_composite(rays(W, H, 700, 600, T, (255, 230, 120), 16, 50))
        pop(img, big(f"{rank}º", 250, YEL, 14), 230, 590, t, 0.0, 0.25, -4)
        pop(img, logo(cl, 290), 700, 600, t, 0.1, 0.28, 4)
        ttr = wt(i, wtr, 0.9) - 0.12
        trophies(img, len(wins), t, ttr, 865, 125)
        tfi = wt(i, wfi, ttr + 0.8) - 0.1
        if cl in ("FLA", "PAL") or cl == "SAO":
            if t > tfi - 0.2:
                pop(img, chip(f"{len(wins) + len(losses)} FINAIS", 54, WHITE, INK), cx, 1010, t, tfi - 0.1, 0.2)
        finals_row(img, wins, losses, t, min(tfi, ttr + 0.4), 1135, 0.09 if cl == "PAL" else 0.12, 2025 if cl == "FLA" else None)
        tsk = wt(i, wst, tfi + 1.0) - 0.05
        if t > tsk:
            pop(img, sticker(stk, 70 if len(stk) < 16 else 58), cx + 60 + shake(t, tsk, 12, 0.3), 1300, t, tsk, 0.22, -6)
        if cl == "SAN": emo(img, "fogo", 170, 1300, t, tsk + 0.15, 130)
        if cl == "FLA": emo(img, "chorando", 120, 1300, t, tsk + 0.2, 120)
        if cl == "PAL": emo(img, "trofeu", 130, 1300, t, tsk + 0.15, 130)
    return sc


def s5(img, t, T):  # re-gancho: empate de 4
    progress(img, 3, t, True)
    img.alpha_composite(rays(W, H, cx, 780, T, (255, 230, 120), 12, 40))
    pop(img, big("4", 380, YEL, 16), cx - 260, 760, t, 0.0, 0.22, -4)
    pop(img, big("=", 220, WHITE, 12), cx, 760, t, 0.12, 0.2)
    pop(img, big("4", 380, YEL, 16), cx + 260, 760, t, 0.2, 0.22, 4)
    pop(img, big("?", 150, WHITE, 10), cx - 260, 1060, t, 0.35, 0.2, -8)
    pop(img, big("?", 150, WHITE, 10), cx + 260, 1060, t, 0.45, 0.2, 8)
    te = wt(5, "empate", 1.2) - 0.1
    pop(img, chip("O EMPATE É DE 4 TÍTULOS", 62, INK, YEL), cx, 1250, t, te, 0.22, -2)
    emo(img, "olhos", 880, 470, t, 0.3, 140)


def s8(img, t, T):  # revanche 1968 -> 2026
    tl = 0.0
    pop(img, logo("EST", 300), cx, 560, t, tl, 0.25)
    t68 = wt(8, "sessenta", 2.6) - 0.15
    pop(img, chip("1968", 80, WHITE, INK), cx - 260, 850, t, min(t68, 0.4), 0.22, -4)
    if t > min(t68, 0.4) + 0.15: pop(img, stamp("VICE", 90, RED), cx - 260, 990, t, min(t68, 0.4) + 0.15, 0.22, -8)
    pop(img, chip("2026", 80, INK, GLD), cx + 260, 850, t, wt(8, "tetra", 0.3) - 0.05, 0.22, 4)
    if t > wt(8, "tetra", 0.3) + 0.1:
        pop(img, stamp("TETRA", 90, PG), cx + 260, 990, t, wt(8, "tetra", 0.3) + 0.1, 0.22, 6)
    tm = wt(8, "mesmo", 1.0) - 0.1
    pop(img, scorebox("PAL", "EST", 1, 0, 110), cx, 1200, t, tm, 0.25)
    pop(img, chip("MONTEVIDÉU • 28/11/2026", 44, WHITE, INK), cx, 1340, t, tm + 0.15, 0.22, -2)
    if t > t68: emo(img, "coracao_verde", 900, 520, t, t68, 130)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 45))
    pop(img, txt("QUEM É O", 100, WHITE, 12), cx, 400, t, 0.0, 0.22, -2)
    pop(img, big("MAIOR?", 220, YEL, 12), cx, 580, t, 0.08, 0.22, 2)
    pop(img, logo("PAL", 240), cx - 300, 870, t, wt(9, "palmeiras", 1.4) - 0.1, 0.25, -5)
    pop(img, txt("OU", 90, WHITE, 10), cx, 870, t, wt(9, "ou", 1.7) - 0.1, 0.2)
    pop(img, logo("FLA", 240), cx + 300, 870, t, wt(9, "flamengo", 1.9) - 0.1, 0.25, 5)
    tc = wt(9, "comenta", 1.2) - 0.1
    if t > tc:
        p = panel(760, 120, (250, 250, 252, 255), 60, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((40, 60), "Comenta", font=font("bd", 52), fill=(90, 90, 100), anchor="lm")
        n = int(min(1, (t - tc) / 0.6) * 9); d.rounded_rectangle((300, 18, 720, 102), 42, fill=YEL)
        d.text((510, 60), "PALMEIRAS"[:max(1, n)], font=F("anton", 56), fill=INK, anchor="mm")
        pop(img, p, cx, 1110, t, tc, 0.25)
    pop(img, chip("OU FLAMENGO", 56, WHITE, FR), cx + 160, 1250, t, wt(9, "flamengo", 1.9), 0.22, 3)


SC = [s0, s1] + [make_item(it) for it in ITEMS[:3]] + [s5, make_item(ITEMS[3]), make_item(ITEMS[4]), s8, s_end]
PAL = ["blk", "night", "gre", "san", "sao", "night", "fla", "pal", "est", "pal"]
S = Short("/home/claude/qui17", TOP, SC, "TOP 5 • LIBERTADORES", PAL, "Heroic_Age", 4)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    tq = max(0.25, min(0.42, wt(0, "quatro", 0.0) + 0.3))
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", tq, 0.4), ("pop_1", wt(0, "numero", 1.6) - 0.1, 0.25), ("ding", wt(0, "numero", 1.6), 0.15),
          ("glitch_1", S.segs[1][0], 0.3), ("tambor_impacto", S.segs[1][0], 0.28), ("pop_1", S.segs[1][0] + 0.2, 0.22),
          ("pop_1", S.segs[1][0] + wt(1, "libertadores", 1.2) - 0.1, 0.22), ("swish_1", S.segs[1][0] + wt(1, "fica", 1.8) - 0.1, 0.3)]
    for it in ITEMS:
        i, rank, cl, wins, losses = it[:5]; s0_ = S.segs[i][0]
        ttr = wt(i, it[6], 0.9) - 0.12; tfi = wt(i, it[7], ttr + 0.8) - 0.1; tsk = wt(i, it[8], tfi + 1.0) - 0.05
        ev += [("tambor_impacto", s0_, 0.25), ("swish_1", s0_ + 0.1, 0.25)]
        ev += [("pop_1", s0_ + ttr + k * 0.14, 0.18) for k in range(len(wins))]
        nf = len(wins) + len(losses); st = 0.09 if cl == "PAL" else 0.12
        ev += [("tique", s0_ + min(tfi, ttr + 0.4) + k * st, 0.12) for k in range(nf)]
        ev += [("pop_1", s0_ + tsk, 0.28)]
        if cl == "PAL": ev += [("riser", s0_ - _SE.pico("riser"), 0.14), ("torcida_comemora", s0_ + tsk, 0.12), ("ding", s0_ + tsk + 0.05, 0.2)]
        if cl == "FLA": ev += [("buzzer", s0_ + tsk + 0.05, 0.12)]
    s5_ = S.segs[5][0]
    ev += [("whoosh_grave", s5_ - _SE.pico("whoosh_grave"), 0.3), ("tambor_impacto", s5_, 0.25), ("tambor_impacto", s5_ + 0.2, 0.25),
           ("pop_1", s5_ + 0.35, 0.2), ("pop_1", s5_ + 0.45, 0.2), ("pop_1", s5_ + wt(5, "empate", 1.2) - 0.1, 0.22)]
    s8_ = S.segs[8][0]; t68 = wt(8, "sessenta", 2.6) - 0.15
    ev += [("pop_1", s8_ + 0.05, 0.22), ("pop_1", s8_ + min(t68, 0.4), 0.2), ("buzzer", s8_ + min(t68, 0.4) + 0.15, 0.12),
           ("tambor_impacto", s8_ + wt(8, "tetra", 0.3) + 0.1, 0.3), ("pop_1", s8_ + wt(8, "mesmo", 1.0) - 0.1, 0.22), ("ding", s8_ + t68, 0.15)]
    ev += [("whoosh_boom", s5_ - _SE.pico("whoosh_boom"), 0.25), ("whoosh_boom", s8_ - _SE.pico("whoosh_boom"), 0.25)]
    te = S.segs[9][0]
    ev += [("pop_1", te + 0.05, 0.22), ("pop_1", te + wt(9, "palmeiras", 1.4) - 0.1, 0.22), ("pop_1", te + wt(9, "flamengo", 1.9) - 0.1, 0.22),
           ("digitando", te + wt(9, "comenta", 1.2) - 0.1, 0.25)]
    main(S, extra=ev)
