"""SÁB 05/12 19:30 — véspera da final: 1ª final em jogo único da Copa do Brasil (CBF, Metrópoles, Terra), placar de taças, Carlos Miguel 3/3 nos pênaltis (A Crítica, Tribuna de Jundiaí)."""
import sys; sys.path.insert(0, "/home/claude/s19")
from extra import *
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji, fotofx
from fonts import F
import gfx as _G
_G.PALETTE["gre"] = ((20, 120, 200), (4, 20, 50))
_G.PALETTE["pal"] = ((20, 120, 70), (4, 40, 22))
_G.PALETTE["gold"] = ((120, 90, 20), (30, 20, 4))
YEL = (255, 222, 40); PG = (20, 130, 70); GB = (20, 140, 220)
CM = "/home/claude/fotos/cm/cm_head.jpg"; CMCRED = "Foto: NullReason / Wikimedia Commons, CC BY-SA 4.0"


def emo(img, name, x, y, t, t0, sz=170):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=12, fn="anton"): return text_el(s, F(fn, size), col, st)


def s0(img, t, T):  # nunca aconteceu em 38 edições
    tn = wt(0, "nunca", 0.9) - 0.1
    n = 20 + int(18 * ease(min(1, t / 0.9)))
    sc = 1.0 + 0.2 * max(0, 1 - t * 4)
    paste(img, big(f"{n}", 330, YEL, 16), cx + shake(t, 0.9, 20, 0.3), 520, 1, sc + (0.15 * max(0, 1 - (t - 0.9) * 5) if t > 0.9 else 0), -3)
    paste(img, big("EDIÇÕES", 120, WHITE), cx, 760, 1, sc, 2)
    if 0.9 <= t < 1.0: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - (t - 0.9) / 0.1)))))
    paste(img, chip("DOMINGO, NA FINAL…", 62, INK, YEL), cx, 300, 1, 1.0, -2)
    if t < wt(0, "copa", 2.6) - 0.2: paste(img, emoji.get("olhos", 300, t), cx, 1230, 1, 1.0)
    if t > 1.0:
        pop(img, stamp("NUNCA ACONTECEU", 86, RED), cx + shake(t, 1.0, 16), 960, t, 1.0, 0.2, -6)
    tc = wt(0, "copa", 2.6) - 0.2
    if t > tc:
        pop(img, chip("COPA DO BRASIL", 64, INK, YEL), cx, 1140, t, tc, 0.22, 2)
        emo(img, "trofeu", cx, 1310, t, tc, 220)


def s1(img, t, T):  # jogo único, sem volta
    tj = wt(1, "jogo", 1.0) - 0.15
    pop(img, chip("PELA 1ª VEZ", 64, WHITE, INK), cx, 330, t, 0.0, 0.22, -2)
    if t > tj:
        if t < tj + 0.1: img.alpha_composite(Image.new("RGBA", (W, H), (255, 230, 60, int(160 * (1 - (t - tj) / 0.1)))))
        pop(img, big("JOGO ÚNICO", 210, YEL), cx + shake(t, tj, 18), 560, t, tj, 0.22, -2)
    tv = wt(1, "volta", 2.4) - 0.2
    for k, (L, ok) in enumerate((("IDA", True), ("VOLTA", False))):
        tt = tj + 0.3 if k == 0 else tv
        if t > tt:
            p = panel(420, 300, (250, 250, 252, 255), 40, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
            d.text((210, 110), L, font=F("anton", 110), fill=INK, anchor="mm")
            p.alpha_composite(check(110, ok), (155, 180))
            pop(img, p, cx - 240 + 480 * k, 930, t, tt, 0.25, (-4, 4)[k])
            if not ok and t > tt + 0.15:
                d2 = ImageDraw.Draw(img); u = ease((t - tt - 0.15) / 0.2)
                d2.line((cx + 50, 800, cx + 50 + 380 * u, 800 + 260 * u), fill=RED, width=22)


def s2(img, t, T):  # Grêmio x Palmeiras em Brasília
    pop(img, scorebox("GRE", "PAL", "?", "?", 150), cx, 600, t, 0.0, 0.3)
    tb = wt(2, "brasilia", 1.2) - 0.15
    pop(img, chip("MANÉ GARRINCHA • BRASÍLIA", 56, WHITE, INK), cx, 880, t, tb, 0.22, -2)
    th = wt(2, "quatro", 1.8) - 0.15
    if t > th: pop(img, chip("DOMINGO • 16H", 84, INK, YEL), cx + shake(t, th, 12), 1040, t, th, 0.22, 3)
    paste(img, logo("GRE", 200), 150, 330 + 10 * math.sin(T * 3), 0.25 if t < 0.3 else 0)


def trophies(n, h, t, t0, step=0.12):
    w = int(h * 0.75); im = Image.new("RGBA", (w * n + 10, h + 10), (0, 0, 0, 0))
    for k in range(n):
        if t < t0 + k * step: break
        tr = trophy(h); im.alpha_composite(tr, (k * w + (w - tr.width) // 2, 5))
    return im


def s3(img, t, T):  # placar de taças 5 x 4
    pop(img, chip("PLACAR DE TAÇAS", 66, INK, YEL), cx, 320, t, 0.0, 0.22, -2)
    tg = wt(3, "gremio", 0.8) - 0.2; tp = wt(3, "palmeiras", 2.4) - 0.2
    for k, (c, n, y, tt, col) in enumerate((("GRE", 5, 620, tg, GB), ("PAL", 4, 1000, tp, PG))):
        if t > tt:
            p = panel(980, 320, (15, 18, 26, 235), 36, col + (255,))
            p.alpha_composite(logo(c, 220), (40, 50))
            p.alpha_composite(trophies(n, 120, t, tt + 0.2), (285, 100))
            d = ImageDraw.Draw(p); d.text((920, 160), str(n), font=F("anton", 200), fill=YEL, anchor="rm")
            slide(img, p, cx, y, t, tt, -900 if k == 0 else 900, 0.3)


def s4(img, t, T):  # se Grêmio ganha: 6 = Cruzeiro; se Palmeiras ganha: 5 = Grêmio
    tp = wt(4, "palmeiras", 3.0) - 0.25
    if t < tp:
        pop(img, chip("SE O GRÊMIO GANHAR", 62, WHITE, GB), cx, 330, t, 0.0, 0.22, -2)
        ts = wt(4, "seis", 1.0) - 0.15
        if t > ts:
            pop(img, logo("GRE", 230), cx - 340, 650, t, ts, 0.25)
            pop(img, big("6", 260, YEL), cx - 120, 650, t, ts, 0.25)
            ti = wt(4, "iguala", 1.5) - 0.15
            if t > ti:
                pop(img, big("=", 180, WHITE), cx + 60, 650, t, ti, 0.2)
                pop(img, logo("CRU", 230), cx + 300, 650, t, ti, 0.25)
                pop(img, chip("CRUZEIRO • MAIOR CAMPEÃO", 54, INK, YEL), cx, 1060, t, ti + 0.2, 0.22, 2)
    else:
        u = t - tp
        if u < 0.1: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(180 * (1 - u / 0.1)))))
        pop(img, chip("SE O PALMEIRAS GANHAR", 62, WHITE, PG), cx, 330, u, 0.0, 0.22, 2)
        pop(img, logo("PAL", 230), cx - 340, 650, u, 0.1, 0.25)
        pop(img, big("5", 260, YEL), cx - 120, 650, u, 0.1, 0.25)
        pop(img, big("=", 180, WHITE), cx + 60, 650, u, 0.4, 0.2)
        pop(img, logo("GRE", 230), cx + 300, 650, u, 0.4, 0.25)
        pop(img, chip("IGUALA O RIVAL DA FINAL", 54, INK, YEL), cx, 880, u, 0.6, 0.22, -2)
        emo(img, "olhos", cx, 1120, u, 0.7, 170)


def goal(w, t):
    w = int(w); h = int(w * 0.42); im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(0, w, 40): d.line((10 + k, 10, 10 + k, h), fill=(255, 255, 255, 90), width=3)
    for k in range(0, h, 40): d.line((10, 10 + k, w + 10, 10 + k), fill=(255, 255, 255, 90), width=3)
    d.line((10, h + 10, 10, 10), fill=WHITE, width=18); d.line((10, 10, w + 10, 10), fill=WHITE, width=18); d.line((w + 10, 10, w + 10, h + 10), fill=WHITE, width=18)
    return im


def s5(img, t, T):  # detalhe: se empatar, pênaltis
    pop(img, chip("O DETALHE", 66, INK, YEL), cx, 320, t, 0.0, 0.22, 3)
    te = wt(5, "empatar", 1.9) - 0.15
    if t < te: paste(img, emoji.get("pensando", 280, t), cx, 800, 1, 0.9 + 0.1 * back(min(1, t / 0.25)))
    if t > te: pop(img, scorebox("GRE", "PAL", 1, 1, 120), cx, 560, t, te, 0.25)
    tp = wt(5, "penaltis", 3.0) - 0.2
    if t > tp:
        paste(img, goal(820, t), cx, 960, 1, back(min(1, (t - tp) / 0.25)))
        u = ease((t - tp - 0.2) / 0.35) if t > tp + 0.2 else 0
        E.draw_ball  # noqa
        paste(img, emoji.get("bola", 120, t), cx + 200 * u, 1250 - 330 * u, 1, 1.0 - 0.3 * u)
        pop(img, stamp("PÊNALTIS", 150, RED), cx + shake(t, tp, 18), 1250, t, tp + 0.05, 0.2, -6)


def s6(img, t, T):  # Carlos Miguel 3 de 3
    dur = S.segs[6][1] - S.segs[6][0]
    ph = fotofx.pop3d(CM, t, dur, focus=(0.5, 0.4), h=1050, y=980, delay=0.0)
    img.paste(ph, (0, 0)); fotofx.credit(img, CMCRED, y=H - 230)
    pop(img, big("CARLOS MIGUEL", 120, WHITE), cx, 330, t, 0.1, 0.22, -2)
    tt = wt(6, "tres", 1.6) - 0.2
    pop(img, chip("DISPUTAS DE PÊNALTIS PELO PALMEIRAS", 44, INK, YEL), cx, 450, t, tt, 0.22, 2)
    tp = wt(6, "passou", 3.0) - 0.15
    for k, c in enumerate(("LDU", "FLU", "VAS")):
        tk = tp + 0.25 * k
        if t > tk:
            p = panel(280, 300, (250, 250, 252, 245), 34, (0, 0, 0, 0))
            p.alpha_composite(logo(c, 150), (65, 25)); p.alpha_composite(check(90, True), (95, 190))
            pop(img, p, cx - 310 + 310 * k, 1420 - 120, t, tk, 0.22, (-4, 0, 4)[k])
    if t > tp + 0.8: pop(img, stamp("3 DE 3", 150, PG), cx + shake(t, tp + 0.8, 16), 700, t, tp + 0.8, 0.2, -6)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 150), 14, 40))
    pop(img, big("QUEM LEVA", 150, WHITE), cx, 370, t, 0.0, 0.25, -2)
    pop(img, big("A TAÇA?", 200, YEL), cx, 560, t, 0.1, 0.25, 2)
    pop(img, scorebox("GRE", "PAL", "_", "_", 140), cx, 860, t, 0.35, 0.25)
    pop(img, chip("COMENTA SEU PLACAR", 66, INK, YEL), cx, 1100, t, 0.6, 0.25, -2)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1, s2, s3, s4, s5, s6, s_end]
PAL = ["night", "dark", "gre", "gold", "dark", "red", "pal", "night"]
S = Short("/home/claude/s19", NEWS, SC, "FINAL • COPA DO BRASIL", PAL, "Clash_Defiant", 2.0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    s = S.segs; tn = max(wt(0, "nunca", 0.9) - 0.1, 1.0)
    ev = [("whoosh_boom", 0.0, 0.3)] + [("tique", 0.08 * k, 0.25) for k in range(11)] + [("tambor_impacto", 0.9 - _SE.pico("tambor_impacto"), 0.6),
          ("buzzer", tn, 0.2), ("pop_1", wt(0, "copa", 2.6) - 0.2, 0.3)]
    ev += [("pop_1", s[1][0], 0.2), ("tambor_impacto", s[1][0] + wt(1, "jogo", 1.0) - 0.15, 0.35), ("ding", s[1][0] + wt(1, "jogo", 1.0) + 0.15, 0.15),
           ("buzzer", s[1][0] + wt(1, "volta", 2.4) - 0.05, 0.15)]
    ev += [("apito_curto", s[2][0] + 0.05, 0.2), ("pop_1", s[2][0] + wt(2, "brasilia", 1.2) - 0.15, 0.25), ("tambor_impacto", s[2][0] + wt(2, "quatro", 1.8) - 0.15, 0.25)]
    ev += [("pop_1", s[3][0], 0.2), ("swish_1", s[3][0] + wt(3, "gremio", 0.8) - 0.2, 0.25), ("swish_1", s[3][0] + wt(3, "palmeiras", 2.4) - 0.2, 0.25),
           ("ding", s[3][0] + wt(3, "gremio", 0.8) + 0.5, 0.12), ("ding", s[3][0] + wt(3, "palmeiras", 2.4) + 0.4, 0.12)]
    ev += [("pop_1", s[4][0] + wt(4, "seis", 1.0) - 0.15, 0.3), ("tambor_impacto", s[4][0] + wt(4, "iguala", 1.5) - 0.15, 0.3),
           ("whoosh_boom", s[4][0] + wt(4, "palmeiras", 3.0) - 0.25 - _SE.pico("whoosh_boom"), 0.25), ("pop_1", s[4][0] + wt(4, "palmeiras", 3.0) + 0.15, 0.3)]
    tp = s[5][0] + wt(5, "penaltis", 3.0) - 0.2
    ev += [("riser", tp - 0.9, 0.12), ("pop_1", s[5][0] + wt(5, "empatar", 1.9) - 0.15, 0.25), ("chute_bola_1", tp + 0.15, 0.35), ("tambor_impacto", tp + 0.05, 0.35), ("torcida_grito_homens", tp + 0.2, 0.1)]
    tq = s[6][0] + wt(6, "passou", 3.0) - 0.15
    ev += [("camera_click", s[6][0], 0.3), ("pop_1", s[6][0] + wt(6, "tres", 1.6) - 0.2, 0.25)] + [("ding", tq + 0.25 * k, 0.15) for k in range(3)] + [("tambor_impacto", tq + 0.8, 0.35), ("torcida_comemora", tq + 0.85, 0.12)]
    ev += [("whoosh_boom", s[7][0] - _SE.pico("whoosh_boom"), 0.3), ("pop_1", s[7][0] + 0.35, 0.25), ("ding", s[7][0] + 0.6, 0.15)]
    main(S, extra=ev)
