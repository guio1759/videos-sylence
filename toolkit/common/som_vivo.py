"""SOM VIVO para SHORTS (pedido do usuário 23/12/2026: "os vídeos tão meio sem efeitos e musiquinhas").
Medição dos shorts de 24/12 feitos com diretor_som: trilha+efeitos ficavam ~21 dB ABAIXO da voz (quase inaudíveis).
Referências de shorts que prendem: trilha 12–15 dB abaixo da voz quando ela fala, subindo nas pausas; efeito em cada
coisa que APARECE na tela, mas curto e abaixo da voz (o problema de 21/12 era efeito ALTO e REPETIDO, não efeito em si).

O que este mixer faz (tudo automático, níveis relativos ao RMS da voz):
  trilha   : -13 dB sob a fala, -7 dB nas pausas (transição de 0,4 s), abertura forte nos 0,5 s iniciais, final que cresce.
             Pode ter 2 faixas (troca no re-gancho com crossfade + riser) e "abafar" (passa-baixa) num trecho de suspense.
  queda    : 0,35 s de silêncio da trilha antes da grande revelação; volta com impacto (o famoso "drop").
  efeitos  : sintetizados aqui (pop, sub-boom, riser reverso, tique, brilho) + biblioteca assets/sfx. Família define volume.
             Nunca 2 efeitos a menos de 0,22 s; pops variam de tom; torcida no máx. 1 por short; teto 40/min.
  ambiente : torcida de estádio bem baixinha por baixo de tudo (-30 dB), porque a cena é um estádio.
Uso:
  from som_vivo import Mix
  M = Mix(voz_wav, total)
  M.trilha("Galactic_Rap", ss=0); M.trilha("Crossing_the_Chasm", ss=40, de=30.1)   # 2ª faixa a partir de 30,1 s
  M.abafa(31.5, 37.6); M.drop(43.6)
  M.ev("whoosh", t) ; M.ev("pop", t) ; M.ev("boom", t) ; M.ev("riser", t_fim) ; M.ev("ding", t) ; M.ev("torcida_comemora", t)
  M.render("saida.wav"); print(M.relatorio())
"""
import os, sys, subprocess, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "sfx")); import sfxlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sfx_encaixe as SE
SR = 44100; MUS = "/home/claude/musica"
rng = np.random.default_rng(7)

# ---------- efeitos sintetizados (sem licença, feitos em código) ----------
def _env(n, a=.004, r=None):
    e = np.ones(n); k = max(1, int(a * SR)); e[:k] = np.linspace(0, 1, k)
    if r: e *= np.exp(-np.arange(n) / (r * SR))
    return e
def pop(f=880):
    n = int(.09 * SR); t = np.arange(n) / SR; fr = f * (1.6 - .6 * np.minimum(1, t / .03))
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * _env(n, .002, .025)
def boom():
    n = int(1.1 * SR); t = np.arange(n) / SR; fr = 38 + 70 * np.exp(-t * 18)
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) * _env(n, .003, .32); cl = rng.standard_normal(n) * _env(n, .001, .012) * .5
    return np.tanh(1.6 * (s + cl))
def riser(d=1.4):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    nz = sosfiltfilt(butter(2, [600, 7000], "band", fs=SR, output="sos"), rng.standard_normal(n))
    fr = 200 + 900 * u ** 2; tone = np.sin(2 * np.pi * np.cumsum(fr) / SR)
    s = (nz * .6 + tone * .4) * u ** 2.2; s[-int(.02 * SR):] *= np.linspace(1, 0, int(.02 * SR)); return s
def tick():
    n = int(.03 * SR); return rng.standard_normal(n) * _env(n, .0005, .004)
def brilho():
    n = int(.9 * SR); t = np.arange(n) / SR; s = sum(np.sin(2 * np.pi * f * t + i) for i, f in enumerate((1568, 2093, 2637, 3136)))
    return s * _env(n, .01, .25) * (1 + .3 * np.sin(2 * np.pi * 9 * t))
def whoosh(d=.45):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d; nz = rng.standard_normal(n); out = np.zeros(n); blk = 512
    for i in range(0, n, blk):
        fc = 400 + 3800 * np.sin(np.pi * u[i]) ** 2
        out[i:i + blk] = sosfiltfilt(butter(2, [fc * .7, min(fc * 1.5, 18000)], "band", fs=SR, output="sos"), nz[i:i + blk + 0])[:len(out[i:i + blk])] if i + blk <= n else nz[i:] * .3
    return out * np.sin(np.pi * u) ** 1.5
SINT = {"pop": pop, "boom": boom, "riser": riser, "tick": tick, "brilho": brilho}
WH = ["whoosh_2", "whoosh_1", "whoosh_3", "swipe_rapido"]
# família: dB relativo ao RMS da voz (sob fala, nas pausas), pico em segundos (alinha o pico no tempo pedido)
FAM = {"whoosh": (-12, -8, .22), "pop": (-15, -11, .004), "tick": (-20, -16, 0), "boom": (-3, -2, .01), "riser": (-11, -7, None),
       "brilho": (-14, -10, .01), "ding": (-12, -8, .01), "carimbo": (-11, -8, .01), "buzzer": (-12, -9, .02), "bass_hit": (-8, -6, .01),
       "torcida_comemora": (-12, -9, .25), "torcida_aww": (-12, -9, .2), "camera_click": (-16, -12, 0), "tambor_impacto": (-8, -6, .02)}

def _mp3(nome, ss, dur):
    p = f"{MUS}/{nome}.mp3"; o = f"/tmp/sv_{nome}_{ss}.wav"
    subprocess.run(f"ffmpeg -loglevel error -y -stream_loop 3 -ss {ss} -t {dur + 1} -i {p} -ac 1 -ar {SR} {o}", shell=True, check=True)
    return wavfile.read(o)[1].astype(np.float32) / 32768

class Mix:
    def __init__(self, voz, total):
        v = wavfile.read(voz)[1].astype(np.float32) / 32768; v = v.mean(1) if v.ndim > 1 else v
        self.T = total; self.N = int(total * SR); self.v = np.zeros(self.N, np.float32); self.v[:min(self.N, len(v))] = v[:self.N]
        e = np.sqrt(np.convolve(self.v ** 2, np.ones(4410) / 4410, "same")); self.fala = e > 0.02
        self.rv = float(np.sqrt((self.v[self.fala] ** 2).mean())); self.faixas = []; self.evs = []; self.ab = []; self.drops = []

    def trilha(self, nome, ss=0, de=0.0): self.faixas.append((nome, ss, de))
    def abafa(self, a, b): self.ab.append((a, b))
    def drop(self, t): self.drops.append(t)
    def ev(self, nome, t, k=0.0): self.evs.append((float(t), nome, k))

    def _musica(self):
        m = np.zeros(self.N, np.float32); fx = sorted(self.faixas, key=lambda q: q[2])
        for j, (nome, ss, de) in enumerate(fx):
            ate = fx[j + 1][2] if j + 1 < len(fx) else self.T; a = int(de * SR); b = int(ate * SR); x = _mp3(nome, ss, ate - de + 1)
            x = x / (np.sqrt((x ** 2).mean()) + 1e-9); seg = np.zeros(self.N, np.float32); L = min(len(x), self.N - a); seg[a:a + L] = x[:L]
            cf = int(.8 * SR); w = np.zeros(self.N); w[a:b] = 1
            if j > 0: w[max(0, a - cf):a] = np.linspace(0, 1, a - max(0, a - cf)); seg[max(0, a - cf):a] = x[:a - max(0, a - cf)] if a - max(0, a - cf) <= len(x) else 0
            if j + 1 < len(fx): w[b - cf:b] = np.linspace(1, 0, cf); w[b:] = 0
            m += seg * w
        # nível: -13 dB sob a fala, -7 nas pausas, transição suave
        g = np.where(self.fala, 10 ** (-13 / 20), 10 ** (-7 / 20)).astype(np.float64); k = int(.4 * SR); g = np.convolve(g, np.ones(k) / k, "same")
        g[:int(.5 * SR)] = np.maximum(g[:int(.5 * SR)], 10 ** (-9 / 20))                       # abertura com presença
        f0 = int((self.T - 3) * SR); g[f0:] *= np.linspace(1, 1.6, self.N - f0)                  # final cresce…
        r = int(.7 * SR); g[-r:] *= np.linspace(1, 0, r)                                         # …e fecha
        m = m * g * self.rv
        for a, b in self.ab:                                                                     # trecho abafado (suspense)
            i, j = int(a * SR), min(self.N, int(b * SR)); lp = sosfiltfilt(butter(4, 450, "low", fs=SR, output="sos"), m[i:j]).astype(np.float32)
            c = int(.25 * SR); w = np.ones(j - i); w[:c] = np.linspace(0, 1, c); w[-c:] = np.linspace(1, 0, c); m[i:j] = m[i:j] * (1 - w) + lp * w * 1.4
        for t in self.drops:                                                                     # drop: silêncio antes da revelação
            i = int((t - .38) * SR); j = int(t * SR); c = int(.06 * SR); m[i:j] *= np.r_[np.linspace(1, 0, c), np.zeros(j - i - c)]
        return m

    def _efeitos(self):
        fx = np.zeros(self.N, np.float32); usados = []; self.cortes = 0; ntor = 0; pops = 0
        for t, nome, k in sorted(self.evs):
            if any(abs(t - u) < .22 for u, n in usados if n != "riser") and nome not in ("riser",): self.cortes += 1; continue
            if nome.startswith("torcida"):
                if ntor >= 1: self.cortes += 1; continue
                ntor += 1
            fam = nome
            if nome == "whoosh": nome = WH[sum(1 for _, n in usados if n in WH) % 4]
            if nome in SINT:
                s = SINT[nome](880 * 2 ** (((pops % 4) - 1.5) / 6)) if nome == "pop" else SINT[nome](); pops += nome == "pop"
            else: s = sfxlib.load(nome).astype(np.float64)[:int(2.2 * SR)]
            s = s / (np.sqrt((s[np.abs(s) > np.abs(s).max() * .05] ** 2).mean()) + 1e-9)
            f = FAM.get(fam, (-13, -9, .01)); pk = (SE.pico(nome) if fam == "whoosh" else f[2]) if f[2] is not None else len(s) / SR
            i = int((t - pk) * SR); i0 = max(0, i); s = s[i0 - i:]; e = min(self.N, i0 + len(s))
            if e <= i0: continue
            db = f[0] if self.fala[i0:e].mean() > .3 else f[1]
            x = (s[:e - i0] * self.rv * 10 ** ((db + k) / 20)).astype(np.float32)
            r = min(len(x), int(.05 * SR)); x[-r:] *= np.linspace(1, 0, r); fx[i0:e] += x; usados.append((t, nome))
        self.usados = usados; return fx

    def render(self, out):
        amb = sfxlib.load("estadio_ambiente").astype(np.float32); amb = np.tile(amb, self.N // len(amb) + 1)[:self.N]
        amb = amb / (np.sqrt((amb ** 2).mean()) + 1e-9) * self.rv * 10 ** (-30 / 20)
        x = self.v + self._musica() + self._efeitos() + amb; x /= max(1, np.abs(x).max() / .98)
        tmp = out + ".raw.wav"; wavfile.write(tmp, SR, (x * 32767).astype(np.int16))
        subprocess.run(f"ffmpeg -loglevel error -y -i {tmp} -af loudnorm=I=-14:TP=-1.5 -ar 44100 {out}", shell=True, check=True)

    def relatorio(self):
        q = [n for _, n in self.usados]; return f"efeitos usados: {len(q)} ({len(q) / self.T * 60:.0f}/min), cortados por empilhar: {self.cortes}; tipos: {dict((n, q.count(n)) for n in set(q))}"
