"""12 aberturas de boca por rosto que fala/treme"""
import sys, os, cv2, numpy as np; from boxes import B; from face import Face
MX = dict(coronel=1.9, capdia=1.7, velho=1.7, v_velho=1.7, capceu=1.3, soldado=1.0, olho=1.0, t2=1.0)
for k in sys.argv[1:]:
    p = f"pre/f_{k}.npz"; d = {a: v for a, v in np.load(p).items() if a not in ("m1", "m2", "m3")}; F = Face(cv2.imread(f"art/{k}.png")[:, :, ::-1], B[k])
    for i in range(12): u = (i + 1) / 12; lo = .45 if MX[k] > 1.5 else 0; d[f"k{i}"] = F.render(mouth=lo + (MX[k] - lo) * u)
    np.savez(p + ".tmp.npz", **d); os.replace(p + ".tmp.npz", p); print(k, flush=True)
print("FIM")
