"""SEX 18/12 12:30 — ICEBERG #3 "Joaquín Papa", o novo técnico do Flamengo (anunciado 11/12/2026, no lugar de Leonardo Jardim).
Fontes (cada fato em 2): Exame 11/12 + O Tempo 11/12 + Folha PE 11/12 + Mais Futebol 11/12 (uruguaio, 40 anos, Montevidéu; La Luz na 2ª divisão
e Educação Física; analista de vídeo/desempenho na base do Nacional; auxiliar de Pezzolano no Valladolid; Supercopa + Liga + Copa do Equador com
o Independiente del Valle em 2026, 1ª vez do clube; quartas da Libertadores: FLA 2x0 em Quito e 1x1 no Maracanã, IDV abriu o placar e Arrascaeta
empatou no fim); Alô Alô Bahia/Record 16/12 (Jardim saiu após Carioca + Brasileiro 2026).
Iceberg 2D com câmera descendo, 1 fato real por nível, contador de nível no topo (seção 17: "03 / 05 · NÍVEL 3")."""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/p18")
from extra import *
import os
sys.modules.pop("scripts", None); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scripts import ICE
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
YEL = (255, 222, 40); GBLUE = (20, 140, 230); PGREEN = (20, 130, 60)
BAND = 1000


def emo(img, name, x, y, t, t0, sz=170):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


# ---------- iceberg ----------
rng = np.random.default_rng(7)
YS = np.arange(-0.45, 6.01, 0.18)
WL = np.array([max(60, 120 + 190 * (y + 0.45) ** 0.85) for y in YS]) * (1 + 0.12 * rng.standard_normal(len(YS)))
WR = np.array([max(60, 120 + 200 * (y + 0.45) ** 0.85) for y in YS]) * (1 + 0.12 * rng.standard_normal(len(YS)))
WL[0] = WR[0] = 30


def depth(T):
    """profundidade da câmera em 'níveis' (0 = linha d'água)."""
    i, t = S.seg_at(T)
    tgt = {0: 4.0, 1: 0.0, 2: 1.0, 3: 2.0, 4: 3.0, 5: 4.0, 6: 5.0, 7: 5.0, 8: 5.0}
    prev = {0: 4.0, 1: -0.9, 2: 0.0, 3: 1.0, 4: 2.0, 5: 3.0, 6: 4.0, 7: 5.0, 8: 5.0}
    dur = 1.6 if i == 1 else 0.6
    return prev[i] + (tgt[i] - prev[i]) * ease(t / dur)


def sy(y, D): return 960 + (y - D) * BAND


def ocean(T, tags=True):
    D = depth(T)
    ys = (np.arange(H) - 960) / BAND + D
    sky = np.stack([np.interp(ys, [-2, 0], [90, 170]), np.interp(ys, [-2, 0], [160, 215]), np.interp(ys, [-2, 0], [230, 245])], 1)
    sea = np.stack([np.interp(ys, [0, 1.5, 5.5], [20, 8, 2]), np.interp(ys, [0, 1.5, 5.5], [110, 45, 6]), np.interp(ys, [0, 1.5, 5.5], [170, 95, 22])], 1)
    col = np.where((ys < 0)[:, None], sky, sea).astype(np.uint8)
    im = Image.fromarray(np.repeat(col[:, None, :], W, 1), "RGB").convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    for k in range(len(YS) - 1):
        y0, y1 = YS[k], YS[k + 1]; a, b = sy(y0, D), sy(y1, D)
        if b < -50 or a > H + 50: continue
        m = (y0 + y1) / 2
        if m < 0: c = (235, 246, 252, 255)
        else:
            u = min(1, m / 5.5); c = (int(150 - 120 * u), int(200 - 150 * u), int(230 - 160 * u), 235)
        d.polygon([(cx - WL[k], a), (cx + WR[k], a), (cx + WR[k + 1], b), (cx - WL[k + 1], b)], fill=c)
    # linha d'água com ondinha
    wy = sy(0, D)
    if -20 < wy < H + 20:
        pts = [(x, wy + 8 * math.sin(x / 60 + T * 3)) for x in range(0, W + 20, 20)]
        d.line(pts, fill=(255, 255, 255, 200), width=6)
    # bolhas
    for k in range(18):
        bx = (k * 137) % W; by = (H - ((T * 120 + k * 211) % (H + 200)))
        if D > 0.3: d.ellipse((bx - 6, by - 6, bx + 6, by + 6), outline=(255, 255, 255, 70), width=2)
    # divisórias de nível
    for n in range(1, 6):
        yb = sy(n - 0.5, D)
        if -60 < yb < H + 60:
            for x in range(40, W - 40, 50): d.line((x, yb, x + 26, yb), fill=(255, 255, 255, 90), width=4)
            if not tags or 1380 < yb < 1700 or yb < 360: continue
            tag = chip(f"NÍVEL {n}", 40, INK if n < 5 else WHITE, (210, 235, 250) if n < 5 else RED)
            im.alpha_composite(tag, (60, int(yb + 20)))
    return im


def hud(img, n, t):
    if n < 1: return
    s = f"0{n} / 05 · NÍVEL {n}"
    paste(img, chip(s, 50, INK if n < 5 else WHITE, YEL if n < 5 else RED), cx, 290, 1, 1.0 + 0.12 * max(0, 1 - t * 4))
    # profundímetro na direita
    x = W - 60; y0, y1 = 400, 1400
    d = ImageDraw.Draw(img, "RGBA"); d.rounded_rectangle((x - 10, y0, x + 10, y1), 10, fill=(255, 255, 255, 60))
    D = clamp(depth(S.segs[S.seg_at(t)[0]][0] + t) / 5)
    yy = y0 + (y1 - y0) * (n / 5) * min(1, t / 0.6) if False else y0 + (y1 - y0) * n / 5
    d.rounded_rectangle((x - 10, y0, x + 10, yy), 10, fill=YEL + (230,))
    d.ellipse((x - 22, yy - 22, x + 22, yy + 22), fill=WHITE, outline=INK, width=4)


def card(w, h): return panel(w, h, (8, 14, 28, 225), 34, (255, 255, 255, 70))


def trophies(n, lit, sz=110, extra_q=False):
    w = n * (sz * 0.85) + (sz if extra_q else 0); im = Image.new("RGBA", (int(w) + 20, int(sz * 1.3)), (0, 0, 0, 0))
    for k in range(n):
        tr = trophy(sz) if k < lit else trophy(sz).convert("LA").convert("RGBA")
        im.alpha_composite(tr, (int(k * sz * 0.85), 0))
    if extra_q:
        d = ImageDraw.Draw(im); d.text((n * sz * 0.85 + sz * 0.4, sz * 0.55), "?", font=F("anton", int(sz * 0.9)), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=INK)
    return im


# ---------- cenas ----------

SUNY = (255, 205, 0); SUNB = (20, 60, 160); SUNG = (0, 120, 70)


def jersey2(name, w=380, body=SUNY, trim=SUNB, fg=SUNB, num=None):
    w = int(w); h = int(w * 1.05); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    poly = [(w * .3, 0), (w * .7, 0), (w, h * .18), (w * .88, h * .38), (w * .78, h * .3), (w * .78, h), (w * .22, h), (w * .22, h * .3), (w * .12, h * .38), (0, h * .18)]
    d.polygon(poly, fill=body, outline=trim, width=10); d.arc((w * .38, -h * .08, w * .62, h * .1), 0, 180, fill=trim, width=14)
    d.line((w * .12, h * .38, 0, h * .18), fill=trim, width=18); d.line((w * .88, h * .38, w, h * .18), fill=trim, width=18)
    if name:
        f = F("anton", int(w * 0.13))
        while f.getlength(name) > w * 0.52: f = F("anton", f.size - 2)
        d.text((w / 2, h * .32), name, font=f, fill=fg, anchor="mm")
    if num: d.text((w / 2, h * .64), str(num), font=F("anton", int(w * .36)), fill=fg, anchor="mm")
    return im


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def lg(k, h):
    try: return logo(k, h)
    except Exception:
        f = F("anton", int(h * 0.42)); w = int(f.getlength(k) + h * 0.4)
        im = Image.new("RGBA", (w, int(h * 0.62)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, im.height - 1), int(h * 0.12), fill=(10, 70, 40, 255), outline=WHITE, width=5)
        d.text((w / 2, im.height / 2), k, font=f, fill=WHITE, anchor="mm"); return im


def sbox(a, b, ga, gb, sz=110):
    w = int(sz * 5.6); h = int(sz * 1.6); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 30, fill=(15, 18, 26, 240), outline=WHITE, width=5)
    la, lb = lg(a, sz), lg(b, sz)
    im.alpha_composite(la, (int(sz * 0.9 - la.width / 2), int(h / 2 - la.height / 2))); im.alpha_composite(lb, (int(w - sz * 0.9 - lb.width / 2), int(h / 2 - lb.height / 2)))
    d.text((w / 2, h / 2), f"{ga} x {gb}", font=font("blk", sz * 0.85), fill=WHITE, anchor="mm"); return im



FLR = (200, 20, 30); IDVB = (20, 40, 110); URU = (90, 160, 230)


def flag_uru(w=220):
    h = int(w * 0.66); im = Image.new("RGBA", (w, h), WHITE + (255,)); d = ImageDraw.Draw(im)
    for k in range(9):
        if k % 2: d.rectangle((0, k * h / 9, w, (k + 1) * h / 9), fill=(0, 56, 168))
    d.rectangle((0, 0, w * 0.42, h * 5 / 9), fill=WHITE)
    r = h * 0.17; x, y = w * 0.21, h * 5 / 18
    for a in range(0, 360, 22): d.line((x, y, x + 1.9 * r * math.cos(math.radians(a)), y + 1.9 * r * math.sin(math.radians(a))), fill=(252, 209, 22), width=4)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(252, 209, 22))
    d.rectangle((0, 0, w - 1, h - 1), outline=INK, width=4); return im


def mystery(sz):  # silhueta com "?" (sem foto livre do Papa no Commons)
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, sz - 1, sz - 1), fill=(20, 24, 34), outline=WHITE, width=10)
    d.ellipse((sz * .33, sz * .16, sz * .67, sz * .52), fill=(60, 64, 76)); d.pieslice((sz * .16, sz * .5, sz * .84, sz * 1.15), 180, 360, fill=(60, 64, 76))
    d.text((sz / 2, sz * .38), "?", font=F("anton", int(sz * .36)), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=INK); return im


def monitor(w, t):
    h = int(w * 0.68); im = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 24, fill=(20, 22, 28), outline=(200, 200, 210), width=8)
    d.rectangle((24, 24, w - 24, h - 70), fill=(30, 110, 60))
    for k in range(5): d.line((24 + (w - 48) * k / 4, 24, 24 + (w - 48) * k / 4, h - 70), fill=(40, 130, 72), width=3)
    d.ellipse((w / 2 - 50, (h - 46) / 2 - 50, w / 2 + 50, (h - 46) / 2 + 50), outline=WHITE, width=4)
    for k in range(6):
        x = 60 + (k * 97 + t * 80 * (1 + k % 3)) % (w - 120); y = 60 + (k * 61) % (h - 160)
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=(255, 255, 255) if k % 2 else (255, 80, 80))
    d.line((40, h - 40, w - 40, h - 40), fill=(90, 90, 100), width=8)
    d.line((40, h - 40, 40 + (w - 80) * ((t * 0.25) % 1), h - 40), fill=RED, width=8)
    d.polygon([(w / 2 - 30, h), (w / 2 + 30, h), (w / 2 + 70, h + 55), (w / 2 - 70, h + 55)], fill=(150, 150, 160)); return im


def book(w):
    h = int(w * 0.72); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 18, fill=(40, 90, 200), outline=INK, width=6)
    d.rectangle((w * 0.08, 0, w * 0.13, h), fill=(25, 60, 150))
    d.text((w * 0.56, h * 0.36), "EDUCAÇÃO", font=F("anton", int(w * 0.13)), fill=WHITE, anchor="mm")
    d.text((w * 0.56, h * 0.6), "FÍSICA", font=F("anton", int(w * 0.13)), fill=YEL, anchor="mm"); return im


def s0(img, t, T):  # gancho
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 70)))
    sc = 1.0 + 0.25 * max(0, 1 - t * 5)
    paste(img, mystery(380), cx - 210, 640, 1, sc, -3)
    tf0 = wt(0, "flamengo", 0.7) - 0.08
    sf = 1.0 + (0.3 * max(0, 1 - (t - tf0) / 0.2) if t > tf0 else 0)
    paste(img, lg("FLA", 300), cx + 230 + shake(t, tf0, 22, 0.3), 640, 1, sc * sf, 4)
    flash(img, t, tf0, (255, 40, 40), 120)
    paste(img, chip("NOVO TÉCNICO", 54, WHITE, FLR), cx - 210, 880, 1, sc, -3)
    paste(img, text_el("QUASE ELIMINOU", F("anton", 140), WHITE, 14), cx, 1080, 1, min(sc, 1.08))
    paste(img, text_el("O FLAMENGO", F("anton", 140), (255, 70, 70), 14), cx, 1240, 1, min(sc, 1.08))
    te = wt(0, "quase", 1.1) - 0.08
    if t > te:
        flash(img, t, te, (255, 40, 40), 170)
        d = ImageDraw.Draw(img); u = min(1, (t - te) / 0.2)
        d.line((cx + 80, 510, cx + 80 + 300 * u, 510 + 260 * u), fill=RED, width=34)
        pop(img, stamp("QUASE", 90, YEL), cx + 230 + shake(t, te, 18), 820, t, te + 0.05, 0.2, -10)


def s1(img, t, T):  # título
    pop(img, text_el("ICEBERG", F("anton", 220), WHITE, 14), cx, 330, t, 0.0, 0.25, -2)
    pop(img, chip("#3", 70, INK, YEL), cx + 330, 330, t, 0.1, 0.2, 8)
    pop(img, mystery(300), cx, 620, t, 0.15, 0.3, -3)
    pop(img, chip("JOAQUÍN PAPA", 70, WHITE, FLR), cx, 830, t, wt(1, "joaquin", 0.9) - 0.1, 0.22, 2)
    tu = wt(1, "uruguaio", 1.8) - 0.1
    pop(img, flag_uru(200), cx - 200, 990, t, tu, 0.22, -6)
    pop(img, chip("40 ANOS", 56, INK, WHITE), cx + 160, 990, t, wt(1, "quarenta", 2.4) - 0.1, 0.22, 4)
    pop(img, chip("DESCE COMIGO", 60, WHITE, INK), cx, 1340, t, wt(1, "desce", 3.0) - 0.1, 0.22, -2)


def s2(img, t, T):  # N1 La Luz + Educação Física
    pop(img, card(900, 680), cx, 880, t, 0.4, 0.25)
    pop(img, chip("COMO JOGADOR", 50, INK, YEL), cx, 620, t, wt(2, "jogador", 0.9) - 0.1, 0.22, -2)
    tl = wt(2, "luz", 2.0) - 0.15
    pop(img, jersey2("LA LUZ", 260, WHITE, (20, 60, 160), (20, 60, 160)), cx - 220, 850, t, tl, 0.25, -5)
    pop(img, chip("2ª DIVISÃO URUGUAIA", 40, WHITE, INK), cx - 220, 1050, t, wt(2, "segunda", 2.8) - 0.1, 0.2, 3)
    te = wt(2, "estudava", 4.0) - 0.15
    pop(img, book(300), cx + 220, 860, t, te, 0.25, 5)
    pop(img, chip("ESTUDANDO", 40, INK, WHITE), cx + 220, 1050, t, te + 0.2, 0.2, -3)


def s3(img, t, T):  # N2 analista de vídeo
    pop(img, card(900, 680), cx, 880, t, 0.4, 0.25)
    pop(img, chip("COMO TÉCNICO, COMEÇOU…", 46, INK, YEL), cx, 620, t, wt(3, "tecnico", 0.9) - 0.1, 0.22, -2)
    tv = wt(3, "video", 1.9) - 0.15
    if t > tv:
        u = back(min(1, (t - tv) / 0.3)); paste(img, monitor(560, t), cx, 880, 1, 0.3 + 0.7 * u, -2)
        pop(img, chip("ANALISTA DE VÍDEO", 50, WHITE, RED), cx, 1090, t, tv + 0.15, 0.2, 3)
    tn = wt(3, "nacional", 3.0) - 0.15
    pop(img, lg("NAC", 150), cx + 340, 700, t, tn, 0.22, 8)
    pop(img, chip("BASE", 40, INK, WHITE), cx + 340, 800, t, tn + 0.1, 0.2, -4)


def s4(img, t, T):  # N3 auxiliar do Pezzolano
    pop(img, card(900, 680), cx, 880, t, 0.4, 0.25)
    pop(img, chip("AUXILIAR DE", 50, INK, YEL), cx, 620, t, wt(4, "auxiliar", 0.9) - 0.1, 0.22, -2)
    tp = wt(4, "pezzolano", 1.6) - 0.15
    pop(img, text_el("PEZZOLANO", F("anton", 150), WHITE, 10), cx, 760, t, tp, 0.25, -2)
    tc = wt(4, "cruzeiro", 2.6) - 0.15
    pop(img, lg("CRU", 170), cx - 230, 960, t, tc, 0.22, -6)
    pop(img, chip("EX-CRUZEIRO", 40, WHITE, (20, 60, 160)), cx - 230, 1080, t, tc + 0.1, 0.2, 3)
    tv = wt(4, "valladolid", 3.4) - 0.15
    pop(img, lg("VLL", 170), cx + 230, 960, t, tv, 0.22, 6)
    pop(img, chip("VALLADOLID • ESPANHA", 36, WHITE, (110, 30, 130)), cx + 230, 1080, t, tv + 0.1, 0.2, -3)


def s5(img, t, T):  # N4 tríplice no Equador
    pop(img, card(920, 700), cx, 890, t, 0.4, 0.25)
    pop(img, lg("IDV", 150), cx - 330, 640, t, 0.45, 0.22, -6)
    tt = wt(5, "tudo", 1.8) - 0.12
    pop(img, text_el("GANHOU TUDO", F("anton", 120), YEL, 10), cx + 90, 640, t, tt, 0.22, 2)
    for k, (kw, lab) in enumerate([("supercopa", "SUPERCOPA"), ("campeonato", "CAMPEONATO"), ("copa", "COPA")]):
        tk = wt(5, kw, 3.0 + 0.7 * k) - 0.12
        if kw == "copa":
            tk = max(tk, wt(5, "campeonato", 3.7) + 0.4)
        x = cx - 290 + 290 * k
        pop(img, trophy(230, (255, 205, 60)), x, 850, t, tk, 0.25, (-6, 0, 6)[k])
        pop(img, chip(lab, 34, INK, WHITE), x, 1010, t, tk + 0.05, 0.2)
    tf = wt(5, "primeira", 5.2) - 0.12
    if t > tf:
        pop(img, sticker("1ª VEZ NA HISTÓRIA DO CLUBE", 46), cx + shake(t, tf, 12, 0.25), 1120, t, tf, 0.22, -3)
        img.alpha_composite(confetti(W, H, t - tf))


def s6(img, t, T):  # N5 o mais sombrio: quase eliminou o Flamengo no Maracanã
    pop(img, card(920, 780), cx, 900, t, 0.4, 0.25)
    pop(img, text_el("O MAIS SOMBRIO", F("anton", 110), (255, 120, 120), 10), cx, 610, t, 0.4, 0.25, -2)
    pop(img, chip("QUARTAS • LIBERTADORES 2026", 40, INK, YEL), cx, 710, t, wt(6, "quartas", 1.9) - 0.1, 0.22, -2)
    tm = wt(6, "maracana", 3.8) - 0.15; ta = wt(6, "arrascaeta", 5.0) - 0.12; tfim = wt(6, "fim", 5.9) - 0.1
    tab = wt(6, "abriu", 3.0) - 0.15; tq = wt(6, "libertadores", 2.4) - 0.1
    if t > tq:
        g_f = 1 if t > tfim else 0; g_i = 1 if t > tab else 0
        el = sbox("FLA", "IDV", g_f, g_i, 110)
        paste(img, el, cx + shake(t, tab, 16, 0.3) + shake(t, tfim, 22, 0.3), 880, 1, 1.0 + 0.15 * max(0, 1 - (t - tab) / 0.2))
        pop(img, chip("MARACANÃ", 44, WHITE, INK), cx, 1010, t, tm, 0.2, 2)
    if tab < t < min(tfim, ta):
        pop(img, chip("O TIME DELE NA FRENTE!", 46, INK, (120, 230, 140)), cx, 1130, t, tab + 0.2, 0.2, -3)
    if t > ta:
        pop(img, chip("ARRASCAETA", 54, WHITE, FLR), cx, 1130, t, ta, 0.22, -4)
    if t > tfim:
        img.alpha_composite(Image.new("RGBA", (W, H), (255, 30, 30, int(150 * max(0, 1 - (t - tfim) / 0.12)))))
        pop(img, stamp("NO FIM", 90, RED), cx + 290, 1010, t, tfim, 0.2, -8)
        emo(img, "grito", cx + 330, 760, t, tfim + 0.1, 110)


def s7(img, t, T):  # assume o campeão no lugar do Jardim
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 110)))
    pop(img, lg("FLA", 230), cx, 520, t, 0.0, 0.25, -3)
    tc = wt(7, "campeao", 1.2) - 0.12
    pop(img, chip("CAMPEÃO BRASILEIRO 2026", 52, INK, YEL), cx, 720, t, tc, 0.22, 2)
    tj = wt(7, "jardim", 2.3) - 0.2
    if t > tj:
        pop(img, chip("SAI: LEONARDO JARDIM", 50, WHITE, RED), cx, 880, t, tj, 0.22, -3)
        pop(img, chip("ENTRA: JOAQUÍN PAPA", 50, INK, (120, 230, 140)), cx, 990, t, tj + 0.25, 0.22, 3)
        pop(img, mystery(220), cx, 1210, t, tj + 0.35, 0.25)


def s_end(img, t, T):
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
    pop(img, chip("FLAMENGUISTA:", 64, WHITE, FLR), cx, 400, t, 0.0, 0.22, -2)
    pop(img, text_el("O PAPA DÁ CERTO?", F("anton", 140), YEL, 12), cx, 580, t, 0.15, 0.25, 2)
    pop(img, mystery(280), cx - 200, 840, t, 0.25, 0.25, -4)
    pop(img, lg("FLA", 220), cx + 200, 840, t, 0.3, 0.25, 4)
    tc = wt(8, "comenta", 2.0) - 0.1
    if t > tc:
        p = panel(760, 130, (250, 250, 252, 255), 65, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((40, 65), "Comenta", font=font("bd", 54), fill=(90, 90, 100), anchor="lm")
        d.rounded_rectangle((320, 20, 510, 110), 45, fill=GREEN); d.text((415, 65), "SIM", font=F("anton", 60), fill=WHITE, anchor="mm")
        d.rounded_rectangle((530, 20, 740, 110), 45, fill=RED); d.text((635, 65), "NÃO", font=F("anton", 60), fill=WHITE, anchor="mm")
        pop(img, p, cx, 1120, t, tc, 0.25)
    emo(img, "pensando", 900, 300, t, 0.4, 120)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


def sticker(s, size=74): return chip(s, size, INK, YEL, "blk", 0.5, 0.25)


class IceShort(Short):
    def frame(self, T):
        i, t = self.seg_at(T)
        img = ocean(T, 0 < i < 7)
        if 2 <= i <= 6:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); self.scenes[i](lay, t, T)
            if i == 6: img.alpha_composite(Image.new("RGBA", (W, H), (60, 0, 0, int(70 * min(1, t / 0.6)))))
            img.alpha_composite(lay, (0, 110)); hud(img, i - 1, t)
        else:
            self.scenes[i](img, t, T)
            if i == 7: hud(img, 5, 9)
        s0 = self.segs[i][0]
        dur = max(1.0, self.segs[i][1] - s0); z = 1.0 + 0.04 * min(1.0, t / dur); dx = 10 * math.sin(T * 0.7)
        cw, ch_ = W / z, H / z; x0 = (W - cw) / 2 + dx; y0 = (H - ch_) / 2
        img = img.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch_))).resize((W, H), Image.BILINEAR)
        if i and 0 <= T - s0 < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(120 * (1 - (T - s0) / 0.12)))))
        paste(img, tag_box(self.topic, 44, WHITE, INK), W / 2, 150, 1)
        self.caption(img, T)
        if self.music and T > self.total - 2.5:
            paste(img, text_el(f"Música: {self.music.replace('_', ' ')} – Kevin MacLeod (incompetech.com) CC BY 4.0", font("sb", 26), (235, 235, 235), 3), W / 2, H - 70, 0.85)
        return img.convert("RGB")


SC = [s0, s1, s2, s3, s4, s5, s6, s7, s_end]
S = IceShort("/home/claude/p18", ICE, SC, "ICEBERG #3 • O NOVO TÉCNICO DO FLAMENGO", "night", "Ice_Flow", 0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = S.segs
    def at(i, w, d): return sg[i][0] + wt(i, w, d)
    te = at(0, "quase", 1.1) - 0.08
    ev = [("whoosh_boom", 0.0, 0.45), ("tambor_impacto", 0.0, 0.3), ("pop_1", 0.02, 0.3), ("buzzer", te, 0.3), ("glitch_1", te, 0.4), ("carimbo", te + 0.05, 0.4),
          ("whoosh_grave", sg[1][0] + 0.2, 0.3), ("pop_1", sg[1][0] + 0.1, 0.2), ("pop_1", sg[1][0] + 0.3, 0.2), ("pop_1", at(1, "joaquin", 0.9) - 0.1, 0.25),
          ("pop_1", at(1, "uruguaio", 1.8) - 0.1, 0.25), ("pop_1", at(1, "quarenta", 2.4) - 0.1, 0.25), ("pop_1", at(1, "desce", 3.0) - 0.1, 0.25)]
    for k in range(2, 7):
        s_ = sg[k][0]; ev += [("whoosh_grave", s_ + 0.3 - _SE.pico("whoosh_grave"), 0.25), ("ding", s_ + 0.05, 0.14), ("pop_1", s_ + 0.4, 0.2), ("tambor_impacto", s_, 0.18)]
    ev += [("pop_1", at(2, "jogador", 0.9) - 0.1, 0.25), ("swish_1", at(2, "luz", 2.0) - 0.15, 0.3), ("pop_1", at(2, "segunda", 2.8) - 0.1, 0.2), ("swish_1", at(2, "estudava", 4.0) - 0.15, 0.3), ("pop_1", at(2, "estudava", 4.0) + 0.05, 0.2)]
    ev += [("pop_1", at(3, "tecnico", 0.9) - 0.1, 0.25), ("tecla", at(3, "video", 1.9) - 0.15, 0.3), ("camera_click", at(3, "video", 1.9), 0.3), ("pop_1", at(3, "nacional", 3.0) - 0.15, 0.25)]
    ev += [("pop_1", at(4, "auxiliar", 0.9) - 0.1, 0.25), ("swish_1", at(4, "pezzolano", 1.6) - 0.15, 0.3), ("pop_1", at(4, "cruzeiro", 2.6) - 0.15, 0.25), ("pop_1", at(4, "valladolid", 3.4) - 0.15, 0.25)]
    ev += [("pop_1", sg[5][0] + 0.45, 0.2), ("tambor_impacto", at(5, "tudo", 1.8) - 0.12, 0.3)]
    for k, kw in enumerate(["supercopa", "campeonato", "copa"]):
        tk = at(5, kw, 3.0 + 0.7 * k) - 0.12
        if kw == "copa": tk = max(tk, at(5, "campeonato", 3.7) + 0.4)
        ev += [("ding", tk, 0.2), ("pop_1", tk, 0.2)]
    ev += [("torcida_comemora", at(5, "primeira", 5.2), 0.1), ("pop_1", at(5, "primeira", 5.2) - 0.12, 0.25)]
    ev += [("swish_1", sg[6][0] + 0.4, 0.3), ("pop_1", at(6, "quartas", 1.9) - 0.1, 0.25), ("tambor_impacto", at(6, "abriu", 3.0) - 0.15, 0.35), ("torcida_aww", at(6, "abriu", 3.0), 0.08),
           ("pop_1", at(6, "maracana", 3.8) - 0.15, 0.2), ("riser", at(6, "fim", 5.9) - 0.1 - _SE.pico("riser"), 0.14), ("pop_1", at(6, "arrascaeta", 5.0) - 0.12, 0.25),
           ("tambor_impacto", at(6, "fim", 5.9) - 0.1, 0.5), ("torcida_grita_gol", at(6, "fim", 5.9), 0.12), ("carimbo", at(6, "fim", 5.9) - 0.1, 0.4)]
    s7_ = sg[7][0]; ev += [("pop_1", s7_ + 0.05, 0.25), ("pop_1", at(7, "campeao", 1.2) - 0.12, 0.25), ("buzzer", at(7, "jardim", 2.3) - 0.2, 0.12), ("ding", at(7, "jardim", 2.3) + 0.05, 0.2), ("pop_1", at(7, "jardim", 2.3) + 0.15, 0.2)]
    s8_ = sg[8][0]; ev += [("whoosh_boom", s8_ - _SE.pico("whoosh_boom"), 0.35), ("tambor_impacto", s8_ - 0.02, 0.3), ("pop_1", s8_ + 0.05, 0.2), ("tambor_impacto", s8_ + 0.15, 0.25), ("pop_1", s8_ + 0.3, 0.2), ("digitando", at(8, "comenta", 2.0) - 0.1, 0.25)]
    main(S, extra=ev)
