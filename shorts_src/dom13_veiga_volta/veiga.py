"""DOM 13/12 19:30 — notícia/polêmica do dia: Abel confirma que Raphael Veiga VOLTA ao Palmeiras em 2027,
depois de um ano em que o Palmeiras ganhou 3 taças sem ele (Paulista 08/03, Libertadores 28/11, Copa do Brasil 06/12).
Fontes: Lance! 11/12 ("o Veiga, que vai retornar"; América não exerceu a opção; cirurgia no ombro), Tribuna de Jundiaí 11/12
(Abel em Doha; 35 jogos/5 gols/8 assist. no América; 378 jogos e 109 gols no Palmeiras), Terra 11/12 (opção de US$ 6,5 mi improvável),
Band 30/01 (109 gols = maior artilheiro do século), Revista Oeste/Band/CBF (3 títulos de 2026).
Visual NOVO: palco escuro com holofote + 3 taças (callback) + foto real do Commons (crédito na tela)."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/w19"); sys.path.insert(0, HERE)
import hx
from hx import *
sys.modules.pop("scripts", None); sys.path.insert(0, HERE)
from scripts import NEWS
import gfx as _G
GRN = (30, 200, 100); DGRN = (8, 70, 40)
_G.PALETTE["stage"] = ((14, 40, 26), (3, 8, 6)); _G.PALETTE["blk"] = ((30, 30, 34), (6, 6, 8)); _G._grad.cache_clear()
IMG = "/home/claude/w19/img/"
CRED = json.load(open(IMG + "creditos.json")) if os.path.exists(IMG + "creditos.json") else {}


def cred(k):
    v = CRED.get(k); return f"Foto: {v[2]} / Wikimedia Commons, {v[1]}" if v else ""


@functools.lru_cache(8)
def face(k, sz, fx=0.5, fy=0.3, fs=0.55, gray=False):
    p = IMG + k + ".jpg"
    if not os.path.exists(p): return None
    im = Image.open(p).convert("RGB"); w, h = im.size; s = int(min(w, h, fs * max(w, h)))
    x0 = int(min(max(0, fx * w - s / 2), w - s)); y0 = int(min(max(0, fy * h - s / 2), h - s))
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((sz, sz), Image.LANCZOS)
    if gray: im = ImageOps.grayscale(im).convert("RGB")
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255)
    o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    ImageDraw.Draw(o).ellipse((0, 0, sz - 1, sz - 1), outline=WHITE, width=10); return o


from PIL import ImageOps
VF = dict(fx=0.45, fy=0.25, fs=0.48)  # foco do rosto (ajustado no preview)


def vface(sz, gray=False):
    f = face("veiga", sz, VF["fx"], VF["fy"], VF["fs"], gray)
    return f if f else jersey2("VEIGA", 0, sz * 0.8, (20, 120, 60), WHITE, WHITE)


def spot(img, x, y, r, a=110):
    lay = Image.new("RGBA", (W // 4, H // 4), (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse(((x - r) / 4, (y - r) / 4, (x + r) / 4, (y + r) / 4), fill=(255, 240, 200, a))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18)).resize((W, H)))


CUPS = [("PAULISTA", "08/03"), ("LIBERTADORES", "28/11"), ("COPA DO BRASIL", "06/12")]


def cup(img, k, x, y, t, t0, h=300, done=False, dt=0.0):
    if t < t0: return
    u = back(min(1, (t - t0) / 0.28)); el = trophy(h, (255, 205, 60) if k != 1 else (245, 215, 120))
    paste(img, el, x, y - 30 * (1 - u), 1, 0.3 + 0.7 * u, (-6, 0, 6)[k])
    paste(img, chip(CUPS[k][0], 34, INK, WHITE), x, y + h * 0.62, 1, 0.3 + 0.7 * u)
    if done and t > t0 + dt: pop(img, chip(CUPS[k][1], 34, WHITE, DGRN), x, y + h * 0.62 + 62, t, t0 + dt, 0.2)


def mic_bar(img, x, y, w, h, t, col=GRN):  # barrinhas de áudio "pulsando" (fala do Abel)
    d = ImageDraw.Draw(img)
    for k in range(9):
        a = 0.35 + 0.65 * abs(math.sin(t * 9 + k * 1.3)); bh = h * a
        d.rounded_rectangle((x + k * w / 9, y - bh / 2, x + k * w / 9 + w / 14, y + bh / 2), 6, fill=col)


# ---------------- cenas ----------------
def s0(img, t, T):  # 3 TAÇAS SEM O VEIGA  (1º frame: 3 taças no holofote + "3 TAÇAS" já escrito)
    spot(img, cx, 760, 620, 120)
    tv = wt(0, "veiga", 1.6) - 0.08
    for k, x in enumerate((cx - 330, cx, cx + 330)):
        cup(img, k, x, 820 + (0 if k == 1 else 40), t, -1, 330 if k == 1 else 280)
    sc = 1.0 + (0.22 * max(0, 1 - (t - 0.05) / 0.18) if t > 0.05 else 0.22)
    paste(img, text_el("3 TAÇAS", F("anton", 230), (255, 214, 0), 12), cx, 380, 1, sc, -2)
    if t > tv:  # tranco: flash + o Veiga entra em P&B com o carimbo SEM
        flash(img, t, tv, (255, 255, 255), 210)
        u = back(min(1, (t - tv) / 0.25)); el = vface(330, True)
        paste(img, el, cx + shake(t, tv, 18), 1260, 1, 0.3 + 0.7 * u, -4)
        pop(img, stamp("SEM ELE", 120, RED), cx + 10, 1260, t, tv + 0.15, 0.2, -12)


def s1(img, t, T):  # Abel confirmou: VOLTA em 2027
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 40)))
    pop(img, chip("ABEL FERREIRA • DOHA, 11/12", 44, WHITE, INK), cx, 330, t, 0.0, 0.22, -2)
    q = quote("“...o Veiga, que vai retornar.”", "Abel, em entrevista no Catar", 900)
    if t > 0.15:
        u = back(min(1, (t - 0.15) / 0.3)); shadowed(img, q.resize((int(q.width * (0.4 + 0.6 * u)), int(q.height * (0.4 + 0.6 * u)))), cx, 640, -2)
    mic_bar(img, cx - 160, 860, 320, 70, T)
    tv = wt(1, "volta", 1.6) - 0.08
    if t > tv:
        flash(img, t, tv, (30, 200, 100), 120)
        pop(img, text_el("VOLTA", F("anton", 260), WHITE, 12), cx, 1080, t, tv, 0.22, -3)
    td = wt(1, "dois", 2.4) - 0.05
    pop(img, sticker("EM 2027", 90), cx + 170, 1270, t, td, 0.22, 6)
    pop(img, logo("PAL", 200), cx - 300, 1260, t, td + 0.1, 0.25, -8)


def s2(img, t, T):  # América não fica + cirurgia no ombro
    paper(img, T); d = ImageDraw.Draw(img)
    pop(img, logo("AMX", 250) if os.path.exists(LOG + "AMX.png") else chip("AMÉRICA-MEX", 60, WHITE, (230, 190, 30)), 250, 520, t, 0.0, 0.3, -6)
    pop(img, logo("PAL", 250), W - 250, 520, t, 0.15, 0.3, 6)
    harrow(d, 420, 520, W - 420, 520, (t - 0.3) / 0.45, PINK, 12, 3)
    pop(img, chip("35 JOGOS • 5 GOLS NO MÉXICO", 44, WHITE, INK), cx, 720, t, 0.45, 0.22, -2)
    tf = wt(2, "ficar", 1.2) - 0.1
    if t > tf:
        pop(img, stamp("NÃO COMPROU", 92, PINK), cx, 880, t, tf, 0.2, -8)
    to = wt(2, "ombro", 3.4) - 0.2
    if t > to - 0.5:
        u = back(min(1, (t - to + 0.5) / 0.3)); p = person(360, (60, 60, 70)); paste(img, p, cx - 170, 1180, 1, 0.3 + 0.7 * u)
        hcircle(d, cx - 210, 1075, 70, 62, (t - to) / 0.4, PINK, 10)
        paste(img, ink("cirurgia no ombro", 70, PINK, "caveat"), cx + 220, 1080, 1, 1, -4)
        pop(img, chip("RECUPERAÇÃO", 46, INK, YEL), cx + 220, 1180, t, to + 0.2, 0.22, 3)


def s3(img, t, T):  # 109 gols, maior artilheiro do século
    img.alpha_composite(rays(W, H, cx, 640, T, (120, 255, 170), 14, 50))
    el = vface(470)
    pop(img, el, cx, 620, t, 0.0, 0.3, -2)
    c = cred("veiga")
    if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, 880, 0.9)
    tg = wt(3, "cento", 1.1) - 0.15
    if t > tg:
        u = min(1.0, (t - tg) / 0.9); v = int(109 * ease(u))
        paste(img, text_el(str(v), F("anton", 300), (255, 214, 0), 14), cx, 1080, 1, 1.0 + (0.15 if u >= 1 and t - tg < 1.05 else 0))
        paste(img, txt("GOLS", 90, WHITE, 10), cx, 1260, 1)
    ta = wt(3, "maior", 2.6) - 0.1
    pop(img, sticker("MAIOR ARTILHEIRO DO SÉCULO", 50), cx, 1380, t, ta, 0.22, -3)


def s4(img, t, T):  # sem ele: Paulista, Libertadores, Copa do Brasil (callback das taças)
    spot(img, cx, 800, 600, 90)
    keys = ["paulista", "libertadores", "copa"]
    for k, x in enumerate((cx - 330, cx, cx + 330)):
        tk = wt(4, keys[k], 1.0 + 0.8 * k) - 0.12
        cup(img, k, x, 820, t, tk, 260, True, 0.15)
        if t > tk + 0.2: pop(img, check(110, True), x + 90, 690, t, tk + 0.2, 0.2)
    ts = wt(4, "sem", 0.2) - 0.05
    pop(img, text_el("SEM O VEIGA", F("anton", 150), WHITE, 12), cx, 400, t, ts, 0.22, 2)
    tl = wt(4, "copa", 3.0) + 0.6
    if t > tl: pop(img, chip("TRÍPLICE COROA 2026", 60, INK, (255, 214, 0)), cx, 1290, t, tl, 0.22, -2)


def s5(img, t, T):  # CTA: titular ou reserva
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 70)))
    pop(img, vface(380), cx, 560, t, 0.0, 0.28, 2)
    tt = wt(5, "titular", 1.3) - 0.1; tr = wt(5, "reserva", 1.9) - 0.1
    pop(img, chip("TITULAR", 96, WHITE, (30, 160, 80)), cx - 230, 900, t, tt, 0.22, -4)
    pop(img, chip("RESERVA", 96, INK, WHITE), cx + 230, 1060, t, tr, 0.22, 4)
    tc = wt(5, "comenta", 2.5) - 0.1
    if t > tc:
        box = panel(820, 130, (250, 250, 252, 255), 30, (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
        s = "TITULAR!"[:max(0, int((t - tc) / 0.09))]
        bd.text((40, 65), "Comenta: " + s + ("|" if int(T * 3) % 2 else ""), font=font("blk", 52), fill=INK, anchor="lm")
        paste(img, box, cx, 1270, 1, 0.3 + 0.7 * back(min(1, (t - tc) / 0.25)))
    emo(img, "pensando", 900, 400, t, 0.3, 140)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1, s2, s3, s4, s5]
S = Short("/home/claude/w19/v", NEWS, SC, "NOTÍCIA • VEIGA VOLTA EM 2027", ["stage", "blk", "blk", "stage", "stage", "blk"], "Movement_Proposition", 0)
hx.S = S
import types, inspect as _ins, engine as _EN
_src = _ins.getsource(_EN.Short.caption).replace("sp = 22", "sp = 36").replace("1.08 if k == cur", "1.04 if k == cur")
_ns = dict(_EN.__dict__); exec("\n".join(l[4:] for l in _src.splitlines()), _ns); S.caption = types.MethodType(_ns["caption"], S)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = S.segs; ev = []
    s = sg[0][0]; tv = s + wt(0, "veiga", 1.6) - 0.08
    ev += [("tambor_impacto", 0.0, 0.32), ("pop_1", 0.08, 0.15), ("pop_1", 0.16, 0.15), ("glitch_1", tv - 0.12, 0.9),
           ("whoosh_boom", tv - _SE.pico("whoosh_boom"), 0.4), ("carimbo", tv + 0.15, 0.4), ("tambor_impacto", tv - 0.1, 0.45)]
    for i in (2, 5): ev += [("whoosh_grave", _SE.snap(sg[i][0]) - _SE.pico("whoosh_grave"), 0.5), ("swipe_rapido", 5.60 if i == 2 else 18.30, 0.5), ("pop_1", 5.60 if i == 2 else 18.30, 0.3)]
    s = sg[1][0]; ev += [("pop_1", s + 0.05, 0.2), ("swish_1", s + 0.15, 0.25), ("tambor_impacto", s + wt(1, "volta", 1.6) - 0.08, 0.4),
                         ("pop_1", s + wt(1, "dois", 2.4) - 0.05, 0.25), ("torcida_comemora", s + wt(1, "volta", 1.6), 0.07)]
    s = sg[2][0]; ev += [("pop_1", s + 0.05, 0.2), ("pop_1", s + 0.2, 0.2), ("swish_1", s + 0.3, 0.25), ("pop_1", s + 0.45, 0.15),
                         ("carimbo", s + wt(2, "ficar", 1.2) - 0.1, 0.4), ("swish_1", s + wt(2, "ombro", 3.4) - 0.5, 0.2), ("pop_1", s + wt(2, "ombro", 3.4), 0.2)]
    s = sg[3][0]; tg = s + wt(3, "cento", 1.1) - 0.15
    ev += [("pop_1", s + 0.02, 0.25), ("riser", tg - 0.9, 0.12), ("digitando", tg, 0.2), ("tambor_impacto", tg + 0.9, 0.42),
           ("ding", s + wt(3, "maior", 2.6) - 0.1, 0.25), ("torcida_grita_gol", tg + 0.9, 0.06)]
    s = sg[4][0]; ev += [("whoosh_grave", s + wt(4, "sem", 0.2) - 0.1, 0.3)]
    for k, kw in enumerate(["paulista", "libertadores", "copa"]):
        tk = s + wt(4, kw, 1.0 + 0.8 * k) - 0.12; ev += [("pop_1", tk, 0.25), ("ding", tk + 0.2, 0.18)]
    ev += [("tambor_impacto", s + wt(4, "copa", 3.0) + 0.6, 0.35)]
    s = sg[5][0]; ev += [("pop_1", s + 0.02, 0.25), ("pop_1", s + wt(5, "titular", 1.3) - 0.1, 0.25), ("pop_1", s + wt(5, "reserva", 1.9) - 0.1, 0.25),
                         ("digitando", s + wt(5, "comenta", 2.5) - 0.1, 0.25)]
    main(S, extra=ev)
