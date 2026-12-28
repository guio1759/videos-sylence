from dh import *
import sys
def b(k,js="",cam=at(.5,1.25,3.6,0,.95,.5,32)):return (B,cam,[(k,"c.place(4.4,.5,0);"+js)])
LY="c.pose('lieBack',{h:.05,raise:.25});c.look([5.5,.6,1.2]);"
K=['knight_strong','knight_beard','knight_indoor_beard','knight_weak','knight_dying']
def fcc(k,js=""):return (B,"(()=>{const p=C.c0.at('mouth');return {pos:[p.x+.2,p.y+.06,p.z+.62],target:[p.x,p.y,p.z-.03],fov:26}})()",[(k,"c.place(4.4,.5,.2);"+js)])
L=[b(k) for k in K]+[fcc(k) for k in K]+[fcc('crawford_stubble'),fcc('master'),b('knight_dying',LY,at(1.4,1.2,-.6,0,.15,-.3,34)),b('knight_dying',LY,"(()=>{const p=C.c0.at('eyes');return {pos:[p.x+.7,p.y+.55,p.z+.3],target:[p.x,p.y-.05,p.z+.1],fov:36}})()"),(B,"(()=>{const p=C.c0.at('eyes');return {pos:[p.x+.25,.18,.95],target:[4.36,.03,.62],fov:22}})()",[('bennett_small',"c.place(4.4,.5,0)")])]
if __name__=='__main__':shots4(L,S+(sys.argv[1] if len(sys.argv)>1 else 'kn.png'),5,640,720)
