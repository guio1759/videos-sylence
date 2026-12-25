"""SOM DE TERROR — biblioteca + travas (pedido do usuário 25/12/2026: "vc só tem um de susto que é uma pessoa gritando,
vc colocou isso até quando a luz chegou, nada a ver"). 125 sons em assets/sfx_terror (catalogo.json diz tipo, uso, pico e crédito).

  from som_terror import Terror, listar
  print(listar("luz_ovni"))                      # nomes e uso de um tipo; listar() = tudo
  T = Terror(duracao)
  T.ev("susto_1", t)                             # o PICO do som cai em t (o corte/aparição), não o começo
  T.ev("grito_mulher", t, quem="a moça na cama") # voz humana/risada/criatura só entra dizendo QUEM em cena faz o som
  T.cama("clima_terror", t0, t1)                 # fundo em loop com fade
  bus = T.render(); print(T.relatorio())         # float32 mono 44100, para somar antes do nivelador (level()/ducking do mix.py)

Travas (dão erro na hora, para corrigir antes de renderizar):
  1. voz_humana, risada e criatura exigem quem=...: é a pessoa/bicho que ESTÁ fazendo o som na cena. Luz, objeto, corte e título NUNCA gritam.
  2. O mesmo susto/batida/sobe não repete a menos de 90 s, e cada susto_N só 1 vez por vídeo.
  3. Grito de gente: no máximo 1 por short e 2 por longo. Susto grande: 3 por short, 6 por longo.
Escolha pelo que a frase diz: luz/OVNI = luz_ovni; aproximação = sobe; aparição = susto/batida_aguda; porta = objeto; assombração = fantasma.
Se a frase diz que a pessoa NÃO conseguiu gritar, usar coração/ofego/silêncio, jamais grito."""
import json, os, subprocess, numpy as np
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "sfx_terror"); SR = 44100
CAT = json.load(open(os.path.join(DIR, "catalogo.json"))); PEDE_QUEM = {"voz_humana", "risada", "criatura"}; _c = {}
# volume de pico por tipo (voz nivelada em ~0,85)
VOL = dict(susto=.75, batida=.55, sobe=.5, objeto=.45, fantasma=.38, criatura=.45, voz_humana=.4, risada=.4, coracao=.4, luz_ovni=.38, aviso=.35, passagem=.35, clima=.12)


def load(n):
    if n not in _c:
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(DIR, CAT[n]["arq"]), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True)
        _c[n] = np.frombuffer(r.stdout, np.float32)
    return _c[n]


def listar(tipo=None): return "\n".join(f"{n} [{v['tipo']}, {v['dur']} s]: {v['uso']}" for n, v in sorted(CAT.items(), key=lambda q: (q[1]["tipo"], q[0])) if tipo in (None, v["tipo"]))


class Terror:
    def __init__(self, dur): self.dur = dur; self.short = dur < 180; self.e = []; self.c = []

    def ev(self, n, t, quem=None, vol=1.0, corta=None):
        v = CAT.get(n)
        if not v: raise ValueError(f"som '{n}' não existe; veja listar()")
        k = v["tipo"]
        if k in PEDE_QUEM and not quem: raise ValueError(f"'{n}' é {k}: diga quem=... (quem na cena faz esse som). Se ninguém faz, use outro som.")
        for t2, n2, *_ in self.e:
            if n2 == n and k in ("susto", "batida", "sobe") and (k == "susto" or abs(t2 - t) < 90): raise ValueError(f"'{n}' repetido ({t2:.1f}s e {t:.1f}s): troque por outro do tipo {k}")
        q = lambda f: sum(f(x[1]) for x in self.e)
        if n.startswith("grito") and q(lambda m: m.startswith("grito")) >= (1 if self.short else 2): raise ValueError("grito demais neste vídeo")
        if k == "susto" and q(lambda m: CAT[m]["tipo"] == "susto") >= (3 if self.short else 6): raise ValueError("susto grande demais neste vídeo")
        self.e.append((float(t), n, vol, corta, quem))

    def cama(self, n, t0, t1, vol=1.0, fade=1.5): self.c.append((n, t0, t1, vol, fade))

    def render(self):
        N = int(self.dur * SR); y = np.zeros(N, np.float32)
        def soma(x, i):
            if i < 0: x = x[-i:]; i = 0
            f = min(N, i + len(x))
            if f > i: y[i:f] += x[:f - i]
        for t, n, vol, corta, _ in self.e:
            x = load(n) * VOL[CAT[n]["tipo"]] * vol
            if corta: x = x[:int(corta * SR)].copy(); k = min(len(x), int(.25 * SR)); x[-k:] *= np.linspace(1, 0, k, dtype=np.float32)
            soma(x, int((t - CAT[n]["pico"]) * SR))
        for n, t0, t1, vol, fade in self.c:   # loop com emenda cruzada de 1 s
            b = load(n); L = int((t1 - t0) * SR); X = min(SR, len(b) // 4); r = np.linspace(0, 1, X, dtype=np.float32); q = np.zeros(L + len(b), np.float32); i = 0
            while i < L:
                s = b.copy(); s[-X:] *= 1 - r
                if i: s[:X] *= r
                q[i:i + len(b)] += s[:len(q) - i]; i += len(b) - X
            q = q[:L]; f = min(L // 2, int(fade * SR)); q[:f] *= np.linspace(0, 1, f); q[-f:] *= np.linspace(1, 0, f); soma(q * VOL[CAT[n]["tipo"]] * vol, int(t0 * SR))
        return y

    def relatorio(self): return "\n".join(f"{t:6.1f}s {n} [{CAT[n]['tipo']}]" + (f" <- {q}" if q else "") for t, n, _, _, q in sorted(self.e, key=lambda x: x[0]))


if __name__ == "__main__": import sys; print(listar(sys.argv[1] if len(sys.argv) > 1 else None))
