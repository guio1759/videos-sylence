"""SEG 21/12 19:30 — polêmica do dia sobre UMA pessoa (sem clipe até 16:00): Neymar ainda não renovou com o Santos e o contrato acaba em 31/12.
Fontes: TV SIM Brasil 20/12 (falas no jogo do Instituto Philippe Coutinho: "Tô de férias ainda, não renovei meu contrato ainda. É com o presidente lá e com o CEO, né?";
"Não adianta nada eu ficar e todo mundo embora"; contrato até 31/12/2026; CEO = pai do jogador) + Revista Oeste 21/12 (citando UOL: não assinou, vínculo até o fim do ano,
negociação com o presidente Marcelo Teixeira e o CEO Neymar Pai; Libertadores 2027 x Everton-CHI 16/02 e 23/02).
Visual: 1º frame NOVO = folhinha de calendário "DEZ 21" virando até "31" com contador de dias + escudo do Santos; tranco 0,8 s;
foto do Commons em cartão; carimbo "NÃO RENOVOU"; organograma PRESIDENTE / CEO = PAI; citação; CTA SIM/NÃO."""
import sys, os, json, functools
from PIL import ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3/sab28b")
from extra import *
sys.modules.pop("scripts", None); sys.path.insert(0, HERE)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["blk"] = ((28, 28, 34), (6, 6, 8))
_G.PALETTE["san"] = ((235, 235, 235), (150, 150, 155))
_G.PALETTE["vs"] = ((50, 50, 58), (8, 8, 10))
_G._grad.cache_clear()
YEL = (255, 222, 40); PG = (22, 140, 74); FR = (200, 20, 30)
NEW = "/home/claude/dl/out/neymar.jpg"
OLD = "/home/claude/videos-sylence/assets/fotos_cc/neymar/cc_b1fa19a6.jpg"
if os.path.exists(NEW):
    FOTO = NEW; _c = json.load(open("/home/claude/dl/out/creditos.json")).get("neymar", ["", "CC BY-SA 4.0", ""])
    CRED = f"Foto: {_c[2]} / Wikimedia Commons, {_c[1]}" if _c[2] else f"Foto: Wikimedia Commons, {_c[1]}"
    FOC = tuple(json.load(open(HERE + "/focus.json"))["neymar"]) if os.path.exists(HERE + "/focus.json") else (0.5, 0.25, 0.45)
else:
    FOTO = OLD; CRED = "Foto: Jimmy Baikovicius / Wikimedia Commons, CC BY-SA 2.0"; FOC = (0.48, 0.12, 0.42)


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=14): return text_el(s, F("anton", size), col, st)


def emo(img, name, x, y, t, t0, sz=150):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


@functools.lru_cache(8)
def card(w, grey=False):
    im = Image.open(FOTO).convert("RGB"); h = int(w * im.height / im.width)
    if h > 900: h = 900; w2 = int(h * im.width / im.height); im = im.resize((w2, h), Image.LANCZOS); w = w2
    else: im = im.resize((w, h), Image.LANCZOS)
    if grey: im = ImageEnhance.Brightness(im.convert("L").convert("RGB")).enhance(0.75)
    pad = 16; o = Image.new("RGBA", (w + 2 * pad + 30, h + 2 * pad + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    d.rounded_rectangle((22, 26, w + 2 * pad + 22, h + 2 * pad + 26), 26, fill=(0, 0, 0, 140))
    d.rounded_rectangle((0, 0, w + 2 * pad, h + 2 * pad), 26, fill=(250, 250, 250, 255))
    o.paste(im, (pad, pad)); return o


@functools.lru_cache(6)
def face(sz, grey=False, ring=(255, 255, 255)):
    im = Image.open(FOTO).convert("RGB"); w, h = im.size; fx, fy, fs = FOC; s = int(min(w, h, fs * max(w, h)))
    x0 = int(min(max(0, fx * w - s / 2), w - s)); y0 = int(min(max(0, fy * h - s / 2), h - s))
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((sz, sz), Image.LANCZOS)
    if grey: im = im.convert("L").convert("RGB")
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255)
    o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    ImageDraw.Draw(o).ellipse((0, 0, sz - 1, sz - 1), outline=ring, width=12); return o


def credit(img, y, x=None, col=(235, 235, 235)):
    el = text_el(CRED, font("sb", 24), col, 3); hw = el.width * 0.45 + 60
    x = cx if x is None else min(max(x, hw), W - hw); paste(img, el, x, y, 0.9)


def calpage(w, day, mon="DEZ", col=(20, 20, 24), hl=False):
    w = int(w); h = int(w * 1.15); im = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((12, 14, w + 12, h + 14), 24, fill=(0, 0, 0, 120))
    d.rounded_rectangle((0, 0, w, h), 24, fill=(248, 246, 240), outline=(230, 30, 40) if hl else INK, width=14 if hl else 6)
    d.rounded_rectangle((0, 0, w, h * 0.26), 24, fill=col); d.rectangle((0, h * 0.15, w, h * 0.26), fill=col)
    d.text((w / 2, h * 0.13), mon, font=F("anton", int(h * 0.16)), fill=WHITE, anchor="mm")
    d.text((w / 2, h * 0.6), day, font=F("anton", int(h * 0.48)), fill=(200, 20, 30) if hl else INK, anchor="mm")
    return im


def sticker2(s, size, bgc=YEL, fg=INK):
    el = text_el(s, F("anton", size), fg, 0); p = panel(el.width + 60, el.height + 30, bgc + (255,), 10, (0, 0, 0, 0))
    p.alpha_composite(el, (30, 15)); return p


def s0(img, t, T):  # gancho: folhinha virando 21 -> 31, contador 10 DIAS, foto do Neymar, carimbo
    tz = 0.8; tn = wt(0, "neymar", 1.3) - 0.1; tr = wt(0, "renovou", 2.0) - 0.12
    a = int(80 + 70 * abs(math.sin(t * 9)))
    ImageDraw.Draw(img).rectangle((0, 0, W - 1, H - 1), outline=(255, 40, 40, a), width=24)
    day = 21 + min(10, int(t / 0.08))
    zs = 1.0 + (0.18 * max(0, 1 - (t - tz) / 0.18) if t > tz else 0.0)
    if t < tn:
        paste(img, calpage(520, str(day), "DEZ", hl=day == 31), cx + shake(t, tz, 14), 820, 1, zs, -3)
        paste(img, big("FALTAM 10 DIAS", 150, YEL, 14), cx, 1300, 1, 1.0 + 0.15 * max(0, 1 - t * 4), 2)
        pop(img, logo("SAN", 170), cx + 330, 470, t, -0.3, 0.2, 8)
        pop(img, chip("CONTRATO ATÉ 31/12", 50, WHITE, FR), cx - 120, 470, t, -0.25, 0.2, -3)
    else:
        flash(img, t, tn, (255, 255, 255), 170)
        pop(img, card(560, t > tr), cx, 900, t, tn, 0.2, -2)
        pop(img, calpage(230, "31", "DEZ", hl=True), 190, 450, t, tn, 0.2, -8)
        pop(img, logo("SAN", 160), W - 180, 440, t, tn + 0.05, 0.2, 8)
        credit(img, 1440)
    flash(img, t, tz, (255, 255, 255), 190)
    if t > tr: pop(img, stamp("NÃO RENOVOU", 100, RED), cx + shake(t, tr, 20, 0.3), 1260, t, tr, 0.18, -8)


def s1(img, t, T):  # "não renovei ainda. É com o presidente e com o CEO"
    tp = wt(1, "presidente", 2.2) - 0.12; tc = wt(1, "ceo", 2.9) - 0.12
    pop(img, face(300), 230, 420, t, 0.0, 0.22, -4)
    pop(img, chip("NEYMAR • 20/12", 52, WHITE, INK), 640, 380, t, 0.05, 0.2, 2)
    pop(img, chip("JOGO DO INSTITUTO COUTINHO", 36, INK, WHITE), 640, 465, t, 0.12, 0.2, -2)
    pop(img, quote("Tô de férias ainda, não renovei meu contrato ainda.", "NEYMAR", 940), cx, 800, t, 0.1, 0.25, -1)
    if t > tp:
        pop(img, panel(400, 160, (30, 30, 36, 255), 26, (255, 255, 255, 120)), cx - 230, 1200, t, tp, 0.2, -3)
        pop(img, big("PRESIDENTE", 74, WHITE, 6), cx - 230, 1195, t, tp, 0.2, -3)
    if t > tc:
        pop(img, panel(400, 160, (230, 230, 235, 255), 26, (0, 0, 0, 120)), cx + 230, 1200, t, tc, 0.2, 3)
        pop(img, big("CEO", 96, INK, 0), cx + 230, 1195, t, tc, 0.2, 3)
    credit(img, 590, 330)


def s2(img, t, T):  # "E o CEO do Santos é o pai dele!"
    tp = wt(2, "pai", 1.3) - 0.12
    pop(img, logo("SAN", 230), cx, 420, t, 0.0, 0.2, -4)
    pop(img, big("CEO DO SANTOS", 130, WHITE, 12), cx, 650, t, 0.05, 0.2, 2)
    paste(img, face(380), cx, 990, 1, 1.0 + 0.04 * math.sin(t * 7))
    if t > tp:
        flash(img, t, tp, (255, 230, 80), 150)
        pop(img, sticker2("= O PAI DELE", 110), cx + shake(t, tp, 16), 1300, t, tp, 0.2, -5)
        emo(img, "olhos", 900, 1150, t, tp + 0.05, 160)
    credit(img, 1440)


def s3(img, t, T):  # recado
    tn = wt(3, "nada", 1.4) - 0.12; te = wt(3, "embora", 2.8) - 0.12
    pop(img, chip("O RECADO", 70, INK, YEL), cx, 340, t, 0.0, 0.2, -3)
    pop(img, quote("Não adianta nada eu ficar e todo mundo embora.", "NEYMAR", 940), cx, 640, t, 0.05, 0.25, 1)
    names = ["ARTHUR", "COUTINHO", "CEBOLINHA", "GABIGOL"]
    for k, n in enumerate(names):
        tk = te - 0.5 + 0.12 * k
        if t > tk:
            x = cx + (-230 if k % 2 == 0 else 230); y = 950 + (k // 2) * 120
            gone = t > te
            pop(img, chip(n, 54, WHITE if gone else INK, (90, 90, 96) if gone else WHITE), x + (520 * clamp((t - te) / 0.6) * (1 if k % 2 else -1) if gone else 0), y, t, tk, 0.2, (-4, 3, -3, 4)[k])
    if t > te: pop(img, big("TODO MUNDO EMBORA?", 100, (255, 90, 90), 10), cx, 1330, t, te, 0.2, -2)
    pop(img, face(200), 180, 330, t, 0.1, 0.2, -5)
    paste(img, text_el("Fontes: TV SIM Brasil e Revista Oeste/UOL (20–21/12)", font("sb", 24), (230, 230, 230), 3), cx, 1660, 0.85)


def s4(img, t, T):  # CTA SIM / NÃO
    ts = wt(4, "sim", 2.7) - 0.12; tnao = wt(4, "nao", 3.0) - 0.12; tc = wt(4, "comenta", 2.3) - 0.1
    pop(img, chip("LIBERTADORES 2027 • 16/02", 46, INK, YEL), cx, 330, t, 0.0, 0.2, -2)
    pop(img, face(360), cx, 600, t, 0.05, 0.22)
    pop(img, logo("SAN", 150), cx + 210, 740, t, 0.15, 0.2, 8)
    pop(img, big("FICA EM 2027?", 140, WHITE, 12), cx, 920, t, 0.2, 0.2, -2)
    if t > tc:
        pop(img, panel(400, 180, (22, 150, 74, 255), 30, (0, 0, 0, 0)), cx - 230, 1190, t, min(ts, tc + 0.15), 0.2, -4)
        pop(img, big("SIM", 120, WHITE, 8), cx - 230, 1185, t, min(ts, tc + 0.15), 0.2, -4)
        pop(img, panel(400, 180, (210, 24, 34, 255), 30, (0, 0, 0, 0)), cx + 230, 1190, t, min(tnao, tc + 0.3), 0.2, 4)
        pop(img, big("NÃO", 120, WHITE, 8), cx + 230, 1185, t, min(tnao, tc + 0.3), 0.2, 4)
        p = panel(640, 110, (250, 250, 252, 255), 55, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((40, 55), "Comenta aqui...", font=font("bd", 46), fill=(110, 110, 120), anchor="lm")
        pop(img, p, cx, 1390, t, tc + 0.2, 0.2); emo(img, "pensando", 930, 1290, t, tc + 0.3, 120)
    credit(img, 1490)


SC = [s0, s1, s2, s3, s4]
PAL = ["blk", "vs", "blk", "vs", "blk"]
MUS = os.environ.get("MUS", "Rollin_at_5")
S = Short("/home/claude/n21", NEWS, SC, "SANTOS • NEYMAR 2027", PAL, MUS, float(os.environ.get("MOFF", "0")))

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = [a for a, _ in S.segs]
    def at(i, w, d): return sg[i] + wt(i, w, d)
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.0, 0.3)] + [("tecla", 0.08 * k, 0.12) for k in range(10)] + [
          ("glitch_1", 0.78, 0.45), ("tambor_impacto", 0.8, 0.35), ("pop_1", at(0, "neymar", 1.3) - 0.1, 0.3),
          ("carimbo", at(0, "renovou", 2.0) - 0.12, 0.45), ("buzzer", at(0, "renovou", 2.0) - 0.08, 0.14),
          ("swish_1", sg[1] + 0.1, 0.2), ("pop_1", at(1, "presidente", 2.2) - 0.12, 0.25), ("pop_1", at(1, "ceo", 2.9) - 0.12, 0.25),
          ("riser", at(2, "pai", 1.3) - 0.12 - _SE.pico("riser"), 0.12), ("tambor_impacto", at(2, "pai", 1.3) - 0.12, 0.45), ("ding", at(2, "pai", 1.3) - 0.05, 0.2),
          ("swish_1", sg[3] + 0.05, 0.2), ("tambor_impacto", at(3, "nada", 1.4) - 0.12, 0.3)] + \
         [("whoosh_3", at(3, "embora", 2.8) - 0.12, 0.25), ("torcida_aww", at(3, "embora", 2.8) - 0.1, 0.1)] + [
          ("whoosh_boom", sg[4] - _SE.pico("whoosh_boom"), 0.3), ("pop_1", sg[4] + 0.05, 0.25),
          ("ding", at(4, "sim", 2.7) - 0.12, 0.3), ("buzzer", at(4, "nao", 3.0) - 0.12, 0.2), ("digitando", at(4, "comenta", 2.3) + 0.1, 0.25)]
    ev += [("whoosh_boom", 1.17 - _SE.pico("whoosh_boom"), 0.45), ("tambor_impacto", 1.17, 0.4), ("pop_1", 7.70, 0.35), ("tambor_impacto", 7.70, 0.3)]
    ev += [("pop_1", a, 0.3) for a, _ in S.segs[1:]] + [("tambor_impacto", a, 0.2) for a, _ in S.segs[1:]]
    main(S, extra=ev)
