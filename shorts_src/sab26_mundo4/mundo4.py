"""SÁB 26/12 12:30 — NESSE MUNDO #4 "o pulso vazio" (ficção, personagens e clubes inventados: Pulso Livre, Ferroviário da Serra, Estepe FC).
Regra: você nasce torcendo pro time do último gol marcado antes do seu parto; o escudo aparece no pulso.
Bento nasce no segundo de um gol anulado pelo VAR: pulso vazio. Desenha um escudo de caneta toda manhã (callback). Funda o Pulso Livre com o desenho.
Virada: na final, o gol do Bento sai no segundo em que o filho nasce — e o pulso do menino vem com o desenho de caneta.
Uso: python3 mundo4.py prev t1 t2 ... | part k K | final K   (pasta /home/claude/mundo4/m, motor /home/claude/w4)."""
import sys, os
sys.path.insert(0, "/home/claude/w4"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/mundo")
from extra import *
from art import *
from art import gray as _g
sys.modules.pop("scripts", None); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scripts import MUNDO
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
SENTS = [(s, 1.0, 0.0) for s in MUNDO]
YEL = (255, 214, 10); GRN = (40, 220, 110); REDL = (255, 60, 60); NIGHT = (16, 18, 36)
PEN = (38, 70, 210); SKINC = (214, 160, 120); PL_GREEN = (24, 150, 90)
FERRO = (120, 30, 40)


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.3 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def emo(img, name, x, y, t, t0, sz=170):
    if t >= t0: paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def put(img, el, x, y, a=1.0, sc=1.0, rot=0.0): paste(img, el, x, y, a, sc, rot)
def full(img, bgim, blur=0, dim=0, dcol=(10, 14, 30)):
    if blur: bgim = bgim.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(bgim)
    if dim: img.alpha_composite(Image.new("RGBA", (W, H), dcol + (dim,)))
def solid(img, col): img.alpha_composite(Image.new("RGBA", (W, H), col + (255,)))
def bob(t, a=6, f=3): return a * math.sin(t * f)
def vig(img, a=110):
    m = Image.new("L", (W, H), a); ImageDraw.Draw(m).ellipse((-W * 0.3, -H * 0.05, W * 1.3, H * 1.05), fill=0); m = m.filter(ImageFilter.GaussianBlur(120))
    img.alpha_composite(Image.merge("RGBA", (m.point(lambda _: 0),) * 3 + (m,)))
def desat(img, k=0.85):
    g = img.convert("L").convert("RGBA"); img.paste(Image.blend(img, g, k))
def flash(img, t, t0, col=(255, 255, 255), a=170, d=0.14):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def bubble(s, size=56, w=760, tail=0.25):
    f = font("blk", size); ls = wrap(s, f, w - 80); h = int(len(ls) * size * 1.2 + 70)
    im = Image.new("RGBA", (w, h + 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 40, fill=WHITE, outline=INK, width=7)
    d.polygon([(w * tail, h - 4), (w * tail - w * 0.05, h + 46), (w * tail + w * 0.13, h - 4)], fill=WHITE, outline=INK)
    d.line((w * tail + 4, h - 5, w * tail + w * 0.13 - 4, h - 5), fill=WHITE, width=9)
    for k, l in enumerate(ls): d.text((w / 2, 35 + size * 0.6 + k * size * 1.2), l, font=f, fill=INK, anchor="mm")
    return im


# ---------- escudos inventados ----------
def shield(h, cols, label, k=0.0, stripes=False):
    if isinstance(cols[0], int): cols = (tuple(cols), WHITE)
    h = int(h); w = int(h * 0.84); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); G = lambda c: _g(c, k)
    pts = [(6, 6), (w - 6, 6), (w - 6, h * 0.55), (w / 2, h - 6), (6, h * 0.55)]
    d.polygon(pts, fill=G(cols[0]))
    if stripes:
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).polygon(pts, fill=255); st = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        for j in range(1, 7, 2): sd.rectangle((j * w / 7, 0, (j + 1) * w / 7, h), fill=G(cols[1]))
        im.paste(st, (0, 0), Image.composite(st.getchannel("A"), Image.new("L", (w, h), 0), m))
    d.line(pts + [pts[0]], fill=G(WHITE), width=max(4, h // 34))
    d.text((w / 2, h * 0.42), label, font=font("blk", int(h * 0.26)), fill=G(WHITE), anchor="mm", stroke_width=max(3, h // 50), stroke_fill=G(INK))
    return im


def pen_crest(h, u=1.0, col=PEN, wob=1.0):
    """Escudo 'desenhado de caneta': contorno tremido, linha de pulso (batimento) e estrela. u = quanto já foi desenhado (0..1)."""
    h = int(h); w = int(h * 0.84); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lw = max(5, h // 28)
    pts = [(w * 0.08, h * 0.08), (w * 0.92, h * 0.08), (w * 0.92, h * 0.55), (w * 0.5, h * 0.93), (w * 0.08, h * 0.55), (w * 0.08, h * 0.08)]
    path = []
    for a, b in zip(pts, pts[1:]):
        for j in range(18):
            q = j / 18; path.append((a[0] + (b[0] - a[0]) * q + wob * 3 * math.sin(j * 1.7 + a[0]), a[1] + (b[1] - a[1]) * q + wob * 3 * math.cos(j * 2.1 + a[1])))
    pulse = [(w * 0.18, h * 0.46), (w * 0.36, h * 0.46), (w * 0.43, h * 0.30), (w * 0.52, h * 0.64), (w * 0.60, h * 0.40), (w * 0.66, h * 0.46), (w * 0.82, h * 0.46)]
    n1 = len(path); tot = n1 + 40
    m = int(tot * clamp(u))
    if m > 1: d.line(path[:min(m, n1)], fill=col, width=lw, joint="curve")
    if m > n1:
        k = (m - n1) / 30.0; seg = []
        for a, b in zip(pulse, pulse[1:]):
            seg.append(a)
        seg.append(pulse[-1]); npt = max(2, int(len(seg) * clamp(k)))
        d.line(seg[:npt], fill=col, width=lw, joint="curve")
    if m >= tot - 4:
        sx, sy, r = w * 0.5, h * 0.2, h * 0.07
        st = [(sx + (r if j % 2 == 0 else r * 0.42) * math.cos(-math.pi / 2 + j * math.pi / 5), sy + (r if j % 2 == 0 else r * 0.42) * math.sin(-math.pi / 2 + j * math.pi / 5)) for j in range(11)]
        d.line(st, fill=col, width=max(3, lw - 2))
        d.text((w * 0.5, h * 0.72), "PL", font=font("blk", int(h * 0.14)), fill=col, anchor="mm")
    return im


# ---------- o pulso (antebraço em close) ----------
def pulso(w=1000, mark=None, k=0.0, skin=SKINC, sleeve=None, baby=False, glow=0.0, t=0.0):
    """Antebraço horizontal com a parte de dentro do pulso para cima. mark = imagem (escudo) no pulso."""
    w = int(w); h = int(w * 0.62); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); G = lambda c: _g(c, k)
    th = h * (0.62 if baby else 0.48); y0 = h / 2 - th / 2
    d.rounded_rectangle((-60, y0, w * 0.64, y0 + th), int(th / 2), fill=G(skin), outline=INK, width=7)
    # mão
    hx = w * 0.64; d.ellipse((hx - th * 0.55, y0 - th * 0.12, hx + th * 0.75, y0 + th * 1.12), fill=G(skin), outline=INK, width=7)
    for j in range(4): d.rounded_rectangle((hx + th * 0.45, y0 + th * (0.02 + j * 0.25), hx + th * (1.05 if not baby else 0.85) - j * 6, y0 + th * (0.22 + j * 0.25)), int(th * 0.1), fill=G(skin), outline=INK, width=5)
    d.line((w * 0.52, y0 + th * 0.2, w * 0.52, y0 + th * 0.8), fill=G(tuple(max(0, c - 40) for c in skin)), width=4)
    if sleeve: d.rounded_rectangle((-60, y0 - 18, w * 0.16, y0 + th + 18), 30, fill=G(sleeve), outline=INK, width=7)
    if glow > 0:
        gl = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((w * 0.36 - th * 0.75, h / 2 - th * 0.75, w * 0.36 + th * 0.75, h / 2 + th * 0.75), fill=(255, 230, 140, int(200 * glow)))
        im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40)))
    if mark is not None:
        mk = mark.copy(); s = th * 1.0 / mk.height; mk = mk.resize((max(1, int(mk.width * s)), max(1, int(mk.height * s))))
        im.alpha_composite(mk, (int(w * 0.36 - mk.width / 2), int(h / 2 - mk.height / 2)))
    return im


def bebe(h=360, k=0.0, cry=False):
    """Bebê enrolado na manta."""
    h = int(h); w = int(h * 0.9); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); G = lambda c: _g(c, k)
    d.rounded_rectangle((w * 0.12, h * 0.34, w * 0.88, h * 0.98), int(w * 0.3), fill=G((170, 210, 240)), outline=INK, width=6)
    d.ellipse((w * 0.24, h * 0.04, w * 0.76, h * 0.5), fill=G(SKINC), outline=INK, width=6)
    for sx in (-1, 1): d.arc((w * 0.5 + sx * w * 0.1 - 16, h * 0.22, w * 0.5 + sx * w * 0.1 + 16, h * 0.3), 200, 340, fill=INK, width=5)
    if cry: d.ellipse((w * 0.44, h * 0.33, w * 0.56, h * 0.43), fill=INK)
    else: d.arc((w * 0.44, h * 0.3, w * 0.56, h * 0.4), 20, 160, fill=INK, width=5)
    return im


def bento(h=640, age="kid", la=20, ra=-20, expr="smile", k=0.0, look=0, shirt=None):
    kind = "caio" if age == "kid" else "pai"
    sh = shirt or ((240, 240, 236) if age == "kid" else PL_GREEN)
    return person(kind, h, k=k, shirt=sh, la=la, ra=ra, expr=expr, seed=8, look=look, hair=(40, 28, 20))


def caneta(w=360, rot=0):
    w = int(w); im = Image.new("RGBA", (w, int(w * 0.16)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); h = im.height
    d.rounded_rectangle((0, h * 0.2, w * 0.82, h * 0.8), int(h * 0.3), fill=PEN, outline=INK, width=4)
    d.polygon([(w * 0.82, h * 0.2), (w, h * 0.5), (w * 0.82, h * 0.8)], fill=(240, 230, 210), outline=INK)
    d.rectangle((w * 0.1, h * 0.05, w * 0.4, h * 0.25), fill=(200, 200, 210), outline=INK, width=3)
    return im.rotate(rot, expand=True, resample=Image.BICUBIC)


def catraca(w=520, red=True):
    w = int(w); h = int(w * 1.1); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((w * 0.05, h * 0.25, w * 0.45, h), 20, fill=(150, 156, 168), outline=INK, width=7)
    d.ellipse((w * 0.14, h * 0.32, w * 0.36, h * 0.5), fill=(255, 60, 60) if red else (40, 220, 110), outline=INK, width=5)
    for a in (-20, 100, 220): x1 = w * 0.25 + w * 0.6 * math.cos(math.radians(a)); y1 = h * 0.62 + w * 0.2 * math.sin(math.radians(a)); d.line((w * 0.25, h * 0.62, x1, y1), fill=(200, 205, 215), width=22); d.line((w * 0.25, h * 0.62, x1, y1), fill=INK, width=3)
    return im


def celular(w=420, t=0.0, ring=True):
    w = int(w); h = int(w * 1.9); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 50, fill=(25, 25, 32), outline=INK, width=7); d.rounded_rectangle((20, 40, w - 20, h - 40), 30, fill=(240, 244, 250))
    d.text((w / 2, h * 0.2), "AMOR", font=font("blk", int(w * 0.16)), fill=INK, anchor="mm")
    d.text((w / 2, h * 0.3), "chamando...", font=font("sb", int(w * 0.08)), fill=(90, 90, 100), anchor="mm")
    d.ellipse((w / 2 - 70, h * 0.4, w / 2 + 70, h * 0.4 + 140), fill=(250, 200, 210), outline=INK, width=5); d.text((w / 2, h * 0.4 + 70), "❤", font=font("blk", 70), fill=(220, 40, 70), anchor="mm")
    d.ellipse((w * 0.2 - 50, h * 0.8 - 50, w * 0.2 + 50, h * 0.8 + 50), fill=(230, 50, 50)); d.ellipse((w * 0.8 - 50, h * 0.8 - 50, w * 0.8 + 50, h * 0.8 + 50), fill=(40, 200, 90))
    return im.rotate(8 * math.sin(t * 40) if ring else 0, expand=True, resample=Image.BICUBIC)


def placar(a, b, clock, w=900, red=False):
    sb = Image.new("RGBA", (w, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(sb)
    d.rounded_rectangle((0, 0, w, 380), 34, fill=(14, 16, 24, 245), outline=REDL if red else WHITE, width=7)
    sb.alpha_composite(pen_crest(170, 1.0, col=(120, 160, 255)), (40, 40)); sb.alpha_composite(shield(170, (FERRO, WHITE), "FS"), (w - 40 - 143, 40))
    d.text((w / 2, 130), f"{a} x {b}", font=font("blk", 160), fill=WHITE, anchor="mm")
    d.rounded_rectangle((w * 0.3, 262, w * 0.7, 352), 22, fill=REDL if red else (40, 44, 58)); d.text((w / 2, 307), clock, font=font("blk", 66), fill=WHITE, anchor="mm")
    return sb


def campo_terra(img, t):
    solid(img, (250, 214, 160)); d = ImageDraw.Draw(img)
    d.rectangle((0, 700, W, H), fill=(196, 140, 90))
    for j in range(40): x = (j * 137) % W; y = 760 + (j * 251) % 1100; d.ellipse((x, y, x + 18, y + 8), fill=(170, 118, 72))
    d.line((90, 900, 90, 640), fill=(240, 240, 240), width=12); d.line((300, 900, 300, 640), fill=(240, 240, 240), width=12); d.line((90, 640, 300, 640), fill=(240, 240, 240), width=12)
    for k in range(6): d.line((90 + k * 42, 640, 70 + k * 46, 900), fill=(240, 240, 240, 120), width=2)


def hospital(img, t, k=0.0):
    solid(img, _g((210, 234, 236), k)); d = ImageDraw.Draw(img)
    d.rectangle((0, 1180, W, H), fill=_g((180, 205, 210), k)); d.rectangle((700, 330, 960, 620), fill=_g((160, 210, 240), k), outline=INK, width=7); d.line((830, 330, 830, 620), fill=INK, width=5)
    d.rounded_rectangle((120, 380, 300, 470), 16, fill=_g((240, 70, 70), k)); d.rectangle((195, 395, 225, 455), fill=WHITE); d.rectangle((180, 410, 240, 440), fill=WHITE)


def enfermeira(h=700, la=60, ra=-20, look=0):
    im = person("fan", h, shirt=(110, 200, 190), pants=(110, 200, 190), la=la, ra=ra, expr="smile", seed=21, look=look, hair=(70, 40, 20))
    return im


ST = {}
def stands(img, t, blur=6, dim=80, k=0.0):
    full(img, bg_stands(W, H, k, t=t), blur=blur, dim=dim)


# 0 — a regra no frame 1: pulso com o escudo aparecendo; carimbo aos 0,8 s
def s0(img, t, T):
    solid(img, NIGHT); img.alpha_composite(rays(W, H, cx, 880, T, (255, 220, 120), 14, 44)); vig(img, 140)
    tb = 0.8; z = 1.0 + (0.12 * (1 - clamp((t - tb) / 0.25)) if t > tb else 0)
    mk = shield(300, (30, 110, 200), "?") if t < tb else shield(300, (200, 30, 40), "GOL", stripes=False)
    put(img, pulso(1000, mk, glow=0.6 + 0.4 * math.sin(T * 4)), W / 2 - 40 + shake(t, tb, 18), 880, 1, z)
    flash(img, t, tb, (255, 214, 10), 160)
    put(img, txt("NESSE MUNDO...", 96, WHITE, 12), cx, 380, 1, 1.0, -2)
    pop(img, chip("O ÚLTIMO GOL ANTES DE VOCÊ NASCER", 46, INK, YEL), cx, 500, t, 0.05, 0.25, 2)
    pop(img, chip("VIRA O SEU TIME", 62, WHITE, INK), cx, 1170, t, wt(0, "torcendo", 1.2) - 0.1, 0.25, -2)
    tp = wt(0, "pulso", 5.6) - 0.2
    if t > tp: pop(img, stamp("NO SEU PULSO", 80, RED), cx, 1290, t, tp, 0.25, -5)


# 1 — Josué: gol contra na Mongólia
def s1(img, t, T):
    stands(img, t, 6, 70)
    put(img, person("fan", 760, la=150, ra=-20, expr="sad", shirt=(90, 140, 200), seed=12), cx - 150, 1180 + abs(bob(t, 5, 6)))
    pop(img, chip("JOSUÉ", 62, WHITE, INK), cx - 150, 1290, t, 0.05, 0.25, -3)
    pop(img, shield(210, (230, 160, 30), "EFC", stripes=False), cx - 260, 560, t, 0.2, 0.3, -6)
    tg = wt(1, "contra", 1.6) - 0.2
    pop(img, chip("GOL CONTRA", 54, WHITE, RED), cx + 250, 420, t, tg, 0.25, 4)
    pop(img, chip("LIGA DA MONGÓLIA", 46, INK, YEL), cx + 230, 520, t, wt(1, "mongolia", 2.4) - 0.2, 0.25, -3)
    tn = wt(1, "nunca", 3.6) - 0.15
    pop(img, stamp("NUNCA VIU JOGAR", 70, RED), cx + 160, 900, t, tn, 0.25, -8)
    emo(img, "chorando_rindo", 880, 1060, t, tn + 0.3, 150)


# 2 — gêmeos, um gol no meio, natal = guerra
def s2(img, t, T):
    solid(img, (250, 236, 214)); d = ImageDraw.Draw(img); d.rectangle((0, 1240, W, H), fill=(170, 110, 70))
    # árvore de natal
    for j in range(4): d.polygon([(cx, 520 + j * 120), (cx - 120 - j * 40, 700 + j * 130), (cx + 120 + j * 40, 700 + j * 130)], fill=(30, 130, 70), outline=INK)
    d.rectangle((cx - 30, 1180, cx + 30, 1250), fill=(110, 70, 40)); d.regular_polygon((cx, 520, 40), 5, fill=YEL, rotation=180)
    for j in range(12): x = cx + int(160 * math.sin(j * 2.3)); y = 640 + j * 45; d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=[(230, 40, 40), YEL, (60, 120, 230)][j % 3])
    ta = wt(2, "um", 3.0)
    put(img, person("caio", 520, shirt=(210, 30, 40), la=40, ra=-70, expr="angry", seed=3), 230, 1270)
    put(img, person("caio", 520, shirt=(30, 80, 200), la=70, ra=-40, expr="angry", seed=3), 850, 1270)
    pop(img, shield(160, (210, 30, 40), "VR"), 230, 700, t, ta - 0.2, 0.25, -6); pop(img, shield(160, (30, 80, 200), "AZ"), 850, 700, t, ta, 0.25, 6)
    pop(img, chip("10 MIN DE DIFERENÇA", 52, WHITE, INK), cx, 400, t, 0.1, 0.25, -2)
    tg = wt(2, "natal", 4.6) - 0.15
    pop(img, stamp("NATAL = GUERRA", 84, RED), cx, 1350, t, tg, 0.25, -6)
    emo(img, "fogo", cx, 960, t, tg + 0.2, 160)


# 3 — a regra: pra vida inteira
def s3(img, t, T):
    solid(img, (24, 28, 52)); img.alpha_composite(rays(W, H, cx, 820, T, (180, 200, 255), 12, 30))
    put(img, pulso(980, shield(300, (200, 30, 40), "GOL")), W / 2 - 50, 820, 1, 1.0 + 0.04 * clamp(t / 3))
    pop(img, chip("A REGRA", 70, INK, YEL), cx, 420, t, 0.05, 0.25, -2)
    pop(img, stamp("PRA VIDA INTEIRA", 84, RED), cx, 1210, t, wt(3, "vida", 2.4) - 0.2, 0.25, -5)


# 4 — Bento nasce no segundo de um gol anulado pelo VAR
def s4(img, t, T):
    hospital(img, t)
    d = ImageDraw.Draw(img)
    tv = Image.new("RGBA", (620, 400), (0, 0, 0, 0)); td = ImageDraw.Draw(tv); td.rounded_rectangle((0, 0, 620, 400), 26, fill=(40, 42, 50), outline=INK, width=7); td.rounded_rectangle((20, 20, 600, 380), 14, fill=(60, 150, 90))
    tvar = wt(4, "var", 2.6) - 0.2
    if t < tvar: td.text((310, 200), "GOOOL!", font=font("blk", 110), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=INK)
    else:
        td.rounded_rectangle((60, 100, 560, 300), 20, fill=(20, 20, 30)); td.text((310, 160), "VAR", font=font("blk", 80), fill=YEL, anchor="mm"); td.text((310, 250), "GOL ANULADO", font=font("blk", 54), fill=REDL, anchor="mm")
    put(img, tv, cx, 640 + shake(t, tvar, 14))
    d.rounded_rectangle((260, 1020, 820, 1200), 30, fill=(240, 240, 250), outline=INK, width=7)
    put(img, bebe(300, cry=True), cx, 1000 + bob(t, 3, 8))
    pop(img, chip("BENTO", 66, WHITE, INK), cx, 1270, t, 0.1, 0.25, 3)
    flash(img, t, tvar, (255, 60, 60), 120)


# 5 — o pulso do Bento veio vazio (cinza, silêncio)
def s5(img, t, T):
    solid(img, (40, 42, 50))
    put(img, pulso(1000, None, baby=True, k=0.0), W / 2 - 40, 840, 1, 1.0 + 0.05 * clamp(t / 2))
    desat(img, 0.6)
    pop(img, stamp("VAZIO", 120, (200, 200, 210)), cx, 1230, t, wt(5, "vazio", 1.2) - 0.2, 0.3, -4)


# 6 — escola: todo mundo mostra o escudo; Bento desenha de caneta; apaga no banho
def s6(img, t, T):
    solid(img, (236, 226, 200)); d = ImageDraw.Draw(img); d.rectangle((100, 320, 980, 640), fill=(40, 80, 60), outline=(120, 80, 40), width=16)
    d.text((540, 480), "ESCOLA", font=font("blk", 80), fill=(230, 240, 230), anchor="mm")
    for j, (x, c, lb) in enumerate([(180, (200, 30, 40), "VR"), (900, (30, 80, 200), "AZ"), (360, (230, 160, 30), "EFC")]):
        put(img, person("caio", 360, shirt=(250, 250, 250), la=150 if j != 1 else 20, ra=-20 if j != 1 else -150, seed=30 + j, expr="smile"), x, 1010)
        pop(img, shield(100, c, lb), x + (60 if j != 1 else -60), 700, t, 0.1 + j * 0.15, 0.2)
    td = wt(6, "desenhava", 2.0) - 0.1; ta = wt(6, "apagava", 4.6) - 0.1
    u = clamp((t - td) / 1.4)
    mk = pen_crest(300, u) if t < ta else pen_crest(300, 1.0)
    pl = pulso(700, mk if t > td else None)
    if t > ta:  # água apagando
        a = clamp((t - ta) / 0.8); pl = pulso(700, None)
        if a < 1:
            mk2 = pen_crest(300, 1.0); mk2.putalpha(mk2.getchannel("A").point(lambda v: int(v * (1 - a)))); pl = pulso(700, mk2)
    put(img, pl, W / 2 - 170, 1150)
    if td < t < ta: put(img, caneta(300, -30), 330 + 60 * math.sin(t * 9), 1060)
    if t > ta:
        for j in range(16): x = 300 + (j * 53) % 520; y = 900 + ((t * 900 + j * 97) % 400); d.line((x, y, x - 6, y + 30), fill=(120, 180, 240), width=6)
    if t < ta: pop(img, chip("TODA MANHÃ", 56, INK, YEL), 760, 1180, t, td + 0.3, 0.25, -3)
    if t > ta: pop(img, chip("E APAGAVA NO BANHO", 50, WHITE, INK), 740, 1200, t, ta, 0.25, 3)


# 7 — catraca: você não é daqui
def s7(img, t, T):
    stands(img, t, 9, 110)
    put(img, catraca(520, True), 330, 1050)
    put(img, bento(560, "kid", la=60, expr="sad"), 760, 1210)
    tb = wt(7, "dizia", 5.6) - 0.6
    pop(img, bubble("VOCÊ NÃO É DAQUI.", 64, 720, 0.3), cx, 520, t, tb, 0.3, -2)
    pop(img, chip("TENTOU TORCER PRA TODO MUNDO", 44, INK, YEL), cx, 380, t, 0.1, 0.25, 2)
    emo(img, "chorando", 860, 840, t, tb + 0.6, 140)


# 8 — os sete sem escudo, campinho de terra, bola murcha, Pulso Livre
def s8(img, t, T):
    campo_terra(img, t)
    t7 = wt(8, "sete", 2.2) - 0.2
    for j in range(7):
        x = 160 + j * 128; pop(img, person("caio", 300, shirt=(240, 240, 236), la=30 + 20 * (j % 3), ra=-30, seed=40 + j, expr="smile"), x, 1180 + (j % 2) * 40, t, t7 + j * 0.08, 0.2)
    pop(img, chip("12 ANOS", 56, WHITE, INK), 820, 420, t, 0.1, 0.25, 4)
    pop(img, chip("ERAM 7", 70, INK, YEL), cx, 560, t, t7, 0.25, -3)
    tb = wt(8, "bola", 5.2) - 0.2
    if t > tb:
        d = ImageDraw.Draw(img); d.ellipse((470, 1300, 610, 1370), fill=WHITE, outline=INK, width=6); d.ellipse((520, 1315, 550, 1335), fill=INK)
    tn = wt(8, "pulso", 7.6) - 0.2
    pop(img, stamp("PULSO LIVRE", 96, PL_GREEN), cx, 820, t, tn, 0.3, -4)


# 9 — o escudo do time = o desenho de caneta
def s9(img, t, T):
    solid(img, (246, 240, 226)); img.alpha_composite(rays(W, H, cx, 820, T, (180, 200, 255), 12, 40))
    d = ImageDraw.Draw(img); d.rectangle((170, 470, 910, 1180), fill=WHITE, outline=INK, width=8); d.line((170, 470, 170, 1400), fill=INK, width=14)
    u = clamp(t / 1.6)
    put(img, pen_crest(620, u), cx, 830)
    if u < 1: put(img, caneta(320, -30), cx + 150 + 60 * math.sin(t * 8), 760 + 80 * math.cos(t * 6))
    pop(img, chip("O ESCUDO DO TIME", 60, WHITE, INK), cx, 380, t, 0.05, 0.25, -2)


# 10 — 20 anos depois: subiu divisão por divisão até a final; Bento capitão
def s10(img, t, T):
    solid(img, (20, 60, 44)); d = ImageDraw.Draw(img)
    pop(img, chip("20 ANOS DEPOIS", 60, INK, YEL), cx, 380, t, 0.05, 0.25, -3)
    td = wt(10, "divisao", 2.4) - 0.3
    labs = ["5ª", "4ª", "3ª", "2ª", "1ª"]
    for j in range(5):
        x = 140 + j * 200; y = 1230 - j * 120
        d.rectangle((x - 90, y, x + 90, 1320), fill=(30 + j * 10, 100 + j * 18, 70), outline=INK, width=5)
        d.text((x, y + 40), labs[j], font=font("blk", 56), fill=WHITE, anchor="mm")
    k = clamp((t - td) / 2.0) * 4; j0 = int(k); fr = k - j0
    x = 140 + min(4, j0 + fr) * 200; y = 1230 - min(4, j0 + fr) * 120 - 120 - 60 * abs(math.sin(fr * math.pi))
    put(img, pen_crest(200, 1.0, col=(150, 190, 255)), x, y)
    tf = wt(10, "final", 4.6) - 0.2
    if t > tf: pop(img, stamp("A PRIMEIRA FINAL", 74, YEL), cx, 560, t, tf, 0.25, -4)
    tc = wt(10, "capitao", 6.4) - 0.3
    if t > tc:
        b = bento(560, "adult", la=160, ra=-20, expr="smile"); bd = ImageDraw.Draw(b); bd.rounded_rectangle((90, 300, 170, 350), 10, fill=YEL, outline=INK, width=4); bd.text((130, 325), "C", font=font("blk", 40), fill=INK, anchor="mm")
        pop(img, b, 860, 1000, t, tc, 0.3)


# 11 — intervalo: o celular toca
def s11(img, t, T):
    solid(img, (60, 66, 80)); d = ImageDraw.Draw(img)
    for j in range(5): d.rounded_rectangle((60 + j * 200, 500, 220 + j * 200, 1300), 14, fill=(90, 98, 116), outline=INK, width=5)
    pop(img, chip("INTERVALO", 64, WHITE, INK), cx, 380, t, 0.05, 0.25, 3)
    put(img, celular(400, T, ring=True), cx, 880)
    tp = wt(11, "parto", 3.4) - 0.3
    if t > tp: pop(img, stamp("TRABALHO DE PARTO", 70, RED), cx, 1300, t, tp, 0.25, -5)


# 12 — 90 minutos, perdendo de 1 a 0
def s12(img, t, T):
    stands(img, t, 8, 120);
    put(img, placar(0, 1, "90:00", 900, red=True), cx, 760 + shake(t, wt(12, "perdendo", 1.0), 10))
    put(img, heartbeat(820, 200, T, (255, 80, 80)), cx, 1150)


# 13 — escanteio, cabeçada, GOL
def s13(img, t, T):
    stands(img, t, 4, 40)
    tg = wt(13, "gol", 4.4) - 0.15; tsub = wt(13, "subiu", 1.6) - 0.2
    up = clamp((t - tsub) / 0.5) * (1 - clamp((t - tg - 0.6) / 0.6))
    for j, x in enumerate((260, 800)): put(img, person("pai", 560, shirt=FERRO, la=150, ra=-150, seed=60 + j, expr="angry"), x, 1250 - 40 * up)
    put(img, bento(600, "adult", la=165, ra=-165, expr="shout" if t > tg else "smile"), cx, 1250 - 200 * up)
    bx = cx + (1 - clamp((t - tsub) / 0.6)) * -500; by = 520 + (1 - clamp((t - tsub) / 0.6)) * 300
    d = ImageDraw.Draw(img)
    if t < tg: d.ellipse((bx - 40, by - 40, bx + 40, by + 40), fill=WHITE, outline=INK, width=6)
    if t > tg:
        img.alpha_composite(confetti(W, H, T)); put(img, txt("GOOOL!", 190, YEL, 16), cx + shake(t, tg, 20), 420, 1, 1 + 0.2 * (1 - clamp((t - tg) / 0.3)))
        pop(img, chip("1 x 1 • PULSO LIVRE", 52, WHITE, PL_GREEN), cx, 600, t, tg + 0.2, 0.25, -3)
    flash(img, t, tg, WHITE, 200)


# 14 — no mesmo segundo, no hospital, nasce o filho (tela dividida)
def s14(img, t, T):
    top = Image.new("RGBA", (W, H), (0, 0, 0, 0)); full(top, bg_stands(W, H, 0.0, t=T), blur=4, dim=40); top.alpha_composite(confetti(W, H, T))
    bot = Image.new("RGBA", (W, H), (0, 0, 0, 0)); hospital(bot, t)
    img.alpha_composite(top.crop((0, 300, W, 300 + H // 2)), (0, 0)); img.alpha_composite(bot.crop((0, 600, W, 600 + H // 2)), (0, H // 2))
    d = ImageDraw.Draw(img); d.rectangle((0, H // 2 - 6, W, H // 2 + 6), fill=WHITE)
    put(img, bento(420, "adult", la=165, ra=-165, expr="shout"), 300, 860)
    d.rounded_rectangle((260, 1160, 820, 1290), 30, fill=(240, 240, 250), outline=INK, width=7)
    pop(img, chip("HOSPITAL", 46, WHITE, (200, 50, 60)), 860, 1040, t, 0.3, 0.25, 3)
    tn = wt(14, "nasceu", 3.4) - 0.3
    if t > tn: pop(img, bebe(260, cry=True), cx, 1120 + bob(t, 3, 8), t, tn, 0.3)
    pop(img, chip("NO MESMO SEGUNDO", 62, INK, YEL), cx, H // 2, t, 0.05, 0.25, -2)
    pop(img, chip("90+2'", 56, WHITE, INK), 820, 380, t, 0.1, 0.25, 4)


# 15 — a enfermeira olha o pulso, sem entender
def s15(img, t, T):
    hospital(img, t)
    put(img, enfermeira(760, la=70, look=4), 300, 1250)
    put(img, bebe(280), 720, 1000)
    tq = wt(15, "entender", 3.0) - 0.2
    if t > tq: put(img, txt("?", 200, INK, 0), 330, 560 + bob(t, 10, 5))
    pop(img, chip("NÃO ERA DE TIME GRANDE", 52, WHITE, INK), cx, 400, t, wt(15, "nao", 3.6) - 0.2, 0.25, -2)


# 16 — era um desenho de caneta
def s16(img, t, T):
    solid(img, (16, 20, 40)); img.alpha_composite(rays(W, H, cx, 840, T, (150, 190, 255), 14, 50))
    put(img, pulso(1000, pen_crest(300, 1.0), baby=True, glow=0.5), W / 2 - 40, 840, 1, 1.0 + 0.05 * clamp(t / 1.5))
    pop(img, txt("UM DESENHO DE CANETA.", 68, WHITE, 10), cx, 1230, t, 0.3, 0.3)


# 17 — final: pela primeira vez + CTA
def s17(img, t, T):
    solid(img, (26, 30, 52)); img.alpha_composite(rays(W, H, cx, 820, T, (255, 220, 150), 14, 60))
    put(img, pulso(760, pen_crest(300, 1.0), sleeve=PL_GREEN), W / 2 - 160, 760)
    put(img, pulso(560, pen_crest(300, 1.0), baby=True), W / 2 - 220, 1080)
    tp = wt(17, "primeira", 1.0) - 0.2
    pop(img, txt("PELA PRIMEIRA VEZ,", 74, WHITE, 10), cx, 400, t, tp, 0.3)
    pop(img, txt("ALGUÉM NASCEU TORCENDO", 66, YEL, 10), cx, 490, t, wt(17, "nasceu", 2.4) - 0.2, 0.3)
    pop(img, txt("PRO TIME DO BENTO.", 66, YEL, 10), cx, 570, t, wt(17, "bento", 3.6) - 0.2, 0.3)
    tc = S.total - 3.6 - S.segs[17][0]
    if t > tc:
        pop(img, chip("QUAL ESCUDO TÁ NO SEU PULSO?", 52, INK, YEL), cx, 1260, t, tc, 0.25, -2)
        pop(img, chip("COMENTA AQUI", 46, WHITE, INK), cx, 1360, t, tc + 0.25, 0.25, 2)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, 1535, 0.85)


SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17]
MUS = os.environ.get("MUS", "Despair_and_Triumph")
S = Short("/home/claude/mundo4/m", SENTS, SC, "NESSE MUNDO #4", "dark", MUS, float(os.environ.get("MOFF", "0")))
S.MUSG = 0.07; S.DUCK = 0.5; S.WG = 0.30; S.DRIFT = False; S.CAPY = 0.725
S.total = S.total + 3.0
if __name__ == "__main__":
    sg = S.segs
    def at(i, w, d): return sg[i][0] + wt(i, w, d)
    # trilha baixa no vazio/escola, sobe na final e CRESCE forte do gol (13) até o fim
    S.SWELL = [(sg[4][0], sg[8][0], 0.6), (sg[10][0], sg[12][0], 1.3), (sg[12][0], sg[13][0], 0.7), (sg[13][0] + 1.5, S.total, 2.4)]
    ev = [("whoosh_grave", 0.0, 0.3), ("tambor_impacto", 0.75, 0.35), ("carimbo", at(0, "pulso", 5.6) - 0.15, 0.35),
          ("torcida_aww", sg[1][0] + 1.2, 0.12), ("carimbo", at(1, "nunca", 3.6) - 0.1, 0.3),
          ("carimbo", at(2, "natal", 4.6) - 0.1, 0.3), ("carimbo", at(3, "vida", 2.4) - 0.15, 0.3),
          ("buzzer", at(4, "var", 2.6) - 0.2, 0.18), ("whoosh_grave", sg[5][0], 0.3),
          ("tecla", at(6, "desenhava", 2.0), 0.15), ("whoosh_2", sg[7][0] - 0.05, 0.25), ("buzzer", at(7, "dizia", 5.6) - 0.5, 0.1),
          ("pop_1", at(8, "sete", 2.2) - 0.15, 0.22), ("carimbo", at(8, "pulso", 7.6) - 0.1, 0.35), ("swish_1", sg[10][0] - 0.05, 0.25),
          ("ding", at(10, "final", 4.6) - 0.2, 0.2), ("coracao_batida", sg[11][0] + 0.2, 0.3), ("coracao_rapido", sg[12][0], 0.3),
          ("apito_curto", sg[13][0] + 0.05, 0.18), ("chute_bola_1", at(13, "subiu", 1.6) + 0.3, 0.3), ("riser", at(13, "gol", 4.4) - 1.0, 0.16),
          ("torcida_grita_gol", at(13, "gol", 4.4) - 0.15, 0.3), ("whoosh_3", sg[14][0] - 0.05, 0.25), ("ding", at(16, "caneta", 0.8), 0.22),
          ("pop_1", S.total - 3.6, 0.25)]
    main(S, extra=ev)
