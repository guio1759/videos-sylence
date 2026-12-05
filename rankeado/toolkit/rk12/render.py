import sys, json, math, random
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

# Estilo ALTÍMETRO / EXPEDIÇÃO: céu noturno com neve, cartão de foto, altímetro subindo,
# faixa ZONA DA MORTE (acima de 8.000 m), oxigênio do ar e comparação com o Pico da Neblina.
D = "/home/claude/rk12/"
WD = Words(D)
AF = "/home/claude/videos-sylence/assets/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))

NEBLINA = 2995
META = json.load(open(D + "fotos/meta.json"))
def cred(k):
    m = META[k]; l = m["license"]
    l = "domínio público" if "public" in l.lower() else l
    return f"Foto: {m['artist']} / Wikimedia Commons, {l}"

# rank, nome, país, altitude, foto, fy
B = [
 (10, "ANNAPURNA", "NEPAL", 8091, "p10", 0.5),
 (9, "NANGA PARBAT", "PAQUISTÃO", 8126, "p09", 0.35),
 (8, "MANASLU", "NEPAL", 8163, "p08", 0.4),
 (7, "DHAULAGIRI", "NEPAL", 8167, "p07", 0.4),
 (6, "CHO OYU", "NEPAL · CHINA", 8188, "p06", 0.45),
 (5, "MAKALU", "NEPAL · CHINA", 8485, "p05", 0.3),
 (4, "LHOTSE", "NEPAL · CHINA", 8516, "p04", 0.35),
 (3, "KANGCHENJUNGA", "NEPAL · ÍNDIA", 8586, "p03", 0.3),
 (2, "K2", "PAQUISTÃO · CHINA", 8611, "p02", 0.3),
 (1, "EVEREST", "NEPAL · CHINA", 8849, "p01", 0.35),
]
NIGHT = (6, 14, 34); NIGHT2 = (28, 52, 96); SNOW = (236, 244, 255)
RED = (225, 45, 45); ICE = (120, 205, 255); GREEN = (60, 200, 110)

_ph = {}
def photo(k, w, h, fy=0.5):
    key = (k, w, h, fy)
    if key not in _ph: _ph[key] = cover(Image.open(D + f"fotos/{k}.jpg").convert("RGB"), w, h, fy=fy)
    return _ph[key]

_bg = None
def bg(t, k):
    global _bg
    if _bg is None:
        img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
        for y in range(0, H, 4): d.rectangle((0, y, W, y + 4), fill=mixc(NIGHT2, NIGHT, (y / H) ** 0.8))
        # cordilheira ao fundo (estática)
        rnd = random.Random(3); pts = [(0, H)]; x = 0; y = 1600
        while x < W + 60:
            pts.append((x, y)); x += rnd.uniform(50, 120); y = rnd.uniform(1450, 1650)
        pts.append((W, H)); d.polygon(pts, fill=(18, 30, 58))
        for p0, p1 in zip(pts[1:-2], pts[2:-1]):
            if p0[1] < 1520: d.polygon([p0, (p0[0] + 30, p0[1] + 50), (p0[0] - 30, p0[1] + 50)], fill=(120, 140, 175))
        _bg = img
    img = _bg.copy(); d = ImageDraw.Draw(img)
    rnd = random.Random(k * 7)
    for i in range(70):
        x0 = rnd.uniform(0, W); y0 = rnd.uniform(0, H); sp = rnd.uniform(70, 260)
        x = (x0 - sp * t * 0.9) % W; y = (y0 + sp * t) % H; r = rnd.uniform(1.5, 4.5)
        d.ellipse((x - r, y - r, x + r, y + r), fill=SNOW)
    return img

def pills(img, rank):
    d = ImageDraw.Draw(img); x0 = 70; w = (W - 140) / 10
    for i, r in enumerate(range(10, 0, -1)):
        x = x0 + i * w; on = r == rank; done = r > rank
        c = GOLD if on else ((70, 120, 190) if done else (30, 44, 74))
        d.rounded_rectangle((x + 4, 70, x + w - 4, 112), 14, fill=c)
        d.text((x + w / 2, 91), str(r), font=BE(34), fill=(30, 20, 10) if on else WHITE, anchor="mm")

def fmt(v): return f"{int(round(v)):,}".replace(",", ".")

def card(img, k, fy, t, Dk, y0, pw=940, ph=560):
    big = photo(k, pw + 120, ph + 80, fy)
    z = 1 + 0.07 * t / Dk; cw, ch = int((pw + 120) / z), int((ph + 80) / z)
    cx0 = (pw + 120 - cw) // 2; cy0 = (ph + 80 - ch) // 2
    crop = big.crop((cx0, cy0, cx0 + cw, cy0 + ch)).resize((pw, ph))
    x0 = (W - pw) // 2
    shadow(img, (x0, y0, x0 + pw, y0 + ph), r=36)
    img.paste(crop, (x0, y0), rounded_mask(pw, ph, 36))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), 36, outline=(230, 240, 255), width=5)
    d.text((x0 + 22, y0 + ph - 20), cred(k), font=IN(21), fill=(240, 240, 240), anchor="ls", stroke_width=2, stroke_fill=BLACK)

def altimeter(img, x0, y0, h, alt, t):
    """régua vertical de 0 a 9.000 m; alpinista sobe até alt; faixa vermelha acima de 8.000"""
    d = ImageDraw.Draw(img); top = 9000; w = 70
    def Y(a): return y0 + h - h * a / top
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 20, fill=(14, 24, 48), outline=(200, 215, 240), width=3)
    d.rounded_rectangle((x0 + 4, Y(top) + 4, x0 + w - 4, Y(8000)), 16, fill=(120, 20, 28))
    for a in range(0, 9001, 1000):
        y = Y(a); d.line((x0 + w, y, x0 + w + 18, y), fill=(200, 215, 240), width=3)
        d.text((x0 + w + 26, y), f"{a // 1000}K", font=BE(30), fill=(200, 215, 240), anchor="lm")
    ya = Y(alt)
    if ya < y0 + h - 20: d.rounded_rectangle((x0 + 10, ya, x0 + w - 10, y0 + h - 8), 12, fill=ICE)
    # bandeirinha
    d.line((x0 + w / 2, ya, x0 + w / 2, ya - 56), fill=WHITE, width=5)
    wav = 6 * math.sin(t * 9)
    d.polygon([(x0 + w / 2, ya - 56), (x0 + w / 2 + 50, ya - 44 + wav), (x0 + w / 2, ya - 30)], fill=RED)

def stamp(img, text, cx, cy, sz, ang, col, u):
    if u <= 0: return
    f = F("an", sz); tw = int(ImageDraw.Draw(img).textlength(text, font=f)) + 60
    s = Image.new("RGBA", (tw, int(sz * 1.5)), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
    ds.rounded_rectangle((4, 4, tw - 4, s.height - 4), 18, outline=WHITE, width=8, fill=col + (235,))
    ds.text((tw / 2, s.height / 2), text, font=f, fill=WHITE, anchor="mm")
    sc = 1 + 1.2 * (1 - ease(u)); s = s.resize((max(1, int(s.width * sc)), max(1, int(s.height * sc))))
    s = s.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)

def mini_mtn(d, x, y, s, frac=1.0, col=(90, 170, 110)):
    # montanha do Pico da Neblina (ícone) — frac corta a largura do último
    pts = [(x, y), (x + s * 0.5, y - s * 0.95), (x + s, y)]
    if frac < 1:
        xe = x + s * frac
        if frac <= 0.5: pts = [(x, y), (xe, y - s * 0.95 * frac / 0.5), (xe, y)]
        else: pts = [(x, y), (x + s * 0.5, y - s * 0.95), (xe, y - s * 0.95 * (1 - frac) / 0.5), (xe, y)]
    d.polygon(pts, fill=col, outline=WHITE)

def hud(img, alt, grow, t):
    d = ImageDraw.Draw(img)
    a = alt * grow
    altimeter(img, 90, 1030, 520, a, t)
    d = ImageDraw.Draw(img)
    d.text((660, 1075), fmt(a), font=F("an", 138), fill=GOLD if grow >= 0.999 else WHITE, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    d.text((660, 1180), "METROS DE ALTITUDE", font=BE(50), fill=ICE, anchor="mm")
    if a >= 8000:
        u = back(min(1, (a - 8000) / 60 / 1.0) if grow < 0.999 else 1)
        d.rounded_rectangle((420, 1225, 900, 1290), 20, fill=RED)
        d.text((660, 1258), "☠ ZONA DA MORTE", font=BE(50), fill=WHITE, anchor="mm") if False else d.text((660, 1258), "ZONA DA MORTE", font=BE(52), fill=WHITE, anchor="mm")
    # oxigênio
    o2 = math.exp(-a / 7950)
    d.text((420, 1338), "OXIGÊNIO NO AR", font=BE(36), fill=(200, 215, 240), anchor="lm")
    d.rounded_rectangle((420, 1362, 900, 1400), 18, fill=(14, 24, 48), outline=WHITE, width=3)
    d.rounded_rectangle((424, 1366, 424 + max(24, 472 * o2), 1396), 15, fill=mixc(RED, GREEN, max(0, (o2 - 0.3) / 0.7)))
    d.text((910, 1381), f"{int(round(o2 * 100))}%", font=BE(42), fill=WHITE, anchor="lm")
    # Picos da Neblina
    n = a / NEBLINA
    d.text((420, 1440), "EM PICOS DA NEBLINA (2.995 M)", font=BE(36), fill=(200, 215, 240), anchor="lm")
    for i in range(3):
        fr = max(0, min(1, n - i))
        if fr > 0: mini_mtn(d, 430 + i * 150, 1590, 120, fr)
    if grow >= 0.999:
        d.text((900, 1545), f"{math.floor(n*10)/10:.1f}×".replace(".", ","), font=F("an", 64), fill=GOLD, anchor="lm", stroke_width=5, stroke_fill=BLACK)

def scene(k):
    durs = json.load(open(D + "durs.json")); Dk = durs[k]
    def fn(t, Dd):
        if k == 0: return intro(t, Dk)
        if k == 11: return twist(t, Dk)
        if k == 12: return outro(t, Dk)
        r, nome, pais, alt, foto, fy = B[k - 1]
        img = bg(t, k); d = ImageDraw.Draw(img)
        pills(img, r)
        ua = ease((t - 0.05) / 0.35)
        y0 = int(400 + 70 * (1 - ua))
        card(img, foto, fy, t, Dk, y0)
        d = ImageDraw.Draw(img)
        u = back(t / 0.3)
        d.text((80, 225), f"#{r}", font=F("an", int(150 * max(0.01, u))), fill=GOLD, anchor="lm", stroke_width=6, stroke_fill=BLACK)
        nx = 80 + int(-500 * (1 - ease((t - 0.1) / 0.3)))
        fsz = 120
        while d.textlength(nome, font=F("an", fsz)) > W - 340 and fsz > 64: fsz -= 6
        d.text((nx + 240, 225), nome, font=F("an", fsz), fill=WHITE, anchor="lm", stroke_width=6, stroke_fill=BLACK)
        d.text((nx + 242, 322), pais, font=BE(52), fill=ICE, anchor="lm")
        grow = ease((t - 0.3) / max(0.8, Dk * 0.5))
        hud(img, alt, grow, t)
        WD.caption(img, k, t, 1730, size=90)
        if r == 9 and t > 1.6:
            stamp(img, "MONTANHA ASSASSINA", W / 2, 640, 80, -5, RED, (t - 1.6) / 0.25)
        if r == 3 and t > 2.2:
            stamp(img, "JÁ FOI A Nº 1!", W / 2, 640, 92, 5, (40, 120, 220), (t - 2.2) / 0.25)
        if r == 2 and t > 1.4:
            stamp(img, "MONTANHA SELVAGEM", W / 2, 640, 80, -5, RED, (t - 1.4) / 0.25)
        if r == 1 and t < 0.3:
            img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.75 * (1 - t / 0.3))
        return img
    return fn

def intro(t, Dk):
    ph = photo("p02", W + 120, H + 120, 0.3)
    z = 1 + 0.08 * t / Dk; cw, ch = int((W + 120) / z), int((H + 120) / z)
    ox, oy = (W + 120 - cw) // 2, (H + 120 - ch) // 2
    img = ph.crop((ox, oy, ox + cw, oy + ch)).resize((W, H))
    img = ImageEnhance.Brightness(img).enhance(0.8)
    d = ImageDraw.Draw(img)
    # linha dos 8.000 m varrendo o pico (gancho visual antes de 1,5 s)
    u = ease((t - 0.15) / 0.45)
    if u > 0:
        y = int(lerp(-40, 620, u))
        for x in range(0, W, 60): d.line((x, y, x + 36, y), fill=RED, width=10)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
        do.rectangle((0, 0, W, y), fill=(200, 20, 30, 70)); img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
        d.rounded_rectangle((W - 470, y - 96, W - 40, y - 16), 18, fill=RED)
        d.text((W - 255, y - 56), "ZONA DA MORTE", font=BE(62), fill=WHITE, anchor="mm")
        d.text((60, y + 50), "8.000 M", font=F("an", 70), fill=WHITE, anchor="lm", stroke_width=6, stroke_fill=BLACK)
    d.rectangle((0, 1000, W, 1250), fill=(6, 14, 34))
    d.text((W / 2, 1065), "AS 10 MONTANHAS", font=F("an", 104), fill=WHITE, anchor="mm")
    d.text((W / 2, 1180), "MAIS ALTAS DO MUNDO", font=F("an", 92), fill=GOLD, anchor="mm")
    if t > 3.0:
        stamp(img, "A MAIOR NEM TÁ NA LISTA?!", W / 2, 1420, 76, -4, (40, 120, 220), (t - 3.0) / 0.25)
    if t < 0.1: img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.3 * (1 - t / 0.1))
    d = ImageDraw.Draw(img)
    d.text((24, 990), cred("p02") + " (K2)", font=IN(20), fill=(235, 235, 235), anchor="ls", stroke_width=2, stroke_fill=BLACK)
    WD.caption(img, 0, t, 1740, size=88)
    return img

def twist(t, Dk):
    img = bg(t, 11); d = ImageDraw.Draw(img)
    u = back(t / 0.3)
    d.text((W / 2, 160), "MAS ESPERA…", font=F("an", int(110 * max(0.01, u))), fill=GOLD, anchor="mm", stroke_width=7, stroke_fill=BLACK)
    card(img, "mk", 0.55, t, Dk, 260, pw=940, ph=470)
    d = ImageDraw.Draw(img)
    d.text((W / 2, 790), "MAUNA KEA · HAVAÍ", font=F("an", 76), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    # alturas do pé ao topo, mesma base (chão em y=1660), 1 px = 16 m
    base = 1660; sc = 1 / 16.0
    g = ease((t - 0.6) / 2.2)
    d.rectangle((0, base, W, base + 30), fill=(60, 44, 30))
    eh = 8849 * sc * g
    d.polygon([(90, base), (300, base - eh), (510, base)], fill=(200, 215, 240), outline=WHITE)
    d.text((300, base - eh - 50), "8.849 M" if g >= 0.999 else fmt(8849 * g), font=F("an", 64), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=BLACK)
    d.text((300, base + 70), "EVEREST", font=F("an", 56), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=BLACK)
    mh = 10210 * sc * g; top = base - mh
    d.polygon([(570, base), (800, top), (1030, base)], fill=(120, 78, 52), outline=WHITE)
    sea = base - 6000 * sc
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    do.rectangle((550, sea, 1050, base), fill=(20, 110, 210, 150)); img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
    for x in range(550, 1050, 40):
        d.arc((x, sea - 12 + 4 * math.sin(t * 3 + x), x + 40, sea + 12), 180, 360, fill=(170, 225, 255), width=4)
    d.text((1045, sea - 14), "NÍVEL DO MAR", font=BE(32), fill=(180, 220, 255), anchor="rs")
    d.text((800, base - 150), "DEBAIXO", font=BE(50), fill=WHITE, anchor="mm")
    d.text((800, base - 100), "D'ÁGUA", font=BE(50), fill=WHITE, anchor="mm")
    d.text((800, top - 50), "+10.000 M" if g >= 0.999 else fmt(10210 * g), font=F("an", 70), fill=GOLD, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    d.text((800, base + 70), "MAUNA KEA", font=F("an", 56), fill=GOLD, anchor="mm", stroke_width=5, stroke_fill=BLACK)
    WD.caption(img, 11, t, 1830, size=80)
    return img

def outro(t, Dk):
    img = bg(t, 12); d = ImageDraw.Draw(img)
    u = max(0.01, back(t / 0.3))
    d.text((W / 2, 300), "QUAL É A MAIOR?", font=F("an", int(120 * u)), fill=GOLD, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    for i, (k, nome, sub, x, col) in enumerate([("p01", "EVEREST", "8.849 M DE ALTITUDE", W / 2 - 250, (40, 120, 220)), ("mk", "MAUNA KEA", "+10.000 M DO PÉ AO TOPO", W / 2 + 250, RED)]):
        pu = back((t - 0.3 - 0.25 * i) / 0.35)
        if pu <= 0: continue
        R = int(185 * pu)
        if R > 4:
            ph = photo(k, 2 * R, 2 * R, 0.4)
            m = Image.new("L", (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255)
            img.paste(ph, (int(x - R), 760 - R), m); d = ImageDraw.Draw(img)
            d.ellipse((x - R, 760 - R, x + R, 760 + R), outline=col, width=12)
        d.text((x, 1020), nome, font=F("an", int(84 * pu)), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=BLACK)
        d.text((x, 1095), sub, font=BE(int(40 * pu)), fill=ICE, anchor="mm")
    d.text((W / 2, 1020), "OU", font=F("an", 70), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    if t > 1.6:
        d.rounded_rectangle((W / 2 - 330, 1230, W / 2 + 330, 1340), 30, fill=GOLD)
        d.text((W / 2, 1285), "COMENTA AÍ", font=F("an", 80), fill=(30, 20, 10), anchor="mm")
    d.text((W / 2, H - 90), "Altitudes: Wikipedia / WorldAtlas · Mauna Kea: USGS / Guinness World Records", font=IN(20), fill=(210, 210, 210), anchor="mm")
    d.text((W / 2, H - 58), "Trilha: \"Ascending the Vale\" Kevin MacLeod (incompetech.com) CC BY 4.0", font=IN(20), fill=(210, 210, 210), anchor="mm")
    WD.caption(img, 12, t, 1640, size=88)
    return img

if __name__ == "__main__":
    import sys as _s
    if len(_s.argv) > 1 and _s.argv[1] == "stills":
        durs = json.load(open(D + "durs.json"))
        for k, t in [(0, 0.0), (0, 0.7), (0, 1.5), (0, 4.0), (1, 4.5), (2, 3.0), (6, 3.0), (8, 5.0), (10, 5.5), (11, 1.2), (11, 5.5), (12, 3.0)]:
            scene(k)(t, durs[k]).convert("RGB").save(f"{D}st_{k}_{t}.png")
    else:
        main(scene, D + "durs.json", 13, D + "sc", None)
