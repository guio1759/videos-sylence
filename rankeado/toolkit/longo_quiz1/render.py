import json, os, sys, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
from dados import Q, FASES
from itens import IT
from roteiro import S
W, H, FPS = 1920, 1080, 30
FD = "/home/claude/fonts/"
_fc = {}
def F(k, sz):
    sz = max(8, int(sz)); key = (k, sz)
    if key not in _fc: _fc[key] = ImageFont.truetype(FD + {"an": "Anton-Regular.ttf", "be": "BebasNeue-Regular.ttf", "lg": "LuckiestGuy-Regular.ttf"}[k], sz)
    return _fc[key]
def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0., min(1., x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
WHITE = (255, 255, 255); GREEN = (46, 204, 113); RED = (235, 64, 52); GOLD = (255, 214, 90)
DUR = json.load(open("durs.json"))
NQ = 30

# ---------- fundo ----------
def mkbg():
    g = Image.new("RGB", (W + 200, H + 200))
    d = ImageDraw.Draw(g)
    for y in range(H + 200):
        u = y / (H + 200); d.line([(0, y), (W + 200, y)], fill=(int(14 + 20 * u), int(16 + 4 * u), int(44 + 26 * u)))
    for x in range(-H, W + 400, 100):
        d.line([(x, 0), (x + H + 200, H + 200)], fill=(30, 34, 78), width=3)
    return g
BG = mkbg()
def bg(t, tint=None):
    o = int((t * 40) % 100); im = BG.crop((o, o, o + W, o + H))
    if tint:
        ov = Image.new("RGB", (W, H), tint); im = Image.blend(im, ov, 0.10)
    return im

# ---------- fotos ----------
_ph = {}
def photo(k, w, h, gray=False):
    key = (k, w, h, gray)
    if key in _ph: return _ph[key]
    im = Image.open(f"fotos/{k}.jpg").convert("RGB")
    im = ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, 0.45))
    if gray: im = ImageEnhance.Brightness(ImageOps.grayscale(im).convert("RGB")).enhance(0.45)
    _ph[key] = im; return im
_mask = {}
def rmask(w, h, r):
    if (w, h, r) not in _mask:
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); _mask[(w, h, r)] = m
    return _mask[(w, h, r)]
def shadow(img, box, r=26, blur=22, a=160):
    x0, y0, x1, y1 = [int(v) for v in box]; p = blur * 2
    sh = Image.new("L", (x1 - x0 + 2 * p, y1 - y0 + 2 * p), 0)
    ImageDraw.Draw(sh).rounded_rectangle((p, p, p + x1 - x0, p + y1 - y0), r, fill=a)
    img.paste((0, 0, 0), (x0 - p, y0 - p + 14), sh.filter(ImageFilter.GaussianBlur(blur)))
def ctext(d, xy, s, f, fill=WHITE, sw=0, sf=(0, 0, 0), anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=sf)
def fit(d, s, kind, sz, maxw):
    while d.textlength(s, font=F(kind, sz)) > maxw and sz > 20: sz -= 2
    return F(kind, sz)

# ---------- barra de cima (placar sempre na tela) ----------
def topbar(img, fase, qi, t, pulse=0.0):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 104), fill=(8, 10, 28))
    nome, sub, col = FASES[fase]
    lab = f"{nome} · {sub}"; f = F("an", 40); tw = d.textlength(lab, font=f)
    d.rounded_rectangle((28, 22, 28 + tw + 44, 84), 30, fill=col)
    ctext(d, (28 + 22 + tw / 2, 53), lab, f, fill=(10, 10, 20))
    if qi is not None:
        n = qi + 1
        s = f"PERGUNTA {n}/{NQ}" if n <= NQ else f"BÔNUS {n-NQ}/3"
        ctext(d, (W / 2, 52), s, F("an", 50), fill=WHITE)
    # placar
    x = W - 560
    for j, nm in enumerate(("JOGADOR 1", "JOGADOR 2")):
        bx = x + j * 290
        c = (40, 46, 96) if j == 0 else (90, 34, 70)
        sc = 1 + 0.12 * pulse
        d.rounded_rectangle((bx, 18, bx + 250, 88), 16, fill=c, outline=GOLD if pulse > 0.05 else (120, 130, 200), width=3)
        ctext(d, (bx + 125, 53), nm, F("an", int(36 * sc)), fill=WHITE)
    ctext(d, (x + 270, 53), "×", F("an", 44), fill=GOLD)
    # progresso
    tot = NQ + 3; done = (qi if qi is not None else 0)
    if fase == 0: done = 0
    w0 = W / tot
    for k in range(tot):
        cc = FASES[Q[k][0]][2]
        fillc = cc if k < done else (cc if k == done and qi is not None else (40, 44, 80))
        if k == done and qi is not None: fillc = tuple(int(v * (0.6 + 0.4 * abs(math.sin(t * 4)))) for v in cc)
        d.rectangle((k * w0 + 2, 104, (k + 1) * w0 - 2, 114), fill=fillc)

def qtext(img, s, col, t, y=178):
    d = ImageDraw.Draw(img); u = ease(t / 0.35)
    f = fit(d, s, "an", 82, W - 160)
    # palavra em CAIXA ALTA destacada
    words = s.split(" "); tw = sum(d.textlength(w_ + " ", font=f) for w_ in words) - d.textlength(" ", font=f)
    x = W / 2 - tw / 2 + (1 - u) * 80; a = int(255 * u)
    for w_ in words:
        cc = col if (len(w_) > 2 and w_.strip("?!,.'").isupper()) else WHITE
        d.text((x, y), w_, font=f, fill=cc, anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
        x += d.textlength(w_ + " ", font=f)

def layout(n):
    if n == 3: cw, ch, gap = 500, 430, 70
    else: cw, ch, gap = 400, 380, 50
    tot = n * cw + (n - 1) * gap; x0 = (W - tot) / 2
    return [(x0 + i * (cw + gap), 270, cw, ch) for i in range(n)]

def card(img, k, box, t, letter, state=0, val=None, valu=0.0, scale=1.0, kb=0.0):
    x, y, cw, ch = box
    if scale != 1.0:
        cx, cy = x + cw / 2, y + ch / 2 + 40; cw2, ch2 = cw * scale, ch * scale; x, y, cw, ch = cx - cw2 / 2, cy - ch2 / 2 - 40, cw2, ch2
    x, y, cw, ch = int(x), int(y), int(cw), int(ch)
    labh = 86
    shadow(img, (x, y, x + cw, y + ch + labh))
    d = ImageDraw.Draw(img)
    border = {0: (255, 255, 255), 1: GREEN, 2: (90, 90, 100)}[state]
    d.rounded_rectangle((x - 6, y - 6, x + cw + 6, y + ch + labh + 6), 30, fill=border)
    z = 1.0 + 0.06 * kb
    big = photo(k, int(cw * 1.08), int(ch * 1.08), gray=(state == 2))
    bw, bh = big.size; cwz, chz = int(bw / z), int(bh / z)
    ox = (bw - cwz) // 2; oy = (bh - chz) // 2
    ph = big.crop((ox, oy, ox + cwz, oy + chz)).resize((cw, ch), Image.BILINEAR)
    img.paste(ph, (x, y), rmask(cw, ch, 24))
    d.rounded_rectangle((x, y + ch - 10, x + cw, y + ch + labh), 0, fill=(20, 22, 48) if state != 1 else (20, 110, 60))
    d.rounded_rectangle((x, y + ch + labh - 30, x + cw, y + ch + labh), 24, fill=(20, 22, 48) if state != 1 else (20, 110, 60))
    lab = IT[k][0]
    ctext(d, (x + cw / 2, y + ch + labh / 2 - 4), lab.upper(), fit(d, lab.upper(), "an", 50, cw - 30), fill=WHITE if state != 2 else (150, 150, 160))
    # letra
    d.ellipse((x - 22, y - 22, x + 58, y + 58), fill=(255, 214, 90), outline=(0, 0, 0), width=4)
    ctext(d, (x + 18, y + 17), letter, F("an", 46), fill=(10, 10, 20))
    if state == 2:
        u = ease(valu * 3)
        L = 50 * u; cx, cy = x + cw / 2, y + ch / 2
        d.line((cx - L, cy - L, cx + L, cy + L), fill=RED, width=18); d.line((cx - L, cy + L, cx + L, cy - L), fill=RED, width=18)
    if val and valu > 0:
        u = back(valu); vy = y + ch + labh + 52
        f = fit(d, val, "an", 46, cw)
        tw = d.textlength(val, font=f)
        d.rounded_rectangle((x + cw / 2 - tw / 2 - 22, vy - 34 * u, x + cw / 2 + tw / 2 + 22, vy + 34 * u), 20, fill=GOLD if state == 1 else (52, 56, 100))
        if u > 0.5: ctext(d, (x + cw / 2, vy), val, f, fill=(10, 10, 20) if state == 1 else WHITE)

def timer(img, t, T=5.0):
    d = ImageDraw.Draw(img)
    rem = max(0.0, T - t); n = int(math.ceil(rem)) if rem > 0 else 0
    cx, cy, r = W / 2, 935, 70
    u = rem / T
    col = RED if rem < 2 else GOLD
    bw = 700
    d.rounded_rectangle((cx - bw / 2 - 160, cy - 18, cx + bw / 2 + 160, cy + 18), 18, fill=(30, 34, 70))
    d.rounded_rectangle((cx - bw / 2 - 160, cy - 18, cx - bw / 2 - 160 + (bw + 320) * u, cy + 18), 18, fill=col)
    fr = t - math.floor(t); s = 1 + 0.25 * (1 - ease(fr / 0.25))
    d.ellipse((cx - r * s, cy - r * s, cx + r * s, cy + r * s), fill=(12, 14, 34), outline=col, width=10)
    ctext(d, (cx, cy + 3), str(n) if n > 0 else "!", F("an", int(84 * s)), fill=col)

# ---------- cenas ----------
LET = "ABCD"
def scene(k):
    tp, p, fala, _ = S[k]; D = DUR[k]; vd = json.load(open("vdur.json"))[k]
    if tp == "perg":
        q = Q[p]; fase = q[0]; col = FASES[fase][2]; boxes = layout(len(q[2])); T0 = vd + 0.35
        def fn(t, D):
            img = bg(t, col)
            topbar(img, fase, p, t)
            qtext(img, q[1], col, t)
            for i, (kk, vv) in enumerate(q[2]):
                a = (t - 0.25 - 0.22 * i) / 0.35
                if a <= 0: continue
                card(img, kk, boxes[i], t, LET[i], scale=0.6 + 0.4 * back(a), kb=t / D)
            if t >= T0: timer(img, t - T0)
            else:
                d = ImageDraw.Draw(img); ctext(d, (W / 2, 935), "PREPARA A RESPOSTA...", F("an", 46), fill=(170, 180, 230))
            return img
        return fn
    if tp == "rev":
        q = Q[p]; fase = q[0]; col = FASES[fase][2]; boxes = layout(len(q[2])); ok = q[3]
        ZT = min(2.6, D * 0.42)
        def fn(t, D):
            img = bg(t, col)
            topbar(img, fase, p, t, pulse=max(0, 1 - abs(t - 0.5) / 0.5))
            if t < ZT:
                qtext(img, q[1], col, 1)
                for i, (kk, vv) in enumerate(q[2]):
                    st = 1 if i == ok else 2
                    sc = 1 + 0.08 * back(t / 0.4) if i == ok else 1 - 0.06 * ease(t / 0.3)
                    card(img, kk, boxes[i], t, LET[i], state=st, val=vv, valu=(t - 0.35 - 0.15 * i) / 0.35, scale=sc, kb=1 + t / D)
            else:
                tt = t - ZT; kk, vv = q[2][ok]
                u = ease(tt / 0.4)
                # foto grande à esquerda (Ken Burns)
                pw, phh = 1000, 760; x0 = int(-300 + 380 * u); y0 = 190
                big = photo(kk, int(pw * 1.15), int(phh * 1.15)); z = 1 + 0.12 * (tt / max(1, D - ZT))
                bw, bh = big.size; cw, ch = int(bw / z), int(bh / z); ox, oy = (bw - cw) // 2, (bh - ch) // 2
                ph = big.crop((ox, oy, ox + cw, oy + ch)).resize((pw, phh), Image.BILINEAR)
                shadow(img, (x0, y0, x0 + pw, y0 + phh))
                d = ImageDraw.Draw(img)
                d.rounded_rectangle((x0 - 8, y0 - 8, x0 + pw + 8, y0 + phh + 8), 32, fill=GREEN)
                img.paste(ph, (x0, y0), rmask(pw, phh, 26))
                d.rounded_rectangle((x0 + 20, y0 + phh - 110, x0 + 20 + 120 + d.textlength(IT[kk][0].upper(), font=F("an", 64)), y0 + phh - 20), 20, fill=(10, 12, 30))
                ctext(d, (x0 + 40, y0 + phh - 65), "✔ " if False else "", F("an", 60), anchor="lm")
                ctext(d, (x0 + 50, y0 + phh - 65), IT[kk][0].upper(), F("an", 64), fill=GREEN, anchor="lm")
                # lado direito: valor + curiosidade
                rx = 1150; u2 = ease((tt - 0.15) / 0.4)
                ctext(d, (rx + 360 + (1 - u2) * 300, 330), "RESPOSTA CERTA", F("an", 54), fill=GREEN)
                fv = fit(d, vv, "an", 120, 700)
                ctext(d, (rx + 360 + (1 - u2) * 300, 450), vv, fv, fill=GOLD, sw=6)
                u3 = ease((tt - 0.5) / 0.4)
                if u3 > 0:
                    cur = q[6]; words = cur.split(); lines = []; cl = ""
                    fcur = F("an", 62)
                    for w_ in words:
                        if d.textlength((cl + " " + w_).strip(), font=fcur) > 680: lines.append(cl); cl = w_
                        else: cl = (cl + " " + w_).strip()
                    lines.append(cl)
                    by = 600; hh = 40 + 78 * len(lines)
                    d.rounded_rectangle((rx, by, rx + 720, by + hh), 26, fill=(255, 255, 255))
                    d.rounded_rectangle((rx, by, rx + 16, by + hh), 8, fill=col)
                    for j, L in enumerate(lines):
                        ctext(d, (rx + 360 + (1 - u3) * 200, by + 58 + 78 * j), L.upper(), fcur, fill=(16, 18, 40))
                    ctext(d, (rx + 360, by - 40), "VOCÊ SABIA?", F("an", 44), fill=(200, 205, 255))
                ctext(d, (rx + 360, 980), "+1 PONTO PRA QUEM MARCOU " + LET[ok], F("an", 44), fill=WHITE, sw=4)
            return img
        return fn
    if tp == "fase":
        nome, sub, col = FASES[p]
        nxt = [kk for q in Q if q[0] == p for kk, _ in q[2]][:12]
        def fn(t, D):
            img = bg(t, col); d = ImageDraw.Draw(img)
            # mosaico de fotos da fase passando ao fundo
            for i, kk in enumerate(nxt):
                x = int((i % 6) * 340 - (t * 60) % 340); y = 140 + (i // 6) * 470
                ph = photo(kk, 320, 440, gray=True)
                img.paste(ph, (x, y))
            ov = Image.new("RGB", (W, H), (8, 10, 28)); img = Image.blend(img, ov, 0.55); d = ImageDraw.Draw(img)
            topbar(img, p, None, t)
            u = back(t / 0.45)
            ctext(d, (W / 2, 420), nome, F("an", int(200 * u)), fill=col, sw=10)
            u2 = ease((t - 0.35) / 0.4)
            if u2 > 0: ctext(d, (W / 2 + (1 - u2) * 400, 600), sub, F("an", 110), fill=WHITE, sw=8)
            u3 = ease((t - 1.2) / 0.4)
            if u3 > 0:
                s = {1: "1 PONTO POR ACERTO", 2: "1 PONTO POR ACERTO", 3: "PEGADINHA EM QUASE TODAS", 4: "CADA ACERTO = 2 PONTOS"}[p]
                ctext(d, (W / 2, 760), s, F("an", 64), fill=GOLD, sw=6)
            return img
        return fn
    if tp == "meio":
        q = Q[p]; fase = q[0]; col = FASES[fase][2]
        def fn(t, D):
            img = bg(t, col); topbar(img, fase, p, t); d = ImageDraw.Draw(img)
            s = 1 + 0.06 * math.sin(t * 6)
            ctext(d, (W / 2, 360), "⚠" if False else "ATENÇÃO", F("an", int(150 * s)), fill=RED, sw=10)
            txt = {1: "METADE DA FASE 1", 2: "AINDA NÃO ERROU NENHUMA?", 3: "FALTAM 5. AINDA DÁ PRA VIRAR"}[fase]
            u = ease((t - 0.3) / 0.4)
            ctext(d, (W / 2 + (1 - u) * 500, 560), txt, fit(d, txt, "an", 100, W - 200), fill=WHITE, sw=8)
            u2 = ease((t - 1.0) / 0.4)
            if u2 > 0: ctext(d, (W / 2, 740), "CONFERE O PLACAR: QUEM TÁ GANHANDO?", F("an", 62), fill=GOLD, sw=6)
            return img
        return fn
    if tp == "intro":
        seq = ["baleia", "ru", "burj", "jupiter", "fungo", "kingfahd", "angel", "modi", "groenlandia"]
        def fn(t, D):
            i = min(len(seq) - 1, int(t / 1.0)); kk = seq[i]; tt = t - i * 1.0
            im = photo(kk, int(W * 1.12), int(H * 1.12)); z = 1 + 0.08 * tt
            bw, bh = im.size; cw, ch = int(bw / z), int(bh / z); ox, oy = (bw - cw) // 2, (bh - ch) // 2
            img = im.crop((ox, oy, ox + cw, oy + ch)).resize((W, H), Image.BILINEAR)
            img = Image.blend(img, Image.new("RGB", (W, H), (8, 10, 28)), 0.45); d = ImageDraw.Draw(img)
            if tt < 0.1 and t > 0.5: img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.22 * (1 - tt / 0.1)); d = ImageDraw.Draw(img)
            u = 1.0 + 0.15 * (1 - ease(t / 0.35))
            ctext(d, (W / 2, 300), "QUAL É O", F("an", 130), fill=WHITE, sw=10)
            ctext(d, (W / 2, 520), "MAIOR?", F("an", int(250 * u)), fill=GOLD, sw=12)
            if t > 5.0:
                u2 = back((t - 5.0) / 0.4); ctext(d, (W / 2, 730), "33 PERGUNTAS", F("an", int(110 * u2)), fill=WHITE, sw=8)
            if t > 7.0:
                u3 = back((t - 7.0) / 0.4); s = "ÚLTIMA FASE: SÓ GÊNIO ACERTA"
                d.rounded_rectangle((W / 2 - 620, 840, W / 2 + 620, 960), 30, fill=RED)
                ctext(d, (W / 2, 900), s, F("an", int(76 * u3)), fill=WHITE)
            ctext(d, (W / 2, 70), "QUIZ · JOGUE COM UM AMIGO", F("an", 50), fill=WHITE, sw=5)
            return img
        return fn
    if tp == "regras":
        def fn(t, D):
            img = bg(t); d = ImageDraw.Draw(img)
            u = back(t / 0.4)
            for j, (nm, c) in enumerate((("JOGADOR 1", (40, 46, 130)), ("JOGADOR 2", (130, 34, 90)))):
                cx = W / 2 + (-420 if j == 0 else 420) * u
                d.rounded_rectangle((cx - 300, 150, cx + 300, 420), 36, fill=c, outline=WHITE, width=6)
                ctext(d, (cx, 230), nm, F("an", 80), fill=WHITE)
                ctext(d, (cx, 345), "✎ ANOTA AQUI" if False else "PONTOS: ___", F("an", 60), fill=GOLD)
            ctext(d, (W / 2, 285), "VS", F("an", int(120 * (1 + 0.08 * math.sin(t * 8)))), fill=GOLD, sw=8)
            rules = ["CADA UM ANOTA A RESPOSTA", "5 SEGUNDOS POR PERGUNTA", "ACERTOU = 1 PONTO", "BÔNUS NO FIM VALE DOBRO"]
            for i, r in enumerate(rules):
                a = ease((t - 0.8 - 1.4 * i) / 0.35)
                if a <= 0: continue
                y = 530 + i * 120; x = W / 2 + (1 - a) * 600
                d.rounded_rectangle((x - 560, y - 48, x + 560, y + 48), 24, fill=(255, 255, 255))
                ctext(d, (x - 500, y), str(i + 1), F("an", 64), fill=FASES[min(4, i + 1)][2])
                ctext(d, (x + 30, y), r, F("an", 64), fill=(16, 18, 40))
            return img
        return fn
    if tp == "fim":
        cred = json.load(open("musica.json"))["credito"]
        def fn(t, D):
            img = bg(t, (170, 90, 255)); d = ImageDraw.Draw(img)
            u = back(t / 0.45)
            ctext(d, (W / 2, 190), "FIM DE JOGO!", F("an", int(170 * u)), fill=GOLD, sw=10)
            if t > 2.5:
                u2 = ease((t - 2.5) / 0.4); ctext(d, (W / 2, 370), "MÁXIMO: 36 PONTOS", F("an", 90), fill=WHITE, sw=6)
            if t > 5.0:
                u3 = back((t - 5.0) / 0.4)
                d.rounded_rectangle((W / 2 - 700, 480, W / 2 + 700, 760), 40, fill=WHITE)
                ctext(d, (W / 2, 560), "COMENTA SEU PLACAR", F("an", int(90 * u3)), fill=(16, 18, 40))
                ctext(d, (W / 2, 680), "EU 28 × 20 MEU AMIGO", F("an", int(80 * u3)), fill=RED)
            if t > 9.0:
                ctext(d, (W / 2, 850), "TODO SÁBADO TEM QUIZ NOVO · INSCREVA-SE NO RANKEADO BR", F("an", 54), fill=GOLD, sw=5)
            if t > D - 6.5:
                ctext(d, (W / 2, 960), "Fotos: Wikimedia Commons (autores e licenças na descrição)", F("be", 40), fill=(220, 220, 235))
                ctext(d, (W / 2, 1010), cred, F("be", 40), fill=(220, 220, 235))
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
    mode = sys.argv[1]
    if mode == "still":
        for a in sys.argv[2:]:
            k, t = a.split("@"); k = int(k); t = float(t)
            scene(k)(t, DUR[k]).convert("RGB").save(f"st_{k}_{t}.png")
    else:
        ks = [int(x) for x in sys.argv[2:]] or range(len(S))
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(int(os.environ.get("NP", "4"))) as ex:
            for k in ex.map(render, ks): print("ok", k, flush=True)
