from fc import *
def e(k,js,t=1.):return (*fcu(k,js,.05,.26,20,0,ty=0),t)
L=[]
for k in('ada_nome','knight_weak'):
    for b in(1,.6,.0):L.append(e(k,f"c.override={{blinkL:{b},blinkR:{b},midL:{4*b*(1-b)},midR:{4*b*(1-b)}}}"))
shots4(L,S+'ey.png',3,860,420)
