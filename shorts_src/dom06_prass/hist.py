"""DOM 06/12 12:30 — História que ninguém conta: Fernando Prass bate o último pênalti da final da Copa do Brasil 2015 (Gazeta Esportiva, Lance!).
Gancho atual: final Grêmio x Palmeiras (jogo único, domingo 16h) e Carlos Miguel 100% em disputas de pênaltis (Tribuna de Jundiaí, ABCdoABC, A Crítica)."""
import sys
sys.path.insert(0, "/home/claude/dom06"); sys.path.insert(1, "/home/claude/work/shorts_v3")
from extra import *
from PIL import ImageOps
from scripts import HIST
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji, fotofx
from fonts import F
D = "/home/claude/dom06/img/"
PRASS = D + "prass.jpg"; FINAL = Image.open(D + "final.jpg").convert("RGBA"); CM = D + "cm.jpg"
CR_P = "Foto: Roberto Sabino / Wikimedia Commons, CC BY 2.0"
CR_F = "Imagem: TV Alviverde / Wikimedia Commons, CC BY 3.0"
CR_C = "Foto: NullReason / Wikimedia Commons, CC BY-SA 4.0"
YEL = (255, 222, 40); PG = (90, 230, 130)


def wt(i, w, d=0.5, nth=0):
    k = 0
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)):
            if k == nth: return c["t0"] - S.segs[i][0]
            k += 1
    return d


def big(s, size, col=WHITE, st=12, fn="anton"): return text_el(s, F(fn, size), col, st)
def emo(img, name, x, y, t, t0, sz=170):
    if t >= t0: paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))
def flash(img, t, t0, a=220, d=0.18):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(a * (1 - (t - t0) / d)))))
def sepia(img, k=1.0):
    if k <= 0: return
    g = ImageOps.grayscale(img.convert("RGB")); s = ImageOps.colorize(g, (30, 20, 10), (245, 225, 185)).convert("RGBA")
    img.paste(Image.blend(img, s, k) if k < 1 else s)
def grain(img, T, a=24):
    rng = np.random.default_rng(int(T * 30)); n = rng.integers(0, a, (H // 4, W // 4), dtype=np.uint8)
    m = Image.fromarray(n, "L").resize((W, H)); img.alpha_composite(Image.merge("RGBA", (m, m, m, m)))
def spot(img, x, y, r, dim=200):  # holofote: escurece tudo menos um círculo
    m = Image.new("L", (W, H), dim); ImageDraw.Draw(m).ellipse((x - r, y - r * 0.55, x + r, y + r * 0.55), fill=0)
    m = m.filter(ImageFilter.GaussianBlur(60)); blk = Image.new("RGBA", (W, H), (0, 0, 0, 255)); blk.putalpha(m); img.alpha_composite(blk)
def ball(sz, rot=0):
    sz = int(sz); im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((2, 2, sz - 2, sz - 2), fill=(250, 250, 250), outline=(20, 20, 20), width=max(3, sz // 30))
    for a in range(0, 360, 72):
        x = sz / 2 + sz * 0.3 * math.cos(math.radians(a + rot)); y = sz / 2 + sz * 0.3 * math.sin(math.radians(a + rot))
        d.regular_polygon((x, y, sz * 0.1), 5, fill=(25, 25, 25), rotation=a + rot)
    d.regular_polygon((sz / 2, sz / 2, sz * 0.12), 5, fill=(25, 25, 25), rotation=rot)
    return im
def goal_frame(w):
    w = int(w); h = int(w * 0.36); im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x in range(10, w, 36): d.line((x, 10, x, h + 10), fill=(255, 255, 255, 70), width=2)
    for y in range(10, h, 36): d.line((10, y, w + 10, y), fill=(255, 255, 255, 70), width=2)
    d.line((10, h + 10, 10, 10), fill=WHITE, width=14); d.line((10, 10, w + 10, 10), fill=WHITE, width=14); d.line((w + 10, 10, w + 10, h + 10), fill=WHITE, width=14)
    return im
def glove(sz):
    sz = int(sz); im = Image.new("RGBA", (sz, int(sz * 1.2)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = (30, 160, 80); o = (10, 50, 25); lw = max(4, sz // 40)
    d.rounded_rectangle((sz * 0.18, sz * 0.45, sz * 0.86, sz * 1.15), int(sz * 0.12), fill=c, outline=o, width=lw)
    for k in range(4):
        x0 = sz * (0.2 + k * 0.165); d.rounded_rectangle((x0, sz * (0.06 + 0.04 * abs(k - 1.5)), x0 + sz * 0.15, sz * 0.62), int(sz * 0.07), fill=c, outline=o, width=lw)
    d.rounded_rectangle((0, sz * 0.5, sz * 0.26, sz * 0.78), int(sz * 0.1), fill=c, outline=o, width=lw)
    d.rectangle((sz * 0.18, sz * 0.98, sz * 0.86, sz * 1.08), fill=WHITE)
    return im
def pen_row(marks, label, w=920):
    h = 150; p = panel(w, h, (14, 16, 22, 235), 30); d = ImageDraw.Draw(p)
    d.text((40, h / 2), label, font=F("anton", 64), fill=WHITE, anchor="lm")
    for k, m in enumerate(marks):
        x = 330 + k * 115; c = {1: (40, 200, 90), 0: (230, 50, 50), None: (70, 70, 80)}[m]
        d.ellipse((x - 42, h / 2 - 42, x + 42, h / 2 + 42), fill=c, outline=WHITE, width=5)
        if m == 1: d.line((x - 20, h / 2 + 2, x - 4, h / 2 + 18, x + 22, h / 2 - 16), fill=WHITE, width=10)
        if m == 0: d.line((x - 18, h / 2 - 18, x + 18, h / 2 + 18), fill=WHITE, width=10); d.line((x - 18, h / 2 + 18, x + 18, h / 2 - 18), fill=WHITE, width=10)
    return p
def clockbox(sz, m):
    sz = int(sz); im = Image.new("RGBA", (int(sz * 2), sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, sz * 2, sz), 26, fill=(15, 18, 26, 240), outline=WHITE, width=6)
    d.text((sz, sz / 2), f"{int(m)}'", font=F("anton", int(sz * 0.7)), fill=YEL, anchor="mm"); return im


# ---------------- cenas ----------------
def s0(img, t, T):  # gancho: ÚLTIMO PÊNALTI -> GOLEIRO
    tg = wt(0, "goleiro", 1.5) - 0.12
    if t < tg:
        img.alpha_composite(rays(W, H, cx, 1000, T, (255, 240, 200), 16, 45))
        paste(img, goal_frame(900), cx, 760, 1, 1.0 + 0.04 * t)
        ImageDraw.Draw(img).ellipse((cx - 60, 1230, cx + 60, 1262), fill=(250, 250, 250, 220))
        paste(img, ball(170, T * 40), cx, 1170, 1, 1.0 + 0.05 * math.sin(t * 9))
        spot(img, cx, 1100, 520, 150)
        paste(img, big("ÚLTIMO PÊNALTI", 150, WHITE, 14), cx + shake(t, 0.0, 16), 420, 1, 0.9 + 0.1 * back(min(1, t / 0.25)), -2)
        pop(img, big("DA FINAL...", 110, YEL, 12), cx, 580, t, wt(0, "final", 0.9) - 0.1, 0.25, 2)
        tq = wt(0, "quem", 1.4) - 0.1; flash(img, t, tq, 200)
        pop(img, big("QUEM BATEU?", 150, WHITE, 14), cx + shake(t, tq, 14), 1450, t, tq, 0.22, -3)
    else:
        img.paste(fotofx.pop3d(PRASS, t - tg, 1.5, focus=(0.5, 0.35), h=1250, y=1080, blur=12, dim=120))
        flash(img, t, tg, 240)
        pop(img, stamp("O GOLEIRO!", 150, RED), cx + shake(t, tg + 0.05, 20), 430, t, tg, 0.22, -6)
        pop(img, glove(170), 900, 1480, t, tg + 0.2, 0.25, 12)
        fotofx.credit(img, CR_P, y=H - 110)
def s1(img, t, T):  # 2015, final
    pop(img, chip("2 DE DEZEMBRO DE 2015", 50, INK, (235, 225, 200)), cx, 330, t, 0.0, 0.25, -2)
    pop(img, big("2015", 220, WHITE, 14), cx, 520, t, 0.0, 0.3, -3)
    tf = wt(1, "final", 1.0) - 0.15
    if t > tf:
        paste(img, fotofx.polaroid(FINAL, 860, -3), cx, 900, 1, 0.92 + 0.08 * back(min(1, (t - tf) / 0.3)) + 0.02 * t)
        pop(img, chip("FINAL • COPA DO BRASIL", 54, INK, YEL), cx, 1150, t, tf + 0.1, 0.25, 2)
    sepia(img); grain(img, T)
    tp = wt(1, "palmeiras", 2.3) - 0.15
    pop(img, logo("PAL", 200), cx - 200, 1360, t, tp); pop(img, big("x", 100), cx, 1360, t, tp + 0.08); pop(img, logo("SAN", 200), cx + 200, 1360, t, wt(1, "santos", 3.0) - 0.15)
    if t > tf: fotofx.credit(img, CR_F, y=H - 110)
def s2(img, t, T):  # perdeu a ida, Dudu 1, Dudu 2
    tv = wt(2, "volta", 1.6) - 0.15
    if t < tv:
        pop(img, chip("JOGO DE IDA", 56, WHITE, INK), cx, 560, t, 0.0)
        pop(img, scorebox("SAN", "PAL", 1, 0, 150), cx + shake(t, 0.6, 10), 860, t, 0.1)
        pop(img, stamp("PERDEU", 110, RED), cx, 1130, t, wt(2, "perdeu", 0.6), 0.25, -6)
    else:
        u1 = wt(2, "um", 2.3, 0) - 0.1; u2 = wt(2, "dois", 3.4) - 0.1
        g = 2 if t >= u2 else (1 if t >= u1 else 0)
        pop(img, chip("JOGO DE VOLTA", 56, INK, YEL), cx, 520, t, tv)
        paste(img, scorebox("PAL", "SAN", g, 0, 150), cx + shake(t, u1, 12) + shake(t, u2, 14), 800, 1, 1.0 + (0.06 if (u1 <= t < u1 + 0.2 or u2 <= t < u2 + 0.2) else 0))
        pop(img, big("DUDU", 170, PG, 14), cx, 1110, t, u1, 0.25, -3)
        pop(img, big("2x", 130, YEL, 12), cx + 300, 1060, t, u2, 0.25, 8)
        emo(img, "fogo", 230, 1080, t, u2 + 0.1, 150)
    sepia(img, 0.9); grain(img, T)
def s3(img, t, T):  # 41' Ricardo Oliveira, pênaltis
    tq = wt(3, "quarenta", 1.6) - 0.2; tr = wt(3, "ricardo", 3.2) - 0.15; tp = wt(3, "penaltis", 4.0) - 0.15
    if t < tq:
        trophy_el = trophy(420); paste(img, trophy_el, cx, 850, 1, 0.95 + 0.05 * t)
        pop(img, big("A TAÇA TAVA NA MÃO", 100, WHITE, 12), cx, 1180, t, 0.05, 0.25, -2)
    elif t < tr:
        m = 38 + (41 - 38) * ease((t - tq) / max(0.3, tr - tq - 0.1)); paste(img, clockbox(220, m), cx + shake(t, tr - 0.1, 10), 820, 1)
        pop(img, chip("2º TEMPO", 54, INK, YEL), cx, 1030, t, tq)
    else:
        img.alpha_composite(Image.new("RGBA", (W, H), (120, 0, 0, 90)))
        paste(img, scorebox("PAL", "SAN", 2, 1, 150), cx + shake(t, tr, 22), 700, 1, 1.0 + 0.08 * (1 - min(1, (t - tr) / 0.2)))
        pop(img, big("RICARDO OLIVEIRA", 110, WHITE, 12), cx, 930, t, tr + 0.05, 0.25, 2)
        pop(img, stamp("PÊNALTIS!", 150, RED), cx + shake(t, tp, 18), 1170, t, tp, 0.22, -7)
        emo(img, "grito", 880, 1370, t, tr + 0.3, 150)
    sepia(img, 0.85); grain(img, T)
def s4(img, t, T):  # disputa
    tr = wt(4, "perde", 0.8) - 0.15; tp = wt(4, "voa", 2.0) - 0.2; tg = wt(4, "gustavo", 3.0) - 0.1
    pop(img, big("DISPUTA DE PÊNALTIS", 96, WHITE, 12), cx, 400, t, 0.0, 0.25, -2)
    pop(img, pen_row([1, 0 if t >= tr else None, None, None, None], "PAL"), cx, 640, t, 0.05)
    pop(img, pen_row([1, 1, 0 if t >= tp else None, None, None], "SAN"), cx, 820, t, 0.15)
    pop(img, chip("RAFAEL MARQUES PERDE", 50, WHITE, RED), cx, 990, t, tr, 0.25, -2)
    if t > tp:
        img.paste(Image.alpha_composite(img, Image.new("RGBA", (W, H), (0, 0, 0, int(140 * min(1, (t - tp) / 0.2))))))
        pop(img, fotofx.polaroid(PRASS, 470, -5), cx - 170, 1290, t, tp, 0.3, 0)
        pop(img, stamp("DEFENDEU!", 110, (40, 200, 90)), cx + 250 + shake(t, tg, 14), 1210, t, tg, 0.22, 8)
        pop(img, glove(170), cx + 270, 1430, t, tp + 0.1, 0.25, -12)
        fotofx.credit(img, CR_P, y=H - 110)
    sepia(img, 0.8); grain(img, T)
def s5(img, t, T):  # o detalhe: o último pênalti, vai o goleiro
    tu = wt(5, "ultimo", 2.2) - 0.15; tg = wt(5, "goleiro", 3.5) - 0.12
    pop(img, chip("O DETALHE", 56, INK, YEL), cx, 360, t, 0.0, 0.25, -3)
    paste(img, goal_frame(820), cx, 700, 1, 1.0 + 0.05 * t)
    ImageDraw.Draw(img).ellipse((cx - 55, 1110, cx + 55, 1140), fill=(250, 250, 250, 220)); paste(img, ball(150, T * 20), cx, 1060, 1)
    if tu < t < tg: pop(img, big("ÚLTIMO PÊNALTI", 120, WHITE, 12), cx, 1300, t, tu, 0.25, 2)
    spot(img, cx, 1060, 600, 170 if t < tg else 120)
    if t > tg:
        u = ease((t - tg) / 0.4); st = fotofx.sticker(PRASS, 640); paste(img, st, cx - 210, 1150 + 500 * (1 - u), 1, 1.0)
        pop(img, big("O GOLEIRO?!", 110, YEL, 12), cx + 190, 1340, t, tg + 0.05, 0.25, -6)
        emo(img, "olhos", 860, 1060, t, tg + 0.2, 150)
        fotofx.credit(img, CR_P, y=H - 110)
    sepia(img, 0.75); grain(img, T, 18)
def s6(img, t, T):  # GOL! campeão (a cor volta)
    tgol = wt(6, "gol", 1.6) - 0.1; tc = wt(6, "campeao", 2.4) - 0.15
    if t < tgol:
        img.paste(fotofx.pop3d(PRASS, t, 2.0, focus=(0.5, 0.35), h=1150, y=1100, blur=10, dim=130))
        pop(img, big("FERNANDO PRASS", 120, WHITE, 12), cx, 430, t, 0.0, 0.25, -2)
        sepia(img, 0.7); fotofx.credit(img, CR_P, y=H - 110)
    else:
        img.alpha_composite(rays(W, H, cx, 820, T, (150, 255, 170), 16, 70))
        flash(img, t, tgol, 255, 0.22)
        pop(img, big("GOL!", 300, YEL, 18), cx + shake(t, tgol, 20), 640, t, tgol, 0.22, -4)
        pop(img, trophy(470), cx, 1040, t, tc, 0.3)
        pop(img, big("PALMEIRAS CAMPEÃO", 120, WHITE, 12), cx, 1380, t, tc + 0.05, 0.25, 2)
        pop(img, logo("PAL", 170), 150, 1080, t, tc + 0.1, 0.25, -8); pop(img, chip("TRI DA COPA", 46, INK, YEL), 900, 1080, t, tc + 0.15, 0.25, 6)
        if t - tgol < 2.0: img.alpha_composite(confetti(W, H, t - tgol, seed=7))
def s7(img, t, T):  # domingo: Carlos Miguel
    img.paste(fotofx.pop3d(CM, t, 4.5, focus=(0.5, 0.35), h=1100, y=1180, blur=12, dim=120))
    pop(img, chip("DOMINGO • 16H • BRASÍLIA", 50, INK, YEL), cx, 300, t, 0.0, 0.25, -2)
    pop(img, logo("GRE", 170), cx - 180, 470, t, 0.1); pop(img, big("x", 90), cx, 470, t, 0.15); pop(img, logo("PAL", 170), cx + 180, 470, t, 0.2)
    tn = wt(7, "nunca", 2.6) - 0.15
    pop(img, big("CARLOS MIGUEL", 110, WHITE, 12), cx, 660, t, wt(7, "carlos", 2.0) - 0.15, 0.25, 2)
    pop(img, stamp("100% NOS PÊNALTIS", 90, (40, 200, 90)), cx + shake(t, tn + 0.05, 12), 1330, t, tn, 0.22, -5)
    emo(img, "fogo", 900, 860, t, tn + 0.2, 140)
    fotofx.credit(img, CR_C, y=H - 110)
def s8(img, t, T):  # CTA
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 40))
    paste(img, fotofx.sticker(CM, 520), 300, 760, 1, 1.0 + 0.02 * math.sin(t * 3))
    paste(img, glove(200), 330, 1030, 1, 1.0, -10)
    pop(img, big("ELE BATE", 120, WHITE, 12), 760, 600, t, 0.0, 0.25, -3)
    pop(img, big("O ÚLTIMO?", 120, YEL, 12), 760, 740, t, 0.15, 0.25, 3)
    tc = wt(8, "comenta", 2.4) - 0.1
    pop(img, chip("SIM", 120, WHITE, (40, 170, 80)), 330, 1270, t, tc, 0.25, -4)
    pop(img, chip("NÃO", 120, WHITE, RED), 750, 1270, t, tc + 0.15, 0.25, 4)
    fotofx.credit(img, CR_C, y=H - 205, size=21); fotofx.credit(img, CR_P + " • " + CR_F.replace("Imagem: ", ""), y=H - 170, size=19)
    paste(img, text_el(emoji.CREDIT, font("sb", 20), (235, 235, 235), 3), W / 2, H - 125, 0.85)


S = Short("/home/claude/dom06/hist", HIST, [s0, s1, s2, s3, s4, s5, s6, s7, s8], "HISTÓRIA QUE NINGUÉM CONTA",
          ["night", "dark", "dark", "dark", "night", "night", "green", "dark", "green"], "Lasting_Hope", 0)
S.CAPY = 0.86
if __name__ == "__main__":
    sg = S.segs
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", wt(0, "goleiro", 1.5) - 0.2, 0.45), ("whoosh_2", wt(0, "quem", 1.4) - 0.2, 0.3), ("whoosh_boom", wt(0, "goleiro", 1.5) - 0.62, 0.3),
          ("camera_click", sg[1][0] + wt(1, "final", 1.0) - 0.15, 0.3), ("pop_1", sg[1][0] + wt(1, "palmeiras", 2.3) - 0.15, 0.3), ("pop_1", sg[1][0] + wt(1, "santos", 3.0) - 0.15, 0.3),
          ("pop_1", sg[2][0], 0.35), ("tambor_impacto", sg[2][0] + wt(2, "perdeu", 0.6), 0.35), ("torcida_aww", sg[2][0] + wt(2, "perdeu", 0.6), 0.22), ("whoosh_2", sg[2][0] + wt(2, "volta", 1.6) - 0.3, 0.3), ("chute_bola_1", sg[2][0] + wt(2, "um", 2.3) - 0.25, 0.3), ("torcida_grita_gol", sg[2][0] + wt(2, "um", 2.3), 0.2),
          ("chute_bola_2", sg[2][0] + wt(2, "dois", 3.4) - 0.25, 0.3), ("torcida_comemora", sg[2][0] + wt(2, "dois", 3.4), 0.2),
          ("whoosh_3", sg[3][0] - 0.15, 0.35), ("tique", sg[3][0] + wt(3, "quarenta", 1.6) - 0.2, 0.3), ("tique", sg[3][0] + wt(3, "quarenta", 1.6) + 0.3, 0.3), ("tique", sg[3][0] + wt(3, "quarenta", 1.6) + 0.8, 0.3),
          ("whoosh_boom", sg[3][0] + wt(3, "ricardo", 3.2) - 0.15, 0.35), ("torcida_aww", sg[3][0] + wt(3, "ricardo", 3.2), 0.2), ("apito_juiz", sg[3][0] + wt(3, "penaltis", 4.0) - 0.15, 0.3),
          ("whoosh_1", sg[4][0] - 0.15, 0.35), ("pop_1", sg[4][0] + 0.1, 0.3), ("buzzer", sg[4][0] + wt(4, "perde", 0.8) - 0.15, 0.25), ("swish_1", sg[4][0] + wt(4, "voa", 2.0) - 0.2, 0.35), ("tambor_impacto", sg[4][0] + wt(4, "gustavo", 3.0) - 0.1, 0.35),
          ("coracao_rapido", sg[5][0], 0.35), ("riser", sg[5][0] + wt(5, "goleiro", 3.5) - 1.0, 0.3), ("whoosh_grave", sg[5][0] + wt(5, "goleiro", 3.5) - 0.12, 0.3),
          ("chute_bola_1", sg[6][0] + wt(6, "gol", 1.6) - 0.25, 0.35), ("whoosh_boom", sg[6][0] + wt(6, "gol", 1.6) - 0.6, 0.4), ("torcida_grita_gol", sg[6][0] + wt(6, "gol", 1.6), 0.3),
          ("torcida_comemora", sg[6][0] + wt(6, "campeao", 2.4), 0.25),
          ("whoosh_3", sg[7][0] - 0.15, 0.35), ("pop_1", sg[7][0] + 0.1, 0.3), ("pop_1", sg[7][0] + 0.3, 0.3), ("swish_1", sg[7][0] + wt(7, "carlos", 2.0) - 0.15, 0.35), ("tambor_impacto", sg[7][0] + wt(7, "nunca", 2.6), 0.35),
          ("ding", sg[8][0] + wt(8, "comenta", 2.4), 0.3), ("pop_1", sg[8][0] + wt(8, "comenta", 2.4) + 0.15, 0.3)]
    import sfx_encaixe as SE
    ev = [(n, (t + 0.0) if not n.startswith(("whoosh", "swish")) else t, g) for n, t, g in ev if g > 0]
    for c in (sg[3][0], sg[4][0], sg[7][0], sg[2][0] + wt(2, "volta", 1.6) - 0.15, wt(0, "goleiro", 1.5) - 0.12):
        ev.append(("whoosh_boom", SE.snap(c) - SE.pico("whoosh_boom"), 0.3))
    ev.append(("tambor_impacto", sg[6][0] + wt(6, "gol", 1.6) - 0.1, 0.45)); ev.append(("pop_1", sg[2][0] + 1.0, 0.3))
    for c in (2.13, 2.77, 10.50, 15.20, 26.67): ev.append(("tambor_impacto" if c in (2.13, 10.50) else "pop_1", c - 0.01, 0.3))
    ev.append(("camera_click", 8.2, 0.3))
    main(S, extra=ev)
