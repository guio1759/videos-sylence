import sys, json, math, random, os
sys.path.insert(0, "/home/claude/vs/rankeado/toolkit")
from rkcommon import *

# Estilo NATAL: PRESENTE + PISCA-PISCA + RÉGUA EM ESCALA (REDENTÔMETRO).
# Noite de Natal com luzes desfocadas e brilhos caindo; no topo um pisca-pisca de 10 lâmpadas que acendem
# a cada posição; cada estátua chega numa CAIXA DE PRESENTE: a tampa voa e o cartão de Natal com a foto sobe;
# embaixo a régua 0–60 m com a silhueta da estátua crescendo em escala ao lado do Redentor (fantasma, 38 m)
# e de um prédio (1 andar = 3 m), metros contando e selo "+X m QUE O REDENTOR". Nº 1 = presente e cartão DOURADOS.
D = "/home/claude/rk32/"
WD = Words(D)
def BE(sz): return ImageFont.truetype(FD + "BebasNeue-Regular.ttf", max(8, int(sz)))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))
def CV(sz): return ImageFont.truetype(FD + "Caveat-Bold.ttf", max(8, int(sz)))
META = json.load(open(D + "fotos/meta.json"))
BRG = json.load(open(D + "geo/br.geojson"))
NIGHT = (8, 22, 30); NIGHT2 = (16, 44, 40); RED = (206, 30, 40); RED2 = (150, 14, 24); GREEN = (22, 120, 60)
YEL = (255, 214, 60); GOLDC = (236, 186, 46); GOLD2 = (160, 110, 10); CREAM = (252, 246, 232); SNOW = (235, 245, 255)
REDM = 38.0
# rank, chave, nome, local, altura total (m), pedestal (m), tipo, legenda da foto, palavra do nº, selo extra, palavra do selo
A = [
 (10, "cristoluz", "CRISTO LUZ", "BALNEÁRIO CAMBORIÚ · SC", 33.0, 0, "cristo", "Cristo Luz, Balneário Camboriú", "três", "À NOITE ELE ACENDE!", "acende!"),
 (9, "buda", "BUDA GIGANTE", "IBIRAÇU · ES", 35.0, 0, "buda", "Buda de Ibiraçu", "trinta", "ESTÁTUA BUDISTA", "buda"),
 (8, "colatina", "CRISTO REI", "COLATINA · ES", 35.5, 15.5, "cristo", "", "trinta", None, None),
 (7, "freibruno", "FREI BRUNO", "JOAÇABA · SC", 37.0, 3, "frei", "Monumento a Frei Bruno, Joaçaba", "trinta", None, None),
 (6, "redentor", "CRISTO REDENTOR", "RIO DE JANEIRO · RJ", 38.0, 8, "cristo", "Cristo Redentor, Rio de Janeiro", "trinta", "SÓ EM 6º!", "sexto!"),
 (5, "eloi", "CRISTO DE ELÓI MENDES", "ELÓI MENDES · MG", 39.5, 8, "cristo", "", "trinta", None, None),
 (4, "protetor", "CRISTO PROTETOR", "ENCANTADO · RS", 43.5, 6, "cristo", "Cristo Protetor, Encantado", "quarenta", "BRAÇOS MAIS ABERTOS QUE O REDENTOR", "braços"),
 (3, "aparecida", "NOSSA SENHORA APARECIDA", "APARECIDA · SP", 50.0, 4, "santa", "", "cinquenta", "TODA DE AÇO INOX", "aço"),
 (2, "crato", "NOSSA SENHORA DE FÁTIMA", "CRATO · CE", 54.0, 6, "santa", "", "cinquenta", "INAUGURADA EM 2025", "inaugurada"),
 (1, "santarita", "SANTA RITA DE CÁSSIA", "SANTA CRUZ · RN", 56.0, 14, "santa", "Santa Rita de Cássia, Santa Cruz (RN)", "cinquenta", "QUASE 1,5 REDENTOR!", "redentor"),
]
def fmtm(v):
    s = f"{v:.1f}".replace(".", ",")
    return s[:-2] if s.endswith(",0") else s
def has_photo(k): return os.path.exists(D + f"fotos/{k}.jpg") and k in META
def cred(k):
    m = META.get(k, {}); a = (m.get("artist", "") or "?").replace("©", "").strip()
    if not a or "não foi fornecido" in a: a = "autor no Commons"
    return f"foto: {a[:40]} · {m.get('license', '').strip()}"

# ---------- fundo: noite de Natal ----------
_bg = None
def bgbase():
    global _bg
    if _bg is None:
        import numpy as np
        yy = np.linspace(0, 1, H)[:, None, None]
        base = np.array(NIGHT, float) * (1 - yy) + np.array(NIGHT2, float) * yy
        base = np.broadcast_to(base, (H, W, 3)).copy()
        img = Image.fromarray(base.clip(0, 255).astype("uint8"))
        lay = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(lay)
        r = random.Random(25)
        cols = [RED, GOLDC, GREEN, (60, 120, 220), (255, 140, 40)]
        for i in range(46):
            x, y, rr = r.uniform(0, W), r.uniform(0, H), r.uniform(18, 70)
            c = r.choice(cols); a = r.uniform(0.18, 0.45)
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=tuple(int(v * a) for v in c))
        lay = lay.filter(ImageFilter.GaussianBlur(14))
        img = ImageChops.add(img, lay)
        _bg = img
    return _bg
FLK = [(random.Random(i).uniform(0, W), random.Random(i + 99).uniform(0, H), random.Random(i + 7).uniform(1.5, 4.5), random.Random(i + 3).uniform(30, 90)) for i in range(70)]
def bg(t):
    img = bgbase().copy(); d = ImageDraw.Draw(img)
    for x0, y0, r, sp in FLK:
        y = (y0 + t * sp) % H; x = x0 + 14 * math.sin(t * 0.8 + y0)
        d.ellipse((x - r, y - r, x + r, y + r), fill=SNOW)
    return img

# ---------- cabeçalho com pisca-pisca ----------
BULB = [RED, GOLDC, GREEN, (60, 130, 230), (255, 120, 40)] * 2
def header(img, t, done):
    d = ImageDraw.Draw(img)
    d.text((W / 2, 64), "AS 10 MAIORES ESTÁTUAS RELIGIOSAS", font=F("an", 62), fill=CREAM, anchor="mm")
    d.text((W / 2, 120), "DO BRASIL  ·  ALTURA TOTAL, COM A BASE", font=BE(40), fill=YEL, anchor="mm")
    pts = [(70 + i * 104, 176 + 26 * math.sin(i * 0.9 + 0.6) ** 2) for i in range(10)]
    xs = [p[0] for p in pts]
    # fio
    for i in range(9):
        x0, y0 = pts[i]; x1, y1 = pts[i + 1]
        cx, cy = (x0 + x1) / 2, max(y0, y1) + 18
        prev = None
        for s in range(11):
            u = s / 10; x = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx + u * u * x1; y = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy + u * u * y1
            if prev: d.line((prev[0], prev[1], x, y), fill=(30, 70, 40), width=4)
            prev = (x, y)
    for i, (x, y) in enumerate(pts):
        rk = 10 - i; on = rk in done
        c = (GOLDC if rk == 1 else BULB[i]) if on else (70, 80, 84)
        if on:
            tw = 0.75 + 0.25 * math.sin(t * 6 + i * 1.7)
            g = Image.new("RGBA", (120, 120), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((20, 20, 100, 100), fill=c + (int(120 * tw),))
            g = g.filter(ImageFilter.GaussianBlur(14)); img.paste(g, (int(x - 60), int(y + 24 - 60)), g)
        d.rectangle((x - 8, y, x + 8, y + 12), fill=(150, 150, 150))
        d.ellipse((x - 17, y + 8, x + 17, y + 52), fill=c, outline=(20, 20, 20), width=2)
        d.text((x, y + 31), str(rk), font=BE(26), fill=((40, 20, 0) if on else (150, 160, 160)), anchor="mm")

# ---------- silhuetas ----------
_sil = {}
def silhouette(kind, hpx, ped_frac, col, ped_col=None):
    k = (kind, hpx, ped_frac, col, ped_col)
    if k in _sil: return _sil[k]
    hpx = max(4, int(hpx)); w = int(hpx * 1.05) + 8
    im = Image.new("RGBA", (w, hpx + 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = w / 2; ph = hpx * ped_frac; sh = hpx - ph; top = 0; bot = hpx
    pc = (ped_col or tuple(int(v * 0.7) for v in col)) + (255,); c = col + (255,)
    if ph > 0: d.rectangle((cx - sh * 0.16, bot - ph, cx + sh * 0.16, bot), fill=pc)
    sb = bot - ph  # base da estátua
    if kind == "cristo":
        hr = sh * 0.06
        d.ellipse((cx - hr, top, cx + hr, top + 2 * hr), fill=c)
        d.polygon([(cx - sh * 0.09, top + 2 * hr), (cx + sh * 0.09, top + 2 * hr), (cx + sh * 0.13, sb), (cx - sh * 0.13, sb)], fill=c)
        d.polygon([(cx - sh * 0.47, top + 2.4 * hr), (cx + sh * 0.47, top + 2.4 * hr), (cx + sh * 0.47, top + 3.6 * hr), (cx + sh * 0.1, top + 4.6 * hr), (cx - sh * 0.1, top + 4.6 * hr), (cx - sh * 0.47, top + 3.6 * hr)], fill=c)
    elif kind == "santa":
        hr = sh * 0.065
        d.ellipse((cx - hr * 1.9, top, cx + hr * 1.9, top + hr * 1.6), outline=c, width=max(2, int(hr * 0.25)))
        d.ellipse((cx - hr, top + hr * 0.7, cx + hr, top + hr * 2.7), fill=c)
        d.polygon([(cx - sh * 0.1, top + hr * 2.6), (cx + sh * 0.1, top + hr * 2.6), (cx + sh * 0.2, sb), (cx - sh * 0.2, sb)], fill=c)
        d.ellipse((cx - sh * 0.07, top + sh * 0.3, cx + sh * 0.07, top + sh * 0.4), fill=c)
    elif kind == "frei":
        hr = sh * 0.065
        d.ellipse((cx - hr, top + hr * 0.6, cx + hr, top + hr * 2.6), fill=c)
        d.polygon([(cx - sh * 0.11, top + hr * 2.4), (cx + sh * 0.11, top + hr * 2.4), (cx + sh * 0.17, sb), (cx - sh * 0.17, sb)], fill=c)
        d.line((cx + sh * 0.2, top, cx + sh * 0.2, sb), fill=c, width=max(2, int(sh * 0.022)))
        d.line((cx + sh * 0.12, top + sh * 0.25, cx + sh * 0.2, top + sh * 0.27), fill=c, width=max(2, int(sh * 0.03)))
    elif kind == "buda":
        hr = sh * 0.1
        d.ellipse((cx - hr, top, cx + hr, top + 2 * hr), fill=c)
        d.polygon([(cx - sh * 0.14, top + 2 * hr), (cx + sh * 0.14, top + 2 * hr), (cx + sh * 0.26, top + sh * 0.62), (cx - sh * 0.26, top + sh * 0.62)], fill=c)
        d.ellipse((cx - sh * 0.42, top + sh * 0.5, cx + sh * 0.42, top + sh * 0.8), fill=c)
        for j in range(7):
            x = cx - sh * 0.48 + j * sh * 0.16
            d.polygon([(x - sh * 0.09, sb), (x, top + sh * 0.68), (x + sh * 0.09, sb)], fill=c)
    _sil[k] = im; return im

# ---------- presente + cartão ----------
CX0, CY0, CX1, CY1 = 60, 262, 1020, 1000
BOXY = 860
_ph = {}
def photo(k, w, h):
    kk = (k, w, h)
    if kk not in _ph:
        im = Image.open(D + f"fotos/{k}.jpg").convert("RGB")
        if im.width / im.height < 1.25:   # foto vertical/quadrada: inteira sobre fundo desfocado da própria foto
            b = cover(im, w, h).filter(ImageFilter.GaussianBlur(28)); b = ImageEnhance.Brightness(b).enhance(0.6)
            f = im.copy(); f.thumbnail((w, h), Image.LANCZOS); b.paste(f, ((w - f.width) // 2, (h - f.height) // 2)); im = b
        else:
            im = cover(im, w, h, 0.5, 0.4)
        _ph[kk] = ImageEnhance.Color(im).enhance(1.08)
    return _ph[kk]

def illus(a, w, h):
    rk, key, name, loc, hm, ped, kind = a[:7]
    im = Image.new("RGB", (w, h), (12, 30, 44)); d = ImageDraw.Draw(im)
    for i in range(h):
        u = i / h; d.line((0, i, w, i), fill=mixc((20, 40, 70), (230, 140, 70), u ** 2.2))
    d.polygon([(0, h * 0.86), (w * 0.3, h * 0.78), (w * 0.62, h * 0.84), (w, h * 0.76), (w, h), (0, h)], fill=(20, 26, 30))
    s = silhouette(kind, int(h * 0.72), ped / hm, (24, 30, 36))
    im.paste(s, (int(w * 0.36 - s.width / 2), int(h * 0.84 - s.height)), s)
    d.text((w * 0.74, h * 0.36), "ILUSTRAÇÃO", font=F("an", 58), fill=CREAM, anchor="mm")
    d.text((w * 0.74, h * 0.47), "sem foto livre no Commons", font=IN(24), fill=(230, 220, 210), anchor="mm")
    d.text((w * 0.74, h * 0.53), "formato aproximado", font=IN(24), fill=(230, 220, 210), anchor="mm")
    return im

_box = {}
def gift(gold):
    if gold in _box: return _box[gold]
    w, h = 560, 260; im = Image.new("RGBA", (w, h + 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    bc = (200, 150, 30) if gold else RED; rb = (255, 240, 200) if gold else GOLDC
    d.rectangle((20, 140, w - 20, h + 140), fill=bc + (255,), outline=(60, 10, 10, 255), width=4)
    d.rectangle((w / 2 - 30, 140, w / 2 + 30, h + 140), fill=rb + (255,))
    _box[gold] = im; return im
_lid = {}
def lid(gold):
    if gold in _lid: return _lid[gold]
    w = 600; im = Image.new("RGBA", (w, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    bc = (220, 170, 40) if gold else RED2; rb = (255, 240, 200) if gold else GOLDC
    d.ellipse((w / 2 - 110, 10, w / 2 - 6, 100), outline=rb + (255,), width=18)
    d.ellipse((w / 2 + 6, 10, w / 2 + 110, 100), outline=rb + (255,), width=18)
    d.rectangle((0, 90, w, 170), fill=bc + (255,), outline=(60, 10, 10, 255), width=4)
    d.rectangle((w / 2 - 30, 90, w / 2 + 30, 170), fill=rb + (255,))
    _lid[gold] = im; return im

def card(img, t, a, t0=0.0):
    rk, key, name, loc = a[:4]; gold = rk == 1
    u = t - t0
    if u < 0: return
    bx = W // 2 - 280
    # caixa: entra caindo (0–0.25), tampa voa (0.3–0.7), caixa desce e some (0.8–1.2)
    open_t = 0.3
    by = BOXY + int(-700 * (1 - ease(u / 0.25))) + (int(900 * ease((u - 0.85) / 0.4)) if u > 0.85 else 0)
    rise = ease((u - open_t - 0.05) / 0.5)
    w, h = CX1 - CX0, CY1 - CY0
    if rise > 0:
        cy0 = int(by + 140 - (by + 140 - CY0) * rise)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        shadow(lay, (CX0, cy0, CX1, cy0 + h), r=18, blur=18, alpha=150, off=(0, 12))
        dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle((CX0, cy0, CX1, cy0 + h), 18, fill=((246, 206, 90) if gold else CREAM) + (255,))
        iw, ih = w - 32, h - 150
        if has_photo(key):
            ph = photo(key, iw, ih).copy(); dp = ImageDraw.Draw(ph)
            dp.rectangle((0, ih - 32, iw, ih), fill=(0, 0, 0)); dp.text((12, ih - 16), (a[7] + "  ·  " + cred(key)).upper(), font=IN(18), fill=(235, 235, 235), anchor="lm")
        else:
            ph = illus(a, iw, ih)
        lay.paste(ph, (CX0 + 16, cy0 + 16))
        # faixa vermelha com o nome
        nf = 70
        while dl.textlength(name, font=F("an", nf)) > 700: nf -= 4
        dl.text((CX0 + 150, cy0 + h - 84), name, font=F("an", nf), fill=((60, 30, 0) if gold else RED2) + (255,), anchor="lm")
        dl.text((CX0 + 152, cy0 + h - 30), loc, font=BE(38), fill=((90, 60, 10) if gold else (60, 70, 60)) + (255,), anchor="lm")
        dl.ellipse((CX0 + 22, cy0 + h - 128, CX0 + 132, cy0 + h - 18), fill=(RED if not gold else (180, 120, 10)) + (255,), outline=(255, 255, 255, 255), width=5)
        dl.text((CX0 + 77, cy0 + h - 72), f"{rk}º", font=F("an", 58), fill=(255, 255, 255, 255), anchor="mm")
        # recorta para parecer que sai de dentro da caixa
        if u < 0.95:
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, 0, W, by + 150), fill=255)
            lay.putalpha(ImageChops.multiply(lay.getchannel("A"), m))
        img.paste(lay, (0, 0), lay)
    if u < 1.3:
        g = gift(gold); img.paste(g, (bx, by), g)
        lu = (u - open_t) / 0.45
        if lu < 0:
            l = lid(gold); img.paste(l, (bx - 20, by + 0), l)
            ImageDraw.Draw(img).text((W / 2, by + 270), f"{rk}º", font=F("an", 110), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(60, 10, 10))
        elif lu < 1:
            l = lid(gold).rotate(-50 * lu, expand=True, resample=Image.BICUBIC)
            img.paste(l, (int(bx - 20 + 420 * lu), int(by - 560 * ease(lu) + 300 * lu * lu)), l)
            # brilhos saindo da caixa
            d = ImageDraw.Draw(img); r = random.Random(rk)
            for j in range(18):
                ang = r.uniform(-2.6, -0.5); dist = 60 + 380 * lu * r.uniform(0.5, 1)
                x = W / 2 + math.cos(ang) * dist; y = by + 140 + math.sin(ang) * dist; s = 10 * (1 - lu) + 3
                d.polygon([(x, y - s), (x + s * 0.3, y), (x, y + s), (x - s * 0.3, y)], fill=YEL); d.polygon([(x - s, y), (x, y + s * 0.3), (x + s, y), (x, y - s * 0.3)], fill=YEL)

def tag(img, t, t0, txt, cx=540, cy=1010, col=RED, sz=62, ang=-3, bgc=(255, 252, 240)):
    if t < t0: return
    u = (t - t0) / 0.2; s = 1 + 1.0 * (1 - ease(u)) if u < 1 else 1
    f = F("an", sz); tw = ImageDraw.Draw(img).textlength(txt, font=f)
    while tw > 930: sz -= 4; f = F("an", sz); tw = ImageDraw.Draw(img).textlength(txt, font=f)
    lay = Image.new("RGBA", (int(tw + 70), sz + 56), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((5, 5, lay.width - 5, lay.height - 5), 12, outline=col + (255,), width=8, fill=bgc + (245,))
    dl.text((lay.width / 2, lay.height / 2), txt, font=f, fill=col + (255,), anchor="mm")
    lay = lay.rotate(ang, expand=True, resample=Image.BICUBIC)
    if s != 1: lay = lay.resize((int(lay.width * s), int(lay.height * s)), Image.BICUBIC)
    img.paste(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)), lay)

# ---------- régua em escala ----------
QY0, QY1 = 1030, 1690
GY = 1610; PXM = 8.6   # chão e px por metro (60 m = 516 px)
def ruler(img, t, a, t_grow, gold=False, prev=None):
    rk, key, name, loc, hm, ped, kind = a[:7]
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((40, QY0, 1040, QY1), 26, fill=(10, 22, 28), outline=(GOLDC if gold else (60, 110, 90)), width=4)
    d.text((80, QY0 + 36), "TAMANHO REAL · MESMA ESCALA", font=BE(38), fill=(170, 210, 190), anchor="lm")
    for m in range(0, 61, 10):
        y = GY - m * PXM
        d.line((110, y, 1000, y), fill=(34, 56, 60), width=2)
        d.text((100, y), f"{m} m", font=IN(20), fill=(140, 170, 160), anchor="rm")
    d.line((110, GY, 1000, GY), fill=(120, 150, 140), width=4)
    # prédio: 1 andar = 3 m, cresce junto
    u = ease((t - t_grow) / 0.9) if t > t_grow else 0
    cur = hm * u
    fl = int(cur / 3)
    bx0, bx1 = 150, 250
    for i in range(fl):
        y1 = GY - i * 3 * PXM; y0 = y1 - 3 * PXM + 2
        d.rectangle((bx0, y0, bx1, y1), fill=(60, 74, 90))
        for wx in (162, 190, 218): d.rectangle((wx, y0 + 6, wx + 18, y1 - 8), fill=(250, 220, 120) if (i + wx) % 3 else (90, 110, 130))
    if fl: d.text(((bx0 + bx1) / 2, GY - fl * 3 * PXM - 22), f"{fl} ANDARES", font=BE(26), fill=(200, 210, 220), anchor="mm")
    # Redentor fantasma (38 m) + linha
    if key != "redentor":
        rs = silhouette("cristo", REDM * PXM, 8 / 38, (120, 130, 140))
        img.paste(rs, (int(400 - rs.width / 2), int(GY - rs.height)), rs)
        d.text((400, GY + 28), "REDENTOR 38 m", font=BE(28), fill=(160, 170, 180), anchor="mm")
    yr = GY - REDM * PXM
    for x in range(110, 1000, 26): d.line((x, yr, x + 13, yr), fill=(220, 90, 90), width=3)
    d.text((270, yr - 16), "LINHA DO REDENTOR", font=BE(24), fill=(230, 120, 120), anchor="lm")
    # estátua da vez crescendo
    if u > 0:
        col = (250, 210, 80) if gold else ((255, 255, 255) if key != "redentor" else (255, 236, 180))
        s = silhouette(kind, max(4, int(cur * PXM)), ped / hm, col)
        img.paste(s, (int(650 - s.width / 2), int(GY - s.height)), s)
        d.text((650, GY + 28), name.split(" DE ")[0] if len(name) > 18 else name, font=BE(28), fill=(GOLDC if gold else WHITE), anchor="mm")
        d.text((880, QY0 + 140), f"{fmtm(cur)} m", font=F("an", 92), fill=(GOLDC if gold else WHITE), anchor="mm")
        d.text((880, QY0 + 205), "ALTURA TOTAL", font=BE(30), fill=(170, 200, 190), anchor="mm")
        if u >= 1 and key != "redentor":
            dv = hm - REDM
            txt = (f"+{fmtm(dv)} m QUE O REDENTOR" if dv > 0 else f"{fmtm(-dv)} m MENOR QUE O REDENTOR")
            c = (60, 200, 110) if dv > 0 else (230, 120, 120)
            d.rounded_rectangle((660, QY0 + 236, 1020, QY0 + 290), 12, fill=(10, 22, 28), outline=c, width=4)
            ff = BE(32 if len(txt) < 24 else 27)
            d.text((840, QY0 + 263), txt, font=ff, fill=c, anchor="mm")

CAPY = 1770
def footer(img, txt="Alturas totais (com base) segundo Metrópoles, Gazeta do Povo, Diário do Nordeste e Wikipedia"):
    ImageDraw.Draw(img).text((W / 2, 1880), txt, font=IN(19), fill=(170, 190, 190), anchor="mm")

def scene(k):
    if k == 0: return s_hook
    if k == 11: return s_twist
    if k == 12: return s_cta
    a = A[k - 1]; rk = a[0]; gold = rk == 1
    def fn(t, Dd):
        img = bg(t); done = {x[0] for x in A[:k - 1]}
        header(img, t, done | ({rk} if t > 0.35 else set()))
        tg = WD.time_of(k, a[8], 1.6) - 0.15
        ruler(img, t, a, tg, gold)
        card(img, t, a)
        if a[9]:
            te = WD.time_of(k, a[10], Dd - 1.2) - 0.08
            tag(img, t, te, a[9], cx=540, cy=372, col=((30, 120, 60) if rk != 6 else RED), sz=58, ang=3)
        footer(img)
        WD.caption(img, k, t, CAPY); return img
    return fn

def s_hook(t, Dd):
    img = bg(t); header(img, t, set())
    a = A[4]
    card(img, t + 2.0, a)   # já aberto
    d = ImageDraw.Draw(img)
    tn = WD.time_of(0, "não", 1.4) - 0.05; tp = WD.time_of(0, "pódio!", 3.4) - 0.1
    tag(img, t, 0.05, "FELIZ NATAL!", cx=540, cy=300, col=(30, 120, 60), sz=74, ang=-4)
    if t > tn:
        u = min(1, (t - tn) / 0.2); L = 300 * u
        for s in (1, -1): d.line((540 - L, 620 - L * s, 540 + L, 620 + L * s), fill=RED, width=26)
    # pódio com ?
    d.rounded_rectangle((40, QY0, 1040, QY1), 26, fill=(10, 22, 28), outline=(60, 110, 90), width=4)
    hs = {2: 200, 1: 290, 3: 140}; xs = {2: 300, 1: 540, 3: 780}
    for p in (2, 1, 3):
        ti = {1: 0.2, 2: 0.1, 3: 0.0}[p] - 0.3
        if t < ti: continue
        e = ease((t - ti) / 0.35); h = hs[p] * e
        c = {1: GOLDC, 2: (200, 205, 210), 3: (205, 130, 60)}[p]
        d.rectangle((xs[p] - 110, GY - h, xs[p] + 110, GY), fill=c, outline=WHITE, width=4)
        d.text((xs[p], GY - h + 50), f"{p}º", font=F("an", 60), fill=(40, 30, 10), anchor="mm")
        if e > 0.9: d.text((xs[p], GY - h - 90), "?", font=F("an", 140), fill=CREAM, anchor="mm", stroke_width=6, stroke_fill=(10, 22, 28))
    rs = silhouette("cristo", 210, 8 / 38, (150, 160, 170))
    if t > tp:
        u = min(1, (t - tp) / 0.4)
        img.paste(rs, (int(950 - rs.width / 2 + 20 * u), int(GY - rs.height)), rs)
        tag(img, t, tp, "NEM NO PÓDIO!", cx=540, cy=QY0 + 90, col=RED, sz=80, ang=-3)
    footer(img)
    WD.caption(img, 0, t, CAPY); return img

# mapa
def pj(lon, lat): return lon * math.cos(math.radians(-14)) * 111.32, -lat * 110.57
_mp = {}
def br_map(w, h, hi):
    k = (w, h, tuple(hi))
    if k in _mp: return _mp[k]
    polys = []
    for ft in BRG["features"]:
        g = ft["geometry"]; ps = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for p in ps: polys.append((ft["properties"]["sigla"], [pj(x, y) for x, y in p[0]]))
    xs = [x for _, P in polys for x, _ in P]; ys = [y for _, P in polys for _, y in P]
    s = min((w - 20) / (max(xs) - min(xs)), (h - 20) / (max(ys) - min(ys)))
    ox = (w - (max(xs) - min(xs)) * s) / 2 - min(xs) * s; oy = (h - (max(ys) - min(ys)) * s) / 2 - min(ys) * s
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for sg, P in polys:
        d.polygon([(x * s + ox, y * s + oy) for x, y in P], fill=((236, 186, 46, 255) if sg in hi else (40, 80, 70, 255)), outline=(120, 170, 150, 255))
    _mp[k] = (im, s, ox, oy); return _mp[k]

def s_twist(t, Dd):
    img = bg(t); header(img, t, set(range(1, 11)))
    d = ImageDraw.Draw(img)
    tn = WD.time_of(11, "nordeste", 0.5) - 0.1; tc = WD.time_of(11, "ceará", 2.2) - 0.1
    hi = ["RN", "CE"] if t > tn else []
    m, s, ox, oy = br_map(820, 860, hi)
    img.paste(m, (130, 250), m)
    def xy(lon, lat):
        x, y = pj(lon, lat); return 130 + x * s + ox, 250 + y * s + oy
    for (lon, lat, lab, rk, ti) in ((-36.02, -6.24, "1º SANTA RITA · 56 m", 1, tn), (-39.38, -7.24, "2º FÁTIMA · 54 m", 2, tn + 0.35)):
        if t < ti: continue
        x, y = xy(lon, lat)
        for j in range(3):
            ph = (t * 1.1 + j / 3) % 1; rr = 12 + 70 * ph
            d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=mixc(GOLDC, NIGHT, ph), width=4)
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=RED, outline=WHITE, width=4)
        tag(img, t, ti, lab, cx=x - 330 if rk == 1 else x - 300, cy=y - 120 + (rk - 1) * 260, col=GOLD2, sz=46, ang=0)
    tag(img, t, tn, "AS 2 MAIORES SÃO DO NORDESTE!", cx=540, cy=1180, col=RED, sz=64, ang=-3)
    if t > tc:
        tag(img, t, tc, "CEARÁ: PELO MENOS 8 SANTOS GIGANTES", cx=540, cy=1330, col=(30, 120, 60), sz=54, ang=2)
        for i in range(8):
            ti = tc + 0.25 + i * 0.1
            if t < ti: continue
            hh = [27, 23.7, 30, 15, 11, 23, 26, 54][i]
            sil = silhouette(["frei", "santa", "frei", "santa", "santa", "santa", "frei", "santa"][i], int(hh * 6.5), 0.08, (250, 230, 170))
            x = 120 + i * 120; img.paste(sil, (int(x - sil.width / 2), int(1720 - sil.height - 60)), sil)
    footer(img, "Ceará: Diário do Nordeste (13/11/2025) · Padre Cícero, Canindé, Barbalha, Caucaia, Crato e outros")
    WD.caption(img, 11, t, CAPY); return img

def s_cta(t, Dd):
    img = bg(t); header(img, t, set(range(1, 11)))
    d = ImageDraw.Draw(img)
    ta = WD.time_of(12, "redentor", 2.0) - 0.1; tb = WD.time_of(12, "rita?", 2.6) - 0.1
    for i, (key, lab, ti, lt) in enumerate((("redentor", "CRISTO REDENTOR", ta, "A"), ("santarita", "SANTA RITA", tb, "B"))):
        if t < min(ti, 0.1 + i * 0.15): continue
        u = back(min(1, (t - min(ti, 0.1 + i * 0.15)) / 0.35)); x0 = 60 + i * 500; w = 460
        ph = photo(key, w - 20, 640)
        sc = max(0.05, u)
        card_im = Image.new("RGB", (w, 760), (246, 206, 90) if i else CREAM); card_im.paste(ph, (10, 10))
        dc = ImageDraw.Draw(card_im); dc.text((w / 2, 705), lab, font=F("an", 56), fill=(RED2 if not i else (60, 30, 0)), anchor="mm")
        if sc < 1: card_im = card_im.resize((max(1, int(w * sc)), max(1, int(760 * sc))))
        img.paste(card_im, (int(x0 + w / 2 - card_im.width / 2), int(260 + 380 - card_im.height / 2)))
        if t > ti:
            d.ellipse((x0 + w / 2 - 60, 196, x0 + w / 2 + 60, 316), fill=(RED if not i else GOLD2), outline=WHITE, width=6)
            d.text((x0 + w / 2, 256), lt, font=F("an", 80), fill=WHITE, anchor="mm")
    d.text((540, 1110), "QUAL VOCÊ QUERIA VISITAR?", font=F("an", 70), fill=CREAM, anchor="mm")
    tc = WD.time_of(12, "comenta", 3.0) - 0.1
    tag(img, t, tc, "COMENTA A OU B", cx=540, cy=1230, col=RED, sz=70, ang=-2)
    tf = WD.time_of(12, "natal", 3.8) - 0.1
    if t > tf:
        u = back((t - tf) / 0.3); w = 440 * max(0.05, u)
        d.rounded_rectangle((540 - w, 1340, 540 + w, 1470), 30, fill=RED, outline=GOLDC, width=8)
        if u > 0.6: d.text((540, 1405), "FELIZ NATAL!", font=F("an", 84), fill=WHITE, anchor="mm")
        if u > 0.6: d.text((540, 1530), "SEGUE O RANKEADO BR", font=F("an", 60), fill=YEL, anchor="mm")
    d.text((W / 2, 1852), "Fontes: Metrópoles, Gazeta do Povo, Diário do Nordeste, UAI, SBT News, Wikipedia", font=IN(19), fill=(170, 190, 190), anchor="mm")
    d.text((W / 2, 1880), "Fotos: Wikimedia Commons (autores e licenças na descrição) · sem foto livre = ilustração", font=IN(19), fill=(170, 190, 190), anchor="mm")
    WD.caption(img, 12, t, CAPY); return img

def stills(durs):
    out = [(k, durs[k] * 0.85) for k in range(13)]
    out += [(0, 0.0), (0, 0.5), (0, 1.0), (1, 0.2), (1, 0.45), (1, 0.7), (1, 1.2), (6, 2.5), (10, 1.0), (10, 3.5), (11, 2.5)]
    return out
if __name__ == "__main__":
    os.makedirs(D + "rev", exist_ok=True)
    main(scene, D + "durs.json", 13, (D + "rev/st" if sys.argv[1] == "stills" else D + "sc"), stills)
