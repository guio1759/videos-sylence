#!/usr/bin/env python3
"""python3 face.py measure|solve [scenes]   Light on the faces, one constant value per shot (never per frame: nothing may flicker).
   measure : luminance of the visible skin of every face at 4 times of every shot -> log/face_<scene>.json , sheet boards/face_<scene>.jpg
   solve   : finds per shot  gain (skin exposure, <1 against burnt faces)  and  fill (soft light from the camera side, against black eye sockets) so that
             the median of the faces lies in the range of the scene's mood (RANGE) -> facelight.json , read by core.js, part of the fingerprint.
   A shot can overrule it with  face:{gain,fill,col:[r,g,b]} ."""
from lib import *
import math
# median display luminance (0..1) of a face, [low, high], highest allowed p97. By light state
RANGE=dict(papers1924=[.34,.53,.80],sept1923_morning=[.37,.55,.80],june_morning=[.38,.62,.86],july_august=[.38,.62,.86],july=[.36,.54,.80],summer1922_to_winter=[.38,.62,.86],autumn1921=[.34,.53,.80],autumn1921_snow=[.34,.50,.74],may_midnight_sun=[.34,.62,.86],
 sept1921_morning=[.35,.52,.76],sept1921_dusk=[.28,.47,.76],winter_dusk=[.25,.44,.70],gale=[.30,.48,.74],morning=[.32,.50,.78],first_winter=[.29,.52,.74],winter_sick=[.26,.52,.72],winter_dawn=[.29,.49,.74],june_light=[.33,.60,.86],second_tent_june=[.31,.60,.86],second_tent_august=[.35,.62,.86],second_tent_dawn=[.30,.50,.78],fog_dawn=[.34,.50,.74])
U=[.04,.35,.65,.96]
def times(s):n=round(s['t1']*24)-round(s['t0']*24);return [s['t0']+round(u*(n-1))/24 for u in U]
def main(mode,sel):
    for sc in sel:
        P=Page(sc,480,270);out={};I=[];L=[]
        for s in P.shots:
            P.tidy(s['id'],shots=12,frames=400);T=times(s);R_=RANGE.get(s['state'],[.35,.62,.86]);v=dict(gain=1,fill=0)
            def meas(v,T,keep=False):
                X=[]
                P.ev('([i,v])=>API.setFace(i,v)',[s['id'],v])
                for t in T:
                    q=P.ev('([i,t])=>API.faceStat(i,t)',[s['id'],t]);X.append(q)
                    if keep:I.append(Image.open(io.BytesIO(base64.b64decode(P.ev("()=>document.querySelector('canvas').toDataURL('image/jpeg',.9)").split(',')[1]))).convert('RGB'));L.append(f"{s['id']} {t:.2f} "+' '.join(f"{k[:6]} {z['p50']:.2f}/{z['p97']:.2f}" for k,z in q.items()))
                return X
            X=meas(v,T,keep=mode=='measure');out[s['id']]=dict(state=s['state'],t=T,x=X)
            if mode=='solve':
                def agg(X):
                    """faces large enough to matter, weighted by size: (darkest wanted, brightest) over the shot"""
                    Z=[(z['p50'],z['p97'],z['r'],z['p10']) for q in X for z in q.values() if z['r']>.028]
                    if not Z:return None
                    w=sum(z[2] for z in Z);Z.sort();c=0;lo=Z[0][0]
                    for z in Z:
                        c+=z[2]
                        if c>=.25*w:lo=z[0];break
                    c=0;hi=Z[-1][0]
                    for z in Z[::-1]:
                        c+=z[2]
                        if c>=.25*w:hi=z[0];break
                    return lo,hi,sorted(z[1] for z in Z)[int(.7*len(Z)-.01)]
                q=agg(X)
                if q:
                    for it in range(5):
                        lo,hi,p=q;ch=False
                        g=min(1,(R_[1]/hi)**1.7 if hi>R_[1]+.01 else 1,(R_[2]/p)**2.4 if p>R_[2]+.012 else 1)
                        if g<.985 and v['gain']>.42:v['gain']=max(.42,v['gain']*g);ch=True
                        if lo<R_[0]-.012 and hi<R_[1]+.02 and v['fill']<.25:
                            v['fill']=min(.25,(v['fill']+.05)*min(3,(R_[0]/max(lo,.03))**1.9) if v['fill']==0 else v['fill']*min(2.2,1+(R_[0]/max(lo,.03)-1)*2.6));ch=True
                        if not ch:break
                        q=agg(meas(v,T))
                v={k:round(x,3) for k,x in v.items()};out[s['id']].update(v=v,after=q)
                print(s['id'],s['state'],v,'before',agg(X),'after',tuple(round(x,2) for x in q) if q else None,flush=True)
                for j,t in enumerate(T[1:3]):
                    pass
        json.dump(out,open(f'{S}log/face_{mode}_{sc}.json','w'))
        if I:sheet(I,8,f'{S}boards/face_{sc}.jpg',L)
        P.close();print(sc,'done',flush=True)
def collect():
    F={}
    for j in sorted(glob.glob(S+'log/face_solve_*.json')):
        for k,x in json.load(open(j)).items():
            if x.get('v') and x['v']!=dict(gain=1,fill=0):F[k]=dict(gain=max(.42,x['v']['gain']),fill=min(.25,x['v']['fill']))
    json.dump(F,open(S+'facelight.json','w'),indent=0);print(len(F),'shots in facelight.json')
if __name__=='__main__':
    if sys.argv[1]=='collect':collect()
    else:main(sys.argv[1],sys.argv[2:] or [x for x in scenes() if x<'s90'])
