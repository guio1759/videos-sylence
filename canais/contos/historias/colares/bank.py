"""banco de poses de cada rosto (LivePortrait) -> pre/f_<k>.npz ; o motor interpola em tempo real"""
import cv2, numpy as np, os, sys, time
from boxes import B, S; from face import Face
P = dict(b5=dict(blink=.5), b1=dict(blink=1), m1=dict(mouth=.3), m2=dict(mouth=.65), m3=dict(mouth=1), m_=dict(mouth=-.35), xl=dict(px=-1), xr=dict(px=1), yu=dict(py=1), yl=dict(yaw=-7), yr=dict(yaw=7), pu=dict(pitch=-5), pd=dict(pitch=5))
SM = ("b5", "b1", "xl", "xr")
for k, bx in [*B.items(), *S.items()]:
    o = f"pre/f_{k.replace('/', '-')}.npz"
    if os.path.exists(o): continue
    t = time.time(); im = cv2.imread(f"art/{k.split('/')[0]}.png")[:, :, ::-1]; F = Face(im, bx); d = {"n": F.render()}
    for p, kw in P.items():
        if k in B or p in SM: d[p] = F.render(**kw)
    np.savez(o, box=np.array(bx), **d); print(k, round(time.time() - t), flush=True)
print("FIM")
