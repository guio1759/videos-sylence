import sys, json, subprocess, numpy as np, math
sys.path.insert(0, "/home/claude/vs2/assets/sfx"); import sfxlib
from scipy.io import wavfile
from roteiro import S
SR = 44100
du = json.load(open("durs.json")); vd = json.load(open("vdur.json")); TL = json.load(open("timeline.json"))
st = np.concatenate([[0], np.cumsum(du)[:-1]]); N = int(sum(du) * SR)
voz = np.zeros(N, np.float32)
VOFF = {"abre": 0.3, "escolha": 0.2}
for i, s in enumerate(st):
    _, v = wavfile.read(f"vb/v_{i:02d}.wav"); v = v.astype(np.float32) / 32768
    a = int((s + VOFF.get(S[i][0], 0.12)) * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= 0.9 / (np.abs(voz).max() + 1e-9)
def mus(name):
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f"/home/claude/music/{name}.mp3","-ac","1","-ar",str(SR),"/tmp/claude-0/_m.wav"], check=True)
    _, m = wavfile.read("/tmp/claude-0/_m.wav"); m = m.astype(np.float32) / 32768
    m = m / (np.sqrt((m ** 2).mean()) + 1e-9); return m
def seg_of(cond): return next(i for i, x in enumerate(S) if cond(x))
# trilhas por bloco
cuts = [0, seg_of(lambda x: x[0] == "titulo" and x[1]["n"] == 2), seg_of(lambda x: x[0] == "titulo" and x[1]["n"] == "R"),
        seg_of(lambda x: x[0] == "titulo" and x[1]["n"] == 5), len(S)]
names = ["Volatile Reaction", "Rising Game", "Hitman", "Five Armies"]
m = np.zeros(N, np.float32)
for j, nm in enumerate(names):
    a = int(st[cuts[j]] * SR); b = int(st[cuts[j + 1]] * SR) if cuts[j + 1] < len(S) else N
    tr = mus(nm); L = b - a + int(1.5 * SR)
    tr = np.tile(tr, L // len(tr) + 1)[:L]
    w = np.ones(L, np.float32); f = int(1.5 * SR); w[:f] = np.linspace(0, 1, f); w[-f:] = np.linspace(1, 0, f)
    a0 = max(0, a - int(0.75 * SR)); e = min(N, a0 + L); m[a0:e] += (tr * w)[:e - a0]
m *= 0.075
env = np.sqrt(np.convolve(voz ** 2, np.ones(4410) / 4410, "same"))
duck = np.convolve(np.where(env > 0.02, 0.42, 1.0).astype(np.float32), np.ones(4410) / 4410, "same")
m *= duck; fl = int(3 * SR); m[-fl:] *= np.linspace(1, 0, fl); m[:int(0.4 * SR)] *= np.linspace(0, 1, int(0.4 * SR))
fx = np.zeros(N, np.float32)
def add(name, t, g):
    s = sfxlib.load(name) * g; i = int(max(0, t) * SR); e = min(N, i + len(s)); fx[i:e] += s[:e - i]
def duo_v_time(D, i, corte, fato):
    if fato: return D * 0.88
    if corte: return D * 0.5
    return D * (0.45 if i == 0 else 0.6)
REG_T = [5.0, 5.75, 6.5, 7.25, 7.9, 8.5, 9.1]
for k, (tp, p, _) in enumerate(S):
    s = st[k]; D = du[k]; ev = TL[k]["ev"]
    if k > 0: add("swish_1", s - 0.03, 0.4)
    for (te, kk, ty) in ev:
        if tp in ("onda", "rank"): add("tambor_impacto", s + te, 0.32); add("pop_1", s + te, 0.25)
        elif ty == "x": add("tambor_impacto", s + te, 0.45); add("whoosh_boom", s + te - 0.05, 0.18); add("buzzer", s + te + 0.05, 0.06)
        else: add("riser", s + te - 1.2, 0.25); add("ding", s + te, 0.6); add("torcida_reacao_gol", s + te, 0.18)
    if tp == "abre":
        add("tambor_impacto", 0.02, 0.6)
        for j in range(0, 14): add("pop_1", 0.05 + j * 0.09, 0.18)
        add("whoosh_boom", 0.0, 0.5); add("tambor_impacto", 2.4, 0.8)
    elif tp == "flash":
        n = len(p["ks"])
        for j in range(n): add("camera_click", s + j * D / n, 0.5); add("whoosh_1", s + j * D / n, 0.35)
    elif tp == "regras":
        for t in REG_T: add("pop_1", s + t, 0.55)
    elif tp == "escolha":
        add("whoosh_boom", s + 0.1, 0.4)
        for j in range(5): add("tique", s + D - 5.0 + j, 0.9)
    elif tp == "tease":
        add("tambor_impacto", s + D * 0.32, 0.6); add("riser", s + D * 0.5 - 1.2, 0.3); add("whoosh_grave", s + D * 0.5, 0.5)
    elif tp == "rank":
        pass
    elif tp == "titulo":
        add("riser", s - 1.3, 0.3); add("tambor_impacto", s + 0.03, 0.7); add("whoosh_boom", s + 0.5, 0.5); add("whoosh_2", s + 1.3, 0.3)
    elif tp == "card":
        add("whoosh_2", s + 0.02, 0.2); add("pop_1", s + 0.35, 0.4); add("pop_1", s + 0.75, 0.45)
        if D > 6.5: add("whoosh_1", s + D - 1.6, 0.3)
        if p["st"] == "v": add("ding", s + min(2.2, D * 0.45), 0.55)
        if p["st"] == "x2": add("buzzer", s + min(2.2, D * 0.45), 0.18)
        if p.get("fato"):
            for j in range(4): add("pop_1", s + 0.6 + 0.5 * j, 0.4)
    elif tp == "duo":
        add("whoosh_2", s + 0.02, 0.2); add("whoosh_1", s + 0.17, 0.18); add("pop_1", s + 0.65, 0.4); add("pop_1", s + 0.95, 0.4)
        if D > 9: add("whoosh_1", s + D * 0.3, 0.3)
        for i, (kk, ss) in enumerate(zip(p["ks"], p["st"])):
            if ss == "v": add("ding", s + duo_v_time(D, i, p.get("corte"), p.get("fato")), 0.55)
    elif tp == "rank":
        for j in range(14): add("pop_1", s + 0.08 * j, 0.15)
    elif tp == "vivo":
        add("whoosh_boom", s + 0.3, 0.45); add("coracao_rapido", s + 1.0, 0.35); add("pop_1", s + 1.2, 0.5)
        for j in range(int((D - 3) // 2.5)): add("pop_1", s + 3 + 2.5 * j, 0.3)
    elif tp == "final":
        add("riser", s - 1.0, 0.4); add("tambor_impacto", s + 1.2, 0.8); add("torcida_comemora", s + 1.2, 0.5)
        for j in range(int(D // 1.5)): add("pop_1", s + 2.5 + 1.5 * j, 0.35)
    elif tp == "fim":
        add("whoosh_2", s + 0.1, 0.4); add("pop_1", s + 1.5, 0.45); add("pop_1", s + 3.0, 0.4)
        for j in range(4): add("pop_1", s + 4.0 + 0.6 * j, 0.5)
        add("ding", s + 9.0, 0.45); add("pop_1", s + D - 4.0, 0.4); add("pop_1", s + D - 1.8, 0.4)
        add("swish_1", s + D - 6.5, 0.8)
mix = voz + m + fx; mix /= max(1.0, np.abs(mix).max() / 0.98)
wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 mixn.wav", shell=True, check=True)
print("mix ok", round(N / SR, 1))
