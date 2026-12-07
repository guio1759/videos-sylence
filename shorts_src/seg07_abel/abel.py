"""SEG 07/12 19:30 — notícia do dia: Abel fala em despedida depois do penta da Copa do Brasil (ESPN, Bolavip, Maisfutebol 06/12).
13 títulos (3 Libertadores, 2 Brasileiros, 2 Copas do Brasil, 4 Paulistas, Supercopa, Recopa); contrato até dez/2027 (Band, Gazeta)."""
import sys; sys.path.insert(0, "/home/claude/abel")
from extra import *
sys.path.insert(0, "/home/claude/abel"); sys.modules.pop("scripts", None)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji, fotofx as FX, json as _j
from fonts import F
import gfx as _G
_G.PALETTE["pal"] = ((24, 130, 76), (4, 40, 22))
_G.PALETTE["gray"] = ((70, 72, 78), (16, 16, 18))
_G.PALETTE["gold"] = ((60, 46, 10), (12, 10, 4))
_G._grad.cache_clear()
YEL = (255, 222, 40); PG = (20, 130, 70)
A = "/home/claude/videos-sylence/assets/fotos_cc/abel/"
P1 = A + "cc_e4571f8d.jpg"; P2 = A + "cc_e1b75bde.jpg"
CR = _j.load(open(A + "creditos.json"))
C1 = CR["cc_e4571f8d.jpg"]["credit"]; C2 = CR["cc_e1b75bde.jpg"]["credit"]


def emo(img, name, x, y, t, t0, sz=170):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=12, fn="anton"): return text_el(s, F(fn, size), col, st)


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def grayify(img, u):
    if u <= 0: return
    g = ImageOps.grayscale(img.convert("RGB")).convert("RGBA")
    img.paste(Image.blend(img, g, min(1, u)))


from PIL import ImageOps


def s0(img, t, T):  # 13 taças -> despedida (cor some)
    td = wt(0, "despedida", 1.7) - 0.1
    # chuva de taças
    for k in range(13):
        tk = 0.04 * k
        if t < tk: continue
        u = min(1, (t - tk) / 0.35)
        x = 110 + (k % 5) * 215 + (40 if (k // 5) % 2 else 0); y = 1060 + (k // 5) * 190
        paste(img, trophy(150), x, y - (1 - back(u)) * 900, 1, 1.0, (k % 3 - 1) * 8)
    n = 13
    sc = 1.0 + 0.6 * max(0, 1 - t * 5)
    paste(img, big(str(n), 420, YEL, 16), cx + shake(t, 0.4, 26, 0.35), 470, 1, sc, -3)
    paste(img, big("TAÇAS", 150, WHITE), cx, 760, 1, 1.0 + 0.1 * max(0, 1 - t * 5), 2)
    flash(img, t, 0.4, (255, 230, 80), 150, 0.12)
    if t > td:
        grayify(img, (t - td) / 0.25)
        flash(img, t, td, (255, 255, 255), 230)
        st = FX.sticker(P1, 900)
        u = ease(min(1, (t - td) / 0.3))
        img.alpha_composite(st, (int(cx - st.width / 2), int(H - st.height + 140 + (1 - u) * 500)))
        pop(img, stamp("DESPEDIDA?", 140, RED), cx + shake(t, td, 22, 0.4), 1010, t, td + 0.08, 0.22, -6)


def s1(img, t, T):  # abriu o coração na TV
    tv = panel(960, 700, (8, 8, 10, 255), 30, (255, 255, 255, 255))
    ph = FX.kb(FX.load(P2), t, 3.0, (1.25, 1.4), (0.5, 0.3), (0.5, 0.26), vig=0).crop((0, 300, W, 300 + 650)).resize((920, 660))
    tv.alpha_composite(ph, (20, 20))
    pop(img, tv, cx, 760, t, 0.0, 0.3, -2)
    pop(img, chip("● AO VIVO", 46, WHITE, RED), cx - 300, 470, t, 0.2, 0.2, -4)
    tp = wt(1, "penta", 0.4) - 0.1
    pop(img, chip("PENTA DA COPA DO BRASIL", 54, INK, YEL), cx, 1200, t, tp, 0.22, 2)
    pop(img, logo("PAL", 150), cx - 260, 1370, t, tp + 0.15, 0.25, -6)
    pop(img, big("2x1", 110, WHITE), cx, 1370, t, tp + 0.2, 0.2)
    pop(img, logo("GRE", 150), cx + 260, 1370, t, tp + 0.25, 0.25, 6)
    tc = wt(1, "coracao", 2.0) - 0.15
    emo(img, "coracao_verde", 860, 560, t, tc, 160)
    FX.credit(img, C2, 1105)


def kinetic(img, words, t, starts, y0, size=120, hl=None):
    f = F("anton", size); lines_, cur, wmax = [], [], W - 140
    for k, w in enumerate(words):
        test = " ".join([words[j] for j in cur] + [w])
        if cur and f.getlength(test) > wmax: lines_.append(cur); cur = []
        cur.append(k)
    if cur: lines_.append(cur)
    for li, ln in enumerate(lines_):
        tot = f.getlength(" ".join(words[j] for j in ln)); x = cx - tot / 2; y = y0 + li * size * 1.12
        for j in ln:
            wl = f.getlength(words[j]); s = starts[j]
            if t >= s:
                u = min(1, (t - s) / 0.14)
                col = YEL if (hl and j in hl) else WHITE
                if hl and j in hl:
                    b = Image.new("RGBA", (int(wl + 30), int(size * 1.05)), (200, 30, 40, int(230 * u))); paste(img, b, x + wl / 2, y, 1, 1.0, -2)
                paste(img, text_el(words[j], f, col, 8), x + wl / 2, y + (1 - u) * 30, u, 0.9 + 0.1 * u)
            x += wl + f.getlength(" ")


def quote_starts(i, words):
    st = []
    for k, w in enumerate(words): st.append(wt(i, w, 0.1 + 0.25 * k) - 0.05)
    return st


def s2(img, t, T):  # citação 1
    grayify(img, 1)
    paste(img, text_el("“", F("anton", 420), (255, 255, 255, 60), 0), 190, 430, 0.35)
    pop(img, chip("ABEL FERREIRA • SPORTV", 44, WHITE, INK), cx, 330, t, 0.0, 0.2, -2)
    ws = "O MAIOR DESAFIO É PENSAR QUANDO VAI SER A DESPEDIDA".split()
    kinetic(img, ws, t, quote_starts(2, ws), 620, 130, hl={len(ws) - 1})
    st = FX.sticker(P2, 560); a = min(1, t / 0.4)
    g = ImageOps.grayscale(st.convert("RGB")).convert("RGBA"); g.putalpha(st.getchannel("A").point(lambda v: int(v * a)))
    img.alpha_composite(g, (int(cx - g.width / 2), int(H - g.height + 40)))


def s3(img, t, T):  # citação 2
    grayify(img, 1)
    ws = "EU NÃO QUERO QUE ACONTEÇA...".split()
    kinetic(img, ws, t, quote_starts(3, ws), 420, 120)
    tm = wt(3, "mas", 1.3) - 0.1
    if t > tm:
        flash(img, t, tm, (255, 255, 255), 160)
        ws2 = "MAS VAI ACONTECER UM DIA".split()
        kinetic(img, ws2, t, [tm + 0.12 * k for k in range(len(ws2))], 760, 150, hl={1, 2})
        emo(img, "chorando", cx, 1200, t, tm + 0.4, 220)


def contract(t):
    p = panel(820, 640, (250, 248, 240, 255), 26, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rectangle((0, 0, 820, 120), fill=PG); d.text((410, 60), "CONTRATO • ABEL FERREIRA", font=F("anton", 58), fill=WHITE, anchor="mm")
    for k in range(5): d.line((60, 200 + k * 60, 760 - (k % 2) * 160, 200 + k * 60), fill=(200, 200, 200), width=12)
    d.text((60, 520), "Leila Pereira", font=F("caveat", 64), fill=(30, 40, 120))
    d.text((460, 520), "Abel F.", font=F("caveat", 64), fill=(30, 40, 120))
    return p


def s4(img, t, T):  # contrato até dez/2027
    pop(img, chip("PRESTA ATENÇÃO", 58, INK, YEL), cx, 330, t, 0.0, 0.2, 3)
    tc = min(0.25, wt(4, "contrato", 0.8) - 0.15)
    if t > tc: slide(img, contract(t), cx, 800, t, tc, 900, 0.3)
    td = wt(4, "dezembro", 2.0) - 0.15
    if t > td:
        flash(img, t, td, (255, 60, 60), 150)
        pop(img, stamp("ATÉ DEZ/2027", 120, RED), cx + shake(t, td, 16, 0.3), 1210, t, td, 0.22, -6)
        pop(img, chip("FALTA 1 ANO", 64, WHITE, INK), cx, 1390, t, td + 0.5, 0.22, 3)
        emo(img, "olhos", 900, 560, t, td + 0.3, 150)


def s5(img, t, T):  # 3 Libertadores, 2 Brasileiros, 2 Copas do Brasil
    img.alpha_composite(rays(W, H, cx, 900, T, (255, 220, 120), 14, 45))
    pop(img, chip("EM 6 ANOS DE ABEL", 60, INK, YEL), cx, 320, t, 0.0, 0.2, -2)
    pop(img, chip("OUT/2020  →  DEZ/2026", 44, WHITE, INK), cx, 420, t, 0.15, 0.2, 2)
    rows = [("libertadores", "3", "LIBERTADORES"), ("brasileiros", "2", "BRASILEIRÕES"), ("copas", "2", "COPAS DO BRASIL")]
    for k, (key, n, lab) in enumerate(rows):
        tk = wt(5, key[:6], 1.0 + k * 1.0) - 0.15
        if t < tk: continue
        y = 560 + k * 300
        flash(img, t, tk, (255, 240, 150), 90, 0.1)
        for j in range(int(n)): pop(img, trophy(130), 110 + j * 85, y, t, tk + 0.05 * j, 0.22, (j - 1) * 6)
        pop(img, big(n + "x", 160, YEL), 420, y, t, tk, 0.2, -3)
        el = big(lab, 80, WHITE, 8)
        if el.width > 500: el = el.resize((500, int(el.height * 500 / el.width)))
        pop(img, el, 520 + el.width / 2, y, t, tk + 0.05, 0.2, 2)
    if t > S.segs[5][1] - S.segs[5][0] - 0.3:
        pop(img, chip("+ 4 PAULISTAS, SUPERCOPA E RECOPA", 40, WHITE, PG), cx, 1430, t, S.segs[5][1] - S.segs[5][0] - 0.3, 0.2)


def s6(img, t, T):  # quarta: Intercontinental no Catar
    pop(img, chip("COPA INTERCONTINENTAL", 58, WHITE, (120, 20, 60)), cx, 330, t, 0.0, 0.22, -2)
    tq = wt(6, "quarta", 0.2) - 0.1
    pop(img, big("QUARTA • 14H", 130, YEL), cx, 520, t, tq, 0.22, 2)
    tl = wt(6, "intercontinental", 1.0) - 0.15
    pop(img, logo("PAL", 300), cx - 250, 860, t, tl, 0.25, -5)
    pop(img, big("x", 120, WHITE), cx, 860, t, tl + 0.1, 0.2)
    if os.path.exists(LOG + "TOL.png"): pop(img, logo("TOL", 300), cx + 250, 860, t, tl + 0.15, 0.25, 5)
    else: pop(img, chip("TOLUCA", 80, WHITE, RED), cx + 250, 860, t, tl + 0.15, 0.25, 5)
    tc = wt(6, "catar", 1.9) - 0.15
    if t > tc:
        flash(img, t, tc, (255, 255, 255), 150)
        pop(img, chip("DOHA • CATAR", 70, INK, WHITE), cx, 1160, t, tc, 0.22, -3)
        emo(img, "fogo", 880, 1160, t, tc + 0.2, 140)


def s_end(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (180, 255, 200), 14, 40))
    st = FX.sticker(P1, 520); img.alpha_composite(st, (int(cx - st.width / 2), int(330 - 80 + 10 * math.sin(t * 2))))
    pop(img, big("RENOVA", 170, WHITE), cx, 860, t, 0.0, 0.25, -2)
    pop(img, big("AGORA?", 170, YEL), cx, 1030, t, 0.1, 0.25, 2)
    for k, (L, col, tt) in enumerate((("SIM", PG, 0.35), ("NÃO", RED, 0.6))):
        if t > tt:
            p = panel(400, 250, (250, 250, 252, 255), 40, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
            d.rounded_rectangle((25, 25, 375, 225), 30, fill=col); d.text((200, 125), L, font=F("anton", 130), fill=WHITE, anchor="mm")
            pop(img, p, cx - 230 + 460 * k, 1290, t, tt, 0.25, (-4, 4)[k])
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)
    paste(img, text_el(C1, font("sb", 22), (235, 235, 235), 3), W / 2, H - 205, 0.85)


SC = [s0, s1, s2, s3, s4, s5, s6, s_end]
PAL = ["gold", "pal", "gray", "gray", "dark", "gold", "night", "pal"]
S = Short("/home/claude/abel", NEWS, SC, "ABEL • DESPEDIDA?", PAL, "Heartbreaking", 0.0)
S.CAPY = 0.86

if __name__ == "__main__":
    import sfx_encaixe as _SE
    s = S.segs
    td = wt(0, "despedida", 1.7) - 0.1
    ev = [("whoosh_boom", 0.0, 0.3)] + [("pop_1", 0.04 * k + 0.2, 0.06) for k in range(0, 13, 2)]
    ev += [("tambor_impacto", 0.45 - _SE.pico("tambor_impacto"), 0.5), ("riser", td - 0.9, 0.1), ("tambor_impacto", td - _SE.pico("tambor_impacto"), 0.55), ("torcida_aww", td + 0.1, 0.1)]
    ev += [("camera_click", s[1][0], 0.3), ("pop_1", s[1][0] + 0.2, 0.2), ("swish_1", s[1][0] + wt(1, "penta", 0.4) - 0.1, 0.25), ("pop_1", s[1][0] + wt(1, "penta", 0.4) + 0.1, 0.2), ("ding", s[1][0] + wt(1, "coracao", 2.0) - 0.15, 0.15)]
    ev += [("pop_1", s[2][0], 0.15), ("digitando", s[2][0] + 0.1, 0.1), ("tambor_impacto", s[2][0] + wt(2, "despedida", 2.5) - 0.05, 0.25)]
    ev += [("digitando", s[3][0] + 0.05, 0.1), ("whoosh_grave", s[3][0] + wt(3, "mas", 1.3) - 0.2, 0.25), ("torcida_aww", s[3][0] + wt(3, "mas", 1.3) + 0.3, 0.08)]
    ev += [("pop_1", s[4][0], 0.2), ("swish_1", s[4][0] + wt(4, "contrato", 0.8) - 0.15, 0.3), ("tambor_impacto", s[4][0] + wt(4, "dezembro", 2.0) - 0.15, 0.35), ("pop_1", s[4][0] + wt(4, "dezembro", 2.0) + 0.35, 0.25)]
    for k, key in enumerate(("libert", "brasil", "copas")): ev += [("ding", s[5][0] + wt(5, key, 1.0 + k) - 0.15, 0.18), ("pop_1", s[5][0] + wt(5, key, 1.0 + k) - 0.1, 0.2)]
    ev += [("torcida_comemora", s[5][0] + 0.3, 0.06), ("pop_1", s[5][1] - 0.3, 0.2)]
    ev += [("pop_1", s[6][0] + wt(6, "quarta", 0.2) - 0.1, 0.25), ("whoosh_boom", s[6][0] + wt(6, "intercontinental", 1.0) - 0.15 - _SE.pico("whoosh_boom"), 0.3), ("apito_curto", s[6][0] + wt(6, "catar", 1.9) - 0.15, 0.2)]
    ev += [("whoosh_boom", s[7][0] - _SE.pico("whoosh_boom"), 0.4), ("pop_1", s[7][0] + 0.35, 0.3), ("pop_1", s[7][0] + 0.6, 0.3), ("ding", s[7][0] + 0.5, 0.15)]
    for tt in (1.90, 10.17, 22.37): ev.append(("swish_1", tt - _SE.pico("swish_1"), 0.3))
    main(S, extra=ev)
