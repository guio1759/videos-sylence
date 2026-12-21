import subprocess, json, re, numpy as np, soundfile as sf, sys
sys.path.insert(0, "/home/claude/esp"); from script import L
from faster_whisper import WhisperModel
SR = 44100
SLOT_BEFORE = {"d1": ("STORM", 3.0), "r1": ("REAL", 2.2)}
SLOT_AFTER = {"c3": ("JUMP0", 1.6), "c5": ("TITLE", 5.0), "a10": ("TOC", 3.0), "a11": ("TOC2", 2.2), "b11": ("SMILE", 2.4), "d6": ("FACE", 2.4), "d7": ("PULL", 1.8), "d9": ("JUMP", 2.8),
              "d11": ("WRITE", 1.6), "d14": ("FALSE", 2.2), "e6": ("BOLT", 4.6), "g8": ("GLASS", 2.0), "g12": ("COVER", 3.4), "g13": ("DARK", 2.6), "h1": ("END", 9.0)}
GAP = {"c1": .9, "c2": .7, "c3": .15, "c4": .8, "a2": .8, "a3": .8, "a4": .8, "a5": .8, "a7": .7, "a8": 1.0, "a9": 1.0, "a10": .3, "a11": .3, "b2": .7, "b3": .8, "b3b": .9, "b5": 1.0, "b6": .8, "b8": .9, "b9": 1.1, "b11": .2, "b12": 1.0,
       "b13": 1.1, "d2": .9, "d3": .8, "d4": .8, "d5": .7, "d6": .1, "d7": .1, "d8": .9, "d9": .1, "d10": .8, "d11": .2, "d12": .8, "d13": .8, "d14": .1, "e1": .8, "e2b": .9, "e3": .8, "e4": .4, "e5": .15, "e6": .0, "g1": .8, "g2": .8, "g3": .7,
       "g4": .7, "g5": .8, "g6": .8, "g8": .1, "g9": 1.0, "g11": .7, "g12": .2, "g13": .1, "r1": .8}
BASE = "aresample=44100"
FALSA = BASE + ",asetrate=44100*0.95,aresample=44100,atempo=1.03,bass=g=3"
VO = BASE + ",asetrate=44100*1.03,aresample=44100,treble=g=2"
K_ = BASE + ",asetrate=44100*0.95,aresample=44100,aecho=0.8:0.5:22:0.25"
IN = BASE + ",asetrate=44100*0.93,aresample=44100,lowpass=f=2600,aecho=0.8:0.7:90|180:0.4|0.25,volume=1.5"
FX = {"N": BASE, "V": FALSA, "A": VO, "K": K_, "g13": IN}
NOSQ = {"g13"}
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
    subprocess.run(f"ffmpeg -loglevel error -y -i vox/{k}.wav -ac 1 -af '{fx}' -ar {SR} /tmp/v.wav", shell=True, check=True)
    a, _ = sf.read('/tmp/v.wav', dtype='float32'); a = a if k in NOSQ else squeeze(a)
    sf.write('/tmp/s.wav', a, SR)
    x16 = subprocess.run("ffmpeg -loglevel error -i /tmp/s.wav -f f32le -ac 1 -ar 16000 -", shell=True, capture_output=True).stdout
    sg, _ = m.transcribe(np.frombuffer(x16, np.float32), language='pt', word_timestamps=True, initial_prompt=clean(tx))
    for s in sg:
        for w in s.words: words.append({"w": w.word.strip(), "t0": round(t + w.start, 3), "t1": round(t + w.end, 3), "spk": k})
    d = len(a) / SR; segs.append((k, sp, round(t, 3), round(t + d, 3)))
    g = GAP.get(k, 0.65); parts += [a, np.zeros(int(g * SR), np.float32)]; t += d + g
    if k in SLOT_AFTER: slot(*SLOT_AFTER[k])
a = np.concatenate(parts); a = a / np.abs(a).max() * 0.9; sf.write('narr.wav', a, SR)
json.dump({"segs": segs, "words": words, "total": round(t + 0.3, 2), "txt": {k: clean(tx) for k, sp, tx in L}}, open('words.json', 'w'), ensure_ascii=False)
print("total", round(t, 2))
