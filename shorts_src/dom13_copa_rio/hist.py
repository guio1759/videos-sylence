"""DOM 13/12 12:30 — História que ninguém conta: Copa Rio 1951. O Palmeiras levou 4x0 da Juventus no Pacaembu (08/07) e 14 dias depois
tirou a taça dela no Maracanã (1x0 Rodrigues em 18/07; 2x2 em 22/07, Juventus na frente 2 vezes, Liminha empata aos 32' do 2ºT; 100.093 pessoas).
Fontes: palmeiras.com.br (Mundial Interclubes, súmulas), RSSSF (Copa Rio 1951), Wikipedia (público), Gazeta Esportiva (ata FIFA 2014),
Lance! (decisão FIFA 2017: só Intercontinental 1960–2004 + Mundial FIFA), Placar/Metrópoles (2017).
Gancho atual: Palmeiras na Copa Intercontinental 2026 (semi sáb 12/12 em Doha; final qua 16/12) + a eterna zoeira "Palmeiras não tem Mundial"."""
import sys, os
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/d13")
from extra import *
from PIL import ImageOps
sys.modules.pop("scripts", None)
from scripts import HIST
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji, fotofx
from fonts import F
import json as _json
D = "/home/claude/d13/img/"
TEAM = D + "0.jpg"; LIM = D + "1.jpg"; DOC = D + "2.jpg"
_CR = _json.load(open("/home/claude/d13/creditos.json")) if os.path.exists("/home/claude/d13/creditos.json") else {}
CR_T = _CR.get("0", "Foto: Palmeiras 1951 / Wikimedia Commons, domínio público")
CR_L = _CR.get("1", "Foto: Liminha / Wikimedia Commons, domínio público")
CR_D = _CR.get("2", "Imagem: ata FIFA 2014 / Wikimedia Commons")
ROD = D + "3.jpg"; TACA = D + "4.jpg"; CR_R = _CR["3"]; CR_X = _CR["4"]
YEL = (255, 222, 40); PG = (90, 230, 130); RED2 = (220, 40, 40)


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
def clockbox(sz, m):
    sz = int(sz); im = Image.new("RGBA", (int(sz * 2), sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, sz * 2, sz), 26, fill=(15, 18, 26, 240), outline=WHITE, width=6)
    d.text((sz, sz / 2), f"{int(m)}'", font=F("anton", int(sz * 0.7)), fill=YEL, anchor="mm"); return im
def namecard(name, country, w=440, h=150, col=(18, 20, 28, 235), crest=None):
    p = panel(w, h, col, 26); d = ImageDraw.Draw(p)
    if crest:
        el = logo(crest, 110); p.alpha_composite(el, (22, int(h / 2 - el.height / 2))); x0 = 150
    else: x0 = 30
    d.text((x0, h * 0.38), name, font=F("anton", 46 if len(name) < 13 else 38), fill=WHITE, anchor="lm")
    d.text((x0, h * 0.74), country, font=font("bd", 30), fill=(200, 200, 205), anchor="lm")
    return p
def counter(n, size=200, col=YEL): return big(f"{int(n):,}".replace(",", "."), size, col, 14)
def photo_card(path, w, rot=0):
    return fotofx.polaroid(Image.open(path).convert("RGBA"), w, rot)


# ---------------- cenas ----------------
def s0(img, t, T):  # gancho: 0x4 -> 14 dias depois, campeão
    td = wt(0, "duas", 2.5) - 0.1; tt = wt(0, "tirou", 3.8) - 0.12
    if t < td:
        img.alpha_composite(Image.new("RGBA", (W, H), (110, 0, 0, 110)))
        tq = wt(0, "quatro", 1.0) - 0.08
        paste(img, photo_card(TEAM, 800, 3), cx, 1260, 1, 1.0 + 0.03 * t)
        pop(img, chip("1951", 64, INK, YEL), cx - 330, 1010, t, 0.1, 0.2, -6)
        paste(img, scorebox("PAL", "JUV", 0, 4, 190), cx + shake(t, tq, 26, 0.35), 820, 1, 0.85 + 0.15 * back(min(1, t / 0.22)) + (0.12 if tq <= t < tq + 0.15 else 0))
        pop(img, big("TOMOU DE 4", 170, WHITE, 14), cx, 470, t, 0.0, 0.2, -3)
        flash(img, t, tq, 230)
        pop(img, stamp("HUMILHADO", 130, RED), cx + shake(t, tq + 0.05, 14), 1260, t, tq + 0.05, 0.22, -7)
        sepia(img, 0.35); grain(img, T, 18); fotofx.credit(img, CR_T, y=H - 110)
    else:
        img.alpha_composite(rays(W, H, cx, 900, T, (255, 230, 120), 16, 60))
        pop(img, chip("14 DIAS DEPOIS", 76, INK, YEL), cx, 330, t, td, 0.22, -3)
        if t > tt:
            flash(img, t, tt, 240)
            pop(img, photo_card(TACA, 430, -3), cx, 820, t, tt, 0.28)
            fotofx.credit(img, CR_X, y=H - 110)
            pop(img, logo("PAL", 190), cx - 380, 1000, t, tt + 0.08, 0.25, -8)
            pop(img, big("CAMPEÃO EM CIMA DELA", 104, YEL, 12), cx, 1330, t, tt + 0.12, 0.25, 2)
            pop(img, logo("JUV", 150), cx + 380, 1000, t, tt + 0.12, 0.25, 8)
            if t - tt < 2.0: img.alpha_composite(confetti(W, H, t - tt, seed=3))
def s1(img, t, T):  # 1951, Maracanazo
    pop(img, big("1951", 300, WHITE, 16), cx, 560, t, 0.0, 0.25, -3)
    tm = wt(1, "maracanazo", 1.6) - 0.15
    pop(img, chip("1 ANO DEPOIS DO MARACANAZO", 54, INK, (235, 225, 200)), cx, 790, t, tm, 0.25, 2)
    tb = wt(1, "brasil", 2.6) - 0.15
    if t > tb:
        pop(img, big("BRASIL 1x2 URUGUAI", 110, WHITE, 12), cx, 1010, t, tb, 0.25)
        emo(img, "chorando", cx, 1240, t, wt(1, "chorava", 3.2) - 0.1, 210)
    sepia(img); grain(img, T)
def s2(img, t, T):  # Copa Rio, 8 campeões
    pop(img, big("COPA RIO", 170, YEL, 14), cx, 380, t, 0.0, 0.22, -2)
    to = wt(2, "oito", 1.2) - 0.15
    pop(img, chip("8 CAMPEÕES • 2 CONTINENTES", 50, INK, WHITE), cx, 540, t, to, 0.22, 2)
    cards = [("PALMEIRAS", "BRASIL", "PAL"), ("JUVENTUS", "ITÁLIA", "JUV"), ("VASCO", "BRASIL", "VAS"), ("SPORTING", "PORTUGAL", None),
             ("ÁUSTRIA VIENA", "ÁUSTRIA", None), ("NACIONAL", "URUGUAI", None), ("ESTRELA VERM.", "IUGOSLÁVIA", None), ("NICE", "FRANÇA", None)]
    for k, (n, c, cr) in enumerate(cards):
        x = cx - 240 + (k % 2) * 480; y = 720 + (k // 2) * 175
        pop(img, namecard(n, c, crest=cr), x, y, t, to + 0.08 * k, 0.2, -2 if k % 2 else 2)
    sepia(img, 0.85); grain(img, T, 18)
def s3(img, t, T):  # 4x0 Pacaembu
    pop(img, chip("8 DE JULHO • PACAEMBU", 54, INK, (235, 225, 200)), cx, 400, t, 0.0, 0.22, -2)
    tb = wt(3, "boniperti", 1.6) - 0.15; tq = wt(3, "quatro", 2.4) - 0.12
    g = 0 if t < tq else min(4, 1 + int((t - tq) / 0.18))
    paste(img, scorebox("PAL", "JUV", 0, g, 170), cx + shake(t, tq, 22, 0.6), 700, 1, 1.0 + (0.08 if tq <= t < tq + 0.7 and int((t - tq) / 0.18) != int((t - tq - 0.05) / 0.18) else 0))
    pop(img, big("BONIPERTI", 140, WHITE, 12), cx, 960, t, tb, 0.25, -2)
    pop(img, chip("2 GOLS", 60, WHITE, RED), cx + 330, 1060, t, tb + 0.2, 0.22, 6)
    pop(img, stamp("0 x 4", 150, RED), cx + shake(t, tq + 0.7, 18), 1250, t, tq + 0.7, 0.22, -6)
    emo(img, "caveira", 200, 1250, t, tq + 0.8, 150)
    sepia(img, 0.8); grain(img, T)
def s4(img, t, T):  # parecia o fim -> elimina Vasco -> final contra Juventus
    tv = wt(4, "vasco", 2.2) - 0.15; tj = wt(4, "juventus", 3.4) - 0.15
    if t < tv:
        pop(img, big("PARECIA O FIM", 140, WHITE, 12), cx, 760, t, 0.0, 0.22, -2)
        emo(img, "congelado", cx, 1050, t, 0.15, 220)
    elif t < tj:
        pop(img, chip("SEMIFINAL", 60, INK, YEL), cx, 520, t, tv)
        pop(img, logo("PAL", 260), cx - 220, 800, t, tv + 0.05); pop(img, big(">", 160, YEL), cx, 800, t, tv + 0.1); pop(img, logo("VAS", 220), cx + 220, 800, t, tv + 0.12)
        pop(img, check(110, True), cx - 120, 650, t, tv + 0.3, 0.2)
    else:
        img.alpha_composite(rays(W, H, cx, 850, T, (255, 120, 120), 14, 45))
        pop(img, chip("A FINAL", 70, WHITE, RED), cx, 480, t, tj, 0.22, -3)
        pop(img, logo("PAL", 250), cx - 230, 820, t, tj + 0.05); pop(img, big("x", 130), cx, 820, t, tj + 0.08); pop(img, logo("JUV", 230), cx + 230, 820, t, tj + 0.1)
        pop(img, stamp("REVANCHE", 130, RED), cx + shake(t, tj + 0.25, 14), 1120, t, tj + 0.25, 0.22, -6)
    sepia(img, 0.75); grain(img, T, 18)
def s5(img, t, T):  # 1º jogo, Rodrigues 1x0
    pop(img, chip("FINAL • JOGO 1 • MARACANÃ", 50, INK, (235, 225, 200)), cx, 400, t, 0.0, 0.22, -2)
    tr = wt(5, "rodrigues", 1.6) - 0.12
    paste(img, scorebox("PAL", "JUV", 1 if t >= tr else 0, 0, 170), cx + shake(t, tr, 22), 700, 1, 1.0 + (0.12 if tr <= t < tr + 0.15 else 0))
    flash(img, t, tr, 200)
    pop(img, big("RODRIGUES", 150, PG, 12), cx, 960, t, tr, 0.22, -2)
    pop(img, chip("20'  1º TEMPO", 56, WHITE, (20, 120, 60)), cx, 1110, t, tr + 0.15, 0.22, 3)
    if t > tr: pop(img, photo_card(ROD, 300, 5), cx - 300, 1300, t, tr + 0.1, 0.25, 0); fotofx.credit(img, CR_R, y=H - 110)
    emo(img, "fogo", 860, 1290, t, tr + 0.25, 150)
    sepia(img, 0.65); grain(img, T, 16)
def s6(img, t, T):  # 100 mil; Juventus na frente 2x
    tm = wt(6, "cem", 0.8) - 0.1; tj = wt(6, "juventus", 2.6) - 0.15; td = wt(6, "duas", 3.6) - 0.12
    if t < tj:
        u = ease(min(1, max(0, (t - tm) / 1.0)))
        pop(img, chip("JOGO 2 • 22 DE JULHO", 54, INK, (235, 225, 200)), cx, 420, t, 0.0, 0.22, -2)
        paste(img, counter(100093 * u, 230), cx, 760, 1, 1.0)
        pop(img, big("PESSOAS NO MARACANÃ", 90, WHITE, 10), cx, 960, t, tm, 0.22, 2)
        emo(img, "olhos", cx, 1180, t, tm + 0.6, 170)
    else:
        g = (0, 1) if t < td else (1, 2)
        img.alpha_composite(Image.new("RGBA", (W, H), (120, 0, 0, 80)))
        paste(img, scorebox("PAL", "JUV", g[0], g[1], 170), cx + shake(t, tj, 22) + shake(t, td, 22), 720, 1)
        pop(img, chip("18' PRAEST", 56, WHITE, RED), cx - 210, 980, t, tj, 0.22, -3)
        pop(img, chip("2ºT 18' HANSEN", 56, WHITE, RED), cx + 200, 1080, t, td, 0.22, 3)
        pop(img, stamp("DUAS VEZES!", 120, RED), cx + shake(t, td + 0.2, 14), 1300, t, td + 0.2, 0.22, -6)
    sepia(img, 0.55); grain(img, T, 14)
def s7(img, t, T):  # 32' Liminha empata, campeão (a cor volta)
    tl = wt(7, "liminha", 2.0) - 0.12; tc = wt(7, "campeao", 3.4) - 0.15
    if t < tl:
        m = 25 + (32 - 25) * ease(t / max(0.4, tl - 0.1))
        paste(img, clockbox(240, m), cx, 760, 1, 1.0 + 0.03 * math.sin(t * 20))
        pop(img, chip("2º TEMPO", 60, INK, YEL), cx, 990, t, 0.0)
        paste(img, scorebox("PAL", "JUV", 1, 2, 120), cx, 1200, 1)
        sepia(img, 0.5); grain(img, T, 12)
    elif t < tc:
        img.alpha_composite(rays(W, H, cx, 900, T, (150, 255, 170), 14, 50))
        if os.path.exists(LIM): pop(img, photo_card(LIM, 470, -4), cx, 930, t, tl, 0.25, 0)
        flash(img, t, tl, 240)
        pop(img, big("LIMINHA", 200, PG, 14), cx + shake(t, tl, 18), 430, t, tl, 0.22, -3)
        pop(img, scorebox("PAL", "JUV", 2, 2, 120), cx, 1430, t, tl + 0.15, 0.22)
        sepia(img, max(0, 0.5 - (t - tl))); fotofx.credit(img, CR_L, y=H - 110)
    else:
        img.alpha_composite(rays(W, H, cx, 820, T, (150, 255, 170), 16, 70))
        flash(img, t, tc, 255, 0.22)
        pop(img, photo_card(TACA, 480, 3), cx, 800, t, tc, 0.28); fotofx.credit(img, CR_X, y=H - 110)
        pop(img, big("PALMEIRAS CAMPEÃO", 120, YEL, 12), cx + shake(t, tc, 16), 1330, t, tc + 0.05, 0.25, 2)
        pop(img, logo("PAL", 170), 170, 1080, t, tc + 0.1, 0.25, -8)
        img.alpha_composite(confetti(W, H, t - tc, seed=7))
def s8(img, t, T):  # Maracanã que chorou o Uruguai, gritava Palmeiras (foto do time)
    tg = wt(8, "gritava", 1.8) - 0.15
    paste(img, photo_card(TEAM, 960, -2), cx, 860, 1, 0.96 + 0.03 * t)
    if t < tg:
        pop(img, chip("CHOROU O URUGUAI", 60, WHITE, (60, 60, 70)), cx, 420, t, 0.0, 0.22, -3)
        sepia(img, 1.0)
    else:
        sepia(img, max(0, 0.9 - 1.8 * (t - tg)))
        img.alpha_composite(rays(W, H, cx, 860, T, (150, 255, 170), 14, int(40 * min(1, (t - tg) / 0.4))))
        paste(img, photo_card(TEAM, 960, -2), cx, 860, 1, 0.96 + 0.03 * t)
        pop(img, chip("GRITAVA PALMEIRAS", 70, INK, YEL), cx, 420, t, tg, 0.22, 3)
        emo(img, "coracao_verde", 880, 1320, t, tg + 0.2, 170)
    fotofx.credit(img, CR_T, y=H - 110)
def s9(img, t, T):  # FIFA 2014 / 2017
    t17 = wt(9, "dezessete", 3.6, 0) - 0.6
    if os.path.exists(DOC): paste(img, photo_card(DOC, 640, 3), cx + 120, 900, 1, 0.95 + 0.03 * t)
    pop(img, chip("FIFA", 90, WHITE, (20, 60, 160)), cx - 300, 420, t, 0.0, 0.22, -4)
    pop(img, stamp("2014: 1º MUNDIAL DE CLUBES", 70, (40, 170, 80)), cx, 600, t, 0.25, 0.22, -4)
    if t > t17:
        img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(120 * min(1, (t - t17) / 0.2)))))
        pop(img, stamp("2017: MUDOU DE IDEIA", 96, RED), cx + shake(t, t17, 16), 1240, t, t17, 0.22, 5)
        emo(img, "pensando", 180, 1420, t, t17 + 0.2, 150)
    if os.path.exists(DOC): fotofx.credit(img, CR_D, y=H - 110)
def s10(img, t, T):  # CTA
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 40))
    paste(img, photo_card(TEAM, 820, -3), cx, 760, 1, 1.0 + 0.02 * math.sin(t * 3))
    pop(img, big("1951 É MUNDIAL?", 140, YEL, 14), cx, 360, t, 0.0, 0.22, -2)
    tc = wt(10, "comenta", 1.6) - 0.1
    pop(img, chip("SIM", 120, WHITE, (40, 170, 80)), cx - 220, 1270, t, tc, 0.25, -4)
    pop(img, chip("NÃO", 120, WHITE, RED), cx + 220, 1270, t, tc + 0.15, 0.25, 4)
    fotofx.credit(img, CR_T, y=H - 205, size=20); fotofx.credit(img, (CR_D + " • Taça: " + CR_X.replace("Foto: ", "")), y=H - 172, size=18)
    paste(img, text_el(emoji.CREDIT, font("sb", 20), (235, 235, 235), 3), W / 2, H - 125, 0.85)


S = Short("/home/claude/d13/hist", HIST, [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10], "HISTÓRIA QUE NINGUÉM CONTA",
          ["dark", "dark", "night", "dark", "night", "dark", "dark", "green", "night", "dark", "green"], "Heroic_Age", 0)
S.CAPY = 0.86
if __name__ == "__main__":
    import sfx_encaixe as SE
    sg = S.segs; o = lambda i, w, d: sg[i][0] + wt(i, w, d)
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", o(0, "quatro", 1.0) - 0.08, 0.45), ("buzzer", o(0, "quatro", 1.0), 0.18), ("torcida_aww", o(0, "quatro", 1.0) + 0.1, 0.2),
          ("riser", o(0, "tirou", 3.8) - 0.12 - SE.pico("riser"), 0.2), ("pop_1", o(0, "duas", 2.5) - 0.1, 0.3), ("tambor_impacto", o(0, "tirou", 3.8) - 0.12, 0.4), ("torcida_comemora", o(0, "tirou", 3.8), 0.18),
          ("tambor_impacto", sg[1][0] + 0.02, 0.3), ("pop_1", o(1, "maracanazo", 1.6) - 0.15, 0.3), ("torcida_aww", o(1, "brasil", 2.6) - 0.15, 0.2),
          ("whoosh_2", sg[2][0] - 0.1, 0.3)] + [("pop_1", o(2, "oito", 1.2) - 0.15 + 0.08 * k, 0.22) for k in range(8)] + [
          ("apito_curto", sg[3][0] + 0.05, 0.25), ("swish_1", o(3, "boniperti", 1.6) - 0.15, 0.3)] + [("tambor_impacto", o(3, "quatro", 2.4) - 0.12 + 0.18 * k, 0.28) for k in range(4)] + [
          ("buzzer", o(3, "quatro", 2.4) + 0.58, 0.2), ("coracao_rapido", sg[4][0], 0.3), ("ding", o(4, "vasco", 2.2) - 0.1, 0.25), ("whoosh_boom", o(4, "juventus", 3.4) - 0.15 - SE.pico("whoosh_boom"), 0.3),
          ("tambor_impacto", o(4, "juventus", 3.4) + 0.1, 0.32),
          ("apito_juiz", sg[5][0] + 0.05, 0.25), ("chute_bola_1", o(5, "rodrigues", 1.6) - 0.3, 0.3), ("torcida_grita_gol", o(5, "rodrigues", 1.6), 0.22),
          ("torcida_comemora", sg[6][0] + 0.2, 0.15), ("digitando", o(6, "cem", 0.8) - 0.1, 0.2), ("whoosh_grave", o(6, "juventus", 2.6) - 0.15, 0.3), ("buzzer", o(6, "juventus", 2.6) - 0.1, 0.16),
          ("buzzer", o(6, "duas", 3.6) - 0.1, 0.18), ("tambor_impacto", o(6, "duas", 3.6) + 0.1, 0.3),
          ("tique", sg[7][0] + 0.1, 0.3), ("tique", sg[7][0] + 0.6, 0.3), ("tique", sg[7][0] + 1.1, 0.3), ("riser", o(7, "liminha", 2.0) - 0.12 - SE.pico("riser"), 0.25),
          ("chute_bola_2", o(7, "liminha", 2.0) - 0.25, 0.35), ("torcida_grita_gol", o(7, "liminha", 2.0), 0.3), ("tambor_impacto", o(7, "campeao", 3.4) - 0.15, 0.45), ("torcida_comemora", o(7, "campeao", 3.4), 0.28),
          ("camera_click", sg[8][0] + 0.05, 0.3), ("torcida_grito_homens", o(8, "gritava", 1.8) - 0.1, 0.25),
          ("pop_1", sg[9][0] + 0.05, 0.3), ("tambor_impacto", sg[9][0] + 0.25, 0.3), ("buzzer", o(9, "dezessete", 3.6) - 0.6, 0.2), ("glitch_1", o(9, "dezessete", 3.6) - 0.6, 0.25),
          ("whoosh_boom", sg[10][0] - SE.pico("whoosh_boom"), 0.3), ("ding", o(10, "comenta", 1.6) - 0.1, 0.3), ("pop_1", o(10, "comenta", 1.6) + 0.05, 0.3)]
    for c in (3.70, 9.47, 13.13, 16.93, 20.77, 22.07, 23.30, 29.30, 34.97, 40.60):
        ev.append((("whoosh_1", "whoosh_2", "whoosh_3")[int(c * 10) % 3], c - SE.pico("whoosh_1"), 0.32))
    ev += [("pop_1", c - SE.pico("pop_1"), 0.45) for c in (3.70, 9.47, 13.13, 16.93, 20.77, 29.30, 34.97, 40.60)]
    ev += [("tambor_impacto", 30.73, 0.4), ("pop_1", 33.2, 0.3), ("camera_click", 34.3, 0.25)]
    main(S, extra=ev)
