import cv2, numpy as np; from boxes import B; from face import Face
for k in ("coronel","capdia","capceu","velho","v_velho"):
    p=f"pre/f_{k}.npz"; d=dict(np.load(p)); F=Face(cv2.imread(f"art/{k}.png")[:,:,::-1],B[k]); q=(.55,.95,1.4) if k=="capceu" else (.85,1.3,1.8)
    for n,m in zip(("m1","m2","m3"),q): d[n]=F.render(mouth=m,wide=.3 if n=="m2" else 0)
    np.savez(p,**d); print(k,flush=True)
