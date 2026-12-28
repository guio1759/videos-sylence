from kit import *
RUST='iron|7d7470|.55|.6|.8||.35'
def circ(r,n=40,c=(0,0,0),ax='y',a0=0,a1=2*np.pi):
    a=np.linspace(a0,a1,n+1);q=np.c_[np.sin(a)*r,np.zeros(n+1),np.cos(a)*r]
    if ax=='z':q=np.c_[np.sin(a)*r,np.cos(a)*r,np.zeros(n+1)]
    if ax=='x':q=np.c_[np.zeros(n+1),np.sin(a)*r,np.cos(a)*r]
    return q+np.array(c)
def ring(r,w,mat,c=(0,0,0),ax='y',n=32,s=6,**k):return rod(circ(r,n,c,ax),w,mat,s,caps=False,**k)
