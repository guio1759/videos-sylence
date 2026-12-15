"""QUA 16/12 12:30 — VOCÊ PREFERE? edição final do Intercontinental (PSG x Mamelodi Sundowns, 13h de Brasília, Ahmad bin Ali, Doha).
Fontes: beIN Sports e ESPN (data/hora da final); Revista Oeste/UOL (Palmeiras 0x0 Mamelodi, 4x5 nos pênaltis, 12/12);
Terra/Gávea News 14/12 e Band 04/12 (Botafogo pede ~€20 mi por Danilo, cria da base do Palmeiras); PSG campeão do Intercontinental 2025 (Band, InfoMoney)."""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/qua16")
from extra import *
sys.modules.pop("scripts", None)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji, fotofx as FX
from fonts import F
import gfx as _G, os, json as _j
_G.PALETTE["blk"] = ((24, 24, 28), (6, 6, 8))
_G.PALETTE["pal"] = ((20, 120, 70), (4, 40, 22))
_G.PALETTE["mam"] = ((150, 120, 10), (20, 16, 4))
YEL = (255, 222, 40); PG = (16, 128, 66); MAMY = (230, 190, 20); PSGB = (20, 40, 110); BOTB = (40, 40, 46)
DAN = "/home/claude/fotos_dl/danilo.jpg"; HAS_DAN = os.path.exists(DAN) and os.path.getsize(DAN) > 5000
CRED_DAN = "Foto: Bryan Berlin / Wikimedia Commons, CC BY-SA 4.0"

import inspect as _ins, textwrap as _tw
_src = _tw.dedent(_ins.getsource(Short.caption)).replace("sp = 22", "sp = 36")
_ns = {}; exec(_src, globals(), _ns); Short.caption = _ns["caption"]


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=12, fn="anton"): return text_el(s, F(fn, size), col, st)


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def emo(img, name, x, y, t, t0, sz=150):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def grayify(im): return Image.merge("RGBA", (*im.convert("L").convert("RGB").split(), im.split()[3]))


@functools.lru_cache(1)
def danilo(h=430):
    im = Image.open(DAN).convert("RGB"); w0, h0 = im.size
    s = min(w0, int(h0 * 0.8)); im = im.crop(((w0 - s) // 2, 0, (w0 + s) // 2, s)).resize((h, h), Image.LANCZOS)
    m = Image.new("L", (h, h), 0); ImageDraw.Draw(m).ellipse((0, 0, h - 1, h - 1), fill=255)
    out = Image.new("RGBA", (h + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(out); d.ellipse((0, 0, h + 15, h + 15), fill=WHITE)
    out.paste(im, (8, 8), m); return out


def clock(sec, sz=200, col=WHITE):
    mm, ss = divmod(max(0, int(sec)), 60)
    p = panel(int(sz * 3.1), int(sz * 1.35), (10, 10, 14, 240), 30, (255, 80, 80, 200)); d = ImageDraw.Draw(p)
    d.text((p.width / 2, p.height / 2), f"{mm:02d}:{ss:02d}", font=F("anton", sz), fill=col, anchor="mm")
    return p


AY, BY, HH = 640, 1170, 480


def halves(img, t, ca, cb, hiA=0.0, hiB=0.0, t0=0.0):
    for k, (c, y, hi) in enumerate(((ca, AY, hiA), (cb, BY, hiB))):
        p = panel(1000, HH, c + (255,), 44, (255, 255, 255, 90 + int(160 * hi)))
        u = ease(min(1, max(0, t - t0 - 0.06 * k) / 0.25)); dx = (1 - u) * (1200 if k else -1200)
        paste(img, p, cx + dx, y, 1, 1.0 + 0.03 * hi)
        b = Image.new("RGBA", (140, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
        d.ellipse((5, 5, 135, 135), fill=WHITE, outline=INK, width=6); d.text((70, 73), "AB"[k], font=F("anton", 92), fill=c, anchor="mm")
        paste(img, b, 105 + dx, y - HH / 2 + 55, 1, 1.0 + 0.15 * hi)


def ou(img, t, t0=0.0):
    if t < t0: return
    p = Image.new("RGBA", (190, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.ellipse((6, 6, 184, 184), fill=YEL, outline=INK, width=8); d.text((95, 99), "OU", font=F("anton", 84), fill=INK, anchor="mm")
    paste(img, p, cx, (AY + BY) / 2, 1, back(min(1, (t - t0) / 0.25)), 6 * math.sin(t * 7))


def timer(img, t, t0, dur):
    if t < t0: return False
    u = min(1, (t - t0) / dur); n = max(1, 3 - int((t - t0) / (dur / 3)))
    p = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.ellipse((8, 8, 212, 212), fill=INK, outline=WHITE, width=6)
    d.arc((18, 18, 202, 202), -90, -90 + 360 * (1 - u), fill=RED if n == 1 else YEL, width=18)
    d.text((110, 115), str(n) if u < 1 else "!", font=F("anton", 116), fill=WHITE, anchor="mm")
    k = (t - t0) % (dur / 3); paste(img, p, cx, (AY + BY) / 2, 1, 1.0 + 0.12 * max(0, 1 - k * 6))
    return True


def dilema(img, t, i, ca, cb, A, B, tB, tend, lvl, lcol):
    hiA = 1.0 if t < tB else 0.0; hiB = 1.0 if tB <= t < tend else 0.0
    halves(img, t, ca, cb, hiA, hiB)
    A(img, t)
    if t > tB - 0.25: B(img, t)
    if not timer(img, t, tend, 2.1): ou(img, t, 0.2)
    pop(img, chip(lvl, 46, WHITE, lcol), cx, 300, t, 0.0, 0.2, -2)


# ---------------- cenas ----------------
def s0(img, t, T):  # o carrasco joga a final em meia hora (1º frame: relógio + escudo do Mamelodi)
    tf = wt(0, "final", 1.5) - 0.08; tm = wt(0, "meia", 2.2) - 0.1
    img.alpha_composite(rays(W, H, cx, 820, T, (255, 220, 120), 14, 45))
    z = 1.0 + 0.4 * max(0, 1 - t * 4)
    lg = logo("MAM", 380)
    paste(img, lg, cx + shake(t, tf, 22), 800, 1, z * (1.0 + (0.12 * max(0, 1 - (t - tf) * 5) if t > tf else 0)))
    pop(img, big("O CARRASCO", 150, YEL, 14), cx, 400, t, -1, 0.2, -3)
    if t > tf:
        flash(img, t, tf, (255, 240, 180), 200, 0.14)
        pop(img, chip("NA FINAL DO MUNDO", 66, INK, YEL), cx, 1080, t, tf, 0.18, 3)
        paste(img, grayify(logo("PAL", 140)), 170, 600, 1, 1.0, -8)
        pop(img, stamp("ELIMINOU", 46, RED), 170, 700, t, tf + 0.1, 0.18, -8)
    if t > tm:
        pop(img, clock(1800 - (t - tm) * 1.0, 130, YEL), cx, 1320, t, tm, 0.2)


def s1(img, t, T):  # escolhe rápido: 3 dilemas, o último dói
    pop(img, big("ESCOLHE RÁPIDO", 120, WHITE, 12), cx, 420, t, 0.0, 0.2, -2)
    for k, (s_, c) in enumerate((("1 • LEVE", PG), ("2 • TRETA", (230, 140, 20)), ("3 • DÓI", RED))):
        tk = 0.6 + 0.35 * k
        if t > tk:
            slide(img, chip(s_, 70, WHITE, c), cx, 680 + 190 * k, t, tk, -900 if k % 2 == 0 else 900, 0.25)
    td = wt(1, "doi", 2.5) - 0.1
    if t > td:
        emo(img, "caveira", 860, 1060, t, td, 150)
        pop(img, stamp("CRUEL", 90, RED), cx + 240 + shake(t, td, 14), 1270, t, td, 0.18, 8)


def s2(img, t, T):  # Danilo por €20 mi ou base
    tB = wt(2, "guardar", 2.4) - 0.15; tend = S.segs[2][1] - S.segs[2][0] + 0.05
    def A(img, t):
        u = back(min(1, t / 0.3))
        if HAS_DAN:
            paste(img, danilo(330), cx - 250, AY + 30, 1, u)
            FX.credit(img, CRED_DAN, y=AY + HH / 2 - 26, size=18)
        else:
            paste(img, big("DANILO", 120, WHITE), cx - 230, AY - 20, 1, u, -3)
        paste(img, logo("BOT", 120), cx + 80, AY - 60, 1, u)
        paste(img, big("→", 110, WHITE, 6), cx + 200, AY - 60, 1, u)
        paste(img, logo("PAL", 120), cx + 330, AY - 60, 1, u)
        te = wt(2, "vinte", 1.3) - 0.15
        if t > te: pop(img, big("€20 MI", 140, YEL, 10), cx + 210, AY + 110, t, te, 0.2, -4)
    def B(img, t):
        u = back(min(1, (t - tB + 0.25) / 0.3))
        paste(img, logo("PAL", 210), cx - 260, BY + 10, 1, u)
        paste(img, big("APOSTAR", 110, WHITE), cx + 150, BY - 70, 1, u, 3)
        paste(img, big("NA BASE", 110, YEL), cx + 150, BY + 60, 1, u, 3)
        tb = wt(2, "base", 3.4) - 0.1
        if t > tb: emo(img, "dinheiro", cx + 400, BY - 160, t, tb, 120)
    dilema(img, t, 2, PG, BOTB, A, B, tB, tend, "1/3 • LEVE", PG)


def s3(img, t, T):  # tetra + cair pro Mamelodi x perder Liberta + ganhar Intercontinental
    tB = wt(3, "perder", 2.4) - 0.15; tend = S.segs[3][1] - S.segs[3][0] + 0.05
    def A(img, t):
        u = back(min(1, t / 0.3))
        paste(img, trophy(230), cx - 330, AY + 10, 1, u, 4 * math.sin(t * 3))
        paste(img, big("TETRA DA", 96, YEL), cx + 90, AY - 90, 1, u, -3)
        paste(img, big("LIBERTA", 120, YEL), cx + 90, AY + 20, 1, u, -3)
        tc = wt(3, "cair", 1.2) - 0.1
        if t > tc:
            paste(img, logo("MAM", 110), cx + 300, AY + 150, 1, back(min(1, (t - tc) / 0.25)))
            pop(img, chip("E CAI PRO MAMELODI", 40, WHITE, RED), cx - 10, AY + 160, t, tc, 0.2, 3)
    def B(img, t):
        u = back(min(1, (t - tB + 0.25) / 0.3))
        paste(img, grayify(trophy(150)), cx - 360, BY - 80, 1, u)
        paste(img, logo("EST", 100), cx - 360, BY + 140, 1, u)
        pop(img, stamp("PERDE", 54, RED), cx - 360, BY + 40, t, tB, 0.2, -8)
        tg = wt(3, "ganhar", 3.4) - 0.1
        if t > tg:
            img.alpha_composite(rays(W, H, cx + 170, BY, T, (180, 220, 255), 12, 40))
            paste(img, trophy(240, (210, 220, 235)), cx + 330, BY + 10, 1, back(min(1, (t - tg) / 0.3)))
            paste(img, big("GANHA O", 80, WHITE), cx + 20, BY - 60, 1, back(min(1, (t - tg) / 0.3)), 3)
            paste(img, big("MUNDO", 120, (190, 220, 255)), cx + 20, BY + 50, 1, back(min(1, (t - tg) / 0.3)), 3)
    dilema(img, t, 3, PG, (30, 60, 120), A, B, tB, tend, "2/3 • TRETA", (230, 140, 20))


def s4(img, t, T):  # a que dói: Mamelodi campeão do mundo ou PSG bi
    tB = wt(4, "psg", 2.6) - 0.15; tend = S.segs[4][1] - S.segs[4][0] + 0.05
    def A(img, t):
        tm = wt(4, "mamelodi", 1.0) - 0.15
        if t > tm:
            u = back(min(1, (t - tm) / 0.3))
            paste(img, logo("MAM", 240), cx - 270, AY + 20, 1, u)
            paste(img, big("CAMPEÃO", 110, YEL), cx + 150, AY - 50, 1, u, -3)
            paste(img, big("DO MUNDO", 90, WHITE), cx + 150, AY + 60, 1, u, -3)
            pop(img, chip("QUEM TE ELIMINOU", 40, WHITE, INK), cx + 150, AY + 170, t, tm + 0.3, 0.2, 2)
    def B(img, t):
        u = back(min(1, (t - tB + 0.25) / 0.3))
        paste(img, logo("PSG", 230), cx - 270, BY + 10, 1, u)
        paste(img, big("PSG", 110, WHITE), cx + 150, BY - 60, 1, u, 3)
        paste(img, big("BICAMPEÃO", 100, (120, 170, 255)), cx + 150, BY + 50, 1, u, 3)
        pop(img, chip("O CARRASCO PERDE", 40, INK, YEL), cx + 150, BY + 165, t, tB + 0.3, 0.2, -2)
    dilema(img, t, 4, (120, 96, 8), PSGB, A, B, tB, tend, "3/3 • A QUE DÓI", RED)
    if t > tend: emo(img, "explodindo", 900, 400, t, tend, 130)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 700, T, (180, 255, 200), 14, 40))
    pop(img, big("A OU B?", 210, YEL), cx, 430, t, 0.0, 0.25, -2)
    pop(img, chip("NA ÚLTIMA • ANTES DO APITO", 54, WHITE, INK), cx, 620, t, 0.15, 0.2, 2)
    p = panel(900, 220, (255, 255, 255, 255), 30, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.ellipse((30, 55, 140, 165), fill=(200, 200, 205)); tx = "A, porque perder pro campeão…"
    n = int(len(tx) * min(1, max(0, t - 0.4) / 1.1)); d.text((165, 110), tx[:n] + ("|" if int(t * 4) % 2 else ""), font=font("blk", 46), fill=INK, anchor="lm")
    pop(img, p, cx, 900, t, 0.3, 0.25)
    paste(img, logo("MAM", 170), cx - 200, 1200, 1, back(min(1, (t - 0.5) / 0.25)) if t > 0.5 else 0)
    paste(img, big("x", 90, WHITE, 6), cx, 1200, 1, 1.0 if t > 0.5 else 0)
    paste(img, logo("PSG", 170), cx + 200, 1200, 1, back(min(1, (t - 0.6) / 0.25)) if t > 0.6 else 0)
    pop(img, chip("13H • HOJE", 48, INK, YEL), cx, 1340, t, 0.7, 0.2)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1, s2, s3, s4, s_end]
PAL = ["mam", "blk", "night", "dark", "night", "pal"]
S = Short("/home/claude/qua16", NEWS, SC, "VOCÊ PREFERE? • DIA DE FINAL", PAL, "Hustle", 8.0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    s = S.segs
    tf = wt(0, "final", 1.5) - 0.08
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.05, 0.5), ("glitch_1", tf, 0.3), ("carimbo", tf + 0.1, 0.35),
          ("riser", tf - _SE.pico("riser"), 0.1), ("tique", s[0][0] + wt(0, "meia", 2.2), 0.4), ("tique", s[0][0] + wt(0, "meia", 2.2) + 0.5, 0.4)]
    ev += [("pop_1", s[1][0] + 0.02, 0.3)] + [("swish_1", s[1][0] + 0.6 + 0.35 * k, 0.3) for k in range(3)]
    ev += [("carimbo", s[1][0] + wt(1, "doi", 2.5) - 0.1, 0.4), ("buzzer", s[1][0] + wt(1, "doi", 2.5) - 0.05, 0.12)]
    for i, wB in ((2, "guardar"), (3, "perder"), (4, "psg")):
        a = s[i][0]; tend = s[i][1] + 0.05
        ev += [("whoosh_2", a, 0.3), ("swish_1", a + 0.06, 0.25), ("pop_1", a + wt(i, wB, 2.0) - 0.15, 0.3)]
        ev += [("tique", tend + k * 0.7, 0.45) for k in range(3)] + [("ding", tend + 2.1, 0.2)]
    ev += [("tambor_impacto", s[2][0] + wt(2, "vinte", 1.3) - 0.15, 0.35), ("camera_click", s[2][0] + 0.2, 0.2)]
    ev += [("tambor_impacto", s[3][0] + wt(3, "tetra", 0.5) - 0.05, 0.4), ("swish_1", s[3][0] + 1.4, 0.4), ("pop_1", s[3][0] + 2.3, 0.45), ("carimbo", s[3][0] + wt(3, "perder", 2.4) - 0.1, 0.4), ("buzzer", s[3][0] + wt(3, "cair", 1.2) - 0.1, 0.12), ("torcida_comemora", s[3][0] + wt(3, "ganhar", 3.4) - 0.1, 0.12)]
    ev += [("riser", s[4][0] + wt(4, "psg", 2.6) - _SE.pico("riser"), 0.12), ("tambor_impacto", s[4][0] + wt(4, "mamelodi", 1.0) - 0.15, 0.4),
           ("coracao_rapido", s[4][1], 0.25)]
    ev += [("whoosh_boom", s[5][0] - _SE.pico("whoosh_boom") + 0.1, 0.45), ("digitando", s[5][0] + 0.4, 0.2), ("apito_curto", s[5][0] + 0.8, 0.2)]
    main(S, extra=ev)
