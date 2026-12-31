"""pose sheet: PL(out,id,pose,[(label,opts-js,t,cam)],js) ; cam = azimuth deg, or (az,height,dist,targetY)"""
from dm import *
import math
def PL(s,out,cid,L,js='',cols=4,w=480,h=600,fov=26):
    I=[];lab=[];last=None
    for l,p,t,cam in L:
        i,p=(p if isinstance(p,tuple) else (cid,p))
        az,hh,d,ty=cam if isinstance(cam,tuple) else (cam,1.25,4.3,.92);a=math.radians(az)
        if i!=last or 1:s.setup(i,'c.place(0,0,0);'+js+p);last=i
        I.append(s.shot(t,w,h,[math.sin(a)*d,hh,math.cos(a)*d],[0,ty,0],fov,noao=1,ext=1.6));lab.append(l)
    sheet(I,cols,out,lab)
