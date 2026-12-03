"""Mix de áudio: python3 mix.py out/cap1_tl.json out/cap1_a.wav [long]"""
import sys, json, subprocess, os, math, random
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
sys.path.insert(0, "/home/claude/videos-sylence-v/toolkit/common"); import sfx_encaixe as SE
SR = 44100
MUS = {0: "Ossuary_6_-_Air", 1: "Unseen_Horrors", 2: "Lightless_Dawn", 3: "Oppressive_Gloom", 4: "Dark_Fog",
       5: "Gathering_Darkness", 6: "Penumbra", 7: "Anguish"}


def rd(path):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-ac", "1", "-ar", str(SR), f"/tmp/_m{os.getpid()}.wav"], check=True)
    _, x = wavfile.read(f"/tmp/_m{os.getpid()}.wav"); return x.astype(np.float32) / 32768


def lp(x, f, o=4): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)


def knock():
    n = int(0.35 * SR); t = np.arange(n) / SR; rng = np.random.default_rng(3)
    body = np.sin(2 * np.pi * 110 * t) * np.exp(-t * 28) + 0.6 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 40)
    click = bp(rng.normal(0, 1, n), 600, 2500) * np.exp(-t * 120) * 0.5
    x = body + click; return x / np.abs(x).max()


def vibrate():
    t = np.arange(int(0.9 * SR)) / SR
    env = ((t % 0.45) < 0.28).astype(np.float32)
    x = np.sign(np.sin(2 * np.pi * 165 * t)) * 0.5 + np.sin(2 * np.pi * 330 * t) * 0.3
    return lp(x * env, 900) * 0.8


def powerdown():
    t = np.arange(int(1.4 * SR)) / SR; f = 120 * np.exp(-t * 1.8) + 30
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.2); x += 0.3 * hp(np.random.default_rng(1).normal(0, 1, len(t)), 3000) * (t < 0.05)
    return x / np.abs(x).max()


def heartbeat():
    t = np.arange(int(0.8 * SR)) / SR
    def thump(t0, a): tt = np.clip(t - t0, 0, None); return a * np.sin(2 * np.pi * 50 * tt) * np.exp(-tt * 18) * (t >= t0)
    return thump(0, 1) + thump(0.28, 0.7)


def drone(n):
    rng = np.random.default_rng(5); b = np.cumsum(rng.normal(0, 1, n)); b = hp(b, 20); b = lp(b, 160); b /= np.abs(b).max() + 1e-6
    t = np.arange(n) / SR
    s = 0.5 * np.sin(2 * np.pi * 55 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t)) + 0.3 * np.sin(2 * np.pi * 82.4 * t + 1) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * t))
    return b * 0.6 + s * 0.4


def add(buf, x, t, g=1.0, peak=0.0):
    i = int((t - peak) * SR)
    if i < 0: x = x[-i:]; i = 0
    j = min(len(buf), i + len(x));
    if j > i: buf[i:j] += x[:j - i] * g


def sfx(name): return SE.load(name)


def main(tlp, out, long=False):
    segs = json.load(open(tlp)); total = segs[-1]["start"] + segs[-1]["dur"]; n = int(total * SR) + SR
    voz = np.zeros(n, np.float32); fx = np.zeros(n, np.float32); mus = np.zeros(n, np.float32)
    # voz
    for s in segs:
        if s["kind"] == "beat" and s.get("voice"): add(voz, rd(s["voice"]), s["start"])
    # música por capítulo
    caps = sorted(set(s["ci"] for s in segs))
    for ci in caps:
        ss = [s for s in segs if s["ci"] == ci]; a = ss[0]["start"]; b = ss[-1]["start"] + ss[-1]["dur"]
        if long and ci == caps[-1]: b = total
        m = rd(f"/home/claude/cs/mus/{MUS[ci]}.mp3")
        off = int(8 * SR); seg = m[off: off + int((b - a + 2) * SR)]
        if len(seg) < (b - a + 2) * SR: seg = np.tile(m, 3)[off: off + int((b - a + 2) * SR)]
        L = len(seg); f = int(1.2 * SR); env = np.ones(L); env[:f] = np.linspace(0, 1, f); env[-f:] = np.linspace(1, 0, f)
        add(mus, seg * env, a)
    # ducking
    e = np.convolve(np.abs(voz), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same"); duck = np.where(e > 0.01, 0.45, 1.0)
    duck = np.convolve(duck, np.ones(int(0.3 * SR)) / int(0.3 * SR), "same")
    mus = mus * duck * 0.33
    dr = drone(n) * 0.07
    # efeitos
    whoosh = ["whoosh_1", "whoosh_2", "whoosh_3"]; k = 0; prev = None; last_ev = -9
    def ev(name_or_arr, t, g, peak=None):
        nonlocal last_ev
        x = sfx(name_or_arr) if isinstance(name_or_arr, str) else name_or_arr
        pk = SE.pico(name_or_arr) if isinstance(name_or_arr, str) else (peak or 0.0)
        add(fx, x, t, g, pk); last_ev = t
    for idx, s in enumerate(segs):
        key = (s["img"], s["kind"]); t = s["start"]; ui = s.get("ui", {}) or {}
        cut = key != prev and idx > 0; prev = key
        if s["kind"] in ("card", "end", "final"):
            if s["dur"] > 0: ev("whoosh_boom", t, 0.7); ev("glitch_1", t, 0.4)
            continue
        if cut and not ui.get("susto"): ev(whoosh[k % 3], t, 0.55); k += 1
        if ui.get("susto"): ev("whoosh_boom", t, 0.9); ev("tambor_impacto", t, 0.6); ev("glitch_1", t, 0.45)
        if s["sp"] in ("VOF", "JUF"): ev("glitch_1", t + 0.02, 0.35)
        if "notif" in ui: ev(vibrate(), t + 0.05, 0.5); ev("ding", t + 0.1, 0.35)
        if "chat" in ui: ev("digitando", t + 3.0, 0.5)
        if ui.get("knock"):
            t0 = s["start"] + s["vdur"] * 0.92
            for j in range(3): ev(knock(), t0 + j * 0.42, 0.95)
        if ui.get("apagao"): ev(powerdown(), t + 1.2, 0.7)
        if ui.get("tique"):
            for j in range(int(s["dur"])): ev("tique", t + j + 0.3, 0.45)
        if s["sp"] in ("VOA", "MAEA") or "call" in ui:
            for j in range(int(s["dur"] / 0.9)): ev(heartbeat(), t + 0.3 + j * 0.9, 0.35)
        if s["kind"] == "beat" and ui.get("titulo") and idx == 0: ev("whoosh_boom", 0.05, 0.6)
    # riser antes do card final dos shorts
    for s in segs:
        if s["kind"] == "end": add(fx, sfx("riser"), s["start"] - 1.6, 0.35)
    mix = voz * 1.0 + mus + dr + fx * 0.9
    mix = mix[:int(total * SR)]
    st = np.stack([mix, mix], 1); st = np.clip(st, -1, 1)
    wavfile.write(f"/tmp/_mix{os.getpid()}.wav", SR, (st * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"/tmp/_mix{os.getpid()}.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", out], check=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], len(sys.argv) > 3)
