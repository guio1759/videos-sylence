"""SÁB 19/12 12:30 — NESSE MUNDO #3 "a voz do gol" (ficção, personagens e clube inventados: Farol FC).
Regra: todo gol do seu time vem com a voz, dentro da cabeça, de quem te ensinou a torcer; quando a pessoa vai embora pra sempre, a voz some.
Virada: no gol do título o Theo ouve silêncio (medo da regra) — a vó estava duas fileiras atrás: a voz só toca na cabeça quando a pessoa NÃO está do seu lado.
Callbacks: a colher de pau na panela (tum tum tum), a cabeça com a onda de som.
Uso: python3 mundo3.py prev | part k K | final K   (pasta de trabalho /home/claude/mundo3/m, motor /home/claude/w3)."""
import sys, os
sys.path.insert(0, "/home/claude/w3"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/mundo")
from extra import *
from art import *
from art import gray as _g
sys.modules.pop("scripts", None); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scripts import MUNDO
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
SENTS = [(s, 1.0, 0.0) for s in MUNDO]
YEL = (255, 214, 10); GRN = (40, 220, 110); REDL = (255, 60, 60); NIGHT = (14, 18, 34)
NAVY = (18, 40, 86); FBLUE = (30, 90, 200); FYEL = (255, 200, 40)   # Farol FC: azul-marinho e amarelo
THEO_SHIRT = (30, 90, 200)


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
def bob(t, a=6, f=3): return a * math.sin(t * f)
def vig(img, a=110):
    m = Image.new("L", (W, H), a); ImageDraw.Draw(m).ellipse((-W * 0.3, -H * 0.05, W * 1.3, H * 1.05), fill=0); m = m.filter(ImageFilter.GaussianBlur(120))
    img.alpha_composite(Image.merge("RGBA", (m.point(lambda _: 0),) * 3 + (m,)))
def desat(img, k=0.85):
    g = img.convert("L").convert("RGBA"); img.paste(Image.blend(img, g, k))
def flash(img, t, t0, col=(255, 255, 255), a=170, d=0.14):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def bubble(s, size=56, w=760, think=False, tail=0.25):
    f = font("blk", size); ls = wrap(s, f, w - 80); h = int(len(ls) * size * 1.2 + 70)
    im = Image.new("RGBA", (w, h + 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 40, fill=WHITE, outline=INK, width=7)
    if think:
        for k, r in enumerate((26, 17, 10)): x = w * tail - k * 26; y = h + 14 + k * 26; d.ellipse((x - r, y - r, x + r, y + r), fill=WHITE, outline=INK, width=5)
    else:
        d.polygon([(w * tail, h - 4), (w * tail - w * 0.05, h + 46), (w * tail + w * 0.13, h - 4)], fill=WHITE, outline=INK)
        d.line((w * tail + 4, h - 5, w * tail + w * 0.13 - 4, h - 5), fill=WHITE, width=9)
    for k, l in enumerate(ls): d.text((w / 2, 35 + size * 0.6 + k * size * 1.2), l, font=f, fill=INK, anchor="mm")
    return im


def vova(h=700, la=20, ra=-20, expr="smile", sit=False, k=0.0, look=0):
    """Vó Cida: cabelo branco com coque, óculos, blusa rosa e avental de florzinha."""
    im = person("fan", h, k=k, shirt=(200, 90, 120), hair=(232, 232, 236), la=la, ra=ra, expr=expr, sit=sit, seed=44, look=look)
    d = ImageDraw.Draw(im); u = h / 100.0; hx = im.width / 2 + look * u; hy = 0.05 * h + 15 * u; G = lambda c: _g(c, k)
    d.ellipse((hx - 5 * u, hy - 13 * u - 6 * u, hx + 5 * u, hy - 13 * u + 2 * u), fill=G((232, 232, 236)))  # coque
    ey = hy + 0.5 * u
    for sx in (-1, 1): d.ellipse((hx + sx * 5.2 * u - 3.4 * u, ey - 3.2 * u, hx + sx * 5.2 * u + 3.4 * u, ey + 3.2 * u), outline=G(INKC), width=max(2, int(0.8 * u)))
    neck = hy + 13 * u; hip = neck + 30 * u
    d.rounded_rectangle((hx - 10 * u, neck + 7 * u, hx + 10 * u, hip + (2 if sit else 9) * u), int(3 * u), fill=G((250, 244, 228)))  # avental
    rnd = random.Random(3)
    for j in range(14):
        x = hx + rnd.uniform(-8, 8) * u; y = neck + rnd.uniform(9, 36 if not sit else 30) * u; r = 1.3 * u
        c = G(rnd.choice([(230, 80, 110), (250, 180, 40), (90, 160, 220)]))
        for a in range(5): d.ellipse((x + 1.4 * r * math.cos(a * 1.256) - r * 0.7, y + 1.4 * r * math.sin(a * 1.256) - r * 0.7, x + 1.4 * r * math.cos(a * 1.256) + r * 0.7, y + 1.4 * r * math.sin(a * 1.256) + r * 0.7), fill=c)
        d.ellipse((x - r * 0.5, y - r * 0.5, x + r * 0.5, y + r * 0.5), fill=G((250, 230, 120)))
    return im


def theo(h=620, la=20, ra=-20, expr="smile", k=0.0, scarf=True, look=0):
    im = person("caio", h, k=k, shirt=THEO_SHIRT, la=la, ra=ra, expr=expr, seed=1, look=look)
    if scarf:  # cachecol do Farol (azul/amarelo)
        d = ImageDraw.Draw(im); u = h / 100.0; hx = im.width / 2; s = 0.82; head_r = 13 * u * 1.08
        top = im.height - 100 * u * s; neck = top + 2 * head_r + 2 * u; bw = 26 * u * 0.9
        for j in range(5): d.rectangle((hx - bw * 0.36 + j * bw * 0.144, neck - u, hx - bw * 0.36 + (j + 1) * bw * 0.144, neck + 5 * u), fill=_g(FYEL if j % 2 else NAVY, k))
    return im


def crest_farol(h=300, k=0.0):
    h = int(h); w = int(h * 0.84); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); G = lambda c: _g(c, k)
    pts = [(6, 6), (w - 6, 6), (w - 6, h * 0.55), (w / 2, h - 6), (6, h * 0.55)]
    d.polygon(pts, fill=G(NAVY)); d.line(pts + [pts[0]], fill=G(FYEL), width=max(4, h // 36))
    bx = w / 2
    d.polygon([(bx - h * 0.07, h * 0.78), (bx + h * 0.07, h * 0.78), (bx + h * 0.045, h * 0.36), (bx - h * 0.045, h * 0.36)], fill=G(WHITE))
    for j in range(3): d.rectangle((bx - h * 0.06 + j * 0.004 * h, h * (0.46 + j * 0.11), bx + h * 0.06 - j * 0.004 * h, h * (0.5 + j * 0.11)), fill=G((210, 40, 40)))
    d.rectangle((bx - h * 0.05, h * 0.29, bx + h * 0.05, h * 0.36), fill=G(FYEL))
    for sgn in (-1, 1): d.polygon([(bx, h * 0.325), (bx + sgn * h * 0.36, h * 0.22), (bx + sgn * h * 0.36, h * 0.43)], fill=G((255, 230, 120, 150)))
    d.text((w / 2, h * 0.13), "FAROL", font=font("blk", int(h * 0.12)), fill=G(FYEL), anchor="mm")
    return im


def panela(w=420, t=0.0, hit=None, k=0.0):
    """Panela de alumínio com a colher de pau batendo. hit = lista de tempos das batidas."""
    w = int(w); h = int(w * 1.05); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); G = lambda c: _g(c, k)
    y0 = h * 0.5
    d.rounded_rectangle((w * 0.1, y0, w * 0.9, h * 0.92), int(w * 0.08), fill=G((190, 196, 205)), outline=INK, width=6)
    d.rectangle((w * 0.06, y0 - 8, w * 0.94, y0 + 22), fill=G((215, 220, 228)), outline=INK, width=5)
    for sgn in (-1, 1): d.rounded_rectangle((w / 2 + sgn * w * 0.44 - 26, y0 + 10, w / 2 + sgn * w * 0.44 + 26, y0 + 40), 10, fill=G((60, 60, 66)))
    d.line((w * 0.25, y0 + 60, w * 0.25, h * 0.86), fill=G((235, 238, 244)), width=8)
    ph = 1.0
    for th in (hit or []):
        if th <= t < th + 0.22: ph = (t - th) / 0.22
    a = -55 + 50 * (1 - abs(math.sin(math.pi * min(1, ph)))) if hit else -30
    a = math.radians(a)
    px, py = w * 0.82, y0 - h * 0.02; L = w * 0.62
    x1, y1 = px + L * math.cos(math.pi + a), py + L * math.sin(math.pi + a)
    d.line((px + 40, py - 40, x1, y1), fill=G((150, 95, 45)), width=int(w * 0.045))
    d.ellipse((x1 - w * 0.07, y1 - w * 0.05, x1 + w * 0.07, y1 + w * 0.05), fill=G((165, 105, 50)), outline=INK, width=4)
    for th in (hit or []):
        if th <= t < th + 0.3:
            u = (t - th) / 0.3
            for r in (60, 110):
                rr = r * (0.5 + u); d.arc((w * 0.5 - rr, y0 - rr * 0.6, w * 0.5 + rr, y0 + rr * 0.6), 200, 340, fill=(255, 230, 80, int(255 * (1 - u))), width=7)
    return im


def head(w=700, t=0.0, waves=1.0, inner=None, k=0.0, col=(36, 44, 70)):
    """Cabeça de perfil (silhueta) com ondas de som dentro. waves 0..1; inner = imagem pequena dentro."""
    w = int(w); h = int(w * 1.15); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = _g(col, k)
    d.ellipse((w * 0.12, h * 0.02, w * 0.88, h * 0.72), fill=c)
    d.polygon([(w * 0.84, h * 0.34), (w * 0.97, h * 0.47), (w * 0.86, h * 0.5)], fill=c)  # nariz
    d.rounded_rectangle((w * 0.62, h * 0.48, w * 0.88, h * 0.66), int(w * 0.05), fill=c)  # queixo
    d.rectangle((w * 0.28, h * 0.6, w * 0.62, h * 0.86), fill=c); d.rounded_rectangle((w * 0.05, h * 0.8, w * 0.95, h), int(w * 0.12), fill=c)
    cxh, cyh = w * 0.47, h * 0.33
    if waves > 0:
        n = 13
        for j in range(n):
            x = cxh - w * 0.27 + j * w * 0.54 / (n - 1)
            amp = h * 0.12 * waves * (0.35 + 0.65 * abs(math.sin(t * 9 + j * 0.9))) * math.sin(math.pi * (j + 0.5) / n)
            d.line((x, cyh - amp, x, cyh + amp), fill=(255, 214, 10, 255), width=int(w * 0.028))
    else:
        d.line((cxh - w * 0.27, cyh, cxh + w * 0.27, cyh), fill=(200, 205, 215, 200), width=int(w * 0.012))
    if inner is not None: im.alpha_composite(inner, (int(cxh - inner.width / 2), int(h * 0.1 - inner.height * 0.2)))
    return im


def tvset(w=380, t=0.0):
    w = int(w); h = int(w * 0.85); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h * 0.82), 26, fill=(40, 42, 50), outline=INK, width=7)
    d.rounded_rectangle((22, 22, w - 22, h * 0.82 - 22), 14, fill=(60, 150, 90))
    for j in range(4): d.line((40, 40 + j * 40 + (t * 120) % 40, w - 40, 40 + j * 40 + (t * 120) % 40), fill=(80, 175, 110), width=3)
    d.text((w / 2, h * 0.41), "GOOOL!", font=font("blk", int(w * 0.17)), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=INK)
    for sgn in (-1, 1): d.line((w / 2, h * 0.82, w / 2 + sgn * w * 0.25, h), fill=INK, width=8)
    return im


def scoreboard(a, b, clock, w=880, red=False):
    sb = Image.new("RGBA", (w, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(sb)
    d.rounded_rectangle((0, 0, w, 400), 34, fill=(14, 16, 24, 245), outline=REDL if red else WHITE, width=7)
    sb.alpha_composite(crest_farol(190), (50, 40))
    d.text((w * 0.62, 140), f"{a} x {b}", font=font("blk", 170), fill=WHITE, anchor="mm")
    d.rounded_rectangle((w * 0.32, 278, w * 0.92, 370), 22, fill=REDL if red else (40, 44, 58)); d.text((w * 0.62, 324), clock, font=font("blk", 70), fill=WHITE, anchor="mm")
    return sb


def stands(img, t, blur=7, dim=90, k=0.0, wipe=None):
    full(img, bg_stands(W, H, k, t=t, wipe=wipe), blur=blur, dim=dim)


# 0 — gancho: cabeça com a onda de som e "GOL!" no frame 1, tranco aos 0,9 s
def s0(img, t, T):
    full(img, Image.new("RGBA", (W, H), NIGHT + (255,))); img.alpha_composite(rays(W, H, cx, 820, T, (255, 220, 120), 14, 40)); vig(img, 150)
    tb = 0.85
    z = 1.0 + (0.14 * (1 - clamp((t - tb) / 0.25)) if t > tb else 0)
    inner = txt("GOL!", 150, WHITE, 14) if (t < tb or t > tb + 0.1) else None
    put(img, head(700, t, 1.0, inner), cx + shake(t, tb, 16), 930, 1, z)
    flash(img, t, tb, (255, 214, 10), 150)
    put(img, txt("NESSE MUNDO...", 96, WHITE, 12), cx, 300, 1, 1.0, -2)
    pop(img, chip("TODO GOL TEM UMA VOZ", 60, INK, YEL), cx, 425, t, 0.05, 0.25, 2)
    pop(img, chip("DENTRO DA SUA CABEÇA", 54, WHITE, INK), cx, 1290, t, wt(0, "cabeca", 2.6) - 0.15, 0.25, -2)
    te = wt(0, "ensinou", 4.8) - 0.2
    if t > te: pop(img, stamp("DE QUEM TE ENSINOU", 72, RED), cx, 1405, t, te, 0.25, -5)


# 1 — o Marcão ouve a ex
def s1(img, t, T):
    stands(img, t, 6, 70)
    put(img, person("fan", 760, la=165, ra=-165, expr="shout", shirt=(200, 40, 40), seed=12), cx - 140, 1230 + abs(bob(t, 8, 9)))
    pop(img, chip("MARCÃO", 62, WHITE, INK), cx - 140, 1390, t, 0.05, 0.25, -3)
    tb = wt(1, "ex", 0.9) - 0.2
    if t > tb:
        th = person("fan", 300, la=150, ra=-150, expr="shout", shirt=(240, 120, 170), hair=(120, 60, 30), seed=5)
        b = bubble("GOOOL, MOZÃO!", 60, 560, think=True, tail=0.2)
        pop(img, b, cx + 60, 560, t, tb, 0.3, 3); pop(img, th, cx + 380, 760, t, tb + 0.1, 0.3, -4)
        pop(img, chip("A EX", 56, INK, YEL), cx + 330, 380, t, tb + 0.2, 0.2, 6)
    emo(img, "chorando_rindo", 890, 1000, t, wt(1, "hoje", 2.2) - 0.2, 150)
    pop(img, stamp("ATÉ HOJE", 90, RED), cx + 200, 1180, t, wt(1, "hoje", 2.2) - 0.1, 0.25, -8)


# 2 — o narrador da TV
def s2(img, t, T):
    full(img, bg_paper(W, H, 0.0, (230, 226, 240)))
    d = ImageDraw.Draw(img); d.rounded_rectangle((120, 1180, 960, 1360), 50, fill=(110, 80, 150)); d.rounded_rectangle((90, 1100, 990, 1210), 50, fill=(130, 98, 175))
    put(img, person("pai", 640, la=10, ra=-10, expr="o", shirt=(60, 140, 90), seed=8, sit=True), cx, 1060)
    tn = wt(2, "narrador", 1.0) - 0.25
    if t > tn:
        b = bubble("", 10, 470, think=True, tail=0.3); b = b.resize((470, 400)); b.alpha_composite(tvset(330, t), (70, 30))
        pop(img, b, cx + 180, 560, t, tn, 0.3, -3)
        pop(img, txt("GOOOOOL!", 90, YEL, 10), cx - 220, 420, t, tn + 0.3, 0.25, -6)
    pop(img, chip("APRENDEU SOZINHO", 58, WHITE, INK), cx, 1400, t, wt(2, "sozinho", 2.6) - 0.15, 0.25, -2)
    emo(img, "olhos", 180, 820, t, wt(2, "sozinho", 2.6), 140)


# 3 — a regra: quando a pessoa vai embora pra sempre, a voz some
def s3(img, t, T):
    full(img, Image.new("RGBA", (W, H), (22, 22, 30, 255))); vig(img, 160)
    ts = wt(3, "some", 4.2) - 0.25
    wv = 1.0 if t < ts else max(0.0, 1 - (t - ts) / 0.5)
    put(img, head(640, t, wv, k=0.4 if t > ts else 0.0), cx, 980)
    pop(img, chip("A REGRA", 64, INK, YEL), cx, 340, t, 0.05, 0.25, -3)
    pop(img, chip("FOI EMBORA PRA SEMPRE?", 54, WHITE, INK), cx, 470, t, wt(3, "embora", 2.6) - 0.2, 0.25, 2)
    if t > ts + 0.2: pop(img, stamp("A VOZ SOME", 110, RED), cx, 1380, t, ts + 0.2, 0.25, -6)
    if t > ts: desat(img, clamp((t - ts) / 0.5) * 0.8)


# 4 — Theo, 11, e a vó Cida, 79
def s4(img, t, T):
    full(img, bg_paper(W, H)); img.alpha_composite(rays(W, H, cx, 900, T, (255, 220, 140), 14, 40))
    put(img, theo(620, la=20, ra=-20, expr="smile"), cx - 250, 1200 + bob(t, 3, 4))
    pop(img, chip("THEO, 11", 60, WHITE, FBLUE), cx - 250, 1420, t, 0.05, 0.25, -3)
    tv = wt(4, "vo", 1.2) - 0.25
    if t > tv:
        pop(img, vova(820, la=25, ra=-25, expr="smile"), cx + 210, 1100, t, tv, 0.3)
        pop(img, chip("VÓ CIDA, 79", 60, INK, YEL), cx + 210, 1420, t, tv + 0.1, 0.25, 3)
    ta = wt(4, "avental", 3.6) - 0.2
    if t > ta: pop(img, chip("AVENTAL DE FLORZINHA", 46, WHITE, (200, 90, 120)), cx + 200, 420, t, ta, 0.25, -2); emo(img, "coracao_verde", cx - 260, 600, t, ta + 0.1, 130)


# 5 — a cozinha: colher de pau na panela a cada gol do Farol
def s5(img, t, T):
    full(img, bg_paper(W, H, 0.0, (250, 236, 214)))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 90):  # azulejo
        for y in range(0, 1150, 90): d.rectangle((x + 3, y + 3, x + 87, y + 87), outline=(225, 205, 180), width=3)
    d.rectangle((0, 1150, W, H), fill=(160, 110, 70)); d.rectangle((0, 1150, W, 1185), fill=(120, 80, 50))
    put(img, crest_farol(220), 870, 330, 1, 1.0, 4)
    put(img, icon_radio(220, t), 200, 980, 1, 1.0, -4)
    th = [wt(5, "colher", 2.2) - 0.1 + k * 0.45 for k in range(6)]
    put(img, vova(820, la=30, ra=-150 if t > th[0] - 0.3 else -30, expr="shout" if t > th[0] else "smile"), cx - 60, 1070)
    if t > th[0] - 0.3: put(img, panela(400, t, th), cx + 260, 1220)
    pop(img, chip("FOI ELA QUE ENSINOU", 54, INK, YEL), cx, 560, t, 0.05, 0.25, -2)
    if t > th[0]: pop(img, txt("TUM!", 110, YEL, 12), cx + 300, 860 - 20 * math.sin(t * 7), t, th[0], 0.2, 8)


# 6 — todo gol na cabeça do Theo: GOL, MEU NETO! + tum tum tum
def s6(img, t, T):
    stands(img, t * 1.5, 5, 60)
    put(img, theo(640, la=165, ra=-165, expr="shout"), cx, 1290 + abs(bob(t, 10, 9)))
    tg = wt(6, "gol", 2.4) - 0.2
    inner = vova(330, la=150, ra=-150, expr="shout")
    if t > tg:
        b = bubble("GOL, MEU NETO!", 66, 640, think=True, tail=0.5)
        pop(img, b, cx - 110, 560, t, tg, 0.3, -2); pop(img, inner, cx + 360, 560, t, tg + 0.1, 0.3, 4); flash(img, t, tg, (255, 214, 10), 110)
    tt = wt(6, "tum", 4.6) - 0.15
    for k in range(3):
        if t > tt + k * 0.32: pop(img, txt("TUM", 96, YEL, 10), cx - 300 + k * 300, 870 + 15 * (k % 2), t, tt + k * 0.32, 0.18, -8 + 8 * k)
    if t < tg: pop(img, chip("NA CABEÇA DO THEO", 56, WHITE, INK), cx, 420, t, 0.05, 0.25, -3)


# 7 — a vó ficou fraquinha
def s7(img, t, T):
    full(img, bg_paper(W, H, 0.45, (226, 226, 232)))
    d = ImageDraw.Draw(img); d.rectangle((560, 330, 980, 800), fill=(150, 175, 210), outline=(120, 110, 100), width=18); d.line((770, 330, 770, 800), fill=(120, 110, 100), width=12); d.line((560, 565, 980, 565), fill=(120, 110, 100), width=12)
    d.rounded_rectangle((170, 1020, 760, 1420), 60, fill=(140, 110, 90)); d.rounded_rectangle((120, 900, 260, 1420), 50, fill=(125, 98, 80)); d.rounded_rectangle((680, 900, 820, 1420), 50, fill=(125, 98, 80))
    put(img, vova(760, la=15, ra=-15, expr="sad", sit=True, k=0.35), 465, 1020 + bob(t, 2, 1.5))
    pop(img, chip("ESSE ANO...", 56, WHITE, INK), cx, 270, t, 0.05, 0.25, -3)
    pop(img, chip("NÃO SAI MAIS DE CASA", 54, INK, YEL), cx, 400, t, wt(7, "sai", 1.8) - 0.15, 0.25, 2)
    tj = wt(7, "jogo", 4.2) - 0.2
    if t > tj: put(img, tvset(280, t).convert("LA").convert("RGBA"), 840, 1180, 0.9, 1.0, -4); pop(img, stamp("NEM UM JOGO INTEIRO", 60, RED), 770, 900, t, tj, 0.25, -4)


# 8 — o Farol na final; a promessa
def s8(img, t, T):
    tp = wt(8, "prometeu", 3.0) - 0.2
    if t < tp:
        full(img, bg_stands(W, H, 0.0, t=t), blur=4, dim=60); img.alpha_composite(rays(W, H, cx, 820, T, (255, 225, 120), 16, 80))
        pop(img, crest_farol(320), cx - 220, 820, t, 0.05, 0.3, -6)
        pop(img, trophy(380), cx + 220, 830, t, wt(8, "final", 1.2) - 0.2, 0.3, 5)
        pop(img, txt("FINAL!", 170, YEL, 14), cx, 1200, t, wt(8, "final", 1.2) - 0.1, 0.25, -2)
        if t > wt(8, "final", 1.2): img.alpha_composite(confetti(W, H, t, seed=8))
        ti = wt(8, "ingresso", 2.4) - 0.2
        if t > ti: pop(img, chip("1 INGRESSO PRO THEO", 56, INK, YEL), cx, 1380, t, ti, 0.25, 3)
    else:
        full(img, bg_paper(W, H)); img.alpha_composite(rays(W, H, cx, 1000, T, (255, 230, 150), 12, 40))
        put(img, vova(700, la=10, ra=-10, expr="smile", sit=True), cx + 240, 1150)
        put(img, theo(600, la=150, ra=-20, expr="smile"), cx - 220, 1250)
        pop(img, bubble("VÓ, EU TRAGO ESSE TÍTULO PRA SENHORA!", 56, 760, tail=0.2), cx, 520, t, tp, 0.25, -2)
        put(img, trophy(170), cx - 330, 800, 1, 1.0 + 0.05 * math.sin(t * 5), -8)


# 9 — final, 0x0, 93 minutos
def s9(img, t, T):
    full(img, bg_stands(W, H, 0.3, t=t), blur=10, dim=150, dcol=(40, 6, 10))
    pulse = 0.5 + 0.5 * math.sin(t * 9)
    img.alpha_composite(Image.new("RGBA", (W, H), (255, 30, 30, int(40 * pulse))))
    tz = wt(9, "noventa", 1.6) - 0.15
    mins = 90 if t < tz else min(93, 90 + int((t - tz) / 0.25))
    pop(img, scoreboard(0, 0, f"{mins}:00", 880, red=t > tz), cx + shake(t, tz + 0.75, 14), 820, t, 0.0, 0.25)
    if t > tz + 0.75: pop(img, txt("93'", 260, REDL, 16), cx, 1260, t, tz + 0.75, 0.2, -3)
    put(img, theo(420, la=0, ra=0, expr="o"), cx + 330, 1360)
    emo(img, "olhos", 220, 1300, t, tz, 150)


# 10 — escanteio, cabeçada, GOL!
def s10(img, t, T):
    tg = wt(10, "gol", 1.7) - 0.1
    full(img, Image.new("RGBA", (W, H), (34, 120, 60, 255)))
    d = ImageDraw.Draw(img)
    for j in range(8): d.rectangle((0, j * 240, W, j * 240 + 120), fill=(40, 132, 68))
    d.rectangle((180, 500, 900, 860), outline=WHITE, width=16)  # gol
    for x in range(200, 900, 45): d.line((x, 510, x, 850), fill=(230, 230, 230, 160), width=3)
    for y in range(520, 860, 45): d.line((190, y, 890, y), fill=(230, 230, 230, 160), width=3)
    te = wt(10, "cabecada", 0.8) - 0.1
    # bola: escanteio (curva) -> cabeçada -> rede
    if t < te: u = clamp(t / max(0.3, te)); bx, by = 1060 - 600 * u, 1500 - 520 * u + 260 * math.sin(math.pi * u) * -1
    else: u = clamp((t - te) / max(0.2, tg - te)); bx, by = 460 + 120 * u, 1240 - 520 * ease(u)
    if t < tg + 0.15:
        put(img, person("fan", 520, la=40, ra=-40, expr="shout", shirt=FBLUE, seed=31), 470, 1480)
        d.ellipse((bx - 42, by - 42, bx + 42, by + 42), fill=WHITE, outline=INK, width=6); d.regular_polygon((bx, by, 16), 5, fill=INK)
    if t > tg:
        flash(img, t, tg, (255, 255, 255), 230, 0.18)
        img.alpha_composite(rays(W, H, cx, 700, T, (255, 230, 120), 18, 120))
        pop(img, txt("GOOOL!", 230, YEL, 18), cx + shake(t, tg, 22, 0.35), 1050, t, tg, 0.2, -4)
        pop(img, crest_farol(260), cx, 1420, t, tg + 0.15, 0.25, 5)
        img.alpha_composite(confetti(W, H, t - tg, seed=5))
    else:
        pop(img, chip("ESCANTEIO", 60, INK, YEL), cx, 320, t, 0.0, 0.2, -3)
        if t > te: pop(img, chip("CABEÇADA", 60, WHITE, INK), cx, 440, t, te, 0.2, 3)


# 11 — e dentro da cabeça do Theo... silêncio
def s11(img, t, T):
    stands(img, t * 2, 8, 120)
    desat(img, 0.9)
    ts = wt(11, "silencio", 2.0) - 0.2
    put(img, head(660, t, 1.0 if t < ts else 0.0), cx, 950, 1, 1.0 + 0.05 * clamp(t / 3))
    if t > ts: pop(img, txt("silêncio.", 110, (220, 220, 225), 8), cx, 1400, t, ts, 0.5)


# 12 — nenhum grito, nenhuma panela, nada
def s12(img, t, T):
    full(img, Image.new("RGBA", (W, H), (16, 16, 20, 255))); vig(img, 160)
    tg = 0.05; tp = wt(12, "panela", 1.0) - 0.15; tn = wt(12, "nada", 1.8) - 0.15
    if t > tg:
        pop(img, bubble("GOL, MEU NETO!", 54, 600, tail=0.3), cx, 450, t, tg, 0.2, -3)
        ImageDraw.Draw(img).line((cx - 320, 520, cx + 320, 380), fill=REDL, width=18)
    if t > tp:
        put(img, panela(360, t, None, k=0.9), cx, 900, 1, 1.0, 0); ImageDraw.Draw(img).line((cx - 220, 1050, cx + 220, 760), fill=REDL, width=18)
    if t > tn: pop(img, txt("NADA.", 200, WHITE, 12), cx, 1230, t, tn, 0.2)


# 13 — o estádio pulando, o Theo parado chorando
def s13(img, t, T):
    full(img, bg_stands(W, H, 0.0, t=t * 2.5), blur=3, dim=40); img.alpha_composite(confetti(W, H, t + 2, seed=9))
    for j, (x, sd) in enumerate(((150, 51), (330, 52), (760, 53), (950, 54))):
        put(img, person("fan", 480, la=165, ra=-165, expr="shout", shirt=FBLUE if j % 2 else FYEL, seed=sd), x, 1240 + abs(bob(t + j, 14, 10)))
    put(img, theo(640, la=5, ra=-5, expr="sad", k=0.85), cx, 1300)
    emo(img, "chorando", cx + 170, 980, t, 0.3, 150)
    pop(img, chip("ELE CONHECIA A REGRA", 56, WHITE, INK), cx, 400, t, wt(13, "conhecia", 3.6) - 0.2, 0.25, -2)


# 14 — duas fileiras atrás: a colher de pau na panela
def s14(img, t, T):
    stands(img, t, 9, 110); desat(img, 0.6)
    th = [wt(14, "bateu", 2.6) - 0.05 + k * 0.4 for k in range(4)]
    put(img, theo(560, la=5, ra=-5, expr="o", k=0.6, look=-3), cx - 260, 1450)
    pop(img, chip("2 FILEIRAS ATRÁS", 56, INK, YEL), cx, 330, t, wt(14, "fileiras", 0.9) - 0.2, 0.25, -3)
    if t > th[0] - 0.4:
        z = 0.7 + 0.3 * ease((t - th[0] + 0.4) / 0.5)
        put(img, panela(560, t, th), cx + 160, 860, 1, z, -6)
    if t > th[0]: pop(img, txt("TUM!", 130, YEL, 12), cx + 330, 560, t, th[0], 0.2, 8)


# 15 — GOL, MEU NETO! de verdade
def s15(img, t, T):
    full(img, bg_stands(W, H, 0.0, t=t * 2), blur=3, dim=30); img.alpha_composite(rays(W, H, cx, 640, T, (255, 225, 140), 16, 90))
    flash(img, t, 0.0, (255, 230, 120), 220, 0.2)
    th = [0.2 + k * 0.4 for k in range(5)]
    put(img, vova(820, la=165, ra=-150, expr="shout"), cx - 120, 1180 + abs(bob(t, 6, 9)))
    put(img, panela(330, t, th), cx + 300, 1200, 1, 1.0, -8)
    pop(img, bubble("GOL, MEU NETO!", 84, 820, tail=0.35), cx, 470, t, 0.0, 0.2, -2)
    pop(img, stamp("DE VERDADE", 100, (20, 150, 70)), cx + 230, 740, t, wt(15, "verdade", 1.4) - 0.1, 0.25, -6)
    img.alpha_composite(confetti(W, H, t, seed=4))


# 16 — a vó foi escondida com a mãe do Theo
def s16(img, t, T):
    stands(img, t, 6, 60)
    put(img, person("pai", 720, la=60, ra=-20, expr="smile", shirt=(240, 150, 60), hair=(90, 55, 30), seed=61), cx + 300, 1150)
    put(img, vova(760, la=60, ra=-110, expr="smile"), cx - 40, 1170)
    put(img, theo(560, la=130, ra=-60, expr="smile"), cx - 330, 1300)
    pop(img, chip("FOI ESCONDIDA", 64, INK, YEL), cx, 330, t, wt(16, "escondida", 1.6) - 0.2, 0.25, -3)
    pop(img, chip("COM A MÃE DO THEO", 52, WHITE, INK), cx + 200, 460, t, wt(16, "mae", 2.4) - 0.2, 0.25, 3)
    emo(img, "coracao_verde", cx - 330, 900, t, wt(16, "perto", 4.0) - 0.2, 140)


# 17 — a regra recontextualizada
def s17(img, t, T):
    full(img, Image.new("RGBA", (W, H), NIGHT + (255,))); img.alpha_composite(rays(W, H, cx, 900, T, (255, 225, 150), 14, 50))
    put(img, head(420, t, 1.0), cx - 230, 820, 1, 1.0)
    pop(img, chip("LONGE = VOZ NA CABEÇA", 40, INK, YEL), cx - 230, 1120, t, 0.1, 0.25, -3)
    tl = wt(17, "lado", 4.0) - 0.4
    if t > tl:
        pop(img, vova(380, la=60, ra=-20, expr="smile"), cx + 150, 830, t, tl, 0.3)
        pop(img, theo(320, la=20, ra=-60, expr="smile"), cx + 330, 880, t, tl, 0.3)
        pop(img, chip("DO SEU LADO = SILÊNCIO", 40, WHITE, (20, 150, 70)), cx + 240, 1120, t, tl + 0.15, 0.25, 3)
    pop(img, txt("A VOZ SÓ TOCA", 100, WHITE, 10), cx, 360, t, 0.05, 0.25, -2)
    pop(img, txt("QUANDO ELA NÃO ESTÁ", 76, YEL, 10), cx, 1360, t, wt(17, "nao", 2.6) - 0.2, 0.25, 2)


# 18 — final: pela primeira vez, ela estava ali
def s18(img, t, T):
    full(img, Image.new("RGBA", (W, H), (26, 30, 52, 255))); img.alpha_composite(rays(W, H, cx, 820, T, (255, 220, 150), 14, 60))
    d = ImageDraw.Draw(img); d.rectangle((0, 1440, W, H), fill=(44, 48, 66))
    put(img, vova(720, la=30, ra=-60, expr="closed"), cx - 120, 1200)
    put(img, theo(560, la=60, ra=-30, expr="closed"), cx + 200, 1300)
    put(img, panela(240, t, None), cx - 390, 1410, 1, 1.0, -6)
    tp = wt(18, "primeira", 3.0) - 0.2
    pop(img, txt("PELA PRIMEIRA VEZ,", 80, WHITE, 10), cx, 380, t, tp, 0.3)
    pop(img, txt("ELA ESTAVA ALI.", 110, YEL, 12), cx, 500, t, wt(18, "ali", 4.4) - 0.2, 0.3)
    tc = S.total - 3.4 - S.segs[18][0]
    if t > tc:
        pop(img, chip("QUAL VOZ VOCÊ OUVE NO GOL?", 52, INK, YEL), cx, 660, t, tc, 0.25, -2)
        pop(img, chip("COMENTA AQUI", 46, WHITE, INK), cx, 765, t, tc + 0.25, 0.25, 2)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 24), (235, 235, 235), 3), W / 2, H - 120, 0.85)


SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18]
MUS = os.environ.get("MUS", "Heartbreaking")
S = Short("/home/claude/mundo3/m", SENTS, SC, "NESSE MUNDO #3", "dark", MUS, float(os.environ.get("MOFF", "0")))
S.MUSG = 0.06; S.DUCK = 0.5; S.WG = 0.30
S.total = S.total + 2.6
if __name__ == "__main__":
    sg = S.segs
    def at(i, w, d): return sg[i][0] + wt(i, w, d)
    # trilha: mais baixa no silêncio (11–14) e CRESCENDO forte do gol de verdade (15) até o fim
    S.SWELL = [(sg[9][0], sg[11][0], 1.5), (sg[11][0], sg[15][0] - 0.1, 0.35), (sg[15][0], S.total, 2.4)]
    ev = [("whoosh_grave", 0.0, 0.3), ("torcida_grita_gol", 0.02, 0.15), ("tambor_impacto", 0.85, 0.35), ("glitch_1", 0.85, 0.15),
          ("pop_1", at(0, "cabeca", 2.6) - 0.15, 0.25), ("carimbo", at(0, "ensinou", 4.8) - 0.2, 0.4),
          ("torcida_comemora", sg[1][0] + 0.1, 0.12), ("pop_1", at(1, "ex", 0.9) - 0.2, 0.3), ("carimbo", at(1, "hoje", 2.2) - 0.1, 0.35),
          ("pop_1", at(2, "narrador", 1.0) - 0.25, 0.3), ("torcida_reacao_gol", at(2, "narrador", 1.0) + 0.3, 0.12), ("pop_1", at(2, "sozinho", 2.6) - 0.15, 0.25),
          ("pop_1", sg[3][0] + 0.05, 0.25), ("pop_1", at(3, "embora", 2.6) - 0.2, 0.2), ("whoosh_grave", at(3, "some", 4.2) - 0.3, 0.3), ("carimbo", at(3, "some", 4.2) - 0.05, 0.4),
          ("pop_1", sg[4][0] + 0.05, 0.25), ("pop_1", at(4, "vo", 1.2) - 0.25, 0.3), ("ding", at(4, "avental", 3.6) - 0.2, 0.2),
          ("pop_1", sg[5][0] + 0.05, 0.2)] + \
         [("tambor_impacto", at(5, "colher", 2.2) - 0.1 + k * 0.45, 0.16) for k in range(6)] + \
         [("torcida_grita_gol", at(6, "gol", 2.4) - 0.25, 0.16), ("ding", at(6, "gol", 2.4) - 0.2, 0.2)] + \
         [("tambor_impacto", at(6, "tum", 4.6) - 0.15 + k * 0.32, 0.2) for k in range(3)] + \
         [("pop_1", sg[7][0] + 0.05, 0.2), ("pop_1", at(7, "sai", 1.8) - 0.15, 0.2), ("carimbo", at(7, "jogo", 4.2) - 0.2, 0.3),
          ("torcida_comemora", sg[8][0] + 0.1, 0.16), ("tambor_impacto", at(8, "final", 1.2) - 0.1, 0.3), ("pop_1", at(8, "ingresso", 2.4) - 0.2, 0.25), ("pop_1", at(8, "prometeu", 3.0) - 0.2, 0.25),
          ("coracao_batida", sg[9][0], 0.35), ("tique", at(9, "noventa", 1.6) - 0.15, 0.3), ("tique", at(9, "noventa", 1.6) + 0.1, 0.3), ("tique", at(9, "noventa", 1.6) + 0.35, 0.3), ("buzzer", at(9, "noventa", 1.6) + 0.75, 0.18),
          ("apito_curto", sg[10][0] + 0.02, 0.2), ("chute_bola_1", at(10, "cabecada", 0.8) - 0.1, 0.35), ("torcida_grita_gol", at(10, "gol", 1.7) - 0.15, 0.32), ("tambor_impacto", at(10, "gol", 1.7) - 0.1, 0.4),
          ("whoosh_grave", sg[11][0], 0.35), ("coracao_batida", at(11, "silencio", 2.0) - 0.2, 0.3),
          ("buzzer", sg[12][0] + 0.05, 0.12), ("buzzer", at(12, "panela", 1.0) - 0.15, 0.12), ("bass_hit", at(12, "nada", 1.8) - 0.15, 0.35),
          ("coracao_batida", sg[13][0] + 0.2, 0.25), ("pop_1", at(13, "conhecia", 3.6) - 0.2, 0.2)] + \
         [("tambor_impacto", at(14, "bateu", 2.6) - 0.05 + k * 0.4, 0.22) for k in range(4)] + \
         [("riser", sg[15][0] - 0.9, 0.18), ("torcida_grita_gol", sg[15][0], 0.3), ("tambor_impacto", sg[15][0], 0.35)] + \
         [("tambor_impacto", sg[15][0] + 0.2 + k * 0.4, 0.15) for k in range(5)] + \
         [("carimbo", at(15, "verdade", 1.4) - 0.1, 0.3), ("pop_1", at(16, "escondida", 1.6) - 0.2, 0.25), ("pop_1", at(16, "mae", 2.4) - 0.2, 0.2), ("ding", at(16, "perto", 4.0) - 0.2, 0.2),
          ("pop_1", sg[17][0] + 0.05, 0.22), ("pop_1", at(17, "lado", 4.0) - 0.4, 0.25), ("ding", at(17, "lado", 4.0) - 0.25, 0.22),
          ("ding", at(18, "ali", 4.4) - 0.2, 0.25), ("pop_1", S.total - 3.4, 0.3), ("torcida_aww", S.total - 2.4, 0.1),
          # 18/12: ajustes do sfx_ouvido (cortes internos sem som e trechos > 3 s sem evento)
          ("whoosh_2", at(8, "prometeu", 3.0) - 0.25, 0.3), ("swish_1", sg[11][0] - 0.05, 0.3), ("whoosh_1", sg[15][0] - 0.05, 0.3), ("whoosh_3", sg[16][0] - 0.05, 0.3),
          ("pop_1", 8.6, 0.22), ("pop_1", 48.2, 0.22), ("ding", S.total - 1.2, 0.15)]
    main(S, extra=ev)
