"""QUI 10/12 19:30 — polêmica do dia: Corinthians pode perder André e Yuri Alberto na Justiça (salários/FGTS atrasados).
Fontes: Lance (09/12, liminar do André; Yuri oferecido ao Santos), ogol/tvsimbrasil (liminar, Napoli €15 mi),
Vavel/Sportbuzz (Yuri pediu rescisão em 03/12), Terra (Yuri oferecido ao Santos).
Visual: papel com textura + marca-texto + traço à mão (regra dos números de 10/12) alternando com fundo escuro."""
import sys, random
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/w1")
from extra import *
sys.modules.pop("scripts", None)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["blk"] = ((30, 30, 34), (6, 6, 8))
YEL = (255, 214, 0); PAPER = (238, 231, 216); PINK = (204, 30, 38)
D = "/home/claude/w1"


@functools.lru_cache(2)
def _paper(w, h):
    rng = np.random.default_rng(7)
    base = np.ones((h, w, 3), np.float32) * np.array(PAPER, np.float32)
    base += rng.normal(0, 7, (h // 2, w // 2, 1)).repeat(2, 0).repeat(2, 1)[:h, :w]
    y, x = np.mgrid[0:h, 0:w]; r = np.sqrt(((x - w / 2) / w) ** 2 + ((y - h / 2) / h) ** 2); base *= (1 - 0.28 * np.clip(r - 0.2, 0, 1))[..., None]
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB"); d = ImageDraw.Draw(im)
    for _ in range(320):
        x0, y0 = rng.integers(0, w), rng.integers(0, h); L = rng.integers(8, 40); a = rng.uniform(0, math.pi)
        d.line((x0, y0, x0 + L * math.cos(a), y0 + L * math.sin(a)), fill=(214, 205, 188), width=1)
    return im.convert("RGBA")


def paper(img, T):
    p = _paper(W + 80, H + 80); ox = int(40 + 30 * math.sin(T * 0.4)); oy = int(40 + 20 * math.cos(T * 0.3))
    img.paste(p.crop((ox, oy, ox + W, oy + H)), (0, 0))


def wob(pts, amp, seed):
    r = random.Random(seed); return [(x + r.uniform(-amp, amp), y + r.uniform(-amp, amp)) for x, y in pts]


def hline(d, x0, y0, x1, y1, u, col=PINK, w=12, seed=1):
    if u <= 0: return
    n = 18; pts = [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n + math.sin(k * 0.9 + seed) * 4) for k in range(n + 1)]
    pts = wob(pts, 2, seed)[:max(2, int((n + 1) * min(1, u)))]; d.line(pts, fill=col, width=w, joint="curve")


def hcircle(d, cx_, cy, rx, ry, u, col=PINK, w=9, seed=3):
    if u <= 0: return
    n = 60; pts = []
    for k in range(int(n * min(1, u)) + 1):
        a = -2.2 + 2 * math.pi * 1.12 * k / n; f = 1 + 0.06 * math.sin(k * 0.35 + seed)
        pts.append((cx_ + rx * f * math.cos(a), cy + ry * f * math.sin(a)))
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")


def harrow(d, x0, y0, x1, y1, u, col=PINK, w=9, seed=5):
    if u <= 0: return
    mx, my = (x0 + x1) / 2 + (y1 - y0) * 0.18, (y0 + y1) / 2 - (x1 - x0) * 0.18
    n = 20; pts = []
    for k in range(int(n * min(1, u)) + 1):
        s = k / n; pts.append(((1 - s) ** 2 * x0 + 2 * (1 - s) * s * mx + s * s * x1, (1 - s) ** 2 * y0 + 2 * (1 - s) * s * my + s * s * y1))
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")
    if u >= 1:
        a = math.atan2(y1 - my, x1 - mx)
        for da in (2.6, -2.6): d.line((x1, y1, x1 + 40 * math.cos(a + da), y1 + 40 * math.sin(a + da)), fill=col, width=w)


def marker(img, box, u, col=YEL, alpha=170, seed=2):
    if u <= 0: return
    x0, y0, x1, y1 = box; x1 = x0 + (x1 - x0) * min(1, u)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = random.Random(seed)
    pts = [(x0 + (x1 - x0) * k / 8, y0 + r.uniform(-6, 6)) for k in range(9)] + [(x0 + (x1 - x0) * k / 8, y1 + r.uniform(-6, 6)) for k in range(8, -1, -1)]
    d.polygon(pts, fill=col + (alpha,)); img.alpha_composite(lay)


def ink(s, size, col=INK, fn="anton"):  # texto de tinta (sem contorno) para o papel
    f = F(fn, size); w = int(f.getlength(s)) + 20; bb = f.getbbox(s)
    im = Image.new("RGBA", (w, bb[3] + 20), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 0), s, font=f, fill=col); return im


def shadowed(img, el, x, y, rot=0, op=140):
    el = el.rotate(rot, expand=True, resample=Image.BICUBIC) if rot else el
    s = Image.new("RGBA", (el.width + 80, el.height + 80), (0, 0, 0, 0)); s.paste((0, 0, 0, op), (40, 52), el.split()[3])
    s = s.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(s, (int(x - s.width / 2), int(y - s.height / 2 + 10))); img.alpha_composite(el, (int(x - el.width / 2), int(y - el.height / 2)))


def ptag(w, h, title, val, top=PINK):  # etiqueta de preço física
    im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(252, 251, 246)); d.rounded_rectangle((0, 0, w - 1, h * 0.26), 18, fill=top)
    d.rectangle((0, h * 0.13, w - 1, h * 0.26), fill=top)
    d.text((w / 2, h * 0.13), title, font=font("blk", 44), fill=WHITE, anchor="mm")
    fs = 210; fv = F("anton", fs)
    while fv.getlength(val) > w * 0.84: fs -= 6; fv = F("anton", fs)
    d.text((w / 2, h * 0.62), val, font=fv, fill=INK, anchor="mm"); d.ellipse((w / 2 - 14, h * 0.9 - 14, w / 2 + 14, h * 0.9 + 14), fill=(200, 196, 186))
    return im


def jersey2(name, num, w=380, body=WHITE, trim=INK, fg=INK):
    w = int(w); h = int(w * 1.05); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    poly = [(w * .3, 0), (w * .7, 0), (w, h * .18), (w * .88, h * .38), (w * .78, h * .3), (w * .78, h), (w * .22, h), (w * .22, h * .3), (w * .12, h * .38), (0, h * .18)]
    d.polygon(poly, fill=body, outline=trim, width=8); d.arc((w * .38, -h * .08, w * .62, h * .1), 0, 180, fill=trim, width=10)
    f = F("anton", int(w * 0.16));
    while f.getlength(name) > w * 0.52: f = F("anton", f.size - 2)
    d.text((w / 2, h * .32), name, font=f, fill=fg, anchor="mm")
    if num: d.text((w / 2, h * .66), str(num), font=F("anton", int(w * .42)), fill=fg, anchor="mm")
    else: d.ellipse((w*.4, h*.55, w*.6, h*.75), outline=fg, width=10)
    return im


def emo(img, name, x, y, t, t0, sz=170):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def sticker(s, size=62): return chip(s, size, INK, YEL, "blk", 0.5, 0.25)


# ---------------- cenas ----------------
def s0(img, t, T):  # €15 MI -> ZERO
    paper(img, T); d = ImageDraw.Draw(img)
    tz = wt(0, "zero", 1.66) - 0.05; tp = wt(0, "podem", 0.98) - 0.05
    sc = 1.0 + (0.18 * max(0, 1 - (t - tp) / 0.2) if t > tp else 0)
    el = ink("€15 MI", 360)
    x0 = 50; y = 470
    marker(img, (x0, y + 70, x0 + el.width * ease(t / 0.45), y + el.height - 20), min(1, t / 0.45))
    paste(img, el, x0 + el.width / 2, y + el.height / 2, 1, sc, 0, True)
    paste(img, ink("de euros", 70, (90, 80, 70), "caveat"), x0 + 160, y + el.height + 30, 1)
    if t > tp: hline(d, x0, y + el.height * 0.55, x0 + el.width, y + el.height * 0.45, (t - tp) / 0.35, PINK, 22, 4)
    paste(img, logo("COR", 260), W - 200, 330, 1, 1.0, 8 + shake(t, tz, 10))
    if t > tz:
        flash(img, t, tz, (255, 40, 40), 190)
        pop(img, stamp("ZERO", 240, PINK), cx + shake(t, tz, 26), 1190, t, tz, 0.2, -8)
        emo(img, "caveira", 900, 1390, t, tz + 0.25, 140)


def s1(img, t, T):  # liminar do André
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 60)))
    pop(img, jersey2("ANDRÉ", 0, 340), 240, 700, t, 0.0, 0.25, -6)
    pop(img, chip("VOLANTE", 44, INK, WHITE), 240, 950, t, 0.2, 0.22, -3)
    doc = Image.new("RGBA", (560, 660), (0, 0, 0, 0)); dd = ImageDraw.Draw(doc)
    dd.rectangle((0, 0, 559, 659), fill=(250, 248, 240)); dd.rectangle((0, 0, 559, 90), fill=(30, 30, 34))
    dd.text((280, 45), "JUSTIÇA DO TRABALHO", font=font("blk", 36), fill=WHITE, anchor="mm")
    dd.text((40, 130), "LIMINAR", font=F("anton", 110), fill=INK)
    dd.text((40, 270), "rescisão indireta", font=F("caveat", 64), fill=(60, 60, 70))
    for k in range(6): dd.line((40, 380 + k * 40, 520 - (k % 3) * 60, 380 + k * 40), fill=(190, 186, 176), width=8)
    tl = wt(1, "liminar", 0.9) - 0.1
    if t > tl:
        ex = back(min(1, (t - tl) / 0.3)); shadowed(img, doc.resize((int(480 * (0.3 + 0.7 * ex)), int(566 * (0.3 + 0.7 * ex)))), 770, 760, 4)
    tv = wt(1, "livre", 2.3) - 0.1
    if t > tv:
        flash(img, t, tv, (255, 255, 255), 150)
        pop(img, stamp("LIBERADO", 96, (30, 160, 80)), 770 + shake(t, tv, 16), 930, t, tv, 0.2, -10)
    to = wt(1, "outro", 3.0) - 0.1
    pop(img, sticker("PODE ASSINAR COM OUTRO CLUBE", 46), cx, 1230, t, to, 0.22, -2)


def s2(img, t, T):  # Napoli 15 mi
    paper(img, T); d = ImageDraw.Draw(img)
    pop(img, logo("NAP", 260), 230, 520, t, 0.0, 0.3, -6)
    pop(img, logo("COR", 220), W - 220, 520, t, 0.15, 0.3, 6)
    harrow(d, 380, 470, W - 360, 470, (t - 0.3) / 0.5, PINK, 10, 2)
    tq = wt(2, "quinze", 1.2) - 0.1
    if t > tq:
        ex = back(min(1, (t - tq) / 0.3)); tg = ptag(640, 520, "PROPOSTA DO NAPOLI", "€15 MI")
        shadowed(img, tg.resize((int(640 * (0.3 + 0.7 * ex)), int(520 * (0.3 + 0.7 * ex)))), cx, 980, -3)
    tr = tq + 0.8
    if t > tr:
        hcircle(d, cx, 1010, 330, 150, (t - tr) / 0.5, PINK, 10)
        paste(img, ink("≈ R$ 94 milhões", 72, PINK, "caveat"), cx + 120, 1290, 1, 1, -4)


def s3(img, t, T):  # FGTS e salário atrasados
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 70)))
    pop(img, text_el("ATRASADO", F("anton", 170), RED, 12), cx, 420, t, 0.0, 0.22, -3)
    rows = [("FGTS", ["JUN", "JUL", "AGO", "SET", "OUT"], 0.25), ("SALÁRIO", ["SET", "OUT", "NOV"], 1.1)]
    for r, (lab, ms, t0) in enumerate(rows):
        y = 700 + r * 330
        pop(img, chip(lab, 50, INK, YEL), 190, y - 110, t, t0 - 0.2, 0.2, -3)
        for k, m in enumerate(ms):
            x = 160 + k * 190; tk = t0 + 0.13 * k
            if t < tk: continue
            card = panel(170, 170, (250, 248, 240, 255), 20, (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
            cd.text((85, 85), m, font=F("anton", 62), fill=INK, anchor="mm")
            u = (t - tk - 0.15) / 0.2
            if u > 0:
                hline(cd, 25, 25, 145, 145, u, PINK, 14, k); hline(cd, 145, 25, 25, 145, u - 0.6, PINK, 14, k + 3)
            paste(img, card, x, y + 20, 1, 0.3 + 0.7 * back((t - tk) / 0.25), (k % 2) * 4 - 2)
    pop(img, chip("CORINTHIANS ADMITIU ~R$ 50 MI EM SALÁRIOS", 34, WHITE, INK), cx, 1330, t, 1.7, 0.22)


def s4(img, t, T):  # Yuri oferecido ao Santos
    paper(img, T); d = ImageDraw.Draw(img)
    pop(img, jersey2("YURI ALBERTO", 0, 300), 250, 560, t, 0.0, 0.25, -5)
    tr = wt(4, "rescis", 1.4) - 0.1
    pop(img, chip("PEDIU RESCISÃO • 03/12", 38, WHITE, PINK), 250, 790, t, tr, 0.22, -3)
    pop(img, logo("COR", 170), 210, 1110, t, 0.3, 0.25, -4)
    ts = wt(4, "santos", 2.9) - 0.15
    if t > ts - 0.4: harrow(d, 330, 1100, W - 330, 1040, (t - ts + 0.4) / 0.4, PINK, 10, 7)
    pop(img, logo("SAN", 230), W - 220, 1020, t, ts, 0.28, 6)
    if t > ts: flash(img, t, ts, (255, 255, 255), 160)
    pop(img, sticker("OFERECIDO AO SANTOS", 50), 690, 760, t, ts + 0.15, 0.22, 4)
    if t > ts + 0.4: paste(img, ink("o clube que revelou ele", 60, PINK, "caveat"), 700, 860, 1, 1, 3)


def s5(img, t, T):  # CTA
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90)))
    pop(img, txt("O YURI VOLTA", 110, WHITE, 10), cx, 400, t, 0.0, 0.22, -2)
    pop(img, text_el("PRO SANTOS?", F("anton", 170), YEL, 12), cx, 560, t, 0.1, 0.25, 2)
    pop(img, logo("SAN", 170), cx, 800, t, 0.25, 0.25)
    tc = wt(5, "sim", 1.4) - 0.1
    pop(img, chip("SIM", 110, WHITE, (30, 160, 80)), cx - 220, 1060, t, tc, 0.22, -4)
    pop(img, chip("NÃO", 110, WHITE, RED), cx + 220, 1060, t, tc + 0.25, 0.22, 4)
    emo(img, "pensando", cx, 1270, t, tc + 0.4, 140)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1, s2, s3, s4, s5]
S = Short(D, NEWS, SC, "POLÊMICA • CORINTHIANS NA JUSTIÇA", ["blk", "blk", "blk", "blk", "blk", "blk"], "Cut_and_Run", 0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = S.segs
    ev = [("tambor_impacto", 0.0, 0.3), ("pop_1", 0.05, 0.2), ("swish_1", sg[0][0] + wt(0, "podem", 0.98) - 0.05, 0.3),
          ("glitch_1", sg[0][0] + wt(0, "zero", 1.66) - 0.08, 0.7), ("tambor_impacto", sg[0][0] + wt(0, "zero", 1.66) - 0.06, 0.4), ("whoosh_boom", sg[0][0] + wt(0, "zero", 1.66) - _SE.pico("whoosh_boom"), 0.42)]
    s = sg[1][0]; ev += [("pop_1", s + 0.05, 0.25), ("pop_1", s + 0.25, 0.2), ("whoosh_grave", s + wt(1, "liminar", 0.9) - 0.1, 0.3),
                         ("tambor_impacto", s + wt(1, "livre", 2.3) - 0.1, 0.42), ("pop_1", s + wt(1, "outro", 3.0) - 0.1, 0.25)]
    s = sg[2][0]; ev += [("pop_1", s + 0.05, 0.25), ("pop_1", s + 0.2, 0.25), ("swish_1", s + 0.3, 0.25),
                         ("ding", s + wt(2, "quinze", 1.2) - 0.1, 0.2), ("digitando", s + wt(2, "quinze", 1.2) + 0.7, 0.2)]
    s = sg[3][0]; ev += [("buzzer", s + 0.02, 0.18)] + [("pop_1", s + 0.25 + 0.13 * k + 0.15, 0.15) for k in range(5)] + [("pop_1", s + 1.1 + 0.13 * k + 0.15, 0.15) for k in range(3)] + [("pop_1", s + 1.7, 0.2)]
    s = sg[4][0]; ev += [("pop_1", s + 0.05, 0.25), ("pop_1", s + wt(4, "rescis", 1.4) - 0.1, 0.25), ("riser", s + wt(4, "santos", 2.9) - 1.0, 0.12),
                         ("tambor_impacto", s + wt(4, "santos", 2.9) - 0.15, 0.3), ("torcida_reacao_gol", s + wt(4, "santos", 2.9), 0.06)]
    s = sg[5][0]; ev += [("pop_1", s + 0.05, 0.25), ("pop_1", s + 0.25, 0.25), ("ding", s + wt(5, "sim", 1.4) - 0.1, 0.2), ("buzzer", s + wt(5, "sim", 1.4) + 0.15, 0.12)]
    main(S, extra=ev)
