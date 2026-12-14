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
