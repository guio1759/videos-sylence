import math
from dm import *
import sys
if __name__=='__main__':k=sys.argv[1]
Z=dict(vic=.24,kitten=.15,bear=1.15,cub=.92,dog=.66,fox=.33)
P=['stand','alert','sit','lie','flat','curl','startle','crouch','groom','sniff','headIn','held','rub','rear','drag','sniffAir']
if __name__=='__main__':
    Z=Z[k]
    with Stage() as s:
        I=[];L=[]
        s.setup(k,"")
        for a,n in((.75,'34'),(1.57,'side'),(0.05,'front')):I.append(s.shot(1.,480,420,[math.sin(a)*Z*5.2,Z*1.25,math.cos(a)*Z*5.2],[0,Z*.72,0],30,ext=Z*1.6));L.append(n)
        I.append(s.shot(1.,480,420,f"(()=>{{const h=C['{k}'].at('head',[0,.1,.2]);return [[h.x+{Z}*.7,h.y+{Z}*.15,h.z+{Z}*1.9],[h.x,h.y,h.z]]}})()",None,24,ext=Z*1.6));L.append('face')
        for p in(P if len(sys.argv)<3 else sys.argv[2].split(',')):s.setup(k,f"c.setPose('{p}')");I.append(s.shot(1.,480,420,[Z*3.4,Z*1.7,Z*3.3],[0,Z*.62,0],30,ext=Z*1.7));L.append(p)
        sheet(I,5,S+'an.png',L)
