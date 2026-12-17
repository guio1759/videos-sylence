import sys; sys.path.insert(0,"/home/claude/lobi")
import cast, wolf as WF, cairo, numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0,"/home/claude/videos-sylence/toolkit/common"); from fonts import F
W,H=1280,720
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
g=cairo.RadialGradient(900,300,50,900,300,900); g.add_color_stop_rgb(0,1,.55,.1); g.add_color_stop_rgb(.35,.75,.1,.05); g.add_color_stop_rgb(1,.12,0,.02); c.set_source(g); c.paint()
c.arc(930,260,230,0,6.3); c.set_source_rgba(1,.8,.35,.95); c.fill()
WF.head(c,930,330,1.25,mouth=.85,glow=1.0,t=0,snarl=1.0)
a=np.ndarray((H,W,4),np.uint8,s.get_data()); im=Image.fromarray(a[:,:,[2,1,0]].copy())
d=ImageDraw.Draw(im)
def tx(x,y,t,size,fill,stroke=12):
    d.text((x,y),t,font=F("anton",size),fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
tx(40,40,"NÃO",230,(255,255,255)); tx(40,300,"ABRA",230,(255,40,40))
tx(48,590,"É O SEU TIO?",72,(255,220,60),8)
im.save("/home/claude/lobi/thumb.jpg",quality=92); print("ok")
