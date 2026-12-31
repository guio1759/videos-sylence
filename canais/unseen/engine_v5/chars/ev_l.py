"""evidence of the Lightoller cast: python3 ev_l.py [line faces poses crowd]  -> evidence_l/  (server on 8131, lk.sh first)"""
from fl import *
from pl import PL
import sys
O='/home/claude/filme/chars/evidence_l/'
IDS='light12 light12_suit wilde crew1 crew2 crew3 crew4 light40 sylvia roger brian gerald soldier1 soldier2 soldier3 soldier4 petty'.split()
def line(s):
    for r,(ids,js) in enumerate([(IDS[:7],"c.hat(['wilde','crew2'].includes(c.id));c.lifebelt(['light12','crew1','crew4'].includes(c.id));"),(IDS[7:],"c.hat(true).webbing(['soldier2','soldier4'].includes(c.id));")]):
        for i,k in enumerate(ids):s.setup(k,"c.place(%f,0,%f);"%((i-(len(ids)-1)/2)*.66,-0*i)+js,1 if i==0 else 0)
        s.shot(1.2,1920,1080,[0,1.25,8.0],[0,.93,0],26 if r else 22,noao=1,ext=3.6).save(O+f'lineup_{r+1}.jpg',quality=92)
def faces(s):
    for k,js,e in(('light12','','determined'),('light40','c.hat(true)','relieved'),('light40_bare','','thinking'),('roger','','worried'),('brian','','happy'),('light12_suit','','sad'),('soldier1','c.hat(true)','worried'),('sylvia','','happy'),('gerald','c.hat(true)','surprised'),('crew1','','afraid'),('wilde','c.hat(true)','neutral')):
        i=k.replace('_bare','');s.setup(i,js+f";c._blink=()=>0;c.setEmotion('{e}',.8);c.look([1.2,1.55,3])");face(s,i,.42,w=1920,h=1080,fov=12.5,tu=.0).save(O+f'face_{k}.jpg',quality=92)
W="const w=PR.makeWheel();w.position.set(0,1.08,.47);w.rotation.z=%s;c.group.add(w);c.setPose('helm',{turn:%s});"
P=lambda n,o='':"c.setPose('%s',{%s});"%(n,o)
F=lambda a:(a,1.62,1.75,1.5);D=lambda a,y=.3:(a,1.6,4.0,y)
def poses(s):
    Y='c.lifebelt(true);';H='c.hat(true);'
    S=dict(balance=('light12',Y,[('lean +1 = his right',P('balance','lean:1'),1.2,0),('lean -1',P('balance','lean:-1'),1.2,0),('down',P('balance',"hands:'down',lean:.4"),1.2,40),('front',P('balance',"hands:'front',lean:0"),1.2,75)]),
     lieDeck=('soldier1',H,[('chest',P('lieDeck'),1.2,D(65)),('helmet',P('lieDeck',"hands:'helmet'"),1.2,D(60)),('side L',P('lieDeck',"side:'L'"),1.2,D(90)),('raise .7, look',P('lieDeck',"raise:.7")+"c.look([0,1.4,4])",1.2,D(50))]),
     sitDeck=('soldier1',H,[('knees',P('sitDeck'),1.2,D(30,.45)),('bend 1',P('sitDeck','bend:1'),1.2,D(60,.45)),('helmet',P('sitDeck',"hands:'helmet',bend:.6"),1.2,D(30,.45)),('lap',P('sitDeck',"hands:'lap',bend:0"),1.2,D(80,.45))]),
     helm=('roger','',[(f'turn {a}',W%(a,a),1,z) for a,z in((0,(20,1.5,3,1.15)),(0,(100,1.5,3,1.15)),(.5,(20,1.5,3,1.15)),(1.0,(-20,1.5,3,1.15)),(1.5,(20,1.5,3,1.15)),(2.2,(20,1.5,3,1.15)),(-.6,(20,1.5,3,1.15)),(-1.2,(150,1.7,3,1.15)))]),
     swimUp=('light12','',[(f't {t}',P('swimUp'),t,(35,1.2,5.4,1.05)) for t in(.1,.4,.7,1.0,1.3)]+[('side',P('swimUp'),.4,(90,1.2,5.4,1.05)),('side',P('swimUp'),.7,(90,1.2,5.4,1.05)),('side',P('swimUp'),1.0,(90,1.2,5.4,1.05))]),
     pinned=('light12',Y,[('push 0',P('pinned','push:0'),1.2,25),('push 1',P('pinned','push:1'),1.2,60),('slack 1',P('pinned','push:0,slack:1'),1.2,-20),('tilt .5',P('pinned','push:.4,tilt:.5'),1.2,90)]),
     whistle=('light12','',[(f'up {u}',"c.hold('Rc',PR.makeWhistle());"+P('whistle',f'up:{u}'),1,F(z)) for u,z in((0,20),(.5,20),(1,30),(1,-50))]),
     phone=('light40','',[('',"c.hold('R',PR.makeHandset());"+P('phone'),1,F(z)) for z in(-60,-20,20,60)]),
     pipe=('light40',H,[('in the teeth',"c.sock.mouth.add(PR.makePipe());",1,F(35)),('smoke',"c.sock.mouth.add(PR.makePipe());"+P('pipe'),1,F(25)),('u 0',"c.hold('R',PR.makePipe('hand'));"+P('pipe','u:0'),1,(-20,1.6,2,1.4)),('fill',"c.hold('L',PR.makePipe('hand'));"+P('pipe',"mode:'fill'"),1,(10,1.6,2,1.4))]),
     planeHand=('brian','',[(l,P('planeHand',o)+"c.look([-.05,1.35,.5]);",1,(z,1.5,2.6,1.25)) for l,o,z in(('level',"target:[-.10,1.35,.46],dir:[.8,0,.5]",10),('dive',"target:[-.10,1.35,.46],dir:[.8,-.45,.5]",10),('nose up .9',"target:[-.10,1.30,.46],dir:[.8,-.45,.5],nose:.9",10),('bank .8',"target:[-.10,1.35,.46],dir:[.5,0,.8],bank:.8",30))]),
     climbDown=('soldier1',H,[(f't {t}',P('climbDown'),t,z) for t,z in((.1,150),(.3,150),(.5,90),(.6,20))]))
    for n,(i,js,L) in S.items():PL(s,O+f'pose_{n}.jpg',i,L,js=js)
def crowd(s):
    import importlib.util
    s.g.evaluate("()=>{for(const k in C){S.remove(C[k].group);delete C[k]}}");T=lambda js:s.g.evaluate("async a=>{if(window.crowd)S.remove(window.crowd.group);const c=window.crowd=await(new Function('return (async()=>{'+a+'})()'))();S.add(c.group)}",js)
    T("const c=await makeCrowd(['crew1','crew2','crew3','crew4'],14,{lifebelt:i=>i%3==0,hat:i=>i%5==1,mood:['worried','afraid','determined'],tint:.14});c.two({lean:t=>t<2?1:t<4?-1:0,gap:[7]});return c")
    for t,n in((1.5,'right'),(3.5,'left')):s.shot(t,1920,1080,[1.3,1.9,4.6],[0,.95,-1.],34,noao=1,ext=4);s.shot(t+.1,1920,1080,[1.3,1.9,4.6],[0,.95,-1.],34,noao=1,ext=4).save(O+f'crowd_hull_{n}.jpg',quality=92);print('hull ms',s.ms)
    T("const c=await makeCrowd(['soldier1','soldier2','soldier3','soldier4'],16,{hat:true,webbing:i=>i%2==0,mood:['worried','determined','sad'],eyes:.2});c.each((m,i,h)=>{const r=Math.floor(i/4),q=i%4;m.place((q-1.5)*.62+(h()-.5)*.1,-r*1.05+(h(1)-.5)*.1,(h(2)-.5)*.5);if(i%3==0)m.setPose('sitDeck',{hands:['knees','lap','helmet'][i%5%3]});else m.setPose('lieDeck',{hands:['chest','side','helmet'][i%4%3],side:i%4==1?(i%2?'L':'R'):undefined,raise:.1+.3*h(4)})});return c")
    s.shot(1.5,1920,1080,[3.0,2.6,3.4],[0,.2,-1.4],32,noao=1,ext=4);s.shot(1.6,1920,1080,[3.0,2.6,3.4],[0,.2,-1.4],32,noao=1,ext=4).save(O+'crowd_deck.jpg',quality=92);print('deck ms',s.ms)
if __name__=='__main__':
    with Stage() as s:
        for a in(sys.argv[1:] or ['line','faces','poses','crowd']):globals()[a](s);print(a,flush=True)
