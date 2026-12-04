"""SEX 04/12 19:30 — polêmica: Mauro Cezar processa Barboza (R$ 50 mil) por coro na festa do tetra (Lance/Estadão 02/12, Portal do Palestra)."""
import sys; sys.path.insert(0, "/home/claude/b19")
from extra import *
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["pal"] = ((20, 120, 70), (4, 40, 22))
_G.PALETTE["law"] = ((70, 50, 30), (18, 12, 8))
_G.PALETTE["gray"] = ((60, 60, 66), (14, 14, 16))
YEL = (255, 222, 40); PG = (20, 130, 70)


def emo(img, name, x, y, t, t0, sz=170):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=12, fn="anton"): return text_el(s, F(fn, size), col, st)


def money(v, t, dur=0.7, size=200):
    k = int(v * ease(t / dur)); s = "R$ " + f"{k:,}".replace(",", ".")
    return big(s, size, YEL, 14)


def doc(w, h, title, lines_, t):
    p = panel(w, h, (250, 248, 240, 255), 26, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rectangle((0, 0, w, 120), fill=(30, 30, 36)); d.text((w / 2, 60), title, font=F("anton", 64), fill=WHITE, anchor="mm")
    y = 170
    for k, l in enumerate(lines_):
        if t < 0.15 * k: break
        d.text((50, y), l, font=font("blk", 52), fill=INK); y += 82
    for k in range(4): d.line((50, y + 30 + k * 40, w - 50 - (k * 90), y + 30 + k * 40), fill=(200, 200, 200), width=10)
    return p


def mic(h):
    h = int(h); w = int(h * 0.5); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((w * 0.15, 0, w * 0.85, h * 0.5), int(w * 0.35), fill=(200, 200, 210), outline=INK, width=6)
    for k in range(5): d.line((w * 0.2, h * (0.08 + k * 0.08), w * 0.8, h * (0.08 + k * 0.08)), fill=(120, 120, 130), width=4)
    d.rectangle((w * 0.42, h * 0.5, w * 0.58, h * 0.95), fill=INK); d.rounded_rectangle((w * 0.1, h * 0.9, w * 0.9, h), 8, fill=INK)
    return im


def versus(t):
    w, h = 460, 560
    out = []
    for k, (nm, role) in enumerate((("MAURO CEZAR", "JORNALISTA"), ("BARBOZA", "ZAGUEIRO"))):
        p = panel(w, h, (18, 18, 22, 240), 36, (WHITE if k == 0 else PG) + (255,)); d = ImageDraw.Draw(p)
        if k == 0: el = mic(260)
        else: el = logo("PAL", 240)
        p.alpha_composite(el, (int(w / 2 - el.width / 2), 50))
        d.text((w / 2, 390), nm, font=F("anton", 70 if k == 0 else 84), fill=WHITE, anchor="mm")
        d.text((w / 2, 475), role, font=font("blk", 44), fill=YEL, anchor="mm")
        out.append(p)
    return out


def crowd(img, t, y0=1000, rows=4, wave=0.0):
    for r in range(rows):
        for k in range(9):
            x = 70 + k * 120 + (60 if r % 2 else 0); y = y0 + r * 120
            bob = 18 * math.sin(t * 9 + k + r) * wave
            paste(img, person(150 - r * 5, (30 + 10 * r, 140 - 10 * r, 80)), x, y - bob, 1)


def conductor(h, t):
    h = int(h); w = int(h * 1.2); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx_, hy = w / 2, h * 0.22
    d.ellipse((cx_ - h * 0.11, hy - h * 0.11, cx_ + h * 0.11, hy + h * 0.11), fill=(235, 235, 235), outline=INK, width=6)
    d.rounded_rectangle((cx_ - h * 0.15, h * 0.35, cx_ + h * 0.15, h * 0.85), 30, fill=WHITE, outline=INK, width=6)
    d.text((cx_, h * 0.58), "PAL", font=F("anton", int(h * 0.11)), fill=PG, anchor="mm")
    a = math.sin(t * 8) * 0.5
    for sgn in (-1, 1):
        sx, sy = cx_ + sgn * h * 0.15, h * 0.4
        ang = math.radians(-60 - 25 * (a if sgn > 0 else -a))
        ex, ey = sx + sgn * h * 0.32 * math.cos(ang), sy + h * 0.32 * math.sin(ang)
        d.line((sx, sy, ex, ey), fill=INK, width=int(h * 0.07)); d.line((sx, sy, ex, ey), fill=(235, 235, 235), width=int(h * 0.045))
    return im


def s0(img, t, T):  # 50 mil por um coro
    tc = wt(0, "coro", 1.8) - 0.1
    sc = 1.0 + 0.25 * max(0, 1 - t * 4) + (0.18 * max(0, 1 - (t - 0.7) * 5) if t > 0.7 else 0)
    if 0.7 <= t < 0.8: img.alpha_composite(Image.new("RGBA", (W, H), (255, 235, 60, int(170 * (1 - (t - 0.7) / 0.1)))))
    paste(img, money(50000, 0.3 + t, 0.7, 185), cx + shake(t, 0.7, 22, 0.3), 470, 1, sc, -2)
    paste(img, big("POR UM CORO?", 130, WHITE), cx, 690, 1, 1.0 + 0.1 * max(0, 1 - t * 5), 2)
    if t <= tc:
        paste(img, emoji.get("trofeu", 380, t), cx, 1060, 1, 0.9 + 0.1 * math.sin(t * 6))
        pop(img, chip("TETRA DA LIBERTADORES", 54, WHITE, PG), cx, 1300, t, 0.3, 0.22, -2)
    if t > tc:
        if t < tc + 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * (1 - (t - tc) / 0.12)))))
        paste(img, conductor(560, t), cx + shake(t, tc, 22, 0.35), 1080, 1, back(min(1, (t - tc) / 0.25)))
        tf = wt(0, "festa", 2.4) - 0.15
        pop(img, chip("FESTA DO TETRA", 60, INK, YEL), cx, 1340, t, tf, 0.22, -3)
        emo(img, "olhos", 880, 860, t, tc + 0.2, 150)


def s1(img, t, T):  # Mauro processou Barboza
    a, b = versus(t)
    slide(img, a, cx - 255, 700, t, 0.0, -700, 0.3)
    tb = wt(1, "barboza", 1.3) - 0.2
    slide(img, b, cx + 255, 700, t, tb, 700, 0.3)
    pop(img, big("VS", 140, YEL), cx, 700, t, tb + 0.1, 0.2)
    tp = wt(1, "processou", 0.9) - 0.1
    if t > tp: pop(img, stamp("PROCESSO", 120, RED), cx + shake(t, tp, 16), 1130, t, tp, 0.22, -7)


def s2(img, t, T):  # Montevidéu, regeu coro
    pop(img, chip("MONTEVIDÉU • CENTENÁRIO", 58, WHITE, INK), cx, 320, t, 0.0, 0.22, -2)
    pop(img, chip("SEGUNDO O PROCESSO", 46, INK, YEL), cx, 430, t, 0.1, 0.22, 2)
    tr = wt(2, "torcida", 1.5) - 0.2
    crowd(img, t, 1020, 4, 1.0 if t > tr else 0.2)
    tg = wt(2, "regeu", 2.2) - 0.15
    if t > tg:
        paste(img, conductor(520, t * 1.6), cx + shake(t, tg, 20), 760, 1, back(min(1, (t - tg) / 0.25)))
        pop(img, big("REGEU O CORO", 120, YEL), cx, 520, t, tg + 0.1, 0.22, -3)
    tj = wt(2, "jornalista", 4.5) - 0.2
    if t > tj: pop(img, chip("CONTRA O JORNALISTA", 58, WHITE, RED), cx, 1500 - 220, t, tj, 0.22, 3)


def s3(img, t, T):  # 50 mil + retratação no Instagram
    pop(img, doc(820, 600, "AÇÃO • FORO DA LAPA", ["DANOS MORAIS"], t), cx, 600, t, 0.0, 0.25, -2)
    tm = wt(3, "cinquenta", 0.8) - 0.15
    if t > tm: paste(img, money(50000, t - tm, 0.5, 130), cx, 720, 1, back(min(1, (t - tm) / 0.2)))
    ti = wt(3, "retratacao", 2.4) - 0.2
    if t > ti:
        p = panel(760, 420, (255, 255, 255, 255), 40, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.rounded_rectangle((30, 30, 310, 100), 30, fill=(225, 48, 108)); d.text((170, 65), "FIXADO", font=font("blk", 40), fill=WHITE, anchor="mm")
        d.text((380, 210), "RETRATAÇÃO", font=F("anton", 110), fill=INK, anchor="mm")
        d.text((380, 330), "NO INSTAGRAM", font=font("blk", 50), fill=(120, 120, 130), anchor="mm")
        slide(img, p, cx, 1150, t, ti, 800, 0.3)
    ta = wt(3, "ano", 4.5) - 0.2
    if t > ta: pop(img, chip("POR 1 ANO", 70, INK, YEL), cx + 250, 1380, t, ta, 0.2, -6)


def s4(img, t, T):  # multa 30 mil
    pop(img, chip("SE REPETIR O CORO", 64, WHITE, INK), cx, 400, t, 0.0, 0.22, -2)
    tm = wt(4, "multa", 1.2) - 0.15
    if t > tm:
        if t < tm + 0.1: img.alpha_composite(Image.new("RGBA", (W, H), (255, 60, 60, int(160 * (1 - (t - tm) / 0.1)))))
        pop(img, stamp("MULTA", 170, RED), cx + shake(t, tm, 20), 720, t, tm, 0.2, -6)
        paste(img, money(30000, t - tm, 0.5, 190), cx, 980, 1, back(min(1, (t - tm) / 0.2)))
        emo(img, "dinheiro", cx, 1260, t, tm + 0.3, 190)


def s5(img, t, T):  # Palmeiras não vai punir (re-gancho)
    pop(img, chip("PRESTA ATENÇÃO", 60, INK, YEL), cx, 330, t, 0.0, 0.2, 3)
    tp = wt(5, "palmeiras", 0.8) - 0.2
    if t > tp: paste(img, logo("PAL", 330), cx, 640, 1, back(min(1, (t - tp) / 0.25)))
    tn = wt(5, "punir", 1.6) - 0.3
    if t > tn: pop(img, stamp("NÃO VAI PUNIR", 110, WHITE), cx + shake(t, tn, 16), 900, t, tn, 0.22, -5)
    tr = wt(5, "reprova", 2.6) - 0.15
    if t > tr: slide(img, chip("REPROVA A ATITUDE", 56, WHITE, INK), cx, 1080, t, tr, -800, 0.3)
    td = wt(5, "desrespeita", 4.2) - 0.25
    if t > td:
        slide(img, chip("\"JORNALISTA DESRESPEITA O CLUBE\"", 46, INK, YEL), cx, 1200, t, td, 800, 0.3)
        emo(img, "pensando", 900, 520, t, td + 0.1, 150)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (180, 255, 200), 14, 40))
    pop(img, big("PASSOU DO", 140, WHITE), cx, 380, t, 0.0, 0.25, -2)
    pop(img, big("PONTO?", 210, YEL), cx, 570, t, 0.1, 0.25, 2)
    ts = 0.35; tn = 0.7
    for k, (L, col, tt) in enumerate((("SIM", PG, ts), ("NÃO", RED, tn))):
        if t > tt:
            p = panel(420, 300, (250, 250, 252, 255), 40, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
            d.rounded_rectangle((30, 30, 390, 270), 30, fill=col); d.text((210, 150), L, font=F("anton", 140), fill=WHITE, anchor="mm")
            pop(img, p, cx - 240 + 480 * k, 920, t, tt, 0.25, (-4, 4)[k])
    pop(img, chip("COMENTA AÍ", 60, INK, YEL), cx, 1170, t, 0.5, 0.25)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1, s2, s3, s4, s5, s_end]
PAL = ["pal", "dark", "night", "law", "red", "pal", "dark"]
S = Short("/home/claude/b19", NEWS, SC, "POLÊMICA • PALMEIRAS", PAL, "Killers", 3.0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    tc = wt(0, "coro", 1.8) - 0.1
    ev = [("whoosh_boom", 0.0, 0.3), ("digitando", 0.0, 0.15), ("tambor_impacto", 0.7 - _SE.pico("tambor_impacto"), 0.7), ("pop_1", 0.7 - _SE.pico("pop_1"), 0.4), ("riser", tc - 0.9, 0.1), ("tambor_impacto", tc - 0.07, 0.45),
          ("torcida_grito_homens", tc + 0.05, 0.1), ("pop_1", wt(0, "festa", 2.4) - 0.15, 0.25)]
    s = S.segs
    ev += [("swish_1", s[1][0], 0.25), ("swish_1", s[1][0] + wt(1, "barboza", 1.3) - 0.2, 0.25), ("tambor_impacto", s[1][0] + wt(1, "processou", 0.9) - 0.1, 0.3)]
    ev += [("pop_1", s[2][0], 0.2), ("torcida_comemora", s[2][0] + wt(2, "torcida", 1.5) - 0.2, 0.1), ("pop_1", s[2][0] + wt(2, "regeu", 2.2) - 0.15, 0.3),
           ("buzzer", s[2][0] + wt(2, "jornalista", 4.5) - 0.2, 0.15)]
    ev += [("camera_click", s[3][0], 0.3), ("digitando", s[3][0] + 0.1, 0.12), ("ding", s[3][0] + wt(3, "cinquenta", 0.8) - 0.15, 0.18),
           ("swish_1", s[3][0] + wt(3, "retratacao", 2.4) - 0.2, 0.25), ("pop_1", s[3][0] + wt(3, "ano", 4.5) - 0.2, 0.25)]
    ev += [("pop_1", s[4][0], 0.2), ("tambor_impacto", s[4][0] + wt(4, "multa", 1.2) - 0.15, 0.35), ("ding", s[4][0] + wt(4, "multa", 1.2) + 0.4, 0.15)]
    ev += [("pop_1", s[5][0], 0.2), ("whoosh_boom", s[5][0] + wt(5, "palmeiras", 0.8) - 0.2, 0.2), ("tambor_impacto", s[5][0] + wt(5, "punir", 1.6) - 0.3, 0.3),
           ("swish_1", s[5][0] + wt(5, "reprova", 2.6) - 0.15, 0.25), ("swish_1", s[5][0] + wt(5, "desrespeita", 4.2) - 0.25, 0.25)]
    ev += [("whoosh_boom", s[6][0] - _SE.pico("whoosh_boom"), 0.45), ("pop_1", s[6][0] - _SE.pico("pop_1"), 0.4), ("pop_1", s[6][0] + 0.35, 0.3), ("pop_1", s[6][0] + 0.7, 0.3), ("ding", s[6][0] + 0.5, 0.15)]
    main(S, extra=ev)
