import subprocess, json, re, numpy as np, soundfile as sf, sys
sys.path.insert(0, "/home/claude/longo3"); from script import L
from faster_whisper import WhisperModel
SR = 44100
SLOT_BEFORE = {"a1": ("CH1", 3.2), "d1": ("CH2", 3.2), "f1": ("CH3", 3.2), "g1": ("CH4", 3.2), "h1": ("CH5", 3.0), "r1": ("REAL", 3.0)}
SLOT_AFTER = {"c6": ("TITLE", 5.0), "d11": ("GAME1", 6.0), "g5": ("GAME2", 6.0), "g6": ("JUMP", 2.0), "g12": ("GAME3", 6.0), "h7": ("END", 7.0)}
GAP = {"c1": 0.8, "c2": 0.7, "c6": 0.3, "a3": 0.9, "a5": 0.7, "a10": 1.0, "b2": 0.5, "b3": 0.8, "b5": 0.8, "b7": 0.9, "b9": 1.1, "d2": 0.9, "d3": 0.8, "d6": 0.9,
       "d9": 0.5, "e1": 0.9, "e3": 0.8, "e4": 1.1, "f2": 0.7, "f5": 1.0, "f6": 1.0, "f9": 0.9, "f10": 1.1, "g1": 0.8, "g2": 0.5, "g3": 0.5, "g4": 0.6, "g7": 0.6, "g8": 0.5,
       "g9": 0.7, "g10": 0.6, "g11": 0.6, "g13": 0.8, "g14": 0.4, "g15": 1.0, "g16": 0.6, "g17": 0.9, "g18": 2.0, "h3": 0.8, "h5": 0.9, "h6": 1.8, "r1": 0.8}
BASE = "aresample=44100"
PHONE = BASE + ",highpass=f=320,lowpass=f=3300,acompressor=threshold=0.1:ratio=6,volume=1.5"
IMP = BASE + ",asetrate=44100*0.96,aresample=44100,lowpass=f=2800,aecho=0.7:0.5:35:0.25,volume=1.4"
KID = BASE + ",asetrate=44100*1.14,aresample=44100,atempo=0.92"
PH = PHONE[len(BASE) + 1:]
FX = {"N": BASE, "V": BASE + ",aecho=0.8:0.6:60|120:0.18|0.1", "Z": BASE, "M": BASE, "C": IMP, "R": KID + ",aecho=0.8:0.5:45:0.2", "K": BASE + ",asetrate=44100*1.08,aresample=44100,atempo=0.96",
      "c3": IMP + ",aecho=0.8:0.6:90:0.25", "g3": IMP + ",aecho=0.8:0.6:90|160:0.3|0.15", "d10": BASE + ",asetrate=44100*0.96,aresample=44100,lowpass=f=1900,aecho=0.8:0.6:30:0.3,volume=1.6",
      "c5": PHONE, "d8": PHONE, "d5": KID + "," + PH, "d6": IMP + "," + PH,
      "e3": KID + ",aecho=0.8:0.6:40:0.35,volume=1.3", "g4": BASE + ",aecho=0.8:0.6:70:0.25", "g9": BASE + ",asetrate=44100*1.08,aresample=44100,atempo=0.96,aecho=0.8:0.6:60:0.3"}
NOSQ = {"c3", "b3", "d5", "d6", "d10", "e3", "g3", "c5", "d8", "g17", "g9"}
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
    g = GAP.get(k, 0.55); parts += [a, np.zeros(int(g * SR), np.float32)]; t += d + g
    if k in SLOT_AFTER: slot(*SLOT_AFTER[k])
a = np.concatenate(parts); a = a / np.abs(a).max() * 0.9; sf.write('narr.wav', a, SR)
json.dump({"segs": segs, "words": words, "total": round(t + 0.3, 2), "txt": {k: clean(tx) for k, sp, tx in L}}, open('words.json', 'w'), ensure_ascii=False)
print("total", round(t, 2))
