from hv import *
from PIL import ImageDraw
if __name__=='__main__':
    with Stage() as s:
        I=[];L=[]
        for k,z in(('ada_nome',1.),('knight_dying',1.3)):
            for n in('open','rest','flat','drape','wrap','fist','pinch','pencil','needle','crease','poke','mug','bowl','handle','press','edge') if k=='ada_nome' else('open','rest','wrap','fist','pencil','pinch','press','drape'):
                s.setup(k,f"c.pose('hold',{{at:[.30,-.30,.62]}}).shape('R','{n}');c.look([-2,1.4,3])")
                for d in(BACK,THUMB):I.append(s.shot(1.,480,420,hcam(k,'R',d,.34*z),None,22,noao=1,ext=.5));L.append(f'{k[:3]} {n}')
        sheet(I,8,'/home/claude/filme/chars/evidence/hands_v5.jpg',L)
