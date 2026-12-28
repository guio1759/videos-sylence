import sys;sys.path.insert(0,'py');import numpy as np;from PIL import Image,ImageDraw,ImageFilter;from scipy.ndimage import gaussian_filter as gf
s=2048;r=np.random.RandomState(3)
def fb(sc,seed,ax=(1,1)):
    q=np.random.RandomState(seed);o=np.zeros((s,s));a=1
    for k in range(5):
        n=q.rand(s,s);g=gf(n,(sc*ax[0]/2**k,sc*ax[1]/2**k),mode='wrap');g=(g-g.mean())/g.std();o+=a*g;a*=.55
    return o/o.std()
base=np.ones((s,s,3))*np.array([.80,.758,.675]);l=fb(160,1);m=fb(40,2);base*=(1+.045*l+.03*m)[...,None]
# water marks: rings along contour lines of a noise
w=fb(120,5);ring=(np.exp(-((np.abs(w-1.35))/.05)**2)+.0*w)*np.clip(fb(60,21)+.3,0,1);st=np.clip((w-1.35)*4,0,1);base*=1-(.10*ring+.07*st)[...,None]*np.array([.7,.95,1.3])
mil=np.clip(fb(9,7)-1.75,0,1)*np.clip(fb(110,8)+.2,0,1.2);base*=1-.28*mil[...,None]
# yarn slubs + faint cloth-width seams handled in geometry
sl=fb(6,9,(.12,5))*.5+fb(6,10,(5,.12))*.5;base*=(1+.02*sl)[...,None]
Image.fromarray((np.clip(base,0,1)*255).astype(np.uint8)).save('../tex/canvas_c.jpg',quality=90)
h=fb(70,11,(1.4,.8))*1.0+fb(22,12,(1.8,.6))*.22;gy,gx=np.gradient(h);k=.085/np.std(gx);Image.fromarray(np.clip(np.stack([-gx*k*.5+.5,gy*k*.5+.5,np.full((s,s),.92)],2)*255,0,255).astype(np.uint8)).save('../tex/canvas_n.jpg',quality=92)
