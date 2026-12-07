import sys, json, math, random
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo VISTO DO ESPAÇO / SCANNER DE SATÉLITE: céu estrelado, visor de satélite com cantoneiras,
# retícula travando no lago, linha de varredura, fotos reais da NASA (ISS/MODIS), painel de dados
# com ÁREA (barra vs Cáspio) e PROFUNDIDADE (barra vs Baikal). Virada: Huron + Michigan = 1 lago.
D = "/home/claude/rk14/"
WD = Words(D)
AF = "/home/claude/videos-sylence/assets/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))

META = json.load(open(D + "fotos/meta.json"))
def cred(k):
    m = META[k]; l = m["license"]
    l = "domínio público" if "public" in l.lower() else l
    if "ESA" in m["file"]: return "Foto: ESA / Copernicus Sentinel · CC BY-SA 3.0 IGO"
    a = (m["artist"] or "NASA").split(",")[0]
    if len(a) > 26 or "NASA" in a: a = "NASA"
    else: a += " / NASA"
    return f"Foto: {a} · {l}"

CY = (70, 230, 255); AMB = (255, 176, 40); RED = (255, 70, 70); NAVY = (6, 12, 30); PAN = (12, 24, 52)
# rank, nome, países, área km², prof. máx m, foto, carimbo, palavra-chave do carimbo
B = [
 (10, "GRANDE LAGO DO ESCRAVO", "CANADÁ", 27200, 614, "l10", "614 m DE FUNDO", "seiscentos"),
 (9, "LAGO MALAWI", "MALAWI · MOÇAMBIQUE · TANZÂNIA", 29600, 706, "l09", "RECORDE DE PEIXES", "peixe"),
 (8, "GRANDE LAGO DO URSO", "CANADÁ", 31153, 446, "l08", "100% CANADÁ", "inteirinho"),
 (7, "LAGO BAIKAL", "RÚSSIA", 31722, 1642, "l07", "O MAIS FUNDO DO MUNDO", "fundo"),
 (6, "LAGO TANGANICA", "TANZÂNIA · RD CONGO · BURUNDI · ZÂMBIA", 32900, 1470, "l06", "673 KM DE COMPRIMENTO", "comprido"),
 (5, "LAGO MICHIGAN", "ESTADOS UNIDOS", 57800, 282, "l05", "100% EUA", "todinho"),
 (4, "LAGO HURON", "CANADÁ · ESTADOS UNIDOS", 59570, 229, "l04", "GUARDA ESSE NOME!", "guarda"),
 (3, "LAGO VITÓRIA", "TANZÂNIA · UGANDA · QUÊNIA", 59940, 81, "l03", "AQUI NASCE O NILO", "nilo"),
 (2, "LAGO SUPERIOR", "CANADÁ · ESTADOS UNIDOS", 82100, 406, "l02", "MAIOR DE ÁGUA DOCE?", "papel"),
]
CASP = 371000; BAIK = 1642

def fmt(v): return f"{int(round(v)):,}".replace(",", ".")

_bg = None
def bg(t, k):
    global _bg
    if _bg is None:
        img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
        for y in range(H):
            u = y / H; d.line((0, y, W, y), fill=mixc((4, 8, 22), (10, 26, 60), u))
        rnd = random.Random(7)
        for i in range(420):
            x = rnd.uniform(0, W); y = rnd.uniform(0, H); r = rnd.choice([1, 1, 1, 2, 2, 3])
            c = rnd.randint(120, 255); d.ellipse((x - r, y - r, x + r, y + r), fill=(c, c, min(255, c + 20)))
        # brilho da Terra embaixo
        gl = Image.new("L", (W, H), 0); dg = ImageDraw.Draw(gl)
        dg.ellipse((-700, H - 260, W + 700, H + 1900), fill=200); gl = gl.filter(ImageFilter.GaussianBlur(60))
        img = Image.composite(Image.new("RGB", (W, H), (30, 90, 170)), img, gl.point(lambda v: int(v * 0.55)))
        _bg = img
    img = _bg.copy()
    return img

def pills(img, rank):
    d = ImageDraw.Draw(img); x0 = 60; w = (W - 120) / 10
    for i, r in enumerate(range(10, 0, -1)):
        x = x0 + i * w; on = r == rank; done = r > rank
        c = AMB if on else ((22, 70, 110) if done else (16, 26, 50))
        d.rounded_rectangle((x + 5, 60, x + w - 5, 104), 10, fill=c, outline=CY if (on or done) else (50, 70, 110), width=2)
        d.text((x + w / 2, 82), str(r), font=BE(34), fill=NAVY if on else (WHITE if done else (90, 110, 150)), anchor="mm")

def blurfill(im, w, h):
    b = cover(im, w, h).filter(ImageFilter.GaussianBlur(28))
    b = ImageEnhance.Brightness(b).enhance(0.55)
    s = min(w / im.width, h / im.height); nw, nh = int(im.width * s), int(im.height * s)
    b.paste(im.resize((nw, nh), Image.LANCZOS), ((w - nw) // 2, (h - nh) // 2)); return b

_ph = {}
def photo(k, w, h):
    key = (k, w, h)
    if key not in _ph: _ph[key] = blurfill(Image.open(D + f"fotos/{k}.jpg").convert("RGB"), w, h)
    return _ph[key]

def viewer(img, k, t, Dk, x0, y0, w, h, label=None, blur=0, lock=True, z0=1.18):
    big = photo(k, w, h)
    z = z0 - (z0 - 1.0) * ease(t / 0.9) + 0.03 * t / max(Dk, 0.1)
    cw, ch = int(w / z), int(h / z); ox, oy = (w - cw) // 2, (h - ch) // 2
    v = big.crop((ox, oy, ox + cw, oy + ch)).resize((w, h))
    if blur: v = v.filter(ImageFilter.GaussianBlur(blur))
    img.paste(v, (x0, y0), rounded_mask(w, h, 26))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 26, outline=(40, 90, 140), width=3)
    # cantoneiras
    L = 70
    for (cx, cy, sx, sy) in [(x0, y0, 1, 1), (x0 + w, y0, -1, 1), (x0, y0 + h, 1, -1), (x0 + w, y0 + h, -1, -1)]:
        d.line((cx, cy, cx + sx * L, cy), fill=CY, width=8); d.line((cx, cy, cx, cy + sy * L), fill=CY, width=8)
    # linha de varredura
    sy_ = y0 + (h * ((t * 0.55) % 1.0))
    ov = Image.new("RGBA", (w, 60), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    for i in range(60): do.line((0, i, w, i), fill=CY + (int(70 * (i / 60) ** 2),))
    img.paste(ov, (x0, int(sy_) - 60), ov)
    d = ImageDraw.Draw(img)
    d.line((x0 + 4, sy_, x0 + w - 4, sy_), fill=CY, width=2)
    # retícula travando
    if lock:
        u = ease(t / 0.7); cx, cy = x0 + w / 2, y0 + h / 2
        R = 300 - 190 * u; col = AMB if u >= 0.999 else CY
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=col, width=4)
        for a in range(4):
            ang = a * math.pi / 2 + (1 - u) * 1.5
            d.line((cx + (R - 30) * math.cos(ang), cy + (R - 30) * math.sin(ang), cx + (R + 34) * math.cos(ang), cy + (R + 34) * math.sin(ang)), fill=col, width=5)
        if u >= 0.999 and int(t * 4) % 2 == 0:
            d.text((x0 + w - 24, y0 + 40), "● ALVO TRAVADO", font=BE(40), fill=AMB, anchor="rm")
    d.text((x0 + 24, y0 + 40), f"ÓRBITA {408 + (int(t * 7) % 3)} KM", font=BE(36), fill=CY, anchor="lm")
    d.rectangle((x0 + 2, y0 + h - 40, x0 + w - 2, y0 + h - 4), fill=(0, 0, 0))
    d.text((x0 + 18, y0 + h - 22), cred(k), font=IN(20), fill=(200, 215, 235), anchor="lm")

def stamp(img, text, cx, cy, sz, ang, col, u, fill=(10, 18, 40, 235)):
    if u <= 0: return
    f = F("an", sz); tw = int(ImageDraw.Draw(img).textlength(text, font=f)) + 60
    s = Image.new("RGBA", (tw, int(sz * 1.5)), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
    ds.rounded_rectangle((4, 4, tw - 4, s.height - 4), 16, outline=col + (255,), width=8, fill=fill)
    ds.text((tw / 2, s.height / 2), text, font=f, fill=col, anchor="mm")
    sc = 1 + 1.2 * (1 - ease(u)); s = s.resize((max(1, int(s.width * sc)), max(1, int(s.height * sc))))
    s = s.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)

def databars(img, t, Dk, area, depth, y=1240, area_lbl=None):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((50, y, W - 50, y + 390), 24, fill=PAN, outline=(40, 90, 140), width=3)
    g = ease((t - 0.3) / max(0.8, Dk * 0.45))
    d.text((90, y + 50), "ÁREA", font=BE(44), fill=CY, anchor="lm")
    txt = area_lbl if (area_lbl and g >= 0.999) else fmt(area * g)
    d.text((90, y + 125), txt, font=F("an", 100), fill=AMB if g >= 0.999 else WHITE, anchor="lm")
    tw = d.textlength(txt, font=F("an", 100))
    d.text((90 + tw + 16, y + 140), "KM²", font=BE(60), fill=CY, anchor="lm")
    d.rounded_rectangle((90, y + 190, W - 90, y + 214), 12, fill=(20, 40, 75))
    d.rounded_rectangle((92, y + 192, 92 + max(16, (W - 184) * min(1, area / CASP) * g), y + 212), 10, fill=CY)
    d.text((W - 90, y + 50), "vs MAR CÁSPIO", font=BE(32), fill=(110, 140, 180), anchor="rm")
    if depth:
        h2 = ease((t - 0.5) / max(0.8, Dk * 0.5))
        d.text((90, y + 270), "PROFUNDIDADE MÁX.", font=BE(44), fill=CY, anchor="lm")
        d.text((W - 90, y + 270), f"{fmt(depth * h2)} m", font=F("an", 64), fill=AMB if h2 >= 0.999 else WHITE, anchor="rm")
        d.rounded_rectangle((90, y + 320, W - 90, y + 344), 12, fill=(20, 40, 75))
        d.rounded_rectangle((92, y + 322, 92 + max(16, (W - 184) * depth / BAIK * h2), y + 342), 10, fill=(60, 120, 255))
        d.text((W - 90, y + 370), "vs BAIKAL, O MAIS FUNDO", font=BE(28), fill=(110, 140, 180), anchor="rm")

def header(img, t, r, nome, pais):
    d = ImageDraw.Draw(img)
    u = back(t / 0.3)
    d.text((60, 210), f"#{r}", font=F("an", int(140 * max(0.01, u))), fill=AMB, anchor="lm")
    nx = 60 + int(-700 * (1 - ease((t - 0.08) / 0.3)))
    fsz = 100
    while d.textlength(nome, font=F("an", fsz)) > W - 300 and fsz > 54: fsz -= 4
    d.text((nx + 230, 195), nome, font=F("an", fsz), fill=WHITE, anchor="lm")
    psz = 46
    while d.textlength(pais, font=BE(psz)) > W - 300 and psz > 28: psz -= 3
    d.text((nx + 232, 275), pais, font=BE(psz), fill=CY, anchor="lm")

def scene(k):
    durs = json.load(open(D + "durs.json")); Dk = durs[k]
    def fn(t, Dd):
        if k == 0: return intro(t, Dk)
        if k == 10: return twist(t, Dk)
        if k == 11: return number1(t, Dk)
        if k == 12: return outro(t, Dk)
        r, nome, pais, area, depth, foto, st, key = B[k - 1]
        img = bg(t, k); pills(img, r); header(img, t, r, nome, pais)
        viewer(img, foto, t, Dk, 50, 330, W - 100, 860)
        databars(img, t, Dk, area, depth)
        ts = WD.time_of(k, key, Dk * 0.55) - 0.05
        if t > ts: stamp(img, st, W / 2, 1060, 62, -4 if r % 2 else 4, AMB, (t - ts) / 0.25)
        WD.caption(img, k, t, 1760, size=90, col=WHITE, numcol=GOLD)
        return img
    return fn

def intro(t, Dk):
    img = bg(t, 0); d = ImageDraw.Draw(img)
    d.rectangle((0, 70, W, 290), fill=(10, 20, 46)); d.line((0, 290, W, 290), fill=CY, width=4)
    d.text((W / 2, 135), "OS 10 MAIORES", font=F("an", 100), fill=WHITE, anchor="mm")
    d.text((W / 2, 238), "LAGOS DO MUNDO", font=F("an", 92), fill=CY, anchor="mm")
    viewer(img, "l01", t, Dk, 50, 340, W - 100, 860, blur=26, lock=False, z0=1.05)
    d = ImageDraw.Draw(img)
    pu = max(0.6, back(t / 0.25))
    if pu > 0: d.text((W / 2, 770), "?", font=F("an", int(420 * pu)), fill=AMB, anchor="mm", stroke_width=10, stroke_fill=NAVY)
    tm = WD.time_of(0, "mar", 1.6)
    if t > tm - 0.05: stamp(img, "SE CHAMA MAR?!", W / 2, 1290, 96, -5, AMB, (t - tm + 0.05) / 0.25)
    ts = WD.time_of(0, "só", 3.6)
    if t > ts - 0.05: stamp(img, "2 LAGOS = 1 SÓ?", W / 2, 1460, 80, 4, RED, (t - ts + 0.05) / 0.25)
    WD.caption(img, 0, t, 1720, size=90)
    return img

def twist(t, Dk):
    img = bg(t, 10); d = ImageDraw.Draw(img)
    u = back(t / 0.3)
    d.text((W / 2, 150), "PLOT TWIST", font=F("an", int(130 * max(0.01, u))), fill=RED, anchor="mm")
    d.text((W / 2, 250), "HURON + MICHIGAN: MESMO NÍVEL DE ÁGUA", font=BE(48), fill=CY, anchor="mm")
    tm = WD.time_of(10, "só", 3.5)
    m = ease((t - tm + 0.3) / 0.6)          # junta os dois visores
    w = 470; h = 640; gap = int(40 * (1 - m)) + 6
    xa = int(W / 2 - w - gap / 2 + 0); xb = int(W / 2 + gap / 2)
    viewer(img, "l04", t, Dk, xa, 330, w, h, lock=False, z0=1.1)
    viewer(img, "l05", t, Dk, xb, 330, w, h, lock=False, z0=1.1)
    d = ImageDraw.Draw(img)
    d.text((xa + w / 2, 330 + h + 40), "HURON 59.570", font=BE(46), fill=WHITE, anchor="mm")
    d.text((xb + w / 2, 330 + h + 40), "MICHIGAN 57.800", font=BE(46), fill=WHITE, anchor="mm")
    if m > 0:
        R = 90 * back(m)
        d.ellipse((W / 2 - R, 650 - R, W / 2 + R, 650 + R), fill=AMB, outline=NAVY, width=6)
        d.text((W / 2, 650), "=1", font=F("an", int(110 * max(0.01, back(m)))), fill=NAVY, anchor="mm")
    if t > tm: stamp(img, "UM LAGO SÓ!", W / 2, 1100, 84, -4, AMB, (t - tm) / 0.25)
    # placar: Michigan-Huron x Superior
    y = 1220
    d.rounded_rectangle((50, y, W - 50, y + 420), 24, fill=PAN, outline=(40, 90, 140), width=3)
    tc = WD.time_of(10, "cento", 4.5)
    g = ease((t - tc + 0.1) / 1.4)
    val = 59570 + 57800 * g if t > tc - 0.1 else 59570
    d.text((90, y + 55), "MICHIGAN-HURON", font=BE(46), fill=CY, anchor="lm")
    d.text((W - 90, y + 55), f"{fmt(val)} KM²", font=F("an", 62), fill=AMB if g >= 0.999 else WHITE, anchor="rm")
    d.rounded_rectangle((90, y + 105, W - 90, y + 145), 14, fill=(20, 40, 75))
    d.rounded_rectangle((92, y + 107, 92 + (W - 184) * val / 117370, y + 143), 12, fill=AMB)
    d.text((90, y + 215), "SUPERIOR", font=BE(46), fill=CY, anchor="lm")
    d.text((W - 90, y + 215), "82.100 KM²", font=F("an", 62), fill=WHITE, anchor="rm")
    d.rounded_rectangle((90, y + 265, W - 90, y + 305), 14, fill=(20, 40, 75))
    d.rounded_rectangle((92, y + 267, 92 + (W - 184) * 82100 / 117370, y + 303), 12, fill=CY)
    if g >= 0.999: d.text((W / 2, y + 370), "MAIOR QUE O SUPERIOR!", font=F("an", 60), fill=AMB, anchor="mm")
    WD.caption(img, 10, t, 1760, size=86)
    return img

def number1(t, Dk):
    img = bg(t, 11); pills(img, 1); header(img, t, 1, "MAR CÁSPIO", "RÚSSIA · CAZAQUISTÃO · TURCOMENISTÃO · IRÃ · AZERBAIJÃO")
    viewer(img, "l01", t, Dk, 50, 330, W - 100, 860, z0=1.3)
    databars(img, t, Dk, CASP, 1025, area_lbl="+370.000")
    ts = WD.time_of(11, "salgada", 5.5)
    if t > ts - 0.05: stamp(img, "ÁGUA SALGADA", W / 2 - 150, 930, 64, -5, AMB, (t - ts + 0.05) / 0.25)
    tm = WD.time_of(11, "mato", 7.0)
    if t > tm - 0.05: stamp(img, "> MATO GROSSO DO SUL", W / 2 + 40, 1050, 62, 4, RED, (t - tm + 0.05) / 0.25)
    WD.caption(img, 11, t, 1760, size=88)
    if t < 0.3: img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.8 * (1 - t / 0.3))
    return img

def outro(t, Dk):
    img = bg(t, 12); d = ImageDraw.Draw(img)
    u = max(0.01, back(t / 0.3))
    d.text((W / 2, 170), "O CÁSPIO É...", font=F("an", int(120 * u)), fill=WHITE, anchor="mm")
    viewer(img, "l01", t, Dk, 140, 290, W - 280, 760, lock=False, z0=1.05)
    d = ImageDraw.Draw(img)
    for i, (txt, x, col) in enumerate([("LAGO", W / 2 - 240, (40, 150, 255)), ("MAR", W / 2 + 240, AMB)]):
        pu = back((t - 0.5 - 0.25 * i) / 0.35)
        if pu <= 0: continue
        w2, h2 = 200 * pu, 95 * pu
        d.rounded_rectangle((x - w2, 1200 - h2, x + w2, 1200 + h2), 40, fill=col, outline=WHITE, width=5)
        d.text((x, 1200), txt, font=F("an", int(110 * pu)), fill=NAVY, anchor="mm")
    if t > 1.6:
        d.rounded_rectangle((W / 2 - 330, 1360, W / 2 + 330, 1470), 30, fill=WHITE)
        d.text((W / 2, 1415), "COMENTA AÍ", font=F("an", 80), fill=NAVY, anchor="mm")
    d.text((W / 2, H - 96), "Áreas e profundidades: Wikipedia (List of lakes by area) / Britannica · Fotos: NASA", font=IN(20), fill=(170, 190, 220), anchor="mm")
    d.text((W / 2, H - 64), "Trilha: \"Impact Prelude\" Kevin MacLeod (incompetech.com) CC BY 4.0", font=IN(20), fill=(170, 190, 220), anchor="mm")
    WD.caption(img, 12, t, 1650, size=86)
    return img

if __name__ == "__main__":
    import sys as _s
    if len(_s.argv) > 1 and _s.argv[1] == "stills":
        durs = json.load(open(D + "durs.json"))
        ks = [(0, 0.0), (0, 0.5), (0, 2.5), (1, 0.4), (1, 3.5), (4, 3.5), (8, 3.0), (9, 3.5), (10, 1.0), (10, 6.5), (11, 0.4), (11, 8.5), (12, 3.0)]
        if len(_s.argv) > 2: ks = [tuple(map(float, a.split(":"))) for a in _s.argv[2:]]
        for k, t in ks:
            scene(int(k))(t, durs[int(k)]).convert("RGB").save(f"{D}st_{int(k)}_{t}.png")
    else:
        main(scene, D + "durs.json", 13, D + "sc", None)
