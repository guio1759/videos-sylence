import sys, json, subprocess, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from diretor_som import Diretor
from scipy.io import wavfile
from roteiro import S
from dados import P, TIMER
SR = 44100
du = json.load(open("durs.json")); vd = json.load(open("vdur.json"))
st = np.concatenate([[0], np.cumsum(du)[:-1]]); DT = float(sum(du)); N = int(DT * SR)
voz = np.zeros(N, np.float32)
for i, s in enumerate(st):
    _, v = wavfile.read(f"v/v_{i:02d}.wav"); v = v.astype(np.float32) / 32768
    a = int((s + 0.12) * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= 0.9 / (np.abs(voz).max() + 1e-9)
def mus(name):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"/home/claude/musica/{name}.mp3", "-ac", "1", "-ar", str(SR), "/tmp/claude-0/_m.wav"], check=True)
    _, m = wavfile.read("/tmp/claude-0/_m.wav"); m = m.astype(np.float32) / 32768
    return np.tile(m, int(N / len(m)) + 2)[:N]
# uma faixa por capítulo, troca na cartela de fase com transição de 1,8 s
cuts = [0.0] + [st[k] for k, s in enumerate(S) if s[0] == "fase" and s[1] in (2, 3, 4)]
names = ["Morning", "Opinions", "City_In_The_Rearview", "Casa_Bossa_Nova"]
m = np.zeros(N, np.float32); f = int(1.8 * SR)
for j, nm in enumerate(names):
    a = int(cuts[j] * SR); b = int(cuts[j + 1] * SR) if j + 1 < len(cuts) else N
    tr = mus(nm); tr = tr / (np.sqrt((tr ** 2).mean()) + 1e-9)
    w = np.zeros(N, np.float32); w[a:b] = 1
    if j > 0: w[max(0, a - f):a] = np.linspace(0, 1, a - max(0, a - f))
    if j + 1 < len(cuts): w[max(0, b - f):b] = np.linspace(1, 0, b - max(0, b - f))
    seg = np.roll(tr, max(0, a - f)); m += seg * w
fl = int(2.5 * SR); m[-fl:] *= np.linspace(1, 0, fl); m[:int(0.5 * SR)] *= np.linspace(0, 1, int(0.5 * SR))
D = Diretor(voz, DT, longo=True)
for k, (tp, p, _, _) in enumerate(S):
    s = st[k]
    if tp == "intro": D.add("whoosh_2", s)
    elif tp == "titulo": D.add("whoosh_boom", s + 0.02)
    elif tp == "regras": D.add("pop_1", s + 2.2); D.add("pop_1", s + 8.2)
    elif tp == "fase": D.add("riser", max(0, s - 1.2)); D.add("tambor_impacto", s + 0.05)
    elif tp == "meio": D.add("whoosh_boom", s + 0.02)
    elif tp == "q":
        T0 = s + vd[k] + 0.3; D.add("pop_1", T0)
        for j in range(int(TIMER)): D.add("tique", T0 + j + 0.02)
    elif tp == "r": D.add("ding" if P[p][5] else "carimbo", s + 0.05)
    elif tp == "fim": D.add("torcida_comemora", s + 0.1, clima=True); D.add("pop_1", s + 3.6)
fx = D.render(); print(D.relatorio())
mix = voz + D.musica(m) + fx; mix /= max(1.0, np.abs(mix).max() / 0.98)
wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 mixn.wav", shell=True, check=True)
print("mix ok", round(DT, 1))
