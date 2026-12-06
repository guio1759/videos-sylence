# voz + trilha (Kevin MacLeod) + efeitos em cada evento, a partir do plan3.json → mix3.wav / mix3n.wav (-14 LUFS)
import sys, json, subprocess, numpy as np
sys.path.insert(0, "/home/claude/vs2/assets/sfx"); import sfxlib
from scipy.io import wavfile
SR = 44100
P = json.load(open("plan3.json")); C = P["cenas"]; N = int((P["total"] + 0.5) * SR)
voz = np.zeros(N, np.float32)
for c in C:
    for f, (st, d) in zip(c["voz"], c["vt"]):
        _, v = wavfile.read(f); v = v.astype(np.float32) / 32768
        a = int((c["t0"] + st) * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= 0.9 / (np.abs(voz).max() + 1e-9)
def mus(name):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"/home/claude/music/{name}.mp3", "-ac", "1", "-ar", str(SR), "/tmp/claude-0/_m3.wav"], check=True)
    _, m = wavfile.read("/tmp/claude-0/_m3.wav"); m = m.astype(np.float32) / 32768; return m / (np.sqrt((m ** 2).mean()) + 1e-9)
def idx(cond): return next(c["t0"] for c in C if cond(c))
tit = lambda r: idx(lambda c: c["tipo"] == "titulo" and c["r"] == r)
blocos = [(0, "Volatile Reaction"), (tit(1), "Clash Defiant"), (tit(3), "Hitman"), (tit(5), "Five Armies"), (idx(lambda c: c["tipo"] == "campeao"), "Rising Game"), (P["total"], None)]
m = np.zeros(N, np.float32)
for (t0, nm), (t1, _) in zip(blocos[:-1], blocos[1:]):
    tr = mus(nm); a = max(0, int((t0 - 0.8) * SR)); L = int((t1 - t0 + 1.6) * SR); tr = np.tile(tr, L // len(tr) + 1)[:L]
    w = np.ones(L, np.float32); f = int(1.5 * SR); w[:f] = np.linspace(0, 1, f); w[-f:] = np.linspace(1, 0, f); e = min(N, a + L); m[a:e] += (tr * w)[:e - a]
m *= 0.08
env = np.sqrt(np.convolve(voz ** 2, np.ones(4410) / 4410, "same"))
m *= np.convolve(np.where(env > 0.02, 0.42, 1.0).astype(np.float32), np.ones(4410) / 4410, "same")
fl = int(3 * SR); m[-fl:] *= np.linspace(1, 0, fl)
fx = np.zeros(N, np.float32)
EVS = []
def add(name, t, g):
    EVS.append(t); s = sfxlib.load(name) * g; i = int(max(0, t) * SR); e = min(N, i + len(s)); fx[i:e] += s[:e - i]
amb = sfxlib.load("estadio_ambiente"); amb = np.tile(amb, N // len(amb) + 1)[:N] * 0.07
def roleta(s, c):
    T1 = c["roleta"]; tt = 0.0; k = 0
    while True:  # ticks desacelerando
        u = tt / T1
        if u >= 1: break
        add("tique", s + tt, 0.35); tt += 0.05 + 0.25 * u ** 2; k += 1
    add("ding", s + T1, 0.45); add("whoosh_boom", s + T1, 0.25)
for c in C:
    s, D, tp, vt = c["t0"], c["dur"], c["tipo"], c["vt"]
    if c["i"] > 0: add("swish_1", s - 0.03, 0.5)
    if tp == "gancho":
        v = c["p"]["v"]; v0, vd = vt[0]
        if v == "parede":
            for j in range(12): add("pop_1", s + 0.08 * j, 0.18)
            add("tambor_impacto", s + 0.6, 0.9); add("whoosh_boom", s + 1.7, 0.7); add("tambor_impacto", s + 1.7, 0.9)
        if v == "provas":
            add("whoosh_2", s + 0.05, 0.4)
            for f in (0.52, 0.64, 0.75, 0.86): add("tambor_impacto", s + v0 + vd * f - 0.1, 0.7); add("swish_1", s + v0 + vd * f - 0.2, 0.4)
        if v == "elefante":
            add("tambor_impacto", s + v0 + vd * 0.42, 0.9); add("buzzer", s + v0 + vd * 0.42, 0.12); add("whoosh_grave", s + v0 + vd * 0.62 - 0.2, 0.6); add("stinger_3", s + v0 + vd * 0.62, 0.4)
    if tp == "teaser": add("riser", s - 0.5, 0.35); add("whoosh_1", s + 1.4, 0.5); add("stinger_3", s + 1.7, 0.45)
    if tp == "regras":
        for st, d in vt: add("whoosh_1", s + st - 0.12, 0.6); add("pop_1", s + st - 0.1, 0.45); add("tambor_impacto", s + st - 0.1, 0.35)
    if tp == "escolha":
        add("whoosh_boom", s + 0.1, 0.4)
        for j in range(20): add("pop_1", s + 0.3 + 0.04 * j, 0.1)
        for j in range(5): add("tique", s + c["cd"] + j, 0.9)
        add("ding", s + c["cd"] + 5, 0.6); add("coracao_rapido", s + c["cd"], 0.25)
    if tp == "titulo":
        add("riser", s - 1.3, 0.18); add("tambor_impacto", s + 0.03, 0.6); add("whoosh_boom", s + 0.1, 0.25); add("torcida_grito_homens", s + 0.2, 0.25); add("pop_1", s + 1.0, 0.3)
    if tp in ("corrida", "folego", "forca", "luta", "fuga"):
        roleta(s, c); add("swish_1", s + 0.15, 0.4); add("swish_1", s + 0.25, 0.4)
    if tp in ("corrida", "folego", "forca"):
        rv, ko = c["rv"], c["ko"]; ev = c["d"]["ev"]
        if ev == "CORRIDA":
            add("whoosh_3", s + rv - 0.6, 0.5)
            for j in range(8): add("chute_bola_1" if j % 2 else "chute_bola_2", s + rv - 0.6 + j * 0.25, 0.22)
        if ev == "FOLEGO": add("whoosh_grave", s + rv - 1.0, 0.45); add("coracao_rapido", s + rv, 0.35)
        if ev == "FORCA": add("riser", s + rv - 0.8, 0.3); add("tambor_impacto", s + rv, 0.7); add("whoosh_2", s + rv + 0.1, 0.4)
        add("tambor_impacto", s + ko, 0.8); add("buzzer", s + ko, 0.1); add("ding", s + ko + 0.15, 0.45); add("torcida_reacao_gol", s + ko, 0.35)
        d = c["d"]; pw = d["pf"] if d["w"] == d["a"] else 1 - d["pf"]
        if pw < 0.3 and not c["p"].get("rapido"): add("torcida_grita_gol", s + ko + 0.6, 0.25); add("whoosh_boom", s + ko + 0.6, 0.25)
    if tp in ("luta", "fuga"):
        d = c["d"]; ko = c["ko"]
        if d.get("modo") == "esconde":
            fu, t30 = c["fuga"], c["t30"]
            add("whoosh_1", s + fu - 0.3, 0.7); add("chute_bola_2", s + fu - 0.3, 0.7); add("pop_1", s + fu - 0.3, 0.5); add("swish_1", s + fu + 1.15, 0.5); add("swish_1", s + fu, 0.5); add("coracao_rapido", s + t30, 0.3)
            n = 12
            for j in range(n): add("tique", s + t30 + (ko - t30) * j / n, 0.55)
            add("buzzer", s + ko, 0.35); add("tambor_impacto", s + ko, 0.9); add("torcida_comemora", s + ko + 0.2, 0.45); add("tambor_impacto", s + ko + 0.9, 0.6); add("ding", s + ko + 1.8, 0.45)
            add("torcida_grito_homens", s + 0.5, 0.2)
        else:
            rv = c["rv"]; fin = c["p"].get("final"); A1 = vt[0][0] + 1.0; g0, g1 = A1 + 0.3, rv - 0.9; nb = 6 if fin else 3
            for j in range(4): add("chute_bola_1" if j % 2 else "chute_bola_2", s + 0.5 + j * 0.3, 0.3)
            for j in range(nb):
                tg = g0 + (g1 - g0) * j / max(1, nb - 1); add("swish_1", s + tg, 0.6); add("tambor_impacto", s + tg + 0.25, 0.65)
            s0 = rv - (0.9 if fin else 0.5); s1 = rv + (1.1 if fin else 0.7); add("whoosh_1", s + s0, 0.5); add("swish_1", s + s1 + 0.4, 0.45); add("swish_1", s + A1, 0.45)
            add("torcida_grito_homens", s + 1.0, 0.2); add("riser", s + rv - 1.6, 0.35); add("whoosh_grave", s + rv - 0.3, 0.6)
            add("tambor_impacto", s + rv, 1.0); add("whoosh_boom", s + rv + 0.05, 0.4); add("chute_bola_1", s + rv, 0.9); add("pop_1", s + rv, 0.6)
            add("chute_bola_2", s + ko, 0.7)
            add("buzzer", s + ko + 0.05, 0.12); add("torcida_reacao_gol", s + ko + 0.1, 0.45); add("ding", s + ko + 1.2, 0.5)
            pw = d["pf"] if d["w"] == d["a"] else 1 - d["pf"]
            if pw < 0.4: add("torcida_grita_gol", s + ko + 1.2, 0.35)
            if fin: add("torcida_comemora", s + ko + 0.5, 0.5)
    if tp == "trio":
        roleta(s, c)
        for rv, ko in zip(c["rvs"], c["kos"]): add("riser", s + rv - 0.8, 0.3); add("tambor_impacto", s + rv, 0.7); add("tambor_impacto", s + ko, 0.8); add("ding", s + ko + 0.15, 0.45); add("swish_1", s + ko + 1.0, 0.4)
    if tp == "pancadaria":
        for j in range(int(D / 0.33)): add(["tambor_impacto", "swish_1", "chute_bola_1"][j % 3], s + 0.5 + j * 0.33 + (j * 0.13) % 0.2, 0.3)
        for k, te in c["kos"].items(): add("pop_1", s + te, 0.2)
        add("torcida_grita_gol", s + 0.4, 0.35); add("whoosh_boom", s + 0.1, 0.5)
    if tp == "quedas":
        for j in range(int(D / 0.5)): add(["swish_1", "chute_bola_2"][j % 2], s + 0.3 + j * 0.5, 0.18)
        for t1, w, l in c["calls"]: add("whoosh_1", s + t1 - 0.4, 0.6); add("tambor_impacto", s + t1 + 0.5, 0.75); add("pop_1", s + t1, 0.35)
    if tp == "resultados":
        for pi, pg in enumerate(c["pages"]):
            t0 = s + c["p0"] + pi * c["per"]; add("whoosh_2", t0, 0.35)
            for j in range(len(pg)): add("pop_1", t0 + 0.05 * j + 0.1, 0.12)
    if tp == "placar20":
        add("whoosh_boom", s + 0.1, 0.4); add("coracao_rapido", s + 0.6, 0.3)
        for j in range(20): add("pop_1", s + 0.04 * j, 0.08)
        r = c["r"]; fresh = [k for k in P["pick"] if k not in c["vivos20"] and P["caiu"].get(k) == r]
        for j, k in enumerate(fresh): add("tambor_impacto", s + 0.9 + 0.22 * j, 0.55)
    if tp == "campeao":
        add("riser", s - 1.5, 0.35); add("tambor_impacto", s + 0.3, 0.6); add("tambor_impacto", s + 0.9, 0.6); add("torcida_comemora", s + 0.9, 0.4); add("torcida_grita_gol", s + 1.3, 0.3)
        for j in range(8): add("pop_1", s + 2.2 + 0.25 * j, 0.35)
    if tp == "cta":
        add("whoosh_boom", s + 0.1, 0.4); add("pop_1", s + 1.5, 0.4)
        for j in range(20): add("pop_1", s + 0.04 * j, 0.08)
    if tp == "fim": add("whoosh_2", s + 0.1, 0.5); add("pop_1", s + 0.4, 0.4)
# nenhum trecho com mais de ~3 s sem evento sonoro novo: preenche com efeitos leves
ev = sorted(set(round(x, 2) for x in EVS)) + [P["total"] - 1.5]; j = 0
for a, b in zip(ev[:-1], ev[1:]):
    t = a + 2.4
    while t < b - 0.8:
        add(["swish_1", "pop_1"][j % 2], t, [0.5, 0.42][j % 2]); j += 1; t += 2.4
mix = voz + m + fx + amb; mix /= max(1.0, np.abs(mix).max() / 0.98)
wavfile.write("mix3.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix3.wav -af highpass=f=35,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.8:attack=5:release=60:level=false -ar 44100 mix3n.wav", shell=True, check=True)
print("mix ok", round(N / SR, 1))
