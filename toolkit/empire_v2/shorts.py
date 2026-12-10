"""Shorts 9:16 do Empire Math. Uso: python3 shorts.py voz | render s1 [s2..]"""
import sys, os, json, subprocess
sys.path.insert(0, "/home/claude/em")
import numpy as np, soundfile as sf
import voz, render as R
from shorts_rot import SHORTS
import shorts_rot as SR_
import roteiro as RT
OUT = "/home/claude/em/shorts"; FPS = 30
TRACKS = SR_.TRACKS
TNAME = SR_.TNAME
ENDSPEC = ("big", "FULL STORY", "full breakdown on the channel")


def do_voz(ids):
    for sid, when, title, ph, sents in SHORTS:
        if ids and sid not in ids: continue
        t = voz.build(f"{OUT}/{sid}", [s for _, s in sents], rate=1.04, gap=0.22)
        print(sid, round(t, 1))


def caption(img, E, words, tt):
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    # bloco de até 3 palavras em volta da palavra atual
    cur = None
    for i, w in enumerate(words):
        if w["t0"] <= tt < w["t1"] + 0.12: cur = i
    if cur is None: return
    bid = words[cur]["blk"]; blk = [w for w in words if w["blk"] == bid]; b0 = words.index(blk[0])
    f = E.fb(E.S(104)); sp = f.getlength(" ")
    tw = sum(f.getlength(w["w"].upper()) for w in blk) + sp * (len(blk) - 1)
    while tw > E.W * 0.9: f = E.fb(f.size - 6); sp = f.getlength(" "); tw = sum(f.getlength(w["w"].upper()) for w in blk) + sp * (len(blk) - 1)
    x = E.W / 2 - tw / 2; y = E.H * 0.865
    for k, w in enumerate(blk):
        s = w["w"].upper(); c = E.YEL if b0 + k == cur else (255, 255, 255)
        d.text((x, y), s, font=f, fill=c, anchor="lm", stroke_width=8, stroke_fill=(0, 0, 0)); x += f.getlength(s) + sp


def render(sid):
    import engine as E
    from PIL import Image, ImageDraw
    E.setsize(1080, 1920); E.PH.update(RT.PHOTOS)
    rec = [s for s in SHORTS if s[0] == sid][0]; _, when, title, ph, sents = rec
    sj = json.load(open(f"{OUT}/{sid}/segs.json")); segs = sj["segs"]; tot = sj["total"] + 0.8
    sc = []
    for i, (spec, txt) in enumerate(sents):
        a = 0 if i == 0 else segs[i]["t0"] - 0.1; b = tot if i == len(sents) - 1 else segs[i + 1]["t0"] - 0.1
        if spec[0] == "end": spec = ENDSPEC
        sc.append((spec, a, b))
    words = []; nb = 0
    for sg in segs:
        for q, w in enumerate(sg["words"]):
            if q % 3 == 0: nb += 1
            w = dict(w); w["blk"] = nb; words.append(w)
    k = int(sid[1:]) - 1; track, moff = TRACKS[k % len(TRACKS)]
    N = int(tot * FPS); d = f"{OUT}/{sid}"
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", f"{d}/v.mp4"], stdin=subprocess.PIPE)
    j = 0
    for f in range(N):
        tt = f / FPS
        while j < len(sc) - 1 and tt >= sc[j][2]: j += 1
        spec, a, b = sc[j]; t = tt - a
        if j == 0 and spec[0] == "count": t += 2.0  # gancho: número já cheio no 1º frame
        elif j == 0: t += 0.6
        bgp = ph if spec[0] in ("quote",) else None  # v3: números no papel
        img = E.frame(tuple(spec), t, b - a, tt + 3 * k, "", bgp)
        if spec[0] not in ("plane", "photo"):
            z = 1 + 0.05 * min(1, t / max(b - a, 1)); w2, h2 = 1080 / z, 1920 / z
            img = img.crop((int((1080 - w2) / 2), int((1920 - h2) / 2), int((1080 + w2) / 2), int((1920 + h2) / 2))).resize((1080, 1920), Image.BILINEAR)
        hk = getattr(SR_, "HOOKS", {}).get(sid, getattr(SR_, "HOOK0", None))
        if j == 0 and hk and sid in getattr(SR_, "HOOKS", {}): img = E.hook0(img, hk)
        dr = ImageDraw.Draw(img)
        dr.text((540, 110), SR_.HEADER, font=E.fb(56), fill=E.GOLD, anchor="mm")
        caption(img, E, words, tt)
        if tt > tot - 2.6: dr.text((540, 1880), E.MUSIC_CREDIT + " — " + TNAME[track], font=E.fi(22), fill=(170, 170, 170), anchor="mm")
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()
    # áudio
    SR = R.SR; L = int(tot * SR)
    v = R.load(f"{d}/narr.wav"); voice = np.zeros(L, np.float32); voice[:min(L, len(v))] = v[:L]
    m = R.load(f"/home/claude/em/music/{track}.mp3")[int(moff * SR):]
    while len(m) < L: m = np.concatenate([m, m])
    m = m[:L] / (np.abs(m[:L]).max() + 1e-6); fo = int(0.8 * SR); m[-fo:] *= np.linspace(1, 0, fo)
    w = int(0.25 * SR); env = np.sqrt(np.convolve(voice ** 2, np.ones(w) / w, "same")); on = np.convolve((env > 0.02).astype(np.float32), np.ones(int(0.4 * SR)) / int(0.4 * SR), "same")
    m *= 10 ** ((-21 * on - 14 * (1 - on)) / 20)
    fx = np.zeros(L, np.float32); rot = ["whoosh_1", "whoosh_2", "whoosh_3", "whoosh_1"]
    def put(name, t, g):
        a = R.load(R.SFX + name + ".wav"); s = int(t * SR) - R.peak(a)
        if s < 0: a = a[-s:]; s = 0
        a = a / (np.abs(a).max() + 1e-6) * 10 ** (g / 20); e = min(L, s + len(a)); fx[s:e] += a[:e - s]
    put("whoosh_boom", 0.05, -14)
    for i, (spec, a, b) in enumerate(sc):
        if i: put(rot[i % 4], a + 0.05, -16)
        if spec[0] == "count": put("tambor_impacto", a + min(1.8, (b - a) * 0.6), -14)
        if spec[0] == "stock": put("glitch_1", a + 1.45, -15)
        if spec[0] == "gcard" and spec[2] != spec[3]: put("tambor_impacto", a + min(1.8, (b - a) * 0.6), -15)
        if spec[0] == "gcard" and len(spec) > 5: put("whoosh_boom", a + (b - a) * 0.45 + 0.3, -15)
        if spec[0] == "people": put("pop_1", a + 2.0, -15)
        if spec[0] == "receipt2":
            n = len(spec[2]); per = max(0.5, (b - a - 1.6) / n)
            for q in range(n): put("pop_1", a + 0.65 + q * per, -15)
        if spec[0] == "dollar": put("glitch_1", a + 1.35, -17)
        if spec[0] == "receipt":
            per = max(0.5, (b - a - 1.2) / 5)
            for q in range(4): put("pop_1", a + 0.65 + q * per, -15)
    mix = voice * 0.95 + m * 0.55 + fx; mix /= max(1.0, np.abs(mix).max() / 0.95)
    sf.write(f"{d}/mix_raw.wav", mix, SR)
    subprocess.run(f"ffmpeg -loglevel error -y -i {d}/mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.85:level=false -ar 48000 {d}/mix.wav", shell=True, check=True)
    subprocess.run(f"ffmpeg -loglevel error -y -i {d}/v.mp4 -i {d}/mix.wav -c:v copy -c:a aac -b:a 192k -shortest {OUT}/EM_{sid}.mp4", shell=True, check=True)
    print(sid, round(tot, 1), "s ok")


if __name__ == "__main__":
    if sys.argv[1] == "voz": do_voz(sys.argv[2:])
    else:
        for s in sys.argv[2:]: render(s)
