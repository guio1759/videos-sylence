"""TER 01/12 12:30 — quadro "Qual desses NUNCA jogou no ___?" (impostor): Grêmio, rival do Palmeiras na final da Copa do Brasil."""
from extra import *
from scripts import QUIZ
import json as _j
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["imp"] = ((70, 10, 16), (10, 4, 8))
_G.PALETTE["gremio"] = ((20, 110, 200), (6, 20, 60))
D = "/home/claude/ter01/img/"
GBLUE = (20, 140, 230)


def emo(img, name, x, y, t, t0, sz=180):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))
CRED = _j.load(open(D + "creditos.json")) if os.path.exists(D + "creditos.json") else {}


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


@functools.lru_cache(16)
def face(k, sz, top=0.0):
    p = D + k + ".jpg"
    im = Image.open(p).convert("RGB"); w, h = im.size; s = min(w, h)
    y0 = int((h - s) * top) if h > w else 0
    im = im.crop(((w - s) // 2, y0, (w - s) // 2 + s, y0 + s)).resize((sz, sz), Image.LANCZOS)
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255)
    o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    ImageDraw.Draw(o).ellipse((0, 0, sz - 1, sz - 1), outline=WHITE, width=10); return o


def credit_of(k):
    c = CRED.get(k)
    if not c: return ""
    return f"Foto: {c[2][:34]} / Wikimedia Commons, {c[1]}"


def card(name, state=None, w=440, h=320):
    """state: None (dúvida), 'ok' (jogou no Grêmio), 'imp' (impostor)"""
    fill = {None: (20, 24, 36, 245), "ok": (16, 70, 40, 245), "imp": (190, 20, 30, 255)}[state]
    border = {None: (255, 255, 255, 120), "ok": (60, 220, 120, 255), "imp": (255, 255, 255, 255)}[state]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=fill, outline=border, width=8)
    p = person(150, (90, 96, 112) if state != "imp" else (255, 170, 170)); im.alpha_composite(p, (int(w / 2 - p.width / 2), 22))
    parts = name.split("|")
    for k, s in enumerate(parts):
        fs = 74 if k == 0 else 46
        f = F("anton", fs)
        while f.getlength(s) > w - 40: fs -= 4; f = F("anton", fs)
        d.text((w / 2, 212 + k * 62 - (18 if len(parts) > 1 else 0)), s, font=f, fill=WHITE if k == 0 else (210, 215, 225), anchor="mm", stroke_width=4, stroke_fill=INK)
    if state == "ok":
        c = check(86, True); im.alpha_composite(c, (w - 100, 14))
        g = logo("GRE", 80); im.alpha_composite(g, (16, 16))
    if state == "imp":
        c = check(96, False); im.alpha_composite(c, (w - 110, 12))
    return im


POS = [(cx - 240, 790), (cx + 240, 790), (cx - 240, 1140), (cx + 240, 1140)]
ROUNDS = [  # (seg pergunta, clube do grupo, cartas, impostor, foto, nível, cor)
    (2, "BAR", ["RONALDINHO", "NEYMAR", "SUÁREZ", "ARTHUR"], 1, "neymar", "FÁCIL", GREEN),
    (4, "FLA", ["RENATO|GAÚCHO", "EVERTON|CEBOLINHA", "RAFINHA", "GABIGOL"], 3, "gabigol", "MÉDIO", AMB),
    (6, "PAL", ["DUDU", "FELIPE|MELO", "RAPHAEL|VEIGA", "WEVERTON"], 2, "veiga", "SÓ RAIZ", RED),
]


def grid(img, names, t, t0, states=None, shk=None, alpha=1.0):
    for j, nm in enumerate(names):
        st = states[j] if states else None
        x, y = POS[j]
        dx = shake(t, shk[0], 22, 0.6) if (shk and j == shk[1]) else 0
        if t0 is None: paste(img, card(nm, st), x + dx, y, alpha, 1.0, (-2, 2, 2, -2)[j])
        else: pop(img, card(nm, st), x + dx, y, t, t0 + 0.22 * j, 0.25, (-2, 2, 2, -2)[j])


def ring(sz, frac, n):
    sz = int(sz); im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((8, 8, sz - 8, sz - 8), fill=(15, 18, 26, 235), outline=(70, 70, 80), width=14)
    col = GREEN if n == 3 else (AMB if n == 2 else RED)
    d.arc((8, 8, sz - 8, sz - 8), -90, -90 + 360 * frac, fill=col, width=14)
    d.text((sz / 2, sz / 2), str(n), font=font("blk", int(sz * 0.5)), fill=WHITE, anchor="mm"); return im


def header(img, k, lvl, col, t, club):
    pop(img, chip(f"RODADA {k + 1}/3", 56, WHITE, INK), 230, 290, t, 0.0, 0.25, -3)
    pop(img, chip(lvl, 56, INK if col in (GREEN, AMB) else WHITE, col), W - 230, 290, t, 0.05, 0.25, 3)
    pop(img, txt("TODOS JOGARAM NO", 62, WHITE, 8), cx - 70, 450, t, 0.1, 0.25, 0)
    pop(img, logo(club, 130), cx + 330, 450, t, 0.2, 0.3, 6)


# ---------- cenas ----------
def s0(img, t, T):  # gancho: tem um impostor
    sc = 1.0 + 0.06 * max(0, 1 - t * 3)
    gl = (t * 30) % 1 < 0.25 and t < 1.6
    paste(img, txt("TEM UM", 110, WHITE, 10), cx + shake(t, 0.0, 14), 330, 1, sc, -2)
    el = text_el("IMPOSTOR", F("anton", 230), RED, 12)
    if gl: paste(img, text_el("IMPOSTOR", F("anton", 230), (40, 200, 255), 0), cx - 10, 512, 0.6, sc, 2)
    paste(img, el, cx + shake(t, 0.0, 24, 0.5), 505, 1, sc, 2)
    for j in range(4):
        x, y = POS[j]; y += 90
        paste(img, card("?", None, 400, 300), x + shake(t, 0.0, 10, 0.4), y, 1, 1.0 + 0.05 * max(0, 1 - t * 4), (-3, 3, 3, -3)[j])
    tn = wt(0, "nunca", 0.9) - 0.1
    if t > tn:
        if t < tn + 0.1: img.alpha_composite(Image.new("RGBA", (W, H), (255, 40, 40, int(150 * (1 - (t - tn) / 0.1)))))
        pop(img, logo("GRE", 300), cx, 1060, t, tn, 0.25, -4)
        pop(img, chip("NUNCA JOGOU NO GRÊMIO", 58, WHITE, RED), cx + shake(t, tn, 14), 1290, t, tn + 0.05, 0.22, -2)
    emo(img, "espiando", 900, 300, t, 1.0, 150)


def s1(img, t, T):  # contexto: rival da final
    img.alpha_composite(rays(W, H, cx, 760, T, (120, 190, 255), 14, 50))
    pop(img, chip("FINAL DA COPA DO BRASIL", 54, INK, AMB), cx, 360, t, 0.0, 0.25, -2)
    pop(img, logo("GRE", 280), cx - 230, 720, t, 0.1, 0.3, -5)
    pop(img, txt("x", 120, WHITE, 10), cx, 720, t, 0.3, 0.2)
    pop(img, logo("PAL", 280), cx + 230, 720, t, wt(1, "palmeiras", 0.6) - 0.1, 0.3, 5)
    pop(img, chip("SÁBADO • 05/12", 58, WHITE, INK), cx, 960, t, wt(1, "sabado", 1.4) - 0.15, 0.25, 2)
    tv = wt(1, "valendo", 1.9) - 0.12
    if t > tv:
        if t < tv + 0.1: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(160 * (1 - (t - tv) / 0.1)))))
        pop(img, stamp("VALENDO!", 120, GREEN), cx, 1200, t, tv, 0.25, -5)


def make_round(k, r):
    i, club, names, imp, ph, lvl, col = r

    def sq(img, t, T):
        header(img, k, lvl, col, t, club)
        grid(img, names, t, 0.35)
        g0 = S.segs[i][1] - S.segs[i][0]; g1 = S.segs[i + 1][0] - S.segs[i][0]
        if t > g0 - 0.3:
            pop(img, chip("QUEM É O IMPOSTOR?", 50, WHITE, RED), cx, 1400, t, g0 - 0.3, 0.25, -2)
        if t > g0:
            u = min(1, (t - g0) / (g1 - g0)); n = 3 - min(2, int(u * 3))
            paste(img, ring(200, 1 - u, n), cx, 1560 + 0, 1, 1.0 + 0.08 * max(0, 1 - ((u * 3) % 1) * 4))

    def sa(img, t, T):
        header(img, k, lvl, col, 9, club)
        if t < 0.15: img.alpha_composite(Image.new("RGBA", (W, H), (255, 30, 30, int(170 * (1 - t / 0.15)))))
        st = ["ok"] * 4; st[imp] = "imp"
        tp = 0.55  # foto do impostor entra
        if t < tp: grid(img, names, t, None, st, (0.0, imp))
        else:
            grid(img, names, t, None, st, None, alpha=0.35)
            img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(120 * min(1, (t - tp) / 0.2)))))
            pop(img, face(ph, 500, 0.0 if ph != "veiga" else 0.05), cx, 860, t, tp, 0.3, -3)
            pop(img, stamp("IMPOSTOR!", 100, RED), cx, 1170, t, tp + 0.15, 0.25, -6)
            pop(img, chip("NUNCA JOGOU NO GRÊMIO", 46, WHITE, INK), cx, 1310, t, tp + 0.3, 0.25, 2)
            c = credit_of(ph)
            if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, 1130 - 520 + 40, 0.9)
        if k == 2:  # reviravolta: o Dudu jogou no Grêmio
            td = wt(i + 1, "dudu", 2.0) - 0.15
            if t > td:
                if t < td + 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - (t - td) / 0.12)))))
                img.alpha_composite(Image.new("RGBA", (W, H), (6, 20, 60, 255)))
                img.alpha_composite(rays(W, H, cx, 820, T, (120, 190, 255), 14, 60))
                pop(img, txt("PRESTA ATENÇÃO", 70, AMB, 8), cx, 330, t, td, 0.2, -2)
                pop(img, face("dudu", 520, 0.02), cx, 800, t, td + 0.05, 0.3, 3)
                pop(img, logo("GRE", 190), cx + 230, 1010, t, td + 0.25, 0.3, 8)
                ty = wt(i + 1, "dois", 3.0) - 0.15
                pop(img, stamp("GRÊMIO 2014", 104, GBLUE), cx, 1230, t, ty, 0.25, -5)
                c = credit_of("dudu")
                if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, 1100, 0.9)
                emo(img, "explodindo", 860, 560, t, ty + 0.2, 150)
    return sq, sa


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 45))
    pop(img, txt("QUANTOS VOCÊ", 110, WHITE, 12), cx, 400, t, 0.0, 0.25, -2)
    pop(img, txt("ACERTOU?", 150, AMB, 14), cx, 560, t, 0.1, 0.25, 2)
    for j in range(4): pop(img, chip(str(j), 110, INK if j < 3 else WHITE, WHITE if j < 3 else GREEN), cx - 330 + 220 * j, 800, t, 0.3 + 0.12 * j, 0.25, (j % 2) * 6 - 3)
    tm = wt(8, "marca", 2.0) - 0.15
    pop(img, chip("MARCA UM GREMISTA", 60, WHITE, GBLUE), cx - 70, 1060, t, tm, 0.25, -3)
    pop(img, logo("GRE", 140), cx + 380, 1060, t, tm + 0.1, 0.25, 8)
    emo(img, "rindo", cx, 1250, t, tm + 0.2, 150)
    if T > S.total - 3.2:
        cr = [credit_of(k).replace("Foto: ", "").replace(" / Wikimedia Commons", "") for k in ("neymar", "gabigol", "veiga", "dudu")]
        paste(img, text_el("Fotos (Wikimedia Commons): " + " • ".join(cr[:2]), font("sb", 20), (235, 235, 235), 3), W / 2, H - 236, 0.85)
        paste(img, text_el(" • ".join(cr[2:]), font("sb", 20), (235, 235, 235), 3), W / 2, H - 208, 0.85)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1]
for k, r in enumerate(ROUNDS): SC += list(make_round(k, r))
SC.append(s_end)
PAL = ["imp", "gremio", "night", "imp", "night", "imp", "night", "imp", "gremio"]
S = Short("/home/claude/ter01", QUIZ, SC, "QUIZ • O IMPOSTOR", PAL, "Malicious", 0)

if __name__ == "__main__":
    ev = [("glitch_1", 0.0, 0.35), ("whoosh_boom", 0.0, 0.3), ("tambor_impacto", wt(0, "nunca", 0.9) - 0.1, 0.35),
          ("pop_1", S.segs[1][0] + wt(1, "sabado", 1.4) - 0.15, 0.25), ("tambor_impacto", S.segs[1][0] + wt(1, "valendo", 1.9) - 0.12, 0.3)]
    for k, r in enumerate(ROUNDS):
        i = r[0]; s0_ = S.segs[i][0]
        for j in range(4): ev.append(("whoosh_3", s0_ + 0.35 + 0.22 * j, 0.08))
        g0 = S.segs[i][1]; g1 = S.segs[i + 1][0]
        ev.append(("pop_1", g0 - 0.3, 0.2))
        for q in range(3): ev += [("tique", g0 + q * (g1 - g0) / 3, 0.55), ("pop_1", g0 + q * (g1 - g0) / 3, 0.3)]
        ev += [("riser", g1 - 1.0, 0.12), ("buzzer", g1, 0.18), ("ding", g1 + 0.55, 0.25), ("torcida_aww", g1 + 0.1, 0.08)]
        if k == 2:
            td = g1 + wt(i + 1, "dudu", 2.0) - 0.15
            ev += [("whoosh_boom", td - 0.45, 0.3), ("swish_1", td, 0.3), ("tambor_impacto", g1 + wt(i + 1, "dois", 3.0) - 0.15, 0.35), ("torcida_reacao_gol", td + 0.3, 0.08)]
    sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import sfx_encaixe as _SE; SE_P = _SE.pico("swish_1")
    for k in range(1, len(S.segs)): ev.append(("swish_1", S.segs[k][0] + 0.066 - SE_P, 0.45))
    te = S.segs[8][0]
    for j in range(4): ev.append(("pop_1", te + 0.3 + 0.12 * j, 0.15))
    ev.append(("pop_1", te + wt(8, "marca", 2.0) - 0.15, 0.25))
    main(S, extra=ev)
