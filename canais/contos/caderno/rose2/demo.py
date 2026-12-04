import cairo, sys, json, subprocess, math, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/rose2"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import rose as R, talk
W, H, FPS, SR = 1080, 1920, 30, 44100
CL = [("M3", 0.9, "aresample=44100"), ("M10", 4.0, "aresample=44100"), ("M11", 12.2, "aresample=44100,asetrate=44100*0.8,aresample=44100,atempo=1.15,aecho=0.8:0.5:40:0.3,volume=1.5")]
TOTAL = 16.0; mixa = np.zeros(int(TOTAL * SR), np.float32); CUES = []
for k, t0, fx in CL:
    subprocess.run(f"ffmpeg -loglevel error -y -i /home/claude/cad2/vox/{k}.wav -ac 1 -af '{fx}' -ar {SR} {k}.wav", shell=True, check=True)
    a, _ = sf.read(f"{k}.wav", dtype="float32"); i = int(t0 * SR); mixa[i:i + len(a)] += a[:len(mixa) - i]
    CUES += [(x + t0, y + t0, v) for x, y, v in talk.lipsync(f"{k}.wav")]
sf.write("demo.wav", mixa / max(1, abs(mixa).max()) * 0.9, SR)
MS = {"A": (0, 1), "B": (.22, 1.05), "C": (.5, 1.0), "D": (.9, 1.05), "E": (.45, .8), "F": (.25, .65), "G": (.18, .95), "H": (.4, .95), "X": (0, 1)}
def mouth(T):
    for a, b, v in CUES:
        if a <= T < b: return MS[v]
    return None
KEY = [(0, "neutro"), (0.7, "neutro"), (1.0, "sorrindo"), (3.0, "sorrindo"), (3.8, "medo"), (6.0, "pavor"), (8.2, "chorando"), (9.3, "chorando"),
       (10.0, "disfarçada"), (11.2, "disfarçada 2"), (11.9, "disfarçada 2"), (12.3, "monstro gritando"), (15.0, "monstro gritando"), (16, "monstro")]
def sm(u): return u * u * (3 - 2 * u)
def expr(T):
    for (t0, a), (t1, b) in zip(KEY, KEY[1:]):
        if t0 <= T < t1: return R.lerp(R.EXP[a], R.EXP[b], sm((T - t0) / (t1 - t0)))
    return R.EXP[KEY[-1][1]]
def frame(T):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    p = dict(expr(T)); mon = p["monster"]
    g = cairo.RadialGradient(540, 800, 100, 540, 900, 1100); g.add_color_stop_rgb(0, .32 + .25 * mon, .26 * (1 - mon) + .03, .24 * (1 - mon) + .03); g.add_color_stop_rgb(1, .02, .02, .03); c.set_source(g); c.paint()
    if p["glint"] < .3 and mon < .5:
        u = (T + .3) % 3.4
        if u < .16: p["eye_open"] *= abs(u - .08) / .08
    p["look_x"] = math.sin(T * .7) * .35 * (1 - mon)
    sh = 14 * mon * math.sin(T * 70) if T > 12.3 else 0
    z = 3.6 + 0.9 * sm(min(1, max(0, (T - 12.2) / .35)))
    R.draw(c, p, 540 + sh, 900 + 120 * (z - 3.6), z, T, mouth(T), tilt=.12 * sm(min(1, max(0, (T - 10) / 1.5))))
    g = cairo.RadialGradient(540, 900, 500, 540, 900, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .85); c.set_source(g); c.paint()
    if 12.3 <= T < 12.42: c.set_source_rgba(1, 1, 1, 1 - (T - 12.3) / .12); c.paint()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()); return a[:, :, [2, 1, 0]].tobytes()
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "demo.wav",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", "Dona_Rose_teste_animacao.mp4"], stdin=subprocess.PIPE)
for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS))
p.stdin.close(); p.wait()
