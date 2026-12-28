import math
from dm import *
import sys
with Stage() as s:
    I=[];L=[]
    for q in sys.argv[2:]:
        k,_,js=q.partition(':');s.setup(k,js or '');H="(()=>{const h=C['%s'].J;return [[%f,h.eyeL.y+.02,%f],[0,h.eyeL.y-.01,.02]]})()"
        for a in(.0,.6):I.append(s.shot(1.6,480,560,H%(k,1.9*math.sin(a),1.9*math.cos(a)),None,14 if not k.startswith('ben') else 11,ext=.9,noao=1));L.append(k)
    sheet(I,8,sys.argv[1],L)
