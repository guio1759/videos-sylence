"""SEG 14/12 19:30 — polêmica/notícia: Palmeiras fecha 2026 com 74 jogos (recorde das 20 principais ligas) e 4 decisões em 14 dias.
Fontes: Band (74 de 75 jogos, 4 títulos), Lance! (74 jogos = recorde nas 20 principais ligas, Sofascore; Vasco 69), Terra (recorde de taças),
O Tempo (4 decisões em 14 dias: 28/11, 06/12, 09/12, 12/12), GP1 e VAVEL (0x0, Mamelodi 5x4 nos pênaltis)."""
exec(open("/home/claude/seg14/head.py").read())
GRN = (20, 120, 66); DGRN = (10, 70, 40)
_G.PALETTE["verde"] = ((18, 92, 54), (3, 24, 14)); _G._grad.cache_clear()


def s0(img, t, T):  # 74 JOGOS + RECORDE
    paper(img, T); d = ImageDraw.Draw(img)
    el = ink("74", 620, DGRN); x0 = (W - el.width) / 2 - 60; y = 230
    u = min(1, t / 0.35)
    marker(img, (x0 + 10, y + 190, x0 + 10 + el.width * ease(u), y + el.height - 70), u)
    sc = 1.18 - 0.18 * ease(min(1, t / 0.18))
    paste(img, el, x0 + el.width / 2, y + el.height / 2, 1, sc, -2)
    paste(img, ink("JOGOS", 190, INK), cx, y + el.height + 100, 1, 1.0, -2)
    pop(img, logo("PAL", 200), W - 150, 330, t, 0.15, 0.25, 8)
    tn = wt(0, "ninguem", 1.3) - 0.08
    if t > tn:
        flash(img, t, tn, (255, 255, 255), 170)
        pop(img, stamp("RECORDE", 150, PINK), cx + shake(t, tn, 22), 1255, t, tn, 0.2, -9)
        paste(img, ink("nas 20 maiores ligas do mundo", 66, PINK, "caveat"), cx, 1385, 1, 1, -3)
    if t > tn + 0.6: hcircle(d, x0 + el.width / 2 + 10, y + el.height / 2 + 20, el.width / 2 + 40, el.height / 2 - 40, (t - tn - 0.6) / 0.45, PINK, 12)


def s1(img, t, T):  # 74 de 75 — grade de bolinhas
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 70)))
    pop(img, txt("74 DE 75", 150, YEL, 12), cx, 380, t, 0.0, 0.22, -2)
    pop(img, chip("JOGOS POSSÍVEIS EM 2026", 46, INK, WHITE), cx, 530, t, 0.1, 0.22, 2)
    n = int(min(75, max(0, (t - 0.2) / 1.6 * 75)))
    for k in range(75):
        r, c = divmod(k, 10); x = 150 + c * 87; y = 680 + r * 87
        if k < n:
            col = (40, 200, 110) if k < 74 else (110, 110, 120)
            d = ImageDraw.Draw(img); d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=col, outline=WHITE, width=4)
    if n >= 75:
        pop(img, chip("SÓ 1 FORA", 48, WHITE, RED), 150 + 4 * 87 + 300, 680 + 7 * 87 + 10, t, 1.85, 0.2, -4)
    pop(img, chip("VASCO, POR EXEMPLO: 69", 36, WHITE, INK), cx, 1440, t, 2.3, 0.22)


DAYS = [("28/11", "EST", "LIBERTADORES"), ("06/12", "GRE", "COPA DO BRASIL"), ("09/12", "TOL", "INTERCONTINENTAL"), ("12/12", "MAM", "SEMI • MUNDIAL")]


def s2(img, t, T):  # calendário 14 dias
    paper(img, T); d = ImageDraw.Draw(img)
    pop(img, ink("14 DIAS", 230, INK), cx, 400, t, 0.0, 0.22, -2)
    tq = wt(2, "quatro", 1.3) - 0.1
    # régua de 15 dias (28/11 a 12/12)
    y = 900; x0, x1 = 90, W - 90
    u = min(1, t / 0.6); d.line((x0, y, x0 + (x1 - x0) * u, y), fill=INK, width=8)
    marks = {0: 0, 8: 1, 11: 2, 14: 3}
    for k in range(15):
        x = x0 + (x1 - x0) * k / 14
        if k / 14 <= u: d.line((x, y - 20, x, y + 20), fill=INK, width=5)
        if k in marks and t > tq + 0.18 * marks[k]:
            j = marks[k]; hcircle(d, x, y, 46, 46, (t - tq - 0.18 * j) / 0.3, PINK, 9, j)
            paste(img, ink(DAYS[j][0], 58, PINK, "caveat"), x, y + (90 if j % 2 == 0 else -90), 1)
    if t > tq: pop(img, sticker("4 DECISÕES", 70), cx, 1200, t, tq, 0.22, -3)


def s3(img, t, T):  # 4 jogos + avião
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 60)))
    keys = ["libertad", "copa", "toluca", "mamel"]
    for j, (dt, code, lab) in enumerate(DAYS):
        tj = (wt(3, keys[j], 0.4 + 0.8 * j) - 0.12) if j else 0.0
        x = cx - 270 + (j % 2) * 540; y = 560 + (j // 2) * 470
        pop(img, logo(code, 220), x, y, t, tj, 0.25, (j % 2) * 8 - 4)
        pop(img, chip(lab, 34, INK, YEL if j < 2 else WHITE), x, y + 160, t, tj + 0.1, 0.22)
        pop(img, chip(dt, 30, WHITE, INK), x, y - 150, t, tj + 0.1, 0.22)
    tc = wt(3, "catar", 3.2) - 0.15
    if t > tc:
        u = ease(min(1, (t - tc) / 0.5)); px = -100 + (W + 200) * u
        paste(img, txt("✈", 160, WHITE, 6), px, 1500 - 80 * math.sin(u * math.pi), 1, 1, -10)
        pop(img, chip("~14 H DE VIAGEM ATÉ DOHA", 44, WHITE, PINK), cx, 1640, t, tc + 0.2, 0.22, -2)


def s4(img, t, T):  # 0x0 e pênaltis
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 110)))
    sb = Image.new("RGBA", (900, 260), (0, 0, 0, 0)); dd = ImageDraw.Draw(sb)
    dd.rounded_rectangle((0, 0, 899, 259), 34, fill=(15, 18, 26, 240), outline=WHITE, width=5)
    sb.alpha_composite(logo("PAL", 190), (40, 35)); sb.alpha_composite(logo("MAM", 190), (900 - 230, 35))
    dd.text((450, 130), "0 x 0", font=F("anton", 170), fill=WHITE, anchor="mm")
    pop(img, sb, cx, 560, t, 0.0, 0.25)
    tm = wt(4, "cento", 1.1) - 0.1
    if t > tm:
        m = int(min(120, (t - tm) / 1.0 * 120))
        pop(img, txt(f"{m}'", 220, YEL, 12), cx, 900, t, tm, 0.2)
        pop(img, chip("SEM GOL", 54, WHITE, RED), cx, 1060, t, tm + 0.6, 0.22, -3)
    tp = wt(4, "penaltis", 3.6) - 0.15
    if t > tp:
        flash(img, t, tp, (255, 40, 40), 170)
        pop(img, stamp("PÊNALTIS 4 x 5", 120, RED), cx + shake(t, tp, 18), 1290, t, tp, 0.22, -6)
        emo(img, "chorando", 880, 1470, t, tp + 0.25, 150)


def s5(img, t, T):  # 4 taças
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 220, 120), 16, 70))
    pop(img, txt("MESMO ASSIM", 100, WHITE, 10), cx, 380, t, 0.0, 0.2, -2)
    labs = ["PAULISTÃO", "LIBERTA", "COPA DO BR", "DÉRBI DAS AMÉRICAS"]
    for j in range(4):
        tj = 0.35 + 0.16 * j; x = 160 + j * 253
        pop(img, trophy(260), x, 780, t, tj, 0.25, (j % 2) * 8 - 4)
        pop(img, chip(labs[j], 26, INK, YEL), x, 960, t, tj + 0.05, 0.2)
    pop(img, text_el("4 TAÇAS", F("anton", 230), YEL, 14), cx, 1200, t, 1.1, 0.25, -3)
    confetti_t = t - 1.1
    if confetti_t > 0: img.alpha_composite(confetti(W, H, confetti_t, 5, 70))


def s6(img, t, T):  # CTA
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 100)))
    pop(img, txt("O CALENDÁRIO", 110, WHITE, 10), cx, 380, t, 0.0, 0.22, -2)
    pop(img, text_el("TIROU O MUNDIAL?", F("anton", 140), YEL, 12), cx, 540, t, 0.1, 0.25, 2)
    pop(img, logo("PAL", 200), cx, 790, t, 0.25, 0.25)
    tc = wt(6, "sim", 2.0) - 0.1
    pop(img, chip("SIM", 120, WHITE, (30, 160, 80)), cx - 230, 1080, t, tc, 0.22, -4)
    pop(img, chip("NÃO", 120, WHITE, RED), cx + 230, 1080, t, tc + 0.25, 0.22, 4)
    emo(img, "pensando", cx, 1300, t, tc + 0.4, 140)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1, s2, s3, s4, s5, s6]
S = Short(D, NEWS, SC, "POLÊMICA • 74 JOGOS", ["blk", "verde", "blk", "verde", "blk", "verde", "blk"], "Hard_Boiled", 0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = S.segs; ev = []
    tn = sg[0][0] + wt(0, "ninguem", 1.3) - 0.08
    ev += [("tambor_impacto", 0.0, 0.35), ("whoosh_boom", 0.0, 0.25), ("pop_1", 0.15, 0.2), ("glitch_1", tn - 0.02, 0.4), ("carimbo", tn, 0.45), ("swish_1", tn + 0.6, 0.2)]
    s = sg[1][0]; ev += [("pop_1", s + 0.02, 0.25)] + [("tecla", s + 0.2 + 1.6 * k / 15, 0.12) for k in range(15)] + [("buzzer", s + 1.85, 0.12), ("pop_1", s + 2.3, 0.2)]
    s = sg[2][0]; tq = s + wt(2, "quatro", 1.3) - 0.1
    ev += [("swish_1", s + 0.05, 0.25)] + [("pop_1", tq + 0.18 * j, 0.25) for j in range(4)] + [("tambor_impacto", tq, 0.3)]
    s = sg[3][0]
    for j, k in enumerate(["libertad", "copa", "toluca", "mamel"]): ev.append(("pop_1", s + ((wt(3, k, 0.4 + 0.8 * j) - 0.12) if j else 0.0), 0.5))
    ev += [("whoosh_grave", s + wt(3, "catar", 3.2) - 0.15, 0.55)]
    s = sg[4][0]; ev += [("apito_juiz", s + 0.02, 0.2), ("tique", s + wt(4, "cento", 1.1) - 0.1, 0.4), ("tique", s + wt(4, "cento", 1.1) + 0.4, 0.4),
                         ("buzzer", s + wt(4, "cento", 1.1) + 0.5, 0.14), ("riser", s + wt(4, "penaltis", 3.6) - 1.05, 0.12),
                         ("tambor_impacto", s + wt(4, "penaltis", 3.6) - 0.15, 0.4), ("torcida_aww", s + wt(4, "penaltis", 3.6), 0.12)]
    s = sg[5][0]; ev += [("swish_1", s, 0.25)] + [("ding", s + 0.35 + 0.16 * j, 0.18) for j in range(4)] + [("tambor_impacto", s + 1.1, 0.35), ("torcida_comemora", s + 1.1, 0.1)]
    s = sg[6][0]; ev += [("pop_1", s + 0.05, 0.25), ("pop_1", s + 0.25, 0.25), ("ding", s + wt(6, "sim", 2.0) - 0.1, 0.2), ("buzzer", s + wt(6, "sim", 2.0) + 0.15, 0.12)]
    main(S, extra=ev)
