"""SEG 14/12 12:30 — Adivinhe o jogador: os 4 nomes mais quentes do MERCADO DA BOLA (dez/2026).
Carreiras: en.wikipedia (infobox) — Ganso (Santos, São Paulo, Sevilla, [Amiens], Fluminense), Danilo (Palmeiras, Nottingham Forest, Botafogo),
Yuri Alberto (Santos, Internacional, Zenit, Corinthians), Carlos Vinícius (Napoli, [Rio Ave, Monaco], Benfica, Tottenham, [PSV], Fulham, Galatasaray, Grêmio).
Fatos: Lance 12/12 (Ganso deixa o Flu, contrato até 31/12), Terra 11/12 (Danilo: Santos e Palmeiras; Yuri liminar), Tribuna 12/12 (Palmeiras x Santos por Danilo),
SBT/O Liberal 11/12 (liminar do Yuri), Lance/Flashscore (pré-contrato Carlos Vinícius com o Vasco para 2027), Mourinho técnico do Tottenham em 2020/21.
1º frame NOVO: painel de aeroporto "SAÍDAS 2027" com letras girando (os quizzes anteriores abriam com escudos se chocando)."""
import sys, os, json, string
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/wq"); sys.path.insert(0, HERE)
import hx
from hx import *
sys.modules.pop("scripts", None); sys.path.insert(0, HERE)
from scripts import QUIZ
import gfx as _G
_G.PALETTE["board"] = ((22, 24, 30), (4, 5, 8)); _G.PALETTE["mkt"] = ((24, 60, 120), (6, 14, 40)); _G.PALETTE["mkt2"] = ((110, 30, 60), (30, 6, 18))
_G._grad.cache_clear()
D = "/home/claude/wq/img/"
YEL2 = (255, 205, 0)
R = [  # (seg pergunta, nome, nível, cor, carreira, foto, destino/status)
    (1, "GANSO", "FÁCIL", GREEN, ["SAN", "SAO", "SEV", "FLU"], "ganso", "SAI DO FLU"),
    (3, "DANILO", "MÉDIO", AMB, ["PAL", "NFO", "BOT"], "danilo", "PALMEIRAS x SANTOS"),
    (5, "YURI ALBERTO", "DIFÍCIL", (255, 120, 40), ["SAN", "INT", "ZEN", "COR"], "yuri", "LIMINAR: LIVRE"),
    (7, "CARLOS VINÍCIUS", "SÓ RAIZ", RED, ["NAP", "BEN", "TOT", "FUL", "GAL", "GRE"], "cv", "FECHOU COM O VASCO")]
FOCUS = {"ganso": (0.5, 0.25, 0.5), "danilo": (0.5, 0.25, 0.5), "yuri": (0.5, 0.25, 0.5), "cv": (0.5, 0.25, 0.5)}
if os.path.exists(D + "focus.json"): FOCUS.update({k: tuple(v) for k, v in json.load(open(D + "focus.json")).items()})
CRED = json.load(open(D + "creditos.json")) if os.path.exists(D + "creditos.json") else {}


def cred(k):
    v = CRED.get(k)
    if not v: return ""
    return f"Foto: {v[2]} / Wikimedia Commons, {v[1]}" if v[2] else f"Foto: Wikimedia Commons, {v[1]}"


def wq(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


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


@functools.lru_cache(4)
def mystery(sz):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, sz - 1, sz - 1), fill=(20, 24, 34, 255))
    p = person(int(sz * 0.8), (60, 66, 80)); im.alpha_composite(p, ((sz - p.width) // 2, int(sz * 0.2)))
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255); o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    d = ImageDraw.Draw(o); d.ellipse((0, 0, sz - 1, sz - 1), outline=WHITE, width=max(6, sz // 40))
    d.text((sz / 2, sz * 0.48), "?", font=font("blk", int(sz * 0.5)), fill=AMB, anchor="mm", stroke_width=8, stroke_fill=INK); return o


def career(img, ks, y, t, t0, step=0.3):
    n = len(ks); h = 140 if n <= 3 else (128 if n <= 4 else 100); gap = min(250, 1000 / n); x0 = cx - gap * (n - 1) / 2
    d = ImageDraw.Draw(img)
    for j, k in enumerate(ks):
        x = x0 + gap * j; tj = t0 + step * j
        if j and t > tj - 0.05:
            xa = x - gap / 2; d.polygon([(xa - 12, y - 14), (xa + 10, y), (xa - 12, y + 14)], fill=WHITE)
        r_ = h * 0.66
        if t > tj: d.ellipse((x - r_, y - r_, x + r_, y + r_), fill=(245, 245, 248))
        el = logo(k, h) if os.path.exists(LOG + k + ".png") else chip(k, 40, WHITE, INK)
        pop(img, el, x, y, t, tj, 0.25, (-4, 3, -3, 4, -2, 3)[j])


# ---- painel de aeroporto (split-flap) ----
FL = string.ascii_uppercase + "?"


def flap_cell(ch, w, h, roll=0.0):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 6, fill=(28, 30, 36)); d.line((2, h / 2, w - 3, h / 2), fill=(8, 8, 10), width=3)
    if ch.strip(): d.text((w / 2, h / 2 + (roll * h * 0.3)), ch, font=F("anton", int(h * 0.78)), fill=(255, 214, 60) if roll == 0 else (200, 200, 200), anchor="mm")
    return im


def flap_row(img, s, x, y, t, t0, cw=48, ch=74, seed=0):
    rng = random.Random(seed)
    for k, c in enumerate(s):
        tk = t0 + 0.04 * k; settle = tk + 0.35 + rng.uniform(0, 0.15)
        if t < tk: shown, roll = " ", 0
        elif t < settle: shown, roll = FL[int((t * 30 + k * 7) % len(FL))], 0.5
        else: shown, roll = c, 0
        img.alpha_composite(flap_cell(shown, cw, ch, roll), (int(x + k * (cw + 6)), int(y)))


BOARD = [("FLU", "????? ", "SAÍDA"), ("BOT", "??????", "ALVO"), ("COR", "??????", "LIVRE"), ("GRE", "??????", "VASCO")]


def s0(img, t, T):
    d = ImageDraw.Draw(img)
    hd = panel(1000, 120, (255, 205, 0, 255), 18, (0, 0, 0, 0)); ImageDraw.Draw(hd).text((40, 60), "SAÍDAS  2027", font=F("anton", 86), fill=INK, anchor="lm")
    ImageDraw.Draw(hd).text((960, 60), "MERCADO DA BOLA", font=font("blk", 34), fill=INK, anchor="rm")
    zoom = 1.0 + 0.10 * max(0, 1 - t / 0.25)
    paste(img, hd, cx, 330, 1, zoom, -1)
    for r, (lg, nm, st) in enumerate(BOARD):
        y = 470 + r * 150
        paste(img, logo(lg, 104), 120, y + 37, 1)
        flap_row(img, nm, 200, y, t, 0.05 + 0.12 * r, 52, 78, r)
        stc = {"SAÍDA": RED, "ALVO": AMB, "LIVRE": GREEN, "VASCO": (60, 140, 255)}[st]
        if t > 0.6 + 0.12 * r: pop(img, chip(st, 40, WHITE, stc), 880, y + 39, t, 0.6 + 0.12 * r, 0.2)
    td = wq(0, "duvido", 2.0) - 0.1
    if t > td:
        flash(img, t, td, (255, 255, 255), 160)
        pop(img, mystery(210), cx - 330, 1225, t, td, 0.25, -5)
        pop(img, stamp("DUVIDO O 4º!", 92, RED), cx + 120, 1230, t, td + 0.1, 0.22, -6)


def make_q(r):
    i, name, lvl, col, ks, ph, st = r

    def sq(img, t, T):
        pop(img, chip(f"{R.index(r) + 1}/4", 60, WHITE, INK), 200, 330, t, 0.0, 0.25, -3)
        pop(img, chip(lvl, 60, INK if col in (GREEN, AMB) else WHITE, col), W - 260, 330, t, 0.05, 0.25, 3)
        g0 = S.segs[i][1] - S.segs[i][0]; g1 = S.segs[i + 1][0] - S.segs[i][0]
        paste(img, mystery(420), cx + shake(t, g1, 8, 1.2), 640, 1)
        career(img, ks, 1000, t, 0.2)
        if t > g0:
            u = (t - g0) / (g1 - g0); n = 3 - min(2, int(u * 3)); paste(img, ring(220, 1 - u, n), cx, 1240, 1, 1.0 + 0.08 * max(0, 1 - ((u * 3) % 1) * 4))

    def sa(img, t, T):
        img.alpha_composite(rays(W, H, cx, 640, T, (150, 255, 170), 14, 60))
        if t < 0.18: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * (1 - t / 0.18)))))
        pop(img, chip(f"{R.index(r) + 1}/4", 60, WHITE, INK), 200, 330, t, -1)
        f = face(ph, 440); pop(img, f if f else jersey2(name.split()[0], 0, 360, (20, 120, 60), WHITE, WHITE), cx, 640, t, 0.0, 0.3, -2)
        pop(img, check(110, True), cx + 200, 820, t, 0.1)
        pop(img, txt(name, 92 if len(name) < 13 else 76, WHITE, 12), cx, 925, t, 0.05, 0.25, 2)
        career(img, ks, 1075, 9, 0)
        pop(img, sticker(st, 46), cx, 1250, t, 0.25, 0.2, -3)
        c = cred(ph)
        if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, 1335, 0.9)
    return sq, sa


SC = [s0]
for r in R: SC += list(make_q(r))


def s9(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 45))
    pop(img, txt("QUANTOS VOCÊ", 110, WHITE, 12), cx, 420, t, 0.0, 0.25, -2); pop(img, txt("ACERTOU?", 140, AMB, 14), cx, 570, t, 0.1, 0.25, 2)
    for j in range(5): pop(img, chip(str(j), 90, INK if j < 4 else WHITE, WHITE if j < 4 else GREEN), 150 + 195 * j, 800, t, 0.3 + 0.12 * j, 0.25, (j % 2) * 6 - 3)
    for j, r in enumerate(R):
        f = face(r[5], 170)
        if f: pop(img, f, 210 + 220 * j, 1080, t, 0.9 + 0.1 * j, 0.25, (j % 2) * 8 - 4)
    if T > S.total - 2.5: paste(img, text_el("Fotos: Wikimedia Commons (créditos na tela)", font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC.append(s9)
S = Short("/home/claude/wq/v", QUIZ, SC, "QUIZ • MERCADO DA BOLA 2027", ["board"] + ["mkt", "mkt2"] * 4 + ["night"], "Rising_Game", 0)
hx.S = S
import types, inspect as _ins, engine as _EN
_src = _ins.getsource(_EN.Short.caption).replace("sp = 22", "sp = 36").replace("1.08 if k == cur", "1.04 if k == cur")
_ns = dict(_EN.__dict__); exec("\n".join(l[4:] for l in _src.splitlines()), _ns); S.caption = types.MethodType(_ns["caption"], S)

if __name__ == "__main__":
    ev = [("tambor_impacto", 0.0, 0.3), ("whoosh_grave", 0.0, 0.25)]
    ev += [("tecla", 0.05 + 0.12 * r + 0.04 * k, 0.05) for r in range(4) for k in range(0, 6, 2)]
    ev += [("pop_1", 0.6 + 0.12 * r, 0.12) for r in range(4)]
    ev += [("buzzer", wq(0, "duvido", 2.0) - 0.1, 0.12), ("carimbo", wq(0, "duvido", 2.0), 0.35)]
    for r in R:
        i = r[0]; s0_ = S.segs[i][0]
        for j in range(len(r[4])): ev.append(("whoosh_3", s0_ + 0.2 + 0.3 * j, 0.07))
        g0 = S.segs[i][1]; g1 = S.segs[i + 1][0]
        for k in range(3): ev.append(("tique", g0 + k * (g1 - g0) / 3, 0.35))
        ev += [("riser", g1 - 1.0, 0.12), ("ding", g1, 0.35), ("torcida_comemora", g1 + 0.05, 0.1), ("pop_1", g1 + 0.25, 0.15)]
    s9_ = S.segs[9][0]; ev += [("pop_1", s9_ + 0.3 + 0.12 * j, 0.1) for j in range(5)] + [("pop_1", s9_ + 0.9 + 0.1 * j, 0.1) for j in range(4)]
    sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import sfx_encaixe as SE
    for i in (1, 3, 5, 7, 9): ev.append(("whoosh_grave", SE.snap(S.segs[i][0]) - SE.pico("whoosh_grave"), 0.35))
    main(S, extra=ev)
