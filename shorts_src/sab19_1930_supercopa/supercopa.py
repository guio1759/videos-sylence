"""SÁB 19/12 19:30 — notícia com debate de torcida sobre DUAS pessoas: Supercopa (24/01, Mané Garrincha) já tem 2 desfalques.
Jorginho (Flamengo): 4 meses de suspensão da Conmebol por diurético em exame antes da semi da Libertadores (Placar 16/12 22:45 + Terra 17/12 09:19).
Vitor Roque (Palmeiras): 1 jogo pelo STJD, expulso (VAR, braço no rosto de Krovinovic) na final da Copa do Brasil, 2x1 no Grêmio
(Lance 16/12 + Lance 17/12 + O Liberal/Midiamax 16/12). Supercopa 24/01 no Mané Garrincha: Revista Oeste + Lance.
Fotos: Commons (Jorginho, 2021 (cropped) — Vyacheslav Yevdokimov CC BY-SA 3.0; Vitor-Roque-Palmeiras-Jacuipense-abr26-2 — NullReason CC BY-SA 4.0).
Visual: 1º frame = taça + duelo de escudos FLA x PAL partido ao meio (novo, nunca usado), tranco em 0,8 s (racha + flash);
DOPING carimbado na foto; calendário DEZ→ABR; cartão vermelho voando; tela dividida vermelha/verde no CTA."""
import sys, os, json, functools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3/sab28b")
from extra import *
sys.modules.pop("scripts", None); sys.path.insert(0, HERE)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
from fonts import F
import gfx as _G
_G.PALETTE["fla"] = ((150, 16, 22), (14, 4, 6))
_G.PALETTE["pal"] = ((18, 112, 62), (4, 30, 16))
_G.PALETTE["blk"] = ((28, 28, 34), (6, 6, 8))
_G._grad.cache_clear()
YEL = (255, 222, 40); PG = (22, 140, 74); FR = (200, 20, 30)
IMG = "/home/claude/fotos19/"
CRED = json.load(open(IMG + "creditos.json"))
FOC = {"jorginho": (0.42, 0.14, 0.36), "roque": (0.48, 0.13, 0.34)}


def cred(k):
    v = CRED.get(k); return f"Foto: {v[2]} / Wikimedia Commons, {v[1]}" if v else ""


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


@functools.lru_cache(16)
def face(key, sz, ring=(255, 255, 255), grey=False):
    im = Image.open(IMG + key + ".jpg").convert("RGB"); w, h = im.size; fx, fy, fs = FOC[key]; s = int(fs * max(w, h)); s = min(s, w, h)
    x0 = int(min(max(0, fx * w - s / 2), w - s)); y0 = int(min(max(0, fy * h - s / 2), h - s))
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((sz, sz), Image.LANCZOS)
    if grey: im = im.convert("L").convert("RGB")
    m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).ellipse((0, 0, sz - 1, sz - 1), fill=255)
    o = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    ImageDraw.Draw(o).ellipse((0, 0, sz - 1, sz - 1), outline=ring, width=12); return o


def credit(img, k, y, x=None):
    el = text_el(cred(k), font("sb", 24), (235, 235, 235), 3); hw = el.width * 0.45 + 75
    x = cx if x is None else min(max(x, hw), W - hw); paste(img, el, x, y, 0.9)


def xmark(sz, col=(255, 40, 40)):
    sz = int(sz); im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im); w = int(sz * 0.16)
    d.line((sz * 0.1, sz * 0.1, sz * 0.9, sz * 0.9), fill=INK, width=w + 12); d.line((sz * 0.9, sz * 0.1, sz * 0.1, sz * 0.9), fill=INK, width=w + 12)
    d.line((sz * 0.1, sz * 0.1, sz * 0.9, sz * 0.9), fill=col, width=w); d.line((sz * 0.9, sz * 0.1, sz * 0.1, sz * 0.9), fill=col, width=w); return im


def redcard(h):
    h = int(h); w = int(h * 0.7); im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((14, 14, w + 14, h + 14), 22, fill=(0, 0, 0, 120)); d.rounded_rectangle((0, 0, w, h), 22, fill=(230, 20, 30), outline=WHITE, width=8); return im


def calpage(w, mon, col=(230, 20, 30)):
    w = int(w); h = int(w * 1.05); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 26, fill=(248, 246, 240), outline=INK, width=7)
    d.rounded_rectangle((0, 0, w, h * 0.3), 26, fill=col); d.rectangle((0, h * 0.18, w, h * 0.3), fill=col)
    d.text((w / 2, h * 0.15), mon, font=F("anton", int(h * 0.2)), fill=WHITE, anchor="mm")
    for k in range(3):
        for j in range(4): d.rounded_rectangle((w * (0.1 + j * 0.21), h * (0.4 + k * 0.18), w * (0.26 + j * 0.21), h * (0.52 + k * 0.18)), 6, fill=(205, 200, 190))
    return im


def s0(img, t, T):  # gancho: taça + FLA x PAL; racha no FLA, "DOPING" carimbado
    tf = wt(0, "flamengo", 1.6) - 0.12; tt = wt(0, "titular", 2.5) - 0.12; td = wt(0, "doping", 3.0) - 0.1
    tz = 0.8  # tranco visual antes de 1,5 s
    img.alpha_composite(rays(W, H, cx, 760, T, (255, 210, 90), 16, 45))
    paste(img, trophy(330), cx, 700, 1, 1.0 + 0.25 * max(0, 1 - t * 4))
    paste(img, big("SUPERCOPA", 190, YEL, 14), cx, 360, 1, 1.0 + 0.18 * max(0, 1 - t * 3), -2)
    pop(img, chip("NEM COMEÇOU", 62, INK, WHITE), cx, 520, t, 0.25, 0.18, 3)
    a = int(90 + 80 * abs(math.sin(t * 9)))
    ImageDraw.Draw(img).rectangle((0, 0, W - 1, H - 1), outline=(255, 40, 40, a), width=26)
    emo(img, "sirene", 900, 560, t, -0.3, 130)
    if t < tf:
        paste(img, logo("FLA", 250), cx - 330 + shake(t, tz, 20), 980, 1, 1.0 + 0.15 * back(min(1, t / 0.2)))
        paste(img, logo("PAL", 250), cx + 330 - shake(t, tz, 20), 980, 1, 1.0 + 0.15 * back(min(1, t / 0.2)))
        paste(img, big("x", 140, WHITE), cx, 990, 1, 1.0)
        flash(img, t, tz, (255, 40, 40), 190)
    else:
        img.alpha_composite(Image.new("RGBA", (W, H), (140, 0, 0, 90)))
        flash(img, t, tf, (255, 60, 60), 170)
        if t < tt: pop(img, logo("FLA", 330), cx + shake(t, tf, 18), 1080, t, tf, 0.2, -4)
        else:
            pop(img, face("jorginho", 520, (200, 20, 30)), cx, 1100, t, tt, 0.2, 0)
            paste(img, logo("FLA", 170), cx - 250, 1330, 1, 1.0, -8)
            credit(img, "jorginho", 1400)
            pop(img, chip("TITULAR", 60, WHITE, FR), cx + 220, 860, t, tt + 0.05, 0.2, 5)
        if t > td:
            pop(img, stamp("DOPING", 150, RED), cx + shake(t, td, 22, 0.3), 1120, t, td, 0.18, -10)


def s1(img, t, T):  # 4 meses de gancho, diurético, exame da Libertadores
    tq = wt(1, "quatro", 0.6) - 0.15; td = wt(1, "diuretico", 2.0) - 0.15; te = wt(1, "exame", 2.6) - 0.15
    pop(img, face("jorginho", 300, (200, 20, 30)), 230, 420, t, 0.0, 0.2, -4)
    credit(img, "jorginho", 600, 330)
    pop(img, chip("JORGINHO • 34 ANOS", 52, WHITE, INK), 650, 380, t, 0.05, 0.2, 2)
    if t > tq:
        u = clamp((t - tq) / 0.45); n = max(1, int(round(4 * ease(u))))
        paste(img, big(f"{n} MESES", 250, YEL, 16), cx + shake(t, tq + 0.45, 16), 820, 1, 1.0 + (0.12 if 0.45 < t - tq < 0.6 else 0))
        pop(img, chip("DE GANCHO", 64, INK, WHITE), cx, 1000, t, tq + 0.2, 0.2, -3)
    if t > td:
        for k, m in enumerate(["DEZ", "JAN", "FEV", "MAR", "ABR"]):
            if t > td + 0.12 * k: pop(img, calpage(150, m, (40, 170, 90) if m == "ABR" else (200, 20, 30)), 170 + k * 185, 1240, t, td + 0.12 * k, 0.15, -4 + 2 * k)
    if t > te: pop(img, chip("💊 DIURÉTICO • EXAME DA LIBERTADORES".replace("💊 ", ""), 44, INK, YEL), cx, 1420 - 30, t, te, 0.2, 2)


def s2(img, t, T):  # mas o Palmeiras também: Vitor Roque suspenso
    tr = wt(2, "vitor", 1.9) - 0.15; ts = wt(2, "suspenso", 2.6) - 0.12; tx = wt(2, "expulsao", 3.3) - 0.12
    pop(img, big("MAS O PALMEIRAS", 140, WHITE, 12), cx, 380, t, 0.0, 0.2, -2)
    pop(img, big("TAMBÉM!", 170, (90, 255, 140), 14), cx, 540, t, wt(2, "tambem", 0.6) - 0.1, 0.2, 3)
    if t < tr: pop(img, logo("PAL", 330), cx, 960, t, 0.1, 0.22, 4)
    else:
        pop(img, face("roque", 500, (40, 200, 100)), cx, 960, t, tr, 0.22)
        credit(img, "roque", 1235)
        pop(img, chip("VITOR ROQUE", 64, WHITE, PG), cx, 700, t, tr + 0.05, 0.2, -3)
    if t > tx:
        u = clamp((t - tx) / 0.3); paste(img, redcard(260), cx + 330 - 260 * (1 - ease(u)), 1040 - 200 * (1 - ease(u)), 1, 1.0, -14 + 20 * (1 - u))
        pop(img, chip("EXPULSO NA FINAL DA COPA DO BRASIL", 44, INK, WHITE), cx, 1330, t, tx + 0.1, 0.2, 2)
    if t > ts: pop(img, stamp("SUSPENSO", 120, RED), cx - 150 + shake(t, ts, 16, 0.3), 1110, t, ts, 0.18, -8)


def s3(img, t, T):  # CTA: tela dividida
    img.paste(Image.new("RGBA", (W, H // 2 - 40), (120, 10, 18, 255)), (0, 0))
    img.paste(Image.new("RGBA", (W, H - (H // 2 - 40)), (10, 80, 44, 255)), (0, H // 2 - 40))
    tq = wt(3, "quem", 2.0) - 0.15; tf = wt(3, "flamengo", 3.0) - 0.15; tp = wt(3, "palmeiras", 4.4) - 0.15; tc = wt(3, "comenta", 5.6) - 0.1
    pop(img, chip("24/01 • MANÉ GARRINCHA", 50, INK, YEL), cx, 260, t, 0.0, 0.2, -2)
    pop(img, face("jorginho", 330, (255, 255, 255), t > tp), 260, 560, t, min(tf, 0.15), 0.2, -4)
    pop(img, logo("FLA", 150), 470, 680, t, min(tf, 0.15) + 0.05, 0.2, 6)
    pop(img, big("SEM JORGINHO", 104, WHITE, 10), 700, 470, t, tf, 0.2, 2)
    pop(img, face("roque", 330, (255, 255, 255), t > tf and t < tp), W - 260, 1120, t, min(tp, 0.25), 0.2, 4)
    pop(img, logo("PAL", 150), W - 470, 1240, t, min(tp, 0.25) + 0.05, 0.2, -6)
    pop(img, big("SEM V. ROQUE", 104, WHITE, 10), 380, 1060, t, tp, 0.2, -2)
    if t > tq:
        paste(img, chip("QUEM PERDE MAIS?", 76, INK, YEL), cx + shake(t, tq, 10, 0.2), H // 2 - 40, 1, 1.0 + 0.04 * math.sin(t * 8), -3)
    credit(img, "jorginho", 760, 330); credit(img, "roque", 1320, W - 330)
    if t > tc:
        p = panel(760, 120, (250, 250, 252, 255), 60, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.text((40, 60), "Comenta", font=font("bd", 50), fill=(90, 90, 100), anchor="lm")
        d.rounded_rectangle((300, 18, 510, 102), 42, fill=FR); d.text((405, 60), "FLA", font=F("anton", 56), fill=WHITE, anchor="mm")
        d.rounded_rectangle((530, 18, 740, 102), 42, fill=PG); d.text((635, 60), "PAL", font=F("anton", 56), fill=WHITE, anchor="mm")
        pop(img, p, cx, 1405, t, tc, 0.22)
        emo(img, "pensando", 940, 1420 - 130, t, tc + 0.1, 120)


SC = [s0, s1, s2, s3]
PAL = ["blk", "fla", "pal", "blk"]
MUS = os.environ.get("MUS", "Hustle")
S = Short("/home/claude/s19w", NEWS, SC, "SUPERCOPA • 2 DESFALQUES", PAL, MUS, float(os.environ.get("MOFF", "0")))

if __name__ == "__main__":
    import sfx_encaixe as _SE
    sg = [a for a, _ in S.segs]
    def at(i, w, d): return sg[i] + wt(i, w, d)
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.0, 0.3), ("pop_1", 0.25, 0.2), ("glitch_1", 0.74, 0.5), ("whoosh_grave", 0.72, 0.4), ("tambor_impacto", 0.8, 0.3),
          ("tambor_impacto", at(0, "flamengo", 1.6) - 0.12, 0.35), ("pop_1", at(0, "titular", 2.5) - 0.12, 0.25),
          ("carimbo", at(0, "doping", 3.0) - 0.1, 0.45), ("buzzer", at(0, "doping", 3.0) - 0.05, 0.16),
          ("pop_1", sg[1] + 0.02, 0.22), ("tecla", at(1, "quatro", 0.6) - 0.15, 0.25), ("tambor_impacto", at(1, "quatro", 0.6) + 0.3, 0.35)] + \
         [("swish_1", at(1, "diuretico", 2.0) - 0.15 + 0.12 * k, 0.16) for k in range(5)] + [
          ("ding", at(1, "exame", 2.6) - 0.15, 0.22),
          ("whoosh_2", sg[2] - 0.05, 0.25), ("whoosh_boom", sg[2] - _SE.pico("whoosh_boom"), 0.35), ("tambor_impacto", sg[2] - 0.02, 0.55), ("pop_1", sg[2], 0.4), ("tambor_impacto", at(2, "tambem", 0.6) - 0.1, 0.32), ("pop_1", at(2, "vitor", 1.9) - 0.15, 0.25),
          ("carimbo", at(2, "suspenso", 2.6) - 0.12, 0.4), ("apito_juiz", at(2, "expulsao", 3.3) - 0.12, 0.25),
          ("whoosh_boom", sg[3] - _SE.pico("whoosh_boom"), 0.4), ("tambor_impacto", sg[3] - 0.02, 0.55), ("pop_1", sg[3], 0.4), ("pop_1", at(3, "flamengo", 3.0) - 0.15, 0.22), ("pop_1", at(3, "palmeiras", 4.4) - 0.15, 0.22),
          ("riser", at(3, "quem", 2.0) - 0.15 - _SE.pico("riser"), 0.12), ("tambor_impacto", at(3, "quem", 2.0) - 0.15, 0.35), ("digitando", at(3, "comenta", 5.6) - 0.1, 0.25)]
    main(S, extra=ev)
