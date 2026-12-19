import sys, json, subprocess, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/assets/sfx"); import sfxlib
from scipy.io import wavfile
from roteiro import S
from plan import P, DUR, ST
SR = 44100
du = DUR; st = ST; N = int(sum(du) * SR)
voz = np.zeros(N, np.float32)
for i, s in enumerate(st):
    _, v = wavfile.read(f"v/v_{i:02d}.wav"); v = v.astype(np.float32) / 32768
    a = int((s + 0.12) * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= 0.9 / (np.abs(voz).max() + 1e-9)
def mus(name):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"/home/claude/musica/{name}.mp3", "-ac", "1", "-ar", str(SR), "/tmp/claude-0/_m.wav"], check=True)
    _, m = wavfile.read("/tmp/claude-0/_m.wav"); m = m.astype(np.float32) / 32768
    m = np.tile(m, int(N / len(m)) + 2)[:N]; return m / (np.sqrt((m ** 2).mean()) + 1e-9)
def first(pred): return next(i for i, s in enumerate(S) if pred(s))
cuts = [0, first(lambda s: s[0] == "fase" and s[1] == 0), first(lambda s: s[0] == "fase" and s[1] == 2), first(lambda s: s[0] == "campeao"), len(S)]
tracks = ["Exhilarate", "Cut_and_Run", "Clash_Defiant", "Heroic_Age"]
m = np.zeros(N, np.float32); f = int(1.2 * SR)
for j, name in enumerate(tracks):
    a = int(st[cuts[j]] * SR); b = int((st[cuts[j + 1]] if cuts[j + 1] < len(S) else sum(du)) * SR)
    tr = np.roll(mus(name), a); w = np.zeros(N, np.float32); w[a:b] = 1
    if j > 0: w[max(0, a - f):a] = np.linspace(0, 1, a - max(0, a - f))
    if b < N: w[b:min(N, b + f)] = np.linspace(1, 0, min(N, b + f) - b)
    m += tr * w
m *= 0.075
env = np.sqrt(np.convolve(voz ** 2, np.ones(4410) / 4410, "same"))
duck = np.convolve(np.where(env > 0.02, 0.45, 1.0).astype(np.float32), np.ones(4410) / 4410, "same")
m *= duck; fl = int(3 * SR); m[-fl:] *= np.linspace(1, 0, fl); m[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))
fx = np.zeros(N, np.float32)
def add(name, t, g):
    s = sfxlib.load(name) * g; i = int(max(0, t) * SR); e = min(N, i + len(s)); fx[i:e] += s[:e - i]
def amb(t0, t1, g):
    s = sfxlib.load("estadio_ambiente"); n = int((t1 - t0) * SR); s = np.tile(s, n // len(s) + 1)[:n] * g
    r = int(0.6 * SR); s[:r] *= np.linspace(0, 1, r); s[-r:] *= np.linspace(1, 0, r)
    i = int(t0 * SR); fx[i:i + n] += s[:max(0, min(n, N - i))]
for k, (tp, ref, _, _) in enumerate(S):
    s = st[k]; D = du[k]; p = P[k]
    if k > 0: add("swish_1", s - 0.03, 1.05); add("whoosh_1", s - 0.05, 0.4)
    if tp == "intro":
        add("tambor_impacto", 0.03, 0.6)
        for i in range(0, 32, 3): add("pop_1", 0.05 * i, 0.35)
        for b in p["b"][1:]: add("whoosh_boom", b - 0.05, 0.8); add("swish_1", b - 0.03, 1.2)
        add("carimbo", p["b"][4] + 0.6, 0.7); add("carimbo", p["b"][5] + 0.7, 0.7); add("bass_hit", p["b"][6], 0.5)
    elif tp == "regras":
        for b in p["b"][:7]: add("pop_1", s + b, 0.5)
        add("chute_bola_1", s + p["b"][7] + 1.0, 0.6); add("whoosh_2", s + p["b"][8], 0.5); add("apito_curto", s + p["b"][9], 0.5); add("glitch_1", s + p["b"][9] + 0.1, 0.3)
    elif tp == "sorteio":
        for i in range(8): add("pop_1", s + 0.3 + 0.35 * i, 0.45)
        add("ding", s + p["bra"], 0.35)
    elif tp == "jogo":
        amb(s, s + D, 0.10); add("apito_curto", s + 0.35, 0.3); add("whoosh_2", s + 0.05, 0.3)
        evs = [0.35, p["fim"], p["fim"] + 0.25]
        for e in p["items"]:
            evs += [e["spin0"], e["land"], e["land"] + e["cnt"] + 0.15]
            add("pop_1", s + e["land"] + e["cnt"] + 0.15, 0.3)
            if e["kind"] == "gol":
                evs += [e["goal"], e["goal"] + 0.9]; add("pop_1", s + e["goal"] + 0.9, 0.35)
                if e["cnt"] > 1.5:
                    tt = e["land"] + 0.5
                    while tt < e["goal"] - 0.4: add("coracao_batida", s + tt, 0.55); evs.append(tt); tt += 0.85
        evs = sorted(evs) + [D]
        for a_, b_ in zip(evs, evs[1:]):
            if b_ - a_ > 4.0:
                n_ = int((b_ - a_) / 3.0)
                for j in range(1, n_ + 1): add("swish_1", s + a_ + j * (b_ - a_) / (n_ + 1), 1.0); add("pop_1", s + a_ + j * (b_ - a_) / (n_ + 1) + 0.05, 0.25)
        for e in p["items"]:
            T0, T1 = s + e["spin0"], s + e["land"]; tt = T0; step = 0.07
            while tt < T1 - 0.05:
                add("tique", tt, 0.45); u = (tt - T0) / max(0.01, T1 - T0); tt += step + 0.25 * u * u
            add("ding", T1, 0.55)
            for j in range(min(8, int(e["cnt"] / 0.12))): add("tecla", T1 + 0.15 + j * 0.12, 0.22)
            if e["kind"] == "gol":
                g = s + e["goal"]; add("chute_bola_1", g - 0.08, 0.7); add("torcida_grita_gol", g, 0.42)
                if e["g"] == 2: add("bass_hit", g, 0.45); add("torcida_comemora", g + 0.3, 0.3)
            else:
                v = s + e["var"]; add("apito_juiz", s + e["land"] + 0.3, 0.4); add("glitch_1", v - 0.4, 0.4); add("buzzer", v + 0.1, 0.25); add("carimbo", v + 0.5, 0.6)
        add("apito_juiz", s + p["fim"] - 0.05, 0.45)
        if p["mata"]: add("carimbo", s + p["fim"] + 0.25, 0.65)
        if ref[0] == "M" and ref[1] == 3: add("torcida_comemora", s + p["fim"], 0.7)
    elif tp == "grupo":
        for t0 in p["show"]: add("swish_1", s + t0, 0.8); add("chute_bola_2", s + t0 + 0.1, 0.35); add("pop_1", s + t0 + 0.3, 0.3)
        add("carimbo", s + p["elim"], 0.55); add("carimbo", s + p["elim"] + 0.15, 0.45)
    elif tp == "chave":
        add("whoosh_grave", s + 0.05, 0.45)
        for i in range(4): add("pop_1", s + 0.3 + 0.25 * i, 0.4)
    elif tp == "fase":
        add("riser", s - 1.3, 0.3); add("tambor_impacto", s + 0.05, 0.65); add("whoosh_boom", s + 0.1, 0.45)
        if ref == 3: amb(s, s + D, 0.12)
    elif tp == "campeao":
        add("torcida_comemora", s + 0.05, 0.6); add("bass_hit", s + 0.05, 0.5); add("ding", s + p["vice"], 0.3)
    elif tp == "fim":
        for i in range(0, 32, 4): add("pop_1", s + 0.04 * i, 0.4)
        add("whoosh_2", s + D - 6.5, 0.5)
mix = voz + m + fx; mix /= max(1.0, np.abs(mix).max() / 0.98)
wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-13:TP=-2:LRA=11,alimiter=limit=0.72:level=false -ar 44100 mixn.wav", shell=True, check=True)
print("mix ok", round(N / SR, 1))
