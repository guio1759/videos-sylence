import sys, json, subprocess, numpy as np
sys.path.insert(0, "/home/claude/vs2/assets/sfx"); import sfxlib
from scipy.io import wavfile
SR = 44100
P = json.load(open("plano.json")); C = P["cenas"]; N = int(P["total"] * SR)
voz = np.zeros(N, np.float32)
for c in C:
    _, v = wavfile.read(f"voz/v_{c['i']:02d}.wav"); v = v.astype(np.float32) / 32768
    a = int((c["t0"] + 0.15) * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= 0.9 / (np.abs(voz).max() + 1e-9)
def mus(name):
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f"/home/claude/music/{name}.mp3","-ac","1","-ar",str(SR),"/tmp/claude-0/_m.wav"], check=True)
    _, m = wavfile.read("/tmp/claude-0/_m.wav"); m = m.astype(np.float32) / 32768; return m / (np.sqrt((m ** 2).mean()) + 1e-9)
def idx(cond): return next(c["t0"] for c in C if cond(c))
blocos = [(0, "Ouroboros"), (idx(lambda c: c["tipo"] == "titulo" and c["p"]["r"] == 1), "Volatile Reaction"),
          (idx(lambda c: c["tipo"] == "titulo" and c["p"]["r"] == 3), "Hitman"), (idx(lambda c: c["tipo"] == "titulo" and c["p"]["r"] == 5), "Clash Defiant"),
          (idx(lambda c: c["tipo"] == "campeao"), "Rising Game"), (P["total"], None)]
m = np.zeros(N, np.float32)
for (t0, nm), (t1, _) in zip(blocos[:-1], blocos[1:]):
    tr = mus(nm); a = max(0, int((t0 - 0.8) * SR)); L = int((t1 - t0 + 1.6) * SR); tr = np.tile(tr, L // len(tr) + 1)[:L]
    w = np.ones(L, np.float32); f = int(1.5 * SR); w[:f] = np.linspace(0, 1, f); w[-f:] = np.linspace(1, 0, f); e = min(N, a + L); m[a:e] += (tr * w)[:e - a]
m *= 0.075
env = np.sqrt(np.convolve(voz ** 2, np.ones(4410) / 4410, "same"))
m *= np.convolve(np.where(env > 0.02, 0.45, 1.0).astype(np.float32), np.ones(4410) / 4410, "same")
fl = int(3 * SR); m[-fl:] *= np.linspace(1, 0, fl)
fx = np.zeros(N, np.float32)
def add(name, t, g):
    s = sfxlib.load(name) * g; i = int(max(0, t) * SR); e = min(N, i + len(s)); fx[i:e] += s[:e - i]
# torcida de fundo constante (bem baixa), sobe nos nocautes
amb = sfxlib.load("estadio_ambiente"); amb = np.tile(amb, N // len(amb) + 1)[:N] * 0.10; amb[:int(30 * SR)] *= np.linspace(0, 1, int(30 * SR)) ** 2
for c in C:
    s, D, tp = c["t0"], c["dur"], c["tipo"]
    if c["i"] > 0: add("swish_1", s - 0.03, 0.45)
    if tp == "abre": add("tambor_impacto", s + 0.05, 0.7); add("whoosh_boom", s + 1.6, 0.6); add("stinger_3", s + D * 0.58, 0.45)
    if tp == "escolha":
        add("whoosh_boom", s + 0.1, 0.4); [add("pop_1", s + 2.5 + 2.2 * j, 0.25) for j in range(int((D - 7) // 2.2))]
        for j in range(5): add("tique", s + D - 5.0 + j, 0.9)
        for j in range(20): add("pop_1", s + 0.05 * j, 0.12)
    if tp == "entrada":
        for j in range(0, int(D * 0.55 * 4)): add("chute_bola_1" if j % 2 else "chute_bola_2", s + j * 0.25, 0.2)
        add("torcida_grita_gol", s + 1.0, 0.25)
    if tp == "titulo": add("whoosh_2", s + 2.6, 0.3); add("pop_1", s + 4.2, 0.35); add("riser", s - 1.3, 0.3); add("tambor_impacto", s + 0.03, 0.8); add("whoosh_boom", s + 0.1, 0.5); add("torcida_grito_homens", s + 0.2, 0.25)
    if tp == "duelo":
        add("whoosh_2", s + D * 0.22, 0.4); add("pop_1", s + 0.3, 0.45); add("pop_1", s + 0.6, 0.45); add("ding", s + 1.0, 0.3)
        add("torcida_grito_homens", s + D * 0.05, 0.18); add("coracao_rapido", s + D * 0.12, 0.22)
        for j in range(4): add("chute_bola_1" if j % 2 else "chute_bola_2", s + D * 0.22 + j * 0.3, 0.3)
        add("torcida_aww", s + D * 0.62, 0.3); add("whoosh_1", s + c["ko"] + 2.6, 0.45); add("pop_1", s + c["ko"] + 3.8, 0.45)
        for tg, _ in c["golpes"]: add("tambor_impacto", s + tg + 0.25, 0.45); add("swish_1", s + tg, 0.5)
        add("riser", s + c["slow"][0] - 1.0, 0.35); add("whoosh_grave", s + c["decisivo"] - 0.3, 0.6); add("tambor_impacto", s + c["decisivo"], 1.0); add("whoosh_boom", s + c["decisivo"], 0.5)
        add("buzzer", s + c["ko"] + 0.05, 0.12); add("torcida_reacao_gol", s + c["ko"] + 0.1, 0.45); add("ding", s + c["ko"] + 1.2, 0.5)
    if tp == "rapidos":
        for x in c["lista"]: add("whoosh_1", s + x["t0"], 0.35); add("tambor_impacto", s + x["ko"], 0.7); add("torcida_reacao_gol", s + x["ko"], 0.25); add("ding", s + x["ko"] + 0.15, 0.35)
        for x in c.get("outros", []): add("pop_1", s + x["ko"], 0.22)
    if tp == "trio":
        add("torcida_grito_homens", s + 0.3, 0.25); [add("swish_1", s + 1.5 + 2.0 * j, 0.25) for j in range(int(D // 2))]
        for x in c["lutas"]: add("swish_1", s + x["t0"], 0.5); add("tambor_impacto", s + x["ko"] - 0.3, 0.6); add("tambor_impacto", s + x["ko"], 1.0); add("torcida_reacao_gol", s + x["ko"], 0.5); add("buzzer", s + x["ko"], 0.1)
    if tp == "pancadaria":
        for j in range(int(D / 0.33)): add(["tambor_impacto", "swish_1", "chute_bola_1"][j % 3], s + 0.5 + j * 0.33 + (j * 0.13) % 0.2, 0.34)
        for te, k in c["ev"]: add("pop_1", s + te, 0.25)
        add("torcida_grita_gol", s + 0.4, 0.35)
    if tp == "placar20":
        add("whoosh_boom", s + 0.1, 0.4); add("coracao_rapido", s + 1.0, 0.3)
        for j in range(20): add("pop_1", s + 0.05 * j, 0.1)
        for j in range(int(D // 2.4)): add("pop_1" if j % 2 else "swish_1", s + 2.4 + 2.4 * j, 0.3)
    if tp == "campeao":
        for j in range(int(D // 2.2)): add("torcida_reacao_gol", s + 3 + 2.2 * j, 0.2)
        add("riser", s - 1.5, 0.45); add("tambor_impacto", s + 0.8, 1.0); add("torcida_comemora", s + 0.8, 0.7); add("torcida_grita_gol", s + 1.2, 0.5)
    if tp == "fim":
        for j in range(int((D - 6.5) // 2.5)): add("pop_1", s + 6 + 2.5 * j, 0.3)
        add("pop_1", s + 2.0, 0.5); add("pop_1", s + 4.0, 0.5); add("swish_1", s + D - 6.5, 0.8)
mix = voz + m + fx + amb; mix /= max(1.0, np.abs(mix).max() / 0.98)
wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 mixn.wav", shell=True, check=True)
print("mix ok", round(N / SR, 1))
