"""Cada pintura vira: hi (2x, Real-ESRGAN anime), depth (Depth Anything V2) e máscara do personagem (ISNet)."""
import torch, torch.nn as nn, numpy as np, cv2, onnxruntime as ort, os, sys, glob, time
M = "/home/claude/models/"; D = "/home/claude/c2/"; torch.set_num_threads(2); os.makedirs(D + "pre", exist_ok=True)
class SR(nn.Module):
    def __init__(s, nf=64, nc=16):
        super().__init__(); b = [nn.Conv2d(3, nf, 3, 1, 1), nn.PReLU(nf)]
        for _ in range(nc): b += [nn.Conv2d(nf, nf, 3, 1, 1), nn.PReLU(nf)]
        b.append(nn.Conv2d(nf, 48, 3, 1, 1)); s.body = nn.ModuleList(b); s.up = nn.PixelShuffle(4)
    def forward(s, x):
        o = x
        for l in s.body: o = l(o)
        return s.up(o) + nn.functional.interpolate(x, scale_factor=4, mode="nearest")
net = SR(); net.load_state_dict(torch.load(M + "ranime.pth", map_location="cpu")["params"]); net.eval()
so = ort.SessionOptions(); so.intra_op_num_threads = 2; dep = ort.InferenceSession(M + "depth.onnx", so); iss = ort.InferenceSession(M + "isnet.onnx", so)
def up(im):
    h, w = im.shape[:2]; out = np.zeros((h * 2, w * 2, 3), np.uint8); T, P = 384, 16
    with torch.inference_mode():
        for y in range(0, h, T):
            for x in range(0, w, T):
                y0, x0, y1, x1 = max(0, y - P), max(0, x - P), min(h, y + T + P), min(w, x + T + P); t = torch.from_numpy(im[y0:y1, x0:x1].copy()).permute(2, 0, 1)[None].float() / 255
                r = net(t)[0].clamp(0, 1).permute(1, 2, 0).numpy(); r = cv2.resize(r, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); ye, xe = min(h, y + T), min(w, x + T); out[y * 2:ye * 2, x * 2:xe * 2] = (r[(y - y0) * 2:(ye - y0) * 2, (x - x0) * 2:(xe - x0) * 2] * 255).round()
    return out
def depth(im):
    h, w = im.shape[:2]; k = 518 / min(h, w); H, W = (int(round(v * k / 14)) * 14 for v in (h, w)); x = cv2.resize(im, (W, H)).astype(np.float32) / 255; x = (x - (.485, .456, .406)) / (.229, .224, .225)
    d = dep.run(None, {dep.get_inputs()[0].name: x.transpose(2, 0, 1)[None].astype(np.float32)})[0].squeeze(); lo, hi = np.percentile(d, (1, 99)); d = ((d - lo) / (hi - lo + 1e-6)).clip(0, 1); return cv2.resize(d.astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC).clip(0, 1)
def mask(im):
    h, w = im.shape[:2]; x = cv2.resize(im, (1024, 1024)).astype(np.float32) / 255 - .5; m = iss.run(None, {iss.get_inputs()[0].name: x.transpose(2, 0, 1)[None]})[0].squeeze(); m = (m - m.min()) / (m.max() - m.min() + 1e-6); return cv2.resize(m, (w, h))
for f in sorted(glob.glob(D + "art/*.png"), key=lambda p: ("t1" in p or "t2.p" in p or "t3" in p)):
    k = os.path.basename(f)[:-4]; o = D + f"pre/{k}"
    if os.path.exists(o + "_m.png") and True or False if False else os.path.exists(o + "_m.png") and os.path.getmtime(o + "_m.png") > os.path.getmtime(f) and not (len(sys.argv) > 1 and k in sys.argv): continue
    im = cv2.imread(f)[:, :, ::-1]; t = time.time(); cv2.imwrite(o + ".png", up(im)[:, :, ::-1], [cv2.IMWRITE_PNG_COMPRESSION, 1]); cv2.imwrite(o + "_d.png", (depth(im) * 65535).astype(np.uint16)); cv2.imwrite(o + "_m.png", (mask(im) * 255).astype(np.uint8)); print(k, round(time.time() - t, 1), flush=True)
print("FIM")
