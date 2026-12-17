import subprocess, json, re, numpy as np, soundfile as sf, sys
sys.path.insert(0, "/home/claude/lobi"); from script import L
from faster_whisper import WhisperModel
SR = 44100
SLOT_BEFORE = {"a1": ("CH1", 4.0), "d1": ("CH2", 4.0), "e1": ("CH3", 4.0), "g1": ("CH4", 4.0), "r1": ("REAL", 2.0)}
SLOT_AFTER = {"c6": ("TITLE", 6.0), "b2": ("PRINTS", 3.0), "d2": ("CANE", 3.0), "e1": ("MOON", 3.0), "e10b": ("KEYHOLE", 2.4), "f3": ("HAND", 3.0), "f5": ("DAWN", 3.2), "g5": ("GATE", 2.4), "d5": ("EYES", 2.2), "e6": ("HOWL", 3.2), "e7": ("SCRATCH", 3.0), "e11": ("BANG", 2.6), "f4": ("JUMP", 2.6), "g8": ("SMILE", 2.0), "h1": ("END", 9.0)}
GAP = {"c1": 0.9, "c2": 0.8, "c4": 0.6, "c5": 1.0, "a2": 0.6, "a3c": 0.9, "a7": 0.9, "a8": 0.8, "a10": 0.9, "a11": 0.9, "b1": 0.9, "b2": 0.8, "b4": 0.9,
       "d2": 0.9, "d3": 0.9, "d4": 0.8, "d6": 0.6, "d8": 1.0, "e2": 0.7, "e3": 0.8, "e4": 1.0, "e5": 1.2, "e8": 0.8, "e9": 0.9, "e10": 0.6, "e10b": 0.4,
       "f1": 0.7, "f2": 0.9, "f3": 0.6, "f5": 1.2, "g2": 0.8, "g3": 0.8, "g4": 1.0, "g5": 0.8, "g6": 0.9, "g7": 1.1, "g9": 1.4, "r1": 0.8}
BASE = "aresample=44100"
TIO = BASE + ",asetrate=44100*0.93,aresample=44100,atempo=1.04,bass=g=3"
TONHO = BASE + ",asetrate=44100*1.06,aresample=44100,atempo=0.95,highpass=f=140,vibrato=f=5.5:d=0.12"
DOOR = BASE + ",asetrate=44100*0.9,aresample=44100,atempo=1.06,lowpass=f=1500,aecho=0.8:0.6:40|75:0.35|0.2,volume=1.8"
BEAST = BASE + ",asetrate=44100*0.72,aresample=44100,atempo=1.25,lowpass=f=2200,aecho=0.8:0.7:30|60:0.4|0.3,acrusher=bits=8:mix=0.25,volume=2.2"
FX = {"N": BASE, "T": TIO, "O": TONHO, "L": DOOR, "e11": BEAST}
NOSQ = {"c3", "e8", "e11"}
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
