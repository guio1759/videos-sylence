"""TER 08/12 19:30 — polêmica: STJD arquiva pedido do Botafogo sobre Grêmio 1x0 Mirassol (Lance/Lei em Campo 07/12; números Flashscore + Marca/Opta via Folha PE)."""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/t19")
from extra import *
sys.path.insert(0, "/home/claude/t19"); sys.modules.pop("scripts", None)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["grass"] = ((24, 110, 60), (6, 40, 20))
_G.PALETTE["law"] = ((60, 44, 30), (16, 10, 6))
_G.PALETTE["gray"] = ((58, 58, 64), (12, 12, 14))
_G.PALETTE["blk"] = ((26, 26, 30), (6, 6, 8))
YEL = (255, 222, 40); GRE = (14, 150, 220); MIRC = (250, 210, 30)


def emo(img, name, x, y, t, t0, sz=170):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=12, fn="anton"): return text_el(s, F(fn, size), col, st)


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


# ---------- campo 2D visto de cima com o Mirassol trocando passes ----------
PTS = [(-0.30, -0.30), (0.05, -0.38), (0.30, -0.22), (-0.10, -0.05), (0.25, 0.08), (-0.32, 0.12), (0.02, 0.30), (0.33, 0.36)]
GRP = [(-0.25, 0.62), (0.0, 0.70), (0.25, 0.62), (-0.12, 0.85), (0.12, 0.85)]


def pitch2d(w, h, t, speed=2.2, gray=False):
    p = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    for k in range(8):
        c = (34, 128, 66) if k % 2 else (40, 140, 74)
        if gray: c = (90, 96, 92) if k % 2 else (100, 106, 102)
        d.rectangle((0, k * h / 8, w, (k + 1) * h / 8), fill=c + (255,))
    L = (255, 255, 255, 200); m = 14
    d.rectangle((m, m, w - m, h - m), outline=L, width=5); d.line((m, h / 2, w - m, h / 2), fill=L, width=5)
    d.ellipse((w / 2 - w * 0.16, h / 2 - w * 0.16, w / 2 + w * 0.16, h / 2 + w * 0.16), outline=L, width=5)
    for y0, sg in ((m, 1), (h - m, -1)):
        d.rectangle((w * 0.22, min(y0, y0 + sg * h * 0.16), w * 0.78, max(y0, y0 + sg * h * 0.16)), outline=L, width=5)
    P = lambda q: (w / 2 + q[0] * w * 0.95, h / 2 + q[1] * h * 0.46)
    # Grêmio parado no campo dele (azul), Mirassol (amarelo) tocando no campo de defesa (metade de cima)
    for q in GRP:
        x, y = P((q[0], q[1] - 0.45)); r = w * 0.032
        d.ellipse((x - r, y - r, x + r, y + r), fill=GRE + (255,), outline=WHITE, width=3)
    k = int(t * speed) % len(PTS); u = ease((t * speed) % 1)
    order = [0, 3, 1, 4, 2, 6, 5, 7]
    a, b = P(PTS[order[k]]), P(PTS[order[(k + 1) % len(PTS)]])
    for j in range(4):
        ka, kb = P(PTS[order[(k - j - 1) % 8]]), P(PTS[order[(k - j) % 8]])
        d.line((ka, kb), fill=(255, 240, 120, 110 - 25 * j), width=6)
    for q in PTS:
        x, y = P(q); r = w * 0.034
        d.ellipse((x - r, y - r, x + r, y + r), fill=MIRC + (255,), outline=(20, 90, 40), width=4)
    bx, by = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; r = w * 0.017
    d.ellipse((bx - r, by - r, bx + r, by + r), fill=WHITE, outline=INK, width=3)
    return p


def clock(sec, size=230, col=YEL):
    m, s = int(sec // 60), int(sec % 60)
    return big(f"{m:02d}:{s:02d}", size, col, 14)


def doc(w, h, title, lines_, t, col=(250, 248, 240, 255)):
    p = panel(w, h, col, 26, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rectangle((0, 0, w, 120), fill=(30, 30, 36)); d.text((w / 2, 60), title, font=F("anton", 62), fill=WHITE, anchor="mm")
    y = 170
    for k, l in enumerate(lines_):
        if t < 0.15 * k: break
        d.text((50, y), l, font=font("blk", 50), fill=INK); y += 80
    for k in range(4): d.line((50, y + 30 + k * 40, w - 50 - (k * 90), y + 30 + k * 40), fill=(200, 200, 200), width=10)
    return p


def gavel(h, ang):
    h = int(h); im = Image.new("RGBA", (h, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((h * 0.15, h * 0.12, h * 0.75, h * 0.38), 18, fill=(120, 70, 30), outline=INK, width=6)
    d.rectangle((h * 0.40, h * 0.36, h * 0.50, h * 0.92), fill=(150, 90, 40), outline=INK, width=5)
    return im.rotate(ang, resample=Image.BICUBIC, center=(h * 0.45, h * 0.9))


def s0(img, t, T):  # 28 minutos sem tocar na bola
    z = 1.0 + 0.35 * max(0, 1 - t * 3)                       # entra com zoom brusco
    tz = 1.05; z2 = 1.0 + (0.22 * max(0, 1 - (t - tz) * 4) if t > tz else 0)  # tranco antes de 1,5 s
    pt = pitch2d(860, 1060, t, 2.6, gray=False)
    paste(img, pt, cx + shake(t, tz, 20, 0.3), 1040, 1, z * z2)
    flash(img, t, tz, (255, 60, 60), 170, 0.14)
    sec = min(27 * 60 + 44, 27 * 60 + 14 + t * 30)     # cronômetro já começa em 27:14 e chega a 27:44 em 1 s
    paste(img, clock(sec, 220), cx, 380, 1, 1.0 + 0.12 * max(0, 1 - t * 5), -2)
    paste(img, big("SEM TOCAR NA BOLA", 92, WHITE, 10), cx, 545, 1, 1.0 + 0.15 * max(0, 1 - t * 6), 2)
    if t > 0.5:
        paste(img, logo("GRE", 190), 200, 1330, 1, back(min(1, (t - 0.5) / 0.25)))
        pop(img, chip("0 TOQUES", 66, WHITE, RED), 470, 1330, t, 0.55, 0.2, -4)
    if t > tz: emo(img, "olhos", 880, 1320, t, tz + 0.1, 170)


def s1(img, t, T):  # STJD arquivou
    pop(img, doc(820, 640, "STJD • PROCESSO", ["GRÊMIO 1 x 0 MIRASSOL", "38ª RODADA • 02/12"], t), cx, 860, t, 0.0, 0.25, -2)
    paste(img, logo("GRE", 150), cx - 330, 400, 1, back(min(1, t / 0.25)))
    paste(img, logo("MIR", 150), cx + 330, 400, 1, back(min(1, (t - 0.1) / 0.25)) if t > 0.1 else 0)
    ta = wt(1, "arquivou", 1.0) - 0.15
    g = 25 * max(0, 1 - max(0, t - (ta - 0.25)) / 0.25) if t < ta else 0
    paste(img, gavel(300, 40 - 50 * min(1, max(0, (t - (ta - 0.3)) / 0.3))), cx, 380, 1)
    if t > ta:
        flash(img, t, ta, (255, 255, 255), 200)
        pop(img, stamp("ARQUIVADO", 150, RED), cx + shake(t, ta, 24, 0.35), 900, t, ta, 0.18, -8)


def s2(img, t, T):  # 419 passes, ninguém marcou ninguém
    pt = pitch2d(720, 800, t, 3.2)
    paste(img, pt, cx, 1000, 1, 1.0)
    pop(img, chip("DEPOIS DO GOL • 68'", 50, WHITE, INK), cx, 330, t, 0.0, 0.2, -2)
    tp = wt(2, "passes", 1.6) - 0.6
    if t > tp:
        n = int(419 * ease((t - tp) / 0.9))
        p = panel(640, 250, (14, 14, 18, 235), 30, MIRC + (255,)); d = ImageDraw.Draw(p)
        d.text((320, 110), str(n), font=F("anton", 170), fill=MIRC, anchor="mm"); d.text((320, 210), "PASSES DO MIRASSOL", font=font("blk", 38), fill=WHITE, anchor="mm")
        paste(img, p, cx, 520, 1, back(min(1, (t - tp) / 0.25)))
    tn = wt(2, "ninguem", 2.6) - 0.15
    if t > tn:
        pop(img, stamp("NINGUÉM MARCOU", 96, RED), cx + shake(t, tn, 14), 1110, t, tn, 0.2, 6)
        emo(img, "sono", 880, 1150, t, tn + 0.1, 150)
    te = S.segs[2][1] - S.segs[2][0] - 1.0
    if t > te: pop(img, chip("1x0: OS DOIS ESCAPARAM", 54, INK, YEL), cx, 1330, t, te, 0.2, -3)


def s3(img, t, T):  # Botafogo rebaixado pediu inquérito
    fall = ease(min(1, t / 1.0))
    bt = logo("BOT", 330)
    if t > 0.2: bt = bt.convert("LA").convert("RGBA")
    paste(img, bt, cx, 560 + 120 * fall, 1, 1.0, -8 * fall)
    pop(img, stamp("REBAIXADO", 110, RED), cx, 830, t, wt(3, "rebaixado", 0.6) - 0.1, 0.2, -6)
    ti = wt(3, "inquerito", 1.3) - 0.3
    if t > ti:
        slide(img, doc(780, 420, "PEDIDO DE INQUÉRITO", ["AUTOR: BOTAFOGO"], t - ti), cx, 1200, t, ti, 900, 0.3)


def s4(img, t, T):  # presidente admite, mas não vê manipulação (re-gancho)
    pop(img, chip("PRESIDENTE DO STJD", 54, WHITE, INK), cx, 320, t, 0.0, 0.2, -2)
    q = quote("As condutas esvaziaram a competitividade da partida.", "Luís Otávio Veríssimo Teixeira • 07/12", 920)
    slide(img, q, cx, 640, t, 0.15, -900, 0.3)
    te = wt(4, "esvaziada", 2.0) - 0.15
    if t > te:
        flash(img, t, te, (255, 230, 60), 150)
        pop(img, chip("ADMITIU", 70, INK, YEL), cx + 300, 470, t, te, 0.2, 8)
    tm = wt(4, "manipulacao", 3.8) - 0.35
    if t > tm:
        p = panel(860, 300, (250, 250, 252, 255), 36, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((330, 150), "MANIPULAÇÃO?", font=F("anton", 96), fill=INK, anchor="mm")
        d.rounded_rectangle((640, 80, 820, 220), 30, fill=RED); d.text((730, 150), "NÃO", font=F("anton", 80), fill=WHITE, anchor="mm")
        pop(img, p, cx + shake(t, tm + 0.3, 14), 1080, t, tm, 0.22, -3)
        emo(img, "pensando", 880, 1300, t, tm + 0.3, 160)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 220, 140), 14, 40))
    paste(img, logo("GRE", 170), cx - 330, 330, 1, back(min(1, t / 0.25)), -8)
    paste(img, logo("MIR", 170), cx + 330, 330, 1, back(min(1, t / 0.25)), 8)
    pop(img, big("JOGO DE", 130, WHITE), cx, 470, t, 0.0, 0.25, -2)
    pop(img, big("COMPADRE?", 190, YEL), cx, 640, t, 0.1, 0.25, 2)
    for k, (L, col, tt) in enumerate((("SIM", (20, 150, 80), 0.6), ("NÃO", RED, 0.9))):
        if t > tt:
            p = panel(420, 300, (250, 250, 252, 255), 40, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
            d.rounded_rectangle((30, 30, 390, 270), 30, fill=col); d.text((210, 150), L, font=F("anton", 140), fill=WHITE, anchor="mm")
            pop(img, p, cx - 240 + 480 * k, 960, t, tt, 0.25, (-4, 4)[k])
    pop(img, chip("COMENTA AÍ", 60, INK, YEL), cx, 1210, t, 1.1, 0.25)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1, s2, s3, s4, s_end]
PAL = ["blk", "law", "grass", "gray", "night", "red"]
S = Short("/home/claude/t19", NEWS, SC, "POLÊMICA • STJD", PAL, "Hitman", 50.95)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    s = S.segs
    ev = [("whoosh_boom", 0.0, 0.3), ("tique", 0.05, 0.35), ("tique", 0.35, 0.35), ("tique", 0.65, 0.35), ("ding", 1.0, 0.15),
          ("tambor_impacto", 1.05 - _SE.pico("tambor_impacto"), 0.95), ("glitch_1", 1.05, 0.2), ("buzzer", 0.55, 0.12), ("pop_1", 1.15, 0.25)]
    ta = s[1][0] + wt(1, "arquivou", 1.0) - 0.15
    ev += [("camera_click", s[1][0], 0.3), ("pop_1", s[1][0] + 0.1, 0.25), ("tambor_impacto", ta - _SE.pico("tambor_impacto"), 0.7), ("porta_chute", ta, 0.25)]
    ev += [("chute_bola_1", s[2][0] + 0.2, 0.2), ("chute_bola_2", s[2][0] + 0.55, 0.2), ("digitando", s[2][0] + wt(2, "passes", 1.6) - 0.6, 0.15),
           ("ding", s[2][0] + wt(2, "passes", 1.6) + 0.3, 0.18), ("buzzer", s[2][0] + wt(2, "ninguem", 2.6) - 0.15, 0.15),
           ("pop_1", s[2][1] - 1.0, 0.3)]
    ev += [("whoosh_grave", s[3][0], 0.5), ("tambor_impacto", s[3][0] + wt(3, "rebaixado", 0.6) - 0.1, 0.35), ("torcida_aww", s[3][0] + 0.4, 0.12),
           ("swish_1", s[3][0] + wt(3, "inquerito", 1.3) - 0.3, 0.3)]
    tm = s[4][0] + wt(4, "manipulacao", 3.8) - 0.35
    ev += [("pop_1", s[4][0], 0.25), ("swish_1", s[4][0] + 0.15, 0.3), ("ding", s[4][0] + wt(4, "esvaziada", 2.0) - 0.15, 0.3),
           ("riser", tm - _SE.pico("riser"), 0.12), ("buzzer", tm + 0.3, 0.3)]
    ev += [("whoosh_boom", s[5][0] - _SE.pico("whoosh_boom") + 0.1, 0.45), ("pop_1", s[5][0] + 0.6, 0.3), ("pop_1", s[5][0] + 0.9, 0.3), ("ding", s[5][0] + 1.1, 0.15)]
    main(S, extra=ev)
