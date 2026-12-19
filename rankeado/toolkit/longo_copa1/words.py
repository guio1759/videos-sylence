import json, os, subprocess, numpy as np
from faster_whisper import WhisperModel
from roteiro import S
m = WhisperModel("small", device="cpu", compute_type="int8")
WD = json.load(open("words.json")) if os.path.exists("words.json") else {}
for i, s in enumerate(S):
    if str(i) in WD: continue
    au = np.frombuffer(subprocess.check_output(["ffmpeg","-loglevel","error","-i",f"v/v_{i:02d}.wav","-ac","1","-ar","16000","-f","f32le","-"]), np.float32)
    segs, _ = m.transcribe(au, language="pt", word_timestamps=True, condition_on_previous_text=False)
    WD[str(i)] = [(w.word.strip(), round(w.start, 2), round(w.end, 2)) for sg in segs for w in sg.words]
    json.dump(WD, open("words.json", "w"), ensure_ascii=False); print(i, len(WD[str(i)]), flush=True)
