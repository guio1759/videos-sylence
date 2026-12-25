"""DIRETOR DE SOM — filtra e nivela os efeitos ANTES da mixagem (pedido do usuário 21/12/2026: "sons de gol repetitivos,
muito altos, poluindo o vídeo; tenha mais inteligência usando esses áudios"). Vale para TODOS os canais.

Uso no mix.py (troca o add() antigo, que somava tudo sem limite):
    from diretor_som import Diretor
    D = Diretor(voz, duracao, longo=True)          # voz = np.float32 mono 44100 já posicionada
    D.add("whoosh_2", t)                           # o volume é calculado aqui: NÃO passar ganho
    D.add("torcida_grita_gol", t, clima=True)      # clima=True só no(s) ponto(s) alto(s) do vídeo
    fx = D.render(); print(D.relatorio())
    mix = voz + D.musica(m) + fx                   # musica(): nivela a trilha 22 dB abaixo da voz, com ducking suave

Regras (aplicadas sozinhas):
  1. Volume por família, sempre ABAIXO do pico da voz; sob narração cai mais 5 dB.
  2. Nada empilhado: 1 efeito por vez (0,35 s); ganha o de maior prioridade.
  3. Sem repetição: o mesmo som só volta depois do intervalo da família; swish/whoosh/pop revezam entre variações.
  4. Teto: 10 efeitos/min no longo, 22/min no short. Sobrou, corta os de menor prioridade.
  5. Torcida/gol/explosão/buzina/grito: máx. 3 por vídeo (1 no short), cortados em 2,2 s com fade. O resto vira toque discreto.
  6. Tique/tecla: máx. 4 seguidos por evento e baixinhos.
Silêncio é recurso: trecho só com voz e trilha NÃO é defeito.
"""
import os, sys, numpy as np
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "sfx")); import sfxlib
SR = 44100
# família: (dB abaixo do pico da voz, prioridade, intervalo mínimo do MESMO som em s, duração máx em s)
FAM = {"clima": (-9, 9, 40, 2.2), "impacto": (-10, 7, 12, 1.5), "revela": (-13, 6, 5, 1.2), "passagem": (-17, 4, 3, 0.8),
       "toque": (-19, 3, 2, 0.4), "contagem": (-23, 2, 0, 0.12), "ambiente": (-32, 1, 0, 12),
       # família "melodia" (25/12/2026): sons afinados do mascote Lorota (marimba/bolha), tocam como notas da trilha, sem bater em teto de minuto
       "melodia": (-18, 5, 0.5, 1.4), "mascote": (-15, 7, 8, 1.4)}
DE = {}
for f, ns in {"clima": "torcida_aww torcida_comemora torcida_grita_gol torcida_grito_homens torcida_reacao_gol explosao buzzer grito",
              "impacto": "bass_hit tambor_impacto whoosh_boom stinger_3 carimbo riser porta_chute apito_juiz",
              "passagem": "whoosh_1 whoosh_2 whoosh_3 whoosh_grave swipe_rapido lorota_vento", "toque": "pop_1 swish_1 digitando sussurros",
              "contagem": "tique tecla", "melodia": "lorota_tempo_1 lorota_tempo_2 lorota_tempo_3 lorota_tempo_4 lorota_tempo_5 lorota_bolha lorota_bipe",
              "revela": "ding apito_curto glitch_1 chute_bola_1 chute_bola_2 camera_click obturador coracao_batida coracao_rapido", "mascote": "lorota_verdade_1 lorota_verdade_2 lorota_verdade_3 lorota_nariz_1 lorota_nariz_2 lorota_nariz_3 lorota_vinheta", "ambiente": "estadio_ambiente san_siro_derby"}.items():
    for n in ns.split(): DE[n] = f
VAR = {"passagem": ["whoosh_2", "whoosh_1", "whoosh_3", "swipe_rapido"]}


class Diretor:
    def __init__(self, voz, dur, longo=True, max_clima=None):
        self.N = int(dur * SR); self.dur = dur; self.longo = longo; self.ev = []; self.cortes = Counter()
        v = np.zeros(self.N, np.float32); v[:min(self.N, len(voz))] = voz[:self.N]
        self.env = np.sqrt(np.convolve(v ** 2, np.ones(8820) / 8820, "same"))
        self.pv = float(np.percentile(np.abs(v[np.abs(v) > 0.01]), 99)) if (np.abs(v) > 0.01).any() else 0.7
        fala = self.env[self.env > 0.02]; self.rv = float(np.sqrt((fala ** 2).mean())) if len(fala) else 0.12
        self.max_clima = max_clima if max_clima is not None else (3 if longo else 1)
        self.teto = 10 if longo else 22

    def add(self, nome, t, *_, clima=False, prio=0):
        f = DE.get(nome, "revela"); self.ev.append([max(0.0, float(t)), nome, f, FAM[f][1] + prio + (3 if clima else 0), clima])

    def _escolher(self):
        ev = sorted(self.ev, key=lambda e: (-e[3], e[0])); ok = []; nc = 0; ult = {}
        for e in ev:
            t, n, f, p, cl = e
            if f == "ambiente": ok.append(e); continue
            if f == "clima":
                if nc >= self.max_clima or any(abs(t - x[0]) < 20 for x in ok if x[2] == "clima"): self.cortes["clima demais"] += 1; continue
            gap = 0.35 if f != "contagem" else 0.08
            if any(abs(t - x[0]) < (gap if x[2] != "clima" else 1.2) for x in ok if x[2] != "ambiente"): self.cortes["empilhado"] += 1; continue
            if f == "contagem" and sum(1 for x in ok if x[2] == "contagem" and abs(t - x[0]) < 3) >= 4: self.cortes["tique demais"] += 1; continue
            alvo = [n]
            if f in VAR: alvo = [n] + [v for v in VAR[f] if v != n]
            esc = next((a for a in alvo if all(abs(t - u) >= FAM[f][2] for u in ult.get(a, []))), None)
            if esc is None: self.cortes["repetido"] += 1; continue
            if f not in ("contagem", "melodia"):
                viz = sorted([x[0] for x in ok if x[2] not in ("contagem", "ambiente", "melodia") and abs(t - x[0]) < 60] + [t])
                if any(sum(1 for y in viz if x0 <= y < x0 + 60) > self.teto for x0 in viz): self.cortes["teto por minuto"] += 1; continue
            if f == "clima": nc += 1
            e[1] = esc; ult.setdefault(esc, []).append(t); ok.append(e)
        return sorted(ok, key=lambda e: e[0])

    def render(self):
        self.ok = self._escolher(); fx = np.zeros(self.N, np.float32)
        for t, n, f, p, cl in self.ok:
            s = sfxlib.load(n).copy()[:int(FAM[f][3] * SR)]; pk = np.abs(s).max() + 1e-9
            i = int(t * SR); e = min(self.N, i + len(s))
            if e <= i: continue
            db = FAM[f][0] - (5 if self.env[i:e].mean() > 0.02 and f != "ambiente" else 0)
            s *= self.pv * 10 ** (db / 20) / pk
            r = min(len(s), int((0.8 if f == "clima" else 0.08) * SR)); s[-r:] *= np.linspace(1, 0, r)
            fx[i:e] += s[:e - i]
        lim = self.pv * 10 ** (-8 / 20); return np.clip(fx, -lim, lim)

    def musica(self, m, db=-22):
        """trilha suave: RMS `db` dB abaixo da voz; +4 dB nas pausas, com transição lenta (0,6 s), sem bombear."""
        m = m[:self.N] / (np.sqrt((m[:self.N] ** 2).mean()) + 1e-9) * self.rv * 10 ** (db / 20)
        k = int(0.6 * SR); a = (self.env < 0.015).astype(np.float64); c = np.cumsum(np.r_[0, a])
        i = np.arange(self.N); j0 = np.maximum(0, i - k // 2); j1 = np.minimum(self.N, i + k // 2)
        return (m * (1 + 0.58 * ((c[j1] - c[j0]) / (j1 - j0)))).astype(np.float32)

    def relatorio(self):
        q = [e for e in self.ok if e[2] not in ("contagem", "ambiente")]
        return (f"efeitos: {len(self.ev)} pedidos → {len(self.ok)} usados ({len(q) / self.dur * 60:.1f}/min sem tiques); "
                f"momentos de torcida/impacto forte: {sum(e[2] == 'clima' for e in q)}; cortados: {dict(self.cortes)}")
