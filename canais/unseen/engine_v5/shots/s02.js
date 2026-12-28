// Scene 2, Nome. Mother and son. Everything she does is with her hands; this porch, this wide frame and this goodbye come back in s12.
// Screen direction: the harbour (away) is screen left, the house (home) is screen right. Camera always on the +x side of the line Ada > Crawford.
import{handOnShoulder,palmOn,pinchEdge}from'../chars/char.js';
import{T,V,rig,LENS,orb,off,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,makeLine,plume,APOSES,braids}from'./core.js';
// the kitten buttoned into a jacket: paws and tail tucked in, only head and chest look out
APOSES.pocket=(t,c)=>({...APOSES.held(t,c),fl:[.02,.26,-.02],fr:[-.02,.26,-.02],hl:[0,.24,.02],hr_:[0,.24,.02],tl:[-1.2,0,0,0,0]});
const DUSK={set:'nome_porch',state:'sept1921_dusk'},GREY={set:'nome_porch',state:'sept1921_morning'};
// dusk: lamp behind them, sky in front. A soft warm bounce makes the faces readable
const DF={rimI:1.35,rimC:[1,.78,.62],rimD:[42,14]},GF={rimI:.9,rimC:[.92,.96,1],rimD:[50,24]};
const MASTER={pos:[3.35,1.35,5.1],target:[-1.15,.95,-1.6],fov:40};
const AX=.26,AZ=.08;                                              // Ada on the edge of the porch floor, feet on the first step
const DECK=.54;
export const feet=(a,l,r,w=0)=>a.lay.push((t,p)=>{p.st=p.st.map((q,i)=>[q[0]+w,q[1]+(i?r:l),q[2]])});// seated feet, forward of the pose (stance is not reachable with key())
export const sitAda=(a,yaw=0,x=AX,z=AZ)=>{a.place(x,z,yaw).pose('sit',{seat:.36});feet(a,.06,.02);a.mountY=.18;return a};
const sitBen=(b,x=-.16,z=.02,yaw=.12,o={})=>{b.pose('sit',{seat:.18,...o});feet(b,.10,.22);b.place(x,z,yaw);b.mountY=.36;return b};
/* Bennett on his knees behind her, chin over her right shoulder (screen left), arms round her neck */
const lean=(b,o={})=>{b.place(AX-.245,AZ-.130,.22).pose('kneelBoth').key('sp',[[0,[.17,0,-.07]]]).key('hip',[[0,[0,.075,.03]]]);b.mountY=DECK;
 handOnShoulder(b,AD(b,o.a),{side:'R',on:'R'});b.elbow('R',[-.35,-1,-.15]);b.elbow('L',[.35,-1,.1]);return b};
const AD=(b,a)=>a;
/* a point fixed to a foot: [side, up, forward] metres from the ankle */
export const bag=(c,a,s=.78)=>{const o=c.prop('suitcase',null);o.scale.setScalar(s);a.hold('R',o);return o};
const footPt=(b,s,o)=>()=>{if(!b._X)return[0,.4,.3];const p=V(...o).applyQuaternion(b._D['foot_'+s]).add(b._X['foot_'+s]).applyMatrix4(b.group.matrixWorld);return[p.x,p.y,p.z]};
/* the real toe (the model has one: b.toeMesh, rigid to the ball of the right foot): its centre in the world */
const toePt=(b)=>{const m=b.toeMesh,g=m.geometry;g.computeBoundingBox();const C=g.boundingBox.getCenter(V()),i=m.skeleton.bones.findIndex(q=>q.name=='ball_r'),L=C.applyMatrix4(m.skeleton.boneInverses[i]),B=m.skeleton.bones[i];return()=>{if(!b._X)return[0,.4,.3];const p=L.clone().applyMatrix4(B.matrixWorld);return[p.x,p.y,p.z]}};
export const loc=(x,z,yaw)=>(a,y,f)=>[x+Math.cos(yaw)*a+Math.sin(yaw)*f,y,z-Math.sin(yaw)*a+Math.cos(yaw)*f];// left, height, forward of a person -> world
/* stitch cycle: ph(t) counts stitches. 0 the point finds the seam, .25 through, .7 thread at full length, 1 back */
const HAND=[[0,[-.055,.012,.012]],[.14,[-.036,.000,.004]],[.26,[-.032,.004,.012]],[.36,[-.05,.03,.03]],[.66,[-.135,.075,.07]],[.76,[-.135,.075,.065]],[1,[-.055,.012,.012]]];
export function sewing(c,a,L,{ph,y=.83,f=.27,s=1.05,w=[[0,1]],wL,follow=t=>[0,0,0],line=1}){
 const m=c.prop('mitten_hide'),nd=c.prop('needle');m.scale.setScalar(s);const th=c.add(makeLine(.0010,0xf4ead2,18)),yw=a._yw||0;
 const S=u=>{const q=-.055+.125*u;return V(.012+.006*Math.sin(u*3),q,.0275*Math.sqrt(Math.max(.05,1-(q/.088)**2)))};
 const wool=new T.MeshStandardMaterial({color:0xf4ead2,roughness:.7});for(let i=0;i<13;i++){const q=new T.Mesh(new T.CapsuleGeometry(.0011,.006,3,6),wool);q.position.copy(S(i/14));q.rotation.z=1.1;m.add(q)}
 const M=t=>{const o=follow(t),k=ph(t)%1,n=.004*bump(k,.2,.12,.2);return L(.012+o[0],y+o[1]-n+.003*Math.sin(t*2.1),f+o[2])};
 c.before(t=>{m.position.set(...M(t));m.rotation.set(-.75,yw+.35,.55+.03*Math.sin(t*1.3),'YXZ');m.updateMatrixWorld(true)});
 const seam=()=>S(.62).applyMatrix4(m.matrixWorld);
 a.grab('L',{at:t=>{const p=M(t),d=L(.055,0,0),z=L(0,0,0);return[p[0]+d[0]-z[0],p[1]-.050,p[2]+d[2]-z[2]+.0]},f:[-.70*Math.cos(yw)+.5*Math.sin(yw),.12,.7*Math.sin(yw)+.5*Math.cos(yw)],n:[-.35,.85,-.1],curl:.42,index:.38,thumb:.45,w:wL||w});
 a.grab('R',{at:t=>{const k=ph(t)%1,h=curve(HAND,k),p=M(t),d=L(h[0]-.045,h[1],h[2]),z=L(0,0,0);return[p[0]+d[0]-z[0],p[1]+h[1]+.040,p[2]+d[2]-z[2]+.0]},f:[.62*Math.cos(yw)+.62*Math.sin(yw),-.10,-.62*Math.sin(yw)+.62*Math.cos(yw)],n:[.45,-.75,-.35],curl:.70,index:.46,thumb:.80,w});
 c.after(t=>{const k=ph(t)%1,q=new T.Vector3().setFromMatrixPosition(a.sock.Rp.matrixWorld),g=seam(),d=k<.34?g.clone().sub(q).normalize():V(.2,-.3,.6).lerp(g.clone().sub(q).normalize(),.45).normalize();const on=curve(w,t)>.5;nd.visible=th.visible=on;
  nd.position.copy(q).addScaledVector(d,.012);nd.quaternion.setFromUnitVectors(V(0,-1,0),d);if(on)th.set(g,q.clone().addScaledVector(d,-.022),k>.34&&k<.8?.006:.035)});
 return{m,nd,th,M}}
export const rate=(t0,r,...K)=>t=>{/* stitches done at t: constant rate r, with pauses [a,b] */let u=(t-t0)*r;for(const[a,b]of K)u-=r*(cl(t,a,b)-a);return 100+u};
function toeWig(a,b,toe){
  a.look(toe).look(b,{t:62.95,blend:.25}).look([CX,1.6,CZ],{t:63.36,blend:.28}).emotion('worried',.4).emotion('happy',.75,{t:62.4,blend:.4}).emotion('neutral',1,{t:63.55,blend:.3});a.key('sp',[[61.5,[0,0,0]],[62.0,[.40,-.34,-.16]],[62.85,[.40,-.34,-.16]],[63.3,[.12,-.16,-.04]],[63.8,[.02,-.06,0]]]);
  const wig=t=>Math.sin((t-62.1)*22)*bump(t,62.5,.25,.4);// thumb and first finger take the toe from above and wiggle it
  a.contact('R',{ref:'pinch',shape:'pinch',at:t=>{const p=toe(),u=1-sm(62.02,62.32,t);return[p[0]+.011*wig(t)+.10*u,p[1]+.011+.10*u,p[2]+.004+.02*u]},f:[-.70,-.66,-.12],n:[.55,-.70,-.40],w:[[61.4,0],[61.7,1],[62.80,1],[63.15,0]]});b.key('hipR',[[0,[0,0,0]]]);
  b.look(toe).look(a,{t:62.95,blend:.25}).look([CX,1.6,CZ],{t:63.46,blend:.25}).emotion('neutral',1).emotion('happy',1.15,{t:62.5,blend:.3}).emotion('neutral',1,{t:63.62,blend:.25}).laugh(1,{t:62.75,blend:.2}).laugh(0,{t:63.45,blend:.25});
  b.key('sp',[[62.7,[0,0,0]],[63.05,[-.14,0,.12]],[63.6,[.06,0,.05]]]);b.lay.push((t,p)=>{const u=EASE.a(cl((t-62.62)/.34));p.st=p.st.map((q,i)=>i?[q[0]+.0,q[1]-.24*u,q[2]]:q);p.lift[1]=Math.max(p.lift[1],1.4*bump(t,62.68,.10,.25))})}
/* the goodbye, one performance seen from three sides. He stands on the first step, she kneels on the ground */
function bye(c,a,b){b.place(0,.62,0);b.mountY=.18;a.place(0,1.13,PI).pose('kneelBoth');
 b.toe(false);const chin=()=>{const p=b.at('chin');return[p.x,p.y,p.z]},toe=toePt(b),heel=footPt(b,'r',[0,-.012,-.035]);
 const J=t=>curve([[87.9,[.0,.62,.768]],[88.35,[0,.70,.748]],[88.75,[0,.79,.742]],[89.15,[0,.855,.735]],[89.6,[0,.855,.735]]],t),wg=(t,s)=>Math.sin(t*9+s)*.005*sm(88.1,88.4,t)*(1-sm(89.0,89.3,t));
 // one finger pushes the toe home and stays there until the cut
 a.contact('L',{ref:'index',shape:'poke',lean:true,at:t=>{const q=toe(),u=curve([[86.9,0],[87.28,.62],[87.45,.5],[87.72,1,'in'],[88,1]],t);return[q[0]+.004,q[1]+.020-.008*u,q[2]+mix(.080,.000,u)]},f:[.30,-.34,-.90],n:[.15,-.9,.35],w:[[0,1],[88.0,1],[88.15,0]]});a.elbow('L',[-.8,.15,.4],{w:[[0,1],[88.0,1],[88.15,0]]});
 a.contact('R',{ref:'palm',shape:'rest',at:[.17,.34,1.02],f:[-.2,-.5,-.8],n:[-.1,-.8,.5],w:[[0,1],[87.9,1],[88.08,0]]});
 // both hands at the buttons, from the belt to the neck; then the left goes to his cheek and the right keeps hold of the coat
 a.contact('R',{ref:'pinch',shape:'pinch',at:t=>{const j=J(t);return[j[0]+.014+wg(t,0),j[1]+.4*wg(t,1),j[2]+.012]},f:[-.55,.35,-.75],n:[-.65,-.35,-.35],lean:false,w:[[87.92,0],[88.15,1],[89.3,1],[89.65,0]]});a.contact('R',{ref:'palm',shape:'rest',lean:false,at:t=>[.085,.665+.004*Math.sin(t*2.2),.735],f:[-.45,.25,-.85],n:[-.55,-.2,-.8],w:[[89.3,0],[89.65,1]]});a.elbow('R',[.45,-1,.25]);
 a.contact('L',{ref:'pinch',shape:'pinch',at:t=>{const j=J(t);return[j[0]-.014-wg(t,2),j[1]+.4*wg(t,3),j[2]+.012]},f:[.55,.35,-.75],n:[.65,-.35,-.35],lean:false,w:[[88.0,0],[88.17,1],[89.35,1],[89.75,0]]});
 a.contact('L',{ref:'palm',shape:'drape',lean:false,at:()=>{const C=chin();return[C[0]-.062,C[1]+.034,C[2]-.022]},f:[.10,.80,-.55],n:[1,.05,-.12],w:[[89.35,0],[89.75,1]]});a.elbow('L',[-.75,-.75,.1]);
 a.key('sp',[[87.6,[.44,0,0]],[88.20,[.10,0,0]],[89.6,[.06,0,0]],[90.6,[.02,0,0]],[92,[.03,0,0]]]).key('hd',[[89.5,[0,0,0]],[90.2,[-.15,0,0]],[92,[-.13,0,0]]]);
 a.look(toe).look(b,{t:87.90,blend:.3}).emotion('worried',.5).emotion('relieved',.5,{t:88.2,blend:.4}).emotion('sad',.55,{t:89.5,blend:.7}).emotion('sad',.95,{t:91.0,blend:.6});
 a.face_('smile',[[88.6,0],[89.0,.18],[89.5,.12],[90.9,.22],[91.3,.05]]);a.lungs([[89.0,.1],[89.45,1],[91.0,.1],[91.35,.9],[92,.8]]);a.stare(89.9,91.9).cry(.45,{t:90.6});c.speak(a,'s02b07',{mouth:.72,accents:.5,brows:.6});
 b.look(toe).look(a,{t:87.85,blend:.3}).emotion('neutral',1).emotion('worried',.7,{t:88.5,blend:.4}).emotion('sad',.75,{t:89.9,blend:.8});
 b.key('hd',[[88.75,[0,0,0]],[88.93,[.22,0,0]],[89.08,[-.06,0,0]],[89.26,[.20,0,0]],[89.42,[-.03,0,0]],[89.58,[.10,0,0]],[89.75,[0,0,0]]]).key('sp',[[88.3,[0,0,0]],[88.6,[-.05,0,.02]],[89.7,[-.05,0,0]],[90.4,[.08,0,0]],[92,[.10,0,0]]]);b.lungs([[89.9,.2],[90.3,.9],[91.4,.8]]).stare(89.8,92)}
/* Crawford at the foot of the steps: cap in the left hand, kitten in the jacket */
const CX=.12,CZ=1.46;
function crawford(c,A,k,{x=CX,z=CZ,yaw=PI,cap=1}={}){A.place(x,z,yaw);
 if(cap&&A.hatMesh){const g=A.hatMesh.geometry.clone();g.computeBoundingBox();const b=g.boundingBox,m=new T.Mesh(g,A.hatMesh.material);g.deleteAttribute('skinIndex');g.deleteAttribute('skinWeight');g.morphAttributes={};m.castShadow=true;const h=new T.Group();h.scale.setScalar(.80);m.position.set(-(b.min.x+b.max.x)/2,-b.min.y,-(b.min.z+b.max.z)/2);h.add(m);c.cap=h;
  A.hold('L',h,{pos:[-.02,-.02,.05],rot:[.2,0,-.3]})}
 if(k){const L=loc(x,z,yaw),p=L(.055,0,.105);A.contact('L',{ref:'palm',shape:'bowl',at:t=>{const q=L(.050,0,.175);return[q[0],1.205+.003*Math.sin(t*1.7),q[2]]},f:[.80,.30,.28],n:[.05,.30,.95]});A.elbow('L',[-.75,-.75,.1]);k.lift=1.17;k.place(p[0],p[2],yaw+.10).pose('pocket')}}
const SR=.9728,ST=rate(50.19,SR);                                 // the thread is pulled at 50.56, 51.59, ... 55.70, 56.73 (thread cues)
const HAR=[-18,1.2,-8];                                           // the harbour
const road=(a,K,o)=>{a.path(K,o)};
export const shots=[
/* 01 a trade: we meet her hands before her */
{id:'s02_01',beats:['s02b01'],t0:50.264,t1:52.05,...DUSK,relight:DF,catch:.7,ok:['OUT'],
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small');sitAda(a);sewing(c,a,loc(AX,AZ,0),{ph:ST});a.look([.2,.85,.45]);lean(b,{a}).look([.28,.85,.4])},
 camera:rig([{t:50.26,pos:[.50,1.14,1.00],target:[.25,.86,.34],fov:20,focus:[.25,.86,.36],aperture:.4},{t:52.05,pos:[.46,1.10,.92],target:[.24,.87,.34],fov:19}],{hand:.12}),post:{shadow:[.2,.6,.3,1.4]}},
/* 02 the frame to remember (same lens and place in s12) */
{id:'s02_02',beats:['s02b01'],t0:52.05,t1:54.95,...DUSK,step:24,
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small');sitAda(a);sewing(c,a,loc(AX,AZ,0),{ph:ST});a.look([-6,1,6]);lean(b,{a}).look([.28,.85,.4]).key('hd',[[52,[0,0,0]],[53,[0,0,.16]],[55,[0,0,.18]]])},
 camera:rig([{t:52.05,...MASTER},{t:54.95,pos:[3.18,1.32,4.82],target:[-1.03,.95,-1.55],fov:39}],{hand:.04}),post:{shadow:[0,1,0,5]},
 text:[{kind:'label',text:'Nome, Alaska, 1921',t0:52.25,t1:54.85,in:.4,out:.35,x:.062,y:.915,size:50}]},
/* 03 she sews without looking: her eyes are on the harbour. He watches the needle. She catches him at it */
{id:'s02_03',beats:['s02b01'],t0:54.95,t1:57.5,...DUSK,relight:DF,catch:.7,
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small');sitAda(a);sewing(c,a,loc(AX,AZ,0),{ph:ST});
  a.look([-5,1.0,5]).look([-.4,1.15,1.2],{t:56.15,blend:.4}).emotion('neutral',1).emotion('happy',.42,{t:56.35,blend:.5});a.key('hd',[[56.2,[0,0,0]],[56.75,[.03,-.06,-.10]],[57.5,[.03,-.06,-.10]]]);a.face_('gaze',[[56.1,[0,0]],[56.3,[-.42,.05]],[57.1,[-.42,.05]],[57.3,[0,0]]]);
  lean(b,{a}).look([.24,.86,.40]).face_('browUpL',[[54,.2]]).face_('browUpR',[[54,.2]]).key('hd',[[54.9,[0,0,0]],[55.6,[.04,0,.10]],[57,[.02,0,.02]]]);b.emotion('neutral',1).emotion('happy',.35,{t:56.9,blend:.4});c.a=a},
 camera:rig([{t:54.95,pos:[.36,1.19,1.72],target:[.12,1.12,.05],fov:25,focus:[.24,1.22,.18],aperture:.3},{t:57.5,pos:[.32,1.19,1.60],target:[.11,1.13,.05],fov:23.5}],{hand:.13}),post:{shadow:[.2,.8,.1,1.8]}},
/* 04 "tuberculosis". He tries to do it quietly, into his sleeve. The needle stops before she has turned her head */
{id:'s02_04',beats:['s02b02'],t0:57.5,t1:60.2,...DUSK,relight:DF,catch:.7,
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small');sitAda(a);sewing(c,a,loc(AX,AZ,0),{ph:rate(50.19,SR,[59.80,99])});
  a.look([.2,.85,.45]).look([-6,1.0,6],{t:59.70,blend:.12,blink:false}).look([-.6,1.18,.35],{t:59.92,blend:.32}).emotion('happy',.3).emotion('worried',.9,{t:59.75,blend:.3});a.holdBreath(59.75,61);a.key('sp',[[59.8,[0,0,0]],[60.2,[-.04,-.04,-.05]],[61,[-.04,-.04,-.05]]]);
  lean(b,{a}).look([.24,.86,.40]).look([-.12,.95,.8],{t:58.95,blend:.3}).emotion('neutral',1).emotion('worried',.6,{t:59.0,blend:.4});
  b.contact('L',{ref:'palm',shape:'fist',at:()=>{const p=b.at('mouth',[0,0,0]);return[p.x+.012,p.y-.030,p.z+.050]},f:[-.88,.30,-.10],n:[-.05,.25,-1],w:[[59.1,0],[59.5,1],[61,1]]});b.elbow('L',[.75,-.55,.45],{w:[[59.1,0],[59.5,1]]});b.key('hd',[[58.8,[0,0,0]],[59.5,[.10,.12,0]],[62,[.10,.12,0]]]);b.key('sp',[[58.8,[0,0,0]],[59.5,[-.02,0,.12]],[62,[-.02,0,.12]]]);b.lungs([[58.9,0],[59.55,1],[59.75,0,'out']]);b.eyes(.0,{t:59.4,blend:.1}).eyes(.95,{t:59.66,blend:.08}).eyes(0,{t:60.05,blend:.2}).cough(59.73,1.15)},
 camera:rig([{t:57.5,pos:[.26,1.20,1.24],target:[.0,1.16,.05],fov:24,focus:[-.02,1.25,.1],aperture:.4},{t:60.2,pos:[.24,1.20,1.14],target:[-.01,1.17,.05],fov:23}],{hand:.12}),post:{shadow:[.1,.8,.1,1.6]},
 text:[{kind:'label',text:'Bennett',t0:58.35,t1:60.15,in:.35,out:.3,x:.062,y:.905,size:52}]},
/* 05 "she can't pay": he has slid down beside her; the back of her fingers on his forehead. He holds still: am I in trouble? She gives him half a smile, her brow does not */
{id:'s02_05',beats:['s02b02'],t0:60.2,t1:61.55,...DUSK,relight:DF,catch:.7,
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small');sitAda(a);sitBen(b,-.14,.02,.45);
  a.look(b).emotion('worried',1).face_('smile',[[61.0,0],[61.45,.30]]);a.key('sp',[[0,[.08,-.36,-.05]]]).key('hd',[[60.5,[0,0,0]],[61.1,[.04,0,-.10]],[63,[.04,0,-.10]]]).lungs([[60.2,.7],[60.95,.7],[61.6,0]]);
  a.contact('R',{ref:'back',shape:'flat',at:t=>{const p=b.at('brow'),u=EASE.out(cl((t-60.05)/.42)),q=bump(t,61.0,.2,.3)*.008;return[mix(.12,p.x+.030,u),mix(.92,p.y+.026-q,u),mix(.42,p.z+.034,u)]},f:[-.90,.30,-.12],n:[.22,.10,1]});a.elbow('R',[-.3,-.8,.6]);
  b.look([.0,1.0,.5]).look(a,{t:60.55,blend:.35}).emotion('worried',.6).emotion('neutral',1,{t:61.2,blend:.4});b.key('hip',[[60.0,[0,.10,0]],[60.34,[0,-.012,0],'in'],[60.5,[0,0,0]]]);b.key('hd',[[60.2,[.10,0,0]],[60.7,[-.04,0,.06]],[63,[-.04,0,.06]]]);b.eyes(0).eyes(.5,{t:60.38,blend:.12}).eyes(0,{t:60.72,blend:.2})},
 camera:rig([{t:60.2,pos:[-.16,1.10,1.46],target:[.05,1.09,.06],fov:26,aperture:.3,focus:[-.1,1.1,.12]},{t:61.72,pos:[-.16,1.10,1.38],target:[.05,1.09,.06],fov:25.5}],{hand:.12}),post:{shadow:[.1,.8,.1,1.6]}},
/* 06 the toe (PLANT). She says nothing about it, she makes it a joke */
{id:'s02_06',beats:['s02b02'],t0:61.55,t1:62.92,...DUSK,relight:DF,catch:.7,ok:['OUT','EYES'],
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small');a.place(.22,.60,-PI/2).key('sp',[[0,[.25,0,0]]]);a.mountY=-.27;/* only her arm is in this picture */sitBen(b,-.14,.02,.25);toeWig(a,b,toePt(b))},
 camera:(()=>{const r=rig([{t:61.5,pos:[-.44,.60,.98],target:[-.14,.405,.47],fov:21,aperture:.3,focus:[-.15,.39,.51]},{t:62.92,pos:[-.42,.58,.94],target:[-.14,.405,.47],fov:19.5}],{hand:.12});return r})(),post:{shadow:[-.1,.5,.3,1.2]}},
/* 06b the only cure she has. Then somebody is standing there */
{id:'s02_06b',beats:['s02b02'],t0:62.92,t1:63.85,...DUSK,relight:DF,catch:.7,
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small');sitAda(a);sitBen(b,-.14,.02,.25);const toe=toePt(b);toeWig(a,b,toe)},
 camera:rig([{t:62.9,pos:[.22,.98,1.62],target:[.05,1.02,.12],fov:27,aperture:.28,focus:[-.1,1.1,.1]},{t:63.9,pos:[.22,1.0,1.56],target:[.05,1.04,.12],fov:27}],{hand:.12}),post:{shadow:[0,.8,.2,1.6]}},
/* 07 he is asking her: she sits above him in the frame. "Fifty dollars a month" (looks at her) > mew > "someone to sew" (the mitten in his hand) */
{id:'s02_07',beats:['s02b03'],t0:63.85,t1:66.72,...DUSK,relight:{...DF,rimI:.55},catch:.8,
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small'),k=await c.actor('kitten'),A=await c.actor('crawford_suit');sitAda(a);sitBen(b);crawford(c,A,k,{cap:0});a.look(A);b.look([CX,1.25,CZ]);
  const m=c.prop('mitten_hide');A.look(a).look([CX,1.3,CZ-.3],{t:64.86,blend:.25}).look([CX+.26,1.10,CZ-.40],{t:65.4,blend:.3}).look(a,{t:66.1,blend:.3}).emotion('happy',.6).emotion('surprised',.35,{t:64.82,blend:.2}).emotion('happy',.8,{t:65.2,blend:.4});c.speak(A,'s02b03',{accents:1});
  A.grab('R',{at:t=>[CX+.27+.01*Math.sin(t*1.3),1.04+.05*sm(65.2,65.6,t),CZ-.36],f:[-.25,.10,-.95],n:[-.05,1,.05],curl:.18,thumb:.4,w:[[0,1]]});c.after(t=>{const p=new T.Vector3().setFromMatrixPosition(A.sock.R.matrixWorld),r=curve([[65.3,0],[65.9,1],[67,1.2]],t);m.position.set(p.x-.01,p.y+.022,p.z-.03);m.rotation.set(-1.42,2.9+.5*r,.05,'YXZ')});
  k.eyes(0).ears(.2).look([CX+.1,1.3,CZ-1]).look(b,{t:64.9,blend:.3}).jaw(0).jaw(.8,{t:64.84,blend:.08}).jaw(0,{t:65.05,blend:.15});c.k=k;c.kl=k.lift;c.before(t=>{k.lift=1.17-.10*(1-EASE.a(cl((t-64.5)/.35)))})},
 camera:rig([{t:63.85,pos:[.86,1.42,-.55],target:[.08,1.36,1.35],fov:34,focus:[CX,1.6,CZ],aperture:.3},{t:66.7,pos:[.82,1.42,-.48],target:[.08,1.38,1.35],fov:32}],{hand:.12}),post:{shadow:[.1,.8,.9,2.4]}},
/* 08 listeners: the boy only sees the kitten. On "Boots" she looks at the toe */
{id:'s02_08',beats:['s02b03'],t0:66.72,t1:69.05,...DUSK,relight:DF,catch:.7,
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small'),A=await c.actor('crawford_suit');sitAda(a);braids(a,8);sitBen(b);crawford(c,A,null,{cap:0});const toe=footPt(b,'r',[0,0,.11]);
  a.look(A,{}).look(toe,{t:67.95,blend:.35}).look(A,{t:68.72,blend:.35}).emotion('neutral',1).emotion('worried',.55,{t:68.05,blend:.4}).emotion('determined',.35,{t:68.75,blend:.3});a.lungs([[67.9,0],[68.5,.7],[69.2,.2]]);
  b.look([CX+.05,1.28,CZ]).look(a,{t:67.35,blend:.25}).look([CX+.05,1.28,CZ],{t:67.9,blend:.25}).emotion('happy',.8).face_('wide',[[66.7,.2]]);b.key('sp',[[66.6,[0,0,0]],[67.1,[.16,0,.03]],[67.4,[.08,0,.03]],[69.2,[.18,0,.02]]])},
 camera:rig([{t:66.7,pos:[.72,1.06,1.78],target:[.05,.96,.05],fov:29,focus:[.2,1.2,.1],aperture:.22},{t:69.05,pos:[.70,1.06,1.70],target:[.05,.97,.05],fov:28}],{hand:.12}),post:{shadow:[0,.8,.1,1.8]}},
/* 09 her condition. Not the money: his face. Her hand is flat on the boy's chest */
{id:'s02_09',beats:['s02b04'],t0:69.05,t1:72.55,...DUSK,relight:DF,catch:.8,
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small'),A=await c.actor('crawford_suit');sitAda(a);sitBen(b);crawford(c,A,null,{cap:0});
  a.look(A).emotion('determined',.35).emotion('worried',.45,{t:70.1,blend:.5}).stare(69.3,70.35).stare(70.6,72.6);a.face_('gaze',[[70.15,[0,0]],[70.28,[-.16,.14]],[70.62,[-.16,.14]],[70.74,[0,0]]]);a.face_('browUpR',[[70.7,0],[71.0,.25],[72.6,.32]]);c.speak(a,'s02b04',{accents:.8,mouth:.72});a.key('hd',[[70.7,[0,0,0]],[71.1,[.03,0,-.06]],[72.6,[.03,0,-.07]]]);
  a.grab('R',{at:()=>{const p=b.at('chin');return[p.x+.062,p.y-.140,p.z+.070]},f:[-.92,.12,-.10],n:[0,-.05,-1],curl:.08,thumb:.2,w:[[0,1]]});
  b.look([CX+.05,1.28,CZ]).look(a,{t:69.9,blend:.35}).look([CX,1.6,CZ],{t:71.7,blend:.35}).emotion('happy',.5).emotion('neutral',1,{t:69.9,blend:.4})},
 camera:rig([{t:69.05,pos:[.64,1.17,1.36],target:[.11,1.085,.08],fov:24,focus:[.26,1.22,.18],aperture:.42},{t:72.55,pos:[.60,1.17,1.24],target:[.13,1.10,.08],fov:22}],{hand:.12}),post:{shadow:[0,.8,.1,1.6]}},
/* 10 a beat too light: the smile, then the eyes go to the harbour before he can stop them, and the halyard taps */
{id:'s02_10',beats:['s02b05'],t0:72.55,t1:74.394,...DUSK,relight:{...DF,rimI:.55},catch:.8,
 async setup(c){const k=await c.actor('kitten'),A=await c.actor('crawford_suit');crawford(c,A,k,{cap:0});A.look([AX,1.24,AZ+.1]).look([-1.7,1.45,-.35],{t:73.55,blend:.45}).emotion('happy',.45).emotion('worried',.5,{t:73.72,blend:.4});c.speak(A,'s02b05',{accents:.8,mouth:.8});A.key('sh',[[72.6,[0,0]],[72.95,[.10,.10]],[73.4,[0,0]]]);k.look([AX,1.2,AZ]).look(HAR,{t:73.8,blend:.3}).ears(.2)},
 camera:rig([{t:72.55,pos:[.60,1.40,.42],target:[.08,1.555,CZ],fov:28,focus:[CX,1.6,CZ-.06],aperture:.4},{t:74.4,pos:[.57,1.40,.48],target:[.07,1.565,CZ],fov:27}],{hand:.12}),post:{shadow:[.1,1.2,1.3,1.6]}},
/* 11 twenty years old, a list, a pencil and far too many crates. He looks where they are going: nothing */
{id:'s02_11',beats:['s02b06'],t0:74.394,t1:78.9,...GREY,relight:GF,catch:.8,
 async setup(c){const A=await c.actor('crawford_suit'),K=await c.actor('knight_strong'),M=await c.actor('maurer'),G_=await c.actor('galle');const x=-4.6,z=.75;c.onGround(A);
  A.place(x,z,.22).pose('writeLap').key('sp',[[0,[-.18,0,0]]]).key('hd',[[0,[-.22,0,0]]]).look([x+3,1.7,z+1.2]).look([x+.12,1.22,z+.36],{t:75.35,blend:.3}).look([x+3,1.75,z+.8],{t:76.25,blend:.3}).look([x-7,1.60,z+3.6],{t:77.1,blend:.55}).emotion('thinking',.5).emotion('happy',.35,{t:75.9,blend:.4}).emotion('worried',.75,{t:77.45,blend:.6});A.lungs([[77.3,0],[77.9,.9],[78.6,.1]]);A.key('sp',[[77,[0,0,0]],[77.6,[-.16,.12,0]],[79,[-.16,.12,0]]]);
  const L=loc(x,z,.22),gy=c.ground(x,z),wr=t=>bump(t,75.75,.3,.4),bk=c.prop('diary_open');bk.scale.setScalar(.72);c.before(t=>{const p=L(.03,1.235+gy+.004*Math.sin(t*1.7),.30);bk.position.set(...p);bk.rotation.set(.55,.22,0,'YXZ')});const pn=c.prop('pencil',null);A.hold('R',pn,{grip:'pencil'});
  A.grab('L',{at:t=>L(.075,1.135+gy+.004*Math.sin(t*1.7),.24),f:[-.45,.42,.80],n:[.05,.88,-.45],curl:.16,thumb:.35,w:[[0,1]]});A.grab('R',{at:t=>{const u=wr(t);return L(mix(-.15,-.055,u)+.02*u*Math.sin(t*15),mix(1.16,1.34,u)+gy+.004*Math.sin(t*31)*u,mix(.24,.265,u))},f:[.35,-.30,.8],n:[.5,-.7,.2],w:[[0,1]]});
  const cr=c.prop('crate_plank',null);cr.scale.setScalar(.8);K.path([{t:73.2,x:-1.9,z:-.15},{t:80,x:-10.5,z:-2.6}]).pose('carry').look([-12,1.2,-3]).emotion('happy',.3);c.onGround(K);K.key('sp',[[0,[-.04,0,.05]]]);c.add(cr);c.after(()=>{const L=new T.Vector3().setFromMatrixPosition(K.sock.L.matrixWorld),R=new T.Vector3().setFromMatrixPosition(K.sock.R.matrixWorld);cr.position.copy(L).add(R).multiplyScalar(.5);cr.position.y-=.02;cr.rotation.y=K._r.yaw});
  M.path([{t:73,x:-10.2,z:-1.4},{t:78,x:-15.5,z:-5.0}]).pose('suitcase');c.onGround(M);bag(c,M);G_.path([{t:73,x:-15.2,z:-4.2},{t:80.5,x:-7.9,z:-.1}]);c.onGround(G_)},
 camera:rig([{t:74.4,pos:[-3.05,1.52,2.72],target:[-4.95,1.50,.35],fov:30,focus:[-4.55,1.65,.8],aperture:.25},{t:78.9,pos:[-3.15,1.52,2.58],target:[-5.02,1.51,.35],fov:28}],{hand:.12}),post:{shadow:[-4.8,.8,.5,3]},cast:['crawford_suit'],
 text:[{kind:'label',text:'September 9, 1921',t0:74.7,t1:78.2,in:.4,out:.4,x:.062,y:.905,size:50}]},
/* 12 nobody comes. The road is empty to the left and empty to the right */
{id:'s02_12',beats:['s02b06'],t0:78.9,t1:81.75,...GREY,relight:GF,step:24,
 async setup(c){const a=await c.actor('ada_nome'),K=await c.actor('knight_strong'),M=await c.actor('maurer');c.onGround(a);a.place(-2.6,2.35,.35).pose('suitcase').look([-14,1.5,-1]).look([12,1.2,8],{t:80.35,blend:.75}).emotion('worried',.6);bag(c,a);a.key('sp',[[78.8,[0,-.12,0]],[80.3,[0,-.12,0]],[81.1,[0,.16,0]],[83,[0,.16,0]]]);
  K.path([{t:78,x:-13.5,z:-4.4},{t:84,x:-20,z:-8.6}]).pose('carry');c.onGround(K);const cr=c.prop('crate_plank');cr.scale.setScalar(.8);c.after(()=>{const L=new T.Vector3().setFromMatrixPosition(K.sock.L.matrixWorld),R=new T.Vector3().setFromMatrixPosition(K.sock.R.matrixWorld);cr.position.copy(L).add(R).multiplyScalar(.5);cr.rotation.y=K._r.yaw});
  M.path([{t:77,x:-19,z:-7.6},{t:84,x:-13.2,z:-3.6}]);c.onGround(M)},
 camera:rig([{t:78.9,pos:[1.0,1.15,6.6],target:[-4.4,.98,-.2],fov:33},{t:81.75,pos:[.75,1.12,6.35],target:[-4.3,.98,-.2],fov:32}],{hand:.05}),post:{shadow:[-2.6,0,2.3,5]},cast:['ada_nome']},
/* 13 the bell. She has decided: no. Two quick steps toward home, and then the cough stops her */
{id:'s02_13',beats:['s02b06'],t0:81.75,t1:84.05,...GREY,relight:GF,catch:.8,
 async setup(c){const a=await c.actor('ada_nome');c.onGround(a);a.path([{t:81,x:-2.6,z:2.35,yaw:.35},{t:82.45,x:-2.6,z:2.35,yaw:.35},{t:82.85,x:-2.6,z:2.35,yaw:1.35},{t:83.95,x:-1.55,z:2.05,yaw:1.75},{t:85,x:-1.55,z:2.05,yaw:1.75}]).pose('suitcase');bag(c,a);
  a.look([12,1.2,8]).look([-14,.8,-4],{t:81.82,blend:.35}).look([-2.2,.5,3.1],{t:82.25,blend:.3}).look([0,1.2,-1.5],{t:82.62,blend:.3}).emotion('worried',.6).emotion('determined',.8,{t:82.5,blend:.3}).emotion('worried',1,{t:83.82,blend:.2});a.lungs([[82.1,0],[82.5,1],[82.9,.2]]);a.eyes(0).eyes(.6,{t:82.22,blend:.12}).eyes(0,{t:82.5,blend:.12})},
 camera:rig([{t:81.75,pos:[-.45,1.20,3.95],target:[-2.45,1.12,2.3],fov:25,focus:[-2.5,1.2,2.4],aperture:.3},{t:82.6,pos:[-.35,1.20,3.85],target:[-2.40,1.12,2.3],fov:25,focus:[-2.5,1.2,2.4]},{t:84.05,pos:[.55,1.20,2.70],target:[-1.45,1.14,2.05],fov:23,focus:[-1.5,1.2,2.1]}],{hand:.25}),post:{shadow:[-2,.5,2.2,3]}},
/* 14 the reason: he is hiding it from her. Hand down, chin up, a smile that costs him */
{id:'s02_14',beats:['s02b06'],t0:84.05,t1:85.7,...GREY,relight:GF,catch:.8,
 async setup(c){const b=await c.actor('bennett_small');b.place(.06,-1.52,-.45);b.mountY=DECK;c.before(()=>c.set.setDoor(.82));b.pose('coverMouth').pose('idle',{t:84.75,blend:.45}).look([-.4,.9,-.6]).look([-1.55,1.2,2.05],{t:84.45,blend:.3}).emotion('worried',.8).emotion('happy',.55,{t:85.05,blend:.5});b.eyes(.9).eyes(0,{t:84.22,blend:.15}).cough(83.74,.9);
  b.key('hR',[[84.75,[0,0,0]],[85.2,[.02,.0,-.42]],[87,[.02,0,-.42]]]).key('sp',[[84.0,[.16,0,0]],[84.6,[.10,0,0]],[85.1,[-.07,0,0]],[87,[-.07,0,0]]]).lungs([[84.7,0],[85.15,.9],[86,.8]]);b.holdBreath(85.1,87).stare(84.6,86)},
 camera:rig([{t:84.0,pos:[-1.0,1.36,1.75],target:[.05,1.36,-1.55],fov:14.5,focus:[.06,1.45,-1.45],aperture:.35},{t:85.95,pos:[-.95,1.36,1.60],target:[.05,1.38,-1.55],fov:12.5}],{hand:.14}),post:{shadow:[0,.9,-1.2,2]}},
/* 15 it is this that decides. Nobody asks her; she tells herself */
{id:'s02_15',beats:['s02b06'],t0:85.7,t1:86.95,...GREY,relight:{...GF,rimD:[105,20],rimI:1.2},catch:.8,
 async setup(c){const a=await c.actor('ada_nome');c.onGround(a);a.place(-1.55,2.05,1.75).pose('suitcase').look([.06,1.4,-1.5]).look([-.6,.55,1.2],{t:85.98,blend:.3}).look([.06,1.4,-1.5],{t:86.5,blend:.28}).emotion('worried',1).emotion('determined',.7,{t:86.5,blend:.3});bag(c,a);a.lungs([[85.7,.2],[86.25,1],[86.9,0]]);a.key('hd',[[86.45,[0,0,0]],[86.65,[.07,0,0]],[86.95,[0,0,0]]])},
 camera:rig([{t:85.7,pos:[-.40,1.19,1.72],target:[-1.50,1.17,2.02],fov:22,focus:[-1.5,1.2,2.0],aperture:.45},{t:86.95,pos:[-.46,1.19,1.70],target:[-1.50,1.18,2.02],fov:20}],{hand:.12}),post:{shadow:[-1.5,.8,2,1.8]}},
/* 16 the toe goes back in */
{id:'s02_16',beats:['s02b07'],t0:86.95,t1:88.0,...GREY,relight:GF,ok:['OUT','EYES'],
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small');b.place(0,.62,0);b.mountY=.18;const toe=toePt(b);const m=b.toeMesh,g0=m.geometry,g=m.geometry=g0.clone(),P0=g0.attributes.position.array.slice(),U=t=>curve([[87.18,0],[87.36,.55],[87.46,.45],[87.74,1,'s'],[90,1]],t);// the toe slides back into the slipper under her finger
  c.before(t=>{m.geometry=g;const p=g.attributes.position,u=U(t);for(let i=0;i<p.count;i++)p.setZ(i,P0[i*3+2]-.034*u);p.needsUpdate=true;b.toe(u<.97)});
  // only her arm is in this picture: one finger pushes the toe home and stays on the hole until the cut
  a.place(-.36,.90,PI/2).pose('kneelBoth').key('sp',[[0,[.12,0,0]]]).key('hd',[[0,[-.35,0,0]]]);a.mountY=-.15;a.look(toe);a.grab('L',{at:[-.62,.02,.80],w:[[0,1]]});
  a.contact('R',{ref:'index',shape:'poke',lean:false,at:t=>{const q=toe(),u=curve([[86.9,0],[87.18,1,'s'],[90,1]],t);return[q[0]-.004-.03*(1-u),q[1]+.004+.014*(1-u),q[2]+mix(.060,.019,u)-.026*U(t)]},f:[.52,-.42,-.74],n:[.20,-.85,.45],w:[[0,1]]});a.elbow('R',[-.3,.5,.8])},
 camera:rig([{t:86.95,pos:[.33,.50,1.36],target:[-.05,.235,.76],fov:21,aperture:.28,focus:[-.06,.22,.79]},{t:88.0,pos:[.31,.48,1.31],target:[-.05,.235,.76],fov:19.5}],{hand:.12}),post:{shadow:[0,.3,.8,1.3]}},
/* 17 the coat buttoned to the top. "Be good." He nods hard, he does not trust his voice */
{id:'s02_17',beats:['s02b07'],t0:88.0,t1:89.85,...GREY,relight:GF,catch:.8,
 async setup(c){bye(c,await c.actor('ada_nome'),await c.actor('bennett_small'))},
 camera:rig([{t:88.3,pos:[1.50,.96,1.12],target:[-.02,.92,.88],fov:27,aperture:.25,focus:[0,1,.8]},{t:89.85,pos:[1.42,.96,1.06],target:[-.02,.93,.88],fov:26}],{hand:.12}),post:{shadow:[0,.6,.9,1.6]}},
/* 18 "I will come back for you": over his shoulder, held one second too long */
{id:'s02_18',beats:['s02b07'],t0:89.85,t1:91.75,...GREY,relight:{...GF,rimI:1.2,rimD:[125,18]},catch:.8,
 async setup(c){bye(c,await c.actor('ada_nome'),await c.actor('bennett_small'))},
 camera:rig([{t:89.85,pos:[.80,1.10,.40],target:[.03,.93,1.02],fov:26,aperture:.4,focus:[0,.95,1.08]},{t:91.75,pos:[.74,1.09,.44],target:[.03,.94,1.03],fov:23.5}],{hand:.12}),post:{shadow:[0,.8,.9,1.6]}},
/* 19 she goes without turning round, so that he will not see. We do */
{id:'s02_19',beats:['s02b07'],t0:91.75,t1:93.35,...GREY,relight:{...GF,rimD:[-80,20],rimI:1.2},catch:.9,step:24,
 async setup(c){const a=await c.actor('ada_nome'),b=await c.actor('bennett_small');b.place(0,.62,0);b.mountY=.18;c.onGround(a);a.path([{t:91.1,x:-.15,z:1.45,yaw:-1.35},{t:94.6,x:-3.2,z:2.05}]).pose('suitcase').look([-12,2.2,2.4]).emotion('sad',.9).emotion('sad',1.05,{t:92.2,blend:.6}).cry(1,{t:91.5});{const g=bag(c,a);g.rotation.y+=.75}b.look(a).emotion('sad',.8).grab('R',{at:t=>[-.17+.010*Math.sin(t*6),.62+.27*EASE.a(cl((t-92.15)/.6)),.80],f:[-.12,.95,.1],n:[-.6,.1,.75],curl:.18,thumb:.2,w:[[92.1,0],[92.35,1]]});c.a=a;
  a.key('hd',[[0,[-.10,0,0]]]).face_('stretch',[[92,0],[92.6,.25]]).stare(92.3,94);a.lungs([[91.7,.2],[92.3,1],[92.6,.8],[93.2,.95]])},
 camera:(()=>{const r=rig([{t:91.75,pos:[-2.60,1.02,2.02],target:[0,.86,1.40],fov:36},{t:93.35,pos:[-3.75,1.02,2.26],target:[0,.86,1.36],fov:35}],{hand:.25});return(t,c)=>{const o=r(t),e=eyesOf(c.a);o.focus=e;o.aperture=.42;return o}})(),post:{shadow:[-1,.5,1.5,3]}},
];
/* tight grips are not cleared by resetActor(): do it here for every human of this file */
for(const s of shots){const f=s.setup;s.setup=c=>{const g=c.actor.bind(c);c.actor=async(...a)=>{const x=await g(...a);x.gr=null;return x};return f(c)}}
