from dh import *
import sys
from evlib import an,fc
RF="const g=S.lib.get('rifle');c.rifle(g,{fore:.27,butt:.30});"
D='tent:winter_sick';J='tent:june_light';N='nome_porch:sept1921_dusk';M='nome_porch:sept1923_morning';A='beach_camp:autumn1921'
def bed(js):return "const n=S.anchors.knight_bed;c.place(n[0],n[2],n[3]);"+js
L=[(B,at(.9,.9,1.6,.1,.42,.2,24),[('ada_island',P+RF+"c.setPose('rifleLap',{on:'sitGround'})")]),
(B,at(-1.1,1.12,1.0,.05,1.0,.36,20),[('ada_island',P+RF+"c.setPose('aim').setEmotion('determined',.8)")]),
(B,at(1.2,.8,1.9,.05,.48,.1,26),[('ada_island',P+"c.setPose('kneel')")]),
(B,at(.8,.7,2.0,.0,.62,.0,30),[('ada_island',"c.path([{t:0,x:4.2,z:-1.0},{t:3,x:4.5,z:1.6}]);")],1.35),
(J,dict(pos=[.35,.95,.75],target=[-.55,.62,-.45],fov=26),[('ada_indoor',"c.place(-.58,-.62,.65).setPose('sew',{on:'sitGround'}).grip('R','needle');c.hold('Rp',S.lib.get('needle'))")]),
(J,dict(pos=[.92,1.32,.42],target=[1.30,1.0,-.90],fov=22),[('knight_dying',bed("c.setPose('lieBack',{h:.45,raise:.85}).look([.92,1.3,.42]).setEmotion('sad',.5)"))]),
(M,hd(.45,.0,1.2,14,-.05),[('crawford_suit',"c.place(.5,1.9,.2)")]),
(M,hd(.5,.05,1.3,17,-.10),[('bennett_small',"c.place(.5,1.9,.2).setEmotion('happy',.7)")]),
(M,hd(.35,-.03,1.2,11,-.05),[('ada_nome',"c.place(.5,1.9,.2).speak([{t:0,viseme:'X'},{t:1.2,viseme:'AA',weight:.8},{t:2,viseme:'AA',weight:.8}])")]),
(M,at(-3.9,1.05,2.7,-3.9,.95,1.95,15) if 0 else hd(-.95,-.05,1.0,17,-.18),[('ada_nome',"c.place(.5,1.9,.2).setPose('cup',{up:.35});c.hold('R',S.lib.get('tin_cup'),{grip:'cup'})")]),
(N,hd(.9,.02,1.3,15,-.06),[('ada_nome',"c.place(.0,1.2,.9)")]),
(A,hd(.5,.0,1.5,16,-.08),[('knight_strong',"c.place(2.5,2.4,.1)")])]
if __name__=='__main__':
    w=sys.argv[1:] or['c','a']
    if 'c' in w:shots4(L,'evidence/phase4_closeups.jpg',4,960,640)
    if 'a' in w:
        G=[(B,a[1],a[2]) for a in(an('bear',1.15),fc('bear',1.15,"c.setPose('alert');"),fc('bear',1.15,"c.setPose('alert');",(1.5,.05,.35)),an('bear',1.15,"c.setPose('sniff')"),an('vic',.24),fc('vic',.24),an('vic',.24,"c.setPose('sit')"),fc('vic',.24,"c.setPose('groom')",(.9,.4,1.6),30),an('dog',.62),fc('dog',.62),an('fox',.32),an('cub',.95))];shots4(G,'evidence/animals_v4.jpg',4,960,640)
