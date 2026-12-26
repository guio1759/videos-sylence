import sys, json, subprocess, numpy as np
sys.path.insert(0, "../../../toolkit/common"); from diretor_som import Diretor
from scipy.io import wavfile
from linha import PL, TOTAL
SR = 44100; DT = TOTAL; N = int(DT * SR); voz = np.zeros(N, np.float32)
for p in PL:
    _, v = wavfile.read(f"v/{p['h']}.wav"); v = v.astype(np.float32) / 32768; a = int(p["voz"] * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= .9 / np.abs(voz).max()
def mus(n):
    b = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f"../../../assets/musicas/{n}.mp3", "-af", "highpass=f=45,equalizer=f=2600:t=q:w=1.1:g=-3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]); m = np.frombuffer(b, np.float32).copy(); ok = np.where(np.abs(m) > .01)[0]; return m[ok[0]:ok[-1]]
T0 = lambda est, j=0: next(p["t0"] for p in PL if p["est"] == est and p["j"] == j)
FX_ = [("Opinions", 0), ("City_In_The_Rearview", T0("milhao")), ("Space_Jazz", T0("bilhao")), ("Letting_Go_Of_The_Past", T0("fim")), ("Opinions", T0("cta"))]
m = np.zeros(N, np.float32); X = int(1.8 * SR); cort = [t for _, t in FX_] + [DT]
for j, (n, _) in enumerate(FX_):
    a, b = int(cort[j] * SR), int(cort[j + 1] * SR); tr = mus(n); L = b - a + X; o = np.zeros(L, np.float32); pos = 0; f = int(3 * SR)
    while pos < L:
        g = tr.copy(); g[:f] *= np.linspace(0, 1, f) if pos else 1; g[-f:] *= np.linspace(1, 0, f); q = min(len(g), L - pos); o[pos:pos + q] += g[:q]; pos += len(g) - f
    o /= np.sqrt((o ** 2).mean()); o[:X] *= np.linspace(0, 1, X) if j else 1; o[-X:] *= np.linspace(1, 0, X); e = min(N, a + L); m[a:e] += o[:e - a]
F = int(3 * SR); m[-F:] *= np.linspace(1, 0, F)
D = Diretor(voz, DT, longo=True); PAS = ["lorota_vento", "whoosh_1", "swipe_rapido", "whoosh_3"]; ne = 0      # passagem só em estação sim, estação não, revezando 4 sons
for p in PL:
    t, c = p["t0"], p["cena"]
    if p["novo"] and p["i"] and p["est"] not in ("milhao", "bilhao", "trilhao", "fim"):
        ne += 1
        if ne % 2: D.add(PAS[ne // 2 % 4], t - .15)
    if p["est"] in ("milhao", "bilhao") and p["novo"] or c == "d:trilhao": D.add("lorota_vinheta", p["voz"] + .3, prio=4)
    if c in ("d:quiz1", "d:quiz2"): [D.add(f"lorota_tempo_{3 + k}", t + p["d"] - 2.75 + k, prio=3) for k in range(3)]
    if c in ("d:placa", "f:cinema_0"): D.add("lorota_verdade_2", p["voz"] + .4, prio=2)
    if c == "d:bilhete": D.add("lorota_bolha", t + .2)
    if c == "v:demol_0": D.add("carimbo", p["voz"] + min(1.2, p["vd"] * .4), prio=1)
    if c == "d:acabou": D.add("bass_hit", p["voz"] + p["vd"] * .62, prio=4)
    if c == "d:pilha4": D.add("whoosh_boom", t, prio=2)
    if c == "d:ola": D.add("lorota_verdade_1", p["voz"] + .3)
    if c == "d:seg2b": D.add("lorota_nariz_1", t + .1, prio=2)
    if c == "f:mamute_4": D.add("tambor_impacto", p["voz"], prio=2)
fx = D.render(); print(D.relatorio()); mu = D.musica(m, db=-21); mix = voz + mu + fx; mix /= max(1, np.abs(mix).max() / .97); wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-13.5:TP=-1.5:LRA=11,alimiter=limit=0.85:level=false -ar 44100 mixn.wav", shell=True, check=True)
r = lambda z, q: 20 * np.log10(np.sqrt((z[q] ** 2).mean()) + 1e-9); fala = D.env > .02
print("voz %.1f | música sob a voz %.1f | música nas pausas %.1f | efeitos %.1f dB" % (r(voz, fala), r(mu, fala), r(mu, ~fala), r(fx, np.abs(fx) > 1e-4)), DT)
json.dump([[round(e[0], 2), e[1]] for e in D.ok], open("fx.json", "w"))
