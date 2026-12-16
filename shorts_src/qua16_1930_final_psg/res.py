"""QUA 16/12 19:30 — resultado da final da Copa Intercontinental 2026: PSG 2x0 Mamelodi Sundowns (Ahmad bin Ali, Doha, 16/12).
Fontes: Placar (gols Ferran Torres 44' e Ndjantou 87', 67% de posse, 21 x 2 finalizações, bicampeonato), Goal (2x0, Torres 44', Ndjantou 87'),
ESPN (PSG 2-0), Jovem Pan e A Tarde (bicampeão). Semi: Palmeiras 0x0 Mamelodi, 4x5 nos pênaltis (12/12, theScore/Al Jazeera)."""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/qua16b")
from extra import *
sys.modules.pop("scripts", None)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["blk"] = ((26, 26, 30), (6, 6, 8))
_G.PALETTE["psg"] = ((20, 40, 110), (4, 8, 30))
_G.PALETTE["mam"] = ((150, 120, 10), (24, 18, 4))
_G.PALETTE["pal"] = ((20, 120, 66), (4, 36, 18))
_G._grad.cache_clear()
YEL = (255, 222, 40); PG = (22, 140, 74); PSGB = (30, 70, 200); MAMY = (240, 196, 20); GLD = (255, 205, 60)


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=14): return text_el(s, F("anton", size), col, st)
def sticker(s, size=74): return chip(s, size, INK, YEL, "blk", 0.5, 0.25)


def emo(img, name, x, y, t, t0, sz=150):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def statbar(label, a, b, ca, cb, u, w=920, suf=""):
    h = 200; p = panel(w, h, (14, 16, 24, 235), 26); d = ImageDraw.Draw(p)
    d.text((w / 2, 40), label, font=font("blk", 40), fill=(220, 220, 228), anchor="mm")
    tot = a + b; fa = a / tot * u; fb = b / tot * u
    x0, x1, y0, y1 = 40, w - 40, 110, 170
    d.rounded_rectangle((x0, y0, x1, y1), 14, fill=(50, 52, 62))
    mid = x0 + (x1 - x0) * a / tot
    if fa > 0: d.rounded_rectangle((mid - (mid - x0) * u, y0, mid, y1), 14, fill=ca)
    if fb > 0: d.rounded_rectangle((mid, y0, mid + (x1 - mid) * u, y1), 14, fill=cb)
    d.text((x0 + 10, 70), f"{int(round(a * u))}{suf}", font=F("anton", 56), fill=WHITE, anchor="lm")
    d.text((x1 - 10, 70), f"{int(round(b * u))}{suf}", font=F("anton", 56), fill=WHITE, anchor="rm")
    return p


def s0(img, t, T):  # gancho: "2" gigante do Mamelodi
    tr = 0.38
    img.alpha_composite(rays(W, H, cx, 820, T, (255, 90, 90), 14, 40))
    pop(img, logo("MAM", 230), cx + 300, 520, t, 0.0, 0.18, 6)
    paste(img, big("2", 620, (255, 70, 70), 18), cx - 120 + shake(t, tr, 34, 0.45), 860, 1, 1.0 + 0.35 * max(0, 1 - t * 5))
    pop(img, chip("FINALIZAÇÕES NA FINAL", 62, INK, WHITE), cx, 1180, t, 0.05, 0.18, -3)
    flash(img, t, tr, (255, 40, 40), 170)
    tc = wt(0, "carrasco", 1.6) - 0.1
    if t > tc:
        pop(img, sticker("O CARRASCO DO PALMEIRAS", 64), cx + shake(t, tc, 14, 0.3), 1320, t, tc, 0.22, -4)
        emo(img, "olhos", 190, 520, t, tc + 0.15, 140)


def s1(img, t, T):  # placar + bi
    img.alpha_composite(rays(W, H, cx, 760, T, (140, 180, 255), 16, 45))
    sb = scorebox("PSG", "MAM", 2, 0, 160)
    paste(img, sb, cx + shake(t, 0.0, 26, 0.35), 720, 1, 1.0 + 0.25 * max(0, 1 - t * 5))
    tb = wt(1, "bicampeao", 1.6) - 0.1
    if t > tb:
        pop(img, stamp("BICAMPEÃO", 120, GLD), cx, 1010, t, tb, 0.22, -6)
        pop(img, trophy(200, GLD), cx, 1250, t, tb + 0.1, 0.22, -4)
        img.alpha_composite(confetti(W, H, t - tb))
    pop(img, chip("DOHA • 16/12/2026", 50, WHITE, INK), cx, 470, t, 0.1, 0.2, 2)


def goalcard(minute, name, w=900):
    p = panel(w, 190, (250, 250, 252, 255), 30, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((20, 20, 230, 170), 24, fill=PSGB)
    d.text((125, 95), minute, font=F("anton", 92), fill=WHITE, anchor="mm")
    d.text((270, 95), name, font=F("anton", 84), fill=INK, anchor="lm")
    lg = logo("PSG", 130); p.alpha_composite(lg, (int(w - 90 - lg.width / 2), int(95 - lg.height / 2)))
    return p


def s2(img, t, T):  # gols
    pop(img, big("OS GOLS", 170, YEL, 12), cx, 470, t, 0.0, 0.22, -3)
    t1 = max(0.15, wt(2, "ferran", 0.2) - 0.1)
    if t > t1: slide(img, goalcard("44'", "FERRAN TORRES"), cx, 760, t, t1, -900)
    t2 = wt(2, "ndjantou", 2.0) - 0.1
    if t > t2: slide(img, goalcard("87'", "NDJANTOU"), cx, 1000, t, t2, 900)
    if t > t2: pop(img, chip("NO FINAL DO 2º TEMPO", 50, INK, YEL), cx + 140, 1170, t, t2 + 0.2, 0.2, -3)
    emo(img, "bola", 150, 1170, t, t1 + 0.2, 120)


def s3(img, t, T):  # números
    pop(img, logo("PSG", 170), 200, 470, t, 0.0, 0.2, -5)
    pop(img, txt("x", 90, WHITE, 10), cx, 470, t, 0.05, 0.2)
    pop(img, logo("MAM", 170), W - 200, 470, t, 0.1, 0.2, 5)
    u1 = min(1, max(0, (t - 0.15) / 0.9))
    paste(img, statbar("FINALIZAÇÕES", 21, 2, PSGB, MAMY, ease(u1)), cx + shake(t, 1.05, 10, 0.25), 760, 1, 1.0)
    tp = wt(3, "sessenta", 1.8) - 0.15
    if t > tp:
        u2 = min(1, (t - tp) / 0.8)
        paste(img, statbar("POSSE DE BOLA", 67, 33, PSGB, MAMY, ease(u2), suf="%"), cx, 1010, 1, 1.0)
    if t > 1.1: pop(img, sticker("21 x 2", 90), cx - 230, 1240, t, 1.1, 0.22, -6)
    emo(img, "caveira", 880, 1240, t, tp + 0.4, 130)


def s4(img, t, T):  # e foi esse Mamelodi que tirou o Verdão
    pop(img, chip("SEMIFINAL • 12/12", 56, WHITE, INK), cx, 450, t, 0.0, 0.2, -2)
    sb = scorebox("PAL", "MAM", 0, 0, 150)
    paste(img, sb, cx, 720, 1, 1.0 + 0.2 * max(0, 1 - t * 5))
    tp = wt(4, "penaltis", 1.6) - 0.1
    if t > tp:
        pop(img, sticker("4 x 5 NOS PÊNALTIS", 76), cx + shake(t, tp, 16, 0.3), 960, t, tp, 0.22, -4)
        emo(img, "chorando", cx, 1180, t, tp + 0.15, 170)
    tv = wt(4, "verdao", 1.2) - 0.1
    if t > tv: pop(img, stamp("ELIMINADO", 100, RED), cx + 260, 560, t, tv, 0.2, 8)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 45))
    pop(img, logo("PAL", 250), cx - 290, 600, t, 0.0, 0.25, -5)
    pop(img, txt("x", 100, WHITE, 10), cx, 600, t, 0.1, 0.2)
    pop(img, logo("PSG", 250), cx + 290, 600, t, 0.15, 0.25, 5)
    pop(img, big("JOGO DURO?", 170, YEL, 12), cx, 860, t, wt(5, "duro", 1.0) - 0.15, 0.22, -2)
    tc = wt(5, "comenta", 1.8) - 0.1
    if t > tc:
        p = panel(720, 120, (250, 250, 252, 255), 60, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((40, 60), "Comenta", font=font("bd", 52), fill=(90, 90, 100), anchor="lm")
        d.rounded_rectangle((300, 18, 480, 102), 42, fill=GREEN); d.text((390, 60), "SIM", font=F("anton", 56), fill=WHITE, anchor="mm")
        d.rounded_rectangle((500, 18, 690, 102), 42, fill=RED); d.text((595, 60), "NÃO", font=F("anton", 56), fill=WHITE, anchor="mm")
        pop(img, p, cx, 1100, t, tc, 0.25)


SC = [s0, s1, s2, s3, s4, s_end]
PAL = ["blk", "psg", "psg", "night", "pal", "pal"]
S = Short("/home/claude/qua16b", NEWS, SC, "FINAL DO INTERCONTINENTAL", PAL, "Big_Rock", 6)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = [a for a, _ in S.segs]
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.38, 0.4), ("buzzer", 0.42, 0.18), ("pop_1", 0.05, 0.2),
          ("pop_1", wt(0, "carrasco", 1.6) - 0.1, 0.25),
          ("apito_juiz", sg[1] + 0.02, 0.2), ("tambor_impacto", sg[1], 0.3), ("ding", sg[1] + wt(1, "bicampeao", 1.6) - 0.1, 0.2),
          ("torcida_comemora", sg[1] + wt(1, "bicampeao", 1.6), 0.12), ("pop_1", sg[1] + 0.1, 0.2),
          ("pop_1", sg[2], 0.22), ("swish_1", sg[2] + max(0.15, wt(2, "ferran", 0.2) - 0.1), 0.3), ("chute_bola_1", sg[2] + max(0.15, wt(2, "ferran", 0.2)), 0.3),
          ("swish_1", sg[2] + wt(2, "ndjantou", 2.0) - 0.1, 0.3), ("chute_bola_2", sg[2] + wt(2, "ndjantou", 2.0), 0.3), ("pop_1", sg[2] + wt(2, "ndjantou", 2.0) + 0.2, 0.2),
          ("pop_1", sg[3], 0.2), ("pop_1", sg[3] + 0.1, 0.2), ("riser", sg[3] + 1.05 - _SE.pico("riser"), 0.12), ("tambor_impacto", sg[3] + 1.1, 0.3),
          ("swish_1", sg[3] + wt(3, "sessenta", 1.8) - 0.15, 0.25),
          ("whoosh_grave", sg[4] - _SE.pico("whoosh_grave"), 0.3), ("pop_1", sg[4], 0.2), ("buzzer", sg[4] + wt(4, "penaltis", 1.6) - 0.1, 0.15),
          ("torcida_aww", sg[4] + wt(4, "penaltis", 1.6), 0.1), ("tambor_impacto", sg[4] + wt(4, "verdao", 1.2) - 0.1, 0.25),
          ("pop_1", sg[5], 0.22), ("pop_1", sg[5] + 0.15, 0.22), ("pop_1", sg[5] + wt(5, "duro", 1.0) - 0.15, 0.25), ("digitando", sg[5] + wt(5, "comenta", 1.8) - 0.1, 0.25)]
    ev += [("swish_1", sg[1] + 1.3, 0.25), ("whoosh_boom", 0.4 - _SE.pico("whoosh_boom"), 0.2)] + [("whoosh_boom", sg[k] - _SE.pico("whoosh_boom"), 0.28) for k in (3, 4, 5)]
    main(S, extra=ev)
