import sys, json, subprocess, math, numpy as np
sys.path.insert(0, "/home/claude/vs2/assets/sfx"); import sfxlib
from scipy.io import wavfile
from roteiro import S
from dados import P, TIMER, caro
SR = 44100
du = json.load(open("durs.json")); vd = json.load(open("vdur.json")); WD = json.load(open("words.json"))
st = np.concatenate([[0], np.cumsum(du)[:-1]]); N = int(sum(du) * SR)
voz = np.zeros(N, np.float32)
for i, s in enumerate(st):
    _, v = wavfile.read(f"v/v_{i:02d}.wav"); v = v.astype(np.float32) / 32768
    a = int((s + 0.12) * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= 0.9 / (np.abs(voz).max() + 1e-9)
def mus(name):
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f"/home/claude/musica/{name}.mp3","-ac","1","-ar",str(SR),"/tmp/claude-0/_m.wav"], check=True)
    _, m = wavfile.read("/tmp/claude-0/_m.wav"); m = m.astype(np.float32) / 32768
    m = np.tile(m, int(N / len(m)) + 2)[:N]; return m / (np.sqrt((m ** 2).mean()) + 1e-9)
m1, m2 = mus("Fuzzball_Parade"), mus("Hyperfun")
k3 = next(i for i, s in enumerate(S) if s[0] == "fase" and s[1] == 3); cx = int(st[k3] * SR)
w = np.zeros(N, np.float32); w[cx:] = 1; f = int(1.5 * SR); w[cx - f:cx] = np.linspace(0, 1, f)
m2 = np.roll(m2, cx - f)
m = (m1 * (1 - w) + m2 * w) * 0.07
env = np.sqrt(np.convolve(voz ** 2, np.ones(4410) / 4410, "same"))
duck = np.convolve(np.where(env > 0.02, 0.45, 1.0).astype(np.float32), np.ones(4410) / 4410, "same")
m *= duck; fl = int(2.5 * SR); m[-fl:] *= np.linspace(1, 0, fl); m[:int(0.3*SR)] *= np.linspace(0,1,int(0.3*SR))
fx = np.zeros(N, np.float32)
def add(name, t, g):
    s = sfxlib.load(name) * g; i = int(max(0, t) * SR); e = min(N, i + len(s)); fx[i:e] += s[:e - i]
def wt(k, pred, d):
    for ww, a, b in WD.get(str(k), []):
        if pred(ww.lower()): return a, b
    return d
INTRO_T = [0.0, 1.04, 2.36, 3.38, 5.96, 6.5, 7.0, 7.5, 8.0, 8.5]
for k, (tp, p, _, _) in enumerate(S):
    s = st[k]
    if k > 0: add("swish_1", s - 0.03, 1.5); add("whoosh_1", s - 0.05, 0.4)
    if tp == "intro":
        add("tambor_impacto", 0.03, 0.6)
        for tt in INTRO_T[1:]: add("swish_1", tt - 0.03, 1.5); add("whoosh_1", tt - 0.05, 0.5)
        add("whoosh_boom", 5.9, 0.6); add("pop_1", 10.7, 0.6); add("whoosh_boom", 12.8, 0.5)
    elif tp == "regras":
        add("whoosh_2", s + 0.05, 0.4)
        for tt in (1.7, 3.3, 5.8, 7.1, 9.1): add("pop_1", s + tt, 0.55)
    elif tp == "start":
        tp_ = wt(k, lambda x: x.startswith("450"), (5.5, 6.1))[0]
        add("whoosh_2", s + 0.05, 0.5)
        for j in range(8): add("tecla", s + tp_ + j * 0.12, 0.35)
        add("ding", s + tp_ + 1.0, 0.6)
    elif tp == "fase":
        add("riser", s - 1.3, 0.35); add("tambor_impacto", s + 0.05, 0.65); add("whoosh_grave", s + 0.35, 0.4); add("pop_1", s + 1.2, 0.45)
    elif tp == "meio":
        add("whoosh_boom", s + 0.02, 0.45); add("pop_1", s + 1.0, 0.5)
        if P[p][0] == 3: add("pop_1", s + 1.4, 0.6)
    elif tp == "q":
        add("whoosh_3", s + 0.15, 0.55); add("pop_1", s + 0.6, 0.45)
        T0 = s + vd[k] + 0.3; add("pop_1", T0, 0.5)
        for j in range(int(TIMER)): add("tique", T0 + j, 0.85 if j < TIMER - 2 else 1.0)
        add("buzzer", T0 + TIMER, 0.2)
    elif tp == "r":
        up = caro(p)
        add("carimbo", s + 0.05, 0.6); add("tambor_impacto", s + 0.05, 0.35)
        tp_ = wt(k, lambda x: "dólar" in x, (2.6, 2.9)); t1 = max(1.0, min(tp_[1], 2.4))
        n = int((t1 - 0.35) / 0.1)
        for j in range(n): add("tecla", s + 0.35 + j * 0.1, 0.28)
        add("ding", s + t1, 0.65); add("pop_1", s + t1 + 0.05, 0.4)
        add("whoosh_2", s + tp_[1] + 0.2, 0.45); add("pop_1", s + tp_[1] + 0.3, 0.45); add("swish_1", s + du[k] - 1.6, 0.6)
    elif tp == "fim":
        add("torcida_comemora", s + 0.05, 0.4); add("pop_1", s + 1.6, 0.6); add("swish_1", s + 4.0, 0.9); add("ding", s + 4.05, 0.4); add("pop_1", s + 8.5, 0.5); add("whoosh_2", s + du[k] - 6.5, 0.5); add("pop_1", s + du[k] - 6.4, 0.5); add("ding", s + du[k] - 3.0, 0.3)
mix = voz + m + fx; mix /= max(1.0, np.abs(mix).max() / 0.98)
wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-13:TP=-2:LRA=11,alimiter=limit=0.8:level=false -ar 44100 mixn.wav", shell=True, check=True)
print("mix ok", round(N / SR, 1))
