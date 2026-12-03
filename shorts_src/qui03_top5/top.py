"""QUI 03/12 12:30 — quadro de quinta: TOP 5 "do título à Série B mais rápido" (gancho: queda do Botafogo em 02/12/2026).
Estilo seção 18: barra de progresso com 5 pílulas, nº gigante + escudo + linha do tempo título→queda, adesivo amarelo inclinado."""
import sys; sys.path.insert(0, "/home/claude/q1")
from extra import *
from scripts import TOP
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["bot"] = ((40, 40, 44), (6, 6, 8))
_G.PALETTE["gre"] = ((20, 110, 200), (6, 20, 60))
_G.PALETTE["cor"] = ((60, 60, 66), (12, 12, 14))
_G.PALETTE["cru"] = ((30, 70, 200), (8, 16, 70))
_G.PALETTE["pal"] = ((20, 120, 60), (4, 34, 16))
_G.PALETTE["fall"] = ((120, 14, 20), (16, 4, 6))
YEL = (255, 222, 40)

# (seg, rank, sigla, título, ano título, ano queda, adesivo, paleta)
ITEMS = [(2, 5, "GRE", "LIBERTADORES", 2017, 2021, "4 ANOS", "gre"),
         (3, 4, "COR", "BRASILEIRÃO", 2005, 2007, "2 ANOS", "cor"),
         (4, 3, "BOT", "BRASILEIRÃO + LIBERTA", 2024, 2026, "CAIU ONTEM", "bot"),
         (5, 2, "CRU", "COPA DO BRASIL", 2018, 2019, "1 ANO", "cru"),
         (7, 1, "PAL", "COPA DO BRASIL", 2012, 2012, "MESMO ANO", "pal")]
ORDER = ["GRE", "COR", "BOT", "CRU", "PAL"]


def emo(img, name, x, y, t, t0, sz=170):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def sticker(s, size=78):
    return chip(s, size, INK, YEL, "blk", 0.5, 0.25)


def progress(img, cur, t, reveal_last=False, hide_cur=False):
    """5 pílulas: 5º..1º. cur = índice atual (0..4) ou -1. As já vistas ficam com o escudo."""
    pw, gap = 176, 14; x0 = W / 2 - (5 * pw + 4 * gap) / 2 + pw / 2
    for k in range(5):
        x = x0 + k * (pw + gap); y = 300
        on = k == cur; done = k < cur
        col = YEL if on else ((48, 52, 64) if not done else (235, 235, 240))
        p = panel(pw, 96, col + (255,), 48, (255, 255, 255, 90)); d = ImageDraw.Draw(p)
        lab = f"{5 - k}º"
        d.text((44, 48), lab, font=F("anton", 52), fill=INK if (on or done) else WHITE, anchor="mm")
        if done or (on and not hide_cur) or (k == 4 and reveal_last):
            lg = logo(ORDER[k], 70); p.alpha_composite(lg, (int(pw - 44 - lg.width / 2), int(48 - lg.height / 2)))
        else:
            d.text((pw - 50, 48), "?", font=F("anton", 56), fill=(200, 200, 210), anchor="mm")
        paste(img, p, x, y + (shake(t, 0.0, 10, 0.3) if on else 0), 1, 1.08 if on else 1.0)


def trophy_el(h): return trophy(h)


def timeline(t, a, b, title, t_line, t_b, w=940):
    """painel: troféu + ano do título  ───►  SÉRIE B + ano da queda"""
    h = 330; p = panel(w, h, (12, 12, 18, 235), 34); d = ImageDraw.Draw(p)
    tr = trophy(150); p.alpha_composite(tr, (40, 40))
    d.text((115, 250), str(a), font=F("anton", 70), fill=YEL, anchor="mm")
    f = F("anton", 44)
    while f.getlength(title) > 420: f = F("anton", f.size - 2)
    d.text((215, 70), title, font=f, fill=WHITE, anchor="lm")
    d.text((215, 120), "CAMPEÃO", font=F("anton", 38), fill=(170, 175, 190), anchor="lm")
    u = ease((t - t_line) / 0.6) if t > t_line else 0
    xa, xb = 230, w - 240; y = 200
    if u > 0:
        xe = xa + (xb - xa) * u
        d.line((xa, y, xe, y), fill=RED, width=14)
        d.polygon([(xe + 30, y), (xe - 6, y - 26), (xe - 6, y + 26)], fill=RED)
    if t > t_b:
        k = back(min(1, (t - t_b) / 0.25))
        bx = w - 125
        d.rounded_rectangle((bx - 95, 40, bx + 95, 210), 24, fill=RED, outline=WHITE, width=6)
        d.text((bx, 95), "SÉRIE", font=F("anton", 46), fill=WHITE, anchor="mm")
        d.text((bx, 165), "B", font=F("anton", 90), fill=WHITE, anchor="mm")
        d.text((bx, 260), str(b), font=F("anton", 70), fill=(255, 120, 120), anchor="mm")
    return p


def s0(img, t, T):  # gancho: campeão da América → Série B
    ts = wt(0, "serie", 2.2) - 0.08
    if t < ts:
        img.alpha_composite(rays(W, H, cx, 760, T, (255, 220, 120), 16, 70))
        sc = 1.0 + 0.10 * max(0, 1 - t * 4)
        paste(img, logo("BOT", 470), cx + shake(t, 0.0, 18, 0.3), 860, 1, 1.0 + 0.25 * max(0, 1 - t * 5))
        pop(img, trophy(260), cx + 330, 1130, t, 0.15, 0.25, 8)
        paste(img, txt("CAMPEÃO DA", 96, WHITE, 10), cx, 330, 1, sc, -2)
        paste(img, text_el("AMÉRICA", F("anton", 210), YEL, 12), cx, 480, 1, sc, 2)
        pop(img, chip("2024", 110, INK, YEL), cx - 250, 1140, t, wt(0, "dois", 0.8) - 0.1, 0.25, -6)
        emo(img, "trofeu", 200, 640, t, 0.5, 140)
    else:
        u = t - ts
        img.alpha_composite(bg(W, H, "fall", T))
        if u < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 30, 30, int(200 * (1 - u / 0.12)))))
        y = 760 + 520 * ease(u / 1.2) ** 2; rot = -28 * ease(u / 1.2)
        g = logo("BOT", 430).convert("LA").convert("RGBA")
        paste(img, g, cx + shake(u, 0, 26, 0.4), y, 1, 1.0, rot)
        pop(img, txt("SÉRIE B", 200, WHITE, 14), cx + shake(u, 0.0, 30, 0.5), 420, u, 0.0, 0.2, -3)
        pop(img, stamp("2026", 130, RED), cx, 640, u, 0.25, 0.22, 5)
        emo(img, "caveira", 850, 980, u, 0.5, 150)


def s1(img, t, T):  # nem é o pior + barra com 5 lugares
    pop(img, txt("NEM É", 120, WHITE, 12), cx, 520, t, 0.0, 0.2, -3)
    pop(img, text_el("O PIOR", F("anton", 230), RED, 12), cx + shake(t, 0.1, 20), 700, t, 0.08, 0.25, 2)
    tt = wt(1, "top", 1.2) - 0.1
    if t > tt:
        progress(img, -1, t)
        pop(img, chip("DO TÍTULO À SÉRIE B", 64, WHITE, RED), cx, 950, t, tt, 0.25, -2)
        pop(img, chip("MAIS RÁPIDO", 64, INK, YEL), cx, 1070, t, tt + 0.15, 0.25, 3)
    emo(img, "olhos", 860, 420, t, 0.3, 140)


def make_item(k, it):
    i, rank, club, title, a, b, stk, pal = it

    def sc(img, t, T):
        progress(img, 4 - (rank - 1), t)
        pop(img, text_el(f"{rank}º", F("anton", 300), YEL, 14), 260, 640, t, 0.0, 0.25, -4)
        pop(img, logo(club, 330), 760, 640, t, wt(i, ["", "", "", "", ""][0] or ORDER_NAME[club], 0.4) - 0.1, 0.3, 5)
        tl = wt(i, "campe" if club != "BOT" else "brasileir", 1.0) - 0.1
        tb = wt(i, {"GRE": "rebaixado", "COR": "serie", "BOT": "ontem", "CRU": "caiu", "PAL": "rebaixado"}[club], 2.4) - 0.1
        if t > tl - 0.1:
            fade(img, timeline(t, a, b, title, tl + 0.2, tb), cx, 1060, t, tl - 0.1, 0.3, 40)
        tsk = tb + 0.35
        if club == "BOT":
            ts = wt(i, "quatro", 3.6) - 0.1
            if t > ts:
                pop(img, scorebox("SAN", "BOT", 4, 0, 120), cx, 1340, t, ts, 0.25, -3)
            tsk = ts + 0.4
        if club == "GRE": tsk = wt(i, "quatro", 4.0) - 0.1
        if t > tsk:
            pop(img, sticker(stk, 88 if len(stk) < 9 else 76), 720, 840, t, tsk, 0.22, -8)
        if club == "PAL":
            emo(img, "chorando", 860, 1380, t, tb + 0.3, 150)
    return sc


ORDER_NAME = {"GRE": "gremio", "COR": "corinthians", "BOT": "botafogo", "CRU": "cruzeiro", "PAL": "palmeiras"}


def s6(img, t, T):  # re-gancho: o primeiro dói em mim
    progress(img, 4, t, False, True)
    img.alpha_composite(rays(W, H, cx, 760, T, (120, 255, 160), 12, 40))
    paste(img, text_el("1º", F("anton", 420), YEL, 16), cx + shake(t, 0.0, 16, 0.4), 760, 1, 1.0 + 0.05 * math.sin(t * 6))
    pop(img, txt("?", 200, WHITE, 12), cx + 250, 620, t, 0.2, 0.25, 10)
    td = wt(6, "doi", 0.6) - 0.1
    emo(img, "chorando", cx - 250, 1060, t, td, 180)
    tp = wt(6, "palmeir", 1.6) - 0.1
    pop(img, chip("CORAÇÃO PALMEIRENSE", 62, WHITE, (20, 120, 60)), cx, 1200, t, tp, 0.25, -2)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 45))
    pop(img, txt("QUAL FOI O", 100, WHITE, 12), cx, 400, t, 0.0, 0.25, -2)
    pop(img, text_el("MAIOR VEXAME?", F("anton", 150), YEL, 12), cx, 560, t, 0.1, 0.25, 2)
    for j, c in enumerate(ORDER):
        pop(img, logo(c, 150), 150 + 195 * j, 790, t, 0.35 + 0.1 * j, 0.25, (j % 2) * 8 - 4)
    tc = wt(8, "comenta", 1.0) - 0.1
    if t > tc:
        p = panel(720, 120, (250, 250, 252, 255), 60, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((40, 60), "Comenta", font=font("bd", 52), fill=(90, 90, 100), anchor="lm")
        n = int(min(1, (t - tc) / 0.6) * 4); d.rounded_rectangle((300, 18, 680, 102), 42, fill=YEL)
        d.text((490, 60), "O TIME"[:max(1, n + 2)], font=F("anton", 60), fill=INK, anchor="mm")
        pop(img, p, cx, 1010, t, tc, 0.25)
    tm = wt(8, "marca", 2.0) - 0.15
    pop(img, chip("MARCA UM BOTAFOGUENSE", 58, WHITE, INK), cx - 60, 1190, t, tm, 0.25, -3)
    pop(img, logo("BOT", 130), cx + 410, 1190, t, tm + 0.1, 0.25, 8)
    emo(img, "rindo", cx, 1380, t, tm + 0.2, 140)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1]
for k, it in enumerate(ITEMS[:4]): SC.append(make_item(k, it))
SC.append(s6); SC.append(make_item(4, ITEMS[4])); SC.append(s_end)
PAL = ["bot", "night", "gre", "cor", "bot", "cru", "dark", "pal", "night"]
S = Short("/home/claude/q1", TOP, SC, "TOP 5 • DO TÍTULO À SÉRIE B", PAL, "Night_of_Chaos", 8)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    ts0 = wt(0, "serie", 2.2) - 0.08
    ev = [("whoosh_boom", 0.0, 0.3), ("ding", 0.05, 0.12), ("pop_1", wt(0, "dois", 0.8) - 0.1, 0.25),
          ("riser", ts0 - 0.9, 0.14), ("buzzer", ts0, 0.22), ("tambor_impacto", ts0 + 0.25, 0.35), ("torcida_aww", ts0 + 0.2, 0.08),
          ("glitch_1", S.segs[1][0], 0.35), ("whoosh_boom", S.segs[1][0] - _SE.pico("whoosh_boom"), 0.3), ("pop_1", S.segs[1][0] + wt(1, "top", 1.2) - 0.1, 0.25)]
    for k in range(5): ev.append(("pop_1", S.segs[1][0] + wt(1, "top", 1.2) + 0.06 * k, 0.08))
    for it in ITEMS:
        i, rank, club = it[0], it[1], it[2]; s0_ = S.segs[i][0]
        tl = wt(i, "campe" if club != "BOT" else "brasileir", 1.0) - 0.1
        tb = wt(i, {"GRE": "rebaixado", "COR": "serie", "BOT": "ontem", "CRU": "caiu", "PAL": "rebaixado"}[club], 2.4) - 0.1
        ev += [("tambor_impacto", s0_, 0.25), ("swish_1", s0_ + wt(i, ORDER_NAME[club], 0.4) - 0.1, 0.3),
               ("ding", s0_ + tl - 0.1, 0.18), ("whoosh_3", s0_ + tl + 0.2, 0.2), ("buzzer", s0_ + tb, 0.14)]
        tsk = tb + 0.35
        if club == "BOT":
            ts = wt(i, "quatro", 3.6) - 0.1; ev.append(("chute_bola_1", s0_ + ts, 0.3)); ev.append(("torcida_aww", s0_ + ts, 0.08)); tsk = ts + 0.4
        if club == "GRE": tsk = wt(i, "quatro", 4.0) - 0.1
        ev.append(("pop_1", s0_ + tsk, 0.3))
        if club == "PAL": ev += [("riser", s0_ - 1.0, 0.12), ("torcida_aww", s0_ + tb + 0.2, 0.1)]
    s6_ = S.segs[6][0]; ev += [("whoosh_grave", s6_ - _SE.pico("whoosh_grave"), 0.3), ("pop_1", s6_ + 0.2, 0.25), ("pop_1", s6_ + wt(6, "palmeir", 1.6) - 0.1, 0.25)]
    te = S.segs[8][0]
    for j in range(5): ev.append(("pop_1", te + 0.35 + 0.1 * j, 0.12))
    ev += [("digitando", te + wt(8, "comenta", 1.0) - 0.1, 0.25), ("pop_1", te + wt(8, "marca", 2.0) - 0.15, 0.25)]
    ev += [("tambor_impacto", 4.133 - _SE.pico("tambor_impacto"), 0.3), ("pop_1", 28.067 - _SE.pico("pop_1"), 0.3)]
    main(S, extra=ev)
