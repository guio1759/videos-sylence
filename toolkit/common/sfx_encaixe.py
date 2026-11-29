"""2/3 ENCAIXAR — acha cada momento que pede som e encaixa o efeito no FRAME EXATO, sem abafar voz nem música.
Aprendido do vídeo de referência de 29/11/2026. O erro comum: colocar o efeito "no chute" (começo do arquivo no corte)
— o que o ouvido percebe é o PICO do efeito, então o pico tem que cair no frame do corte/da revelação.

Uso em Python:
    import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import sfx_encaixe as SE
    cortes = SE.cortes("v.mp4")                       # trocas de cena detectadas no vídeo mudo (s, no frame)
    ev = SE.plano(cortes, words, extra=[(7.2, "ding")])  # eventos [(t_pico, nome, ganho_rel)]
    SE.mix("narr.wav", "musica.wav", ev, total, "mix.wav")   # voz + trilha com ducking + efeitos alinhados pelo pico
    python3 sfx_encaixe.py v.mp4                       # só lista os cortes encontrados

Regras do plano (seção 17 do PLAYBOOK):
- todo corte de cena ganha som (whoosh em rodízio; corte para fundo de cor sólida/"tranco" = whoosh_boom);
- números grandes, "não/nunca/errado" e revelações ganham impacto/buzzer/ding NO frame da palavra (words.json);
- dois eventos nunca a menos de 0,18 s; o efeito durante a voz fica 4–6 dB abaixo do pico da voz, nas pausas pode igualar.
"""
import os, re, subprocess, sys, functools, unicodedata
import numpy as np
from scipy.io import wavfile

FPS = 30; SR = 44100
SFXDIR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "sfx"))


@functools.lru_cache(None)
def load(name):
    sr, x = wavfile.read(os.path.join(SFXDIR, name + ".wav")); x = x.astype(np.float32) / 32768
    return x.mean(1) if x.ndim > 1 else x


@functools.lru_cache(None)
def pico(name):
    """segundos do início do arquivo até o ataque principal (envelope 10 ms)."""
    x = np.abs(load(name)); w = int(0.01 * SR); env = np.convolve(x, np.ones(w) / w, "same")
    return float(np.argmax(env) / SR)


def snap(t, fps=FPS): return round(t * fps) / fps


def cortes(video, limiar=0.22, minimo=0.25):
    """trocas de cena do vídeo (ffmpeg scene score). Use no vídeo sem áudio, antes do mix."""
    r = subprocess.run(["ffmpeg", "-i", video, "-filter:v", f"select='gt(scene,{limiar})',showinfo", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    ts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r)]
    out = []
    for t in ts:
        if not out or t - out[-1] >= minimo: out.append(snap(t))
    return out


def _norm(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())


GATILHOS = {  # palavra -> efeito (ataque no começo da palavra)
    "nao": "buzzer", "nunca": "buzzer", "errado": "buzzer", "errou": "buzzer",
    "gol": "tambor_impacto", "campeao": "tambor_impacto", "tetra": "tambor_impacto", "tri": "tambor_impacto",
    "acertou": "ding", "certo": "ding", "resposta": "ding",
}


def plano(cortes_s, words=(), extra=(), whooshes=("whoosh_1", "whoosh_2", "whoosh_3"), riser_antes=None):
    """words: [{"w": palavra, "s": início_s}] (formato do words.json do voz.py) ou [(palavra, ms)].
    extra: [(t, nome[, ganho])] eventos manuais (timer -> "tique" a cada 1 s, revelação -> "ding").
    riser_antes: t do clímax -> riser terminando nesse frame."""
    ev = []
    for k, t in enumerate(cortes_s):
        ev.append((t, whooshes[k % len(whooshes)], 1.0))
    for w in words:
        p, s = (w.get("w") or w.get("word"), w.get("s", w.get("start"))) if isinstance(w, dict) else (w[0], w[1] / 1000)
        n = _norm(str(p))
        if n in GATILHOS: ev.append((snap(s), GATILHOS[n], 0.9))
        elif re.fullmatch(r"\d{2,}", n): ev.append((snap(s), "tambor_impacto", 0.8))
    for e in extra:
        ev.append((snap(e[0]), e[1], e[2] if len(e) > 2 else 1.0))
    if riser_antes is not None:
        ev.append((snap(riser_antes), "riser", 0.8))
    ev.sort()
    limpo = []
    for e in ev:  # tira eventos colados (< 0,18 s); prioridade para o que não é whoosh
        if e[1] == "riser": limpo.append(e); continue  # o riser termina NO clímax e pode encostar no ding/impacto
        if limpo and limpo[-1][1] != "riser" and e[0] - limpo[-1][0] < 0.18:
            if limpo[-1][1].startswith("whoosh") and not e[1].startswith("whoosh"): limpo[-1] = e
            continue
        limpo.append(e)
    return limpo


def _rd(path, N):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-ac", "1", "-ar", str(SR), "/tmp/_se.wav"], check=True)
    _, x = wavfile.read("/tmp/_se.wav"); x = x.astype(np.float32) / 32768
    return np.pad(x, (0, max(0, N - len(x))))[:N]


def mix(narr, musica, eventos, total, out, musica_db=-14, efeito_db=-5):
    """voz por cima; trilha ducking (-14 dB sob a voz, -9 nas pausas); efeitos com o PICO no t do evento,
    ganho relativo ao pico local da voz (efeito_db abaixo durante a fala; 0 dB nas pausas)."""
    N = int(total * SR); v = _rd(narr, N); v = v / (np.abs(v).max() + 1e-9) * 0.8
    env = np.sqrt(np.convolve(v ** 2, np.ones(4410) / 4410, "same")); fala = env > 0.03
    m = np.zeros(N, np.float32)
    if musica:
        m = _rd(musica, N); m = m / (np.sqrt((m ** 2).mean()) + 1e-9) * 0.8 * 10 ** (-9 / 20)
        g = np.where(fala, 10 ** ((musica_db + 9) / 20), 1.0).astype(np.float32)
        m *= np.convolve(g, np.ones(6615) / 6615, "same")
    fx = np.zeros(N, np.float32); vpk = 0.8
    for t, nome, rel in eventos:
        s = load(nome); k = int((t - pico(nome)) * SR)
        a = max(0, k); b = min(N, k + len(s)); seg = s[a - k: b - k]
        falando = fala[min(N - 1, max(0, int(t * SR)))]
        alvo = vpk * 10 ** ((efeito_db if falando else 0) / 20) * rel
        fx[a:b] += seg / (np.abs(s).max() + 1e-9) * alvo
    o = v + m + fx; o /= max(1.0, np.abs(o).max() / 0.98)
    f = int(0.6 * SR); o[-f:] *= np.linspace(1, 0, f)
    wavfile.write(out + ".tmp.wav", SR, (o * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", out + ".tmp.wav", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", str(SR), out], check=True)
    os.remove(out + ".tmp.wav")
    return out


if __name__ == "__main__":
    for t in cortes(sys.argv[1]): print(f"{t:6.2f}s  frame {int(round(t * FPS))}")
