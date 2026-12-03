"""Render do Contos Sombrosos — O ÁUDIO DAS 3:17.
python3 render.py short N   -> out/cap{N}.mp4 (1080x1920)
python3 render.py long      -> out/longo.mp4 (1920x1080)
"""
import sys, os, re, math, json, subprocess, functools, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.io import wavfile
sys.path.insert(0, "/home/claude/cs"); import story, tags
CLEAN = lambda t: re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", " ", t)).strip()

FPS = 30; SR = 44100
FD = "/home/claude/videos-sylence-v/assets/fonts/"
F_ANTON = FD + "Anton-Regular.ttf"; F_CAVEAT = FD + "Caveat-Bold.ttf"
F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; F_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"; F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
RED = (226, 30, 38); YEL = (255, 214, 64); WHITE = (245, 245, 245); GHOST = (150, 225, 235)
NOMES = {"VO": "VÓ CIDA", "VOA": "ÁUDIO · VÓ CIDA", "VOF": "LÁ FORA", "VOT": "VÓ CIDA · LIGAÇÃO", "JU": "JÚLIA", "JUF": "VOZ DA JÚLIA?",
         "MAEA": "ÁUDIO · MÃE", "MAET": "MÃE · LIGAÇÃO"}
CAPTXT = ["", "", "", "", "", "", "", ""]


@functools.lru_cache(None)
def font(p, s): return ImageFont.truetype(p, s)


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)


# ---------------- timeline ----------------
def words_timing(text, d):
    ws = text.split(); wts = []
    for w in ws:
        k = len(w) + 2
        if w[-1] in ",;:": k += 4
        if w[-1] in ".!?…": k += 7
        wts.append(k)
    a, b = 0.08, max(0.3, d - 0.18); tot = sum(wts); t = a; out = []
    for w, k in zip(ws, wts):
        out.append((w, t)); t += (b - a) * k / tot
    return out


def chunks(wt, maxw):
    out, cur = [], []
    for w, t in wt:
        cur.append((w, t))
        if len(cur) >= maxw or w[-1] in ".,!?:;…":
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def build(caps, mode):
    """segments: list of dict(start,dur,img,sp,text,ui,voice,cap_idx,kind)"""
    segs = []; t = 0.0
    for ci in caps:
        nome, beats = story.CAPS[ci]
        if mode == "long":
            segs.append(dict(kind="card", start=t, dur=3.0 if ci else 0.0, ci=ci, nome=nome, img=beats[0][0]))
            if ci: t += 3.0
        for bi, (img, sp, txt, ui) in enumerate(beats):
            if sp == "TXT":
                d = float(txt); v = None
            else:
                v = f"/home/claude/cs/vox2/c{ci}_{bi}.wav"; d = dur(v)
            gap = 0.12
            if sp != "N": gap = 0.25
            if ui.get("susto") or ui.get("knock"): gap = 0.6
            if bi + 1 < len(beats) and beats[bi + 1][1] != "N": gap = 0.22
            lead = 0.0
            if ui.get("knock"): pass
            segs.append(dict(kind="beat", start=t, dur=d + gap, img=img, sp=sp, text=CLEAN(tags.T[(ci, bi)]) if sp != "TXT" else "", ui=ui, voice=v, vdur=d, ci=ci, bi=bi))
            t += d + gap
        if mode == "short":
            segs.append(dict(kind="end", start=t, dur=3.2, ci=ci, img=beats[-1][0])); t += 3.2
    if mode == "long":
        segs.append(dict(kind="final", start=t, dur=8.0, img="notif", ci=caps[-1])); t += 8.0
    return segs, t


@functools.lru_cache(None)
def WT(voice):
    return [tuple(x) for x in json.load(open(voice.replace(".wav", ".json")))]


# ---------------- imagens ----------------
@functools.lru_cache(None)
def src(name):
    im = cv2.imread(f"/home/claude/cs/img/{name}.jpg")
    return cv2.cvtColor(im, cv2.COLOR_BGR2RGB)


@functools.lru_cache(None)
def wide_bg(name, W, H):
    im = src(name); b = cv2.resize(im, (W, W))[(W - H) // 2:(W - H) // 2 + H]
    b = cv2.GaussianBlur(b, (0, 0), 30) * 0.35
    FW = int(H * 4 / 3); m = np.ones(FW, np.float32); e = 70
    m[:e] = np.linspace(0, 1, e); m[-e:] = np.linspace(1, 0, e)
    return b.astype(np.float32), m[None, :, None], FW


def kenburns(name, W, H, p, seed, punch=0.0, shake=0.0):
    if W > H:
        bg, m, FW = wide_bg(name, W, H)
        fg = kenburns_(name, FW, H, p, seed, punch, shake, 1.0).astype(np.float32)
        out = bg.copy(); x0 = (W - FW) // 2
        out[:, x0:x0 + FW] = bg[:, x0:x0 + FW] * (1 - m) + fg * m
        return out.astype(np.uint8)
    return kenburns_(name, W, H, p, seed, punch, shake)


def kenburns_(name, W, H, p, seed, punch=0.0, shake=0.0, _=None):
    im = src(name); s0 = max(W, H) / im.shape[1]
    rnd = random.Random(seed)
    z = 1.04 + 0.10 * p + punch
    if seed % 2: z = 1.14 - 0.10 * p + punch
    s = s0 * z
    # pan dentro da folga
    fw, fh = im.shape[1] * s, im.shape[0] * s
    dx = (fw - W); dy = (fh - H)
    ax = rnd.uniform(0.35, 0.65); ay = rnd.uniform(0.3, 0.6)
    dirx = rnd.choice([-1, 1]) * 0.12
    cx = dx * min(1, max(0, ax + dirx * (p - 0.5))); cy = dy * ay
    if shake:
        cx += rnd.uniform(-1, 1) * shake * 0 + math.sin(p * 97) * shake; cy += math.cos(p * 83) * shake
    M = np.float32([[s, 0, -cx], [0, s, -cy]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


# ---------------- overlays (PIL RGBA) ----------------
def rrect(d, box, r, fill, outline=None, w=0): d.rounded_rectangle(box, r, fill=fill, outline=outline, width=w)


def stroke_text(d, xy, txt, f, fill, sw=6, anchor="mm", sf=(0, 0, 0)):
    d.text(xy, txt, font=f, fill=fill, stroke_width=sw, stroke_fill=sf, anchor=anchor)


@functools.lru_cache(None)
def cap_img(words, active, W, ghost, nome):
    """legenda: words tuple, active idx"""
    big = W >= 1900
    fs = 66 if big else 74
    f = font(F_BOLD, fs)
    im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sp = font(F_BOLD, fs).getlength(" ")
    lens = [f.getlength(w) for w in words]; tot = sum(lens) + sp * (len(words) - 1)
    lines = [list(range(len(words)))]
    if tot > W * 0.86:
        best = None
        for k in range(1, len(words)):
            a = sum(lens[:k]) + sp * (k - 1); b = sum(lens[k:]) + sp * (len(words) - k - 1)
            if best is None or max(a, b) < best[0]: best = (max(a, b), k)
        k = best[1]; lines = [list(range(k)), list(range(k, len(words)))]
    y0 = 150 if len(lines) == 1 else 105
    base = GHOST if ghost else WHITE
    for li, ln in enumerate(lines):
        lw = sum(lens[i] for i in ln) + sp * (len(ln) - 1); x = (W - lw) / 2; y = y0 + li * (fs + 14)
        for i in ln:
            col = (RED if not ghost else (255, 255, 255)) if i == active else base
            d.text((x, y), words[i], font=f, fill=col, stroke_width=7, stroke_fill=(0, 0, 0), anchor="lm")
            x += lens[i] + sp
    if nome:
        fn = font(F_BOLD, 30); tw = fn.getlength(nome)
        yy = y0 - 78 if len(lines) == 1 else y0 - 70
        rrect(d, ((W - tw) / 2 - 18, yy - 22, (W + tw) / 2 + 18, yy + 22), 10, (RED if not ghost else (30, 90, 100)) + (235,))
        d.text((W / 2, yy), nome, font=fn, fill=WHITE, anchor="mm")
    return im


def icon_mic(d, cx, cy, r, col):
    d.rounded_rectangle((cx - r * 0.35, cy - r * 0.8, cx + r * 0.35, cy + r * 0.25), r * 0.35, fill=col)
    d.arc((cx - r * 0.6, cy - r * 0.45, cx + r * 0.6, cy + r * 0.5), 0, 180, fill=col, width=max(2, int(r * 0.12)))
    d.line((cx, cy + r * 0.5, cx, cy + r * 0.8), fill=col, width=max(2, int(r * 0.12)))


@functools.lru_cache(None)
def notif_img(nome, sub, w):
    h = 150; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rrect(d, (0, 0, w - 1, h - 1), 34, (28, 30, 36, 235), (255, 255, 255, 40), 2)
    d.ellipse((24, 30, 114, 120), fill=(37, 180, 100)); icon_mic(d, 69, 78, 30, WHITE)
    d.text((138, 50), nome, font=font(F_BOLD, 38), fill=WHITE, anchor="lm")
    d.text((138, 100), sub, font=font(F_REG, 32), fill=(200, 200, 205), anchor="lm")
    d.text((w - 30, 50), "03:17", font=font(F_REG, 30), fill=(170, 170, 175), anchor="rm")
    return im


@functools.lru_cache(None)
def wave_of(voice, n=46):
    sr, x = wavfile.read(voice); x = x.astype(np.float32); x = x if x.ndim == 1 else x.mean(1)
    seg = np.array_split(np.abs(x), n); a = np.array([s.mean() for s in seg]); a = a / (a.max() + 1e-6)
    return tuple(float(v) for v in a)


def audio_img(nome, voice, prog, w):
    h = 170; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rrect(d, (0, 0, w - 1, h - 1), 40, (32, 44, 40, 240), (255, 255, 255, 30), 2)
    d.ellipse((24, 35, 124, 135), fill=(120, 120, 128)); d.text((74, 85), nome[0].upper(), font=font(F_BOLD, 52), fill=WHITE, anchor="mm")
    px = 160
    if prog < 1: d.rectangle((px, 62, px + 12, 108), fill=WHITE); d.rectangle((px + 22, 62, px + 34, 108), fill=WHITE)
    wv = wave_of(voice); x0 = px + 70; x1 = w - 40; n = len(wv); bw = (x1 - x0) / n
    for i, a in enumerate(wv):
        hh = 8 + 70 * a; x = x0 + i * bw
        col = (90, 200, 255) if i / n <= prog else (170, 175, 180)
        d.rounded_rectangle((x, 85 - hh / 2, x + bw * 0.55, 85 + hh / 2), 3, fill=col)
    d.text((x0, 150), nome, font=font(F_REG, 26), fill=(190, 200, 195), anchor="lm")
    return im


def chat_img(txt, n, w, lido):
    h = 130; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    t = txt[:n]; f = font(F_REG, 44); tw = f.getlength(txt) + 160
    x0 = w - tw
    rrect(d, (x0, 0, w - 1, h - 1), 30, (0, 92, 75, 245))
    d.text((x0 + 34, 62), t, font=f, fill=WHITE, anchor="lm")
    col = (80, 190, 255) if lido else (200, 200, 200)
    for k in (0, 14):
        d.line((w - 90 + k, 96, w - 80 + k, 106), fill=col, width=4); d.line((w - 80 + k, 106, w - 62 + k, 84), fill=col, width=4)
    return im


def tag_img(a, b, big):
    f1 = font(F_MONO, 40 if big else 44); f2 = font(F_MONO, 26 if big else 30)
    w = int(max(f1.getlength(a), f2.getlength(b)) + 60); h = 110
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, h), fill=(0, 0, 0, 150)); d.rectangle((0, 0, 7, h), fill=RED)
    d.text((26, 36), a, font=f1, fill=WHITE, anchor="lm"); d.text((26, 82), b, font=f2, fill=(240, 80, 80), anchor="lm")
    return im


@functools.lru_cache(None)
def titulo_img(W):
    big = W >= 1900
    im = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f1 = font(F_ANTON, 120 if not big else 130); f2 = font(F_ANTON, 120 if not big else 130)
    stroke_text(d, (W / 2, 110), "O ÁUDIO", f1, WHITE, 8)
    l2 = "DAS 3:17"; tw = f2.getlength(l2)
    d.rectangle((W / 2 - tw / 2 - 30, 200, W / 2 + tw / 2 + 30, 340), fill=RED)
    d.text((W / 2, 268), l2, font=f2, fill=WHITE, anchor="mm")
    return im


def header(W, ci, mode):
    s = f"O ÁUDIO DAS 3:17  ·  CAP. {ci + 1}/8" if mode == "short" else "CONTOS SOMBROSOS  ·  O ÁUDIO DAS 3:17"
    return s


@functools.lru_cache(None)
def static_txt(W, H, ci, mode):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if mode == "short":
        d.text((W / 2, 120), header(W, ci, mode), font=font(F_BOLD, 30), fill=(230, 230, 230, 200), anchor="mm")
        d.text((W / 2, H - 70), "história fictícia baseada no folclore · narração IA", font=font(F_REG, 26), fill=(200, 200, 200, 150), anchor="mm")
    else:
        d.text((40, 36), header(W, ci, mode), font=font(F_BOLD, 24), fill=(230, 230, 230, 170), anchor="lm")
        d.text((W / 2, H - 28), "história fictícia baseada no folclore · narração IA", font=font(F_REG, 22), fill=(200, 200, 200, 140), anchor="mm")
    return np.array(im)


def paste(frame, im, x, y, alpha=1.0):
    a = np.array(im) if not isinstance(im, np.ndarray) else im
    h, w = a.shape[:2]; H, W = frame.shape[:2]
    x, y = int(x), int(y)
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    sub = a[y0 - y:y1 - y, x0 - x:x1 - x]
    al = sub[..., 3:4].astype(np.float32) / 255 * alpha
    frame[y0:y1, x0:x1] = (frame[y0:y1, x0:x1] * (1 - al) + sub[..., :3] * al).astype(np.uint8)


@functools.lru_cache(None)
def vidro_img(W, txt):
    sz = 230
    while font(F_CAVEAT, sz).getlength(txt) > W * 0.86: sz -= 6
    f = font(F_CAVEAT, sz)
    im = Image.new("RGBA", (W, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W / 2, 200), txt, font=f, fill=(235, 240, 245, 235), anchor="mm")
    g = im.filter(ImageFilter.GaussianBlur(6)); g.alpha_composite(im.filter(ImageFilter.GaussianBlur(1.2)))
    return np.array(g)


@functools.lru_cache(None)
def card_img(W, H, ci, nome, kind):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    big = W >= 1900
    if kind == "card":
        d.text((W / 2, H / 2 - 70), f"CAPÍTULO {ci + 1}", font=font(F_SERIF, 52), fill=RED, anchor="mm")
        d.line((W / 2 - 160, H / 2 - 30, W / 2 + 160, H / 2 - 30), fill=RED, width=3)
        d.text((W / 2, H / 2 + 40), nome, font=font(F_SERIF, 96), fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    elif kind == "end":
        last = ci == 7
        y = H * 0.42
        if not last:
            d.text((W / 2, y - 120), "CONTINUA…", font=font(F_ANTON, 120), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
            tw = font(F_ANTON, 70).getlength(f"CAP. {ci + 2} · SIGA PRA VER") + 60
            d.rectangle((W / 2 - tw / 2, y - 10, W / 2 + tw / 2, y + 90), fill=RED)
            d.text((W / 2, y + 40), f"CAP. {ci + 2} · SIGA PRA VER", font=font(F_ANTON, 70), fill=WHITE, anchor="mm")
            d.text((W / 2, y + 190), "história completa no canal", font=font(F_BOLD, 46), fill=YEL, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
        else:
            box = (70, y - 260, W - 70, y + 260)
            rrect(d, box, 30, (10, 10, 12, 225), RED, 5)
            d.text((W / 2, y - 180), "VOCÊ TEM UMA", font=font(F_ANTON, 78), fill=WHITE, anchor="mm")
            d.text((W / 2, y - 90), "PALAVRA-CÓDIGO", font=font(F_ANTON, 92), fill=RED, anchor="mm")
            d.text((W / 2, y), "COM A SUA FAMÍLIA?", font=font(F_ANTON, 78), fill=WHITE, anchor="mm")
            d.text((W / 2, y + 100), "COMENTA SIM OU NÃO ↓", font=font(F_BOLD, 44), fill=YEL, anchor="mm")
            d.text((W / 2, y + 185), "o golpe da voz clonada é real", font=font(F_REG, 36), fill=(220, 220, 220), anchor="mm")
    return np.array(im)


@functools.lru_cache(None)
def final_long(W, H):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rrect(d, (W / 2 - 620, 150, W / 2 + 620, 760), 30, (10, 10, 12, 230), RED, 5)
    d.text((W / 2, 230), "O GOLPE DA VOZ CLONADA É REAL", font=font(F_ANTON, 70), fill=RED, anchor="mm")
    ls = ["Recebeu áudio pedindo ajuda ou dinheiro?", "1. Desligue e ligue você para a pessoa.", "2. Pergunte a palavra-código da família.",
          "3. Nunca fale essa palavra perto de estranhos."]
    for i, l in enumerate(ls): d.text((W / 2, 340 + i * 70), l, font=font(F_BOLD, 40), fill=WHITE, anchor="mm")
    d.text((W / 2, 660), "Você tem uma palavra-código? Comenta ↓", font=font(F_BOLD, 44), fill=YEL, anchor="mm")
    tw = font(F_BOLD, 44).getlength("INSCREVA-SE") + 70
    d.rounded_rectangle((W / 2 - tw / 2, 820, W / 2 + tw / 2, 900), 14, fill=RED)
    d.text((W / 2, 860), "INSCREVA-SE", font=font(F_BOLD, 44), fill=WHITE, anchor="mm")
    d.text((W / 2, 960), "toda semana uma lenda brasileira nova", font=font(F_REG, 30), fill=(210, 210, 210), anchor="mm")
    d.text((W / 2, 1010), "Música: Kevin MacLeod (incompetech.com) · CC BY 4.0", font=font(F_REG, 24), fill=(170, 170, 170), anchor="mm")
    return np.array(im)


def music_credit(W, H):
    im = Image.new("RGBA", (W, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W / 2, 30), "Música: Kevin MacLeod (incompetech.com) · CC BY 4.0", font=font(F_REG, 26), fill=(190, 190, 190, 200), anchor="mm")
    return np.array(im)


# ---------------- pós ----------------
def make_post(W, H):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vig = np.clip(1.15 - 0.55 * r ** 1.6, 0.25, 1.0)[..., None]
    rng = np.random.default_rng(1)
    grains = [rng.normal(0, 7, (H // 2, W // 2)).astype(np.int16) for _ in range(6)]
    grains = [cv2.resize(g, (W, H), interpolation=cv2.INTER_NEAREST)[..., None] for g in grains]
    return vig, grains


def render(mode, caps, out):
    W, H = (1080, 1920) if mode == "short" else (1920, 1080)
    segs, total = build(caps, mode)
    json.dump([{k: v for k, v in s.items()} for s in segs], open(out.replace(".mp4", "_tl.json"), "w"), ensure_ascii=False, default=str)
    vig, grains = make_post(W, H)
    N = int(math.ceil(total * FPS))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-tune", "animation", "-pix_fmt", "yuv420p", out.replace(".mp4", "_v.mp4")], stdin=subprocess.PIPE)
    # shots: imagens contínuas
    shot_id = []; prev = None; sid = -1
    for s in segs:
        key = (s["img"], s["kind"])
        if s["kind"] == "beat" and prev and prev == key: pass
        else: sid += 1
        shot_id.append(sid); prev = key
    shots = {}
    for s, i in zip(segs, shot_id):
        a = shots.setdefault(i, [s["start"], s["start"] + s["dur"]]); a[1] = s["start"] + s["dur"]
    si = 0
    for fi in range(N):
        t = fi / FPS
        while si + 1 < len(segs) and t >= segs[si + 1]["start"]: si += 1
        s = segs[si]; lt = t - s["start"]; sh = shots[shot_id[si]]; ps = (t - sh[0]) / max(0.1, sh[1] - sh[0])
        ui = s.get("ui", {})
        punch = 0.0; shake = 0.0
        if ui.get("susto"): punch = 0.08 * max(0, 1 - lt / 0.5)
        if ui.get("knock") and s["kind"] == "beat":
            for kt in knock_times(s):
                if 0 <= t - kt < 0.25: shake = 10 * (1 - (t - kt) / 0.25); punch += 0.015
        fr = kenburns(s["img"], W, H, ps, shot_id[si] * 7 + 3, punch, shake).astype(np.float32)
        # luz / flicker
        fl = 1.0 + 0.035 * math.sin(t * 13.7) * math.sin(t * 3.1)
        if ui.get("apagao"):
            k = min(1, max(0, (lt - 1.2) / 0.15)); fl_ = 0.25 if k >= 1 else (1 if int(lt * 30) % 3 else 0.4)
            if lt > 1.2: fl *= 0.22 + 0.05 * (int(t * 30) % 2) * (lt < 1.5)
        if s["kind"] == "card": fl *= 0.35
        if s["kind"] in ("end", "final"): fl *= 0.3
        if s["kind"] == "beat" and lt < 0.12 and ui.get("susto"): fl *= 1.6
        fr = fr * vig * fl
        fr = np.clip(fr, 0, 255).astype(np.uint8)
        # glitch nos sustos / vozes do Chamado
        if s["kind"] == "beat" and (ui.get("susto") or s["sp"] in ("VOF", "JUF")) and lt < 0.35 and fi % 2 == 0:
            o = 18; fr[:, o:, 0] = fr[:, :-o, 0]
            y = random.Random(fi).randint(0, H - 80); fr[y:y + 60] = np.roll(fr[y:y + 60], 40, axis=1)
        fr = np.ascontiguousarray(fr)
        paste(fr, static_txt(W, H, s["ci"], mode), 0, 0)
        if s["kind"] == "beat": draw_beat(fr, s, lt, t, W, H, mode)
        elif s["kind"] == "card":
            a = min(1, lt / 0.3) * min(1, (s["dur"] - lt) / 0.3); paste(fr, card_img(W, H, s["ci"], s["nome"], "card"), 0, 0, a)
        elif s["kind"] == "end":
            a = min(1, lt / 0.25); paste(fr, card_img(W, H, s["ci"], "", "end"), 0, int(30 * (1 - a)), a)
            if s["ci"] == 7: paste(fr, music_credit(W, H), 0, H - 150)
        elif s["kind"] == "final":
            a = min(1, lt / 0.4); paste(fr, final_long(W, H), 0, 0, a)
        if mode == "short" and s["ci"] != 7 and t > total - 3.2: pass
        if mode == "short" and t < total and s["kind"] != "end" and False: pass
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    return segs, total


def knock_times(s):
    # 3 batidas logo depois de "três batidas."
    t0 = s["start"] + s["vdur"] * 0.92
    return [t0, t0 + 0.42, t0 + 0.84]


def draw_beat(fr, s, lt, t, W, H, mode):
    ui = s["ui"]; big = mode == "long"
    # título
    if ui.get("titulo") and s["ci"] == 0 and lt < 3.4:
        a = min(1, lt / 0.15) * min(1, (3.4 - lt) / 0.3)
        paste(fr, titulo_img(W), 0, (H * 0.22 if not big else H * 0.30), a)
    if ui.get("titulo") and s["ci"] != 0 and mode == "short" and lt < 2.6:
        a = min(1, lt / 0.12) * min(1, (2.6 - lt) / 0.3)
        im = Image.new("RGBA", (W, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        nome = story.CAPS[s["ci"]][0]
        d.text((W / 2, 60), f"CAPÍTULO {s['ci'] + 1}", font=font(F_SERIF, 44), fill=RED, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
        d.text((W / 2, 140), nome, font=font(F_SERIF, 78), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
        paste(fr, np.array(im), 0, 230, a)
    if "lugar" in ui and lt < 4.5:
        a = min(1, lt / 0.2) * min(1, (4.5 - lt) / 0.4)
        paste(fr, np.array(tag_img(*ui["lugar"], big)), 0 if big else 40, (90 if big else 190) + (0 if "notif" not in ui else (0 if big else 190)), a)
    if "notif" in ui and lt < s["dur"]:
        w = 900 if not big else 760
        y = (200 if not big else 80) - 180 * max(0, 1 - lt / 0.25)
        paste(fr, np.array(notif_img(*ui["notif"], w)), (W - w) / 2 if not big else W - w - 50, y)
    if "audio" in ui:
        w = 900 if not big else 820
        prog = min(1, lt / max(0.1, s["vdur"]))
        paste(fr, np.array(audio_img(ui["audio"], s["voice"], prog, w)), (W - w) / 2 if not big else W - w - 50, H * 0.52 if not big else 120)
    if "chat" in ui:
        w = 760; n = int(max(0, lt - 3.0) / 0.07) + 0
        if lt > 3.0:
            paste(fr, np.array(chat_img(ui["chat"], n, w, lt > 3.0 + len(ui["chat"]) * 0.07 + 0.6)), (W - w) / 2 if not big else W - w - 60, H * 0.42 if not big else 150)
    if ui.get("gravando"):
        im = Image.new("RGBA", (620, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        rrect(d, (0, 0, 619, 109), 30, (28, 30, 36, 235))
        if int(t * 2) % 2: d.ellipse((30, 35, 70, 75), fill=(235, 40, 40))
        secs = [0, 1, 5, 20, 60]; k = min(4, int(lt / (s["vdur"] / 5)))
        d.text((95, 55), f"gravando áudio…  0:{secs[k]:02d}" if secs[k] < 60 else "gravando áudio…  1:00", font=font(F_BOLD, 38), fill=WHITE, anchor="lm")
        paste(fr, np.array(im), (W - 620) / 2 if not big else W - 680, H * 0.42 if not big else 150)
    if "real" in ui and lt > 1.0:
        im = Image.new("RGBA", (W, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font(F_ANTON, 56)
        tw = f.getlength(ui["real"]) + 50
        d.rectangle(((W - tw) / 2, 10, (W + tw) / 2, 100), fill=(255, 214, 64)); d.text((W / 2, 55), ui["real"], font=f, fill=(15, 15, 15), anchor="mm")
        paste(fr, np.array(im), 0, H * 0.30 if not big else 110, min(1, (lt - 1) / 0.2))
    if "palavra" in ui and lt > s["vdur"] * 0.55:
        im = Image.new("RGBA", (620, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 619, 259), fill=(242, 236, 214)); d.line((0, 70, 620, 70), fill=(220, 120, 120), width=2)
        d.text((310, 38), "a palavra:", font=font(F_MONO, 32), fill=(90, 90, 90), anchor="mm")
        d.text((310, 165), ui["palavra"], font=font(F_CAVEAT, 110), fill=(30, 40, 120), anchor="mm")
        im = im.rotate(-4, expand=True, resample=Image.BICUBIC)
        paste(fr, np.array(im), (W - im.width) / 2, H * 0.30 if not big else H * 0.18, min(1, (lt - s["vdur"] * 0.55) / 0.2))
    if "contador" in ui and lt > s["vdur"] * 0.3:
        im = Image.new("RGBA", (W, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font(F_BOLD, 52)
        txt = ui["contador"]; tw = f.getlength(txt) + 60
        rrect(d, ((W - tw) / 2, 10, (W + tw) / 2, 120), 50, (220, 30, 40, 240)); d.text((W / 2, 65), txt, font=f, fill=WHITE, anchor="mm")
        paste(fr, np.array(im), 0, H * 0.33 if not big else 120)
    if "call" in ui:
        im = Image.new("RGBA", (700, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        rrect(d, (0, 0, 699, 239), 40, (20, 22, 28, 230))
        d.ellipse((30, 50, 170, 190), fill=(110, 110, 120)); d.text((100, 120), ui["call"][0], font=font(F_BOLD, 70), fill=WHITE, anchor="mm")
        d.text((200, 85), ui["call"], font=font(F_BOLD, 54), fill=WHITE, anchor="lm")
        d.text((200, 160), "chamando" + "." * (int(t * 3) % 4), font=font(F_REG, 38), fill=(170, 220, 170), anchor="lm")
        paste(fr, np.array(im), (W - 700) / 2 if not big else W - 760, 190 if not big else 110)
    if "vidro" in ui:
        g = vidro_img(W, ui["vidro"]); k = min(1, lt / 1.6); cut = int(W * (0.12 + 0.8 * k))
        g2 = g.copy(); g2[:, cut:, 3] = 0
        paste(fr, g2, 0, H * 0.33 if not big else H * 0.3)
    # legenda
    if s["text"]:
        wt = WT(s["voice"]); ch = chunks(wt, 3 if not big else 5)
        cur = None
        for c in ch:
            if lt >= c[0][1] - 0.02: cur = c
        if cur and lt < s["vdur"] + 0.25:
            act = 0
            for i, (w, wt0) in enumerate(cur):
                if lt >= wt0: act = i
            ghost = s["sp"] in ("VOF", "JUF")
            nome = NOMES.get(s["sp"], "")
            im = cap_img(tuple(w for w, _ in cur), act, W, ghost, nome)
            paste(fr, np.array(im), 0, (H * 0.66 if not big else H - 300))


if __name__ == "__main__":
    mode = sys.argv[1]; os.makedirs("/home/claude/cs/out", exist_ok=True)
    if mode == "short":
        ci = int(sys.argv[2]); render("short", [ci], f"/home/claude/cs/out/cap{ci + 1}.mp4")
    else:
        render("long", list(range(8)), "/home/claude/cs/out/longo.mp4")


def preview(mode, caps, times, out):
    W, H = (1080, 1920) if mode == "short" else (1920, 1080)
    segs, total = build(caps, mode); vig, grains = make_post(W, H)
    ims = []
    for t in times:
        si = max(i for i, s in enumerate(segs) if s["start"] <= t); s = segs[si]; lt = t - s["start"]
        fr = (kenburns(s["img"], W, H, 0.5, si * 7 + 3).astype(np.float32) * vig)
        fr = np.ascontiguousarray(np.clip(fr + grains[0], 0, 255).astype(np.uint8))
        paste(fr, static_txt(W, H, s["ci"], mode), 0, 0)
        if s["kind"] == "beat": draw_beat(fr, s, lt, t, W, H, mode)
        elif s["kind"] == "end": paste(fr, card_img(W, H, s["ci"], "", "end"), 0, 0)
        elif s["kind"] == "card": paste(fr, card_img(W, H, s["ci"], s["nome"], "card"), 0, 0)
        elif s["kind"] == "final": paste(fr, final_long(W, H), 0, 0)
        ims.append(Image.fromarray(fr).resize((W // 3, H // 3)))
    n = len(ims); cols = min(n, 6 if mode == "short" else 3); rows = (n + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (W // 3), rows * (H // 3)))
    for i, im in enumerate(ims): sheet.paste(im, ((i % cols) * (W // 3), (i // cols) * (H // 3)))
    sheet.save(out); print(total)
