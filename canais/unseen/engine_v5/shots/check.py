#!/usr/bin/env python3
"""python3 check.py [shot|scene|range|all] [-e seconds between probes, .25] [--pix]
   Structure: gaps/overlaps, frame rounding, average shot length.   Per time sample (no rendering, only posing + a 320x180 depth picture):
   OUT   nobody of the shot's `cast` (default: every actor) in frame          EYES  close-up or medium, face turned away, lids shut or eyes covered
   MUTE  speaks but the mouth does not move                                     FEET  a sole more than 5 cm under / 12 cm over the ground while standing
   HAND  something solid between elbow and palm                                 JUMP  a main actor's head or the camera leaps inside a shot
   --pix  also draws one 320x180 frame per second: BLACK / FLAT / BLOWN pictures.
   Lines are warnings: look at the picture (preview.py -a -b) and decide. Shot field `ok:['EYES',..]` silences a wanted case."""
import argparse;import numpy as np;from lib import *
p=argparse.ArgumentParser();p.add_argument('sel',nargs='?',default='all');p.add_argument('-e',type=float,default=.25);p.add_argument('--pix',action='store_true');a=p.parse_args()
TL=json.load(open(R+'audio/timeline.json'));B={b['id']:b for b in TL['beats']};SC=scenes() if a.sel=='all' else [a.sel[:3]];SC=[s for s in SC if s<'s90'];bad=0;ends={};crop={}
def say(k,s,t,m):
    global bad
    bad+=1;print(f"  {k:5} {s:8} {t:7.2f}s  {m}",flush=True)
for sc in SC:
    P=Page(sc);A=P.shots;bt=[b for b in TL['beats'] if b['id'].startswith(sc)];print(f"{sc}: {len(A)} shots, average {sum(s['t1']-s['t0'] for s in A)/len(A):.2f} s")
    if abs(A[0]['t0']-bt[0]['t0'])>.021:say('GAP',A[0]['id'],A[0]['t0'],f"scene starts at {bt[0]['t0']}")
    if abs(A[-1]['t1']-bt[-1]['t1'])>.021:say('GAP',A[-1]['id'],A[-1]['t1'],f"scene ends at {bt[-1]['t1']}")
    for x,y in zip(A,A[1:]):
        if abs(x['t1']-y['t0'])>1e-6:say('GAP',y['id'],y['t0'],f"{y['t0']-x['t1']:+.3f} s after {x['id']}")
    for s in A:
        for b in s['beats']:
            if b not in B:say('BEAT',s['id'],s['t0'],'unknown '+b)
        if (s['t1']-s['t0'])<.75:say('SHORT',s['id'],s['t0'],f"{s['t1']-s['t0']:.2f} s")
    for s in (A if a.sel=='all' or len(a.sel)<4 else pick(A,a.sel)):
        ok=P.ev("i=>API.list&&(window._ok=(i))",s['id']);T=np.arange(s['t0'],s['t1']-.02,a.e);X=[P.ev('([i,t])=>API.probe(i,t)',[s['id'],float(t)]) for t in T];ok=P.ev('()=>API.ctx().shot.ok||[]');cast=s.get('cast');n=0;seen={}
        def w(k,t,m):
            if k in ok or seen.get(k,0)>=2:return
            seen[k]=seen.get(k,0)+1;say(k,s['id'],t,m)
        names=cast if cast is not None else list(X[0]['actors']);pr=None
        for t,x in zip(T,X):
            C={k:v for k,v in x['actors'].items() if k in names};vis=[k for k,v in C.items() if v['front'] and -.05<v['x']<1.05 and -.08<v['y']<1.08]
            if names and not vis:w('OUT',t,'no actor head in frame: '+' '.join(f"{k}({v['x']:.2f},{v['y']:.2f})" for k,v in C.items()))
            for k,v in C.items():
                if v['animal']:continue
                if k in vis and v['head']>.16:
                    e=[]
                    if v['face']>82:e.append(f"face turned {v['face']} deg away")
                    if v['lid']>.75 and all(y['actors'].get(k,{}).get('lid',0)>.75 for y in X[max(0,list(T).index(t)-1):list(T).index(t)+2]):e.append('lids shut')
                    if v['hid'] and v['hid']>.05:e.append(f"eyes behind something ({v['hid']*100:.0f} cm)")
                    if e:w('EYES',t,k+' head '+f"{v['head']:.2f} of frame: "+', '.join(e))
                if 'feet' in v and v['head']<.6 and max(v['feet'])<.5 and k in vis and v['head']<.30:
                    if min(v['feet'])<-.05:w('FEET',t,f"{k} {v['feet']} m from ground")
                if v.get('arm'):w('HAND',t,k+' '+' '.join(v['arm']))
            if pr:
                for k in C:
                    if k in pr['actors'] and max(C[k]['head'],.01)>.08 and np.hypot((C[k]['x']-pr['actors'][k]['x'])*16/9,C[k]['y']-pr['actors'][k]['y'])>.55 and C[k]['front']:w('JUMP',t,f"{k} moves {np.hypot((C[k]['x']-pr['actors'][k]['x'])*16/9,C[k]['y']-pr['actors'][k]['y']):.2f} frame heights in {a.e}s")
            pr=x
            m=[v for k,v in C.items() if k in vis and not v['animal']] or [v for k,v in C.items() if k in vis]
            if m:crop[f"{t:.2f}"]=round(float(np.clip(np.average([v['x'] for v in m],weights=[v['head']+1e-3 for v in m]),.158,.842)),3)
        for k in {k for x in X for k,v in x['actors'].items() if v.get('says')}:
            M=[(t,x['actors'][k]['mouth'],x['actors'][k]) for t,x in zip(T,X) if x['actors'].get(k,{}).get('says')]
            if len(M)>=4 and np.std([m[1] for m in M])<.08:w('MUTE',M[0][0],f"{k} mouth std {np.std([m[1] for m in M]):.3f}")
        # who should be speaking on camera?
        for b in s['beats']:
            q=B.get(b,{}).get('speech')
            if q and q['speaker']!='NARRATOR' and q['t0']<s['t1'] and q['t1']>s['t0']:
                C=[k for k in X[0]['actors'] if k.startswith(q['speaker'])]
                if C and not any(x['actors'].get(k,{}).get('says') for x in X for k in C):w('MUTE',s['t0'],f"{C[0]} is here during {b} without ctx.speak()")
        if a.pix:
            P.w,P.h=320,180
            for t in np.arange(s['t0']+.02,s['t1'],1.):
                z=np.asarray(P.img(s['id'],[float(t)])[0]).mean(2)
                if z.mean()<9:w('BLACK',t,f"mean {z.mean():.0f}")
                elif z.std()<7:w('FLAT',t,f"std {z.std():.1f}")
                elif (z>250).mean()>.35:w('BLOWN',t,f"{(z>250).mean()*100:.0f}% white")
    P.close()
if crop:json.dump(crop,open(f'{S}out/crop_{a.sel}.json','w'));print(f'9:16 crop centres (0..1 of the width) -> out/crop_{a.sel}.json')
print('warnings:',bad)
