import sys, json, subprocess, os, hashlib
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../toolkit/common")); import gvoz
from roteiro import S
AF = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,"
      "highpass=f=80,equalizer=f=3000:t=q:w=1:g=3,equalizer=f=150:t=q:w=1:g=2,acompressor=ratio=3:threshold=-20dB:attack=5:release=80")
os.makedirs("v", exist_ok=True); L = [x[0] for s in S for x in s[2]]
def um(t):
    h = hashlib.md5(t.encode()).hexdigest()[:10]; out = f"v/{h}.wav"
    if not os.path.exists(out):
        open(f"v/raw_{h}.wav", "wb").write(gvoz.synth_chunk(t, "Sadaltager", 1.02))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"v/raw_{h}.wav", "-af", AF, "-ar", "44100", "-ac", "1", out], check=True); os.remove(f"v/raw_{h}.wav")
    return h, float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
with ThreadPoolExecutor(4) as ex: R = list(ex.map(um, L))
json.dump(R, open("voz.json", "w")); print(len(R), round(sum(d for _, d in R), 1))
