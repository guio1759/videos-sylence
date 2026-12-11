"""SÁB 12/12 12:30 — NESSE MUNDO #2 "o ingresso único" (ficção, personagens e clube inventados: Aurora FC).
Regra: cada torcedor só pode ver UM jogo do seu time no estádio na vida inteira. Callbacks: a carteira velha, o radinho, a catraca (vermelho/verde).
Uso: python3 mundo2.py prev | part k K | final K   (pasta de trabalho /home/claude/mundo2/m, motor /home/claude/w2)."""
import sys, os
sys.path.insert(0, "/home/claude/w2"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/mundo")
from extra import *
from art import *
from art import gray as _g
sys.modules.pop("scripts", None); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scripts import MUNDO
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji
SENTS = [(s, 1.0, 0.0) for s in MUNDO]
YEL = (255, 214, 10); GRN = (40, 220, 110); REDL = (255, 60, 60); NIGHT = (14, 18, 34)


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.3 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def emo(img, name, x, y, t, t0, sz=170):
    if t >= t0: paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def put(img, el, x, y, a=1.0, sc=1.0, rot=0.0): paste(img, el, x, y, a, sc, rot)
def full(img, bgim, blur=0, dim=0):
    if blur: bgim = bgim.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(bgim)
    if dim: img.alpha_composite(Image.new("RGBA", (W, H), (10, 14, 30, dim)))
def bob(t, a=6, f=3): return a * math.sin(t * f)
def vig(img, a=110):
    m = Image.new("L", (W, H), a); ImageDraw.Draw(m).ellipse((-W * 0.3, -H * 0.05, W * 1.3, H * 1.05), fill=0); m = m.filter(ImageFilter.GaussianBlur(120))
    img.alpha_composite(Image.merge("RGBA", (m.point(lambda _: 0),) * 3 + (m,)))
def sepia(img, a=110):
    g = img.convert("L").convert("RGBA"); tint = Image.new("RGBA", (W, H), (120, 90, 50, a)); g.alpha_composite(tint); img.paste(g)
def rain(img, t, n=140, a=120, seed=5):
    d = ImageDraw.Draw(img, "RGBA"); rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(-100, W); y = (rnd.uniform(0, H) + t * rnd.uniform(1500, 2100)) % (H + 100) - 100
        d.line((x, y, x - 16, y + 60), fill=(210, 225, 255, a), width=3)
def bubble(s, size=56, w=760):
    f = font("blk", size); ls = wrap(s, f, w - 80); h = int(len(ls) * size * 1.2 + 70)
    im = Image.new("RGBA", (w, h + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), 40, fill=WHITE, outline=INK, width=7); d.polygon([(w * 0.25, h - 4), (w * 0.2, h + 46), (w * 0.38, h - 4)], fill=WHITE, outline=INK)
    d.line((w * 0.25 + 4, h - 5, w * 0.38 - 4, h - 5), fill=WHITE, width=9)
    for k, l in enumerate(ls): d.text((w / 2, 35 + size * 0.6 + k * size * 1.2), l, font=f, fill=INK, anchor="mm")
    return im


def crest_au(h=300, k=0.0):
    h = int(h); w = int(h * 0.84); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); G = lambda c: _g(c, k)
    pts = [(6, 6), (w - 6, 6), (w - 6, h * 0.55), (w / 2, h - 6), (6, h * 0.55)]
    d.polygon(pts, fill=G(VERDE)); d.line(pts + [pts[0]], fill=G((250, 250, 250)), width=max(4, h // 40))
    cxx, cy = w / 2, h * 0.62
    for j in range(9):  # sol nascendo (aurora)
        a = math.radians(180 + j * 22.5); d.line((cxx, cy, cxx + h * 0.32 * math.cos(a), cy + h * 0.32 * math.sin(a)), fill=G((250, 210, 60)), width=max(3, h // 45))
    d.pieslice((cxx - h * 0.17, cy - h * 0.17, cxx + h * 0.17, cy + h * 0.17), 180, 360, fill=G((250, 210, 60)))
    d.text((w / 2, h * 0.2), "AURORA", font=font("blk", int(h * 0.12)), fill=G(WHITE), anchor="mm")
    return im


def ticket2(w=520, k=0.0, name="", used=None, warm=0):
    w = int(w); h = int(w * 0.42); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); G = lambda c: _g(c, k)
    d.rounded_rectangle((0, 0, w, h), 22, fill=G((250, 240, 215) if not warm else (232, 214, 170)), outline=G(VERDE), width=8)
    d.line((w * 0.72, 12, w * 0.72, h - 12), fill=G(VERDE), width=4)
    d.text((w * 0.36, h * 0.26), "AURORA FC", font=font("blk", int(h * 0.17)), fill=G(VERDE), anchor="mm")
    d.text((w * 0.36, h * 0.52), "INGRESSO ÚNICO", font=font("bd", int(h * 0.12)), fill=G(INKC), anchor="mm")
    if name: d.text((w * 0.36, h * 0.76), name, font=font("blk", int(h * 0.13)), fill=G((150, 40, 40)), anchor="mm")
    d.text((w * 0.86, h * 0.5), "1", font=font("blk", int(h * 0.42)), fill=G(INKC), anchor="mm")
    if used:
        s = stamp(used, int(h * 0.32), RED); im.alpha_composite(s.rotate(-12, expand=True, resample=Image.BICUBIC).resize((int(s.width * 0.9), int(s.height * 0.9))), (int(w * 0.08), int(h * 0.2)))
    return im


def catraca(w=760, light=None, screen=("", ""), k=0.0):
    """Catraca vista de frente: leitor com luz (None/'red'/'green') e telinha com 2 linhas."""
    w = int(w); h = int(w * 1.15); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); G = lambda c: _g(c, k)
    d.rounded_rectangle((w * 0.18, h * 0.08, w * 0.82, h * 0.98), 40, fill=G((150, 158, 170)), outline=INK, width=8)
    d.rounded_rectangle((w * 0.26, h * 0.14, w * 0.74, h * 0.4), 24, fill=G((25, 30, 40)), outline=INK, width=6)
    lc = {"red": REDL, "green": GRN}.get(light, (70, 75, 85))
    if light: d.ellipse((w * 0.36 - 30, h * 0.2 - 30, w * 0.64 + 30, h * 0.34 + 30), fill=lc + (60,))
    d.rounded_rectangle((w * 0.36, h * 0.2, w * 0.64, h * 0.34), 18, fill=G(lc))
    d.rounded_rectangle((w * 0.24, h * 0.45, w * 0.76, h * 0.62), 16, fill=G((20, 24, 30)), outline=INK, width=5)
    f1 = font("blk", int(w * 0.068)); f2 = font("blk", int(w * 0.055))
    d.text((w / 2, h * 0.5), screen[0], font=f1, fill=lc if light else WHITE, anchor="mm"); d.text((w / 2, h * 0.575), screen[1], font=f2, fill=WHITE, anchor="mm")
    d.rectangle((w * 0.34, h * 0.68, w * 0.66, h * 0.71), fill=INK)  # fenda do ingresso
    for j in range(3):  # braços da catraca
        a = math.radians(200 + j * 120); d.line((w * 0.5, h * 0.82, w * 0.5 + w * 0.45 * math.cos(a), h * 0.82 + w * 0.12 * math.sin(a)), fill=G((200, 205, 215)), width=int(w * 0.04))
    d.ellipse((w * 0.44, h * 0.78, w * 0.56, h * 0.86), fill=G((110, 115, 125)), outline=INK, width=5)
    return im


def wallet(w=640, op=1.0, tk=True, k=0.0):
    w = int(w); h = int(w * 0.72); im = Image.new("RGBA", (w, int(h * 1.5)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); G = lambda c: _g(c, k)
    y0 = int(h * 0.5)
    if tk and op > 0.2:
        t = ticket2(int(w * 0.78), k=k, warm=1).rotate(4, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(t, (int(w * 0.11), int(y0 - t.height * 0.55 * op)))
    d.rounded_rectangle((0, y0, w, y0 + h), 36, fill=G((112, 66, 36)), outline=INK, width=8)
    d.rounded_rectangle((18, y0 + 18, w - 18, y0 + h - 18), 28, outline=G((160, 110, 70)), width=4)
    for j in range(6): d.line((30 + j * 11, y0 + 40 + j * 9, 120 + j * 13, y0 + 30 + j * 12), fill=G((140, 92, 55)), width=3)  # gasta
    d.line((w * 0.5, y0 + 10, w * 0.5, y0 + h - 10), fill=G((80, 46, 24)), width=6)
    return im


def gate(img, t, glow=1.0):
    full(img, bg_stands(W, H, 0.0, t=t), blur=9, dim=120)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle((0, 1180, W, H), fill=(40, 44, 58, 255)); d.rectangle((60, 420, W - 60, 1180), outline=(200, 205, 215, 255), width=14)
    for x in range(90, W - 60, 70): d.line((x, 430, x, 1175), fill=(170, 175, 185, 200), width=8)
    d.rounded_rectangle((W / 2 - 300, 330, W / 2 + 300, 420), 20, fill=(20, 110, 60, 255)); d.text((W / 2, 375), "PORTÃO 1 • FINAL", font=font("blk", 48), fill=WHITE, anchor="mm")
    if glow: img.alpha_composite(rays(W, H, cx, 300, t, (255, 240, 180), 12, int(40 * glow)))


def strike(img, x0, y, x1, fr, col=REDL, w=12):
    if fr > 0: ImageDraw.Draw(img).line((x0, y, x0 + (x1 - x0) * clamp(fr), y), fill=col, width=w)


# 0 — gancho: catraca apita no frame 1, "UM jogo" gigante
def s0(img, t, T):
    full(img, bg_stands(W, H, 0.0, t=t), blur=10, dim=150); vig(img, 160)
    tb = 0.85  # apita (tranco)
    lt = "red" if t > tb else None
    z = 1.0 + (0.12 * (1 - clamp((t - tb) / 0.25)) if t > tb else 0)
    put(img, catraca(760, lt, ("INGRESSO", "LIDO") if t > tb else ("APROXIME", "O INGRESSO")), cx + shake(t, tb, 14), 1120, 1, z)
    ty = 1200 - 260 * ease(t / tb)
    if t < tb + 0.15: put(img, ticket2(480, name="SEU NOME"), cx, ty + 120, 1, 1.0, -8)
    if t > tb and t - tb < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 70, 70, int(150 * (1 - (t - tb) / 0.12)))))
    put(img, txt("NESSE MUNDO...", 96, WHITE, 12), cx, 300, 1, 1.0, -2)
    put(img, chip("SÓ 1 JOGO NA VIDA", 66, INK, YEL), cx, 430, 1, 1.0 + 0.05 * math.sin(min(t, 0.5) * 6.3), 2)
    t1 = min(wt(0, "UM", 2.2), 2.6) - 0.1
    pop(img, txt("1", 360, YEL, 18), cx + 330, 1000, t, t1, 0.25, 8)
    pop(img, stamp("PRA SEMPRE", 90, RED), cx, 1300, t, wt(0, "vida", 4.6) - 0.2, 0.25, -6)


# 1 — o nome some da lista
NAMES = ["ANA CLARA S.", "JOÃO PEDRO M.", "MARCOS R.", "BEATRIZ L.", "SEU NOME", "RAFAEL T.", "LUCIANA F."]
def s1(img, t, T):
    full(img, bg_paper(W, H))
    p = Image.new("RGBA", (820, 1000), (255, 252, 240, 255)); d = ImageDraw.Draw(p)
    d.rectangle((0, 0, 820, 130), fill=VERDE); d.text((410, 65), "PODEM ENTRAR (1 VEZ)", font=font("blk", 54), fill=WHITE, anchor="mm")
    for j, n in enumerate(NAMES):
        y = 200 + j * 115; d.line((40, y + 45, 780, y + 45), fill=(210, 200, 180), width=3)
        d.text((60, y), n, font=font("blk" if n == "SEU NOME" else "bd", 56), fill=(150, 30, 30) if n == "SEU NOME" else INK, anchor="lm")
    put(img, p, cx, 900, 1, 1.0, -2)
    ts = wt(1, "some", 2.8) - 0.15
    strike(img, cx - 360, 900 - 500 + 200 + 4 * 115 - 6, cx + 260, (t - ts) / 0.35, REDL, 16)
    tc = wt(1, "catraca", 0.4) - 0.2
    if t > tc: put(img, catraca(300, "red", ("LIDO", "")), 880, 1560, 1, 0.9 + 0.1 * back((t - tc) / 0.3))
    pop(img, stamp("PRA SEMPRE", 90, RED), cx, 1500, t, wt(1, "sempre", 3.8) - 0.15, 0.25, -6)


# 2 — guardam por 50 anos
def s2(img, t, T):
    full(img, bg_paper(W, H, 0.0, (235, 222, 200)))
    d = ImageDraw.Draw(img); d.rectangle((cx - 330, 430, cx + 330, 760), fill=(120, 80, 40)); d.rectangle((cx - 300, 460, cx + 300, 730), fill=(250, 246, 235))
    put(img, ticket2(520, warm=1, name="GUARDADO"), cx, 595, 1, 1.0, -3)
    put(img, person("vo", 700, la=150, ra=-20, expr="smile", hair=(230, 230, 230), seed=81), cx + 180, 1220)
    t5 = wt(2, "cinquenta", 1.0) - 0.3
    if t > t5: pop(img, odometer(50, 2, 200, t - t5, 0.7), cx - 260, 1050, t, t5)
    pop(img, txt("ANOS", 90, INK, 0), cx - 260, 1200, t, t5 + 0.2)


# 3 — gastou num 0x0 de terça
def s3(img, t, T):
    full(img, bg_stands(W, H, 0.6, t=t), blur=6, dim=110)
    sb = Image.new("RGBA", (880, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(sb)
    d.rounded_rectangle((0, 0, 880, 360), 34, fill=(20, 22, 30, 245), outline=WHITE, width=6)
    d.text((440, 70), "TERÇA • 21H30", font=font("blk", 50), fill=AMB, anchor="mm"); d.text((440, 220), "0 x 0", font=font("blk", 170), fill=WHITE, anchor="mm")
    pop(img, sb, cx, 640, t, wt(3, "zero", 1.0) - 0.3, 0.3, -1)
    put(img, person("fan", 640, la=170, ra=-170, expr="sad", seed=90), cx, 1230 + bob(t, 4))
    emo(img, "chorando", cx + 260, 1000, t, wt(3, "arrepende", 2.8) - 0.2, 170)
    pop(img, chip("JÁ ERA", 64, WHITE, RED), cx - 250, 960, t, wt(3, "arrepende", 2.8), 0.25, -6)


# 4 — Davi, 10 anos, gastou aos 6 no 0x0 na chuva
def s4(img, t, T):
    tf = wt(4, "gastou", 2.0) - 0.2
    full(img, bg_paper(W, H))
    put(img, person("caio", 760, la=30, ra=-30, expr="bored", shirt=(30, 120, 70), seed=1), cx + 230, 1180)
    pop(img, chip("DAVI, 10 ANOS", 62, WHITE, INK), cx + 120, 400, t, 0.1, 0.25, -3)
    if t > tf:
        po = Image.new("RGBA", (560, 640), (250, 250, 245, 255)); d = ImageDraw.Draw(po)
        ph = bg_stands(520, 500, 0.75, rows=5, t=t); po.alpha_composite(ph, (20, 20))
        po.alpha_composite(person("caio", 330, k=0.7, la=10, ra=-10, expr="sad", seed=2).resize((200, 231)), (60, 270))
        po.alpha_composite(person("pai", 420, k=0.7, la=10, ra=-10, expr="o", seed=3).resize((240, 280)), (250, 230))
        lay = Image.new("RGBA", (520, 500), (0, 0, 0, 0)); rain(lay, t, 30, 150)
        po.alpha_composite(lay.crop((0, 0, 520, 500)) if lay.size == (520, 500) else lay, (20, 20))
        d.text((280, 585), "6 ANOS • 0x0 • CHUVA", font=font("blk", 40), fill=INK, anchor="mm")
        pop(img, po, cx - 220, 900, t, tf, 0.3, -5)


# 5 — família zoa
def s5(img, t, T):
    full(img, bg_paper(W, H, 0.0, (250, 226, 200)))
    d = ImageDraw.Draw(img); d.rounded_rectangle((80, 1080, W - 80, 1180), 20, fill=(150, 100, 60))
    for j, (x, kind, sd) in enumerate(((180, "fan", 21), (400, "pai", 22), (900, "fan", 23))):
        put(img, person(kind, 520, la=60 + 20 * math.sin(t * 9 + j), ra=-60, expr="shout", seed=sd), x, 900 + abs(bob(t + j, 8, 9)))
    put(img, person("caio", 440, la=-40, ra=40, expr="angry", seed=1, shirt=(30, 120, 70)), 660, 950)
    emo(img, "chorando_rindo", 240, 520, t, 0.2, 160); emo(img, "rindo", 880, 500, t, 0.5, 160)
    pop(img, chip("O MENINO DO 0x0", 66, INK, YEL), cx, 330, t, wt(5, "menino", 1.4) - 0.2, 0.25, -3)


# 6 — seu Jorge, 81, nunca usou; radinho
def s6(img, t, T):
    full(img, bg_paper(W, H)); img.alpha_composite(rays(W, H, cx, 900, T, (255, 220, 140), 14, 45))
    tr = wt(6, "radinho", 5.0) - 0.3
    put(img, person("vo", 900, la=25, ra=-110 if t > tr else -20, expr="smile", scarf=True), cx - 80, 1060 + bob(t, 4))
    if t > tr: pop(img, icon_radio(260, t), cx + 300, 860, t, tr, 0.3, -6)
    pop(img, chip("SEU JORGE, 81", 62, WHITE, VERDE), cx, 330, t, wt(6, "jorge", 1.2) - 0.2, 0.25, -3)
    pop(img, chip("NUNCA USOU O DELE", 54, INK, YEL), cx, 450, t, wt(6, "nunca", 2.6) - 0.2, 0.25, 2)


# 7 — 60 anos na carteira velha
def s7(img, t, T):
    full(img, Image.new("RGBA", (W, H), (36, 30, 26, 255))); img.alpha_composite(rays(W, H, cx, 980, T, (255, 220, 150), 12, 40))
    to = wt(7, "carteira", 2.4) - 0.3
    put(img, wallet(700, clamp((t - to) / 0.6)), cx, 1100, 1, 1.0 + 0.04 * clamp(t / 4))
    t6 = wt(7, "sessenta", 0.2) - 0.2
    if t > t6: pop(img, odometer(60, 2, 220, t - t6, 0.8), cx - 130, 460, t, t6)
    pop(img, txt("ANOS", 110, WHITE, 10), cx + 190, 460, t, t6 + 0.2)
    pop(img, chip("ESPERANDO O JOGO CERTO", 50, INK, YEL), cx, 640, t, wt(7, "esperando", 3.6) - 0.2, 0.25, -2)


# 8 — final do Mundial
def s8(img, t, T):
    full(img, bg_stands(W, H, 0.0, t=t), blur=4, dim=60); img.alpha_composite(rays(W, H, cx, 820, T, (255, 225, 120), 16, 80))
    pop(img, crest_au(300), cx - 230, 820, t, 0.1, 0.3, -6)
    tf = wt(8, "final", 2.2) - 0.25
    if t > tf: pop(img, trophy(380), cx + 220, 830, t, tf, 0.3, 5)
    pop(img, txt("FINAL DO", 120, WHITE, 12), cx, 1150, t, tf, 0.25, -2)
    pop(img, txt("MUNDIAL", 170, YEL, 14), cx, 1300, t, wt(8, "mundial", 3.0) - 0.15, 0.25, 2)
    if t > tf: img.alpha_composite(confetti(W, H, t - tf, seed=8))


# 9 — família: é agora, vô
def s9(img, t, T):
    full(img, bg_street(W, H, 0.0, t=t, sky=(250, 200, 140)))
    put(img, person("vo", 620, la=20, ra=-20, expr="o", scarf=True), cx + 260, 1000)
    for j, (x, kind, sd) in enumerate(((150, "fan", 31), (380, "pai", 32))):
        put(img, person(kind, 560, la=95 + 10 * math.sin(t * 8 + j), ra=-30, expr="shout", seed=sd), x, 1010 + abs(bob(t + j, 6, 8)))
    pop(img, bubble("É AGORA, VÔ!", 70, 600), cx - 150, 420, t, wt(9, "agora", 1.4) - 0.2, 0.25, -3)
    pop(img, chip("O JOGO DA SUA VIDA", 58, INK, YEL), cx, 640, t, wt(9, "jogo", 2.4) - 0.2, 0.25, 2)


# 10 — eu vou, e o Davi vai comigo
def s10(img, t, T):
    full(img, bg_paper(W, H)); img.alpha_composite(rays(W, H, cx, 1000, T, (255, 230, 150), 12, 40))
    put(img, person("vo", 820, la=20, ra=-70, expr="smile", scarf=True), cx - 160, 1080)
    td = wt(10, "davi", 1.8) - 0.2
    if t > td: pop(img, person("caio", 620, la=20, ra=-20, expr="o", seed=1, shirt=(30, 120, 70)), cx + 250, 1140, t, td)
    pop(img, bubble("EU VOU. E O DAVI VAI COMIGO.", 58, 720), cx, 380, t, wt(10, "vou", 1.0) - 0.2, 0.25, -2)


# 11 — Davi: o ingresso dele já tinha acabado
def s11(img, t, T):
    full(img, bg_paper(W, H, 0.3))
    put(img, person("caio", 760, la=150, ra=-150, expr="o", seed=1, shirt=(30, 120, 70)), cx, 1180)
    emo(img, "pensando", cx + 280, 760, t, 0.15, 160)
    tu = wt(11, "ingresso", 1.4) - 0.2
    pop(img, ticket2(560, name="DAVI", used="USADO"), cx, 520, t, tu, 0.3, -5)


# 12 — portão: abre a carteira e entrega
def s12(img, t, T):
    gate(img, t)
    to = wt(12, "abriu", 2.2) - 0.3; te = wt(12, "entregou", 3.6) - 0.3
    put(img, person("vo", 720, la=20, ra=-80, expr="smile", scarf=True), cx - 220, 1180)
    put(img, person("caio", 560, la=60 if t > te else 20, ra=-20, expr="o", seed=1, shirt=(30, 120, 70)), cx + 260, 1250)
    if t < te: put(img, wallet(340, clamp((t - to) / 0.5)), cx, 1020, 1, 1.0, -6) if t > to - 0.2 else None
    else:
        u = ease((t - te) / 0.6); put(img, ticket2(300, warm=1), cx + 120 * u, 980 + 40 * u, 1, 1.0, -8 + 8 * u)
    pop(img, chip("A CARTEIRA VELHA", 54, INK, YEL), cx, 560, t, max(0.1, to - 0.1), 0.25, -3)


# 13 — catraca verde: DAVI, 10 ANOS • PRIMEIRO JOGO
def s13(img, t, T):
    full(img, Image.new("RGBA", (W, H), NIGHT + (255,)))
    tg = wt(13, "verde", 1.6) - 0.15
    ok = t > tg
    scr = ("DAVI, 10 ANOS", "PRIMEIRO JOGO") if t > wt(13, "tela", 2.6) - 0.1 else (("LIBERADO", "") if ok else ("LENDO...", ""))
    put(img, catraca(820, "green" if ok else None, scr), cx + shake(t, tg, 12), 1060, 1, 1.0 + (0.1 * (1 - clamp((t - tg) / 0.25)) if ok else 0))
    if not ok: put(img, ticket2(420, warm=1), cx, 1240 - 220 * ease(t / max(0.3, tg)), 1, 1.0, -6)
    if ok and t - tg < 0.15: img.alpha_composite(Image.new("RGBA", (W, H), (60, 255, 140, int(140 * (1 - (t - tg) / 0.15)))))
    if ok: img.alpha_composite(rays(W, H, cx, 800, T, (140, 255, 180), 12, 50))
    pop(img, chip("PRIMEIRO JOGO?!", 70, INK, YEL), cx, 330, t, wt(13, "primeiro", 4.4) - 0.1, 0.25, -3)


# 14 — nunca foi do avô
def s14(img, t, T):
    full(img, Image.new("RGBA", (W, H), (30, 26, 24, 255)))
    put(img, wallet(640, 1.0), cx, 1100)
    pop(img, stamp("NUNCA FOI DO AVÔ", 92, RED), cx, 560, t, wt(14, "nunca", 1.2) - 0.15, 0.25, -5)


# 15 — flashback: 4 anos antes, a troca
def s15(img, t, T):
    full(img, bg_stands(W, H, 0.0, t=t), blur=7, dim=80)
    tt = wt(15, "trocou", 3.0) - 0.3; u = ease((t - tt) / 0.9)
    put(img, person("vo", 760, la=60, ra=-60, expr="smile", scarf=True), cx, 1120)
    ax, bx = cx - 260, cx + 260
    put(img, ticket2(380, name="JORGE"), ax + (bx - ax) * u, 760 - 140 * math.sin(math.pi * u), 1, 1.0, -8)
    put(img, ticket2(380, name="DAVI"), bx + (ax - bx) * u, 760 + 140 * math.sin(math.pi * u), 1, 1.0, 8)
    rain(img, t, 120, 110)
    sepia(img, 70)
    pop(img, tag_box("4 ANOS ANTES", 56, INK, YEL), cx, 330, t, 0.05)
    pop(img, chip("SEM NINGUÉM VER", 54, WHITE, RED), cx, 460, t, wt(15, "ninguém", 4.0) - 0.2, 0.25, -3)


# 16 — flashback: Davi entra com o pai; Jorge fica na chuva com o radinho
def s16(img, t, T):
    tf = wt(16, "jorge", 3.2) - 0.3
    if t < tf:
        gate(img, t, 0.4)
        put(img, catraca(330, "green", ("LIBERADO", "")), cx - 250, 1270)
        put(img, person("pai", 600, la=40, ra=-20, expr="smile", seed=3), cx + 60, 1150)
        put(img, person("caio", 360, k=0.0, la=150, ra=-20, expr="smile", seed=2), cx + 280, 1250)
        pop(img, chip("COM O INGRESSO DO AVÔ", 50, INK, YEL), cx, 300, t, wt(16, "ingresso", 1.8) - 0.2, 0.25, -2)
    else:
        full(img, bg_street(W, H, 0.4, sky=(120, 130, 150)))
        d = ImageDraw.Draw(img); d.rectangle((0, 0, W, 300), fill=(90, 100, 120))
        put(img, person("vo", 820, la=20, ra=-120, expr="sad", scarf=True, k=0.2), cx - 60, 1130)
        put(img, icon_radio(220, t), cx + 260, 860, 1, 1.0, -6)
        pop(img, chip("LÁ FORA. NA CHUVA.", 58, WHITE, INK), cx, 330, t, tf + 0.3, 0.25, -3)
    rain(img, t, 150, 120); sepia(img, 60)


# 17 — a razão
def s17(img, t, T):
    full(img, bg_paper(W, H, 0.5)); vig(img, 130)
    pop(img, txt("O ÚNICO JOGO", 100, WHITE, 10), cx, 480, t, 0.05, 0.25, -2)
    pop(img, txt("DE UM NETO", 100, WHITE, 10), cx, 600, t, wt(17, "neto", 1.6) - 0.2, 0.25, 2)
    pop(img, txt("NÃO PODIA SER", 90, YEL, 10), cx, 800, t, wt(17, "podia", 2.2) - 0.2, 0.25, -2)
    pop(img, txt("UM 0x0", 170, (200, 200, 200), 14), cx, 970, t, wt(17, "zero", 2.8) - 0.2, 0.25, 2)
    pop(img, txt("NA CHUVA", 110, (180, 200, 230), 12), cx, 1130, t, wt(17, "chuva", 3.4) - 0.2, 0.25, -2)


# 18 — gol do título: Davi lá dentro / radinho lá fora
def s18(img, t, T):
    tf = wt(18, "fora", 3.6) - 0.3; tg = wt(18, "gol", 1.0) - 0.1
    if t < tf:
        full(img, bg_stands(W, H, 0.0, t=t * 2)); img.alpha_composite(rays(W, H, cx, 700, T, (255, 230, 140), 16, 90))
        sb = Image.new("RGBA", (820, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(sb); d.rounded_rectangle((0, 0, 820, 300), 30, fill=(20, 22, 30, 245), outline=WHITE, width=6)
        sb.alpha_composite(crest_au(200), (60, 50)); d.text((520, 150), "1 x 0", font=font("blk", 140), fill=WHITE, anchor="mm")
        if t > tg:
            pop(img, sb, cx + shake(t, tg, 16), 520, t, tg, 0.25, -2)
            pop(img, stamp("CAMPEÃO", 110, (20, 150, 70)), cx, 830, t, tg + 0.4, 0.25, -6)
            img.alpha_composite(confetti(W, H, t - tg, seed=3))
        put(img, person("caio", 700, la=160, ra=-160, expr="shout", seed=1, shirt=(30, 120, 70), scarf=True), cx, 1280 + abs(bob(t, 10, 9)))
        emo(img, "chorando", cx + 260, 1020, t, wt(18, "chorou", 2.6) - 0.2, 150)
    else:
        full(img, Image.new("RGBA", (W, H), (20, 24, 40, 255)))
        img.alpha_composite(rays(W, H, cx, 200, T, (255, 240, 200), 12, 50))
        d = ImageDraw.Draw(img); d.rectangle((0, 1250, W, H), fill=(40, 44, 58))
        put(img, person("vo", 820, la=165, ra=-110, expr="shout", scarf=True), cx - 80, 1120 + abs(bob(t, 6, 8)))
        put(img, icon_radio(240, t * 3), cx + 280, 820, 1, 1.0 + 0.05 * math.sin(t * 20), -6)
        pop(img, txt("GOOOL!", 150, YEL, 14), cx, 420, t, tf + 0.3, 0.2, -4)


# 19 — final: viu dois, pelos olhos do neto
def s19(img, t, T):
    full(img, Image.new("RGBA", (W, H), (20, 24, 40, 255))); img.alpha_composite(rays(W, H, cx, 900, T, (255, 225, 150), 14, 55))
    pop(img, ticket2(440, name="JORGE • 2022", used="USADO"), cx - 10, 560, t, 0.1, 0.3, -7)
    pop(img, ticket2(440, name="DAVI • 2026", used="USADO"), cx + 10, 760, t, wt(19, "dois", 3.0) - 0.3, 0.3, 5)
    put(img, person("vo", 560, sit=False, la=20, ra=-20, expr="smile", scarf=True), cx - 200, 1300)
    put(img, person("caio", 420, la=20, ra=-150, expr="smile", seed=1, shirt=(30, 120, 70), scarf=True), cx + 150, 1360)
    pop(img, txt("VIU DOIS.", 110, YEL, 12), cx, 1010, t, wt(19, "dois", 3.0) - 0.1, 0.25, -2)
    if T > S.total - 3.6:
        pop(img, chip("PRA QUEM VOCÊ DARIA O SEU?", 48, INK, YEL), cx, 330, t, S.total - 3.6 - S.segs[19][0], 0.25, -2)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 24), (235, 235, 235), 3), W / 2, H - 120, 0.85)


S = Short("/home/claude/mundo2/m", SENTS, [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19], "NESSE MUNDO…", "dark", "Eternal_Hope", 78)
S.MUSG = 0.05; S.DUCK = 0.42; S.WG = 0.34
S.total = S.total + 2.8
if __name__ == "__main__":
    sg = S.segs
    def at(i, w, d): return sg[i][0] + wt(i, w, d)
    S.SWELL = [(sg[17][0], S.total, 1.6)]
    ev = [("whoosh_grave", 0.0, 0.3), ("apito_curto", 0.85, 0.25), ("tambor_impacto", min(wt(0, "UM", 2.2), 2.6), 0.3), ("buzzer", at(1, "some", 2.8), 0.2), ("tambor_impacto", at(1, "sempre", 3.8), 0.25),
          ("camera_click", sg[2][0] + 0.2, 0.2), ("torcida_aww", at(3, "zero", 1.0), 0.18), ("pop_1", sg[4][0] + 0.15, 0.25), ("camera_click", at(4, "gastou", 2.0), 0.2),
          ("pop_1", at(5, "menino", 1.4), 0.25), ("pop_1", at(6, "jorge", 1.2), 0.2), ("pop_1", at(6, "radinho", 5.0), 0.2), ("swish_1", at(7, "carteira", 2.4), 0.25),
          ("riser", sg[8][0] - 0.9, 0.12), ("torcida_comemora", at(8, "final", 2.2), 0.18), ("pop_1", at(9, "agora", 1.4), 0.25), ("pop_1", at(10, "vou", 1.0), 0.2),
          ("buzzer", at(11, "ingresso", 1.4), 0.15), ("estadio_ambiente", sg[12][0], 0.12), ("swish_1", at(12, "entregou", 3.6), 0.25),
          ("ding", at(13, "verde", 1.6), 0.3), ("tambor_impacto", at(14, "nunca", 1.2), 0.3), ("whoosh_grave", sg[15][0], 0.25), ("swish_1", at(15, "trocou", 3.0), 0.25),
          ("apito_curto", sg[16][0] + 0.3, 0.12), ("riser", sg[18][0] - 1.0, 0.25), ("torcida_grita_gol", at(18, "gol", 1.0), 0.28), ("tambor_impacto", at(18, "gol", 1.0), 0.35),
          ("torcida_comemora", at(18, "chorou", 2.6), 0.15), ("whoosh_grave", at(18, "fora", 3.6) - 0.3 - 0.45, 0.35), ("ding", at(19, "dois", 3.0), 0.25), ("pop_1", S.total - 3.6, 0.3), ("ding", at(13, "verde", 1.6), 0.15), ("torcida_aww", S.total - 2.2, 0.12)] + [("pop_1", c - 0.01, 0.24) for c in (42.57, 50.90, 63.37, 78.30, 85.57, 93.33, 95.80)] + [("ding", at(13, "verde", 1.6), 0.15)]
    main(S, extra=ev)
