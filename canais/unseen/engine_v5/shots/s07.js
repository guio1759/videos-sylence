// Scene 7. A silent comedy in the snow (flat, frontal, symmetrical), then the only happy minute the two of them get.
// Outside: she shoots from screen left to screen right. Inside: she comes from screen left / the light, he is screen right.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,plume,makeLine}from'./core.js';
import{palmOn,fingerThrough,pinchEdge,grabArm,handOnShoulder}from'../chars/char.js';
import{noBars,mug,furs,bedKnight,loc,put,ride,page,braids,holeCan,inPalm,snowGoose,cupHand}from'./kit_bed.js';
const MAY={set:'beach_camp',state:'may_midnight_sun'},JUNE={set:'tent',state:'june_light',catch:.8};
const AX=-1.5,CX=1.5,Z=2.9;// she, the can, the line of fire
const COOL=[.92,.90,1],WARM=[1,.86,.68];
const pop=(f)=>f;
/** the comedy stage: crate and can on the right, the barrel dead centre, clean snow */
const stage=c=>{const D=c.set.D;for(const o of[D.can,D.canTin,D.barrel,D.basket])c.touch(o);const y=c.ground(CX,Z);D.can.position.set(CX,y,Z);D.can.rotation.y=.12;D.canTin.visible=true;D.barrel.position.set(0,c.ground(0,1.1),1.1);D.basket.visible=false;c.can0=[CX,y+.345+.06,Z];D.canTin.position.set(...c.can0);D.canTin.rotation.set(0,-1.2,0);return D};
/** meltwater: a dark mirror in the snow, with rings and thrown drops from t0 */
const puddle=(c,x,z,t0=-1)=>{const o=c.prop('puddle');o.scale.set(1.75,.9,1.6);put(o,[x+.10,c.ground(x,z)+.006,z+.16],.3);c.before(t=>o.userData.splash(t0>0?t-t0:-1,1.35,t));return o};
const WIDE=[{t:271.1,pos:[0,.92,7.15],target:[0,.86,Z],fov:34}];
/** shooting sticks: two pieces of driftwood crossed under the fore-end; u = how far the second one is in place; mitten sewn round the butt */
const sticks=(c,u=()=>1)=>{const y=c.ground(AX+.5,Z),mk=(s)=>{const o=c.prop('drift1');o.scale.set(.27,.21,.21);return o},A=mk(),B=mk();put(A,[AX+.50,y+.36,Z],PI/2,0,.98);c.before(t=>{const v=u(t);put(B,[AX+.52-.25*(1-v),y+.36+.10*(1-v),Z+.10*(1-v)],PI/2+.5*(1-v),0,mix(1.5,PI-.98,v))});
 return[A,B]};
const mitten=(c,r)=>{const m=c.prop('mitten_hide',r);m.position.set(.0,-.035,-.315);m.rotation.set(1.35,0,0);m.scale.set(.9,.9,1);return m};
const S1=272.255,S2=277.455;
const june=(c,k,o)=>{noBars(c);bedKnight(c,k,{raise:.42,...o});return furs(c,k)};
/** the goose hangs head down from her fist, held by the feet: limp neck, wings fallen open */
const goose=(c,a,yaw,amp=t=>.5)=>{const g=c.prop('goose_feet');g.scale.setScalar(.84);a.shape('R','fist');c.after(t=>{const p=a.sock.R.getWorldPosition(V());g.position.copy(p);g.rotation.set(0,yaw,0);g.userData.sway(t,amp(t));g.visible=t<283.7||t>283.80||t<280});return g};
const JF={sun:[-27,15],rimI:1.0,rimC:[1,.90,.76],rimD:[30,20]};
export const shots=[
/* 01 silent comedy. Everything in place, perfect form, tongue between the teeth. BANG. She sits down in a puddle; the cat has left; the can has not */
{id:'s07_01',beats:['s07b01'],t0:271.105,t1:273.85,...MAY,relight:{rimI:.9,rimC:COOL,rimD:[-15,24]},
 async setup(c){const a=await c.actor('ada_island'),v=await c.actor('vic');stage(c);puddle(c,AX-.42,Z,272.725);a.wear(.5);const r=c.rifle(a);
  a.path([{t:270,x:AX,z:Z,yaw:PI/2},{t:272.27,x:AX,z:Z,yaw:PI/2},{t:272.62,x:AX-.26,z:Z,yaw:PI/2,step:1}]).pose('aim',{target:[CX+.6,.78,Z],shots:[S1],kick:2.2,shake:1.6}).pose('rifleLap',{on:'sitGround',t:272.36,blend:.36});
  a.lungs([[271.1,.3],[271.55,1],[272.0,.6],[272.25,.6],[272.4,0]]).face_('MM',[[271.1,.2],[271.6,.7],[272.2,.7],[272.3,0]]);a.emotion('determined',1).emotion('surprised',1.3,{t:S1+.03,blend:.1}).emotion('worried',.5,{t:273.3,blend:.4});a.look(c.can0).look([AX+1,.2,Z],{t:272.75,blend:.2}).look(c.can0,{t:273.15,blend:.3});a.blinkAt(S1+.05);a.key('sp',[[S1,[0,0,0]],[S1+.12,[-.30,0,0],'out'],[272.72,[.32,0,0],'in'],[273.1,[.05,0,0]]]).key('hd',[[272.6,[0,0,0]],[272.76,[.30,0,0],'in'],[273.1,[0,0,0]]]);
  c.gunfire(r,[S1],{wind:[.7,.1,.1]});const L=.80;v.lift=L;v.place(0,1.1,.2).pose('sit').look([CX,.6,Z]).pose('startle',{t:S1+.03,blend:.06}).ears(1,{t:S1+.02,blend:.06});c.before(t=>{const u=cl((t-272.42)/.20);v.lift=L+.10*Math.sin(u*PI)-1.0*u*u;v.group.visible=t<272.66});c.tracks([[a,'foot']],[])},
 camera:rig(WIDE,{hand:0,shakes:[{t:S1,a:.7}]}),post:{shadow:[0,.3,Z,4.2],grade:{ao:0}},text:[{kind:'label',text:'May 25, 1923',t0:271.3,t1:273.6,color:'#2b2723',shadow:'rgba(255,255,255,.55)',align:'center',x:.5,y:.93}]},
/* 02 the can does not even have the decency to wobble */
{id:'s07_02',beats:['s07b01'],t0:273.85,t1:274.65,...MAY,relight:{rimI:.9,rimC:COOL,rimD:[60,24]},cast:['ada_island'],ok:['EYES'],
 async setup(c){const a=await c.actor('ada_island');stage(c);c.set.D.barrel.position.z=-.2;puddle(c,AX-.42,Z);c.rifle(a);a.place(AX-.26,Z,PI/2).pose('rifleLap',{on:'sitGround'}).emotion('worried',.9).look(c.can0).blinkAt(274.15);a.key('hd',[[274.2,[0,0,0]],[274.6,[0,0,.12]]])},
 camera:rig([{t:273.8,pos:[CX+.86,.52,Z+.30],target:[CX-.55,.44,Z+.02],fov:22,focus:[CX,.4,Z],aperture:.2}],{hand:0}),post:{shadow:[0,.3,Z,3]}},
/* 03 so she does what she always does when something does not fit: she alters it. A log to rest on, a mitten for the shoulder */
{id:'s07_03',beats:['s07b01'],t0:274.65,t1:276.1,...MAY,relight:{rimI:1.0,rimC:COOL,rimD:[30,24]},
 async setup(c){const a=await c.actor('ada_island');stage(c);braids(a).wear(.5);const v=t=>EASE.in(cl((t-274.45)/.34));sticks(c,v);
  a.place(AX,Z,PI/2).pose('kneelBoth').emotion('determined',.9).look([AX+.55,.45,Z]).look([AX+.10,.62,Z+.12],{t:275.12,blend:.22}).look([CX,.4,Z],{t:275.85,blend:.25});
  a.key('sp',[[274.5,[.10,0,0]],[274.8,[.30,0,0],'in'],[275.2,[.06,0,0]]]).key('hd',[[274.78,[0,0,0]],[274.86,[.08,0,0]],[275.05,[0,0,0]]]);
  // both hands ram the second stick home, then the mitten comes off its cord and goes over the butt of the rifle in her lap
  const gun=c.prop('rifle');const m=c.prop('mitten_hide');const G=t=>[AX+.31,.44,Z-.02];c.before(t=>{put(gun,G(t),PI-.55,.0,0);gun.updateMatrixWorld(true)});const butt=()=>V(0,-.035,-.315).applyMatrix4(gun.matrixWorld);
  const M=t=>{const b=butt(),u=EASE.ss(cl((t-275.15)/.42));return[mix(AX+.34,b.x,u),mix(.62,b.y,u)+.02*Math.sin(u*PI),mix(Z+.24,b.z,u)]};c.before(t=>{const p=M(t);put(m,p,PI-.55,1.35*sm(275.2,275.5,t),0);m.scale.set(.95,.95,1.05);m.visible=t>275.0});
  a.grab('R',{at:t=>{const u=sm(274.92,275.2,t),p=M(t),w=sm(275.62,275.75,t)-sm(275.82,275.95,t);return[mix(AX+.42,p[0]-.02+.03*w,u),mix(.66-.08*sm(274.6,274.8,t),p[1]+.05-.02*w,u),mix(Z+.04,p[2]+.05,u)]},f:[.80,-.25,.25],n:[.1,-.95,-.1],curl:.42,thumb:.4,w:[[0,1]]});
  a.grab('L',{at:t=>{const u=sm(274.95,275.25,t);return[mix(AX+.44,AX+.36,u),mix(.62-.08*sm(274.6,274.8,t),.47,u),mix(Z-.05,Z-.12,u)]},f:[.8,-.3,.45],n:[.2,-.2,.9],curl:.5,thumb:.4,w:[[0,1]]})},
 camera:rig([{t:274.6,pos:[-.10,.74,Z+1.75],target:[AX+.32,.56,Z],fov:31},{t:276.1,pos:[-.22,.76,Z+1.55],target:[AX+.24,.60,Z],fov:30}],{hand:.08,shakes:[{t:274.79,a:.25}]}),post:{shadow:[-1.2,.3,Z,2.0],aperture:.2}},
/* 04 the breath goes out, and stays out */
{id:'s07_04',beats:['s07b01'],t0:276.1,t1:277.5,...MAY,relight:{rimI:1.0,rimC:COOL,rimD:[70,18]},
 async setup(c){const a=await c.actor('ada_island');stage(c);a.wear(.5);sticks(c);const r=c.rifle(a);mitten(c,r);a.lungs([[276.1,.7],[276.4,1],[276.95,.05,'in'],[277.6,.05]]).holdBreath(276.95,279).stare(276.7,277.44).face_('squint',[[276.6,0],[276.9,.35],[277.4,.45]]).face_('blinkL',[[276.75,0],[276.95,.0]]);a.blinkAt(277.49);a.place(AX,Z,PI/2).pose('aim',{on:'kneelBoth',target:[CX,.41,Z],shots:[S2],shake:.25}).emotion('determined',1).look(c.can0);c.gunfire(r,[S2],{wind:[.7,.1,.1]})},
 camera:rig([{t:276.1,pos:[-.45,.80,Z+.75],target:[AX+.06,.82,Z],fov:22,focus:()=>[AX+.1,.85,Z],aperture:.4},{t:277.5,pos:[-.50,.80,Z+.72],target:[AX+.06,.82,Z],fov:19}],{hand:.08}),post:{shadow:[-1.4,.6,Z,1.5]}},
/* 05 ping */
{id:'s07_05',beats:['s07b01'],t0:277.5,t1:278.4,...MAY,relight:{rimI:.9,rimC:COOL,rimD:[60,24]},cast:[],
 async setup(c){const a=await c.actor('ada_island');const D=stage(c);D.barrel.position.z=-.2;sticks(c);const r=c.rifle(a);mitten(c,r);a.place(AX,Z,PI/2).pose('aim',{on:'kneelBoth',target:[CX,.41,Z],shots:[S2],shake:.25}).emotion('determined',1).emotion('surprised',1,{t:277.8,blend:.2}).look(c.can0).look([CX+.1,1.0,Z],{t:277.72,blend:.2});c.gunfire(r,[S2],{wind:[.7,.1,-.6]});
  const tin=c.prop('tin_can_hole');D.canTin.visible=false;c.can=t=>{const u=Math.max(0,t-277.60),p=c.can0;return[p[0]+.42*u,p[1]+2.45*u-4.9*u*u,p[2]+.10*u]};c.before(t=>{const u=Math.max(0,t-277.60);put(tin,c.can(t),-1.2+u*5,u*11,u*4)})},
 camera:(()=>{const r=rig([{t:277.5,pos:[CX+.95,.55,Z+.34],target:[CX-.45,.50,Z+.02],fov:27,focus:[CX,.45,Z],aperture:.2},{t:278.0,pos:[CX+.95,.55,Z+.34],target:[CX-.45,.60,Z+.02],fov:28,ease:'out'}],{hand:0,shakes:[{t:277.6,a:.5}]});return(t,c)=>{const o=r(t);o.focus=c.can(t);return o}})(),post:{shadow:[.5,.3,Z,3]}},
/* 06 the same frame as the joke, and now it is a triumph with nobody to tell. Then somebody */
{id:'s07_06',beats:['s07b01'],t0:278.4,t1:279.12,...MAY,relight:{rimI:.9,rimC:COOL,rimD:[-15,24]},
 async setup(c){const a=await c.actor('ada_island');const D=stage(c);D.canTin.visible=false;puddle(c,AX-.42,Z);sticks(c);const r=c.rifle(a);mitten(c,r);a.wear(.5);
  a.place(AX,Z,PI/2).pose('aim',{on:'kneelBoth',target:[CX,.41,Z]}).pose('rifleHold',{on:'kneelBoth',t:278.36,blend:.4}).emotion('surprised',1.2).emotion('happy',1,{t:278.6,blend:.3}).look([CX,.3,Z]).look([-4,1.3,9],{t:278.55,blend:.2}).look([1,1.2,9],{t:278.88,blend:.2,blink:false})},
 camera:rig([{t:278.4,pos:[0,.92,7.15],target:[0,.86,Z],fov:34},{t:279.1,pos:[0,.92,7.15],target:[0,.86,Z],fov:34}],{hand:0}),post:{shadow:[0,.3,Z,4.2],grade:{ao:0}}},
/* 06b the audience was there all the time */
{id:'s07_06b',beats:['s07b01'],t0:279.12,t1:280.705,...MAY,relight:{rimI:1.0,rimC:COOL,rimD:[-30,24]},
 async setup(c){const a=await c.actor('ada_island'),v=await c.actor('vic');stage(c);const r=c.rifle(a);a.place(AX+.5,Z,2.6).pose('rifleHold',{on:'kneelBoth'}).look([0,.8,1.1]);
  v.place(0,1.1,-.35).pose('sit').look([AX+.3,1.0,Z]).look([1.6,.7,Z],{t:280.02,blend:.22}).look([AX+.3,1.0,Z],{t:280.42,blend:.22}).ears(.9).ears(0,{t:279.62,blend:.2}).earYaw(.4,{t:280.0,blend:.15}).earYaw(0,{t:280.4,blend:.15});c.before(t=>{v.lift=curve([[279.0,.02],[279.30,.43,'out'],[279.60,.42],[279.86,.56,'out'],[280.7,.54]],t)})},
 camera:rig([{t:279.1,pos:[-.72,1.10,3.15],target:[.02,.98,1.1],fov:20,focus:[0,1,1.1]},{t:280.7,pos:[-.70,1.10,3.0],target:[.02,1.02,1.1],fov:18}],{hand:.05}),post:{aperture:.3,shadow:[0,.5,1.5,2.4]}},
/* 07 "better than I thought I would do": an eye through the hole, then the smile it was hiding */
{id:'s07_07',beats:['s07b02'],t0:280.705,t1:283.701,...MAY,relight:{rimI:1.1,rimC:COOL,rimD:[78,16]},step:24,
 async setup(c){const a=await c.actor('ada_island');a.wear(.5);c.a=a;a.place(-1.1,Z,1.25).pose('kneelBoth').emotion('surprised',.5).emotion('happy',.55,{t:281.2,blend:.4}).emotion('happy',.95,{t:282.7,blend:.4});c.speak(a,'s07b02',{accents:.6,mouth:.75});const tin=holeCan(c,{r:.0142});tin.scale.setScalar(.92);tin.traverse(m=>{m.castShadow=false;if(m.material?.map)m.material.color.set(0xb9b4aa)});
  const CAM=[.02,.86,Z+.42],L=loc(-1.1,Z,1.25),g0=c.ground(-1.1,Z);
  const EY=()=>{const h=a.B.head,q=V(-.0455*a.k,.002,0).applyQuaternion(h.getWorldQuaternion(new T.Quaternion()));const e=eyesOf(a);return[e[0]+q.x,e[1]+q.y,e[2]+q.z]};c.eye=EY;
  // chest: a finger comes out of the hole at us. Then the can goes up to the eye, stays, and comes down off a smile
  const up=t=>EASE.ss(cl((t-281.52)/.48))*(1-.0*t),dn=t=>EASE.ss(cl((t-282.98)/.42)),LOW=L(-.05,.70+g0,.27);
  const dir=t=>{const p=CP(t),d=V(CAM[0]-p[0],CAM[1]-p[1],CAM[2]-p[2]).normalize();return d.applyAxisAngle(V(0,1,0),-.62*(1-sm(281.45,281.9,t)))};
  const CP=t=>{const e=EY(),d=[CAM[0]-e[0],CAM[1]-e[1],CAM[2]-e[2]],l=Math.hypot(...d),q=up(t)*(1-dn(t)),H=[0,1,2].map(i=>e[i]+d[i]/l*.078);return LOW.map((v,i)=>mix(v,H[i],q))};c.CP=CP;
  a.look(t=>{const p=CP(t);return[p[0],p[1]+.02,p[2]]}).look(CAM,{t:281.62,blend:.35}).look([1.4,.80,Z+1.9],{t:283.02,blend:.35,blink:false});a.stare(281.9,283.0);
  a.contact('L',{ref:'palm',shape:'wrap',lean:false,at:t=>{const p=CP(t),l=L.d(1,0,0);return[p[0]+l[0]*.052,p[1]-.022,p[2]+l[2]*.052]},f:t=>{const d=L.d(-.30,.10,.95);return d},n:L.d(-1,.05,0)});
  const W_=[[280,1],[281.42,1],[281.72,0]];
  // one finger goes in at the hole, wiggles, comes out
  fingerThrough(a,{side:'R',at:t=>{const p=CP(t),d=dir(t);return[p[0]+d.x*.050,p[1]-.017,p[2]+d.z*.050]},dir:t=>{const d=dir(t);return[-d.x,-d.y,-d.z]},push:t=>curve([[280.6,-.035],[280.92,.013,'out'],[281.04,.000],[281.16,.015],[281.28,.006],[281.40,.013],[281.60,-.08,'in']],t)+0,n:[0,-1,0],w:W_});a.elbow('R',[-.6,-.9,-.2]);
  c.after(t=>{const p=CP(t),d=dir(t);put(tin,p,Math.atan2(d.x,d.z)+.5*dn(t),-.25*dn(t)+.03*Math.sin(t*3),.10*dn(t))});},
 camera:(()=>{const r=rig([{t:280.7,pos:[.02,.80,Z+.42],target:[-.9,.86,Z+.1],fov:19},{t:281.45,pos:[.02,.80,Z+.42],target:[-.9,.86,Z+.1],fov:18},{t:282.05,pos:[.02,.86,Z+.42],target:[-.9,.86,Z+.1],fov:15,ease:'s'},{t:282.9,pos:[.02,.86,Z+.42],target:[-.9,.86,Z+.1],fov:14},{t:283.5,pos:[-.02,.85,Z+.42],target:[-.9,.86,Z+.1],fov:23,ease:'s'}],{hand:.06});return(t,c)=>{const o=r(t),e=c.eye(),m=eyesOf(c.a),p=c.CP(t),q=EASE.s(cl((t-281.45)/.55)),u=sm(282.95,283.4,t);const A=[p[0],p[1]+.045,p[2]];o.target=[0,1,2].map(i=>mix(mix(A[i],e[i],q),[m[0],m[1]-.085,m[2]][i],u));o.focus=q<.5?p:e;o.aperture=.25;return o}})(),post:{shadow:[-1,.7,Z,1.4],grade:{ao:0}},text:[{kind:'label',text:'Ada’s diary',t0:280.9,t1:283.4}]},
/* 08 INSIDE. From his pillow she is ten feet tall */
{id:'s07_08',beats:['s07b03'],t0:283.701,t1:285.826,...JUNE,relight:{rimI:1.5,rimC:[1,.92,.80],rimD:[165,14]},
 async setup(c){const a=await c.actor('ada_island');a.wear(.5);furs(c,null);a.path([{t:283,x:0,z:2.75,yaw:3.0},{t:283.72,x:0,z:2.75,yaw:3.0},{t:284.42,x:.05,z:1.72,yaw:2.75}]).pose('raiseR').emotion('happy',1.2).look([1.25,.9,-.85]);c.speak(a,'s07b03',{accents:1.3,mouth:.85});
  const L=t=>{const r=a._root(t);return loc(r.x,r.z,r.yaw)};a.grab('R',{at:t=>L(t)(-.36,1.30+.10*EASE.a(cl((t-284.15)/.5)),.16),f:t=>L(t).d(-.1,.9,.3),n:t=>L(t).d(.4,0,.9),curl:.9,thumb:.7,w:[[0,1]]});a.key('sp',[[284.2,[0,0,0]],[284.45,[.06,0,0]],[284.75,[-.06,0,0]]]);
  goose(c,a,2.4,t=>2.6*Math.exp(-Math.max(0,t-284.2)*.9)+.3);
  c.before(t=>c.set.setFlap(1.0*EASE.a(cl((t-283.70)/.28)),1.0*EASE.a(cl((t-283.68)/.30))))},
 camera:rig([{t:283.7,pos:[.98,.62,-.40],target:[.06,1.00,1.9],fov:50},{t:284.5,pos:[.98,.62,-.38],target:[.02,1.10,1.7],fov:47},{t:285.8,pos:[.96,.62,-.34],target:[.0,1.12,1.7],fov:44}],{hand:.12}),post:{shadow:[.3,.8,1,2.6]},text:[{kind:'label',text:'June',t0:283.9,t1:285.8,out:.02}]},
/* 09 the old Knight, for one eyebrow */
{id:'s07_09',beats:['s07b04'],t0:285.826,t1:288.817,...JUNE,relight:JF,
 async setup(c){const k=await c.actor('knight_dying');june(c,k);k.eyes(.8).eyes(.35,{t:285.95,blend:.25}).eyes(.6,{t:286.12,blend:.1}).eyes(0,{t:286.25,blend:.3}).emotion('sad',.4).emotion('neutral',.5,{t:286.6,blend:.6}).emotion('happy',.45,{t:287.55,blend:.5});
  k.look([.75,1.10,1.7]).look([.55,1.25,1.7],{t:287.0,blend:.35,blink:false});c.speak(k,'s07b04',{accents:.5,mouth:1.1});k.face_('browUpR',[[287.35,0],[287.7,.85,'a'],[288.8,.7]]).face_('browUpL',[[287.35,0],[287.7,-.1]]).face_('squint',[[285.9,.5],[286.6,.1],[287.4,.2]]).lungs([[285.8,.1],[286.3,.6],[287.1,.1],[287.5,.7],[288.6,.1]]).key('hd',[[287.3,[0,0,0]],[287.75,[.02,0,-.08]]]);c.before(()=>c.set.setFlap(1))},
 camera:rig([{t:285.8,roll:0.2,pos:[.72,1.06,.46],target:[1.24,.90,-.72],fov:27},{t:288.8,pos:[.74,1.06,.40],target:[1.24,.91,-.72],fov:23}],{hand:.08}),post:{aperture:.4,shadow:[1.2,.6,-.6,1.6]}},
/* 10 a correction, with great dignity; then the other hand comes round with the jewel. One shot: she enjoys the pause as much as we do */
{id:'s07_10',beats:['s07b05'],t0:288.817,t1:293.924,...JUNE,relight:{rimI:1.5,rimC:[1,.92,.80],rimD:[158,14]},step:24,
 async setup(c){const a=await c.actor('ada_island');a.wear(.5);furs(c,null);a.path([{t:288,x:.02,z:1.45,yaw:2.65},{t:288.4,x:.02,z:1.45,yaw:2.65},{t:289.05,x:.10,z:.92,yaw:2.5}]).pose('raiseR');const L=loc(.10,.92,2.5);c.a=a;
  a.emotion('happy',.6).emotion('determined',.6,{t:288.95,blend:.25}).emotion('happy',.5,{t:290.9,blend:.4}).emotion('happy',.95,{t:293.1,blend:.4});const KN=[1.25,.90,-.70];
  a.look(KN).look(t=>{const p=a.sock.R.getWorldPosition(V());return[p.x,p.y-.45,p.z]},{t:290.05,blend:.25,blink:false}).look(KN,{t:290.90,blend:.3}).look(t=>E(t),{t:292.38,blend:.25,blink:false}).look(KN,{t:293.12,blend:.3});a.stare(291.2,292.3);
  c.speak(a,'s07b05',{accents:.9,mouth:.95});a.key('hd',[[289.1,[0,0,0]],[289.28,[0,.16,0]],[289.46,[0,-.16,0]],[289.62,[0,.05,0]],[289.8,[0,0,0]],[293.2,[0,0,0]],[293.6,[-.05,0,.05]]]).lungs([[288.8,.4],[289.15,.9],[289.7,.2],[289.95,.9],[291,.2],[291.75,.95],[293.4,.3]]);a.face_('browUpL',[[293.0,0],[293.3,.3]]).face_('browUpR',[[293.0,0],[293.3,.3]]);
  const R=t=>{const r=a._root(t);return loc(r.x,r.z,r.yaw)};a.grab('R',{at:t=>{const w=sm(291.6,292.2,t);return R(t)(-.56+.02*w,1.30+.05*EASE.a(cl((t-290.2)/.45))-.30*w,.18-.02*w)},f:t=>R(t).d(-.1,.9,.3),n:t=>R(t).d(.4,0,.9),w:[[0,1]]});goose(c,a,.95,t=>.35+1.3*bump(t,290.35,.2,1.2));
  // the egg: from behind her back, held on the finger tips of a cupped hand
  const E=t=>{const u=EASE.out(cl((t-291.80)/.60));return L(mix(.26,.055,u),mix(.62,.955,u)+.03*Math.sin(u*PI),mix(-.16,.36,u))};c.E=E;a.contact('L',{ref:'palm',shape:'bowl',at:t=>{const p=E(t),o=L.d(0,0,-.012);return[p[0]+o[0],p[1]-.036,p[2]+o[2]]},f:L.d(-.35,.20,.9),n:L.d(-.05,1,-.12)});const e=c.prop('egg');e.scale.setScalar(.86);inPalm(c,a,'L',e,.034,.010);c.before(()=>c.set.setFlap(1))},
 camera:(()=>{const r=rig([{t:288.8,pos:[.98,.88,-.46],target:[-.04,1.04,.92],fov:37},{t:291.7,pos:[.94,.89,-.40],target:[-.02,1.05,.92],fov:34},{t:292.45,pos:[.80,.96,-.10],target:[.13,1.05,.78],fov:32,ease:'s'},{t:293.9,pos:[.78,.96,-.06],target:[.12,1.06,.78],fov:30}],{hand:.06});return(t,c)=>{const o=r(t),u=sm(291.95,292.3,t)-sm(293.05,293.4,t),e=c.E(t),f=eyesOf(c.a);o.focus=f.map((v,i)=>mix(v,e[i],u));o.aperture=.25;return o}})(),post:{shadow:[.3,.8,1,2]}},
/* 12 nearly a joke */
{id:'s07_12',beats:['s07b06'],t0:293.924,t1:295.645,...JUNE,relight:JF,
 async setup(c){const k=await c.actor('knight_dying'),a=await c.actor('ada_island');june(c,k);a.place(.42,-.30,1.75).pose('stand').wear(.5);k.emotion('thinking',.7).look([.88,1.02,-.10]).look([.80,1.20,.05],{t:294.85,blend:.3,blink:false});c.speak(k,'s07b06',{accents:.6,mouth:.95});k.face_('squint',[[293.9,.2],[294.2,.55],[294.9,.35]]).key('hd',[[293.9,[0,0,0]],[294.3,[-.05,0,.05]],[294.9,[0,0,0]]]).face_('browUpR',[[294.8,0],[295.05,.6]]);
  const E=t=>[.79,.90+.004*Math.sin(t*2),-.40+.05*sm(293.9,294.3,t)-.05],e=c.prop('egg');e.scale.setScalar(.86);inPalm(c,a,'L',e,.034,.010);a.contact('L',{ref:'palm',shape:'bowl',at:t=>{const p=E(t);return[p[0]-.012,p[1]-.036,p[2]+.004]},f:[.90,.15,-.35],n:[0,1,0]});c.before(()=>c.set.setFlap(1))},
 cast:['knight_dying'],camera:rig([{t:293.9,roll:0.16,pos:[.66,1.0,.60],target:[1.05,.90,-.58],fov:29,focus:()=>[1.2,.95,-.7]},{t:295.6,pos:[.68,1.0,.56],target:[1.06,.90,-.58],fov:27}],{hand:.08}),post:{aperture:.3,shadow:[1.2,.6,-.6,1.6]}},
/* 13 held long: line, crack, yolk, a laugh without sound, the bill for it, her hand on his shoulder until it passes */
{id:'s07_13',beats:['s07b07'],t0:295.645,t1:301.21,...JUNE,relight:JF,step:24,
 async setup(c){const a=await c.actor('ada_island'),k=await c.actor('knight_dying');braids(a).wear(.5);june(c,k,{x:1.24,raise:[[0,.42],[299.55,.42],[300.2,.45],[300.38,.54,'out'],[300.56,.44],[300.80,.51,'out'],[301.0,.44]]});c.hide(c.set.pm.cup2,c.set.pm.cup);
  const x=.63,z=-.66,y=1.10,L=loc(x,z,y);a.place(x,z,y).pose('kneelBoth').emotion('neutral',.6).emotion('happy',.65,{t:299.55,blend:.35}).emotion('worried',.75,{t:300.4,blend:.25});c.speak(a,'s07b07',{accents:.5,mouth:.95});
  // the mug by its handle in her left hand; at his lips he takes it in (299.1-299.5)
  const MO=()=>{const m=k.at('mouth');return[m.x,m.y,m.z]},CU=t=>{const u=EASE.ss(cl((t-298.88)/.36)),w=EASE.ss(cl((t-299.62)/.42)),m=MO();return[mix(mix(.80,m[0]-.036,u),.80,w),mix(mix(.68,m[1]-.028,u),.70,w),mix(mix(-.40,m[2]+.040,u),-.38,w)]},tip=t=>.62*sm(299.14,299.36,t)*(1-sm(299.48,299.66,t));
  const full=c.prop('tin_cup_egg'),emp=c.prop('tin_cup');mug(c,a,'L',[full,emp],CU,{out:[.80,0,.60],tip,axis:[-.55,0,-.84]});c.before(t=>{full.visible=t>=298.86&&t<299.4;emp.visible=!full.visible});
  a.elbow('L',[-.1,-1,.2]);a.look([.98,1.04,-.2]).look(t=>CU(t),{t:298.22,blend:.25,blink:false}).look(k,{t:299.02,blend:.3,blink:false});a.stare(296.3,298.1);
  k.look([.72,1.05,.0]).look([.92,.82,-.05],{t:298.3,blend:.3,blink:false}).look([.72,1.08,.0],{t:299.55,blend:.25,blink:false}).look([1.0,.5,.4],{t:300.25,blend:.15});
  k.emotion('thinking',.5).emotion('surprised',.5,{t:298.7,blend:.15}).emotion('neutral',.4,{t:299.0,blend:.2}).emotion('happy',1.5,{t:299.5,blend:.2}).emotion('sad',.7,{t:300.28,blend:.2}).laugh(1.3,{t:299.52,blend:.12}).laugh(0,{t:300.15,blend:.12});k.cough(300.27,1.1);k.cough(300.70,.8);k.face_('AA',[[299.05,0],[299.15,.25],[299.4,.15],[299.5,0],[299.6,.25],[300.1,.2],[300.25,.45],[300.45,.1],[300.68,.4],[300.9,0]]).face_('browUpR',[[298.6,0],[298.75,.5],[299.2,.1]]);
  k.lay.push((t,p)=>{const u=sm(299.52,299.62,t)*(1-sm(300.05,300.2,t)),q=.5+.5*Math.sin((t-299.5)*2*PI*4.2);p.sh=[p.sh[0]+.20*u*q,p.sh[1]+.20*u*q];p.sp=[p.sp[0]+.035*u*q,p.sp[1],p.sp[2]]});
  // the egg: warm in the hand, one tap on the rim (298.655), it opens, the yolk drops
  const EG=t=>curve([[295,[.72,.755,-.47]],[298.12,[.72,.765,-.47]],[298.46,[.735,.795,-.45]],[298.655,[.765,.735,-.435],'in'],[298.75,[.785,.785,-.42],'out'],[299.0,[.785,.785,-.42]],[299.4,[.66,.60,-.46]]],t);
  const e=c.prop('egg'),A=c.prop('eggshellA'),B=c.prop('eggshellB');const yk=c.add(new T.Mesh(new T.SphereGeometry(.013,20,14),new T.MeshStandardMaterial({color:0xf29a1f,roughness:.2,emissive:0x331800})));
  c.after(t=>{const p=EG(t),o=sm(298.74,298.86,t);put(e,p,.4,.2,.2);e.visible=t<298.74;A.visible=B.visible=!e.visible&&t<299.45;put(A,[p[0]-.004,p[1]+.004+.012*o,p[2]-.016*o],.4,-.9*o,.2);put(B,[p[0]+.004,p[1]-.004,p[2]+.018*o],.4,.8*o,.2);const u=(t-298.78);yk.visible=u>0&&u<.12;yk.position.set(p[0]+.01,p[1]-.02-4.9*u*u*1.4,p[2]);yk.scale.y=1+u*4});
  a.contact('R',{ref:'pinch',shape:'pinch',at:t=>{const p=EG(t);return[p[0]-.004,p[1]+.022,p[2]]},f:[.72,-.35,.55],n:[.45,-.8,-.2],w:[[0,1],[299.9,1],[300.25,0]]});
  a.elbow('R',[-.35,-1,.35]);palmOn(a,{side:'R',at:()=>{const q=V().setFromMatrixPosition(k.B.upperarm_r.matrixWorld);return[q.x-.045,q.y+.045,q.z+.065]},f:[.72,.30,-.62],n:[.45,-.72,-.52],w:[[300.22,0],[300.55,1],[302,1]]});
  a.key('sp',[[300.2,[0,0,0]],[300.55,[.20,.06,0]]]);c.before(()=>c.set.setFlap(1))},
 camera:rig([{t:295.6,pos:[.62,1.04,.86],target:[.93,.84,-.64],fov:35},{t:301.2,pos:[.66,1.02,.76],target:[.95,.85,-.64],fov:32}],{hand:.06}),post:{aperture:.15,shadow:[.9,.6,-.6,1.8]}},
];
