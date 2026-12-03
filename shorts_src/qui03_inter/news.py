"""QUI 03/12 19:30 — notícia/polêmica: Inter rebaixado com gol do Cruzeiro aos 47 do 2º tempo (3x2, Mineirão, 02/12/2026)."""
import sys; sys.path.insert(0, "/home/claude/q2")
from extra import *
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["inter"] = ((200, 20, 30), (50, 4, 8))
_G.PALETTE["cru"] = ((30, 70, 200), (8, 16, 70))
_G.PALETTE["gray"] = ((60, 60, 66), (14, 14, 16))
YEL = (255, 222, 40)


def emo(img, name, x, y, t, t0, sz=170):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def clock(s, col=RED, size=300):
    f = F("anton", size); w = int(f.getlength(s) + 120); h = int(size * 1.25)
    p = panel(w, h, (10, 10, 14, 245), 40, col + (255,)); d = ImageDraw.Draw(p)
    d.text((w / 2, h / 2), s, font=f, fill=WHITE, anchor="mm"); return p


def s0(img, t, T):  # precisava de 1 gol... tomou aos 47
    tt = wt(0, "tomou", 1.4) - 0.1
    if t < tt:
        sc = 1.0 + 0.2 * max(0, 1 - t * 5)
        paste(img, logo("INT", 440), cx + shake(t, 0.0, 16, 0.3), 930, 1, sc)
        paste(img, txt("PRECISAVA DE", 96, WHITE, 10), cx, 320, 1, sc, -2)
        paste(img, text_el("1 GOL", F("anton", 230), YEL, 12), cx, 540, 1, sc, 2)
        emo(img, "reza", 870, 1220, t, 0.4, 160)
    else:
        u = t - tt
        if u < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * (1 - u / 0.12)))))
        pop(img, text_el("TOMOU", F("anton", 230), RED, 12), cx + shake(u, 0.0, 24, 0.4), 420, u, 0.0, 0.2, -3)
        t47 = wt(0, "quarenta", 2.2) - tt - 0.1
        n = 45 + min(2, int(max(0, u - t47) / 0.18))
        if u > t47 - 0.25: pop(img, clock(f"{n}'"), cx + shake(u, t47 + 0.36, 20, 0.4), 800, u, t47 - 0.25, 0.25, 2)
        pop(img, chip("2º TEMPO • ACRÉSCIMOS", 54, WHITE, INK), cx, 1060, u, t47, 0.25, -2)
        pop(img, logo("CRU", 160), cx - 330, 600, u, 0.1, 0.25, -8)


def s1(img, t, T):  # 2x2, só a vitória salvava
    pop(img, chip("MINEIRÃO", 56, INK, YEL), cx, 330, t, 0.0, 0.25, -2)
    pop(img, scorebox("CRU", "INT", 2, 2, 150), cx, 560, t, 0.05, 0.3)
    tv = wt(1, "vitoria", 1.3) - 0.1
    if t > tv:
        pop(img, stamp("SÓ A VITÓRIA", 96, RED), cx, 830, t, tv, 0.25, -5)
        pop(img, txt("SALVAVA", 110, WHITE, 10), cx, 960, t, tv + 0.2, 0.25, 3)
    ttd = wt(1, "tudo", 2.8) - 0.1
    if t > ttd:
        pop(img, chip("TUDO OU NADA", 76, INK, YEL), cx + shake(t, ttd, 12), 1170, t, ttd, 0.22, -3)
        emo(img, "sirene", 870, 1170, t, ttd + 0.1, 140)


def s2(img, t, T):  # contra-ataque do Wesley
    cam, d = pitch3d(img, T, ang0=185, spd=3, dist=58, hgt=46, tgt=(26, 0, 0), dim=20)
    u = ease((t - 0.4) / 1.6) if t > 0.4 else 0
    path = [(-2, 6, 0.05), (14, 3, 0.05), (30, -2, 0.05), (44, -1, 0.05), (52.5, 0.5, 0.05)]
    seg = [path[0]]
    for k in range(1, len(path)):
        a, b = path[k - 1], path[k]; v = clamp(u * (len(path) - 1) - (k - 1))
        if v <= 0: break
        seg.append(tuple(np.array(a) * (1 - v) + np.array(b) * v))
    if len(seg) > 1: E.polyline(d, cam, seg, YEL + (255,), 0.5, 6, 22)
    E.draw_ball(img, ImageDraw.Draw(img, "RGBA"), cam, seg[-1])
    pop(img, chip("CONTRA-ATAQUE", 72, WHITE, RED), cx, 330, t, 0.0, 0.2, -3)
    tw = wt(2, "wesley", 0.8) - 0.1
    pop(img, chip("WESLEY • 47'", 64, INK, YEL), cx, 470, t, tw, 0.25, 2)
    tv = wt(2, "vira", 2.0) - 0.1
    if t > tv:
        if t < tv + 0.1: img.alpha_composite(Image.new("RGBA", (W, H), (60, 110, 255, int(170 * (1 - (t - tv) / 0.1)))))
        pop(img, scorebox("CRU", "INT", 3, 2, 140), cx + shake(t, tv, 16), 1160, t, tv, 0.25, -2)


def s3(img, t, T):  # 10 anos depois: Série B de novo
    pop(img, chip("2016", 110, WHITE, INK), cx - 230, 420, t, 0.0, 0.25, -5)
    pop(img, txt("→", 120, WHITE, 8), cx, 420, t, 0.15, 0.2)
    t26 = wt(3, "inter", 1.5) - 0.2
    pop(img, chip("2026", 110, INK, YEL), cx + 230, 420, t, t26, 0.25, 5)
    g = logo("INT", 380).convert("LA").convert("RGBA")
    ts = wt(3, "serie", 2.6) - 0.1
    y = 980 + (150 * ease((t - ts) / 0.8) ** 2 if t > ts else 0)
    paste(img, g if t > ts else logo("INT", 380), cx + shake(t, ts, 22, 0.4), y, 1, 1.0, -14 * ease((t - ts) / 0.8) if t > ts else 0)
    if t > ts:
        pop(img, stamp("SÉRIE B", 150, RED), cx, 610, t, ts, 0.22, -6)
        pop(img, chip("2ª QUEDA DA HISTÓRIA", 56, WHITE, INK), cx, 750, t, ts + 0.3, 0.25, 3)
        emo(img, "chorando", 170, 1250, t, ts + 0.4, 150)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 160, 160), 14, 40))
    pop(img, txt("QUEM É O", 110, WHITE, 12), cx, 380, t, 0.0, 0.25, -2)
    pop(img, text_el("CULPADO?", F("anton", 200), YEL, 12), cx, 550, t, 0.1, 0.25, 2)
    td = wt(4, "diretoria", 1.4) - 0.2
    te = wt(4, "elenco", 2.2) - 0.2
    for k, (L, s, tt) in enumerate((("D", "DIRETORIA", td), ("E", "ELENCO", te))):
        x = cx - 250 + 500 * k
        if t > tt:
            p = panel(440, 380, (250, 250, 252, 255), 40, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
            d.rounded_rectangle((150, 30, 290, 170), 30, fill=RED if k == 0 else (30, 30, 36))
            d.text((220, 100), L, font=F("anton", 110), fill=WHITE, anchor="mm")
            d.text((220, 270), s, font=F("anton", 76), fill=INK, anchor="mm")
            pop(img, p, x, 900, t, tt, 0.25, (-4, 4)[k])
    pop(img, logo("INT", 130), cx, 1180, t, 0.4, 0.25)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1, s2, s3, s_end]
PAL = ["inter", "dark", "night", "gray", "inter"]
S = Short("/home/claude/q2", NEWS, SC, "BRASILEIRÃO • ÚLTIMA RODADA", PAL, "Hitman", 50.95)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    tt = wt(0, "tomou", 1.4) - 0.1; t47 = wt(0, "quarenta", 2.2) - 0.1
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.0, 0.25), ("riser", tt - 0.9, 0.12), ("buzzer", tt, 0.2),
          ("tique", t47 - 0.25, 0.5), ("tique", t47 - 0.07, 0.5), ("tique", t47 + 0.11, 0.5), ("tambor_impacto", t47 + 0.36, 0.35), ("torcida_grita_gol", t47 + 0.4, 0.08)]
    s1_ = S.segs[1][0]
    ev += [("apito_curto", s1_ + 0.05, 0.2), ("pop_1", s1_, 0.25), ("ding", s1_ + wt(1, "vitoria", 1.3) - 0.1, 0.18), ("pop_1", s1_ + wt(1, "tudo", 2.8) - 0.1, 0.3)]
    s2_ = S.segs[2][0]
    ev += [("chute_bola_1", s2_ + 0.4, 0.3), ("whoosh_3", s2_ + 0.6, 0.25), ("pop_1", s2_ + wt(2, "wesley", 0.8) - 0.1, 0.25),
           ("chute_bola_2", s2_ + wt(2, "vira", 2.0) - 0.25, 0.3), ("torcida_reacao_gol", s2_ + wt(2, "vira", 2.0) - 0.1, 0.18), ("tambor_impacto", s2_ + wt(2, "vira", 2.0) - 0.1, 0.3)]
    s3_ = S.segs[3][0]
    ev += [("pop_1", s3_, 0.25), ("pop_1", s3_ + wt(3, "inter", 1.5) - 0.2, 0.25), ("whoosh_grave", s3_ + wt(3, "serie", 2.6) - 0.1 - _SE.pico("whoosh_grave"), 0.3),
           ("buzzer", s3_ + wt(3, "serie", 2.6) - 0.1, 0.18), ("torcida_aww", s3_ + wt(3, "serie", 2.6), 0.1)]
    s4_ = S.segs[4][0]
    ev += [("pop_1", s4_ + wt(4, "diretoria", 1.4) - 0.2, 0.3), ("pop_1", s4_ + wt(4, "elenco", 2.2) - 0.2, 0.3), ("pop_1", s4_ + 0.4, 0.2)]
    main(S, extra=ev)
