"""DOM 06/12 19:30 — notícia do dia: resultado da final da Copa do Brasil (Grêmio x Palmeiras, jogo único, Mané Garrincha).
Preencher R (placar real conferido em 2 fontes) e as frases de NEWS antes de gerar a voz."""
import sys, json
sys.path.insert(0, "/home/claude/dom06n"); sys.path.insert(1, "/home/claude/work/shorts_v3")
from extra import *
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
R = json.load(open("/home/claude/dom06n/R.json"))  # {"win":"PAL","gp":1,"gg":0,"pen":null|[a,b],"hero":"NOME","tit":5}
NEWS = [tuple(x) for x in R["news"]]
WIN = R["win"]; LOS = "GRE" if WIN == "PAL" else "PAL"
YEL = (255, 222, 40); PG = (90, 230, 130); GB = (90, 170, 255)
WC = PG if WIN == "PAL" else GB
def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d
def big(s, size, col=WHITE, st=12, fn="anton"): return text_el(s, F(fn, size), col, st)
def emo(img, name, x, y, t, t0, sz=170):
    if t >= t0: paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))
def flash(img, t, t0, a=220, d=0.18):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(a * (1 - (t - t0) / d)))))
def s0(img, t, T):
    img.alpha_composite(rays(W, H, cx, 900, T, WC, 16, 70))
    paste(img, logo(WIN, 520), cx + shake(t, 0.0, 18), 880, 1, 0.85 + 0.15 * back(min(1, t / 0.3)) + 0.03 * t)
    tw = wt(0, R["kw"], 0.9) - 0.12
    pop(img, stamp(R["kw"].upper() + "!", 190, RED if WIN == "GRE" else (30, 160, 70)), cx + shake(t, tw, 20), 1290, t, tw, 0.22, -6)
    flash(img, t, tw, 200)
    pop(img, big("COPA DO BRASIL", 110, WHITE, 12), cx, 450, t, 0.0, 0.2, -2)
    if t > tw: img.alpha_composite(confetti(W, H, t - tw, seed=4))
def s1(img, t, T):
    pop(img, chip("FINAL • JOGO ÚNICO • BRASÍLIA", 48, INK, YEL), cx, 380, t, 0.0, 0.25, -2)
    g1, g2 = (R["gg"], R["gp"])
    pop(img, scorebox("GRE", "PAL", g1, g2, 160), cx + shake(t, 0.1, 12), 720, t, 0.05)
    if R.get("pen"):
        tp = wt(1, "penaltis", 1.5) - 0.15
        pop(img, chip(f"PÊNALTIS: {R['pen'][0]} x {R['pen'][1]}", 70, WHITE, RED), cx + shake(t, tp, 12), 960, t, tp, 0.25, 3)
    pop(img, chip("MANÉ GARRINCHA", 54, WHITE, INK), cx, 1150, t, 0.4, 0.25, 2)
def s2(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 45))
    pop(img, chip("O HERÓI", 60, INK, YEL), cx, 420, t, 0.0, 0.25, -3)
    pop(img, big(R["hero"].upper(), 150 if len(R["hero"]) < 12 else 110, WC, 14), cx + shake(t, 0.1, 14), 640, t, 0.05, 0.25, 2)
    pop(img, logo(WIN, 260), cx, 960, t, 0.15)
    pop(img, big(R["hero_txt"].upper(), 80, WHITE, 10), cx, 1220, t, 0.5, 0.25, -2)
    emo(img, "fogo", 860, 900, t, 0.7, 150)
    if R.get("red"):
        tr = wt(2, "sofrimento", 2.5) - 0.15
        if t > tr: img.alpha_composite(Image.new("RGBA", (W, H), (120, 0, 0, int(110 * min(1, (t - tr) / 0.2)))))
        pop(img, redcard(180, -8), 140, 1400, t, wt(2, "expulso", 3.5) - 0.2, 0.22)
        pop(img, stamp(R["red"], 58, RED), cx + 70 + shake(t, wt(2, "expulso", 3.5), 12), 1420, t, wt(2, "expulso", 3.5) - 0.15, 0.22, -4)
def s3(img, t, T):
    pop(img, big("TAÇAS DA COPA DO BRASIL", 86, WHITE, 10), cx, 400, t, 0.0, 0.25, -2)
    rows = R["rank"]  # [["CRU",6],["GRE",6],["PAL",4]]
    for k, (c, n) in enumerate(rows):
        y = 650 + k * 260; t0 = 0.15 + k * 0.25
        if t < t0: continue
        p = panel(860, 210, (14, 16, 22, 235), 30); paste(p, logo(c, 160), 130, 105, 1)
        u = ease((t - t0) / 0.6); m = max(0, n - 1) + (1 if t - t0 > 0.5 else 0)
        ImageDraw.Draw(p).text((700, 105), str(m), font=F("anton", 150), fill=YEL if c == WIN else WHITE, anchor="mm")
        paste(img, p, cx + (1 - u) * 600, y, 1, 1.0 + (0.05 if (c == WIN and 0.5 < t - t0 < 0.7) else 0))
    if t > 1.2 and R.get("tie_txt"): pop(img, stamp(R["tie_txt"], 72, RED), cx + shake(t, 1.3, 12), 1450, t, 1.3, 0.22, -3)
def s4(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, WC, 14, 40))
    pop(img, big(R["cta1"], 120, WHITE, 12), cx, 560, t, 0.0, 0.25, -3)
    tc = wt(4, "comenta", 1.6) - 0.1
    pop(img, chip(R["opt"][0], 78, WHITE, (40, 170, 80)), cx - 250, 980, t, tc, 0.25, -4)
    pop(img, chip(R["opt"][1], 78, WHITE, RED), cx + 250, 980, t, tc + 0.15, 0.25, 4)
    emo(img, "olhos", cx, 1250, t, tc + 0.3, 150)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 20), (235, 235, 235), 3), W / 2, H - 125, 0.85)
S = Short("/home/claude/dom06n/news", NEWS, [s0, s1, s2, s3, s4], "FINAL • COPA DO BRASIL",
          ["green" if WIN == "PAL" else "blue", "dark", "night", "dark", "green" if WIN == "PAL" else "blue"], R["music"], R.get("moff", 0))
S.CAPY = 0.86
if __name__ == "__main__":
    sg = S.segs
    ev = [("whoosh_boom", 0.0, 0.35), ("torcida_comemora", 0.1, 0.25), ("tambor_impacto", wt(0, R["kw"], 0.9) - 0.1, 0.25), ("pop_1", sg[1][0] - 0.02, 0.35), ("pop_1", sg[4][0] - 0.02, 0.35),
          ("apito_juiz", sg[1][0], 0.25), ("pop_1", sg[1][0] + 0.05, 0.3), ("pop_1", sg[1][0] + 0.4, 0.3),
          ("swish_1", sg[2][0], 0.3), ("tambor_impacto", sg[2][0] + 0.05, 0.35), ("pop_1", sg[2][0] + 0.5, 0.3),
          ("pop_1", sg[3][0] + 0.15, 0.3), ("pop_1", sg[3][0] + 0.4, 0.3), ("pop_1", sg[3][0] + 0.65, 0.3), ("tambor_impacto", sg[3][0] + 1.3, 0.35),
          ("ding", sg[4][0] + wt(4, "comenta", 1.6), 0.3), ("pop_1", sg[4][0] + wt(4, "comenta", 1.6) + 0.15, 0.3)]
    if R.get("red"): ev += [("torcida_aww", sg[2][0] + wt(2, "sofrimento", 2.5), 0.2), ("apito_juiz", sg[2][0] + wt(2, "expulso", 3.5) - 0.2, 0.3), ("tambor_impacto", sg[2][0] + wt(2, "expulso", 3.5) - 0.1, 0.35)]
    if R.get("pen"): ev.append(("apito_curto", sg[1][0] + wt(1, "penaltis", 1.5) - 0.15, 0.3))
    main(S, extra=ev)
