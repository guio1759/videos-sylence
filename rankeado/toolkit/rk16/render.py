import sys, json, math, random
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo CARTAS COLECIONÁVEIS CÓSMICAS: cada lua é uma carta rara que vira na tela (flip + brilho holográfico),
# com foto real da sonda, atributos (DIÂMETRO contando, DONO = planeta, PODER = curiosidade) e raridade pela
# posição (bronze → prata → ouro → holográfica no nº 1). No topo, o ÁLBUM com 10 espaços vai sendo completado.
# Embaixo, barra "diâmetro × largura do Brasil (4.319 km)". Virada: Mercúrio (planeta) é MENOR que Ganimedes e Titã.
D = "/home/claude/rk16/"
WD = Words(D, fix={"TITÃ": "TITÃ", "REIA": "REIA"})
AF = "/home/claude/videos-sylence/assets/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
def INB(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", int(sz))

META = json.load(open(D + "fotos/meta.json"))
def cred(k):
    m = META[k]; l = m["license"] or "CC"
    l = "domínio público" if "public" in l.lower() else l
    a = (m["artist"] or "autor desconhecido").split("\n")[0]
    if len(a) > 44: a = a[:42] + "…"
    return f"Foto: {a} · {l} · Wikimedia Commons"

RED = (255, 70, 90); YEL = (255, 210, 60); CY = (90, 220, 255); GRN = (60, 220, 120); VIO = (170, 120, 255)
BRONZE = (205, 127, 50); SILVER = (200, 210, 225); GOLDC = (255, 200, 60)
BRASIL = 4319; MERC = 4879; SCALE_MAX = 5600
# rank, nome, dono, diâmetro, foto, poder (texto na carta), carimbo, palavra-chave
B = [
 (10, "OBERON", "URANO", 1523, "m10", "CHEIA DE CRATERAS GELADAS", None, None),
 (9, "REIA", "SATURNO", 1527, "m09", "2ª MAIOR LUA DE SATURNO", "QUASE EMPATE!", "empatada"),
 (8, "TITÂNIA", "URANO", 1578, "m08", "A MAIOR LUA DE URANO", "REI DE URANO", "maior"),
 (7, "TRITÃO", "NETUNO", 2707, "m07", "GIRA NO SENTIDO CONTRÁRIO", "GIRA AO CONTRÁRIO!", "contrário"),
 (6, "EUROPA", "JÚPITER", 3122, "m06", "OCEANO DEBAIXO DO GELO", "OCEANO ESCONDIDO", "oceano"),
 (5, "LUA", "TERRA", 3475, "m05", "A NOSSA! SÓ A 5ª MAIOR", "SÓ A 5ª!", "nossa"),
 (4, "IO", "JÚPITER", 3643, "m04", "MAIS VULCÕES ATIVOS DO SISTEMA SOLAR", "VULCÕES!", "vulcões"),
 (3, "CALISTO", "JÚPITER", 4821, "m03", "LOTADA DE CRATERAS", "QUASE UM MERCÚRIO", "mercúrio"),
 (2, "TITÃ", "SATURNO", 5150, "m02", "ATMOSFERA + LAGOS DE METANO", "LAGOS DE METANO", "metano"),
 (1, "GANIMEDES", "JÚPITER", 5268, "m01", "A MAIOR LUA DO SISTEMA SOLAR", "MAIS LARGA QUE O BRASIL!", "brasil"),
]
def rarity(r):
    if r == 1: return "LENDÁRIA", None
    if r <= 4: return "OURO", GOLDC
    if r <= 7: return "PRATA", SILVER
    return "BRONZE", BRONZE

def fmt(v): return f"{int(round(v)):,}".replace(",", ".")

# ---------- fundo: espaço ----------
_bg = None
def bgbase():
    global _bg
    if _bg is None:
        img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
        for y in range(H): d.line((0, y, W, y), fill=mixc((10, 8, 30), (2, 2, 10), y / H))
        neb = Image.new("RGB", (W, H), (0, 0, 0)); dn = ImageDraw.Draw(neb)
        dn.ellipse((-300, 900, 700, 1700), fill=(60, 20, 90)); dn.ellipse((500, 100, 1400, 900), fill=(10, 40, 90))
        neb = neb.filter(ImageFilter.GaussianBlur(160))
        img = ImageChops.add(img, ImageEnhance.Brightness(neb).enhance(0.8))
        _bg = img
    return _bg
STARS = [(random.Random(i).uniform(0, W), random.Random(i + 999).uniform(0, H), random.Random(i + 77).uniform(0.6, 2.6),
          random.Random(i + 5).uniform(0, 6.28)) for i in range(260)]
def bgimg(t, drift=8):
    img = bgbase().copy(); d = ImageDraw.Draw(img)
    for x, y, r, ph in STARS:
        a = 0.55 + 0.45 * math.sin(t * 2.2 + ph)
        yy = (y + t * drift * r) % H
        c = int(255 * a); d.ellipse((x - r, yy - r, x + r, yy + r), fill=(c, c, min(255, c + 20)))
    return img

# ---------- fotos ----------
_ph = {}
def moon(k, size):
    """foto inteira (contain) sobre preto; o preto se funde com o espaço via 'lighter'."""
    key = (k, size)
    if key not in _ph:
        im = Image.open(D + f"fotos/{k}.jpg").convert("RGB")
        s = min(size / im.width, size / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        c = Image.new("RGB", (size, size), (0, 0, 0)); c.paste(im, ((size - im.width) // 2, (size - im.height) // 2))
        _ph[key] = c
    return _ph[key]
def paste_light(img, src, x, y):
    x, y = int(x), int(y); box = (x, y, x + src.width, y + src.height)
    reg = img.crop(box); img.paste(ImageChops.lighter(reg, src), box)
_disc = {}
def disc(k, dia):
    """foto recortada em círculo (para álbum/comparação)."""
    dia = max(8, int(dia)); key = (k, dia)
    if key not in _disc:
        im = Image.open(D + f"fotos/{k}.jpg").convert("RGB")
        # recorta o quadrado central apertado no disco (aprox. pelo limiar de brilho)
        g = im.convert("L").point(lambda v: 255 if v > 18 else 0); bb = g.getbbox() or (0, 0, im.width, im.height)
        cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2; r = max(bb[2] - bb[0], bb[3] - bb[1]) / 2
        im = im.crop((int(cx - r), int(cy - r), int(cx + r), int(cy + r))).resize((dia, dia), Image.LANCZOS)
        m = Image.new("L", (dia, dia), 0); ImageDraw.Draw(m).ellipse((0, 0, dia - 1, dia - 1), fill=255)
        _disc[key] = (im, m)
    return _disc[key]

# ---------- carimbo ----------
def stamp(img, text, cx, cy, sz, ang, col, u, fill=(10, 8, 30, 235)):
    if u <= 0: return
    f = F("an", sz); tw = int(ImageDraw.Draw(img).textlength(text, font=f)) + 60
    s = Image.new("RGBA", (tw, int(sz * 1.5)), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
    ds.rounded_rectangle((4, 4, tw - 4, s.height - 4), 16, outline=col + (255,), width=8, fill=fill)
    ds.text((tw / 2, s.height / 2), text, font=f, fill=col, anchor="mm")
    sc = 1 + 1.2 * (1 - ease(u)); s = s.resize((max(1, int(s.width * sc)), max(1, int(s.height * sc))))
    s = s.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)

# ---------- álbum (topo) ----------
def album(img, rank, t):
    d = ImageDraw.Draw(img)
    d.text((W / 2, 52), "ÁLBUM · 10 MAIORES LUAS DO SISTEMA SOLAR", font=BE(40), fill=(200, 200, 235), anchor="mm")
    x0 = 50; w = (W - 100) / 10
    for i, r in enumerate(range(10, 0, -1)):
        cx = x0 + i * w + w / 2; cy = 130; R = 38
        if r > rank or (r == rank and t > 0.45):
            k = B[10 - r][4]; ph, m = disc(k, 2 * R)
            pop = 1.0 if r > rank else back((t - 0.45) / 0.3)
            if pop > 0.05:
                rr = int(R * pop) * 2
                p2 = ph.resize((rr, rr)); m2 = m.resize((rr, rr)); img.paste(p2, (int(cx - rr / 2), int(cy - rr / 2)), m2)
            col = YEL if r == rank else (120, 110, 170)
            d.ellipse((cx - R - 3, cy - R - 3, cx + R + 3, cy + R + 3), outline=col, width=4 if r == rank else 2)
        else:
            d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(70, 60, 110), width=3, fill=(14, 12, 34))
            d.text((cx, cy + 2), str(r), font=BE(40), fill=(110, 100, 150), anchor="mm")

# ---------- carta ----------
CW, CH = 860, 1040; CX0, CY0 = (W - CW) // 2, 215
def holo_border(card, r, t):
    d = ImageDraw.Draw(card); _, col = rarity(r)
    if col is None:   # lendária: borda arco-íris girando
        for i in range(0, 360, 6):
            hue = (i / 360 + t * 0.25) % 1
            import colorsys
            c = tuple(int(v * 255) for v in colorsys.hsv_to_rgb(hue, 0.65, 1))
            a0 = i; d.arc((-CW * 0.2, -CH * 0.1, CW * 1.2, CH * 1.1), a0, a0 + 7, fill=c, width=1)
        rb = Image.new("RGB", (CW, CH))
        dr = ImageDraw.Draw(rb)
        for x in range(0, CW + CH, 8):
            hue = ((x / (CW + CH)) + t * 0.3) % 1
            import colorsys
            c = tuple(int(v * 255) for v in colorsys.hsv_to_rgb(hue, 0.55, 1))
            dr.line((x, 0, x - CH, CH), fill=c, width=9)
        m = Image.new("L", (CW, CH), 0); dm = ImageDraw.Draw(m)
        dm.rounded_rectangle((0, 0, CW - 1, CH - 1), 40, fill=255); dm.rounded_rectangle((16, 16, CW - 17, CH - 17), 30, fill=0)
        card.paste(rb, (0, 0), m)
    else:
        d.rounded_rectangle((0, 0, CW - 1, CH - 1), 40, outline=col, width=16)

def card(r, nome, dono, dia, ph, poder, t, Dk):
    c = Image.new("RGB", (CW, CH), (16, 14, 40)); d = ImageDraw.Draw(c)
    for y in range(CH): d.line((0, y, CW, y), fill=mixc((28, 22, 64), (8, 8, 24), y / CH))
    rn, col = rarity(r); col = col or YEL
    # cabeçalho
    d.text((44, 78), nome, font=F("an", 108 if len(nome) < 9 else 92), fill=WHITE, anchor="lm", stroke_width=3, stroke_fill=BLACK)
    d.ellipse((CW - 170, 26, CW - 36, 160), fill=col, outline=WHITE, width=4)
    d.text((CW - 103, 96), f"#{r}", font=F("an", 70), fill=(20, 14, 40), anchor="mm")
    d.rounded_rectangle((40, 150, 40 + 30 + d.textlength(f"LUA DE {dono}", font=BE(42)), 202), 14, fill=(60, 50, 120))
    d.text((55, 177), f"LUA DE {dono}" if dono != "TERRA" else "LUA DA TERRA", font=BE(42), fill=CY, anchor="lm")
    d.text((CW - 44, 177), f"RARIDADE: {rn}", font=BE(42), fill=col, anchor="rm")
    # janela da arte
    AX, AY, AW, AH = 36, 222, CW - 72, 560
    art = bgbase().crop((100, 600, 100 + AW, 600 + AH)).copy(); da = ImageDraw.Draw(art)
    for x, y, rr, p in STARS[:90]:
        xx, yy = x % AW, y % AH; a = int(200 * (0.5 + 0.5 * math.sin(t * 2 + p))); da.ellipse((xx - 1.4, yy - 1.4, xx + 1.4, yy + 1.4), fill=(a, a, a))
    z = 1 + 0.05 * min(1, t / max(1, Dk)); sz = int(520 * z)
    m = moon(ph, sz); rot = m.rotate(-t * 3, resample=Image.BICUBIC)
    paste_light(art, rot, (AW - sz) / 2, (AH - sz) / 2)
    c.paste(art, (AX, AY), rounded_mask(AW, AH, 24))
    d.rounded_rectangle((AX, AY, AX + AW, AY + AH), 24, outline=(90, 80, 150), width=3)
    d.rectangle((AX + 3, AY + AH - 34, AX + AW - 3, AY + AH - 3), fill=(0, 0, 0))
    d.text((AX + 16, AY + AH - 18), cred(ph), font=IN(19), fill=(190, 190, 215), anchor="lm")
    # atributos
    y = AY + AH + 34
    d.text((48, y + 30), "DIÂMETRO", font=BE(48), fill=(170, 160, 220), anchor="lm")
    u = ease((t - 0.5) / 1.4); v = dia * u
    d.text((CW - 48, y + 30), f"{fmt(v)} km", font=F("an", 84), fill=YEL, anchor="rm", stroke_width=3, stroke_fill=BLACK)
    y += 100
    d.line((44, y, CW - 44, y), fill=(70, 60, 120), width=2)
    d.text((48, y + 50), "PODER", font=BE(48), fill=(170, 160, 220), anchor="lm")
    fsz = 50
    while d.textlength(poder, font=BE(fsz)) > CW - 260 and fsz > 30: fsz -= 2
    d.text((CW - 48, y + 50), poder, font=BE(fsz), fill=WHITE, anchor="rm")
    holo_border(c, r, t)
    # brilho holográfico passando
    sh = (t - 0.55) / 0.6
    if 0 < sh < 1:
        gl = Image.new("L", (CW, CH), 0); dg = ImageDraw.Draw(gl); xx = -300 + (CW + 600) * sh
        dg.polygon([(xx, 0), (xx + 120, 0), (xx + 120 - CH * 0.4, CH), (xx - CH * 0.4, CH)], fill=90)
        gl = gl.filter(ImageFilter.GaussianBlur(20)); c.paste((255, 255, 255), (0, 0), gl)
    return c

def place_card(img, c, t):
    # flip de entrada: escala horizontal 0→1 com overshoot; costas da carta na 1ª metade
    u = (t - 0.02) / 0.42
    if u < 1:
        sx = abs(math.cos(math.pi * (1 - ease(u)) / 1.0)) if u > 0 else 0
        if u < 0.5:   # verso
            bk = Image.new("RGB", (CW, CH), (40, 20, 90)); db = ImageDraw.Draw(bk)
            db.rounded_rectangle((0, 0, CW - 1, CH - 1), 40, outline=VIO, width=16)
            db.ellipse((CW / 2 - 200, CH / 2 - 200, CW / 2 + 200, CH / 2 + 200), outline=VIO, width=10)
            db.text((CW / 2, CH / 2), "?", font=F("an", 260), fill=VIO, anchor="mm")
            c = bk
        w = max(2, int(CW * sx))
        c = c.resize((w, CH))
        x = CX0 + (CW - w) // 2
    else:
        x = CX0
    shadow(img, (x, CY0, x + c.width, CY0 + CH), r=40, blur=30, alpha=170)
    img.paste(c, (x, CY0), rounded_mask(c.width, CH, 40))

def brasil_bar(img, dia, t, y=1330, label=None, col=YEL):
    d = ImageDraw.Draw(img); x0, x1 = 70, W - 70
    def X(v): return x0 + (x1 - x0) * v / SCALE_MAX
    d.rounded_rectangle((x0, y, x1, y + 56), 18, fill=(20, 16, 46), outline=(80, 70, 140), width=2)
    u = ease((t - 0.5) / 1.4)
    d.rounded_rectangle((x0, y, max(x0 + 36, X(dia * u)), y + 56), 18, fill=col)
    d.text((x0 + 18, y + 28), label or f"{fmt(dia * u)} km", font=BE(40), fill=(20, 14, 40), anchor="lm")
    xb = X(BRASIL); d.line((xb, y - 26, xb, y + 82), fill=GRN, width=6)
    d.rounded_rectangle((xb - 160, y + 86, xb + 160, y + 132), 12, fill=(10, 60, 30), outline=GRN, width=3)
    d.text((xb, y + 109), "LARGURA DO BRASIL 4.319 km", font=BE(34), fill=(200, 255, 210), anchor="mm")

def item_scene(k):
    r, nome, dono, dia, ph, poder, st, key = B[k - 1]
    def fn(t, Dk):
        img = bgimg(t); album(img, r, t)
        place_card(img, card(r, nome, dono, dia, ph, poder, t, Dk), t)
        brasil_bar(img, dia, t)
        if st:
            tk = WD.time_of(k, key, Dk * 0.55)
            stamp(img, st, W / 2 + (60 if k % 2 else -60), 930, 78, -6 if k % 2 else 5, RED if r > 1 else YEL, (t - tk + 0.05) / 0.25)
        WD.caption(img, k, t, 1640, 92)
        return img
    return fn

def intro(t, Dk):
    k = 0; img = bgimg(t, 14); d = ImageDraw.Draw(img)
    # Mercúrio (PLANETA) pequeno × lua misteriosa maior
    tm = WD.time_of(k, "maior", 0.6); tp = WD.time_of(k, "planeta", 1.4)
    u1 = back((t - 0.0) / 0.35); u2 = back((t - tp + 0.15) / 0.35)
    if u1 > 0.02:
        dm = int(400 * u1); ph, m = disc("m01", dm)
        sil = Image.new("RGB", (dm, dm), (30, 24, 70)); img.paste(sil, (int(330 - dm / 2), int(720 - dm / 2)), m)
        d = ImageDraw.Draw(img); d.ellipse((330 - dm / 2, 720 - dm / 2, 330 + dm / 2, 720 + dm / 2), outline=VIO, width=6)
        d.text((330, 720), "?", font=F("an", int(200 * u1)), fill=VIO, anchor="mm")
        d.text((330, 980), "LUA", font=F("an", 90), fill=CY, anchor="mm", stroke_width=5, stroke_fill=BLACK)
    if u2 > 0.02:
        dm = int(400 * 4879 / 5268 * u2); ph, m = disc("merc", dm); img.paste(ph, (int(790 - dm / 2), int(720 - dm / 2)), m)
        d = ImageDraw.Draw(img); d.text((790, 980), "PLANETA", font=F("an", 90), fill=RED, anchor="mm", stroke_width=5, stroke_fill=BLACK)
    if t > tp + 0.3:
        d.text((560, 720), ">", font=F("an", 200), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    d.text((W / 2, 230), "TEM LUA MAIOR", font=F("an", 120), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    d.text((W / 2, 360), "QUE PLANETA?!", font=F("an", 120), fill=YEL, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    # 10 luas surgindo em fila
    tl = WD.time_of(k, "dez", 3.6)
    for i in range(10):
        u = back((t - tl - i * 0.07) / 0.3)
        if u <= 0.02: continue
        kk = B[i][4]; dd = int(80 * u); ph, m = disc(kk, dd)
        cx = 80 + i * 102; img.paste(ph, (int(cx - dd / 2), int(1200 - dd / 2)), m)
    if t > tl:
        stamp(img, "TOP 10 MAIORES LUAS", W / 2, 1360, 92, -3, CY, (t - tl + 0.05) / 0.25)
    tn = WD.time_of(k, "pódio", 2.6)
    if t > tn - 0.05 and t < tl:
        stamp(img, "A NOSSA NEM TÁ NO PÓDIO", W / 2, 1360, 70, 3, RED, (t - tn + 0.05) / 0.25)
    WD.caption(img, k, t, 1640, 96)
    return img

def twist(t, Dk):
    k = 11; img = bgimg(t, 6); d = ImageDraw.Draw(img)
    d.text((W / 2, 150), "A VIRADA", font=F("an", 110), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    base = 980; S = 180 / 5268   # px por km (raio)
    items = [("merc", "MERCÚRIO", "PLANETA", MERC, RED, 0.2), ("m02", "TITÃ", "LUA", 5150, CY, WD.time_of(k, "titã", 5.0) - 0.4),
             ("m01", "GANIMEDES", "LUA", 5268, YEL, WD.time_of(k, "ganimedes", 4.6) - 0.4)]
    xs = [205, 540, 875]
    for (kk, nm, tipo, dia, col, t0), cx in zip(items, xs):
        u = back((t - t0) / 0.4)
        if u <= 0.02: continue
        dd = int(2 * S * dia * 0.92 * u); ph, m = disc(kk, dd)
        img.paste(ph, (int(cx - dd / 2), int(base - dd)), m)
        d = ImageDraw.Draw(img)
        d.text((cx, base + 50), nm, font=F("an", 64 if len(nm) < 9 else 54), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=BLACK)
        d.text((cx, base + 110), f"{fmt(dia)} km", font=BE(56), fill=col, anchor="mm")
        d.rounded_rectangle((cx - 90, base + 145, cx + 90, base + 195), 14, fill=col)
        d.text((cx, base + 170), tipo, font=BE(42), fill=(20, 14, 40), anchor="mm")
    # linha do tamanho de Mercúrio atravessando
    tl = WD.time_of(k, "maiores", 5.5)
    if t > tl - 0.3:
        y = base - 2 * S * MERC * 0.92; a = ease((t - tl + 0.3) / 0.4)
        x0 = 90; x1 = x0 + (W - 180) * a
        for x in range(int(x0), int(x1), 30): d.line((x, y, min(x1, x + 16), y), fill=RED, width=5)
        d.text((W - 90, y - 26), "ALTURA DE MERCÚRIO", font=BE(34), fill=RED, anchor="rm")
        stamp(img, "LUAS MAIORES QUE UM PLANETA!", W / 2, 1410, 70, -3, YEL, (t - tl + 0.05) / 0.25)
    WD.caption(img, k, t, 1640, 92)
    return img

def cta(t, Dk):
    k = 12; img = bgimg(t, 10); d = ImageDraw.Draw(img)
    d.text((W / 2, 170), "GANIMEDES DEVIA", font=F("an", 104), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    d.text((W / 2, 290), "VIRAR PLANETA?", font=F("an", 104), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    m = moon("m01", 620); paste_light(img, m.rotate(-t * 4, resample=Image.BICUBIC), (W - 620) / 2, 360)
    d = ImageDraw.Draw(img)
    tc = WD.time_of(k, "sim", 2.0)
    for i, (txt, col, x) in enumerate((("SIM", GRN, 290), ("NÃO", RED, 790))):
        u = back((t - tc + 0.1 - i * 0.12) / 0.3)
        if u <= 0.02: continue
        w = 400 * u; h = 170 * u
        d.rounded_rectangle((x - w / 2, 1100 - h / 2, x + w / 2, 1100 + h / 2), 30, fill=col, outline=WHITE, width=6)
        d.text((x, 1100), txt, font=F("an", int(120 * u)), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=BLACK)
    d.text((W / 2, 1270), "COMENTA AÍ", font=F("an", 72), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=BLACK)
    if t > WD.time_of(k, "segue", 3.6):
        d.text((W / 2, 1380), "SEGUE O @RANKEADOBR", font=F("an", 70), fill=CY, anchor="mm", stroke_width=5, stroke_fill=BLACK)
    d.text((W / 2, 1860), "Fotos: NASA/JPL, Kevin M. Gill, USGS e outros · Wikimedia Commons (créditos na descrição)", font=IN(20), fill=(170, 170, 200), anchor="mm")
    d.text((W / 2, 1890), "\"Floating Cities\" Kevin MacLeod (incompetech.com) · CC BY 4.0", font=IN(20), fill=(170, 170, 200), anchor="mm")
    WD.caption(img, k, t, 1640, 92)
    return img

def scene(k):
    if k == 0: return intro
    if k == 11: return twist
    if k == 12: return cta
    return item_scene(k)

def stills(durs):
    out = []
    for k in range(13):
        for tt in (0.05, 0.3, durs[k] * 0.6, durs[k] - 0.1): out.append((k, tt))
    return out

if __name__ == "__main__":
    main(scene, D + "durs.json", 13, D + "sc", stills)
