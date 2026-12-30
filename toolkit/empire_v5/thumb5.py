"""thumb: foto real da lata (Tom Coates, CC BY 2.0) + texto retro. python3 thumb5.py A|B saida"""
import sys,skia
from act import *
import act
v,out=sys.argv[1:3]; W,H=1280,720; sf=skia.Surface(W,H); g=G(sf.getCanvas(),W,H)
SK=skia.Typeface.MakeFromFile('/home/claude/videos-sylence/assets/fonts/v3/Shrikhand-Regular.ttf'); act._tf['k']=SK
g.grad(0,0,W,H,(0,150,170),(0,52,86)); rays(g,930,380,(120,240,230),.20,0,18); g.glow(930,360,470,(190,255,240),.65)
im=photo('can1'); k=1280/1115
P=[(176,175),(210,140),(300,112),(420,105),(430,75),(520,62),(605,76),(655,120),(870,135),(950,160),(973,200),(966,240),(1005,310),(1048,400),(1050,520),(1040,900),(1022,1300),(1005,1700),(995,1790),(940,1850),(890,1920),(780,1955),(620,1968),(450,1960),(300,1930),(225,1880),(190,1850),(140,1790),(112,1650),(104,1300),(96,900),(92,440),(110,390),(160,290),(186,225)]
s=.50/k*0+ .355; 
def canph(x,y,sc,rot):
    with g.at(x,y,rot,sc):
        q=skia.Path(); pts=[((a*k-655),(b*k-1165)) for a,b in P]; n=len(pts); q.moveTo((pts[0][0]+pts[-1][0])/2,(pts[0][1]+pts[-1][1])/2); [q.quadTo(*pts[i],(pts[i][0]+pts[(i+1)%n][0])/2,(pts[i][1]+pts[(i+1)%n][1])/2) for i in range(n)]; q.close()
        g.c.drawPath(q,g.p((0,10,20),.55,blur=40)); g.c.drawPath(q,g.p(WHITE,1,34))
        g.c.save(); g.c.clipPath(q,True); pa=skia.Paint(AntiAlias=True); m=skia.ColorFilters.Matrix([1.18,0,0,0,-.05,0,1.05,0,0,-.05,0,0,1.05,0,-.05,0,0,0,1,0]); pa.setColorFilter(m); g.c.drawImage(im,-655,-1165,skia.SamplingOptions(skia.CubicResampler.Mitchell()),pa); g.c.restore()
canph(1010,366,.305,9)
def big(s,x,y,z,c0,c1,rot=-4):
    with g.at(x,y,rot):
        for d in range(16,0,-1): g.text(s,d*.8,d*.9,z,(80,6,14),'k','m',st=9,sc=(80,6,14))
        g.text(s,0,0,z,c0,'k','m',st=9,sc=(40,2,8)); f=FT('k',z); w=f.measureText(s); p=g.p(WHITE,1,sh=skia.GradientShader.MakeLinear([skia.Point(0,-z*.45),skia.Point(0,z*.45)],[C(c0),C(c1)])); g.c.drawString(s,-w/2,z*.36,f,p)
if v=='A': big('Who got',350,160,142,WHITE,(255,236,200)); big('the $3?',385,345,172,(255,238,90),(255,150,20))
else: big('Not',250,165,170,WHITE,(255,236,200)); big('the can.',360,345,180,(255,238,90),(255,150,20))
def ptag(x,y,s,z,rot,col,tc,x_=False):
    w=FT('k',z).measureText(s)+z*.9; h=z*1.45
    with g.at(x,y,rot):
        pts=[(-w/2-h*.35,0),(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]; g.poly([(a+8,b+12) for a,b in pts],(0,0,0),.4,blur=6); g.poly(pts,WHITE,1,14); g.poly(pts,col); g.circ(-w/2,0,h*.1,(0,60,80)); g.text(s,z*.15,0,z,tc,'k')
        if x_: g.line(-w*.42,h*.36,w*.44,-h*.36,(220,20,30),16)
ptag(215,565,'$4',110,-6,(255,255,255),INK,True); ptag(560,560,'$7',150,4,(226,28,38),WHITE)
g.rect(0,0,W,H,(0,0,0),0,.0); act.finish(g,1)
a=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType); from PIL import Image; Image.fromarray(a[...,:3]).save(out,quality=93)
