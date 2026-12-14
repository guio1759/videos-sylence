"""O CADERNO DA VÓ — Página 3 (Romãozinho) — reaproveita os helpers da Página 2.
Página 2 (LONGO 16:9): 'Se a Sua Mãe Virar a Sua Cama Pra Porta às 3 da Manhã… NÃO DEITE' (Corpo-seco).
Mesmo elenco vetorial (chars.py) e mesmo motor da Página 1 (base.py = helpers do longo1/film.py). Cenas novas: quarto visto de cima (cama girando),
celular (grupo da família, áudio da vó, selfie, localização, foto), janela, sombra no corredor, Corpo-seco."""
import sys; sys.path.insert(0, "/home/claude/longo3")
from base import *

SHORT = False
QT = ["QUAL É A SUA MÃE?"]
def qt(img, a=1.0, sc=1.0, txt=None):
    if not SHORT: paste(img, Tx(txt or QT[0], 110, WHITE, 10), W / 2, 80, a, sc)
# ---------------- quarto visto de cima ----------------
ROOM = (600, 40, 1320, 1040); DOOR = (885, 1035)   # porta no meio da parede de baixo
def rgbf(c): return tuple(v / 255 for v in c)
def scr(self, x, y): return 960 + (x - self.cx) * self.z, 540 + (y - self.cy) * self.z
Fr.scr = scr
def topdown(F_, T, ang, kid="dormindo", bed=True, saltn=160, mom=False, ward=0.0, fig=None, slide=0.0, sepia=False, who="kid", dog=None, arrow=True, night=True, z=1.0, cx=960, cy=540, salt_door=False, pull=0.0):
    """ang em graus: 0 = cabeça pra cima e PÉS PRA PORTA (posição do morto); 180 = cabeça pra porta (certo)."""
    F_.blank((14, 10, 8)); F_.z, F_.cx, F_.cy = z, cx, cy; c = F_.ctx(); x0, y0, x1, y1 = ROOM
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgb(*rgbf((122, 84, 54))); c.fill()
    for k in range(int((x1 - x0) / 60) + 1):
        c.move_to(x0 + k * 60, y0); c.line_to(x0 + k * 60, y1); c.set_source_rgba(.2, .12, .06, .55); c.set_line_width(4); c.stroke()
        for j in range(5): yy = y0 + ((k * 137 + j * 211) % (y1 - y0)); c.move_to(x0 + k * 60, yy); c.line_to(x0 + k * 60 + 60, yy); c.set_line_width(2); c.stroke()
    c.set_source_rgb(*rgbf((40, 26, 18))); c.set_line_width(34); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.stroke()
    c.set_source_rgb(*rgbf((122, 84, 54))); c.rectangle(DOOR[0], y1 - 20, DOOR[1] - DOOR[0], 40); c.fill()
    c.move_to(DOOR[0], y1); c.line_to(DOOR[0], y1 - (DOOR[1] - DOOR[0])); c.set_source_rgb(*rgbf((90, 58, 36))); c.set_line_width(14); c.stroke()
    c.new_sub_path(); c.arc(DOOR[0], y1, DOOR[1] - DOOR[0], -math.pi / 2, 0); c.set_source_rgba(1, 1, 1, .25); c.set_line_width(3); c.set_dash([10, 10]); c.stroke(); c.set_dash([])
    if salt_door:
        rnd = random.Random(4)
        for _ in range(saltn): c.new_sub_path(); c.arc(rnd.uniform(DOOR[0] - 10, DOOR[1] + 10), y1 - 40 + rnd.uniform(-14, 14), rnd.uniform(4, 8), 0, 7); c.set_source_rgb(.98, .98, .96); c.fill()
    c.rectangle(1150, 90, 120, 110); c.set_source_rgb(*rgbf((80, 50, 30))); c.fill_preserve(); c.set_source_rgb(.1, .06, .04); c.set_line_width(5); c.stroke()
    wx = 640 + 330 * ward; c.rectangle(wx, 640, 150, 300); c.set_source_rgb(*rgbf((96, 60, 36))); c.fill_preserve(); c.set_source_rgb(.1, .06, .04); c.set_line_width(6); c.stroke()
    c.move_to(wx + 75, 650); c.line_to(wx + 75, 930); c.stroke()
    if mom:   # colchão no chão com a mãe dormindo
        c.save(); c.translate(745, 560); c.rectangle(-110, -230, 220, 460); c.set_source_rgb(.9, .88, .82); c.fill()
        C.draw(c, "rose_h", dict(C.EXP["dormindo"]), 0, -150, .5, T, None, 0, False, False, False)
        c.rectangle(-110, -70, 220, 300); c.set_source_rgb(*rgbf((70, 120, 150))); c.fill(); c.restore()
    bx, by = 960, 450 + slide * 520
    if mom: bx = 1110
    c.save(); c.translate(bx, by); c.rotate(math.radians(ang))
    if not bed: c.scale(0.0001, 0.0001)
    c.rectangle(-165, -290, 330, 580); c.set_source_rgb(*rgbf((70, 42, 26))); c.fill()
    c.rectangle(-150, -270, 300, 540); c.set_source_rgb(*rgbf((236, 228, 214))); c.fill()
    c.rectangle(-165, -300, 330, 34); c.set_source_rgb(*rgbf((58, 34, 20))); c.fill()
    c.rectangle(-110, -250, 220, 110); c.set_source_rgb(.96, .95, .92); c.fill_preserve(); c.set_source_rgb(.4, .35, .3); c.set_line_width(3); c.stroke()
    if who:
        cf = "vo" if who == "vo" else "kid"; p = dict(C.EXP[kid]) if isinstance(kid, str) else dict(kid)
        C.draw(c, cf, p, 0, -190 + pull * 60, 0.62, T, None, 0, False, False, False)
    c.rectangle(-150, -110 + pull * 60, 300, 380 - pull * 60); c.set_source_rgb(*rgbf((150, 40, 44) if who != "vo" else (120, 110, 150))); c.fill()
    for j in range(6):
        yy = -60 + j * 60 + pull * 40
        if yy < 265: c.move_to(-150, yy); c.line_to(150, yy); c.set_source_rgba(1, .9, .6, .35); c.set_line_width(5); c.stroke()
    c.rectangle(-150, -110 + pull * 60, 300, 18); c.set_source_rgb(.95, .93, .9); c.fill()
    if dog is not None:
        c.save(); c.translate(-20, 250); c.scale(.5, .5); pup.caramelo(c, 0, 120, 1.0, T, 0, dog, 1); c.restore()
    c.restore()
    if fig:
        fx, fy, arm = fig; a = math.radians(ang); ft = (bx - 290 * math.sin(a) * -1 * 0 + 290 * math.sin(a) * 0, by + 290 * math.cos(a)) if True else None
        ft = (bx - (-290) * math.sin(a) * -1, by + 290 * math.cos(a))
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for sx in (-1, 1):
            c.move_to(fx + sx * 50, fy - 10); c.line_to(fx + (ft[0] - fx) * arm + sx * 40, fy + (ft[1] - fy) * arm); c.set_source_rgb(.36, .33, .3); c.set_line_width(26); c.stroke()
        for (rx, ry, col) in ((95, 55, (46, 132, 130)), (46, 46, (40, 26, 20))):
            c.save(); c.translate(fx, fy); c.scale(rx, ry); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*rgbf(col)); c.fill()
    F_.flush((.72, .76, 1.0) if night else (1, .97, .92))
    if sepia: F_.img = ImageOps.colorize(F_.img.convert("L"), (30, 18, 8), (240, 214, 170)).convert("RGBA")
    if arrow:
        a = math.radians(ang); dx, dy = -math.sin(a), math.cos(a); bad = math.cos(a) > .7
        sx_, sy_ = F_.scr(bx + dx * 320, by + dy * 320); ex_, ey_ = F_.scr(bx + dx * 460, by + dy * 460); d = ImageDraw.Draw(F_.img); col = RED if bad else (60, 220, 90)
        d.line((sx_, sy_, ex_, ey_), fill=col, width=int(14 * F_.z)); ang2 = math.atan2(ey_ - sy_, ex_ - sx_); L = 40 * F_.z
        d.polygon([(ex_ + math.cos(ang2) * L, ey_ + math.sin(ang2) * L), (ex_ + math.cos(ang2 + 2.3) * L, ey_ + math.sin(ang2 + 2.3) * L), (ex_ + math.cos(ang2 - 2.3) * L, ey_ + math.sin(ang2 - 2.3) * L)], fill=col)
        paste(F_.img, Tx("PÉS", int(54 * F_.z), col, 6), ex_ + 80 * F_.z, ey_ - 10)
    return F_

# ---------------- celular ----------------
GREEN = (0, 168, 132)
@functools.lru_cache(8)
def selfie_img(kind):
    f = Fr(0.5)
    if kind == "selfie": f.bg("hospital", 1.35, 980, 520); f.ch("rose_h", 960, 560, 2.3, "sorrindo", blink=False); f.flush((1, 1, 1))
    elif kind == "arvore": tree_photo(f)
    elif kind.startswith("kid"): f.bg("quintal", 1.6, 700 + 130 * int(kind[3:]), 620, sat=.4); f.ch("kid", 760, 700, 1.4, "sorrindo", blink=False, look=(.3, -.8)); f.flush(); f.img = ImageOps.colorize(f.img.convert("L"), (40, 26, 14), (236, 214, 170)).convert("RGBA")
    else: topdown(f, 0.5, 0, kid="dormindo", arrow=False); f.img = ImageEnhance.Brightness(f.img).enhance(1.25)
    return f.img.convert("RGB")
def phone(img, T, mode, t, items=(), x=960, y=560, sc=1.0, rot=-3, head=None):
    ph = Image.new("RGBA", (540, 1000), (0, 0, 0, 0)); d = ImageDraw.Draw(ph); d.rounded_rectangle((0, 0, 539, 999), 60, fill=(14, 14, 16), outline=(70, 70, 76), width=6)
    scrn = (236, 229, 221) if mode == "chat" else ((232, 236, 240) if mode == "loc" else (18, 22, 30)); d.rounded_rectangle((22, 22, 517, 977), 44, fill=scrn)
    if mode == "notif":
        d.text((270, 210), head or "03:00", font=F("anton", 150), fill=WHITE, anchor="mm"); d.text((270, 310), "madrugada", font=fI(30), fill=(190, 195, 205), anchor="mm")
        if t > .3:
            u = back((t - .3) / .35); yy = 420 + (1 - u) * -80
            d.rounded_rectangle((40, yy, 500, yy + 150), 26, fill=(245, 245, 247)); d.rounded_rectangle((60, yy + 22, 106, yy + 68), 10, fill=GREEN)
            d.text((124, yy + 26), "WhatsApp · agora", font=fI(22), fill=(110, 110, 120)); d.text((60, yy + 78), items[0], font=fI(30), fill=(20, 20, 26))
            d.text((60, yy + 114), items[1], font=fI(24), fill=(70, 70, 80))
    elif mode == "chat":
        d.rectangle((22, 40, 517, 150), fill=(0, 128, 105)); d.rounded_rectangle((22, 22, 517, 90), 44, fill=(0, 128, 105))
        d.ellipse((50, 72, 110, 132), fill=(200, 210, 205)); d.text((128, 76), "Família", font=fI(34), fill=WHITE); d.text((128, 116), "Mãe, Vó Cida, Você", font=fI(20), fill=(210, 240, 232))
        yy = 175
        for who, kind, pay in items:
            bx0 = 40; bw = 330; wc = (200, 80, 120) if who == "Mãe" else (40, 120, 200)
            if kind == "audio":
                prog, dur = pay; d.rounded_rectangle((bx0, yy, bx0 + bw + 60, yy + 120), 20, fill=WHITE)
                d.text((bx0 + 18, yy + 10), who, font=fI(22), fill=wc); d.ellipse((bx0 + 16, yy + 44, bx0 + 76, yy + 104), fill=(120, 130, 140))
                if 0 < prog < 1: d.rectangle((bx0 + 36, yy + 60, bx0 + 46, yy + 88), fill=WHITE); d.rectangle((bx0 + 52, yy + 60, bx0 + 62, yy + 88), fill=WHITE)
                else: d.polygon([(bx0 + 38, yy + 58), (bx0 + 38, yy + 90), (bx0 + 64, yy + 74)], fill=WHITE)
                for k in range(28):
                    hh = 6 + 24 * abs(math.sin(k * 1.7 + 0.5)) * (0.5 + 0.5 * abs(math.sin(k * .9))); xk = bx0 + 92 + k * 10
                    played = k / 28 < prog; amp = 1 + (0.6 * abs(math.sin(T * 14 + k)) if 0 < prog < 1 and abs(k / 28 - prog) < .12 else 0)
                    d.rounded_rectangle((xk, yy + 70 - hh * amp, xk + 5, yy + 70 + hh * amp), 2, fill=(0, 150, 120) if played else (150, 160, 168))
                d.text((bx0 + 92, yy + 94), f"0:{int(dur * prog):02d}" if 0 < prog < 1 else f"0:{int(dur):02d}", font=fI(18), fill=(110, 110, 120)); d.text((bx0 + bw, yy + 94), "03:00", font=fI(18), fill=(110, 110, 120))
                yy += 140
            elif kind == "img":
                im = selfie_img(pay).resize((400, 225)); d.rounded_rectangle((bx0, yy, bx0 + 430, yy + 282), 20, fill=WHITE); d.text((bx0 + 16, yy + 8), who, font=fI(22), fill=wc)
                ph.paste(im, (bx0 + 15, yy + 42)); yy += 302
            else:
                f_ = fI(26); d.rounded_rectangle((bx0, yy, bx0 + max(160, f_.getlength(pay) + 40), yy + 96), 20, fill=WHITE)
                d.text((bx0 + 18, yy + 8), who, font=fI(22), fill=wc); d.text((bx0 + 18, yy + 46), pay, font=f_, fill=(20, 20, 26)); yy += 116
    elif mode == "loc":
        for k in range(9): d.line((22, 120 + k * 95, 517, 90 + k * 95), fill=(205, 212, 220), width=14 if k % 3 == 0 else 5)
        for k in range(6): d.line((60 + k * 90, 22, 100 + k * 90, 977), fill=(205, 212, 220), width=14 if k % 2 else 5)
        d.rounded_rectangle((40, 40, 500, 110), 20, fill=(255, 255, 255)); d.text((270, 75), "Localização da família", font=fI(30), fill=(40, 40, 50), anchor="mm")
        r = 20 + 8 * math.sin(t * 6); px, py = 330, 420; d.ellipse((px - 60 - r, py - 60 - r, px + 60 + r, py + 60 + r), fill=(214, 28, 36, 60))
        d.polygon([(px - 34, py - 30), (px + 34, py - 30), (px, py + 44)], fill=RED); d.ellipse((px - 40, py - 84, px + 40, py - 4), fill=RED); d.ellipse((px - 16, py - 60, px + 16, py - 28), fill=WHITE)
        d.ellipse((110, 800, 150, 840), fill=(40, 110, 240), outline=WHITE, width=5); d.text((165, 808), "Você · sítio", font=fI(24), fill=(40, 40, 50))
        if t > 1.0:
            d.rounded_rectangle((40, 560, 500, 760), 24, fill=(255, 255, 255), outline=(200, 200, 205), width=3)
            d.text((60, 580), "Mãe", font=fI(44), fill=(20, 20, 26)); d.text((60, 640), "Santa Casa · plantão", font=fI(30), fill=(70, 70, 80)); d.text((60, 690), "28 km de você · agora", font=fI(30), fill=RED)
    else:
        d.ellipse((190, 150, 350, 310), fill=(46, 132, 130)); d.text((270, 230), "M", font=F("anton", 100), fill=WHITE, anchor="mm"); d.text((270, 380), "Mãe", font=fI(64), fill=WHITE, anchor="mm")
        if mode == "ring": d.text((270, 450), "chamando" + "." * (1 + int(t * 3) % 3), font=fI(32), fill=(170, 175, 185), anchor="mm")
        else:
            d.text((270, 450), f"00:{int(t):02d}", font=fI(34), fill=(120, 230, 140), anchor="mm")
            for k in range(21): hh = 10 + 60 * abs(math.sin(t * 9 + k * 0.9)) * (0.4 + 0.6 * abs(math.sin(k * 1.7))); d.rounded_rectangle((70 + k * 19, 610 - hh, 82 + k * 19, 610 + hh), 6, fill=(120, 230, 140))
        d.ellipse((215, 800, 325, 910), fill=RED)
    paste(img, ph, x, y, 1, sc, rot)
def ph_bg(F_, T, dim=.35, name="quarto"): F_.bg(name, 1.3, 1200, 600, dim=dim, tint=(.7, .8, 1.2)); glow(F_.img, 960, 560, 700, (150, 200, 255), .12)

# ---------------- outros quadros ----------------
def portrait(F_, T, t, who="vo", exp="leve", talk=None, sc=2.0):
    F_.blank((14, 10, 10)); im = F_.img; d2 = ImageDraw.Draw(im); d2.ellipse((960 - 300, 80, 960 + 300, 900), fill=(70, 52, 40), outline=(120, 84, 40), width=26)
    F_.ch(who, 960, 430, lz(t, 5, sc, sc + .15), exp, blink=False, talk=talk); F_.flush((.95, .8, .62))
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse((960 - 288, 92, 960 + 288, 888), fill=255); im.paste(Image.new("RGB", (W, H), (14, 10, 10)), (0, 0), ImageOps.invert(m))
    d2 = ImageDraw.Draw(im); d2.ellipse((960 - 300, 80, 960 + 300, 900), outline=(120, 84, 40), width=26); d2.polygon([(660, 240), (860, 80), (900, 110), (680, 290)], fill=(8, 8, 8))
    glow(im, 1500, 700, 600, (255, 170, 80), .2 + flick(T)); dark(im, .7, 960, 500, 500, 1200)
def window(F_, T, t, face=None, exp="disf0", talk=None, prints=0.0, knock=False, z=1.0, dogj=0.0, crack=0.0, lights=0.0):
    F_.bg("janela", z, 960, 520, shake=8 if knock else 0, dim=.55, tint=(.7, .8, 1.2))
    if face:
        c = F_.ctx(); c.save(); c.rectangle(700, 130, 520, 690); c.clip(); p = dict(C.EXP[exp]) if isinstance(exp, str) else dict(exp)
        if crack: p["monster"] = crack
        C.draw(c, face, p, 960, 510, 1.55, T, lipm(talk, T) if talk else None, 0, False, False, True); c.restore()
    F_.flush((.45, .5, .7)); im = F_.img
    if face: glow(im, 960, 450, 380, (120, 160, 255), .12)
    if prints > 0:
        d2 = ImageDraw.Draw(im, "RGBA"); rnd = random.Random(7); a = int(210 * prints)
        for (hx, hy, rot) in ((860, 420, -.3), (1080, 380, .25), (980, 600, .1)):
            hx, hy = F_.scr(hx, hy)
            d2.ellipse((hx - 46, hy - 40, hx + 46, hy + 50), fill=(86, 60, 36, a))
            for k in range(5):
                ang = rot - .9 + k * .45; d2.line((hx + math.sin(ang) * 30, hy - math.cos(ang) * 30, hx + math.sin(ang) * 75, hy - math.cos(ang) * 85), fill=(86, 60, 36, a), width=22)
            for _ in range(14): x_, y_ = hx + rnd.uniform(-70, 70), hy + rnd.uniform(-60, 120); d2.ellipse((x_ - 4, y_ - 4, x_ + 4, y_ + 4), fill=(80, 56, 30, a))
    if dogj > 0:
        c = F_.ctx(); pup.caramelo(c, 1060 - 120 * dogj, 1250 - 380 * math.sin(min(1, dogj) * math.pi * .8), 1.6, T, 1.0, 0, -1); F_.flush((.8, .8, .9))
    if lights > 0: glow(im, 500 + 900 * lights, 500, 700, (255, 250, 220), .6 * math.sin(math.pi * lights))
    dark(im, .55, 960, 500, 400, 1200)
def standing(F_, T, name, exp, x, sc, shadow=True, talk=None, blink=True, bgname="corredor", bgz=1.15, bgx=1000):
    """mãe de corpo inteiro no corredor, com (ou sem) sombra no chão sob a lâmpada. Devolve o pé na tela."""
    F_.bg(bgname, bgz, bgx, 560, dim=.55, tint=(.85, .85, 1.05)); c = F_.ctx(); x = F_.cx; top = 260; feet = top + 975 * sc
    g = cairo.RadialGradient(x, feet, 10, x, feet, 330); g.add_color_stop_rgba(0, 1, .85, .6, .55); g.add_color_stop_rgba(1, 1, .85, .6, 0)
    c.save(); c.translate(0, feet); c.scale(1, .35); c.translate(0, -feet); c.set_source(g); c.arc(x, feet, 330, 0, 7); c.fill(); c.restore()
    if shadow:
        c.save(); c.translate(x + 20 * sc, feet); c.scale(1, .22); c.arc(0, 0, 260 * sc, 0, 7); c.restore(); c.set_source_rgba(0, 0, 0, .85); c.fill()
        c.move_to(x - 150 * sc, feet); c.line_to(x + 150 * sc, feet); c.line_to(x + 620 * sc, feet + 230 * sc); c.line_to(x + 180 * sc, feet + 260 * sc); c.close_path(); c.set_source_rgba(0, 0, 0, .7); c.fill()
    F_.ch(name, x, top, sc, exp, talk=talk, long=True, blink=blink)
    glow(F_.img, 960, 40, 420, (255, 230, 170), .12)
    return F_.scr(x, feet)
def two_up(F_, T, A, B, la, lb, ya=190):
    imgs = []
    for fn in (A, B):
        g = Fr(T); fn(g); g.flush(); imgs.append(g.img.crop((480, 0, 1440, 1080)))
    F_.blank((6, 4, 8)); F_.img.paste(imgs[0], (0, 0)); F_.img.paste(imgs[1], (960, 0)); ImageDraw.Draw(F_.img).rectangle((954, 0, 966, 1080), fill=(6, 4, 8))
    if la: paste(F_.img, Tx(la, 50, YEL, 7), 480, ya)
    if lb: paste(F_.img, Tx(lb, 50, YEL, 7), 1440, ya)
def ring(img, x, y, r, col, w=10): ImageDraw.Draw(img).ellipse((x - r, y - r, x + r, y + r), outline=col, width=w)
def grave(F_, T, t, d, bursts):
    F_.bg("pasto", lz(t, d, 1.0, 1.15), 960, 560, dim=.45, tint=(.55, .65, 1.1)); c = F_.ctx(); n = sum(1 for b in bursts if T >= b); gx, gy = 960, 860
    c.save(); c.translate(gx, gy); c.scale(1, .32); c.arc(0, 0, 300, math.pi, 2 * math.pi); c.restore(); c.set_source_rgb(.28, .2, .14); c.fill()
    c.rectangle(gx - 14, gy - 330, 28, 300); c.rectangle(gx - 90, gy - 270, 180, 26); c.set_source_rgb(.42, .3, .2); c.fill()
    for i, b in enumerate(bursts):
        u = T - b
        if 0 <= u < 1.4:
            up = math.sin(min(1, u / .5) * math.pi / 2) * (1 - max(0, u - .9) / .5)
            c.save(); c.translate(gx + 40, gy - 30 - 140 * up); c.rotate(-.25); c.rectangle(-180, -45, 360, 90); c.set_source_rgb(.35, .22, .12); c.fill_preserve(); c.set_source_rgb(.1, .06, .03); c.set_line_width(6); c.stroke(); c.restore()
            rnd = random.Random(i)
            for _ in range(40): a = rnd.uniform(math.pi, 2 * math.pi); r = rnd.uniform(80, 360) * min(1, u * 2); c.new_sub_path(); c.arc(gx + math.cos(a) * r, gy - 20 + math.sin(a) * r * .7 + 200 * u * u, rnd.uniform(4, 11), 0, 7); c.set_source_rgb(.3, .2, .12); c.fill()
    F_.flush((.7, .7, .9)); im = F_.img; x_, y_ = F_.scr(gx, gy - 257); paste(im, Tx("LÁZARO", int(48 * F_.z), (230, 220, 200), 6, "bebas"), x_, y_)
    if n: paste(im, Tx(f"{n}/3", 150, YEL, 10), 1650, 170)
    dark(im, .5, 960, 600, 400, 1200)
@functools.lru_cache(64)
def _fog(q, a):
    lay = Image.new("RGBA", (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); T = q / 10
    for k in range(14): x = ((k * 260 + T * (25 + k % 3 * 10)) % (W + 600) - 300) / 4; y = (700 + (k % 4) * 90) / 4; d.ellipse((x - 80, y - 18, x + 80, y + 18), fill=(220, 225, 235, int(70 * a / .35)))
    return lay.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR)
def fog(img, T, a=.35): img.alpha_composite(_fog(int(T * 10), a))
def salt_burst(img, T, t0, cx=960, cy=460):
    u = T - t0
    if u < 0 or u > 1.8: return
    d = ImageDraw.Draw(img, "RGBA"); rnd = random.Random(11)
    for _ in range(260):
        a = rnd.uniform(-1.2, 1.2); sp = rnd.uniform(300, 1300); x = cx - 700 + 700 * min(1, u * 4) + math.cos(a) * sp * u * .5; y = cy + 250 - 250 * min(1, u * 4) + math.sin(a) * sp * u * .7 + 400 * u * u
        r = rnd.uniform(3, 9); al = int(255 * max(0, 1 - u / 1.6)); d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 250, 245, al))
def salt_line(F_, n):
    d2 = ImageDraw.Draw(F_.img); rnd = random.Random(3)
    for i in range(n): x, y = F_.scr(rnd.uniform(520, 1400), 1000 + rnd.uniform(-14, 14)); r = rnd.uniform(3, 7) * F_.z; d2.ellipse((x - r, y - r, x + r, y + r), fill=(248, 248, 244))
def mini_bed(img, x, y, ang, col=(110, 12, 12), sc=1.0):
    d = ImageDraw.Draw(img); r = math.radians(ang)
    def P(px, py): return (x + (px * math.cos(r) - py * math.sin(r)) * sc, y + (px * math.sin(r) + py * math.cos(r)) * sc)
    d.polygon([P(-60, -110), P(60, -110), P(60, 110), P(-60, 110)], outline=col, width=6); d.line([P(-60, -60), P(60, -60)], fill=col, width=5); d.ellipse((x - 24 * sc, y - 100 * sc, x + 24 * sc, y - 66 * sc), outline=col, width=4)

def fade_bottom(img, y0, y1, col=(0, 0, 0), x0=0, x1=W):
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    for y in range(int(y0), int(min(H, y1 + 1)), 4): d.rectangle((x0, y, x1, y + 4), fill=int(255 * min(1, (y - y0) / max(1, y1 - y0))))
    if y1 < H: d.rectangle((x0, y1, x1, H), fill=255)
    img.paste(Image.new("RGB", (W, H), col), (0, 0), m)
DOORWAY = (769, 34, 1190, 1065)
def doorway(F_, T, name="rose_hn", exp="disf0", talk=None, z=1.0, sc=0.95, blink=False, tilt=0.0):
    """mãe parada na porta aberta do quarto (busto recortado na porta, corpo some no escuro)."""
    F_.bg("porta_ab", z, 980, 540, dim=.8, tint=(.75, .8, 1.1)); x0, y0, x1, y1 = DOORWAY
    g = Fr(T); g.blank((0, 0, 0)); g.z, g.cx, g.cy = F_.z, F_.cx, F_.cy; g.ch(name, 980, 400, sc, exp, talk=talk, blink=blink, tilt=tilt); g.flush((.7, .68, .78))
    a0 = F_.scr(x0, y0); a1 = F_.scr(x1, y1); gi = g.img.convert("RGB"); fade_bottom(gi, F_.scr(0, 650)[1], F_.scr(0, 830)[1])
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((a0[0], a0[1], a1[0], a1[1]), fill=255); F_.img.paste(gi, (0, 0), m)
    glow(F_.img, 980, 380, 420, (255, 200, 150), .1); dark(F_.img, .55, 980, 420, 350, 1150)
def farmom(F_, T, name, exp, x=960, y=560, sc=.42, talk=None, blink=True, col=(30, 22, 16)):
    g = Fr(T); g.blank((0, 0, 0)); g.z, g.cx, g.cy = F_.z, F_.cx, F_.cy; g.ch(name, x, y, sc, exp, talk=talk, blink=blink); g.flush((.9, .85, .8))
    a = np.asarray(g.surf_alpha) if False else None
    gi = g.img; F_.flush()
    fy0 = F_.scr(0, y + 150 * sc)[1]; fy1 = F_.scr(0, y + 330 * sc)[1]; lay = gi.convert("RGBA"); al = np.asarray(lay)[:, :, :3].max(2) > 8
    mask = Image.fromarray((al * 255).astype(np.uint8)); fm = Image.new("L", (W, H), 255); dd = ImageDraw.Draw(fm)
    for yy in range(int(fy0), int(fy1), 3): dd.rectangle((0, yy, W, yy + 3), fill=int(255 * (1 - (yy - fy0) / max(1, fy1 - fy0))))
    dd.rectangle((0, int(fy1), W, H), fill=0); mask = Image.fromarray((np.asarray(mask).astype(np.float32) * np.asarray(fm) / 255).astype(np.uint8))
    F_.img.paste(gi.convert("RGB"), (0, 0), mask)
HOUSE = dict(q=(360, 140, 860, 540), s=(360, 540, 860, 940), c=(860, 140, 1060, 940), k=(1060, 140, 1560, 940))
def plan(F_, T, salt=(0.0, 0.0), kitchen_x=0.0, steps=None, steps_n=0, z=1.0, cx=960, cy=540, labels=True, hl=None):
    """planta da casa vista de cima: sal na porta da frente e na janela; porta da cozinha sem sal; pegadas de terra."""
    F_.blank((14, 10, 8)); F_.z, F_.cx, F_.cy = z, cx, cy; c = F_.ctx()
    cols = dict(q=(122, 84, 54), s=(132, 92, 60), c=(110, 76, 50), k=(150, 120, 90))
    for k_, (x0, y0, x1, y1) in HOUSE.items(): c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgb(*rgbf(cols[k_])); c.fill()
    c.set_source_rgb(*rgbf((40, 26, 18))); c.set_line_width(26); c.rectangle(360, 140, 1200, 800); c.stroke()
    c.set_line_width(16)
    for (a_, b_) in (((860, 140), (860, 330)), ((860, 430), (860, 940)), ((1060, 140), (1060, 470)), ((1060, 570), (1060, 940)), ((360, 540), (860, 540))):
        c.move_to(*a_); c.line_to(*b_); c.stroke()
    for (x0, y0, x1, y1) in ((560, 928, 680, 952), (1548, 600, 1572, 720), (520, 128, 700, 152)): c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgb(*rgbf((150, 120, 90))); c.fill()
    c.rectangle(520, 132, 180, 16); c.set_source_rgb(.6, .75, .9); c.fill()
    rnd = random.Random(4)
    for (sx0, sx1, sy0, sy1, u) in ((550, 690, 900, 925, salt[0]), (515, 705, 155, 175, salt[1])):
        for _ in range(int(90 * u)): c.new_sub_path(); c.arc(rnd.uniform(sx0, sx1), rnd.uniform(sy0, sy1), rnd.uniform(4, 7), 0, 7); c.set_source_rgb(.98, .98, .96); c.fill()
    if steps:
        for i, (x, y, a) in enumerate(steps[:steps_n]):
            c.save(); c.translate(x, y); c.rotate(a); sx = 1 if i % 2 else -1; c.translate(sx * 14, 0); c.scale(1, 1.7); c.arc(0, 0, 13, 0, 7); c.restore(); c.set_source_rgba(.25, .16, .08, .9); c.fill()
    F_.flush((.75, .78, 1.0)); im = F_.img
    if labels:
        for txt, (x, y) in (("SEU QUARTO", (610, 300)), ("SALA", (610, 740)), ("COZINHA", (1310, 400)), ("CORREDOR", (960, 700))):
            sx_, sy_ = F_.scr(x, y); paste(im, Tx(txt, int(40 * F_.z), (240, 230, 210), 5, "bebas"), sx_, sy_, 1, 1, 90 if txt == "CORREDOR" else 0)
        for txt, (x, y), ok in (("PORTA DA FRENTE", (620, 870), salt[0] > .9), ("JANELA", (610, 200), salt[1] > .9), ("PORTA DA COZINHA", (1310, 560), False)):
            if txt == "PORTA DA COZINHA" and kitchen_x <= 0: continue
            if txt != "PORTA DA COZINHA" and not ok: continue
            sx_, sy_ = F_.scr(x, y); col = (60, 230, 90) if ok else RED; paste(im, Tx(txt + (": COM SAL" if ok else ": SEM SAL"), int(44 * F_.z), col, 6), sx_, sy_, kitchen_x if txt == "PORTA DA COZINHA" else 1)
    if hl:
        x, y = F_.scr(*hl); ring(im, x, y, 110 * F_.z, RED, 12)
    return F_
def trail(pts, spacing=46):
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0) + math.pi / 2; n = int(L / spacing)
        out += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, a) for i in range(n)]
    return out
TR_FRONT = trail([(620, 920), (620, 640), (960, 600), (960, 380), (880, 380)]) + trail([(880, 400), (990, 420), (990, 640), (650, 660), (650, 930)])
TR_KITCH = trail([(1540, 660), (1250, 660), (1100, 520), (960, 520), (960, 380), (880, 380)])
# ================= Página 3: cenários e quadros novos =================
import base as B
BOX["telhado"] = ("telhado", 0, 150, 1024); BOX["telha"] = ("quarto_telha", 0, 200, 1024); BOX["mangueira"] = ("mangueira", 0, 220, 1024); BOX["banheiro"] = ("banheiro_porta", 0, 250, 1024)
B.LBL_K.clear(); B.LBL_K.update({"c3": ("NO TELHADO", CYAN), "g3": ("NO TELHADO", CYAN), "c5": ("ÁUDIO DA MÃE", (240, 130, 170)), "d5": ("ÁUDIO · CELULAR DA VÓ", YEL),
    "d6": ("ÁUDIO · CELULAR DA VÓ", YEL), "d8": ("VIDEOCHAMADA", (240, 130, 170)), "d10": ("NA JANELA", CYAN), "e3": ("NA JANELA", RED), "b3": ("NA MANGUEIRA", RED),
    "g4": ("NA COZINHA", (240, 130, 170)), "g9": ("NO CORREDOR", CYAN), "g15": ("VOCÊ", (120, 200, 255)), "g17": ("ROMÃOZINHO", RED), "a9": ("VÓ CIDA · caderno", YEL)})
B.LABEL.update({"R": ("???", RED), "K": ("VOCÊ", (120, 200, 255))})
EAVE = 382          # linha de cima das telhas no cenário "telhado" (coordenadas do cenário 1920x1080 antes do zoom)
def rnd_pts(seed, n, x0, x1, y0, y1): r = random.Random(seed); return [(r.uniform(x0, x1), r.uniform(y0, y1)) for _ in range(n)]
def sepia(F_, a=1.0):
    g = ImageOps.colorize(F_.img.convert("L"), (36, 22, 10), (240, 214, 168)).convert("RGBA"); F_.img = Image.blend(F_.img.convert("RGBA"), g, a) if a < 1 else g
def tooth(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-16, -10); c.curve_to(-18, -26, 18, -26, 16, -10); c.line_to(12, 8); c.curve_to(10, 26, 4, 30, 3, 14); c.line_to(-3, 14); c.curve_to(-4, 30, -10, 26, -12, 8); c.close_path()
    c.set_source_rgb(.98, .97, .92); c.fill_preserve(); c.set_source_rgb(.25, .2, .18); c.set_line_width(2.5); c.stroke(); c.restore()
def stone(c, x, y, r, seed=0):
    rr = random.Random(seed); c.save(); c.translate(x, y); c.move_to(r, 0)
    for k in range(1, 9): a = k * math.pi / 4; q = r * rr.uniform(.75, 1.1); c.line_to(math.cos(a) * q, math.sin(a) * q * .8)
    c.close_path(); c.set_source_rgb(.45, .42, .4); c.fill_preserve(); c.set_source_rgb(.15, .13, .12); c.set_line_width(2.5); c.stroke(); c.restore()
def bone(c, x, y, L, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.rectangle(-L / 2, -6, L, 12)
    for sx in (-1, 1):
        for sy in (-1, 1): c.new_sub_path(); c.arc(sx * L / 2, sy * 7, 9, 0, 7)
    c.set_source_rgb(.93, .89, .78); c.fill_preserve(); c.set_source_rgb(.35, .3, .22); c.set_line_width(2.2); c.stroke(); c.restore()
def dust(img, T, h, x, y, n=40, spread=260):
    u = T - h
    if not (0 <= u < 1.8): return
    d = ImageDraw.Draw(img, "RGBA"); r = random.Random(int(h * 100))
    for _ in range(n):
        px = x + r.uniform(-spread, spread) * (.3 + u * .4); py = y + r.uniform(0, 40) + 520 * u * u * r.uniform(.6, 1.2); s = r.uniform(2, 6); al = int(200 * max(0, 1 - u / 1.8))
        d.ellipse((px - s, py - s, px + s, py + s), fill=(190, 150, 110, al))
def ceiling(F_, T, t, hits=(), z=1.0, cx=960, cy=560, night=True, toc=True):
    sh = 14 if any(0 <= T - h < .22 for h in hits) else 0
    F_.bg("telha", z, cx, cy, shake=sh, dim=.72 if night else .95, tint=(.7, .75, 1.1) if night else (1.05, 1, .95)); im = F_.img
    for i, h in enumerate(hits):
        x, y = rnd_pts(int(h * 10), 1, 500, 1400, 150, 500)[0]; sx, sy = F_.scr(x, y); dust(im, T, h, sx, sy)
        if toc and 0 <= T - h < .7: paste(im, Tx("TOC", 110, (240, 230, 210), 8), sx, sy - 30, max(0, 1 - (T - h) / .7), 1 + (T - h) * .4, (-8, 6, -3, 9)[i % 4])
    if night: glow(im, 960, 300, 600, (140, 170, 255), .14); dark(im, .4, 960, 500, 420, 1200)
def roof(F_, T, t, who=None, exp="disf0", talk=None, ladder=0.0, day=False, z=1.0, cx=1180, cy=480, blink=False, look=None, stones=(), tooth_at=None, x=1180, sc=1.25, rise=1.0, laugh=0.0, tilt=0.0):
    F_.bg("telhado", z, cx, cy, dim=1.0 if day else .62, tint=(1.08, .95, .82) if day else (.62, .72, 1.12))
    c = F_.ctx()
    if ladder > 0:   # escada encostada na parede, de baixo até a beira do telhado
        top = 1120 - (1120 - 455) * ease(ladder)
        for xr in (1440, 1560): c.move_to(xr - 40, 1120); c.line_to(xr, top); c.set_source_rgb(.36, .24, .14); c.set_line_width(20); c.stroke()
        yy = 1080
        while yy > top + 20: f = (yy - top) / (1120 - top + 1e-3); c.move_to(1400 + 40 * (1 - f) + 2, yy); c.line_to(1520 + 40 * (1 - f) - 2, yy); c.set_line_width(12); c.stroke(); yy -= 90
    if tooth_at: tooth(c, *tooth_at, 1.8)
    for (sx0, h) in stones:
        u = T - h
        if 0 <= u < 1.6: px = sx0 + 260 * u; py = EAVE - 30 + 30 * abs(math.sin(u * 9)) * max(0, 1 - u) + (max(0, u - .9) ** 2) * 900; stone(c, px, py, 14, int(h * 7))
    F_.flush((1, 1, 1) if day else (.62, .7, 1.05))
    if who:
        g = Fr(T); g.blank((0, 0, 0)); g.z, g.cx, g.cy = F_.z, F_.cx, F_.cy; yb = EAVE - 120 + (1 - rise) * 380
        g.ch(who, x, yb, sc, exp, talk=talk, blink=blink, look=look, tilt=tilt + (.06 * math.sin(T * 30) if laugh else 0), body=True); g.flush((.75, .8, 1.0) if not day else (1, 1, 1))
        _, ey = F_.scr(0, EAVE + 6); al = (np.asarray(g.img)[:, :, :3].max(2) > 6).astype(np.uint8) * 255; al[int(max(0, ey)):, :] = 0
        F_.img.paste(g.img.convert("RGB"), (0, 0), Image.fromarray(al))
        glow(F_.img, *F_.scr(x, yb - 40), 380, (150, 180, 255), .08)
    if not day: dark(F_.img, .5, 1100, 420, 420, 1200)
def tree_photo(f):
    f.bg("quintal", 1.25, 1150, 640, dim=.95, tint=(1.05, .95, .85)); c = f.ctx()
    f.ch("kidg", 900, 760, .9, "sorrindo", blink=False, look=(.6, -.9)); tooth(c, 1220, 380, .6); f.flush()
    d = ImageDraw.Draw(f.img, "RGBA")
    for (x, y, r) in ((60, 80, 260), (1860, 60, 300), (30, 1040, 240), (1890, 1050, 280)):   # folhas na frente (foto tirada de dentro da árvore)
        for k in range(14): a = k * 0.45; d.ellipse((x + math.cos(a) * r * .6 - 90, y + math.sin(a) * r * .5 - 40, x + math.cos(a) * r * .6 + 90, y + math.sin(a) * r * .5 + 40), fill=(28, 60, 30, 245))
def mango(F_, T, t, eyes=0.0, shake=0.0, z=1.0, txt=None, night=True):
    F_.bg("mangueira", z, 1060 + 6 * shake * math.sin(T * 40), 470 + 4 * shake * math.cos(T * 33), dim=.55 if night else 1.0, tint=(.6, .72, 1.05) if night else (1.08, .95, .82))
    im = F_.img
    if eyes > 0:
        for ex_ in (-26, 26):
            x, y = F_.scr(1080 + ex_, 330); bl = 1 if (T % 2.7) > .15 else .1; r = 9 * F_.z
            glow(im, x, y, int(50 * F_.z), (255, 60, 30), .5 * eyes); ImageDraw.Draw(im).ellipse((x - r, y - r * bl, x + r, y + r * bl), fill=(255, 230, 120))
    if txt and t > .3: paste(im, Tx(txt, 100, (255, 240, 200), 8), 1300, 260, min(1, (t - .3) / .2), 1, 6 * math.sin(T * 9))
    if night: dark(im, .55, 1060, 420, 380, 1150)
def sill(F_, T, t, ts):
    F_.blank((120, 160, 210)); c = F_.ctx()
    g = cairo.LinearGradient(0, 0, 0, 640); g.add_color_stop_rgb(0, .55, .72, .92); g.add_color_stop_rgb(1, .9, .88, .8); c.rectangle(0, 0, W, 640); c.set_source(g); c.fill()
    c.rectangle(0, 0, 140, 1080); c.rectangle(W - 140, 0, 140, 1080); c.set_source_rgb(.42, .27, .15); c.fill()
    c.rectangle(0, 600, W, 480); c.set_source_rgb(.55, .36, .2); c.fill()
    for k in range(7): c.move_to(0, 640 + k * 64); c.line_to(W, 640 + k * 64 + 6); c.set_source_rgba(.25, .14, .06, .5); c.set_line_width(4); c.stroke()
    c.rectangle(0, 590, W, 30); c.set_source_rgb(.35, .22, .12); c.fill()
    u = [ease((T - x) / .35) for x in ts]
    if u[0] > 0: stone(c, 480, 760 - 60 * (1 - u[0]), 95, 3)
    if u[1] > 0:
        for j, (bx, by, rot) in enumerate(((880, 740, .3), (1020, 800, -.5), (950, 690, 1.2), (1090, 720, .1), (900, 840, -1.0))): bone(c, bx, by - 60 * (1 - u[1]), 230, rot)
    if u[2] > 0: tooth(c, 1440, 760 - 60 * (1 - u[2]), 4.6, .2)
    F_.flush((1.05, 1, .95)); im = F_.img
    for x, lab, uu in ((480, "PEDRINHA", u[0]), (980, "OSSO DE GALINHA", u[1]), (1440, "O SEU DENTE", u[2])):
        if uu > .5: paste(im, Tx(lab, 54, WHITE, 7), x, 930, 1, back((uu - .5) * 2))
    if u[2] > .9: ring(im, 1440, 760, 170, RED, 12)
    glow(im, 960, 200, 900, (255, 240, 200), .15)
def plate(F_, T, t, tf):
    F_.blank((90, 58, 34)); c = F_.ctx()
    for k in range(9): c.move_to(0, k * 130 + 20); c.line_to(W, k * 130 + 40); c.set_source_rgba(.2, .1, .04, .5); c.set_line_width(6); c.stroke()
    c.save(); c.translate(960, 560); c.scale(1, .62); c.arc(0, 0, 420, 0, 7); c.restore(); c.set_source_rgb(.95, .95, .93); c.fill_preserve(); c.set_source_rgb(.3, .3, .32); c.set_line_width(5); c.stroke()
    c.save(); c.translate(960, 560); c.scale(1, .62); c.arc(0, 0, 330, 0, 7); c.restore(); c.set_source_rgba(.8, .8, .82, .7); c.set_line_width(4); c.stroke()
    rr = random.Random(2)
    for _ in range(160): x = 960 + rr.gauss(0, 120); y = 520 + rr.gauss(0, 60); c.new_sub_path(); c.arc(x, y, rr.uniform(10, 22), 0, 7); c.set_source_rgb(.96, .78 + rr.uniform(-.05, .05), .25); c.fill()
    if T > tf:
        u = T - tf; y = -60 + min(1, u / .35) * 700 - (60 * abs(math.sin((u - .35) * 12)) * max(0, 1 - (u - .35) * 2) if u > .35 else 0)
        tooth(c, 1180, min(640, y), 2.4, u * 3 if u < .5 else 1.5)
    F_.flush((1.05, 1, .95))
    if T > tf + .3: paste(F_.img, Tx("CREC!", 150, YEL, 10), 600, 230, 1, back((T - tf - .3) / .25), -6)
def throw(F_, T, t, tt):
    F_.bg("quintal", lz(t, 6, 1.1, 1.0), 900, 560, dim=.9, tint=(1.12, .9, .72)); c = F_.ctx(); F_.ch("kidg", 520, 760, 1.5, ex("leve", "sorrindo", (T - tt) / .4), look=(.7, -.8), tilt=-.1)
    if T > tt:
        u = min(1, (T - tt) / 1.2); x = 600 + 900 * u; y = 600 - 520 * math.sin(u * math.pi * .85) + 80 * u; tooth(c, x, y, .9, u * 9)
    F_.flush((1.05, .9, .8)); wash(F_.img, (255, 160, 60), .1)
def heights(F_, T, t):
    F_.bg("parede", 1.0, 960, 540, dim=1.05, tint=(1.05, 1, .92)); im = F_.img; d = ImageDraw.Draw(im); col = (60, 50, 70)
    marks = [(780, "jan · 10 anos"), (690, "jul"), (600, "jan · 11 anos"), (510, "jul"), (420, "jan · 12 anos"), (420, "hoje")]
    n = min(len(marks), int(t / .55) + 1)
    for i, (y, lab) in enumerate(marks[:n]):
        x0 = 860 if i < 5 else 860; d.line((x0, y, x0 + 200, y + 2), fill=RED if i == 5 else col, width=7 if i == 5 else 5)
        d.text((x0 + 220 if i < 5 else x0 - 230, y - 34), lab, font=F("caveat", 56), fill=RED if i == 5 else col)
    if n >= 6: ring(im, 960, 420, 150, RED, 10)
def mirror(F_, T, t, z=1.0, exp="sorrindo", zoom_mouth=0.0):
    F_.bg("banheiro", 1.0, 960, 540, dim=.95); im = F_.img; d2 = ImageDraw.Draw(im); cx, cy, rx, ry = 960, 470, 330, 420
    d2.ellipse((cx - rx - 26, cy - ry - 26, cx + rx + 26, cy + ry + 26), fill=(120, 84, 40))
    g = Fr(T); g.bg("corredor", 1.6, 960, 500, dim=.8); g.ch("kidg" if False else "kid", 960, 470, 2.1, exp, blink=True, look=(0, .1)); g.flush((1, .97, .92))
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=255); im.paste(g.img.convert("RGB"), (0, 0), m)
    d2 = ImageDraw.Draw(im, "RGBA"); d2.polygon([(cx - 240, cy - 300), (cx - 120, cy - 380), (cx - 90, cy - 350), (cx - 210, cy - 270)], fill=(255, 255, 255, 60))
    if zoom_mouth > 0:
        zz = 1 + 1.2 * ease(zoom_mouth); mx_, my_ = 960, 470 + 68 * 2.1 + 130 * ease(zoom_mouth); box = (mx_ - 960 / zz, my_ - 540 / zz, mx_ + 960 / zz, my_ + 540 / zz); F_.img = im.crop(tuple(int(v) for v in box)).resize((W, H), Image.BILINEAR)
def lantern_mom(F_, T, t, name="rose", exp="medo", talk=None, z=1.0, lamp=1.0, blink=True):
    F_.bg("coz_porta", z, 1000, 600, dim=.42, tint=(.7, .75, 1.05)); farmom(F_, T, name, exp, 1000, 470, .95, talk=talk, blink=blink)
    if lamp > 0: glow(F_.img, *F_.scr(1180, 760), 520, (255, 205, 120), .45 * lamp * (1 + flick(T, .3))); glow(F_.img, *F_.scr(1000, 420), 380, (255, 200, 140), .18 * lamp)
    dark(F_.img, .5, 1000, 520, 380, 1150)
def romao_road(F_, T, t, z=1.0, x=960, walk=0.0, fade=1.0, exp="disf1", talk=None, sepia_=False, night=True, run=0.0):
    F_.bg("estrada", z, 960, 560, dim=.5 if night else 1.0, tint=(.6, .68, 1.1) if night else (1.05, .95, .85)); bob = abs(math.sin(T * (8 + 6 * run))) * 14 * walk
    F_.ch("romao", x, 560 - bob, .95, exp, blink=True, tilt=.06 * math.sin(T * 4) * walk, talk=talk); F_.flush((.7, .72, .85) if night else (1, 1, 1)); fade_bottom(F_.img, 800, 1040, (40, 44, 58) if night else (150, 120, 90))
    if night: fog(F_.img, T, .4); dark(F_.img, .5, 960, 520, 380, 1150)
    if sepia_: sepia(F_)
    if fade < 1: wash(F_.img, (30, 34, 50), 1 - fade)
def marmita(F_, T, t, open_=1.0):
    F_.blank((60, 40, 24)); c = F_.ctx(); c.save(); c.translate(960, 560)
    c.rectangle(-380, -230, 760, 460); c.set_source_rgb(.72, .72, .74); c.fill_preserve(); c.set_source_rgb(.2, .2, .22); c.set_line_width(8); c.stroke()
    c.rectangle(-350, -200, 700, 400); c.set_source_rgb(.95, .93, .86); c.fill()
    rr = random.Random(5)
    for _ in range(90): c.new_sub_path(); c.arc(rr.uniform(-330, -40), rr.uniform(-180, 180), rr.uniform(10, 18), 0, 7); c.set_source_rgb(.97, .96, .92); c.fill_preserve(); c.set_source_rgb(.8, .78, .72); c.set_line_width(1.5); c.stroke()
    for j, (bx, by, rot) in enumerate(((120, -80, .4), (200, 40, -.6), (90, 110, 1.1), (250, -120, .2))): bone(c, bx, by, 150, rot)
    c.restore()
    if open_ < 1: c.rectangle(580, 330 - 900 * (1 - open_) * 0, 760, 460 * (1 - open_)); c.set_source_rgb(.62, .62, .64); c.fill()
    F_.flush(); sepia(F_)
def two_kids(F_, T, u=0.0, real_exp="pavor", copy_exp="pavor", dog=True):
    def kidwall(g, name, exp, blink, growl=False):
        g.bg("corredor", 1.4, 960, 560, dim=.42, tint=(.8, .75, .9)); g.ch(name, 960, 560, 2.0, exp, blink=blink, look=(0, .05))
        if growl: g.dog(760, 1080, 1.0, 1.0, 0, 1)
        g.flush((1, .92, .82)); glow(g.img, 960, 600, 520, (255, 200, 130), .22)
    two_up(F_, T, lambda g: kidwall(g, "kid", ex(copy_exp, "disf1", u) if u else copy_exp, False, dog), lambda g: kidwall(g, "kidg", real_exp, True), "A", "B", ya=950)
    qt(F_.img, txt="QUAL É O FILHO DELA?")
def wall_lamp(g, name, exp, blink=True, tilt=0.0):
    g.bg("coz_porta", 1.25, 1000, 560, dim=.45, tint=(.75, .78, 1.05)); g.ch(name, 980, 600, 1.9, exp, blink=blink, tilt=tilt); g.flush((1, .92, .82))
    glow(g.img, 1180, 900, 520, (255, 205, 120), .45 * (1 + flick(g.T, .3))); glow(g.img, 980, 520, 420, (255, 200, 140), .2)
def roof_g(g, mon=0.0):
    roof(g, g.T, 0, "rose_nm", ex("disf0", "monstro", mon) if mon else "disf0", z=1.7, cx=960, cy=330, x=960, sc=1.55, ladder=0.0, blink=False)
def vcall_frame(T, talk=None, exp="medo"):
    g = Fr(T); g.bg("hospital", 1.4, 1150, 500, dim=.95); g.ch("rose_h", 1150, 540, 2.1, exp, talk=talk, look=(0, .1)); g.flush((.95, 1, 1)); return g.img.convert("RGB")
def vcall(F_, T, t, talk=None, exp="medo", sc=1.0, x=960):
    ph_bg(F_, T, .3); fr = vcall_frame(T, talk, exp).crop((690, 60, 1610, 1080)).resize((496, 954)); ph = Image.new("RGBA", (540, 1000), (0, 0, 0, 0)); d = ImageDraw.Draw(ph)
    d.rounded_rectangle((0, 0, 539, 999), 60, fill=(14, 14, 16), outline=(70, 70, 76), width=6); m = Image.new("L", (496, 954), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 495, 953), 44, fill=255); ph.paste(fr, (22, 22), m)
    d.rounded_rectangle((150, 50, 390, 100), 25, fill=(0, 0, 0)); d.text((270, 75), "Mãe · 00:%02d" % int(t), font=fI(26), fill=WHITE, anchor="mm"); d.ellipse((60, 60, 84, 84), fill=RED if int(T * 2) % 2 else (90, 10, 10))
    d.ellipse((215, 860, 325, 970), fill=RED); paste(F_.img, ph, x, 560, 1, sc, -2)
def gallery(F_, T, t):
    ph_bg(F_, T, .25); ph = Image.new("RGBA", (540, 1000), (0, 0, 0, 0)); d = ImageDraw.Draw(ph); d.rounded_rectangle((0, 0, 539, 999), 60, fill=(14, 14, 16), outline=(70, 70, 76), width=6)
    d.rounded_rectangle((22, 22, 517, 977), 44, fill=(18, 18, 22)); d.text((270, 75), "Galeria · Vó Cida", font=fI(30), fill=WHITE, anchor="mm"); d.text((270, 115), "127 fotos", font=fI(22), fill=(170, 170, 180), anchor="mm")
    n = int(min(24, t * 9)) + 1
    for i in range(n):
        r_, cI = divmod(i, 4); im = selfie_img("kid" + str(i % 5)).resize((112, 112)); ph.paste(im, (34 + cI * 120, 150 + r_ * 120))
    paste(F_.img, ph, 960, 560, 1, lz(t, 4, 1.0, 1.15), -3)
def morph(F_, T, t, d):
    F_.bg("corredor", lz(t, d, 1.5, 1.8), 960, 560, dim=.42, tint=(.8, .75, .9)); u = ease((t - 2.0) / 3.0)
    if u < 1: F_.ch("kid", 960, 560 + 120 * u, 2.0 * (1 - .4 * u), "pavor" if u < .1 else "disf1", blink=False); F_.flush((1 - .5 * u, .92 - .45 * u, .82 - .4 * u))
    g = Fr(T); g.blank((0, 0, 0)); g.z, g.cx, g.cy = F_.z, F_.cx, F_.cy; g.ch("romao", 960, 600, 1.35, "chorando" if t > d - 2.5 else "triste", blink=True); g.flush((1, .92, .82))
    if u > 0:
        al = (np.asarray(g.img)[:, :, :3].max(2) > 6).astype(np.float32) * u; F_.img.paste(g.img.convert("RGB"), (0, 0), Image.fromarray((al * 255).astype(np.uint8)))
    glow(F_.img, 960, 600, 520, (255, 200, 130), .2); dark(F_.img, .45, 960, 560, 380, 1150)
def curse_page(F_, T, t, a, b):
    a = min(a, SEG["f6"][0] + .4)
    F_.blank(); page(F_.img, T, None, ["Você nunca vai crescer.", "Nunca vai morrer.", "E nunca vai ter descanso."], a, b, (90, 10, 10), 120); sepia(F_, .55); dark(F_.img, .5, 960, 540, 450, 1200)
def caderno_boy(F_, T, t):
    F_.blank(); page(F_.img, T, "Página 3", ["Se cair pedra no telhado", "de madrugada: não sobe."], 0, .1, (110, 12, 12), 100); c = F_.ctx(); u = ease((t - .3) / 1.5)
    col = (110 / 255, 12 / 255, 12 / 255); c.set_source_rgb(*col); c.set_line_width(6)
    c.move_to(1050, 900); c.line_to(1350, 650); c.line_to(1650, 900); c.stroke()   # telhado
    for k in range(6): c.move_to(1080 + k * 50, 900 - k * 42 + 8); c.line_to(1105 + k * 50, 880 - k * 42 + 8); c.stroke()
    if u > .3:
        c.new_sub_path(); c.arc(1400, 610, 34, 0, 7); c.stroke(); c.move_to(1400, 644); c.line_to(1400, 720); c.stroke(); c.move_to(1400, 670); c.line_to(1350, 640); c.move_to(1400, 670); c.line_to(1450, 640); c.stroke()
        c.move_to(1400, 720); c.line_to(1360, 760); c.move_to(1400, 720); c.line_to(1440, 760); c.stroke(); c.move_to(1385, 620); c.curve_to(1393, 632, 1407, 632, 1415, 620); c.stroke()
    F_.flush()
    if u > .7: paste(F_.img, Tx("hihihi", 70, (110, 12, 12), 0, "caveat"), 1580, 560, min(1, (u - .7) * 4), 1, -8)

# ---------------- cenas ----------------
SC = {}
def S(k):
    def deco(f): SC[k] = f; return f
    return deco
HITS_C1 = []
@S("c1")
def _(F_, T, t, d):
    h = [wt("c1", "toc", 2) + .05]; h += [h[0] + 1.25]
    ceiling(F_, T, t, h, z=lz(t, d, 1.0, 1.15)); tag(F_.img, "03:00", t - .2, INK)
@S("c2")
def _(F_, T, t, d): ceiling(F_, T, t, (), z=lz(t, d, 1.15, 1.6), cy=lz(t, d, 560, 380)); wash(F_.img, (0, 0, 0), .15 * ease(t / d))
SC["c3"] = lambda F_, T, t, d: roof(F_, T, t, "rose_nm", ex("disf0", "disf1", t / d), talk="c3", z=lz(t, d, 1.15, 1.45), cx=1180, cy=420, look=(-.1, .5))
@S("c4")
def _(F_, T, t, d):
    tv = wt("c4", "celular", 2.5)
    if T < tv - .2: roof(F_, T, t, "rose_nm", "disf1", z=1.45, cx=1180, cy=420, look=(-.1, .5))
    else: ph_bg(F_, T); phone(F_.img, T, "notif", T - tv, ("Mãe", "Mensagem de voz · 0:05"), x=960 + (8 * math.sin(T * 60) if T - tv < 1 else 0))
@S("c5")
def _(F_, T, t, d): ph_bg(F_, T); phone(F_.img, T, "chat", t, [("Mãe", "audio", (max(.01, min(1, t / max(1, d - .4))), 5))], sc=1.05)
@S("c6")
def _(F_, T, t, d):
    tr = wt("c6", "pra", 4)
    if T < tr - .1: roof(F_, T, t, "rose_nm", ex("disf1", "disf2", t / max(.1, tr - SEG["c6"][0])), z=lz(t, tr - SEG["c6"][0], 1.45, 2.3), cx=1180, cy=330, look=(0, .4)); wash(F_.img, (255, 0, 0), .05 + .05 * math.sin(T * 10))
    else:
        u = T - tr; F_.blank((0, 0, 0)); wash(F_.img, (255, 255, 255), max(0, 1 - u / .25)); paste(F_.img, Tx("TRÊS DIAS ANTES", 170), W / 2, 540, min(1, u / .4), 1 + .04 * u)
@S("TITLE")
def _(F_, T, t, d):
    F_.blank(); cover(F_.img, T, ["O Caderno", "da Vó"], SEG["TITLE"][0] + .2, SEG["TITLE"][0] + 1.6, z=lz(t, d, .95, 1.05))
    paste(F_.img, Tx("PÁGINA 3", 80, YEL, 8, "bebas"), W / 2, 90, min(1, max(0, (t - 1.8) / .4))); paste(F_.img, Tx("O DENTE NO TELHADO", 120, WHITE, 10), W / 2, 990, min(1, max(0, (t - 2.2) / .4)))
for k, (a_, b_) in {"CH1": ("CAPÍTULO 1", "O DENTE"), "CH2": ("CAPÍTULO 2", "O CELULAR DA VÓ"), "CH3": ("CAPÍTULO 3", "DONA ZEFA"), "CH4": ("CAPÍTULO 4", "TRÊS DA MANHÃ"),
                    "CH5": ("EPÍLOGO", "UMA SEMANA DEPOIS"), "REAL": ("A CRENDICE", "É REAL")}.items():
    SC[k] = (lambda a, b: lambda F_, T, t, d: (F_.blank(), card(F_.img, T, t, a, b)))(a_, b_)
@S("a1")
def _(F_, T, t, d):
    ph_bg(F_, T, .25); phone(F_.img, T, "chat", t, [("Vó Cida", "audio", (1, 14)), ("Vó Cida", "img", "foto")], sc=lz(t, d, 1.0, 1.25), y=lz(t, d, 560, 440)); tag(F_.img, "A FOTO DA PÁGINA 2", t - .3, INK)
@S("a2")
def _(F_, T, t, d):
    tv = wt("a2", "vazia", 4.5); F_.bg("quarto_mae", lz(t, d, 1.2, 1.4), 900, 600, dim=.95); F_.ch("rose_h", 1250, 540, 1.8, "inquieto" if T < tv - .2 else "medo", look=(-.6, .5)); F_.flush((1, .97, .92))
    if T > tv - .1: paste(F_.img, Tx("A GAVETA TAVA VAZIA", 100, WHITE, 10), W / 2, 110, 1, back((T - tv + .1) / .3))
@S("a3")
def _(F_, T, t, d):
    tn = wt("a3", "mas", 4.5); tm = wt("a3", "mentia", 8)
    if T < tn - .2: F_.blank(); F_.img.paste(selfie_img("foto").resize((1500, 844)), (210, 118)); ImageDraw.Draw(F_.img).rectangle((210, 118, 1710, 962), outline=WHITE, width=14); paste(F_.img, Tx("NA FOTO", 90, RED, 9), W / 2, 90)
    else: topdown(F_, T, 180, kid=None if False else "leve", who=None, arrow=True, night=False, z=lz(T - tn, 3, 1.0, 1.1)); paste(F_.img, Tx("DE VERDADE", 90, (60, 230, 90), 9), W / 2, 90)
    if T > tm - .1: paste(F_.img, Tx("A FOTO MENTIA", 150, WHITE, 12), W / 2, 540, 1, back((T - tm + .1) / .3), -4)
@S("a4")
def _(F_, T, t, d):
    tc = wt("a4", "crec", 7.5)
    if T < tc - .25: F_.bg("coz_dia", lz(t, d, 1.15, 1.3), 960, 540); F_.ch("zefa", 1350, 540, 1.8, "sorrindo", look=(-.6, .1)); F_.ch("kidg", 600, 640, 1.75, "sorrindo", look=(.6, .2), tilt=.05 * math.sin(T * 5)); F_.flush((1, .98, .94))
    else: plate(F_, T, t, tc)
@S("a5")
def _(F_, T, t, d):
    plate(F_, T, t, SEG["a5"][0] - 1.5); tc = wt("a5", "canino", 2.5)
    if T > tc: ring(F_.img, 1180, 640, 120, RED, 10); paste(F_.img, Tx("O CANINO", 110, WHITE, 10), 1180, 880, 1, back((T - tc) / .3))
SC["a6"] = lambda F_, T, t, d: (F_.bg("coz_dia", lz(t, d, 1.35, 1.55), 1250, 480), F_.ch("rose", 1250, 520, 2.1, "sorrindo", talk="a6", tilt=.05 * math.sin(T * 6), look=(-.5, 0)), F_.flush((1, .98, .94)))
@S("a7")
def _(F_, T, t, d):
    F_.bg("coz_dia", lz(t, d, 1.3, 1.45), 800, 520); F_.ch("zefa", 760, 520, 2.0, "sorrindo", talk="a7", tilt=.08 * math.sin(T * 7), look=(.3, -.2)); F_.flush((1, .98, .94))
    paste(F_.img, Tx("MOURÃO, MOURÃO…", 90, YEL, 9), 1420, 200, min(1, t / .3), 1, -4)
@S("a8")
def _(F_, T, t, d):
    tc = wt("a8", "pagina", 4)
    if T < tc - .3: F_.bg("quarto", lz(t, 4, 1.3, 1.5), 1500, 760, dim=.95, tint=(1.05, 1, .92)); F_.ch("kidg", 1450, 780, 1.6, "inquieto", look=(-.6, .5), tilt=.3); F_.flush((1, .97, .92))
    else: F_.blank(); cover(F_.img, T, None, z=lz(T - tc, 2, .9, 1.0), corner="Página 3")
@S("a9")
def _(F_, T, t, d):
    a, b = SEG["a9"]; F_.blank(); page(F_.img, T, "Página 3", ["Dente de leite: joga no telhado", "e fala o versinho.", "Se cair pedra no telhado", "de madrugada: não sobe.", "Não responde."], a + .1, b - .6, size=96, under="de madrugada: não sobe.", sign="— Vó Cida")
SC["a10"] = lambda F_, T, t, d: caderno_boy(F_, T, t)
SC["b1"] = lambda F_, T, t, d: throw(F_, T, t, wt("b1", "jogou", 5.5))
@S("b2")
def _(F_, T, t, d):
    tr = wt("b2", "algum", 3.2)
    if T < tr - .2:
        u = ease(t / 2.2); roof(F_, T, t, None, day=True, tooth_at=(900 + 260 * u, EAVE - 14 - 60 * abs(math.sin(u * 8)) * (1 - u)), z=lz(t, 3, 1.2, 1.8), cx=lz(t, 3, 960, 1100), cy=380); wash(F_.img, (255, 150, 60), .12)
    else: mango(F_, T, T - tr, eyes=0, shake=.6, z=lz(T - tr, 3, 1.0, 1.25), night=False); wash(F_.img, (255, 140, 60), .15)
SC["b3"] = lambda F_, T, t, d: (mango(F_, T, t, eyes=1.0, shake=1.0, z=lz(t, d, 1.25, 1.6), txt="HIHIHI", night=False), wash(F_.img, (255, 120, 40), .18))
@S("b4")
def _(F_, T, t, d):
    tc = wt("b4", "duas", 3.5)
    if T < tc - .2: F_.bg("quintal", lz(t, 4, 1.0, 1.15), 900, 540, dim=.55, tint=(1.0, .8, .75)); F_.ch("rose_h", 1300, 560, 1.3, "leve", look=(-.6, 0)); F_.flush((.9, .8, .8)); tag(F_.img, "PLANTÃO · 19h", t - .3, INK)
    else: ceiling(F_, T, t, (), z=1.0); tag(F_.img, "02:00", T - tc, INK)
@S("b5")
def _(F_, T, t, d):
    base_ = SEG["b5"][0]; h = [wt("b5", "toc", .2) + .05, wt("b5", "toc", .2) + .8, wt("b5", "toc", .2) + 1.25, base_ + 4.5, base_ + 5.3]
    ceiling(F_, T, t, h, z=lz(t, d, 1.0, 1.2)); tag(F_.img, "02:00", 0.5, INK)
@S("b6")
def _(F_, T, t, d):
    F_.bg("telhado", lz(t, d, 1.0, 1.2), 1000, 600, dim=.5, tint=(.6, .7, 1.1)); c = F_.ctx(); F_.dog(820, 980, 1.6, 1.0, 0, 1); F_.flush((.65, .7, 1.0))
    roof_st = [(700 + 100 * j, SEG["b6"][0] + .5 + j * .9) for j in range(4)]; g = Fr(T); g.blank(); dark(F_.img, .5, 900, 600, 380, 1150)
    if int(T * 3) % 2: paste(F_.img, Tx("AU! AU!", 110, YEL, 9), 1200, 700, 1, 1, 6)
@S("b7")
def _(F_, T, t, d): sill(F_, T, t, (wt("b7", "pedrinha", 3.5), wt("b7", "osso", 5), wt("b7", "seu", 7.5) + .2))
@S("b8")
def _(F_, T, t, d): F_.bg("quintal", lz(t, d, 1.3, 1.5), 700, 560, dim=1.0, tint=(1.05, 1, .95)); F_.ch("zefa", 700, 520, 1.9, ex("brava", "serio", t / d), talk="b8", tilt=.05 * math.sin(T * 5), look=(.4, 0)); F_.flush((1, .98, .94))
@S("b9")
def _(F_, T, t, d):
    F_.bg("quarto", lz(t, d, 1.5, 1.8), 1450, 700, dim=.95, tint=(1.05, 1, .92)); c = F_.ctx(); F_.ch("kidg", 1420, 720, 2.0, "inquieto", look=(0, .8)); tooth(c, 1420, 1080, 1.8 * (1 + .03 * math.sin(T * 3))); F_.flush((1, .97, .92)); dark(F_.img, .35, 1420, 700, 350, 1100)
def notif_scene(F_, T, t, tg, items):
    ph_bg(F_, T); phone(F_.img, T, "notif", T - tg + .3 if T > tg - .3 else -1, items, x=960 + (6 * math.sin(T * 60) if T > tg - .3 and T - tg < .8 else 0)); tag(F_.img, "03:00", t - .2, INK)
SC["d1"] = lambda F_, T, t, d: notif_scene(F_, T, t, wt("d1", "grupo", 5), ("Família", "Vó Cida: 📷 Foto".replace("📷 ", "")))
@S("d2")
def _(F_, T, t, d):
    tm = wt("d2", "celular", 3)
    if T < tm - .2: ph_bg(F_, T); phone(F_.img, T, "chat", t, [("Mãe", "text", "boa noite filho, juízo")], sc=1.05)
    else: ph_bg(F_, T); phone(F_.img, T, "chat", t, [("Mãe", "text", "boa noite filho, juízo"), ("Vó Cida", "img", "arvore")], sc=lz(T - tm, 3, 1.05, 1.25), y=lz(T - tm, 3, 560, 480)); paste(F_.img, Tx("CELULAR DA VÓ CIDA", 80, RED, 8), W / 2, 90, min(1, (T - tm) / .3))
@S("d3")
def _(F_, T, t, d):
    F_.blank(); F_.img.paste(selfie_img("arvore").resize((1700, 956)), (110, 62)); ImageDraw.Draw(F_.img).rectangle((110, 62, 1810, 1018), outline=WHITE, width=14)
    tt = wt("d3", "tirada", 5)
    if T > tt: paste(F_.img, Tx("TIRADA DE CIMA DA MANGUEIRA", 90, YEL, 9), W / 2, 130, 1, back((T - tt) / .3))
SC["d4"] = lambda F_, T, t, d: (ph_bg(F_, T), phone(F_.img, T, "chat", t, [("Vó Cida", "img", "arvore"), ("Vó Cida", "audio", (0, 6))], sc=1.05))
SC["d5"] = lambda F_, T, t, d: (ph_bg(F_, T, .25), phone(F_.img, T, "chat", t, [("Vó Cida", "img", "arvore"), ("Vó Cida", "audio", (max(.01, min(.45, t / d * .45)), 6))], sc=1.05))
@S("d6")
def _(F_, T, t, d):
    ph_bg(F_, T, .25); phone(F_.img, T, "chat", t, [("Vó Cida", "img", "arvore"), ("Vó Cida", "audio", (min(.99, .45 + .55 * t / d), 6))], x=640, sc=1.0, rot=-2)
    g = Fr(T); roof(g, T, t, "rose_nm", "disf1", talk="d6", z=1.6, cx=1180, cy=330, look=(0, .5)); el = g.img.crop((700, 40, 1660, 1040)).resize((560, 584)); m = Image.new("L", el.size, 0); ImageDraw.Draw(m).ellipse((10, 10, 550, 574), fill=255); el.putalpha(m); paste(F_.img, el, 1400, 520, .95)
@S("d7")
def _(F_, T, t, d):
    tv = wt("d7", "video", 4.5)
    if T < tv - .2: ph_bg(F_, T); phone(F_.img, T, "ring", t)
    else: vcall(F_, T, T - tv, exp="inquieto")
SC["d8"] = lambda F_, T, t, d: vcall(F_, T, t + 3, talk="d8", exp="medo", sc=lz(t, d, 1.0, 1.15))
@S("d9")
def _(F_, T, t, d):
    t0 = wt("d9", "bateram", 2); window(F_, T, t, knock=knocks(T, t0, 3, .28))
    for j in range(3):
        if T > t0 + j * .28: paste(F_.img, Tx("TOC", 120), 650 + j * 300, 300 - j * 30, 1, 1, (-8, 6, -4)[j])
SC["d10"] = lambda F_, T, t, d: window(F_, T, t, "rose_h", "disf0", talk="d10", z=lz(t, d, 1.0, 1.25))
def g1A(g): g.bg("hospital", 1.4, 1150, 500, dim=.95); g.ch("rose_h", 1150, 540, 2.1, "medo", blink=True, look=(0, .1)); g.flush((.95, 1, 1)); g.img = g.img.crop((190, 0, 2110, 1080)) if False else g.img
def g1A2(g):
    g.blank((10, 10, 14)); fr = vcall_frame(g.T, None, "medo"); g.img.paste(fr.crop((190, 0, 2110, 1080)) if False else fr, (0, 0)); g.cx = 1150
def game1(F_, T, u=0.0):
    def A(g): g.blank(); fr = vcall_frame(T, None, "medo"); g.img.paste(fr.crop((670, 0, 1630, 1080)).resize((960, 1080)), (480, 0))
    two_up(F_, T, A, lambda g: window(g, T, 0, "rose_h", ex("disf0", "disf2", u) if u else "disf0", z=1.25, crack=0), "A · NO CELULAR", "B · NA JANELA"); qt(F_.img)
    if u > 0:
        for x in (1440 - 56, 1440 + 56): glow(F_.img, x, 470, 60, (255, 0, 0), .5 * u)
@S("d11")
def _(F_, T, t, d):
    to = wt("d11", "agora", .2); tq = wt("d11", "qual", 5)
    if T < tq - 1.5 and False: pass
    game1(F_, T)
SC["GAME1"] = lambda F_, T, t, d: (game1(F_, T), timer(F_.img, T, *SEG["GAME1"], cy=560))
@S("e1")
def _(F_, T, t, d):
    game1(F_, T, ease((T - wt("e1", "nunca", 4)) / .8) if T > wt("e1", "nunca", 4) else 0); im = F_.img
    if T > wt("e1", "celular", 1.5): ring(im, 420, 540, 150, (60, 230, 90), 10); paste(im, Tx("PISCA", 70, (60, 230, 90), 8), 480, 860)
    tj = wt("e1", "janela", 3)
    if T > tj: ring(im, 1440, 470, 150, RED, 12); paste(im, Tx("NÃO PISCA!", 80, WHITE, 10), 1440, 860, 1, back((T - tj) / .25), -4)
@S("e2")
def _(F_, T, t, d):
    tr = wt("e2", "risada", 3.5); window(F_, T, t, "rose_h", ex("disf1", "disf2", (T - tr) / .6) if T > tr else "disf1", z=lz(t, d, 1.3, 1.7)); wash(F_.img, (255, 0, 0), .04)
@S("e3")
def _(F_, T, t, d):
    g = Fr(T); window(F_, T, t, "rose_h", "disf2", z=1.7 + .05 * math.sin(T * 30)); wash(F_.img, (255, 0, 0), .08)
    for j in range(3):
        if t > .2 + j * .45: paste(F_.img, Tx("HIHIHI!", 100, (255, 220, 200), 9), 500 + j * 460, 200 + (j % 2) * 600, 1, 1, (-6, 5, -3)[j])
@S("e4")
def _(F_, T, t, d):
    tp = wt("e4", "pedras", 3)
    if T < tp - .2:
        u = ease(t / max(.5, tp - SEG["e4"][0] - .2)); F_.bg("janela", 1.3, 960, 520, dim=.55, tint=(.7, .8, 1.2)); c = F_.ctx(); c.save(); c.rectangle(700, 130, 520, 690); c.clip()
        p = dict(C.EXP["disf2"]); C.draw(c, "rose_h", p, 960, 510 - 760 * u, 1.55, T, None, math.pi * .0, False, False, True); c.restore(); F_.flush((.45, .5, .7))
        glow(F_.img, 960, 450, 380, (120, 160, 255), .12); dark(F_.img, .55, 960, 500, 400, 1200)
        if u > .3: paste(F_.img, Tx("SUBIU PELA PAREDE", 90, WHITE, 9), W / 2, 110, 1, back((u - .3) * 3))
    else:
        b0 = T - tp; h = [tp + .1 + k * .7 for k in range(int(b0 / .7) + 1)]; ceiling(F_, T, t, h[-3:], z=lz(b0, 4, 1.0, 1.2))
        if b0 > 1.5: tag(F_.img, "A NOITE INTEIRA", b0 - 1.5, INK)
@S("f1")
def _(F_, T, t, d):
    F_.bg("zefa", lz(t, d, 1.0, 1.2), 960, 520); tc = wt("f1", "branca", 5.5); c = F_.ctx()
    F_.ch("zefa", 1250, 520, 1.9, ex("neutro", "medo", (T - tc) / .6), look=(-.6, .4)); F_.ch("kidg", 520, 640, 1.8, "inquieto", look=(.7, -.1))
    for j, (bx, by, rot) in enumerate(((880, 980, .3), (950, 1010, -.5), (900, 1040, 1.1))): bone(c, bx, by, 90, rot)
    F_.flush((1, .9, .8)); wash(F_.img, (0, 0, 0), flick(T, .08))
def zefa_close(F_, T, t, d, k, e0, e1, z0=1.3, z1=1.6):
    F_.bg("zefa", lz(t, d, z0, z1), 1150, 470); F_.ch("zefa", 1100, 500, lz(t, d, 1.7, 1.8), ex(e0, e1, t / d), talk=k, look=(-.3, .1)); F_.flush((1, .9, .8)); wash(F_.img, (0, 0, 0), flick(T, .1)); dark(F_.img, .5, 1050, 480, 400, 1200)
@S("f2")
def _(F_, T, t, d):
    tl = wt("f2", "romaozinho", 1.8)
    if T < tl - .1: zefa_close(F_, T, t, d, "f2", "serio", "serio")
    else: romao_road(F_, T, T - tl, z=lz(T - tl, 4, 1.0, 1.25), exp="disf1"); paste(F_.img, Tx("ROMÃOZINHO", 130, WHITE, 10), W / 2, 110, 1, back((T - tl) / .3))
@S("f3")
def _(F_, T, t, d):
    tr = wt("f3", "roca", 3.5); to = wt("f3", "entregou", 9)
    if T < tr - .2: zefa_close(F_, T, t, d, "f3", "serio", "triste")
    elif T < to - .3:
        F_.bg("pasto", lz(T - tr, 6, 1.0, 1.2), 900, 560, dim=1.0); c = F_.ctx(); x = lz(T - tr, 6, 600, 1100); F_.ch("romao", x, 560 - abs(math.sin(T * 7)) * 10, .95, "sorrindo", blink=True)
        c.rectangle(x - 90, 760, 180, 110); c.set_source_rgb(.72, .72, .74); c.fill_preserve(); c.set_source_rgb(.2, .2, .22); c.set_line_width(6); c.stroke(); F_.flush(); sepia(F_); paste(F_.img, Tx("MUITO TEMPO ATRÁS", 70, (240, 220, 180), 6, "bebas"), 300, 90)
    else: marmita(F_, T, T - to); paste(F_.img, Tx("SÓ OS OSSOS", 120, WHITE, 10), W / 2, 110, 1, back((T - to) / .3))
@S("f4")
def _(F_, T, t, d):
    tm = wt("f4", "mentiu", 2.5); F_.bg("pasto", lz(t, d, 1.3, 1.7), 960, 520); F_.ch("romao", 960, 560, 1.4, ex("leve", "disf1", (T - tm) / .5), blink=True, look=(.2, 0)); F_.flush(); sepia(F_)
    if T > tm: paste(F_.img, Tx("MENTIRA", 150, RED, 12), W / 2, 150, 1, back((T - tm) / .25), -5)
@S("f5")
def _(F_, T, t, d):
    tn = wt("f5", "naquela", 3.5); F_.bg("casa", lz(t, d, 1.0, 1.25), 960, 600, dim=.6); im = F_.img
    on = 1.0 if T < tn + 1.5 else max(0, 1 - (T - tn - 1.5) / .3); x, y = F_.scr(1010, 640)
    if on > 0: glow(im, x, y, int(160 * F_.z), (255, 200, 110), .6 * on * (1 + flick(T, .3)))
    sepia(F_); dark(F_.img, .55, 960, 560, 380, 1150)
SC["f6"] = lambda F_, T, t, d: curse_page(F_, T, t, wt("f6", "voce", 3), SEG["f6"][1] - .6)
SC["f7"] = lambda F_, T, t, d: romao_road(F_, T, t, z=lz(t, d, 1.0, 1.3), x=lz(t, d, 700, 1150), walk=1.0, exp="disf1")
@S("f8")
def _(F_, T, t, d):
    ts = wt("f8", "se", 6); tv = wt("f8", "voce", 13)
    if T < ts - .2: zefa_close(F_, T, t, d, "f8", "serio", "medo", 1.4, 1.7)
    elif T < tv - .2:
        u = T - ts; roof(F_, T, t, "kidg", "pavor", z=1.0, cx=1180, cy=480, x=1050, sc=1.0, ladder=1.0, look=(.4, .2), blink=True)
        g = Fr(T); g.blank(); g.z, g.cx, g.cy = F_.z, F_.cx, F_.cy; yy = 300 + 500 * ease(u / 4); g.ch("romao", 1500, yy, .8, "disf2", blink=False); g.flush((.7, .75, 1.0))
        al = (np.asarray(g.img)[:, :, :3].max(2) > 6).astype(np.uint8) * 255; F_.img.paste(g.img.convert("RGB"), (0, 0), Image.fromarray(al))
        paste(F_.img, Tx("ELE FICA COM O SEU LUGAR", 90, WHITE, 9), W / 2, 100, 1, back(u / .3))
    else: romao_road(F_, T, T - tv, z=1.2, exp="pavor", sepia_=False) if False else (F_.bg("estrada", lz(T - tv, 3, 1.0, 1.2), 960, 560, dim=.5, tint=(.6, .68, 1.1)), F_.ch("kidg", 960, 560, .95, "chorando", blink=True), F_.flush((.7, .72, .85)), fade_bottom(F_.img, 800, 1040, (40, 44, 58)), fog(F_.img, T, .45), dark(F_.img, .55, 960, 520, 380, 1150))
@S("f9")
def _(F_, T, t, d):
    t1 = wt("f9", "voz", 3); t2 = wt("f9", "aguenta", 6); t3 = wt("f9", "romao", 11); F_.blank()
    full = ["1. NÃO sobe no telhado.", "2. Ele imita a voz da sua mãe.", "3. Fala a verdade:", "   \"Romão, a sua mãe não fez nada.\""]
    lines = [l for l, tt in zip(full, (SEG["f9"][0], t1, t2, t3)) if T > tt - .2]
    page(F_.img, T, "Dona Zefa disse:", lines, -99, -98, (25, 25, 60), 92)
@S("f10")
def _(F_, T, t, d): F_.bg("quintal", lz(t, d, 1.0, 1.2), 900, 540, dim=lz(t, d, .9, .45), tint=(1.1, .85, .7)); F_.ch("rose", 1250, 560, 1.4, "leve", look=(-.6, 0)); F_.ch("kidg", 700, 640, 1.3, "leve", look=(.6, -.2)); F_.flush((1, .85, .75)); tag(F_.img, "FOLGA DA MÃE", t - .3, INK)
@S("g1")
def _(F_, T, t, d):
    tt = wt("g1", "toc", 1.5); tm = wt("g1", "madeira", 7)
    if T < tt - .3: F_.blank((2, 2, 4)); im = F_.img; d2 = ImageDraw.Draw(im); d2.rounded_rectangle((560, 330, 1360, 750), 50, fill=(18, 18, 22), outline=(60, 60, 66), width=10); glow(im, 960, 540, 600, (255, 30, 10), .35); paste(im, text_el("3:00", "anton", 330, (255, 40, 24), 0), 960, 540)
    elif T < tm - .2: ceiling(F_, T, t, (tt + .05, tt + 1.3), z=lz(T - tt, 4, 1.0, 1.15))
    else: ceiling(F_, T, t, (), z=1.15, cy=600); paste(F_.img, Tx("CRRRR…", 110, (230, 220, 190), 8), 1400, 800, min(1, (T - tm) / .3), 1, 4)
SC["g2"] = lambda F_, T, t, d: roof(F_, T, t, None, ladder=ease(t / 1.6), z=lz(t, d, 1.0, 1.2), cx=1300, cy=560)
SC["g3"] = lambda F_, T, t, d: roof(F_, T, t, "rose_nm", ex("disf0", "disf1", t / d), talk="g3", ladder=1.0, z=lz(t, d, 1.15, 1.4), cx=1180, cy=430, look=(-.1, .55), sc=1.4)
SC["g4"] = lambda F_, T, t, d: lantern_mom(F_, T, t, "rose", "pavor", talk="g4", z=lz(t, d, 1.1, 1.35))
def game2(F_, T, u=0.0): two_up(F_, T, lambda g: roof_g(g, u), lambda g: wall_lamp(g, "rose", "medo"), "A · NO TELHADO", "B · NA PORTA DA COZINHA"); qt(F_.img)
@S("g5")
def _(F_, T, t, d):
    to = wt("g5", "outra", 3)
    if T < to - .2: roof(F_, T, t, "rose_nm", "disf1", ladder=1.0, z=1.3, cx=1180, cy=430, look=(-.1, .55), sc=1.4)
    elif T < wt("g5", "as", 6) - .2: lantern_mom(F_, T, t, "rose", "medo", z=1.2)
    else: game2(F_, T)
SC["GAME2"] = lambda F_, T, t, d: (game2(F_, T), timer(F_.img, T, *SEG["GAME2"], cy=560))
MOLE_B = (980 - 480 - 50 * 1.9 + 0, 600 + 22 * 1.9)      # pinta na metade B (porta da cozinha), coordenadas da tela
@S("g6")
def _(F_, T, t, d):
    tn = wt("g6", "do", 5.5); game2(F_, T, ease((T - tn - .5) / .8) if T > tn else 0); im = F_.img
    if T > wt("g6", "pinta", .3): ring(im, 1296, 642, 60, (60, 230, 90), 9); paste(im, Tx("TEM PINTA", 70, (60, 230, 90), 8), 1440, 860)
    if T > tn: ring(im, 348, 482, 70, RED, 11); paste(im, Tx("SEM PINTA!", 90, WHITE, 10), 480, 860, 1, back((T - tn) / .25), -5)
    wash(im, (255, 0, 0), .25 * max(0, 1 - (T - tn) * 3) if T > tn else 0)
@S("JUMP")
def _(F_, T, t, d):
    if t < 1.0:
        F_.blank((40, 20, 10)); F_.ch("rose_nm", 960 + math.sin(T * 90) * 30, 420 + 160 * ease(t / .3), 2.5 + 3.8 * ease(t / .3), "monstro_grito", blink=False, tilt=.15); F_.flush(); wash(F_.img, (255, 255, 255), max(0, 1 - abs(t - .28) * 10)); dark(F_.img, .5, 960, 540, 500, 1200)
    else: F_.blank()
@S("g7")
def _(F_, T, t, d):
    u = ease(t / .7); F_.bg("telhado", 1.1, 1100, 600, dim=.55, tint=(.6, .7, 1.1), shake=12 if .6 < t < .9 else 0); F_.flush()
    g = Fr(T); g.blank(); g.z, g.cx, g.cy = F_.z, F_.cx, F_.cy; g.ch("rose_nm", 1150 - 150 * u, 250 + 560 * u, 1.1, "monstro", blink=False, tilt=.4 * (1 - u)); g.flush((.6, .65, .9))
    al = (np.asarray(g.img)[:, :, :3].max(2) > 6).astype(np.uint8) * 255; F_.img.paste(g.img.convert("RGB"), (0, 0), Image.fromarray(al)); fade_bottom(F_.img, 960, 1080, (20, 20, 30)); dark(F_.img, .55, 1000, 600, 380, 1150)
@S("g8")
def _(F_, T, t, d):
    ta = wt("g8", "apagou", 1.2)
    if T < ta: lantern_mom(F_, T, t, "rose", "pavor", z=1.3)
    else: F_.blank((0, 0, 0)); glow(F_.img, 960, 540, 300, (40, 40, 60), .3 * (1 + math.sin(T * 3)) / 2)
SC["g9"] = lambda F_, T, t, d: (F_.blank((0, 0, 0)), paste(F_.img, Tx("MÃE!", 150, (200, 200, 220), 10), 600 + 700 * (int(T * 2) % 2), 540, .9))
@S("g10")
def _(F_, T, t, d):
    tl = wt("g10", "corredor", 4); flick_ = (int(T * 12) % 3 != 0) if T < tl else True
    if T < tl - .2: lantern_mom(F_, T, t, "rose", "pavor", z=1.4, lamp=1.0 if flick_ else 0.1)
    else: two_kids(F_, T, 0, "chorando", "chorando", dog=False); paste(F_.img, Tx("DOIS DE VOCÊ", 90, WHITE, 9), W / 2, 200, 1, back((T - tl) / .3)) if T - tl < 2.5 else None
SC["g11"] = lambda F_, T, t, d: lantern_mom(F_, T, t, "rose", "pavor", talk="g11", z=lz(t, d, 1.4, 1.7))
@S("g12")
def _(F_, T, t, d): two_kids(F_, T, 0, "pavor", "pavor", dog=False)
SC["GAME3"] = lambda F_, T, t, d: (two_kids(F_, T, 0, "pavor", "pavor", dog=False), timer(F_.img, T, *SEG["GAME3"], cy=560))
@S("g13")
def _(F_, T, t, d):
    tl = wt("g13", "esquerda", 4.5); tc = wt("g13", "caramelo", 7.5)
    two_kids(F_, T, ease((T - tl - .3) / .8) * .6 if T > tl else 0, "pavor", "pavor", dog=T > tc - .2); im = F_.img
    if T > wt("g13", "dente", .3): ring(im, 960 + 480, 700, 95, (60, 230, 90), 9); paste(im, Tx("BANGUELA", 70, (60, 230, 90), 8), 1440, 860)
    if T > tl: ring(im, 480, 700, 95, RED, 11); paste(im, Tx("BOCA CHEIA!", 80, WHITE, 10), 480, 860, 1, back((T - tl) / .25), -4)
    if T > tc: paste(im, Tx("GRRR!", 90, YEL, 9), 230, 760, 1, back((T - tc) / .25), 6)
@S("g14")
def _(F_, T, t, d):
    F_.bg("corredor", lz(t, d, 1.6, 2.4), 960, 450, dim=.42, tint=(.8, .75, .9)); F_.ch("kid", 960, 560, 2.0, "disf1", blink=False); F_.flush((1, .92, .82)); glow(F_.img, 960, 480, 480, (255, 200, 130), .2)
    tn = wt("g14", "piscava", 3)
    if T > tn: paste(F_.img, Tx("NÃO PISCA", 90, RED, 9), W / 2, 110, 1, back((T - tn) / .3))
@S("g15")
def _(F_, T, t, d): F_.bg("corredor", lz(t, d, 1.5, 1.7), 960, 520, dim=.42, tint=(.8, .75, .9)); F_.ch("kidg", 960, 560, 2.0, "medo", talk="g15", blink=True, look=(0, .1)); F_.flush((1, .92, .82)); glow(F_.img, 960, 600, 520, (255, 200, 130), .22)
SC["g16"] = lambda F_, T, t, d: morph(F_, T, t, d)
SC["g17"] = lambda F_, T, t, d: (F_.bg("corredor", lz(t, d, 1.8, 2.1), 960, 600, dim=.42, tint=(.8, .75, .9)), F_.ch("romao", 960, 600, 1.35, "chorando", talk="g17", blink=True), F_.flush((1, .92, .82)), glow(F_.img, 960, 600, 520, (255, 200, 130), .2))
@S("g18")
def _(F_, T, t, d):
    tc = wt("g18", "saiu", 2.5)
    if T < tc - .2: F_.bg("corredor", 1.6, 960, 760, dim=.45, tint=(.8, .75, .9)); c = F_.ctx(); tooth(c, 960, 960, 2.4); F_.flush((1, .92, .82)); glow(F_.img, 960, 900, 420, (255, 200, 130), .25)
    else: romao_road(F_, T, T - tc, z=lz(T - tc, 5, 1.2, 1.0), x=lz(T - tc, 5, 960, 1500), walk=1.0, exp="chorando", fade=max(0, 1 - (T - tc) / max(1, d - (tc - SEG["g18"][0]) - .6)), run=1)
@S("h1")
def _(F_, T, t, d):
    tf = wt("h1", "cem", 6)
    if T < tf - .3:
        F_.bg("telhado", lz(t, 5, 1.6, 1.9), 900, 400, dim=1.0, tint=(1.08, 1.0, .9)); c = F_.ctx(); c.save(); c.translate(900, EAVE - 10); c.rotate(-.2); c.rectangle(-45, -80, 90, 160); c.set_source_rgb(.08, .08, .1); c.fill(); c.rectangle(-38, -70, 76, 135); c.set_source_rgb(.3, .5, .7); c.fill(); c.restore(); F_.flush(); wash(F_.img, (255, 240, 200), .1)
    else: gallery(F_, T, T - tf)
@S("h2")
def _(F_, T, t, d):
    F_.bg("quarto", lz(t, d, 1.4, 1.6), 1000, 560, tint=(1.15, 1.1, 1.0), dim=1.15, sat=.8); F_.ch("kidg", 1200, 640, 1.6, ex("inquieto", "alivio", t / 1.5), look=(-.8, -.1), tilt=-.1)
    F_.ch("rose", 830, 540, 1.75, "chorando", talk="h2", look=(.7, .2), tilt=.1); F_.flush((1, .97, .92)); wash(F_.img, (255, 240, 200), .12)
@S("h3")
def _(F_, T, t, d):
    mango(F_, T, t, night=False, z=lz(t, d, 1.0, 1.3)); c = Fr(T); F_.ctx(); cc = F_.c
    cc.save(); cc.translate(1080 if False else 1080, 900); cc.new_sub_path(); cc.arc(0, 0, 70, 0, 7); cc.set_source_rgb(.35, .22, .12); cc.fill(); cc.restore(); F_.flush()
@S("h4")
def _(F_, T, t, d):
    ts = wt("h4", "sorriu", 4.5); mirror(F_, T, t, exp="leve" if T < ts - .2 else "sorrindo")
SC["h5"] = lambda F_, T, t, d: (mirror(F_, T, t, exp="pavor" if t > 1.2 else "sorrindo", zoom_mouth=min(1, t / 1.0)), paste(F_.img, Tx("UM DENTE DE LEITE", 110, YEL, 10), W / 2, 110, 1 if T > wt("h5", "dente", 6) else 0))
@S("h6")
def _(F_, T, t, d):
    heights(F_, T, t); wash(F_.img, (120, 0, 0), .2 * ease((t - d + 2) / 1.5))
@S("r1")
def _(F_, T, t, d):
    a, b = SEG["r1"]; tc = wt("r1", "romaozinho", 9); F_.blank()
    if T < tc - .3: page(F_.img, T, "Dente no telhado", ["Costume que veio de Portugal:", "joga o dente no telhado", "e fala o versinho."], a + .2, a + 5, (25, 25, 60), 100)
    else: page(F_.img, T, "Romãozinho", ["Lenda do Centro-Oeste: o menino", "que mentiu sobre a mãe e foi", "amaldiçoado a nunca crescer."], tc, b - 1.5, (25, 25, 60), 96)
    paste(F_.img, text_el("Fontes: \"O arremesso dos dentes de leite\" (estudo etnográfico, Portugal) · Portal São Francisco (Romãozinho)", "inter", 28, (60, 50, 40), 0), W / 2, 1035)
@S("h7")
def _(F_, T, t, d):
    F_.blank(); page(F_.img, T, "Página 4", ["…"], SEG["h7"][0] + 2, SEG["h7"][0] + 3); paste(F_.img, Tx("QUAL CRENDICE DA SUA VÓ", 96, WHITE, 10), W / 2, 560, 1, back(t / .3))
    paste(F_.img, Tx("VIRA A PÁGINA 4?", 96, WHITE, 10), W / 2, 680, 1, back((t - .2) / .3)); paste(F_.img, Tx("COMENTA AÍ", 110, YEL, 10), W / 2, 820, 1, back((t - .5) / .3))
@S("END")
def _(F_, T, t, d):
    F_.blank(); cover(F_.img, T, ["O Caderno", "da Vó"], 0, .1, z=.8); im = F_.img
    paste(im, Tx("PÁGINA 4 EM BREVE", 110, WHITE, 10), W / 2, 110, min(1, t / .4)); b = Image.new("RGBA", (620, 120), RED + (255,)); ImageDraw.Draw(b).text((310, 56), "INSCREVA-SE", font=F("anton", 84), fill=WHITE, anchor="mm"); paste(im, b, W / 2, 985, 1, back((t - .6) / .3))
    paste(im, text_el("história fictícia inspirada no folclore · narração e vozes por IA · Contos Sombrosos", "inter", 26, (220, 220, 220), 3), W / 2, 1060)
    paste(im, text_el("Música: Kevin MacLeod (incompetech.com) — CC BY 4.0", "inter", 26, (220, 220, 220), 3), W / 2, 1024)

NOCAP = {"TITLE", "CH1", "CH2", "CH3", "CH4", "CH5", "REAL", "GAME1", "GAME2", "GAME3", "JUMP", "END"}
HARD = {"c4", "TITLE", "a1", "a2", "a4", "a8", "b1", "b4", "b7", "d1", "d7", "d9", "e4", "f1", "f2", "f7", "g1", "g2", "g7", "g8", "g10", "h1", "h4", "r1"}
def isH(k): return k in HARD or k.startswith("CH") or k == "REAL"
def frame(T):
    i = max([n for n, s in enumerate(SEGS) if T >= s[2]] or [0]); k, sp, a, b = SEGS[i]; nx = SEGS[i + 1][2] if i + 1 < len(SEGS) else TOTAL
    F_ = Fr(T); SC[k](F_, T, T - a, nx - a); F_.flush(); img = F_.img
    if isH(k): wash(img, (0, 0, 0), max(0, 1 - (T - a) / .2))
    if nx - T < .15 and isH(SEGS[min(i + 1, len(SEGS) - 1)][0]): wash(img, (0, 0, 0), 1 - (nx - T) / .15)
    if k not in NOCAP: caption(img, T)
    return img.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "prev":
        ts = [float(x) for x in sys.argv[2:]]; ims = [frame(t).resize((480, 270)) for t in ts]; n = len(ims); c = Image.new("RGB", (480 * min(4, n), 270 * ((n + 3) // 4)))
        for i, (im, t) in enumerate(zip(ims, ts)): ImageDraw.Draw(im).text((4, 2), f"{t:.1f}", fill=(255, 255, 0)); c.paste(im, ((i % 4) * 480, (i // 4) * 270))
        c.save("/tmp/film_prev.jpg", quality=80)
    elif sys.argv[1] == "sheet":
        step = float(sys.argv[2]); a0 = float(sys.argv[3]); a1 = float(sys.argv[4]); out = sys.argv[5]; ts = np.arange(a0, min(a1, TOTAL), step)
        ims = [frame(t).resize((320, 180)) for t in ts]; c = Image.new("RGB", (320 * 6, 180 * ((len(ims) + 5) // 6)))
        for i, (im, t) in enumerate(zip(ims, ts)): ImageDraw.Draw(im).text((4, 2), f"{t:.0f}", fill=(255, 255, 0)); c.paste(im, ((i % 6) * 320, (i // 6) * 180))
        c.save(out, quality=78)
    else:
        k, K = int(sys.argv[2]), int(sys.argv[3]); n = int(TOTAL * FPS); a, b = n * k // K, n * (k + 1) // K
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", D + f"p{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait()
