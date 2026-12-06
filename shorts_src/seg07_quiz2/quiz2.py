"""SEG 07/12 12:30 — Adivinhe o jogador: 4 que vestiram GRÊMIO e PALMEIRAS (os finalistas da Copa do Brasil 2026).
Carreiras: en.wikipedia (infobox) + Gazeta Esportiva 04/12 (Marcos Rocha no Grêmio) + 90min. Fotos: Wikimedia Commons (crédito na tela)."""
import sys
sys.path.insert(0, "/home/claude/quiz2")
from extra import *
from scripts import QUIZ
import gfx as _G
_G.PALETTE["gblue"] = ((20, 110, 200), (6, 22, 60)); _G.PALETTE["pgreen"] = ((20, 150, 80), (4, 50, 28))
_G._grad.cache_clear()
D = "/home/claude/quiz2/img/"
GBLUE = (14, 110, 210)
R = [  # (seg pergunta, nome, nível, cor, carreira, foto)
    (1, "MARCOS ROCHA", "FÁCIL", GREEN, ["CAM", "PAL", "GRE"], "rocha"),
    (3, "ZÉ ROBERTO", "MÉDIO", AMB, ["RMA", "BAY", "SAN", "GRE", "PAL"], "ze"),
    (5, "FELIPE MELO", "DIFÍCIL", (255, 120, 40), ["CRU", "GRE", "JUV", "GAL", "PAL"], "melo"),
    (7, "LUCAS BARRIOS", "SÓ RAIZ", RED, ["CCO", "BVB", "GZE", "PAL", "GRE"], "barrios")]
FOCUS = {"rocha": (0.5, 0.22, 0.5), "ze": (0.5, 0.25, 0.55), "melo": (0.47, 0.17, 0.36), "barrios": (0.5, 0.17, 0.42)}  # (cx, cy, lado) em fração
CRED = json.load(open(D + "creditos.json")) if os.path.exists(D + "creditos.json") else {}
def cred(k):
    v = CRED.get(k); return f"Foto: {v[2]} / Wikimedia Commons, {v[1]}" if v else ""
def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d
@functools.lru_cache(8)
def face(k, sz):
    p = next((D + k + e for e in (".jpg", ".png") if os.path.exists(D + k + e)), None)
    if not p: return None
    im = Image.open(p).convert("RGB"); w, h = im.size; fx, fy, fs = FOCUS[k]; s = int(min(w, h, fs * h if h > w else fs * w))
    s = min(s, w, h); x0 = int(min(max(0, fx * w - s / 2), w - s)); y0 = int(min(max(0, fy * h - s / 2), h - s))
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
def mystery(sz, half=False):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if half:  # meio azul / meio verde: vestiu as duas camisas
        d.pieslice((0, 0, sz - 1, sz - 1), 90, 270, fill=GBLUE + (255,)); d.pieslice((0, 0, sz - 1, sz - 1), -90, 90, fill=(20, 140, 70, 255))
    else: d.ellipse((0, 0, sz - 1, sz - 1), fill=(20, 24, 34, 255))
    p = person(int(sz * 0.8), (25, 28, 38) if half else (60, 66, 80)); im.alpha_composite(p, ((sz - p.width) // 2, int(sz * 0.2)))
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255); o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    d = ImageDraw.Draw(o); d.ellipse((0, 0, sz - 1, sz - 1), outline=WHITE, width=max(6, sz // 40))
    d.text((sz / 2, sz * 0.48), "?", font=font("blk", int(sz * 0.5)), fill=AMB, anchor="mm", stroke_width=8, stroke_fill=INK); return o
def career(img, ks, y, t, t0, step=0.32, hl=True):
    n = len(ks); h = 165 if n <= 3 else (150 if n <= 4 else 132); gap = min(250, 990 / n); x0 = cx - gap * (n - 1) / 2
    d = ImageDraw.Draw(img)
    for j, k in enumerate(ks):
        x = x0 + gap * j; tj = t0 + step * j
        if j and t > tj - 0.05:
            xa = x - gap / 2; d.polygon([(xa - 14, y - 16), (xa + 12, y), (xa - 14, y + 16)], fill=WHITE)
        if hl and k in ("GRE", "PAL") and t > tj + 0.2:  # os dois finalistas ganham um halo
            col = GBLUE if k == "GRE" else (30, 200, 90); r = h * 0.62
            d.ellipse((x - r, y - r, x + r, y + r), outline=col + (255,), width=8)
        pop(img, logo(k, h), x, y, t, tj, 0.25, (-4, 3, -3, 4, -2, 3)[j])
def split_bg(img, t):
    """1º frame: tela rachada na diagonal azul (Grêmio) x verde (Palmeiras); a linha 'treme' no choque."""
    a = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(a)
    off = 60 * math.sin(t * 2.0) + (0 if t > 0.45 else 30 * math.sin(t * 60) * (1 - t / 0.45))
    d.polygon([(0, 0), (W * 0.62 + off, 0), (W * 0.38 + off, H), (0, H)], fill=GBLUE + (235,))
    d.polygon([(W * 0.62 + off, 0), (W, 0), (W, H), (W * 0.38 + off, H)], fill=(18, 130, 66, 235))
    d.line([(W * 0.62 + off, 0), (W * 0.38 + off, H)], fill=WHITE, width=12)
    img.alpha_composite(a)
def s0(img, t, T):
    split_bg(img, t)
    # escudos entram voando dos dois lados e se chocam no centro aos 0,35 s
    u = 0.6 + 0.4 * ease(t / 0.35); xg = -260 + (cx - 220 + 260) * u; xp = W + 260 - (W + 260 - (cx + 220)) * u
    hit = max(0.0, 1 - abs(t - 0.38) / 0.12)
    paste(img, logo("GRE", 360), xg + shake(t, 0.5, 14), 720, 1, 1.0 + 0.12 * hit, -6)
    paste(img, logo("PAL", 360), xp + shake(t, 0.5, 14), 720, 1, 1.0 + 0.12 * hit, 6)
    if 0.33 < t < 0.5: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - (t - 0.33) / 0.17)))))
    sc = 1.0 + 0.05 * math.sin(min(t, 0.4) * 8)
    paste(img, txt("VESTIRAM", 120, WHITE, 14), cx, 330, 1, sc, -3)
    paste(img, txt("AS DUAS", 150, AMB, 16), cx, 465, 1, sc, 2)
    for j in range(4): pop(img, mystery(205, True), 165 + 250 * j, 1060, t, 0.55 + 0.12 * j, 0.25, (-5, 4, -3, 5)[j])
    td = wt(0, "duvido", 3.0) - 0.1
    if t > td: pop(img, stamp("DUVIDO O 4º!", 100, RED), cx, 1300, t, td, 0.25, -5)
def make_q(r):
    i, name, lvl, col, ks, ph = r
    def sq(img, t, T):
        pop(img, chip(f"{R.index(r) + 1}/4", 60, WHITE, INK), 200, 330, t, 0.0, 0.25, -3)
        pop(img, chip(lvl, 60, INK if col in (GREEN, AMB) else WHITE, col), W - 260, 330, t, 0.05, 0.25, 3)
        sz = 440; paste(img, mystery(sz, True), cx + shake(t, S.segs[i][1] - S.segs[i][0] + 2.0, 10, 1.2), 650, 1)
        career(img, ks, 1010, t, 0.25)
        g0 = S.segs[i][1] - S.segs[i][0]; g1 = S.segs[i + 1][0] - S.segs[i][0]
        if t > g0:
            u = (t - g0) / (g1 - g0); n = 3 - min(2, int(u * 3)); paste(img, ring(230, 1 - u, n), cx, 1250, 1, 1.0 + 0.08 * max(0, 1 - ((u * 3) % 1) * 4))
    def sa(img, t, T):
        img.alpha_composite(rays(W, H, cx, 650, T, (150, 255, 170), 14, 60))
        if t < 0.18: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * (1 - t / 0.18)))))
        pop(img, chip(f"{R.index(r) + 1}/4", 60, WHITE, INK), 200, 330, t, -1)
        f = face(ph, 460); pop(img, f if f else jersey("", name, 380, (20, 120, 60)), cx, 660, t, 0.0, 0.3, -2)
        pop(img, check(120, True), cx + 210, 840, t, 0.1)
        pop(img, txt(name, 96 if len(name) < 13 else 84, WHITE, 12), cx, 945, t, 0.05, 0.25, 2)
        career(img, ks, 1130, 9, 0)
        c = cred(ph)
        if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, 1290, 0.9)
    return sq, sa
SC = [s0]
for r in R: SC += list(make_q(r))
def s9(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 45))
    pop(img, txt("QUANTOS VOCÊ", 110, WHITE, 12), cx, 420, t, 0.0, 0.25, -2); pop(img, txt("ACERTOU?", 140, AMB, 14), cx, 570, t, 0.1, 0.25, 2)
    for j in range(5): pop(img, chip(str(j), 90, INK if j < 4 else WHITE, WHITE if j < 4 else GREEN), 150 + 195 * j, 800, t, 0.3 + 0.12 * j, 0.25, (j % 2) * 6 - 3)
    tm = wt(9, "marca", 2.0) - 0.15
    if t > tm:
        pop(img, logo("GRE", 170), cx - 300, 1080, t, tm, 0.25, -6)
        pop(img, chip("MARCA UM GREMISTA", 60, WHITE, GBLUE), cx + 90, 1080, t, tm + 0.05, 0.25, 3)
SC.append(s9)
S = Short("/home/claude/quiz2/q", QUIZ, SC, "QUIZ • JOGOU NOS 2 FINALISTAS", ["dark"] + ["gblue", "pgreen"] * 4 + ["night"], "Take_a_Chance", 0)
if __name__ == "__main__":
    ev = [("whoosh_boom", 0.38 - 0.5, 0.4), ("tambor_impacto", 0.38, 0.35)]
    ev += [("pop_1", 0.55 + 0.12 * j, 0.12) for j in range(4)]
    ev.append(("buzzer", wt(0, "duvido", 3.0), 0.12))
    for r in R:
        i = r[0]; s0_ = S.segs[i][0]
        for j in range(len(r[4])): ev.append(("whoosh_3", s0_ + 0.25 + 0.32 * j, 0.07))
        g0 = S.segs[i][1]; g1 = S.segs[i + 1][0]
        for k in range(3): ev.append(("tique", g0 + k * (g1 - g0) / 3, 0.35))
        ev += [("riser", g1 - 1.0, 0.12), ("ding", g1, 0.35), ("torcida_comemora", g1 + 0.05, 0.1)]
    i9 = 9; s9_ = S.segs[i9][0]; ev += [("pop_1", s9_ + 0.3 + 0.12 * j, 0.1) for j in range(5)] + [("whoosh_2", s9_ + wt(9, "marca", 2.0) - 0.15, 0.15)]
    sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import sfx_encaixe as SE
    for i in (1, 3, 5, 7, 9): ev.append(("whoosh_grave", SE.snap(S.segs[i][0]) - SE.pico("whoosh_grave"), 0.35))
    main(S, extra=ev)
