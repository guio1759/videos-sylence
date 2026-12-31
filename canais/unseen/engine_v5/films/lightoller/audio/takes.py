"""Generate all takes and choose the best per line by measurement. -> pick.json (every take ranked, for audit)"""
import sys,json,os,re; sys.path[:0]=['/home/claude/filme/audio']
import numpy as np, soundfile as sf, parselmouth, concurrent.futures as cf
from tts import say; from lines import LINES,PINS; import listen as E
NEU={'Algenib':106,'Alnilam':133,'en-GB:Charon':118,'en-GB:Orus':141,'en-GB:Puck':128,'en-GB:Zubenelgenubi':132,'en-GB:Alnilam':134,'en-GB:Schedar':142,'en-GB:Umbriel':135,'en-GB:Algieba':90,'en-GB:Sadachbia':122,'en-GB:Fenrir':160}
P='/home/claude/work/feat.json'; FE=json.load(open(P)) if os.path.exists(P) else {}
def feats(f,text,full=True):
    if f in FE and ('wer' in FE[f] or not full): return FE[f]
    s=parselmouth.Sound(f); v0=60 if 1 else 0; q=s.to_pitch(None,60,500).selected_array['frequency']; v=q[q>0]; med=np.median(v); v=v[(v>med*.45)&(v<med*2.3)]
    x,sr=sf.read(f); n=int(.01*sr); e=np.sqrt(np.maximum(1e-12,(x[:len(x)//n*n].reshape(-1,n)**2).mean(1))); db=20*np.log10(e/np.percentile(e,97)); on=db>-34; i=np.where(on)[0]; gaps=[];c=0
    for k in range(i[0],i[-1]+1):
        if on[k]:
            if c>=12: gaps.append(c*.01)
            c=0
        else: c+=1
    sp=(i[-1]-i[0]+1)*.01-sum(gaps); W=len(E.words_of(text)); st=12*np.log2(v/np.median(v)); d=np.abs(np.diff(x)); 
    q=dict(f0=float(np.median(v)),rng=float(np.percentile(st,95)-np.percentile(st,5)),wps=W/sp,sp=sp,gaps=gaps,peak=float(np.abs(x).max()),end=float(12*np.log2(np.median(v[-12:])/np.median(v))) if len(v)>24 else 0,tail=float(db[-3:].mean()))
    if full:
        al=E.align(f,text); t,lp=E.asr(f); q.update(worst=float(min(a[4] for a in al)),asr=t,lp=float(lp),wer_=0,wer=E.wer(re.sub(r'\[.*?\]','',text),t))
    FE[f]=q; return q
RISE=('too soon?','a gun, sir','can you take','Dad?')   # questions that must rise
def cost(f,L,full=True):
    q=feats(f,L['variants'][0],full); w,o,r=L['want']; c=0
    if full: q=dict(q,wer=E.wer(L['variants'][0],q['asr'])); FE[f]=q
    if any(k in L['variants'][0] for k in RISE): c+=1.2*max(0,2.5-q['end'])
    if full: c+=25*q['wer']+(6 if q['wer']>0 else 0)+4*max(0,-.35-q['lp'])+1.2*max(0,-q['worst']-1.5)
    md=np.median([feats(say(*j),L['variants'][0],False)['wps'] for j in jobs(L)]); w=(w*md)**.5; c+=9*abs(np.log(q['wps']/w)); c+=.9*abs(12*np.log2(q['f0']/NEU[L['voice']])-o); c+=.16*abs(q['rng']-r)*(1 if q['sp']>1 else .5)
    c+=3*max(0,(max(q['gaps']) if q['gaps'] else 0)-1.2)+(5 if q['tail']>-25 else 0)
    return c
def jobs(L): return [(v,L['voice'],r,k) for v in L['variants'] for r in L['rates'] for k in range(L['n'])]
if __name__=='__main__':
    only=sys.argv[1:]; al=[(b,i,L) for b,ls in LINES.items() for i,L in enumerate(ls) if not only or b in only]
    with cf.ThreadPoolExecutor(4) as ex: list(ex.map(lambda a:say(*a),[j for _,_,L in al for j in jobs(L)]))
    print('takes ready',flush=True); PK=json.load(open('/home/claude/filme/audio/pick.json')) if os.path.exists('/home/claude/filme/audio/pick.json') else {}
    for b,i,L in al:
        J=sorted(jobs(L),key=lambda j:cost(say(*j),L,False))[:3]; rk=sorted((float(cost(say(*j),L)),say(*j),j[0],j[2]) for j in J)
        if rk[0][0]>7 or FE[rk[0][1]]['wer']>0: J=sorted(jobs(L),key=lambda j:cost(say(*j),L,False))[:7]; rk=sorted((float(cost(say(*j),L)),say(*j),j[0],j[2]) for j in J)
        q=FE[rk[0][1]]
        PK[f'{b}.{i}']=dict(file=rk[0][1],text=rk[0][2],rate=rk[0][3],cost=round(rk[0][0],2),**{k:q[k] for k in('f0','rng','wps','sp','gaps','worst','asr','lp','wer')},alts=[(round(c,2),f) for c,f,_,_ in rk[1:6]],ntakes=len(jobs(L)))
        print(f"{b}.{i}",round(rk[0][0],1),f"n{len(jobs(L))} f0 {q['f0']:.0f} rng {q['rng']:.0f} wps {q['wps']:.2f} wer {q['wer']:.2f} worst {q['worst']:.1f} |",q['asr'],flush=True)
        json.dump(FE,open(P,'w')); json.dump(PK,open('/home/claude/filme/audio/pick.json','w'),indent=1,ensure_ascii=False)
    for k,(t,r,n) in PINS.items():      # hand-picked takes win
        b,i=k.split('.'); L=LINES[b][int(i)]; f=say(t,L['voice'],r,n); q=feats(f,t); PK[k].update(file=f,text=t,rate=r,pinned=True,**{z:q[z] for z in('f0','rng','wps','sp','gaps','worst','asr','lp')},wer=0.)
    json.dump(PK,open('/home/claude/filme/audio/pick.json','w'),indent=1,ensure_ascii=False)
