# hand viewer: view(s,'R',t,side) back / palm / side, camera in hand space
from dm import *
import math
def hcam(k,S,d,dist=.36,fov=22,off=(0,0,0)):
    s=S.lower()
    return f"""(()=>{{const c=C['{k}'],q=new T.Vector3().setFromMatrixPosition(c.B['middle_01_{s}'].matrixWorld),R=c.rest['{s}'],m=c.group.matrixWorld,h=c.D['hand_{s}'];const pn=R.palm.clone().applyQuaternion(h).transformDirection(m),f=c.J['middle_01_{s}'].clone().sub(c.J['hand_{s}']).normalize().applyQuaternion(h).transformDirection(m),y=f.clone().cross(pn).multiplyScalar({1 if S=='L' else -1});const d=new T.Vector3().addScaledVector(pn,{d[0]}).addScaledVector(f,{d[1]}).addScaledVector(y,{d[2]}).normalize(),g=q.clone().addScaledVector(f,.012);const p=g.clone().addScaledVector(d,{dist});return [[p.x,p.y,p.z],[g.x,g.y,g.z]]}})()"""
BACK=(-1,.25,.35);PALM=(1,.2,-.5);SIDE=(-.25,.15,1);THUMB=(.1,.25,-1)
if __name__=='__main__':
    with Stage() as s:
        I=[];L=[]
        for k in('ada_nome','knight_dying'):
            z=1 if k[0]=='a' else 1.45
            for cu in(.05,.32,.62,.95):
                s.setup(k,f"c.pose('hold',{{at:[.10,-.42,.60]}});const P=c._pose.bind(c);c._pose=t=>{{const p=P(t);p.cR=p.iR={cu};p.tR={cu*.7};return p}}")
                for d in(BACK,PALM):I.append(s.shot(1.,480,420,hcam(k,'R',d,.36*z),None,22,noao=1,ext=.5));L.append(f'{k} {cu}')
        sheet(I,8,S+'hv.png',L)
