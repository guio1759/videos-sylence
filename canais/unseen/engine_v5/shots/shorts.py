#!/usr/bin/env python3
"""Vertical shorts out of the film scenes. The film files are only read: own bundles (dist/v_sNN.js), own frames (frames/v916), nothing of the freeze changes.
   python3 shorts.py solve            automatic 9:16 framing of every segment -> v916.json (camera position, movement and light of the film; own aim and lens)
   python3 shorts.py look [s1 ..]     one low-res picture per segment -> boards/v_<short>.jpg
   python3 shorts.py render [-p 2]    1080x1920 pictures of all segments -> frames/v916/ (resumable, shared between shorts)
   python3 shorts.py make s1 ..       pictures + hook + captions + end card + audio -> /home/claude/filme/shorts/lightoller_sN.mp4
   Corrections by hand: v916_hand.json {"s03_13" or "s03_13@s1":{who:[actor keys],hv:head height in the frame,y:height of the face 0..1,x:0..1,fov,who:[] = no face: cx,cy point of the film frame in the middle, k height of the crop in film frame heights; span:margin}}"""
from lib import *
from multiprocessing import Process
A=R+'audio/shorts/';OUT=R+'shorts/';FR=S+'frames/v916/';W,H=1080,1920
def J(f,d=None):
    try:return json.load(open(f))
    except FileNotFoundError:return d
def shorts():return {f's{i}':json.load(open(f'{A}s{i}.json')) for i in range(1,9)}
def segs():
    """every picture segment: (short, index, shot, film time of its first frame, number of 24 fps frames)"""
    o=[]
    for k,d in shorts().items():
        for i,z in enumerate(d['segments']):
            if z['in'] is not None:f0,f1=round(z['t0']*24),round(z['t1']*24);o.append((k,i,z['shot'],z['in']+(f0/24-z['t0']),f1-f0))
    return o
def vbuild(sc):
    src=f"""import * as M from './{sc}.js';import {{boot}} from './core.js';
Promise.all([fetch('../audio/timeline.json').then(r=>r.json()),fetch('v916.json').then(r=>r.ok?r.json():{{}}).catch(()=>({{}}))]).then(async([t,V])=>{{window.VK=V;window.VSEG=null;
for(const s of M.shots){{s.text=[];s.fade=null;s.xfade=0;s.vertical=(t,c)=>{{const k=window.VSEG&&window.VK[window.VSEG];if(!k)return null;const K=k.k,e=Math.max(0,Math.min(1,(t-K[0][0])/((K[K.length-1][0]-K[0][0])||1)));let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const u=Math.max(0,Math.min(1,(t-K[i][0])/(K[i+1][0]-K[i][0]||1))),m=(a,b)=>a+(b-a)*u,o={{target:[0,1,2].map(j=>m(K[i][1][j],K[i+1][1][j])),fov:m(K[i][2],K[i+1][2])}};if(k.pos)o.pos=k.pos;if(k.roll!=null)o.roll=k.roll;return o}}}}
await boot([M],t)}}).catch(e=>console.error('BOOT '+e.stack));"""
    p=subprocess.run([ESB,'--bundle','--format=iife',f'--outfile={S}dist/v_{sc}.js','--log-level=warning','--sourcefile=entry.js','--loader=js'],input=src,text=True,capture_output=True,cwd=S)
    if p.returncode:sys.exit(p.stderr[:2000])
    open(f'{S}_v_{sc}.html','w').write(f'<body style="margin:0;background:#111"><script src="dist/v_{sc}.js"></script>')
class VP(Page):
    def __init__(s,sc,w,h):vbuild(sc);super().__init__('v_'+sc,w,h,rebuild=False)
    def seg(s,key):s.key=key;s.g.evaluate("k=>{window.VSEG=k}",key)
    def _open(s):
        super()._open()
        if getattr(s,'key',None):s.g.evaluate("k=>{window.VSEG=k}",s.key)
SOLVE="""async([id,t,h])=>{window.VSEG=null;await API.probe(id,t);const c=API.ctx(),o=c.shot.camera(t,c),V=(...a)=>new T.Vector3(...a),P=V(...o.pos),f=V(...o.target).sub(P).normalize(),r=f.clone().cross(V(0,1,0)).normalize(),u=r.clone().cross(f),tf=Math.tan(o.fov*Math.PI/360),L=[];
 for(const k in c.actors){const a=c.actors[k];if(!a.group.visible||!a.holder.visible)continue;const e=a.animal?a.at('head',[0,.1,.25]):a.at('eyes'),d=e.clone().sub(P),z=d.dot(f);if(z<.05)continue;const x=d.dot(r)/z/tf/16*9,y=d.dot(u)/z/tf,hs=(a.animal?.30*a.sc*a.scale:.24*a.k);L.push({k,x,y,z,hf:hs/(2*z*tf),hs,e:e.toArray(),an:!!a.animal})}
 const vis=L.filter(q=>Math.abs(q.x)<1&&Math.abs(q.y)<1.02);let S=h.who?L.filter(q=>h.who.some(w=>q.k.startsWith(w))):vis.filter(q=>!q.an&&q.hf>.05);if(!S.length&&!h.who)S=vis.filter(q=>q.hf>.05);
 const asp=9/16;let dir,fov;const D=V(...o.target).sub(P).length();
 if(h.at||!S.length){dir=f.clone().addScaledVector(r,((h.cx??.5)-.5)*2*tf*16/9).addScaledVector(u,(.5-(h.cy??.5))*2*tf).normalize();fov=h.fov||2*Math.atan(tf*(h.k||1.25))*180/Math.PI;return{target:P.clone().addScaledVector(dir,D).toArray(),fov,n:0,vis:vis.map(q=>q.k+' '+q.hf.toFixed(2))}}
 const m=V();S.forEach(q=>m.add(V(...q.e).sub(P).normalize()));m.normalize();const R=m.clone().cross(V(0,1,0)).normalize(),Uu=R.clone().cross(m);let w=0,hv=0;for(const q of S){const d=V(...q.e).sub(P),z=d.dot(m);w=Math.max(w,Math.abs(d.dot(R)/z)+q.hs*.62/z);hv=Math.max(hv,q.hs/z/2)}
 const want=h.hv||Math.min(.30,Math.max(.115,Math.max(...S.map(q=>q.hf))*.72));let tv=hv/want;if(S.length>1)tv=Math.max(tv,w/asp*(h.span||1.12));if(h.fov)tv=Math.tan(h.fov*Math.PI/360);
 const yy=h.y??.40,xx=h.x??.5;/* turn the camera so that the middle of the heads lands at (xx,yy) of the frame */const ax=Math.atan((xx-.5)*2*tv*asp),ay=Math.atan((.5-yy)*2*tv);dir=m.clone().applyAxisAngle(V(0,1,0),ax).normalize();const r2=dir.clone().cross(V(0,1,0)).normalize();dir.applyAxisAngle(r2,-ay);
 const d0=S.reduce((s,q)=>s+q.z,0)/S.length;return{target:P.clone().addScaledVector(dir,d0).toArray(),fov:2*Math.atan(tv)*180/Math.PI,n:S.length,vis:vis.map(q=>q.k+' '+q.hf.toFixed(2)),used:S.map(q=>q.k)}}"""
def solve(only=None):
    hand=J(S+'v916_hand.json',{});V=J(S+'v916.json',{}) if only else {};G={}
    for z in segs():
        if not only or any(z[2].startswith(o) for o in only):G.setdefault(z[2][:3],[]).append(z)
    if not os.path.exists(S+'v916.json'):open(S+'v916.json','w').write('{}')
    for sc in sorted(G):
        P=VP(sc,64,114)
        for k,i,sh,t,n in G[sc]:
            h={**hand.get(sh,{}),**hand.get(f'{sh}@{k}',{}),**hand.get(f'{sh}@{k}.{i}',{})};K=[];info=None
            if h.get('film') is not None:h['who']=[]
            T=[t+(n-1)/24*u for u in((0,.5,1) if n>30 else (0,1))]
            for u,q in zip((0,.5,1) if len(T)>2 else (0,1),T):info=P.ev(SOLVE,[sh,q,{a:(b[0]+(b[1]-b[0])*u if isinstance(b,list) and a!='who' else b) for a,b in h.items()}]);K.append([q,info['target'],info['fov']])
            if h.get('lock'):K=[[a[0],K[0][1],K[0][2]] for a in K]
            V[f'{k}.{i}']=dict(k=K,shot=sh,**{x:h[x] for x in('pos','roll') if x in h});print(f'{k}.{i}',sh,'fov',[round(x[2],1) for x in K],'used',info.get('used'),'in view',info['vis'],flush=True)
        P.close()
    json.dump(V,open(S+'v916.json','w'))
def look(names,u=.5,w=270):
    Z=[z for z in segs() if z[0] in names];I={};G={}
    for z in Z:G.setdefault(z[2][:3],[]).append(z)
    for sc in G:
        P=VP(sc,w,w*16//9)
        for k,i,sh,t,n in G[sc]:P.seg(f'{k}.{i}');P.tidy(sh,12,400);I[k,i]=P.img(sh,[t+int((n-1)*u)/24])[0]
        P.close()
    for k in names:
        q=sorted(x for x in I if x[0]==k);sheet([I[x] for x in q],8,f'{S}boards/v_{k}.jpg',[f"{x[1]} {shorts()[k]['segments'][x[1]]['shot']}" for x in q],q=90)
if __name__=='__main__':
    c=sys.argv[1];a=[x for x in sys.argv[2:] if x[0]!='-']
    if c=='solve':solve(a or None)
    elif c=='look':look(a or list(shorts()))
    else:
        import shorts2;shorts2.run(c,a)
