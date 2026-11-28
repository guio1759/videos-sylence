from extra import *
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common")
import fotofx as FX, fotos_cc, emoji
from fonts import F
from scripts import ZUB
from PIL import ImageOps, ImageEnhance
FP = "/home/claude/videos-sylence/assets/fotos_cc/"
ABEL = FP + "abel/cc_e1b75bde.jpg"; ABEL2 = FP + "abel/cc_e4571f8d.jpg"
ZP = FP + "zubeldia/cc_f65d5962.jpg"; PAN = FP + "est/cc_a8e55cb3.jpg"
CR = {p: fotos_cc.credito(p) for p in (ABEL, ABEL2, ZP, PAN)}
GOLD = (255, 205, 60)
def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d
def dur(i): return S.segs[i][1] - S.segs[i][0] + 0.1
def big(s, size, col=WHITE, f="anton", st=10): return text_el(s, F(f, size), col, st)
def sepia(img):
    g = ImageOps.grayscale(img.convert("RGB")); s = ImageOps.colorize(g, (40, 28, 15), (240, 220, 180)).convert("RGBA"); s.putalpha(img.getchannel("A")); return s
@functools.lru_cache(4)
def silhouette(h):
    p = person(h, (25, 25, 30)); out = Image.new("RGBA", (p.width + 24, p.height + 24), (0, 0, 0, 0))
    a = Image.new("L", out.size, 0); a.paste(p.getchannel("A"), (12, 12)); glow = Image.new("RGBA", out.size, (230, 60, 60, 0)); glow.putalpha(a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6)))
    out.alpha_composite(glow); out.alpha_composite(p, (12, 12)); return out
@functools.lru_cache(8)
def pol(path, w, rot): return FX.polaroid(path, w, rot)
def emo(img, name, x, y, t, t0, sz=170):
    if t >= t0: paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))
def cups(img, years, y, t, t0s, h=190, hl=None):
    n = len(years); gap = 250
    for k, (yr, t0) in enumerate(zip(years, t0s)):
        x = cx + (k - (n - 1) / 2) * gap
        pop(img, trophy(h, GOLD), x, y, t, t0, 0.25, (-5, 5)[k % 2])
        pop(img, chip(yr, 46, INK, AMB if hl == k else WHITE), x, y + h * 0.72, t, t0 + 0.1, 0.25)

def s0(img, t, T):
    # frame 1: Abel (foto) x silhueta misteriosa com "?" — texto do gancho já na tela
    sc = 1.0 + 0.05 * math.sin(min(t, 0.4) * 8)
    paste(img, pol(ABEL, 430, -6), 290, 800, 1, sc)
    paste(img, txt("=", 170, AMB), cx, 800, 1, sc)
    if t < wt(0, "derrotou") - 0.1:
        paste(img, silhouette(560), 800, 820, 1, sc); paste(img, big("?", 260, (230, 60, 60)), 800, 760, 1, sc)
    else:
        u = t - (wt(0, "derrotou") - 0.1)
        paste(img, sepia(silhouette(560)), 800, 820, 1, 1.0 + 0.08 * (1 - min(1, u / 0.2)))
        pop(img, stamp("CARRASCO DE 1968", 56, RED), 760, 1120, u, 0.0, 0.2, 5); pop(img, logo("EST", 120), 800, 900, u, 0.05)
        if u < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(170 * (1 - u / 0.12)))))
    paste(img, big("ABEL IGUALOU", 150, WHITE), cx, 380, 1, sc, -3)
    FX.credit(img, CR[ABEL])
def s1(img, t, T):
    img.alpha_composite(sepia(Image.new("RGBA", (W, H), (60, 45, 30, 255))))
    pop(img, pol(ZP, 760, 4), cx, 640, t, 0.0, 0.3)
    pop(img, big("OSVALDO ZUBELDÍA", 112, AMB), cx, 1030, t, 0.15, 0.25, -2)
    pop(img, logo("EST", 150), 170, 330, t, wt(1, "estudiantes") - 0.2)
    tt = wt(1, "tricampeão") - 0.25
    cups(img, ["1968", "1969", "1970"], 1180, t, [tt, tt + 0.15, tt + 0.3], 150)
    FX.credit(img, CR[ZP])
def s2(img, t, T):
    pan = FX.pan_wide(FX.load(PAN), t, dur(2) + 0.5, 0.2, 0.6, 1.0)
    img.alpha_composite(sepia(pan)); img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90)))
    pop(img, big("1968", 230, (240, 220, 180)), cx, 470, t, 0.0, 0.25, -3)
    pop(img, logo("EST", 200), 300, 800, t, 0.25, 0.3, -4); pop(img, txt("x", 100, WHITE), cx, 800, t, 0.3); pop(img, logo("PAL", 200), 780, 800, t, 0.35, 0.3, 4)
    pop(img, stamp("TAÇA PERDIDA", 100, RED), cx, 1060, t, wt(2, "taça") - 0.2, 0.2, -6)
    pop(img, chip("ESTÁDIO CENTENÁRIO • MONTEVIDÉU", 46, INK, WHITE), cx, 1250, t, wt(2, "centenário") - 0.3)
    FX.credit(img, CR[PAN])
def s3(img, t, T):
    tc = wt(3, "abel") - 0.2
    if t < tc:  # sépia -> cor voltando (virada)
        pan = FX.pan_wide(FX.load(PAN), t, dur(3), 0.6, 0.9, 1.0); img.alpha_composite(pan)
        k = min(1, t / max(0.3, tc)); img.alpha_composite(Image.blend(sepia(pan), pan, k)); img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 80)))
        pop(img, chip("58 ANOS DEPOIS", 78, INK, AMB), cx, 520, t, 0.0, 0.25, -3)
        pop(img, big("MESMO ESTÁDIO", 120, WHITE), cx, 760, t, wt(3, "mesmo") - 0.2)
        FX.credit(img, CR[PAN])
    else:
        u = t - tc
        img.alpha_composite(FX.pop3d(ABEL2, u, dur(3) - tc, (0.5, 0.35), h=1150, y=1350, delay=0.0))
        img.alpha_composite(rays(W, H, cx, 700, T, (255, 220, 120), 14, 40))
        pop(img, scorebox("PAL", "EST", 1, 0, 110), cx, 380, u, 0.1)
        tt = wt(3, "terceiro") - tc - 0.25
        cups(img, ["2020", "2021", "2026"], 640, u, [tt, tt + 0.12, tt + 0.24], 170, hl=2)
        if u > tt + 0.3: img.alpha_composite(confetti(W, H, u - tt))
        FX.credit(img, CR[ABEL2])
def row(rank, name, n, col, w=940):
    h = 150; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 26, fill=(15, 18, 26, 235), outline=col, width=6)
    d.text((70, h / 2), f"{rank}º", font=F("anton", 90), fill=col, anchor="mm")
    d.text((140, h / 2), name, font=F("anton", 70), fill=WHITE, anchor="lm")
    for k in range(n): im.alpha_composite(trophy(105, GOLD), (int(w - 80 - k * 80 - 45), int(h / 2 - 58)))
    return im
def s4(img, t, T):
    pop(img, chip("MAIS LIBERTADORES COMO TÉCNICO", 52, INK, WHITE), cx, 380, t, 0.0)
    tb = wt(4, "carlos") - 0.25
    pop(img, row(2, "ZUBELDÍA", 3, (200, 200, 200)), cx, 900, t, 0.25)
    pop(img, row(2, "ABEL FERREIRA", 3, GREEN), cx, 1070, t, 0.4)
    if t < tb:
        pop(img, big("SÓ 1 NA FRENTE", 120, AMB), cx, 620, t, wt(4, "só") - 0.1, 0.25, -3)
    else:
        u = t - tb
        pop(img, row(1, "CARLOS BIANCHI", 4, GOLD), cx, 640, u, 0.0, 0.3, -2)
        pop(img, logo("BOC", 120), 960, 500, u, 0.3)
def s5(img, t, T):
    img.alpha_composite(rays(W, H, cx, 800, T, (150, 255, 170), 14, 40))
    pop(img, big("ABEL CHEGA", 150, WHITE), cx, 520, t, 0.0)
    pop(img, big("NO 4º?", 200, GOLD), cx, 720, t, 0.15, 0.25, -3)
    pop(img, chip("SIM", 110, INK, GREEN), 320, 1050, t, wt(5, "sim") - 0.15, 0.25, -5)
    pop(img, chip("NÃO", 110, WHITE, RED), 760, 1050, t, wt(5, "não") - 0.15, 0.25, 5)

S = Short("/home/claude/dom29b/v", ZUB, [s0, s1, s2, s3, s4, s5], "PALMEIRAS TETRA", ["night", "dark", "dark", "green", "night", "green"], "Five_Armies", 0)
def at(i, w): return S.segs[i][0] + wt(i, w)
EV = [("tambor_impacto", at(0, "derrotou") - 0.05, 0.4), ("whoosh_boom", 0.0, 0.25),
      ("camera_click", S.segs[1][0] + 0.05, 0.25), ("tambor_impacto", at(2, "taça") - 0.1, 0.3),
      ("torcida_comemora", at(3, "terceiro") - 0.2, 0.3), ("torcida_aww", S.segs[2][0] + 0.2, 0.15),
      ("riser", at(4, "carlos") - 1.6, 0.22), ("tambor_impacto", at(4, "carlos") - 0.1, 0.35), ("ding", at(1, "tricampeão") - 0.2, 0.25), ("ding", at(3, "terceiro") - 0.2, 0.25), ("buzzer", at(2, "taça") - 0.1, 0.12), ("apito_curto", S.segs[5][0], 0.2)]
if __name__ == "__main__":
    main(S, extra=EV)
