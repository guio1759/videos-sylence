from dm import *
import math,sys
from cmp import REF,R
from emo3 import faces
from PIL import ImageOps
O='evidence/';import os;os.makedirs(O,exist_ok=True);what=sys.argv[1:] or ['photo','faces','line']
with Stage() as s:
    if 'photo' in what:
        I=[];L=[]
        H="(()=>{const h=C['%s'].J,a=%f,d=%f;return [[Math.sin(a)*d,h.eyeL.y+%f,Math.cos(a)*d],[0,h.eyeL.y-.012,.02]]})()"
        for k,n,b,a,up,key,fov,js in(('ada_island','ada_bennett.jpg',(318,72,490,287),.42,.0,(-1.9,1.6,2.6),12.4,''),('ada_nome','ada_vic.jpg',(138,92,308,304),.30,-.08,(-1.4,3.0,2.0),12.4,"c.look([1.4,1.25,1.4])"),('ada_island','team.jpg',(320,190,438,337),.0,.02,(-1.6,2.6,2.6),16,"c.hood(true)"),('knight_strong','crawford_maurer_knight.jpg',(330,238,455,394),-.10,.0,(1.9,1.9,2.6),15.5,''),('crawford_suit','crawford_maurer_knight.jpg',(66,248,182,393),.12,.0,(1.9,1.9,2.6),15.5,''),('bennett_taller','ada_bennett.jpg',(474,318,610,488),-.18,.05,(1.2,1.6,2.8),10.5,"c.hat(true).look([.1,1.0,2])")):
            s.setup(k,js);I.append(ImageOps.fit(ImageOps.autocontrast(Image.open(R+n).crop(b).convert('L'),1).convert('RGB'),(560,700),Image.LANCZOS));f=s.shot(1.55,560,700,H%(k,a,1.95,up),None,fov,ext=.9,key=key,noao=1);I.append(ImageOps.autocontrast(f.convert('L'),1).convert('RGB'));I.append(f);L+=['photo',k,k]
        sheet(I,6,O+'ada_vs_photo_v3.jpg',L)
    if 'faces' in what:
        faces(s,'ada_island',O+'a.jpg',1.,720);faces(s,'ada_island',O+'b.jpg',1.5,720)
        a,b=Image.open(O+'a.jpg'),Image.open(O+'b.jpg');c=Image.new('RGB',(a.width,a.height*2));c.paste(a,(0,0));c.paste(b,(0,a.height));ImageDraw.Draw(c).text((8,a.height+22),'weight 1.5',fill=(255,150,120));c.save(O+'ada_faces_v3.jpg',quality=92);os.remove(O+'a.jpg');os.remove(O+'b.jpg')
    if 'line' in what:
        def row(ids,js={},gap=.66):
            n=len(ids)
            for i,k in enumerate(ids):s.setup(k,f"c.place({(i-(n-1)/2)*gap:.3f},{.12*(i%2):.2f},{-(i-(n-1)/2)*.05:.3f}).look([{(i-(n-1)/2)*gap*.3:.3f},1.3,6]);c.seed=11;"+js.get(k,''),0 if i else 1)
            return s.shot(2.35,1920,760,[0,1.25,6.2],[0,.78,0],26,ext=3.6,key=[2.2,3.4,4.0],noao=1)
        sheet([row(['ada_nome','ada_indoor','ada_island','bennett_small','bennett_taller','crawford_suit','crawford_parka']),row(['knight_strong','knight_weak','knight_dying','maurer','galle','noice','master','sailor'],dict(noice='c.hat(true)',master='c.hat(true)'))],1,O+'cast_lineup_v3.jpg')
