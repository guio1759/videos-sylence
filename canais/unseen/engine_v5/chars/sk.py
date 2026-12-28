from dh import *
import sys
def q(k,js,cam,t=1.4):return (B,cam,[(k,"c.place(4.4,.5,0);"+js)],t)
W=at(1.5,.75,2.6,0,.55,.5,30);SD=at(2.6,.7,.55,0,.5,.55,30)
RUN="c.path([{t:0,x:4.4,z:-3},{t:2.4,x:4.4,z:4}],{gait:'run'});"
def runc(dx,dz):return f"(()=>{{const p=C.c0.at('eyes');return {{pos:[p.x+{dx},.8,p.z+{dz}],target:[p.x,.7,p.z],fov:34}}}})()"
L=[q('ada_nome',"c.pose('kneel')",W),q('ada_nome',"c.pose('kneelBoth')",W),q('ada_nome',"c.pose('kneelBoth')",SD),q('ada_nome',"c.pose('heels')",W),q('ada_nome',"c.pose('sit',{seat:.45})",W),q('ada_nome',"c.pose('sitGround')",W),q('ada_nome',"c.pose('crouch')",W),
 q('ada_nome',RUN,runc(2.4,1.2),1.1),q('ada_nome',RUN,runc(2.4,1.2),1.22),q('ada_nome',RUN,runc(.6,2.6),1.34),
 q('ada_island',"c.pose('kneelBoth')",W),q('ada_island',"c.pose('kneel')",W),q('ada_island',"c.pose('sitLog')",W),q('ada_island',RUN,runc(2.4,1.2),1.1),q('ada_island',RUN,runc(.6,2.6),1.22),q('ada_island',"c.pose('crouch')",W)]
if __name__=='__main__':shots4(L,S+(sys.argv[1] if len(sys.argv)>1 else 'sk.png'),4,760,600)
