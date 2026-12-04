import subprocess, json, re, numpy as np, soundfile as sf, sys
sys.path.insert(0, "/home/claude/longo1"); from script import L
from faster_whisper import WhisperModel
SR = 44100
SLOT_BEFORE = {"a1": ("CH1", 3.2), "d1": ("CH2", 3.2), "f1": ("CH3", 3.2), "g1": ("CH4", 3.2), "h1": ("CH5", 3.0)}
SLOT_AFTER = {"c5": ("TITLE", 5.0), "e1": ("GAME1", 6.0), "g7": ("GAME2", 6.0), "g8": ("JUMP", 2.0), "h9": ("END", 7.0)}
GAP = {"c5": 0.3, "a11": 1.0, "b2": 0.9, "b6": 1.0, "d4": 0.8, "d8": 0.9, "d12": 1.0, "e2": 0.8, "f6": 1.0, "g1": 0.8, "g3": 0.9, "g6": 0.9, "g10": 2.0, "h5": 1.0, "h8": 1.2}
BASE = "aresample=44100"
FX = {"N": BASE, "V": BASE + ",aecho=0.8:0.6:60|120:0.18|0.1", "Z": BASE, "M": BASE,
      "c2": BASE + ",lowpass=f=2600,aecho=0.7:0.5:35:0.25,volume=1.4", "g4": BASE + ",lowpass=f=2600,aecho=0.7:0.5:35:0.25,volume=1.4",
      "c4": BASE + ",highpass=f=200,lowpass=f=3200,aecho=0.8:0.6:90|170:0.3|0.2,volume=1.3", "g5": BASE + ",highpass=f=200,lowpass=f=3200,aecho=0.8:0.6:90|170:0.3|0.2,volume=1.3",
      "d4": BASE + ",lowpass=f=2200,aecho=0.8:0.7:90|180:0.35|0.25,volume=1.6", "d7": BASE + ",lowpass=f=2800,aecho=0.8:0.6:120:0.3,volume=1.3",
      "d11": BASE + ",highpass=f=320,lowpass=f=3300,acompressor=threshold=0.1:ratio=6,volume=1.5",
      "g6": BASE + ",asetrate=44100*0.8,aresample=44100,atempo=1.15,acrusher=bits=7:mode=log:mix=0.35,aecho=0.8:0.5:40:0.3,volume=1.6",
      "h7": BASE + ",asetrate=44100*0.97,aresample=44100,aecho=0.6:0.4:50:0.15"}
NOSQ = {"c2", "c4", "g4", "g5", "d4", "g6", "h7", "d11"}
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
    fx = FX.get(k, FX[sp if sp != "C" else "M"])
    subprocess.run(f"ffmpeg -loglevel error -y -i vox/{k}.wav -ac 1 -af '{fx}' -ar {SR} /tmp/v.wav", shell=True, check=True)
    a, _ = sf.read('/tmp/v.wav', dtype='float32'); a = a if k in NOSQ else squeeze(a)
    sf.write('/tmp/s.wav', a, SR)
    x16 = subprocess.run("ffmpeg -loglevel error -i /tmp/s.wav -f f32le -ac 1 -ar 16000 -", shell=True, capture_output=True).stdout
    sg, _ = m.transcribe(np.frombuffer(x16, np.float32), language='pt', word_timestamps=True, initial_prompt=clean(tx))
    for s in sg:
        for w in s.words: words.append({"w": w.word.strip(), "t0": round(t + w.start, 3), "t1": round(t + w.end, 3), "spk": k})
    d = len(a) / SR; segs.append((k, sp, round(t, 3), round(t + d, 3)))
    g = GAP.get(k, 0.55); parts += [a, np.zeros(int(g * SR), np.float32)]; t += d + g
    if k in SLOT_AFTER: slot(*SLOT_AFTER[k])
a = np.concatenate(parts); a = a / np.abs(a).max() * 0.9; sf.write('narr.wav', a, SR)
json.dump({"segs": segs, "words": words, "total": round(t + 0.3, 2), "txt": {k: clean(tx) for k, sp, tx in L}}, open('words.json', 'w'), ensure_ascii=False)
print("total", round(t, 2))
