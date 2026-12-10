"""SEX 11/12 12:30 — ICEBERG #2 "Mamelodi Sundowns" (rival do Palmeiras na Copa Challenger, sáb 12/12 14h, Doha). Fontes: Wikipedia (clube, final CAF 2026, Zola Mahobe), ABC News, roadsandkingdoms, Itatiaia (data do jogo).
Iceberg 2D com câmera descendo, 1 fato real por nível, contador de nível no topo (seção 17: "03 / 05 · NÍVEL 3")."""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/w2")
from extra import *
sys.modules.pop("scripts", None)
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


def s0(img, t, T):  # gancho: camisa amarela e azul NÃO é o Brasil
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 60)))
    sc = 1.0 + 0.25 * max(0, 1 - t * 5)
    ta = wt(0, "amarelo", 1.0) - 0.05
    if t > ta: flash(img, t, ta, (255, 205, 0), 150, 0.15); sc *= 1.0 + 0.15 * max(0, 1 - (t - ta) / 0.2)
    paste(img, jersey2("", 560), cx + shake(t, ta, 20), 640, 1, sc, -4 + 2 * math.sin(T * 2))
    paste(img, text_el("NÃO É O BRASIL", F("anton", 128), WHITE, 14), cx, 1040, 1, min(sc, 1.08))
    tn = wt(0, "nao", 0.9) - 0.05
    if t > tn:
        flash(img, t, tn, (255, 40, 40), 170)
        d = ImageDraw.Draw(img); u = min(1, (t - tn) / 0.18); r = 300
        d.line((cx - r, 640 - r, cx - r + 2 * r * u, 640 - r + 2 * r * u), fill=RED, width=46)
        if t > tn + 0.12: d.line((cx + r, 640 - r, cx + r - 2 * r * min(1, (t - tn - 0.12) / 0.18), 640 - r + 2 * r * min(1, (t - tn - 0.12) / 0.18)), fill=RED, width=46)
    tp = wt(0, "palmeiras", 2.6) - 0.1
    if t > tp:
        flash(img, t, tp, (255, 255, 255), 150)
        pop(img, lg("MAM", 190), cx - 230, 1260, t, tp, 0.22, -6); pop(img, txt("x", 80, WHITE, 8), cx, 1260, t, tp + 0.05, 0.2)
        pop(img, lg("PAL", 190), cx + 230, 1260, t, tp + 0.1, 0.22, 6)
        pop(img, chip("SÁBADO", 50, INK, YEL), cx, 1390, t, wt(0, "sabado", 3.2) - 0.1, 0.2, -3)


def s1(img, t, T):  # título
    pop(img, text_el("ICEBERG", F("anton", 220), WHITE, 14), cx, 330, t, 0.0, 0.25, -2)
    pop(img, chip("#2", 70, INK, YEL), cx + 330, 330, t, 0.1, 0.22, 8)
    pop(img, lg("MAM", 260), cx, 620, t, 0.15, 0.3, -4)
    pop(img, chip("MAMELODI SUNDOWNS", 56, INK, SUNY), cx, 820, t, 0.35, 0.22, 2)
    pop(img, chip("DESCE COMIGO ⬇".replace("⬇", ""), 60, WHITE, INK), cx, 1340, t, wt(1, "desce", 1.4) - 0.1, 0.22, -2)


def card(w, h): return panel(w, h, (8, 14, 28, 225), 34, (255, 255, 255, 70))


def s2(img, t, T):  # N1 campeão da África 2026
    pop(img, card(900, 640), cx, 880, t, 0.4, 0.25)
    pop(img, chip("CAMPEÃO DA ÁFRICA 2026", 52, INK, YEL), cx, 640, t, wt(2, "campeao", 0.9) - 0.1, 0.22, -2)
    pop(img, trophy(170), cx, 810, t, wt(2, "africa", 1.6) - 0.1, 0.25)
    tf = wt(2, "far", 3.3) - 0.1
    pop(img, sbox("MAM", "FAR", 2, 1, 105), cx, 1010, t, tf, 0.25, -2)
    pop(img, chip("AGREGADO DA FINAL • MARROCOS", 36, WHITE, INK), cx, 1135, t, tf + 0.3, 0.2, 2)
    emo(img, "trofeu", 860, 760, t, tf + 0.5, 110)


def s3(img, t, T):  # N2 Os Brasileiros
    pop(img, card(900, 640), cx, 880, t, 0.4, 0.25)
    pop(img, text_el("OS BRASILEIROS", F("anton", 130), SUNY, 10), cx, 650, t, wt(3, "apelido", 0.9) - 0.1, 0.25, -2)
    tc = wt(3, "camisa", 2.6) - 0.1
    pop(img, jersey2("SUNDOWNS", 280), cx - 200, 940, t, tc, 0.25, -5)
    pop(img, jersey2("BRASIL", 280, (255, 220, 0), (0, 150, 70), (20, 70, 170)), cx + 200, 940, t, wt(3, "selecao", 3.8) - 0.1, 0.25, 5)
    pop(img, txt("=", 120, WHITE, 8), cx, 940, t, wt(3, "imita", 3.3) - 0.1, 0.2)
    pop(img, chip("\"THE BRAZILIANS\"", 44, INK, WHITE), cx, 1150, t, tc + 0.5, 0.2, -2)


def s4(img, t, T):  # N3 Motsepe
    pop(img, card(900, 640), cx, 880, t, 0.4, 0.25)
    pop(img, chip("O DONO", 52, INK, YEL), cx, 640, t, wt(4, "dono", 0.9) - 0.1, 0.22, -2)
    tb = wt(4, "bilion", 1.6) - 0.1
    pop(img, text_el("PATRICE", F("anton", 150), WHITE, 10), cx, 790, t, wt(4, "patrice", 2.2) - 0.1, 0.25, -2)
    pop(img, text_el("MOTSEPE", F("anton", 150), WHITE, 10), cx, 940, t, wt(4, "patrice", 2.2) + 0.1, 0.25, 2)
    pop(img, chip("BILIONÁRIO", 54, INK, (120, 230, 140)), cx - 200, 1100, t, tb, 0.22, -4)
    emo(img, "dinheiro", cx - 200, 1230, t, tb + 0.2, 110)
    pop(img, chip("PRESIDENTE DA CAF", 46, WHITE, RED), cx + 190, 1100, t, wt(4, "preside", 3.4) - 0.1, 0.22, 4)


def s5(img, t, T):  # N4 Mundial 2025
    pop(img, card(900, 660), cx, 880, t, 0.4, 0.25)
    pop(img, chip("MUNDIAL DE CLUBES 2025 • EUA", 46, INK, YEL), cx, 640, t, wt(5, "mundial", 0.9) - 0.1, 0.22, -2)
    tf = wt(5, "fluminense", 2.4) - 0.1
    pop(img, sbox("FLU", "MAM", 0, 0, 105), cx, 820, t, tf, 0.25, -2)
    pop(img, chip("SEGUROU", 46, WHITE, SUNG), cx + 330, 740, t, tf + 0.3, 0.2, 8)
    td = wt(5, "dortmund", 4.3) - 0.1
    pop(img, sbox("BVB", "MAM", 4, 3, 105), cx, 1030, t, td, 0.25, 2)
    pop(img, chip("CAIU NO SALDO", 40, WHITE, RED), cx, 1170, t, td + 0.5, 0.2, -2)


def s6(img, t, T):  # N5 o mais sombrio
    pop(img, card(920, 760), cx, 900, t, 0.4, 0.25)
    pop(img, text_el("O MAIS SOMBRIO", F("anton", 110), (255, 120, 120), 10), cx, 620, t, 0.4, 0.25, -2)
    pop(img, chip("ANOS 80", 56, INK, YEL), cx, 730, t, wt(6, "anos", 1.9) - 0.1, 0.22, -4)
    pop(img, chip("O DONO QUE CRIOU O APELIDO", 40, WHITE, (60, 60, 70)), cx, 820, t, wt(6, "dono", 2.6) - 0.1, 0.22, 2)
    tb = wt(6, "banco", 5.4) - 0.1
    if t > tb:
        bk = Image.new("RGBA", (300, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(bk)
        d.polygon([(10, 70), (150, 5), (290, 70)], fill=(225, 225, 230)); d.rectangle((20, 70, 280, 90), fill=(225, 225, 230))
        for k in range(5): d.rectangle((35 + k * 52, 100, 60 + k * 52, 195), fill=(225, 225, 230))
        d.rectangle((10, 200, 290, 225), fill=(225, 225, 230)); d.text((150, 52), "BANCO", font=font("blk", 30), fill=INK, anchor="mm")
        pop(img, bk, cx - 230, 970, t, tb, 0.25, -3)
        emo(img, "dinheiro", cx + 20, 960, t, tb + 0.15, 120)
    pop(img, chip("A NAMORADA ERA CAIXA", 46, INK, WHITE), cx, 1150, t, wt(6, "namorada", 6.2) - 0.1, 0.22, 4)
    tp = wt(6, "preso", 8.4) - 0.1
    if t > tp:
        img.alpha_composite(Image.new("RGBA", (W, H), (255, 30, 30, int(170 * max(0, 1 - (t - tp) / 0.1)))))
        pop(img, stamp("PRESO", 100, RED), cx + 240 + shake(t, tp, 18), 970, t, tp, 0.22, -8)
        emo(img, "sirene", cx + 250, 1060, t, tp + 0.1, 100)


def s7(img, t, T):
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 110)))
    pop(img, chip("COPA CHALLENGER • INTERCONTINENTAL", 40, INK, YEL), cx, 420, t, 0.0, 0.22, -2)
    pop(img, lg("PAL", 190), cx - 230, 620, t, 0.1, 0.25, -4); pop(img, txt("x", 90, WHITE, 8), cx, 620, t, 0.15, 0.2)
    pop(img, lg("MAM", 190), cx + 230, 620, t, 0.2, 0.25, 4)
    pop(img, chip("SÁB 12/12 • 14H • DOHA", 56, WHITE, PGREEN), cx, 800, t, 0.3, 0.22, 2)
    tp = wt(7, "psg", 3.0) - 0.15
    pop(img, chip("QUEM VENCER PEGA NA FINAL", 44, INK, WHITE), cx, 1000, t, wt(7, "vencer", 2.3) - 0.1, 0.22, -2)
    pop(img, lg("PSG", 200), cx, 1170, t, tp, 0.25)
    pop(img, chip("QUA 16/12", 46, WHITE, RED), cx + 230, 1170, t, tp + 0.2, 0.2, 6)


def s_end(img, t, T):
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
    pop(img, txt("O VERDÃO PASSA", 96, WHITE, 12), cx, 420, t, 0.0, 0.22, -2)
    pop(img, text_el("DOS BRASILEIROS?", F("anton", 140), SUNY, 12), cx, 570, t, 0.1, 0.25, 2)
    pop(img, sbox("PAL", "MAM", "?", "?", 120), cx, 820, t, 0.3, 0.25)
    tc = wt(8, "comenta", 1.4) - 0.1
    pop(img, chip("COMENTA O PLACAR", 64, WHITE, INK), cx, 1030, t, tc, 0.22, -2)
    emo(img, "pensando", cx, 1210, t, tc + 0.2, 150)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)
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
S = IceShort("/home/claude/w2", ICE, SC, "ICEBERG #2 • MAMELODI SUNDOWNS", "night", "Some_Amount_of_Evil", 0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = S.segs
    def at(i, w, d): return sg[i][0] + wt(i, w, d)
    tn = at(0, "nao", 0.9) - 0.05; tp = at(0, "palmeiras", 2.6) - 0.1
    ev = [("whoosh_boom", 0.0, 0.45), ("pop_1", 0.02, 0.35), ("tambor_impacto", 0.0, 0.3), ("buzzer", tn, 0.3), ("glitch_1", tn, 0.4), ("tambor_impacto", tp, 0.35), ("pop_1", tp + 0.1, 0.25),
          ("pop_1", at(0, "sabado", 3.2) - 0.1, 0.25), ("swish_1", at(0, "amarelo", 1.0) - 0.05, 0.35),
          ("whoosh_grave", sg[1][0] + 0.2, 0.3), ("pop_1", sg[1][0] + 0.1, 0.2), ("pop_1", sg[1][0] + 0.35, 0.25), ("pop_1", at(1, "desce", 1.4) - 0.1, 0.25)]
    for k in range(2, 7):
        s_ = sg[k][0]; ev += [("whoosh_grave", s_ + 0.3 - _SE.pico("whoosh_grave"), 0.25), ("ding", s_ + 0.05, 0.14), ("pop_1", s_ + 0.4, 0.2), ("whoosh_2", _SE.snap(s_) - _SE.pico("whoosh_2"), 0.32), ("tambor_impacto", s_, 0.18)]
    ev += [("pop_1", at(2, "campeao", 0.9) - 0.1, 0.25), ("ding", at(2, "africa", 1.6) - 0.1, 0.18), ("tambor_impacto", at(2, "far", 3.3) - 0.1, 0.3), ("torcida_comemora", at(2, "far", 3.3), 0.08)]
    ev += [("swish_1", at(3, "apelido", 0.9) - 0.1, 0.3), ("pop_1", at(3, "camisa", 2.6) - 0.1, 0.25), ("pop_1", at(3, "imita", 3.3) - 0.1, 0.2), ("ding", at(3, "selecao", 3.8) - 0.1, 0.2)]
    ev += [("pop_1", at(4, "dono", 0.9) - 0.1, 0.25), ("camera_click", at(4, "patrice", 2.2) - 0.1, 0.3), ("ding", at(4, "bilion", 1.6) - 0.1, 0.18), ("pop_1", at(4, "preside", 3.4) - 0.1, 0.25)]
    ev += [("pop_1", at(5, "mundial", 0.9) - 0.1, 0.25), ("tambor_impacto", at(5, "fluminense", 2.4) - 0.1, 0.28), ("tambor_impacto", at(5, "dortmund", 4.3) - 0.1, 0.3), ("torcida_aww", at(5, "dortmund", 4.3) + 0.3, 0.1), ("buzzer", at(5, "dortmund", 4.3) + 0.5, 0.12)]
    ev += [("swish_1", sg[6][0] + 0.4, 0.3), ("pop_1", at(6, "anos", 1.9) - 0.1, 0.25), ("pop_1", at(6, "dono", 2.6) - 0.1, 0.25), ("whoosh_grave", at(6, "banco", 5.4) - 0.1, 0.3),
           ("pop_1", at(6, "namorada", 6.2) - 0.1, 0.25), ("riser", at(6, "preso", 8.4) - 1.0, 0.14), ("tambor_impacto", at(6, "preso", 8.4) - 0.1, 0.6), ("glitch_1", at(6, "preso", 8.4) - 0.1, 0.4), ("apito_juiz", at(6, "preso", 8.4), 0.2)]
    s7_ = sg[7][0]; ev += [("pop_1", s7_ + 0.05, 0.25), ("pop_1", s7_ + 0.15, 0.25), ("pop_1", s7_ + 0.3, 0.25), ("pop_1", at(7, "vencer", 2.3) - 0.1, 0.25), ("whoosh_boom", at(7, "psg", 3.0) - 0.15 - _SE.pico("whoosh_boom"), 0.3)]
    s8_ = sg[8][0]; ev += [("pop_1", s8_ + 0.05, 0.2), ("tambor_impacto", s8_ + 0.3, 0.25), ("digitando", at(8, "comenta", 1.4) - 0.1, 0.25)]
    ev += [("whoosh_1", 11.17 - _SE.pico("whoosh_1"), 0.45), ("tambor_impacto", 11.17 - _SE.pico("tambor_impacto"), 0.3), ("whoosh_3", 27.50 - _SE.pico("whoosh_3"), 0.45), ("tambor_impacto", 35.97 - _SE.pico("tambor_impacto"), 0.45)]
    main(S, extra=ev)
