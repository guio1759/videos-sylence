import json, subprocess, soundfile as sf, concurrent.futures as cf
J = json.load(open("words.json")); a, sr = sf.read("narr.wav", dtype="float32"); RH = "/home/claude/tools/Rhubarb-Lip-Sync-1.13.0-Linux/rhubarb"
jobs = [(k, t0, t1) for k, sp, t0, t1 in J["segs"] if sp in ("M", "Z", "C", "V", "R", "K")]
def run(j):
    k, t0, t1 = j; p = f"/tmp/lip_{k}.wav"; sf.write(p, a[int(t0 * sr):int(t1 * sr)], sr, subtype="PCM_16")
    o = subprocess.run([RH, "-q", "-r", "phonetic", "-f", "json", p], capture_output=True, text=True).stdout
    cues = json.loads(o)["mouthCues"]; return k, [[round(t0 + c["start"], 3), round(t0 + c["end"], 3), c["value"]] for c in cues]
out = dict(cf.ThreadPoolExecutor(2).map(run, jobs)); json.dump(out, open("lips.json", "w")); print(len(out))
