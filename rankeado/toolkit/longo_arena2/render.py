import sys, subprocess, os
from cenas import *
def jpg(su, f, q=88): open(f, "wb").write(bytes(su.makeImageSnapshot().encodeToData(skia.kJPEG, q)))
def still(k, t, f, sc=1.):
    su = skia.Surface(int(W * sc), int(H * sc)); c = su.getCanvas(); c.scale(sc, sc); quadro(c, k, min(t, DU_[k] - .03)); jpg(su, f); return su.makeImageSnapshot()
def folha(f, its, cols=4, sc=.32):
    w_, h_ = int(W * sc), int(H * sc); rows = math.ceil(len(its) / cols); S_ = skia.Surface(w_ * cols, h_ * rows); C_ = S_.getCanvas()
    for i, (k, t) in enumerate(its): C_.save(); C_.translate((i % cols) * w_, (i // cols) * h_); C_.clipRect(skia.Rect.MakeWH(w_, h_)); C_.scale(sc, sc); quadro(C_, k, max(0, min(t, DU_[k] - .03))); text(C_, f"{k}@{t:.1f}", 20, 1050, "t", 40, "#FF00FF", "l", "#FFFFFF", 4); C_.restore()
    jpg(S_, f)
def cena(k):
    n = round(DU_[k] * FPS); o = f"sc/{k:02d}.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", "-threads", "1", o + ".tmp.mp4"], stdin=subprocess.PIPE)
    su = skia.Surface(W, H); a = np.zeros((H, W, 4), np.uint8)
    for i in range(n): c = su.getCanvas(); quadro(c, k, i / FPS); su.readPixels(skia.ImageInfo.Make(W, H, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a, W * 4, 0, 0); p.stdin.write(a.tobytes())
    p.stdin.close(); p.wait(); os.replace(o + ".tmp.mp4", o); print(k, n, flush=True)
if __name__ == "__main__":
    a = sys.argv; os.makedirs("sc", exist_ok=True)
    if a[1] == "folha": folha(a[2], [(int(x.split("@")[0]), float(x.split("@")[1])) for x in a[3:]])
    elif a[1] == "still": still(int(a[2]), float(a[3]), a[4])
    elif a[1] == "todas":
        r = int(a[2]); o = sorted(range(len(S)), key=lambda k: -DU_[k])
        import glob
        for k in o:
            f = f"sc/{k:02d}.mp4"; lk = f"sc/{k:02d}.lock"
            if os.path.exists(f): continue
            try: os.close(os.open(lk, os.O_CREAT | os.O_EXCL))
            except FileExistsError: continue
            cena(k)
    elif a[1] == "cena": [cena(int(x)) for x in a[2:]]
