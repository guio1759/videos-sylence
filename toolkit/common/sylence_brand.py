"""IDENTIDADE VISUAL SYLENCE FC (pedido do usuário 10/12/2026: "identidade foda pra usar em todos os vídeos,
prender as pessoas e chamar elas").

Conceito: "o silêncio antes do grito". Motivo recorrente = a ONDA SONORA que fica reta (silêncio) e explode num pico
(o lance / a revelação). Ela aparece na vinheta, sublinhando títulos, nas transições e na barra de progresso.

Paleta (sempre a mesma, em todos os vídeos):
  NOITE  #0A0E13  fundo        | CARVAO #151B23 cards        | VERDE  #2BFF88 cor da marca (energia, destaque)
  CREME  #F2EBDD  texto/papel  | AMARELO #FFD60A marca-texto | VERMELHO #FF3B3B derrota/alerta
Fontes: Anton (títulos e números, CAIXA ALTA), Inter Black/Bold (textos e legenda), Caveat (anotação à mão).

Componentes (todos devolvem PIL RGBA; tamanhos em px para 1920x1080 ou 1080x1920):
  logo_mark(sz) · wordmark(h) · wave(w, h, t, spike) · chapter(n, tot, titulo, w) · lower_third(texto, tag, w)
  crest_card(logo, l1, l2, stamp) · result_row(logo, texto, sub, pill) · pill(txt, kind) · promise_badge(txt)
  callout(txt, sub) · comment_cta(palavra) · progress(itens, atual, w) · silhouette_reveal(h, t) · end_card(W, H)
  bg(W, H, T) fundo NOITE com brilho verde e grão · big_behind(img, palavra, foto_recorte, ...) texto gigante atrás.
Legenda dos shorts: blocos de 2–3 palavras, branca, palavra falada em VERDE (CAP_HOT).
"""
import math, random, functools, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from fonts import F

NOITE = (10, 14, 19); CARVAO = (21, 27, 35); VERDE = (43, 255, 136); CREME = (242, 235, 221)
AMARELO = (255, 214, 10); VERMELHO = (255, 59, 59); CINZA = (120, 130, 142); BRANCO = (255, 255, 255)
CAP_HOT = VERDE
INTER = "/usr/share/fonts/opentype/inter/"


@functools.lru_cache(64)
def I(size, w="Black"):
    from PIL import ImageFont
    return ImageFont.truetype(INTER + f"Inter-{w}.otf", int(size))


def A(size): return F("anton", int(size))
def C(size): return F("caveat", int(size))


def _glow(el, col, rad=18, k=1.0):
    g = Image.new("RGBA", (el.width + rad * 4, el.height + rad * 4), (0, 0, 0, 0))
    g.paste(col + (int(255 * k),), (rad * 2, rad * 2), el.split()[3]); g = g.filter(ImageFilter.GaussianBlur(rad))
    g.alpha_composite(el, (rad * 2, rad * 2)); return g


# ---------------- fundo ----------------
@functools.lru_cache(4)
def _grain(W, H):
    rng = np.random.default_rng(3); n = rng.normal(0, 6, (H // 2, W // 2)).repeat(2, 0).repeat(2, 1)[:H, :W]
    return n.astype(np.float32)


def bg(W, H, T=0.0, glow=(0.5, 0.42), col=VERDE, strength=0.22):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    gx, gy = W * (glow[0] + 0.03 * math.sin(T * 0.5)), H * glow[1]
    r = np.sqrt(((x - gx) / (W * 0.55)) ** 2 + ((y - gy) / (H * 0.55)) ** 2)
    a = np.clip(1 - r, 0, 1) ** 2 * strength
    base = np.array(NOITE, np.float32)[None, None, :] * (1 - a[..., None]) + np.array(col, np.float32)[None, None, :] * a[..., None]
    vig = np.clip(1 - 0.45 * np.clip(np.sqrt(((x - W / 2) / W) ** 2 + ((y - H / 2) / H) ** 2) * 1.6 - 0.3, 0, 1), 0, 1)
    base = base * vig[..., None] + _grain(W, H)[..., None]
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")  # linhas finas de "sinal" ao fundo
    for k in range(5):
        yy = H * (0.18 + 0.16 * k) + 12 * math.sin(T * 0.6 + k)
        d.line([(xx, yy + 10 * math.sin(xx / 140 + T + k)) for xx in range(0, W + 40, 40)], fill=col + (9,), width=2)
    return im


# ---------------- marca ----------------
def wave_pts(w, h, t=1.0, spike=0.5, seed=4):
    """onda: reta (silêncio) até 'spike', explode no pico e volta. t = 0..1 revela da esquerda p/ direita."""
    rnd = random.Random(seed); pts = []
    n = int(max(28, min(90, w / 9)))
    for k in range(int(n * max(0.02, min(1, t))) + 1):
        u = k / n; dx = abs(u - spike)
        amp = math.exp(-(dx / 0.1) ** 2) * (1 if k % 2 else -1) * (0.95 - 0.25 * rnd.random())
        amp += (rnd.random() - 0.5) * 0.04
        pts.append((u * w, h / 2 - amp * h / 2))
    return pts


def wave(w, h, t=1.0, spike=0.5, col=VERDE, width=None, glow=True):
    w, h = int(w), int(h); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = wave_pts(w, h, t, spike)
    if len(pts) > 1: d.line(pts, fill=col, width=width or max(3, h // 18), joint="curve")
    return _glow(im, col, max(4, h // 14), 0.8) if glow else im


def logo_mark(sz, t=1.0):
    sz = int(sz); im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, sz - 1, sz - 1), int(sz * 0.24), fill=CARVAO, outline=VERDE, width=max(3, sz // 28))
    wv = wave(sz * 0.8, sz * 0.62, t, 0.55, VERDE, max(4, sz // 18), glow=False)
    im.alpha_composite(wv, (int(sz * 0.1), int(sz * 0.19)))
    return _glow(im, VERDE, max(6, sz // 10), 0.45)


def wordmark(h, t=1.0, sub=True):
    h = int(h); f = A(h); s = "SYLENCE"; fc = I(h * 0.34, "Black"); fs = I(h * 0.2, "Bold"); tag = "O FUTEBOL QUE NINGUÉM TE CONTA"
    x0 = int(h * 1.3); bx = x0 + f.getlength(s) + h * 0.12; bw = fc.getlength("FC") + h * 0.26
    w = int(max(bx + bw, x0 + fs.getlength(tag)) + 20)
    im = Image.new("RGBA", (w, int(h * (1.62 if sub else 1.3))), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    mk = logo_mark(h * 1.05, t); im.alpha_composite(mk, (0, int((h * 1.25 - mk.height) / 2)))
    d.text((x0, int(h * 0.06)), s, font=f, fill=CREME)
    d.rounded_rectangle((bx, h * 0.2, bx + bw, h * 0.2 + h * 0.46), 10, fill=VERDE)
    d.text((bx + bw / 2, h * 0.2 + h * 0.23), "FC", font=fc, fill=NOITE, anchor="mm")
    if sub: d.text((x0 + 2, h * 1.3), tag, font=fs, fill=VERDE)
    return im


# ---------------- textos e cards ----------------
def title(s, size, col=CREME, hl=None, hl_col=VERDE):
    """título Anton; palavras em 'hl' ganham cor de destaque."""
    f = A(size); words = s.split(" "); sp = f.getlength(" ")
    w = int(sum(f.getlength(x) for x in words) + sp * (len(words) - 1)) + 20
    im = Image.new("RGBA", (w, int(size * 1.3)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 10
    for wd in words:
        c = hl_col if hl and wd.strip(".,!?").upper() in [h.upper() for h in hl] else col
        d.text((x + 4, 6), wd, font=f, fill=(0, 0, 0, 150)); d.text((x, 0), wd, font=f, fill=c); x += f.getlength(wd) + sp
    return im


def pill(txt, kind="win", size=30):
    cols = {"win": (VERDE, NOITE), "loss": (VERMELHO, BRANCO), "draw": (CINZA, BRANCO), "info": (AMARELO, NOITE), "dark": (CARVAO, CREME)}
    bgc, fg = cols[kind]; f = I(size, "Black"); w = int(f.getlength(txt) + size * 1.4); h = int(size * 1.6)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=bgc); d.text((w / 2, h / 2), txt, font=f, fill=fg, anchor="mm"); return im


def card(w, h, border=VERDE, alpha=235):
    w, h = int(w), int(h); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=CARVAO + (alpha,), outline=border + (110,), width=3)
    d.line((26, 3, w * 0.35, 3), fill=border, width=5)  # filete de marca no topo
    return im


def stamp(txt, size=60, col=VERMELHO, rot=-12):
    f = A(size); w = int(f.getlength(txt) + size * 0.9); h = int(size * 1.55)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w - 5, h - 5), 12, outline=col, width=max(4, size // 10)); d.text((w / 2, h / 2), txt, font=f, fill=col, anchor="mm")
    rnd = random.Random(2)  # desgaste de carimbo
    for _ in range(int(w * h / 900)):
        x, y = rnd.randint(0, w), rnd.randint(0, h); d.point((x, y), fill=(0, 0, 0, 0))
    return im.rotate(rot, expand=True, resample=Image.BICUBIC)


def crest_card(lg, l1, l2, st=None, w=300, h=360):
    c = card(w, h); d = ImageDraw.Draw(c)
    if lg is not None:
        l = lg.copy(); l.thumbnail((int(w * 0.5), int(h * 0.42)), Image.LANCZOS); c.alpha_composite(l, (int(w / 2 - l.width / 2), int(h * 0.1)))
    d.text((w / 2, h * 0.68), l1, font=A(h * 0.1), fill=CREME, anchor="mm")
    f2 = I(h * 0.055, "Bold")
    while f2.getlength(l2) > w - 30 and f2.size > 10: f2 = I(f2.size - 1, "Bold")
    d.text((w / 2, h * 0.82), l2, font=f2, fill=VERDE, anchor="mm")
    if st:
        c.alpha_composite(Image.new("RGBA", c.size, (0, 0, 0, 0)))
        s = stamp(st, int(h * 0.13)); c.alpha_composite(s, (int(w - s.width - 8), int(h * 0.3)))
    return c


def result_row(lg, txt, sub, kind, w=820, h=96):
    c = card(w, h, CINZA, 230); d = ImageDraw.Draw(c)
    if lg is not None:
        l = lg.copy(); l.thumbnail((h - 26, h - 26), Image.LANCZOS); c.alpha_composite(l, (18, int(h / 2 - l.height / 2)))
    d.text((h + 6, h * 0.3), txt, font=A(h * 0.36), fill=CREME, anchor="lm"); d.text((h + 6, h * 0.72), sub, font=I(h * 0.17, "Bold"), fill=CINZA, anchor="lm")
    p = pill({"win": "VITÓRIA", "loss": "DERROTA", "draw": "EMPATE"}[kind], kind, h * 0.2); c.alpha_composite(p, (int(w - p.width - 20), int(h / 2 - p.height / 2)))
    return c


def lower_third(txt, tag="LANCE", w=900, credit=None):
    """etiqueta de imagem real (clipe/foto): canto inferior esquerdo, sempre."""
    f = I(30, "Black"); tw = int(f.getlength(txt)); tg = I(24, "Black"); gw = int(tg.getlength(tag)) + 30
    W_ = gw + tw + 60; H_ = 58 + (34 if credit else 0)
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, gw, 58), 10, fill=VERDE); d.text((gw / 2, 29), tag, font=tg, fill=NOITE, anchor="mm")
    d.rounded_rectangle((gw - 10, 0, W_ - 1, 58), 10, fill=NOITE + (225,)); d.rectangle((gw - 10, 0, gw, 58), fill=VERDE)
    d.text((gw + 20, 29), txt, font=f, fill=CREME, anchor="lm")
    if credit: d.text((4, 74), credit, font=I(20, "Medium"), fill=(200, 200, 200))
    return im


def chapter(n, tot, ttl, w=1200, t=1.0):
    """card de capítulo: '02 / 05' + título + onda sublinhando."""
    f = A(120); tw = f.getlength(ttl); w = int(max(w, tw + 80)); h = 300
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((w / 2, 40), f"{n:02d} / {tot:02d}", font=I(40, "Black"), fill=VERDE, anchor="mm")
    d.text((w / 2, 140), ttl, font=f, fill=CREME, anchor="mm")
    wv = wave(min(w * 0.8, tw + 60), 70, t, 0.5); im.alpha_composite(wv, (int(w / 2 - wv.width / 2), 210))
    return im


def promise_badge(txt="REVELAÇÃO NO FIM", u=1.0):
    """selo fixo do loop aberto (canto superior direito) com barrinha que enche até a revelação."""
    f = I(24, "Black"); w = int(f.getlength(txt) + 90); h = 64
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=NOITE + (230,), outline=AMARELO, width=3)
    d.ellipse((14, 14, 42, 42), outline=AMARELO, width=4); d.text((28, 28), "?", font=I(20, "Black"), fill=AMARELO, anchor="mm")
    d.text((56, 28), txt, font=f, fill=AMARELO, anchor="lm")
    d.rounded_rectangle((14, h - 12, w - 14, h - 6), 3, fill=(60, 60, 60)); d.rounded_rectangle((14, h - 12, 14 + (w - 28) * max(0.02, min(1, u)), h - 6), 3, fill=AMARELO)
    return im


def callout(txt, sub=None, size=86):
    """CHAMADA direta para quem assiste ('EI, VOCÊ', 'PRESTA ATENÇÃO NISSO'): faixa amarela inclinada."""
    f = A(size); w = int(f.getlength(txt) + size * 0.9); h = int(size * 1.45) + (int(size * 0.55) if sub else 0)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, size * 1.45), fill=AMARELO); d.text((w / 2, size * 0.72), txt, font=f, fill=NOITE, anchor="mm")
    if sub: d.rectangle((size * 0.4, size * 1.45, w - size * 0.4, h), fill=NOITE); d.text((w / 2, size * 1.45 + size * 0.27), sub, font=I(size * 0.3, "Black"), fill=AMARELO, anchor="mm")
    return im.rotate(-3, expand=True, resample=Image.BICUBIC)


def comment_cta(word, pre="COMENTA", post="se você acha que dá Verdão", w=820):
    """CTA de palavra-chave: caixa de comentário + botão verde com a palavra."""
    h = 230; im = card(w, h, VERDE); d = ImageDraw.Draw(im)
    d.ellipse((28, 30, 96, 98), fill=CINZA); d.text((62, 64), "@", font=I(34, "Black"), fill=NOITE, anchor="mm")
    d.rounded_rectangle((116, 30, w - 28, 98), 34, fill=(36, 44, 56)); d.text((140, 64), f"{pre}…", font=I(30, "Bold"), fill=CINZA, anchor="lm")
    f = A(84); bw = f.getlength(word) + 60
    d.rounded_rectangle((28, 120, 28 + bw, 206), 18, fill=VERDE); d.text((28 + bw / 2, 163), word, font=f, fill=NOITE, anchor="mm")
    d.text((50 + bw, 163), post, font=C(48), fill=CREME, anchor="lm")
    return im


def progress(items, cur, w=1700):
    """barra de capítulos (pílulas): feitas = verde escuro, atual = verde aceso, próximas = cinza."""
    n = len(items); gap = 14; pw = (w - gap * (n - 1)) / n; h = 52
    im = Image.new("RGBA", (int(w), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, s in enumerate(items):
        x = k * (pw + gap); c = VERDE if k == cur else ((22, 90, 55) if k < cur else (40, 46, 56)); fg = NOITE if k == cur else (CREME if k < cur else CINZA)
        d.rounded_rectangle((x, 0, x + pw, h), h // 2, fill=c); f = I(22, "Black")
        while f.getlength(s) > pw - 24 and f.size > 12: f = I(f.size - 1, "Black")
        d.text((x + pw / 2, h / 2), s, font=f, fill=fg, anchor="mm")
    return im


def silhouette_reveal(h, q=True):
    """silhueta do 'jogador mais perigoso' (loop aberto até o fim)."""
    h = int(h); w = int(h * 0.8); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((w * 0.3, h * 0.08, w * 0.7, h * 0.5), fill=(4, 6, 8)); d.rounded_rectangle((w * 0.08, h * 0.52, w * 0.92, h * 1.1), int(w * 0.25), fill=(4, 6, 8))
    d.rectangle((w * 0.42, h * 0.45, w * 0.58, h * 0.56), fill=(4, 6, 8))
    im = _glow(im, AMARELO, max(8, h // 30), 0.55)
    if q:
        d2 = ImageDraw.Draw(im); d2.text((im.width / 2, im.height * 0.32), "?", font=A(h * 0.3), fill=AMARELO, anchor="mm")
    return im


def big_behind(img, word, cut=None, cx=None, y=None, size=None, t=0.0, col=VERDE):
    """palavra gigante ATRÁS da pessoa recortada (rembg u2net), deslizando devagar."""
    W, H = img.size; cx = cx or W / 2; y = y or H * 0.45; size = size or int(H * 0.36)
    f = A(size); tw = f.getlength(word); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((cx - tw / 2 - 60 * t, y - size * 0.62), word, font=f, fill=col + (235,)); img.alpha_composite(lay)
    if cut is not None: img.alpha_composite(cut, (int(cx - cut.width / 2), int(H - cut.height)))


def end_card(W, H, nxt=("QUARTA 19H", "DOMINGO 12H")):
    im = bg(W, H, 0, (0.5, 0.4)); d = ImageDraw.Draw(im)
    wm = wordmark(int(min(W, H) * 0.11)); im.alpha_composite(wm, (int(W / 2 - wm.width / 2), int(H * 0.2)))
    b = pill("INSCREVA-SE", "win", int(min(W, H) * 0.045)); im.alpha_composite(b, (int(W / 2 - b.width / 2), int(H * 0.52)))
    d.text((W / 2, H * 0.68), "VÍDEO LONGO TODA " + " E ".join(nxt), font=I(min(W, H) * 0.032, "Black"), fill=CREME, anchor="mm")
    return im
