"""SÁB 12/12 19:30 — resultado: Palmeiras 0x0 Mamelodi (120'), eliminado nos pênaltis 5x4. Williams pegou Gustavo Gómez e Felipe Anderson.
Callback do short de sex 11/12 (Cardoso já tinha eliminado o Abel em 2017). Fontes: Exame, CNN Brasil, NSC Total (5x4), A Bola (gol anulado do Sosa), Terra (trave do Giay)."""
import sys, random
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/w4")
from extra import *
sys.modules.pop("scripts", None); sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["blk"] = ((30, 30, 34), (6, 6, 8))
YEL = (255, 214, 0); PAPER = (238, 231, 216); PINK = (204, 30, 38)
D = "/home/claude/w4"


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


ABEL = "/home/claude/videos-sylence/assets/fotos_cc/abel/cc_e4571f8d.jpg.cut.png"
ABEL_CRED = "Foto: SOCCER DIGITAL / Wikimedia Commons, CC BY-SA 4.0"
GRN = (20, 130, 60)


@functools.lru_cache(8)
def abel(h):
    im = Image.open(ABEL).convert("RGBA"); im = im.crop(im.getchannel("A").getbbox()); h = int(h)
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def credit(img, s=ABEL_CRED, y=H - 250):
    paste(img, text_el(s, font("sb", 24), (235, 235, 235), 3), W / 2, y, 0.9)


def scorecard(a, b, ga, gb, top, w=900):
    h = 420; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 32, fill=(18, 20, 28, 245), outline=WHITE, width=6)
    d.text((w / 2, 58), top, font=font("blk", 42), fill=AMB, anchor="mm")
    la, lb = logo(a, 230), logo(b, 230)
    im.alpha_composite(la, (int(150 - la.width / 2), 120)); im.alpha_composite(lb, (int(w - 150 - lb.width / 2), 120))
    d.text((w / 2, 240), f"{ga} x {gb}", font=F("anton", 170), fill=WHITE, anchor="mm")
    return im


def pill(txt_, res, w=900):
    h = 120; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    col = {"DERROTA": RED, "VITÓRIA": (30, 160, 80)}[res]
    d.rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=(252, 250, 244), outline=INK, width=5)
    d.text((34, h / 2), txt_, font=F("anton", 60), fill=INK, anchor="lm")
    d.rounded_rectangle((w - 270, 18, w - 20, h - 18), 20, fill=col); d.text((w - 145, h / 2), res, font=font("blk", 40), fill=WHITE, anchor="mm")
    return im



def s0(img, t, T):  # Ele fez de novo
    paper(img, T)
    tn = wt(0, "novo", 0.5) - 0.05
    el = ink("FEZ DE NOVO", 160, PINK)
    marker(img, (40, 300, 40 + el.width * ease(t / 0.3), 300 + el.height - 30), min(1, t / 0.3))
    paste(img, el, 40 + el.width / 2 + shake(t, tn, 14), 300 + el.height / 2 - 20, 1, 1.0 + (0.12 * max(0, 1 - (t - tn) / 0.2) if t > tn else 0))
    paste(img, abel(820), cx + 170, 1090, 1)
    paste(img, logo("MAM", 200), 170, 760, 1, 1.0 + 0.06 * math.sin(t * 6), -8)
    flash(img, t, 0.0, (255, 40, 40), 90, 0.15)
    te = wt(0, "eliminou", 1.6) - 0.05
    if t > te:
        flash(img, t, te, (255, 255, 255), 150)
        pop(img, stamp("ELIMINADO", 130, PINK), cx + shake(t, te, 22), 1180, t, te, 0.2, -9)
        pop(img, sticker("2017 E 2026", 56), 230, 980, t, te + 0.25, 0.22, -5)
    credit(img)


def s1(img, t, T):  # 0x0 em 120 minutos
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 60)))
    pop(img, scorecard("PAL", "MAM", 0, 0, "SEMIFINAL • DOHA"), cx, 640, t, 0.0, 0.3, -1)
    tm = wt(1, "cento", 1.0) - 0.15
    if t > tm: pop(img, odometer(120, 3, 170, t - tm, 0.7), cx - 120, 1000, t, tm)
    pop(img, txt("MIN", 100, WHITE, 10), cx + 230, 1000, t, tm + 0.2)
    pop(img, chip("TRAVE DO GIAY", 56, INK, YEL), cx - 200, 1230, t, wt(1, "trave", 2.6) - 0.15, 0.22, -4)
    pop(img, chip("GOL ANULADO DO SOSA", 52, WHITE, RED), cx + 140, 1360, t, wt(1, "anulado", 3.4) - 0.15, 0.22, 3)


def s2(img, t, T):  # pênaltis 5x4: Williams pegou Gómez e Felipe Anderson
    paper(img, T); d = ImageDraw.Draw(img)
    pop(img, chip("PÊNALTIS", 60, WHITE, INK), cx, 360, t, 0.0, 0.22, -2)
    pop(img, sticker("O GOLEIRO WILLIAMS PEGOU 2", 54), cx, 520, t, wt(2, "williams", 1.2) - 0.15, 0.22, -3)
    for k, (nm, w_, x) in enumerate((("GÓMEZ", "gustavo", 280), ("F. ANDERSON", "felipe", 800))):
        tk = wt(2, w_, 2.2 + 0.8 * k) - 0.15
        if t < tk: continue
        j = jersey2(nm, 0, 330, body=WHITE, trim=(20, 110, 60), fg=(20, 110, 60))
        paste(img, j, x, 810, 1, 0.3 + 0.7 * back((t - tk) / 0.25), (-5, 5)[k])
        paste(img, check(130, False), x + 150, 620, 1, 0.3 + 0.7 * back((t - tk - 0.15) / 0.25))
    t5 = wt(2, "cinco", 3.8) - 0.15
    if t > t5:
        flash(img, t, t5, (255, 255, 255), 140)
        pop(img, scorecard("MAM", "PAL", 5, 4, "DISPUTA DE PÊNALTIS"), cx + shake(t, t5, 16), 1230, t, t5, 0.22, -2)


def s3(img, t, T):  # Mamelodi x PSG; Palmeiras pra casa
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 60)))
    pop(img, chip("FINAL • QUA 16/12 • 13H", 54, INK, YEL), cx, 360, t, 0.0, 0.22, -2)
    pop(img, logo("MAM", 250), 260, 640, t, 0.05, 0.25, -5); pop(img, txt("x", 120, WHITE, 10), cx, 640, t, 0.12)
    pop(img, logo("PSG", 250), W - 260, 640, t, wt(3, "psg", 1.2) - 0.15, 0.25, 5)
    tp = wt(3, "palmeiras", 2.6) - 0.15
    if t > tp:
        g = logo("PAL", 300).convert("LA").convert("RGBA")
        paste(img, g, cx, 1060, 0.9, 0.3 + 0.7 * back((t - tp) / 0.25))
        pop(img, stamp("VOLTA PRA CASA", 96, RED), cx, 1260, t, tp + 0.3, 0.2, -6)


def s4(img, t, T):  # CTA
    paper(img, T)
    pop(img, text_el("DE QUEM É", F("anton", 150), INK, 0), cx, 430, t, 0.0, 0.22, -2)
    pop(img, text_el("A CULPA?", F("anton", 190), PINK, 0), cx, 610, t, 0.1, 0.25, 2)
    for k, (s_, col, w_) in enumerate((("ABEL", INK, "abel"), ("ATAQUE", (30, 120, 70), "ataque"), ("PÊNALTIS", RED, "pênaltis"))):
        pop(img, chip(s_, 100, WHITE, col), cx + (-1) ** k * 40, 880 + k * 190, t, wt(4, w_, 1.8 + 0.5 * k) - 0.1, 0.22, (-4, 3, -2)[k])
    emo(img, "pensando", 880, 1460, t, 0.4, 140)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1, s2, s3, s4]
S = Short(D, NEWS, SC, "COPA INTERCONTINENTAL • SEMI", ["blk"] * 5, "Wounded", 35)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = S.segs
    def at(i, w, d): return sg[i][0] + wt(i, w, d)
    te = at(0, "eliminou", 1.6) - 0.05
    ev = [("tambor_impacto", 0.0, 0.35), ("glitch_1", 0.0, 0.4), ("pop_1", at(0, "novo", 0.5), 0.2), ("tambor_impacto", te, 0.42), ("whoosh_boom", te - _SE.pico("whoosh_boom"), 0.35), ("pop_1", te + 0.25, 0.2),
          ("apito_juiz", sg[1][0] + 0.05, 0.2), ("tique", at(1, "cento", 1.0), 0.2), ("chute_bola_1", at(1, "trave", 2.6) - 0.15, 0.3), ("buzzer", at(1, "anulado", 3.4) - 0.15, 0.2)]
    ev += [("pop_1", sg[2][0] + 0.15 + 0.22 * k, 0.18) for k in range(5)] + [("pop_1", at(2, "williams", 1.2) - 0.15, 0.25), ("torcida_aww", at(2, "gustavo", 2.2), 0.15), ("torcida_aww", at(2, "felipe", 3.0), 0.15), ("tambor_impacto", at(2, "cinco", 3.8) - 0.15, 0.4)]
    ev += [("pop_1", sg[3][0] + 0.05, 0.25), ("ding", at(3, "psg", 1.2) - 0.15, 0.2), ("buzzer", at(3, "palmeiras", 2.6) + 0.15, 0.2)]
    ev += [("pop_1", sg[4][0] + 0.05, 0.25)] + [("pop_1", at(4, w_, 1.8 + 0.5 * k) - 0.1, 0.25) for k, w_ in enumerate(("abel", "ataque", "pênaltis"))]
    main(S, extra=ev)
