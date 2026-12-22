"""Empire Math v3 (10/12/2026) — números com cara de documentário editorial, não de slide.
Pedido do usuário: "muito feio como mostra os números, parece muito slide e IA".
Linguagem: papel/jornal com textura, tinta preta, marca-texto amarelo, anotações à mão (Caveat) em vermelho,
etiquetas de preço físicas, post-its, sombras e leve rotação; tudo alinhado à esquerda (layout editorial),
movimento contínuo. Sobre foto: texto branco com sombra e sublinhado à mão.
Substitui as cenas big, count, vs, tl, chain e bars2 (registradas no EXT do engine)."""
import math, random, functools, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import engine as E
from fonts import F as FF

PAPER = (238, 231, 216); INK = (24, 22, 22); RED = (204, 30, 38); MARK = (255, 214, 0); BLUE = (20, 70, 160); GREEN = (22, 120, 70)
CUR = {"bg": None}


def S(x): return E.S(x)
def ease(u): return E.ease(u)
def eob(u): return E.eob(u)
def an(s): return FF("anton", int(s))
def cv(s): return FF("caveat", int(s))
def ib(s): return E.fi(s, True)


@functools.lru_cache(4)
def _paper(w, h):
    rng = np.random.default_rng(7)
    base = np.ones((h, w, 3), np.float32) * np.array(PAPER, np.float32)
    n = rng.normal(0, 7, (h // 2, w // 2, 1)).repeat(2, 0).repeat(2, 1)[:h, :w]
    base += n
    y, x = np.mgrid[0:h, 0:w]; r = np.sqrt(((x - w / 2) / w) ** 2 + ((y - h / 2) / h) ** 2); base *= (1 - 0.28 * np.clip(r - 0.2, 0, 1))[..., None]
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im)
    for _ in range(260):  # fibras
        x0, y0 = rng.integers(0, w), rng.integers(0, h); L = rng.integers(8, 40); a = rng.uniform(0, math.pi)
        d.line((x0, y0, x0 + L * math.cos(a), y0 + L * math.sin(a)), fill=(214, 205, 188), width=1)
    return im.convert("RGBA")


def paper(img, T=0):
    p = _paper(E.W + 80, E.H + 80); ox = int(40 + 30 * math.sin(T * 0.11)); oy = int(40 + 20 * math.cos(T * 0.09))
    img.paste(p.crop((ox, oy, ox + E.W, oy + E.H)).convert("RGB"), (0, 0))


def photo_mode(): return CUR["bg"] is not None


def shade_left(img, a=215):
    W, H = E.W, E.H
    g = np.linspace(a, 40, W).astype(np.uint8)[None, :].repeat(H, 0) if W > H else np.linspace(40, a, H).astype(np.uint8)[:, None].repeat(W, 1)
    m = Image.fromarray(g, "L"); blk = Image.new("RGB", (W, H), (8, 8, 10)); img.paste(blk, (0, 0), m)


def wobble(points, amp, seed):
    rnd = random.Random(seed); return [(x + rnd.uniform(-amp, amp), y + rnd.uniform(-amp, amp)) for x, y in points]


def hand_line(d, x0, y0, x1, y1, u, col=RED, w=8, seed=1):
    if u <= 0: return
    n = 18; pts = [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n + math.sin(k * 0.9 + seed) * S(4)) for k in range(n + 1)]
    pts = wobble(pts, S(2), seed)[: max(2, int((n + 1) * min(1, u)))]
    d.line(pts, fill=col, width=int(S(w)), joint="curve")


def hand_circle(d, cx, cy, rx, ry, u, col=RED, w=7, seed=3):
    if u <= 0: return
    n = 60; turn = 1.12; rnd = random.Random(seed)
    pts = []
    for k in range(int(n * min(1, u)) + 1):
        a = -2.2 + 2 * math.pi * turn * k / n; f = 1 + 0.06 * math.sin(k * 0.35 + seed) + rnd.uniform(-0.01, 0.01)
        pts.append((cx + rx * f * math.cos(a), cy + ry * f * math.sin(a)))
    if len(pts) > 1: d.line(pts, fill=col, width=int(S(w)), joint="curve")


def hand_arrow(d, x0, y0, x1, y1, u, col=RED, w=6, seed=5):
    if u <= 0: return
    mx, my = (x0 + x1) / 2 + (y1 - y0) * 0.18, (y0 + y1) / 2 - (x1 - x0) * 0.18
    n = 20; pts = []
    for k in range(int(n * min(1, u)) + 1):
        s = k / n; pts.append(((1 - s) ** 2 * x0 + 2 * (1 - s) * s * mx + s * s * x1, (1 - s) ** 2 * y0 + 2 * (1 - s) * s * my + s * s * y1))
    if len(pts) > 1: d.line(pts, fill=col, width=int(S(w)), joint="curve")
    if u >= 1:
        a = math.atan2(y1 - my, x1 - mx); L = S(34)
        for da in (2.6, -2.6): d.line((x1, y1, x1 + L * math.cos(a + da), y1 + L * math.sin(a + da)), fill=col, width=int(S(w)))


def marker(img, box, u, col=MARK, alpha=165, seed=2):
    if u <= 0: return
    x0, y0, x1, y1 = box; x1 = x0 + (x1 - x0) * min(1, u)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(seed)
    pts = [(x0, y0 + rnd.uniform(-4, 4))]
    for k in range(1, 9): pts.append((x0 + (x1 - x0) * k / 8, y0 + rnd.uniform(-S(6), S(6))))
    for k in range(8, -1, -1): pts.append((x0 + (x1 - x0) * k / 8, y1 + rnd.uniform(-S(6), S(6))))
    d.polygon(pts, fill=col + (alpha,)); img.alpha_composite(lay) if img.mode == "RGBA" else img.paste(lay, (0, 0), lay)


def shadowed(img, el, x, y, rot=0, sh=18, op=150):
    el = el.rotate(rot, expand=True, resample=Image.BICUBIC) if rot else el
    s = Image.new("RGBA", (el.width + 80, el.height + 80), (0, 0, 0, 0)); s.paste((0, 0, 0, op), (40, 40 + int(sh * 0.6)), el.split()[3])
    s = s.filter(ImageFilter.GaussianBlur(S(14)))
    img.paste(s, (int(x - s.width / 2), int(y - s.height / 2 + S(10))), s); img.paste(el, (int(x - el.width / 2), int(y - el.height / 2)), el)


def text_w(s, f): return f.getlength(s)


def source_of(label):
    m = re.search(r"\(([^)]*)\)", label)
    return (m.group(1) if m else ""), re.sub(r"\s*\([^)]*\)", "", label).strip()


# ------------------------------------------------------------------ COUNT
def sc_count3(img, t, dur, a, b, pre, suf, label, colname):
    W, H = E.W, E.H; vert = H > W; ph = photo_mode()
    if not ph: paper(img, t)
    else: shade_left(img, 225)
    d = ImageDraw.Draw(img, "RGBA")
    src, lab = source_of(label); ours = "OUR MATH" in label.upper()
    lab = lab.replace(" · OUR MATH", "").replace("OUR MATH", "").strip(" ·")
    u = ease(t / min(1.6, dur * 0.55)); v = E.lerp(a, b, u); s = E.fmtnum(v, b, pre, suf)
    full = E.fmtnum(b, b, pre, suf)
    x0 = W * (0.07 if not vert else 0.08); fs = S(330 if not vert else 320)
    f = an(fs)
    while f.getlength(full) > W * (0.82 if not vert else 0.84): fs -= 8; f = an(fs)
    yN = H * (0.52 if not vert else 0.47)
    ink = (250, 246, 236) if ph else (RED if colname == "red" else INK)
    # rótulo (pequeno, caixa alta, com marcador vermelho)
    fl = ib(S(40 if not vert else 44)); lines = E.wrap(lab, fl, W * (0.8 if not vert else 0.84))
    yl = yN - fs * 0.62 - S(56) * len(lines)
    d.rectangle((x0, yl - S(14), x0 + S(14), yl + S(14)), fill=RED)
    for i, ln in enumerate(lines): d.text((x0 + S(32), yl + i * S(56)), ln, font=fl, fill=(235, 232, 225) if ph else (70, 64, 58), anchor="lm")
    # marca-texto atrás do número (papel)
    nw = f.getlength(s)
    if not ph: marker(img, (x0 - S(14), yN - fs * 0.30, x0 + f.getlength(full) + S(18), yN + fs * 0.34), ease((t - 0.15) / 0.6), seed=int(b * 7) % 97)
    d = ImageDraw.Draw(img, "RGBA")
    # número com leve "assentar" (escala) e tremor enquanto conta
    jit = (1 - u) * S(3) * math.sin(t * 70)
    d.text((x0, yN + jit), s, font=f, fill=ink, anchor="lm", stroke_width=int(S(3)) if ph else 0, stroke_fill=(0, 0, 0))
    # sublinhado à mão + anotação
    ue = ease((t - min(1.6, dur * 0.55)) / 0.5)
    hand_line(d, x0, yN + fs * 0.42, x0 + f.getlength(full) * ue, yN + fs * 0.45, 1 if ue > 0 else 0, RED, 9, seed=int(b) % 13)
    note = "our math" if ours else (src.lower() if src else "")
    if note and ue > 0.6:
        fn = cv(S(64 if not vert else 70)); nx = x0 + f.getlength(full) + S(40); ny = yN - fs * 0.25
        if nx + fn.getlength(note) > W * 0.96 or vert: nx, ny = x0 + S(10), yN + fs * 0.62
        d.text((nx, ny), note, font=fn, fill=(255, 220, 90) if ph else RED, anchor="lm")


# ------------------------------------------------------------------ BIG
NEGW = ("BUT", "NO", "NEVER", "NOT", "BUT WHY", "WHY?", "$1 LOSS?")


def sc_big3(img, t, dur, main, sub, col=None):
    W, H = E.W, E.H; vert = H > W; ph = photo_mode()
    if not ph: paper(img, t)
    else: shade_left(img, 220)
    d = ImageDraw.Draw(img, "RGBA")
    neg = main.split()[0] in ("BUT", "NO", "NEVER", "NOT") or main.startswith("-")
    x0 = W * (0.07 if not vert else 0.08); fs = S(400 if not vert else 300)
    words = main.split(); f = an(fs)
    while f.getlength(main) > W * (0.84 if not vert else 0.86) and fs > S(90): fs -= 8; f = an(fs)
    yN = H * (0.46 if not vert else 0.45)
    ink = (250, 246, 236) if ph else (RED if neg else INK)
    tw = f.getlength(main)
    if not ph and not neg: marker(img, (x0 - S(16), yN - fs * 0.32, x0 + tw + S(18), yN + fs * 0.34), ease((t - 0.35) / 0.55), seed=len(main))
    d = ImageDraw.Draw(img, "RGBA")
    x = x0
    for k, w_ in enumerate(words):
        u = ease((t - 0.08 * k) / 0.3)
        if u <= 0: break
        d.text((x, yN + (1 - u) * S(60)), w_, font=f, fill=ink + (int(255 * u),), anchor="lm", stroke_width=int(S(3)) if ph else 0, stroke_fill=(0, 0, 0))
        x += f.getlength(w_ + " ")
    if neg and not ph:
        hand_line(d, x0, yN + fs * 0.44, x0 + tw, yN + fs * 0.46, ease((t - 0.3) / 0.4), INK, 7, seed=4)
    if sub:
        fsub = cv(S(78 if not vert else 74)); lines = E.wrap(sub, fsub, W * (0.78 if not vert else 0.84))
        us = ease((t - 0.45) / 0.5); ys = yN + fs * 0.62 + S(40)
        n = int(sum(len(l) for l in lines) * min(1, max(0, (t - 0.45) / 0.9))); acc = 0
        for i, ln in enumerate(lines):
            take = max(0, min(len(ln), n - acc)); acc += len(ln)
            d.text((x0 + S(70), ys + i * S(78)), ln[:take], font=fsub, fill=(255, 225, 120) if ph else (RED if not neg else INK), anchor="lm")
        if us > 0: hand_arrow(d, x0 + S(40), ys + S(10), x0 + S(10), yN + fs * 0.42, min(1, us * 1.4), (255, 225, 120) if ph else RED, 5, seed=7)


# ------------------------------------------------------------------ VS → etiquetas de preço
def _tag(w, h, title, val, top=RED, active=True):
    im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), int(S(18)), fill=(252, 251, 246))
    d.rounded_rectangle((0, 0, w - 1, h * 0.26), int(S(18)), fill=top); d.rectangle((0, h * 0.13, w - 1, h * 0.26), fill=top)
    ft = ib(S(46)); fs_ = S(46)
    while ft.getlength(title) > w * 0.86 and fs_ > S(24): fs_ -= 2; ft = ib(fs_)
    d.text((w / 2, h * 0.13), title, font=ft, fill=(255, 255, 255), anchor="mm")
    fsz = S(230); fv = an(fsz)
    while fv.getlength(val) > w * 0.84: fsz -= 6; fv = an(fsz)
    d.text((w / 2, h * 0.62), val, font=fv, fill=INK, anchor="mm")
    d.line((w * 0.08, h * 0.9, w * 0.92, h * 0.9), fill=(200, 196, 186), width=2)
    if not active: im = Image.blend(Image.new("RGBA", im.size, (0, 0, 0, 0)), im, 0.55)
    return im


def sc_vs3(img, t, dur, L, Lv, R, Rv, pick):
    W, H = E.W, E.H; vert = H > W; paper(img, t); d = ImageDraw.Draw(img, "RGBA")
    late = t > dur * 0.42
    tw, th = (W * 0.36, H * 0.62) if not vert else (W * 0.74, H * 0.30)
    pos = [(W * 0.29, H * 0.52), (W * 0.71, H * 0.52)] if not vert else [(W * 0.5, H * 0.30), (W * 0.5, H * 0.66)]
    for i, (lab, val, rot) in enumerate(((L, Lv, -3), (R, Rv, 3))):
        u = eob((t - 0.25 * i) / 0.45)
        if u <= 0: continue
        active = (pick == 0) or not late or (pick == i + 1)
        top = (BLUE if "SAM" in lab else RED)
        tag = _tag(tw, th, lab, val, top, active)
        x, y = pos[i]; y -= (1 - u) * H * 0.5
        shadowed(img, tag, x, y, rot * u)
    d = ImageDraw.Draw(img, "RGBA")
    if late and pick in (1, 2):
        lx, ly = pos[1 - (pick - 1)]
        if Rv.upper() in ("NO", "NEVER") or Lv.upper() in ("NO", "NEVER"):
            uu = ease((t - dur * 0.42) / 0.35)
            hand_line(d, lx - tw * 0.38, ly + th * 0.18, lx + tw * 0.38, ly - th * 0.02, uu, RED, 12, seed=9)
            hand_line(d, lx - tw * 0.38, ly - th * 0.02, lx + tw * 0.38, ly + th * 0.18, ease((t - dur * 0.42 - 0.2) / 0.35), RED, 12, seed=10)
        wx, wy = pos[pick - 1]
        hand_circle(d, wx, wy + th * 0.08, tw * 0.56, th * 0.34, ease((t - dur * 0.42) / 0.6), RED, 8, seed=pick)
    if not vert and t > 0.5:
        d.text((W / 2, H * 0.52), "vs", font=cv(S(110)), fill=RED, anchor="mm")


# ------------------------------------------------------------------ TL → régua com etiquetas penduradas
def sc_tl3(img, t, dur, items, _k):
    W, H = E.W, E.H; vert = H > W; paper(img, t); d = ImageDraw.Draw(img, "RGBA"); n = len(items)
    per = max(0.5, dur * 0.75 / n); shown = min(n, 1 + int(t / per))
    if not vert:
        x0, x1, y = W * 0.08, W * 0.92, H * 0.36
        d.line((x0, y, x0 + (x1 - x0) * ease(t / 0.7), y), fill=INK, width=int(S(6)))
        for k in range(41):
            xx = x0 + (x1 - x0) * k / 40
            if xx <= x0 + (x1 - x0) * ease(t / 0.7): d.line((xx, y - S(14 if k % 5 else 26), xx, y), fill=INK, width=int(S(3)))
        for i, (a, b) in enumerate(items):
            if i >= shown: break
            x = x0 + (x1 - x0) * (i + 0.5) / n; u = eob((t - i * per) / 0.4); last = i == shown - 1
            fa = an(S(120)); d.text((x, y - S(84)), a, font=fa, fill=RED if last else INK, anchor="mm")
            tag = _small_tag(b, (x1 - x0) / n * 0.82)
            ty = y + S(60) + tag.height / 2 - (1 - u) * S(120)
            d.line((x, y, x, ty - tag.height / 2 + S(16)), fill=(120, 110, 100), width=int(S(3)))
            shadowed(img, tag, x, ty, (i % 2 * 2 - 1) * 4 * (1 - 0.6 * u)); d = ImageDraw.Draw(img, "RGBA")
            if last and t - i * per > 0.5: hand_circle(d, x, ty, tag.width * 0.62, tag.height * 0.66, ease((t - i * per - 0.5) / 0.5), RED, 7, seed=i)
    else:
        x, y0, y1 = W * 0.18, H * 0.18, H * 0.78
        d.line((x, y0, x, y0 + (y1 - y0) * ease(t / 0.7)), fill=INK, width=int(S(6)))
        for i, (a, b) in enumerate(items):
            if i >= shown: break
            y = y0 + (y1 - y0) * (i + 0.5) / n; u = eob((t - i * per) / 0.4); last = i == shown - 1
            d.text((x - S(30), y), a, font=an(S(64)), fill=RED if last else INK, anchor="rm")
            tag = _small_tag(b, W * 0.56); shadowed(img, tag, x + S(60) + tag.width / 2 + (1 - u) * W * 0.4, y, 0); d = ImageDraw.Draw(img, "RGBA")


def _small_tag(txt, maxw):
    price = txt.startswith("$")
    f = an(S(150)) if price else ib(S(50))
    lines = [txt] if price else E.wrap(txt, f, maxw * 0.86)
    w = min(maxw, max(f.getlength(l) for l in lines) + S(70)); h = (S(200) if price else S(66) * len(lines) + S(60))
    im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), int(S(14)), fill=(252, 251, 246), outline=(210, 204, 192), width=2)
    d.ellipse((w / 2 - S(8), S(8), w / 2 + S(8), S(24)), fill=(150, 140, 128))
    for i, l in enumerate(lines): d.text((w / 2, h / 2 + S(8) + (i - (len(lines) - 1) / 2) * S(66)), l, font=f, fill=INK, anchor="mm")
    return im


# ------------------------------------------------------------------ CHAIN → post-its com setas à mão
PCOL = [(255, 232, 120), (255, 255, 255), (255, 200, 205), (205, 235, 255)]


def _sticky(txt, sz, col):
    im = Image.new("RGBA", (int(sz), int(sz)), col + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, sz, sz * 0.1), fill=tuple(max(0, c - 18) for c in col) + (255,))
    fs = S(78); f = cv(fs); lines = E.wrap(txt.title() if txt.isupper() else txt, f, sz * 0.84)
    while (len(lines) * fs * 0.95 > sz * 0.78 or max(f.getlength(l) for l in lines) > sz * 0.86) and fs > S(34): fs -= 4; f = cv(fs); lines = E.wrap(txt.title() if txt.isupper() else txt, f, sz * 0.84)
    for i, l in enumerate(lines): d.text((sz / 2, sz * 0.55 + (i - (len(lines) - 1) / 2) * fs * 0.95), l, font=f, fill=INK, anchor="mm")
    return im


def sc_chain3(img, t, dur, items, _n):
    W, H = E.W, E.H; vert = H > W; paper(img, t); n = len(items)
    per = max(0.55, (dur - 0.8) / n); shown = min(n, 1 + int(t / per))
    if not vert:
        sz = min(W * 0.84 / n - S(50), H * 0.5); gap = (W * 0.9 - n * sz) / max(1, n - 1); x = W * 0.05 + sz / 2
        cs = []
        for i in range(n): cs.append((x + i * (sz + gap), H * 0.52 + (S(40) if i % 2 else -S(40))))
    else:
        sz = W * 0.40; cs = [(W * (0.3 if i % 2 == 0 else 0.7), H * 0.17 + i * (H * 0.49 / max(1, n - 1))) for i in range(n)]  # 15/12: acima da legenda
    for i, s in enumerate(items):
        if i >= shown: break
        u = eob((t - i * per) / 0.4); cx, cy = cs[i]
        st = _sticky(s, sz, PCOL[i % 4]); rot = (-4, 3, -2, 5)[i % 4] * (1 if u >= 1 else u)
        shadowed(img, st.resize((max(2, int(st.width * (0.6 + 0.4 * u))), max(2, int(st.height * (0.6 + 0.4 * u))))), cx, cy - (1 - u) * S(60), rot, op=120)
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(min(shown, n) - 1):
        (ax, ay), (bx, by) = cs[i], cs[i + 1]; u = ease((t - (i + 1) * per + 0.1) / 0.35)
        if not vert: hand_arrow(d, ax + sz * 0.45, ay - sz * 0.25, bx - sz * 0.45, by - sz * 0.25, u, RED, 6, seed=i)
        else: hand_arrow(d, ax + (sz * 0.35 if ax < bx else -sz * 0.35), ay + sz * 0.42, bx + (-sz * 0.2 if ax < bx else sz * 0.2), by - sz * 0.52, u, RED, 6, seed=i)


# ------------------------------------------------------------------ BARS2 → barras de tinta no papel
def sc_bars3(img, t, dur, title, items, unit, hi):
    W, H = E.W, E.H; vert = H > W; paper(img, t); d = ImageDraw.Draw(img, "RGBA"); n = len(items)
    L, R = W * (0.12 if not vert else 0.08), W * (0.88 if not vert else 0.92); top, bot = H * 0.30, H * (0.80 if not vert else 0.72)
    vmax = max(v for _, v in items) * 1.18
    d.rectangle((W * 0.07, H * 0.12 - S(14), W * 0.07 + S(14), H * 0.12 + S(14)), fill=RED)
    d.text((W * 0.07 + S(32), H * 0.12), title, font=ib(S(42)), fill=(70, 64, 58), anchor="lm")
    hand_line(d, L, bot, R, bot, 1, INK, 5, seed=2)
    bw = (R - L) / n * 0.5; per = max(0.35, (dur * 0.6) / n)
    for i, (lab, v) in enumerate(items):
        u = ease((t - i * per) / 0.7)
        if u <= 0: continue
        x = L + (R - L) * (i + 0.5) / n; h = (bot - top) * v / vmax * u
        c = RED if i == hi else INK
        d.rectangle((x - bw / 2, bot - h, x + bw / 2, bot), fill=c + (235,))
        for yy in range(int(bot - h), int(bot), int(S(18))): d.line((x - bw / 2, yy, x + bw / 2, yy + S(6)), fill=(255, 255, 255, 25), width=2)
        sv = unit.replace("#", (f"{v * u:,.2f}" if round(v, 1) != v else f"{v * u:,.1f}") if float(v) != int(v) else f"{v * u:,.0f}")
        d.text((x, bot - h - S(60)), sv, font=an(S(110 if i == hi else 90)), fill=c, anchor="mm")
        d.text((x, bot + S(50)), lab, font=ib(S(40)), fill=INK, anchor="mm")
    if t > per * n + 0.6 and hi is not None and hi < n:
        x = L + (R - L) * (hi + 0.5) / n; v = items[hi][1]; h = (bot - top) * v / vmax
        hand_circle(d, x, bot - h - S(60), bw * 0.9, S(80), ease((t - per * n - 0.6) / 0.5), RED, 7, seed=hi)


# ------------------------------------------------------------------ DOLLAR → nota de 1 dólar cortada
def _bill(w, h):
    im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w - 1, h - 1), fill=(206, 214, 196)); d.rectangle((S(10), S(10), w - S(11), h - S(11)), outline=(70, 96, 74), width=int(S(5)))
    d.rectangle((S(22), S(22), w - S(23), h - S(23)), outline=(110, 134, 110), width=2)
    for k in range(0, int(w), int(S(14))): d.line((k, S(30), k + S(30), h - S(30)), fill=(190, 200, 180), width=1)
    d.ellipse((w / 2 - h * 0.3, h * 0.2, w / 2 + h * 0.3, h * 0.8), outline=(70, 96, 74), width=int(S(4)))
    f = an(h * 0.34); d.text((w / 2, h / 2), "$1", font=f, fill=(60, 86, 64), anchor="mm")
    for (x, y) in ((S(70), S(64)), (w - S(70), S(64)), (S(70), h - S(64)), (w - S(70), h - S(64))): d.text((x, y), "1", font=an(S(70)), fill=(60, 86, 64), anchor="mm")
    return im


def sc_dollar3(img, t, dur, title, parts):
    W, H = E.W, E.H; vert = H > W; paper(img, t); d = ImageDraw.Draw(img, "RGBA")
    d.rectangle((W * 0.07, H * 0.14 - S(14), W * 0.07 + S(14), H * 0.14 + S(14)), fill=RED)
    d.text((W * 0.07 + S(32), H * 0.14), title, font=ib(S(40)), fill=(70, 64, 58), anchor="lm")
    bw, bh = (W * 0.78, H * 0.42) if not vert else (W * 0.88, H * 0.2)
    bill = _bill(bw, bh); x0, y0 = W / 2 - bw / 2, H * 0.52 - bh / 2
    tot = sum(p[1] for p in parts); small = parts[-1][1] / tot; cut = bw * (1 - small)
    u = ease((t - 0.8) / 0.7)  # o pedaço pequeno se separa
    left = bill.crop((0, 0, int(cut), int(bh))); right = bill.crop((int(cut), 0, int(bw), int(bh)))
    tint = Image.new("RGBA", right.size, (255, 214, 0, 120) if parts[-1][2] == "gold" else (204, 30, 38, 120)); right.alpha_composite(tint)
    shadowed(img, left, x0 + cut / 2, y0 + bh / 2, 0, op=110)
    shadowed(img, right, x0 + cut + right.width / 2 + u * S(80), y0 + bh / 2 - u * S(40), -8 * u, op=110)
    d = ImageDraw.Draw(img, "RGBA")
    if t > 0.4:  # linha de corte tracejada
        for yy in range(int(y0 - S(30)), int(y0 + bh + S(30)), int(S(26))): d.line((x0 + cut, yy, x0 + cut, yy + S(14)), fill=INK, width=int(S(4)))
    if u > 0.5:
        fn = cv(S(80)); lab = f"{parts[-1][0].lower()} · {parts[-1][1]:g}¢"
        nx = min(W * 0.95, x0 + cut + right.width + S(90)); ny = y0 - S(70)
        d.text((nx, ny), lab, font=fn, fill=RED, anchor="rm" if not vert else "rm")
        hand_arrow(d, nx - S(60), ny + S(40), x0 + cut + right.width / 2 + S(80), y0 + S(10), min(1, (u - 0.5) * 2), RED, 6, seed=11)
        fl = cv(S(66)); d.text((x0 + S(10), y0 + bh + S(80)), f"{parts[0][0].lower()} · {parts[0][1]:g}¢", font=fl, fill=INK, anchor="lm")


def install():
    E.EXT.update({"count": sc_count3, "big": sc_big3, "vs": sc_vs3, "tl": sc_tl3, "chain": sc_chain3, "bars2": sc_bars3, "dollar": sc_dollar3})
    E.PAPER_SCENES = {"big", "count", "vs", "tl", "chain", "bars2", "dollar"}
    old_frame = E.frame

    def frame(spec, t, dur, T, chap_label="", bgphoto=None, extra=None):
        CUR["bg"] = bgphoto if (bgphoto and spec[0] in ("big", "count", "chain", "quote")) else None
        E.ON_PAPER = spec[0] in E.PAPER_SCENES and not CUR["bg"]
        return old_frame(spec, t, dur, T, chap_label, bgphoto, extra)
    E.frame = frame
