import sys, json, subprocess, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from diretor_som import Diretor
from scipy.io import wavfile
from roteiro import S
from dados import P
SR = 44100; du = json.load(open("durs.json")); vd = json.load(open("vdur.json")); WD = json.load(open("words.json"))
st = np.r_[0, np.cumsum(du)[:-1]]; DT = float(sum(du)); N = int(DT * SR); voz = np.zeros(N, np.float32)
ganho = lambda v: float(np.clip(.088 / np.sqrt((v[np.abs(v) > .02] ** 2).mean()), .75, 1.4))
for i, s in enumerate(st):
    _, v = wavfile.read(f"v/v_{i:02d}.wav"); v = v.astype(np.float32) / 32768; v = v * ganho(v); a = int((s + .12) * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= .9 / np.abs(voz).max()
def mus(n):
    b = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f"/home/claude/musica/{n}.mp3", "-af", "highpass=f=45,equalizer=f=2600:t=q:w=1.1:g=-3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]); m = np.frombuffer(b, np.float32).copy()
    ok = np.where(np.abs(m) > .01)[0]; return m[ok[0]:ok[-1]]
NOMES = json.load(open("musica.json"))["faixas"]
fases = [st[k] for k, s in enumerate(S) if s[0] == "fase"]; cort = [0.] + fases[1:] + [st[-1]] + [DT]
m = np.zeros(N, np.float32); X = int(1.8 * SR)
for j, n in enumerate(NOMES):
    a, b = int(cort[j] * SR), int(cort[j + 1] * SR); tr = mus(n); L = b - a + X; o = np.zeros(L, np.float32); pos = 0; f = int(3 * SR)
    while pos < L:
        g = tr.copy(); g[:f] *= np.linspace(0, 1, f) if pos else 1; g[-f:] *= np.linspace(1, 0, f); q = min(len(g), L - pos); o[pos:pos + q] += g[:q]; pos += len(g) - f
    o /= np.sqrt((o ** 2).mean()); o[:X] *= np.linspace(0, 1, X) if j else 1; o[-X:] *= np.linspace(1, 0, X); e = min(N, a + L); m[a:e] += o[:e - a]
F = int(3 * SR); m[-F:] *= np.linspace(1, 0, F)
D = Diretor(voz, DT, longo=True); nv = 0
def w(k, p): return next((x[1] for x in WD[k] if x[0].lower().strip(".,!?:").startswith(p)), 1.) + .12
for k, (tp, x, _, _) in enumerate(S):
    s = st[k]
    if tp == "gancho": D.add("lorota_vinheta" if x == 0 else "whoosh_2", s + .02); (D.add("lorota_bipe", s + w(k, "mesmo")) if x == 3 else None)
    elif tp == "ola": D.add("carimbo", s + w(k, "hoje"), prio=1)
    elif tp == "regras": [D.add("lorota_bolha", s + w(k, p)) for p in ("vinte", "acertou", "bônus", "perder")]
    elif tp == "fase": D.add("lorota_vinheta", s + .05, prio=2)
    elif tp == "meio": D.add({13: "stinger_3", 23: "lorota_bipe", 27: "carimbo", 28: "tambor_impacto"}[x], s + (.05 if x != 27 else w(k, "mesmo")), prio=2)
    elif tp == "q":
        T0 = s + vd[k] + .30; n = P[x]["timer"]
        if x % 3 == 0: D.add("whoosh_1", s)
        for j in range(min(n, 5)): D.add(f"lorota_tempo_{j + 1 + (5 - min(n, 5))}", T0 + j + (n - min(n, 5)))
    elif tp == "r":
        nv += 1; D.add(f"lorota_verdade_{nv % 3 + 1}", s + .03, prio=2)
        if x == 24: D.add("torcida_comemora", s + w(k, "tetra"), clima=True)
        if x == 28: D.add("torcida_reacao_gol", s + .15, clima=True)
    elif tp == "treta": D.add("lorota_nariz_2", s + w(k, "aí"))
    elif tp == "fim": D.add("lorota_vinheta", s + .02, prio=3)
fx = D.render(); print(D.relatorio()); mu = D.musica(m, db=-20); g = np.ones(N, np.float32)
for k, (tp, x, _, _) in enumerate(S):
    if tp == "q": a = int((st[k] + vd[k] + .3) * SR); b = int((st[k] + du[k]) * SR); g[a:b] = 1.35
g = np.convolve(np.pad(g, (8820, 8820), "edge")[::441], np.ones(20) / 20, "same"); g = np.interp(np.arange(N), (np.arange(len(g)) * 441 - 8820), g).astype(np.float32)
mix = voz + mu * g + fx; mix /= max(1, np.abs(mix).max() / .97); wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false -ar 44100 mixn.wav", shell=True, check=True)
r = lambda z, q: 20 * np.log10(np.sqrt((z[q] ** 2).mean()) + 1e-9)
fala = D.env > .02; print("voz %.1f | música sob a voz %.1f | música nas pausas %.1f | efeitos %.1f dB" % (r(voz, fala), r(mu * g, fala), r(mu * g, ~fala), r(fx, np.abs(fx) > 1e-4)), DT)
