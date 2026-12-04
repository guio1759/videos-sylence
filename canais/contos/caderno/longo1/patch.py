import sys, subprocess; sys.path.insert(0, "/home/claude/longo1"); import film as R
A, B = 170.5, 178.7; n0, n1 = int(round(A * R.FPS)), int(round(B * R.FPS))
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{R.W}x{R.H}", "-r", str(R.FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "/home/claude/longo1/patch.mp4"], stdin=subprocess.PIPE)
for i in range(n0, n1): p.stdin.write(R.frame(i / R.FPS).tobytes())
p.stdin.close(); p.wait(); print("patch", n0, n1)
