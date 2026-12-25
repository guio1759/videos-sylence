# uso (dentro da pasta do short): python3 ../voz.py -> v/NN.wav, tempo.json {ini, vd, dur}, words.json
import sys, json, subprocess, os, re, difflib, unicodedata, numpy as np
sys.path[:0] = ["/home/claude/videos-sylence/toolkit/common", "."]; import gvoz
from roteiro import S
AF = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,"
      "highpass=f=80,equalizer=f=3000:t=q:w=1:g=3,equalizer=f=150:t=q:w=1:g=2,acompressor=ratio=3:threshold=-20dB:attack=5:release=80")
os.makedirs("v", exist_ok=True); old = json.load(open("v/txt.json")) if os.path.exists("v/txt.json") else {}
vd = []
for i, (k, t, r, p) in enumerate(S):
    o = f"v/{k}.wav"
    if old.get(k) != [t, r] or not os.path.exists(o):
        open("v/raw.wav", "wb").write(gvoz.synth_chunk(t, "Sadaltager", r)); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "v/raw.wav", "-af", AF, "-ar", "44100", "-ac", "1", o], check=True); old[k] = [t, r]
    vd.append(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", o])))
json.dump(old, open("v/txt.json", "w"), ensure_ascii=False)
ini = {}; x = 0
for (k, t, r, p), d in zip(S, vd): ini[k] = round(x, 3); x += d + p
json.dump({"ini": ini, "vd": {s[0]: d for s, d in zip(S, vd)}, "dur": round(x * 30) / 30}, open("tempo.json", "w"), indent=1); print(ini, round(x, 2))
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8"); nz = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()); out = {}
for (k, tx, _, _), dur in zip(S, vd):
    au = np.frombuffer(subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f"v/{k}.wav", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"]), np.float32)
    ws = [w for g in m.transcribe(au, language="pt", word_timestamps=True, condition_on_previous_text=False)[0] for w in g.words]; toks = tx.split(); n = len(toks); T = [None] * n
    for a, b, c in difflib.SequenceMatcher(None, [nz(t) for t in toks], [nz(w.word) for w in ws], autojunk=False).get_matching_blocks():
        for j in range(c): T[a + j] = (ws[b + j].start, ws[b + j].end)
    q = 0
    while q < n:
        if T[q]: q += 1; continue
        e = q
        while e < n and not T[e]: e += 1
        a = T[q - 1][1] if q else 0.; b = T[e][0] if e < n else dur; tot = sum(map(len, toks[q:e])); ac = 0
        for j in range(q, e): t0 = a + (b - a) * ac / tot; ac += len(toks[j]); T[j] = (t0, a + (b - a) * ac / tot)
        q = e
    out[k] = [[t, round(float(a), 3), round(float(b), 3)] for t, (a, b) in zip(toks, T)]; print(k, "|", " ".join(w.word.strip() for w in ws), flush=True)
json.dump(out, open("words.json", "w"), ensure_ascii=False)
