#!/usr/bin/env python3
"""python3 preview.py <shot|scene|range> [-n frames per shot] [-e every k-th 24fps frame] [-a t0 -b t1] [-w 640] [-c cols] [-o out.jpg] [-g guides]
   s01_03  s01  s01_03-06 .  -n 1 on a whole scene = storyboard."""
import argparse,time;from lib import *
p=argparse.ArgumentParser();p.add_argument('sel');p.add_argument('-n',type=int,default=8);p.add_argument('-e',type=int,default=0);p.add_argument('-a',type=float);p.add_argument('-b',type=float);p.add_argument('-w',type=int,default=640);p.add_argument('-c',type=int,default=0);p.add_argument('-o');p.add_argument('-g',action='store_true');p.add_argument('-v',action='store_true',help='vertical 9:16');p.add_argument('-u',type=float,default=.5,help='with -n 1: where in the shot, 0..1')
a=p.parse_args();h=a.w*9//16;w=a.w
if a.v:w,h=h,w
P=Page(a.sel[:3],w,h);I=[];L=[]
for s in pick(P.shots,a.sel):
    t0,t1=max(s['t0'],a.a or 0),min(s['t1'],a.b or 1e9)
    if t1<=t0:continue
    f0,f1=round(t0*24),round(t1*24);F=list(range(f0,f1,a.e)) if a.e else [f0+int((f1-f0)*a.u)] if a.n==1 else [round(f0+(f1-1-f0)*i/(a.n-1)) for i in range(a.n)]
    T=time.time()
    for f in F:I+=P.img(s['id'],[f/24],guides=1 if a.g else 0);L.append(f"{s['id']} {f/24:.2f}s")
    print(s['id'],f"{(time.time()-T)/len(F):.2f} s/frame",P.ev('API.info()'),flush=True)
P.close();c=a.c or (4 if len(I)>4 else len(I));o=a.o or f'{S}boards/{a.sel}.jpg';sheet(I,c,o,L);print(o,len(I))
