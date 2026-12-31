# Texture-space painting: rasterise attributes, noise, dilate.
import numpy as np
from scipy import ndimage as ni
def ss(a,b,x):
    t=np.clip((x-a)/(b-a+1e-12),0,1);return t*t*(3-2*t)
def raster(uv,tri,n,attrs):
    """uv (N,2) y-up; returns mask, list of float32 maps (n,n,c)"""
    P=np.c_[uv[:,0]*n-.5,(1-uv[:,1])*n-.5];tid=np.full((n,n),-1,np.int32);B=np.zeros((n,n,3),np.float32)
    for k,t in enumerate(tri):
        a,b,c=P[t];x0,x1=max(0,int(min(a[0],b[0],c[0]))),min(n-1,int(max(a[0],b[0],c[0]))+1);y0,y1=max(0,int(min(a[1],b[1],c[1]))),min(n-1,int(max(a[1],b[1],c[1]))+1)
        d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-12 or x1<x0 or y1<y0:continue
        X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));u=((b[1]-c[1])*(X-c[0])+(c[0]-b[0])*(Y-c[1]))/d;v=((c[1]-a[1])*(X-c[0])+(a[0]-c[0])*(Y-c[1]))/d;w=1-u-v
        m=(u>-.001)&(v>-.001)&(w>-.001)
        if m.any():tid[Y[m],X[m]]=k;B[Y[m],X[m]]=np.stack([u[m],v[m],w[m]],1)
    ok=tid>=0;ix=ni.distance_transform_edt(~ok,return_distances=False,return_indices=True)
    tid=tid[ix[0],ix[1]];B=B[ix[0],ix[1]];T=tri[tid];o=[]
    for a in attrs:
        a=np.asarray(a,np.float32);a=a[:,None] if a.ndim==1 else a
        o.append(a[T[...,0]]*B[...,:1]+a[T[...,1]]*B[...,1:2]+a[T[...,2]]*B[...,2:])
    return ok,o
def _h(i,j,k,s):
    n=(i*73856093)^(j*19349663)^(k*83492791)^(s*2654435761);n=(n^(n>>13))*1274126177&0x7fffffff;return ((n^(n>>16))&0xffff).astype(np.float32)/65535
def noise(P,f,s=0):
    if P.ndim==3 and P.shape[0]>300:return np.concatenate([noise(P[i:i+256],f,s) for i in range(0,P.shape[0],256)]) # memory: 2048 px maps in slabs
    Q=(P*f).astype(np.float32)+1000.;I=np.floor(Q).astype(np.int64);u=Q-I;u=u*u*(3-2*u);r=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):
                r=r+_h(I[...,0]+a,I[...,1]+b,I[...,2]+c,s)*(u[...,0] if a else 1-u[...,0])*(u[...,1] if b else 1-u[...,1])*(u[...,2] if c else 1-u[...,2])
    return r
def fbm(P,f,o=4,s=0):
    r=0;a=.5
    for i in range(o):q=noise(P,f*2.03**i,s+i*7).astype(np.float32);q*=a;r=r+q;a*=.5
    return r/(1-.5**o)
def normal_from_height(H,strength):
    gx=ni.sobel(H,1)/8;gy=ni.sobel(H,0)/8;n=np.stack([-gx*strength,gy*strength,np.ones_like(H)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return np.clip(n*127.5+127.5,0,255).astype(np.uint8)
def lin(c):# sRGB hex/tuple 0..1
    if isinstance(c,int):c=((c>>16)/255,((c>>8)&255)/255,(c&255)/255)
    return np.array(c,np.float32)
