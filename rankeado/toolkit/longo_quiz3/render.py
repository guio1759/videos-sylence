import json, os, sys, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
from dados import P, FASES, TIMER, pts, MAXP, NQ, caro
from itens import IT
from roteiro import S
# Quiz "MAIS CARO OU MAIS BARATO?" (higher or lower em corrente): o item da direita vira o da esquerda na rodada seguinte.
W, H, FPS = 1920, 1080, 30
FD = "/home/claude/fonts/"
_fc = {}
def F(k, sz):
    sz = max(8, int(sz)); key = (k, sz)
    if key not in _fc: _fc[key] = ImageFont.truetype(FD + {"an": "Anton-Regular.ttf", "be": "BebasNeue-Regular.ttf"}[k], sz)
    return _fc[key]
def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0., min(1., x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
WHITE = (255, 255, 255); GREEN = (46, 204, 113); RED = (235, 64, 52); GOLD = (255, 214, 90); INK = (12, 14, 34)
NAVY = (20, 24, 52); GREY = (120, 124, 150)
DUR = json.load(open("durs.json")); VD = json.load(open("vdur.json")); WD = json.load(open("words.json"))
# nota de foto (regra: foto do item ou do mesmo modelo, dito na tela)
NOTE = {"torr": "ILUSTRAÇÃO", "ban": "ILUSTRAÇÃO", "pink": "ILUSTRAÇÃO", "mario": "ILUSTRAÇÃO", "ein": "ILUSTRAÇÃO",
        "gto": "FOTO: OUTRA 250 GTO", "w196": "FOTO: OUTRA W196 (SEM CARENAGEM)", "uhl": "FOTO: A 300 SLR DE CORRIDA (ABERTA)",
        "duz": "FOTO: DUESENBERG SJ 1935", "ruby": "FOTO: OUTRO PAR DO FILME", "db5": "FOTO: DB5 DE 007 (SKYFALL)",
        "gut": "FOTO: OUTRA CÓPIA", "fol": "FOTO: OUTRA CÓPIA", "cons": "FOTO: OUTRA CÓPIA", "stan": "FOTO: RÉPLICA DO STAN",
        "seur": "FOTO: A VERSÃO GRANDE (MUSEU)", "deag": "FOTO: OUTRA DOUBLE EAGLE 1933", "iph": "FOTO: IPHONE ORIGINAL",
        "apl1": "FOTO: OUTRO APPLE-1"}

def wtime(k, pred, default=None):
    for w, a, b in WD.get(str(k), []):
        if pred(w.lower()): return a, b
    return default

def mkbg():
    g = Image.new("RGB", (W + 200, H + 200)); d = ImageDraw.Draw(g)
    for y in range(H + 200):
        u = y / (H + 200); d.line([(0, y), (W + 200, y)], fill=(int(14 + 16 * u), int(16 + 8 * u), int(40 + 24 * u)))
    r = random.Random(3); f = ImageFont.truetype(FD + "Anton-Regular.ttf", 90)
    for i in range(70):
        x, y = r.randint(0, W + 200), r.randint(0, H + 200)
        d.text((x, y), "$", font=f, fill=(32, 36, 74), anchor="mm")
    return g
BG = mkbg()
def bg(t, tint=None):
    o = int((t * 24) % 100); im = BG.crop((o, o, o + W, o + H))
    if tint: im = Image.blend(im, Image.new("RGB", (W, H), tint), 0.10)
    return im

_src = {}
def src(k):
    if k not in _src: _src[k] = Image.open(f"fotos/{k}.jpg").convert("RGB")
    return _src[k]
_ph = {}
def contain(k, w, h, pad=0):
    """foto inteira + fundo desfocado da própria foto (regra FOTO SEM CORTE)."""
    key = ("ct", k, w, h, pad)
    if key in _ph: return _ph[key]
    im = src(k)
    base = ImageOps.fit(im, (w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(28))
    base = ImageEnhance.Brightness(base).enhance(0.5)
    r = min((w - 2 * pad) / im.width, (h - 2 * pad) / im.height)
    sm = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    base.paste(sm, ((w - sm.width) // 2, (h - sm.height) // 2)); _ph[key] = base; return base
def kb(im, w, h, z):
    bw, bh = im.size; cw, ch = int(bw / z), int(bh / z); ox, oy = (bw - cw) // 2, (bh - ch) // 2
    return im.crop((ox, oy, ox + cw, oy + ch)).resize((w, h), Image.BILINEAR)
_mask = {}
def rmask(w, h, r):
    if (w, h, r) not in _mask:
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); _mask[(w, h, r)] = m
    return _mask[(w, h, r)]
def shadow(img, box, r=26, blur=20, a=150):
    x0, y0, x1, y1 = [int(v) for v in box]; p = blur * 2
    sh = Image.new("L", (x1 - x0 + 2 * p, y1 - y0 + 2 * p), 0)
    ImageDraw.Draw(sh).rounded_rectangle((p, p, p + x1 - x0, p + y1 - y0), r, fill=a)
    img.paste((0, 0, 0), (x0 - p, y0 - p + 12), sh.filter(ImageFilter.GaussianBlur(blur)))
def ctext(d, xy, s, f, fill=WHITE, sw=0, sf=(0, 0, 0), anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=sf)
def fit(d, s, kind, sz, maxw):
    while d.textlength(s, font=F(kind, sz)) > maxw and sz > 18: sz -= 2
    return F(kind, sz)
def tri(d, cx, cy, s, up, fill):
    if up: d.polygon([(cx, cy - s), (cx + s, cy + s * 0.7), (cx - s, cy + s * 0.7)], fill=fill)
    else: d.polygon([(cx, cy + s), (cx + s, cy - s * 0.7), (cx - s, cy - s * 0.7)], fill=fill)

def fmt_partial(i, u):
    """preço contando: mesma unidade do preço final"""
    v = P[i][5] * u; fin = P[i][6]
    if fin.endswith(" MIL"): return f"US$ {int(round(v * 1000))} MIL"
    dec = len(fin.split(",")[1].split()[0]) if "," in fin else 0
    s = f"{v:.{dec}f}".replace(".", ",")
    return f"US$ {s} " + ("MILHÃO" if v < 2 else "MILHÕES")

def topbar(img, fase, qi, t, pulse=0.0):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 104), fill=(8, 10, 28))
    nome, sub, col = FASES[fase]
    lab = f"{nome} · {sub}"; f = F("an", 40); tw = d.textlength(lab, font=f)
    d.rounded_rectangle((28, 22, 28 + tw + 44, 84), 30, fill=col)
    ctext(d, (28 + 22 + tw / 2, 53), lab, f, fill=(10, 10, 20))
    if qi:
        s = f"RODADA {qi}/{NQ}" if P[qi][0] != 4 else f"BÔNUS {qi - (NQ - 3)}/3 · VALE 2"
        ctext(d, (W / 2 + 60, 52), s, F("an", 50), fill=WHITE)
    x = W - 560
    for j, nm in enumerate(("JOGADOR 1", "JOGADOR 2")):
        bx = x + j * 290; c = (40, 46, 96) if j == 0 else (90, 34, 70); sc = 1 + 0.12 * pulse
        d.rounded_rectangle((bx, 18, bx + 250, 88), 16, fill=c, outline=GOLD if pulse > 0.05 else (120, 130, 200), width=3)
        ctext(d, (bx + 125, 53), nm, F("an", int(36 * sc)), fill=WHITE)
    ctext(d, (x + 270, 53), "X", F("an", 40), fill=GOLD)
    w0 = W / NQ; done = (qi - 1) if qi else sum(1 for p in P[1:] if p[0] < fase)
    for k in range(NQ):
        cc = FASES[P[k + 1][0]][2]
        fc = cc if k < done else (40, 44, 80)
        if qi and k == qi - 1: fc = tuple(int(v * (0.6 + 0.4 * abs(math.sin(t * 4)))) for v in cc)
        d.rectangle((k * w0 + 2, 104, (k + 1) * w0 - 2, 114), fill=fc)

# ---------- cartões ----------
CW, PHH = 800, 480           # largura do cartão e altura da foto
CY = 150                     # topo do cartão
XL, XR = 90, W - 90 - CW     # x dos cartões esquerdo / direito
def card(img, i, x, y, price_state, t, accent=GOLD, scale=1.0, price_text=None, dim=0.0):
    """price_state: 'known' (preço à mostra), 'hidden' (???), 'count' (price_text)"""
    w = int(CW * scale); ph = int(PHH * scale); h = ph + int(290 * scale)
    shadow(img, (x, y, x + w, y + h)); d = ImageDraw.Draw(img)
    d.rounded_rectangle((x - 7, y - 7, x + w + 7, y + h + 7), 34, fill=accent)
    d.rounded_rectangle((x, y, x + w, y + h), 28, fill=NAVY)
    k = P[i][1]
    im = contain(k, w - 24, ph - 12, pad=6)
    if dim > 0: im = Image.blend(im, Image.new("RGB", im.size, (10, 12, 30)), dim)
    img.paste(im, (x + 12, y + 12), rmask(w - 24, ph - 12, 22)); d = ImageDraw.Draw(img)
    if k in NOTE:
        nt = NOTE[k]; fn = F("be", int(28 * scale)); tw = d.textlength(nt, font=fn)
        d.rounded_rectangle((x + 24, y + ph - 50 * scale, x + 24 + tw + 24, y + ph - 14 * scale), 10, fill=(8, 10, 28))
        ctext(d, (x + 36, y + ph - 32 * scale), nt, fn, fill=(200, 205, 235), anchor="lm")
    nm = P[i][2]
    ctext(d, (x + w / 2, y + ph + 52 * scale), nm, fit(d, nm, "an", 60 * scale, w - 50), fill=WHITE)
    ctext(d, (x + w / 2, y + ph + 108 * scale), P[i][8].upper(), F("be", 40 * scale), fill=(160, 168, 215))
    py = y + ph + 135 * scale; ph2 = 120 * scale
    if price_state == "hidden":
        d.rounded_rectangle((x + 40, py, x + w - 40, py + ph2), 22, fill=(46, 30, 90))
        s = 1 + 0.06 * math.sin(t * 6)
        ctext(d, (x + w / 2, py + ph2 / 2), "US$ ???", F("an", int(84 * scale * s)), fill=(200, 170, 255))
    else:
        txt = P[i][6] if price_state == "known" else price_text
        d.rounded_rectangle((x + 40, py, x + w - 40, py + ph2), 22, fill=(36, 30, 10))
        ctext(d, (x + w / 2, py + ph2 / 2), txt, fit(d, txt, "an", 88 * scale, w - 120), fill=GOLD)

def buttons(img, t, state=None, i=None):
    """botões MAIS CARO / MAIS BARATO embaixo do cartão da direita. state: None (pulsando), 'rev' (certo aceso)."""
    d = ImageDraw.Draw(img); bw, bh = 380, 96; y = 965
    for j, (lab, up, col) in enumerate((("MAIS CARO", True, GREEN), ("MAIS BARATO", False, RED))):
        x = XR + (0 if j == 0 else CW - bw)
        s = 1.0; c = col; tc = INK
        if state is None: s = 1 + 0.04 * math.sin(t * 7 + j * math.pi)
        else:
            ok = (up == caro(i))
            if not ok: c = (60, 62, 88); tc = (120, 124, 150)
            else: s = 1 + 0.10 * back(t / 0.35)
        cx, cy = x + bw / 2, y + bh / 2; ww, hh = bw * s, bh * s
        d.rounded_rectangle((cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2), 26, fill=c, outline=WHITE if (state and up == caro(i)) else None, width=5)
        tri(d, cx - ww / 2 + 50, cy, 22 * s, up, tc)
        ctext(d, (cx + 25, cy + 2), lab, F("an", int(50 * s)), fill=tc)

def timer(img, t, T):
    d = ImageDraw.Draw(img)
    rem = max(0.0, T - t); n = int(math.ceil(rem)) if rem > 0 else 0
    x0, x1, cy = XL, XL + CW, 1013; u = rem / T; col = RED if rem < 2 else GOLD
    d.rounded_rectangle((x0 + 70, cy - 16, x1, cy + 16), 16, fill=(30, 34, 70))
    d.rounded_rectangle((x0 + 70, cy - 16, x0 + 70 + (x1 - x0 - 70) * u, cy + 16), 16, fill=col)
    fr = t - math.floor(t); s = 1 + 0.25 * (1 - ease(fr / 0.25)); r = 50
    cx = x0 + 40
    d.ellipse((cx - r * s, cy - r * s, cx + r * s, cy + r * s), fill=INK, outline=col, width=8)
    ctext(d, (cx, cy + 2), str(n) if n > 0 else "!", F("an", int(64 * s)), fill=col)

def vs_badge(img, t, txt="VS"):
    d = ImageDraw.Draw(img); cx, cy = W / 2, CY + PHH / 2; s = 1 + 0.05 * math.sin(t * 5)
    r = 70 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK, outline=GOLD, width=6)
    ctext(d, (cx, cy + 2), txt, F("an", int(64 * s)), fill=GOLD)

def qscene(k, i):
    fase = P[i][0]; col = FASES[fase][2]; T0 = VD[k] + 0.3
    prev_is_q = S[k - 1][0] == "r" and S[k - 1][1] == i - 1   # veio direto da revelação anterior: o cartão desliza
    def fn(t, D):
        img = bg(t, col); topbar(img, fase, i, t)
        e = ease(t / 0.5)
        xl = int(XR + (XL - XR) * e) if prev_is_q else XL
        card(img, i - 1, xl, CY, "known", t)
        xr = int(XR + (1 - ease((t - 0.15) / 0.5)) * 1100)
        card(img, i, xr, CY, "hidden", t, accent=(170, 120, 255))
        if t > 0.5: vs_badge(img, t)
        d = ImageDraw.Draw(img)
        if t >= T0:
            timer(img, t - T0, TIMER)
            buttons(img, t)
        else:
            ctext(d, (XL + CW / 2, 1013), "ANOTA SEU PALPITE...", F("an", 46), fill=(170, 180, 230))
            a = ease((t - 0.6) / 0.4)
            if a > 0:
                q = "MAIS CARO OU MAIS BARATO?"
                ctext(d, (XR + CW / 2, 1013 + (1 - a) * 40), q, fit(d, q, "an", 58, CW), fill=WHITE, sw=5)
        return img
    return fn

def rscene(k, i):
    fase = P[i][0]; col = FASES[fase][2]
    up = caro(i)
    tp = wtime(k, lambda w: "dólar" in w, (2.6, 2.9))   # fim do preço falado
    t_cnt0, t_cnt1 = 0.35, max(1.0, min(tp[1], 2.4))
    t_cur = tp[1] + 0.25
    a_, b_ = sorted((P[i][5], P[i - 1][5])); ratio = b_ / a_
    lado = 'CARO' if up else 'BARATO'
    if ratio >= 1000: rt = f"{ratio / 1000:.0f} MIL VEZES MAIS {lado}"
    elif ratio >= 10: rt = f"{ratio:.0f} VEZES MAIS {lado}"
    elif ratio >= 1.5: rt = f"{ratio:.1f} VEZES MAIS {lado}".replace(".", ",")
    else:
        dif = (b_ - a_)
        rt = f"DIFERENÇA: US$ {int(round(dif * 1000))} MIL" if dif < 1 else f"DIFERENÇA: US$ {dif:.1f} MILHÕES".replace(".", ",")
    def fn(t, D):
        img = bg(t, GREEN if up else RED); topbar(img, fase, i, t, pulse=max(0, 1 - abs(t - 0.4) / 0.4))
        card(img, i - 1, XL, CY, "known", t, dim=0.15)
        u = ease((t - t_cnt0) / (t_cnt1 - t_cnt0)) if t < t_cnt1 else 1.0
        pt = P[i][6] if t >= t_cnt1 else fmt_partial(i, u)
        card(img, i, XR, CY, "count", t, accent=GREEN if up else RED, price_text=pt)
        d = ImageDraw.Draw(img)
        # carimbo MAIS CARO! / MAIS BARATO!
        a = back(t / 0.3)
        st = "MAIS CARO!" if up else "MAIS BARATO!"
        stamp = Image.new("RGBA", (760, 190), (0, 0, 0, 0)); ds = ImageDraw.Draw(stamp)
        c = GREEN if up else RED
        ds.rounded_rectangle((8, 8, 752, 182), 28, outline=c + (255,), width=12, fill=(10, 12, 30, 210))
        ds.text((380, 98), st, font=F("an", 120), fill=c + (255,), anchor="mm")
        s = 0.6 + 0.4 * a if t < 0.3 else 1.0
        stamp = stamp.rotate(-8, expand=True, resample=Image.BICUBIC)
        stamp = stamp.resize((max(2, int(stamp.width * s * 0.8)), max(2, int(stamp.height * s * 0.8))), Image.BILINEAR)
        img.paste(stamp, (int(XR + CW / 2 - stamp.width / 2), int(CY + 150 - stamp.height / 2)), stamp)
        d = ImageDraw.Draw(img)
        if t > t_cnt1:
            a2 = back((t - t_cnt1) / 0.35)
            f2 = F("an", int(48 * a2)); tw = d.textlength(rt, font=f2)
            cx, cy = XR + CW / 2, CY + 320
            d.rounded_rectangle((cx - tw / 2 - 26, cy - 44, cx + tw / 2 + 26, cy + 44), 22, fill=WHITE)
            ctext(d, (cx, cy), rt, f2, fill=INK)
        else:
            vs_badge(img, t)
        buttons(img, t, "rev", i)
        u3 = ease((t - t_cur) / 0.4)
        if u3 > 0 and P[i][9]:
            txt = P[i][9]; fc = fit(d, txt, "an", 50, CW - 60)
            bx = XL + (1 - u3) * -300
            d.rounded_rectangle((bx, 960, bx + CW, 1066), 24, fill=WHITE)
            d.rounded_rectangle((bx, 960, bx + 16, 1066), 8, fill=col)
            ctext(d, (bx + 36, 984), "VOCÊ SABIA?", F("an", 30), fill=(120, 90, 200), anchor="lm")
            ctext(d, (bx + CW / 2 + 8, 1030), txt, fc, fill=INK)
        else:
            mp = "+2 PONTOS SE ACERTOU" if fase == 4 else "+1 PONTO SE ACERTOU"
            ctext(d, (XL + CW / 2, 1013), mp, F("an", 54), fill=GOLD, sw=5)
        return img
    return fn

INTRO = [("torr", "UMA TORRADA", 0.0), ("iph", "UM iPHONE", 1.04), ("apex", "UM DINOSSAURO", 2.36), ("ban", "E UMA BANANA NA PAREDE", 3.38),
         ("salv", "", 5.96), ("gto", "", 6.5), ("ruby", "", 7.0), ("pink", "", 7.5), ("stan", "", 8.0), ("uhl", "", 8.5)]
def scene(k):
    tp, pidx, fala, _ = S[k]; D = DUR[k]
    if tp == "q": return qscene(k, pidx)
    if tp == "r": return rscene(k, pidx)
    if tp == "start":
        tprice = wtime(k, lambda w: w.startswith("450"), (5.5, 6.1))[0]
        def fn(t, D):
            img = bg(t, (80, 170, 255)); topbar(img, 0, None, t); d = ImageDraw.Draw(img)
            ctext(d, (W / 2, 175), "A GENTE COMEÇA PELO TOPO", F("an", 76), fill=WHITE, sw=6)
            e = ease(t / 0.5); sc = 1.05
            x = int(W / 2 - CW * sc / 2); y = int(240 + (1 - e) * 400)
            if t < tprice: card(img, 0, x, y, "hidden", t, scale=sc)
            else:
                u = ease((t - tprice) / 1.0)
                card(img, 0, x, y, "count", t, scale=sc, price_text=P[0][6] if u >= 1 else fmt_partial(0, u))
            return img
        return fn
    if tp == "fase":
        nome, sub, col = FASES[pidx]
        played = [p[1] for p in P if p[0] < pidx][-10:]
        nxt = sum(1 for p in P[1:] if p[0] == pidx)
        def fn(t, D):
            img = bg(t, col); topbar(img, pidx, None, t); d = ImageDraw.Draw(img)
            u = back(t / 0.45); ctext(d, (W / 2, 360), nome, F("an", int(200 * u)), fill=col, sw=10)
            u2 = ease((t - 0.35) / 0.4)
            if u2 > 0: ctext(d, (W / 2 + (1 - u2) * 400, 550), sub, F("an", 110), fill=WHITE, sw=8)
            u3 = ease((t - 1.2) / 0.4)
            if u3 > 0:
                s = {1: f"{nxt} RODADAS · 1 PONTO CADA", 2: "A DIFERENÇA DE PREÇO DIMINUI", 3: "TEM PREÇO SEPARADO POR MENOS DE US$ 1 MILHÃO", 4: "3 RODADAS · CADA ACERTO VALE 2"}[pidx]
                ctext(d, (W / 2, 710), s, F("an", 64), fill=GOLD, sw=6)
            for j, kk in enumerate(played):
                a = ease((t - 0.8 - 0.07 * j) / 0.3)
                if a <= 0: continue
                fw, fh = 160, 110; x = W / 2 - len(played) * 87 + j * 174; y = 860 + (1 - a) * 40
                d.rounded_rectangle((x - 4, y - 4, x + fw + 4, y + fh + 4), 12, fill=(200, 205, 235))
                img.paste(contain(kk, fw, fh), (int(x), int(y)), rmask(fw, fh, 10)); d = ImageDraw.Draw(img)
            return img
        return fn
    if tp == "meio":
        fase = P[pidx][0]; col = FASES[fase][2]
        def fn(t, D):
            img = bg(t, col); topbar(img, fase, pidx - 1, t); d = ImageDraw.Draw(img)
            s = 1 + 0.06 * math.sin(t * 6)
            ctext(d, (W / 2, 330), "ATENÇÃO", F("an", int(150 * s)), fill=RED, sw=10)
            txt = {1: "METADE DA FASE 1", 2: "METADE DA FASE 2", 3: "FALTAM 3 · AGORA VEM A BANANA"}[fase]
            u = ease((t - 0.3) / 0.4)
            ctext(d, (W / 2 + (1 - u) * 500, 530), txt, fit(d, txt, "an", 100, W - 200), fill=WHITE, sw=8)
            u2 = ease((t - 1.0) / 0.4)
            if u2 > 0: ctext(d, (W / 2, 700), "CONFERE O PLACAR: QUEM TÁ GANHANDO?", F("an", 62), fill=GOLD, sw=6)
            if fase == 3 and t > 1.4:
                a = back((t - 1.4) / 0.4); w_, h_ = int(360 * a), int(270 * a)
                if w_ > 10: img.paste(contain("ban", w_, h_), (int(W / 2 - w_ / 2), 770), rmask(w_, h_, 18))
            return img
        return fn
    if tp == "intro":
        def fn(t, D):
            idx = max(j for j, s in enumerate(INTRO) if s[2] <= t); kk, lab, t0 = INTRO[idx]; tt = t - t0
            im = contain(kk, int(W * 1.1), int(H * 1.1), pad=80)
            img = kb(im, W, H, 1 + 0.06 * tt)
            img = Image.blend(img, Image.new("RGB", (W, H), (8, 10, 28)), 0.35 if lab else 0.55)
            if tt < 0.1 and t > 0.5: img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.25 * (1 - tt / 0.1))
            d = ImageDraw.Draw(img)
            if lab and t < 5.9:
                u = 0.7 + 0.3 * back(tt / 0.25); ctext(d, (W / 2, 860), lab, F("an", int(120 * u)), fill=WHITE, sw=10)
                s2 = 1 + 0.05 * math.sin(t * 8)
                d.rounded_rectangle((W / 2 - 230 * s2, 930, W / 2 + 230 * s2, 1030), 26, fill=(46, 30, 90), outline=GOLD, width=5)
                ctext(d, (W / 2, 980), "US$ ???", F("an", int(78 * s2)), fill=(220, 200, 255))
            if t >= 5.9:
                u = 1.0 + 0.15 * (1 - ease((t - 5.9) / 0.35))
                ctext(d, (W / 2, 300), "MAIS CARO", F("an", int(220 * u)), fill=GREEN, sw=12)
                ctext(d, (W / 2, 470), "OU", F("an", 110), fill=WHITE, sw=8)
                ctext(d, (W / 2, 640), "MAIS BARATO?", F("an", int(220 * u)), fill=RED, sw=12)
            if t > 10.7:
                u2 = back((t - 10.7) / 0.4)
                d.rounded_rectangle((W / 2 - 330, 790, W / 2 + 330, 880), 26, fill=GOLD)
                ctext(d, (W / 2, 835), "29 RODADAS", F("an", int(66 * u2)), fill=INK)
            if t > 12.8:
                u3 = back((t - 12.8) / 0.4)
                d.rounded_rectangle((W / 2 - 560, 905, W / 2 + 560, 1015), 30, fill=RED)
                ctext(d, (W / 2, 960), "NO FINAL, SÓ GÊNIO ACERTA", F("an", int(70 * u3)), fill=WHITE)
            ctext(d, (W / 2, 70), "QUIZ · JOGUE COM UM AMIGO", F("an", 50), fill=WHITE, sw=5)
            return img
        return fn
    if tp == "regras":
        def fn(t, D):
            img = bg(t); d = ImageDraw.Draw(img)
            u = back(t / 0.4)
            for j, (nm, c) in enumerate((("JOGADOR 1", (40, 46, 130)), ("JOGADOR 2", (130, 34, 90)))):
                cx = W / 2 + (-420 if j == 0 else 420) * u
                d.rounded_rectangle((cx - 300, 120, cx + 300, 360), 36, fill=c, outline=WHITE, width=6)
                ctext(d, (cx, 190), nm, F("an", 80), fill=WHITE); ctext(d, (cx, 295), "PONTOS: ___", F("an", 60), fill=GOLD)
            ctext(d, (W / 2, 240), "VS", F("an", int(120 * (1 + 0.08 * math.sin(t * 8)))), fill=GOLD, sw=8)
            a = ease((t - 1.7) / 0.4)
            if a > 0:
                y = 420 + (1 - a) * 80; sc = 0.55
                card(img, 0, int(W / 2 - CW * sc - 60), int(y), "known", t, scale=sc)
                card(img, 1, int(W / 2 + 60), int(y), "hidden", t, scale=sc, accent=(170, 120, 255)); d = ImageDraw.Draw(img)
            if t > 3.3:
                a2 = back((t - 3.3) / 0.35); bw, bh = 330 * a2, 80 * a2
                for j, (lab, up, c) in enumerate((("MAIS CARO", True, GREEN), ("MAIS BARATO", False, RED))):
                    cx = W / 2 + (-260 if j == 0 else 260); cy = 1000
                    d.rounded_rectangle((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), 22, fill=c)
                    tri(d, cx - bw / 2 + 40, cy, 18 * a2, up, INK); ctext(d, (cx + 20, cy), lab, F("an", max(10, int(44 * a2))), fill=INK)
            if t > 5.8:
                a3 = back((t - 5.8) / 0.35)
                d.rounded_rectangle((W - 420, 380 + 90, W - 60, 470 + 90), 20, fill=GREEN)
                ctext(d, (W - 240, 515), "ACERTOU = +1", F("an", max(10, int(50 * a3))), fill=INK)
            if t > 7.1:
                a4 = back((t - 7.1) / 0.35)
                d.rounded_rectangle((W - 420, 590, W - 60, 680), 20, fill=(170, 90, 255))
                ctext(d, (W - 240, 635), "BÔNUS = +2", F("an", max(10, int(54 * a4))), fill=WHITE)
            if t > 9.1:
                a5 = back((t - 9.1) / 0.35)
                d.rounded_rectangle((60, 470, 480, 560), 20, fill=GOLD)
                ctext(d, (270, 515), "PREÇOS REAIS", F("an", max(10, int(54 * a5))), fill=INK)
                d.rounded_rectangle((60, 590, 480, 680), 20, fill=GOLD)
                ctext(d, (270, 635), "EM DÓLAR (US$)", F("an", max(10, int(54 * a5))), fill=INK)
            return img
        return fn
    if tp == "fim":
        cred = json.load(open("musica.json"))["credito"]
        def fn(t, D):
            img = bg(t, (170, 90, 255)); d = ImageDraw.Draw(img)
            u = back(t / 0.45); ctext(d, (W / 2, 190), "FIM DE JOGO!", F("an", int(170 * u)), fill=GOLD, sw=10)
            if t > 1.6: ctext(d, (W / 2, 370), f"MÁXIMO: {MAXP} PONTOS", F("an", 90), fill=WHITE, sw=6)
            if t > 4.0:
                u3 = back((t - 4.0) / 0.4)
                d.rounded_rectangle((W / 2 - 700, 470, W / 2 + 700, 750), 40, fill=WHITE)
                ctext(d, (W / 2, 550), "COMENTA SEU PLACAR", F("an", int(90 * u3)), fill=INK)
                ctext(d, (W / 2, 670), "EU 25 × 18 MEU AMIGO", F("an", int(80 * u3)), fill=RED)
            if t > 8.5: ctext(d, (W / 2, 840), "QUAL PREÇO MAIS TE CHOCOU? · TODO SÁBADO TEM QUIZ NOVO", F("an", 52), fill=GOLD, sw=5)
            if t > D - 6.5:
                ctext(d, (W / 2, 960), "Fotos: Wikimedia Commons (autores e licenças na descrição) · Ilustrações: Rankeado BR", F("be", 38), fill=(220, 220, 235))
                ctext(d, (W / 2, 1010), cred, F("be", 38), fill=(220, 220, 235))
            return img
        return fn

def render(k):
    D = DUR[k]; n = int(round(D * FPS)); out = f"sc/sc_{k:02d}.mp4"; tmp = out + ".tmp.mp4"
    fn = scene(k)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(n):
        random.seed(k * 1000 + i); p.stdin.write(fn(i / FPS, D).convert("RGB").tobytes())
    p.stdin.close()
    if p.wait() == 0: os.rename(tmp, out)
    return k

if __name__ == "__main__":
    os.makedirs("sc", exist_ok=True); mode = sys.argv[1]
    if mode == "still":
        for a in sys.argv[2:]:
            k, t = a.split("@"); k = int(k); t = float(t)
            scene(k)(t, DUR[k]).convert("RGB").save(f"st_{k}_{t}.png")
    else:
        ks = [int(x) for x in sys.argv[2:]] or range(len(S))
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(int(os.environ.get("NP", "2"))) as ex:
            for k in ex.map(render, ks): print("ok", k, flush=True)
