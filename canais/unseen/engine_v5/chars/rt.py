# regression: planted feet, determinism, frame time
from dm import *
import sys;sys.argv=['x','n'];exec(open("act_ada.py").read().split("if sys.argv[1]=='sheet'")[0])
with Stage() as s:
    s.setup('ada_island',JS)
    print(s.g.evaluate("""()=>{const c=C.ada_island,v=C.vic;const w=(o,b)=>{const p=new T.Vector3();o.B[b].getWorldPosition(p);return p};let mx=0;for(const k of['l','r']){let pr=null;for(let i=0;i<328;i++){const t=i/24;c.update(t);const f=c._foot(k,t),q=c._pose(t),p=w(c,'ball_'+k),pl=f.y==0&&f.pitch==0&&!f.swing&&q.lift[k=='l'?0:1]==0;if(pl&&pr)mx=Math.max(mx,Math.hypot(p.x-pr.x,p.z-pr.z)*24);pr=pl?p:null}}
     const sn=(o,t)=>{o.update(t);return JSON.stringify(Object.values(o.B).map(b=>b.quaternion.toArray().map(x=>+x.toFixed(8))))};const a=sn(c,10.7),b=sn(v,10.7);sn(c,1);sn(c,12);sn(v,2);const nan=a.includes('null');return{plantedSlide_mps:mx,det:a===sn(c,10.7),detCat:b===sn(v,10.7),nan}}"""))
    s.setup('ada_island',"")
    for n,o in(('ada AO',{}),('ada noAO',{'noao':1})):
        r=[]
        for i in range(4):s.shot(1+i*.1,1920,1080,[1,1.3,3.2],[0,.7,0],28,**o);r.append(round(s.ms))
        print(n,r)
    s.setup('knight_strong',"c.place(.9,0)",0);s.setup('vic',"c.place(-.7,.2)",0);r=[]
    for i in range(4):s.shot(1+i*.1,1920,1080,[1,1.3,3.6],[0,.8,0],32);r.append(round(s.ms))
    print('ada+knight+cat AO',r)
