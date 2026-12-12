"""SÁB 12/12 19:30 — resultado da semi da Copa Intercontinental: Palmeiras x Mamelodi Sundowns (Doha), 0x0 em 120 min, decidido nos pênaltis.
Fontes: Terra/365scores/Lance (0x0, trave do Giay 41'/2ºT), A Bola/Bolavip/Mixvale (gol do Sosa anulado por impedimento), Metrópoles/365scores (prorrogação),
noAtaque (pênaltis; final quarta 16/12 13h, Ahmad Bin Ali, x PSG), GCMais (final 16/12 13h). Resultado dos pênaltis: ver RESULT abaixo."""
import sys, os
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/r12")
from extra import *
sys.modules.pop("scripts", None)
from scripts import NEWS, V
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["pal"] = ((20, 130, 70), (4, 36, 18))
_G.PALETTE["blk"] = ((26, 26, 30), (6, 6, 8))
_G.PALETTE["psg"] = ((20, 40, 110), (4, 8, 30))
_G.PALETTE["mam"] = ((150, 120, 10), (30, 24, 4))
_G.PALETTE["red"] = ((120, 20, 20), (20, 4, 4))
YEL = (255, 222, 40); PG = (90, 230, 130); WIN = V == "win"
PENS = os.environ.get("PENS", "")  # ex.: "1,1,0,1,1|1,0,1,1,0" (PAL|MAM)


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d
def emo(img, name, x, y, t, t0, sz=170):
    if t >= t0: paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))
def big(s, size, col=WHITE, st=12): return text_el(s, F("anton", size), col, st)
def flash(img, t, t0, a=220, d=0.16):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(a * (1 - (t - t0) / d)))))
def ball(sz, rot=0):
    sz = int(sz); im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((2, 2, sz - 2, sz - 2), fill=(250, 250, 250), outline=(20, 20, 20), width=max(3, sz // 30))
    for a in range(0, 360, 72):
        x = sz / 2 + sz * 0.3 * math.cos(math.radians(a + rot)); y = sz / 2 + sz * 0.3 * math.sin(math.radians(a + rot))
        d.regular_polygon((x, y, sz * 0.1), 5, fill=(25, 25, 25), rotation=a + rot)
    d.regular_polygon((sz / 2, sz / 2, sz * 0.12), 5, fill=(25, 25, 25), rotation=rot)
    return im
def pen_row(marks, code, w=960, upto=99):
    h = 150; p = panel(w, h, (14, 16, 22, 235), 30); d = ImageDraw.Draw(p)
    el = logo(code, 110); p.alpha_composite(el, (30, int(h / 2 - el.height / 2)))
    for k, m in enumerate(marks):
        x = 230 + k * 120; m = m if k < upto else None; c = {1: (40, 200, 90), 0: (230, 50, 50), None: (70, 70, 80)}[m]
        d.ellipse((x - 44, h / 2 - 44, x + 44, h / 2 + 44), fill=c, outline=WHITE, width=5)
        if m == 1: d.line((x - 20, h / 2 + 2, x - 4, h / 2 + 18, x + 22, h / 2 - 16), fill=WHITE, width=10)
        if m == 0: d.line((x - 18, h / 2 - 18, x + 18, h / 2 + 18), fill=WHITE, width=10); d.line((x - 18, h / 2 + 18, x + 18, h / 2 - 18), fill=WHITE, width=10)
    return p
def clockbox(sz, m):
    sz = int(sz); im = Image.new("RGBA", (int(sz * 2.2), sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, sz * 2.2, sz), 26, fill=(15, 18, 26, 240), outline=WHITE, width=6)
    d.text((sz * 1.1, sz / 2), f"{int(m)}'", font=F("anton", int(sz * 0.7)), fill=YEL, anchor="mm"); return im


def s0(img, t, T):
    if WIN:
        img.alpha_composite(rays(W, H, cx, 900, T, (120, 255, 160), 16, 70))
        paste(img, big("FINAL", 330, YEL, 18), cx + shake(t, 0.0, 24, 0.35), 560, 1, 0.75 + 0.25 * back(min(1, t / 0.22)))
        tf = wt(0, "final", 0.9) - 0.1; flash(img, t, tf, 230)
        pop(img, logo("PAL", 300), cx - 240, 1000, t, 0.1, 0.25, -6)
        pop(img, big("x", 140), cx, 1000, t, 0.2)
        pop(img, logo("PSG", 280), cx + 240, 1000, t, wt(0, "psg", 1.4) - 0.1, 0.25, 6)
        pop(img, chip("O PALMEIRAS TÁ NA", 60, INK, WHITE), cx, 330, t, 0.0, 0.2, -3)
        emo(img, "fogo", 880, 1280, t, 0.4, 150)
        if t > tf and t - tf < 2.0: img.alpha_composite(confetti(W, H, t - tf, seed=4))
    else:
        img.alpha_composite(Image.new("RGBA", (W, H), (90, 0, 0, 120)))
        paste(img, big("ACABOU", 300, WHITE, 18), cx + shake(t, 0.0, 24, 0.35), 560, 1, 0.75 + 0.25 * back(min(1, t / 0.22)))
        pop(img, logo("PAL", 330), cx, 1000, t, 0.1, 0.25)
        ts = wt(0, "sonho", 0.8) - 0.1
        pop(img, stamp("ELIMINADO", 140, RED), cx + shake(t, ts, 18), 1010, t, ts, 0.22, -8)
        emo(img, "chorando", 860, 1300, t, ts + 0.3, 170)
def s1(img, t, T):
    pop(img, chip("SEMIFINAL • DOHA", 52, INK, WHITE), cx, 360, t, 0.0, 0.2, -2)
    paste(img, scorebox("PAL", "MAM", 0, 0, 160), cx + shake(t, 0.05, 18, 0.3), 600, 1, 1.0 + 0.2 * max(0, 1 - t * 5))
    ts = wt(1, "sosa", 1.3) - 0.1; tg = wt(1, "giay", 2.6) - 0.1; tc = wt(1, "cento", 3.4) - 0.1
    pop(img, chip("GOL DO SOSA ANULADO", 66, WHITE, RED), cx - 40, 880, t, ts, 0.22, -3)
    emo(img, "bravo", 170, 1010, t, ts + 0.2, 120)
    pop(img, chip("TRAVE DO GIAY", 72, INK, YEL), cx + 100, 1040, t, tg, 0.22, 3)
    if t > tc:
        m = min(120, 90 + 30 * ease((t - tc) / 0.9))
        pop(img, clockbox(190, m), cx, 1250, t, tc, 0.22)
        emo(img, "grito" if WIN else "bravo", 880, 1250, t, tc + 0.3, 140)
def s2(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 40))
    pop(img, big("PÊNALTIS", 200, WHITE, 14), cx + shake(t, 0.0, 16), 420, t, 0.0, 0.22, -3)
    if PENS:
        a, b = [[int(x) for x in s.split(",")] for s in PENS.split("|")]
        n = len(a) + len(b); dur = max(1.2, (S.segs[2][1] - S.segs[2][0]) - 0.8); k = int(min(n, 1 + (t - 0.3) / (dur / n))) if t > 0.3 else 0
        pop(img, pen_row(a, "PAL", upto=(k + 1) // 2), cx, 760, t, 0.1)
        pop(img, pen_row(b, "MAM", upto=k // 2), cx, 940, t, 0.2)
    else:
        paste(img, ball(220, T * 120), cx, 850, 1, 1.0 + 0.05 * math.sin(t * 9))
    if t > 1.0:
        pop(img, logo("PAL" if WIN else "MAM", 230), cx, 1130, t, 1.0, 0.25)
        pop(img, stamp("CLASSIFICADO" if WIN else "DEU MAMELODI", 96, (40, 170, 80) if WIN else RED), cx + shake(t, 1.2, 14), 1340, t, 1.2, 0.22, -5)
def s3(img, t, T):
    if WIN:
        pop(img, chip("QUARTA • 13H • CATAR", 60, INK, YEL), cx, 380, t, 0.0, 0.2, -3)
        pop(img, big("A FINAL", 160, WHITE, 12), cx, 560, t, 0.05, 0.2, 2)
        pop(img, logo("PSG", 360), cx, 900, t, wt(3, "psg", 1.3) - 0.1, 0.25)
        pop(img, trophy(300), cx + 330, 1150, t, wt(3, "mundo", 2.2) - 0.1, 0.25)
        pop(img, logo("PAL", 200), cx - 330, 1150, t, 0.2, 0.25, -6)
    else:
        pop(img, chip("QUARTA • FINAL", 60, INK, WHITE), cx, 380, t, 0.0, 0.2, -3)
        pop(img, logo("MAM", 300), cx - 220, 800, t, 0.05); pop(img, big("x", 140), cx, 800, t, 0.1); pop(img, logo("PSG", 300), cx + 220, 800, t, wt(3, "psg", 0.8) - 0.1)
        pop(img, chip("O TIME AFRICANO", 70, WHITE, RED), cx, 1100, t, wt(3, "africano", 2.0) - 0.15, 0.22, 3)
        emo(img, "palhaco", cx, 1320, t, wt(3, "africano", 2.0) + 0.1, 160)
def s4(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (120, 255, 160) if WIN else (255, 120, 120), 14, 45))
    if WIN:
        pop(img, logo("PAL", 230), cx - 220, 560, t, 0.0, 0.25); pop(img, big("x", 120), cx, 560, t, 0.05); pop(img, logo("PSG", 210), cx + 220, 560, t, 0.1, 0.25)
        pop(img, big("BATE O PSG?", 150, YEL, 12), cx, 820, t, 0.15, 0.2, -2)
    else:
        pop(img, logo("PAL", 260), cx, 560, t, 0.0, 0.25)
        pop(img, big("MERECIA A FINAL?", 140, YEL, 12), cx, 820, t, 0.15, 0.2, -2)
    tc = wt(4, "comenta", 1.4) - 0.1
    pop(img, chip("SIM", 110, WHITE, (30, 150, 80)), cx - 210, 1100, t, tc, 0.22, -4)
    pop(img, chip("NÃO", 110, WHITE, RED), cx + 210, 1100, t, tc + 0.12, 0.22, 4)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


S = Short(f"/home/claude/r12/{V}", NEWS, [s0, s1, s2, s3, s4], "INTERCONTINENTAL • SEMIFINAL",
          (["pal", "blk", "blk", "psg", "pal"] if WIN else ["red", "blk", "blk", "mam", "blk"]), "Big_Rock" if WIN else "Wounded", 3 if WIN else 0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = S.segs; o = lambda i, w, d: sg[i][0] + wt(i, w, d)
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.0, 0.4), ("pop_1", 0.1, 0.25), ("pop_1", 0.2, 0.25),
          ("apito_curto", sg[1][0], 0.25), ("tambor_impacto", sg[1][0] + 0.05, 0.28),
          ("buzzer", o(1, "sosa", 1.3) - 0.1, 0.18), ("glitch_1", o(1, "sosa", 1.3) - 0.1, 0.2), ("tambor_impacto", o(1, "giay", 2.6) - 0.1, 0.3), ("torcida_aww", o(1, "giay", 2.6), 0.22),
          ("tique", o(1, "cento", 3.4) - 0.1, 0.3), ("tique", o(1, "cento", 3.4) + 0.3, 0.3), ("tique", o(1, "cento", 3.4) + 0.7, 0.3),
          ("coracao_rapido", sg[2][0], 0.3), ("tambor_impacto", sg[2][0] + 0.02, 0.35), ("whoosh_boom", sg[2][0] + 1.0 - _SE.pico("whoosh_boom"), 0.3),
          ("torcida_comemora" if WIN else "torcida_aww", sg[2][0] + 1.2, 0.3), ("pop_1", sg[2][0] + 1.2, 0.3),
          ("pop_1", sg[3][0], 0.25), ("tambor_impacto", o(3, "psg", 1.3) - 0.1, 0.3), ("ding", sg[3][0] + 0.2, 0.2),
          ("whoosh_boom", sg[4][0] - _SE.pico("whoosh_boom"), 0.32), ("pop_1", sg[4][0] + 0.05, 0.22), ("ding", o(4, "comenta", 1.4) - 0.1, 0.2), ("pop_1", o(4, "comenta", 1.4) + 0.02, 0.2)]
    if WIN: ev += [("torcida_grita_gol", 0.2, 0.25), ("riser", o(3, "mundo", 2.2) - 0.1 - _SE.pico("riser"), 0.15)]
    else: ev += [("torcida_aww", 0.3, 0.3)]
    main(S, extra=ev)
