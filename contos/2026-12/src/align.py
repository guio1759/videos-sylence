"""Corta os áudios agrupados do ElevenLabs em falas (uma por cena), acelera pausas e gera tempos por palavra.
Saída: vox2/c{c}_{b}.wav e vox2/c{c}_{b}.json  ([[palavra, t_inicio], ...])"""
import json, re, os, subprocess, unicodedata, difflib, sys
import numpy as np
from scipy.io import wavfile
from faster_whisper import WhisperModel
sys.path.insert(0, "/home/claude/cs"); import story, tags
SR = 44100
M = WhisperModel("small", device="cpu", compute_type="int8")
FX = {
 "VOA": "highpass=f=300,lowpass=f=3400,acompressor=threshold=0.1:ratio=6,volume=1.3",
 "MAEA": "highpass=f=300,lowpass=f=3400,acompressor=threshold=0.1:ratio=6,volume=1.3",
 "MAET": "highpass=f=380,lowpass=f=3100,acompressor=threshold=0.1:ratio=6,volume=1.2",
 "VOT": "highpass=f=380,lowpass=f=3100,acompressor=threshold=0.1:ratio=6,volume=1.2",
 "VOF": "asetrate=44100*0.94,aresample=44100,lowpass=f=2600,aecho=0.8:0.6:45|110:0.3|0.18,volume=1.15",
 "JUF": "asetrate=44100*0.93,aresample=44100,lowpass=f=2600,aecho=0.8:0.6:45|110:0.3|0.18,volume=1.15",
}
TEMPO = {"N": 1.07}


def norm(w): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", w.lower()).encode("ascii", "ignore").decode())
def clean(t): return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", " ", t)).strip()


def load(p):
    a = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(a, np.int16).astype(np.float32) / 32768


def words(x):
    a16 = x[::1] if SR == 16000 else np.interp(np.arange(0, len(x), SR / 16000), np.arange(len(x)), x).astype(np.float32)
    segs, _ = M.transcribe(a16, language="pt", word_timestamps=True, vad_filter=False)
    return [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]


def align(script_words, ww):
    a = [norm(w) for w in script_words]; b = [norm(w[0]) for w in ww]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False); mp = {}
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): mp[blk.a + k] = blk.b + k
    return mp


def squeeze(x, maxgap=0.38, keep=0.26, thr=0.012):
    win = int(0.02 * SR); env = np.sqrt(np.convolve(x * x, np.ones(win) / win, "same")); q = env < thr
    out = []; i = 0; n = len(x)
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        if q[i] and (j - i) > maxgap * SR: out += [x[i:i + int(keep * SR / 2)], x[j - int(keep * SR / 2):j]]
        else: out.append(x[i:j])
        i = j
    return np.concatenate(out)


def main():
    calls = json.load(open("/home/claude/cs/calls.json")); os.makedirs("/home/claude/cs/vox2", exist_ok=True)
    for key, beats in calls.items():
        x = load(f"/home/claude/cs/el/{key}.wav"); ww = words(x)
        sw = []; owner = []
        for bi, (c, b, t) in enumerate(beats):
            for w in clean(t).split(): sw.append(w); owner.append(bi)
        mp = align(sw, ww)
        # limites de cada fala
        bounds = []
        for bi in range(len(beats)):
            idx = [k for k in range(len(sw)) if owner[k] == bi and k in mp]
            if not idx: bounds.append(None); print("SEM ALINHAMENTO", key, beats[bi][:2]); continue
            bounds.append((ww[mp[idx[0]]][1], ww[mp[idx[-1]]][2]))
        for bi, (c, b, t) in enumerate(beats):
            if bounds[bi] is None: continue
            s, e = bounds[bi]
            prev_e = next((bounds[k][1] for k in range(bi - 1, -1, -1) if bounds[k]), 0.0)
            nxt_s = next((bounds[k][0] for k in range(bi + 1, len(beats)) if bounds[k]), len(x) / SR)
            s0 = (prev_e + s) / 2; e0 = min((e + nxt_s) / 2, e + 1.2)
            seg = x[int(s0 * SR): int(e0 * SR)]
            sp = story.CAPS[c][1][b][1]
            seg = squeeze(seg)
            f = 8; seg[:f * 10] *= np.linspace(0, 1, f * 10); seg[-f * 40:] *= np.linspace(1, 0, f * 40)
            tmp = f"/tmp/_al{c}_{b}.wav"; wavfile.write(tmp, SR, (np.clip(seg, -1, 1) * 32767).astype(np.int16))
            af = []
            if sp in TEMPO: af.append(f"atempo={TEMPO[sp]}")
            if sp in FX: af.append(FX[sp])
            af.append("aformat=sample_rates=44100:channel_layouts=mono")
            out = f"/home/claude/cs/vox2/c{c}_{b}.wav"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-af", ",".join(af), out], check=True)
            # tempos por palavra no áudio final
            y = load(out); w2 = words(y); cw = clean(t).split(); m2 = align(cw, w2)
            tt = []
            for k, w in enumerate(cw):
                tt.append(w2[m2[k]][1] if k in m2 else None)
            # interpola faltantes
            known = [(k, v) for k, v in enumerate(tt) if v is not None]
            dur = len(y) / SR
            if not known: known = [(0, 0.05), (len(cw) - 1, dur * 0.8)]
            ks, vs = zip(*known)
            tt = list(np.interp(range(len(cw)), ks, vs))
            for k in range(1, len(tt)): tt[k] = max(tt[k], tt[k - 1] + 0.05)
            json.dump([[w, float(v)] for w, v in zip(cw, tt)], open(out.replace(".wav", ".json"), "w"), ensure_ascii=False)
            print(key, c, b, round(dur, 2), f"{len(m2)}/{len(cw)}")


main()
