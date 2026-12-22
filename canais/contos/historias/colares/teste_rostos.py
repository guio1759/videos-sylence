import sys; sys.path.insert(0,'/home/claude/col')
from pe import *
o=[]
for k in [*FB,*FS]:
    b=bank(k)
    if b is None: print('falta',k); continue
    cx,cy,L=b['box']; vert=k.startswith('v_'); W,H=(480,480)
    for kw in (dict(blink=0,px=0),dict(blink=1,px=0),dict(blink=0,px=1,m=.9),dict(blink=0,px=-1,m=-.8,yaw=1,pitch=-1)):
        sh=dict(k=k.split('/')[0],a=(cx,cy,1.04),b=None,face=lambda g,n,kw=kw:kw,hand=0,par=0,vig=0); g=G(sh,1,2,1.0,W,H)
        # recorte do rosto
        g.z=W/L; g.cx,g.cy=cx,cy; gx,gy=np.meshgrid((np.arange(W//4,dtype=np.float32)+.5)*4,(np.arange(H//4,dtype=np.float32)+.5)*4); g.X=(gx-W/2)/g.z+cx; g.Y=(gy-H/2)/g.z+cy; g.dx*=0; g.dy*=0
        o.append(cv2.resize(g.out(),(160,160)))
o=[np.hstack(o[i:i+4]) for i in range(0,len(o),4)]
while len(o)%3: o.append(o[0]*0)
R=[np.hstack(o[i:i+3]) for i in range(0,len(o),3)]
cv2.imwrite('/tmp/claude-0/fc.jpg',np.vstack(R)[:,:,::-1])
