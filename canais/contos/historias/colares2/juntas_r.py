"""detecta as juntas de cada ficha (DWPose) -> juntas.json, em px da ficha"""
import cv2, numpy as np, onnxruntime as ort, json, sys
S = ort.InferenceSession("/home/claude/models/dw-ll_ucoco_384.onnx", providers=["CPUExecutionProvider"])
def kp(im):
    h, w = im.shape[:2]; k = max(w / 288, h / 384) * 1.05; M = np.float32([[1 / k, 0, 144 - w / 2 / k], [0, 1 / k, 192 - h / 2 / k]]); x = cv2.warpAffine(im, M, (288, 384), borderValue=(190, 190, 190)).astype(np.float32); x = (x - (123.675, 116.28, 103.53)) / (58.395, 57.12, 57.375); a, b = S.run(None, {S.get_inputs()[0].name: x.transpose(2, 0, 1)[None].astype(np.float32)}); p = np.stack([a[0].argmax(1), b[0].argmax(1)], 1) / 2.0; c = np.minimum(a[0].max(1), b[0].max(1)); return (p - (144, 192)) * k + (w / 2, h / 2), c
if __name__ == "__main__":
    o = {}; T = []
    for n in "r_cap_34 r_sol_34 r_dra_34 r_cor_34 r_velho_34 r_cl_a r_sol_lado r_dra_lado cap_costas sol_costas".split():
        im = cv2.imread(f"ref/{n}.png")[:, :, ::-1]; p, c = kp(im); o[n] = [[round(float(x), 1), round(float(y), 1), round(float(q), 2)] for (x, y), q in zip(p, c)]; v = im.copy()
        for i in [*range(23), 100, 103, 121, 124]: cv2.circle(v, (int(p[i][0]), int(p[i][1])), 9, (255, 0, 0), -1); cv2.putText(v, str(i), (int(p[i][0]) + 8, int(p[i][1])), 0, 1.0, (0, 0, 255), 3)
        T.append(cv2.resize(v, (400, 525)))
    json.dump(o, open("juntas_r.json", "w")); cv2.imwrite("/tmp/claude-0/j2.jpg", np.vstack([np.hstack(T[:5]), np.hstack(T[5:])])[:, :, ::-1])
