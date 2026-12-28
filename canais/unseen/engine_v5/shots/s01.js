// Scene 1, cold open. Benchmark scene: read it next to GUIDE.md.
import{T,V,rig,LENS,orb,off,makeLine,curve,EASE,bump,kick,h1,n1,sm,mix,cl,PI,eyesOf,mixPose,POSES,plume}from'./core.js';
import{palmOn}from'../chars/char.js';
const TENT={set:'tent',state:'second_tent_june'},OUT={set:'beach_camp',state:'june_morning'};
const X0=4.6,Z0=-4.4,b=(x,y,z)=>[x+X0,y,z+Z0];// tent space -> beach space
const big=(c,a,s=1.4)=>c.after(()=>{a.group.scale.setScalar(a.scale*s);a.group.updateMatrixWorld(true)});// bears seen only as shadows are scaled up
// Ada's bed: no spare coat on the pegs (she sleeps in it), furs pulled up over her legs, the rifle within reach
// the bears walk along the sunny wall, 1.1 m/s would be too fast for dread: .86 m/s. z0 = position at t 6
const prowl=(c,a,z,x=-2.75,v=.86)=>{a.path([{t:-6,x,z:z-12*v},{t:16,x,z:z+10*v}],{gait:'walk'});big(c,a)};
const bearHead=a=>t=>{const r=a._root(t);return[-1.4,1.35,cl(r.z+1.1,-1.2,.35)]};
const MOTHER=[-1.5,1.05,-.35],CUB=[-1.5,.95,1.05],VICAT=[-.16,.30,.0];
const stalk=(c,a,z,t,x=-2.75)=>{a.path([{t:t-4,x,z:z-1.0},{t:t+6,x,z:z+.45}],{gait:'walk'}).pose('sniff');big(c,a,1.25)};
// interiors where a face must read: a soft unshadowed bounce from the sunny wall
const FACE={rimI:1.5,rimC:[1,.80,.55],rimD:[-70,24]};
const SUN={sun:[-64,10],sunC:[1,.73,.44],sunI:6.2,ambI:1.0,hor:[1.25,1.0,.82],glow:1.2,rimI:1.3,rimC:[.90,.92,1],rimD:[105,22],fog:{c:[.40,.48,.60],s:[1.15,.80,.50],d:.0011,h:.006,start:6},grade:{exposure:.98,contrast:1.14,sat:1.12,shadowTint:[-.010,.0,.024],highTint:[.012,.004,-.008],bloom:.14,vignette:.24}};
const A={x:X0-.2,z:Z0+4.1},at=(x,y,z)=>()=>[A.x+x,y,A.z+z];// where she fires, falls and sits
// the outside seen from the door: same tent state, higher sun, cooler and brighter air
const DAY={sun:[-62,11],sunC:[1,.80,.56],sunI:5,grade:{exposure:.92,contrast:1.08,sat:1.06,shadowTint:[-.006,0,.014]}};
/** the west wall as cloth that can be pushed from outside: the wall of the shell is re-tessellated (copy, the set is untouched) and displaced per frame.
 o.depth(t) = how far the muzzle of `bear` pushes in (m) at the place where its nose throws its shadow; o.flank(t) = [z, half length, depth] of a body leaning along the wall */
export function press(c,bear,o={}){const SH=c.set.T_.parts.shell,L=[],src=[];SH.traverse(m=>{if(m.isMesh)src.push(m)});
 for(const m of src){m.geometry.computeBoundingBox();const bb=m.geometry.boundingBox;if(bb.max.x<-1.4&&bb.min.z>.7){c.hide(m);continue}/* the patch just over her face would hide the muzzle */const g=m.geometry.index?m.geometry.toNonIndexed():m.geometry.clone(),A=g.attributes,N=A.position.count,names=Object.keys(A).filter(n=>!n.startsWith('_')),out=Object.fromEntries(names.map(n=>[n,[]]));let any=false;
  const get=(n,i)=>{const q=A[n],r=[];for(let k=0;k<q.itemSize;k++)r.push(q.getComponent(i,k));return r},lerp=(x,y,z,u,v)=>x.map((e,k)=>e+(y[k]-e)*u+(z[k]-e)*v);
  for(let i=0;i<N;i+=3){const w=[0,1,2].every(k=>A.position.getX(i+k)<-1.40&&A.position.getY(i+k)<1.20),S=w?(m===src[0]?5:m===src[1]?8:10):1;any||=w;for(const n of names){const a=get(n,i),b=get(n,i+1),d=get(n,i+2),P=(u,v)=>out[n].push(...lerp(a,b,d,u/S,v/S));for(let u=0;u<S;u++)for(let v=0;v<S-u;v++){P(u,v);P(u+1,v);P(u,v+1);if(u+v<S-1){P(u+1,v);P(u+1,v+1);P(u,v+1)}}}}
  if(!any)continue;const G_=new T.BufferGeometry();for(const n of names)G_.setAttribute(n,new T.Float32BufferAttribute(out[n],A[n].itemSize));const q=new T.Mesh(G_,m.material);q.receiveShadow=true;q.castShadow=false;q.frustumCulled=false;c.hide(m);c.add(q,m.parent);q.position.copy(m.position);q.quaternion.copy(m.quaternion);q.scale.copy(m.scale);
  const p=G_.attributes.position,n=G_.attributes.normal,I=[];for(let i=0;i<p.count;i++)if(p.getX(i)<-1.35&&p.getY(i)<1.22)I.push(i);L.push({p,n,I,k:m===src[0]?0:.09,p0:p.array.slice(),n0:n.array.slice(),C:G_.attributes.color,c0:G_.attributes.color.array.slice()})}
 const POSTS=[];c.set.T_.parts.frame.traverse(o=>{if(!o.isMesh)return;const p=o.geometry.attributes.position,H={};for(let i=0;i<p.count;i++)if(p.getX(i)<-1.30&&p.getY(i)>.3&&p.getY(i)<1.0||p.getX(i)<-1.30&&Math.abs(p.getY(i))<.05){const k=Math.round(p.getZ(i)*5)/5;(H[k]??=[]).push(p.getZ(i))}for(const k in H)POSTS.push(H[k].reduce((a,b)=>a+b)/H[k].length)});
 const st={y:.4,z:.6};c.posts=POSTS;c.nose=st;
 c.after(t=>{const d=c.set.sunDir,m=V(...(()=>{const q=bear.at('head',o.tip||[0,-.10,.37]);return[q.x,q.y,q.z]})()),k=(-1.5-m.x)/-d[0];st.y=m.y-d[1]*k;st.z=m.z-d[2]*k;const D=o.depth?.(t)||0,F=o.flank?.(t),dir=o.dir??-1;
  const B=(y,z)=>{let b=0;const pin=sm(0,.10,y)*(1-sm(.92,1.12,y));if(D){const u=(z-st.z)*dir,v=y-st.y,rz=u>0?.085:.26,ry=u>0?.085:.105+.10*cl(-u/.4),e=(u/rz)**2+(v/ry)**2;b+=D*Math.exp(-e*.9);const r=Math.hypot(u*.8,v),a=Math.atan2(v,u);b+=D*.30*Math.exp(-r/.30)*(1+.34*Math.cos(a*7+1.3)*sm(.05,.16,r))}
   if(F){const w=Math.exp(-(((z-F[0])/F[1])**4)),h=Math.exp(-(((y-.72)/.34)**2));b+=F[2]*w*h*(1+.16*n1(3,z*9+t*2)+.10*n1(5,z*21+y*13))}
   for(const q of POSTS)b*=1-.97*Math.exp(-(((z-q)/.13)**2));/* the cloth stays behind the posts */
   return b*pin};
  for(const{p,n,I,k,p0,n0,C,c0}of L){const P=p.array,N=n.array,e=.012;for(const i of I){const y=p0[i*3+1],z=p0[i*3+2],b=B(y,z);P[i*3]=p0[i*3]+b*(1+k);const s=Math.sign(n0[i*3])||1,gy=(B(y+e,z)-b)/e,gz=(B(y,z+e)-b)/e;let nx=n0[i*3],ny=n0[i*3+1]-s*gy,nz=n0[i*3+2]-s*gz;const l=Math.hypot(nx,ny,nz)||1;N[i*3]=nx/l;N[i*3+1]=ny/l;N[i*3+2]=nz/l;/* backlit cloth hardly shows relief: a soft side light and the touch of the nose, painted into the vertex colour */const w=C.itemSize,sh=Math.max(.25,1-.55*cl(gy,-1.2,1.2)-.36*cl(gz,-1.2,1.2))*(1-.42*cl(b/.2)**2);for(let q=0;q<3;q++)C.array[i*w+q]=c0[i*w+q]*sh}p.needsUpdate=n.needsUpdate=C.needsUpdate=true}});return st}
// on the first night after she has moved she sleeps on the floor, along the sunny wall: x -1.12, head at z .55, face to the room
export const BX=-1.27,BZ=1.10;
export function floorBed(c,ada){c.set.setCoats([0]);c.hide(c.set.props.bucket);c.set.T_.parts.stores.traverse(o=>{if(o.isMesh&&(o.material.name||o.name)!='plank')c.hide(o)});const m=c.prop('fur_cover');m.position.set(BX+.27,.045,BZ-.05);m.scale.set(1,.3,1.25);
 const f=c.prop('fur_cover');f.position.set(BX+.04,.075,BZ+.42);f.userData.drape({x:0,z0:-.55,z1:.60,w:.22,h:.20,feet:.13,knee:.05,breath:0});
 const p=c.prop('flour_sack');p.position.set(BX+.04,.04,BZ-.62);p.rotation.set(PI/2,0,PI/2);p.scale.set(.9,.9,.45);
 ada.place(BX,BZ,0).pose('lieSide',{h:.085,side:'L'}).key('ft',[[0,[0,-.26,-.17,0,-.24,-.22]]]);return{m,f,p}}
// NZ: root z of the bear whose nose is over her face; NOSE: where its shadow nose is on the cloth; sniff: a breath in (cloth sucked to the nose) and out (cloth pushed)
const NZ=2.78,NOSE=c=>()=>[-1.4,c.nose?.y??.4,c.nose?.z??.7],bg=(c,a,s=1.3)=>c.after(()=>{a.group.scale.setScalar(a.scale*s);a.group.updateMatrixWorld(true)});
const sniff=(t,t0,d)=>{const u=(t-t0)/d;return u<=0||u>=1?0:-.45*Math.sin(PI*cl(u/.35))*(u<.35)+Math.sin(PI*cl((u-.35)/.65))*(u>=.35)};
// she threw the flap open at 23.9: it stays open outside
const open_=c=>c.before(()=>{const f=c.set.camp.second.flap;f.L=1;f.R=1.02;f.wind=.12});
/** blown snow on the rifle stock over the scratched L K; wiped(t) 0 = all there .. 1.25 = clean */
const frost=(c,r,wiped)=>{
  // a film of blown snow, half transparent, grainy; the sleeve takes it off in two strokes (first the front half, then the letters)
  const W=640,HH=240,cv=document.createElement('canvas');cv.width=W;cv.height=HH;const g=cv.getContext('2d'),im=g.createImageData(W,HH),tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=8;
  const vn=(x,y,k)=>{const i=Math.floor(x),j=Math.floor(y),u=sm(0,1,x-i),v=sm(0,1,y-j),q=(a,b)=>h1(a*1.7+b*57.3+k*13.1);return mix(mix(q(i,j),q(i+1,j),u),mix(q(i,j+1),q(i+1,j+1),u),v)};
  const base=new Float32Array(W*HH),edge=new Float32Array(W*HH);for(let y=0;y<HH;y++)for(let x=0;x<W;x++){const u=x/W,v=y/HH,e=Math.hypot((u-.5)*2.05,(v-.5)*2.1),n=.5*vn(x/70,y/26,1)+.3*vn(x/22,y/11,2)+.2*vn(x/7,y/5,3),gr=vn(x/1.8,y/1.8,4);base[y*W+x]=sm(.46,.86,n+.30*(1-e)+.10*gr)*(1-sm(.72,1.0,e))*(.35+.75*gr);edge[y*W+x]=.10*vn(x/9,y/16,5)+.05*gr}
  const fr=new T.Mesh(new T.PlaneGeometry(.215,.080).rotateY(-PI/2),new T.MeshStandardMaterial({map:tx,transparent:true,roughness:.95,depthWrite:false}));fr.position.set(-.0224,-.045,-.190);fr.castShadow=false;fr.receiveShadow=true;r.add(fr);let sig=-1;
  c.before(t=>{const q=wiped(t),k=Math.round(q*90);if(k==sig)return;sig=k;for(let i=0;i<W*HH;i++){const u=1-(i%W)/W,a=base[i]*(q?sm(-.03,.03,u-q*1.05+edge[i]):1);im.data[i*4]=240;im.data[i*4+1]=245;im.data[i*4+2]=252;im.data[i*4+3]=235*Math.min(1,a)}g.putImageData(im,0,0);tx.needsUpdate=true})};
export const shots=[
/* 01 first frame: a bear's head, larger than the sleeping woman, is already on the cloth above her. It lowers its nose to her face and leans it into the canvas.
   Nobody moves but the bear. The cat has seen it; it makes itself flat */
{id:'s01_01',beats:['s01b01'],t0:0,t1:3.55,...TENT,cast:['ada_island','vic'],ok:['EYES'],
 async setup(c){const ada=await c.actor('ada_island'),vic=await c.actor('vic'),bear=await c.actor('bear');floorBed(c,ada);ada.eyes(1);
  vic.lift=.072;vic.place(-.66,.40,-1.25).pose('lie').pose('flat',{t:1.7,blend:.7}).look(NOSE(c)).ears(.25).ears(1,{t:1.6,blend:.3}).eyes(0);
  bear.path([{t:-2,x:-2.3,z:NZ+.75},{t:1.75,x:-2.3,z:NZ},{t:9,x:-2.3,z:NZ-.03}],{gait:'walk'}).pose('sniff');bear.lift=.21;bg(c,bear);
  press(c,bear,{depth:t=>.15*sm(1.35,2.05,t)+.028*sniff(t,2.45,.55)+.03*sniff(t,3.1,.5)})},
 camera:rig([{t:0,pos:[.30,.60,.90],target:[-1.4,.52,.84],fov:39,focus:[-1.2,.25,.6],aperture:.12},{t:3.55,pos:[.02,.52,.82],target:[-1.4,.44,.72],fov:35}],{hand:.10}),post:{shadow:[-1,.5,.7,3.2],grade:{exposure:.70}},step:24,
 text:[{kind:'label',text:'Wrangel Island, Arctic Ocean, June 1923',t0:.45,t1:3.3,in:.35,out:.3,x:.045,y:.935}]},
/* 02 centimetres. The breath pushes the cloth against her hair (3.62, 5.08). Her eyes open, she fills her lungs, and does not move anything else */
{id:'s01_02',beats:['s01b01'],t0:3.55,t1:6.1,catch:.7,...TENT,relight:{rimI:.7,rimC:[1,.86,.66],rimD:[70,24]},
 async setup(c){const ada=await c.actor('ada_island'),bear=await c.actor('bear');floorBed(c,ada);
  ada.eyes(1).eyes(.70,{t:4.40,blend:.12}).eyes(.9,{t:4.52,blend:.06}).eyes(0,{t:4.64,blend:.12}).stare(4.3,7);
  ada.face_('squint',[[3.7,0],[3.9,.35],[4.6,0]]).face_('browDown',[[3.7,0],[3.95,.4],[4.7,0]]).emotion('afraid',.9,{t:4.72,blend:.4});
  ada.face_('gaze',[[4.75,[0,0]],[4.90,[-.10,-.12]],[5.10,[-.10,-.12]],[5.20,[-.50,-.30]]]).face_('squint',[[5.08,0],[5.2,.35],[5.7,.1]]);
  ada.lungs([[4.55,0],[4.95,1],[7,1]],.8).holdBreath(4.9,8);
  bear.place(-2.3,NZ-.15,PI).pose('sniff');bear.lift=.13;bg(c,bear);
  press(c,bear,{depth:t=>.15+.045*sniff(t,3.62,.8)+.07*sniff(t,5.08,.9)-.02*sm(4.3,4.9,t)})},
 camera:rig([{t:3.55,pos:[-.02,.36,.70],target:[-1.25,.30,.66],fov:24,focus:[-1.13,.22,.55],aperture:.28},{t:6.1,pos:[-.10,.34,.68],target:[-1.25,.29,.64],fov:21}],{hand:.12}),post:{shadow:[-1.2,.4,.7,2.4],grade:{exposure:.72}},step:24},
/* 03 the whole animal walks along her, its fur drags over the cloth (7.05). She lies under it with open eyes. */
{id:'s01_03',beats:['s01b01'],t0:6.1,t1:7.95,catch:.7,...TENT,
 async setup(c){const ada=await c.actor('ada_island'),vic=await c.actor('vic'),bear=await c.actor('bear');floorBed(c,ada);
  ada.eyes(0).emotion('afraid',.9).stare(6,8).holdBreath(6,9).look([-1.45,1.0,1.1]).face_('gaze',[[6,[-.35,-.25]]]);
  vic.lift=.072;vic.place(-.66,.40,-1.25).pose('flat').ears(1).look([-1.5,.8,1.2]);
  bear.path([{t:3,x:-2.34,z:-1.75-3.1*1.25},{t:11,x:-2.34,z:-1.75+4.9*1.25}],{gait:'walk'});bg(c,bear,1.3);
  press(c,bear,{flank:t=>[bear._root(t).z+1.15,.50,.20*sm(6.35,7.05,t)]})},
 camera:rig([{t:6.1,pos:[.42,.34,1.30],target:[-1.4,.54,.60],fov:50,focus:[-1.1,.3,.8],aperture:0},{t:7.95,pos:[.30,.32,1.28],target:[-1.4,.56,.64],fov:49}],{hand:.16}),post:{shadow:[-1,.7,.5,4.2],grade:{exposure:.72}},step:24},
/* 04 the hand goes for the rifle a finger at a time; at the third breath (8.55) it stops dead; then it closes. Her eyes never leave the cloth */
{id:'s01_04',beats:['s01b01'],t0:7.95,t1:9.909,catch:.7,...TENT,relight:{rimI:.6,rimC:[1,.86,.66],rimD:[70,24]},
 async setup(c){const ada=await c.actor('ada_island'),bear=await c.actor('bear');floorBed(c,ada);
  const gun=c.prop('rifle');gun.position.set(-.82,.115,.80);gun.rotation.set(0,-.25,1.5,'YXZ');c.hide(c.set.props.rifle);gun.updateMatrixWorld(true);
  ada.eyes(0).emotion('afraid',1).stare(7,10).holdBreath(7.8,9.3).face_('gaze',[[7.9,[-.42,-.28]],[9.45,[-.42,-.28]],[9.56,[.15,.05]]]);
  const u=t=>curve([[7.9,0],[8.08,.30],[8.22,.30],[8.46,.62],[8.98,.62],[9.24,1]],t);
  ada.contact('R',{ref:'palm',at:t=>[mix(-.99,-.812,u(t)),.150+.02*bump(t,9.1,.14,.12),mix(.80,.80,u(t))],f:[.88,-.10,-.42],n:[0,-1,.05]}).elbow('R',[-.1,.35,.9]).shape('R','drape').shape('R','wrap',{t:9.18,blend:.22});
  bear.path([{t:4,x:-2.3,z:NZ+.9},{t:8.4,x:-2.3,z:NZ+.10},{t:14,x:-2.3,z:NZ+.06}],{gait:'walk'}).pose('sniff');bear.lift=.21;bg(c,bear);
  press(c,bear,{depth:t=>.10*sm(8.2,8.5,t)+.06*sniff(t,8.55,.8)})},
 camera:rig([{t:7.95,pos:[.02,.36,1.12],target:[-1.10,.175,.72],fov:29,focus:[-.85,.15,.80],aperture:.3},{t:8.9,pos:[-.02,.35,1.10],target:[-1.10,.175,.72],fov:27.5,focus:[-.85,.15,.80]},{t:9.6,pos:[-.04,.35,1.09],target:[-1.08,.178,.71],fov:27,focus:[-1.13,.22,.55]},{t:9.95,pos:[-.05,.35,1.09],target:[-1.08,.178,.71],fov:27,focus:[-1.13,.22,.55]}],{hand:.2}),post:{shadow:[-1.1,.4,.8,2.4],grade:{exposure:.72}},step:24},
/* 05 what she sees through one finger of open canvas. The mother looks up at the exact spot where we are */
{id:'s01_05',beats:['s01b02'],t0:9.909,t1:11.75,...TENT,
 async setup(c){const bear=await c.actor('bear'),cub=await c.actor('cub');c.relight(DAY);
  bear.place(-.42,6.2,2.85).pose('sniff').pose('alert',{t:10.42,blend:.42}).look([0,1.05,1.7],{t:10.38,blend:.3}).ears(0).earYaw(.3,{t:10.3});
  cub.path([{t:9,x:-.1,z:7.9,yaw:3.0},{t:10.7,x:-.1,z:7.9,yaw:3.0},{t:11.35,x:.42,z:7.7,yaw:3.0}],{gait:'walk'}).look([0,1.0,1.7],{t:10.8});
  const puff=c.add(plume(14,{size:.08,grow:.34,rise:.05,life:1.3,wind:[.42,0,-.30],spread:.05,a:.3,seed:4}));c.after(t=>{const m=bear.at('head',[0,-.16,.66]);puff.position.copy(m);puff.set(t,[1.25,1.1,.95],.07*bump(t,11.0,.15,.5))});
  c.before(t=>c.set.setFlap(.08+.30*EASE.a(cl((t-9.72)/.45)),.08+.32*EASE.a(cl((t-9.72)/.45))))},
 camera:rig([{t:9.9,pos:[.02,1.10,1.12],target:[.04,.98,6],fov:24,focus:6,aperture:.5},{t:11.7,pos:[.0,1.08,1.36],target:[.10,.90,6],fov:19}],{hand:.45,breathe:1}),post:{shadow:[0,1,4,6]}},
/* 06 hard reverse, one eye. She does not scream: the mouth opens and nothing comes. The canvas falls shut on us */
{id:'s01_06',beats:['s01b02'],t0:11.75,t1:12.65,...TENT,catch:.8,
 async setup(c){const ada=await c.actor('ada_island');c.relight(DAY);ada.place(.0,1.50,0).pose('alert').emotion('afraid',1.35).look([0,1.05,5.9]).face_('AA',[[11.8,0],[12.05,.13,'out']]).face_('wide',[[11.75,0],[11.95,.3,'out']]).lungs([[11.75,.2],[12.0,1,'out']]).holdBreath(11.9,13).stare(11,13).key('hip',[[12.2,[0,0,0]],[12.65,[0,-.10,-.12],'in']]);c.a=ada;
  c.before(t=>{const o=1-EASE.in(cl((t-12.28)/.20));c.set.setFlap(.05+.40*o,.05+.30*o)})},
 camera:(()=>{const r=rig([{t:11.75,pos:[.05,1.1,3.3],target:[.0,1.1,1.6],fov:9.5},{t:12.6,pos:[.05,1.1,3.2],target:[0,1.1,1.6],fov:8}],{hand:.35});return(t,c)=>{const o=r(t),e=eyesOf(c.a);o.target[1]=e[1]-.02;o.pos[1]=e[1]+.02;o.target[0]+=e[0];o.focus=e;o.aperture=.5;return o}})(),post:{shadow:[0,1,2,3]}},
/* 07 back inside, on the floor behind the bed. The barrel shakes; the sum starts: the mother */
{id:'s01_07',beats:['s01b02','s01b03'],t0:12.65,t1:18.15,...TENT,relight:FACE,catch:.6,
 async setup(c){const ada=await c.actor('ada_island'),vic=await c.actor('vic'),bear=await c.actor('bear'),cub=await c.actor('cub');c.set.setCoats([0]);c.rifle(ada);
  ada.place(.10,-.50,-1.35).pose('rifleHold').pose('rifleHold',{on:'crouch',t:12.45,blend:.55}).pose('aim',{on:'crouch',target:MOTHER,shake:2.4,t:13.45,blend:.6});
  ada.emotion('afraid',1.15).look(MOTHER,{t:12.7,blend:.3}).look([-.3,1.0,.5],{t:16.5,blend:.35}).look(MOTHER,{t:17.05,blend:.3,blink:false}).look(CUB,{t:17.75,blend:.3,blink:false}).stare(12.6,16.4).stare(16.9,18.2);
  c.speak(ada,'s01b03',{accents:.8,mouth:.82});ada.face_('stretch',[[12,-.18]]).face_('frown',[[14.2,0],[14.6,.18],[16.5,.18],[16.8,.5],[17.7,.45],[18.1,.3]]).face_('EE',[[16.7,0],[16.9,-.22],[17.6,-.22],[17.8,0]]).face_('browSad',[[16.6,0],[17,.3]]);
  ada.key('hd',[[15.95,[0,0,0]],[16.12,[.02,.10,.02]],[16.30,[.02,-.10,-.02]],[16.48,[0,.06,0]],[16.62,[0,0,0]]]);// the small "no" at the first answer
  ada.lungs([[12.65,.9],[13.0,.2],[13.3,.9],[13.62,.2],[13.95,1],[14.3,.7],[15.3,.2],[15.45,.8],[16.5,.1],[16.85,.9],[17.7,0],[18.1,.8]]);
  vic.place(.02,-.06,-1.2).pose('flat').look([-1.4,1.2,.0]).ears(1);
  stalk(c,bear,-1.05,13);stalk(c,cub,1.0,13.4,-2.9);c.dim(t=>.86+.14*Math.sin(t*1.3))},
 camera:rig([{t:12.65,pos:[-.86,.66,.62],target:[.0,.80,-.45],fov:36,focus:[0,.8,-.4],aperture:.35},{t:13.4,pos:[-.86,.62,.62],target:[-.02,.76,-.45],fov:32},{t:18.1,pos:[-.70,.66,.50],target:[-.02,.80,-.45],fov:24}],{hand:.55}),post:{shadow:[0,1,0,4.5]}},
/* 08 over her shoulder: the barrel crosses from the mother to the cub. The mother's shadow answers */
{id:'s01_08',beats:['s01b03'],t0:18.15,t1:20.98,...TENT,relight:{...FACE,grade:{exposure:.76}},
 async setup(c){const ada=await c.actor('ada_island'),bear=await c.actor('bear'),cub=await c.actor('cub');c.set.setCoats([0]);c.rifle(ada);
  const aim=t=>{const u=EASE.a(cl((t-18.2)/.55)),v=sm(20.0,20.5,t);return MOTHER.map((x,i)=>mix(mix(x,CUB[i],u),[-1.5,1.35,.1][i],v))};
  ada.place(.10,-.50,-1.35).pose('aim',{on:'crouch',target:aim,shake:2.6}).emotion('afraid',1.1).look(CUB,{t:18.0}).look(MOTHER,{t:19.7,blend:.3});c.speak(ada,'s01b03',{accents:1});
  // two clean profiles nose to nose on the wall: the small one stops, the big one steps in over the barrel
  bear.path([{t:10,x:-2.5,z:-2.15},{t:19.45,x:-2.5,z:-2.15},{t:20.8,x:-2.5,z:-1.45}],{gait:'walk'}).pose('sniff').pose('alert',{t:19.7,blend:.6});
  cub.place(-2.15,2.0,PI).pose('stand').pose('alert',{t:18.6,blend:.4}).look([-2.1,.75,-1]);cub.lift=.10;bg(c,cub,1.0);big(c,bear,1.25)},
 camera:rig([{t:18.15,pos:[.86,.98,.42],target:[-.95,.86,-.20],fov:42,focus:[-1.45,.9,.8],aperture:.12},{t:19.5,pos:[.84,.98,.40],target:[-.95,.88,-.22],fov:41},{t:20.9,pos:[.74,.97,.34],target:[-.95,.93,-.26],fov:40}],{hand:.45}),post:{shadow:[0,1,0,4.5]}},
/* 09 "...and eat me up": she says it to the cat. Then the fear goes somewhere: breath out, brow down, up and out of frame */
{id:'s01_09',beats:['s01b03','s01b04'],t0:20.98,t1:23.65,...TENT,relight:FACE,catch:.7,
 async setup(c){const ada=await c.actor('ada_island'),vic=await c.actor('vic'),bear=await c.actor('bear');c.set.setCoats([0]);c.rifle(ada);
  ada.place(.10,-.50,-.9).pose('rifleHold',{on:'crouch'}).pose('rifleHold',{t:23.28,blend:.7}).emotion('afraid',1.1).emotion('sad',.5,{t:21.95,blend:.4}).emotion('determined',1.25,{t:22.75,blend:.45});
  ada.look([-1.4,1.3,0]).look(VICAT,{t:21.05,blend:.28}).look([-.35,1.15,1.9],{t:22.45,blend:.4});c.speak(ada,'s01b03',{accents:.9});
  ada.stare(20.9,21.9).stare(22.7,24);ada.lungs([[21,.6],[21.9,.1],[22.3,1],[22.55,1],[23.15,0]]);ada.key('sp',[[23.0,[0,0,0]],[23.25,[.10,0,0]],[23.6,[-.02,0,0],'out']]);
  vic.lift=0;vic.place(-.16,-.02,2.6).pose('sit').ears(.8).ears(.1,{t:21.9}).look([.05,1.05,-.5]);
  bear.place(-2.75,-.9,0);big(c,bear);c.dim(t=>.86)},
 camera:rig([{t:21,pos:[-.52,.50,.70],target:[-.02,.47,-.42],fov:45,focus:[0,.8,-.4],aperture:.3},{t:22.4,pos:[-.50,.47,.60],target:[-.0,.58,-.42],fov:40},{t:23.6,pos:[-.50,.42,.56],target:[.0,.80,-.40],fov:35}],{hand:.4}),post:{shadow:[0,1,0,4.5]}},
/* 10 out into the white: flap, two steps, over their heads, fire */
{id:'s01_10',beats:['s01b04'],t0:23.65,t1:24.5,...TENT,relight:DAY,
 async setup(c){const ada=await c.actor('ada_island'),bear=await c.actor('bear'),cub=await c.actor('cub');const r=c.rifle(ada);c.set.setCoats([0]);
  ada.path([{t:23,x:0,z:1.05,yaw:0},{t:23.78,x:0,z:1.05,yaw:0},{t:24.45,x:-.05,z:2.45,yaw:0},{t:24.76,x:-.05,z:2.45,yaw:0},{t:25.1,x:-.02,z:2.20,yaw:.06,step:1}]);
  ada.pose('rifleHold').pose('aim',{target:[-.2,3.1,8],shots:[24.75],kick:1.5,shake:1,t:24.18,blend:.42}).emotion('determined',1).look([-.3,1.1,7]);
  ada.grab('L',{at:t=>[.05+.55*sm(23.7,24.0,t),1.15,1.75+.2*sm(23.7,24,t)],f:[.3,.2,.9],n:[.6,0,.6],curl:.15,w:[[23.55,.3],[23.7,1],[24.0,1],[24.25,0]]});
  bear.place(-1.55,7.6,2.85).pose('alert').look([0,1.2,2]).pose('startle',{t:24.80,blend:.16}).ears(1,{t:24.8,blend:.1});cub.place(.95,8.9,3.25).look([0,1.2,2]).pose('startle',{t:24.84,blend:.16});
  c.before(t=>c.set.setFlap(EASE.a(cl((t-23.72)/.34)),1.02*EASE.a(cl((t-23.70)/.32))))},
 camera:(()=>{const r=rig([{t:23.65,pos:[.42,1.38,-.35],target:[-.1,1.12,4],fov:40},{t:25.2,pos:[.40,1.42,.15],target:[-.15,1.22,5],fov:38}],{hand:.5,shakes:[{t:24.75,a:1.2}]});return t=>{const o=r(t);o.grade={exposure:.92*(1+1.5*sm(23.72,23.92,t)*(1-EASE.out(cl((t-23.95)/.8)))),bloom:.16+.4*bump(t,23.95,.15,.7)};return o}})(),post:{shadow:[0,1,3.5,6.5]}},
/* 11 the shot. Medium close, so that the decision and the blow are on her face: eyes shut on the bang, shoulder thrown back, one step */
{id:'s01_11',beats:['s01b04'],t0:24.5,t1:25.33,...OUT,relight:SUN,
 async setup(c){open_(c);/* the pipe of the other tent sat on the muzzle like a hook */c.hide(c.set.camp.main.parts.stove,c.set.camp.main.parts.pipe,c.set.camp.smoke[0]);const ada=await c.actor('ada_island');const r=c.rifle(ada);const x=X0-.05,z=Z0+2.95;
  ada.path([{t:24,x,z,yaw:0},{t:24.76,x,z,yaw:0},{t:25.08,x:x+.04,z:z-.30,yaw:.10,step:1}]).pose('aim',{target:[x-.6,3.0,z+8],shots:[24.75],kick:1.7,shake:1.2}).emotion('determined',1.3).emotion('afraid',.7,{t:24.95,blend:.3}).look([x-1.2,1.05,z+6]);
  ada.blinkAt(24.80).stare(24,25.4).face_('squint',[[24.55,0],[24.72,.55],[24.95,.6],[25.2,.1]]).face_('stretch',[[24.75,0],[24.80,.5,'out'],[25.2,.1]]).lungs([[24.4,1],[24.74,1],[24.86,.1,'out'],[25.3,.8]]);
  ada.key('hd',[[24.75,[0,0,0]],[24.83,[-.16,.05,.05],'out'],[25.2,[.03,0,0]]]);c.gunfire(r,[24.75],{wind:[.6,.1,.5]})},
 camera:(()=>{const r=rig([{t:24.5,pos:b(1.62,1.0,4.35),target:b(-.02,1.26,3.36),fov:34,focus:b(0,1.2,2.95),aperture:.25},{t:25.3,pos:b(1.60,1.0,4.25),target:b(-.02,1.25,3.26),fov:33}],{hand:.4,shakes:[{t:24.75,a:1.5}]});return t=>{const o=r(t);o.grade={exposure:.98*(1+.28*(t>=24.745&&t<24.79))};return o}})(),post:{shadow:b(0,0,3).concat(2.6)}},
/* 12 the bears wheel. We are lower than they are; she is the small thing making the noise */
{id:'s01_12',beats:['s01b04'],t0:25.33,t1:27.55,...OUT,relight:SUN,
 async setup(c){open_(c);const ada=await c.actor('ada_island'),bear=await c.actor('bear'),cub=await c.actor('cub');const r=c.rifle(ada);
  ada.place(A.x,A.z-.6,0).pose('aim',{target:[A.x-3,4.2,A.z+7],shots:[24.75,26.18,27.28],kick:1.5,shake:1}).emotion('determined',1.2).look([A.x-3,1,A.z+8]);
  const run=(a,K)=>a.path(K.map(([t,x,z,yaw])=>({t,x:X0+x,z:Z0+z,...(yaw?{yaw}:{})})),{gait:'gallop'}).ears(1);
  run(cub,[[23,1.0,8.6,3.2],[24.86,1.0,8.6,3.2],[25.52,1.0,8.6,.45],[25.95,1.35,9.4],[26.45,1.15,12.0],[28.1,.2,22]]);run(bear,[[23,-1.3,7.7,2.9],[24.92,-1.3,7.7,2.9],[25.66,-1.3,7.7,.5],[26.0,-1.0,8.4],[26.55,.35,10.4],[27.1,.6,13.4],[28.5,0,22]]);c.gunfire(r,[26.18,27.28])},
 camera:rig([{t:25.25,pos:b(3.0,.55,11.6),target:b(-.5,1.10,6.2),fov:38},{t:27.55,pos:b(2.8,.58,11.3),target:b(-1.0,1.2,5.9),fov:34}],{hand:.45,shakes:[{t:25.9,a:.35},{t:26.35,a:.6}]}),post:{shadow:b(-1.5,0,6.5).concat(9)}},
/* 13 silence. One held shot: gun down, knees go, and we come to her as the narrator says her name */
{id:'s01_13',beats:['s01b04','s01b05'],t0:27.55,t1:34.4,...OUT,relight:SUN,step:24,
 async setup(c){open_(c);const ada=await c.actor('ada_island'),bear=await c.actor('bear'),cub=await c.actor('cub'),vic=await c.actor('vic');c.rifle(ada);
  ada.place(A.x,A.z,0).pose('aim',{target:[A.x-3,4.2,A.z+7],shots:[27.28]}).pose('rifleHold',{t:28.12,blend:.7}).pose('rifleHold',{on:'crouch',t:28.62,blend:.50}).pose('rifleLap',{on:'sitGround',t:28.98,blend:.62});
  ada.emotion('determined',.8).emotion('afraid',.8,{t:28.3,blend:.5}).emotion('worried',.7,{t:30.6,blend:1.2});const far=[A.x-16,1,A.z+13];ada.look(far);
  ada.lungs([[28,1],[28.75,.9],[29.2,.0,'in'],[29.7,.9],[30.5,0],[31.1,.7],[32,0],[32.7,.5],[33.6,0],[34.4,.5]],1.2);ada.key('sp',[[28.6,[0,0,0]],[28.95,[.10,0,.03]],[29.38,[.30,0,.02],'in'],[29.85,[.10,0,0]],[30.6,[.17,0,.02]],[32.3,[.12,0,0]]]).key('hd',[[28.8,[0,0,0]],[29.15,[-.14,0,0]],[29.52,[.34,0,0],'in'],[30.2,[.10,0,0]],[30.9,[.02,0,0]]]);ada.look(()=>vic.at('head').toArray(),{t:31.55,blend:.45}).look([A.x-14,1,A.z+10],{t:33.0,blend:.6});
  vic.path([{t:29.9,x:A.x+.12,z:Z0+1.75,yaw:0},{t:30.25,x:A.x+.12,z:Z0+1.75,yaw:0},{t:31.95,x:A.x+.40,z:A.z-.02}],{gait:'trot'}).pose('alert').pose('stand',{t:30.2}).pose('sit',{t:32.0,blend:.5}).ears(.5).ears(0,{t:30.8}).look([A.x-6,.4,A.z+4],{t:29}).look(()=>ada.at('eyes').toArray(),{t:30.9,blend:.4});
  bear.path([{t:27,x:X0-7,z:Z0+13},{t:32,x:X0-34,z:Z0+30}],{gait:'gallop'});cub.path([{t:27,x:X0-5.2,z:Z0+13.6},{t:32,x:X0-32,z:Z0+31.5}],{gait:'gallop'})},
 camera:rig([{t:27.55,pos:b(5.7,1.0,5.8),target:b(-1.0,1.0,4.45),fov:35,ease:'s'},{t:29.3,pos:b(5.2,.92,5.7),target:b(-.85,.85,4.40),fov:33},{t:34.4,pos:b(2.05,.74,5.2),target:b(-.42,.64,4.16),fov:28}],{hand:.14}),post:{shadow:b(-1,0,5).concat(7)},
 text:[{kind:'label',text:'Ada Blackjack',t0:31.9,t1:34.3,x:.07,y:.88,size:54,color:'#2b2723',shadow:'rgba(255,255,255,.55)'}]},
/* 14 the hands remember their trade before she does: a seam split by the kick, a loose thread, a thumb */
{id:'s01_14',beats:['s01b05'],t0:34.4,t1:37.296,...OUT,relight:SUN,
 async setup(c){const ada=await c.actor('ada_island');frost(c,c.rifle(ada),()=>0);ada.place(A.x,A.z,0).pose('rifleLap',{on:'sitGround'}).emotion('worried',.4).look(at(.02,.36,.42));
  const poke=t=>curve([[34.4,0],[35.0,0],[35.35,1],[35.55,.55],[35.85,1.05],[36.1,.6],[36.35,1.1],[37.0,1.15]],t),in_=t=>.45*sm(35.2,35.36,t)+.55*sm(35.7,35.86,t);
  const m=c.prop('mitten_hide');m.scale.setScalar(1.12);const M0=at(.005,.365,.40)();c.before(t=>{m.position.set(M0[0]+.004*Math.sin(t*2),M0[1]+.003*Math.sin(t*1.45)-.004*(poke(t)>.9),M0[2]);m.rotation.set(-.85,.30,.12+.02*Math.sin(t*1.1),'YXZ');m.updateMatrixWorld(true)});
  // the seam: sinew stitches with a gap, and the end that has come out
  const S=(u)=>{const y=-.055+.125*u;return V(.012+.006*Math.sin(u*3),y,.0275*Math.sqrt(Math.max(.05,1-(y/.088)**2)))},sm_=new T.MeshStandardMaterial({color:0xf4ead2,roughness:.7}),dk=new T.MeshStandardMaterial({color:0x2a1c12,roughness:1});
  for(let i=0;i<15;i++){const u=i/14,gap=u>.36&&u<.66;const q=new T.Mesh(new T.CapsuleGeometry(gap?.0011:.0011,gap?.0055:.006,3,6),gap?dk:sm_);q.position.copy(S(u));q.rotation.set(0,0,gap?0:1.1);m.add(q)}
  const th=c.add(makeLine(.0011,0xf4ead2,18));c.before(t=>{const a0=S(.40).applyMatrix4(m.matrixWorld),k=1-in_(t),b0=S(.52).add(V(-.001-.040*k,.010*k,.002+.030*k)).applyMatrix4(m.matrixWorld);th.set(a0,b0,-.012*k)});
  // left hand holds the mitten from below; right hand: the loose end between finger and thumb, laid over the gap, pressed in twice with the thumb
  palmOn(ada,{side:'L',at:at(.085,.318,.395),f:[-.80,.10,.45],n:[-.30,.90,.10],shape:'bowl'});
  const gap=()=>{const p=S(.52).applyMatrix4(m.matrixWorld);return[p.x,p.y,p.z]};
  ada.contact('R',{ref:'pinch',shape:'pinch',at:t=>{const g=gap(),k=1-in_(t),q=.012*(1-poke(t)>0?1-poke(t):0);return[g[0]-.034*k-.004,g[1]+.016*k+.008+q,g[2]+.026*k+.002]},f:[.62,-.62,-.30],n:[.45,-.55,.60]}).elbow('R',[-.85,-.1,-.4]);},
 camera:rig([{t:34.4,pos:b(.22,.98,5.02),target:b(-.205,.372,4.47),fov:19,focus:b(-.2,.37,4.5),aperture:.25},{t:37.3,pos:b(.17,.93,4.98),target:b(-.205,.372,4.48),fov:16.5}],{hand:.14}),post:{shadow:b(0,0,4.5).concat(1.8)}},
/* 15 "all four are gone": she lifts her eyes to the big tent. No smoke, no light, nobody */
{id:'s01_15',beats:['s01b06'],t0:37.296,t1:39.4,...OUT,relight:SUN,
 async setup(c){const ada=await c.actor('ada_island'),vic=await c.actor('vic');c.rifle(ada);ada.place(A.x,A.z,0).pose('rifleLap',{on:'sitGround'}).look(at(.02,.3,.5)).look(b(-10,1.5,1.4),{t:37.5,blend:.55}).emotion('worried',.6).emotion('sad',.45,{t:38.4,blend:.6});
  ada.lungs([[37.3,.4],[38.0,.1],[38.5,.8],[39.3,.1]]).key('sp',[[37.4,[0,0,0]],[37.95,[-.05,.10,0]]]);
  ada.stare(37.9,39.6);vic.place(A.x+.36,A.z+.16,-1.1).pose('sit').look(b(-10,1.0,1.4),{t:37.9,blend:.4})},
 camera:rig([{t:37.3,pos:b(1.15,.80,6.05),target:b(-1.55,.66,3.35),fov:27,focus:b(-.2,.75,4.2),aperture:.12},{t:39.4,pos:b(1.02,.81,6.0),target:b(-1.58,.68,3.30),fov:26}],{hand:.12}),post:{shadow:b(-2,0,4).concat(6)}},
/* 16 whose rifle it is. The sleeve clears the snow on "belonged to a man"; the face answers "trusted with it" */
{id:'s01_16',beats:['s01b06'],t0:39.4,t1:43.807,...OUT,relight:SUN,step:24,
 async setup(c){const ada=await c.actor('ada_island');const r=c.rifle(ada);
  ada.place(A.x,A.z,0).pose('rifleLap',{on:'sitGround'}).look(at(-.42,.26,.2)).look(at(-7,.95,6),{t:42.62,blend:.7}).emotion('worried',.45).emotion('determined',.45,{t:42.3,blend:.6});
  ada.stare(42.9,44);ada.face_('smile',[[42.7,0],[43.2,.22],[43.8,.16]]).face_('browUpR',[[42.6,0],[42.9,.35],[43.6,.15]]);ada.lungs([[41.6,0],[42.3,.8],[42.75,.75],[43.5,0]]);
  const w=t=>curve([[39.4,0],[39.62,0],[39.95,1],[40.18,.25],[40.55,1.25],[41.2,1.3]],t);
  ada.grab('L',{at:t=>at(-.29-.10*w(t),.285+.05*(1-sm(39.4,39.65,t))+.02*Math.sin(w(t)*3),.30)(),f:[-.8,-.25,.45],n:[0,-1,-.1],curl:.35,w:[[39.2,1],[40.75,1],[41.3,0]]});
  frost(c,r,t=>Math.max(.56*sm(39.62,39.95,t),t>40.18?mix(.56,1.25,sm(40.18,40.52,t)):0))},
 camera:rig([{t:39.4,pos:b(-.62,.74,5.02),target:b(-.47,.29,4.30),fov:21,focus:b(-.47,.29,4.30),aperture:.3},{t:41.1,pos:b(-.60,.72,5.00),target:b(-.46,.29,4.30),fov:19.5,focus:b(-.47,.29,4.30),aperture:.3},{t:42.45,pos:b(-.52,.60,5.42),target:b(-.2,.62,4.2),fov:22,focus:b(-.2,.75,4.25),aperture:.35},{t:43.8,pos:b(-.51,.60,5.36),target:b(-.22,.64,4.2),fov:21}],{hand:.12}),post:{shadow:b(-.2,0,4.4).concat(1.6)}},
/* 17 she gets up because nobody else will. Pull back until the island is bigger than she is; the title waits for the piano */
{id:'s01_17',beats:['s01b07'],t0:43.807,t1:48.95,...OUT,relight:SUN,
 async setup(c){const ada=await c.actor('ada_island'),vic=await c.actor('vic');vic.path([{t:43,x:A.x+.36,z:A.z+.16,yaw:-.4},{t:46.0,x:A.x+.36,z:A.z+.16,yaw:-.4},{t:47.7,x:A.x+.42,z:A.z+1.45}],{gait:'walk'}).pose('sit').pose('stand',{t:45.7,blend:.4}).pose('sit',{t:47.8,blend:.5}).look(()=>ada.at('eyes').toArray());c.rifle(ada);ada.path([{t:43,x:A.x,z:A.z,yaw:0},{t:45.0,x:A.x,z:A.z,yaw:0},{t:47.0,x:A.x+.1,z:A.z+1.5}]).pose('rifleLap',{on:'sitGround'}).pose('rifleHold',{t:43.95,blend:.85}).look(b(-3,1.0,30)).key('sp',[[43.9,[0,0,0]],[44.2,[.22,0,0]],[44.8,[0,0,0]]]);c.tracks([[ada,'foot']],[])},
 camera:rig([{t:43.8,pos:b(1.7,.92,2.7),target:b(-.55,.98,6.2),fov:36},{t:45.2,pos:b(1.95,1.1,2.3),target:b(-.75,1.2,6.4),fov:37},{t:50.26,pos:b(6.6,3.7,-5.4),target:b(1.6,2.7,9.5),fov:40}],{hand:.08,flow:true}),post:{shadow:b(1,0,3).concat(10),grade:{ao:0}},step:24,
 text:[{kind:'title',text:'THE SEAMSTRESS',t0:47.08,t1:49.6,in:.34,out:.01,x:.365,y:.28,size:118}]},
/* 18 the title is still in the air: her face, the empty camp behind her. She has looked at the sea every day. Her eyes leave it and go back: 1921 */
{id:'s01_18',beats:['s01b07'],t0:48.95,t1:50.264,...OUT,relight:SUN,step:24,
 async setup(c){const ada=await c.actor('ada_island');c.rifle(ada);ada.place(A.x+.1,A.z+1.5,0).pose('rifleHold').emotion('worried',.35).emotion('determined',.30,{t:49.6,blend:.5}).look(b(-9,1.3,17)).stare(48.9,49.45).look(b(.35,1.12,15),{t:49.52,blend:.45});
  ada.lungs([[48.8,.2],[49.4,.9],[50.2,.1]]).key('hd',[[48.9,[0,0,0]],[49.5,[-.03,0,0]],[50.2,[.03,0,.02]]]);c.a=ada},
 camera:rig([{t:48.95,pos:b(.98,1.20,7.55),target:b(-.16,1.17,5.62),fov:21,focus:b(-.08,1.2,5.68),aperture:.4},{t:50.26,pos:b(.90,1.20,7.35),target:b(-.15,1.18,5.62),fov:20}],{hand:.12}),post:{shadow:b(0,0,5.6).concat(2)}},
];
