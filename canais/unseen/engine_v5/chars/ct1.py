# contacts sheet: python3 ct1.py out cols name...
from dh import *
import sys
P="c.place(4.4,.5,0);"
MK="""const M=(c,r=.7)=>new T.MeshStandardMaterial({color:c,roughness:r});const add=(g,m,p,q)=>{const o=new T.Mesh(g,M(m));o.position.set(...p);if(q)o.rotation.set(...q);o.castShadow=o.receiveShadow=true;st.scene.add(o);(window.PR??=[]).push(o);return o};"""
CLR="(window.PR||[]).forEach(o=>o.removeFromParent());window.PR=[];"
def it(js,cam,cid='ada_nome',more=()):return (B,cam,[(cid,CLR+MK+P+js)]+[(k,MK+j) for k,j in more])
LK="c.look([4.4,.75,1.0]);"
X={
'pencil':it(LK+"add(new T.BoxGeometry(.5,.02,.4),0x6a4a30,[4.4,.76,.93]);add(new T.BoxGeometry(.20,.004,.26),0xe8dfc8,[4.38,.772,.90]);const p=new T.Mesh(new T.CylinderGeometry(.0036,.0036,.13,8).translate(0,.032,0),M(0xb0702a));c.hold('Rc',p);CH.pencilOn(c,{at:CH.writing({from:[4.42,.775,.90],u:[-1,0,0],len:.10,t0:0,t1:6}),u:[-1,0,0]});CH.palmOn(c,{side:'L',at:[4.49,.775,.88]});c.pose('stand')",at(.28,1.02,1.25,-.02,.79,.90,20)),
'needle':it(LK+"const n=new T.Mesh(new T.CylinderGeometry(.0008,.0008,.045,6).translate(0,-.0,0),M(0xdddddd,.2));c.hold('Rc',n);const w=add(new T.BoxGeometry(.16,.004,.12),0x8a5a3a,[4.44,1.02,.80],[.3,0,.1]);CH.pinchEdge(c,{side:'L',at:[4.43,1.03,.80]});CH.needleAt(c,{at:[4.39,1.032,.80]})",at(.22,1.16,1.22,0,1.03,.79,20)),
'hands':it("c.look([4.4,1.1,1.2]);CH.holdHands(c,C.c1,{at:[4.40,.80,.95],a:'R',b:'L'})",at(.45,1.05,.98,.0,.80,.95,20),'ada_nome',[]),
'handle':it("const z=add(new T.CylinderGeometry(.038,.034,.085,20),0x9aa6ac,[4.345,1.15,.82]);add(new T.TorusGeometry(.024,.0035,8,16),0x9aa6ac,[4.308,1.15,.82]);CH.cupHandle(c,{at:[4.288,1.15,.82]});c.look([4.345,1.2,.82])",at(-.30,1.24,1.25,-.07,1.13,.80,20)),
'bowl':it("add(new T.SphereGeometry(.068,24,12,0,6.3,1.57,1.57),0x7a5236,[4.4,1.13,.82]).material.side=2;CH.bowl2(c,{at:[4.4,1.11,.82],r:.066});c.look([4.4,1.1,.8])",at(.18,1.32,1.32,0,1.10,.81,22)),
'book':it("add(new T.BoxGeometry(.22,.29,.012),0x5a2a22,[4.4,1.12,.86],[-2.39,0,0]);CH.bookHands(c,{at:[4.4,1.124,.851],n:[0,.68,-.73],up:[0,.73,.68]});c.look([4.4,1.12,.85])",at(-.25,1.62,.45,0,1.12,.84,26)),
'crease':it("add(new T.BoxGeometry(.30,.003,.20),0xe4d8b8,[4.38,.97,.88]);CH.thumbRun(c,{a:[4.46,.972,.88],b:[4.32,.972,.88],t0:0,t1:3});CH.palmOn(c,{side:'L',at:[4.49,.972,.90]});c.look([4.38,.97,.88])",at(.10,1.22,1.25,-.02,.97,.87,20)),
'flap':it("add(new T.BoxGeometry(.004,.5,.35),0xb8a888,[4.25,1.1,1.0]);CH.pinchEdge(c,{at:[4.25,1.18,.825],dir:[-.25,.1,1],n:[.9,-.2,.2]});c.look([4.25,1.2,.9])",at(.25,1.25,1.10,-.15,1.17,.80,22)),
'height':it("CH.showHeight(c,{h:.92});c.look([4.0,.92,.95])",at(.35,1.2,2.3,-.15,1.0,.6,30)),
'pole':it("add(new T.CylinderGeometry(.028,.028,1.6,14),0x7a5a3a,[4.40,.9,.95]);CH.windRope(c,{at:[4.40,1.10,.95],r:.028,t0:0,t1:6});c.look([4.4,1.1,.95])",at(.28,1.25,1.45,0,1.08,.92,22)),
'can':it("add(new T.CylinderGeometry(.04,.04,.10,20,1,true),0x9a8a7a,[4.40,1.10,.86],[0,0,1.57]).material.side=2;CH.palmOn(c,{side:'L',shape:'mug',at:[4.40,1.055,.85],f:[-.4,.1,.9],n:[0,1,0]});CH.fingerThrough(c,{at:[4.35,1.10,.86],dir:[1,0,.05],push:.055});c.look([4.4,1.1,.86])",at(.10,1.28,1.25,0,1.09,.85,20)),
'trap':it("c.pose('kneel');add(new T.TorusGeometry(.07,.006,8,24),0x444444,[4.4,.03,.88],[1.57,0,0]);for(const s of[-1,1])add(new T.BoxGeometry(.09,.006,.03),0x555555,[4.4+s*.12,.045,.88],[0,0,s*.12]);CH.setTrap(c,{at:[4.4,.0,.88],half:.13,y:.052});c.look([4.4,0,1.0])",at(.35,.55,1.75,0,.10,.92,24)),
}
two={
'hands':[('ada_nome',CLR+MK+P+"c.look([4.4,1.1,1.2]);"),('knight_dying',"c.place(4.4,1.30,Math.PI);CH.holdHands(C.c0,c,{at:[4.40,.98,.92],a:'R',b:'L'});c.pose('stand')")],
'shoulder':[('ada_nome',CLR+P),('bennett_small',"c.place(4.05,.55,0);CH.handOnShoulder(C.c0,c,{side:'R',on:'far'});")],
'near':[('ada_nome',CLR+P),('bennett_small',"c.place(4.35,.95,3.14);CH.handOnShoulder(C.c0,c,{side:'L',on:'near'});")],
'sleeve':[('crawford_suit',CLR+P),('ada_nome',"c.place(4.42,1.15,3.14);c.pose('hold',{at:[.05,-.5,.5]});CH.grabArm(C.c0,c,{side:'L',on:'R'})")],
}
X['hands']=(B,at(.55,1.25,.80,.0,.99,.92,22),two['hands'])
X['shoulder']=(B,at(-.15,1.15,2.2,-.25,.95,.55,30),two['shoulder']);X['far2']=(B,at(-.95,1.15,.75,-.45,.82,.55,24),two['shoulder'])
X['near']=(B,at(.75,1.25,.35,.0,.92,.85,26),two['near']);X['sleeve']=(B,at(-1.0,1.35,.95,.0,1.05,.85,26),two['sleeve'])
for i,t in enumerate((.95,1.2,1.5,2.2)):X[f'cap{i}']=(B,at(.35,1.7,1.9,-.03,1.42,.55,30),[('crawford_suit',CLR+P+"CH.capOff(c,{t0:1,t1:2.1})")],t)
if __name__=='__main__':
    ks=sys.argv[3:] or list(X);shots4([X[k] for k in ks],S+sys.argv[1],int(sys.argv[2]),760,560,2.)
