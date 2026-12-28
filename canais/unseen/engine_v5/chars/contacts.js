// Contact library. Every helper only declares: pure functions of the film time t, any order, any frame.
// Common options: w=[[t,0..1],...] when the contact holds (default always). Points and directions are in world space and may be functions of t.
import*as T from'three';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a||1e-9));return x*x*(3-2*x)},mix=(a,b,u)=>a+(b-a)*u;
const val=(v,t)=>typeof v=='function'?v(t):v,v3=v=>v.isVector3?v.clone():V(...v),A=v=>[v.x,v.y,v.z],P=(v,t)=>v3(val(v,t)),ON=[[-1e8,1]],other=s=>s=='L'?'R':'L';
/* unit axes of a character at time t: f forward, l its left */
const ax=(c,t)=>{const y=c._root(t).yaw;return{f:V(Math.sin(y),0,Math.cos(y)),l:V(Math.cos(y),0,-Math.sin(y)),u:V(0,1,0)}};
const lin=(c,t,l,u,f)=>{const a=ax(c,t);return A(a.l.multiplyScalar(l).addScaledVector(a.u,u).addScaledVector(a.f,f))};
/* posed joints of another character at t, in world space (updates it first when needed) */
export function jointOf(c,name,t){if(c._ut!==t)c.update(t);return c.X[name].clone().applyMatrix4(c.group.matrixWorld)}
const qOf=(c,name,t)=>{if(c._ut!==t)c.update(t);return c.group.getWorldQuaternion(new T.Quaternion()).multiply(c.D[name])};
const sg=S=>S=='L'?1:-1,lo=S=>S.toLowerCase();

/* PENCIL ON A PAGE. at: where the lead touches; u: direction of the writing line; n: page normal; len: lead to finger tips (m). Put the pencil in c.sock.Rc: origin between the finger tips, +y towards the blunt end */
export function pencilOn(c,o){const S=o.side??'R',s=-sg(S),u=t=>P(o.u??lin(c,t,-1,0,0),t).normalize(),n=t=>P(o.n??[0,1,0],t).normalize(),v=t=>n(t).cross(u(t)).multiplyScalar(1);
 return c.contact(S,{shape:'pencil',ref:'pinch',len:o.len??.034,at:o.at,w:o.w??ON,f:t=>A(v(t).multiplyScalar(.72).addScaledVector(u(t),-.62*s).addScaledVector(n(t),-.30)),n:t=>A(n(t).multiplyScalar(-.72).addScaledVector(u(t),-.62*s))})}
/* a line of small handwriting: pencilOn(c,{at:writing({from:[x,y,z],u:[1,0,0],n:[0,1,0],len:.12,t0,t1})}) */
export const writing=o=>t=>{const q=cl((t-o.t0)/(o.t1-o.t0)),u=P(o.u,0),n=P(o.n??[0,1,0],0),v=n.clone().cross(u),on=q>0&&q<1?1:0,w=o.size??.004;const lift=on*Math.max(0,Math.sin(t*5.1)-.86)*.03;return A(P(o.from,0).addScaledVector(u,o.len*q+on*w*.5*Math.sin(t*19)).addScaledVector(v,on*w*(.7*Math.sin(t*23+1)+.4*Math.sin(t*13))).addScaledVector(n,lift))};
/* NEEDLE. at: the needle's point, dir: where it points. Needle object in c.sock.Rc (point at -y*len) */
export function needleAt(c,o){const S=o.side??'R',s=sg(S);return c.contact(S,{shape:'needle',ref:'pinch',len:o.len??.022,at:o.at,w:o.w??ON,f:o.f??(t=>lin(c,t,-s*.72,-.25,.62)),n:o.n??(t=>lin(c,t,-s*.45,-.62,-.55))})}
/* PINCH an edge, a flap, a page corner, a thread: at on the edge, dir: from the hand towards the thing, n: the side the palm looks to */
export function pinchEdge(c,o){const S=o.side??'R',s=sg(S);return c.contact(S,{shape:o.shape??'edge',ref:'pinch',at:o.at,w:o.w??ON,f:o.dir??(t=>lin(c,t,-s*.35,-.1,.9)),n:o.n??(t=>lin(c,t,-s*.35,-.9,-.1))})}
/* THUMB ALONG A CREASE from a to b between t0 and t1 on a surface with normal n; the other fingers stay under or beside it */
export function thumbRun(c,o){const S=o.side??'R',s=sg(S),q=t=>sm(o.t0,o.t1,t),n=t=>P(o.n??[0,1,0],t).normalize(),d=t=>P(o.b,t).sub(P(o.a,t)).normalize();return c.contact(S,{shape:'crease',ref:'thumb',w:o.w??ON,at:t=>A(P(o.a,t).lerp(P(o.b,t),q(t)).addScaledVector(n(t),.007*c.k)),f:o.f??(t=>lin(c,t,-s*.80,-.05,.6)),n:o.palm??(t=>A(n(t).multiplyScalar(-.75).add(v3(lin(c,t,-s*.35,0,-.35)))))})}
/* CUP BY THE HANDLE: at = middle of the handle, out = direction from the cup to the handle (default: to the side of the hand) */
export function cupHandle(c,o){const S=o.side??'R',s=sg(S);return c.contact(S,{shape:'handle',ref:'pinch',at:o.at,w:o.w??ON,f:o.f??(t=>lin(c,t,-s*.80,.02,.60)),n:o.n??(t=>lin(c,t,-s*.60,-.10,-.80))})}
/* BOWL OR CUP IN BOTH HANDS: at = centre at the height of the hands, r = radius there */
export function bowl2(c,o){const r=o.r??.065;for(const S of['L','R']){const s=sg(S);c.contact(S,{shape:o.shape??'bowl',ref:'palm',w:o.w??ON,at:t=>A(P(o.at,t).add(v3(lin(c,t,s*(r*.80+.008),-(o.drop??r*.62),-r*.30)))),f:t=>lin(c,t,-s*.42,-.12,.88),n:t=>lin(c,t,-s*.66,.72,.10)})}return c}
/* OPEN BOOK or a held page: at = centre, width, up = top edge direction, n = where the page looks (to the reader). Thumbs on the page, fingers behind */
export function bookHands(c,o){const W=(o.width??.22)/2,n=t=>P(o.n??lin(c,t,0,.8,-.6),t).normalize(),up=t=>P(o.up??lin(c,t,0,.6,.8),t).normalize(),sd=t=>v3(lin(c,t,1,0,0));for(const S of o.sides??['L','R']){const s=sg(S);c.contact(S,{shape:'book',ref:'pinch',w:o.w??ON,at:t=>A(P(o.at,t).addScaledVector(sd(t),s*(W-.018)).addScaledVector(up(t),-(o.low??.02)).addScaledVector(n(t),-(o.thick??.008))),f:t=>A(up(t).multiplyScalar(.62).addScaledVector(sd(t),-s*.74).addScaledVector(n(t),-.12)),n:t=>A(n(t))})}return c}
/* HAND ON HAND. b's hand rests palm down at `at` (on a bed, a knee, a table; normal up), a lays the palm on its back and closes the fingers round it.
   at omitted: a follows b's hand wherever b's own acting takes it. pat: small slow squeeze 0..1 */
export function holdHands(a,b,o={}){const S=o.a??'R',B=o.b??'L',w=o.w??ON,up=t=>P(o.up??[0,1,0],t).normalize();
 if(o.at){const bf=t=>P(o.bf??lin(b,t,-sg(B)*.35,0,.94),t);b.contact(B,{shape:o.bShape??'rest',ref:'palm',w:o.bw??w,at:t=>A(P(o.at,t).addScaledVector(up(t),.006*b.k)),f:t=>A(bf(t)),n:t=>A(up(t).negate())})}
 const fr=t=>{const q=qOf(b,'hand_'+lo(B),t),m=b.J['middle_01_'+lo(B)].clone().sub(b.J['hand_'+lo(B)]);return{h:jointOf(b,'hand_'+lo(B),t),f:m.clone().normalize().applyQuaternion(q),L:m.length()*b.scale,n:b.rest[lo(B)].palm.clone().negate().applyQuaternion(q)}};
 // a's fingers cross b's hand towards the far edge, seen from a
 const cross=t=>{const F=fr(t),y=F.n.clone().cross(F.f).normalize(),me=jointOf0(a,t),d=F.h.clone().sub(me);if(y.dot(d)<0)y.negate();return{F,y:y.multiplyScalar(.90).addScaledVector(F.f,o.slant??.30).normalize()}};
 const sq=t=>(o.pat??.3)*.10*Math.max(0,Math.sin(t*1.7));
 const sh=SH.clasp;a.shape(S,sh,{t:w[0][0],blend:.4});
 a.contact(S,{ref:'palm',w,at:t=>{const{F,y}=cross(t);return A(F.h.clone().addScaledVector(F.f,F.L*(o.along??.72)).addScaledVector(F.n,(.0125+.002-.003*sq(t))*b.k).addScaledVector(y,-.004*a.k))},f:t=>A(cross(t).y),n:t=>A(cross(t).F.n.negate())});return a}
const jointOf0=(c,t,y=.6)=>{const r=c._root(t);return V(r.x,y,r.z)};
const SH={back:{f:[[.10,.16,.10,.35],[.10,.18,.10,0],[.12,.18,.10,.25],[.14,.20,.12,.45]],th:[.0,.05,.05,-.05]},clasp:{f:[[.50,.62,.36,.10],[.54,.66,.38,0],[.56,.68,.38,.05],[.56,.70,.40,.10]],th:[.42,.42,.30,.12]},hang:{f:[[.10,.35,.22,.05],[.12,.38,.24,0],[.14,.40,.24,.05],[.18,.40,.24,.08]],th:[.10,.18,.12,.10]}};
/* HAND ON SOMEBODY'S SHOULDER. b's shoulder bS ('L'|'R' or 'near'|'far' seen from a). far = the arm goes behind b's back and the hand shows on the other shoulder */
export function handOnShoulder(a,b,o={}){const S=o.side??'R',w=o.w??ON;const bs=t=>{if(o.on=='L'||o.on=='R')return o.on;const m=V(a._root(t).x,0,a._root(t).z),d=q=>{const p=jointOf(b,'upperarm_'+q,t);p.y=0;return p.distanceTo(m)},n=d('l')<d('r')?'L':'R';return o.on=='far'?other(n):n};
 const T0=o.w?.find(k=>k[1]>0)?.[0]??0,Bs=()=>bs(T0),fr=t=>{const B=Bs(),s=sg(B),q=qOf(b,'spine_03',t),p=jointOf(b,'upperarm_'+lo(B),t);return{p,s,x:V(s,0,0).applyQuaternion(q),y:V(0,1,0).applyQuaternion(q),z:V(0,0,1).applyQuaternion(q)}};const far=o.on=='far',k=()=>b.k*b.scale;
 return a.contact(S,{shape:o.shape??SH.hang,ref:'palm',w,at:t=>{const F=fr(t);return A(F.p.addScaledVector(F.x,(far?.030:.004)*k()+(far?.024:0)).addScaledVector(F.y,(far?.028:.045)*k()+(far?.012:.006)).addScaledVector(F.z,(far?-.012:-.006)*k()))},
  f:o.f??(t=>{const F=fr(t);return far?A(F.x.multiplyScalar(.35).addScaledVector(F.y,-.55).addScaledVector(F.z,.72)):A(F.z.multiplyScalar(-.70).addScaledVector(F.y,-.12).addScaledVector(jointOf0(a,t).sub(F.p).setY(0).normalize(),-.8))}),
  n:o.n??(t=>{const F=fr(t);return far?A(F.x.multiplyScalar(-.92).addScaledVector(F.y,-.35)):A(F.y.multiplyScalar(-1).addScaledVector(F.x,-.25))})})}
/* PALM ON SOMEBODY'S BACK (hug, comfort). u: 0 waist .. 1 between the shoulders, x: sideways from the spine (m, + = b's left), th: half thickness of b's body with clothes */
export function handOnBack(a,b,o={}){const S=o.side??'R',k=b.k*b.scale,fr=t=>{const q=qOf(b,'spine_03',t),p=jointOf(b,'spine_01',t).lerp(jointOf(b,'neck_01',t),.10+.72*val(o.u??.6,t)),x=V(1,0,0).applyQuaternion(q),y=V(0,1,0).applyQuaternion(q),z=V(0,0,1).applyQuaternion(q),me=jointOf0(a,t).sub(p),sd=Math.sign(me.dot(x)*0+(S=='L'?1:-1)*(ax(a,t).l.dot(x)))||1;return{p,x,y,z,sd}};
 return a.contact(S,{shape:o.shape??SH.back,ref:'palm',lean:false,w:o.w??ON,at:t=>{const F=fr(t),X=val(o.x??0,t);return A(F.p.addScaledVector(F.x,X).addScaledVector(F.z,-((o.th??.098)*k+.010)+Math.abs(X)*.25).addScaledVector(F.y,(o.pat??0)*.012*Math.sin(t*3.2)))},f:t=>{const F=fr(t);return A(F.x.multiplyScalar(-F.sd*.93).addScaledVector(F.y,o.tilt??.28).addScaledVector(F.z,-.10))},n:t=>A(fr(t).z)})}
/* SLEEVE / ARM GRAB: a closes the hand round b's forearm (u 0 elbow .. 1 wrist) or upper arm (part:'upper') */
export function grabArm(a,b,o={}){const S=o.side??'R',B=o.on??'L',b_=lo(B),u=o.u??.62,up=o.part=='upper',J=up?['upperarm_','lowerarm_']:['lowerarm_','hand_'],w=o.w??ON;const fr=t=>{const p=jointOf(b,J[0]+b_,t),q=jointOf(b,J[1]+b_,t),d=q.clone().sub(p).normalize(),c=p.lerp(q,u),me=jointOf0(a,t,1.25*a.k).sub(c);me.addScaledVector(d,-me.dot(d)).normalize();const top=V(0,1,0);top.addScaledVector(d,-top.dot(d));const n=me.clone().multiplyScalar(.55).addScaledVector(top,.7).normalize();return{c,d,n}};
 return a.contact(S,{shape:o.shape??'wrap',ref:'palm',w,at:t=>{const F=fr(t);return A(F.c.addScaledVector(F.n,(o.r??(up?.052:.040))*b.k*b.scale))},f:t=>{const F=fr(t),y=F.d.clone().cross(F.n);if(y.dot(jointOf0(a,t,1.25*a.k).sub(F.c))>0)y.negate();return A(y.addScaledVector(F.d,.15))},n:t=>A(fr(t).n.negate())})}
/* "THIS TALL": flat palm down at height h, x metres to the side and z in front of the character */
export function showHeight(c,o){const S=o.side??'R',s=sg(S),k=c.k;c.elbow(S,t=>lin(c,t,s*.55,-.8,-.2),{w:o.w??ON});return c.contact(S,{shape:'flat',ref:'palm',w:o.w??ON,at:t=>{const r=c._root(t);return A(V(r.x,(o.h??.9)+.006*Math.sin(t*2.6),r.z).add(v3(lin(c,t,s*(o.x??.34*k),0,o.z??.30*k))))},f:t=>lin(c,t,s*.25,0,.97),n:()=>[0,-1,0]})}
/* POLE, ROPE, LADDER RUNG: closed hand on a cylinder. from = side of the pole the palm sits on (default: the side of the character) */
export function gripPole(c,o){const S=o.side??'R',s=sg(S),r=o.r??.02,d=t=>P(o.axis??[0,1,0],t).normalize(),n=t=>{const v=P(o.from??lin(c,t,s*.75,0,-.66),t),a=d(t);return v.addScaledVector(a,-v.dot(a)).normalize()};c.shape(S,gripShape(c,S,r),{t:(o.w??ON)[0][0]});
 return c.contact(S,{ref:'palm',w:o.w??ON,at:t=>A(P(o.at,t).addScaledVector(n(t),r)),f:t=>{const y=d(t).cross(n(t));if(y.dot(v3(lin(c,t,-s*.5,0,.85)))<0)y.negate();return A(y)},n:t=>A(n(t).negate())})}
export function gripShape(c,S,r){const g=c.gripCurl(S,r),e=.55+.45*g,f=[g*1.25,g*1.55*e,g*1.05*e];return{f:[[...f,0],[...f,0],[...f,0],[f[0]*1.05,f[1],f[2],0]],th:[.34+.2*g,.30+.2*g,.30,.40]}}
/* ROPE ROUND A POLE: one hand keeps the rope on the pole, the other carries the end round it (turns from t0 to t1). Returns end(t) = where the rope leaves the hand */
export function windRope(c,o){const S=o.side??'R',B=other(S),s=sg(S),r=o.r??.03,R=r+(o.reach??.060),w=o.w??ON,ph=t=>(o.turns??2)*2*Math.PI*cl((t-o.t0)/(o.t1-o.t0)),at=t=>{const a=ph(t),x=ax(c,t),p=P(o.at,t);return p.addScaledVector(x.l,s*R*Math.cos(a)).addScaledVector(x.f,-R*.9*Math.sin(a)*1).addScaledVector(x.u,.016*ph(t)/6.28-.02)};
 gripPole(c,{side:B,at:t=>A(P(o.at,t).add(V(0,-.07*c.k,0))),axis:o.axis,r:r+.006,w});c.contact(S,{shape:'pinch',ref:'pinch',w,at:t=>A(at(t)),f:t=>{const x=ax(c,t);return A(x.f.multiplyScalar(.80).addScaledVector(x.l,-s*.45).addScaledVector(x.u,.10))},n:t=>lin(c,t,-s*.75,-.55,0)});return t=>A(at(t))}
/* FINGER THROUGH A HOLE (tin can, glove, net): the index tip reaches `at` travelling along dir; push = depth(t) in metres */
export function fingerThrough(c,o){const S=o.side??'R',s=sg(S),d=t=>P(o.dir??lin(c,t,-s,0,.1),t).normalize();return c.contact(S,{shape:'poke',ref:'index',w:o.w??ON,at:t=>A(P(o.at,t).addScaledVector(d(t),val(o.push??.02,t))),f:t=>A(d(t)),n:o.n??(t=>lin(c,t,-s*.1,-.95,-.2))})}
/* STEEL TRAP: one hand on each spring. at = pan centre, dir = axis through both springs, half = pan to spring; down(t) 0..1 = springs pressed */
export function setTrap(c,o){const h=o.half??.13;for(const S of['L','R']){const s=sg(S),d=t=>{const v=P(o.dir??lin(c,t,1,0,0),t).normalize();if(v.dot(v3(lin(c,t,1,0,0)))<0)v.negate();return v};c.contact(S,{shape:'press',ref:'palm',w:o.w??ON,at:t=>A(P(o.at,t).addScaledVector(d(t),s*h).add(V(0,(o.y??.035)*(1-.55*val(o.down??0,t))+.010*c.k,0))),f:t=>lin(c,t,-s*.30,-.42,.86),n:t=>lin(c,t,-s*.05,-.95,-.30)});c.elbow(S,t=>lin(c,t,s*.75,.1,-.5),{w:(o.w??ON).map(k=>[k[0],k[1]*.7])})}return c}
/* PALM ON A SURFACE (table, bed, window, wall, fur, someone's back) */
export function palmOn(c,o){const S=o.side??'R',s=sg(S);return c.contact(S,{shape:o.shape??'drape',ref:'palm',at:o.at,w:o.w??ON,f:o.f??(t=>lin(c,t,-s*.25,-.05,.95)),n:o.n??[0,-1,0]})}
/* CAP OFF: the hand takes the cap at t0 by the peak, lifts it forward and up, and brings it down to the chest by t1, always in front of and never across the face. After t0 the real cap leaves the head and stays in the hand */
export function capOff(c,o={}){const S=o.side??'R',s=sg(S),t0=o.t0??0,t1=o.t1??t0+1.1,k=c.k,rt=o.reach??.55;
 const HD=(t,x,y,z)=>c.face('brow').add(V(x,y,z).multiplyScalar(k)).applyQuaternion(c._D.head).add(c._X.head),CH=(t,x,y,z)=>V(x,y,z).multiplyScalar(k).applyQuaternion(c._D.spine_03).add(c._X.spine_03);
 // the real edge of the peak on the side of the hand
 let pk=null;const PK=t=>{if(!pk){const g=c.hatMesh?.geometry.attributes.position;if(!g)return HD(t,s*.026,.058,.112);let b=-9;for(let i=0;i<g.count;i++){const q=g.getZ(i)+.55*s*g.getX(i);if(q>b){b=q;pk=V(g.getX(i),g.getY(i),g.getZ(i))}}pk.sub(c.J.head);pk.x*=.92;pk.z-=.006}return pk.clone().applyQuaternion(c._D.head).add(c._X.head)},pD=(t,x,y,z)=>PK(t).add(V(x,y,z).multiplyScalar(k).applyQuaternion(c._D.head));
 const Kp=[[0,t=>PK(t)],[.30,t=>pD(t,s*.012,.045,.085)],[.62,t=>pD(t,s*.110,-.11,.190)],[1,t=>CH(t,s*.120,o.low??.06,.335)]];
 const pos=t=>{const u=cl((t-t0)/(t1-t0));let i=0;while(i<Kp.length-2&&u>Kp[i+1][0])i++;const a=Kp[Math.max(0,i-1)][1](t),b=Kp[i][1](t),d=Kp[i+1][1](t),e=Kp[Math.min(Kp.length-1,i+2)][1](t);let q=(u-Kp[i][0])/(Kp[i+1][0]-Kp[i][0]);if(i==0)q=q*q*(2-q);if(i==Kp.length-2)q=1-(1-q)*(1-q)*(1+q)*1;q=cl(q);return new T.CatmullRomCurve3([a,b,d,e]).getPoint((1+q)/3)};
 const wd=v=>{const r=c._r,m=new T.Matrix4().makeRotationY(r.yaw);return v.multiplyScalar(c.scale).applyMatrix4(m).add(V(r.x,0,r.z))},e=t=>sm(t0+.15*(t1-t0),t1,t);
 c.contact(S,{lean:false,shape:'edge',ref:'pinch',w:[[t0-rt,0],[t0,1],...(o.w1!=null?[[o.w1,1],[o.w1+.5,0]]:[])],at:t=>A(wd(pos(t))),f:t=>A(v3(lin(c,t,-s*.45,.62,-.30)).lerp(v3(lin(c,t,-s*.88,.05,.30)),e(t))),n:t=>A(v3(lin(c,t,-s*.45,-.35,-.80)).lerp(v3(lin(c,t,-s*.10,-.25,-.95)),e(t)))});
 c.elbow(S,t=>lin(c,t,s*.75,-.65,0),{w:[[t0-rt,0],[t0,1]]});c.capo={S,t0};c.hat(true);return c}
export function _cap(c,t){const q=c.capo,h=c.hatMesh;if(!h||(q.obj&&!q.rel))return;if(!q.obj){const g=h.geometry.clone();for(const n of['skinIndex','skinWeight'])g.deleteAttribute(n);const hi=h.morphTargetDictionary;g.morphAttributes={};q.obj=new T.Mesh(g,h.material);q.obj.castShadow=q.obj.receiveShadow=true;q.obj.frustumCulled=false;q.obj.matrixAutoUpdate=false;q.obj.visible=false;c.group.add(q.obj);
  c.update(q.t0);const s=lo(q.S),M=(n)=>new T.Matrix4().compose(c.X[n],c.D[n],V(1,1,1));q.rel=M('hand_'+s).invert().multiply(M('head')).multiply(new T.Matrix4().makeTranslation(-c.J.head.x,-c.J.head.y,-c.J.head.z));c.update(t);return}
 const on=t>=q.t0;h.visible=!on;c.hatOn=true;q.obj.visible=on;if(on){const s=lo(q.S);q.obj.matrix.compose(c.X['hand_'+s],c.D['hand_'+s],V(1,1,1)).multiply(q.rel);q.obj.updateMatrixWorld(true)}}
