# Wrangel Island terrain: near ground (camp + beach) and eroded far hills. Pure numpy; coordinates = three.js (Y up, +z = sea).
import sys;sys.path.insert(0,'py')
import numpy as np;from glb import GLB;from PIL import Image;from scipy.ndimage import gaussian_filter as gf,map_coordinates as mc
rs=np.random.RandomState
def noise2(x,y,seed=0):
    r=rs(seed);G=r.rand(256,256);return mc(G,[np.mod(np.asarray(y,float),256),np.mod(np.asarray(x,float),256)],order=1,mode='grid-wrap')
def sn(x,y,seed=0):
    i=np.floor(x);j=np.floor(y);u=x-i;v=y-j;return noise2(i+u*u*(3-2*u),j+v*v*(3-2*v),seed)
def fbm(x,y,o=5,seed=0,g=.5):
    s=0;a=1;t=0
    for k in range(o):s=s+a*sn(x*2**k+k*17.3,y*2**k+k*9.1,seed+k);t+=a;a*=g
    return s/t
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# ---- far heightmap 6 km x 4 km, erosion ----
N=900;S=6000.
def far_raw():
    X,Z=np.meshgrid(np.linspace(-S/2,S/2,N),np.linspace(-4600,1400,N))
    r=np.hypot(X,Z);shore=20+40*fbm(X/300+3,Z*0+7,4,5)
    land=sm(-30,420,-Z+shore-60*(np.abs(X)/600)**1.3*.0)
    a=np.degrees(np.arctan2(X,-Z))
    big=fbm(X/900+1.3,Z/900+4.2,6,11);rid=1-np.abs(2*fbm(X/700+9,Z/700+2,6,23)-1)
    h=land*(26*sm(60,700,-Z)*(.35+1.1*fbm(X/420,Z/420,4,3))+sm(450,2600,-Z)*(90+330*big*rid**1.1*1.5+60*(rid**2)))
    # flanks run into the sea on both sides as headlands
    return X,Z,h*sm(2900,1500,np.abs(X)*.9),land
X,Z,H,land=far_raw()
def erode(h,n=260000,steps=70,seed=2):
    h=h.copy();r=rs(seed);cell=S/N;B=20000
    for b in range(n//B):
        p=r.rand(B,2)*(N-3)+1;d=np.zeros((B,2));v=np.ones(B);w=np.ones(B);s=np.zeros(B)
        for k in range(steps):
            i=p[:,0].astype(int);j=p[:,1].astype(int);fy=p[:,0]-i;fx=p[:,1]-j
            a,b1,c,e=h[i,j],h[i,j+1],h[i+1,j],h[i+1,j+1]
            gx=((b1-a)*(1-fy)+(e-c)*fy);gy=((c-a)*(1-fx)+(e-b1)*fx);y0=a*(1-fx)*(1-fy)+b1*fx*(1-fy)+c*(1-fx)*fy+e*fx*fy
            d=d*.35-np.c_[gy,gx]*.65;l=np.hypot(d[:,0],d[:,1])+1e-9;d/=l[:,None];q=np.clip(p+d,1,N-3)
            i2=q[:,0].astype(int);j2=q[:,1].astype(int);fy2=q[:,0]-i2;fx2=q[:,1]-j2
            y1=h[i2,j2]*(1-fx2)*(1-fy2)+h[i2,j2+1]*fx2*(1-fy2)+h[i2+1,j2]*(1-fx2)*fy2+h[i2+1,j2+1]*fx2*fy2
            dh=y1-y0;cap=np.maximum(-dh/cell,.012)*v*w*7;dep=np.where(dh>0,np.minimum(dh,s),np.maximum(0,(s-cap)*.25));er=np.where((dh<=0)&(s<cap),np.minimum((cap-s)*.25,-dh*.5),0)
            m=dep-er;s-=m
            for (oi,oj,wt) in((0,0,(1-fy)*(1-fx)),(0,1,(1-fy)*fx),(1,0,fy*(1-fx)),(1,1,fy*fx)):np.add.at(h,(i+oi,j+oj),m*wt)
            v=np.sqrt(np.maximum(v*v-dh*.02,.02));v=np.minimum(v,3);w*=.985;p=q
        h=.8*h+.2*gf(h,.8)
    return h
H=np.maximum(erode(gf(H,3),180000),0);H=.55*H+.45*gf(H,2.2)
np.save('/tmp/claude-0/H.npy',H)
def near_h(x,z):
    zs=shore(x);d=z-zs # + = towards sea
    camp=sm(26,10,np.abs(x))*sm(-16,-8,z)*sm(9.5,6.5,z)
    und=(fbm(x/9+5,z/9+2,4,41)-.5)*.9+(fbm(x/2.2,z/2.2,3,43)-.5)*.10
    y=und*(1-camp*.97)*(1-.6*sm(-6,0,d))-.022*camp
    y=y+sm(-9,-45,z)*2.6*(.5+fbm(x/30,z/30,3,47))
    y=y*(1-sm(-7,0,d))-.95*sm(-7.5,.6,d)**1.0-2.6*sm(0,22,d)
    y=y+.10*np.exp(-((d+4.6)/.7)**2)*sm(.35,.6,fbm(x/7,z*0+3,2,49)+.15)+.05*np.exp(-((d+2.2)/.5)**2) # storm berms
    return y
def shore(x):return 13.2+1.1*np.sin(x*.075+.6)+.5*np.sin(x*.21)+.0009*x*x*0-.0022*np.maximum(np.abs(x)-30,0)**2*.3
def far_h(x,z):
    u=(x+S/2)/S*(N-1);v=(z+4600)/6000*(N-1);return mc(H,[np.clip(v,0,N-1),np.clip(u,0,N-1)],order=1)
def hh(x,z):
    r=np.hypot(x,z);w=sm(45,140,r)*(z<0)+sm(45,140,r)*(z>=0);n=near_h(np.clip(x,-75,75),np.maximum(z,-60));f=far_h(x,z)
    sea=sm(-6,12,z-shore(np.clip(x,-90,90)));return np.where(r<45,n,n*(1-w)+w*(f+1.2-6*sea))
def grid(P,nu,nv):
    i=np.arange(nu*nv).reshape(nv,nu);a,b,c,d=i[:-1,:-1],i[:-1,1:],i[1:,:-1],i[1:,1:];return np.stack([a,c,b,b,c,d],-1).reshape(-1,3)
def normals(P,F):
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);o=np.zeros_like(P)
    for k in range(3):np.add.at(o,F[:,k],n)
    return o/np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-9)
def warp(t,a,b,c,p):  # denser around centre c
    s=np.sinh(np.linspace(-1,1,t)*p)/np.sinh(p);return np.where(s<0,c+s*(c-a),c+s*(b-c))
g=GLB();m=g.material('near');m2=g.material('far')
xs=warp(150,-70,70,0,1.7);zs=warp(130,-60,32,4,1.5);A,B=np.meshgrid(xs,zs);x=A.ravel();z=B.ravel();y=hh(x,z);P=np.c_[x,y,z];F=grid(P,150,130);n=normals(P,F)
d=z-shore(x);wet=sm(-2.4,.2,d);tun=sm(-8,-15,z+3*(fbm(x/6,z/6,3,61)-.5)*2);drift=fbm(x/3.2+.35*z,z/9,4,71)
hol=np.clip((gf(y.reshape(130,150),2)-y.reshape(130,150)).ravel()*3+.5,0,1);col=np.c_[wet,tun,.65*drift+.35*hol,np.ones_like(x)]
g.mesh('near',P,n,np.c_[x,z],F,m,color=col)
# polar far mesh
na,nr=230,80;th=np.linspace(-np.pi*.80,np.pi*.80,na);r=44*np.exp(np.linspace(0,np.log(3400/44),nr));R,TH=np.meshgrid(r,th,indexing='ij');x=(R*np.sin(TH)).ravel();z=(-R*np.cos(TH)).ravel();y=hh(x,z)-.22*sm(60,40,np.hypot(x,z));P=np.c_[x,y,z];F=grid(P,na,nr)[:,::-1];g.mesh('far',P,normals(P,F),np.c_[(x+S/2)/S,(z+4600)/6000],F,m2)
g.save('../out/env.glb')
# far map: RGB = normal.x, normal.z, snow affinity ; A not used -> second channel texture for ao/colour variation
import scipy.ndimage as nd
H2=nd.zoom(H,2048/N,order=3)+ (fbm(*np.meshgrid(np.arange(2048)/14.,np.arange(2048)/14.),4,91)-.5)*9*np.clip(nd.zoom(H,2048/N,order=1)/60,0,1);c=S/2048
gy,gx=np.gradient(H2,c);l=1/np.sqrt(gx*gx+gy*gy+1);sl=1-l;cur=gf(H2,5)-H2;cur2=gf(H2,18)-H2
snow=np.clip(.5+cur*.09+cur2*.035-sl*2.2+(H2/420)*.55,0,1);ao=np.clip(1-np.maximum(cur2,0)*.05-np.maximum(cur,0)*.09,.35,1)
Image.fromarray((np.stack([-gx*l*.5+.5,-gy*l*.5+.5,snow],2)*255).astype(np.uint8)).save('../tex/far_ns.png')
roc=np.clip(sl*5,0,1);v=fbm(*np.meshgrid(np.arange(2048)/90.,np.arange(2048)/90.),6,97)
Image.fromarray((np.stack([ao,roc,v],2)*255).astype(np.uint8)).save('../tex/far_ao.jpg',quality=92)
# ground height table for JS (groundY)
gx_=np.linspace(-40,40,321);gz=np.linspace(-30,24,217);a,b=np.meshgrid(gx_,gz);t=near_h(a,b);np.round(t*1000).astype(np.int16).tofile('../out/beach_h.bin')
print('ok',P.shape,H.max(),t.min(),t.max())
