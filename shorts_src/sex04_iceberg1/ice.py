"""SEX 04/12 12:30 — quadro de sexta: ICEBERG #1 "Palmeiras x Grêmio" (final da Copa do Brasil dom 06/12, Mané Garrincha, 16h).
Iceberg 2D com câmera descendo, 1 fato real por nível, contador de nível no topo (seção 17: "03 / 05 · NÍVEL 3")."""
import sys; sys.path.insert(0, "/home/claude/q3")
from extra import *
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
def s0(img, t, T):  # gancho: Grêmio 5 x 0 Palmeiras
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90)))
    sc = 1.0 + 0.2 * max(0, 1 - t * 5)
    paste(img, logo("GRE", 230), 260, 470, 1, sc, -6)
    paste(img, logo("PAL", 230), W - 260, 470, 1, sc, 6)
    paste(img, text_el("5 x 0", F("anton", 340), WHITE, 16), cx + shake(t, 0.0, 26, 0.35), 860, 1, sc)
    pop(img, chip("GRÊMIO", 56, WHITE, GBLUE), 260, 640, t, 0.15, 0.2, -4)
    pop(img, chip("PALMEIRAS", 56, WHITE, PGREEN), W - 260, 640, t, wt(0, "palmeiras", 0.9) - 0.1, 0.2, 4)
    tn = wt(0, "nem", 1.6) - 0.1
    if t > tn:
        if t < tn + 0.1: img.alpha_composite(Image.new("RGBA", (W, H), (120, 200, 255, int(160 * (1 - (t - tn) / 0.1)))))
        pop(img, chip("E NEM É O FUNDO", 70, WHITE, RED), cx, 1130, t, tn, 0.22, -3)
        pop(img, text_el("DO ICEBERG", F("anton", 160), (190, 230, 255), 10), cx, 1290, t, tn + 0.2, 0.25, 2)
        emo(img, "congelado", cx, 330, t, tn + 0.3, 140)


def s1(img, t, T):  # título
    pop(img, text_el("ICEBERG", F("anton", 220), WHITE, 14), cx, 330, t, 0.0, 0.25, -2)
    pop(img, logo("PAL", 170), cx - 170, 560, t, 0.15, 0.25, -6)
    pop(img, txt("x", 90, WHITE, 8), cx, 560, t, 0.25, 0.2)
    pop(img, logo("GRE", 170), cx + 170, 560, t, 0.3, 0.25, 6)
    pop(img, chip("#1", 70, INK, YEL), cx + 330, 330, t, 0.35, 0.22, 8)
    td = wt(1, "desce", 1.4) - 0.1
    pop(img, chip("DESCE COMIGO ⬇", 60, WHITE, INK), cx, 1340, t, td, 0.22, -2)


def s2(img, t, T):
    c = card(900, 600); im = c.copy(); d = ImageDraw.Draw(im)
    pop(img, c, cx, 860, t, 0.4, 0.25)
    if t > 0.5:
        pop(img, chip("FINAL • COPA DO BRASIL", 52, INK, YEL), cx, 640, t, 0.5, 0.22, -2)
        pop(img, logo("GRE", 170), cx - 200, 820, t, 0.6, 0.25, -5); pop(img, txt("x", 80, WHITE, 8), cx, 820, t, 0.7, 0.2)
        pop(img, logo("PAL", 170), cx + 200, 820, t, 0.75, 0.25, 5)
    tdm = wt(2, "domingo", 1.0) - 0.1
    pop(img, chip("DOMINGO 06/12 • 16H", 52, WHITE, INK), cx, 1000, t, tdm, 0.22, 2)
    tj = wt(2, "jogo", 2.0) - 0.1
    pop(img, sticker("JOGO ÚNICO"), cx - 190, 1110, t, tj, 0.22, -6)
    tm = wt(2, "mane", 3.0) - 0.1
    pop(img, chip("MANÉ GARRINCHA", 48, INK, (210, 235, 250)), cx + 200, 1110, t, tm, 0.22, 4)


def sticker(s, size=66): return chip(s, size, INK, YEL, "blk", 0.5, 0.25)


def s3(img, t, T):
    pop(img, card(900, 640), cx, 880, t, 0.4, 0.25)
    pop(img, text_el("2020", F("anton", 150), YEL, 10), cx, 650, t, wt(3, "dois", 0.9) - 0.1, 0.25, -3)
    tl = wt(3, "um", 3.2) - 0.1
    pop(img, scorebox("GRE", "PAL", 0, 1, 110), cx, 850, t, tl, 0.25, -2)
    pop(img, chip("LÁ", 40, INK, WHITE), cx + 340, 790, t, tl + 0.2, 0.2, 8)
    ta = wt(3, "dois", 4.0) if wt(3, "dois", 4.0) > 2 else 4.2
    ta = [c["t0"] - S.segs[3][0] for c in S.caps if S.segs[3][0] <= c["t0"] <= S.segs[3][1] and norm(c["w"]).startswith("dois")]
    ta = (ta[-1] if ta else 4.2) - 0.1
    pop(img, scorebox("PAL", "GRE", 2, 0, 110), cx, 1040, t, ta, 0.25, 2)
    pop(img, chip("AQUI", 40, INK, WHITE), cx + 340, 980, t, ta + 0.2, 0.2, 8)
    if t > ta + 0.4: pop(img, sticker("CAMPEÃO 🏆".replace("🏆", "")), cx - 250, 1170, t, ta + 0.4, 0.22, -6)


def s4(img, t, T):
    pop(img, card(900, 640), cx, 880, t, 0.4, 0.25)
    pop(img, text_el("FELIPÃO", F("anton", 160), WHITE, 10), cx, 660, t, wt(4, "felip", 0.9) - 0.1, 0.25, -2)
    pop(img, chip("CAMPEÃO DA LIBERTADORES PELOS 2", 40, INK, YEL), cx, 790, t, wt(4, "libert", 1.6) - 0.1, 0.22, 2)
    tg = wt(4, "gremio", 3.0) - 0.1; tp = wt(4, "palmeiras", 4.0) - 0.1
    pop(img, logo("GRE", 170), cx - 200, 960, t, tg, 0.25, -5); pop(img, chip("1995", 56, WHITE, GBLUE), cx - 200, 1110, t, tg + 0.1, 0.22, -3)
    pop(img, logo("PAL", 170), cx + 200, 960, t, tp, 0.25, 5); pop(img, chip("1999", 56, WHITE, PGREEN), cx + 200, 1110, t, tp + 0.1, 0.22, 3)
    emo(img, "trofeu", cx, 960, t, tp + 0.3, 120)


def s5(img, t, T):
    pop(img, card(900, 640), cx, 880, t, 0.4, 0.25)
    pop(img, chip("LIBERTADORES 1995", 50, INK, YEL), cx, 640, t, wt(5, "libert", 0.8) - 0.1, 0.22, -2)
    t5 = wt(5, "cinco", 2.2) - 0.1
    pop(img, scorebox("GRE", "PAL", 5, 0, 120), cx + shake(t, t5 + 0.1, 16), 800, t, t5, 0.25)
    tj = wt(5, "jardel", 3.6) - 0.15
    pop(img, sticker("3 GOLS DO JARDEL", 56), cx - 120, 960, t, tj, 0.22, -5)
    tr = wt(5, "rivaldo", 4.8) - 0.15
    if t > tr:
        pop(img, redcard(150), cx - 300, 1110, t, tr, 0.25, 12)
        pop(img, chip("RIVALDO EXPULSO", 52, WHITE, RED), cx + 80, 1110, t, tr + 0.1, 0.22, 2)


def s6(img, t, T):
    pop(img, card(900, 660), cx, 880, t, 0.4, 0.25)
    pop(img, text_el("O MAIS SOMBRIO", F("anton", 110), (255, 120, 120), 10), cx, 640, t, 0.4, 0.25, -2)
    tv = wt(6, "volta", 1.8) - 0.1
    pop(img, chip("JOGO DA VOLTA", 46, WHITE, INK), cx, 770, t, tv, 0.22, 2)
    t5 = wt(6, "cinco", 2.6) - 0.1
    pop(img, scorebox("PAL", "GRE", 5, 1, 120), cx, 900, t, t5, 0.25)
    tc = wt(6, "caiu", 3.8) - 0.1
    if t > tc:
        if t < tc + 0.1: img.alpha_composite(Image.new("RGBA", (W, H), (255, 30, 30, int(170 * (1 - (t - tc) / 0.1)))))
        pop(img, stamp("CAIU POR 1 GOL", 92, RED), cx + shake(t, tc, 18), 1080, t, tc, 0.22, -5)
        pop(img, chip("AGREGADO 5 x 6", 44, INK, WHITE), cx, 1200, t, tc + 0.25, 0.22, 3)
        emo(img, "chorando", 870, 1270, t, tc + 0.3, 140)


def s7(img, t, T):
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 110)))
    pop(img, chip("COPA DO BRASIL • TÍTULOS", 52, INK, YEL), cx, 450, t, 0.0, 0.22, -2)
    pop(img, logo("GRE", 150), 170, 650, t, 0.1, 0.25, -4); pop(img, trophies(5, 5, 110), 640, 650, t, 0.2, 0.3)
    pop(img, logo("PAL", 150), 170, 880, t, 0.3, 0.25, 4); pop(img, trophies(4, 4, 110, True), 640, 880, t, 0.4, 0.3)
    te = wt(7, "empata", 1.8) - 0.1
    pop(img, sticker("5 x 5 SE GANHAR", 70), cx, 1100, t, te, 0.22, -4)
    pop(img, chip("DOMINGO • 16H", 52, WHITE, PGREEN), cx, 1230, t, te + 0.3, 0.22, 3)


def s_end(img, t, T):
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
    pop(img, txt("ATÉ QUE NÍVEL", 100, WHITE, 12), cx, 420, t, 0.0, 0.22, -2)
    pop(img, text_el("VOCÊ SABIA?", F("anton", 170), YEL, 12), cx, 580, t, 0.1, 0.25, 2)
    for k in range(5):
        pop(img, chip(str(k + 1), 120, INK if k < 4 else WHITE, (210, 235, 250) if k < 4 else RED), 160 + 190 * k, 820, t, 0.3 + 0.1 * k, 0.22, (k % 2) * 8 - 4)
    tc = wt(8, "comenta", 1.4) - 0.1
    pop(img, chip("COMENTA O NÚMERO 👇".replace("👇", ""), 64, WHITE, INK), cx, 1020, t, tc, 0.22, -2)
    emo(img, "pensando", cx, 1200, t, tc + 0.2, 150)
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
S = IceShort("/home/claude/q3", ICE, SC, "ICEBERG #1 • PALMEIRAS x GRÊMIO", "night", "Ouroboros", 0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    tn = wt(0, "nem", 1.6) - 0.1
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.0, 0.3), ("torcida_aww", 0.3, 0.08), ("glitch_1", tn, 0.3), ("pop_1", tn + 0.2, 0.25),
          ("whoosh_grave", S.segs[1][0] + 0.2, 0.3), ("pop_1", S.segs[1][0] + 0.15, 0.2), ("pop_1", S.segs[1][0] + 0.35, 0.25), ("pop_1", S.segs[1][0] + wt(1, "desce", 1.4) - 0.1, 0.25)]
    for k in range(2, 7):
        s_ = S.segs[k][0]
        ev += [("whoosh_grave", s_ + 0.3 - _SE.pico("whoosh_grave"), 0.25), ("ding", s_ + 0.05, 0.14), ("pop_1", s_ + 0.4, 0.2)]
    s2_ = S.segs[2][0]; ev += [("pop_1", s2_ + wt(2, "domingo", 1.0) - 0.1, 0.25), ("pop_1", s2_ + wt(2, "jogo", 2.0) - 0.1, 0.3), ("pop_1", s2_ + wt(2, "mane", 3.0) - 0.1, 0.25)]
    s3_ = S.segs[3][0]; ev += [("tambor_impacto", s3_ + wt(3, "um", 3.2) - 0.1, 0.25), ("tambor_impacto", s3_ + 4.2, 0.2), ("torcida_comemora", s3_ + 4.4, 0.1)]
    s4_ = S.segs[4][0]; ev += [("swish_1", s4_ + wt(4, "felip", 0.9) - 0.1, 0.3), ("ding", s4_ + wt(4, "gremio", 3.0) - 0.1, 0.18), ("ding", s4_ + wt(4, "palmeiras", 4.0) - 0.1, 0.18)]
    s5_ = S.segs[5][0]; ev += [("tambor_impacto", s5_ + wt(5, "cinco", 2.2) - 0.1, 0.35), ("pop_1", s5_ + wt(5, "jardel", 3.6) - 0.15, 0.3), ("apito_juiz", s5_ + wt(5, "rivaldo", 4.8) - 0.15, 0.25)]
    s6_ = S.segs[6][0]; ev += [("riser", s6_ + wt(6, "caiu", 3.8) - 1.0, 0.14), ("buzzer", s6_ + wt(6, "caiu", 3.8) - 0.1, 0.2), ("torcida_aww", s6_ + wt(6, "caiu", 3.8), 0.12), ("tambor_impacto", s6_ + wt(6, "cinco", 2.6) - 0.1, 0.25)]
    ev += [("tambor_impacto", 27.10 - _SE.pico("tambor_impacto"), 0.35), ("pop_1", s6_ + wt(6, "volta", 1.8) - 0.1, 0.3), ("swish_1", s6_ + 0.4, 0.3), ("tambor_impacto", 30.97 - _SE.pico("tambor_impacto"), 0.3)]
    s7_ = S.segs[7][0]
    for k in range(9): ev.append(("pop_1", s7_ + 0.2 + 0.05 * k, 0.06))
    ev += [("ding", s7_ + wt(7, "empata", 1.8) - 0.1, 0.2)]
    s8_ = S.segs[8][0]
    for k in range(5): ev.append(("pop_1", s8_ + 0.3 + 0.1 * k, 0.12))
    ev.append(("digitando", s8_ + wt(8, "comenta", 1.4) - 0.1, 0.25))
    main(S, extra=ev)
