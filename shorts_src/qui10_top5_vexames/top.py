"""QUI 10/12 12:30 — quadro de quinta: TOP 5 "maiores VEXAMES de brasileiros no Mundial" (gancho: Palmeiras x Toluca em Doha, 09/12/2026).
Dados: Itatiaia, Soccerway/Flashscore, ESPN, Al Jazeera (Botafogo 0x3 Pachuca 11/12/2024), FIFA (Tigres 1x0 Palmeiras 07/02/2021).
Estilo seção 18: barra de progresso com 5 pílulas, nº gigante + placar com escudos reais + chips ano/cidade + adesivo amarelo."""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/q13")
from extra import *
sys.modules.pop("scripts", None)
from scripts import TOP
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["blk"] = ((26, 26, 30), (6, 6, 8))
_G.PALETTE["fla"] = ((170, 20, 30), (30, 4, 6))
_G.PALETTE["pal"] = ((20, 120, 66), (4, 36, 18))
_G.PALETTE["cam"] = ((70, 70, 76), (10, 10, 12))
_G.PALETTE["int"] = ((200, 24, 36), (50, 4, 8))
_G.PALETTE["bot"] = ((44, 44, 48), (4, 4, 6))
_G.PALETTE["gold"] = ((120, 90, 20), (24, 16, 4))
_G.PALETTE["qat"] = ((120, 20, 60), (30, 4, 16))
YEL = (255, 222, 40)

import os as _os
_NAMES = {"MAZ": ("MAZEMBE", (20, 20, 20), WHITE), "RAJ": ("RAJA", (0, 140, 70), WHITE)}
_logo0 = logo
def logo(k, h):
    if _os.path.exists(f"/home/claude/work/logos/{k}.png"): return _logo0(k, h)
    nm, bgc, fg = _NAMES[k]; h = int(h)
    f = F("anton", int(h * 0.42))
    while f.getlength(nm) > h * 1.45: f = F("anton", f.size - 2)
    w = int(f.getlength(nm) + h * 0.25)
    im = Image.new("RGBA", (w, int(h * 0.62)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, im.height - 1), int(h * 0.12), fill=bgc + (255,), outline=WHITE, width=max(3, h // 40))
    d.text((w / 2, im.height / 2), nm, font=f, fill=fg, anchor="mm")
    return im
import extra as _EX, com as _CM
_CM.logo = logo
RES = (None, None)   # placar de Palmeiras x Toluca (preenchido depois do jogo)
try:
    from scripts import RES  # noqa
except Exception: pass

# (seg, rank, clube BR, rival, gols BR, gols rival, ano, cidade, fase, adesivo, palavra do nome, palavra do placar, palavra do adesivo)
ITEMS = [(2, 5, "FLA", "HIL", 2, 3, 2023, "TÂNGER", "SEMIFINAL", "ADEUS FINAL", "flamengo", "tres", "adeus"),
         (3, 4, "PAL", "TIG", 0, 1, 2021, "DOHA", "SEMIFINAL", "PÊNALTI DO GIGNAC", "palmeiras", "penalti", "gignac"),
         (4, 3, "CAM", "RAJ", 1, 3, 2013, "MARRAKECH", "SEMIFINAL", "NEM O R10 SALVOU", "atletico", "golaco", "mesmo"),
         (6, 2, "INT", "MAZ", 0, 2, 2010, "ABU DHABI", "SEMIFINAL", "DO CONGO", "internacional", "dois", "congo"),
         (7, 1, "BOT", "PAC", 0, 3, 2024, "DOHA", "ESTREIA", "NA ESTREIA", "botafogo", "tres", "estreia")]
ORDER = ["FLA", "PAL", "CAM", "INT", "BOT"]


def emo(img, name, x, y, t, t0, sz=170):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def sticker(s, size=78): return chip(s, size, INK, YEL, "blk", 0.5, 0.25)


def xmark(sz, u=1.0):
    sz = int(sz); im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    w = int(sz * 0.13)
    if u > 0: d.line((sz * .08, sz * .08, sz * .08 + sz * .84 * min(1, u * 2), sz * .08 + sz * .84 * min(1, u * 2)), fill=RED, width=w)
    if u > 0.5: v = min(1, (u - 0.5) * 2); d.line((sz * .92, sz * .08, sz * .92 - sz * .84 * v, sz * .08 + sz * .84 * v), fill=RED, width=w)
    return im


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


def s0(img, t, T):  # gancho: placar do Mazembe riscado
    tn = min(0.4, max(0.25, wt(0, "nao", 0.45) - 0.05))
    img.alpha_composite(rays(W, H, cx, 900, T, (255, 120, 120), 14, 40))
    pop(img, txt("MAZEMBE", 120, WHITE, 12), cx, 380, t, 0.0, 0.18, -2)
    sb = scorebox("INT", "MAZ", 0, 2, 165)
    paste(img, sb, cx + shake(t, tn, 30, 0.4), 900, 1, 1.0 + 0.18 * max(0, 1 - t * 4))
    paste(img, chip("2010", 70, INK, YEL), cx - 330, 1110, 1, 1.0, -6)
    if t > tn:
        u = (t - tn) / 0.3
        if t - tn < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 30, 30, int(170 * (1 - (t - tn) / 0.12)))))
        paste(img, xmark(560, u), cx, 900, 1, 1.0)
        pop(img, text_el("NÃO É O Nº1", F("anton", 190), YEL, 14), cx + shake(t, tn, 24, 0.4), 545, t, tn, 0.22, 3)
    tv = wt(0, "vexame", 1.5) - 0.08
    pop(img, chip("MAIOR VEXAME NO MUNDIAL", 60, WHITE, RED), cx, 1260, t, tv, 0.22, -2)
    emo(img, "olhos", 880, 1120, t, tv + 0.2, 140)


def s1(img, t, T):  # Top 5 + Doha
    progress(img, -1, t)
    pop(img, text_el("TOP 5", F("anton", 330), YEL, 16), cx + shake(t, 0.0, 16, 0.3), 700, t, 0.0, 0.25, -3)
    pop(img, chip("VEXAMES NO MUNDIAL", 64, WHITE, RED), cx, 960, t, 0.25, 0.25, 2)
    tc = wt(1, "cidade", 1.2) - 0.1
    if t > tc:
        pop(img, chip("DOHA • CATAR", 76, INK, WHITE), cx - 120, 1130, t, tc, 0.25, -4)
        pop(img, scorebox("PAL", "TOL", "", "", 90), cx + 250, 1290, t, wt(1, "palmeiras", 1.9) - 0.1, 0.25, 4)


def make_item(it):
    i, rank, br, rv, ga, gb, ano, cid, fase, stk, wn, wp, ws = it

    def sc(img, t, T):
        progress(img, 5 - rank, t)
        pop(img, text_el(f"{rank}º", F("anton", 260), YEL, 14), 230, 600, t, 0.0, 0.25, -4)
        pop(img, logo(br, 300), 700, 610, t, 0.12, 0.28, 4)
        tp = wt(i, wp, 1.6) - 0.1
        pop(img, chip(f"{ano}", 64, INK, WHITE), 230, 800, t, wt(i, "dois" if rank != 4 else "doha", 0.9) - 0.1, 0.22, -5)
        pop(img, chip(f"{cid} • {fase}", 52, WHITE, INK), 700, 830, t, wt(i, "dois" if rank != 4 else "doha", 0.9), 0.22, 3)
        if t > tp - 0.1:
            u = t - tp
            sb = scorebox(br, rv, ga, gb, 140)
            paste(img, sb, cx + shake(u, 0.0, 26, 0.35), 1080, 1, 1.0 + 0.25 * max(0, 1 - u * 5))
        tsk = wt(i, ws, tp + 1.0) - 0.05
        if t > tsk:
            pop(img, sticker(stk, 80 if len(stk) < 12 else 66), cx + 120, 1290, t, tsk, 0.22, -7)
        if br == "PAL": emo(img, "chorando", 170, 1300, t, wt(i, "doi", 0.8), 140)
        if br == "CAM": emo(img, "caveira", 170, 1300, t, tsk + 0.2, 130)
        if br == "BOT": emo(img, "palhaco", 170, 1300, t, tsk + 0.2, 140)
    return sc


def s5(img, t, T):  # re-gancho
    progress(img, 3, t, True)
    img.alpha_composite(rays(W, H, cx, 760, T, (255, 230, 120), 12, 40))
    paste(img, text_el("2º", F("anton", 400), YEL, 16), cx - 120 + shake(t, 0.0, 16, 0.4), 760, 1, 1.0 + 0.05 * math.sin(t * 6))
    pop(img, txt("?", 240, WHITE, 12), cx + 230, 700, t, 0.15, 0.25, 10)
    tt = wt(5, "todo", 1.0) - 0.1
    pop(img, chip("TODO MUNDO ACHA", 62, WHITE, INK), cx, 1060, t, tt, 0.22, -2)
    pop(img, chip("QUE É O 1º", 74, INK, YEL), cx, 1170, t, wt(5, "primeiro", 1.8) - 0.1, 0.22, 3)
    emo(img, "olhos", 880, 480, t, 0.3, 140)


def s8(img, t, T):  # recorde negativo
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 80, 80), 16, 45))
    paste(img, scorebox("BOT", "PAC", 0, 3, 170), cx + shake(t, 0.0, 26, 0.4), 760, 1, 1.0 + 0.06 * math.sin(t * 4))
    pop(img, stamp("PIOR DERROTA", 120, RED), cx, 480, t, wt(8, "pior", 0.2) - 0.08, 0.22, -6)
    pop(img, chip("BRASILEIRO x TIME FORA DA EUROPA", 50, WHITE, INK), cx, 1020, t, wt(8, "fora", 1.4) - 0.1, 0.22, 2)
    pop(img, chip("EM MUNDIAIS", 64, INK, YEL), cx, 1130, t, wt(8, "europa", 1.9) - 0.1, 0.22, -3)


def s9(img, t, T):  # ontem: Palmeiras x Toluca
    ga, gb = RES
    pop(img, chip("ONTEM • DOHA", 70, INK, WHITE), cx, 420, t, 0.0, 0.22, -3)
    tm = wt(9, "mexicano", 1.4) - 0.1
    sb = scorebox("PAL", "TOL", "" if ga is None else ga, "" if gb is None else gb, 165)
    paste(img, sb, cx + shake(t, tm, 24, 0.35), 780, 1, 1.0 + 0.2 * max(0, 1 - max(0, t - tm) * 5))
    te = wt(9, "escapou", 2.6) - 0.1
    if t > te:
        pop(img, check(170, True), cx - 330, 1080, t, te, 0.22)
        pop(img, sticker("ESCAPOU DA LISTA", 80), cx + 90, 1080, t, te + 0.05, 0.22, -4)
        emo(img, "coracao_verde", 880, 1270, t, te + 0.2, 140)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 45))
    pop(img, txt("QUAL FOI O", 100, WHITE, 12), cx, 400, t, 0.0, 0.22, -2)
    pop(img, text_el("PIOR?", F("anton", 220), YEL, 12), cx, 580, t, 0.08, 0.22, 2)
    pop(img, logo("MAZ", 230), cx - 300, 860, t, wt(10, "mazembe", 0.6) - 0.1, 0.25, -5)
    pop(img, txt("OU", 90, WHITE, 10), cx, 860, t, wt(10, "ou", 0.9) - 0.1, 0.2)
    pop(img, logo("PAC", 230), cx + 300, 860, t, wt(10, "pachuca", 1.0) - 0.1, 0.25, 5)
    tc = wt(10, "comenta", 1.6) - 0.1
    if t > tc:
        p = panel(720, 120, (250, 250, 252, 255), 60, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((40, 60), "Comenta", font=font("bd", 52), fill=(90, 90, 100), anchor="lm")
        n = int(min(1, (t - tc) / 0.5) * 7); d.rounded_rectangle((300, 18, 680, 102), 42, fill=YEL)
        d.text((490, 60), "MAZEMBE"[:max(1, n)], font=F("anton", 56), fill=INK, anchor="mm")
        pop(img, p, cx, 1090, t, tc, 0.25)
    tm = wt(10, "marca", 2.3) - 0.15
    pop(img, chip("MARCA UM BOTAFOGUENSE", 56, WHITE, INK), cx - 60, 1250, t, tm, 0.25, -3)
    pop(img, logo("BOT", 120), cx + 400, 1250, t, tm + 0.1, 0.25, 8)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1] + [make_item(it) for it in ITEMS[:3]] + [s5, make_item(ITEMS[3]), make_item(ITEMS[4]), s8, s9, s_end]
PAL = ["blk", "qat", "fla", "pal", "cam", "night", "int", "bot", "blk", "pal", "night"]
S = Short("/home/claude/q13", TOP, SC, "TOP 5 • VEXAMES NO MUNDIAL", PAL, "Killers", 10)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    tn = min(0.4, max(0.25, wt(0, "nao", 0.45) - 0.05))
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", tn, 0.4), ("buzzer", tn + 0.05, 0.2), ("pop_1", wt(0, "vexame", 1.5) - 0.08, 0.25),
          ("glitch_1", S.segs[1][0], 0.3), ("tambor_impacto", S.segs[1][0], 0.28), ("pop_1", S.segs[1][0] + 0.25, 0.22),
          ("swish_1", S.segs[1][0] + wt(1, "cidade", 1.2) - 0.1, 0.3), ("pop_1", S.segs[1][0] + wt(1, "palmeiras", 1.9) - 0.1, 0.25)]
    for it in ITEMS:
        i, rank, br = it[0], it[1], it[2]; s0_ = S.segs[i][0]
        tp = wt(i, it[11], 1.6) - 0.1; tsk = wt(i, it[12], tp + 1.0) - 0.05
        ev += [("tambor_impacto", s0_, 0.25), ("swish_1", s0_ + 0.12, 0.25),
               ("pop_1", s0_ + wt(i, "dois" if rank != 4 else "doha", 0.9) - 0.1, 0.2),
               ("whoosh_boom", s0_ + tp - _SE.pico("whoosh_boom"), 0.25), ("buzzer", s0_ + tp + 0.05, 0.14), ("torcida_aww", s0_ + tp + 0.1, 0.07),
               ("pop_1", s0_ + tsk, 0.28)]
        if br == "PAL": ev += [("chute_bola_1", s0_ + tp, 0.3)]
        if br == "CAM": ev += [("chute_bola_2", s0_ + wt(i, "golaco", 1.4) - 0.1, 0.3)]
        if br == "BOT": ev += [("riser", s0_ - _SE.pico("riser"), 0.14)]
    s5_ = S.segs[5][0]
    ev += [("whoosh_grave", s5_ - _SE.pico("whoosh_grave"), 0.3), ("pop_1", s5_ + 0.15, 0.22), ("pop_1", s5_ + wt(5, "todo", 1.0) - 0.1, 0.22),
           ("ding", s5_ + wt(5, "primeiro", 1.8) - 0.1, 0.18)]
    s8_ = S.segs[8][0]
    ev += [("tambor_impacto", s8_ + wt(8, "pior", 0.2) - 0.08, 0.35), ("pop_1", s8_ + wt(8, "fora", 1.4) - 0.1, 0.22), ("pop_1", s8_ + wt(8, "europa", 1.9) - 0.1, 0.22)]
    s9_ = S.segs[9][0]
    ev += [("apito_curto", s9_ + 0.05, 0.25), ("tambor_impacto", s9_ + wt(9, "mexicano", 1.4) - 0.1, 0.3), ("ding", s9_ + wt(9, "escapou", 2.6) - 0.1, 0.2),
           ("torcida_comemora", s9_ + wt(9, "escapou", 2.6), 0.1)]
    te = S.segs[10][0]
    ev += [("pop_1", te + 0.05, 0.22), ("pop_1", te + wt(10, "mazembe", 0.6) - 0.1, 0.22), ("pop_1", te + wt(10, "pachuca", 1.0) - 0.1, 0.22),
           ("digitando", te + wt(10, "comenta", 1.6) - 0.1, 0.25), ("pop_1", te + wt(10, "marca", 2.3) - 0.15, 0.25)]
    main(S, extra=ev)
