from dh import *
import sys
from sk import q,W
H1="c.place(4.4,.3,0);";H2="CH.pairHug(C.c0,c,{x:4.4,z:.3,yaw:0,%s});"
def h(cam,o='',a='ada_nome'):return (B,cam,[(a,H1),('bennett_small',H2%o)])
L=[h(at(1.1,.95,.55,.0,.75,.45,30)),h(at(-1.1,.95,.55,.0,.75,.45,30)),h(at(.25,1.0,1.5,.0,.78,.45,30)),h(at(-.3,1.05,-.75,.0,.78,.45,30)),h(at(1.1,.95,.55,.0,.75,.45,30),"face:'in'",'ada_island'),h(at(.25,1.0,1.5,.0,.78,.45,30),"face:'in'",'ada_island'),h(at(-1.1,.95,.55,.0,.75,.45,30),"side:-.09",'ada_island'),q('ada_nome',"c.pose('crouch')",W)]
if __name__=='__main__':shots4(L,S+(sys.argv[1] if len(sys.argv)>1 else 'hug.png'),4,760,640)
