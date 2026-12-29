import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageChops
m=Image.open('cut_isnet-general-use.png').convert('RGBA'); a=np.array(m).astype(int)
r,gg,b,al=[a[...,i] for i in range(4)]
Y,X=np.mgrid[:a.shape[0],:a.shape[1]]
cp=Image.new('L',(a.shape[1],a.shape[0]),0); ImageDraw.Draw(cp).polygon([(608,752),(660,697),(706,697),(729,714),(752,724),(774,718),(774,742),(640,756)],fill=255); cone=np.array(cp)>0
a[...,3]=np.where(cone,0,al); A=Image.fromarray(a.astype('uint8'),'RGBA')
A.putalpha(A.getchannel('A').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)))
A.save('flaco.png'); al=A.getchannel('A')
W,H=A.size
gr=ImageOps.autocontrast(A.convert('L').filter(ImageFilter.GaussianBlur(3)))
body=np.array(al)/255.
# brilho de borda (tecido) : perto da borda mais claro
d=np.array(al.filter(ImageFilter.GaussianBlur(26)))/255.
edge=np.clip((1-d)*1.9,0,1)*body
base=.16+.20*(np.array(gr)/255.)+.42*edge
S=3; B=Image.new('L',(W*S,H*S),0); D=ImageDraw.Draw(B)
def bone(p,q,w,k=1.55,v=235):
    p=np.array(p,float)*S;q=np.array(q,float)*S;w*=S;u=(q-p)/np.linalg.norm(q-p);n=np.array([-u[1],u[0]])
    L=np.linalg.norm(q-p); pts=[]; T=np.linspace(0,1,25)
    f=lambda t:w/2*(1+ (k-1)*(abs(2*t-1)**5))
    pts=[tuple(p+u*L*t+n*f(t)) for t in T]+[tuple(p+u*L*t-n*f(t)) for t in T[::-1]]
    D.polygon(pts,fill=v)
    for c in (p,q):
        for s in (-1,1):
            z=c+n*s*w*k*.27; R=w*k*.36; D.ellipse([z[0]-R,z[1]-R,z[0]+R,z[1]+R],fill=v)
    D.line([tuple(p+u*L*.12),tuple(q-u*L*.12)],fill=int(v*.72),width=int(w*.28))
def ell(c,rx,ry,v,w=None):
    x,y=[z*S for z in c]; bx=[x-rx*S,y-ry*S,x+rx*S,y+ry*S]
    D.ellipse(bx,fill=v) if w is None else D.ellipse(bx,outline=v,width=int(w*S))
# coluna e costelas
sp=[(415,300),(410,380),(405,460),(405,540),(410,620),(420,700)]
for i in range(16):
    t=i/15; k=t*5; j=min(4,int(k)); x=sp[j][0]+(sp[j+1][0]-sp[j][0])*(k-j); y=sp[j][1]+(sp[j+1][1]-sp[j][1])*(k-j)
    D.rounded_rectangle([(x-17)*S,(y-10)*S,(x+17)*S,(y+9)*S],5*S,fill=225)
for i in range(8):
    y=335+i*34; wx=95+22*np.sin((i+1)/9*3.14)
    for s in (-1,1):
        D.arc([(410+s*wx/2-wx/2-2)*S,(y-22)*S,(410+s*wx/2+wx/2+2)*S,(y+66)*S],180 if s<0 else 270,270 if s<0 else 360,fill=185,width=9*S)
        x=410+s*wx; D.arc([(x-14 if s>0 else x-2)*S-0,(y+5)*S,(x+2 if s>0 else x+14)*S,(y+66)*S],0 if s>0 else 90,90 if s>0 else 180,fill=150,width=7*S)
bone((390,312),(215,300),15); bone((430,308),(585,300),15) # clavículas
bone((180,330),(112,520),25); bone((108,530),(200,655),20); bone((120,522),(212,650),13)
bone((602,330),(612,520),25); bone((612,530),(705,645),20); bone((624,524),(718,636),13)
for c,o in (((215,672),(245,755)),((722,652),(800,690))):
    for f in range(4):
        dx=(f-1.5)*15; v=np.array(o)-np.array(c); n=np.array([-v[1],v[0]])/np.linalg.norm(v)
        D.line([((c[0]+n[0]*dx*.6)*S,(c[1]+n[1]*dx*.6)*S),((o[0]+n[0]*dx)*S,(o[1]+n[1]*dx)*S)],fill=205,width=8*S)
# bacia
ell((345,735),58,50,190); ell((505,735),58,50,190); ell((345,740),30,26,95); ell((505,740),30,26,95); D.rounded_rectangle([395*S,700*S,450*S,765*S],14*S,fill=205)
bone((330,790),(462,1065),36); bone((478,1095),(772,1490),30); bone((500,1100),(795,1478),12); bone((790,1510),(872,1585),24)
B2=B.copy()
bone((528,775),(508,955),40,1.5,255); bone((505,990),(478,1255),33,1.5,255); bone((530,1000),(502,1250),13,1.4,235); ell((507,970),22,18,255); bone((478,1290),(436,1385),26,1.4,255)
sm=lambda im:np.array(im.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6)))/255.
bn=sm(B)
# cabeça: contorno de crânio simples
K=Image.new('L',(W*S,H*S),0); D=ImageDraw.Draw(K); ell((338,130),88,92,150); ell((338,130),74,78,40); D.arc([275*S,170*S,430*S,318*S],20,165,fill=165,width=17*S)
for i in range(4): D.rounded_rectangle([(405-14)*S,(232+i*19)*S,(405+16)*S,(246+i*19)*S],5*S,fill=205)
bn=np.maximum(bn,sm(K)); v=base+.62*bn*body; hd=np.exp(-(((X-350)/95.)**2+((Y-160)/115.)**2)**2); v=v+.16*hd*body
v=np.clip(v,0,1)
c0=np.array([4,20,38]);c1=np.array([40,150,215]);c2=np.array([225,248,255])
t=v[...,None]; col=np.where(t<.5,c0+(c1-c0)*t*2,c1+(c2-c1)*(t-.5)*2)
o=np.dstack([col,np.array(al)*.96]).astype('uint8'); Image.fromarray(o,'RGBA').save('raiox.png')
# máscara da perna esquerda pra destacar em vermelho/verde
M=Image.new('L',(W,H),0); q=ImageDraw.Draw(M); q.polygon([(440,870),(610,860),(600,930),(575,1100),(548,1180),(535,1240),(602,1262),(602,1310),(560,1350),(470,1415),(400,1410),(405,1330),(432,1280),(440,1130),(455,1040)],fill=255)
L=np.array(M.filter(ImageFilter.GaussianBlur(5)))/255.*body
np.save('perna.npy',L); 
def hl(mask,name,cor):
    z=np.dstack([np.ones((H,W,3))*cor,mask*255*np.clip(v*1.25,.25,1)]).astype('uint8'); Image.fromarray(z,'RGBA').save(name)
hl(L,'esq.png',[43,255,136])
q2=Image.new('L',(W,H),0); ImageDraw.Draw(q2).polygon([(230,20),(440,20),(465,190),(440,280),(400,335),(340,330),(230,190)],fill=255); hl(np.array(q2.filter(ImageFilter.GaussianBlur(5)))/255.*body,'cab.png',[255,214,10])
q3=Image.new('L',(W,H),0); ImageDraw.Draw(q3).polygon([(390,1060),(440,1050),(450,1110),(545,1180),(590,1090),(700,1310),(830,1470),(900,1560),(900,1610),(790,1610),(630,1370),(600,1330),(605,1262),(540,1235)],fill=255); hl(np.array(q3.filter(ImageFilter.GaussianBlur(4)))/255.*body,'dir.png',[255,90,90])
S2=Image.new('RGB',(2000,1100),(6,14,24)); 
for i,f in enumerate(['flaco.png','raiox.png','raiox.png']):
    z=Image.open(f)
    if i==2:
        for e in ('esq','cab','dir'): z=Image.alpha_composite(z,Image.open(e+'.png'))
    z.thumbnail((660,1090)); S2.paste(z,(660*i,0),z)
S2.save('/tmp/s.jpg')
