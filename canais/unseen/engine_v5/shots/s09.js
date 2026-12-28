// Scene 9, eight weeks alone. Beach: sea is behind us or LEFT. Ice: danger comes from the far end of the lens (+z).
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,plume,makeLine,walkTracks}from'./core.js';
import{pencilOn,pinchEdge,gripPole,palmOn,needleAt}from'../chars/char.js';
const JUNE={set:'beach_camp',state:'june_morning'},JULY={set:'beach_camp',state:'july_august'},ICE={set:'snowfield',state:'july'},DESK={set:'desk',state:'london1923'},AUG={set:'tent',state:'second_tent_august'};
const actor=async(c,id,key)=>{const a=await c.actor(id,key);a.gr=null;delete a._root;return a};
const X0=4.6,Z0=-4.4,A={x:X0-.2,z:Z0+4.1};// her place in the snow, the same as in s01
const SUN={sun:[-64,10],sunC:[1,.73,.44],sunI:6.2,ambI:1.0,hor:[1.25,1.0,.82],glow:1.2,rimI:1.3,rimC:[.90,.92,1],rimD:[60,22],fog:{c:[.40,.48,.60],s:[1.15,.80,.50],d:.0011,h:.006,start:6},grade:{exposure:.98,contrast:1.14,sat:1.12,shadowTint:[-.010,.0,.024],highTint:[.012,.004,-.008],bloom:.14,vignette:.24}};
const FACE=(az,I=1.2,col=[1,.90,.80],el=16)=>({rimI:I,rimC:col,rimD:[az,el]});
const TOP=2.785,PX=4.9,PZ=-8.4;// deck of the lookout
const near=(c,p,I=.4,col=[1,.90,.76])=>{const l=c.add(new T.PointLight(0xffffff,I,3,1.5));l.color.setRGB(...col);l.position.set(...p);return l};
/** field glasses: on the eyes, or down at the chest, by a 0..1 function (0 = eyes) */
const glasses=(c,a,down,one=()=>0)=>{const g=c.prop('field_glasses',null);a.sock.face.add(g);const h=c.prop('field_glasses');c.before(t=>{g.visible=down(t)<.5});c.after(t=>{h.visible=!g.visible;if(h.visible){const l=a.sock.L.getWorldPosition(V()),r=a.sock.R.getWorldPosition(V());const u=one(t);h.position.copy(l).add(r).multiplyScalar(.5).lerp(V(l.x,l.y-.045,l.z),u);h.rotation.set(.5+.7*u,a._root(t).yaw,.25*u,'YXZ')}});return g};
mixPose('lapWipe',{base:'rifleLap',R:'wipeEyes'});
/** the seal, smooth and with a head: one lofted body, closed eyes, whisker pads, flippers. Rides on the set's seal object */
const arr_=v=>[v.x,v.y,v.z];
const seal=c=>{const o=c.touch(c.set.D.seal);o.children.slice().forEach(m=>c.hide(m));let g=o;const K=[[0,.030],[.06,.052],[.14,.085],[.28,.165],[.46,.228],[.62,.215],[.74,.150],[.82,.112],[.88,.108],[.94,.080],[.985,.040],[1,.004]],R=u=>curve(K,u),N=72,M=48,P=[],C=[],I=[];
 for(let j=0;j<=N;j++){const u=j/N,r=R(u),hd=sm(.74,.86,u);for(let i=0;i<=M;i++){const a=i/M*2*PI,x=Math.sin(a)*r*1.06,y0=-Math.cos(a)*r;const y=(y0<0?y0*.62:y0*.94)+.62*r+.030*hd;P.push(x,y,-.78+1.50*u);const s_=.5+.5*n1(3,x*17+u*23)*n1(7,u*41+y*19),k=mix(.115,.050,sm(-.25,.55,-Math.cos(a)))*(1-.45*sm(.60,.78,s_)*sm(-.4,.3,-Math.cos(a)));C.push(k*1.05,k,k*.95)}}
 for(let j=0;j<N;j++)for(let i=0;i<M;i++){const a=j*(M+1)+i,b=a+M+1;I.push(a,a+1,b,a+1,b+1,b)}const G_=new T.BufferGeometry();G_.setAttribute('position',new T.Float32BufferAttribute(P,3));G_.setAttribute('color',new T.Float32BufferAttribute(C,3));G_.setIndex(I);G_.computeVertexNormals();const hide=new T.MeshStandardMaterial({vertexColors:true,roughness:.48,side:T.DoubleSide}),dk=new T.MeshStandardMaterial({color:0x120f0d,roughness:.35}),fl=new T.MeshStandardMaterial({color:0x2b2623,roughness:.6});
 const add=(m,x,y,z,s,rot=[0,0,0])=>{m.position.set(x,y,z);m.scale.set(...s);m.rotation.set(...rot);m.castShadow=m.receiveShadow=true;c.add(m,g);return m},sp=()=>new T.SphereGeometry(1,28,18);add(new T.Mesh(G_,hide),0,.004,0,[1,1,1]);
 add(new T.Mesh(sp(),dk),0,.098,.705,[.017,.012,.012]);for(const s of[-1,1]){add(new T.Mesh(sp(),fl.clone()),s*.024,.078,.690,[.027,.022,.026]).material.color.set(0x2e2a28);add(new T.Mesh(new T.TorusGeometry(.017,.0032,6,16,PI),dk),s*.064,.158,.585,[1,1,1],[.2,s*1.15,PI]);add(new T.Mesh(sp(),fl),s*.225,.045,.20,[.050,.016,.125],[.1,s*.75,s*.35]);add(new T.Mesh(sp(),fl),s*.062,.035,-.86,[.045,.014,.130],[0,-s*.35,s*.2])}return o};
const NZ=1.80;// front wall of the second tent
const AT=[PX-.05,PZ+.45,.12],look=(vic,c)=>{vic.lift=TOP;vic.place(PX-.62,PZ+.52,.35).pose('sit').look([PX+2,.6,26])};
const ZR=t=>curve([[352.8,14.4],[354.1,11.3,'l']],t);
/* the two boats: one frame, used twice */
const BX=-1.35,BZ=15.35,BX_=BX,BOATCAM=rig([{t:0,pos:[BX+.35,-.10,19.7],target:[BX+.05,-.16,14.2],fov:25}],{hand:.03});
const shore=async(c,f)=>{const ada=await actor(c,'ada_island'),vic=await c.actor('vic');const X=BX+.10,Z=13.35,g=c.set.groundY;ada.place(X,Z,.03);ada.mountY=g(X,Z);vic.lift=g(X+.55,Z);vic.place(X+.62,Z+.15,-.25).pose('sit');const ln=c.add(makeLine(.008,0xa88a5a,22));ada.gripR=(bt,h)=>{const at=t=>[X-.17,g(X,Z)+h(t),Z+.20];gripPole(ada,{side:'R',at,axis:[0,.75,-.65],r:.010});ada.elbow('R',[-.7,-.6,-.2]);c.after(t=>{const b=V(...bt.userData.bow).applyMatrix4(bt.matrixWorld);bt.updateMatrixWorld(true);ln.set(at(t),[b.x,b.y,b.z],.10)})};await f(ada,vic)};
/* self-portrait */
const CX=-.9,CZ=2.2,FV=29,SEW=[-.30,.35,.35],BS=1.9;
/* ---- the beading: one hand of hide, one hand of needle ---- */
const LUX={rimI:2.2,rimC:[1,.93,.82],rimD:[25,24],grade:{exposure:1.10}};
const LOC=(x,y,z)=>{const s=Math.sin(SEW[2]),k=Math.cos(SEW[2]);return[SEW[0]+k*x+s*z,y,SEW[1]-s*x+k*z]};
/** pull: 0 = needle at the hide, 1 = thread drawn out. n(t) = petals already sewn */
async function sewing(c,{pull,n}){const ada=await actor(c,'ada_indoor');ada.place(...SEW).pose('idle',{on:'sitGround'});c.hide(c.set.ps.slipperL);const L=LOC,S=L(.035,.345,.335);
 const sl=c.prop('slipper_wip');sl.position.set(...S);sl.quaternion.setFromAxisAngle(V(1,0,.15).normalize(),.42).multiply(new T.Quaternion().setFromEuler(new T.Euler(-.12,SEW[2]-1.05,0,'YXZ')));sl.scale.setScalar(1.12);sl.updateMatrixWorld(true);
 // the flower lies on the vamp: ask the hide where its surface is
 const R=new T.Raycaster(),on=(x,z)=>{const o=V(x,.08,z).applyMatrix4(sl.matrixWorld),d=V(0,-1,0).transformDirection(sl.matrixWorld);R.set(o,d);const h=R.intersectObject(sl,true)[0];return h?{p:h.point,n:d.clone().negate()}:{p:V(x,-.012,z).applyMatrix4(sl.matrixWorld),n:d.clone().negate()}};
 const P=[[0,.062]];for(let i=0;i<5;i++){const a=i*2*PI/5+.3;P.push([.0088*Math.cos(a),.062+.0088*Math.sin(a)])}for(let i=0;i<3;i++)P.push([-.012+.012*i,.084-.002*Math.abs(i-1)]);
 const B=P.map(([x,z],i)=>{const q=on(x,z),b=c.prop(i==0||i>5?'bead_blue':'bead_white');b.scale.setScalar(BS);b.position.copy(q.p).addScaledVector(q.n,.0022);return b});c.before(t=>B.forEach((b,i)=>b.visible=i<=n(t)));
 const next=t=>B[Math.min(B.length-1,n(t)+1)].position,cur=t=>B[Math.min(B.length-1,n(t))].position,k=t=>curve(pull,t);
 // needle point: from the hide out and up to her right
 const O=V(-.115,.095,.03).applyAxisAngle(V(0,1,0),SEW[2]),pt=t=>{const u=k(t),b=next(t);return V(b.x+O.x*u,b.y+O.y*u+.02*Math.sin(PI*u),b.z+O.z*u)},dir=V(-.62,.52,.30).applyAxisAngle(V(0,1,0),SEW[2]).normalize();
 const nd=c.prop('needle',null);ada.sock.Rc.add(nd);nd.position.set(0,.010,0);nd.rotation.set(0,0,0);nd.scale.setScalar(1);needleAt(ada,{at:t=>{const p=pt(t);return[p.x,p.y,p.z]},len:.020});ada.elbow('R',[-.8,-.55,.1]);
 const hand=t=>{const p=pt(t);return[p.x-.010,p.y+.025,p.z-.015]};
 const th=c.add(makeLine(.0007,0xf4ead2,16));c.after(t=>{const p=nd.localToWorld(V(0,.025,0)),b=cur(t);th.set([p.x,p.y,p.z],[b.x,b.y,b.z],.010+.012*(1-k(t)))});
 const tin=L(.135,.185,.47);const cup=c.prop('bead_tin');cup.position.set(tin[0],tin[1]-.012,tin[2]);cup.rotation.set(.10,.4,-.06);
 const un=V(0,1,0).transformDirection(sl.matrixWorld),toe=V(0,0,1).transformDirection(sl.matrixWorld),lp=V(...S).addScaledVector(un,-.088).addScaledVector(toe,.0);ada.grab('L',{at:[lp.x,lp.y,lp.z],f:[toe.x,toe.y,toe.z],n:[un.x,un.y,un.z],curl:.22,thumb:.2,w:[[0,1]]});ada.key('sp',[[0,[.10,0,0]]]);
 return{ada,S,tin,hand}}
export const shots=[
/* 01 the end of the cold open again: she is still sitting there. A sleeve over the face, and up */
{id:'s09_01',beats:['s09b01'],t0:340.671,t1:343.3,...JUNE,relight:SUN,
 async setup(c){const ada=await actor(c,'ada_island');c.rifle(ada);
  ada.path([{t:330,x:A.x,z:A.z,yaw:0},{t:342.95,x:A.x,z:A.z,yaw:0},{t:344.6,x:A.x+1.2,z:A.z+1.0}]).pose('rifleLap',{on:'sitGround'}).pose('lapWipe',{on:'sitGround',t:341.12,blend:.38}).pose('rifleLap',{on:'sitGround',t:342.05,blend:.35}).pose('rifleHold',{t:342.42,blend:.70});
  ada.look([A.x-16,1,A.z+13]).look([A.x-.3,.4,A.z+1.2],{t:341.15,blend:.3}).look([A.x+3,1.2,A.z+8],{t:342.25,blend:.35}).emotion('worried',.7).emotion('determined',.9,{t:342.2,blend:.4});
  ada.key('hd',[[341.2,[0,0,0]],[341.5,[.14,0,0]],[342.0,[.10,0,0]],[342.3,[0,0,0]]]).lungs([[340.7,.3],[341.4,.8],[342.0,0],[342.4,.9],[343.2,.2]]).key('sp',[[342.35,[0,0,0]],[342.62,[.26,0,0]],[343.15,[0,0,0]]])},
 camera:rig([{t:340.67,pos:[X0+1.75,.74,Z0+5.35],target:[X0-.42,.66,Z0+4.16],fov:29},{t:342.4,pos:[X0+1.75,.78,Z0+5.5],target:[X0-.40,.70,Z0+4.16],fov:30},{t:343.3,pos:[X0+1.8,.90,Z0+5.8],target:[X0-.2,.98,Z0+4.16],fov:33}],{hand:.12}),post:{shadow:[X0-.2,0,Z0+4.2,2.6]}},
/* 02 planks. The sun runs, she runs, the lookout grows */
{id:'s09_02',ok:['OUT'],beats:['s09b01'],t0:343.3,t1:345.35,...JULY,step:24,relight:{rimI:.5,rimC:[1,.9,.8],rimD:[80,20]},cast:['a0'],
 async setup(c){const S=c.set,u=t=>cl((t-343.75)/1.30);
  // one woman, three moments: with a plank, at the near post, at the far post
  const a0=await actor(c,'ada_island','a0'),a1=await actor(c,'ada_island','a1'),a2=await actor(c,'ada_island','a2');const ON=[[343,344.21,a0],[344.21,344.87,a1],[344.87,346,a2]];c.before(t=>ON.forEach(([a,b,q])=>q.holder.visible=t>=a-1e-4&&t<b-1e-4));
  a0.path([{t:342.6,x:9.9,z:-5.1,yaw:-1.9},{t:342.7,x:9.9,z:-5.1,yaw:-1.9},{t:344.15,x:6.65,z:-7.1}],{gait:'run'});a0.contact('R',{ref:'palm',shape:'wrap',at:()=>[bd.position.x+Math.sin(bd.rotation.y)*.22,bd.position.y+.03,bd.position.z+Math.cos(bd.rotation.y)*.22],f:t=>{const y=a0._root(t).yaw;return[Math.cos(y),.2,-Math.sin(y)]},n:[0,-1,0]});a0.pose('idle').look([5,1,-8]).emotion('determined',1);
  const bd=c.add(new T.Mesh(new T.BoxGeometry(.18,.035,1.9),new T.MeshStandardMaterial({color:0x6d5138,roughness:.95})));bd.castShadow=true;c.after(t=>{const r=a0._root(t);bd.visible=t<344.21;const q=a0.at('chin'),k=Math.cos(r.yaw),n=Math.sin(r.yaw);bd.position.set(q.x-k*.155+n*.12,q.y-.045,q.z+n*.155+k*.12);bd.rotation.set(-.08+.02*Math.sin(t*22),r.yaw+.42,0,'YXZ')});
  const hit=t=>Math.max(...[344.42,344.77,345.05,345.27].map(q=>bump(t,q,.10,.10)));
  for(const[a,x,z,y]of[[a1,6.60,-7.42,-1.45],[a2,6.62,-9.05,-1.75]]){a.place(x,z,y);const h=c.prop('hammer',null);a.sock.R.add(h);h.rotation.set(-1.2,0,0);h.scale.setScalar(1.35);const s_=Math.sin(y),k=Math.cos(y);a.grab('R',{at:t=>[x+s_*.40-k*.06,1.36-.34*hit(t),z+k*.40+s_*.06],f:t=>[s_*.6,.55-.9*hit(t),k*.6],n:[k,0,-s_],curl:.85,w:[[0,1]]}).grab('L',{at:[x+s_*.42+k*.10,1.0,z+k*.42-s_*.10],f:[s_,.1,k],n:[-k,0,s_],curl:.5,w:[[0,1]]});a.look([x+s_,.95,z+k]).emotion('determined',1);a.key('sp',[[0,[.12,0,0]]])}
  c.before(t=>{S.buildPlatform(u(t));S.timelapse(.12+.62*cl((t-343.3)/2.0))})},
 camera:rig([{t:343.3,pos:[11.6,1.15,-3.9],target:[5.4,1.75,-7.7],fov:36},{t:345.35,pos:[11.3,1.2,-3.8],target:[5.3,1.95,-7.8],fov:35}],{hand:.05}),post:{shadow:[5.5,1,-7.5,5]}},
/* 03 she arrives on her masterpiece. Somebody has already moved in */
{id:'s09_03',beats:['s09b01'],t0:345.35,t1:346.484,...JULY,relight:FACE(185,1.6),
 async setup(c){const ada=await actor(c,'ada_island'),vic=await c.actor('vic');ada.place(PX,-7.02,PI);ada.mountY=t=>curve([[345.2,1.10],[345.55,1.42,'s'],[345.62,1.42],[345.95,1.72,'s'],[350,1.72]],t);
  ada.grab('L',{at:[PX-.17,TOP+.03,-7.44],f:[.1,-.1,-1],n:[0,-1,0],curl:.30,w:[[0,1]]}).grab('R',{at:t=>[PX+.17,TOP+.03+.10*bump(t,345.75,.12,.12),-7.44-.10*sm(345.7,345.9,t)],f:[-.1,-.1,-1],n:[0,-1,0],curl:.30,w:[[0,1]]});
  ada.look([PX,2.9,-9.5]).look(()=>eyesOf(vic),{t:345.88,blend:.22}).emotion('determined',.7).emotion('surprised',.5,{t:345.98,blend:.2}).stare(345.9,346.5).face_('browUpR',[[346.05,0],[346.25,.4]]);
  vic.lift=TOP;vic.place(PX-.72,-7.95,2.2).pose('sit').look([PX-2,3.0,-12]).look(()=>eyesOf(ada),{t:345.7,blend:.3}).eyes(0).eyes(.6,{t:346.2,blend:.15}).eyes(.15,{t:346.42,blend:.1})},
 camera:rig([{t:345.35,pos:[PX+.30,3.16,-9.95],target:[PX-.24,3.00,-7.66],fov:31},{t:346.48,pos:[PX+.28,3.16,-9.80],target:[PX-.24,3.01,-7.66],fov:29}],{hand:.14}),post:{shadow:[4.8,2.8,-7.7,2],aperture:.15}},
/* 04 one shot, one seal */
{id:'s09_04',beats:['s09b02'],t0:346.484,t1:348.55,...ICE,relight:FACE(40,1.6),
 async setup(c){const ada=await actor(c,'ada_island');const r=c.rifle(ada);ada.place(4.3,8.4,.12).pose('aim',{on:'kneel',target:[5.1,.25,20],shots:[347.92],kick:1.2,shake:.5}).pose('rifleLap',{on:'kneel',t:348.12,blend:.35});c.gunfire(r,[347.92],{wind:[-.6,.15,.8],muzzle:.69});{const fl=c.added.find(o=>o.material?.blending===T.AdditiveBlending&&o.geometry?.type=='IcosahedronGeometry');if(fl){const g=new T.IcosahedronGeometry(1,3),P=g.attributes.position;for(let i=0;i<P.count;i++){const v=V().fromBufferAttribute(P,i),u=(v.z+1)/2,w=(.18+.95*Math.pow(u,.8)*(1-.55*u))*(1+.38*n1(7,Math.atan2(v.y,v.x)*2.2+v.z)),L=1+.35*n1(3,Math.atan2(v.y,v.x)*3);P.setXYZ(i,v.x*w,v.y*w,-1+(v.z+1)*(.72*L))}fl.geometry=g;fl.material.color.setRGB(7,4.2,1.7)}}const s=seal(c);s.position.set(5.0,0,19.2);s.rotation.y=1.9;
  ada.look([5.0,.4,19.2]).emotion('determined',1.0).emotion('happy',1.0,{t:348.15,blend:.3}).blinkAt(347.96).stare(346.4,347.93);ada.face_('browUpL',[[348.1,0],[348.25,.5],[348.55,.3]]).lungs([[346.5,.2],[347.2,.8],[347.9,.75],[348.1,1],[348.55,.2]]);ada.key('hd',[[347.92,[0,0,0]],[348.0,[-.12,0,0],'out'],[348.2,[0,0,0]]])},
 camera:rig([{t:346.5,pos:[5.55,.86,10.9],target:[4.30,.90,8.71],fov:19.5},{t:348.55,pos:[5.45,.87,10.6],target:[4.32,.90,8.68],fov:19}],{hand:.18,shakes:[{t:347.92,a:.8}]}),post:{shadow:[4.4,0,8.5,2.4],aperture:.2},text:[{kind:'label',text:'July 1923',t0:346.8,t1:348.5,x:.062,y:.13,size:50,color:'#2b2723',shadow:'rgba(255,255,255,.55)'}]},
/* 05 the walk of a woman with dinner on the ice. Then: what is that? */
{id:'s09_05',beats:['s09b02'],t0:348.55,t1:351.0,...ICE,relight:FACE(15,1.5),
 async setup(c){const ada=await actor(c,'ada_island');const s=seal(c);s.position.set(4.18,0,16.7);s.rotation.y=1.22;
  ada.path([{t:347.6,x:3.5,z:9.3,yaw:.08},{t:347.8,x:3.5,z:9.3,yaw:.08},{t:350.35,x:3.75,z:12.6,yaw:.08}]);ada.key('hip',[[348,[0,0,0]]]);
  const cl_=c.add(new T.Group());for(let i=0;i<5;i++){const q=new T.Mesh(new T.TorusGeometry(.105+.006*h1(i),.009,6,26),new T.MeshStandardMaterial({color:0xb59a6a,roughness:.95}));q.rotation.set(.12*n1(i,1),PI/2+.15*n1(i,2),.1*i);q.position.x=(i-2)*.014;q.castShadow=true;cl_.add(q)}
  c.after(t=>{const p=ada.sock.R.getWorldPosition(V());cl_.position.set(p.x-.0,p.y-.10,p.z+.0);cl_.rotation.set(.15*Math.sin(t*7),.1,0)});
  ada.grab('R',{at:t=>{const r=ada._root(t);return[r.x-.13,.93+.012*Math.sin(t*9.2),r.z+.13]},f:[.35,.6,-.5],n:[.1,-.3,-1],curl:.85,w:[[0,1]]});
  ada.look([4.3,.3,17]).look([4.0,1.0,60],{t:350.32,blend:.3}).emotion('happy',.8).emotion('thinking',.8,{t:350.4,blend:.3});ada.face_('squint',[[350.4,0],[350.6,.7],[351.1,.7]]).key('hd',[[350.4,[0,0,0]],[350.75,[-.05,0,.14]],[351.1,[-.05,0,.14]]]);ada.key('sp',[[350.3,[0,0,0]],[350.8,[.16,0,0]],[351.1,[.16,0,0]]]).stare(350.5,351.1)},
 camera:rig([{t:348.55,pos:[4.7,.62,19.9],target:[3.98,.62,12],fov:22,focus:t=>[3.7,1,mix(10.4,12.6,cl((t-348.4)/2))],aperture:.25},{t:351,pos:[4.55,.55,18.6],target:[3.85,.80,12.4],fov:18}],{hand:.18}),post:{shadow:[3.8,0,11.8,3.2]}},
/* 06 a yellow ball; a yellow ball with legs */
{id:'s09_06',beats:['s09b02'],t0:351.0,t1:352.35,...ICE,cast:['bear'],
 async setup(c){const b=await c.actor('bear');b.path([{t:346,x:4.6,z:88,yaw:PI},{t:354,x:4.6,z:58,yaw:PI}],{gait:'trot'});b.meshTint=1;b.look([3.7,1,12]);
  // a low hummock hides the legs until the word "coming"
  const m=c.add(new T.Mesh(new T.SphereGeometry(1,40,20),new T.MeshStandardMaterial({color:0xdfe9ee,roughness:.95})));m.scale.set(5.5,1.02,1.6);m.position.set(4.6,-.12,67.2);m.receiveShadow=true},
 camera:rig([{t:351,pos:[3.75,1.15,12.8],target:[4.55,.85,68],fov:3.5},{t:352.35,pos:[3.75,1.15,12.8],target:[4.6,.80,64],fov:3.3}],{hand:.5}),post:{shadow:[3.6,0,60,6]}},
/* 07 she turns and runs straight at us, belt to hair, all fear and speed; behind her the ball is a bear, and it has found the seal */
{id:'s09_07',beats:['s09b02','s09b03'],t0:352.35,t1:353.8,...ICE,relight:FACE(180,1.5),step:24,cast:['ada_island'],
 async setup(c){seal(c).position.set(5.9,0,29);const ada=await actor(c,'ada_island'),b=await c.actor('bear');b.path([{t:346,x:5.7,z:80,yaw:PI},{t:352.6,x:5.7,z:47,yaw:PI},{t:355.4,x:5.9,z:35,yaw:PI}],{gait:'trot'});
  ada.path([{t:352,x:3.6,z:14.6,yaw:.05},{t:352.25,x:3.6,z:14.6,yaw:.05},{t:352.66,x:3.6,z:14.4,yaw:PI},{t:354.1,x:3.40,z:11.3,yaw:PI}],{gait:'run',stride:.8});
  ada.look([4,1,60]).look([3.4,1.1,-4],{t:352.34,blend:.16}).look([4.6,1,40],{t:353.05,blend:.16}).look([3.4,1.1,-4],{t:353.40,blend:.16}).emotion('surprised',1.1).emotion('afraid',1.2,{t:352.4,blend:.2});ada.face_('jaw',[[352.3,0],[352.5,.28],[353.8,.2]]).stare(352.3,354);ada.key('sp',[[352.7,[0,0,0]],[352.95,[.16,0,0]]]).key('sh',[[352.5,[0,0]],[352.65,[.25,.25]],[354,[.15,.15]]])},
 /* we run backwards in front of her */
 camera:(()=>{const h=rig([{t:0,pos:[0,0,0],target:[0,0,1],fov:20}],{hand:.55,shakes:[352.77,353.02,353.27,353.48,353.70].map(t=>({t,a:.10}))});return t=>{const z=ZR(t),n=h(t),d=mix(3.3,2.75,sm(352.4,353.8,t));return{pos:[3.02+n.pos[0]*2,1.03+n.pos[1]*2,z-d],target:[3.66+n.target[0]*1.6,1.13+(n.target[1])*1.6,z],fov:mix(17,14.5,sm(352.4,353.6,t)),focus:[3.6,1.2,z],aperture:.12}}})(),post:{shadow:[3.6,0,12.5,3]}},
/* 08 up. Alive. What is it doing? */
{id:'s09_08',beats:['s09b03'],t0:353.8,t1:355.62,...JULY,relight:FACE(35,1.4),
 async setup(c){const ada=await actor(c,'ada_island'),vic=await c.actor('vic');ada.place(...AT).mountY=TOP;look(vic,c);glasses(c,ada,t=>t<354.42?1:0);
  ada.pose('hold2').pose('glasses',{t:354.18,blend:.36});ada.look([PX+2,.6,26]);ada.emotion('afraid',.9).emotion('worried',.6,{t:354.6});const br=[];for(let t=353.4,i=0;t<355.7;t+=.21,i++)br.push([t,i%2?.95-.10*i*.6:.0]);ada.lungs(br,1.25);ada.face_('jaw',[[353.7,.22],[354.6,.15],[355,.08]]);c.speak(ada,'s09b03',{accents:.6})},
 camera:rig([{t:353.8,pos:[PX+.95,TOP+1.02,PZ+2.75],target:[PX-.10,TOP+.92,PZ+.45],fov:30},{t:355.6,pos:[PX+.90,TOP+1.02,PZ+2.60],target:[PX-.10,TOP+.94,PZ+.45],fov:28.5}],{hand:.22}),post:{shadow:[PX,TOP,PZ+.4,2],aperture:.15}},
/* 09 through the glasses: her dinner is leaving */
{id:'s09_09',beats:['s09b03'],t0:355.62,t1:356.75,...ICE,cast:['bear'],
 async setup(c){const b=await c.actor('bear');b.path([{t:352,x:1.8,z:33.2,yaw:PI/2},{t:360,x:9.6,z:34.6,yaw:PI/2-.12}],{gait:'walk'}).pose('drag');const s=seal(c);c.after(t=>{const m=b.at('jaw',[0,-.05,.30]);s.position.set(m.x-.10,.02,m.z-.42);s.rotation.set(0,PI/2-.5+.12*Math.sin(t*3.2),.05*Math.sin(t*4))})},
 camera:(()=>{const r=rig([{t:355.6,pos:[-4,5.2,2],target:[5.6,.75,34],fov:7.6},{t:356.75,pos:[-4,5.2,2],target:[6.8,.75,34.2],fov:7.6}],{hand:.55});return t=>({...r(t),bino:{x:.012*n1(3,t*2.1),y:.012*n1(5,t*2.4),r:.43}})})(),post:{shadow:[6,0,34,4]}},
/* 10 she takes them down, thinks it over, tells the cat, shrugs */
{id:'s09_10',beats:['s09b03'],t0:356.75,t1:358.339,...JULY,relight:FACE(35,1.4),catch:1,
 async setup(c){const ada=await actor(c,'ada_island'),vic=await c.actor('vic');ada.place(...AT).mountY=TOP;look(vic,c);glasses(c,ada,t=>t<356.86?0:1,t=>sm(357.42,357.62,t)*(1-sm(358.12,358.4,t)));
  ada.pose('glasses').pose('hold2',{t:356.72,blend:.30}).pose('shrug',{t:357.52,blend:.28}).pose('hold2',{t:358.02,blend:.35});ada.look([PX+2,.6,26]).look(()=>eyesOf(vic),{t:357.22,blend:.28}).emotion('worried',.35).emotion('relieved',.7,{t:357.0});ada.face_('browUpL',[[357.4,0],[357.6,.55],[358.1,.45]]).face_('browUpR',[[357.4,0],[357.6,.55],[358.1,.45]]).face_('frown',[[357.45,0],[357.65,.4],[358.2,.3]]);
  ada.lungs([[356.7,.4],[357.5,.9],[358.0,0]]);vic.look([PX+2,.6,26]).look(()=>eyesOf(ada),{t:357.45,blend:.2}).look([PX+2,.6,26],{t:358.0,blend:.25});c.speak(ada,'s09b03',{accents:.8})},
 camera:rig([{t:356.75,pos:[PX+1.15,TOP+.92,PZ+2.85],target:[PX-.10,TOP+.72,PZ+.45],fov:33},{t:358.34,pos:[PX+1.12,TOP+.90,PZ+2.75],target:[PX-.10,TOP+.72,PZ+.45],fov:32}],{hand:.12}),post:{shadow:[PX,TOP,PZ+.4,2],aperture:.12}},
/* 11 tableau one: a calendar */
{id:'s09_11',beats:['s09b04'],t0:358.339,t1:361.0,...AUG,relight:{rimI:.9,rimC:[1,.92,.8],rimD:[180,14]},
 async setup(c){const ada=await actor(c,'ada_island');near(c,[-.4,1.2,-.1],.5);ada.place(-.52,1.30,PI).pose('idle',{on:'kneelBoth'});const cal=c.touch(c.set.ps.calendar),W=V(-.92,1.0,NZ);cal.userData.setDays?.(24);
  // the last page of typing paper: snip, look, press it up in its row
  const sh=c.prop('blank_page');sh.scale.set(.62,1,.62);const at=t=>{const u=EASE.s(cl((t-359.62)/.62));return V(mix(-.50,-.50,u),mix(.62,1.045,u),mix(1.02,1.755,u))};
  const cut=t=>curve([[358.2,0],[359.25,1,'l']],t);c.before(t=>{const p=at(t),u=EASE.s(cl((t-359.62)/.62));sh.position.copy(p);sh.rotation.set(mix(-.9,-PI/2,u),0,.02*Math.sin(t*5)*(1-u))});
  const sc=c.prop('scissors'),strip=c.prop('blank_page');strip.scale.set(.16,1,.62);strip.rotation.order='YXZ';const sn=t=>Math.max(bump(t,358.42,.12,.10),bump(t,358.84,.14,.10),bump(t,359.14,.12,.08));
  c.before(t=>{const o=t<359.35?.15+.85*sn(t):.05,k=sm(359.38,359.62,t),q=cut(t);sc.visible=k<.99;sc.userData.setOpen?.(o);sc.scale.setScalar(1.25);sc.position.set(mix(-.582,-.72,k),mix(.585+.065*q,.20,k),mix(1.000-.035*q,.98,k));sc.rotation.set(-.10,.12,-.10,'YXZ');
   const u=Math.max(0,t-359.22),p=at(Math.min(t,359.22));strip.position.set(p.x-.078-.05*Math.min(u,.5),p.y-1.6*u*u-.05*u,p.z-.02*Math.sin(u*9));strip.rotation.set(-.9+1.4*Math.sin(u*7)*Math.min(1,u*3),.5*u,.12*Math.min(1,u*8));strip.visible=t<359.8});
  ada.grab('L',{at:t=>{const p=at(t);return[p.x+.075,p.y-.02,p.z+.005]},f:t=>[mix(-.4,.1,sm(359.6,360,t)),.5,mix(-.7,.8,sm(359.6,360,t))],n:t=>[-.8,mix(-.1,.0,sm(359.6,360,t)),.3],curl:.35,thumb:.6,w:[[0,1],[360.75,1],[361.2,.5]]});ada.contact('R',{ref:'pinch',shape:'handle',lean:false,at:()=>{sc.updateMatrixWorld(true);const p=sc.localToWorld(V(0,-.055,0));return[p.x,p.y,p.z]},f:[.42,.62,-.66],n:[.85,-.20,.30],w:[[358,1],[359.40,1],[359.62,0]]});ada.elbow('R',[-.9,-.5,.2],{w:[[358,1],[359.4,1],[359.8,0]]});ada.contact('R',{ref:'palm',shape:'flat',at:t=>{const p=at(t);return[p.x-.055,p.y+.012+.02*bump(t,360.26,.1,.12),p.z-.012+.008*bump(t,360.26,.1,.12)]},f:[.18,.55,.80],n:[.1,-.25,.95],w:[[359.62,0],[359.98,1]]});
  ada.look([-.52,.64,1.0]).look(t=>{const p=at(t);return[p.x,p.y,p.z]},{t:359.45,blend:.3}).look([-.55,.95,-1.2],{t:360.5,blend:.35}).emotion('thinking',.6).emotion('relieved',.8,{t:360.45,blend:.3});ada.key('sp',[[359.5,[0,0,0]],[360.0,[-.05,.55,0]],[360.4,[-.05,.55,0]],[360.85,[-.05,.1,0]]])},
 camera:rig([{t:358.3,pos:[-.66,.98,-.75],target:[-.64,.86,1.4],fov:27},{t:359.4,pos:[-.66,.98,-.75],target:[-.64,.86,1.4],fov:27},{t:360.2,pos:[-.66,.98,-.70],target:[-.68,.93,1.6],fov:29},{t:361,pos:[-.66,.98,-.65],target:[-.68,.93,1.6],fov:28.5}],{hand:.05}),post:{shadow:[-.6,.8,1.3,1.8]}},
/* 12 tableau two: a boat, in principle */
{id:'s09_12',beats:['s09b04'],t0:361.0,t1:363.5,...JULY,relight:FACE(5,1.0),
 async setup(c){const D=c.set.D;await shore(c,async(ada,vic)=>{c.touch(D.boat1).visible=true;c.touch(D.bw).visible=true;const sink=t=>curve([[360.9,.02],[361.9,.05,'l'],[362.45,.10],[363.5,.21,'l']],t);
   c.before(t=>{const y=-.95-sink(t)+.012*Math.sin(t*3.1),z=.10*sm(361.6,363.2,t);D.boat1.position.set(BX,y+.10,BZ);D.boat1.rotation.set(.05*Math.sin(t*1.9)+z,PI/2+.10,.05*Math.sin(t*2.3)+.6*z,'YXZ');D.bw.position.set(BX,y+.10-.02+.5*sink(t),BZ);D.bw.rotation.set(0,PI/2+.10,0)});
   D.boat1.userData.bow=[0,.16,-1.18];ada.gripR(D.boat1,t=>.70-.10*sm(362.3,362.9,t));ada.pose('hips').look([BX,-.7,BZ]).look([BX+.2,-1.0,BZ+.4],{t:362.3,blend:.4}).look([BX+.5,.35,BZ+9],{t:362.95,blend:.35}).emotion('neutral',1).emotion('angry',.35,{t:362.0,blend:.4});ada.face_('mouthPress',[[0,0]]).face_('frown',[[361.6,0],[362.4,.55]]).face_('browUpR',[[362.8,0],[363.05,.5]]).stare(362.6,363.5);ada.lungs([[361,.2],[362.4,.9],[363.2,0]]);
   vic.look([BX,-.8,BZ]).look(()=>eyesOf(ada),{t:363.0,blend:.25}).earYaw(.6,{t:362.5}).ears(.5,{t:362.6})})},
 camera:rig([{t:361.0,pos:[BX+.35,-.10,19.7],target:[BX+.05,-.16,14.2],fov:25},{t:361.95,pos:[BX+.35,-.10,19.7],target:[BX+.05,-.16,14.2],fov:25},{t:363.05,pos:[BX+.30,.0,19.2],target:[BX+.20,-.05,13.6],fov:13.5},{t:363.5,pos:[BX+.30,.0,19.2],target:[BX+.20,-.05,13.6],fov:13.2}],{hand:.05}),post:{shadow:[BX_,0,14,3.4]}},
/* 13 tableau three: a boat */
{id:'s09_13',beats:['s09b04'],t0:363.5,t1:365.25,...JULY,relight:FACE(5,1.0),
 async setup(c){const D=c.set.D;await shore(c,async(ada,vic)=>{c.touch(D.boat2).visible=true;c.before(t=>{const j=.03*bump(t,364.62,.12,.5);D.boat2.position.set(BX,-.95+.10+.015*Math.sin(t*2.6)-j,BZ);D.boat2.rotation.set(.03*Math.sin(t*1.9),PI/2+.10,.035*Math.sin(t*2.1),'YXZ')});
   D.boat2.userData.bow=[0,.16,-1.18];ada.gripR(D.boat2,t=>.72+.05*bump(t,364.62,.12,.3));ada.pose('hips').look([BX,-.7,BZ]).look([BX+.5,.35,BZ+9],{t:364.55,blend:.3}).emotion('relieved',.6).emotion('happy',1.0,{t:364.2,blend:.4});ada.key('hd',[[363.95,[0,0,0]],[364.12,[.14,0,0]],[364.30,[-.03,0,0]],[364.46,[.10,0,0]],[364.62,[0,0,0]]]).lungs([[363.5,.3],[364.4,.8],[365.2,.2]]);
   vic.look([BX,-.7,BZ]).pose('sit').look([BX+.4,-.6,BZ],{t:364.6})})},
 camera:BOATCAM,post:{shadow:[BX_,0,14,3.4]}},
/* 14 tableau four: the black box on three legs; she comes out from under the cloth */
{id:'s09_14',beats:['s09b04'],t0:365.25,t1:366.75,...JULY,relight:FACE(190,1.5),
 async setup(c){const ada=await actor(c,'ada_island');const cm=c.prop('camera');cm.position.set(CX,0,CZ+2.15);cm.rotation.y=PI;const cl2=c.prop('focus_cloth');cl2.position.copy(cm.position);cl2.rotation.y=PI;
  ada.place(CX+.02,CZ+2.78,PI).key('sp',[[0,[.42,0,0]],[365.30,[.42,0,0]],[365.65,[.02,0,0]]]).look([CX,1.1,CZ+1]).look([CX,1.15,CZ],{t:365.5,blend:.3}).emotion('thinking',.7).emotion('determined',.6,{t:365.9});
  ada.contact('R',{ref:'palm',shape:'drape',at:t=>[CX-.105,1.13,CZ+2.30],f:[.35,.15,-.92],n:[.95,-.1,.2],w:[[0,1],[365.9,1],[366.2,0]]});ada.contact('L',{ref:'pinch',shape:'edge',at:t=>[CX+.11,1.22+.05*sm(365.35,365.6,t),CZ+2.36],f:[-.45,.35,-.8],n:[-.6,-.7,-.1],w:[[0,1],[365.8,1],[366.1,0]]});
  ada.path([{t:360,x:CX+.02,z:CZ+2.78,yaw:PI},{t:365.85,x:CX+.02,z:CZ+2.78,yaw:PI},{t:366.95,x:CX+.75,z:CZ+1.6}])},
 camera:rig([{t:365.25,pos:[CX,1.02,CZ-.55],target:[CX,.93,CZ+2.4],fov:32},{t:366.75,pos:[CX,1.02,CZ-.45],target:[CX,.93,CZ+2.4],fov:31}],{hand:.05}),post:{shadow:[CX,0,CZ+2,2.6]}},
/* 15 chin up: click */
{id:'s09_15',beats:['s09b04'],t0:366.75,t1:368.543,...JULY,relight:FACE(-15,.9),
 async setup(c){const ada=await actor(c,'ada_island');ada.path([{t:366.3,x:CX+.45,z:CZ+.35,yaw:-2.0},{t:367.0,x:CX,z:CZ,yaw:-1.2},{t:367.35,x:CX,z:CZ,yaw:.0}]);const bulb=c.prop('camera_bulb',null);ada.hold('R',bulb,{pos:[0,0,.012]});const ln=c.add(makeLine(.0045,0x3a1510,24));
  ada.grab('R',{at:t=>[CX-.17,.76,CZ+.18],f:[.35,.1,.9],n:[.75,.5,-.2],curl:t=>.52+.30*bump(t,368.09,.06,3),thumb:.5,w:[[367.0,0],[367.4,1]]});c.after(t=>{const p=ada.sock.R.getWorldPosition(V());ln.set([p.x,p.y-.015,p.z],[CX-.05,.35,CZ+1.6],.28)});
  ada.look([CX,1.12,CZ+3]).emotion('neutral',1).emotion('determined',.45,{t:367.5,blend:.4}).stare(367.55,369);ada.key('hd',[[367.35,[0,0,0]],[367.75,[-.10,0,0],'a'],[370,[-.10,0,0]]]).key('sh',[[367.3,[0,0]],[367.7,[-.05,-.05]],[370,[-.05,-.05]]]).lungs([[367.0,.2],[367.6,.9],[370,.9]]).holdBreath(367.7,370);
  // the print: a cream border that belongs to the lens
  const F=[];const P=new T.MeshBasicMaterial({color:new T.Color(1.05,.98,.84),fog:false}),d=.60,H_=2*d*Math.tan(FV*PI/360),W_=H_*16/9,py=1.0,cz=CZ+2.45;const pw=H_*.70,ph=H_*.90;for(const[w,h,x,y]of[[W_,H_,-(pw/2+W_/2),0],[W_,H_,pw/2+W_/2,0],[W_,H_,0,ph/2+H_/2],[W_,H_,0,-(ph/2+H_/2)]]){const m=c.add(new T.Mesh(new T.PlaneGeometry(w,h),P));m.position.set(CX+x,py+y,cz-d);m.castShadow=false;F.push(m)}c.before(t=>F.forEach(m=>m.visible=t>=368.125))},
 camera:t=>{const f=t>=368.125;return{pos:[CX,1.0,CZ+2.45],target:[CX,1.0,CZ],fov:FV,grade:f?{sat:.0,contrast:1.12,exposure:.95,highTint:[.055,.020,-.045],shadowTint:[.030,.008,-.020],vignette:.35}:{},fade:[1,.98,.92,t>=368.08?.95*(1-sm(368.12,368.36,t)):0]}},post:{shadow:[CX,.6,CZ,1.8]}},
/* 16 London: a good lamp, a good coat, a careful hand. We never need his face: he does not know hers either */
{id:'s09_16',ok:['OUT','EYES'],beats:['s09b05'],t0:368.543,t1:372.4,...DESK,step:24,catch:.9,relight:{grade:{exposure:1.25}},
 async setup(c){const m=await actor(c,'muirhead');const l=c.add(new T.PointLight(0xffd9a0,.14,2.2,1.6));l.position.set(-.12,1.02,.02);c.hide(c.set.D.pencil,c.set.D.letter);const pg=c.prop('blank_page');const O=[.03,.768,.09],SC=1.25;pg.position.set(...O);pg.rotation.y=PI+.10;pg.scale.setScalar(SC);
  // lines of handwriting: word-shaped ink, nothing to read, growing out of the pen
  const cv=document.createElement('canvas');cv.width=840;cv.height=1080;const g=cv.getContext('2d'),tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;const ink=new T.Mesh(new T.PlaneGeometry(.21*SC,.27*SC).rotateX(-PI/2),new T.MeshBasicMaterial({map:tx,transparent:true,color:0x3a3038,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2}));ink.position.set(O[0],O[1]+.0125*SC,O[2]);ink.rotation.y=PI+.10;ink.castShadow=false;c.add(ink);
  const T0=[368.75,370.15,371.35],TE=[369.95,371.15,372.6],NL=4,line=t=>{let i=0;while(i<2&&t>=T0[i+1])i++;return{i:i+NL,u:cl((t-T0[i])/(TE[i]-T0[i]))}},wy=(x,i)=>250+i*92+7*Math.sin(x*.21+i)+5*Math.sin(x*.093+2*i)+(Math.sin(x*.047+i*3)>.88?-26:0),gap=(x,i)=>Math.sin(x*.031+i*2.1)>.90;
  const X=(u)=>90+u*650;let sig='';c.before(t=>{const L=line(t),k=L.i+'|'+Math.round(L.u*220);if(k==sig)return;sig=k;g.clearRect(0,0,840,1080);g.strokeStyle='#fff';g.lineWidth=4.2;g.lineJoin='round';for(let i=0;i<=L.i;i++){const u=i<L.i?1:L.u;g.beginPath();let pen=false;for(let x=90;x<=X(u);x+=3){if(gap(x,i)){pen=false;continue}pen?g.lineTo(x,wy(x,i)):g.moveTo(x,wy(x,i));pen=true}g.stroke()}tx.needsUpdate=true});
  const tip=t=>{const L=line(t),x=X(L.u),y=250+L.i*92+(L.u<1&&L.u>0?5*Math.sin(t*26):0),up=L.u>=1||L.u<=0?.012:0;ink.updateMatrixWorld(true);return arr_(V((x/840-.5)*.21*SC,.002+up,(y/1080-.5)*.27*SC).applyMatrix4(ink.matrixWorld))};
  m.place(.02,.66,PI).pose('sit',{seat:.47}).key('sp',[[0,[.20,0,0]]]);const pn=c.prop('pen',null);m.sock.Rc.add(pn);pn.updateMatrixWorld(true);const b=new T.Box3().setFromObject(pn);pn.position.set(0,-.036-b.min.y,0);
  pencilOn(m,{at:tip,u:[-1,0,.10],n:[0,1,0],len:.036});m.contact('L',{ref:'palm',shape:'drape',at:[-.10,.792,.20],f:[.45,-.08,-.88],n:[0,-1,0]});m.look([0,.78,.05])},
 camera:rig([{t:368.5,pos:[.50,1.12,-.50],target:[-.02,.765,.13],fov:35},{t:372.4,pos:[.36,1.10,-.40],target:[.0,.755,.12],fov:31}],{hand:.06}),post:{shadow:[0,.85,.15,1.0],aperture:.10},text:[{kind:'label',text:'London, August 1, 1923',t0:368.9,t1:372.0,x:.062,y:.90}]},
/* 17 "these lonely men": the ring closes on the last word */
{id:'s09_17',ok:['OUT'],beats:['s09b05'],t0:372.4,t1:376.302,...DESK,step:24,
 async setup(c){const L=c.set.D.letter;c.hide(c.set.D.pencil);const pc=c.prop('pencil'),u=t=>cl((t-374.62)/1.10);const m=await actor(c,'muirhead');m.place(.02,.64,PI).pose('sit',{seat:.47}).key('sp',[[0,[.16,0,0]]]);
  const W=.22,Hh=.2829,ct=document.createElement('canvas').getContext('2d');ct.font='60px Cardo, Caladea, serif';L.userData.setRing(0);const RA=L.userData.ringAt||[.6,.545],tw=ct.measureText('these lonely men').width/1600*W,C=[(RA[0]-.5)*W,(RA[1]-.5)*Hh];// words on the page
  const tip=t=>{const q=u(t),a=-2.3+q*2*PI*1.10,k=1+.05*Math.sin(a*2.3+1)+q*.05,x=C[0]+Math.cos(a)*tw*.60*k,z=C[1]+Math.sin(a)*.0071*k,lift=.05*(1-sm(374.1,374.58,t))+.05*sm(375.75,376.1,t);const o=V(x+.35*lift,.0045+lift*.5,z+.9*lift);return o.applyMatrix4(L.matrixWorld)};
  c.before(t=>{L.updateMatrixWorld(true);L.userData.setRing(u(t)>0?u(t):0)});
  m.grab('R',{at:t=>{const p=tip(t);return[p.x+.050,p.y+.048,p.z+.095]},f:[-.35,-.35,-.8],n:[-.3,-.85,.3],curl:.62,index:.46,thumb:.75,w:[[0,1]]});m.grab('L',{at:[-.22,.78,.40],f:[.3,-.1,-.9],n:[0,-1,0],w:[[0,1]]});
  c.after(t=>{const p=tip(t),h=m.sock.Rp.getWorldPosition(V()).add(V(.01,.035,.02)),d=h.sub(p).normalize();pc.position.copy(p);pc.quaternion.setFromUnitVectors(V(0,1,0),d)})},
 camera:rig([{t:372.4,pos:[.03,1.13,.17],target:[.018,.766,.012],fov:33},{t:374.5,pos:[.024,.985,.085],target:[.022,.766,.032],fov:26},{t:376.3,pos:[.023,.965,.078],target:[.022,.766,.033],fov:23}],{hand:.03}),post:{shadow:[0,.77,.03,.5],aperture:0,grade:{ao:0}}},
/* 18 there are no men. There is a needle, a white bead, a blue one; and one that gets away */
{id:'s09_18',ok:['OUT'],beats:['s09b06'],t0:376.302,t1:379.95,...AUG,step:24,relight:LUX,
 async setup(c){const w=await sewing(c,{pull:[[376.3,.75],[376.75,0],[377.05,0],[377.75,1],[378.15,.9],[378.62,.55],[379.1,.55],[379.5,.62],[380,.60]],n:t=>t<377.05?4:5});
  // the one that slips: off the fingers, into the tin
  const b=c.prop('bead_blue');b.scale.setScalar(BS);const F0=379.16;c.before(t=>{const h=w.hand(Math.min(t,F0)),v=t-F0;b.visible=t>378.45;const q=w.tin;if(v<=0)b.position.set(h[0]+.030,h[1]-.028,h[2]+.012);else{const T1=.23,u=Math.min(1,v/T1),v2=Math.max(0,v-T1),hop=.028*Math.abs(Math.sin(PI*cl(v2/.16)))*(v2<.16)+.010*Math.abs(Math.sin(PI*cl((v2-.16)/.10)))*(v2>.16&&v2<.26);b.position.set(mix(h[0]+.030,q[0],u),mix(h[1]-.028,q[1]+.010,u*u)+hop,mix(h[2]+.012,q[2],u))}});
  w.ada.look(w.S).look(w.tin,{t:379.36,blend:.2})},
 camera:rig([{t:376.3,pos:[-.04,.80,1.02],target:[-.165,.30,.69],fov:23,focus:t=>[-.21,.36,.69]},{t:379.95,pos:[-.05,.80,1.0],target:[-.120,.285,.725],fov:26}],{hand:.06}),post:{shadow:[-.2,.3,.6,.8],aperture:.18}},
/* 19 up from the hands to the face. The brightest, stillest shot of the film */
{id:'s09_19',ok:['OUT'],beats:['s09b06'],t0:379.95,t1:384.1,...AUG,step:24,relight:LUX,catch:1,
 async setup(c){const w=await sewing(c,{pull:[[379.9,.6],[380.5,0],[380.8,0],[381.55,1],[382.0,.85],[382.6,0],[382.95,0],[383.7,1],[384.2,.9]],n:t=>t<380.8?5:t<382.95?6:7}),a=w.ada;
  a.look(w.S).look(LOC(.10,.44,.75),{t:383.0,blend:.6,blink:false}).emotion('relieved',.55);a.face_('smile',[[380.5,0],[382.2,.18],[384.2,.24]]).lungs([[380,.1],[381,.6],[382.3,.05],[383.3,.55],[384.2,.2]]);a.key('hd',[[381.8,[0,0,0]],[382.8,[-.04,0,.07]],[384.3,[-.05,0,.08]]])},
 camera:rig([{t:379.95,pos:[-.02,.76,1.10],target:[-.21,.35,.64],fov:24,focus:t=>[-.21,.40,.68]},{t:381.0,pos:[.03,.68,1.18],target:[-.215,.40,.62],fov:26},{t:383.6,pos:[.09,.53,1.28],target:[-.235,.555,.52],fov:26,focus:[-.24,.64,.50]},{t:384.1,pos:[.09,.53,1.28],target:[-.235,.555,.52],fov:26}],{hand:.06}),post:{shadow:[-.2,.4,.55,1.1],aperture:.28},text:[{kind:'label',text:'Wrangel Island, August 1, 1923',t0:380.3,t1:383.7,x:.062,y:.90,size:50}]},
/* 20 "They're for Bennett." The outline she drew two years ago is already longer than the slipper: he will have grown */
{id:'s09_20',beats:['s09b06'],t0:384.1,t1:387.024,...AUG,step:24,relight:LUX,catch:1,
 async setup(c){const a=await actor(c,'ada_indoor');a.place(...SEW).pose('idle',{on:'sitGround'});const L=LOC;c.hide(c.set.ps.slipperR,c.set.ps.slipperL,c.set.ps.foot);
  const pp=c.prop('foot_outline'),sl=c.prop('slipperL');const N=[0,.62,.78];
  // paper stands in the left hand, tilted to the light; the slipper is laid sole-first on the drawing, heel to heel
  const base=t=>L(.035,.355+.004*Math.sin(t*1.3),.345),put=t=>1-EASE.s(cl((t-384.45)/.55));
  const Q=new T.Quaternion().setFromEuler(new T.Euler(-.62,SEW[2]+PI,0,'YXZ'));
  const FL=new T.Quaternion().setFromAxisAngle(V(0,1,0),PI);const NP=V(0,1,0).applyQuaternion(Q),UP=V(0,0,-1).applyQuaternion(Q);if(UP.y<0)UP.negate();c.before(t=>{const b=base(t);pp.position.set(...b);pp.quaternion.copy(Q).multiply(FL);pp.scale.setScalar(1.05);const u=put(t),pr=.010*sm(385.75,386.1,t);const o=V(0,.056+.05*u,.092-.043+.0-.004).add(V(0,0,-.0)).applyQuaternion(Q);sl.position.set(b[0]+o.x-.06*u,b[1]+o.y+.03*u,b[2]+o.z);sl.quaternion.copy(Q).multiply(new T.Quaternion().setFromEuler(new T.Euler(0,PI,0)));sl.scale.set(1,1,1)});
  a.grab('L',{at:t=>{const b=base(t);return[b[0]+.02-NP.x*.036,b[1]-.03-NP.y*.036,b[2]-NP.z*.036]},f:[UP.x-.25,UP.y,UP.z],n:[NP.x,NP.y,NP.z],curl:.10,thumb:.2,w:[[0,1]]});pinchEdge(a,{side:'R',at:()=>{sl.updateMatrixWorld(true);const p=sl.localToWorld(V(.004,-.004,-.040));return[p.x,p.y,p.z]},dir:[.42,-.82,.30],n:[.30,-.25,-.92]});a.elbow('R',[-.85,-.4,.1]);
  a.look(t=>base(t)).look(t=>{const b=base(t);return[b[0]-.6,.95,b[2]+3.4]},{t:386.15,blend:.7,blink:false}).emotion('thinking',.7).emotion('relieved',.55,{t:385.1,blend:.4}).emotion('happy',.60,{t:385.45,blend:.7}).emotion('worried',.45,{t:386.35,blend:.8});a.face_('browDown',[[384.4,0],[384.75,.45],[385.15,.05]]).face_('smile',[[385.3,0],[385.8,.18],[387,.12]]);a.key('hd',[[384.4,[0,0,0]],[384.8,[.04,0,-.08]],[385.6,[0,0,.10]],[387.1,[0,0,.08]]]).lungs([[384.1,.2],[384.9,.7],[385.4,.1],[386.2,.8],[387,.1]])},
 camera:rig([{t:384.1,pos:[.08,.62,1.24],target:[-.215,.455,.58],fov:29,focus:t=>[-.21,.45,.62]},{t:387.02,pos:[.08,.62,1.20],target:[-.22,.505,.56],fov:32.5}],{hand:.06}),post:{shadow:[-.2,.4,.55,1.1],aperture:.16},fade:{out:.22}},
];
for(const s of shots)if(s.set=='snowfield'){const f=s.setup;s.setup=async c=>{const S=c.set;if(!S._nullTracks){S._nullTracks=1;const d=S.setTracks;S.setTracks=(l,n)=>d(l||[],n)}return f(c)}}
// beach_camp and tent share one camp: after a tent shot its lantern lights and kettle steam stay switched on in the exterior. Put them out, so that a shot looks the same whatever was drawn before it.
for(const s of shots)if(s.set=='beach_camp'){const f=s.setup;s.setup=async c=>{const k=c.set.camp,m=k.main;for(const T_ of[k.main,k.second])for(const o of T_.g.children)if(o.isLight&&o!==T_.spot&&o!==T_.pt)c.hide(o);for(const o of k.g.children)if(o.isMesh&&o.material?.isShaderMaterial&&!k.smoke.includes(o))c.hide(o);return f(c)}}
