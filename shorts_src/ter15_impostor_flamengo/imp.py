"""TER 15/12 12:30 — quadro "Qual desses NUNCA jogou no ___?" (impostor): FLAMENGO (Yuri Alberto aceitaria jogar no Flamengo, Lance 13/12).
Carreiras: en.wikipedia (infobox) de cada jogador; Ronaldo treinou no Flamengo em 2008 e assinou com o Corinthians (Lance, Jornal de Brasília);
Alex no Flamengo em 2000 (Goal "Flamengo galáctico", Wikipedia); Marcos só jogou no Palmeiras."""

import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/ter15")
from extra import *
sys.path.insert(0, "/home/claude/ter15"); sys.modules.pop("scripts", None)
from scripts import QUIZ
import json as _j
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["psg"] = ((120, 14, 22), (18, 4, 6))
_G.PALETTE["psgred"] = ((40, 40, 46), (6, 6, 8))
_G.PALETTE["imp"] = ((70, 10, 16), (10, 4, 8))
_G.PALETTE["pal"] = ((24, 130, 76), (4, 40, 22))
_G._grad.cache_clear()
D = "/home/claude/ter15/img/"
NAVY = (10, 45, 105); PRED = (218, 41, 28); YEL = (255, 222, 40)
CRED = _j.load(open(D + "creditos.json")) if os.path.exists(D + "creditos.json") else {}
FOCUS = _j.load(open(D + "focus.json")) if os.path.exists(D + "focus.json") else {}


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
        g = logo("FLA", 84); im.alpha_composite(g, (16, 16))
    if state == "imp":
        c = check(96, False); im.alpha_composite(c, (w - 110, 12))
    return im


SUB = ["NUNCA JOGOU NO FLAMENGO", "SÓ TREINOU NA GÁVEA (2008)", "NUNCA JOGOU NO FLAMENGO"]
XTRA = [("FLU", "ÍDOLO DO FLUMINENSE", (122, 18, 50)), ("COR", "ASSINOU COM O CORINTHIANS", INK), ("PAL", "SÓ JOGOU NO PALMEIRAS", (20, 130, 70))]
POS = [(cx - 240, 800), (cx + 240, 800), (cx - 240, 1150), (cx + 240, 1150)]
ROUNDS = [  # (seg pergunta, cartas, impostor, foto, nível, cor)
    (2, ["RONALDINHO", "ADRIANO", "THIAGO|SILVA", "VINI JR"], 2, "tsilva", "FÁCIL", GREEN),
    (4, ["RONALDO", "ROMÁRIO", "EDMUNDO", "BEBETO"], 0, "ronaldo", "MÉDIO", AMB),
    (6, ["ZINHO", "DJALMINHA", "ALEX", "SÃO|MARCOS"], 3, "marcos", "SÓ RAIZ", RED),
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
    pop(img, logo("FLA", 140), cx + 345, 435, t, 0.2, 0.3, 6)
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
def stripes(img, T, alpha=255):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); hh = 150; off = int((T * 60) % (2 * hh))
    for k in range(-2, H // hh + 3):
        d.rectangle((0, k * hh * 2 - off, W, k * hh * 2 + hh - off), fill=(170, 16, 26, alpha))
    img.alpha_composite(lay)


def s0(img, t, T):  # gancho: listras rubro-negras + IMPOSTOR glitch + escudo do Flamengo com X
    stripes(img, T, 235)
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 70)))
    gl = 14 * max(0, 1 - t / 0.5) + (10 if int(t * 12) % 5 == 0 else 0)
    ti = text_el("IMPOSTOR", F("anton", 210), WHITE, 12)
    paste(img, text_el("IMPOSTOR", F("anton", 210), (0, 255, 255), 0), cx - gl, 330, 0.7, 1.0, -3)
    paste(img, text_el("IMPOSTOR", F("anton", 210), (255, 0, 80), 0), cx + gl, 330, 0.7, 1.0, -3)
    paste(img, ti, cx, 330, 1, 1.0 + 0.25 * max(0, 1 - t / 0.2), -3)
    for j in range(4):
        x = 150 + j * 260; tj = -1.0
        el = person(230, (240, 240, 245)); d = ImageDraw.Draw(el)
        d.text((el.width / 2, el.height * 0.42), "?", font=F("anton", 120), fill=INK, anchor="mm")
        pop(img, el, x, 1230 + 10 * math.sin(T * 6 + j), t, tj, 0.2, (j % 2) * 8 - 4)
    tn = min(0.45, wt(0, "nunca", 0.9) - 0.1)
    if t > tn:
        flash(img, t, tn, (255, 255, 255), 200)
        sc = 1.5 - 0.5 * ease(min(1, (t - tn) / 0.2))
        paste(img, logo("FLA", 380), cx + shake(t, tn, 22, 0.3), 760, 1, sc, 4)
        u = ease(min(1, (t - tn - 0.1) / 0.2)); d = ImageDraw.Draw(img)
        if u > 0:
            d.line((cx - 230, 560, cx - 230 + 460 * u, 560 + 400 * u), fill=(255, 30, 30), width=40)
            d.line((cx + 230, 560, cx + 230 - 460 * u, 560 + 400 * u), fill=(255, 30, 30), width=40)
        pop(img, chip("NUNCA JOGOU AQUI", 56, WHITE, INK), cx, 1010, t, tn + 0.2, 0.2, -3)
    emo(img, "olhos", 930, 1420, t, 1.2, 130)


def s1(img, t, T):  # Yuri Alberto topa o Flamengo
    stripes(img, T, 120); img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
    pop(img, chip("MERCADO DA BOLA", 50, INK, YEL), cx, 330, t, 0.0, 0.22, -2)
    pop(img, txt("YURI ALBERTO", 110, WHITE, 10), cx, 470, t, 0.05, 0.22, 2)
    pop(img, logo("COR", 230), cx - 260, 760, t, 0.15, 0.3, -5)
    if t > 0.4:
        u = ease(min(1, (t - 0.4) / 0.2)); d = ImageDraw.Draw(img); xa = cx - 90; xb = xa + 180 * u
        d.line((xa, 760, xb, 760), fill=YEL, width=26)
        if u > 0.9: d.polygon([(xb + 30, 760), (xb - 25, 720), (xb - 25, 800)], fill=YEL)
    pop(img, logo("FLA", 260), cx + 260, 760, t, 0.55, 0.3, 5)
    pop(img, chip("TOPA JOGAR NO FLA", 44, WHITE, PRED), cx, 990, t, 0.7, 0.22, -2)
    tv = wt(1, "valendo", 2.2) - 0.12
    if t > tv:
        flash(img, t, tv)
        pop(img, stamp("VALENDO!", 120, GREEN), cx, 1220, t, tv, 0.25, -5)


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
            pop(img, chip(SUB[k], 46, WHITE, INK), cx, 1310, t, tp + 0.3, 0.25, 2)
            c = credit_of(ph)
            if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, 1130 - 520 + 40, 0.9)
            pop(img, logo(XTRA[k][0], 150), cx + 230, 1020, t, tp + 0.3, 0.25, 8)
            pop(img, chip(XTRA[k][1], 44, WHITE, XTRA[k][2]), cx, 1420, t, tp + 0.5, 0.25, -2)
    return sq, sa


def s_twist(img, t, T):  # Alex, ídolo do Palmeiras, jogou no Flamengo em 2000
    img.alpha_composite(rays(W, H, cx, 820, T, (120, 255, 160), 14, 60))
    pop(img, txt("PRESTA ATENÇÃO", 70, YEL, 8), cx, 320, t, 0.0, 0.2, -2)
    tv = min(0.5, wt(8, "alex", 0.9) - 0.15)
    if t > tv:
        flash(img, t, tv)
        pop(img, face("alex", 520), cx, 790, t, tv, 0.3, 3)
        c = credit_of("alex")
        if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, 1080, 0.9)
    tc = wt(8, "verdao", 1.6) - 0.15
    if t > tc:
        pop(img, logo("PAL", 170), cx - 250, 1000, t, tc, 0.3, -8)
        emo(img, "olhos", cx + 260, 560, t, tc + 0.2, 150)
    ty = wt(8, "dois", 2.8) - 0.15
    if t > ty:
        flash(img, t, ty, (255, 255, 255), 150)
        pop(img, logo("FLA", 170), cx + 250, 1000, t, ty, 0.3, 8)
        pop(img, stamp("FLAMENGO 2000", 110, PRED), cx + shake(t, ty, 14, 0.3), 1250, t, ty + 0.05, 0.25, -5)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 45))
    pop(img, txt("QUANTOS VOCÊ", 110, WHITE, 12), cx, 400, t, 0.0, 0.25, -2)
    pop(img, txt("ACERTOU?", 150, AMB, 14), cx, 560, t, 0.1, 0.25, 2)
    for j in range(4): pop(img, chip(str(j), 110, INK if j < 3 else WHITE, WHITE if j < 3 else GREEN), cx - 330 + 220 * j, 800, t, 0.3 + 0.12 * j, 0.25, (j % 2) * 6 - 3)
    tm = wt(9, "marca", 2.0) - 0.15
    pop(img, chip("MARCA UM FLAMENGUISTA", 54, WHITE, INK), cx - 70, 1060, t, tm, 0.25, -3)
    pop(img, logo("FLA", 140), cx + 420, 1060, t, tm + 0.1, 0.25, 8)
    emo(img, "rindo", cx, 1250, t, tm + 0.2, 150)
    if T > S.total - 3.2:
        cr = [credit_of(k).replace("Foto: ", "").replace(" / Wikimedia Commons", "") for k in ("tsilva", "ronaldo", "marcos", "alex")]
        cr = [c for c in cr if c]
        paste(img, text_el("Fotos (Wikimedia Commons): " + " • ".join(cr[:2]), font("sb", 20), (235, 235, 235), 3), W / 2, H - 236, 0.85)
        paste(img, text_el(" • ".join(cr[2:]), font("sb", 20), (235, 235, 235), 3), W / 2, H - 208, 0.85)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1]
for k, r in enumerate(ROUNDS): SC += list(make_round(k, r))
SC += [s_twist, s_end]
PAL = ["psgred", "psgred", "psg", "imp", "psgred", "imp", "pal", "imp", "pal", "psgred"]
S = Short("/home/claude/ter15", QUIZ, SC, "QUIZ • O IMPOSTOR", PAL, "Pump", 0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    tn = min(0.4, wt(0, "nunca", 0.9) - 0.1)
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", tn - _SE.pico("tambor_impacto"), 0.45), ("glitch_1", tn, 0.25)]
    ev += [("pop_1", 0.08 * j, 0.12) for j in range(4)] + [("glitch_1", 0.0, 0.3)]
    s = S.segs
    ev += [("pop_1", s[1][0] + 0.15, 0.25), ("whoosh_3", s[1][0] + 0.4, 0.2), ("pop_1", s[1][0] + 0.55, 0.3), ("tambor_impacto", s[1][0] + wt(1, "valendo", 2.2) - 0.12, 0.3)]
    for k, r in enumerate(ROUNDS):
        i = r[0]; s0_ = s[i][0]
        for j in range(4): ev.append(("whoosh_3", s0_ + 0.3 + 0.2 * j, 0.08))
        g0 = s[i][1]; g1 = s[i + 1][0]
        ev.append(("pop_1", g0 - 0.3, 0.2))
        for q in range(3): ev += [("tique", g0 + q * (g1 - g0) / 3, 0.55), ("pop_1", g0 + q * (g1 - g0) / 3, 0.3)]
        ev += [("riser", g1 - 1.0, 0.12), ("buzzer", g1, 0.11), ("ding", g1 + 0.55, 0.25), ("torcida_aww", g1 + 0.1, 0.08)]
    s8 = s[8][0]
    ev += [("whoosh_boom", s8 + wt(8, "alex", 0.9) - 0.15 - _SE.pico("whoosh_boom"), 0.3), ("pop_1", s8 + wt(8, "verdao", 1.6) - 0.15, 0.25),
           ("tambor_impacto", s8 + wt(8, "dois", 2.8) - 0.15, 0.35), ("torcida_reacao_gol", s8 + wt(8, "dois", 2.8), 0.08)]
    te = s[9][0]
    for j in range(4): ev.append(("pop_1", te + 0.3 + 0.12 * j, 0.15))
    ev.append(("pop_1", te + wt(9, "marca", 2.0) - 0.15, 0.25))

    for tt in (0.47, 1.97, 4.33, 5.07, 12.67, 16.77, 20.60, 26.97, 30.97): ev.append(("swish_1", tt - _SE.pico("swish_1"), 0.4))
    main(S, extra=ev)
