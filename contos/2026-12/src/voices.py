import sys, os, subprocess, json, concurrent.futures as cf
sys.path.insert(0, "/home/claude/work/common"); import gvoz
sys.path.insert(0, "/home/claude/cs"); import story
VOZ = {"N": ("Algenib", 0.97), "VO": ("Gacrux", 0.9), "VOA": ("Gacrux", 0.88), "VOF": ("Gacrux", 0.85), "VOT": ("Gacrux", 0.92),
       "JU": ("Leda", 1.0), "JUF": ("Leda", 0.86), "MAEA": ("Aoede", 0.98), "MAET": ("Aoede", 0.95)}
FX = {
 "VOA": "highpass=f=320,lowpass=f=3300,acompressor=threshold=0.1:ratio=6,volume=1.4",
 "MAEA": "highpass=f=320,lowpass=f=3300,acompressor=threshold=0.1:ratio=6,volume=1.4",
 "MAET": "highpass=f=400,lowpass=f=3000,acompressor=threshold=0.1:ratio=6,volume=1.3",
 "VOT": "highpass=f=400,lowpass=f=3000,acompressor=threshold=0.1:ratio=6,volume=1.3",
 "VOF": "asetrate=44100*0.93,aresample=44100,lowpass=f=1800,aecho=0.8:0.7:60|140:0.35|0.2,volume=1.2",
 "JUF": "asetrate=44100*0.92,aresample=44100,lowpass=f=2000,aecho=0.8:0.7:60|140:0.35|0.2,volume=1.2",
}
os.makedirs("vox", exist_ok=True)
jobs = []
for c, (_, beats) in enumerate(story.CAPS):
    for b, (img, sp, txt, ui) in enumerate(beats):
        if sp == "TXT": continue
        jobs.append((f"vox/c{c}_{b}.wav", sp, txt))
def run(j):
    out, sp, txt = j
    if os.path.exists(out): return out
    v, r = VOZ[sp]; raw = out.replace(".wav", "_raw.wav")
    gvoz.synth(txt, v, raw, r)
    af = FX.get(sp, "anull")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", af + ",aformat=sample_rates=44100:channel_layouts=mono", out], check=True)
    return out
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(run, jobs): pass
print(len(jobs), "ok")
