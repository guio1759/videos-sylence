"""O CADERNO DA VÓ — Página 2 (LONGO 16:9): 'Se a Sua Mãe Virar a Sua Cama Pra Porta às 3 da Manhã… NÃO DEITE' (Corpo-seco).
Mesmo elenco vetorial (chars.py) e mesmo motor da Página 1 (base.py = helpers do longo1/film.py). Cenas novas: quarto visto de cima (cama girando),
celular (grupo da família, áudio da vó, selfie, localização, foto), janela, sombra no corredor, Corpo-seco."""
import sys; sys.path.insert(0, "/home/claude/longo2")
from base import *

SHORT = False
def qt(img, a=1.0, sc=1.0):
    if not SHORT: paste(img, Tx("QUAL É A SUA MÃE?", 110, WHITE, 10), W / 2, 80, a, sc)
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
# ---------------- cenas ----------------
SC = {}
def S(k):
    def deco(f): SC[k] = f; return f
    return deco
def bedturn(T, t0, dur, a0, a1): return a0 + (a1 - a0) * ease((T - t0) / dur)
@S("c1")
def _(F_, T, t, d):
    topdown(F_, T, 180 + (5 * math.sin(t * 9) if t > 1.5 else 0), kid=ex("dormindo", "medo", (t - 2.2) / .5), arrow=False, z=lz(t, d, 1.25, 1.1), cy=420); dark(F_.img, .7, 960, 450, 300, 1000)
    tag(F_.img, "03:00", t - .2)
@S("c2")
def _(F_, T, t, d):
    a = bedturn(t, .6, d - 1.4, 180, 0); topdown(F_, T, a, kid="medo", z=lz(t, d, 1.1, .95), fig=(960, 1000, .55)); dark(F_.img, .55, 960, 540, 380, 1100)
    tp = wt("c2", "porta", 7)
    if T > tp: paste(F_.img, Tx("PÉS PRA PORTA", 110, RED, 10), W / 2, 110, 1, back((T - tp) / .3))
def door_imp(F_, T, t, d, k, z0=1.0, z1=1.4, exp="disf0"):
    doorway(F_, T, "rose_hn", ex("disf0", exp, t / max(d, .1)), talk=k, z=lz(t, d, 1.0 + (z0 - 1) * .3, 1.0 + (z1 - 1) * .3))
SC["c3"] = lambda F_, T, t, d: door_imp(F_, T, t, d, "c3", 2.0, 2.8, "disf1")
@S("c4")
def _(F_, T, t, d):
    tv = wt("c4", "celular", 2.5)
    if T < tv - .2: door_imp(F_, T, 1, 1, None, 2.8, 2.8, "disf1")
    else: ph_bg(F_, T); phone(F_.img, T, "notif", T - tv, ("Mãe", "Mensagem de voz · 0:05"), x=960 + (8 * math.sin(T * 60) if T - tv < 1 else 0))
@S("c5")
def _(F_, T, t, d): ph_bg(F_, T); phone(F_.img, T, "chat", t, [("Mãe", "audio", (max(.01, min(1, t / max(1, d - .4))), 5))], sc=1.05)
@S("c6")
def _(F_, T, t, d):
    tr = wt("c6", "pra", 4)
    if T < tr - .1: door_imp(F_, T, t, tr - SEG["c6"][0], None, 2.8, 4.0, "disf2"); wash(F_.img, (255, 0, 0), .05 + .05 * math.sin(T * 10))
    else:
        u = T - tr; F_.blank((0, 0, 0)); wash(F_.img, (255, 255, 255), max(0, 1 - u / .25)); paste(F_.img, Tx("TRÊS DIAS ANTES", 170), W / 2, 540, min(1, u / .4), 1 + .04 * u)
@S("TITLE")
def _(F_, T, t, d):
    F_.blank(); cover(F_.img, T, ["O Caderno", "da Vó"], SEG["TITLE"][0] + .2, SEG["TITLE"][0] + 1.6, z=lz(t, d, .95, 1.05))
    paste(F_.img, Tx("PÁGINA 2", 80, YEL, 8, "bebas"), W / 2, 90, min(1, max(0, (t - 1.8) / .4))); paste(F_.img, Tx("PÉS PRA PORTA", 120, WHITE, 10), W / 2, 990, min(1, max(0, (t - 2.2) / .4)))
for k, (a_, b_) in {"CH1": ("CAPÍTULO 1", "A PÁGINA DOIS"), "CH2": ("CAPÍTULO 2", "O ÁUDIO DA VÓ"), "CH3": ("CAPÍTULO 3", "DONA ZEFA"), "CH4": ("CAPÍTULO 4", "TRÊS DA MANHÃ"),
                    "CH5": ("EPÍLOGO", "UMA SEMANA DEPOIS"), "REAL": ("A CRENDICE", "É REAL")}.items():
    SC[k] = (lambda a, b: lambda F_, T, t, d: (F_.blank(), card(F_.img, T, t, a, b)))(a_, b_)
@S("a1")
def _(F_, T, t, d):
    tc = wt("a1", "caramelo", 9)
    if T < tc - .4: F_.blank(); chinelos(F_.img, T, 1 - ease((t - 2.5) / .5), floor=(150, 96, 62), hand=ease((t - 1.6) / .8) if t < 3.4 else max(0, 1 - (t - 3.4) / .6)); wash(F_.img, (255, 220, 150), .1)
    else: topdown(F_, T, 180, kid="dormindo", dog=.6, arrow=False, night=False, z=lz(T - tc, 4, 1.3, 1.6), cy=lz(T - tc, 4, 420, 300))
@S("a2")
def _(F_, T, t, d):
    F_.bg("hospital", lz(t, d, 1.0, 1.2), 960, 560); F_.ch("rose_h", 1200, 560, 1.9, "sorrindo", look=(-.4, .1)); F_.flush((1, 1, 1)); tag(F_.img, "SANTA CASA · PLANTÃO 19h–7h", t - .5, INK)
@S("a3")
def _(F_, T, t, d):
    F_.bg("coz_dia", 1.2, 1000, 520); F_.ch("kid", 560, 620, 1.75, "leve", look=(.6, -.2)); F_.ch("rose_h", 1330, 520, 2.0, ex("sorrindo", "serio", (T - wt("a3", "nada", 4)) / .5), talk="a3", look=(-.5, .1), tilt=.06 * math.sin(T * 3)); F_.flush((1, .98, .94))
@S("a4")
def _(F_, T, t, d):
    tc = wt("a4", "na", 1.5)
    if T < tc - .2: F_.bg("coz_dia", 1.4, 600, 600); F_.ch("kid", 760, 600, 2.0, "sorrindo", look=(.3, .6)); F_.flush((1, .98, .94))
    else:
        u = T - tc
        if u < 2.2: F_.bg("quarto", lz(u, 2.2, 1.3, 1.5), 1500, 760, dim=.45, tint=(.7, .8, 1.2)); F_.ch("kid", 1450, 780, 1.6, "inquieto", look=(-.6, .5), tilt=.4); F_.flush((.5, .55, .8)); glow(F_.img, 1300, 760, 300, (255, 220, 160), .3)
        else: F_.blank(); cover(F_.img, T, None, z=lz(u - 2.2, 2, .9, 1.0), corner="Página 2")
@S("a5")
def _(F_, T, t, d):
    a, b = SEG["a5"]; F_.blank(); page(F_.img, T, "Página 2", ["Nunca durma com os pés", "virados pra porta.", "É assim que defunto", "sai de casa."], a + .1, b - .3, under="virados pra porta.", sign="— Vó Cida")
@S("a6")
def _(F_, T, t, d):
    tr = wt("a6", "reparou", 4)
    if T < tr - .3:
        F_.blank(); page(F_.img, T, "Página 2", ["Nunca durma com os pés", "virados pra porta."], 0, .1); u = ease((t - .6) / 1.2); mini_bed(F_.img, 1350, 700, 0)
        d2 = ImageDraw.Draw(F_.img); col = (110, 12, 12); d2.line((1350, 820, 1350, 820 + 120 * u), fill=col, width=7)
        if u > .9: d2.polygon([(1325, 935), (1375, 935), (1350, 975)], fill=col); d2.rectangle((1270, 990, 1430, 1004), fill=col); paste(F_.img, Tx("porta", 60, col, 0, "caveat"), 1510, 990)
    else:
        u = T - tr; topdown(F_, T, 0, kid="leve", arrow=u > 2.2, z=1.0)
        if u > 1.0: paste(F_.img, Tx("SÓ CABIA ASSIM", 100, WHITE, 10), W / 2, 100, 1, back((u - 1.0) / .3))
@S("a7")
def _(F_, T, t, d): F_.bg("coz_dia", 1.3, 900, 560); F_.ch("kid", 640, 620, 2.0, "sorrindo", look=(.7, 0)); F_.ch("rose_h", 1300, 520, 1.9, "leve", look=(-.6, .1)); F_.flush((1, .98, .94))
@S("a8")
def _(F_, T, t, d): F_.bg("coz_dia", lz(t, d, 1.4, 1.6), 1250, 480); F_.ch("rose_h", 1250, 520, 2.1, "sorrindo", talk="a8", tilt=.05 * math.sin(T * 6), look=(-.5, 0)); F_.flush((1, .98, .94))
@S("a9")
def _(F_, T, t, d):
    ta = wt("a9", "arrastou", 4.5); tv = wt("a9", "virou", 6.5)
    if T < ta - .3: F_.bg("quintal", lz(t, 4, 1.0, 1.2), 900, 520, sat=.8, dim=.8, tint=(1.1, .9, .75)); F_.ch("rose_h", 1300, 560, 1.5, "serio", look=(-.5, .1)); F_.flush((1.05, .9, .8)); tag(F_.img, "FIM DA TARDE", t - .3, INK)
    else: topdown(F_, T, bedturn(T, tv, 1.6, 0, 180), who=None, ward=ease((T - ta) / 1.2), night=False, fig=(lz(T - ta, 1.2, 720, 960), 990, .5), arrow=T > tv + 1.7)
@S("a10")
def _(F_, T, t, d): F_.bg("quarto", lz(t, d, 1.6, 1.8), 1300, 520, dim=.8, tint=(1.1, .95, .8)); F_.ch("rose_h", 1250, 520, 2.0, "serio", talk="a10", look=(-.4, .2)); F_.flush((1, .9, .8))
@S("a11")
def _(F_, T, t, d): F_.bg("quarto", lz(t, d, 1.8, 2.1), 1300, 480, dim=.8, tint=(1.1, .95, .8)); F_.ch("rose_h", 1250, 520, lz(t, d, 2.0, 2.2), "medo", look=(0, .6)); F_.flush((1, .9, .8)); dark(F_.img, .35 * ease(t / 3), 960, 500, 400, 1200)
@S("b1")
def _(F_, T, t, d):
    tc = wt("b1", "corredor", 4.5)
    if T < tc - .3: F_.bg("quarto", lz(t, 4, 1.4, 1.6), 1500, 700, dim=.45, tint=(.7, .8, 1.2)); F_.ch("kid", 1450, 760, 1.6, ex("dormindo", "inquieto", (t - 1.2) / .4), look=(-.8, -.3), tilt=.4); F_.flush((.5, .55, .8)); tag(F_.img, "02:00", t, INK)
    else: F_.bg("corredor", lz(T - tc, 5, 1.0, 1.35), 900, 560, dim=.45, tint=(.75, .8, 1.1)); dark(F_.img, .75, 900, 540, 300, 1000)
@S("b2")
def _(F_, T, t, d):
    F_.bg("porta", lz(t, d, 1.3, 1.7), 960, 760, dim=.7); im = F_.img; d2 = ImageDraw.Draw(im, "RGBA"); x = 500 + 900 * ease(t / max(1, d - 1.5)); y = 540 + (1000 - F_.cy) * F_.z
    l0, _ = F_.scr(620, 0); l1, _ = F_.scr(1296, 0); d2.rectangle((l0, y - 14, l1, y + 6), fill=(255, 200, 120, 230)); x = l0 + (l1 - l0) * ease(t / max(1, d - 1.5))
    d2.rectangle((x - 110, y - 16, x + 110, y + 8), fill=(0, 0, 0, 240)); dark(im, .75, 960, 700, 300, 1000)
    for j in range(3):
        if t > .2 + j * .45: paste(im, Tx("CHHH…", 100, (230, 220, 190), 8), 560 + j * 400, 260 + j * 40, 1, 1, (-6, 4, -3)[j])
@S("b3")
def _(F_, T, t, d):
    F_.bg("quarto", 1.5, 1500, 780, dim=.45, tint=(.7, .8, 1.2)); c = F_.ctx(); tc = wt("b3", "chorou", 3)
    pup.caramelo(c, 1250, 1000, 1.5, T, 0, 0, -1); F_.flush((.55, .6, .85)); dark(F_.img, .6, 1100, 800, 300, 1000)
    if T > tc: paste(F_.img, Tx("ÃÃÃINN…", 80, (200, 220, 255), 8), 1000, 450, min(1, (T - tc) / .3))
@S("b4")
def _(F_, T, t, d):
    tv = wt("b4", "voltava", 7); n = int(len(TR_FRONT) * min(1, max(0, (T - wt("b4", "vinha", 3.5)) / max(1, tv - wt("b4", "vinha", 3.5) + .8))))
    plan(F_, T, steps=TR_FRONT, steps_n=n, z=lz(t, d, 1.0, 1.08), labels=True); tag(F_.img, "DE MANHÃ · PEGADAS DE TERRA SECA", t - .2, INK)
@S("b5")
def _(F_, T, t, d): F_.bg("corredor", 1.4, 960, 600); F_.ch("rose_h", 1000, 520, 1.9, ex("brava", "serio", t / d), talk="b5", look=(.3, .7)); F_.flush((1, .97, .92))
@S("b6")
def _(F_, T, t, d): F_.bg("corredor", lz(t, d, 1.5, 1.8), 960, 600, sat=.5); F_.ch("kid", 960, 600, 2.4, "inquieto", look=(0, .8)); F_.flush((1, .95, .9)); dark(F_.img, .4, 960, 540, 350, 1100)
def notif_scene(F_, T, t, tg, items):
    ph_bg(F_, T); phone(F_.img, T, "notif", T - tg + .3 if T > tg - .3 else -1, items, x=960 + (6 * math.sin(T * 60) if T > tg - .3 and T - tg < .8 else 0)); tag(F_.img, "03:00", t - .2, INK)
SC["d1"] = lambda F_, T, t, d: notif_scene(F_, T, t, wt("d1", "grupo", 5), ("Família", "Vó Cida: Mensagem de voz · 0:14"))
@S("d2")
def _(F_, T, t, d):
    tm = wt("d2", "sua", 4.2)
    if T < tm - .2: ph_bg(F_, T); phone(F_.img, T, "chat", t, [("Mãe", "text", "boa noite filho, juízo"), ("Vó Cida", "audio", (0, 14))], sc=lz(t, 3, 1.0, 1.2), y=lz(t, 3, 560, 520))
    else: portrait(F_, T, T - tm, "vo", "leve"); F_.img = ImageOps.grayscale(F_.img.convert("RGB")).convert("RGBA"); paste(F_.img, Tx("VÓ CIDA · FALECEU HÁ 1 MÊS", 70, WHITE, 8), W / 2, 990, min(1, (T - tm) / .4))
@S("d3")
def _(F_, T, t, d):
    ph_bg(F_, T, .25); phone(F_.img, T, "chat", t, [("Mãe", "text", "boa noite filho, juízo"), ("Vó Cida", "audio", (max(.01, min(.99, t / (d - .5))), 14))], x=640, sc=1.0, rot=-2)
    g = Fr(T); portrait(g, T, t, "vo", "serio", talk="d3", sc=1.6); el = g.img.crop((640, 60, 1280, 920)).resize((500, 672)); el = ImageOps.grayscale(el.convert("RGB")).convert("RGBA")
    m = Image.new("L", el.size, 0); ImageDraw.Draw(m).ellipse((10, 10, 490, 662), fill=255); el.putalpha(m); paste(F_.img, el, 1400, 520, .92)
@S("d4")
def _(F_, T, t, d): ph_bg(F_, T); phone(F_.img, T, "ring", t)
@S("d5")
def _(F_, T, t, d):
    if t < d * .5: ph_bg(F_, T); phone(F_.img, T, "call", t)
    else: F_.bg("hospital", lz(t, d, 1.3, 1.5), 1100, 520, dim=.9); F_.ch("rose_h", 1150, 540, 2.0, "medo", talk="d5", look=(-.3, .2)); F_.flush((.95, 1, 1))
@S("d6")
def _(F_, T, t, d): F_.bg("quarto", lz(t, d, 1.5, 1.7), 1450, 700, dim=.45, tint=(.7, .8, 1.2)); F_.ch("kid", 1420, 720, 2.0, "inquieto", look=(-.6, .2)); F_.flush((.5, .55, .8)); glow(F_.img, 1300, 760, 300, (150, 200, 255), .25)
@S("d7")
def _(F_, T, t, d):
    tv = wt("d7", "cama", 4)
    if T < tv - .5: F_.bg("hospital", 1.6, 1150, 480, dim=.85); F_.ch("rose_h", 1150, 540, 2.3, "chorando", talk="d7", look=(0, .4)); F_.flush((.95, 1, 1))
    else: topdown(F_, T, 0, kid="dormindo", who="vo", sepia=True, arrow=T > tv + 1.2, night=False, z=lz(T - tv, 4, 1.0, 1.25)); paste(F_.img, Tx("1 MÊS ATRÁS", 70, (240, 220, 180), 6, "bebas"), 300, 90)
@S("d8")
def _(F_, T, t, d):
    window(F_, T, t, knock=knocks(t, .9, 3, .28))
    for j in range(3):
        if t > .9 + j * .28: paste(F_.img, Tx("TOC", 120), 650 + j * 300, 300 - j * 30, 1, 1, (-8, 6, -4)[j])
SC["d9"] = lambda F_, T, t, d: window(F_, T, t, "rose_hn", "disf0", talk="d9", z=lz(t, d, 1.0, 1.25))
@S("d10")
def _(F_, T, t, d):
    tl = wt("d10", "voce", 3.5)
    if T < tl - .2: F_.bg("quarto", 1.5, 1450, 700, dim=.45, tint=(.7, .8, 1.2)); F_.ch("kid", 1420, 720, 2.0, "medo", look=(.8, -.4)); F_.flush((.5, .55, .8))
    else: ph_bg(F_, T); phone(F_.img, T, "loc", T - tl)
def g1A(g): g.bg("hospital", 1.35, 980, 520); g.ch("rose_h", 960, 560, 2.3, "sorrindo", blink=False)
def game1(F_, T, u=0.0):
    two_up(F_, T, g1A, lambda g: window(g, T, 0, "rose_hn", ex("disf0", "disf1", u) if u else "disf0", z=1.25, crack=.75 * u), "A · SELFIE DO PLANTÃO", "B · NA JANELA"); qt(F_.img)
@S("d11")
def _(F_, T, t, d):
    to = wt("d11", "olha", 5)
    if T < to - .2: ph_bg(F_, T); phone(F_.img, T, "chat", t, [("Mãe", "text", "chegando no plantão"), ("Mãe", "img", "selfie"), ("Vó Cida", "audio", (1, 14))], sc=lz(t, 3, 1.0, 1.15))
    else: game1(F_, T)
@S("GAME1")
def _(F_, T, t, d): game1(F_, T); timer(F_.img, T, *SEG["GAME1"], cy=560)
EAR_A = [(174, 718), (733, 718)]
@S("e1")
def _(F_, T, t, d):
    tp = wt("e1", "pele", 8); u = ease((T - tp) / 1.5) if T > tp else 0; game1(F_, T, u); im = F_.img
    if T > wt("e1", "brincos", .3):
        for (x, y) in EAR_A: ring(im, x, y, 36, (60, 230, 90), 8)
        paste(im, Tx("BRINCOS", 60, (60, 230, 90), 8), 480, 860)
    tj = wt("e1", "janela", 4.5)
    if T > tj:
        for x in (1266, 1614): ring(im, x, 605, 42, RED, 10)
        paste(im, Tx("SEM BRINCO!", 80, WHITE, 10), 1440, 860, 1, back((T - tj) / .25), -4)
@S("e2")
def _(F_, T, t, d): window(F_, T, t, "rose_hn", "monstro", talk="e2", z=lz(t, d, 1.5, 2.0), crack=.85); wash(F_.img, (255, 0, 0), .06)
@S("e3")
def _(F_, T, t, d):
    tn = wt("e3", "quando", 2.5); tm = wt("e3", "marcas", 5)
    if T < tn - .2: window(F_, T, t, "rose_hn", "monstro", z=1.3, crack=.85, dogj=ease(t / .8))
    else: window(F_, T, t, None, prints=min(1, (T - tm) / .6) if T > tm else 0, z=lz(T - tn, 5, 1.0, 1.35))
@S("f1")
def _(F_, T, t, d):
    F_.bg("zefa", lz(t, d, 1.0, 1.2), 960, 520); tc = wt("f1", "sinal", 5)
    F_.ch("zefa", 1250, 520, 1.9, ex("neutro", "serio", (T - tc) / .6), look=(-.6, .2)); F_.ch("kid", 520, 640, 1.8, "inquieto", look=(.7, -.1)); F_.flush((1, .9, .8)); wash(F_.img, (0, 0, 0), flick(T, .08))
def zefa_close(F_, T, t, d, k, e0, e1, z0=1.3, z1=1.6):
    F_.bg("zefa", lz(t, d, z0, z1), 1150, 470); F_.ch("zefa", 1100, 500, lz(t, d, 1.7, 1.8), ex(e0, e1, t / d), talk=k, look=(-.3, .1)); F_.flush((1, .9, .8)); wash(F_.img, (0, 0, 0), flick(T, .1)); dark(F_.img, .5, 1050, 480, 400, 1200)
def lazaro(F_, T, t, z=1.0, x=960, walk=0.0, fade=1.0, k=None):
    F_.bg("pasto", z, 960, 560, dim=.45, tint=(.55, .65, 1.1)); bob = math.sin(T * 5) * 8 * walk
    F_.ch("seco", x, 480 + bob, 1.35, "monstro", blink=False, tilt=.05 * math.sin(T * 2), talk=k); F_.flush((.6, .62, .75)); fade_bottom(F_.img, 760, 1000, (40, 44, 58))
    fog(F_.img, T, .45); dark(F_.img, .55, 960, 500, 350, 1100)
    if fade < 1: wash(F_.img, (40, 44, 60), 1 - fade)
@S("f2")
def _(F_, T, t, d):
    tl = wt("f2", "lazaro", 2.5)
    if T < tl - .2: zefa_close(F_, T, t, d, "f2", "serio", "serio")
    else: lazaro(F_, T, T - tl, z=lz(T - tl, 3, 1.0, 1.2)); paste(F_.img, Tx("CORPO-SECO", 120, WHITE, 10), W / 2, 110, 1, back((T - tl) / .3))
@S("f3")
def _(F_, T, t, d):
    tb = wt("f3", "enterraram", 3)
    if T < tb - .2: zefa_close(F_, T, t, d, "f3", "serio", "brava")
    else: b0 = wt("f3", "tres", 6); grave(F_, T, T - tb, d, [b0 + .3, b0 + 1.4, wt("f3", "nem", 8.5) - .6])
@S("f4")
def _(F_, T, t, d): lazaro(F_, T, t, z=lz(t, d, 1.0, 1.5), x=lz(t, d, 700, 1000), walk=1)
@S("f5")
def _(F_, T, t, d):
    tp = wt("f5", "puxa", 4.5)
    if T < tp - .3: zefa_close(F_, T, t, d, "f5", "serio", "medo", 1.5, 1.8)
    else:
        u = T - tp; topdown(F_, T, 0, kid="pavor", fig=(960, 1060 + 60 * ease((u - 1) / 2), .9), slide=.35 * ease((u - .8) / 2.2), pull=ease((u - .6) / 1.5), arrow=False)
        paste(F_.img, Tx("PELOS PÉS", 110, RED, 10), W / 2, 100, 1, back(u / .3))
@S("f6")
def _(F_, T, t, d): F_.bg("zefa", 1.5, 600, 560); F_.ch("kid", 640, 620, 2.3, "medo", look=(.6, 0)); F_.flush((1, .9, .8)); dark(F_.img, .5, 640, 560, 300, 1000)
@S("f7")
def _(F_, T, t, d):
    tn = wt("f7", "na", 5)
    if T < tn - .2: portrait(F_, T, t, "vo", "serio"); F_.img = ImageOps.colorize(F_.img.convert("L"), (20, 12, 6), (240, 214, 170)).convert("RGBA")
    else: topdown(F_, T, 0, kid="dormindo", who="vo", sepia=True, arrow=False, night=False, fig=(960, 1000, .7), z=lz(T - tn, 4, 1.0, 1.2))
@S("f8")
def _(F_, T, t, d):
    t1 = wt("f8", "sal", 1.2); t2 = wt("f8", "cama", 6); t3 = wt("f8", "olha", 11); F_.blank()
    full = ["1. Sal grosso em TODA porta e janela.", "2. Cama de cabeça pra porta.", "3. Olha o chão: ele NÃO tem sombra."]
    lines = [l for l, tt in zip(full, (t1, t2, t3)) if T > tt - .2]
    page(F_.img, T, "Dona Zefa disse:", lines, -99, -98, (25, 25, 60), 92)
@S("f9")
def _(F_, T, t, d): F_.bg("quintal", lz(t, d, 1.0, 1.25), 900, 540, dim=lz(t, d, .9, .4), tint=(1.1, .85, .7)); F_.ch("rose_h", 1300, 560, 1.3, "triste", look=(-.6, 0)); F_.flush((1, .85, .75)); tag(F_.img, "ÚLTIMO PLANTÃO", t - .3, INK)
@S("g1")
def _(F_, T, t, d):
    tc = wt("g1", "cama", 7)
    tj = wt("g1", "janela", 5.5); tp = wt("g1", "pelo", 9)
    if T < tc - .3: plan(F_, T, salt=(ease((T - wt("g1", "sal", 3)) / 1.5), ease((T - tj) / 1.2)), z=1.0); tag(F_.img, "SAL GROSSO", t - .5, INK)
    elif T < tp - .3: topdown(F_, T, 180, kid="leve")
    else: plan(F_, T, salt=(1, 1), z=lz(T - tp, 3, 1.0, 1.25), cx=lz(T - tp, 3, 960, 1200)); dark(F_.img, .5, 960, 540, 350, 1100)
@S("g2")
def _(F_, T, t, d):
    td = wt("g2", "duas", 1.5)
    F_.bg("quarto", lz(t, d, 1.4, 1.6), 1500, 760, dim=.4, tint=(.7, .8, 1.2)); F_.ch("kid", 1450, 780, 1.6, ex("inquieto", "dormindo", (t - d + 1.8) / 1.2), look=(-.6, -.3), tilt=.4); F_.flush((.5, .55, .8))
    tag(F_.img, "01:00" if T < td - .1 else "02:00", 0.3, INK)
@S("g3")
def _(F_, T, t, d):
    tv = wt("g3", "virando", 6.5)
    if T < tv - .3: F_.blank((2, 2, 4)); im = F_.img; d2 = ImageDraw.Draw(im); d2.rounded_rectangle((560, 330, 1360, 750), 50, fill=(18, 18, 22), outline=(60, 60, 66), width=10); glow(im, 960, 540, 600, (255, 30, 10), .35); paste(im, text_el("3:00", "anton", 330, (255, 40, 24), 0), 960, 540)
    else: topdown(F_, T, bedturn(T, tv, 3.0, 180, 0), kid="pavor", fig=(960, 1000, .6), z=lz(T - tv, 4, 1.0, .95)); dark(F_.img, .5, 960, 540, 380, 1100)
SC["g4"] = lambda F_, T, t, d: door_imp(F_, T, t, d, "g4", 2.0, 2.6, "disf1")
@S("g5")
def _(F_, T, t, d):
    tm = wt("g5", "mas", 2.5); tc = wt("g5", "cozinha", 9.5); te = wt("g5", "esqueceu", 11.5)
    if T < tm - .2: door_imp(F_, T, t, d, None, 2.6, 2.9, "disf2")
    elif T < tc - .2: plan(F_, T, salt=(1, 1), z=1.0)
    elif T < te - .2: plan(F_, T, salt=(1, 1), kitchen_x=min(1, (T - tc + .2) / .3), steps=TR_KITCH, steps_n=int(len(TR_KITCH) * min(1, (T - tc) / 1.6)), hl=(1560, 660))
    else:
        u = T - te; F_.bg("coz_porta", lz(u, 3, 1.0, 1.3), 1150, 640, dim=.55, tint=(.7, .8, 1.15)); dark(F_.img, .5, 1100, 600, 350, 1100)
        paste(F_.img, Tx("PORTA DA COZINHA: SEM SAL", 96, RED, 10), W / 2, 110, 1, back(u / .3))
@S("g6")
def _(F_, T, t, d):
    tc = wt("g6", "porta", 5.5)
    if T < tc - .3: window(F_, T, t, None, lights=min(1, t / 2.6))
    else: F_.bg("corredor", lz(T - tc, 2, 1.0, 1.2), 999, 482, dim=.6); glow(F_.img, 999, 400, 400, (255, 220, 160), .35); dark(F_.img, .6, 999, 480, 300, 1100)
@S("g7")
def _(F_, T, t, d): F_.bg("corr2", lz(t, d, 1.3, 1.9), 960, 600, dim=.65); farmom(F_, T, "rose_h", "pavor", 960, 600, .5, talk="g7"); glow(F_.img, 960, 300, 380, (255, 220, 160), .25); dark(F_.img, .55, 960, 560, 300, 1100)
FY = {}
def wall_mom(g, name, exp, shadow, blink=True):
    g.bg("parede", 1.0, 960, 540, dim=1.0, tint=(1.0, .95, .85))
    if shadow:
        sh = Fr(g.T); sh.blank((0, 0, 0)); sh.ch(name, 960, 620, 2.05, exp, blink=False); sh.flush(); a = np.asarray(sh.img)[:, :, :3].max(2) > 6
        m = Image.fromarray((a * 210).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)); m = m.transform((W, H), Image.AFFINE, (1, 0, -150, 0, 1, -40))
        g.img.paste(Image.new("RGB", (W, H), (30, 20, 12)), (0, 0), m)
    g.ch(name, 960, 620, 1.9, exp, blink=blink); g.flush((1, .95, .88)); glow(g.img, 960, 40, 500, (255, 220, 150), .15)
def gA(g, mon=0.0): wall_mom(g, "rose_hn", ex("disf0", "monstro", mon) if mon else "disf0", False, blink=False)
def gB(g): wall_mom(g, "rose_h", "inquieto", True)
@S("g8")
def _(F_, T, t, d):
    tq = wt("g8", "qual", 9); to = wt("g8", "outra", 4)
    if T < to - .2:
        F_.bg("corr2", lz(t, 4, 1.3, 1.45), 960, 600, dim=.65); farmom(F_, T, "rose_h", "medo", 960, 600, .5); F_.ch("rose_hn", 420, 560, 2.2, "disf1", blink=False, look=(.8, 0)); F_.flush((.6, .58, .66)); dark(F_.img, .5, 800, 500, 400, 1200)
    else: two_up(F_, T, gA, gB, "A · PORTA DO QUARTO", "B · FIM DO CORREDOR")
    if T > tq - .2: qt(F_.img, 1, back((T - tq + .2) / .3))
@S("GAME2")
def _(F_, T, t, d): two_up(F_, T, gA, gB, "A · PORTA DO QUARTO", "B · FIM DO CORREDOR"); qt(F_.img); timer(F_.img, T, *SEG["GAME2"], cy=260)
@S("g9")
def _(F_, T, t, d):
    tn = wt("g9", "da", 3.4); u = ease((T - tn - .8) / .8) if T > tn else 0
    two_up(F_, T, lambda g: gA(g, u), gB, "A · PORTA DO QUARTO", "B · FIM DO CORREDOR"); im = F_.img; fy = FY.get("b", 900)
    if T > wt("g9", "do", 1.2): ring(im, 960 + 770, 520, 170, (60, 230, 90), 10); paste(im, Tx("TEM SOMBRA", 70, (60, 230, 90), 8), 1440, 330)
    if T > tn: ring(im, 770, 520, 170, RED, 12); paste(im, Tx("SEM SOMBRA!", 90, WHITE, 10), 480, 330, 1, back((T - tn) / .25), -5)
    wash(im, (255, 0, 0), .25 * max(0, 1 - (T - tn) * 3) if T > tn else 0)
@S("JUMP")
def _(F_, T, t, d):
    if t < 1.0:
        F_.blank((40, 20, 10)); F_.ch("rose_hn", 960 + math.sin(T * 90) * 30, 420 + 160 * ease(t / .3), 2.5 + 3.8 * ease(t / .3), "monstro_grito", blink=False, tilt=.15); F_.flush(); wash(F_.img, (255, 255, 255), max(0, 1 - abs(t - .28) * 10)); dark(F_.img, .5, 960, 540, 500, 1200)
    else: F_.blank()
@S("g10")
def _(F_, T, t, d):
    topdown(F_, T, 0, kid="pavor", fig=(960, 1080 + 80 * ease(t / 3), .95), slide=.45 * ease((t - .2) / 2.5), pull=ease(t / 1.2), arrow=False, z=1.0 + .02 * math.sin(T * 40), cy=600)
    wash(F_.img, (255, 0, 0), .07); paste(F_.img, Tx("IGUAL UM CAIXÃO", 100, RED, 10), W / 2, 100, 1 if T > wt("g10", "igual", 4.5) else 0)
@S("g11")
def _(F_, T, t, d):
    tj = wt("g11", "jogou", 5)
    if T < tj - .2:
        F_.bg("quarto", 2.0, 800, 900, dim=.35, tint=(.7, .8, 1.2)); c = F_.ctx(); u = ease(t / 1.2)
        c.save(); c.translate(960, 1300 - 450 * u); c.rectangle(-120, 60, 240, 500); c.set_source_rgb(*rgbf((60, 80, 150))); c.fill_preserve(); c.set_source_rgb(.1, .08, .1); c.set_line_width(7); c.stroke()
        c.save(); c.scale(1.25, 1); c.arc(0, 0, 110, 0, 7); c.restore(); c.set_source_rgb(*rgbf((222, 172, 132))); c.fill_preserve(); c.set_source_rgb(.2, .1, .08); c.set_line_width(7); c.stroke()
        for j in range(4): c.save(); c.translate(-96 + j * 64, -70); c.scale(1, 1.3); c.arc(0, 0, 34, 0, 7); c.restore(); c.set_source_rgb(*rgbf((228, 180, 140))); c.fill_preserve(); c.set_source_rgb(.2, .1, .08); c.set_line_width(6); c.stroke()
        rnd = random.Random(5)
        for _ in range(40): c.new_sub_path(); c.arc(rnd.uniform(-110, 110), rnd.uniform(-160, -90), rnd.uniform(5, 10), 0, 7); c.set_source_rgb(.97, .97, .95); c.fill()
        c.restore(); F_.flush((.6, .62, .8)); paste(F_.img, Tx("SAL GROSSO", 100, WHITE, 10), W / 2, 120, 1, back((t - .8) / .3))
    else: F_.blank((30, 20, 16)); F_.ch("rose_hn", 1100, 480, 2.6, "monstro_grito", blink=False, tilt=-.1); F_.flush((.8, .75, .75)); salt_burst(F_.img, T, tj - .1, 1100, 440)
@S("g12")
def _(F_, T, t, d):
    F_.blank((30, 20, 16)); F_.ch("rose_hn", 1100 + math.sin(T * 70) * 25, 480, 2.8, "monstro_grito", blink=False, tilt=-.1 + .1 * math.sin(T * 30)); F_.flush((.8, .75, .75)); salt_burst(F_.img, T, wt("g11", "jogou", 5) - .1, 1100, 440)
    wash(F_.img, (255, 255, 255), max(0, .6 - t * 2))
@S("g13")
def _(F_, T, t, d):
    tc = wt("g13", "caramelo", 4); tm = wt("g13", "sua", 7)
    if T < tc - .2:
        F_.blank((30, 20, 16)); F_.ch("rose_hn", 1100, 480, 2.6, ex("monstro_grito", "monstro", t / 2), blink=False, tilt=.05 * math.sin(T * 40)); F_.flush((.75, .7, .7)); d2 = ImageDraw.Draw(F_.img); rnd = random.Random(9)
        for _ in range(int(min(14, t * 10))): x = rnd.uniform(800, 1400); y = rnd.uniform(150, 850); d2.line([(x, y), (x + rnd.uniform(-90, 90), y + rnd.uniform(40, 120))], fill=(250, 210, 150), width=5)
    elif T < tm - .2: F_.bg("corredor", 1.8, 700, 900, dim=.5, shake=14); c = F_.ctx(); pup.caramelo(c, 900, 1000, 1.8, T, 1.0, 0, 1); F_.flush((.9, .7, .7)); paste(F_.img, Tx("GRRRR!", 120, YEL, 10), 1350, 300, 1, back((T - tc) / .25), 6)
    else: F_.bg("corr2", lz(T - tm, 3, 1.2, 1.0), 960, 560, dim=.7, shake=6); F_.ch("rose_h", 1220, 540, 1.9, "pavor", look=(-.7, .3), tilt=-.1); F_.ch("kid", 700, 640, 1.8, "pavor", look=(.6, -.3), tilt=.15); F_.flush((.95, .85, .8)); dark(F_.img, .45, 960, 540, 400, 1200)
@S("g14")
def _(F_, T, t, d): lazaro(F_, T, t, z=lz(t, d, 1.3, 1.0), x=lz(t, d, 960, 1500), walk=1, fade=max(0, 1 - t / max(1, d - 1.0)))
@S("h1")
def _(F_, T, t, d):
    topdown(F_, T, 180, kid="dormindo", mom=True, arrow=False, night=False, z=lz(t, d, 1.0, 1.15)); wash(F_.img, (255, 240, 200), .12 + max(0, .6 - t))
@S("h2")
def _(F_, T, t, d):
    F_.bg("quarto", lz(t, d, 1.4, 1.6), 1000, 560, tint=(1.15, 1.1, 1.0), dim=1.15, sat=.8); F_.ch("kid", 1200, 640, 1.6, ex("inquieto", "alivio", t / 1.5), look=(-.8, -.1), tilt=-.1)
    F_.ch("rose_h", 830, 540, 1.75, "chorando", talk="h2", look=(.7, .2), tilt=.1); F_.flush((1, .97, .92)); wash(F_.img, (255, 240, 200), .12)
@S("h3")
def _(F_, T, t, d): topdown(F_, T, 180, kid="dormindo", dog=.7, arrow=t > 2.5, night=False, z=lz(t, d, 1.0, 1.4), cy=lz(t, d, 540, 330))
@S("h4")
def _(F_, T, t, d):
    if T < wt("h4", "na", 4) - .2: F_.bg("hospital", lz(t, 4, 1.0, 1.2), 960, 560, dim=.8); F_.ch("rose_h", 1200, 560, 1.7, "leve", look=(-.4, .1)); F_.flush((1, 1, 1))
    else: notif_scene(F_, T, t, wt("h4", "grupo", 9), ("Família", "Vó Cida: Foto"))
@S("h5")
def _(F_, T, t, d): ph_bg(F_, T, .25); phone(F_.img, T, "chat", t, [("Vó Cida", "audio", (1, 14)), ("Vó Cida", "img", "foto")], sc=lz(t, d, 1.0, 1.3), y=lz(t, d, 560, 420))
@S("h6")
def _(F_, T, t, d):
    tv = wt("h6", "virada", 5)
    if T < tv - 1.5: ph_bg(F_, T, .25); phone(F_.img, T, "chat", t, [("Vó Cida", "audio", (1, 14)), ("Vó Cida", "img", "foto")], sc=1.3, y=420); paste(F_.img, Tx("ENVIADA POR: VÓ CIDA", 80, RED, 8), W / 2, 90, min(1, t / .3))
    else:
        u = T - tv + 1.5; topdown(F_, T, 0, kid="dormindo", arrow=u > 1.6, z=lz(u, 4, 1.0, 1.3), cy=lz(u, 4, 540, 700)); F_.img = ImageEnhance.Brightness(F_.img).enhance(1.2)
        im = F_.img; ImageDraw.Draw(im).rectangle((0, 0, W - 1, H - 1), outline=(255, 255, 255), width=14); wash(im, (255, 255, 255), max(0, .9 - u * 3))
        if T > SEG["h6"][1] - 1.5: wash(im, (120, 0, 0), .2)
@S("r1")
def _(F_, T, t, d):
    a, b = SEG["r1"]; tc = wt("r1", "corpo", 9); F_.blank()
    if T < tc - .3: page(F_.img, T, "Posição do morto", ["Pés pra porta: é assim que", "o caixão sai de casa."], a + .2, a + 4.5, (25, 25, 60), 100); mini_bed(F_.img, 1500, 800, 0, sc=1.1)
    else: page(F_.img, T, "Corpo-seco", ["Lenda de Minas, São Paulo", "e Paraná: o homem tão ruim", "com os pais que nem a terra", "aceitou o corpo."], tc, b - 1.5, (25, 25, 60), 96)
    paste(F_.img, text_el("Fontes: Toda Matéria (Lenda do Corpo-seco) · Catraca Livre (\"posição do morto\")", "inter", 30, (60, 50, 40), 0), W / 2, 1035)
@S("h7")
def _(F_, T, t, d):
    F_.blank(); page(F_.img, T, "Página 3", ["…"], SEG["h7"][0] + 2, SEG["h7"][0] + 3); paste(F_.img, Tx("QUAL CRENDICE DA SUA VÓ", 96, WHITE, 10), W / 2, 560, 1, back(t / .3))
    paste(F_.img, Tx("VIRA A PÁGINA 3?", 96, WHITE, 10), W / 2, 680, 1, back((t - .2) / .3)); paste(F_.img, Tx("COMENTA AÍ", 110, YEL, 10), W / 2, 820, 1, back((t - .5) / .3))
@S("END")
def _(F_, T, t, d):
    F_.blank(); cover(F_.img, T, ["O Caderno", "da Vó"], 0, .1, z=.8); im = F_.img
    paste(im, Tx("PÁGINA 3 EM BREVE", 110, WHITE, 10), W / 2, 110, min(1, t / .4)); b = Image.new("RGBA", (620, 120), RED + (255,)); ImageDraw.Draw(b).text((310, 56), "INSCREVA-SE", font=F("anton", 84), fill=WHITE, anchor="mm"); paste(im, b, W / 2, 985, 1, back((t - .6) / .3))
    paste(im, text_el("história fictícia inspirada no folclore · narração e vozes por IA · Contos Sombrosos", "inter", 26, (220, 220, 220), 3), W / 2, 1060)
    paste(im, text_el("Música: Kevin MacLeod (incompetech.com) — CC BY 4.0", "inter", 26, (220, 220, 220), 3), W / 2, 1024)

NOCAP = {"TITLE", "CH1", "CH2", "CH3", "CH4", "CH5", "REAL", "GAME1", "GAME2", "JUMP", "END"}
HARD = {"c4", "TITLE", "a1", "a4", "a7", "b1", "b4", "d1", "d4", "d8", "f1", "f2", "f4", "g1", "g3", "g6", "g10", "g11", "h1", "h3", "h4", "r1"}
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
