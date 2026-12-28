#!/usr/bin/env python3
"""python3 order.py [scenes] [--n 3]  Is every shot independent of what was drawn before it?  No rendering: compares everything the renderer reads (API.sig)
   between  A a fresh page that opens only this shot  and  B one page that opens all the shots of the scene in shuffled order, times shuffled too."""
import argparse,random;from lib import *
p=argparse.ArgumentParser();p.add_argument('sel',nargs='*');p.add_argument('--n',type=int,default=3);p.add_argument('--pix',type=int,default=0,help='real pictures (640x360) of N shots per scene, alone in a new browser against the end of a shuffled sequence of all shots');a=p.parse_args();bad=tot=0
for sc in a.sel or [x for x in scenes() if x<'s90']:
    if a.pix:
        import numpy as np
        P=Page(sc,640,360);S_=P.shots[:];pickd=[S_[round(i*(len(S_)-1)/(a.pix-1))] for i in range(a.pix)];random.Random(3).shuffle(S_);at=lambda s:s['t0']+round((s['t1']-s['t0'])*24*.6)/24;B={}
        for s in S_:
            if s in pickd:P.raw(s['id'],[s['t1']-1/24]);B[s['id']]=np.asarray(P.img(s['id'],[at(s)],png=1)[0]).astype(int)
            else:P.ev('([i,t])=>API.probe(i,t)',[s['id'],at(s)])
        for s in pickd:
            P.reopen();A=np.asarray(P.img(s['id'],[at(s)],png=1)[0]).astype(int);d=abs(A-B[s['id']]);m=int(d.max());tot+=1;bad+=m>2;print(s['id'],f'{at(s):.2f}','max difference',m,'mean %.4f'%d.mean(),'pixels over 2/255:',int((d.max(2)>2).sum()),flush=True)
        P.close();continue
    P=Page(sc);S_=P.shots;J=[(s['id'],s['t0']+(round((s['t1']-s['t0'])*24)-1)/24*u) for s in S_ for u in ([.0,.5,1.][:a.n] if a.n<=3 else [i/(a.n-1) for i in range(a.n)])]
    K=J[:];random.Random(5).shuffle(K);random.Random(7).shuffle(S_)
    # neighbours of the same shot stay together (a shot change costs a set-up) but both shots and times are shuffled
    B={}
    for s in S_:
        for j in K:
            if j[0]==s['id']:B[j]=P.ev('([i,t])=>API.sig(i,t)',list(j))
    from collections import Counter
    for s in S_:
        P.g.reload();P.g.wait_for_function('window.ready',timeout=60000)
        for j in J:
            if j[0]!=s['id']:continue
            A=P.ev('([i,t])=>API.sig(i,t)',list(j));x,y=Counter(A),Counter(B[j]);tot+=1
            if x!=y:
                bad+=1;d1,d2=list((x-y).elements()),list((y-x).elements());print('DIFF',j[0],f'{j[1]:.2f}',len(d1),len(d2),flush=True)
                for q,r in list(zip(d1,d2))[:2]:
                    k=next((i for i in range(min(len(q),len(r))) if q[i]!=r[i]),0);print('   alone ',q[:60],'..',q[max(0,k-30):k+90]);print('   after ',r[:60],'..',r[max(0,k-30):k+90])
                if len(d1)!=len(d2):print('   only one side:',[z[:90] for z in (d1 if len(d1)>len(d2) else d2)[:3]])
    print(sc,'compared',len(J),'total bad',bad,'of',tot,flush=True);P.close()
print('TOTAL different',bad,'of',tot)
