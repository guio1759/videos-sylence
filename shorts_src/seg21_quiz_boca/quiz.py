"""SEG 21/12 12:30 — Adivinhe o jogador: 4 craques que passaram pelo BOCA (gancho atual: Recopa 2027, Boca x Palmeiras, ida 18/02 na Bombonera).
Loop aberto: "um desses já treinou o Palmeiras" -> só fecha no 4º (Gareca).
Recopa: El Gráfico 17/12 (ida 18/02 Bombonera, volta 25/02 em SP) + 442 Perfil 17/12 + Terra 19/12 (Recopa contra o Boca).
Carreiras (en.wikipedia, infobox): Tevez (Boca, Corinthians, West Ham, Man Utd, Man City, Juventus; campeão da Champions 2008 pelo United);
Cavani (Palermo, Napoli, PSG, Man Utd, Valencia, Boca; Boca eliminou o Palmeiras na semi da Libertadores 2023);
Batistuta (Newell's, River, Boca, Fiorentina, Roma, Inter); Gareca (Boca 1978–84, River 1985, América de Cali, Vélez, Independiente;
técnico do Palmeiras 21/05–01/09/2014, 13 jogos — Wikipedia + Goal).
1º frame NOVO: faixa diagonal azul/amarela da Bombonera + 4 silhuetas + "RECOPA" (quizzes anteriores: escudos se chocando / painel de aeroporto)."""
import sys, os, json, functools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3/sab28b")
from extra import *
sys.modules.pop("scripts", None); sys.path.insert(0, HERE)
from scripts import QUIZ
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["boca"] = ((10, 40, 110), (2, 8, 30)); _G.PALETTE["boca2"] = ((120, 90, 0), (30, 20, 0)); _G.PALETTE["night"] = ((24, 24, 30), (5, 5, 8))
_G.PALETTE["verde"] = ((18, 100, 58), (3, 24, 14))
_G._grad.cache_clear()
D = "/home/claude/dl/out/"
BB = (16, 52, 140); BY = (255, 200, 0); PG = (22, 140, 74)
R = [  # (seg pergunta, nome, nível, cor, carreira, foto, etiqueta)
    (1, "CARLITOS TEVEZ", "FÁCIL", GREEN, ["BOC", "COR", "MUN", "MCI", "JUV"], "tevez", "CAMPEÃO DA CHAMPIONS 2008"),
    (3, "EDINSON CAVANI", "MÉDIO", AMB, ["NAP", "PSG", "MUN", "VAL", "BOC"], "cavani", "ELIMINOU O PALMEIRAS EM 2023"),
    (5, "GABRIEL BATISTUTA", "DIFÍCIL", (255, 120, 40), ["NEW", "RIV", "BOC", "FIO", "ROM"], "batistuta", "RIVER E BOCA"),
    (7, "RICARDO GARECA", "SÓ RAIZ", RED, ["BOC", "RIV", "VEL", "PAL"], "gareca", "TÉCNICO DO PALMEIRAS EM 2014")]
FOCUS = {"tevez": (0.5, 0.3, 0.62), "cavani": (0.5, 0.25, 0.5), "batistuta": (0.5, 0.3, 0.55), "gareca": (0.5, 0.3, 0.55)}
if os.path.exists(HERE + "/focus.json"): FOCUS.update({k: tuple(v) for k, v in json.load(open(HERE + "/focus.json")).items()})
CRED = json.load(open(D + "creditos.json")) if os.path.exists(D + "creditos.json") else {}


def cred(k):
    v = CRED.get(k)
    if not v: return ""
    return f"Foto: {v[2]} / Wikimedia Commons, {v[1]}" if v[2] else f"Foto: Wikimedia Commons, {v[1]}"


def wq(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def sticker(s, size, bgc=(255, 214, 0), fg=INK):
    el = text_el(s, F("anton", size), fg, 0); p = panel(el.width + 56, el.height + 28, bgc + (255,), 12, (0, 0, 0, 0))
    p.alpha_composite(el, (28, 14)); return p


@functools.lru_cache(8)
def face(k, sz):
    p = next((D + k + e for e in (".jpg", ".png") if os.path.exists(D + k + e)), None)
    if not p: return None
    im = Image.open(p).convert("RGB"); w, h = im.size; fx, fy, fs = FOCUS[k]; s = int(min(w, h, fs * max(w, h)))
    x0 = int(min(max(0, fx * w - s / 2), w - s)); y0 = int(min(max(0, fy * h - s / 2), h - s))
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((sz, sz), Image.LANCZOS)
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255); o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    ImageDraw.Draw(o).ellipse((0, 0, sz - 1, sz - 1), outline=WHITE, width=10); return o


def ring(sz, frac, n):
    sz = int(sz); im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((8, 8, sz - 8, sz - 8), fill=(15, 18, 26, 235), outline=(70, 70, 80), width=14)
    col = GREEN if n == 3 else (AMB if n == 2 else RED)
    d.arc((8, 8, sz - 8, sz - 8), -90, -90 + 360 * frac, fill=col, width=14)
    d.text((sz / 2, sz / 2), str(n), font=font("blk", int(sz * 0.5)), fill=WHITE, anchor="mm"); return im


@functools.lru_cache(8)
def mystery(sz, rim=(255, 255, 255)):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, sz - 1, sz - 1), fill=(20, 24, 34, 255))
    p = person(int(sz * 0.8), (60, 66, 80)); im.alpha_composite(p, ((sz - p.width) // 2, int(sz * 0.2)))
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255); o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    d = ImageDraw.Draw(o); d.ellipse((0, 0, sz - 1, sz - 1), outline=rim, width=max(6, sz // 40))
    d.text((sz / 2, sz * 0.48), "?", font=font("blk", int(sz * 0.5)), fill=BY, anchor="mm", stroke_width=8, stroke_fill=INK); return o


def career(img, ks, y, t, t0, step=0.3):
    n = len(ks); h = 130 if n <= 4 else 108; gap = min(250, 1000 / n); x0 = cx - gap * (n - 1) / 2
    d = ImageDraw.Draw(img)
    for j, k in enumerate(ks):
        x = x0 + gap * j; tj = t0 + step * j
        if j and t > tj - 0.05:
            xa = x - gap / 2; d.polygon([(xa - 12, y - 14), (xa + 10, y), (xa - 12, y + 14)], fill=WHITE)
        r_ = h * 0.66
        if t > tj: d.ellipse((x - r_, y - r_, x + r_, y + r_), fill=(245, 245, 248))
        pop(img, logo(k, h), x, y, t, tj, 0.25, (-4, 3, -3, 4, -2, 3)[j])
        if k == "PAL" and t > tj: pop(img, chip("TÉCNICO", 30, WHITE, PG), x, y + h * 0.78, t, tj, 0.2)


def band(img, t):  # faixa diagonal azul e amarela (cores da Bombonera)
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o); sl = 200 + 60 * min(1, t / 0.25)
    d.polygon([(0, 690 - sl), (W, 560 - sl), (W, 760 - sl), (0, 890 - sl)], fill=BB + (255,))
    d.polygon([(0, 890 - sl), (W, 760 - sl), (W, 880 - sl), (0, 1010 - sl)], fill=BY + (255,))
    d.polygon([(0, 1010 - sl), (W, 880 - sl), (W, 1080 - sl), (0, 1210 - sl)], fill=BB + (255,))
    img.alpha_composite(o)


def s0(img, t, T):
    tz = 0.75; tt = wq(0, "treinou", 1.7) - 0.1; td = wq(0, "duvido", 2.6) - 0.1
    band(img, t)
    zoom = 1.0 + 0.12 * max(0, 1 - t / 0.25) + (0.1 * max(0, 1 - (t - tz) / 0.2) if t > tz else 0)
    paste(img, text_el("RECOPA", F("anton", 210), BY, 16), cx, 330, 1, zoom, -3)
    pop(img, logo("BOC", 150), 150, 520, t, -0.15, 0.2, -8); pop(img, logo("PAL", 150), W - 150, 520, t, -0.1, 0.2, 8)
    pop(img, chip("18/02 • BOMBONERA", 46, INK, WHITE), cx, 500, t, 0.1, 0.2, 2)
    for j in range(4):
        x = 165 + 250 * j; y = 790 + (j % 2) * 40 - 40 * min(1, t / 0.25)
        rim = (90, 255, 140) if (t > tt and j == 3) else WHITE
        pop(img, mystery(210, rim), x + (shake(t, tt, 14) if (t > tt and j == 3) else 0), y, t, -0.22 + 0.04 * j, 0.22, (-6, 4, -3, 6)[j])
    flash(img, t, tz, (255, 255, 255), 170)
    if t > tt:
        flash(img, t, tt, (60, 255, 140), 120)
        pop(img, sticker("JÁ TREINOU O PALMEIRAS", 64, (30, 170, 90), WHITE), cx, 1110, t, tt, 0.2, -4)
    if t > td:
        pop(img, stamp("DUVIDO!", 130, RED), cx - 60, 1300, t, td, 0.2, -8)
        paste(img, emoji.get("olhos", 150, t - td), 880, 1300, 1, 0.3 + 0.7 * back(min(1, (t - td) / 0.25)))


def make_q(r):
    i, name, lvl, col, ks, ph, st = r

    def sq(img, t, T):
        pop(img, chip(f"{R.index(r) + 1}/4", 60, WHITE, INK), 200, 330, t, 0.0, 0.25, -3)
        pop(img, chip(lvl, 60, INK if col in (GREEN, AMB) else WHITE, col), W - 260, 330, t, 0.05, 0.25, 3)
        g0 = S.segs[i][1] - S.segs[i][0]; g1 = S.segs[i + 1][0] - S.segs[i][0]
        paste(img, mystery(420), cx + shake(t, g1, 8, 1.2), 640, 1, 1.0 + 0.03 * math.sin(t * 6))
        career(img, ks, 1000, t, 0.2)
        if t > g0:
            u = (t - g0) / (g1 - g0); n = 3 - min(2, int(u * 3)); paste(img, ring(220, 1 - u, n), cx, 1250, 1, 1.0 + 0.08 * max(0, 1 - ((u * 3) % 1) * 4))

    def sa(img, t, T):
        img.alpha_composite(rays(W, H, cx, 640, T, (255, 220, 120), 14, 60))
        if t < 0.18: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * (1 - t / 0.18)))))
        paste(img, chip(f"{R.index(r) + 1}/4", 60, WHITE, INK), 200, 330, 1)
        f = face(ph, 440)
        if f: pop(img, f, cx, 640, t, 0.0, 0.3, -2)
        pop(img, check(110, True), cx + 200, 820, t, 0.1)
        pop(img, txt(name, 92 if len(name) < 14 else 78, WHITE, 12), cx, 925, t, 0.05, 0.25, 2)
        career(img, ks, 1075, 9, 0)
        pop(img, sticker(st, 50), cx, 1255, t, 0.25, 0.2, -3)
        c = cred(ph)
        if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, 1345, 0.9)
    return sq, sa


SC = [s0]
for r in R: SC += list(make_q(r))


def s9(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 45))
    pop(img, txt("QUANTOS VOCÊ", 110, WHITE, 12), cx, 400, t, 0.0, 0.25, -2); pop(img, txt("ACERTOU?", 140, BY, 14), cx, 550, t, 0.1, 0.25, 2)
    for j in range(5): pop(img, chip(str(j), 90, INK if j < 4 else WHITE, WHITE if j < 4 else GREEN), 150 + 195 * j, 770, t, 0.3 + 0.12 * j, 0.25, (j % 2) * 6 - 3)
    for j, r in enumerate(R):
        f = face(r[5], 170)
        if f: pop(img, f, 210 + 220 * j, 1020, t, 0.9 + 0.1 * j, 0.25, (j % 2) * 8 - 4)
    pop(img, chip("RECOPA • 18/02 E 25/02", 46, INK, BY), cx, 1220, t, 1.2, 0.2, -2)
    pop(img, logo("BOC", 120), cx - 330, 1350, t, 1.3, 0.2, -6); pop(img, logo("PAL", 120), cx + 330, 1350, t, 1.35, 0.2, 6)
    paste(img, text_el("Fotos: Wikimedia Commons (créditos na tela)", font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC.append(s9)
MUS = os.environ.get("MUS", "Bushwick_Tarantella")
S = Short("/home/claude/q21/v", QUIZ, SC, "QUIZ • ADIVINHE O JOGADOR", ["night"] + ["boca", "boca2"] * 4 + ["verde"], MUS, float(os.environ.get("MOFF", "0")))
import types, inspect as _ins, engine as _EN
_src = _ins.getsource(_EN.Short.caption).replace("sp = 22", "sp = 36").replace("1.08 if k == cur", "1.04 if k == cur")
_ns = dict(_EN.__dict__); exec("\n".join(l[4:] for l in _src.splitlines()), _ns); S.caption = types.MethodType(_ns["caption"], S)

if __name__ == "__main__":
    ev = [("tambor_impacto", 0.0, 0.3), ("whoosh_grave", 0.0, 0.25)] + [("pop_1", 0.05 * j, 0.12) for j in range(4)]
    ev += [("glitch_1", 0.7, 0.4), ("tambor_impacto", 0.75, 0.3), ("ding", wq(0, "treinou", 1.7) - 0.1, 0.3),
           ("buzzer", wq(0, "duvido", 2.6) - 0.1, 0.12), ("carimbo", wq(0, "duvido", 2.6), 0.35)]
    for r in R:
        i = r[0]; s0_ = S.segs[i][0]
        for j in range(len(r[4])): ev.append(("whoosh_3", s0_ + 0.2 + 0.3 * j, 0.07))
        g0 = S.segs[i][1]; g1 = S.segs[i + 1][0]
        for k in range(3): ev.append(("tique", g0 + k * (g1 - g0) / 3, 0.35))
        ev += [("riser", g1 - 1.0, 0.12), ("ding", g1, 0.35), ("torcida_comemora", g1 + 0.05, 0.1), ("pop_1", g1 + 0.25, 0.15)]
    s9_ = S.segs[9][0]; ev += [("pop_1", s9_ + 0.3 + 0.12 * j, 0.1) for j in range(5)] + [("pop_1", s9_ + 0.9 + 0.1 * j, 0.1) for j in range(4)]
    sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import sfx_encaixe as SE
    for i in (1, 3, 5, 7, 9): ev.append(("whoosh_grave", SE.snap(S.segs[i][0]) - SE.pico("whoosh_grave"), 0.35))
    ev += [("pop_1", a, 0.3) for a, _ in S.segs[1:]] + [("tambor_impacto", a, 0.2) for a, _ in S.segs[1:]]
    main(S, extra=ev)
