# suede (hide nap) and down (soft plumage) tiles
import numpy as np;from PIL import Image;from scipy.ndimage import gaussian_filter as gf
s=512
def fb(sc,seed,ax=(1,1)):
    q=np.random.RandomState(seed);o=np.zeros((s,s));a=1
    for k in range(4):g=gf(q.rand(s,s),(sc*ax[0]/2**k,sc*ax[1]/2**k),mode='wrap');o+=a*(g-g.mean())/g.std();a*=.6
    return o/o.std()
def out(n,h,c,k,r,col):
    gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2;gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2;q=k/np.std(gx);Image.fromarray(np.clip(np.stack([-gx*q*.5+.5,gy*q*.5+.5,np.full((s,s),r)],2)*255,0,255).astype(np.uint8)).save(f'../tex/{n}_n.jpg',quality=92);Image.fromarray(np.clip((np.array(col)*(1+c[...,None]))*255,0,255).astype(np.uint8)).save(f'../tex/{n}_c.jpg',quality=90)
fine=fb(1.6,1);mid=fb(14,2);big=fb(60,3);out('suede',fine*.6+fb(5,4)*.9,.030*fine+.045*mid+.05*big,.16,.93,(.80,.775,.74))
f=fb(3,5,(3.2,.45));out('down',f*.7+fb(9,6,(2,.8)),.014*f+.02*fb(30,7),.12,.94,(.90,.895,.88))
