import numpy as np,paint as pt
def eyeball(R,iris=.50,n=22,m=24):
    """sphere, +z = gaze, slight corneal bulge; uv planar on front hemisphere"""
    th=np.r_[np.linspace(0,.62,7),np.linspace(.78,np.pi*.58,5)];P=[];UV=[]
    for t in th:
        for j in range(m+1):
            a=2*np.pi*j/m;r=R*(1+.055*np.exp(-(t/.42)**4));P.append([r*np.sin(t)*np.cos(a),r*np.sin(t)*np.sin(a),r*np.cos(t)]);q=t/(np.pi*.62)*.5;UV.append([.5+q*np.cos(a),.5+q*np.sin(a)])
    P=np.array(P);q=[]
    for i in range(len(th)-1):
        for j in range(m):a=i*(m+1)+j;q+=[(a,a+m+1,a+m+2),(a,a+m+2,a+1)]
    N=P/np.linalg.norm(P,axis=1,keepdims=True);return P,N,np.array(UV),np.array(q)
def iris_tex(c,n=1024,size=.50):
    """uv radius .5 = 111.6deg"""
    y,x=np.mgrid[0:n,0:n];x=(x+.5)/n-.5;y=.5-(y+.5)/n;r=np.hypot(x,y);a=np.arctan2(y,x);t=r/.5*np.pi*.62;ir=np.arcsin(size);q=t/ir
    P=np.stack([np.cos(a)*3,np.sin(a)*3,q*.35],-1);f=pt.fbm(P,5,4,3);f2=pt.fbm(np.stack([np.cos(a)*9,np.sin(a)*9,q*.8],-1),3,3,8);col=pt.lin(c)
    im=np.ones((n,n,3))*np.array([.93,.90,.87]);v=pt.fbm(np.stack([x*30,y*30,x*0],-1),1.3,4,12);vein=pt.ss(.035,.0,np.abs(v-.5))*pt.ss(1.5,3.2,q);im=im*(1-.30*vein[...,None]*np.array([.2,1,1]));im*=(1-.32*pt.ss(1.3,3.6,q)[...,None]*np.array([.35,1,1]))
    I=col*(.62+.75*f)[...,None]*(.75+.6*f2)[...,None];I=I*(1+.30*pt.ss(.62,.36,q)[...,None]*np.array([1.25,1.0,.55])*(.5+f)[...,None]);I*=(1+.42*pt.ss(.25,-.8,np.sin(a))*pt.ss(1,.5,q))[...,None];I*=(1-.80*pt.ss(.74,1.0,q))[...,None]
    e=pt.ss(1.045,.955,q)[...,None];im=im*(1-e)+I*e;p=pt.ss(.445,.40,q+.02*(f-.5))[...,None];im=im*(1-p)+np.array([.012,.01,.012])*p
    return np.clip(im*255,0,255).astype(np.uint8)
