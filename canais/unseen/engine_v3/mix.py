"""Mix: narração + trilha por capítulo (ducking) + efeitos alinhados pelo PICO no frame do evento. Uso: python3 mix.py timeline.json narr.wav out.wav [musica_fixa:offset]"""
import sys, os, json, subprocess
import numpy as np
from scipy.io import wavfile
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import sfx_encaixe as SE
SR = 44100; MUS = "/home/claude/musica/"
import importlib
_CFG = getattr(importlib.import_module(os.environ.get("SCR", "script")), "CFG", {}) if os.environ.get("SCR") else {}
CH_MUS = {0: ("Ether_Vox", 0), 1: ("Night_Vigil", 5), 2: ("Gathering_Darkness", 0), 3: ("Lost_Frontier", 5), 4: ("Anguish", 0), 5: ("Hiding_Your_Reality", 5), 6: ("Dreams_Become_Real", 0)}


def track(name, off, n):
    tmp = f"/tmp/claude-0/m_{name}_{off}.wav"
    if not os.path.exists(tmp):
        subprocess.run(f"ffmpeg -loglevel error -y -ss {off} -i {MUS}{name}.mp3 -t 400 -ac 1 -ar {SR} {tmp}", shell=True, check=True)
    _, m = wavfile.read(tmp); m = m.astype(np.float32) / 32768; m = np.pad(m, (0, max(0, n - len(m))))[:n]
    return m / (np.sqrt((m[:SR * 30] ** 2).mean()) + 1e-9)


def main(tl, narr, out, fixed=None):
    global CH_MUS
    if _CFG.get("music"): CH_MUS = {k: (n, o) for k, (n, o) in enumerate(_CFG["music"])}
    j = json.load(open(tl)); segs = j["segs"]; total = j["total"]; N = int(total * SR)
    _, v = wavfile.read(narr); v = v.astype(np.float32) / 32768; vo = np.zeros(N, np.float32); vo[:min(N, len(v))] = v[:N]
    # trilha
    mus = np.zeros(N, np.float32)
    if fixed:
        nm, off = fixed.split(":"); mus = track(nm, float(off), N) * 0.06
    else:
        bounds = [0.0] + [s["start"] for s in segs if s["kind"] == "chapter"] + [total]
        for c in range(len(bounds) - 1):
            a, b = int(bounds[c] * SR), int(bounds[c + 1] * SR); nm, off = CH_MUS[c]
            m = track(nm, off, b - a + SR) * 0.06; e = min(N, b + SR); seg = m[:e - a].copy()
            fi = int(0.4 * SR); seg[:fi] *= np.linspace(0, 1, fi); fo = int(1.0 * SR); seg[-fo:] *= np.linspace(1, 0, fo)
            mus[a:e] += seg
    env = np.sqrt(np.convolve(vo ** 2, np.ones(4410) / 4410, "same"))
    duck = np.convolve(np.where(env > 0.015, 0.42, 1.0).astype(np.float32), np.ones(8820) / 8820, "same"); mus *= duck
    fl = int(1.5 * SR); mus[-fl:] *= np.linspace(1, 0, fl)
    # efeitos
    fx = np.zeros(N, np.float32); ev = []
    wh = ["whoosh_1", "whoosh_2", "whoosh_3", "swish_1"]
    for i, s in enumerate(segs):
        t0 = s["start"]; k = s["kind"]
        if i: ev.append((t0, "whoosh_boom" if k in ("chapter", "hook") else ("glitch_1" if k in ("neg", "dna", "sonar", "shock") else wh[i % 4]), 0.5 if k == "chapter" else 0.32))
        if k == "stamp": ev.append((t0 + 0.85, "tambor_impacto", 0.55))
        if k == "hook": ev.append((t0 + 0.8, "tambor_impacto", 0.6))
        if k == "bigtext": ev.append((t0 + 0.3, "tambor_impacto", 0.4))
        if k == "neg": ev.append((t0 + min(1.2, (s["end"] - t0) * 0.35), "whoosh_grave", 0.5))
        if k == "grid":
            n = len(s["args"][0].split(",")); step = (s["end"] - t0) * 0.8 / n
            for q in range(n): ev.append((t0 + 0.05 + q * step + 0.1, "pop_1", 0.35))
        if k == "list":
            n = len(s["args"]); step = (s["end"] - t0) * 0.8 / n
            for q in range(n): ev.append((t0 + 0.05 + q * step + 0.1, "pop_1", 0.3))
        if k == "dark": ev.append((t0 + 0.3, "camera_click", 0.4))
        if k == "quote": ev.append((t0 + 0.1, "digitando", 0.25))
        if k == "meter": ev.append((t0 + 0.4, "tique", 0.3))
        if k == "year": ev.append((t0 + 1.1, "ding", 0.18))
        if k == "develop": ev.append((t0 + 0.1, "camera_click", 0.35)); ev.append((t0 + max(1.5, (s["end"] - t0) * 0.5), "whoosh_grave", 0.5))
        if k == "num": ev.append((t0 + 1.3, "tambor_impacto", 0.45))
        if k == "fire": ev.append((t0, "whoosh_grave", 0.35))
        if k == "date": ev.append((t0 + 0.42, "tambor_impacto", 0.35))
        if k == "dossier":
            ev.append((t0 + 0.1, "digitando", 0.22)); nl = len([x for x in s["args"][2:] if not x.startswith("!")])
            if any(x.startswith("!") for x in s["args"]): ev.append((t0 + min(s["end"] - t0 - 0.6, 0.6 + nl * 0.45) + 0.25, "tambor_impacto", 0.55))
        if k == "sonar": ev.append((t0 + 0.2, "riser", 0.2))
        if k == "snow": ev.append((t0 + 0.05, "sussurros", 0.12))
        if k == "clock":
            for q in range(int(min(4, (s["end"] - t0) / 0.5))): ev.append((t0 + 0.15 + q * 0.5, "tique", 0.35))
        if k == "shock": ev.append((t0 + 0.12, "explosao", 0.9))
        if k == "route": ev.append((t0 + 0.25, "swish_1", 0.3)); ev.append((t0 + 1.2, "pop_1", 0.25))
    hooks = [s for s in segs if s["kind"] == "hook"]
    for s in hooks: ev.append((s["start"] + 0.75, "riser", 0.25))
    for t, nm, g in ev:
        x = SE.load(nm) * g; a = int(max(0, t - SE.pico(nm)) * SR); e = min(N, a + len(x)); fx[a:e] += x[:e - a]
    mix = vo * 1.0 + mus + fx * 2.6; mix /= max(1.0, np.abs(mix).max() / 0.98)
    wavfile.write(out + ".raw.wav", SR, (mix * 32767).astype(np.int16))
    subprocess.run(f"ffmpeg -loglevel error -y -i {out}.raw.wav -af loudnorm=I=-10.8:TP=-1.5:LRA=11 -ar {SR} {out}", shell=True, check=True)
    print("ok", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
