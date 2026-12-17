"""QUI 17/12 19:30 — notícia/polêmica do dia com debate de torcida sobre UMA pessoa: Palmeiras x Botafogo pelo Danilo.
Fontes (conferido em 2): Bolavip 16/12 20:30 e FogãoNet/Estadão 16/12 17:26 (Palmeiras sobe a oferta para € 20 mi ~ R$ 123 mi,
o valor agrada, Botafogo quer ~€ 2 mi de bônus, resposta até o fim de semana); Bolavip e Terra 15/12 (em julho/meio de 2026 o
Palmeiras ofereceu € 28 mi e o Botafogo recusou); Botafogo rebaixado em 02/12/2026 (longo de 16/12, Wikipedia 2026 in Brazilian football).
Foto: Commons "Danilo_Santos_Brazil_V_Morocco_13_June_2026-140_(cropped).jpg", Bryan Berlin, CC BY-SA 4.0 (crédito na tela).
Visual: cofre/dinheiro com número rolando 28 → 20, carimbo NÃO no gancho, escudos reais, cartão SIM/NÃO no fim."""
import sys, os, json, functools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/d17")
from extra import *
sys.modules.pop("scripts", None); sys.path.insert(0, HERE)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
from PIL import ImageOps
import gfx as _G
_G.PALETTE["blk"] = ((26, 26, 30), (6, 6, 8))
_G.PALETTE["bot"] = ((60, 60, 66), (8, 8, 10))
_G.PALETTE["pal"] = ((20, 120, 66), (4, 36, 18))
_G.PALETTE["gold"] = ((110, 84, 16), (20, 14, 4))
_G._grad.cache_clear()
YEL = (255, 222, 40); PG = (22, 140, 74); GLD = (255, 205, 60)
IMG = "/home/claude/img18/"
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


FOC = dict(fx=0.5, fy=0.2, fs=0.42)


@functools.lru_cache(8)
def face(sz, gray=False):
    p = IMG + "danilo.jpg"
    if not os.path.exists(p):
        return jersey(5, "DANILO", sz * 0.8)
    im = Image.open(p).convert("RGB"); w, h = im.size; s = int(min(w, h, FOC["fs"] * max(w, h)))
    x0 = int(min(max(0, FOC["fx"] * w - s / 2), w - s)); y0 = int(min(max(0, FOC["fy"] * h - s / 2), h - s))
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((sz, sz), Image.LANCZOS)
    if gray: im = ImageOps.grayscale(im).convert("RGB")
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255)
    o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    ImageDraw.Draw(o).ellipse((0, 0, sz - 1, sz - 1), outline=WHITE, width=10); return o


def credit(img):
    c = cred("danilo")
    if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx - 120, 1355, 0.9)


def money(v, size=330, col=GLD):  # "€28 MI"
    return big(f"€{v} MI", size, col, 16)


def s0(img, t, T):  # gancho: €28 MI + NÃO carimbado (tranco antes de 1,5 s)
    img.alpha_composite(rays(W, H, cx, 700, T, (255, 220, 120), 14, 45))
    paste(img, logo("BOT", 210), 200 + shake(t, 0.3, 10, 0.25), 360, 1, 1.0, -6)
    paste(img, money(28, 270), cx, 680, 1, 1.0 + 0.25 * max(0, 1 - t * 5))
    paste(img, chip("DISSE NÃO A", 70, INK, WHITE), cx, 470, 1, 1.0 + 0.2 * max(0, 1 - t * 6), -2)
    tn = wt(0, "nao", 0.6) - 0.05
    if t > tn:
        flash(img, t, tn, (255, 40, 40), 180)
        pop(img, stamp("NÃO!", 170, RED), cx + 190 + shake(t, tn, 26, 0.3), 880, t, tn, 0.18, -12)
    td = wt(0, "danilo", 2.0) - 0.12; tf = min(td, tn + 0.3)
    if t > tf:
        u = back(min(1, (t - tf) / 0.25)); paste(img, face(400), cx - 120, 1130, 1, 0.3 + 0.7 * u, 3)
    if t > td:
        pop(img, chip("DANILO", 64, WHITE, INK), cx + 220, 1260, t, td, 0.2, -4)
    if t > tf: credit(img)
    emo(img, "olhos", 900, 360, t, 0.15, 130)


def cal(mes, col):
    p = panel(380, 300, (250, 250, 252, 255), 26, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, 380, 90), 26, fill=col); d.rectangle((0, 60, 380, 90), fill=col)
    d.text((190, 48), "2026", font=F("anton", 50), fill=WHITE, anchor="mm")
    d.text((190, 195), mes, font=F("anton", 96), fill=INK, anchor="mm"); return p


def s1(img, t, T):  # julho -> dezembro, Botafogo caiu
    tj = max(0.0, wt(1, "julho", 0.6) - 0.15); tdz = wt(1, "dezembro", 1.4) - 0.15
    pop(img, cal("JULHO", PG), cx - 230, 560, t, tj, 0.22, -5)
    if t > tj + 0.25: pop(img, chip("RECUSOU €28 MI", 44, WHITE, INK), cx - 230, 760, t, tj + 0.25, 0.2, -3)
    if t > tdz:
        pop(img, cal("DEZEMBRO", RED), cx + 230, 560, t, tdz, 0.22, 5)
        pop(img, txt("→", 110, WHITE, 8), cx, 560, t, tdz, 0.2)
    tc = wt(1, "caiu", 2.2) - 0.12
    if t > tc - 0.3:
        u = clamp((t - tc + 0.3) / 0.45); y = 900 + 240 * ease(u)
        paste(img, logo("BOT", 260), cx + shake(t, tc + 0.15, 20, 0.3), y, 1, 1.0, 20 * u)
    if t > tc:
        flash(img, t, tc + 0.15, (255, 40, 40), 150)
        pop(img, stamp("SÉRIE B", 140, RED), cx, 1200, t, tc + 0.15, 0.2, -10)
        emo(img, "chorando_rindo", 880, 1000, t, tc + 0.35, 140)


def s2(img, t, T):  # Palmeiras oferece 20: oito a menos
    pop(img, logo("PAL", 230), cx - 300, 430, t, 0.0, 0.22, -6)
    pop(img, chip("NOVA OFERTA", 60, WHITE, PG), cx + 120, 430, t, 0.08, 0.2, 3)
    tv = wt(2, "vinte", 1.0) - 0.2
    if t < tv: paste(img, money(28, 300, (200, 200, 205)), cx, 760, 1)
    else:
        u = clamp((t - tv) / 0.55); v = int(round(28 - 8 * ease(u)))
        paste(img, money(v, 300, GLD), cx + shake(t, tv + 0.55, 16, 0.25), 760, 1, 1.0 + (0.12 if 0.55 < t - tv < 0.7 else 0))
    to = wt(2, "oito", 1.9) - 0.12
    if t > to:
        pop(img, sticker("-8 MILHÕES", 100), cx, 1030, t, to, 0.22, -5)
        emo(img, "dinheiro", cx + 330, 1030, t, to + 0.15, 140)
    if t > tv + 0.3: pop(img, chip("≈ R$ 123 MILHÕES", 52, INK, WHITE), cx, 1200, t, tv + 0.3, 0.2, 2)


def s3(img, t, T):  # agrada + bônus + prazo
    pop(img, panel(920, 300, (14, 16, 24, 235), 30), cx, 600, t, 0.0, 0.22)
    pop(img, money(20, 150, GLD), cx - 210, 600, t, 0.05, 0.22, -2)
    ta = wt(3, "agrada", 0.5) - 0.1
    if t > ta: pop(img, check(130, True), cx + 230, 600, t, ta, 0.2)
    tb = wt(3, "bonus", 2.4) - 0.15
    if t > tb - 0.6:
        pop(img, logo("BOT", 160), cx - 320, 880, t, tb - 0.6, 0.22, -6)
        pop(img, big("+ €2 MI", 170, YEL, 12), cx + 90, 880, t, tb - 0.2, 0.22, 3)
        pop(img, chip("DE BÔNUS", 50, INK, WHITE), cx + 90, 1000, t, tb, 0.2, -2)
    tr = wt(3, "resposta", 3.0) - 0.12
    if t > tr:
        pop(img, sticker("RESPOSTA ATÉ O FIM DE SEMANA", 54), cx, 1170, t, tr, 0.22, -3)
        # relógio correndo
        d = ImageDraw.Draw(img); x, y, r = cx, 1330, 80
        d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 250, 252), outline=INK, width=8)
        a = math.radians((t - tr) * 720 - 90); d.line((x, y, x + 60 * math.cos(a), y + 60 * math.sin(a)), fill=RED, width=8)
        a2 = math.radians((t - tr) * 60 - 90); d.line((x, y, x + 40 * math.cos(a2), y + 40 * math.sin(a2)), fill=INK, width=10)


def s_end(img, t, T):  # CTA SIM ou NÃO
    img.alpha_composite(rays(W, H, cx, 640, T, (120, 255, 170), 14, 45))
    pop(img, face(420), cx, 600, t, 0.0, 0.25, -2)
    credit_y = 840
    c = cred("danilo")
    if c: paste(img, text_el(c, font("sb", 24), (235, 235, 235), 3), cx, credit_y, 0.9)
    tv = wt(4, "vale", 0.8) - 0.12
    pop(img, chip("PALMEIRENSE:", 60, WHITE, PG), cx, 300, t, 0.05, 0.2, -3)
    if t > tv:
        pop(img, big("VALE R$ 123 MI?", 140, YEL, 12), cx + shake(t, tv, 10, 0.2), 980, t, tv, 0.22, 2)
    tc = wt(4, "comenta", 3.2) - 0.1
    if t > tc:
        p = panel(760, 130, (250, 250, 252, 255), 65, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((40, 65), "Comenta", font=font("bd", 54), fill=(90, 90, 100), anchor="lm")
        d.rounded_rectangle((320, 20, 510, 110), 45, fill=GREEN); d.text((415, 65), "SIM", font=F("anton", 60), fill=WHITE, anchor="mm")
        d.rounded_rectangle((530, 20, 740, 110), 45, fill=RED); d.text((635, 65), "NÃO", font=F("anton", 60), fill=WHITE, anchor="mm")
        pop(img, p, cx, 1190, t, tc, 0.25)
        emo(img, "pensando", 880, 360, t, tc + 0.1, 130)


SC = [s0, s1, s2, s3, s_end]
PAL = ["blk", "bot", "pal", "gold", "pal"]
S = Short("/home/claude/d17", NEWS, SC, "MERCADO • DANILO NO VERDÃO?", PAL, "Clash_Defiant", 0)

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = [a for a, _ in S.segs]
    def at(i, w, d): return sg[i] + wt(i, w, d)
    tn = at(0, "nao", 0.6) - 0.05
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.0, 0.3), ("pop_1", 0.05, 0.2), ("carimbo", tn, 0.45), ("buzzer", tn, 0.2), ("glitch_1", tn, 0.3),
          ("pop_1", at(0, "danilo", 2.0) - 0.12, 0.3), ("camera_click", at(0, "danilo", 2.0), 0.25),
          ("pop_1", sg[1] + max(0.0, wt(1, "julho", 0.6) - 0.15), 0.25), ("pop_1", at(1, "julho", 0.6) + 0.1, 0.2), ("swish_1", at(1, "dezembro", 1.4) - 0.15, 0.3),
          ("whoosh_grave", at(1, "caiu", 2.2) - 0.4, 0.35), ("carimbo", at(1, "caiu", 2.2) + 0.03, 0.45), ("torcida_aww", at(1, "caiu", 2.2) + 0.1, 0.1),
          ("pop_1", sg[2], 0.22), ("pop_1", sg[2] + 0.08, 0.2), ("riser", at(2, "vinte", 1.0) - 0.2 + 0.55 - _SE.pico("riser"), 0.1), ("tecla", at(2, "vinte", 1.0) - 0.2, 0.25),
          ("tambor_impacto", at(2, "vinte", 1.0) + 0.35, 0.35), ("ding", at(2, "oito", 1.9) - 0.12, 0.25), ("pop_1", at(2, "oito", 1.9) - 0.1, 0.2),
          ("pop_1", sg[3], 0.2), ("ding", at(3, "agrada", 0.5) - 0.1, 0.22), ("pop_1", at(3, "bonus", 2.4) - 0.75, 0.2), ("swish_1", at(3, "bonus", 2.4) - 0.2, 0.3),
          ("tambor_impacto", at(3, "bonus", 2.4) - 0.15, 0.25), ("tique", at(3, "resposta", 3.0) - 0.1, 0.35), ("tique", at(3, "resposta", 3.0) + 0.4, 0.35),
          ("tique", at(3, "resposta", 3.0) + 0.9, 0.35), ("tique", at(3, "resposta", 3.0) + 1.4, 0.35),
          ("pop_1", sg[4], 0.25), ("pop_1", sg[4] + 0.05, 0.2), ("tambor_impacto", at(4, "vale", 0.8) - 0.12, 0.35), ("digitando", at(4, "comenta", 3.2) - 0.1, 0.25)]
    main(S, extra=ev)
