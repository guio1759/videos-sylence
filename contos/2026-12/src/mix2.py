"""Mix v2 (03/12, pedido do usuário: mais emoção, mais efeitos, música tensa SÓ quando precisa).
- Base: ambiente de noite (grilos/vento/drone) baixinho, quase sempre sem música.
- Música (Kevin MacLeod) entra só nas janelas de tensão (sustos, batidas, vozes do Chamado, apagão, fim de capítulo) e sai.
- Efeitos reais (CC0): vibração, batidas, passos, respiração, coração, galo, cachorros, relógio, sussurro.
- Estéreo: a "voz de fora" vem de um lado (efeito fone de ouvido).
python3 mix2.py out/cap1_tl.json out/cap1_a.wav [long]"""
import sys, json, subprocess, os
import numpy as np
from scipy.io import wavfile
sys.path.insert(0, "/home/claude/cs"); import mix as M1
SE = M1.SE; SR = 44100; rd = M1.rd
MUS = {0: "Unseen_Horrors", 1: "Gathering_Darkness", 2: "Lightless_Dawn", 3: "Dark_Fog", 4: "Oppressive_Gloom",
       5: "Anguish", 6: "Penumbra", 7: "Unseen_Horrors"}
CS = "/home/claude/cs/sfx/"


def cs(name):
    p = CS + name + ".wav"
    if not os.path.exists(p): return None
    return rd(p)


def crickets(n):
    t = np.arange(n) / SR; rng = np.random.default_rng(7); out = np.zeros(n, np.float32)
    for k in range(5):
        f = 4200 + 500 * k; rate = 14 + 3 * k; ph = rng.uniform(0, 6)
        car = np.sin(2 * np.pi * f * t + ph); am = (np.sin(2 * np.pi * rate * t) > 0.3).astype(np.float32)
        gate = (np.sin(2 * np.pi * (0.35 + 0.1 * k) * t + ph) > 0.1).astype(np.float32)
        out += car * am * gate * (0.25 / (k + 1))
    return M1.lp(out, 7000)


def loop(x, n):
    if x is None: return np.zeros(n, np.float32)
    r = np.tile(x, n // len(x) + 2)[:n]; return r


def env_from(spans, n, fade=1.8):
    e = np.zeros(n, np.float32)
    for a, b in spans:
        i, j = int(a * SR), min(n, int(b * SR)); e[i:j] = 1
    k = int(fade * SR); w = np.ones(k) / k
    return np.clip(np.convolve(e, w, "same"), 0, 1)


def main(tlp, out, long=False):
    segs = json.load(open(tlp)); total = segs[-1]["start"] + segs[-1]["dur"]; n = int(total * SR) + SR
    L = np.zeros(n, np.float32); R = np.zeros(n, np.float32); vz = np.zeros(n, np.float32)
    def put(x, t, g=1.0, pan=0.0, peak=0.0, voice=False):
        if x is None: return
        i = int((t - peak) * SR)
        if i < 0: x = x[-i:]; i = 0
        j = min(n, i + len(x)); x = x[:j - i] * g
        L[i:j] += x * min(1, 1 - pan); R[i:j] += x * min(1, 1 + pan)
        if voice: vz[i:j] += np.abs(x)
    # vozes
    for s in segs:
        if s["kind"] == "beat" and s.get("voice"):
            pan = {"VOF": -0.55, "JUF": 0.55}.get(s["sp"], 0.0)
            v = rd(s["voice"]); v = M1.hp(v, 70)
            put(v, s["start"], 1.0, pan, voice=True)
            if s["sp"] in ("VOF", "JUF"):  # eco do outro lado, atrasado — sensação de presença
                put(v * 0.25, s["start"] + 0.09, 1.0, -pan)
    # janelas de tensão -> música
    spans = []
    caps = sorted(set(s["ci"] for s in segs))
    for s in segs:
        ui = s.get("ui") or {}
        if s["kind"] != "beat": continue
        if ui.get("susto") or ui.get("knock") or ui.get("apagao") or s["sp"] in ("VOF", "JUF", "MAEA") or "vidro" in ui:
            spans.append((s["start"] - 2.5, s["start"] + s["dur"] + 1.0))
    for ci in caps:  # fim de cada capítulo sobe
        ss = [s for s in segs if s["ci"] == ci and s["kind"] == "beat"]
        if ss: spans.append((ss[-1]["start"] - 3, ss[-1]["start"] + ss[-1]["dur"] + (3.2 if not long else 1)))
    menv = env_from(spans, n, 2.2)
    mus = np.zeros(n, np.float32)
    for ci in caps:
        ss = [s for s in segs if s["ci"] == ci]; a = ss[0]["start"]; b = ss[-1]["start"] + ss[-1]["dur"]
        if long and ci == caps[-1]: b = total
        m = rd(f"/home/claude/cs/mus/{MUS[ci]}.mp3"); m = np.tile(m, 3)
        seg = m[int(20 * SR): int(20 * SR) + int((b - a + 1) * SR)]
        f = int(1.0 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        i = int(a * SR); j = min(n, i + len(seg)); mus[i:j] += seg[:j - i]
    ve = np.convolve(vz, np.ones(int(0.2 * SR)) / int(0.2 * SR), "same")
    duck = np.convolve(np.where(ve > 0.01, 0.55, 1.0), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
    mus = mus * menv * duck * 0.30
    L += mus; R += mus
    # ambiente de noite (quase sempre)
    gr = cs("noite_grilos")
    amb = (loop(gr, n) * 0.05 if gr is not None else crickets(n) * 0.018) + loop(cs("vento"), n) * 0.035 + M1.drone(n) * 0.05
    day = np.ones(n, np.float32)
    for s in segs:  # amanhecer/cidade: tira grilos
        if s["kind"] == "beat" and s["img"] in ("amanhecer", "pegadas", "janela_vidro", "cidade"):
            day[int(s["start"] * SR): int((s["start"] + s["dur"]) * SR)] = 0.3
    day = np.convolve(day, np.ones(SR) / SR, "same")
    amb *= day * (1 - 0.6 * menv)
    L += amb; R += np.roll(amb, 300)
    # efeitos
    whoosh = ["whoosh_1", "whoosh_2", "whoosh_3"]; k = 0; prev = None
    def ev(name, t, g, pan=0.0):
        if isinstance(name, str) and name in ("whoosh_1", "whoosh_2", "whoosh_3", "whoosh_boom", "glitch_1", "ding", "digitando", "tique", "riser", "tambor_impacto", "whoosh_grave"):
            put(SE.load(name), t, g, pan, SE.pico(name))
        else: put(name, t, g, pan)
    for idx, s in enumerate(segs):
        key = (s["img"], s["kind"]); t = s["start"]; ui = s.get("ui") or {}
        cut = key != prev and idx > 0; prev = key
        if s["kind"] in ("card", "end", "final"):
            if s["dur"] > 0: ev("whoosh_boom", t, 0.75); ev("glitch_1", t, 0.35)
            continue
        txt = s.get("text", "").lower(); img = s["img"]
        if cut and not ui.get("susto"): ev(whoosh[k % 3], t, 0.32 if k % 2 else 0.42); k += 1
        if ui.get("susto"): ev("whoosh_boom", t, 1.0); ev("tambor_impacto", t, 0.7); ev("glitch_1", t, 0.4); ev(cs("respiracao"), t + 0.4, 0.35, 0.3)
        if s["sp"] in ("VOF", "JUF"): ev("glitch_1", t, 0.3); ev(cs("sussurro"), t + 0.1, 0.25, -0.7 if s["sp"] == "VOF" else 0.7)
        if "notif" in ui: ev(cs("vibra") if cs("vibra") is not None else M1.vibrate(), t + 0.05, 0.55); ev("ding", t + 0.15, 0.3)
        if "audio" in ui: ev(cs("estatica"), t, 0.12) if cs("estatica") is not None else None
        if "chat" in ui: ev("digitando", t + 3.0, 0.5)
        if ui.get("gravando"): ev(cs("coracao"), t, 0.45)
        if ui.get("knock"):
            t0 = s["start"] + s["vdur"] * 0.95; bk = cs("bater_porta")
            if bk is not None: ev(bk, t0, 1.0, -0.3)
            else:
                for j in range(3): ev(M1.knock(), t0 + j * 0.42, 0.95)
        if img == "sombra_porta" and cut: ev(cs("rangido"), t + 0.2, 0.4, -0.4)
        if img == "corredor": ev(cs("passos"), t + 0.3, 0.35, 0.5)
        if ui.get("apagao"): ev(M1.powerdown(), t + 1.0, 0.8)
        if img == "cachorros":
            cb = cs("cachorro")
            if cb is not None: ev(cb[: int(1.0 * SR)], max(0, t - 0.9), 0.4, 0.6)
        if "galo cantou" in txt: ev(cs("galo"), t + s["vdur"] * 0.85, 0.6, 0.4)
        if "voltaram a latir" in txt: ev(cs("cachorro"), t + s["vdur"] * 0.7, 0.3, -0.5)
        if ui.get("tique"):
            rl = cs("relogio")
            if rl is not None: ev(rl, t, 0.5)
            else:
                for j in range(int(s["dur"])): ev("tique", t + j + 0.3, 0.45)
        if s["sp"] in ("VOA", "MAEA") or "call" in ui:
            ev(cs("coracao"), t + 0.2, 0.4)
        if "três batidas" in txt or "pararam" in txt: pass
        if s["kind"] == "beat" and ui.get("titulo") and idx == 0: ev("whoosh_boom", 0.03, 0.7)
    for s in segs:
        if s["kind"] == "end": ev("riser", s["start"] - 1.6, 0.35)
    st = np.stack([L, R], 1)[:int(total * SR)]
    st = np.clip(st / max(1.0, np.abs(st).max() / 0.98), -1, 1)
    tmp = f"/tmp/_mix2_{os.getpid()}.wav"; wavfile.write(tmp, SR, (st * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "44100", out], check=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], len(sys.argv) > 3)
