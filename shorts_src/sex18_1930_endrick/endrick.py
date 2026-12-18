"""SEX 18/12 19:30 — polêmica do dia com debate de torcida sobre UMA pessoa: Endrick diz que quer sair do Real Madrid.
Fontes (conferido em 2): Gazeta Esportiva 17/12 20:09 ("Quero sair, quero ter mais minutos e jogar", Real Madrid 3x1 Real Ávila pela
Copa do Rei, assistência para Carlos Espí, 2ª vez titular na temporada) + TV Sim Brasil 18/12 (mesmas falas via Bolavip; Mourinho em 16/12:
"o jogador vai ficar"); Milan ~€ 70 mi: Gazeta (Calciomercato) + Muita Informação 24/11 (Tuttosport, R$ 454 mi, Mourinho não quer liberar).
Foto: Commons "Endrick-Palmeiras-Liverpool-abr24 (cropped).jpg" (crédito na tela, autor/licença em creditos.json).
Visual: aspas gigantes "EU QUERO SAIR" com carimbo e escudo do Real rachando no gancho, banco de reservas com contador 2, cadeado do
Mourinho x oferta do Milan, cartão SIM/NÃO."""
import sys, os, json, functools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/e18")
from extra import *
sys.modules.pop("scripts", None); sys.path.insert(0, HERE)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["blk"] = ((26, 26, 30), (6, 6, 8))
_G.PALETTE["rma"] = ((52, 46, 96), (10, 8, 26))
_G.PALETTE["mil"] = ((130, 14, 24), (12, 4, 4))
_G.PALETTE["pal"] = ((20, 120, 66), (4, 36, 18))
_G._grad.cache_clear()
YEL = (255, 222, 40); PG = (22, 140, 74); GLD = (255, 205, 60)
IMG = "/home/claude/img18e/"
CRED = json.load(open(IMG + "creditos.json")) if os.path.exists(IMG + "creditos.json") else {}


def cred(k):
    v = CRED.get(k); return f"Foto: {v[2]} / Wikimedia Commons, {v[1]}" if v else ""


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=14): return text_el(s, F("anton", size), col, st)
def sticker(s, size=74): return chip(s, size, INK, YEL, "blk", 0.5, 0.25)


def emo(img, name, x, y, t, t0, sz=150):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


FOC = dict(fx=0.5, fy=0.3, fs=0.62)


@functools.lru_cache(8)
def face(sz):
    p = IMG + "endrick.jpg"
    if not os.path.exists(p): return jersey(9, "ENDRICK", sz * 0.8)
    im = Image.open(p).convert("RGB"); w, h = im.size; s = int(min(w, h, FOC["fs"] * max(w, h)))
    x0 = int(min(max(0, FOC["fx"] * w - s / 2), w - s)); y0 = int(min(max(0, FOC["fy"] * h - s / 2), h - s))
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((sz, sz), Image.LANCZOS)
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255)
    o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    ImageDraw.Draw(o).ellipse((0, 0, sz - 1, sz - 1), outline=WHITE, width=10); return o


def credit(img, y):
    c = cred("endrick")
    if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, y, 0.9)


@functools.lru_cache(4)
def milan(h):
    p = IMG + "milan.png"
    if os.path.exists(p):
        im = Image.open(p).convert("RGBA"); im = im.crop(im.getchannel("A").getbbox()); return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    return chip("MILAN", int(h * 0.3), WHITE, (180, 20, 30))


def crack(img, x, y, r, u):
    d = ImageDraw.Draw(img)
    for a in (20, 110, 200, 290):
        pts = [(x, y)]
        for k in range(1, 5):
            aa = math.radians(a + (k % 2) * 18 - 9); pts.append((x + r * u * k / 4 * math.cos(aa), y + r * u * k / 4 * math.sin(aa)))
        d.line(pts, fill=WHITE, width=7)


def s0(img, t, T):  # gancho: "EU QUERO SAIR" + escudo do Real rachando (tranco antes de 1,5 s)
    img.alpha_composite(rays(W, H, cx, 760, T, (190, 170, 255), 14, 40))
    paste(img, face(470), cx + 180, 1130, 1, 1.0 + 0.2 * max(0, 1 - t * 5), 3)
    credit(img, 1390)
    paste(img, logo("RMA", 260), 240 + shake(t, 0.9, 16), 1110, 1, 1.0, -8)
    paste(img, big("“", 300, YEL, 10), 140, 430, 1)
    paste(img, chip("ENDRICK:", 64, WHITE, INK), cx, 330, 1, 1.0 + 0.2 * max(0, 1 - t * 6), -2)
    paste(img, big("EU QUERO", 200, WHITE, 14), cx, 520, 1, 1.0 + 0.3 * max(0, 1 - t * 6))
    ts = wt(0, "sair", 1.0) - 0.08
    if t > ts:
        flash(img, t, ts, (255, 40, 40), 180)
        pop(img, big("SAIR!", 280, (255, 70, 70), 16), cx + shake(t, ts, 24, 0.3), 760, t, ts, 0.18, -4)
        crack(img, 240, 1110, 160, clamp((t - ts) / 0.25))
    tr = wt(0, "real", 1.8) - 0.1
    if t > tr: pop(img, chip("DO REAL MADRID", 60, INK, YEL), cx - 150, 1320 - 360, t, tr, 0.2, -3)
    emo(img, "olhos", 920, 300, t, 0.1, 120)


def bench(w, n_on):  # banco de reservas com 5 lugares; n_on = quantos ficam acesos
    w = int(w); h = int(w * 0.36); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h * 0.75), 30, fill=(40, 44, 60), outline=WHITE, width=5)
    for k in range(5):
        x = 30 + k * (w - 60) / 5
        d.rounded_rectangle((x + 8, 24, x + (w - 60) / 5 - 8, h * 0.62), 16, fill=(90, 96, 120))
    d.rectangle((40, h * 0.75, 60, h), fill=(40, 44, 60)); d.rectangle((w - 60, h * 0.75, w - 40, h), fill=(40, 44, 60))
    return im


def s1(img, t, T):  # ontem, Copa do Rei, assistência; 2ª vez titular
    pop(img, chip("ONTEM • COPA DO REI", 58, WHITE, INK), cx, 330, t, 0.0, 0.2, -2)
    ta = wt(1, "assistencia", 1.2) - 0.15
    if t > ta:
        pop(img, sticker("ASSISTÊNCIA", 76), cx - 140, 480, t, ta, 0.2, -4); emo(img, "fogo", cx + 300, 470, t, ta + 0.1, 120)
    tsg = wt(1, "segunda", 2.6) - 0.2
    if t < tsg - 0.4:
        pop(img, logo("RMA", 200), cx - 290, 860, t, 0.05, 0.22, -5)
        pop(img, big("3 x 1", 230, WHITE, 14), cx + 90, 860, t, 0.12, 0.22)
        pop(img, chip("REAL ÁVILA", 50, INK, WHITE), cx + 90, 1030, t, 0.2, 0.2, 2)
        if t > ta: pop(img, face(260), cx, 1260, t, ta + 0.1, 0.25, -3)
    if t > tsg - 0.4:
        pop(img, bench(820, 0), cx, 920, t, tsg - 0.4, 0.25)
        u = clamp((t - tsg) / 0.5); v = 1 + (1 if u > 0.5 else 0)
        paste(img, big(f"{v}ª", 330, YEL, 16), cx + shake(t, tsg + 0.5, 18), 1170, 1, 1.0 + (0.15 if 0.5 < t - tsg < 0.65 else 0))
        pop(img, chip("VEZ COMO TITULAR", 60, INK, WHITE), cx, 1350, t, tsg + 0.2, 0.2, 2)
    tt = wt(1, "temporada", 4.0) - 0.15
    if t > tt: pop(img, stamp("NA TEMPORADA!", 90, RED), cx + 160, 760, t, tt, 0.2, -10); emo(img, "caveira", 170, 760, t, tt + 0.1, 120)


def lock(sz, shut=True):
    sz = int(sz); im = Image.new("RGBA", (sz, int(sz * 1.2)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc((sz * 0.22, sz * (0.02 if shut else -0.2), sz * 0.78, sz * (0.62 if shut else 0.42)), 180, 360, fill=(200, 200, 210), width=int(sz * 0.1))
    d.rounded_rectangle((sz * 0.1, sz * 0.42, sz * 0.9, sz * 1.15), int(sz * 0.12), fill=GLD, outline=INK, width=6)
    d.ellipse((sz * 0.44, sz * 0.65, sz * 0.56, sz * 0.77), fill=INK); return im


def s2(img, t, T):  # Mourinho: fica  x  Milan: €70 mi
    tm = wt(2, "milan", 2.6) - 0.15
    if t < tm:
        pop(img, logo("RMA", 300), cx, 700, t, 0.0, 0.22, -3)
        tf = wt(2, "fica", 1.8) - 0.15
        if t > tf:
            pop(img, lock(230), cx + 230, 860, t, tf, 0.2, 8)
            pop(img, chip("MOURINHO: “ELE FICA”", 64, WHITE, INK), cx, 1120, t, tf, 0.2, -3)
        pop(img, chip("BATE O PÉ", 56, INK, YEL), cx, 360, t, wt(2, "pe", 1.0) - 0.15, 0.2, 3)
    else:
        img.alpha_composite(Image.new("RGBA", (W, H), (150, 14, 24, 120)))
        flash(img, t, tm, (255, 60, 60), 160)
        pop(img, milan(320), cx, 560, t, tm, 0.22, -4)
        tv = wt(2, "setenta", 3.4) - 0.2
        if t > tv:
            u = clamp((t - tv) / 0.6); v = int(round(70 * ease(u)))
            paste(img, big(f"€{v} MI", 300, GLD, 16), cx + shake(t, tv + 0.6, 16), 960, 1, 1.0 + (0.12 if 0.6 < t - tv < 0.75 else 0))
            pop(img, chip("≈ R$ 450 MILHÕES", 54, INK, WHITE), cx, 1180, t, tv + 0.4, 0.2, 2)
            emo(img, "dinheiro", cx + 360, 760, t, tv + 0.3, 140)


def s_end(img, t, T):  # CTA SIM ou NÃO
    img.alpha_composite(rays(W, H, cx, 640, T, (120, 255, 170), 14, 45))
    pop(img, face(400), cx + 120, 620, t, 0.0, 0.25, -2)
    pop(img, logo("PAL", 230), cx - 260, 560, t, 0.05, 0.22, -6)
    credit(img, 845)
    pop(img, chip("PALMEIRENSE:", 60, WHITE, PG), cx, 300, t, 0.0, 0.2, -3)
    te = wt(3, "errou", 1.2) - 0.12
    if t > te: pop(img, big("ERROU EM SAIR CEDO?", 112, YEL, 12), cx + shake(t, te, 10, 0.2), 990, t, te, 0.22, 2)
    tc = wt(3, "comenta", 3.0) - 0.1
    if t > tc:
        p = panel(760, 130, (250, 250, 252, 255), 65, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((40, 65), "Comenta", font=font("bd", 54), fill=(90, 90, 100), anchor="lm")
        d.rounded_rectangle((320, 20, 510, 110), 45, fill=GREEN); d.text((415, 65), "SIM", font=F("anton", 60), fill=WHITE, anchor="mm")
        d.rounded_rectangle((530, 20, 740, 110), 45, fill=RED); d.text((635, 65), "NÃO", font=F("anton", 60), fill=WHITE, anchor="mm")
        pop(img, p, cx, 1190, t, tc, 0.25)
        emo(img, "pensando", 900, 400, t, tc + 0.1, 130)


SC = [s0, s1, s2, s_end]
PAL = ["rma", "blk", "rma", "pal"]
MUS = os.environ.get("MUS", "Volatile_Reaction")
S = Short("/home/claude/e18w", NEWS, SC, "POLÊMICA • ENDRICK QUER SAIR", PAL, MUS, float(os.environ.get("MOFF", "0")))

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = [a for a, _ in S.segs]
    def at(i, w, d): return sg[i] + wt(i, w, d)
    ts = at(0, "sair", 1.0) - 0.08
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.0, 0.3), ("pop_1", 0.05, 0.2), ("glitch_1", ts, 0.3), ("tambor_impacto", ts, 0.4), ("buzzer", ts + 0.05, 0.15),
          ("pop_1", at(0, "real", 1.8) - 0.1, 0.25),
          ("pop_1", sg[1], 0.22), ("ding", at(1, "assistencia", 1.2) - 0.15, 0.25), ("swish_1", at(1, "segunda", 2.6) - 0.6, 0.25),
          ("tecla", at(1, "segunda", 2.6) - 0.2, 0.25), ("tambor_impacto", at(1, "segunda", 2.6) + 0.3, 0.35), ("carimbo", at(1, "temporada", 4.0) - 0.15, 0.45), ("torcida_aww", at(1, "temporada", 4.0), 0.1),
          ("pop_1", sg[2], 0.22), ("pop_1", at(2, "pe", 1.0) - 0.15, 0.2), ("carimbo", at(2, "fica", 1.8) - 0.15, 0.35),
          ("whoosh_grave", at(2, "milan", 2.6) - 0.45, 0.3), ("glitch_1", at(2, "milan", 2.6) - 0.15, 0.25), ("riser", at(2, "setenta", 3.4) - 0.2 + 0.6 - _SE.pico("riser"), 0.12),
          ("tecla", at(2, "setenta", 3.4) - 0.2, 0.25), ("tambor_impacto", at(2, "setenta", 3.4) + 0.4, 0.4),
          ("pop_1", sg[3], 0.25), ("pop_1", sg[3] + 0.05, 0.2), ("tambor_impacto", at(3, "errou", 1.2) - 0.12, 0.35), ("digitando", at(3, "comenta", 3.0) - 0.1, 0.25)]
    main(S, extra=ev)
