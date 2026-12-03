import sys, json, math, random
sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
from rkcommon import *
from PIL import ImageFont

D = "/home/claude/rk10/"
WD = Words(D)
AF = "/home/claude/videos-sylence/assets/fonts/"
def BE(sz): return ImageFont.truetype(AF + "BebasNeue-Regular.ttf", int(sz))
def IN(sz): return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", int(sz))

MAXKM = 6650
# rank, nome, onde, km, texto km, foto (verificada) ou None, cor
B = [
 (10, "AMUR", "RÚSSIA · CHINA", 4444, "4.444", None),
 (9, "CONGO", "ÁFRICA CENTRAL", 4700, "4.700", None),
 (8, "PARANÁ", "BRASIL · PARAGUAI · ARGENTINA", 4880, "4.880", None),
 (7, "OB-IRTYSH", "RÚSSIA · CAZAQUISTÃO · CHINA", 5410, "5.410", None),
 (6, "RIO AMARELO", "CHINA", 5464, "5.464", None),
 (5, "IENISSEI", "RÚSSIA · MONGÓLIA", 5540, "5.540", "p05_2.jpg"),
 (4, "MISSISSIPPI", "ESTADOS UNIDOS", 5971, "5.971", None),
 (3, "YANGTZÉ", "CHINA", 6300, "6.300", None),
 (2, "AMAZONAS", "PERU · COLÔMBIA · BRASIL", 6400, "6.400", "p02_0.jpg"),
 (1, "NILO", "11 PAÍSES DA ÁFRICA", 6650, "6.650", "p01_0.jpg"),
]
NAVY = (8, 18, 38); NAVY2 = (14, 40, 78); BLUE = (40, 160, 255); CYAN = (90, 220, 255); RED = (235, 60, 60)
_ph = {}
def photo(fn, w, h):
    k = (fn, w, h)
    if k not in _ph: _ph[k] = cover(Image.open(D + "fotos/" + fn).convert("RGB"), w, h)
    return _ph[k]

def bg(t, k):
    img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
    for y in range(0, H, 6):
        u = y / H; d.rectangle((0, y, W, y + 6), fill=mixc(NAVY2, NAVY, u))
    off = (t * 25 + k * 40) % 90
    for x in range(-90, W + 90, 90): d.line((x + off, 0, x + off, H), fill=(20, 44, 82), width=1)
    for y in range(-90, H + 90, 90): d.line((0, y + off * 0.6, W, y + off * 0.6), fill=(20, 44, 82), width=1)
    return img

def pills(img, rank):
    d = ImageDraw.Draw(img); x0 = 70; w = (W - 140) / 10
    for i, r in enumerate(range(10, 0, -1)):
        x = x0 + i * w; on = r == rank; done = r > rank
        c = (255, 214, 90) if on else ((60, 140, 220) if done else (40, 60, 95))
        d.rounded_rectangle((x + 4, 70, x + w - 4, 112), 14, fill=c)
        d.text((x + w / 2, 91), str(r), font=BE(34), fill=NAVY if on else WHITE, anchor="mm")

ROWS = [1120, 1225, 1330]; RX0, RX1 = 90, W - 90; RL = RX1 - RX0
def river_path(frac, t):
    """serpentine path over 3 rows; returns list of points up to frac of total"""
    total = RL * 3; L = total * frac; pts = []
    step = 6; s = 0.0
    while s <= L:
        row = int(s // RL); p = s - row * RL
        if row > 2: break
        x = RX0 + p if row % 2 == 0 else RX1 - p
        y = ROWS[row] + 9 * math.sin(s / 38 + t * 3)
        pts.append((x, y)); s += step
    return pts

def ruler(img, frac, t, rank):
    d = ImageDraw.Draw(img)
    for i, y in enumerate(ROWS):
        d.rounded_rectangle((RX0 - 20, y - 34, RX1 + 20, y + 34), 34, fill=(16, 34, 64))
    # marcas de 1.000 km
    total = RL * 3
    for km in range(1000, 7000, 1000):
        s = total * km / MAXKM; row = int(s // RL); p = s - row * RL
        if row > 2: continue
        x = RX0 + p if row % 2 == 0 else RX1 - p; y = ROWS[row]
        d.line((x, y - 40, x, y + 40), fill=(90, 120, 170), width=3)
        d.text((x, y - 58), f"{km//1000} MIL KM", font=IN(22), fill=(150, 175, 215), anchor="mm")
    pts = river_path(frac, t)
    if len(pts) > 1:
        d.line(pts, fill=(20, 90, 170), width=30, joint="curve")
        d.line(pts, fill=BLUE, width=20, joint="curve")
        d.line(pts, fill=CYAN, width=6, joint="curve")
        x, y = pts[-1]; d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=WHITE)

def stamp(img, text, cx, cy, sz, ang, col, u):
    f = F("an", sz); tw = int(ImageDraw.Draw(img).textlength(text, font=f)) + 60
    s = Image.new("RGBA", (tw, int(sz * 1.5)), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
    ds.rounded_rectangle((4, 4, tw - 4, s.height - 4), 18, outline=col, width=10, fill=col + (230,))
    ds.text((tw / 2, s.height / 2), text, font=f, fill=WHITE, anchor="mm")
    sc = 1 + 1.2 * (1 - ease(u)); s = s.resize((max(1, int(s.width * sc)), max(1, int(s.height * sc))))
    s = s.rotate(ang, expand=True, resample=Image.BICUBIC)
    if u > 0: img.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)

def scene(k):
    durs = json.load(open(D + "durs.json")); Dk = durs[k]
    def fn(t, Dd):
        if k == 0: return intro(t)
        if k == 11: return outro(t)
        r, nome, onde, km, kms, foto = B[k - 1]
        img = bg(t, k); d = ImageDraw.Draw(img)
        pills(img, r)
        # numero gigante ao fundo
        d.text((W / 2, 690), str(r), font=F("an", 640), fill=(26, 58, 104), anchor="mm")
        a = ease((t - 0.05) / 0.35)
        if foto:
            pw, ph = 940, 560; ph_img = photo(foto, pw + 120, ph + 80)
            z = 1 + 0.06 * t / Dk; cw, ch = int((pw + 120) / z), int((ph + 80) / z)
            cx0 = (pw + 120 - cw) // 2; cy0 = (ph + 80 - ch) // 2
            crop = ph_img.crop((cx0, cy0, cx0 + cw, cy0 + ch)).resize((pw, ph))
            y0 = int(410 + 60 * (1 - a))
            shadow(img, (70, y0, 70 + pw, y0 + ph), r=36)
            img.paste(crop, (70, y0), rounded_mask(pw, ph, 36))
            d = ImageDraw.Draw(img)
            d.text((90, y0 + ph - 28), "Foto: Pixabay", font=IN(22), fill=(230, 230, 230), stroke_width=2, stroke_fill=BLACK)
        # rank + nome
        u = back((t - 0.0) / 0.3)
        d.text((80, 200), f"#{r}", font=F("an", int(150 * max(0.01, u))), fill=GOLD, anchor="lm", stroke_width=6, stroke_fill=BLACK)
        nx = 80 + int(-500 * (1 - ease((t - 0.1) / 0.3)))
        fsz = 120
        while d.textlength(nome, font=F("an", fsz)) > W - 360 and fsz > 70: fsz -= 6
        d.text((nx + 250, 200), nome, font=F("an", fsz), fill=WHITE, anchor="lm", stroke_width=6, stroke_fill=BLACK)
        d.text((nx + 252, 290), onde, font=BE(54), fill=CYAN, anchor="lm")
        # régua do rio
        grow = ease((t - 0.3) / max(0.8, Dk * 0.55))
        ruler(img, km / MAXKM * grow, t, r)
        d = ImageDraw.Draw(img)
        val = int(km * grow)
        txt = f"{val:,}".replace(",", ".") + " KM"
        d.text((W / 2, 1490), txt, font=F("an", 150), fill=GOLD if grow >= 0.999 else WHITE, anchor="mm", stroke_width=8, stroke_fill=BLACK)
        WD.caption(img, k, t, 1690, size=92)
        if r == 2 and t > Dk * 0.55:
            stamp(img, "OU É O Nº 1?", W / 2, 1000 if foto else 800, 80, 6, RED, (t - Dk * 0.55) / 0.25)
        if r == 1 and t < 0.25:
            ov = Image.new("RGB", (W, H), WHITE); img = Image.blend(img, ov, 0.7 * (1 - t / 0.25))
        return img
    return fn

def intro(t):
    ph = photo("p02_0.jpg", W + 160, H + 160)
    z = 1.0 + 0.10 * t / 5; cw, ch = int((W + 160) / z), int((H + 160) / z)
    ox, oy = (W + 160 - cw) // 2, (H + 160 - ch) // 2
    img = ph.crop((ox, oy, ox + cw, oy + ch)).resize((W, H))
    img = ImageEnhance.Brightness(img).enhance(0.55)
    d = ImageDraw.Draw(img)
    u = max(0.75, back(t / 0.25))
    if u > 0:
        f = F("an", int(130 * u))
        d.text((W / 2, 520), "O RIO MAIS", font=f, fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=BLACK)
        d.text((W / 2, 680), "LONGO DO MUNDO", font=f, fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=BLACK)
    if t > 0.9:
        stamp(img, "É BRASILEIRO?", W / 2, 900, 120, -5, RED, (t - 0.9) / 0.25)
    if t < 0.12:
        img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.25 * (1 - t / 0.12))
    if t > 2.6:
        pills(img, 11)
    d = ImageDraw.Draw(img)
    d.text((40, H - 40), "Foto: Pixabay", font=IN(22), fill=(220, 220, 220), anchor="ls")
    WD.caption(img, 0, t, 1600, size=96)
    return img

def outro(t):
    img = Image.new("RGB", (W, H), BLACK)
    a = photo("p01_0.jpg", W, 900); b = photo("p02_0.jpg", W, 900)
    sa = int(-W * (1 - ease(t / 0.35))); sb = int(W * (1 - ease((t - 0.15) / 0.35)))
    img.paste(ImageEnhance.Brightness(a).enhance(0.75), (sa, 60)); img.paste(ImageEnhance.Brightness(b).enhance(0.75), (sb, 960))
    d = ImageDraw.Draw(img)
    d.text((W / 2, 430), "NILO", font=F("an", 170), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=BLACK)
    d.text((W / 2, 610), "6.650 KM", font=F("an", 90), fill=GOLD, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    d.text((W / 2, 1330), "AMAZONAS", font=F("an", 170), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=BLACK)
    d.text((W / 2, 1510), "6.400 KM*", font=F("an", 90), fill=GOLD, anchor="mm", stroke_width=6, stroke_fill=BLACK)
    pu = back((t - 0.4) / 0.3)
    if pu > 0:
        r = int(110 * pu); d.ellipse((W / 2 - r, 960 - r, W / 2 + r, 960 + r), fill=RED, outline=WHITE, width=8)
        d.text((W / 2, 960), "OU", font=F("an", int(110 * pu)), fill=WHITE, anchor="mm")
    d.text((W / 2, 1610), "*tem estudo que mede mais", font=IN(30), fill=(230, 230, 230), anchor="mm", stroke_width=2, stroke_fill=BLACK)
    if t > 1.2:
        d.rounded_rectangle((W / 2 - 330, 1680, W / 2 + 330, 1790), 30, fill=GOLD)
        d.text((W / 2, 1735), "COMENTA AÍ 👇".replace("👇", ""), font=F("an", 80), fill=NAVY, anchor="mm")
    d.text((40, 40), "Fotos: Pixabay", font=IN(22), fill=(220, 220, 220), anchor="lt")
    return img

if __name__ == "__main__":
    import sys as _s
    if len(_s.argv) > 1 and _s.argv[1] == "stills":
        durs = json.load(open(D + "durs.json"))
        for k, t in [(0, 0.0), (0, 0.5), (0, 1.0), (0, 2.0), (3, 3.0), (6, 4.0), (9, 5.0), (10, 5.5), (11, 3.0)]:
            scene(k)(t, durs[k]).convert("RGB").save(f"{D}st_{k}_{t}.png")
    else:
        main(scene, D + "durs.json", 12, D + "sc", None)
