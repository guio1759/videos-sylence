"""Textures of the Sundowner sets: teakdeck, varnish, steel (warship plating), ashlar (harbour wall), houses (Ramsgate fronts). _n = normal xy + roughness in blue. python3 src/yacht_tex.py"""
import numpy as np,os
from PIL import Image,ImageDraw,ImageFilter
D=os.path.dirname(os.path.abspath(__file__))+'/../tex/';R=np.random.default_rng(1940)
def fbm(h,w,fy,fx,o=5,seed=0):
    r=np.random.default_rng(seed);a=np.zeros((h,w));k=1.;s=0
    for i in range(o):
        ny,nx=max(1,int(fy*2**i)),max(1,int(fx*2**i));ny,nx=min(ny,h),min(nx,w);g=r.random((ny,nx));g=np.pad(g,((0,1),(0,1)),mode='wrap')
        y=np.linspace(0,ny,h,endpoint=False);x=np.linspace(0,nx,w,endpoint=False);yi=y.astype(int);xi=x.astype(int);yf=(y-yi)[:,None];xf=(x-xi)[None];yf=yf*yf*(3-2*yf);xf=xf*xf*(3-2*xf)
        a+=k*((g[yi][:,xi]*(1-xf)+g[yi][:,xi+1]*xf)*(1-yf)+(g[yi+1][:,xi]*(1-xf)+g[yi+1][:,xi+1]*xf)*yf);s+=k;k*=.55
    return a/s
def save(n,c,h,ro,k=2.):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;l=np.sqrt(dx*dx+dy*dy+1)
    Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save(D+n+'_c.jpg',quality=91);Image.fromarray((np.clip(np.stack([-dx/l*.5+.5,dy/l*.5+.5,ro],-1),0,1)*255).astype('uint8')).save(D+n+'_n.jpg',quality=92)
def teak(N=1024,P=12):
    v,u=np.mgrid[0:N,0:N]/N;p=(u*P).astype(int);f=u*P-p;c=np.zeros((N,N,3));h=np.zeros((N,N));ro=np.zeros((N,N))
    g1=fbm(N,N,3,120,3,1);g2=fbm(N,N,8,300,2,2);g3=fbm(N,N,4,5,4,3)
    tone=R.random((P,3));butt=R.random(P)
    seg=((v-butt[p])%1.<.52).astype(int);t=tone[p,seg]
    base=np.array([.56,.40,.25]);alt=np.array([.66,.52,.36])
    m=np.clip(t*.75+(g3-.5)*.5,0,1)[...,None];c=base*(1-m)+alt*m;c=c*(.80+.42*g1[...,None])*(.93+.14*g2[...,None])
    d=np.minimum(f,1-f)/P*N;ca=np.clip(1-(d-1.7)/1.3,0,1)
    dv=np.minimum(np.abs(((v-butt[p])%1)-.0),np.abs(((v-butt[p])%1)-.52));dv=np.minimum(dv,1-((v-butt[p])%1))*N;cb=np.clip(1-(dv-1.)/1.,0,1)*(1-ca);k=np.maximum(ca,cb)
    c=c*(1-k[...,None])+np.array([.035,.032,.030])*k[...,None];h=(g1*.5+g2*.35)*.5-k*.55;ro=.62+.2*g1-.25*k
    # bungs
    im=Image.fromarray((c*255).clip(0,255).astype('uint8'));dr=ImageDraw.Draw(im)
    for i in range(P):
        for b in(butt[i],butt[i]+.52):
            for s in(-.03,.03):
                y=((b+s)%1)*N;x=(i+.5)/P*N;dr.ellipse((x-6,y-6,x+6,y+6),fill=(92,62,38))
    save('teakdeck',np.asarray(im)/255.,h,ro,2.2)
def varnish(N=1024):
    g=fbm(N,N,60,2,4,5);w=fbm(N,N,4,1,3,6);v=np.mgrid[0:N,0:N][0]/N;ring=.5+.5*np.sin((v*22+w*2.6)*6.283);f=fbm(N,N,380,5,2,7)
    m=(ring*.28+g*.72)[...,None];c=np.array([.30,.125,.045])*(1-m)+np.array([.62,.32,.13])*m;c*=(.82+.36*f[...,None]);save('varnish',c,f*.25+ring*.03,.16+.12*f,.8)
def steel(N=1024):
    c=np.ones((N,N,3))*.80;n=fbm(N,N,6,6,5,8);s=fbm(N,N,3,60,4,9);h=np.zeros((N,N));v,u=np.mgrid[0:N,0:N]/N
    row=(v*2).astype(int);uu=(u+row*.5)%1
    seam=np.exp(-((np.minimum(uu,1-uu)*N/2.2)**2));vv=(v*2)%1;lap=np.clip(1-np.abs(vv-.0)*N/2/3,0,1);h=-seam*.6+np.where(vv<.06,.5,0)
    c*=(.86+.24*n[...,None]);c*=(1-.22*seam[...,None]);c*=1-.25*lap[...,None]
    im=np.zeros((N,N));ii=Image.new('L',(N,N));dr=ImageDraw.Draw(ii)
    for r in range(2):
        for q in(.012,.045):
            for x in np.arange(0,N,18):y=(r*.5+q)*N;dr.ellipse((x-3,y-3,x+3,y+3),fill=255)
        for y in np.arange(0,N//2,18):
            for q in(-.014,.014):x=((-r*.5+q)%1)*N;dr.ellipse((x-3,y+r*N/2-3,x+3,y+r*N/2+3),fill=255)
    rv=np.asarray(ii.filter(ImageFilter.GaussianBlur(1)))/255.;h+=rv*.8;c*=(1-.12*rv[...,None])
    st=np.clip((s-.60)*4,0,1)*np.clip(1-vv*1.35,0,1)*np.clip((fbm(N,N,4,7,3,10)-.47)*6,0,1);c=c*(1-st[...,None]*.7)+np.array([.36,.20,.12])*st[...,None]*.7
    save('steel',c,h+fbm(N,N,3,3,3,12)*2.2,.52+.25*n+.2*st,1.2)
def ashlar(N=1024,rows=8):
    v,u=np.mgrid[0:N,0:N]/N;r=(v*rows).astype(int);off=R.random(rows);cnt=R.integers(3,5,rows);x=(u+off[r])*cnt[r];b=x.astype(int)%cnt[r];fx=(x%1)/cnt[r]*N;wx=N/cnt[r];fy=((v*rows)%1)*N/rows
    n=fbm(N,N,12,12,5,13);d=np.minimum(np.minimum(fx,wx-fx),np.minimum(fy,N/rows-fy))+ (n-.5)*10;j=np.clip(1-(d-2.5)/4,0,1);tn=R.random((rows,6))[r,b];w=fbm(N,N,3,3,4,14)
    c=np.array([.62,.55,.44])*(.84+.22*tn[...,None])*(.72+.50*n[...,None])*(.75+.45*w[...,None]);c=c*(1-j[...,None]*.6);save('ashlar',c,n*3.0+tn*.6-j*2.2,.80+.15*n,1.6)
def houses(W=2048,H=1024):
    im=Image.new('RGB',(W,H),(230,220,200));em=Image.new('L',(W,H),170);d=ImageDraw.Draw(im);e=ImageDraw.Draw(em);r=np.random.default_rng(5);cols=[(226,214,190),(206,186,150),(168,104,78),(236,228,210),(190,150,112),(150,92,72),(232,216,180),(214,200,176)]
    w=W//8
    for i in range(8):
        x=i*w;c=cols[i];d.rectangle((x,0,x+w,H),fill=c);fl=5
        for f in range(fl):
            y=60+f*(H-60)//fl;hh=(H-60)//fl;n=2 if i%3==0 else 3
            d.rectangle((x,y-6,x+w,y),fill=tuple(int(q*.82) for q in c))
            for k in range(n):
                ww=int(w/n*.44);cx=x+int((k+.5)*w/n);t=y+int(hh*(.20 if f<4 else .15));b=y+int(hh*.82)
                if f==4 and k==n-1:b=H;col=[(40,60,52),(70,34,30),(36,42,62)][i%3]
                else:col=(46,54,64)
                d.rectangle((cx-ww//2-7,t-9,cx+ww//2+7,b+7),fill=tuple(min(255,int(q*1.12+8)) for q in c));lit=r.random()<.3;d.rectangle((cx-ww//2,t,cx+ww//2,b),fill=(236,190,120) if lit and f<4 else col);e.rectangle((cx-ww//2,t,cx+ww//2,b),fill=30);d.line((cx,t,cx,b),fill=(235,232,222),width=5);d.line((cx-ww//2,(t+b)//2,cx+ww//2,(t+b)//2),fill=(235,232,222),width=5)
            if f==1 and i%2:d.rectangle((x+12,y+int(hh*.86),x+w-12,y+int(hh*.90)),fill=(60,62,66));[d.line((q,y+int(hh*.70),q,y+int(hh*.88)),fill=(60,62,66),width=3) for q in range(x+14,x+w-12,12)]
        d.rectangle((x,0,x+w,34),fill=tuple(int(q*.9) for q in c));d.rectangle((x-2,0,x+2,H),fill=tuple(int(q*.6) for q in c))
    a=np.asarray(im)/255.;a=a*(.82+.3*fbm(H,W,6,12,4,17)[...,None]);n=np.asarray(em)/255.
    Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(D+'houses_c.jpg',quality=90);Image.fromarray(np.stack([np.full((H,W),128),np.full((H,W),128),n*255],-1).astype('uint8')).save(D+'houses_n.jpg',quality=90)
import sys;[globals()[k]() for k in(sys.argv[1:] or ['teak','varnish','steel','ashlar','houses'])]
