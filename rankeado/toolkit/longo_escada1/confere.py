# transcreve a voz pronta para achar palavra mal falada
import json, subprocess, difflib, re, numpy as np
from faster_whisper import WhisperModel
from linha import PL
m = WhisperModel("small", device="cpu", compute_type="int8"); n = lambda s: re.sub(r"[^\w ]", "", s.lower())
for p in PL:
    au = np.frombuffer(subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f"v/{p['h']}.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]), np.float32)
    s = " ".join(x.text for x in m.transcribe(au, language="pt", condition_on_previous_text=False)[0]); r = difflib.SequenceMatcher(None, n(p["fala"]), n(s)).ratio()
    if r < .82: print(p["i"], round(r, 2), "|", p["fala"], "||", s, flush=True)
