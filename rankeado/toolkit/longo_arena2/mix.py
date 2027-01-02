import sys, json, subprocess, numpy as np
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from diretor_som import Diretor
from scipy.io import wavfile
from cenas import S, L, I, w, ptos, QT, DU_, VOFF
SR = 44100; T0 = L["t0"]; DT = float(T0[-1]); N = int(DT * SR); voz = np.zeros(N, np.float32)
ganho = lambda v: float(np.clip(.088 / np.sqrt((v[np.abs(v) > .02] ** 2).mean()), .7, 1.5))
for k in range(len(S)):
    _, v = wavfile.read(f"v/p_{k:02d}.wav"); v = v.astype(np.float32) / 32768; v = v * ganho(v); a = int((T0[k] + VOFF) * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
voz *= .9 / np.abs(voz).max()
def mus(n):
    b = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f"/home/claude/musica/{n}.mp3", "-af", "highpass=f=45,equalizer=f=2600:t=q:w=1.1:g=-3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]); m = np.frombuffer(b, np.float32).copy(); ok = np.where(np.abs(m) > .01)[0]; return m[ok[0]:ok[-1]]
MJ = json.load(open("musica.json")); cort = [T0[I[tuple(x)]] for x in MJ["inicio"]] + [DT]; m = np.zeros(N, np.float32); X = int(1.8 * SR)
for j, n in enumerate(MJ["faixas"]):
    a, b = int(cort[j] * SR), int(cort[j + 1] * SR); tr = mus(n); Ln = b - a + X; o = np.zeros(Ln, np.float32); pos = 0; f = int(3 * SR)
    while pos < Ln:
        g = tr.copy(); g[:f] *= np.linspace(0, 1, f) if pos else 1; g[-f:] *= np.linspace(1, 0, f); q = min(len(g), Ln - pos); o[pos:pos + q] += g[:q]; pos += len(g) - f
    o /= np.sqrt((o ** 2).mean()); o[:X] *= np.linspace(0, 1, X) if j else 1; o[-X:] *= np.linspace(1, 0, X); e = min(N, a + Ln); m[a:e] += o[:e - a]
F = int(3 * SR); m[-F:] *= np.linspace(1, 0, F)
D = Diretor(voz, DT, longo=True); A = D.add
def at(tp, x, p, n=0): k = I[(tp, x)]; return T0[k] + w(k, p, n)
A("whoosh_2", .05); A("carimbo", at("gancho", 0, "só")); A("lorota_vento", at("gancho", 1, "cair")); A("carimbo", at("gancho", 3, "fora"), prio=1)
A("lorota_vinheta", T0[I[("escolha", 0)]] + .05)
k = I[("escolha", 1)]; t5 = T0[k] + w(k, "segundos") + .55; [A(f"lorota_tempo_{j + 1}", t5 + j) for j in range(5)]
A("apito_curto", at("todas", 1, "valendo"), prio=2)
for tp in ("balao", "bici", "terreno"): A("stinger_3", T0[I[(tp, 0)]] + .1, prio=2)
A("whoosh_1", at("balao", 1, "encher")); A("lorota_vento", at("balao", 3, "murchou")); A("whoosh_boom", T0[I[("balao", 7)]] + 1., prio=2)
A("lorota_bipe", at("bici", 2, "oitavo")); A("camera_click", at("bici", 4, "centésimo") - .3, prio=3); A("ding", at("bici", 4, "passa"), prio=1)
A("whoosh_3", at("terreno", 2, "tarauacá") - .2); A("lorota_bipe", at("terreno", 2, "sergipe")); A("lorota_vento", at("terreno", 3, "fora"))
A("tambor_impacto", at("zero", 0, "zero") - .1, prio=3); A("lorota_vinheta", at("cabo", 0, "repescagem"), prio=3)
for x in range(1, 5): A("whoosh_1", T0[I[("cabo", x)] + 1] - 1.25)
A("torcida_comemora", at("cabo", 5, "fortaleza", 1), clima=True); A("stinger_3", T0[I[("doze", 1)]] + .05, prio=2)
for j in range(9):
    k = I[("duelo", j)]; P = ptos(j)
    for i, (q, tp, win) in enumerate(P):
        if i == 2: A("ding" if j % 2 else "lorota_verdade_2", T0[k] + tp, prio=2)
        else: A("lorota_bolha", T0[k] + tp)
        if j in (0, 7) or i == 2: A("whoosh_2", T0[k] + QT[k][i][1] + VOFF - .95)
k = I[("duelo", 7)]; A("torcida_grita_gol", T0[k] + ptos(7)[2][1] + .1, clima=True, prio=3); A("coracao_batida", T0[k] + QT[k][2][1] - 1.)
A("whoosh_grave", at("tres", 1, "gira")); A("lorota_vento", at("tres", 1, "acabou")); A("lorota_vinheta", T0[I[("final", 0)]] + .05, prio=3)
for x in range(1, 5): A(f"lorota_verdade_{x % 3 + 1}", T0[I[("final", x)]] + ptos(9)[x - 1][1], prio=2)
k = I[("final", 5)]; A("tambor_impacto", T0[k] + .05, prio=1); A("whoosh_2", T0[k] + w(k, "roleta")); [A("coracao_batida", T0[k] + w(k, "olha") + .2 + i * 1.1) for i in range(3)]
A("torcida_comemora", T0[I[("campea", 0)]] + .45, clima=True, prio=3); A("lorota_bipe", at("cta", 1, "inscreve"))
fx = D.render(); print(D.relatorio()); mu = D.musica(m, db=-20); mix = voz + mu + fx; mix /= max(1, np.abs(mix).max() / .97); wavfile.write("mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run("ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false -ar 44100 mixn.wav", shell=True, check=True)
r = lambda z, q: 20 * np.log10(np.sqrt((z[q] ** 2).mean()) + 1e-9); fala = D.env > .02; print("voz %.1f | música sob voz %.1f | pausas %.1f | efeitos %.1f dB" % (r(voz, fala), r(mu, fala), r(mu, ~fala), r(fx, np.abs(fx) > 1e-4)), DT)
