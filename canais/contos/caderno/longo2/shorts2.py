"""Shorts 9:16 da Página 2: cada um é uma regra/história completa (40–60 s). Tela cheia (cena ampliada + fundo desfocado do próprio quadro),
regra escrita só no 1º segundo, legenda palavra a palavra, cartela final. Sem título fixo, sem etiqueta de falante, sem aviso queimado."""
import sys, re, math, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, "/home/claude/longo2"); import film as R
R.SHORT = True; R.timer = lambda *a, **k: None
W, H, FPS, SR = 1080, 1920, 30, 44100; a = lambda k: R.SEG[k][0]; wt = R.wt
KEYS = [s[0] for s in R.SEGS]
def nx(k):
    i = KEYS.index(k); return R.SEGS[i + 1][2] if i + 1 < len(R.SEGS) else R.TOTAL
def ks(*kk): return [(a(k), nx(k)) for k in kk]
def merge(r):
    out = []
    for t0, t1 in r:
        if out and abs(out[-1][1] - t0) < .05: out[-1] = (out[-1][0], t1)
        else: out.append((t0, t1))
    return out
SH = {
 1: dict(rule=("REGRA DA VÓ:", "NUNCA DURMA COM", "OS PÉS PRA PORTA"), rng=ks("c2", "c3", "c4", "c5") + ks("g8", "GAME2", "g9"), end="QUAL DELAS É A SUA MÃE?"),
 2: dict(rule=("UM ÁUDIO DA VÓ", "QUE MORREU HÁ 1 MÊS", "ÀS 3 DA MANHÃ"), rng=ks("d1", "d2", "d3") + [(wt("d11", "olha", 5) - .15, nx("d11"))] + ks("GAME1", "e1"), end="VOCÊ ACERTOU?"),
 3: dict(rule=("SE A SUA MÃE BATER", "NA JANELA DE MADRUGADA:", "OLHA OS BRINCOS"), rng=ks("d8", "d9", "d10", "d11", "GAME1", "e1", "e3"), end="VOCÊ ABRIRIA A JANELA?"),
 4: dict(rule=("REGRA DA VÓ:", "PÉS PRA PORTA É", "POSIÇÃO DE DEFUNTO"), rng=ks("a5", "a6", "a9", "a10", "b2", "b3", "b4", "b6"), end="QUEM ANDOU NO CORREDOR?"),
 5: dict(rule=("CORPO-SECO:", "NEM A TERRA", "QUIS ELE"), rng=ks("f2", "f3", "f4") + [(wt("f8", "olha", 11) - .15, nx("f8"))] + ks("GAME2", "g9"), end="VOCÊ OLHOU O CHÃO?"),
 6: dict(rule=("SE A SUA MÃE TE MANDAR", "DORMIR ÀS 3 DA MANHÃ:", "OLHA O CHÃO"), rng=ks("g3", "g4", "g5", "g8", "GAME2", "g9", "JUMP"), end="E AGORA?"),
 7: dict(rule=("SE TE PUXAREM", "PELOS PÉS:", "SAL GROSSO"), rng=ks("f8", "g10", "g11", "g12", "g13", "g14"), end="VOCÊ TERIA CORAGEM?"),
 8: dict(rule=("UMA FOTO SUA DORMINDO", "MANDADA PELA VÓ", "QUE JÁ MORREU"), rng=ks("h4", "h5", "h6", "REAL", "r1"), end="SUA VÓ FALAVA ISSO?"),
}
for c in SH.values(): c["rng"] = merge(c["rng"])
PH = {"c5", "d1", "d4", "h5"}
def mode(k, T):
    if k in ("GAME1", "e1"): return ("st", 175)
    if k in ("GAME2", "g9"): return ("st", 215)
    if k == "d11": return ("p", 960) if T < wt("d11", "olha", 5) - .2 else ("st", 175)
    if k == "g8": return ("s", 700) if T < wt("g8", "outra", 4) - .2 else ("st", 215)
    if k in PH: return ("p", 960)
    if k == "c4": return ("s", 900) if T < wt("c4", "celular", 2.5) - .2 else ("p", 960)
    if k == "d2": return ("p", 960) if T < wt("d2", "sua", 4.2) - .2 else ("s", 960)
    if k == "d3": return ("s", 760)
    if k == "d10": return ("s", 1430) if T < wt("d10", "voce", 3.5) - .2 else ("p", 960)
    if k == "h4": return ("s", 1200) if T < wt("h4", "na", 4) - .2 else ("p", 960)
    if k == "h6": return ("p", 960) if T < wt("h6", "virada", 5) - 1.5 else ("s", 960)
    if k in ("c3", "g4", "c6"): return ("s", 980)
    if k == "g5": return ("s", 980) if T < wt("g5", "mas", 2.5) - .2 else (("f",) if T < wt("g5", "esqueceu", 11.5) - .2 else ("s", 1100))
    if k == "b4": return ("f",)
    if k == "g1": return ("s", 960) if wt("g1", "cama", 7) - .3 <= T < wt("g1", "pelo", 9) - .3 else ("f",)
    if k == "g7": return ("s", 960)
    if k == "g8" and T < wt("g8", "outra", 4) - .2: return ("w",)
    if k in ("f2", "f3", "f5"): return ("s", 1100) if T < wt(k, {"f2": "lazaro", "f3": "enterraram", "f5": "puxa"}[k], 3) - .2 else ("s", 960)
    if k in ("f8", "r1", "a5", "h7"): return ("f",)
    if k == "a6": return ("f",) if T < wt("a6", "reparou", 4) - .3 else ("s", 960)
    if k in ("a9",): return ("s", 1300) if T < wt("a9", "arrastou", 4.5) - .3 else ("s", 960)
    if k in ("a10",): return ("s", 1250)
    if k in ("b3",): return ("s", 1300)
    if k in ("b6", "b4", "b2", "d8", "d9", "e2", "e3", "g10", "g3", "JUMP", "REAL"): return ("s", 960)
    if k in ("g11", "g12"): return ("s", 1100) if k == "g12" or T >= wt("g11", "jogou", 5) - .2 else ("s", 960)
    if k == "g13": return ("s", 1100) if T < wt("g13", "caramelo", 4) - .2 else (("s", 1060) if T < wt("g13", "sua", 7) - .2 else ("w",))
    if k == "g14": return ("w",)
    if k == "f4": return ("s", 850)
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
        size = 70; f = R.fI(size); ws = [f.getlength(w) for _, w in row]; tot = sum(ws) + 16 * (len(ws) - 1)
        if tot > W - 120: size = int(70 * (W - 120) / tot); f = R.fI(size); ws = [f.getlength(w) for _, w in row]; tot = sum(ws) + 16 * (len(ws) - 1)
        x = W / 2 - tot / 2
        for (i, w), wl in zip(row, ws): R.paste(img, R.text_el(w, "inter", size, hot if i == curi else R.WHITE, 9), x + wl / 2, y + r * 84 - (42 if len(rows) == 2 else 0)); x += wl + 16
def raw(T):
    i = max([n for n, s in enumerate(R.SEGS) if T >= s[2]] or [0]); k, sp, a0, b0 = R.SEGS[i]; n1 = R.SEGS[i + 1][2] if i + 1 < len(R.SEGS) else R.TOTAL
    F_ = R.Fr(T); R.SC[k](F_, T, T - a0, n1 - a0); F_.flush(); return k, F_.img.convert("RGB")
def feather(h, f=110):
    m = np.full((h, W), 255, np.uint8); r = (np.linspace(0, 1, f) ** 1.5 * 255).astype(np.uint8); m[:f] = r[:, None]; m[-f:] = r[::-1][:, None]; return Image.fromarray(m)
FE = {}
def backdrop(fr, fx=960, dim=.78):
    s = fr.resize((342, 192), Image.BILINEAR); x = int(min(max(fx / 1920 * 342, 54), 288)); s = s.crop((x - 54, 0, x + 54, 192)).resize((W, H), Image.BICUBIC)
    return Image.blend(s, Image.new("RGB", (W, H), (6, 4, 5)), dim)
def compose(T, t_in):
    k, fr = raw(T); m = mode(k, T); capy = 1500
    if m[0] == "s":
        fx0 = min(max(m[1], 360), 1560); im = backdrop(fr, fx0); s = fr.resize((2880, 1620), Image.LANCZOS); fx = fx0 * 1.5
        FE.setdefault(1620, feather(1620)); im.paste(s.crop((int(fx - 540), 0, int(fx + 540), 1620)), (0, 150), FE[1620])
    elif m[0] in ("w", "f"):
        im = backdrop(fr, 960, .9 if m[0] == "f" else .62); s = fr.crop((300, 0, 1620, 1080)).resize((1080, 884), Image.LANCZOS) if m[0] == "f" else fr.resize((1600, 900), Image.LANCZOS).crop((260, 0, 1340, 900))
        FE.setdefault(s.height, feather(s.height, 60)); im.paste(s, (0, (H - s.height) // 2 - 80), FE[s.height]); capy = 1450
    elif m[0] == "p":
        im = backdrop(fr, m[1], .93); s = fr.resize((2400, 1350), Image.LANCZOS); fx = m[1] * 1.25; FE.setdefault(1350, feather(1350, 90)); im.paste(s.crop((int(fx - 540), 0, int(fx + 540), 1350)), (0, 90), FE[1350]); capy = 1580
    else:
        y0 = m[1]; im = Image.new("RGB", (W, H), (8, 6, 7))
        for j, xc in enumerate((480, 1440)):
            c = fr.crop((xc - 480, 0, xc + 480, 1080)); bgc = c.resize((108, 96)).filter(ImageFilter.GaussianBlur(4)).resize((1080, 960)); im.paste(Image.blend(bgc, Image.new("RGB", (1080, 960)), .5), (0, j * 960))
            im.paste(c.resize((853, 960), Image.LANCZOS), (113, j * 960))
        ImageDraw.Draw(im).rectangle((0, 952, W, 968), fill=(8, 6, 7)); im = im.convert("RGBA")
        if k in ("GAME1", "GAME2"):
            g0, g1 = R.SEG[k]; left = 6 - int(T - g0); frac = (T - g0) % 1.0; d = ImageDraw.Draw(im); cx, cy, Rr = W - 100, 960, 70
            d.ellipse((cx - Rr, cy - Rr, cx + Rr, cy + Rr), fill=(10, 10, 12), outline=R.WHITE, width=7); d.arc((cx - Rr, cy - Rr, cx + Rr, cy + Rr), -90, -90 + 360 * (1 - frac), fill=R.RED, width=12)
            R.paste(im, R.Tx(str(max(1, left)), 100, R.WHITE, 5), cx, cy - 4, 1, 1.0 + 0.25 * max(0, 1 - frac * 5))
        R.paste(im, R.Tx("QUAL É A SUA MÃE?", 84, R.WHITE, 9), W / 2 - (60 if k in ("GAME1", "GAME2") else 0), 960); capy = 1850
    im = im.convert("RGBA")
    if k not in R.NOCAP: caption_v(im, T, capy)
    return im
def rulecard(im, cfg, t):
    if t > 2.6: return
    al = 1.0 if t < 2.2 else max(0, 1 - (t - 2.2) / .4); l1, l2, l3 = cfg["rule"]
    bx = Image.new("RGBA", (W - 80, 330), (14, 10, 8, int(215 * al))); R.paste(im, bx, W / 2, 330)
    R.paste(im, R.Tx(l1, 64, R.YEL, 7), W / 2, 220, al); R.paste(im, R.Tx(l2, 76, R.WHITE, 8), W / 2, 320, al, min(1, 960 / R.Tx(l2, 76, R.WHITE, 8).width)); R.paste(im, R.Tx(l3, 86, R.RED, 9), W / 2, 420, al, min(1, 960 / R.Tx(l3, 86, R.RED, 9).width))
def endcard(cfg, t):
    im = Image.new("RGBA", (W, H), (16, 6, 7, 255)); R.glow(im, 540, 900, 1000, (200, 20, 20), .22)
    el = R.Tx(cfg["end"], 110, R.WHITE, 10); R.paste(im, el, W / 2, 760, 1, min(1, (W - 100) / el.width) * R.back(t / .3))
    bx = Image.new("RGBA", (940, 150), R.RED + (255,)); ImageDraw.Draw(bx).text((470, 70), "A PÁGINA COMPLETA TÁ NO CANAL", font=R.F("anton", 64), fill=R.WHITE, anchor="mm"); R.paste(im, bx, W / 2, 1010, 1, R.back((t - .5) / .3), -2)
    R.paste(im, R.text_el("O Caderno da Vó · Página 2", "inter", 40, (230, 200, 160), 0), W / 2, 1180, min(1, max(0, (t - .8) / .4)))
    R.paste(im, R.text_el("Música: Kevin MacLeod (incompetech.com) — CC BY 4.0", "inter", 22, (150, 150, 150), 0), W / 2, 1560); return im
def make(n):
    cfg = SH[n]; out = f"/home/claude/longo2/P2_short{n}.mp4"; CARD = 2.4
    mx, _ = sf.read("/home/claude/longo2/mixn.wav", dtype="float32"); mx = mx if mx.ndim == 1 else mx.mean(1); parts = []
    for (t0, t1) in cfg["rng"]:
        s = mx[int(t0 * SR):int(t1 * SR)].copy(); f = int(.05 * SR); s[:f] *= np.linspace(0, 1, f); s[-f * 4:] *= np.linspace(1, 0, f * 4); parts.append(s)
    hit, _ = sf.read("/home/claude/vs/assets/sfx/stinger_3.wav", dtype="float32"); hit = hit if hit.ndim == 1 else hit.mean(1); c = np.zeros(int(CARD * SR), np.float32); c[:min(len(c), len(hit))] += hit[:len(c)] * .5; parts.append(c)
    wh, _ = sf.read("/home/claude/vs/assets/sfx/whoosh_2.wav", dtype="float32"); wh = wh if wh.ndim == 1 else wh.mean(1)
    for j in range(1, len(parts) - 1):
        L = min(len(wh), int(.05 * SR) + len(parts[j])); parts[j][:max(0, L - int(.05 * SR))] += wh[int(.05 * SR):L] * .35
    sf.write(f"/home/claude/longo2/s{n}.wav", np.concatenate(parts), SR)
    if len(sys.argv) > 1 and sys.argv[1] == "audio":
        subprocess.run(f"ffmpeg -v error -y -i {out} -i /home/claude/longo2/s{n}.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -af loudnorm=I=-14:TP=-1.5 -shortest /tmp/re{n}.mp4 && mv /tmp/re{n}.mp4 {out}", shell=True, check=True); print("audio", n); return
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"/home/claude/longo2/s{n}.wav",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-14:TP=-1.5", "-shortest", out], stdin=subprocess.PIPE)
    tt = 0.0
    for (t0, t1) in cfg["rng"]:
        for i in range(int(round((t1 - t0) * FPS))):
            im = compose(t0 + i / FPS, tt); rulecard(im, cfg, tt); p.stdin.write(im.convert("RGB").tobytes()); tt += 1 / FPS
    for i in range(int(CARD * FPS)): p.stdin.write(endcard(cfg, i / FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print(n, out, round(tt + CARD, 1))
def sheet(n, step=2.0):
    cfg = SH[n]; ims = []; tt = 0.0; nxt = 0.0
    for (t0, t1) in cfg["rng"]:
        T = t0
        while T < t1:
            if tt + (T - t0) >= nxt:
                im = compose(T, 0); rulecard(im, cfg, tt + T - t0); ims.append(im.convert("RGB").resize((216, 384))); nxt += step
            T += 1 / FPS
        tt += t1 - t0
    ims.append(endcard(cfg, 1.5).convert("RGB").resize((216, 384)))
    c = Image.new("RGB", (216 * 10, 384 * ((len(ims) + 9) // 10)))
    for i, im in enumerate(ims): c.paste(im, ((i % 10) * 216, (i // 10) * 384))
    c.save(f"/tmp/short{n}_sheet.jpg", quality=75)
if __name__ == "__main__":
    if sys.argv[1] == "audio":
        for n in sys.argv[2:]: make(int(n))
    elif sys.argv[1] == "sheet":
        for n in sys.argv[2:]: sheet(int(n))
    else:
        for n in sys.argv[1:]: make(int(n))
