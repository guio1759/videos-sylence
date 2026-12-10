import sys, json, subprocess, soundfile as sf
from faster_whisper import WhisperModel
d, i = sys.argv[1], int(sys.argv[2])
j = json.load(open(f"{d}/words.json")); s0, s1 = j["segs"][i]
subprocess.run(f"ffmpeg -loglevel error -y -ss {s0} -to {s1+0.1} -i {d}/narr.wav -ar 16000 -ac 1 /tmp/seg.wav", shell=True, check=True)
x, _ = sf.read('/tmp/seg.wav', dtype='float32')
m = WhisperModel('small', device='cpu', compute_type='int8')
sg, _ = m.transcribe(x, language='pt', word_timestamps=True)
new = [{"w": w.word.strip(), "t0": round(float(s0 + w.start), 3), "t1": round(float(s0 + w.end), 3)} for s in sg for w in s.words]
print(new)
j["words"] = [w for w in j["words"] if not (s0 - 0.05 <= w["t0"] < s1)] + new
j["words"].sort(key=lambda w: w["t0"]); json.dump(j, open(f"{d}/words.json", "w"), ensure_ascii=False)
