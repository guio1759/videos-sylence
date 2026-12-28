from dm import *
import math
with Stage() as s:
    I=[]
    for k in('ducat','mary','muirhead'):
        s.setup(k,"c.look([0,1.5,30])")
        for a in(0,.75,1.571,math.pi):I.append(s.shot(1.6,520,840,[math.sin(a)*4.3,1.12,math.cos(a)*4.3],[0,.86,0],24.5,key=[math.sin(a+.6)*3,2.9,math.cos(a+.6)*3]))
    sheet(I,4,'turnaround.jpg')
    I=[];L=[]
    for k,e in(('ducat','neutral'),('mary','worried'),('muirhead','sad'),('ducat','afraid'),('muirhead','angry'),('mary','determined'),('mary','relieved'),('ducat','thinking')):
        s.setup(k,f"c.setEmotion('{e}',1.1)");I.append(s.shot(1.55,960,1080,f"(()=>{{const h=C['{k}'].J.head;return [[.42,h.y+.10,1.75],[0,h.y+.03,.02]]}})()",None,15.5,ext=.9,q=.96));L.append(k+' - '+e)
    sheet(I,4,'faces_emotions.jpg',L)
