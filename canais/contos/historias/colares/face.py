"""Rosto vivo: anima um retrato PINTADO (piscar, olhar, falar, virar a cabeça) com LivePortrait (MIT) em ONNX/CPU. Sem detector: o recorte do rosto é informado."""
import numpy as np, cv2, onnxruntime as ort, math
M = "/home/claude/models/lp/"; so = ort.SessionOptions(); so.intra_op_num_threads = 2; S = {}
def ses(n, th=None):
    if n not in S:
        o = ort.SessionOptions(); o.intra_op_num_threads = th or 2; S[n] = ort.InferenceSession(M + n + ".onnx", o, providers=["CPUExecutionProvider"])
    return S[n]
def deg(p): e = np.exp(p - p.max(1, keepdims=True)); e /= e.sum(1, keepdims=True); return (e * np.arange(66)).sum(1) * 3 - 97.5
def rot(p, y, r):
    p, y, r = (math.radians(float(v)) for v in (p, y, r)); X = np.array([[1, 0, 0], [0, math.cos(p), -math.sin(p)], [0, math.sin(p), math.cos(p)]]); Y = np.array([[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]]); Z = np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]]); return (Z @ Y @ X).T
class Face:
    """img RGB; box = (cx, cy, lado) do recorte (rosto ocupa ~45% do lado)"""
    def __init__(s, img, box):
        cx, cy, L = box; s.box = box; s.M = np.array([[512 / L, 0, 256 - cx * 512 / L], [0, 512 / L, 256 - cy * 512 / L]], np.float32); s.crop = cv2.warpAffine(img, s.M, (512, 512), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
        x = cv2.resize(s.crop, (256, 256), interpolation=cv2.INTER_AREA).astype(np.float32)[None].transpose(0, 3, 1, 2) / 255
        q = ses("appearance_feature_extractor"); s.f = q.run(None, {q.get_inputs()[0].name: x})[0]; q = ses("motion_extractor"); o = dict(zip([z.name for z in q.get_outputs()], q.run(None, {q.get_inputs()[0].name: x}))); s.o = o
        s.p, s.y, s.r = (float(deg(o[k])[0]) for k in ("pitch", "yaw", "roll")); s.exp = o["exp"].reshape(1, 21, 3); s.kp = o["kp"].reshape(1, 21, 3); s.t = o["t"].copy(); s.t[:, 2] = 0; s.sc = float(o["scale"].ravel()[0]); s.src = s.sc * (s.kp @ rot(s.p, s.y, s.r) + s.exp) + s.t[:, None]
    def render(s, blink=0, mouth=0, wide=0, woo=0, smile=0, px=0, py=0, brow=0, pitch=0, yaw=0, roll=0):
        """blink 0..1 · mouth 0..1 (abre) · px,py -1..1 (olhar) · ângulos em graus"""
        e = np.zeros((21, 3), np.float32); sm, mo, ee, wo, X, Yy, b = smile, mouth * 100, wide * 15, woo * 15, px * 15, py * 15, brow * 15; ey = -blink * 22 - Yy / 2
        e[20, 1] -= sm * .01; e[14, 1] -= sm * .02; e[17, 1] += sm * .0065; e[17, 2] += sm * .003; e[13, 1] -= sm * .00275; e[16, 1] -= sm * .00275; e[3, 1] -= sm * .0035; e[7, 1] -= sm * .0035
        e[19, 1] += mo * .001; e[19, 2] += mo * .0001; e[17, 1] -= mo * .0001; e[20, 2] -= ee * .001; e[20, 1] -= ee * .001; e[14, 1] -= ee * .001; e[14, 1] += wo * .001; e[3, 1] -= wo * .0005; e[7, 1] -= wo * .0005; e[17, 2] -= wo * .0005
        e[11, 0] += X * (.0007 if X > 0 else .001); e[15, 0] += X * (.001 if X > 0 else .0007); e[11, 1] -= Yy * .001; e[15, 1] -= Yy * .001
        e[11, 1] -= ey * .001; e[13, 1] += ey * .0003; e[15, 1] -= ey * .001; e[16, 1] += ey * .0003; e[1, 1] += b * .001; e[2, 1] -= b * .001
        d = s.sc * (s.kp @ rot(s.p + pitch, s.y + yaw, s.r + roll) + s.exp + e[None]) + s.t[:, None]
        q = ses("stitching"); n = q.get_inputs()[0].name; dl = q.run(None, {n: np.concatenate([s.src.reshape(1, -1), d.reshape(1, -1)], 1).astype(np.float32)})[0]; d = d + dl[:, :63].reshape(1, 21, 3) + np.concatenate([dl[:, 63:65], np.zeros((1, 1))], 1)[:, None]
        q = ses("warping_spade"); I = [z.name for z in q.get_inputs()]; fd = {}
        for nm in I: fd[nm] = s.f if "feature" in nm else (d if "driv" in nm else s.src).astype(np.float32)
        return (q.run(None, fd)[0][0].transpose(1, 2, 0).clip(0, 1) * 255).astype(np.uint8)
