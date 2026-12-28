# face check + comparison with the reference photos
from dm import *
import sys,math
from PIL import ImageOps
k=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else S+'af.png'
R='/home/claude/filme/story/ref/'
with Stage() as s:
    s.setup(k,"");f=lambda a,d,up=.07,w=560,h=660,**o:s.shot(1.55,w,h,f"(()=>{{const h=C['{k}'].J.head;return [[{math.sin(a)*d},h.y+{up},{math.cos(a)*d}],[0,h.y+.045,.02]]}})()",None,13,ext=.9,**o)
    I=[f(0,1.9),f(.45,1.9),f(-.62,1.9),f(1.5,1.9)]
    p=[Image.open(R+'ada_bennett.jpg').crop((318,82,488,282)),Image.open(R+'ada_vic.jpg').crop((140,92,302,282))]
    s.setup(k,"c.look([.9,1.3,1.6],{blend:.1})");g=f(.12,1.75,.02,key=[-2.4,1.6,2.4])
    s.setup(k,"c.look([1.6,1.35,1.2],{blend:.1})");g2=f(.35,1.8,-.10,key=[-1.6,3.2,1.8])
    P=[ImageOps.fit(p[0].convert('L').convert('RGB'),(560,660)),g.convert('L').convert('RGB'),ImageOps.fit(p[1].convert('L').convert('RGB'),(560,660)),g2.convert('L').convert('RGB')]
    sheet(I+P,4,out)
