# HDRI (CC0, polyhaven) -> soft "painted" sky strips 4096x1024: x = azimuth, y = elevation -4..90 deg (sqrt spaced). Sun is burnt down and re-added by the shader.
import sys,json,os,urllib.request;sys.path.insert(0,'py')
import numpy as np;from PIL import Image;from scipy.ndimage import uniform_filter as uf,map_coordinates as mc,gaussian_filter as gf
from skyread import rgbe
def get(u):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'set-builder/1.0'}),timeout=300).read()
N=dict(belfast='belfast_sunset_puresky',mackerel='evening_road_01_puresky',scatter='kloppenheim_06_puresky',overcast='overcast_soil_puresky',dusk='qwantani_dusk_2_puresky',cumulus='table_mountain_2_puresky',wisps='wasteland_clouds_puresky',veil='snow_field_puresky',stars='qwantani_moonrise_puresky')
def kuwahara(a,r):
    L=a.mean(2);best=None;s=2*r//2*1+1
    for dy in(-1,1):
        for dx in(-1,1):
            sh=(dy*(r//2+1),dx*(r//2+1));m=np.stack([np.roll(uf(a[...,c],r+1,mode='nearest'),sh,(0,1)) for c in range(3)],2);l=np.roll(uf(L,r+1,mode='nearest'),sh,(0,1));v=np.roll(uf(L*L,r+1,mode='nearest'),sh,(0,1))-l*l
            if best is None:best=(m,v)
            else:
                k=v<best[1];best=(np.where(k[...,None],m,best[0]),np.minimum(v,best[1]))
    return best[0]
info={}
for k,n in N.items():
    p=f'hdr4/{k}.hdr'
    if not os.path.exists(p):open(p,'wb').write(get(json.loads(get(f'https://api.polyhaven.com/files/{n}'))['hdri']['4k']['hdr']['url']))
    a=rgbe(p);h,w,_=a.shape;L=a.mean(2);u=L[:h//2+40];iy,ix=np.unravel_index(gf(u,6).argmax(),u.shape)
    el=np.linspace(1,0,1024)**2*94-4  # row 0 = zenith ; quadratic spacing gives detail near horizon
    yy=(90-el)/180*h-.5;Y,X=np.meshgrid(yy,np.arange(4096)*w/4096,indexing='ij');b=np.stack([mc(np.pad(a[...,c],((0,0),(4,4)),'wrap'),[Y,X+4],order=1) for c in range(3)],2)
    m=np.percentile(b.mean(2),60);b=b/m*.42;l=b.max(2,keepdims=True);b*=np.where(l>.7,.7+(1-np.exp(-(l-.7)/.9))*.9,l)/np.maximum(l,1e-6) # soft shoulder to 1.6
    e=np.stack([gf(b[...,c],(1,1.2),mode=('nearest','wrap')) for c in range(3)],2);b=.65*kuwahara(e,7)+.35*b
    Image.fromarray((np.clip(b/1.6,0,1)**.4545*255+.5).astype(np.uint8)).save(f'../tex/sky_{k}.jpg',quality=90)
    info[k]=dict(sunU=float(ix/w),sunEl=float(90-iy/h*180),mean=b.reshape(-1,3).mean(0).tolist());print(k,info[k],flush=True)
json.dump(info,open('../tex/skies.json','w'))
