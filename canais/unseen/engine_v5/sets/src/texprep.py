# tileable library (CC0 polyhaven) -> ../tex/<short>_{c,n}.jpg ; n = normal.xy + roughness in blue
import numpy as np;from PIL import Image
D='tex/';O='../tex/'
def im(p,s,m='RGB'):return np.asarray(Image.open(p).convert(m).resize((s,s),Image.LANCZOS)).astype(np.float32)/255
def lum(a):return (a@np.array([.3,.59,.11]))[...,None]
def go(src,dst,s=1024,sat=1,gain=1,con=1,tint=(1,1,1),flat=0,rgain=1):
    a=im(D+src+'_diff.jpg',s);m=a.reshape(-1,3).mean(0);
    if flat:
        from scipy.ndimage import gaussian_filter as gf
        low=np.stack([gf(a[...,c],s*.12,mode='wrap') for c in range(3)],2);a=a/np.maximum(low,.02)*(low*(1-flat)+m*flat)
    a=lum(a)*(1-sat)+a*sat;m=a.reshape(-1,3).mean(0);a=((a-m)*con+m)*gain*np.array(tint);Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(O+dst+'_c.jpg',quality=88)
    n=im(D+src+'_nor.jpg',s);r=im(D+src+'_arm.jpg',s);n[...,2]=np.clip(r[...,1]*rgain,0,1);Image.fromarray((n*255).astype(np.uint8)).save(O+dst+'_n.jpg',quality=90)
go('snow_02','snow',1024,.3,1.05,.35,flat=1);go('ganges_river_pebbles','shingle',2048,.5,.86,1.0,(1,.98,.97),.6);go('brown_mud_rocks_01','dirt',1024,.7,.95);go('withered_grass','grass',1024,.8,.62,1.1)
go('rough_wood','wood',1024,.55,1.25,1.1,flat=.7);go('weathered_planks','plank',1024,.7,1.6);go('wood_table_worn','table',2048,.55,1.25,.8);go('white_planks_clean','paint',1024,.4,1.25,1.2);go('raw_plank_wall','pine',1024,.8,.95)
go('hessian_230','weave',1024,.25,1.5,.6,flat=1);go('rough_linen','linen',1024,0,1.35,1.5);go('rusty_metal_04','iron',1024,.5,1.25,.8);go('metal_plate_02','plate',1024,.25,4.2,.7,flat=.8);go('brown_leather','leather',1024,.35,3.6);go('curly_teddy_natural','fleece',1024,.7,1.0,1.2)
go('rock_boulder_dry','rock',1024,.4,.8);go('muddy_tracks','mud',1024,.55,1.1,1.3);go('wood_table_large','boards',1024,.7,1.0);go('wood_peeling_paint_weathered','peel',1024,.5,1)
# tileable water normal + noise atlas
s=512;r=np.random.RandomState(4);f=np.fft.fftfreq(s)*s;X,Y=np.meshgrid(f,f);k=np.hypot(X,Y)+1e-6
def spec(p,lo,hi,seed):
    r=np.random.RandomState(seed);a=(r.randn(s,s)+1j*r.randn(s,s))*k**-p*(k>lo)*(k<hi);h=np.fft.ifft2(a).real;return (h-h.mean())/h.std()
h=spec(1.9,3,120,1);gy=np.roll(h,-1,0)-np.roll(h,1,0);gx=np.roll(h,-1,1)-np.roll(h,1,1);q=.35/np.std(gx);
Image.fromarray(np.clip(np.stack([gx*q*.5+.5,gy*q*.5+.5,h*.16+.5],2)*255,0,255).astype(np.uint8)).save(O+'water_n.png')
Image.fromarray(np.clip(np.stack([spec(1.7,1,60,5)*.16+.5,spec(1.2,4,200,6)*.16+.5,spec(1.5,2,90,7)*.16+.5],2)*255,0,255).astype(np.uint8)).save(O+'noise.png')
