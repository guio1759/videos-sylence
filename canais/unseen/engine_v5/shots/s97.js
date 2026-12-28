// Thumbnails: two hero stills. Not part of the film (scenes from s90 on are never rendered by render.py).
import{T,V,rig,sm,mix,cl,PI,eyesOf,APOSES}from'./core.js';
// standing over the tent, both paws up: the outline everybody knows
APOSES.loom=(t,c)=>({...APOSES.rear(t,c),hd:[.10,0,.10],nk:.55,dgF:1,fl:[.42,.95,.30],fr:[-.42,.78,.30],jaw:.8,ear:[0,.2]});
import{shots as S3}from'./s03.js';
const TENT={set:'tent',state:'second_tent_june'};
const N12=S3.find(s=>s.id=='s03_12');
export const shots=[
/* A: she looks at us; the bear is on the wall behind her, larger than the tent */
{id:'s97_A',beats:[],t0:10,t1:11,...TENT,ok:['EYES'],
 relight:{rimI:3.0,rimC:[1,.78,.52],rimD:[30,18],sunI:6,hot:1.3,lmG:.62,grade:{exposure:.62,contrast:1.20,sat:1.24,vignette:.30,bloom:.22}},catch:1,face:{gain:1,fill:.22,eye:.2},
 async setup(c){const a=await c.actor('ada_island'),b=await c.actor('bear');c.set.setCoats([0]);
  for(const k in c.set.T_.parts)if(!['shell','frame','floor','guys'].includes(k))c.hide(c.set.T_.parts[k]);for(const o of c.set.in.second.children)c.hide(o);
  a.place(.36,.44,1.30).pose('alert').emotion('determined',1.25).stare(9,12);a.look([1.24,1.06,.05]);a.key('hd',[[0,[.05,0,.03]]]);
  c.set.T_.parts.shell.traverse(o=>{if(o.isMesh&&o.geometry.attributes.position.count<200)c.hide(o)});const r=c.rifle(a);a.pose('rifleHold',{});
  // the shadow: the real bear pressed flat on a clean sheet of canvas behind the poles, so that the outline is not bent by the roof
  c.set.T_.parts.shell.traverse(o=>{if(o.isMesh)c.hide(o)});
  const W=2048,H=1152,cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d'),q=g.createRadialGradient(W*.60,H*.50,40,W*.60,H*.5,W*.62);q.addColorStop(0,'#ffe9b0');q.addColorStop(.35,'#ffc25a');q.addColorStop(.75,'#e07a1c');q.addColorStop(1,'#7a3208');g.fillStyle=q;g.fillRect(0,0,W,H);
  let sd=5;const rn=()=>(sd=sd*16807%2147483647)/2147483647;for(let k=0;k<2600;k++){g.fillStyle=`rgba(${rn()<.5?'70,30,0':'255,240,200'},${.006+.012*rn()})`;if(k%2)g.fillRect(0,rn()*H,W,1+rn()*2);else g.fillRect(rn()*W,0,1+rn()*2,H)}for(const x of[.12,.37,.63,.88]){g.fillStyle='rgba(90,40,5,.35)';g.fillRect(x*W,0,5,H);g.fillStyle='rgba(255,240,200,.25)';g.fillRect(x*W+5,0,3,H)}
  const tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;const sheet=c.add(new T.Mesh(new T.PlaneGeometry(6.4,3.6).rotateY(PI/2),new T.MeshBasicMaterial({map:tx,fog:false,color:new T.Color(1.25,1.25,1.25)})));sheet.position.set(-1.56,1.30,-.15);sheet.castShadow=false;
  const B=c.shot.B||[.36,-2.12,'alert',1.28,0,1.85,1];b.lift=B[0];b.place(0,B[1],B[4]).pose(B[2]).jaw(1).look([0,B[5]??1.3,1.2],{w:B[6]??.6});const fl=c.add(new T.Group());fl.scale.set(.002,1,1);fl.position.x=-1.545;fl.add(b.holder);const dk=new T.MeshBasicMaterial({color:new T.Color(.115,.036,.008),fog:false,side:T.DoubleSide});b.group.traverse(o=>{if(o.isMesh){o.material=dk;o.castShadow=false}});
  c.after(()=>{b.group.scale.setScalar(b.scale*B[3]);fl.updateMatrixWorld(true)})},
 camera:t=>({pos:[1.24,1.00,.05],target:[-.60,1.20,.00],fov:47,focus:()=>0,focus:[.42,1.3,.40],aperture:.16}),post:{shadow:[-.8,1.1,0,3.6]}},
/* B: the pole, the rope, her face; and the man who walks away */
{...N12,id:'s97_B',beats:[],t0:123,t1:124,ok:['EYES'],text:[],
 async setup(c){await N12.setup(c);const K=await c.actor('knight_strong');K.path([{t:120,x:1.50,z:1.6},{t:123.8,x:1.55,z:3.02}],{gait:'walk'});K.look([-3.5,1.45,9]);K.emotion('neutral',1);c.K=K;if(globalThis.NOK)K.group.visible=false},
 relight:{...N12.relight,rimI:1.5,rimC:[1,.90,.80],rimD:[20,14],grade:{exposure:.80,contrast:1.26,sat:1.30,vignette:.34,shadowTint:[-.02,0,.03]}},face:{gain:.62,fill:0,skin:[1.12,1,.78,.8]},
 camera:t=>({pos:[1.92,1.18,5.35],target:[2.12,1.57,2.7],fov:27.5,focus:[2.5,1.5,2.75],aperture:.5})}
];
