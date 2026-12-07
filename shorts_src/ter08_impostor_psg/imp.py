"""TER 08/12 12:30 — quadro "Qual desses NUNCA jogou no ___?" (impostor): PSG, possível rival do Palmeiras na final do Intercontinental (16/12, Catar).
Carreiras: en.wikipedia (infobox) de cada jogador; Vampeta no PSG em 2001 (Wikipedia, 11v11, topmercato). Final PSG x vencedor da Challenger: FIFA (inside.fifa.com)."""
import sys; sys.path.insert(0, "/home/claude/ter08")
from extra import *
sys.path.insert(0, "/home/claude/ter08"); sys.modules.pop("scripts", None)
from scripts import QUIZ
import json as _j
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["psg"] = ((10, 50, 110), (2, 10, 34))
_G.PALETTE["psgred"] = ((150, 16, 34), (30, 4, 10))
_G.PALETTE["imp"] = ((70, 10, 16), (10, 4, 8))
_G.PALETTE["pal"] = ((24, 130, 76), (4, 40, 22))
_G._grad.cache_clear()
D = "/home/claude/ter08/img/"
NAVY = (10, 45, 105); PRED = (218, 41, 28); YEL = (255, 222, 40)
CRED = _j.load(open(D + "creditos.json")) if os.path.exists(D + "creditos.json") else {}
FOCUS = {"kaka": (0.5, 0.3, 0.75), "rc": (0.70, 0.115, 0.36), "rivaldo": (0.52, 0.66, 0.78), "vampeta": (0.5, 0.36, 0.9)}


def emo(img, name, x, y, t, t0, sz=180):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


@functools.lru_cache(16)
def face(k, sz):
    p = D + k + ".jpg"
    if not os.path.exists(p): return person(sz, (200, 200, 210))
    im = Image.open(p).convert("RGB"); w, h = im.size; fx, fy, fr = FOCUS.get(k, (0.5, 0.3, 0.7))
    s = int(min(w, h) * fr)
    x0 = int(min(max(0, fx * w - s / 2), w - s)); y0 = int(min(max(0, fy * h - s / 2), h - s))
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((sz, sz), Image.LANCZOS)
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255)
    o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    ImageDraw.Draw(o).ellipse((0, 0, sz - 1, sz - 1), outline=WHITE, width=10); return o


def credit_of(k):
    c = CRED.get(k)
    if not c: return ""
    return f"Foto: {c[2][:34]} / Wikimedia Commons, {c[1]}"


def card(name, state=None, w=440, h=320):
    fill = {None: (12, 24, 52, 245), "ok": (12, 50, 110, 250), "imp": (200, 20, 30, 255)}[state]
    border = {None: (255, 255, 255, 120), "ok": (120, 170, 255, 255), "imp": (255, 255, 255, 255)}[state]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=fill, outline=border, width=8)
    p = person(150, (90, 100, 130) if state != "imp" else (255, 170, 170)); im.alpha_composite(p, (int(w / 2 - p.width / 2), 22))
    parts = name.split("|")
    for k, s in enumerate(parts):
        fs = 74 if k == 0 else 46
        f = F("anton", fs)
        while f.getlength(s) > w - 40: fs -= 4; f = F("anton", fs)
        d.text((w / 2, 212 + k * 62 - (18 if len(parts) > 1 else 0)), s, font=f, fill=WHITE if k == 0 else (210, 215, 225), anchor="mm", stroke_width=4, stroke_fill=INK)
    if state == "ok":
        c = check(86, True); im.alpha_composite(c, (w - 100, 14))
        g = logo("PSG", 84); im.alpha_composite(g, (16, 16))
    if state == "imp":
        c = check(96, False); im.alpha_composite(c, (w - 110, 12))
    return im


POS = [(cx - 240, 800), (cx + 240, 800), (cx - 240, 1150), (cx + 240, 1150)]
ROUNDS = [  # (seg pergunta, cartas, impostor, foto, nível, cor)
    (2, ["NEYMAR", "RONALDINHO", "KAKÁ", "THIAGO|SILVA"], 2, "kaka", "FÁCIL", GREEN),
    (4, ["ROBERTO|CARLOS", "LUCAS|MOURA", "DANI|ALVES", "MAXWELL"], 0, "rc", "MÉDIO", AMB),
    (6, ["RAÍ", "VAMPETA", "BERALDO", "RIVALDO"], 3, "rivaldo", "SÓ RAIZ", RED),
]


def pills(img, k, t):
    for j in range(3):
        on = j == k; done = j < k
        col = (YEL if on else ((60, 200, 120) if done else (40, 50, 80)))
        el = chip(("✓ " if done else "") + f"RODADA {j + 1}", 40, INK if (on or done) else (180, 185, 200), col)
        pop(img, el, cx - 330 + 330 * j, 290, t, 0.05 * j, 0.2)


def header(img, k, lvl, col, t):
    pills(img, k, t)
    pop(img, txt("NUNCA JOGOU NO", 76, WHITE, 8), cx - 90, 435, t, 0.1, 0.25, 0)
    pop(img, logo("PSG", 140), cx + 345, 435, t, 0.2, 0.3, 6)
    pop(img, chip(lvl, 46, INK if col in (GREEN, AMB) else WHITE, col), cx, 560, t, 0.25, 0.25, -3)


def grid(img, names, t, t0, states=None, shk=None, alpha=1.0):
    for j, nm in enumerate(names):
        st = states[j] if states else None
        x, y = POS[j]
        dx = shake(t, shk[0], 22, 0.6) if (shk and j == shk[1]) else 0
        if t0 is None: paste(img, card(nm, st), x + dx, y, alpha, 1.0, (-2, 2, 2, -2)[j])
        else: pop(img, card(nm, st), x + dx, y, t, t0 + 0.2 * j, 0.25, (-2, 2, 2, -2)[j])


def ring(sz, frac, n):
    sz = int(sz); im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((8, 8, sz - 8, sz - 8), fill=(15, 18, 26, 235), outline=(70, 70, 80), width=14)
    col = GREEN if n == 3 else (AMB if n == 2 else RED)
    d.arc((8, 8, sz - 8, sz - 8), -90, -90 + 360 * frac, fill=col, width=14)
    d.text((sz / 2, sz / 2), str(n), font=font("blk", int(sz * 0.5)), fill=WHITE, anchor="mm"); return im


# ---------- cenas ----------
def s0(img, t, T):  # gancho: escudo do PSG gigante + "NUNCA"
    sc = 1.6 - 0.6 * ease(min(1, t / 0.3))
    img.alpha_composite(rays(W, H, cx, 700, T, (120, 160, 255), 16, 50))
    paste(img, logo("PSG", 560), cx + shake(t, 0.35, 20, 0.3), 700, 1, sc, -3)
    paste(img, text_el("UM DESSES", F("anton", 110), WHITE, 10), cx, 300, 1, 1.0 + 0.1 * max(0, 1 - t * 5), -2)
    tn = min(0.4, wt(0, "nunca", 0.9) - 0.1)
    if t > tn:
        flash(img, t, tn, (255, 40, 40), 170)
        # faixa vermelha atravessando o escudo
        u = ease(min(1, (t - tn) / 0.18))
        band = Image.new("RGBA", (int(W * 1.4 * u) + 2, 190), PRED + (240,)); d = ImageDraw.Draw(band)
        if u > 0.6: d.text((band.width / 2, 95), "NUNCA JOGOU AQUI", font=F("anton", 120), fill=WHITE, anchor="mm")
        paste(img, band, cx, 720, 1, 1.0, -12)
    tc = wt(0, "craques", 0.5)
    for j in range(4):
        x = 150 + j * 260; tj = 0.5 + 0.1 * j
        if t > tj:
            el = person(230, (160, 170, 200)); d = ImageDraw.Draw(el)
            d.text((el.width / 2, el.height * 0.42), "?", font=F("anton", 120), fill=INK, anchor="mm")
            pop(img, el, x, 1230, t, tj, 0.2, (j % 2) * 8 - 4)
    emo(img, "olhos", 900, 1000, t, 1.2, 140)


def s1(img, t, T):  # contexto: PSG pode pegar o Palmeiras na final, no Catar
    img.alpha_composite(rays(W, H, cx, 760, T, (255, 220, 140), 14, 50))
    pop(img, chip("FINAL • 16/12 • CATAR", 56, INK, YEL), cx, 360, t, 0.0, 0.25, -2)
    pop(img, logo("PSG", 290), cx - 240, 720, t, 0.05, 0.3, -5)
    pop(img, txt("x", 120, WHITE, 10), cx, 720, t, 0.3, 0.2)
    tp = wt(1, "palmeiras", 0.9) - 0.15
    pop(img, logo("PAL", 290), cx + 240, 720, t, tp, 0.3, 5)
    pop(img, chip("SE O VERDÃO PASSAR DE TOLUCA E SUNDOWNS", 36, WHITE, INK), cx, 960, t, tp + 0.2, 0.25, 2)
    tv = wt(1, "valendo", 2.6) - 0.12
    if t > tv:
        flash(img, t, tv)
        pop(img, stamp("VALENDO!", 120, GREEN), cx, 1200, t, tv, 0.25, -5)


def make_round(k, r):
    i, names, imp, ph, lvl, col = r

    def sq(img, t, T):
        header(img, k, lvl, col, t)
        grid(img, names, t, 0.3)
        g0 = S.segs[i][1] - S.segs[i][0]; g1 = S.segs[i + 1][0] - S.segs[i][0]
        if t > g0 - 0.3:
            pop(img, chip("QUEM É O IMPOSTOR?", 50, WHITE, RED), cx, 1400, t, g0 - 0.3, 0.25, -2)
        if t > g0:
            u = min(1, (t - g0) / (g1 - g0)); n = 3 - min(2, int(u * 3))
            paste(img, ring(200, 1 - u, n), cx, 1560, 1, 1.0 + 0.08 * max(0, 1 - ((u * 3) % 1) * 4))

    def sa(img, t, T):
        header(img, k, lvl, col, 9)
        flash(img, t, 0.0, (255, 30, 30), 170, 0.15)
        st = ["ok"] * 4; st[imp] = "imp"
        tp = 0.55
        if t < tp: grid(img, names, t, None, st, (0.0, imp))
        else:
            grid(img, names, t, None, st, None, alpha=0.35)
            img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(120 * min(1, (t - tp) / 0.2)))))
            pop(img, face(ph, 500), cx, 860, t, tp, 0.3, -3)
            pop(img, stamp("IMPOSTOR!", 100, RED), cx, 1170, t, tp + 0.15, 0.25, -6)
            pop(img, chip("NUNCA JOGOU NO PSG", 46, WHITE, INK), cx, 1310, t, tp + 0.3, 0.25, 2)
            c = credit_of(ph)
            if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, 1130 - 520 + 40, 0.9)
            if k == 2:
                pop(img, logo("PAL", 150), cx + 230, 1020, t, tp + 0.3, 0.25, 8)
                pop(img, chip("PALMEIRAS 1994–96", 44, WHITE, (20, 130, 70)), cx, 1420, t, tp + 0.5, 0.25, -2)
    return sq, sa


def s_twist(img, t, T):  # Vampeta, ídolo do Corinthians, jogou no PSG em 2001
    img.alpha_composite(rays(W, H, cx, 820, T, (120, 160, 255), 14, 60))
    pop(img, txt("PRESTA ATENÇÃO", 70, YEL, 8), cx, 320, t, 0.0, 0.2, -2)
    tv = min(0.2, wt(8, "vampeta", 0.9) - 0.15)
    if t > tv:
        flash(img, t, tv)
        pop(img, face("vampeta", 520), cx, 790, t, tv, 0.3, 3)
        c = credit_of("vampeta")
        if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, 1080, 0.9)
    tc = wt(8, "corinthians", 1.8) - 0.15
    if t > tc:
        pop(img, logo("COR", 170), cx - 250, 1000, t, tc, 0.3, -8)
        emo(img, "chorando_rindo", cx + 260, 560, t, tc + 0.2, 150)
    ty = wt(8, "dois", 2.8) - 0.15
    if t > ty:
        flash(img, t, ty, (255, 255, 255), 150)
        pop(img, logo("PSG", 170), cx + 250, 1000, t, ty, 0.3, 8)
        pop(img, stamp("PSG 2001", 120, PRED), cx + shake(t, ty, 14, 0.3), 1250, t, ty + 0.05, 0.25, -5)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 45))
    pop(img, txt("QUANTOS VOCÊ", 110, WHITE, 12), cx, 400, t, 0.0, 0.25, -2)
    pop(img, txt("ACERTOU?", 150, AMB, 14), cx, 560, t, 0.1, 0.25, 2)
    for j in range(4): pop(img, chip(str(j), 110, INK if j < 3 else WHITE, WHITE if j < 3 else GREEN), cx - 330 + 220 * j, 800, t, 0.3 + 0.12 * j, 0.25, (j % 2) * 6 - 3)
    tm = wt(9, "marca", 2.0) - 0.15
    pop(img, chip("MARCA UM CORINTIANO", 58, WHITE, INK), cx - 70, 1060, t, tm, 0.25, -3)
    pop(img, logo("COR", 140), cx + 400, 1060, t, tm + 0.1, 0.25, 8)
    emo(img, "rindo", cx, 1250, t, tm + 0.2, 150)
    if T > S.total - 3.2:
        cr = [credit_of(k).replace("Foto: ", "").replace(" / Wikimedia Commons", "") for k in ("kaka", "rc", "rivaldo", "vampeta")]
        cr = [c for c in cr if c]
        paste(img, text_el("Fotos (Wikimedia Commons): " + " • ".join(cr[:2]), font("sb", 20), (235, 235, 235), 3), W / 2, H - 236, 0.85)
        paste(img, text_el(" • ".join(cr[2:]), font("sb", 20), (235, 235, 235), 3), W / 2, H - 208, 0.85)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1]
for k, r in enumerate(ROUNDS): SC += list(make_round(k, r))
SC += [s_twist, s_end]
PAL = ["psg", "psgred", "psg", "imp", "psg", "imp", "pal", "imp", "psg", "psgred"]
S = Short("/home/claude/ter08", QUIZ, SC, "QUIZ • O IMPOSTOR", PAL, "Night_of_Chaos", 0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    tn = min(0.4, wt(0, "nunca", 0.9) - 0.1)
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", tn - _SE.pico("tambor_impacto"), 0.45), ("glitch_1", tn, 0.25)]
    ev += [("pop_1", 0.5 + 0.1 * j, 0.12) for j in range(4)]
    s = S.segs
    ev += [("pop_1", s[1][0] + wt(1, "palmeiras", 0.9) - 0.15, 0.25), ("tambor_impacto", s[1][0] + wt(1, "valendo", 2.6) - 0.12, 0.3)]
    for k, r in enumerate(ROUNDS):
        i = r[0]; s0_ = s[i][0]
        for j in range(4): ev.append(("whoosh_3", s0_ + 0.3 + 0.2 * j, 0.08))
        g0 = s[i][1]; g1 = s[i + 1][0]
        ev.append(("pop_1", g0 - 0.3, 0.2))
        for q in range(3): ev += [("tique", g0 + q * (g1 - g0) / 3, 0.55), ("pop_1", g0 + q * (g1 - g0) / 3, 0.3)]
        ev += [("riser", g1 - 1.0, 0.12), ("buzzer", g1, 0.18), ("ding", g1 + 0.55, 0.25), ("torcida_aww", g1 + 0.1, 0.08)]
    s8 = s[8][0]
    ev += [("whoosh_boom", s8 + wt(8, "vampeta", 0.9) - 0.15 - _SE.pico("whoosh_boom"), 0.3), ("pop_1", s8 + wt(8, "corinthians", 1.8) - 0.15, 0.25),
           ("tambor_impacto", s8 + wt(8, "dois", 2.8) - 0.15, 0.35), ("torcida_reacao_gol", s8 + wt(8, "dois", 2.8), 0.08)]
    te = s[9][0]
    for j in range(4): ev.append(("pop_1", te + 0.3 + 0.12 * j, 0.15))
    ev.append(("pop_1", te + wt(9, "marca", 2.0) - 0.15, 0.25))
    for tt in (0.43, 2.07, 5.57): ev.append(("swish_1", tt - _SE.pico("swish_1"), 0.35))
    ev.append(("tambor_impacto", 31.10 - _SE.pico("tambor_impacto"), 0.3))
    main(S, extra=ev)
