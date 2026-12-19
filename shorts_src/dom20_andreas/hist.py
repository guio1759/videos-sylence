"""DOM 20/12 12:30 — História que ninguém conta: Andreas Pereira, do vilão do Flamengo ao tetra no MESMO Centenário.
Fatos (2 fontes cada):
- 27/11/2021, Centenário (Montevidéu): Palmeiras 2x1 Flamengo na prorrogação; Andreas erra o domínio na saída de bola e Deyverson faz o gol do título
  (Trivela "herói tão improvável…"; Lance "Falha de Andreas…"; Goal EN; Wikipedia "2021 Copa Libertadores Final": Centenário, Deyverson melhor em campo).
- Depois: volta à Europa (Man United → Fulham, 2022); foto CC0 de 2024 com agasalho do Fulham.
- Ago/2025 chega ao Palmeiras (Goal BR); 29/11/2025 final em Lima: Flamengo 1x0 Palmeiras (Danilo 67'), Andreas de verde (Mozzart Sport; Goal BR; CBF).
- O Flamengo provoca relembrando o erro de 2021 (Goal BR 29/11/2025; Bola na Rede "Flamengo provoca Andreas Pereira…").
- 28/11/2026, Centenário: Palmeiras 1x0 Estudiantes (Sosa 6' 2ºT), tetra; Andreas entrou no lugar de Arias (Gazeta Esportiva; Antenados/Players' Tribune).
  Frase: "Ser campeão da Libertadores neste estádio, para mim, é muito marcante." (Antenados no Futebol).
- Supercopa Palmeiras x Flamengo 24/01/2027, Mané Garrincha (Revista Oeste; Lance).
Gancho atual: Supercopa PAL x FLA e o short das 19:30 de 19/12 (desfalques). Modelo: dom13_copa_rio (sépia → cor volta no clímax)."""
import sys, os, json, functools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3/sab28b")
from extra import *
from PIL import ImageOps
sys.modules.pop("scripts", None); sys.path.insert(0, HERE)
from scripts import HIST
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji, fotofx
from fonts import F
import gfx as _G
_G.PALETTE["fla"] = ((120, 14, 20), (12, 4, 6))
_G.PALETTE["pal"] = ((18, 112, 62), (4, 30, 16))
_G._grad.cache_clear()
D = "/home/claude/fotos19/"
CR = json.load(open(D + "creditos.json"))
YEL = (255, 222, 40); PG = (90, 230, 130); FR = (200, 20, 30)


def cr(k):
    v = CR.get(k); return f"Foto: {v[2]} / Wikimedia Commons, {v[1]}" if v else ""


def wt(i, w, d=0.5, nth=0):
    k = 0
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)):
            if k == nth: return c["t0"] - S.segs[i][0]
            k += 1
    return d


def big(s, size, col=WHITE, st=12, fn="anton"): return text_el(s, F(fn, size), col, st)
def emo(img, name, x, y, t, t0, sz=170):
    if t >= t0: paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))
def flash(img, t, t0, a=220, d=0.18, col=(255, 255, 255)):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))
def sepia(img, k=1.0):
    if k <= 0: return
    g = ImageOps.grayscale(img.convert("RGB")); s = ImageOps.colorize(g, (30, 20, 10), (245, 225, 185)).convert("RGBA")
    img.paste(Image.blend(img, s, min(1, k)) if k < 1 else s)
def grain(img, T, a=22):
    rng = np.random.default_rng(int(T * 30)); n = rng.integers(0, a, (H // 4, W // 4), dtype=np.uint8)
    m = Image.fromarray(n, "L").resize((W, H)); img.alpha_composite(Image.merge("RGBA", (m, m, m, m)))
@functools.lru_cache(8)
def photo(k, w, rot=0): return fotofx.polaroid(Image.open(D + k + ".jpg").convert("RGBA"), w, rot)
def credit(img, k, y=H - 110): fotofx.credit(img, cr(k), y=y)
def fla_jersey(w):
    j = jersey("", "ANDREAS", w, (200, 20, 30)); a = j.getchannel("A"); st = Image.new("RGBA", j.size, (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    for k in range(6): d.rectangle((0, j.height * (0.3 + k * 0.12), j.width, j.height * (0.3 + k * 0.12) + j.height * 0.055), fill=(15, 15, 15, 255))
    m = Image.composite(st, Image.new("RGBA", j.size, (0, 0, 0, 0)), a); out = j.copy(); out.alpha_composite(m)
    ImageDraw.Draw(out).text((j.width / 2, j.height * 0.3), "ANDREAS", font=font("blk", int(w * 0.1)), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=INK)
    return out
def clockbox(sz, txt):
    sz = int(sz); f = F("anton", int(sz * 0.55)); w = int(f.getlength(txt) + sz * 0.8); im = Image.new("RGBA", (w, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, sz - 1), 26, fill=(15, 18, 26, 240), outline=WHITE, width=6)
    d.text((w / 2, sz / 2), txt, font=f, fill=YEL, anchor="mm"); return im


def pitch2d(w, h):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 28, fill=(28, 110, 60, 255), outline=WHITE, width=6)
    for k in range(8):
        if k % 2: d.rectangle((6, 6 + k * (h - 12) / 8, w - 6, 6 + (k + 1) * (h - 12) / 8), fill=(34, 122, 68, 255))
    lw = 5; d.line((6, h / 2, w - 6, h / 2), fill=WHITE, width=lw); d.ellipse((w / 2 - 90, h / 2 - 90, w / 2 + 90, h / 2 + 90), outline=WHITE, width=lw)
    d.rectangle((w * 0.22, 6, w * 0.78, h * 0.16), outline=WHITE, width=lw); d.rectangle((w * 0.38, 6, w * 0.62, h * 0.06), outline=WHITE, width=lw)
    d.rectangle((w * 0.42, 0, w * 0.58, 10), fill=WHITE)
    return im


def dot(col, label, r=46):
    f = font("blk", 34); tw = int(f.getlength(label)); im = Image.new("RGBA", (max(2 * r + 8, tw + 30), 2 * r + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = im.width / 2; d.ellipse((x - r, 4, x + r, 4 + 2 * r), fill=col, outline=WHITE, width=6)
    d.rounded_rectangle((x - tw / 2 - 12, 2 * r + 14, x + tw / 2 + 12, 2 * r + 58), 12, fill=INK); d.text((x, 2 * r + 36), label, font=f, fill=WHITE, anchor="mm")
    return im


# ---------------- cenas ----------------
def s0(img, t, T):  # gancho: deu a Libertadores pro Palmeiras... jogando pelo FLAMENGO
    tp = wt(0, "palmeiras", 1.4) - 0.1; tf = wt(0, "flamengo", 2.6) - 0.12
    if t < tf:
        img.alpha_composite(rays(W, H, cx, 860, T, (120, 255, 160), 16, 50))
        paste(img, trophy(380), cx, 860, 1, 1.0 + 0.2 * max(0, 1 - t * 4) + (0.12 if 0.9 <= t < 1.05 else 0))
        paste(img, big("ELE DEU A TAÇA", 150, WHITE, 14), cx, 380, 1, 1.0 + 0.15 * max(0, 1 - t * 4), -2)
        flash(img, t, 0.95, 160)
        if t > tp:
            pop(img, logo("PAL", 240), cx - 280, 1250, t, tp, 0.2, -5)
            pop(img, chip("PRO PALMEIRAS", 66, INK, PG), cx, 560, t, tp, 0.2, 3)
        paste(img, photo("andreas_pal", 330, 6), cx + 300, 1250, 1, 1.0 + 0.1 * max(0, 1 - t * 4)); credit(img, "andreas_pal")
        emo(img, "olhos", 900, 640, t, -0.3, 130)
    else:
        img.alpha_composite(Image.new("RGBA", (W, H), (150, 10, 18, 255)))
        flash(img, t, tf, 240, 0.15, (255, 255, 255))
        paste(img, fla_jersey(560), cx + shake(t, tf, 24), 940, 1, 1.0 + 0.25 * max(0, 1 - (t - tf) * 5), -4)
        paste(img, big("JOGANDO PELO", 120, WHITE, 12), cx, 380, 1, 1.0)
        pop(img, big("FLAMENGO", 210, YEL, 16), cx + shake(t, tf + 0.05, 16), 540, t, tf, 0.15, -3)
        pop(img, logo("FLA", 200), cx + 330, 1260, t, tf + 0.1, 0.2, 8)
        emo(img, "explodindo", 200, 1260, t, tf + 0.15, 150)


def s1(img, t, T):  # Montevidéu 2021, Centenário, prorrogação 1x1
    tc = wt(1, "centenario", 2.4) - 0.15; tp = wt(1, "prorrogacao", 3.2) - 0.15; tu = wt(1, "um", 4.0, 0) - 0.12
    paste(img, photo("centenario", 980, -2), cx, 820, 1, 1.0 + 0.04 * t)
    credit(img, "centenario")
    pop(img, chip("MONTEVIDÉU • 27/11/2021", 58, INK, (235, 225, 200)), cx, 330, t, 0.0, 0.22, -2)
    pop(img, chip("FINAL DA LIBERTADORES", 60, WHITE, INK), cx, 470, t, tc, 0.22, 2)
    if t > tp: pop(img, clockbox(140, "PRORROGAÇÃO"), cx, 1180, t, tp, 0.22, -2)
    if t > tu: pop(img, scorebox("PAL", "FLA", 1, 1, 120), cx, 1360, t, tu, 0.22)
    sepia(img, 0.8); grain(img, T, 16)


def s2(img, t, T):  # o erro: prancheta 2D
    te = wt(2, "erra", 0.7) - 0.1; tr = wt(2, "rouba", 2.0) - 0.15; tg = wt(2, "gol", 3.0) - 0.15
    pw, ph = 900, 1000; px, py = cx, 900
    paste(img, pitch2d(pw, ph), px, py, 1)
    X = lambda u: px - pw / 2 + u * pw; Y = lambda v: py - ph / 2 + v * ph
    a0 = (0.5, 0.42)  # Andreas recebendo
    if t < te: bx, by = 0.5, 0.42 + 0.12 * (1 - ease(clamp(t / 0.6)))
    else:
        u = ease(clamp((t - te) / 0.4)); bx, by = 0.5 + 0.12 * u, 0.42 - 0.05 * u
    dx, dy = 0.75, 0.25
    if t > tr:
        u = ease(clamp((t - tr) / 0.5)); dx, dy = 0.75 - 0.13 * u, 0.25 + 0.12 * u
        if u >= 1:
            v = ease(clamp((t - tr - 0.5) / 0.7)); dx, dy = 0.62 - 0.1 * v, 0.37 - 0.27 * v
        bx, by = dx + 0.02, dy + 0.03
    if t > tg: bx, by = 0.5, 0.02
    paste(img, dot((210, 20, 30), "ANDREAS"), X(a0[0]), Y(a0[1]) + 40, 1)
    paste(img, dot((30, 160, 80), "DEYVERSON"), X(dx), Y(dy) + 40, 1)
    ImageDraw.Draw(img).ellipse((X(bx) - 18, Y(by) - 18, X(bx) + 18, Y(by) + 18), fill=WHITE, outline=INK, width=5)
    if t > te:
        pop(img, stamp("ERRO", 120, RED), X(0.3) + shake(t, te, 16), Y(0.55), t, te, 0.2, -10)
        emo(img, "caveira", X(0.2), Y(0.72), t, te + 0.1, 130)
    if t > tg:
        flash(img, t, tg, 230)
        pop(img, big("GOL DO TÍTULO", 150, YEL, 14), cx + shake(t, tg, 18), 380, t, tg, 0.2, -3)
        pop(img, scorebox("PAL", "FLA", 2, 1, 110), cx, 1480 - 90, t, tg + 0.1, 0.2)
    else: pop(img, chip("PRORROGAÇÃO", 56, INK, YEL), cx, 360, t, 0.0, 0.2, -2)
    sepia(img, 0.55); grain(img, T, 14)


def s3(img, t, T):  # vilão do Flamengo -> Europa
    tv = wt(3, "vilao", 0.8) - 0.12; te = wt(3, "europa", 2.7) - 0.2; tb = wt(3, "embora", 2.2) - 0.15
    if t < tb:
        paste(img, fla_jersey(520), cx, 860, 1, 1.0 + 0.03 * t, 3)
        pop(img, big("O MAIOR", 130, WHITE, 12), cx, 380, t, 0.0, 0.2, -2)
        if t > tv:
            pop(img, stamp("VILÃO", 190, RED), cx + shake(t, tv, 20), 900, t, tv, 0.18, -10)
            emo(img, "bravo", 870, 1280, t, tv + 0.1, 160); emo(img, "bufando", 210, 1280, t, tv + 0.2, 150)
        sepia(img, 0.6); grain(img, T, 14)
    else:
        paste(img, photo("andreas_ful", 640, 3), cx, 860, 1, 0.98 + 0.03 * (t - tb))
        credit(img, "andreas_ful")
        pop(img, chip("DE VOLTA PRA EUROPA", 62, INK, WHITE), cx, 330, t, tb, 0.2, -2)
        pop(img, logo("MUN", 160), cx - 330, 1330, t, te, 0.2, -6); pop(img, big("→", 120, WHITE), cx, 1330, t, te + 0.08, 0.2)
        pop(img, logo("FUL", 160), cx + 330, 1330, t, te + 0.15, 0.2, 6)
        sepia(img, 0.5); grain(img, T, 12)


def s4(img, t, T):  # 4 anos depois, Palmeiras
    tb = wt(4, "brasil", 1.5) - 0.15; tc = wt(4, "camisa", 2.2) - 0.15
    pop(img, big("4 ANOS DEPOIS", 160, YEL, 14), cx, 380, t, 0.0, 0.2, -2)
    if t > tb: pop(img, chip("DE VOLTA AO BRASIL", 60, INK, WHITE), cx, 540, t, tb, 0.2, 3)
    if t > tc:
        flash(img, t, tc, 160)
        pop(img, photo("andreas_pal", 600, -3), cx, 1000, t, tc, 0.25)
        credit(img, "andreas_pal")
        pop(img, logo("PAL", 180), cx + 330, 1300, t, tc + 0.15, 0.2, 8)
        emo(img, "olhos", 220, 1300, t, tc + 0.25, 140)
        sepia(img, max(0, 0.45 - (t - tc)))
    else:
        yr = 2021 + int(4 * ease(clamp(t / 1.1)))
        paste(img, big(str(yr), 300, WHITE, 16), cx, 950, 1, 1.0 + (0.08 if abs(t - 1.1) < 0.08 else 0)); sepia(img, 0.45)


def s5(img, t, T):  # final de 2025 contra o Flamengo; 1x0 pra eles em Lima
    tf = wt(5, "flamengo", 2.6) - 0.15; tz = wt(5, "zero", 3.6) - 0.15; tl = wt(5, "lima", 4.4) - 0.15
    pop(img, chip("FINAL DA LIBERTADORES 2025", 56, WHITE, INK), cx, 330, t, 0.0, 0.2, -2)
    pop(img, logo("PAL", 260), cx - 260, 760, t, 0.1, 0.2, -5)
    pop(img, big("x", 130), cx, 770, t, 0.15, 0.2)
    if t > tf:
        pop(img, logo("FLA", 280), cx + 260, 760, t, tf, 0.18, 5)
        pop(img, big("LOGO ELE", 140, YEL, 12), cx, 500, t, tf + 0.05, 0.2, 3)
    if t > tz:
        img.alpha_composite(Image.new("RGBA", (W, H), (120, 0, 0, 70)))
        paste(img, scorebox("PAL", "FLA", 0, 1, 130), cx + shake(t, tz, 20), 1080, 1, 1.0 + (0.1 if tz <= t < tz + 0.15 else 0))
        emo(img, "chorando", cx, 1330, t, tz + 0.15, 170)
    if t > tl: pop(img, chip("LIMA • 29/11/2025", 56, INK, (235, 225, 200)), cx, 1460 - 100, t, tl, 0.2, -3)
    sepia(img, 0.35); grain(img, T, 10)


def s6(img, t, T):  # Flamengo provoca relembrando 2021
    tr = wt(6, "relembrando", 1.6) - 0.15
    pop(img, logo("FLA", 300), cx, 700, t, 0.0, 0.2, -4)
    pop(img, big("PROVOCAÇÃO", 170, YEL, 14), cx + shake(t, 0.35, 12), 380, t, 0.1, 0.18, 3)
    emo(img, "palhaco", 860, 520, t, 0.3, 150)
    if t > tr:
        u = ease(clamp((t - tr) / 0.6)); yr = int(round(2025 - 4 * u))
        paste(img, clockbox(170, f"DE VOLTA A {yr}"), cx, 1080, 1, 1.0 + (0.12 if 0.6 < t - tr < 0.75 else 0))
        pop(img, chip("O ERRO DE NOVO NA TELA", 54, WHITE, RED), cx, 1290, t, tr + 0.3, 0.2, -2)
    sepia(img, 0.3); grain(img, T, 10)


def s7(img, t, T):  # 28/11/2026, mesmo Centenário (cor voltando)
    tm = wt(7, "mesmo", 3.6) - 0.15
    paste(img, photo("centenario", 980, 2), cx, 860, 1, 1.0 + 0.04 * t)
    credit(img, "centenario")
    pop(img, chip("28/11/2026", 72, INK, YEL), cx, 330, t, 0.0, 0.2, -3)
    if t > tm:
        flash(img, t, tm, 200)
        pop(img, big("MESMO ESTÁDIO", 150, YEL, 14), cx + shake(t, tm, 14), 1330, t, tm, 0.2, 2)
        img.alpha_composite(rays(W, H, cx, 860, T, (150, 255, 170), 14, int(35 * min(1, (t - tm) / 0.4))))
        paste(img, photo("centenario", 980, 2), cx, 860, 1, 1.0 + 0.04 * t)
        credit(img, "centenario")
        pop(img, big("MESMO ESTÁDIO", 150, YEL, 14), cx + shake(t, tm, 14), 1330, t, tm, 0.2, 2)
        sepia(img, max(0, 0.7 - 1.5 * (t - tm)))
    else: sepia(img, 0.7); grain(img, T, 12)


def s8(img, t, T):  # 1x0 Estudiantes, TETRA (cor total)
    tt = wt(8, "tetra", 1.9) - 0.15
    img.alpha_composite(rays(W, H, cx, 900, T, (150, 255, 170), 16, 60))
    paste(img, scorebox("PAL", "EST", 1, 0, 140), cx, 520, 1, 1.0 + 0.15 * max(0, 1 - t * 5))
    if t > tt:
        flash(img, t, tt, 255, 0.2)
        pop(img, trophy(380), cx, 960, t, tt, 0.25)
        pop(img, big("TETRA!", 240, YEL, 16), cx + shake(t, tt, 18), 1300, t, tt + 0.05, 0.2, -3)
        img.alpha_composite(confetti(W, H, t - tt, seed=5))
    else: pop(img, photo("andreas_juv", 420, -3), cx, 1000, t, 0.1, 0.25); credit(img, "andreas_juv")


def s9(img, t, T):  # a frase
    paste(img, photo("andreas_pal", 520, -3), cx, 640, 1, 0.97 + 0.03 * t)
    credit(img, "andreas_pal", 1020)
    q = quote("Ser campeão da Libertadores neste estádio, para mim, é muito marcante.", "Andreas Pereira, 28/11/2026", 940)
    pop(img, q, cx, 1210 - 60, t, 0.35, 0.25, 0)
    emo(img, "coracao_verde", 890, 420, t, wt(9, "marcante", 3.2) - 0.1, 150)


def s10(img, t, T):  # CTA: Supercopa, vilão ou herói
    img.alpha_composite(rays(W, H, cx, 800, T, (255, 230, 120), 14, 40))
    pop(img, chip("SUPERCOPA • 24/01", 62, INK, YEL), cx, 300, t, 0.0, 0.2, -2)
    pop(img, logo("PAL", 220), cx - 260, 560, t, 0.05, 0.2, -6); pop(img, big("x", 120), cx, 560, t, 0.1, 0.2); pop(img, logo("FLA", 220), cx + 260, 560, t, 0.15, 0.2, 6)
    tv = wt(10, "vilao", 2.9) - 0.15; th = wt(10, "heroi", 3.3) - 0.15
    if t > tv - 0.4: pop(img, photo("andreas_pal", 360, 0), cx, 940, t, tv - 0.4, 0.2); credit(img, "andreas_pal", 1150)
    if t > tv: pop(img, chip("VILÃO", 90, WHITE, RED), cx - 230, 1280, t, tv, 0.18, -6)
    if t > th: pop(img, chip("HERÓI", 90, INK, PG), cx + 230, 1280, t, th, 0.18, 6)
    if t > th + 0.3:
        emo(img, "pensando", 900, 820, t, th + 0.3, 130)
    paste(img, text_el(emoji.CREDIT, font("sb", 20), (235, 235, 235), 3), W / 2, H - 125, 0.85)


S = Short("/home/claude/d20w", HIST, [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10], "HISTÓRIA QUE NINGUÉM CONTA",
          ["dark", "dark", "dark", "fla", "dark", "night", "fla", "dark", "green", "pal", "green"], os.environ.get("MUS", "Eternal_Hope"), float(os.environ.get("MOFF", "0")))
S.CAPY = 0.86
if __name__ == "__main__":
    import sfx_encaixe as SE
    sg = S.segs; o = lambda i, w, d: sg[i][0] + wt(i, w, d)
    ev = [("whoosh_boom", 0.0, 0.3), ("tambor_impacto", 0.0, 0.3), ("whoosh_grave", 0.9, 0.25), ("pop_1", o(0, "palmeiras", 1.4) - 0.1, 0.25), ("ding", o(0, "palmeiras", 1.4), 0.2),
          ("glitch_1", o(0, "flamengo", 2.6) - 0.12, 0.3), ("tambor_impacto", o(0, "flamengo", 2.6) - 0.1, 0.45), ("buzzer", o(0, "flamengo", 2.6) - 0.05, 0.15),
          ("camera_click", sg[1][0] + 0.02, 0.3), ("estadio_ambiente", sg[1][0], 0.12), ("pop_1", o(1, "centenario", 2.4) - 0.15, 0.22), ("tique", o(1, "prorrogacao", 3.2) - 0.15, 0.3),
          ("tique", o(1, "prorrogacao", 3.2) + 0.35, 0.3), ("pop_1", o(1, "um", 4.0) - 0.12, 0.22),
          ("chute_bola_1", sg[2][0] + 0.1, 0.25), ("torcida_aww", o(2, "erra", 0.7) - 0.05, 0.25), ("carimbo", o(2, "erra", 0.7) - 0.1, 0.35), ("swish_1", o(2, "rouba", 2.0) - 0.15, 0.3),
          ("chute_bola_2", o(2, "gol", 3.0) - 0.3, 0.35), ("torcida_grita_gol", o(2, "gol", 3.0) - 0.1, 0.3), ("tambor_impacto", o(2, "gol", 3.0) - 0.15, 0.4),
          ("carimbo", o(3, "vilao", 0.8) - 0.12, 0.45), ("torcida_grito_homens", o(3, "vilao", 0.8), 0.15), ("whoosh_2", o(3, "embora", 2.2) - 0.2, 0.3), ("pop_1", o(3, "europa", 2.7) - 0.2, 0.2),
          ("tecla", sg[4][0] + 0.05, 0.25), ("ding", o(4, "brasil", 1.5) - 0.15, 0.2), ("tambor_impacto", o(4, "camisa", 2.2) - 0.15, 0.35), ("torcida_comemora", o(4, "camisa", 2.2), 0.12),
          ("apito_juiz", sg[5][0] + 0.05, 0.22), ("pop_1", o(5, "flamengo", 2.6) - 0.15, 0.25), ("buzzer", o(5, "zero", 3.6) - 0.1, 0.18), ("tambor_impacto", o(5, "zero", 3.6) - 0.1, 0.3),
          ("torcida_aww", o(5, "zero", 3.6), 0.2), ("pop_1", o(5, "lima", 4.4) - 0.15, 0.2),
          ("glitch_1", sg[6][0] + 0.05, 0.25), ("pop_1", sg[6][0] + 0.1, 0.22), ("swipe_rapido", o(6, "relembrando", 1.6) - 0.15, 0.3), ("tambor_impacto", o(6, "relembrando", 1.6) + 0.5, 0.3),
          ("camera_click", sg[7][0] + 0.02, 0.3), ("riser", o(7, "mesmo", 3.6) - 0.15 - SE.pico("riser"), 0.22), ("tambor_impacto", o(7, "mesmo", 3.6) - 0.15, 0.4),
          ("apito_juiz", sg[8][0] + 0.05, 0.22), ("torcida_grita_gol", sg[8][0] + 0.2, 0.22), ("tambor_impacto", o(8, "tetra", 1.9) - 0.15, 0.45), ("torcida_comemora", o(8, "tetra", 1.9) - 0.1, 0.3),
          ("swish_1", sg[9][0] + 0.3, 0.25), ("ding", o(9, "marcante", 3.2) - 0.1, 0.2),
          ("whoosh_boom", sg[10][0] - SE.pico("whoosh_boom"), 0.3), ("pop_1", sg[10][0] + 0.1, 0.2), ("carimbo", o(10, "vilao", 2.9) - 0.15, 0.3), ("ding", o(10, "heroi", 3.3) - 0.15, 0.25),
          ("digitando", o(10, "comenta", 3.8) - 0.1, 0.25),
          ("tambor_impacto", 0.93, 0.5), ("pop_1", sg[3][0] - 0.01, 0.45), ("tambor_impacto", sg[3][0] - 0.02, 0.35), ("whoosh_1", o(3, "embora", 2.2) - 0.17, 0.2),
          ("tambor_impacto", o(3, "embora", 2.2) - 0.16, 0.45), ("tambor_impacto", sg[5][0] - 0.02, 0.45), ("tambor_impacto", sg[8][0] - 0.02, 0.45), ("pop_1", sg[8][0], 0.4),
          ("pop_1", sg[9][0] + 0.02, 0.7), ("swish_1", sg[9][0], 0.5), ("pop_1", sg[10][0] + 0.02, 0.45)]
    main(S, extra=ev)
