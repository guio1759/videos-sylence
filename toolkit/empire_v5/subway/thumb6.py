"""thumb Subway: foto real do sanduiche recortada (Commons) + letra de placa. python3 thumb6.py A|B out"""
import sys,cv2,numpy as np,skia
from sub import *
import act
v,out=sys.argv[1:3]; W,H=1280,720
im=cv2.imread('fotos/p2.jpg'); h0,w0=im.shape[:2]
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); m=np.full((h0,w0),cv2.GC_PR_BGD,np.uint8); m[(hsv[...,1]>60)]=cv2.GC_PR_FGD; m[(hsv[...,1]>95)]=cv2.GC_FGD; m[(hsv[...,1]<16)&(hsv[...,2]>200)]=cv2.GC_BGD; m[:30]=cv2.GC_BGD; m[-50:]=cv2.GC_BGD; m[:,:40]=cv2.GC_BGD
cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); a=np.where((m==1)|(m==3),255,0).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats(a); a=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((15,15))); ff=a.copy(); ff=cv2.copyMakeBorder(ff,1,1,1,0,cv2.BORDER_CONSTANT,value=0); c,_=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); a[:]=0; cv2.drawContours(a,c,-1,255,-1); a=cv2.erode(a,np.ones((3,3)),iterations=2); a=cv2.GaussianBlur(a,(0,0),1.6)
f=im.astype(np.float32)/255; hv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); hv[...,1]=np.clip(hv[...,1]*1.55,0,1); hv[...,2]=np.clip((hv[...,2]-.10)*1.10,0,1); f=cv2.cvtColor(hv,cv2.COLOR_HSV2BGR); f=f*np.array([.80,.97,1.08]); f=np.clip(f,0,1)
bl=cv2.GaussianBlur(f,(0,0),3); f=np.clip(f+(f-bl)*.7,0,1); rgba=np.dstack([(f[...,::-1]*255).astype(np.uint8),a]); rgba=np.ascontiguousarray(rgba); S=skia.Image.fromarray(rgba,skia.kRGBA_8888_ColorType) 
sf=skia.Surface(W,H); g=G(sf.getCanvas(),W,H)
g.grad(0,0,W,H,(10,120,80),(2,44,36)); rays(g,860,430,(170,240,110),.17,0,18); g.glow(860,420,620,(230,255,150),.6)
k=.98; X,Y=235,50
def ph(dx,dy,p): g.c.save(); g.c.translate(X+dx,Y+dy); g.c.rotate(-4); g.c.scale(k,k); g.c.drawImage(S,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell()),p); g.c.restore()
q=skia.Paint(); q.setImageFilter(skia.ImageFilters.DropShadow(0,26,26,26,skia.Color(0,20,10,200))); ph(0,0,q)
def ex(s,x,y,z,c0,c1,rot=0,an='l'):
    with g.at(x,y,rot):
        for d in range(16,0,-1): g.text(s,d*.7,d*.9,z,(60,8,10),'bu',an,st=9,sc=(60,8,10))
        g.text(s,0,0,z,c0,'bu',an,st=9,sc=(24,6,8)); ft=FT('bu',z); w=ft.measureText(s); p=g.p(WHITE,1,sh=skia.GradientShader.MakeLinear([skia.Point(0,-z*.4),skia.Point(0,z*.4)],[C(c0),C(c1)])); g.c.drawString(s,0 if an=='l' else -w/2,z*.36,ft,p)
Y0=(255,236,80);Y1=(255,150,20)
if v=='A': ex('NEVER',48,125,172,WHITE,(255,232,200),-3); ex('AGAIN.',48,600,168,Y0,Y1,-3)
else: ex('SAME $5.',44,115,158,WHITE,(255,232,200),-3); ex('HALF.',44,598,190,Y0,Y1,-3)
with g.at(1000,560,6):
    w=430; h=200; pts=[(-w/2-h*.35,0),(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
    g.poly([(p+8,q_+14) for p,q_ in pts],(0,0,0),.5,blur=8); g.poly(pts,WHITE,1,16); g.poly(pts,SUN); g.circ(-w/2-8,0,13,FOREST)
    g.text('12"',-108,0,104,INK,'d'); g.line(-196,40,-24,-40,(225,20,30),14); g.text('6"',98,0,148,(215,20,30),'d')
act.finish(g,1); arr=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType); from PIL import Image; Image.fromarray(arr[...,:3]).save(out,quality=92)
