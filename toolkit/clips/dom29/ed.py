import sys, json, math, subprocess, re, difflib
sys.path.insert(0, "/home/claude/ed29"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/clips")
from engine import *
import clipedit as CE
import numpy as np, soundfile as sf
from nscript import SOSA
D = "/home/claude/ed29/"
J = json.load(open(D + "n/words.json")); SEGS = J["segs"]
PLACE = [0.0, 3.0, 6.66, 14.2, 18.45, 21.8]
TOTAL = PLACE[5] + (SEGS[5][1] - SEGS[5][0]) + 0.8
SH = [PLACE[i] - SEGS[i][0] for i in range(len(SEGS))]
MUSIC, MOFF = "Exhilarate", 0.0
HI = [(9.05, 14.1)]
GOLD = (255, 205, 60)
SRC = D + "sosa_hq.mp4"
def build_caps():
    caps = []
    for i, (s0, s1) in enumerate(SEGS):
        sw = re.findall(r"\S+", SOSA[i][0]); wh = [w for w in J["words"] if s0 - 0.15 <= w["t0"] < s1 + 0.05]
        a = [norm(x) for x in sw]; b = [norm(x["w"]) for x in wh]; tm = [None] * len(sw)
        for bl in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
            for k in range(bl.size): tm[bl.a + k] = (wh[bl.b + k]["t0"], wh[bl.b + k]["t1"])
        L = [max(1, len(norm(x))) for x in sw]; tot = sum(L); acc = 0
        for k in range(len(sw)):
            if tm[k] is None: st = s0 + (s1 - s0) * acc / tot; tm[k] = (st, st + (s1 - s0) * L[k] / tot)
            acc += L[k]
        for k in range(len(sw)): caps.append({"w": sw[k], "t0": max(s0, tm[k][0]) + SH[i], "t1": min(s1 + 0.2, tm[k][1]) + SH[i]})
    return caps
CAPS = build_caps()
def chunks():
    out, cur = [], []
    for k, w in enumerate(CAPS):
        cur.append(k); end = re.search(r"[.,!?:;…]$", w["w"]) is not None
        if len(cur) >= 3 or end or (k + 1 < len(CAPS) and CAPS[k + 1]["t0"] - w["t1"] > 0.35): out.append(cur); cur = []
    if cur: out.append(cur)
    return out
CH = chunks()
def caption(img, T):  # blocos de 2–3 palavras, palavra falada em amarelo (padrão 0.6)
    ch = None
    for c in CH:
        if CAPS[c[0]]["t0"] - 0.05 <= T < CAPS[c[-1]]["t1"] + 0.15: ch = c
    if not ch: return
    words = [re.sub(r"[.,!?:;…]+", "", CAPS[k]["w"]).upper() for k in ch]
    cur = max([k for k in ch if CAPS[k]["t0"] - 0.03 <= T] or [ch[0]])
    f = font("blk", 86); sp = 26; ws = [f.getlength(x) for x in words]; tot = sum(ws) + sp * (len(ws) - 1)
    if tot > W - 80: f = font("blk", int(86 * (W - 80) / tot)); ws = [f.getlength(x) for x in words]; tot = sum(ws) + sp * (len(ws) - 1)
    x = W / 2 - tot / 2; sc = 0.85 + 0.15 * back((T - CAPS[ch[0]]["t0"]) / 0.14)
    for k, wd, wl in zip(ch, words, ws):
        paste(img, text_el(wd, f, AMB if k == cur else WHITE, 9), x + wl / 2, H * 0.80, 1, sc); x += wl + sp
def wt(i, word):
    for w in CAPS:
        if PLACE[i] - 0.05 <= w["t0"] < PLACE[i] + 7 and norm(w["w"]).startswith(norm(word)): return w["t0"] - PLACE[i]
    return 0.5
def frames(src, t0, t1, fps):
    w, h = CE.probe(src)
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(t0), "-to", str(t1), "-i", src, "-r", str(fps), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = w * h * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield Image.frombuffer("RGB", (w, h), b).copy()
def grab(src, t): return next(frames(src, t, t + 0.1, 30))
TOPIC = "O GOL DO TETRA"
ST = {"g": (0, 0)}
def hud(img):
    paste(img, tag_box(TOPIC, 44, WHITE, INK), W / 2, 130, 1)
    ga, gb = ST["g"]
    paste(img, logo("PAL", 86), W / 2 - 190, 245, 1); paste(img, logo("EST", 86), W / 2 + 190, 245, 1)
    paste(img, chip(f"{ga} x {gb}", 64, INK, AMB if ga else WHITE), W / 2, 245, 1)
NET = grab(SRC, 8.95); ARMS = grab(SRC, 15.3)
def blurbg(fr, dim=150):
    b = fr.resize((int(fr.width * H / fr.height), H)); x = (b.width - W) // 2
    b = b.crop((x, 0, x + W, H)).filter(ImageFilter.GaussianBlur(18)).convert("RGBA")
    b.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, dim))); return b
def cup(h): return trophy(h, GOLD)
def render():
    out = D + "v.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    T = [0.0]; cuts = []
    def emit(img):
        caption(img, T[0])
        if T[0] > TOTAL - 2.5: paste(img, text_el(f"Música: {MUSIC.replace('_', ' ')} – Kevin MacLeod (incompetech.com) CC BY 4.0", font("sb", 26), (235, 235, 235), 3), W / 2, H - 70, 0.85)
        enc.stdin.write(img.convert("RGB").tobytes()); T[0] += 1 / 30
    def flash(img, t0, a=150):
        if 0 <= T[0] - t0 < 0.12: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(a * (1 - (T[0] - t0) / 0.12)))))
    def play(src, t0, t1, keys, until=None, speed=1.0, over=None, ar=0.5625, zoom=1.0, cy=0.5, fl=True):
        fps = 30 / speed; lt = t0; s0 = T[0]; cuts.append(s0); fr = None
        for fr in frames(src, t0, t1, fps):
            if until and T[0] >= until: break
            img, _, _ = CE.compose(fr, {"ar": ar, "cx_keys": keys, "zoom": zoom, "cy": cy}, lt=lt); img = img.convert("RGBA")
            if over: over(img, T[0] - s0, lt)
            hud(img)
            if fl: flash(img, s0)
            emit(img); lt += 1 / fps
        while until and T[0] < until:
            img, _, _ = CE.compose(fr, {"ar": ar, "cx_keys": keys, "zoom": zoom, "cy": cy}, lt=lt); img = img.convert("RGBA")
            if over: over(img, T[0] - s0, lt)
            hud(img); emit(img)
    # A — gancho (0–3.0): bola na rede congelada, zoom, "58 ANOS" + tranco em ~1 s
    s0 = T[0]; ST["g"] = (1, 0)
    while T[0] < PLACE[1]:
        t = T[0]; punch = 1.35 + (0.12 if t > 0.95 else 0.0) + 0.03 * t
        img, _, _ = CE.compose(NET, {"ar": 0.5625, "cx": 0.45, "cy": 0.55, "zoom": punch}); img = img.convert("RGBA")
        img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 70))); hud(img)
        sc = 1.0 + 0.05 * math.sin(min(t, 0.4) * 8)
        paste(img, txt("58 ANOS", 200, GOLD, 14), W / 2, 520, 1, sc, -3)
        paste(img, txt("EM 1 TOQUE", 120, WHITE, 12), W / 2, 690, 1, sc, -3)
        pop(img, stamp("ACABOU A ESPERA!", 90, GREEN), W / 2, 1180, t, 0.95, 0.2, -5)
        if 0.95 <= t < 1.07: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(170 * (1 - (t - 0.95) / 0.12)))))
        emit(img)
    ST["g"] = (0, 0)
    # B+C — o lance inteiro (3.0–9.05), 4:5 no centro (plano aberto) com fundo desfocado
    def b_over(img, t, lt):
        pop(img, chip("2º TEMPO • 7'", 56, INK, AMB), W / 2, 420, t, 0.0)
        if lt >= 7.55: pop(img, chip("ARIAS DESVIA", 62, INK, WHITE), W / 2, 1290, t, 7.55 - 3.0, 0.2, -3)
        if lt >= 8.05: pop(img, chip("SOSA DE PRIMEIRA!", 66, WHITE, GREEN), W / 2, 1290, t, 8.05 - 3.0, 0.2, 3)
        if lt >= 8.85:
            ST["g"] = (1, 0); u = lt - 8.85
            paste(img, txt("GOOOL", 190, AMB, 16), W / 2 + (10 * math.sin(u * 60) if u < 0.3 else 0), 560, 1, 0.6 + 0.4 * back(min(1, u / 0.25)), -5)
    play(SRC, 3.0, 9.1, [[3.0, 0.55], [6.0, 0.5], [8.0, 0.5], [9.1, 0.46]], until=9.05, over=b_over, ar=0.8, zoom=1.05)
    # D — música sobe: comemoração (9.05–14.1)
    def c_over(img, t, lt):
        img.alpha_composite(confetti(W, H, t)); pop(img, chip("RAMÓN SOSA", 74, INK, AMB), W / 2, 420, t, 0.15)
    play(SRC, 9.5, 10.6, [[9.5, 0.42], [10.5, 0.48]], until=10.6, over=c_over)
    def t_over(img, t, lt): pop(img, chip("A TORCIDA EXPLODE", 58, INK, WHITE), W / 2, 420, t, 0.1)
    play(SRC, 10.5, 12.5, [[10.5, 0.5], [12.5, 0.5]], until=12.6, over=t_over)
    def a_over(img, t, lt):
        img.alpha_composite(confetti(W, H, t + 1.0)); pop(img, stamp("TETRA!", 150, GREEN), W / 2, 600, t, 0.3, 0.25, -6)
    play(SRC, 14.4, 16.0, [[14.4, 0.52], [16.0, 0.58]], until=14.15, over=a_over)
    # E — replay em câmera lenta (14.2–18.45)
    def r_over(img, t, lt):
        paste(img, chip("REPLAY", 50, INK, AMB), W / 2, 420, 1)
        if lt >= 7.55: pop(img, chip("ARIAS", 70, INK, WHITE), 300, 1290, t, (7.55 - 7.0) / 0.5, 0.2, -4)
        if lt >= 8.05: pop(img, chip("SOSA", 70, WHITE, GREEN), 780, 1290, t, (8.05 - 7.0) / 0.5, 0.2, 4)
    play(SRC, 7.0, 9.2, [[7.0, 0.52], [8.0, 0.5], [9.2, 0.46]], until=PLACE[4], speed=0.5, over=r_over, ar=0.8, zoom=1.15, cy=0.55)
    # F — placar e tetra (18.45–21.8)
    s0 = T[0]; cuts.append(s0); BG = blurbg(ARMS, 140)
    while T[0] < PLACE[5]:
        t = T[0] - s0; img = BG.copy(); img.alpha_composite(rays(W, H, W / 2, 700, T[0], (255, 220, 140), 14, 40))
        pop(img, logo("PAL", 210), W / 2 - 290, 560, t, 0.0); pop(img, logo("EST", 210), W / 2 + 290, 560, t, 0.1)
        pop(img, txt("1 x 0", 170, WHITE), W / 2, 560, t, 0.2)
        pop(img, chip("ESTÁDIO CENTENÁRIO • MONTEVIDÉU", 44, INK, WHITE), W / 2, 760, t, wt(4, "centenário") - 0.3)
        tt = wt(4, "tetracampeão") - 0.3
        for k, yr in enumerate(["1999", "2020", "2021", "2026"]):
            x = W / 2 + (k - 1.5) * 230
            pop(img, cup(170 if k < 3 else 210), x, 1020, t, tt + 0.1 * k, 0.25, (-4, 4)[k % 2])
            pop(img, chip(yr, 44, INK, GOLD if k == 3 else WHITE), x, 1170, t, tt + 0.1 * k + 0.1)
        if t > tt + 0.4: img.alpha_composite(confetti(W, H, t - tt))
        flash(img, s0); paste(img, tag_box(TOPIC, 44, WHITE, INK), W / 2, 130, 1); emit(img)
    # G — pergunta (21.8–fim)
    s0 = T[0]; cuts.append(s0); BG2 = blurbg(NET, 160)
    while T[0] < TOTAL:
        t = T[0] - s0; img = BG2.copy(); flash(img, s0)
        pop(img, txt("QUAL GOL DE FINAL", 96, WHITE), W / 2, 420, t, 0.1); pop(img, txt("FOI O MAIOR?", 130, AMB), W / 2, 560, t, 0.3)
        opts = [("BRENO LOPES", "2020", "breno"), ("DEYVERSON", "2021", "deyverson"), ("SOSA", "2026", "sosa")]
        for k, (nm, yr, key) in enumerate(opts):
            y = 790 + k * 200; t0 = wt(5, key) - 0.15
            pop(img, chip(f"{nm}  •  {yr}", 72, INK if k < 2 else WHITE, WHITE if k < 2 else GREEN), W / 2, y, t, t0, 0.25, (-2, 2, -2)[k])
        pop(img, chip("COMENTA O NOME", 64, INK, AMB), W / 2, 1420, t, wt(5, "comenta") - 0.15, 0.25, -3)
        paste(img, tag_box(TOPIC, 44, WHITE, INK), W / 2, 130, 1); emit(img)
    enc.stdin.close(); enc.wait()
    json.dump(cuts, open(D + "cuts.json", "w"))
def mix():
    SR = 44100; N = int(TOTAL * SR)
    a, sr = sf.read(D + "n/narr.wav", dtype="float32")
    if a.ndim > 1: a = a.mean(1)
    vo = np.zeros(N, np.float32)
    for i, (s0, s1) in enumerate(SEGS):
        seg = a[int(s0 * sr): int((s1 + 0.05) * sr)]; k = int(PLACE[i] * SR); vo[k:k + len(seg)] += seg[:max(0, N - k)]
    subprocess.run(f"ffmpeg -loglevel error -y -ss {MOFF} -t {TOTAL + 1} -i /home/claude/ep1/music/{MUSIC}.mp3 -ac 1 -ar 44100 {D}mus.wav", shell=True, check=True)
    m, _ = sf.read(D + "mus.wav", dtype="float32"); m = np.pad(m, (0, max(0, N - len(m))))[:N]
    m = m / (np.sqrt((m ** 2).mean()) + 1e-9) * 0.16
    t = np.arange(N) / SR; g = np.full(N, 0.22, np.float32)
    for a0, a1 in HI: g[(t >= a0) & (t < a1)] = 1.0
    g = np.convolve(g, np.ones(8820) / 8820, "same")
    fi = int(0.3 * SR); g[:fi] *= np.linspace(0, 1, fi); fo = int(0.8 * SR); g[-fo:] *= np.linspace(1, 0, fo)
    m = m * g
    sys.path.insert(0, "/home/claude/work/sfx"); import sfxlib
    fx = np.zeros(N, np.float32)
    def add(name, at, gn):
        s = sfxlib.load(name) * gn; k = int(max(0, at) * SR); e = min(N, k + len(s)); fx[k:e] += s[:e - k]
    for c in json.load(open(D + "cuts.json"))[1:]: add("whoosh_2", c - 0.1, 0.12)
    add("whoosh_boom", 0.0, 0.3); add("tambor_impacto", 0.95, 0.4)
    add("apito_curto", PLACE[1], 0.15)
    add("chute_bola_1", 3.0 + (7.55 - 3.0), 0.25); add("chute_bola_2", 3.0 + (8.1 - 3.0), 0.3)
    add("riser", 9.05 - 1.6, 0.18)
    add("torcida_grita_gol", 3.0 + (8.85 - 3.0), 0.4); add("tambor_impacto", 3.0 + (8.85 - 3.0), 0.4)
    add("torcida_comemora", 10.6, 0.3); add("ding", 14.1 + 0.3, 0.2)
    add("tambor_impacto", PLACE[4] + 0.2, 0.3); add("ding", PLACE[4] + wt(4, "tetracampeão"), 0.25)
    for k in range(3): add("whoosh_1", PLACE[5] + wt(5, ["breno", "deyverson", "sosa"][k]) - 0.15, 0.15)
    out = vo + m + fx; out /= max(1.0, np.abs(out).max() / 0.98)
    sf.write(D + "mix.wav", out, SR)
    subprocess.run(f"ffmpeg -loglevel error -y -i {D}mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 {D}mixn.wav", shell=True, check=True)
    subprocess.run(f"ffmpeg -loglevel error -y -i {D}v.mp4 -i {D}mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest {D}final.mp4", shell=True, check=True)
if __name__ == "__main__":
    if sys.argv[1] == "render": render(); mix()
    elif sys.argv[1] == "mix": mix()
