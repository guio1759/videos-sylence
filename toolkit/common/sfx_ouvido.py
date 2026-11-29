"""3/3 ESCUTAR — "ouvidos" para o vídeo pronto: escuta o mp4 e aponta o que soa errado ANTES de entregar.
Aprendido do vídeo de referência de 29/11/2026 (tipo Earshot "critique", feito aqui só com numpy/ffmpeg).
Uso: python3 sfx_ouvido.py final.mp4 [--limiar 0.22]
Aponta:
  - "corte seco sem som": troca de cena sem nenhum ataque de áudio a ±3 frames;
  - "efeito N frames atrasado/adiantado": ataque mais próximo fora do frame do corte (tolerância 2 frames);
  - "efeito fraco demais, subir X dB": ataque que sobe menos de 2,5 dB acima do que tocava antes;
  - "efeito alto demais": ataque mais de 6 dB acima do pico da voz em volta;
  - loudness integrado fora de -14 ±1 LUFS e true peak > -1 dBTP;
  - trechos > 3 s sem nenhum evento sonoro novo (o vídeo "parou" no ouvido).
Regra: rodar em TODO short antes do commit e corrigir até não sobrar aviso importante.
"""
import re, subprocess, sys, os
import numpy as np
from scipy.io import wavfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sfx_encaixe as SE

SR = 22050; FPS = 30; H = 256


def audio(video):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", video, "-ac", "1", "-ar", str(SR), "/tmp/_ouv.wav"], check=True)
    _, x = wavfile.read("/tmp/_ouv.wav"); return x.astype(np.float32) / 32768


def ataques(x):
    """onsets por fluxo espectral (positivo) com pico local; devolve tempos e força."""
    n = (len(x) - 1024) // H
    fr = np.stack([x[i * H: i * H + 1024] * np.hanning(1024) for i in range(n)])
    S = np.log1p(np.abs(np.fft.rfft(fr, axis=1)) * 10)
    flux = np.maximum(0, np.diff(S, axis=0)).sum(1); flux = np.r_[0, flux]
    med = np.convolve(flux, np.ones(43) / 43, "same")
    t, f = [], []
    for i in range(2, n - 2):
        if flux[i] > 1.8 * med[i] + 1e-3 and flux[i] == flux[i - 2:i + 3].max():
            t.append(i * H / SR); f.append(flux[i])
    return np.array(t), np.array(f)


def db(a): return 20 * np.log10(a + 1e-9)


def loud(video):
    r = subprocess.run(["ffmpeg", "-i", video, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = re.findall(r"I:\s+(-?[0-9.]+) LUFS", r); P = re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", r)
    return (float(I[-1]) if I else None), (float(P[-1]) if P else None)


def criticar(video, limiar=0.22):
    x = audio(video); dur = len(x) / SR
    ta, fa = ataques(x); cs = SE.cortes(video, limiar)
    rms = np.sqrt(np.convolve(x ** 2, np.ones(int(0.03 * SR)) / int(0.03 * SR), "same"))
    out = []
    for c in cs:
        if c < 0.1 or c > dur - 0.2: continue
        if len(ta) == 0: out.append((c, "corte seco sem som nenhum")); continue
        j = np.argmin(np.abs(ta - c)); d = (ta[j] - c) * FPS
        if abs(d) > 3: out.append((c, "corte seco sem som nenhum")); continue
        if abs(d) > 2.2: out.append((c, f"efeito {abs(d):.0f} frames {'atrasado' if d > 0 else 'adiantado'}"))
        k = int(ta[j] * SR); antes = rms[max(0, k - int(0.25 * SR)): max(1, k - int(0.03 * SR))]
        depois = rms[k: k + int(0.12 * SR)]
        if len(antes) and len(depois):
            sobe = db(depois.max()) - db(np.median(antes))
            if sobe < 2.5: out.append((c, f"efeito fraco demais: subir {5 - sobe:.0f} dB"))
            viz = rms[max(0, k - int(1.5 * SR)): k - int(0.05 * SR)]
            if len(viz) and db(depois.max()) - db(viz.max()) > 6: out.append((c, "efeito alto demais (abafa a voz): baixar 4 dB"))
    marcas = np.sort(np.r_[ta[fa > np.percentile(fa, 70)] if len(fa) else [], cs])
    for a, b in zip(np.r_[0, marcas], np.r_[marcas, dur]):
        if b - a > 3.0: out.append((a, f"{b - a:.1f} s sem nenhum evento sonoro novo (até {b:.1f} s)"))
    I, P = loud(video)
    glob = []
    if I is not None and abs(I + 14) > 1: glob.append(f"loudness {I:.1f} LUFS (alvo -14)")
    if P is not None and P > -1: glob.append(f"pico {P:.1f} dBFS (alvo ≤ -1)")
    return cs, sorted(out), glob, I


if __name__ == "__main__":
    v = sys.argv[1]; lim = float(sys.argv[sys.argv.index("--limiar") + 1]) if "--limiar" in sys.argv else 0.22
    cs, probs, glob, I = criticar(v, lim)
    print(f"{os.path.basename(v)}: {len(cs)} cortes, loudness {I} LUFS, {len(probs)} avisos")
    for t, m in probs: print(f"  {int(t // 60):02d}:{t % 60:05.2f}  {m}")
    for g in glob: print("  GERAL:", g)
    if not probs and not glob: print("  tudo certo no ouvido ✓")
