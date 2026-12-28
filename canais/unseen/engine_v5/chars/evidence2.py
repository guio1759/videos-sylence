# phase-2 evidence sheets -> evidence/
from dm import *
import math,sys
from PIL import ImageOps
from p2 import RI,L as PL
from an import P as AP
what=sys.argv[1:] or ['line','faces','photo','poses','animals'];O='evidence/'
R_='/home/claude/filme/story/ref/'
with Stage() as s:
    if 'line' in what:
        def row(ids,w=1920,h=760,gap=.62,cy=.78,fov=26,js={}):
            n=len(ids)
            for i,k in enumerate(ids):s.setup(k,f"c.place({(i-(n-1)/2)*gap:.3f},{.12*(i%2):.2f},{-(i-(n-1)/2)*.05:.3f}).look([{(i-(n-1)/2)*gap*.3:.3f},1.3,6])"+js.get(k,''),0 if i else 1)
            s.g.evaluate("()=>{for(const k in C)C[k].seed=11+Object.keys(C).indexOf(k)*0}")
            return s.shot(2.35,w,h,[0,1.25,6.2],[0,cy,0],fov,ext=3.6,key=[2.2,3.4,4.0])
        a=[row(['ada_nome','ada_indoor','ada_island','bennett_small','bennett_taller','crawford_suit','crawford_parka'],gap=.66),row(['knight_strong','knight_weak','knight_dying','maurer','galle','noice','master','sailor'],gap=.66,js=dict(noice='.hat(true)',master='.hat(true)',crawford_parka='.hat(true)'))]
        sheet(a,1,O+'cast_lineup.jpg')
    if 'faces' in what:
        I=[];L=[]
        for e in['neutral','worried','sad','afraid','angry','determined','relieved','happy']:
            s.setup('ada_island',f"c.look([.25,1.25,1.8]).setEmotion('{e}',1)");I.append(s.shot(1.6,960,960,"(()=>{const h=C.ada_island.J.head;return [[.36,h.y+.07,1.55],[0,h.y+.035,.02]]})()",None,14.5,ext=.9,q=.95));L.append(e)
        sheet(I,4,O+'ada_faces.jpg',L)
    if 'photo' in what:
        f=lambda js,cam,tg,fov,k='ada_island',**o:(s.setup(k,js),s.shot(1.6,700,860,cam,tg,fov,**o))[1]
        g=lambda i,b:ImageOps.fit(Image.open(R_+i).crop(b).convert('L').convert('RGB'),(700,860),Image.LANCZOS)
        H="(()=>{const h=C['%s'].J.head,a=%f,d=%f;return [[Math.sin(a)*d,h.y+%f,Math.cos(a)*d],[%f,h.y+%f,0]]})()"
        A=[g('ada_bennett.jpg',(300,75,510,333)),f("c.look([.55,1.17,2.0])",H%('ada_island',.22,2.0,.05,.0,.0),None,14.5,key=[-1.9,1.9,2.8],ext=.9).convert('L').convert('RGB'),f("c.look([.55,1.17,2.0])",H%('ada_island',.22,2.0,.05,.0,.0),None,14.5,key=[-1.9,1.9,2.8],ext=.9),
           g('ada_vic.jpg',(95,85,345,392)),f("c.look([1.3,1.3,1.6]).setPose('holdPet').setEmotion('neutral')",H%('ada_nome',.12,2.6,-.02,.0,-.10),None,16,'ada_nome',key=[-1.6,3.2,1.8]).convert('L').convert('RGB'),f("c.look([1.3,1.3,1.6]).setPose('holdPet')",H%('ada_nome',.12,2.6,-.02,.0,-.10),None,16,'ada_nome',key=[-1.6,3.2,1.8]),
           g('team.jpg',(290,170,460,379)),f("c.hood(true).look([0,1.2,2.5])",H%('ada_island',.0,2.2,.03,.0,.0),None,17).convert('L').convert('RGB'),f("c.hood(true).look([0,1.2,2.5])",H%('ada_island',.0,2.2,.03,.0,.0),None,17)]
        sheet(A,3,O+'ada_vs_photo.jpg')
    if 'poses' in what:
        I=[];B=[]
        for p,on,o in PL:
            r=RI if p in('aim','rifleLap','rifleHold','chop','saw') else '';k='ada_indoor'
            if p in('lieBack','writeBed'):k='knight_weak'
            if p in('chop','saw','haulUp','salute','toast','suitcase'):k='knight_strong'
            s.setup(k,r+f"c.setPose('{p}',{{{('on:%r,'%on) if on else ''}{o}}})");lie=p in('lieBack','lieSide','writeBed');z=1.42 if k.startswith('kn') and not lie else 1.12 if p in('raiseR','showL','wave','aim','tie','glasses') else 1
            I.append(s.shot(1.,440,440,[1.55*z,1.15*z,2.3*z] if not lie else [2.6,1.6,1.7],[0,(.62*z if z<1.4 else .92),.12] if not lie else [0,.4,-.05],30));B.append(p+(' + '+on if on else ''))
        s.setup('ada_island',"");s.setup('bennett_taller',"",0);s.g.evaluate("pairHug(C.ada_island,C.bennett_taller,{})");I.append(s.shot(1.6,440,440,[1.9,1.1,1.1],[0,.62,.15],30));B.append('pairHug')
        s.setup('ada_indoor',"c.cry(1).setEmotion('sad',.9)");I.append(s.shot(2.2,440,440,"(()=>{const h=C.ada_indoor.J.head;return [[.3,h.y+.05,1.3],[0,h.y+.02,.02]]})()",None,15,ext=.9));B.append('cry fx')
        s.setup('knight_dying',"c.setPose('lieBack',{h:.3,raise:.3}).eyes(1)");I.append(s.shot(1.,440,440,"(()=>{const h=C.knight_dying.at('eyes');return [[h.x+.9,h.y+.55,h.z+.75],[h.x-.05,h.y-.08,h.z+.12]]})()",None,24));B.append('sleep: eyes(1)')
        s.setup('knight_weak',"c.pose('lieBack',{h:.3,raise:.7}).laugh(1)");I.append(s.shot(1.,440,440,"(()=>{const h=C.knight_weak.at('eyes');return [[h.x+.9,h.y+.55,h.z+.75],[h.x-.05,h.y-.08,h.z+.12]]})()",None,24));B.append('laugh fx')
        sheet(I,8,O+'poses_sheet.jpg',B)
    if 'animals' in what:
        I=[];L=[];Z=dict(vic=.24,kitten=.15,bear=1.15,cub=.92,dog=.66,fox=.33)
        for k,P in(('vic',['stand','sit','curl','startle','groom','flat','headIn','held','rub']),('bear',['stand','sniff','rear','sit','drag','sniffAir']),('cub',['stand']),('dog',['harness','sit']),('fox',['stand','sniff'])):
            z=Z[k];s.setup(k,"")
            I.append(s.shot(1.,480,440,f"(()=>{{const h=C['{k}'].at('head',[0,.1,.2]);return [[h.x+{z}*.7,h.y+{z}*.15,h.z+{z}*1.9],[h.x,h.y,h.z]]}})()",None,24,ext=z*1.6));L.append(k+' face')
            for p in P:s.setup(k,f"c.setPose('{p}')");q=1.45 if p=='rear' else 1;I.append(s.shot(1.,480,440,[z*3.4*q,z*1.7*q,z*3.3*q],[0,z*.62*q*q,0],30,ext=z*2.2));L.append(f'{k} {p}')
        for k,g,D,T_ in(('vic','walk',1.2,2.4),('bear','walk',4.5,4.2),('bear','gallop',16,3.),('dog','trot',5.5,3.)):
            z=Z[k];s.setup(k,f"c.path([{{t:0,x:{-D/2},z:0}},{{t:{T_},x:{D/2},z:0}}],{{gait:'{g}'}})");P_=s.g.evaluate(f"C['{k}'].St")/(D/T_)
            for i in range(4):I.append(s.shot(T_*.4+i*P_/4,480,440,f"(()=>{{const r=C['{k}']._root(t);return [[r.x+{z*.6},{z},{z*4.2}],[r.x,{z*.62},0]]}})()",None,30,ext=z*1.7));L.append(f'{k} {g}')
        sheet(I,8,O+'animals_sheet.jpg',L)
