"""Shorts 9:16 do longo Página 1: cada um é uma mini-história completa (gancho no topo, cena reenquadrada, legenda, cartela final)."""
import sys, re, math, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
sys.path.insert(0, "/home/claude/longo1"); import film as R
R.caption = lambda *a, **k: None; R.tag = lambda *a, **k: None; R.gm_over = lambda *a, **k: None; R.timer = lambda *a, **k: None
W, H, FPS, SR = 1080, 1920, 30, 44100; a = lambda k: R.SEG[k][0]; b = lambda k: R.SEG[k][1]; wt = R.wt
def nx(k):
    i = [s[0] for s in R.SEGS].index(k); return R.SEGS[i + 1][2] if i + 1 < len(R.SEGS) else R.TOTAL
SH = {
 1: dict(name="duas_maes", t1="DUAS MÃES NA PORTA", t2="SÓ UMA É A SUA", rng=[(0.0, wt("c5", "pra", 7.5) - .25)], end="QUAL DELAS VOCÊ ABRIRIA?", cta="COMENTA: PORTA OU COZINHA"),
 2: dict(name="o_caderno", t1="O CADERNO DA VÓ DIZIA:", t2="NÃO DEIXE SUA MÃE LER", rng=[(a("a4"), nx("a11") - .2)], end="POR QUE ELA FICOU COM MEDO?", cta="A RESPOSTA TÁ NO VÍDEO COMPLETO"),
 3: dict(name="o_cuscuz", t1="SUA MÃE NUNCA FEZ CUSCUZ", t2="ENTÃO QUEM É ESSA?", rng=[(a("b1"), nx("b6") - .3)], end="ESSA NÃO É A SUA MÃE", cta="VEJA O QUE ACONTECE DEPOIS"),
 4: dict(name="a_ligacao", t1="ELA ATENDEU O TELEFONE", t2="MAS TAVA NA COZINHA", rng=[(a("d6"), nx("d12") - .3)], end="QUEM TÁ LAVANDO A LOUÇA?", cta="A HISTÓRIA COMPLETA TÁ NO CANAL"),
 5: dict(name="o_espelho", t1="OLHA O ESPELHO", t2="TEM ALGO ERRADO NELA", rng=[(a("d4"), nx("d5") - .2), (a("e1"), nx("e2") - .3)], end="VOCÊ PERCEBEU ANTES?", cta="COMENTA SIM OU NÃO"),
 6: dict(name="tres_da_manha", t1="QUAL É A SUA MÃE?", t2="VOCÊ TEM 6 SEGUNDOS", rng=[(a("f5"), nx("f5") - .2), (a("g3"), a("JUMP") + 1.0)], end="E AGORA?", cta="O FINAL TÁ NO VÍDEO COMPLETO"),
}
ST = lambda l, r: ("st", l, r)
def mode(k, T):
    t = T - a(k)
    if k == "c5": return ST(480, 1440) if T < wt("c5", "pra", 7.5) - .1 else ("w",)
    if k in ("a7", "a8"): return ("w", 165)
    if k in ("a6", "TITLE", "f1", "h5", "h9", "END", "h3"): return ("w",)
    if k == "a5": return ("s", 790) if T < wt("a5", "capa", 3.5) - .2 else ("w",)
    if k == "a4": return ("s", 960)
    if k == "a9": return ("s", 1240) if T < wt("a9", "mas", 3.5) - .1 else ("s", 900)
    if k in ("a10", "a11"): return ("s", 880)
    if k in ("d9", "d10", "d11"): return ("p", 960)
    if k == "b1": return ("w",) if T < wt("b1", "virou", 3.2) - .3 else ("s", 960)
    if k == "b5": return ST(600, 1480)
    if k == "d4": return ("s", 764)
    if k == "d5": return ("s", 1038)
    if k in ("d6", "d7"): return ("s", 1130)
    if k == "d8": return ("s", 1140) if T < wt("d8", "por", 1) + .5 else ("s", 960)
    if k == "d12": return ("s", 760)
    if k in ("e1", "GAME1"): return ST(430, 1270)
    if k == "e2": return ST(330, 1330)
    if k in ("f3", "f3b", "f4", "f5"): return ("s", 880)
    if k == "g7": return ("s", 1110) if T < wt("g7", "pegou", 2.3) else (("s", 960) if T < wt("g7", "qual", 5.5) - .2 else ST(480, 1440))
    if k in ("GAME2", "g8"): return ST(480, 1440)
    return ("s", 960)
def caption_v(img, T, y=1470):
    ch = None
    for c in R.CHUNKS:
        if R.CAPS[c[0]]["t0"] - 0.05 <= T < R.CAPS[c[-1]]["t1"] + 0.25: ch = c
    if not ch: return
    k = R.CAPS[ch[0]]["k"]; sp = R.SPK[k]; lab = R.LBL_K.get(k) or R.LABEL.get(sp); hot = R.YEL if sp == "N" else lab[1]
    words = [re.sub(r"[.,!?…:]+$", "", R.CAPS[i]["w"]).upper() for i in ch]; curi = max([i for i in ch if R.CAPS[i]["t0"] - 0.03 <= T] or [ch[0]])
    rows = [list(zip(ch, words))] if len(words) <= 3 else [list(zip(ch, words))[:(len(words) + 1) // 2], list(zip(ch, words))[(len(words) + 1) // 2:]]
    for r, row in enumerate(rows):
        size = 64; f = R.fI(size); ws = [f.getlength(w) for _, w in row]; tot = sum(ws) + 16 * (len(ws) - 1)
        if tot > W - 120: size = int(64 * (W - 120) / tot); f = R.fI(size); ws = [f.getlength(w) for _, w in row]; tot = sum(ws) + 16 * (len(ws) - 1)
        x = W / 2 - tot / 2
        for (i, w), wl in zip(row, ws): R.paste(img, R.text_el(w, "inter", size, hot if i == curi else R.WHITE, 9), x + wl / 2, y + r * 78 - (39 if len(rows) == 2 else 0)); x += wl + 16
def raw(T):
    i = max([n for n, s in enumerate(R.SEGS) if T >= s[2]] or [0]); k, sp, a0, b0 = R.SEGS[i]; n1 = R.SEGS[i + 1][2] if i + 1 < len(R.SEGS) else R.TOTAL
    F_ = R.Fr(T); R.SC[k](F_, T, T - a0, n1 - a0); F_.flush(); return k, F_.img.convert("RGB")
def base(cfg): return Image.new("RGBA", (W, H), (8, 6, 7, 255))
def feather(h, f=110):
    m = np.full((h, W), 255, np.uint8); r = (np.linspace(0, 1, f) ** 1.5 * 255).astype(np.uint8); m[:f] = r[:, None]; m[-f:] = r[::-1][:, None]; return Image.fromarray(m)
FE = {}
def backdrop(fr, fx=960, dim=.62):
    """fundo tela-cheia: o próprio quadro, desfocado e escurecido (sem faixas nem texto)."""
    s = fr.resize((342, 192), Image.BILINEAR); x = int(min(max(fx / 1920 * 342, 54), 288)); s = s.crop((x - 54, 0, x + 54, 192)).resize((W, H), Image.BICUBIC)
    return Image.blend(s, Image.new("RGB", (W, H), (6, 4, 5)), dim)
def compose(cfg, T, B):
    k, fr = raw(T); m = mode(k, T)
    if m[0] == "s":
        fx0 = min(max(m[1], 360), 1560); im = backdrop(fr, fx0); s = fr.resize((2880, 1620), Image.LANCZOS); fx = fx0 * 1.5
        FE.setdefault(1620, feather(1620)); im.paste(s.crop((int(fx - 540), 0, int(fx + 540), 1620)), (0, 150), FE[1620])
    elif m[0] == "w":
        im = backdrop(fr); s = fr.resize((1600, 900), Image.LANCZOS); FE.setdefault(900, feather(900, 80)); o = m[1] if len(m) > 1 else 260; im.paste(s.crop((o, 0, o + 1080, 900)), (0, 480), FE[900])
    elif m[0] == "p":
        im = backdrop(fr, m[1], .93); s = fr.resize((2400, 1350), Image.LANCZOS); fx = m[1] * 1.25; FE.setdefault(1350, feather(1350, 90)); im.paste(s.crop((int(fx - 540), 0, int(fx + 540), 1350)), (0, 90), FE[1350])
    else:
        im = Image.new("RGB", (W, H), (8, 6, 7))
        for j, xc in enumerate(m[1:]):
            xc = min(max(xc, 335), 1585); c = fr.crop((int(xc - 335), 240, int(xc + 335), 835)).resize((1080, 960), Image.LANCZOS); im.paste(c, (0, j * 960))
        ImageDraw.Draw(im).rectangle((0, 955, W, 965), fill=(8, 6, 7)); im = im.convert("RGBA")
        if k in ("g7", "GAME2", "g8", "c5"):
            for j, s in enumerate(("A · NA PORTA", "B · NA COZINHA")): R.paste(im, R.Tx(s, 46, R.YEL, 7), 175 if j == 0 else 195, 250 + j * 960)
        if k in ("GAME1", "GAME2"):
            g0, g1 = R.SEG[k]; left = 6 - int(T - g0); frac = (T - g0) % 1.0; d = ImageDraw.Draw(im); cx, cy, Rr = W / 2, 960, 74
            d.ellipse((cx - Rr, cy - Rr, cx + Rr, cy + Rr), fill=(10, 10, 12), outline=R.WHITE, width=7); d.arc((cx - Rr, cy - Rr, cx + Rr, cy + Rr), -90, -90 + 360 * (1 - frac), fill=R.RED, width=12)
            R.paste(im, R.Tx(str(max(1, left)), 100, R.WHITE, 5), cx, cy - 4, 1, 1.0 + 0.25 * max(0, 1 - frac * 5))
    im = im.convert("RGBA")
    if k not in R.NOCAP and k != "g8": caption_v(im, T, 960 if m[0] == "st" else (1560 if m[0] == "p" else 1470))
    return im
def endcard(cfg, t, B):
    im = Image.new("RGBA", (W, H), (16, 6, 7, 255)); R.glow(im, 540, 900, 1000, (200, 20, 20), .22)
    el = R.Tx(cfg["end"], 110, R.WHITE, 10); R.paste(im, el, W / 2, 760, 1, min(1, (W - 100) / el.width) * R.back(t / .3))
    bx = Image.new("RGBA", (860, 150), R.RED + (255,)); ImageDraw.Draw(bx).text((430, 70), "HISTÓRIA COMPLETA NO CANAL", font=R.F("anton", 70), fill=R.WHITE, anchor="mm"); R.paste(im, bx, W / 2, 1010, 1, R.back((t - .5) / .3), -2)
    R.paste(im, R.text_el("Música: Kevin MacLeod (incompetech.com) — CC BY 4.0", "inter", 22, (150, 150, 150), 0), W / 2, 1560); return im
def make(n):
    cfg = SH[n]; B = base(cfg); out = f"/home/claude/longo1/v2_short{n}.mp4"; CARD = 2.4
    mx, _ = sf.read("/home/claude/longo1/mixn.wav", dtype="float32"); parts = []
    for (t0, t1) in cfg["rng"]:
        s = mx[int(t0 * SR):int(t1 * SR)].copy(); f = int(.05 * SR); s[:f] *= np.linspace(0, 1, f); s[-f * 4:] *= np.linspace(1, 0, f * 4); parts.append(s)
    hit, _ = sf.read("/home/claude/videos-sylence/assets/sfx/stinger_3.wav", dtype="float32"); hit = hit if hit.ndim == 1 else hit.mean(1); c = np.zeros(int(CARD * SR), np.float32); c[:min(len(c), len(hit))] += hit[:len(c)] * .5; parts.append(c)
    sf.write(f"/home/claude/longo1/s{n}.wav", np.concatenate(parts), SR)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"/home/claude/longo1/s{n}.wav",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5", "-shortest", out], stdin=subprocess.PIPE)
    for (t0, t1) in cfg["rng"]:
        for i in range(int(round((t1 - t0) * SR)) * FPS // SR): p.stdin.write(compose(cfg, t0 + i / FPS, B).convert("RGB").tobytes())
    for i in range(int(CARD * FPS)): p.stdin.write(endcard(cfg, i / FPS, B).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print(n, out)
if __name__ == "__main__":
    if sys.argv[1] == "prev":
        ims = []
        for n, T in ((1, 1.0), (1, 18.0), (2, a("a8") + 4), (2, a("a10") + 2), (3, a("b5") + 2), (3, a("b1") + 5), (4, a("d9") + 4), (4, a("d12") + 4), (5, a("GAME1") + 2.4), (5, a("e2") + 5), (6, a("GAME2") + 3.3), (6, a("g8") + 3.5)):
            ims.append(compose(SH[n], T, base(SH[n])).convert("RGB").resize((270, 480)))
        ims.append(endcard(SH[1], 2, base(SH[1])).convert("RGB").resize((270, 480)))
        c = Image.new("RGB", (270 * 7, 960))
        for i, im in enumerate(ims): c.paste(im, ((i % 7) * 270, (i // 7) * 480))
        c.save("/home/claude/longo1/chk2/prev_v2.jpg", quality=85)
        for n in SH: print(n, round(sum(t1 - t0 for t0, t1 in SH[n]["rng"]) + 3.2, 1))
    else:
        for n in sys.argv[1:]: make(int(n))
