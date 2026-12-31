// Scene 7, outbound. Camera on the PORT side of Sundowner: bow, smoke and Dunkirk are on the LEFT, home is on the right. Dry humour, then the smoke gets nearer.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,makeLine}from'./core.js';
import{on,off_,W,bcam,crowd,seat,flame,smoke,teeth,coil,makePipe,plume}from'./kit_sun.js';
const OUT={set:'yacht',state:'channel_out'},HARB={set:'yacht',state:'harbour'};
/** clear morning: warm sun from the port bow, cool shadow side, blue in the sky and in the sea */
const DAY={sun:[38,30],sunC:[1,.86,.64],sunI:5.0,ambI:1.0,skySat:1.0,top:[.50,.72,1.02],hor:[1.12,1.0,.84],glow:.9,haze:3.5,fog:{c:[.50,.58,.66],s:[.98,.84,.64],d:.0013,h:.004,start:30},rimI:.55,rimC:[1,.90,.78],rimD:[95,14],seaD:[.016,.070,.095],seaS:[.05,.20,.21],grade:{exposure:1.0,contrast:1.12,sat:1.12,vignette:.24,shadowTint:[-.006,.0,.018],highTint:[.010,.004,-.006]}};
const FACE={gain:1.05,fill:.10,col:[1,.93,.84]};
const rides=(c,o={})=>c.before(t=>{const S=c.set;S.setRoll(o.roll?.(t)??0);S.setPitch(o.pitch?.(t)??0);S.setBob(o.bob??1);S.setWash(o.wash?.(t)??1);if(o.travel)S.setTravel(o.travel(t));if(o.cut)S.cut(...o.cut);if(o.cruiser){const q=o.cruiser(t);S.setCruiser(q[0],q[1],q[2]??.10)}else if(S.state=='channel_out')S.setCruiser(-60,-300)});
const helm=(c,r)=>r.pose('helm',{hub:1.06,r:.28,turn:()=>-c.set.wheelNow});
/* the places of the three men, the same in the whole scene */
const L0=[1.46,0,.02,.45],G0=[.86,0,-1.75,PI/2-.25],R0=[0,0,1.83,0];
const sitG=(g,o={})=>g.pose('sit',{seat:.50,...o});
/** Gerald's rope: coil on his left hand, the working end in the right; at `slip` two loops fall off */
const ropeWork=(c,g,slip=1e9)=>{const k=c.add(coil(5)),ln=c.add(makeLine(.0095,0xb79c68,26)),l2=c.add(makeLine(.0095,0xb79c68,30));
 const at=(x,y,z)=>W(c,[G0[0]+x,y,G0[2]+z+.06]);const u=t=>{const p=(t*1.05)%1;return p},R=t=>{const a=u(t)*2*PI,dr=sm(slip,slip+.25,t)*(1-sm(slip+.9,slip+1.3,t));return[.36+.05*Math.sin(a)-.02*dr,.92+.10*Math.cos(a)-.16*dr,.13+.10*Math.sin(a+.8)]};
 g.grab('L',{at:at(.36,.86,-.10),f:[.75,.10,.65],n:[-.1,.95,.2],curl:.75,thumb:.5,w:[[0,1]]});g.grab('R',{at:t=>at(...R(t))(t),f:[.75,-.15,-.65],n:[-.3,-.75,.2],curl:.8,thumb:.6,w:[[0,1]]});
 c.after(t=>{const l=g.sock.L.getWorldPosition(V()),r=g.sock.R.getWorldPosition(V());k.position.set(l.x,l.y-.01,l.z);k.rotation.set(0,.5+.06*Math.sin(t*2.1),.05*Math.sin(t*1.7));ln.set([l.x,l.y+.01,l.z],[r.x,r.y,r.z],.10+.05*Math.sin(t*6.6));
  const f=sm(slip,slip+.32,t),d=c.set.toWorld([G0[0]+.42,.012,G0[2]+.34]);l2.set([r.x,r.y,r.z],d,.02+.30*f*(1-.5*sm(slip+.32,slip+.7,t)))});return{k,ln,l2}};
export const shots=[
/* 01 the boat, white and small, on her way to a column of smoke */
{id:'s07_01',beats:['s07b01'],t0:267.867,t1:270.45,...OUT,relight:{...DAY,rimI:.8},step:24,
 async setup(c){rides(c);const r=await on(c,'roger',R0),l=await on(c,'light40',[1.46,0,.0,0]),g=await on(c,'gerald',[-.3,0,5.3,.2]);helm(c,r);l.pose('stand');g.pose('stand')},
 camera:rig([{t:267.8,pos:[7.8,.15,-15.6],target:[.35,1.75,1],fov:35},{t:270.5,pos:[8.6,.35,-13.2],target:[.45,1.75,1],fov:35}],{hand:.25}),post:{shadow:[0,0,0,10]},
 text:[{kind:'label',text:'The English Channel, June 1, 1940',t0:268.05,t1:270.9,in:.4,x:.062,y:.90}]},
/* 02 sixty six: he fills his pipe as if this were a Sunday */
{id:'s07_02',beats:['s07b01'],t0:270.45,t1:272.6,...OUT,relight:DAY,face:FACE,
 async setup(c){rides(c);const l=await on(c,'light40',L0),p=makePipe('hand');l.hold('L',p);l.key('oL',[[0,[0,.05,.03]]]);l.key('oR',[[0,[0,.05,.03]]]);l.pose('pipe',{mode:'fill'}).emotion('neutral',1).emotion('thinking',.35,{t:271.2,blend:.4});l.look(W(c,[1.7,1.30,.45]),{t:270}).look(W(c,[1.0,1.75,30]),{t:271.35,blend:.35})},
 camera:bcam([{t:270.4,pos:[2.62,1.46,1.62],target:[1.45,1.45,.10],fov:29},{t:272.6,pos:[2.50,1.46,1.55],target:[1.45,1.47,.10],fov:28}],{hand:.2}),post:{aperture:.35,shadow:[1.4,1.2,0,1.8]}},
/* 03 Roger, the son: the same jaw, at the wheel */
{id:'s07_03',beats:['s07b01'],t0:272.6,t1:274.25,...OUT,relight:{...DAY,rimI:1.25,rimD:[40,10]},face:{...FACE,fill:.18},
 async setup(c){c.before(t=>c.set.setWheel(.10*Math.sin(t*1.5)));rides(c,{cut:['front','port']});const r=await on(c,'roger',R0);helm(c,r).emotion('determined',.5);r.look(W(c,[1.2,1.6,40]),{t:270}).look(W(c,[2.0,1.60,1.3]),{t:273.35,blend:.3});r.face_('smile',[[273.5,0],[273.9,.25]])},
 camera:bcam([{t:272.5,pos:[1.55,1.50,3.75],target:[.02,1.42,1.95],fov:30},{t:274.3,pos:[1.40,1.50,3.62],target:[.02,1.45,1.95],fov:29}],{hand:.2}),post:{aperture:.3,shadow:[0,1.2,1.9,2]}},
/* 04 and a Sea Scout named Gerald, who is losing against a rope */
{id:'s07_04',beats:['s07b01'],t0:274.25,t1:276.75,...OUT,relight:DAY,face:FACE,
 async setup(c){rides(c);const g=await on(c,'gerald',G0);sitG(g).emotion('determined',.8);ropeWork(c,g,275.35);g.look(W(c,[1.25,.9,-1.7]),{t:270}).look(W(c,[1.35,.05,-1.4]),{t:275.5,blend:.18}).look(W(c,[1.46,1.62,0]),{t:276.25,blend:.3});g.emotion('surprised',.7,{t:275.45,blend:.12}).emotion('worried',.6,{t:276.2,blend:.3})},
 camera:bcam([{t:274.2,pos:[2.75,1.18,-.72],target:[.98,.98,-1.68],fov:34},{t:276.8,pos:[2.65,1.18,-.72],target:[.98,1.0,-1.66],fov:32}],{hand:.2}),post:{aperture:.3,shadow:[1,.8,-1.7,1.8]}},
/* 05 he looks along the empty deck, and has a thought */
{id:'s07_05',beats:['s07b02'],t0:276.75,t1:279.45,...OUT,relight:DAY,face:FACE,
 async setup(c){rides(c);const g=await on(c,'gerald',G0);sitG(g).emotion('worried',.55);ropeWork(c,g);g.speak&&c.speak(g,'s07b02',{accents:.7});g.look(W(c,[.6,.9,8]),{t:276}).look(W(c,[1.5,1.64,.05]),{t:277.25,blend:.25,blink:false});g.face_('browUpL',[[277.4,0],[278.3,.35],[279.4,.45]]);g.face_('browUpR',[[277.4,0],[278.3,.35],[279.4,.45]]);g.stare(278.2,279.5)},
 camera:bcam([{t:276.7,pos:[2.10,1.26,-.98],target:[.98,1.24,-1.70],fov:25},{t:279.5,pos:[2.02,1.27,-1.00],target:[.98,1.26,-1.70],fov:23}],{hand:.15}),post:{aperture:.4,shadow:[1,1,-1.7,1.5]}},
/* 06 "Not even a tin hat." Then the match */
{id:'s07_06',beats:['s07b03'],t0:279.45,t1:282.65,...OUT,relight:DAY,face:FACE,
 async setup(c){rides(c);const l=await on(c,'light40',[1.46,0,.02,1.75]);const p=teeth(l,0);l.emotion('neutral',1);c.speak(l,'s07b03',{accents:.5,mouth:.8});l.look(W(c,[1.05,1.15,-1.7]),{t:279}).look(W(c,[2.25,1.32,-.35]),{t:281.75,blend:.25});
  l.face_('smile',[[280.9,0],[281.7,.16]]);l.face_('browUpR',[[279.6,0],[280.0,.35],[281.6,.1]]);match(c,l,p,281.95)},
 camera:bcam([{t:279.4,pos:[2.62,1.42,-1.20],target:[1.48,1.56,.02],fov:25},{t:282.7,pos:[2.52,1.43,-1.12],target:[1.50,1.56,.04],fov:23}],{hand:.15}),post:{aperture:.4,shadow:[1.4,1.2,0,1.8]}},
/* 07 Gerald pulls his knitted cap down. That will have to do */
{id:'s07_07',beats:['s07b03','s07b04'],t0:282.65,t1:283.65,...OUT,relight:DAY,face:FACE,
 async setup(c){rides(c);const g=await on(c,'gerald',G0);sitG(g).emotion('worried',.8);const s=k=>t=>{const q=g.at(k>0?'earL':'earR'),d=g.at(k<0?'earL':'earR'),n=q.clone().sub(d).normalize();q.addScaledVector(n,-.014).y+=.085-.045*sm(282.85,283.15,t);return[q.x,q.y,q.z]};
  for(const[S,k]of[['L',1],['R',-1]])g.grab(S,{at:s(k),f:()=>[.35,.9,0],n:()=>k>0?[0,0,1]:[0,0,-1],curl:.4,w:[[0,1]]});g.key('hd',[[282.6,[.02,0,0]],[283.0,[.10,0,0]],[283.3,[-.02,0,.05]]]);g.face_('gaze',[[282.95,[0,0]],[283.15,[0,.35]]]);g.look(W(c,[2.0,1.25,-.6]),{t:282});g.stare(282,284)},
 camera:bcam([{t:282.6,pos:[2.10,1.26,-.98],target:[.98,1.28,-1.70],fov:26},{t:283.7,pos:[2.08,1.26,-.98],target:[.98,1.28,-1.70],fov:25}],{hand:.1}),post:{aperture:.4,shadow:[1,1,-1.7,1.5]}},
/* 08 a boat burns on the way */
{id:'s07_08',beats:['s07b04'],t0:283.65,t1:286.1,...OUT,relight:DAY,step:24,
 async setup(c){rides(c,{cruiser:t=>[-4.6,mix(13,3.2,EASE.out(cl((t-283.4)/3.2)))],wash:t=>1-.7*sm(284.2,286,t),travel:t=>-mix(13,3.2,EASE.out(cl((t-283.4)/3.2)))});const l=await on(c,'light40',[.2,.5,-1.2,-.25]),g=await on(c,'gerald',[-1.42,0,-2.3,-.3]),r=await on(c,'roger',R0);helm(c,r);teeth(l);l.pose('stand');g.pose('stand');for(const a of[l,g])a.look(()=>[c.set.X.cruiser.position.x,.6,c.set.X.cruiser.position.z],{t:280})},
 camera:bcam([{t:283.6,pos:[3.0,2.45,-8.2],target:[-1.9,1.15,3.0],fov:40},{t:286.2,pos:[2.6,2.3,-7.4],target:[-2.1,1.1,2.0],fov:38}],{hand:.3},.3),post:{shadow:[-1.5,0,0,8]}},
/* 09 fire on his face. He does not slow down */
{id:'s07_09',beats:['s07b04'],t0:286.1,t1:287.75,...OUT,relight:{...DAY,rimI:.35},face:FACE,
 async setup(c){rides(c,{cruiser:()=>[-4.6,2.4],wash:()=>.25});const l=await on(c,'light40',[-1.40,0,-1.2,-.85]);teeth(l);flame(c,[-3.4,1.1,.6],4.6);l.emotion('determined',.7);l.stare(286,286.9);{const q=c.add(plume(22,{size:.35,grow:1.3,rise:.8,life:2.6,wind:[1.1,0,-.8],spread:.5,a:.5,seed:9}));q.position.set(-2.6,.4,-3.2);c.after(t=>q.set(t,[.10,.085,.08],.42))}l.look(()=>[-4.4,.9,.4],{t:285}).look(()=>[-3.5,1.45,-.9],{t:287.0,blend:.25});l.key('hd',[[286.0,[0,0,0]],[286.8,[.05,0,.03]],[287.6,[0,0,0]]])},
 camera:bcam([{t:286,pos:[-2.62,1.52,.55],target:[-1.46,1.53,-1.15],fov:21},{t:287.8,pos:[-2.5,1.52,.38],target:[-1.46,1.55,-1.15],fov:19}],{hand:.35}),post:{aperture:.35,shadow:[-1.4,1.2,-1.2,1.8]}},
/* 10 hand to hand across the gap */
{id:'s07_10',beats:['s07b04'],t0:287.75,t1:289.75,...OUT,relight:{...DAY,rimI:.7},face:FACE,
 async setup(c){rides(c,{cruiser:()=>[-4.10,1.6],wash:()=>.1});c.hide(c.set.D.rails);const l=await on(c,'light40',[-1.42,0,-1.25,-1.15]),s=await off_(c,'soldier1',[-2.82,-.23,-1.1,1.55]),p=await off_(c,'petty',[-3.75,-.23,-.45,1.75]);p.hat(true);teeth(l);flame(c,[-4.6,1.0,1.4],8);
  const T0=288.0,T1=288.50,land=[-1.62,.02,-.60];s.path([{t:0,x:-2.82,z:-1.1,yaw:1.55}]);const u=t=>EASE.s(cl((t-T0)/(T1-T0)));s.switch(t=>{s.place(mix(-2.82,land[0],u(t)),mix(-1.1,land[2],u(t)),1.45)});s.mountY=t=>mix(-.23,land[1],u(t))+.30*Math.sin(PI*u(t))-.05*bump(t,T1+.05,.06,.3);
  s.key('sp',[[287.7,[.10,0,0]],[288.0,[.30,0,0]],[288.5,[.35,0,0]],[288.9,[.05,0,0]]]);s.key('kn',[[T0-.2,0],[T0,.25],[T0+.25,.1],[T1+.05,.5],[T1+.5,.05]]);s.emotion('afraid',.8).emotion('relieved',1,{t:288.6,blend:.3});s.look(l,{t:280});l.look(s,{t:280});p.look(l,{t:280});p.emotion('afraid',.6);
  const H=t=>{const a=[-2.06,1.12,-1.16],b=[-1.66,1.08,-.98];return a.map((x,i)=>mix(x,b[i],u(t)))};l.grab('R',{at:H,f:[-.9,.1,.25],n:[.1,.2,.95],curl:.8,thumb:.5,w:[[287.5,.7],[287.95,1],[289.1,1],[289.5,.0]]});s.grab('R',{at:t=>{const h=H(t);return[h[0]-.02,h[1],h[2]+.045]},f:[.9,.1,-.25],n:[-.1,-.1,-.95],curl:.8,thumb:.5,w:[[287.5,.7],[287.95,1],[289.0,1],[289.4,0]]});l.key('sp',[[287.7,[.25,0,0]],[288.4,[-.08,0,0]],[289,[.02,0,0]]])},
 camera:bcam([{t:287.7,pos:[-2.15,1.45,-3.75],target:[-2.35,1.12,-.95],fov:35},{t:289.8,pos:[-2.85,1.45,-3.65],target:[-1.95,1.18,-.95],fov:33}],{hand:.4,shakes:[{t:288.5,a:.10}]}),post:{aperture:.15,shadow:[-2,.8,-1,2.6]}},
/* 11 five men, wrapped in relief */
{id:'s07_11',beats:['s07b05'],t0:289.75,t1:291.95,...OUT,relight:DAY,face:FACE,
 async setup(c){const F=await five(c);rides(c,{wash:()=>.7});F.each((a,i)=>a.emotion(i==4?'relieved':'happy',[.9,1.15,1.0,1.1,1.1][i]));F.laugh(290.4)},
 camera:bcam([{t:289.7,pos:[2.6,1.42,-2.75],target:[.02,1.22,-5.55],fov:31},{t:292,pos:[2.35,1.42,-2.95],target:[.02,1.24,-5.55],fov:30}],{hand:.2}),post:{aperture:.2,shadow:[0,.9,-5.5,2.4]}},
/* 12 he has to tell them. The pipe does it */
{id:'s07_12',beats:['s07b05'],t0:291.95,t1:294.05,...OUT,relight:{...DAY,rimI:1.25,rimD:[185,8]},face:FACE,
 async setup(c){rides(c,{wash:()=>.8});const l=await on(c,'light40',[.25,0,-5.05,PI-.35]);const p=makePipe('hand');l.hold('R',p);l.emotion('worried',.45);l.pose('pipe',{u:t=>1-sm(292.0,292.5,t)});l.look(W(c,[.3,1.6,-7.2]),{t:290}).look(W(c,[2.6,1.8,20]),{t:293.05,blend:.35}).look(W(c,[-.35,1.5,-7]),{t:293.72,blend:.3});
  l.grab('R',{at:W(c,[1.02,1.62,-4.78]),f:()=>[.75,.15,.62],n:[.1,-.95,.1],curl:.8,thumb:.6,w:[[292.95,0],[293.45,1]]});l.key('sp',[[292.8,[0,0,0]],[293.4,[0,.35,0]]])},
 camera:bcam([{t:291.9,pos:[-.42,1.50,-6.95],target:[.62,1.62,-4.6],fov:31},{t:294.1,pos:[-.42,1.50,-6.85],target:[.75,1.68,-4.6],fov:31}],{hand:.15}),post:{aperture:.12,shadow:[.4,1.1,-5,2]}},
/* 13 the smiles go out, one after the other */
{id:'s07_13',beats:['s07b05'],t0:294.05,t1:296.0,...OUT,relight:DAY,face:FACE,step:24,
 async setup(c){const F=await five(c);rides(c,{wash:()=>.8});F.die(294.1)},
 camera:bcam([{t:294,pos:[2.15,1.42,-3.25],target:[.16,1.38,-5.45],fov:27},{t:296.1,pos:[1.95,1.42,-3.45],target:[.18,1.42,-5.45],fov:23}],{hand:.08}),post:{aperture:.2,shadow:[0,.9,-5.5,2.2]}},
/* 14 the harbour */
{id:'s07_14',beats:['s07b06'],t0:296.0,t1:298.4,...HARB,step:24,
 async setup(c){c.before(t=>{c.set.setAway(0,-46+(t-296)*1.8);c.set.setLine(0);c.set.setWash(.4)});const l=await on(c,'light40',[1.42,0,.55,0]),g=await on(c,'gerald',[.5,0,5.2,.1]),r=await on(c,'roger',R0);helm(c,r);l.pose('stand');g.pose('stand')},
 camera:bcam([{t:296,pos:[4.6,2.1,-11.6],target:[-.2,2.3,8],fov:42},{t:298.5,pos:[4.2,2.1,-10.6],target:[-.4,2.9,8],fov:42}],{hand:.3},.4),post:{shadow:[0,0,0,10]}},
/* 15 what it does to the three of them */
{id:'s07_15',beats:['s07b06'],t0:298.4,t1:300.924,...HARB,relight:{rimI:1.9,rimD:[58,14]},face:{gain:1.1,fill:.14,col:[1,.84,.66]},
 async setup(c){c.before(t=>{c.set.setAway(0,-9+(t-298.4)*3);c.set.setLine(0);c.set.setWash(.3)});const l=await on(c,'light40',[1.44,0,.05,.55]),g=await on(c,'gerald',[1.30,0,-.95,.45]);teeth(l,.5);l.pose('stand').emotion('determined',.55);g.pose('stand').emotion('afraid',.75);l.look(W(c,[-1,2.6,14]),{t:290}).look(W(c,[-3.4,5.2,3]),{t:299.55,blend:.5});g.look(W(c,[2,1.8,14]),{t:290}).look(W(c,[-3.3,5.8,5]),{t:299.15,blend:.4})},
 camera:bcam([{t:298.3,pos:[2.95,1.40,1.75],target:[1.30,1.62,-.35],fov:32},{t:301,pos:[2.75,1.30,1.60],target:[1.30,1.68,-.35],fov:30}],{hand:.25}),post:{aperture:.25,shadow:[1.4,1.2,-.4,2.2]}},
];
/** strike at T: right hand brings the flame to the bowl */
function match(c,l,p,T0){const st=c.add(new T.Mesh(new T.CylinderGeometry(.0013,.0013,.055,6),new T.MeshStandardMaterial({color:0xd9bf8a,roughness:.9}))),fl=c.add(new T.Mesh(new T.SphereGeometry(.0052,10,8),new T.MeshBasicMaterial({color:new T.Color(5,2.6,.8)})));fl.castShadow=false;const lt=c.add(new T.PointLight(0xffa050,0,1.2,1.6));
 const bowl=()=>{const q=p.userData.bowlTop.getWorldPosition(V());return[q.x,q.y,q.z]};const ro=(v,a=1.05)=>[v[0]*Math.cos(a)+v[2]*Math.sin(a),v[1],-v[0]*Math.sin(a)+v[2]*Math.cos(a)];const lift=t=>sm(T0+.12,T0+.42,t);
 l.grab('R',{at:t=>{const b=bowl(),d=W(c,[1.88,1.24,.12])(t),k=lift(t),o=ro([-.040,-.030,.050]),e=b.map((x,i)=>x+o[i]);return d.map((x,i)=>mix(x,e[i],k))},f:()=>ro([.55,.70,-.25]),n:()=>ro([.35,-.25,-.9]),curl:.72,index:.55,thumb:.6,w:[[281.35,0],[281.75,1]]});
 l.grab('L',{at:t=>{const b=bowl(),d=W(c,[1.88,1.22,-.14])(t),k=lift(t),o=ro([.055,-.050,.020]),e=b.map((x,i)=>x+o[i]);return d.map((x,i)=>mix(x,e[i],k))},f:()=>ro([-.35,.85,.1]),n:()=>ro([-.6,.1,-.8]),curl:.45,thumb:.3,w:[[281.35,0],[281.8,1]]});
 const s=smoke(c,p,{a:t=>.30*sm(T0+.5,T0+.8,t)});c.after(t=>{const q=(l.sock.Rp||l.sock.R).getWorldPosition(V()),b=V(...bowl()),d=b.clone().add(V(0,.012,0)).sub(q);if(d.length()>.06)d.setLength(.055);st.position.copy(q).addScaledVector(d,.5);st.quaternion.setFromUnitVectors(V(0,1,0),d.clone().normalize());st.visible=t>281.6;const on_=t>=T0?(1+1.6*bump(t,T0+.04,.04,.12)):0;fl.visible=on_>0;fl.position.copy(q).add(d);fl.scale.set(on_,on_*1.7,on_);lt.position.copy(fl.position).add(V(.03,.02,.05));lt.intensity=on_*.24;p.userData.ember.material.emissiveIntensity=1.6*sm(T0+.35,T0+.6,t)})}
/** the five from the cruiser, on the after deck, facing forward */
async function five(c){const A=[['petty',[-.55,0,-5.30,.45],'stand'],['soldier1',[.62,0,-5.05,.55],'stand'],['soldier3',[1.08,0,-5.48,.55],'stand'],['soldier4',[.52,0,-5.95,.45],'stand'],['soldier2',[-1.02,0,-5.0,.6],'stand']],L=[];for(const[id,p,q]of A){const a=await on(c,id,p);a.pose(q);if(id=='soldier4'||id=='soldier2')a.hat(true);if(id=='petty')a.hat(true);L.push(a)}
 const front=W(c,[1.3,1.6,-2.6]);L.forEach(a=>a.look(front,{t:280}));L[2].pose('crossed');L[1].grab('L',{at:()=>{const p=V().setFromMatrixPosition(L[2].B.upperarm_r.matrixWorld);return[p.x-.01,p.y+.075,p.z-.02]},f:()=>[.55,-.25,-.75],n:()=>[0,-1,0],curl:.35,w:[[0,1],[294.75,1],[295.35,0]]});for(const[i,k]of[[0,.12],[1,.22],[2,.12],[3,.30]])L[i].face_('smile',[[0,k],[294.1,k],[294.7,0]]);
 return{L,each:f=>L.forEach(f),
  laugh(t){L[1].look(L[2],{t:t-.3,blend:.3}).look(L[0],{t:t+.7,blend:.35});L[2].look(L[1],{t:t-.1,blend:.3});L[0].look(L[1],{t,blend:.3});L.forEach((a,i)=>a.lungs([[t-.8+i*.1,0],[t-.2+i*.1,1],[t+.5+i*.1,-.3],[t+1.2,.1]],1.2));L[1].laugh?.(.5,{t:t})},
  die(t){L.forEach((a,i)=>{const d=t+[.42,.05,.60,.28,.75][i];a.emotion(i==4?'relieved':'happy',.95).emotion(['worried','afraid','afraid','sad','worried'][i],[.9,.85,1,.9,.9][i],{t:d+.12,blend:.45});a.look(W(c,[4.4,2.2,16]),{t:d,blend:.35});a.lungs([[t,.8],[d+.2,.9],[d+.9,-.5]],1);a.stare(d+.4,t+3)})}}}
