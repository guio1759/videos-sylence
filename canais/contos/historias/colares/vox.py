import subprocess, json, re, numpy as np, soundfile as sf, sys
sys.path.insert(0, "/home/claude/col"); from script import L
from faster_whisper import WhisperModel
SR = 44100
SLOT_BEFORE = {"b1": ("BELEM", 1.6), "d1": ("PRAIA", 1.8), "e1": ("DEZ", 1.4), "r1": ("REAL", 1.6)}
SLOT_AFTER = {"c4": ("JUMP", 2.2), "c5": ("TITLE", 5.0), "a2": ("DESCE", 3.0), "a4": ("VAMP", 2.0), "a5": ("CAIU", 1.8), "a6": ("AZUL", 2.4), "a9b": ("MAO", 2.2), "a12": ("CIL", 3.6), "b8": ("VIRA", 2.6), "b11": ("PEDIU", 2.2), "b12": ("VEIO", 2.6), "b13": ("SOME", 1.6), "d2": ("OLHA", 3.0),
              "d6": ("PULSA", 4.4), "e9": ("DATA", 2.2), "e10": ("VOLTA", 5.0), "h1": ("END", 9.0)}
GAP = {"c1": .9, "c2": .8, "c3": .8, "c4": .1, "c5": .3, "a2": .2, "a4": .2, "a5": .1, "a6": .1, "a9b": .1, "a12": .1, "b1": .5, "b2": 1.4, "b5": .8, "b8": .1, "b11": .1, "b12": .05, "b13": .1, "b14": 1.3, "d2": .1, "d6": .1, "d7": 1.2, "e2": 1.0, "e9": .1, "e10": .1, "h1": .2}
BASE = "aresample=44100"
CAP = BASE + ",highpass=f=90,aecho=0.8:0.4:18:0.12"
FX = {"N": BASE, "C": CAP, "O": BASE + ",aecho=0.8:0.5:30:0.18"}
NOSQ = set()
def clean(s): return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", s)).strip()
def squeeze(a, maxgap=0.6, keep=0.42, thr=0.006):
    win = int(0.02 * SR); env = np.sqrt(np.convolve(a * a, np.ones(win) / win, "same")); q = env < thr
    nz = np.where(~q)[0]; s0 = max(0, nz[0] - int(0.03 * SR)); s1 = nz[-1] + int(0.12 * SR); a = a[s0:s1]; q = q[s0:s1]
    out = []; i = 0; n = len(a)
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        if q[i] and j - i > maxgap * SR: out += [a[i:i + int(keep * SR / 2)], a[j - int(keep * SR / 2):j]]
        else: out.append(a[i:j])
        i = j
    return np.concatenate(out)
m = WhisperModel('small', device='cpu', compute_type='int8')
parts = []; segs = []; words = []; t = 0.0
def slot(name, d):
    global t
    parts.append(np.zeros(int(d * SR), np.float32)); segs.append((name, "S", round(t, 3), round(t + d, 3))); t += d
for k, sp, tx in L:
    if k in SLOT_BEFORE: slot(*SLOT_BEFORE[k])
    fx = FX.get(k, FX[sp])
    subprocess.run(f"ffmpeg -loglevel error -y -i vox/{k}.wav -ac 1 -af '{fx}' -ar {SR} /tmp/cv.wav", shell=True, check=True)
    a, _ = sf.read('/tmp/cv.wav', dtype='float32'); a = a if k in NOSQ else squeeze(a)
    sf.write('/tmp/cs.wav', a, SR)
    x16 = subprocess.run("ffmpeg -loglevel error -i /tmp/cs.wav -f f32le -ac 1 -ar 16000 -", shell=True, capture_output=True).stdout
    sg, _ = m.transcribe(np.frombuffer(x16, np.float32), language='pt', word_timestamps=True, initial_prompt=clean(tx))
    for s in sg:
        for w in s.words: words.append({"w": w.word.strip(), "t0": round(t + w.start, 3), "t1": round(t + w.end, 3), "spk": k})
    d = len(a) / SR; segs.append((k, sp, round(t, 3), round(t + d, 3)))
    g = GAP.get(k, 0.8); parts += [a, np.zeros(int(g * SR), np.float32)]; t += d + g
    if k in SLOT_AFTER: slot(*SLOT_AFTER[k])
a = np.concatenate(parts); a = a / np.abs(a).max() * 0.9; sf.write('narr.wav', a, SR)
json.dump({"segs": segs, "words": words, "total": round(t + 0.3, 2), "txt": {k: clean(tx) for k, sp, tx in L}}, open('words.json', 'w'), ensure_ascii=False)
print("total", round(t, 2))
