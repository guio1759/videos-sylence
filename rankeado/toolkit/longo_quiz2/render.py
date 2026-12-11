import json, os, sys, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
from dados import P, FASES, TIMER, pts, MAXP
from itens import IT
from roteiro import S
# Quiz "ADIVINHE O PAÍS EM 3 DICAS": comida (3 pts) → cartão-postal (2) → bandeira (1); bônus vale dobro.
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
DUR = json.load(open("durs.json")); VD = json.load(open("vdur.json"))
NP = len(P)

def mkbg():
    g = Image.new("RGB", (W + 200, H + 200)); d = ImageDraw.Draw(g)
    for y in range(H + 200):
        u = y / (H + 200); d.line([(0, y), (W + 200, y)], fill=(int(12 + 18 * u), int(22 + 10 * u), int(48 + 26 * u)))
    for x in range(0, W + 200, 100): d.line([(x, 0), (x, H + 200)], fill=(26, 40, 80), width=2)
    for y in range(0, H + 200, 100): d.line([(0, y), (W + 200, y)], fill=(26, 40, 80), width=2)
    return g
BG = mkbg()
def bg(t, tint=None):
    o = int((t * 30) % 100); im = BG.crop((o, o, o + W, o + H))
    if tint: im = Image.blend(im, Image.new("RGB", (W, H), tint), 0.10)
    return im

_src = {}
def src(k):
    if k not in _src: _src[k] = Image.open(f"fotos/{k}.jpg").convert("RGB")
    return _src[k]
_ph = {}
CEN = {"vn_c": (0.5, 1.0), "es_m": (0.5, 0.3)}
def photo(k, w, h, cen=None):
    cen = cen or CEN.get(k, (0.5, 0.45)); key = ("c", k, w, h)
    if key not in _ph: _ph[key] = ImageOps.fit(src(k), (w, h), Image.LANCZOS, centering=cen)
    return _ph[key]
def contain(k, w, h, pad=0, flag=False):
    """foto inteira + fundo desfocado da própria foto (regra FOTO SEM CORTE)."""
    key = ("ct", k, w, h, pad, flag)
    if key in _ph: return _ph[key]
    im = src(k)
    if flag:
        base = Image.new("RGB", (w, h), (18, 22, 46))
    else:
        base = ImageOps.fit(im, (w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(28))
        base = ImageEnhance.Brightness(base).enhance(0.55)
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
    while d.textlength(s, font=F(kind, sz)) > maxw and sz > 20: sz -= 2
    return F(kind, sz)
def wrap(d, s, f, maxw):
    lines, cl = [], ""
    for w_ in s.split():
        if d.textlength((cl + " " + w_).strip(), font=f) > maxw: lines.append(cl); cl = w_
        else: cl = (cl + " " + w_).strip()
    lines.append(cl); return lines

def topbar(img, fase, pi, t, pulse=0.0):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 104), fill=(8, 10, 28))
    nome, sub, col = FASES[fase] if fase else ("QUIZ", "ADIVINHE O PAÍS", (80, 170, 255))
    lab = f"{nome} · {sub}"; f = F("an", 40); tw = d.textlength(lab, font=f)
    d.rounded_rectangle((28, 22, 28 + tw + 44, 84), 30, fill=col)
    ctext(d, (28 + 22 + tw / 2, 53), lab, f, fill=(10, 10, 20))
    if pi is not None:
        n = pi + 1; s = f"PAÍS {n}/{NP - 2}" if P[pi][0] != 4 else f"BÔNUS {n - (NP - 2)}/2"
        ctext(d, (W / 2 + 40, 52), s, F("an", 50), fill=WHITE)
    x = W - 560
    for j, nm in enumerate(("JOGADOR 1", "JOGADOR 2")):
        bx = x + j * 290; c = (40, 46, 96) if j == 0 else (90, 34, 70); sc = 1 + 0.12 * pulse
        d.rounded_rectangle((bx, 18, bx + 250, 88), 16, fill=c, outline=GOLD if pulse > 0.05 else (120, 130, 200), width=3)
        ctext(d, (bx + 125, 53), nm, F("an", int(36 * sc)), fill=WHITE)
    ctext(d, (x + 270, 53), "×", F("an", 44), fill=GOLD)
    w0 = W / NP; done = pi if pi is not None else (0 if fase in (0, 1) else sum(1 for p in P if p[0] < fase))
    for k in range(NP):
        cc = FASES[P[k][0]][2]
        fc = cc if k < done else (40, 44, 80)
        if pi is not None and k == pi: fc = tuple(int(v * (0.6 + 0.4 * abs(math.sin(t * 4)))) for v in cc)
        d.rectangle((k * w0 + 2, 104, (k + 1) * w0 - 2, 114), fill=fc)

def timer(img, t, T):
    d = ImageDraw.Draw(img)
    rem = max(0.0, T - t); n = int(math.ceil(rem)) if rem > 0 else 0
    cx, cy, r = 640, 1012, 52; u = rem / T; col = RED if rem < 2 else GOLD
    x0, x1 = 90, 1190
    d.rounded_rectangle((x0, cy - 16, x1, cy + 16), 16, fill=(30, 34, 70))
    d.rounded_rectangle((x0, cy - 16, x0 + (x1 - x0) * u, cy + 16), 16, fill=col)
    fr = t - math.floor(t); s = 1 + 0.25 * (1 - ease(fr / 0.25))
    d.ellipse((cx - r * s, cy - r * s, cx + r * s, cy + r * s), fill=INK, outline=col, width=8)
    ctext(d, (cx, cy + 2), str(n) if n > 0 else "!", F("an", int(66 * s)), fill=col)

DLAB = {1: "A COMIDA", 2: "O CARTÃO-POSTAL", 3: "A BANDEIRA"}
def clue_key(code, dn): return f"{code}_{'cmf'[dn - 1]}"
def clue_text(p, dn): return p[3][0] if dn == 1 else (p[4][0] if dn == 2 else "")

def slots(img, p, dn, t):
    """coluna da direita: as 3 dicas (abertas / atual / trancadas)"""
    d = ImageDraw.Draw(img); fase = p[0]; x0 = 1290; w = 590
    for j in (1, 2, 3):
        y = 150 + (j - 1) * 262; h = 236
        cur = j == dn; opened = j <= dn
        a = 1.0 if j < dn else ease(t / 0.4) if cur else 0
        oc = GOLD if cur else ((90, 100, 160) if opened else (60, 64, 110))
        d.rounded_rectangle((x0 - 5, y - 5, x0 + w + 5, y + h + 5), 26, fill=oc)
        d.rounded_rectangle((x0, y, x0 + w, y + h), 22, fill=(20, 24, 52))
        if opened and a > 0:
            k = clue_key(p[1], j); tw, th = 250, h - 24
            im = contain(k, tw, th, pad=10, flag=True) if j == 3 else photo(k, tw, th)
            img.paste(im, (x0 + 12, y + 12), rmask(tw, th, 16))
            d = ImageDraw.Draw(img)
            ctext(d, (x0 + 285, y + 40), f"DICA {j}", F("an", 40), fill=GOLD if cur else (170, 180, 230), anchor="lm")
            txt = clue_text(p, j) or "QUE PAÍS É ESSE?"
            fl = F("an", 32); ls = wrap(d, txt.upper(), fl, 280)[:4]
            for i, L in enumerate(ls): ctext(d, (x0 + 285, y + 92 + i * 38), L, fl, fill=WHITE, anchor="lm")
        else:
            ctext(d, (x0 + w / 2 - 80, y + h / 2), "?", F("an", 150), fill=(70, 76, 130))
            ctext(d, (x0 + w / 2 + 90, y + h / 2 - 30), f"DICA {j}", F("an", 46), fill=(120, 128, 190))
            ctext(d, (x0 + w / 2 + 90, y + h / 2 + 30), DLAB[j], F("an", 34), fill=(120, 128, 190))
        # selo de pontos
        pv = pts(fase, j); bx, by = x0 + w - 18, y + 18
        d.ellipse((bx - 52, by - 30, bx + 22, by + 44), fill=GREEN if cur else (50, 56, 100), outline=INK, width=3)
        ctext(d, (bx - 15, by + 7), f"+{pv}", F("an", 36), fill=INK if cur else (170, 176, 220))

def dscene(k, p, dn):
    fase = p[0]; col = FASES[fase][2]; T0 = VD[k] + 0.3; T = TIMER[dn]; key = clue_key(p[1], dn)
    PW, PH = 1150, 690; px, py = 70, 210
    big = contain(key, int(PW * 1.12), int(PH * 1.12), pad=60, flag=True) if dn == 3 else photo(key, int(PW * 1.12), int(PH * 1.12))
    def fn(t, D):
        img = bg(t, col); topbar(img, fase, P.index(p), t)
        d = ImageDraw.Draw(img)
        ctext(d, (px, 162), f"DICA {dn}: {DLAB[dn]}", F("an", 64), fill=GOLD, sw=5, anchor="lm")
        pv = pts(fase, dn); vt = f"VALE {pv} PONTO" + ("S" if pv > 1 else "")
        u = back(t / 0.45); fv = F("an", int(52 * (0.4 + 0.6 * u)))
        tw = d.textlength(vt, font=fv)
        d.rounded_rectangle((px + PW - tw - 40, 128, px + PW, 196), 20, fill=GREEN); ctext(d, (px + PW - 20 - tw / 2, 162), vt, fv, fill=INK)
        if dn > 1 and t < 1.2:   # pontos caindo: o valor anterior riscado
            old = f"{pts(fase, dn - 1)}"; a = 1 - ease((t - 0.6) / 0.6)
            if a > 0:
                ox = px + PW - tw - 110; ctext(d, (ox, 162 - 40 * (1 - a)), old, F("an", 60), fill=RED, sw=4)
                d.line((ox - 30, 150 - 40 * (1 - a), ox + 30, 172 - 40 * (1 - a)), fill=RED, width=8)
        # foto/bandeira grande com Ken Burns; entra deslizando
        e = ease(t / 0.4); z = 1.0 + 0.10 * (t / D)
        ph = kb(big, PW, PH, z)
        x = int(px - (1 - e) * 200)
        shadow(img, (x, py, x + PW, py + PH)); d = ImageDraw.Draw(img)
        d.rounded_rectangle((x - 7, py - 7, x + PW + 7, py + PH + 7), 30, fill=col)
        img.paste(ph, (x, py), rmask(PW, PH, 24)); d = ImageDraw.Draw(img)
        ct = clue_text(p, dn)
        if ct:
            u2 = ease((t - 0.5) / 0.4)
            if u2 > 0:
                fl = fit(d, ct.upper(), "an", 54, PW - 80); tw = d.textlength(ct.upper(), font=fl)
                yb = py + PH - 70 + (1 - u2) * 40
                d.rounded_rectangle((px + PW / 2 - tw / 2 - 30, yb - 44, px + PW / 2 + tw / 2 + 30, yb + 44), 22, fill=(8, 10, 28))
                ctext(d, (px + PW / 2, yb), ct.upper(), fl, fill=WHITE)
        # "?" pulsando no canto da foto
        s = 1 + 0.08 * math.sin(t * 5)
        d.ellipse((x + 24, py + 24, x + 24 + 110 * s, py + 24 + 110 * s), fill=GOLD, outline=INK, width=5)
        ctext(d, (x + 24 + 55 * s, py + 24 + 57 * s), "?", F("an", int(84 * s)), fill=INK)
        slots(img, p, dn, t)
        if t >= T0: timer(img, t - T0, T)
        else:
            d = ImageDraw.Draw(img); ctext(d, (640, 1012), "ANOTA SEU PALPITE...", F("an", 46), fill=(170, 180, 230))
        return img
    return fn

_map = None
MW, MH = 880, 440
def worldmap():
    global _map
    if _map is None:
        m = Image.open("fotos/map.jpg").convert("RGB").resize((MW, MH), Image.LANCZOS)
        _map = ImageEnhance.Brightness(m).enhance(0.85)
    return _map

def rscene(k, p):
    fase = p[0]; col = FASES[fase][2]; code = p[1]
    def fn(t, D):
        img = bg(t, GREEN); topbar(img, fase, P.index(p), t, pulse=max(0, 1 - abs(t - 0.5) / 0.5)); d = ImageDraw.Draw(img)
        # bandeira grande à esquerda
        u = back(t / 0.45); FW, FH = 760, 440; fx, fy = 80, 150
        fl = contain(f"{code}_f", FW, FH, pad=30, flag=True)
        sc = 0.7 + 0.3 * u; fw2, fh2 = int(FW * sc), int(FH * sc)
        flz = fl.resize((fw2, fh2), Image.BILINEAR); cx, cy = fx + FW // 2, fy + FH // 2
        d.rounded_rectangle((cx - fw2 // 2 - 7, cy - fh2 // 2 - 7, cx + fw2 // 2 + 7, cy + fh2 // 2 + 7), 26, fill=GREEN)
        img.paste(flz, (cx - fw2 // 2, cy - fh2 // 2), rmask(fw2, fh2, 22)); d = ImageDraw.Draw(img)
        ctext(d, (fx + FW / 2, 680), p[2], fit(d, p[2], "an", int(150 * (0.8 + 0.2 * u)), FW + 40), fill=GREEN, sw=10)
        # as 3 dicas em miniatura, com nome
        for j in (1, 2, 3):
            a = ease((t - 0.6 - 0.18 * j) / 0.35)
            if a <= 0: continue
            tx = 80 + (j - 1) * 262; ty = 790 + (1 - a) * 60; tw, th = 236, 150
            kk = clue_key(code, j)
            im = contain(kk, tw, th, pad=8, flag=True) if j == 3 else photo(kk, tw, th)
            d.rounded_rectangle((tx - 4, ty - 4, tx + tw + 4, ty + th + 4), 18, fill=WHITE)
            img.paste(im, (int(tx), int(ty)), rmask(tw, th, 14)); d = ImageDraw.Draw(img)
            nm = IT[kk][0].upper() if j < 3 else "BANDEIRA"
            ctext(d, (tx + tw / 2, ty + th + 30), nm, fit(d, nm, "an", 32, tw), fill=WHITE)
            ctext(d, (tx + tw - 10, ty + 22), f"+{pts(fase, j)}", F("an", 34), fill=GOLD, sw=4, anchor="rm")
        # mapa com pino
        mx, my = 960, 150
        d.rounded_rectangle((mx - 8, my - 8, mx + MW + 8, my + MH + 8), 18, fill=(8, 10, 28))
        img.paste(worldmap(), (mx, my)); d = ImageDraw.Draw(img)
        lat, lon = p[8], p[9]; X = mx + (lon + 180) / 360 * MW; Y = my + (90 - lat) / 180 * MH
        a = ease((t - 0.35) / 0.4)
        if a > 0:
            R = 22 + 120 * (1 - a) + 6 * math.sin(t * 6)
            d.ellipse((X - R, Y - R, X + R, Y + R), outline=RED, width=6)
            py_ = Y - 40 * (1 - a)
            d.ellipse((X - 13, py_ - 13, X + 13, py_ + 13), fill=RED, outline=WHITE, width=4)
            lab = p[2]; flb = F("an", 34); lw = d.textlength(lab, font=flb)
            lx = min(mx + MW - lw / 2 - 20, max(mx + lw / 2 + 20, X))
            d.rounded_rectangle((lx - lw / 2 - 14, Y - 76, lx + lw / 2 + 14, Y - 30), 12, fill=WHITE)
            ctext(d, (lx, Y - 53), lab, flb, fill=INK)
        ctext(d, (mx + MW - 6, my + MH + 22), "Mapa: Strebe / Wikimedia Commons, CC BY-SA 3.0", F("be", 24), fill=(170, 176, 220), anchor="rm")
        # curiosidade
        u3 = ease((t - 1.4) / 0.4)
        if u3 > 0:
            fcur = F("an", 58); ls = wrap(d, p[7].upper(), fcur, 780); bh = 40 + 72 * len(ls); by = 690
            bx = mx + (1 - u3) * 300
            ctext(d, (bx + 440, by - 36), "VOCÊ SABIA?", F("an", 44), fill=(200, 205, 255))
            d.rounded_rectangle((bx, by, bx + MW, by + bh), 26, fill=WHITE)
            d.rounded_rectangle((bx, by, bx + 16, by + bh), 8, fill=col)
            for j, L in enumerate(ls): ctext(d, (bx + MW / 2, by + 56 + 72 * j), L, fcur, fill=INK)
        sp = "SEIS, QUATRO OU DOIS" if fase == 4 else "3, 2 OU 1"
        ctext(d, (mx + MW / 2, 1010), f"ACERTOU? MARCA {sp} PONTOS" if fase != 4 else "ACERTOU? MARCA 6, 4 OU 2 PONTOS", F("an", 44), fill=GOLD, sw=4)
        return img
    return fn

def scene(k):
    tp, pidx, fala, _ = S[k]; D = DUR[k]
    if tp in ("d1", "d2", "d3"): return dscene(k, P[pidx], int(tp[1]))
    if tp == "rev": return rscene(k, P[pidx])
    if tp == "fase":
        nome, sub, col = FASES[pidx]
        flags = [f"{p[1]}_f" for p in P if p[0] < pidx][:8]
        def fn(t, D):
            img = bg(t, col)
            m = worldmap().resize((W, int(W / 2)), Image.BILINEAR); img.paste(m, (0, 120 - int(t * 12)))
            img = Image.blend(img, Image.new("RGB", (W, H), (8, 10, 28)), 0.6); d = ImageDraw.Draw(img)
            topbar(img, pidx, None, t)
            u = back(t / 0.45); ctext(d, (W / 2, 400), nome, F("an", int(200 * u)), fill=col, sw=10)
            u2 = ease((t - 0.35) / 0.4)
            if u2 > 0: ctext(d, (W / 2 + (1 - u2) * 400, 590), sub, F("an", 110), fill=WHITE, sw=8)
            u3 = ease((t - 1.2) / 0.4)
            if u3 > 0:
                s = {1: "COMIDA 3 · CARTÃO-POSTAL 2 · BANDEIRA 1", 2: "A COMIDA JÁ NÃO ENTREGA TÃO FÁCIL", 3: "PAÍSES QUE QUASE NINGUÉM ACERTA", 4: "AGORA VALE 6 · 4 · 2"}[pidx]
                ctext(d, (W / 2, 760), s, F("an", 64), fill=GOLD, sw=6)
            # bandeiras já jogadas
            for i, kk in enumerate(flags):
                a = ease((t - 0.8 - 0.08 * i) / 0.3)
                if a <= 0: continue
                fw, fh = 150, 96; x = W / 2 - len(flags) * 85 + i * 170; y = 880 + (1 - a) * 40
                img.paste(contain(kk, fw, fh, pad=0, flag=True), (int(x), int(y)))
            return img
        return fn
    if tp == "meio":
        fase = P[pidx][0]; col = FASES[fase][2]
        def fn(t, D):
            img = bg(t, col); topbar(img, fase, pidx, t); d = ImageDraw.Draw(img)
            s = 1 + 0.06 * math.sin(t * 6)
            ctext(d, (W / 2, 360), "ATENÇÃO", F("an", int(150 * s)), fill=RED, sw=10)
            txt = {1: "METADE DA FASE 1", 2: "ACERTOU TUDO NA DICA 1?", 3: "OS 2 MAIS DIFÍCEIS ATÉ AGORA"}[fase]
            u = ease((t - 0.3) / 0.4)
            ctext(d, (W / 2 + (1 - u) * 500, 560), txt, fit(d, txt, "an", 100, W - 200), fill=WHITE, sw=8)
            u2 = ease((t - 1.0) / 0.4)
            if u2 > 0: ctext(d, (W / 2, 740), "CONFERE O PLACAR: QUEM TÁ GANHANDO?", F("an", 62), fill=GOLD, sw=6)
            return img
        return fn
    if tp == "intro":
        seq = ["it_c", "eg_m", "jp_m", "kh_m", "es_c", "jo_m", "pe_m", "vn_m", "et_f", "in_m"]
        def fn(t, D):
            i = min(len(seq) - 1, int(t / 0.9)); kk = seq[i]; tt = t - i * 0.9
            im = contain(kk, int(W * 1.1), int(H * 1.1), pad=120, flag=True) if kk.endswith("_f") else photo(kk, int(W * 1.12), int(H * 1.12))
            img = kb(im, W, H, 1 + 0.08 * tt)
            img = Image.blend(img, Image.new("RGB", (W, H), (8, 10, 28)), 0.45)
            if tt < 0.1 and t > 0.5: img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.22 * (1 - tt / 0.1))
            d = ImageDraw.Draw(img)
            u = 1.0 + 0.15 * (1 - ease(t / 0.35))
            ctext(d, (W / 2, 280), "ADIVINHE O", F("an", 130), fill=WHITE, sw=10)
            ctext(d, (W / 2, 490), "PAÍS", F("an", int(260 * u)), fill=GOLD, sw=12)
            ctext(d, (W / 2, 670), "EM 3 DICAS", F("an", 120), fill=WHITE, sw=10)
            if t > 6.0:
                u2 = back((t - 6.0) / 0.4)
                d.rounded_rectangle((W / 2 - 440, 760, W / 2 + 440, 850), 26, fill=GREEN)
                ctext(d, (W / 2, 805), "QUANTO ANTES, MAIS PONTOS", F("an", int(62 * u2)), fill=INK)
            if t > 9.0:
                u3 = back((t - 9.0) / 0.4)
                d.rounded_rectangle((W / 2 - 620, 880, W / 2 + 620, 990), 30, fill=RED)
                ctext(d, (W / 2, 935), "ÚLTIMA FASE: SÓ GÊNIO ACERTA", F("an", int(70 * u3)), fill=WHITE)
            ctext(d, (W / 2, 70), "QUIZ · JOGUE COM UM AMIGO", F("an", 50), fill=WHITE, sw=5)
            return img
        return fn
    if tp == "regras":
        def fn(t, D):
            img = bg(t); d = ImageDraw.Draw(img)
            u = back(t / 0.4)
            for j, (nm, c) in enumerate((("JOGADOR 1", (40, 46, 130)), ("JOGADOR 2", (130, 34, 90)))):
                cx = W / 2 + (-420 if j == 0 else 420) * u
                d.rounded_rectangle((cx - 300, 140, cx + 300, 400), 36, fill=c, outline=WHITE, width=6)
                ctext(d, (cx, 215), nm, F("an", 80), fill=WHITE); ctext(d, (cx, 330), "PONTOS: ___", F("an", 60), fill=GOLD)
            ctext(d, (W / 2, 270), "VS", F("an", int(120 * (1 + 0.08 * math.sin(t * 8)))), fill=GOLD, sw=8)
            rules = [("1", "COMIDA", "3 PONTOS"), ("2", "CARTÃO-POSTAL", "2 PONTOS"), ("3", "BANDEIRA", "1 PONTO"), ("+", "BÔNUS NO FIM", "VALE DOBRO")]
            starts = [5.2, 6.6, 8.0, 3.0]
            for i, (n, a1, a2) in enumerate(rules):
                a = ease((t - [4.4, 5.6, 6.9, 14.4][i]) / 0.35)
                if a <= 0: continue
                y = 500 + i * 128; x = W / 2 + (1 - a) * 600
                d.rounded_rectangle((x - 600, y - 52, x + 600, y + 52), 26, fill=WHITE)
                d.ellipse((x - 585, y - 42, x - 501, y + 42), fill=FASES[min(4, i + 1)][2])
                ctext(d, (x - 543, y), n, F("an", 56), fill=INK)
                ctext(d, (x - 470, y), ("DICA " + n + ": " if n != "+" else "") + a1, F("an", 64), fill=INK, anchor="lm")
                ctext(d, (x + 570, y), a2, F("an", 64), fill=(20, 140, 70) if i < 3 else (140, 60, 220), anchor="rm")
            return img
        return fn
    if tp == "fim":
        cred = json.load(open("musica.json"))["credito"]
        def fn(t, D):
            img = bg(t, (170, 90, 255)); d = ImageDraw.Draw(img)
            u = back(t / 0.45); ctext(d, (W / 2, 190), "FIM DE JOGO!", F("an", int(170 * u)), fill=GOLD, sw=10)
            if t > 2.5: ctext(d, (W / 2, 370), f"MÁXIMO: {MAXP} PONTOS", F("an", 90), fill=WHITE, sw=6)
            if t > 5.0:
                u3 = back((t - 5.0) / 0.4)
                d.rounded_rectangle((W / 2 - 700, 480, W / 2 + 700, 760), 40, fill=WHITE)
                ctext(d, (W / 2, 560), "COMENTA SEU PLACAR", F("an", int(90 * u3)), fill=INK)
                ctext(d, (W / 2, 680), "EU 30 × 22 MEU AMIGO", F("an", int(80 * u3)), fill=RED)
            if t > 9.5: ctext(d, (W / 2, 850), "QUAL PAÍS TE PEGOU? · TODO SÁBADO TEM QUIZ NOVO", F("an", 54), fill=GOLD, sw=5)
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
