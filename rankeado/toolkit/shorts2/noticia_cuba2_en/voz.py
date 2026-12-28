# voz única do Speko (Pedro, eleven_v3) -> voz.wav com pausas apertadas; tempo.json e words.json por trecho
import json, re, subprocess, unicodedata, difflib, numpy as np
from scipy.io import wavfile
S = [("noite", "Two in the morning... Havana was asleep."), ("boom", "Suddenly... explosions at the port! The United States just attacked Cuba! And now it's one story against the other."),
 ("eua", "The Americans say F thirty-five jets dropped thirty-two bombs, on a shipyard that was building attack drones."), ("cuba", "Cuba answers: that's a lie! There were no offensive weapons there! And one person was injured."),
 ("prova", "So... who's right? The U.S. showed photos of two small drones and a submersible. But, according to the AP, with little evidence that they were a distinct threat."),
 ("corte", "Then things got worse: Cuba cut diplomatic ties, and ordered American diplomats out!"), ("mundo", "And the world? Brazil condemned the attack: a flagrant violation of international law! Russia, China and Iran condemned it too."),
 ("racha", "And inside the United States? Some politicians celebrated... and others, from both parties, said that Congress never authorized any of this."),
 ("aviso", "Now, the warning from Trump: if Cuba retaliates, a much more powerful attack will follow! Cuba says it doesn't want escalation... but it will respond to any aggression."), ("fim", "So what if one of them makes the next move? You tell me: does it stop here, or does it get worse?")]
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "voz_raw.wav", "-ar", "44100", "-ac", "1", "a.wav"], check=True); sr, a = wavfile.read("a.wav"); a = a.astype(np.float32) / 32768
n = 441; e = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, len(a) - n, n)]); lim = .012; keep = []; i = 0
while i < len(e):
    if e[i] >= lim: keep.append((i, i + 1)); i += 1; continue
    j = i
    while j < len(e) and e[j] < lim: j += 1
    d = j - i; m = min(d, 28 if d > 60 else 16); keep += [(i, i + m // 2), (j - (m - m // 2), j)] if d > m else [(i, j)]; i = j
b = np.concatenate([a[x * n:y * n] for x, y in keep]); wavfile.write("b.wav", 44100, (b * 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "b.wav", "-af", "atempo=1.06,highpass=f=70,equalizer=f=3200:t=q:w=1:g=2,equalizer=f=160:t=q:w=1:g=1.5,acompressor=ratio=2.5:threshold=-20dB:attack=6:release=90", "-ar", "44100", "voz.wav"], check=True)
sr, v = wavfile.read("voz.wav"); DUR = len(v) / sr; print("antes", len(a) / 44100, "depois", DUR)
from faster_whisper import WhisperModel
nz = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()); ws = [w for g in WhisperModel("small", device="cpu", compute_type="int8").transcribe(np.frombuffer(subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", "voz.wav", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"]), np.float32), language="en", word_timestamps=True)[0] for w in g.words]; print(" ".join(w.word.strip() for w in ws))
tk = [(k, p) for k, s in S for p in s.split()]; T = [None] * len(tk)
for x, y, c in difflib.SequenceMatcher(None, [nz(p) for _, p in tk], [nz(w.word) for w in ws], autojunk=False).get_matching_blocks():
    for j in range(c): T[x + j] = (ws[y + j].start, ws[y + j].end)
q = 0
while q < len(tk):
    if T[q]: q += 1; continue
    z = q
    while z < len(tk) and not T[z]: z += 1
    p0 = T[q - 1][1] if q else 0.; p1 = T[z][0] if z < len(tk) else DUR; tot = sum(len(tk[j][1]) for j in range(q, z)); ac = 0
    for j in range(q, z): t0 = p0 + (p1 - p0) * ac / tot; ac += len(tk[j][1]); T[j] = (t0, p0 + (p1 - p0) * ac / tot)
    q = z
I = {}; V = {}; W = {}
for k, _ in S:
    ix = [j for j in range(len(tk)) if tk[j][0] == k]; I[k] = round(float(T[ix[0]][0]), 3) if k != "noite" else 0.; V[k] = round(float(T[ix[-1]][1]) - I[k], 3); W[k] = [[tk[j][1], round(float(T[j][0]) - I[k], 3), round(float(T[j][1]) - I[k], 3)] for j in ix]
json.dump({"ini": I, "vd": V, "dur": round((DUR + 1.3) * 30) / 30}, open("tempo.json", "w")); json.dump(W, open("words.json", "w"), ensure_ascii=False); print(I, DUR)
