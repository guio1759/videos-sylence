"""TER 22/12 12:30 — quadro "Qual desses NUNCA jogou no ___?" virado do avesso: ACHE O INOCENTE (Palmeiras x Corinthians).
Gancho atual: Yuri Alberto acertou a saída do Corinthians em 20/12 (ESPN, Prensa Mercosur). Todos os 12 nomes jogaram no Palmeiras; 9 também no Corinthians.
Carreiras: Goal "jogadores que atuaram nos dois no século" (Róger Guedes, Vágner Love, Roberto Carlos, César Sampaio); en.wikipedia (Edmundo 1996,
Leão 1983, Luizão 1999–2002, Neto 1989–93, Denílson, Evair); palmeiras.com.br/craques/rivaldo (Corinthians antes do Palmeiras); Lance (Edmundo 1996);
Dudu e o chapéu de 2015: pt.wikipedia + Goal + Gazeta Esportiva; Evair 1993: Gazeta Esportiva + Lance; Neto x Ribamar (12/07/1989): Gazeta Esportiva.
1º frame NOVO: parede de reconhecimento policial (linhas de altura) + 4 suspeitos com placa."""
import sys, os, json, functools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3/sab28b")
from extra import *
sys.modules.pop("scripts", None); sys.path.insert(0, HERE)
from scripts import QUIZ
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
D = "/home/claude/ter22/img/"; CX = W // 2
CRED = json.load(open(HERE + "/creditos.json")) if os.path.exists(HERE + "/creditos.json") else {}
FOCUS = {k: tuple(v) for k, v in json.load(open(HERE + "/focus.json")).items()} if os.path.exists(HERE + "/focus.json") else {}
PG = (18, 120, 66); PAPER = (244, 240, 230); DK = (26, 28, 34); SIL = (52, 56, 66)


def wq(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def shk(t, t0, amp, dur):
    return amp * math.sin((t - t0) * 70) * max(0, 1 - (t - t0) / dur) if t0 <= t < t0 + dur else 0


@functools.lru_cache(4)
def wall(top, bot):
    a = np.linspace(0, 1, H)[:, None]; c = (np.array(top) * (1 - a) + np.array(bot) * a)[:, None, :].repeat(W, 1)
    im = Image.fromarray(c.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im); dark = tuple(int(v * 0.72) for v in bot)
    for k, y in enumerate(range(240, H, 150)):
        d.line((0, y, W, y), fill=dark, width=6 if k % 2 == 0 else 2)
        if k % 2 == 0: d.text((22, y - 44), f"{2.10 - 0.1 * (k // 2):.2f}".replace(".", ","), font=F("anton", 34), fill=dark); d.text((W - 22, y - 44), f"{2.10 - 0.1 * (k // 2):.2f}".replace(".", ","), font=F("anton", 34), fill=dark, anchor="ra")
    return im


def scene_bg(img, T, top=(206, 212, 206), bot=(150, 162, 156)):
    img.paste(wall(top, bot))
    x = CX + 330 * math.sin(T * 1.1)  # holofote passeando
    m = Image.new("L", (W // 6, H // 6), 80); ImageDraw.Draw(m).polygon([(x / 6 - 25, 0), (x / 6 + 25, 0), (x / 6 + 120, H / 6), (x / 6 - 120, H / 6)], fill=0)
    m = m.filter(ImageFilter.GaussianBlur(14)).resize((W, H)); img.paste(Image.new("RGBA", (W, H), (10, 16, 14, 255)), (0, 0), m)


@functools.lru_cache(16)
def head(h, col=SIL):
    w = int(h * 0.95); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((w * .31, 0, w * .69, h * .5), fill=col); d.rounded_rectangle((w * .42, h * .4, w * .58, h * .62), 8, fill=col)
    d.pieslice((w * .04, h * .54, w * .96, h * 1.5), 180, 360, fill=col); return im


def fit(s, name, size, mw):
    f = F(name, size)
    while f.getlength(s) > mw: size -= 3; f = F(name, size)
    return f


@functools.lru_cache(64)
def mug(name, num, state=None, w=480, h=390):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    bgc = {None: (226, 230, 224), "ok": (176, 180, 178), "in": (70, 200, 120)}[state]
    d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=bgc + (255,), outline=DK if state != "in" else WHITE, width=8)
    for y in range(50, h - 120, 52): d.line((10, y, w - 10, y), fill=tuple(int(v * .82) for v in bgc), width=3)
    hd = head(250, SIL if state != "in" else (12, 84, 46)); im.alpha_composite(hd, (w // 2 - hd.width // 2, 28))
    d = ImageDraw.Draw(im); d.rounded_rectangle((26, h - 142, w - 26, h - 22), 12, fill=DK if state != "in" else (8, 70, 38), outline=WHITE, width=4)
    d.text((w / 2, h - 82), name, font=fit(name, "anton", 74, w - 90), fill=WHITE, anchor="mm")
    d.text((26, 14), f"Nº {num}", font=F("anton", 36), fill=DK)
    return im


def sticker(s, size, bgc=(255, 214, 0), fg=INK):
    el = text_el(s, F("anton", size), fg, 0, shadow=False); p = panel(el.width + 56, el.height + 28, bgc + (255,), 12, (0, 0, 0, 0))
    p.alpha_composite(el, (28, 14)); return p


ROUNDS = [  # seg pergunta, nomes, inocente, foto, nível, cor, selo, sub, escudo
    (2, ["RÓGER GUEDES", "VÁGNER LOVE", "DUDU", "ROBERTO CARLOS"], 2, "dudu", "FÁCIL", GREEN, "CHAPÉU NO RIVAL EM 2015", "PAL"),
    (4, ["DENÍLSON", "RIVALDO", "EDMUNDO", "LUIZÃO"], 0, "denilson", "MÉDIO", AMB, "SÃO PAULO E PALMEIRAS", "SAO"),
    (6, ["LEÃO", "CÉSAR SAMPAIO", "NETO", "EVAIR"], 3, "evair", "SÓ RAIZ", RED, "HERÓI DO TÍTULO DE 1993", "PAL")]
POS = [(CX - 255, 760), (CX + 255, 760), (CX - 255, 1190), (CX + 255, 1190)]


def cred(k):
    v = CRED.get(k); return f"Foto: {v[2]} / Wikimedia Commons, {v[1]}" if v else ""


@functools.lru_cache(8)
def poster(k, w=640):
    """foto inteira/recorte com foco em moldura branca"""
    p = next((D + k + e for e in (".jpg", ".png") if os.path.exists(D + k + e)), None); h = int(w * 1.02)
    o = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); ImageDraw.Draw(o).rounded_rectangle((0, 0, w + 39, h + 39), 18, fill=WHITE)
    if p:
        im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, (70, 200, 120, 255)); b.alpha_composite(im); im = b; iw, ih = im.size
        fx, fy, fs = FOCUS.get(k, (.5, .35, .9)); cw = min(iw, iw * fs); ch = min(ih, cw * h / w); cw = ch * w / h
        x0 = min(max(0, fx * iw - cw / 2), iw - cw); y0 = min(max(0, fy * ih - ch / 2), ih - ch)
        o.paste(im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((w, h), Image.LANCZOS), (20, 20))
    else:
        ImageDraw.Draw(o).rectangle((20, 20, w + 19, h + 19), fill=(40, 160, 90)); hd = head(int(h * .8), (12, 84, 46)); o.alpha_composite(hd, (20 + w // 2 - hd.width // 2, 20 + int(h * .2)))
    return o


@functools.lru_cache(8)
def ring(frac60, n, sz=210):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im); col = (GREEN, AMB, RED)[3 - n]
    d.ellipse((4, 4, sz - 4, sz - 4), fill=(15, 18, 26, 255), outline=WHITE, width=6); d.arc((14, 14, sz - 14, sz - 14), -90, -90 + 6 * frac60, fill=col, width=16)
    d.text((sz / 2, sz / 2), str(n), font=font("blk", 104), fill=WHITE, anchor="mm"); return im


def header(img, k, lvl, col, t):
    for j in range(3):
        c = AMB if j == k else ((60, 200, 120) if j < k else (60, 66, 76))
        pop(img, chip(f"RODADA {j + 1}", 38, INK if j <= k else (190, 195, 200), c), CX - 320 + 320 * j, 262, t, .04 * j, .2)
    pop(img, text_el("QUEM É O INOCENTE?", F("anton", 104), WHITE, 10), CX, 395, t, .08, .22, -1)
    pop(img, chip(lvl, 46, INK if col != RED else WHITE, col), CX, 508, t, .2, .22, -3)


def s0(img, t, T):  # parede + 4 suspeitos + 9 (Corinthians)
    scene_bg(img, T)
    tn = 0.3
    for j in range(4):
        x = 150 + 260 * j; hd = head(420, SIL); y = 1130 + 8 * math.sin(T * 5 + j)
        paste(img, hd, x, y, 1, 1.0)
        pl = panel(214, 116, DK + (255,), 10, (255, 255, 255, 255)); d = ImageDraw.Draw(pl); d.text((107, 56), "?", font=F("anton", 86), fill=AMB, anchor="mm")
        paste(img, pl, x, y + 150, 1, 1, (j % 2) * 6 - 3)
        if t > .62 + .13 * j: paste(img, logo("COR", 150), x + shk(t, .62 + .13 * j, 10, .25), y - 20, 1, 1.7 - .7 * ease((t - .62 - .13 * j) / .14))
    z = 1.35 - .35 * ease(t / .22)
    paste(img, text_el("9", F("anton", 430), AMB, 20), CX - 250, 480, 1, z, -4)
    paste(img, logo("PAL", 280), CX + 200, 430 + shk(t, .05, 14, .3), 0 if t > wq(0, "corinthians", 1.9) else 1, z, 4)
    pop(img, sticker("JOGARAM NO RIVAL", 92, (214, 30, 36), WHITE), CX, 760, t, tn, .22, -3)
    flash(img, t, tn, (255, 255, 255), 130)
    flash(img, t, .62, (255, 40, 40), 110)
    tc = wq(0, "corinthians", 1.9) - .08
    if t > tc: flash(img, t, tc, (0, 0, 0), 170); paste(img, logo("COR", 400), CX + 200 + shk(t, tc, 18, .3), 440, 1, 1.8 - .8 * ease((t - tc) / .16), -4)


def s1(img, t, T):  # só um é inocente
    scene_bg(img, T, (150, 158, 154), (70, 78, 76))
    pop(img, text_el("SÓ 1 É", F("anton", 170), WHITE, 14), CX, 400, t, 0, .22, -2)
    ti = wq(1, "inocente", 1.3) - .1
    for j in range(4):
        x = 150 + 260 * j; on = t > ti and j == 2
        paste(img, head(420, (24, 170, 92) if on else (30, 33, 40)), x, 1080 + (-40 * back((t - ti) / .2) if on else 0), 1, 1.12 if on else 1)
        if not (j == 2): pop(img, logo("COR", 130), x, 1060, t, .15 + .1 * j, .2)
    if t > ti:
        flash(img, t, ti, (120, 255, 170), 190); pop(img, sticker("INOCENTE", 170, (34, 180, 98), WHITE), CX, 650, t, ti, .22, -4)
    tv = wq(1, "valendo", 2.0) - .1
    if t > tv: flash(img, t, tv); pop(img, stamp("VALENDO!", 130, RED), CX, 1390, t, tv, .22, -5)


def make_round(k, r):
    i, names, imp, ph, lvl, col, sub, esc = r

    def q(img, t, T):
        scene_bg(img, T); header(img, k, lvl, col, t)
        for j, nm in enumerate(names): pop(img, mug(nm, j + 1), *POS[j], t, .22 + .17 * j, .24, (-1.5, 1.5, 1, -1)[j])
        g0 = S.segs[i][1] - S.segs[i][0]; g1 = S.segs[i + 1][0] - S.segs[i][0]
        if t > g0:
            u = min(.999, (t - g0) / (g1 - g0)); paste(img, ring(int(60 * (1 - u)), 3 - int(u * 3)), CX, 975, 1, 1 + .14 * max(0, 1 - ((u * 3) % 1) * 4))

    def a(img, t, T):
        scene_bg(img, T); header(img, k, lvl, col, 9); tp = .75
        for j, nm in enumerate(names):
            x, y = POS[j]; inn = j == imp; tj = .08 + .12 * (j - (j > imp))
            paste(img, mug(nm, j + 1, "in" if inn else ("ok" if t > tj else None)), x + (0 if inn else shk(t, tj, 14, .25)), y, 1, 1.06 if inn else 1, 0)
            if not inn and t > tj: paste(img, logo("COR", 210), x + 130, y - 70, 1, 1.7 - .7 * ease((t - tj) / .14), 8)
        flash(img, t, 0, (110, 255, 165), 190, .15)
        if t > tp:
            img.alpha_composite(Image.new("RGBA", (W, H), (6, 26, 16, int(238 * min(1, (t - tp) / .15)))))
            flash(img, t, tp, (255, 255, 255), 200)
            img.alpha_composite(rays(W, H, CX, 800, T, (120, 255, 170), 14, 40))
            pop(img, text_el(names[imp], F("anton", 150), WHITE, 12), CX, 320, t, tp, .22, -1)
            pop(img, poster(ph), CX, 790, t, tp + .05, .26, -2.5)
            if cred(ph) and t > tp + .2: paste(img, text_el(cred(ph), font("sb", 24), (240, 240, 240), 3), CX, 1090, .98)
            pop(img, stamp("INOCENTE", 120, (34, 200, 104)), CX + shk(t, tp + .3, 14, .25), 1225, t, tp + .3, .2, -6)
            pop(img, logo(esc, 190), CX + 335, 520, t, tp + .45, .24, 8)
            pop(img, sticker(sub, 66), CX, 1385, t, tp + 0.85, .22, 2)
    return q, a


def s_neto(img, t, T):  # troca Neto x Ribamar, 1989
    scene_bg(img, T, (92, 88, 84), (30, 28, 28))
    pop(img, sticker("A QUE MAIS DÓI", 96, (214, 30, 36), WHITE), CX, 330, t, 0, .22, -3)
    tt = wq(8, "trocou", 1.4) - .1; tn = wq(8, "neto", 1.8) - .12; tr = wq(8, "ribamar", 2.3) - .1; tc = wq(8, "campeao", 3.5) - .1
    pop(img, chip("JULHO DE 1989", 48, INK, WHITE), CX, 460, t, .3, .22, 2)
    u = ease((t - tt) / .3)
    if t <= tn:
        pop(img, logo("PAL", 330), CX - 250, 800, t, .1, .24, -4); pop(img, logo("COR", 350), CX + 250, 800, t, .55, .24, 4)
    if t > tn:
        pop(img, poster("neto", 430), CX - 250, 800, t, tn, .25, -3)
        pop(img, text_el("NETO", F("anton", 100), WHITE, 10), CX - 250, 1085, t, tn + .08, .2)
    if t > tr:
        p = Image.new("RGBA", (470, 479), (0, 0, 0, 0)); d = ImageDraw.Draw(p); d.rounded_rectangle((0, 0, 469, 478), 18, fill=WHITE); d.rectangle((20, 20, 449, 458), fill=(30, 140, 80)); hd = head(340, (10, 70, 38)); p.alpha_composite(hd, (235 - hd.width // 2, 118))
        pop(img, p, CX + 250, 800, t, tr, .25, 3); pop(img, text_el("RIBAMAR", F("anton", 100), WHITE, 10), CX + 250, 1085, t, tr + .08, .2)
    if t > tt:
        d = ImageDraw.Draw(img)
        for y, s in ((760, 1), (850, -1)):
            a, b = CX - 75 * s, CX - 75 * s + 150 * s * u; d.line((a, y, b, y), fill=INK, width=40); d.line((a, y, b, y), fill=AMB, width=24)
            if u > .9: d.polygon([(b + 34 * s, y), (b - 18 * s, y - 42), (b - 18 * s, y + 42)], fill=AMB, outline=INK)
    pop(img, logo("COR", 150), CX - 250, 575 - 0, t, tn + .3, .2, -6); pop(img, logo("PAL", 150), CX + 250, 575, t, tr + .2, .2, 6)
    if cred("neto") and t > tn + .2: paste(img, text_el(cred("neto"), font("sb", 24), (240, 240, 240), 3), CX, 1165, .95)
    if t > tc:
        flash(img, t, tc); pop(img, stamp("CAMPEÃO EM 1990", 88, (240, 200, 40)), CX + shk(t, tc, 16, .3), 1300, t, tc, .22, -3)


def s_end(img, t, T):
    scene_bg(img, T, (30, 150, 84), (8, 60, 34))
    pop(img, text_el("QUANTOS", F("anton", 170), WHITE, 14), CX, 360, t, 0, .22, -2); pop(img, text_el("INOCENTES?", F("anton", 170), AMB, 14), CX, 550, t, .12, .22, 2)
    tz = wq(9, "zero", 2.0) - .2
    for j in range(4):
        on = t > tz + .12 * j; pop(img, sticker(str(j), 170, AMB if on else WHITE), CX - 345 + 230 * j, 860, t, .3 + .1 * j, .22, (j % 2) * 8 - 4)
    for j, k in enumerate(("dudu", "denilson", "evair")): pop(img, poster(k, 260), CX - 320 + 320 * j, 1190, t, .7 + .15 * j, .24, (-4, 2, 4)[j])
    c = [f"{v[2]} ({v[1]})" for v in CRED.values()]
    if c and T > S.total - 3:
        for q, l in enumerate(["Fotos (Wikimedia Commons):", " • ".join(c[:2]), " • ".join(c[2:])]): paste(img, text_el(l, font("sb", 21), (235, 235, 235), 3), CX, H - 250 + 34 * q, .9)


SC = [s0, s1]
for k, r in enumerate(ROUNDS): SC += list(make_round(k, r))
SC += [s_neto, s_end]
S = Short("/home/claude/ter22", QUIZ, SC, "PALMEIRAS X CORINTHIANS", list(__import__("gfx").PALETTE)[0], "Big_Rock", 0)

if __name__ == "__main__":
    import sfx_encaixe as SE
    s = [a for a, _ in S.segs]; P = lambda n, t, g: (n, max(0, t - SE.pico(n)), g)
    ev = [P("tambor_impacto", .08, .4), P("camera_click", .3, .5), P("bass_hit", .3, .3)] + [P("carimbo", .62 + .13 * j, .3) for j in range(4)]
    ti = s[1] + wq(1, "inocente", 1.3) - .1; tv = s[1] + wq(1, "valendo", 2.) - .1
    ev += [("pop_1", s[1] + .15 + .1 * j, .15) for j in (0, 1, 3)] + [P("ding", ti, .3), P("carimbo", tv, .4), P("tambor_impacto", tv, .25)]
    for r in ROUNDS:
        i = r[0]; imp = r[2]; g0 = S.segs[i][1]; g1 = s[i + 1]
        ev += [P("camera_click", s[i] + .3 + .17 * j, .28) for j in range(4)]
        for q in range(3): ev += [("tique", g0 + q * (g1 - g0) / 3, .55), ("pop_1", g0 + q * (g1 - g0) / 3, .2)]
        ev += [("riser", g1 - 1.0, .12)] + [P("carimbo", g1 + .1 + .12 * j, .3) for j in range(3)]
        ev += [P("ding", g1 + .78, .4), ("torcida_comemora", g1 + .75, .1), P("tambor_impacto", g1 + 1.07, .3), P("pop_1", g1 + 1.62, .3)]
    n = s[8]; ev += [P("whoosh_grave", n + wq(8, "trocou", 1.4) - .05, .35), P("camera_click", n + wq(8, "neto", 1.8) - .05, .35), P("camera_click", n + wq(8, "ribamar", 2.3) - .05, .35),
           ("buzzer", n + wq(8, "ribamar", 2.3) + .3, .08), P("tambor_impacto", n + wq(8, "campeao", 3.5) - .05, .4), ("torcida_aww", n + wq(8, "campeao", 3.5), .14)]
    ev += [("pop_1", n + .1, .2), ("pop_1", n + .55, .2), P("tambor_impacto", wq(0, "corinthians", 1.9) - .05, .4)]
    e = s[9]; ev += [("pop_1", e + .3 + .1 * j, .18) for j in range(4)] + [P("camera_click", e + .75 + .15 * j, .25) for j in range(3)] + [("pop_1", e + wq(9, "zero", 2.) - .2 + .12 * j, .2) for j in range(4)]
    ev += [P("whoosh_grave", SE.snap(a), .3) for a in s[1:]]
    for tt in (.3, 1.9, 2.67, 4.57, 10.07, 10.83, 12.9, 16.6, 19.3, 23.53, 24.3, 26.53, 29.93, 31.13): ev += [P("swish_1", tt, .55), P("pop_1", tt, .4)]
    main(S, extra=ev)
