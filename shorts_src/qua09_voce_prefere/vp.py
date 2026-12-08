"""QUA 09/12 12:30 — VOCÊ PREFERE? edição Intercontinental (Palmeiras x Toluca 14h, Doha). Dados: Placar/Futebol Interior/Terra/Gazeta Esportiva."""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/q12")
from extra import *
sys.path.insert(0, "/home/claude/q12"); sys.modules.pop("scripts", None)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji, fotofx as FX, fotos_cc
from fonts import F
import gfx as _G
_G.PALETTE["blk"] = ((24, 24, 28), (6, 6, 8))
_G.PALETTE["pal"] = ((20, 120, 70), (4, 40, 22))
YEL = (255, 222, 40); PG = (16, 128, 66); BLUEB = (40, 90, 220); TOLR = (200, 20, 40)
ABEL = "/home/claude/videos-sylence/assets/fotos_cc/abel/cc_e1b75bde.jpg"
ABEL_CUT = ABEL + ".cut.png"
CRED_ABEL = fotos_cc.credito(ABEL)
_abel = Image.open(ABEL_CUT).convert("RGBA")


def abel(h, gray=False):
    im = _abel.copy(); bb = im.getbbox(); im = im.crop(bb)
    im = im.resize((int(im.width * h / im.height), int(h)), Image.LANCZOS)
    if gray: im = Image.merge("RGBA", (*im.convert("L").convert("RGB").split(), im.split()[3]))
    return im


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


AY, BY, HH = 610, 1195, 550   # centro das metades A e B


def halves(img, t, ca, cb, hiA=0.0, hiB=0.0, t0=0.0):
    """tela dividida A/B: duas placas que entram de lados opostos"""
    for k, (c, y, hi) in enumerate(((ca, AY, hiA), (cb, BY, hiB))):
        p = panel(1000, HH, c + (255,), 44, (255, 255, 255, 90 + int(160 * hi)))
        u = ease(min(1, max(0, t - t0 - 0.06 * k) / 0.25)); dx = (1 - u) * (1200 if k else -1200)
        paste(img, p, cx + dx, y, 1, 1.0 + 0.03 * hi)
        badge = Image.new("RGBA", (150, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(badge)
        d.ellipse((5, 5, 145, 145), fill=WHITE, outline=INK, width=6); d.text((75, 78), "AB"[k], font=F("anton", 100), fill=c, anchor="mm")
        paste(img, badge, 110 + dx, y - HH / 2 + 60, 1, 1.0 + 0.15 * hi)


def ou(img, t, t0=0.0, x=cx, y=(AY + BY) / 2):
    if t < t0: return
    p = Image.new("RGBA", (200, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.ellipse((6, 6, 194, 194), fill=YEL, outline=INK, width=8); d.text((100, 104), "OU", font=F("anton", 90), fill=INK, anchor="mm")
    paste(img, p, x, y, 1, back(min(1, (t - t0) / 0.25)), 6 * math.sin(t * 7))


def timer(img, t, t0, dur, x=cx, y=(AY + BY) / 2):
    """relógio de 3 s entre as metades (substitui o OU enquanto conta)"""
    if t < t0: return False
    u = min(1, (t - t0) / dur); n = max(1, 3 - int((t - t0) / (dur / 3)))
    p = Image.new("RGBA", (230, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.ellipse((8, 8, 222, 222), fill=INK, outline=WHITE, width=6)
    d.arc((18, 18, 212, 212), -90, -90 + 360 * (1 - u), fill=RED if n == 1 else YEL, width=18)
    d.text((115, 120), str(n) if u < 1 else "!", font=F("anton", 120), fill=WHITE, anchor="mm")
    k = (t - t0) % (dur / 3); paste(img, p, x, y, 1, 1.0 + 0.12 * max(0, 1 - k * 6))
    return True


def score(a, b, ga, gb, extra=None, sz=150):
    p = Image.new("RGBA", (860, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    la, lb = logo(a, sz), logo(b, sz)
    p.alpha_composite(la, (40, int(130 - la.height / 2))); p.alpha_composite(lb, (820 - lb.width, int(130 - lb.height / 2)))
    d.rounded_rectangle((250, 40, 610, 220), 30, fill=INK); d.text((430, 132), f"{ga} x {gb}", font=F("anton", 130), fill=WHITE, anchor="mm")
    return p


# ---------------- cenas ----------------
def s0(img, t, T):  # MUNDIAL ou ABEL? (gancho)
    tc = wt(0, "cruel", 1.0) - 0.05; tm = wt(0, "mundial", 1.9) - 0.1; ta = wt(0, "abel", 2.6) - 0.1
    hiA = 1.0 if tm <= t < ta else 0.0; hiB = 1.0 if t >= ta else 0.0
    halves(img, t, PG, (150, 20, 30), hiA, hiB, t0=-1)
    z = 1.0 + 0.3 * max(0, 1 - t * 4)
    paste(img, trophy(280), cx + 310, AY + 20, 1, z + 0.08 * hiA, 4 * math.sin(t * 3))
    paste(img, big("MUNDIAL", 150, YEL, 12), cx - 120, AY + 40, 1, z * (1 + 0.1 * hiA), -4)
    paste(img, abel(520, gray=False), cx + 200, BY + 20, 1, z * (1 + 0.05 * hiB))
    paste(img, big("ABEL?", 170, WHITE, 12), cx - 200, BY + 60, 1, z * (1 + 0.1 * hiB), 4)
    ou(img, t, -1)
    if t > tc:
        flash(img, t, tc, (255, 40, 40), 180, 0.14)
        pop(img, stamp("CRUEL", 120, RED), cx + 260 + shake(t, tc, 20), 290, t, tc, 0.18, 8)
    FX.credit(img, CRED_ABEL, y=BY + HH / 2 - 30, size=20)


def s1(img, t, T):  # Palmeiras x Toluca 14h Doha, Luan
    p = score("PAL", "TOL", "", "", sz=190)
    d = ImageDraw.Draw(p); d.rounded_rectangle((250, 40, 610, 220), 30, fill=INK); d.text((430, 132), "14H", font=F("anton", 130), fill=YEL, anchor="mm")
    slide(img, p, cx, 560, t, 0.0, -900, 0.3)
    pop(img, chip("INTERCONTINENTAL • DOHA", 54, WHITE, INK), cx, 340, t, 0.1, 0.2, -2)
    tl = wt(1, "luan", 2.5) - 0.3
    if t > tl:
        c = panel(900, 330, (250, 250, 252, 255), 34, (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.text((450, 80), "LUAN", font=F("anton", 110), fill=INK, anchor="mm")
        d.text((450, 175), "BI DA LIBERTADORES NO VERDÃO", font=font("blk", 40), fill=PG, anchor="mm")
        d.text((450, 245), "(2020 E 2021)", font=font("blk", 36), fill=(120, 120, 130), anchor="mm")
        lp, lt = logo("PAL", 90), logo("TOL", 90)
        c.alpha_composite(lp, (40, 30)); c.alpha_composite(lt, (900 - 40 - lt.width, 30))
        slide(img, c, cx, 960, t, tl, 900, 0.3)
        pop(img, chip("AGORA DO OUTRO LADO", 52, WHITE, TOLR), cx, 1170, t, tl + 0.35, 0.2, 3)
    te = wt(1, "escolhe", 3.6) - 0.2
    if t > te:
        flash(img, t, te, (255, 230, 60), 140)
        pop(img, big("ESCOLHE RÁPIDO!", 120, YEL), cx + shake(t, te, 14), 1320, t, te, 0.2, -3)


def dilema(img, t, i, ca, cb, drawA, drawB, tB, tend):
    hiA = 1.0 if t < tB else 0.0
    hiB = 1.0 if tB <= t < tend else 0.0
    halves(img, t, ca, cb, hiA, hiB, 0.0)
    drawA(img, t);
    if t > tB - 0.25: drawB(img, t)
    if not timer(img, t, tend, 2.1): ou(img, t, 0.2)


def s2(img, t, T):  # 4x0 ou 1x0 aos 49
    tB = wt(2, "um", 1.9) - 0.15; tend = S.segs[2][1] - S.segs[2][0] + 0.05
    def A(img, t): paste(img, score("PAL", "TOL", 4, 0), cx + 40, AY + 30, 1, back(min(1, t / 0.3)))
    def B(img, t):
        paste(img, score("PAL", "TOL", 1, 0), cx + 40, BY + 0, 1, back(min(1, (t - tB + 0.25) / 0.3)))
        tg = wt(2, "quarenta", 2.6) - 0.2
        if t > tg: pop(img, chip("GOL AOS 49' DO 2º TEMPO", 52, INK, YEL), cx + 40, BY + 190, t, tg, 0.2, -3)
    dilema(img, t, 2, PG, (40, 40, 50), A, B, tB, tend)
    pop(img, chip("NÍVEL 1 • LEVE", 46, WHITE, INK), cx, 262, t, 0.0, 0.2, -2)


def s3(img, t, T):  # campeão do mundo ou Corinthians na Série B
    tB = wt(3, "ver", 1.6) - 0.15; tend = S.segs[3][1] - S.segs[3][0] + 0.05
    def A(img, t):
        paste(img, trophy(300), cx + 220, AY + 20, 1, back(min(1, t / 0.3)))
        paste(img, big("CAMPEÃO", 120, YEL), cx - 130, AY - 10, 1, back(min(1, t / 0.3)), -3)
        paste(img, big("DO MUNDO", 100, WHITE), cx - 130, AY + 110, 1, back(min(1, t / 0.3)), -3)
    def B(img, t):
        u = ease(min(1, max(0, t - tB) / 0.9))
        co = logo("COR", 230)
        if t > tB + 0.5: co = Image.merge("RGBA", (*co.convert("L").convert("RGB").split(), co.split()[3]))
        paste(img, co, cx + 230, BY - 70 + 130 * u, 1, 1.0, -12 * u)
        tb = wt(3, "serie", 2.6) - 0.2
        if t > tb: pop(img, stamp("SÉRIE B", 130, RED), cx - 140 + shake(t, tb, 16), BY + 20, t, tb, 0.2, -6)
        if t > tb: emo(img, "chorando_rindo", cx + 360, BY + 170, t, tb + 0.15, 140)
    dilema(img, t, 3, PG, (40, 40, 46), A, B, tB, tend)
    pop(img, chip("NÍVEL 2 • PROVOCAÇÃO", 46, WHITE, INK), cx, 262, t, 0.0, 0.2, 2)


def s4(img, t, T):  # a cruel: PSG + Abel vai x perde + Abel fica
    tB = wt(4, "perder", 3.3) - 0.15; tend = S.segs[4][1] - S.segs[4][0] + 0.05
    def A(img, t):
        paste(img, logo("PSG", 170), cx - 340, AY + 120, 1, back(min(1, t / 0.3)))
        paste(img, trophy(230), cx - 120, AY + 60, 1, back(min(1, (t - 0.1) / 0.3)) if t > 0.1 else 0)
        tg = wt(4, "abel", 2.2) - 0.2
        if t > tg:
            off = 50 * ease(min(1, (t - tg) / 1.5))      # Abel "indo embora" para a direita
            paste(img, abel(470), cx + 230 + off, AY + 30, 1, 1.0)
            pop(img, chip("TCHAU, ABEL", 54, WHITE, RED), cx + 130, AY + 220, t, tg + 0.15, 0.2, -5)
            emo(img, "chorando", cx + 30, AY - 150, t, tg + 0.3, 130)
    def B(img, t):
        pop(img, stamp("PERDE A FINAL", 72, RED), cx - 150, BY - 60, t, tB, 0.2, -5)
        tf = wt(4, "ficar", 4.5) - 0.25
        if t > tf:
            paste(img, abel(470), cx + 250, BY + 30, 1, back(min(1, (t - tf) / 0.25)))
            pop(img, chip("ABEL FICA", 62, INK, YEL), cx - 170, BY + 120, t, tf + 0.1, 0.2, 4)
    dilema(img, t, 4, (20, 40, 110), (110, 20, 30), A, B, tB, tend)
    pop(img, chip("NÍVEL 3 • CRUEL", 46, WHITE, RED), cx, 262, t, 0.0, 0.2, -2)
    if t > tend: emo(img, "explodindo", 860, 330, t, tend, 130)
    FX.credit(img, CRED_ABEL, y=BY + HH / 2 - 30, size=20)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 700, T, (180, 255, 200), 14, 40))
    pop(img, big("A OU B?", 210, YEL), cx, 420, t, 0.0, 0.25, -2)
    pop(img, chip("NA ÚLTIMA • E POR QUÊ", 56, WHITE, INK), cx, 600, t, 0.15, 0.2, 2)
    p = panel(900, 240, (255, 255, 255, 255), 30, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.ellipse((30, 60, 140, 170), fill=(200, 200, 205)); txt_ = "B, porque o Abel é…"
    n = int(len(txt_) * min(1, max(0, t - 0.4) / 1.0)); d.text((170, 120), txt_[:n] + ("|" if int(t * 4) % 2 else ""), font=font("blk", 56), fill=INK, anchor="lm")
    pop(img, p, cx, 900, t, 0.3, 0.25)
    pop(img, logo("PAL", 200), cx, 1200, t, 0.5, 0.25)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1, s2, s3, s4, s_end]
PAL = ["blk", "night", "pal", "dark", "night", "pal"]
S = Short("/home/claude/q12", NEWS, SC, "VOCÊ PREFERE? • PALMEIRENSE", PAL, "Galactic_Rap", 12.0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    s = S.segs
    tc = wt(0, "cruel", 1.0) - 0.05
    ev = [("whoosh_boom", 0.0, 0.3), ("pop_1", 0.05, 0.3), ("tambor_impacto", tc - _SE.pico("tambor_impacto"), 0.8), ("glitch_1", tc, 0.3), ("whoosh_1", 1.30 - _SE.pico("whoosh_1"), 0.35),
          ("ding", wt(0, "mundial", 1.9) - 0.1, 0.18), ("buzzer", wt(0, "abel", 2.6) - 0.1, 0.15)]
    ev += [("swish_1", s[1][0], 0.3), ("apito_curto", s[1][0] + 0.15, 0.2), ("swish_1", s[1][0] + wt(1, "luan", 2.5) - 0.3, 0.3),
           ("pop_1", s[1][0] + wt(1, "luan", 2.5) + 0.05, 0.25), ("tambor_impacto", s[1][0] + wt(1, "escolhe", 3.6) - 0.2, 0.4)]
    for i, (wA, wB) in ((2, ("ganhar", "um")), (3, ("ser", "ver")), (4, ("ganhar", "perder"))):
        a = s[i][0]; tend = s[i][1] + 0.05
        ev += [("whoosh_2", a, 0.3), ("swish_1", a + 0.06, 0.25), ("pop_1", a + wt(i, wB, 1.9) - 0.15, 0.3)]
        ev += [("tique", tend + k * 0.7, 0.45) for k in range(3)] + [("ding", tend + 2.1, 0.2)]
    ev += [("chute_bola_1", s[2][0] + 0.3, 0.2), ("torcida_comemora", s[2][0] + 0.4, 0.12), ("torcida_grita_gol", s[2][0] + wt(2, "quarenta", 2.6) - 0.2, 0.15)]
    ev += [("tambor_impacto", s[3][0] + wt(3, "serie", 2.6) - 0.2, 0.4), ("torcida_aww", s[3][0] + wt(3, "serie", 2.6), 0.12)]
    ev += [("riser", s[4][0] + wt(4, "abel", 2.2) - _SE.pico("riser"), 0.12), ("buzzer", s[4][0] + wt(4, "perder", 3.3) - 0.15, 0.15),
           ("coracao_rapido", s[4][1], 0.25), ("pop_1", s[4][0] + wt(4, "ficar", 4.5) - 0.15, 0.3)]
    ev += [("whoosh_boom", s[5][0] - _SE.pico("whoosh_boom") + 0.1, 0.45), ("digitando", s[5][0] + 0.4, 0.2), ("ding", s[5][0] + 0.5, 0.15)]
    main(S, extra=ev)
