import json,cv2,numpy as np
from juntas_r import kp
Z=json.load(open('juntas.json'));T=[]
for n in ('hom_lado','hom_lado_b','hom_34','hom_costas','mul_34'):
    im=cv2.imread(f'ref/{n}.png')[:,:,::-1];p,c=kp(im);Z[n]=[[round(float(x),1),round(float(y),1),round(float(q),2)] for (x,y),q in zip(p,c)];v=im.copy()
    for i in [*range(23),100,103,121,124]:cv2.circle(v,(int(p[i][0]),int(p[i][1])),9,(255,0,0),-1);cv2.putText(v,str(i),(int(p[i][0])+8,int(p[i][1])),0,1.0,(0,0,255),3)
    T.append(cv2.resize(v,(480,630)))
json.dump(Z,open('juntas.json','w'));cv2.imwrite('/tmp/v1/j.jpg',np.hstack(T)[:,:,::-1])
