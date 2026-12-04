"""Canta o 'Nana neném' (d4) na melodia tradicional: reaproveita a voz da Karine, impõe notas e ritmo com WORLD."""
import numpy as np, soundfile as sf, pyworld as pw, subprocess, json
x, sr = sf.read("vox/d4.wav", dtype="float64"); FP = 5.0
f0, t = pw.harvest(x, sr, f0_floor=120, f0_ceil=500, frame_period=FP); sp = pw.cheaptrick(x, f0, t, sr); ap = pw.d4c(x, f0, t, sr)
SOL, MI, FA, LA, RE = 246.94, 207.65, 220.0, 277.18, 185.0
B = 0.46
# (sílaba, ini, fim na gravação, nota, duração-alvo, pausa depois)
SY = [("Na", .04, .30, SOL, B, 0), ("na", .30, .64, MI, B, 0), ("ne", .64, .96, FA, B, 0), ("ném", .96, 2.48, SOL, 1.25, .35),
      ("que a", 3.03, 3.47, SOL, B, 0), ("Cu", 3.47, 3.72, LA, B, 0), ("ca", 3.72, 3.98, SOL, B, 0), ("vem", 3.98, 4.44, FA, B, 0), ("pe", 4.44, 4.70, MI, B, 0), ("gar", 4.70, 5.68, RE, 1.9, 0)]
idx = []; note = []; tim = []; tt = 0.0; pos = []
for s, a, b, n, d, p in SY:
    na, nb = int(a * 1000 / FP), int(b * 1000 / FP); src = nb - na; tgt = int(d * 1000 / FP); on = min(int(src * .6), int(90 / FP)); on = min(on, tgt - 2)
    m = np.concatenate([np.arange(on), on + np.linspace(0, src - on - 1, tgt - on)]) + na
    idx += list(m); note += [n] * tgt; pos += list(np.arange(tgt) * FP / 1000); tim.append((s, round(tt, 3), round(tt + d, 3))); tt += d
    if p:
        k = int(p * 1000 / FP); idx += [int(2.9 * 1000 / FP)] * k; note += [n] * k; pos += [0] * k; tt += p
idx = np.clip(np.round(idx).astype(int), 0, len(f0) - 1); note = np.array(note); pos = np.array(pos)
# portamento entre notas + vibrato que entra depois de 0,3 s nas notas longas
ln = np.log(note); k = int(70 / FP); ker = np.hanning(2 * k + 1); ker /= ker.sum(); ln = np.convolve(np.pad(ln, k, mode="edge"), ker, "valid")
vib = np.clip((pos - .3) / .4, 0, 1) * 0.012 * np.sin(2 * np.pi * 5.3 * pos); F = np.exp(ln) * (1 + vib)
vo = f0[idx] > 0; F = np.where(vo, F, 0.0)
y = pw.synthesize(F, np.ascontiguousarray(sp[idx]), np.ascontiguousarray(ap[idx]), sr, FP)
y = y / np.abs(y).max() * .8; f = int(.03 * sr); y[:f] *= np.linspace(0, 1, f); y[-f * 4:] *= np.linspace(1, 0, f * 4)
sf.write("vox/d4_sung_dry.wav", y.astype(np.float32), sr); json.dump(tim, open("d4_sung.json", "w"), ensure_ascii=False); print(tim, len(y) / sr)
