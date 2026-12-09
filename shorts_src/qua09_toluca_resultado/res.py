"""QUA 09/12 19:30 — resultado: Palmeiras 2x1 Toluca (Copa Intercontinental, Doha). Flaco 13', Castro 18', Sosa 35'/2ºT.
Fontes: Gazeta Esportiva, Placar, O Povo, Bahia Notícias. Próximo: Mamelodi Sundowns, sáb 12/12 14h; final contra o PSG."""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/r09")
from extra import *
sys.modules.pop("scripts", None)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["pal"] = ((20, 130, 70), (4, 36, 18))
_G.PALETTE["blk"] = ((26, 26, 30), (6, 6, 8))
_G.PALETTE["psg"] = ((20, 40, 110), (4, 8, 30))
YEL = (255, 222, 40); PG = (90, 230, 130)


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def emo(img, name, x, y, t, t0, sz=170):
    if t >= t0: paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def big(s, size, col=WHITE, st=12): return text_el(s, F("anton", size), col, st)


def steps(img, t, lit, y=1180):
    """caminho: TOLUCA ✓ → SUNDOWNS → PSG (FINAL)"""
    labs = [("TOLUCA", "TOL"), ("SUNDOWNS", None), ("FINAL", "PSG")]
    for k, (lab, lg) in enumerate(labs):
        x = cx + (k - 1) * 330; on = k < lit
        p = panel(290, 230, ((30, 150, 80, 245) if on else (18, 18, 24, 235)), 30); d = ImageDraw.Draw(p)
        if lg: el = logo(lg, 110); p.alpha_composite(el, (int(145 - el.width / 2), 22))
        else: d.text((145, 78), "SÁB 12/12", font=F("anton", 46), fill=YEL, anchor="mm")
        d.text((145, 185), lab, font=F("anton", 46 if len(lab) < 8 else 40), fill=WHITE, anchor="mm")
        pop(img, p, x, y, t, 0.08 * k, 0.22)
        if on: pop(img, check(70, True), x + 120, y - 100, t, 0.3, 0.2)


def s0(img, t, T):  # gancho: 2 jogos do título
    img.alpha_composite(rays(W, H, cx, 850, T, (120, 255, 160), 16, 60))
    paste(img, big("2", 620, YEL, 18), cx - 190 + shake(t, 0.0, 22, 0.35), 820, 1, 0.8 + 0.2 * back(min(1, t / 0.25)))
    pop(img, big("JOGOS", 170, WHITE, 14), cx + 220, 720, t, 0.05, 0.2, 3)
    pop(img, chip("DO TÍTULO MUNDIAL", 64, INK, YEL), cx + 200, 900, t, 0.15, 0.2, -3)
    pop(img, logo("PAL", 240), cx, 1240, t, 0.3, 0.25, 0)
    tm = wt(0, "mundial", 1.4) - 0.1
    if tm <= t < tm + 0.15: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - (t - tm) / 0.15)))))
    emo(img, "trofeu", 880, 1240, t, tm, 150)


def s1(img, t, T):  # placar + Flaco + Castro
    pop(img, chip("INTERCONTINENTAL • DOHA", 52, INK, WHITE), cx, 380, t, 0.0, 0.2, -2)
    paste(img, scorebox("PAL", "TOL", 2, 1, 160), cx + shake(t, 0.05, 20, 0.3), 640, 1, 1.0 + 0.2 * max(0, 1 - t * 5))
    tf = wt(1, "flaco", 1.6) - 0.1
    pop(img, chip("13'  FLACO LÓPEZ", 66, WHITE, (20, 130, 70)), cx, 900, t, tf, 0.22, -3)
    tc = wt(1, "castro", 2.8) - 0.1
    pop(img, chip("18'  NICOLÁS CASTRO", 60, WHITE, RED), cx, 1040, t, tc, 0.22, 3)


def s2(img, t, T):  # Sosa decide
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 50))
    te = wt(2, "errou", 0.6) - 0.1
    pop(img, stamp("ERRO NA SAÍDA", 90, RED), cx, 420, t, te, 0.22, -5)
    ts = wt(2, "sosa", 1.6) - 0.1
    if t > ts:
        u = t - ts
        paste(img, big("SOSA", 300, YEL, 16), cx + shake(u, 0, 28, 0.4), 760, 1, 1.0 + 0.3 * max(0, 1 - u * 5))
        if u < 0.15: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - u / 0.15)))))
        img.alpha_composite(confetti(W, H, u, seed=7))
    tm = wt(2, "trinta", 2.6) - 0.1
    pop(img, chip("35' DO 2º TEMPO", 76, INK, WHITE), cx, 1010, t, tm, 0.22, 3)
    emo(img, "fogo", 870, 560, t, ts + 0.2, 150)


def s3(img, t, T):  # caminho
    pop(img, big("O CAMINHO", 130, WHITE, 12), cx, 420, t, 0.0, 0.2, -2)
    steps(img, t, 1, 760)
    tp = wt(3, "psg", 2.0) - 0.1
    if t > tp:
        pop(img, logo("PSG", 300), cx, 1130, t, tp, 0.25)
        pop(img, stamp("FINAL", 90, RED), cx + 260, 1010, t, tp + 0.1, 0.22, 8)


def s4(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (120, 255, 160), 14, 45))
    pop(img, big("CAMPEÃO", 170, WHITE, 12), cx, 470, t, 0.0, 0.2, -2)
    pop(img, big("DO MUNDO?", 170, YEL, 12), cx, 640, t, 0.08, 0.2, 2)
    pop(img, logo("PAL", 220), cx, 880, t, 0.2, 0.25)
    tc = wt(4, "comenta", 1.4) - 0.1
    pop(img, chip("SIM", 96, WHITE, (30, 150, 80)), cx - 200, 1120, t, tc, 0.22, -4)
    pop(img, chip("NÃO", 96, WHITE, RED), cx + 200, 1120, t, tc + 0.12, 0.22, 4)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


S = Short("/home/claude/r09", NEWS, [s0, s1, s2, s3, s4], "INTERCONTINENTAL • PALMEIRAS 2x1", ["pal", "blk", "pal", "psg", "pal"], "Volatile_Reaction", 6)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = S.segs
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.0, 0.35), ("pop_1", 0.15, 0.22), ("pop_1", 0.3, 0.22),
          ("ding", wt(0, "mundial", 1.4) - 0.1, 0.2),
          ("apito_curto", sg[1][0], 0.25), ("tambor_impacto", sg[1][0] + 0.05, 0.28),
          ("chute_bola_1", sg[1][0] + wt(1, "flaco", 1.6) - 0.1, 0.3), ("torcida_reacao_gol", sg[1][0] + wt(1, "flaco", 1.6), 0.1),
          ("buzzer", sg[1][0] + wt(1, "castro", 2.8) - 0.1, 0.14),
          ("glitch_1", sg[2][0] + wt(2, "errou", 0.6) - 0.1, 0.25), ("riser", sg[2][0] + wt(2, "sosa", 1.6) - 0.1 - _SE.pico("riser"), 0.12),
          ("chute_bola_2", sg[2][0] + wt(2, "sosa", 1.6) - 0.1, 0.45), ("torcida_grita_gol", sg[2][0] + wt(2, "sosa", 1.6), 0.26),
          ("pop_1", sg[2][0] + wt(2, "trinta", 2.6) - 0.1, 0.32),
          ("pop_1", sg[3][0], 0.22), ("pop_1", sg[3][0] + 0.08, 0.18), ("pop_1", sg[3][0] + 0.16, 0.18),
          ("tambor_impacto", sg[3][0] + wt(3, "psg", 2.0) - 0.1, 0.32),
          ("whoosh_boom", sg[4][0] - _SE.pico("whoosh_boom"), 0.32), ("pop_1", sg[4][0] + 0.05, 0.22), ("ding", sg[4][0] + wt(4, "comenta", 1.4) - 0.1, 0.2), ("pop_1", sg[4][0] + wt(4, "comenta", 1.4) + 0.02, 0.2)]
    main(S, extra=ev)
