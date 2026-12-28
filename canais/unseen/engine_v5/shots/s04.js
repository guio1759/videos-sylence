// Scene 4, the waiting. Screen direction: the sea / away / hope = LEFT when we film along the shore, straight ahead when we stand behind them.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,plume,makeLine,walkTracks}from'./core.js';
import{gripPole,grabArm,pinchEdge,palmOn}from'../chars/char.js';
const SUMMER={set:'beach_camp',state:'summer1922_to_winter'},DUSK={set:'beach_camp',state:'winter_dusk'},GALE={set:'beach_camp',state:'gale'},PARTY={set:'tent',state:'first_winter'},SICK={set:'tent',state:'winter_sick'};
const actor=async(c,id,key)=>{const a=await c.actor(id,key);a.gr=null;return a};// grips are not cleared by resetActor
const ICE=-.80,shore=c=>(x,z)=>Math.max(c.set.groundY(x,z),z>11?ICE:-9),stand=(c,...L)=>{const g=shore(c);for(const a of L)a.mountY=t=>{const r=a._root(t);return g(r.x,r.z)}};
const INK={color:'#2b2723',shadow:'rgba(255,255,255,.55)'};
/* ---- the row on the log ---- */
const SEAT=[.31,.30,.30,.29,.28],LX=[-1.62,-.86,-.02,.84,1.48];
const sitRow=(a,i,o={})=>{a.place(LX[i],7.40,o.yaw??0).pose(o.pose||'sitLog',{on:'sitLog',seat:SEAT[i]});a.mountY=0};
/** time-lapse exit: knees, up, and away; the light races, so do they */
const leaves=(a,i,t,K)=>{const x=LX[i];a.path([{t:t-9,x,z:7.40,yaw:0},{t:t+.20,x,z:7.40,yaw:0},{t:t+.34,x:x+.02,z:7.72,yaw:0},...K.map(([d,X,Z])=>({t:t+d,x:X,z:Z}))]).pose('idle',{t:t,blend:.34})};
/* ---- the dog team: everything hangs on one distance s(t) along one straight line ---- */
const T0=[3.7,8.2],YAW=.16,DIR=[Math.sin(YAW),Math.cos(YAW)],SD=[Math.cos(YAW),-Math.sin(YAW)],on=(d,s)=>[T0[0]+DIR[0]*d+SD[0]*s,T0[1]+DIR[1]*d+SD[1]*s];
const DOGS=[[3.0,.42],[2.9,-.42],[4.25,.40],[4.15,-.42],[5.5,0]];
async function team(c,{t0=1e9,v=1.25,lead=0}={}){const g=shore(c),s=t=>lead+v*Math.max(0,t-t0-.25*(1-Math.exp(-3*Math.max(0,t-t0))));const D=c.set.D,sl=c.touch(D.sledge);sl.visible=true;const ld=c.prop('sledge_load',null);sl.add(ld);
 const at=(d,sd=0,y=0)=>{const[x,z]=on(d,sd);return[x,g(x,z)+y,z]};
 c.before(t=>{const d=s(t),a=at(d-1.0),b=at(d+1.2);sl.position.set((a[0]+b[0])/2,(a[1]+b[1])/2+.02,(a[2]+b[2])/2);sl.rotation.set(-Math.atan2(b[1]-a[1],2.2),YAW,0,'YXZ')});
 const dogs=[];for(let i=0;i<5;i++){const a=await c.actor('dog','dog'+i,{seed:11+i*7});const[d,sd]=DOGS[i];const K=[];const e=t0>1e8?0:26;const p0=on(lead+d,sd);if(!e)a.place(p0[0],p0[1],YAW);else{for(let k=-1;k<=e;k++){const tt=t0+k*1.5;const[x,z]=on(s(tt)+d,sd);K.push({t:tt,x,z,yaw:YAW})}a.path(K,{gait:v>1.6?'trot':'walk'})}a.pose('harness');a.lift=0;a.mountY=t=>{const r=a._root(t);return g(r.x,r.z)};const ln=c.add(makeLine(.008,0x3a2a1c,10));c.after(t=>{const h=on(s(t)+1.55,0),b=a.at('chest',[0,.12,-.1]);ln.set(V(h[0],g(...h)+.22,h[1]),b,.03)});dogs.push(a)}
 return{s,at,dogs,sl,g}}
const walkers=(c,tm,a,d,sd,t0,v=1.25)=>{const K=[];for(let k=-1;k<=26;k++){const tt=t0+k*1.5;const[x,z]=on(tm.s(tt)+d,sd);K.push({t:tt,x,z,yaw:YAW})}a.path(K);a.mountY=t=>{const r=a._root(t);return tm.g(r.x,r.z)}};
/* ---- the locked frame of the farewell and of the storm ---- */
const LOCK={pos:[-2.1,1.95,-2.4],target:[-3.75,1.22,10],fov:42};
const KN=[-4.10,.74],AD=[-3.05,1.72],POLE=[-4.32,1.12];
const holdVic=(ada,vic,x,z,yaw,dy=0)=>{const s=Math.sin(yaw),c=Math.cos(yaw),lx=.02,lz=.265;vic.lift=.60;vic.place(x+c*lx+s*lz,z-s*lx+c*lz,yaw-1.35).pose('held');ada.pose('holdPet')};
/** cold breath at the mouth at given times */
const breath=(c,a,T_,k=1,wind=[.14,0,.05])=>{const p=c.add(plume(12,{size:.045,grow:.30,rise:.10,life:1.2,wind,spread:.035,a:.30,seed:a.seed||3}));c.after(t=>{const m=a.at('mouth',a.animal?[0,0,0]:undefined);p.position.copy(m);const f_=V(0,0,1).applyQuaternion(a.B.head.getWorldQuaternion(new T.Quaternion())),k_=1-.82*sm(.25,.80,V(...c.shot.camera(t,c).pos).sub(p.position).normalize().dot(f_));p.position.addScaledVector(f_,.05).y-=.04;/* breath never veils a face that looks into the lens */let v=0;for(const q of T_)v=Math.max(v,bump(t,q+.22,.22,.75));p.set(t,[.80,.84,.98],.055*k*k_*v)})};
/** dogs are never still: each one looks somewhere else at its own time, two shift their weight */
const restless=(dogs,t0,t1)=>dogs.forEach((d,i)=>{for(let k=0,t=t0-1;t<t1;k++){d.look([d._root(t0).x+(h1(i*7+k)-.5)*9,.4+h1(i+k*3)*1.6,d._root(t0).z+3+6*h1(i*3+k)],{t,blend:.3});t+=.8+1.1*h1(i*5+k*2+1)}d.pose(i==1?'sit':i==3?'crouch':'harness',{t:t0-2}).pose('alert',{t:t0+.6+.45*i,blend:.5}).pose('harness',{t:t0+1.6+.4*i,blend:.5})});
/** the five in the snowhouse: men sit, she stands, so all heads share one line */
const MEN={galle:[-.98,.36,1.15,.40],crawford_parka:[-.50,-.16,.55,.40],knight_beard:[.52,-.18,-.50,.33],maurer:[1.02,.34,-1.10,.38]};
async function party(c,ids){const o={};for(const id of ids){const a=o[id]=await actor(c,id),q=MEN[id];if(q){a.place(q[0],q[1],q[2]).pose('toast',{on:'sit',seat:q[3]})}else a.place(0,-.40,0).pose('toast');const cup=c.prop('tin_cup',null);a.hold('R',cup,{grip:'cup'})}return o}
/** Knight at the pole and Ada with the cat, 160-165: one performance on absolute time, seen from the front and from behind */
const PY=1.42;
const guard=(c,k,ada,vic)=>{k.place(...KN,.22);stand(c,k,ada);ada.place(...AD,.20);holdVic(ada,vic,...AD,.20);
  gripPole(k,{side:'R',at:t=>[POLE[0],PY-.03*sm(161.6,161.85,t),POLE[1]],r:.035});k.elbow('R',[-.85,-.55,.05]);
  // the greeting: upper arm out to the side, forearm up, the hand beside the head
  const W=[[158,1],[161.45,1],[161.80,0],[162.35,0],[162.70,1],[163.30,1],[163.70,0]],sw=t=>Math.sin((t-160.2)*7);
  k.contact('L',{ref:'palm',shape:'open',w:W,at:t=>[KN[0]+.60+.085*sw(t),1.84+.02*Math.abs(sw(t)),KN[1]+.20],f:t=>[.10+.42*sw(t),1,.02],n:[-.12,0,1]});k.elbow('L',[.9,-.55,.1],{w:W});k.key('sh',W.map(([t,v])=>[t,[.16*v,0]]));
  // 161.6 the legs have had enough
  k.key('hip',[[161.5,[0,0,0]],[161.86,[-.03,-.075,.02],'in'],[162.4,[-.02,-.03,.02]],[163.6,[-.02,-.03,.02]],[164.1,[-.03,-.06,.03]]]).key('sp',[[161.5,[0,0,0]],[161.86,[.20,0,-.05],'in'],[162.4,[.06,0,-.03]],[163.6,[.06,0,-.03]],[164.2,[.20,0,-.05]]]).key('hd',[[161.6,[0,0,0]],[161.98,[.16,0,0]],[162.5,[0,0,0]],[163.7,[0,0,0]],[164.3,[.18,0,0]]]);
  k.look([5,1.0,16]).look([-3.4,.7,3.6],{t:164.0,blend:.5});ada.mittens(true)};
const calm=c=>{for(const o of c.set.D.loose||[])if(o.position.x>-1&&o.position.x<11)c.hide(o)};// no driftwood sticking out between two faces
const FACE={rimI:1.3,rimC:[1,.82,.74],rimD:[60,18]};
const CP=[2.45,8.95,PI-.30],AP=[2.52,8.17,.26];
/** what the departure leaves in the snow: two runners, paws, boots; it only has to vanish */
const trail=(c,d)=>{const P=(s,a=-.6,b=16)=>[on(a,s),on(b,s)],o=[];const l=on(-1,0),m=on(17,0);o.push({kind:'sled',x:l[0],z:l[1],x2:m[0],z2:m[1],t:0,d});for(const s of[-1.3,0,1.1])o.push(...walkTracks([[-3.4+s*.4,3.2],on(-1.8,s),on(16,s)],{seed:5+Math.round(s*3),step:.55}).map(q=>({...q,d:(q.d??.8)*d})));for(const s of[-.42,.42])o.push(...walkTracks(P(s),{seed:9,step:.3,kind:'paw'}));return o};
const BLIZ={sky:'overcast',skyGain:1,skySat:.2,skyFog:1,top:[.8,.88,1],hor:[.9,.96,1.03],glow:0,fog:{c:[.62,.68,.76],s:[.66,.70,.77],d:.22,h:0,start:2.0,max:.99},fall:{v:[12,-1.6,3],size:.013,str:.035,n:4200,a:.95,c:[1.1,1.12,1.15],box:[16,6,16]},veil:[.8,.6,[1.2,1.2,1.2]]};
export const shots=[
/* 01 five people looking at nothing. The day runs over their faces; the first two give up */
{id:'s04_01',ok:['JUMP'],beats:['s04b01'],t0:132.228,t1:135.75,...SUMMER,step:24,
 async setup(c){const g=await actor(c,'galle'),m=await actor(c,'maurer'),k=await actor(c,'knight_beard'),cr=await actor(c,'crawford_parka'),ada=await actor(c,'ada_island'),vic=await c.actor('vic');
  const L=[g,m,k,cr,ada];L.forEach((a,i)=>sitRow(a,i));m.pose('chin',{on:'sitLog',seat:SEAT[1]});k.pose('crossed',{on:'sitLog',seat:SEAT[2]});
  const gl=c.prop('field_glasses',null);cr.sock.face.add(gl);cr.pose('glasses',{on:'sitLog',seat:SEAT[3]}).pose('sitLog',{on:'sitLog',seat:SEAT[3],t:134.1,blend:.5});c.before(t=>gl.visible=t<134.25);
  const sea=[2,.6,60];g.look(sea).look([-1,1.4,7.6],{t:133.3,blend:.4});m.look([-4,.4,60]).look([-1.5,1.6,7.8],{t:134.1,blend:.3});k.look(sea);cr.look(sea).look([.2,.2,30],{t:134.3,blend:.4});ada.look([6,.4,60]);
  leaves(g,0,133.55,[[1.0,-3.4,8.2],[1.6,-5.4,6.6]]);leaves(m,1,134.45,[[.9,-2.5,8.5],[1.7,-5.6,7.6]]);stand(c,g,m);
  k.emotion('neutral',1).emotion('worried',.3,{t:134.6});ada.emotion('neutral',1);
  vic.lift=.36;vic.place(2.02,7.42,0).pose('sit').look([4,.4,60]);
  c.before(t=>c.set.timelapse(.05+.55*(t-132.2)/3.55))},
 camera:rig([{t:132.2,pos:[-.3,.62,11.8],target:[.1,.82,7.4],fov:35},{t:135.75,pos:[.5,.62,11.3],target:[.35,.80,7.4],fov:34}],{hand:.08}),post:{shadow:[0,0,7.5,5.5]},
 text:[{kind:'label',text:'Summer 1922',t0:132.5,t1:135.3,x:.062,y:.90,size:50}]},
/* 02 what they cannot see: the ship, the ice, the turn */
{id:'s04_02',beats:['s04b01'],t0:135.75,t1:138.75,...SUMMER,
 async setup(c){const D=c.set.D,w=c.set.camp.w,sh=c.touch(D.ship);sh.visible=true;
  for(const[x,z,r]of[[0,137,PI],[9,140,PI+.12]]){const q=c.add(w.packA.clone());q.position.set(x,-.95,z);q.rotation.y=r;q.visible=true}
  // she noses up to the ice, stops dead (boom), swings her bow away
  c.before(t=>{const u=cl((t-134.6)/2.73),v=EASE.s(cl((t-137.40)/3.6)),j=kick(t,137.33,3.2,9);sh.position.set(mix(6,3,u)+2.5*v,-1.35+.10*Math.sin(t*1.1)+.12*j,mix(130.5,124.6,u*(2-u)*.35+u*.65)+.9*sm(137.33,138.1,t)+2*v);sh.rotation.set(.02*Math.sin(t*.9)+.035*j,PI+.26-1.55*v,.03*Math.sin(t*1.2)+.05*j,'YXZ')})},
 camera:rig([{t:135.7,pos:[-7,4.2,84],target:[4,5.0,126],fov:26},{t:138.75,pos:[-6.4,4.0,86],target:[4.5,4.6,126],fov:24}],{hand:.2,shakes:[{t:137.32,a:.35}]}),post:{shadow:[4,0,116,16]}},
/* 03 the same log from behind: the last two men go, she stays, the cat stays */
{id:'s04_03',beats:['s04b01'],t0:138.75,t1:141.723,...SUMMER,step:24,
 async setup(c){const k=await actor(c,'knight_beard'),cr=await actor(c,'crawford_parka'),ada=await actor(c,'ada_island'),vic=await c.actor('vic');sitRow(k,2);sitRow(cr,3);sitRow(ada,4);
  k.look([0,.4,60]);cr.look([0,.4,60]).look(ada,{t:139.4,blend:.25});leaves(k,2,138.85,[[1.0,-1.3,8.7],[2.0,-4.2,7.2],[3.0,-6.5,4.0]]);leaves(cr,3,139.55,[[1.0,-1.2,8.6],[2.2,-4.6,7.0]]);stand(c,k,cr);
  ada.look([3,.4,60]).look([.2,.9,8.2],{t:140.35,blend:.35}).look([4,.5,60],{t:141.0,blend:.4});vic.lift=.36;vic.place(2.02,7.42,0).pose('sit').look([4,.4,60]).look([-1,.9,8],{t:140.2,blend:.3});
  c.before(t=>c.set.timelapse(.62+.36*(t-138.7)/3))},
 camera:rig([{t:138.7,pos:[1.1,1.35,3.2],target:[.75,1.05,12],fov:40},{t:141.72,pos:[1.15,1.30,3.6],target:[.85,1.05,12],fov:38}],{hand:.06}),post:{shadow:[0,0,7.5,6]}},
/* 04 Christmas. One held shot: five cups at chest height, no room between the shoulders; the men drink and laugh, we go on past them to her.
   Her smile stays on by itself; then the light has her eyes */
{id:'s04_04',ok:['MUTE','HAND'],beats:['s04b02'],t0:141.723,t1:148.297,...PARTY,step:24,catch:.85,
 async setup(c){const o=await party(c,['galle','maurer','knight_beard','crawford_parka','ada_indoor']);const ada=o.ada_indoor,kn=o.knight_beard,cr=o.crawford_parka;c.set.setCoats([1,1,1,1]);
  const M=[0,1.045,.40],R={galle:[-.150,-.01],crawford_parka:[-.078,-.075],knight_beard:[.082,-.075],maurer:[.155,.0],ada_indoor:[.0,-.125]};let i=0;
  for(const id in o){const a=o[id],r=R[id],k=i++,d0=142.45+.09*k,S=MEN[id]?{on:'sit',seat:MEN[id][3]}:{on:'stand'},dn=[143.35,143.10,142.98,143.45,143.55][k];
   a.grab('R',{at:t=>[M[0]+r[0]*(1.35-.35*sm(141.5,141.80,t)+.9*sm(141.88,142.25,t)),M[1]+(id=='ada_indoor'?-.10:0)+.018*bump(t,141.82,.1,.12),M[2]+r[1]*(1.2-.2*sm(141.5,141.8,t)+.8*sm(141.88,142.25,t))],w:[[141,1],[d0-.02,1],[d0+.38,0]]});
   a.pose('cup',{...S,up:.95,t:d0,blend:.45}).pose('cup',{...S,up:.05,t:dn,blend:.45});a.emotion('happy',id=='ada_indoor'?.5:.95);
   if(id!='ada_indoor'){const s=k%2?1:-1;a.laugh(0).laugh(.75,{t:dn+.25,blend:.35}).laugh(.35,{t:146.2,blend:.8}).key('hd',[[dn+.2,[0,0,0]],[dn+.6,[-.18,0,.05*s]],[dn+1.5,[.04,0,0]],[145.6+.2*k,[0,0,0]],[146.0+.2*k,[-.10,0,.04*s]],[147+.2*k,[0,0,0]]]);a.key('sp',[[dn+.2,[0,0,0]],[dn+.6,[-.10,0,0]],[dn+1.3,[.05,0,0]],[146,[-.03,0,0]],[147.4,[.03,0,0]]])}}
  const see=(a,b,t)=>a.look(()=>eyesOf(b),{t,blend:.35});see(kn,cr,140);see(kn,ada,143.3);see(kn,cr,144.6);see(cr,ada,140);see(cr,kn,143.3);see(o.galle,kn,140);see(o.maurer,cr,140);see(o.maurer,o.galle,143.6);
  const F=[-.10,1.52,.60];ada.look([0,1.0,.35]).look(()=>eyesOf(kn),{t:142.05,blend:.35}).look(()=>eyesOf(cr),{t:143.9,blend:.4}).look(F,{t:145.25,blend:.8,blink:false}).stare(145.0,146.6).blinkAt(146.75).stare(146.95,148.4);
  ada.emotion('happy',.42,{t:145.9,blend:1.2}).emotion('worried',.38,{t:146.95,blend:1.1});ada.face_('smile',[[145,0],[145.8,.12],[146.9,.12],[147.8,0]]);ada.lungs([[143.9,.2],[145.5,0],[146.5,.75],[147.6,0],[148.3,.2]]);ada.key('hd',[[146.8,[0,0,0]],[147.8,[.05,0,.05]],[148.6,[.05,0,.05]]]);
  c.after(()=>{c.set.lampL.intensity*=.40;c.set.lampP.intensity*=1.5})},
 camera:rig([{t:141.7,pos:[-.04,1.30,2.12],target:[.01,1.24,-.2],fov:37},{t:143.6,pos:[.04,1.26,1.72],target:[.01,1.21,-.3],fov:35},{t:146.0,pos:[.14,1.20,.80],target:[-.015,1.185,-.36],fov:27},{t:148.3,pos:[.15,1.19,.60],target:[-.025,1.195,-.36],fov:20.5}],{hand:.12,flow:true}),post:{shadow:[0,1,0,3],aperture:.16,grade:{exposure:.92}},
 text:[{kind:'label',text:'Christmas 1922',t0:142.1,t1:144.8,x:.062,y:.90}]},
/* 06 the last strap; then he looks up, and the camera goes up with his eyes: a hundred miles of it */
{id:'s04_06',beats:['s04b03'],t0:148.297,t1:153.95,...DUSK,step:24,relight:{rimI:1.4,rimC:[1,.80,.74],rimD:[165,20]},
 async setup(c){calm(c);const tm=await team(c),cr=await actor(c,'crawford_parka'),m=await actor(c,'maurer'),g=await actor(c,'galle');cr.place(2.98,8.05,PI/2+YAW+.10).hat(true);stand(c,cr,m,g);restless(tm.dogs,148.3,153.6);
  const pull=t=>curve([[148.2,0],[148.75,.15],[149.0,1,'out'],[149.35,.75],[149.55,.55],[149.8,1.1,'out'],[150.3,1]],t),kx=3.42,ky=.66,kz=8.08;
  cr.grab('R',{at:t=>[kx-.02,ky+.03+.10*pull(t),kz+.09+.02*pull(t)],f:[.75,-.25,-.4],n:[.2,-.9,0],curl:.85,w:[[148,1],[150.35,1],[150.85,0]]}).grab('L',{at:t=>[kx-.05,ky+.03+.02*pull(t),kz-.10-.06*pull(t)],f:[.75,-.25,.4],n:[.2,-.9,0],curl:.85,w:[[148,1],[150.35,1],[150.85,0]]});
  const st1=c.add(makeLine(.009,0x5a3a1e,8)),st2=c.add(makeLine(.009,0x5a3a1e,8));c.after(t=>{const p=pull(t),K=V(kx+.05,ky-.01+.015*p,kz);st1.set(K,V(kx+.02,ky+.0+.10*p,kz+.10+.02*p),.02*(1-p));st2.set(K,V(kx-.01,ky+.0+.02*p,kz-.11-.06*p),.02*(1-p))});
  cr.key('sp',[[148,[.40,0,0]],[148.8,[.42,0,0]],[149.0,[.28,0,0],'out'],[149.55,[.38,0,0]],[149.8,[.24,0,0],'out'],[150.35,[.26,0,0]],[150.95,[-.02,0,0]]]).look([3.6,.5,8.1]).look([9,1.4,50],{t:150.45,blend:.5}).look([2,1.0,60],{t:152.3,blend:.9}).emotion('determined',.5).emotion('thinking',.6,{t:150.6});
  cr.lungs([[150.4,.2],[151.2,.9],[152.4,0],[153.9,.4]]).key('sh',[[151.9,[0,0]],[153.2,[-.06,-.06]],[155,[-.06,-.06]]]);
  const p=on(4.7,-1.05),q=on(2.7,1.15);m.place(p[0],p[1],YAW+.9).look(()=>tm.dogs[4].at('head')).look([8,1,60],{t:151.6,blend:.6});m.pose('idle');g.place(q[0],q[1],YAW-.9).look(()=>tm.dogs[0].at('head')).look([8,1,60],{t:151.9,blend:.6});g.pose('idle');breath(c,cr,[148.9,150.2,151.4,152.8]);breath(c,m,[149.4,151.9])},
 camera:rig([{t:148.3,pos:[4.75,1.10,5.55],target:[3.25,.98,8.6],fov:31},{t:150.2,pos:[4.75,1.14,5.45],target:[3.28,1.02,8.6],fov:31},{t:153.4,pos:[4.4,3.45,4.0],target:[4.55,1.75,14],fov:41,ease:'s'},{t:153.95,pos:[4.4,3.50,3.95],target:[4.56,1.78,14],fov:41.3,ease:'l'}],{hand:.08}),post:{shadow:[3.7,0,9.5,6]},
 text:[{kind:'label',text:'January 28, 1923',t0:148.7,t1:151.0,align:'right',x:.94,y:.12}]},
/* 08 Knight does not lean. He just holds the pole; then the cough needs it */
{id:'s04_08',beats:['s04b03'],t0:153.95,t1:156.546,...DUSK,catch:.7,face:{gain:.62},relight:{rimI:1.5,rimC:[1,.84,.74],rimD:[30,14]},
 async setup(c){const k=await actor(c,'knight_beard');k.place(...KN,.22);stand(c,k);gripPole(k,{side:'R',at:t=>[POLE[0],PY-.05*sm(155.75,156.0,t),POLE[1]],r:.035});k.elbow('R',[-.85,-.55,.05]);
  k.key('hip',[[0,[-.02,0,0]],[155.6,[-.02,0,0]],[156.0,[-.05,-.05,.03]],[157,[-.05,-.05,.03]]]).key('sp',[[0,[0,0,-.03]],[155.6,[0,0,-.03]],[156.0,[.20,0,-.05]],[157,[.15,0,-.05]]]);
  // the fist closes harder on the wood as the body lets go
  k.contact('L',{ref:'middle',shape:'fist',lean:false,at:()=>{const p=k.at('mouth');return[p.x+.03,p.y-.05,p.z+.07]},f:[-.75,.60,.10],n:[-.3,.1,-.9],w:[[155.62,0],[155.92,1],[157,1]]});k.elbow('L',[.7,-.7,.1],{w:[[155.62,0],[155.92,1]]});
  k.look([3.4,1.0,9.5]).emotion('happy',.6).emotion('worried',.55,{t:155.35,blend:.35}).emotion('sad',.5,{t:155.95,blend:.5}).look([-3.4,.7,3.2],{t:155.7,blend:.4});k.face_('squint',[[155.4,0],[155.9,.35],[156.5,.2]]);
  k.lungs([[153.9,.8],[155.0,.8],[155.6,1],[155.98,.1,'out'],[156.4,.4]]).cough(156.0,.8);k.key('hd',[[155.4,[0,0,0]],[156.0,[.12,0,-.05]],[156.6,[.10,0,-.05]]]);breath(c,k,[154.1,155.0])},
 camera:rig([{t:153.95,pos:[-3.05,1.52,4.0],target:[-4.12,1.58,1.0],fov:25},{t:156.5,pos:[-3.15,1.52,3.7],target:[-4.14,1.55,1.0],fov:23.5}],{hand:.14}),post:{shadow:[-4,1,1.0,2.4],aperture:.2}},
/* 09 new mittens, one held two-shot: he pulls the second one home, turns his hands over, says it; she tugs the cuff down over the mitten, twice, exactly as she did for Bennett */
{id:'s04_09',ok:['JUMP'],beats:['s04b04'],t0:156.546,t1:160.332,...DUSK,step:24,catch:.8,face:{gain:1},relight:{rimI:1.9,rimC:[1,.84,.74],rimD:[72,12]},
 async setup(c){calm(c);c.hide(c.set.D.log,...(c.set.D.loose||[]).filter(o=>o.position.x<3));const cr=await actor(c,'crawford_parka'),ada=await actor(c,'ada_island');cr.place(...CP).hat(true).mittens(true);ada.place(...AP);stand(c,cr,ada);c.speak(cr,'s04b04',{accents:.85});
  const u=t=>sm(156.45,156.75,t),v=t=>sm(156.95,157.3,t),w=t=>sm(158.05,158.55,t),tug=t=>bump(t,159.20,.10,.18)+.8*bump(t,159.58,.10,.2),fl=t=>.12+.75*(bump(t,157.50,.16,.18)+bump(t,157.88,.16,.18));
  // right hand (camera side): pulled on, shown, then given to her like a boy gives a button
  cr.grab('R',{at:t=>[mix(2.70,2.66,w(t)),mix(mix(1.00,1.05,v(t)),1.03-.012*tug(t),w(t)),mix(mix(8.68,8.68,v(t)),8.50-.020*tug(t),w(t))],f:t=>[-.12,mix(mix(.05,.55,v(t)),.08,w(t)),-1],n:t=>[mix(mix(-.9,-.3,v(t)),-.55,w(t)),mix(.9*v(t),-.8,w(t)),.2],curl:t=>mix(fl(t),.25,w(t)),w:[[156,1]]});
  cr.grab('L',{at:t=>[mix(2.66,2.36,v(t)),mix(mix(1.01,.99,u(t)),1.04,v(t)),mix(mix(8.84,8.77,u(t)),8.68,v(t))],f:t=>[mix(.7,.15,v(t)),mix(0,.55,v(t)),-1],n:t=>[mix(.2,.3,v(t)),mix(-.9,.9,v(t)),.2],curl:t=>v(t)<.5?.7:fl(t),w:[[156,1],[158.2,1],[158.8,0]]});
  const G=[[158.35,0],[158.90,1],[159.92,1],[160.25,.0]];grabArm(ada,cr,{side:'R',on:'R',u:.80,w:[[158.30,0],[158.82,1]]});grabArm(ada,cr,{side:'L',on:'R',u:.97,w:[[158.42,0],[158.92,1]]});for(const S of['L','R'])for(const g of ada.ct[S])g.lean=false;ada.elbow('L',[.55,-.8,-.1]).elbow('R',[-.6,-.75,-.1]);
  cr.key('sp',[[0,[.14,0,0]],[157.0,[.12,0,0]],[157.4,[.05,0,0]],[158.6,[.06,0,0]]]);
  cr.look([2.6,1.05,8.6]).look(()=>eyesOf(ada),{t:157.0,blend:.3}).look([2.66,1.02,8.6],{t:159.18,blend:.25}).look(()=>eyesOf(ada),{t:159.62,blend:.3}).emotion('happy',.6).emotion('happy',.95,{t:157.3}).emotion('worried',.45,{t:159.42,blend:.45});cr.key('hd',[[159.86,[0,0,0]],[160.04,[.13,0,0]],[160.28,[-.02,0,0]],[160.5,[0,0,0]]]);cr.lungs([[156.9,.2],[157.1,.8],[158.0,.1],[158.5,.7],[159.1,.1],[159.7,.8],[160.3,.2]]);
  ada.pose('hatInHands').look([2.66,1.03,8.6]).look(()=>eyesOf(cr),{t:157.35,blend:.3}).look([2.66,1.0,8.6],{t:158.45,blend:.3}).look(()=>eyesOf(cr),{t:159.80,blend:.3}).emotion('neutral',1).emotion('determined',.35,{t:158.5}).emotion('worried',.5,{t:159.7,blend:.45});breath(c,cr,[157.2,158.6]);breath(c,ada,[158.0,160.0],.7)},
 camera:rig([{t:156.5,pos:[4.95,1.16,8.02],target:[2.52,1.24,8.60],fov:29},{t:158.0,pos:[4.85,1.17,8.05],target:[2.52,1.24,8.58],fov:28.5},{t:160.33,pos:[4.45,1.20,8.12],target:[2.54,1.225,8.55],fov:26}],{hand:.12}),post:{shadow:[2.5,0,8.6,2.4],aperture:.2}},
/* 11 "They're off." */
{id:'s04_11',beats:['s04b05'],t0:160.332,t1:162.25,...DUSK,catch:.7,face:{gain:.55,skin:[1.18,1,.74,.95]},relight:{rimI:1.4,rimC:[1,.84,.74],rimD:[30,14]},
 async setup(c){const k=await actor(c,'knight_beard'),ada=await actor(c,'ada_island'),vic=await c.actor('vic');guard(c,k,ada,vic);c.speak(k,'s04b05');const far=[5,1.0,16];k.emotion('happy',1.0).emotion('worried',.6,{t:161.62,blend:.35});
  ada.look(far).look(()=>eyesOf(k),{t:161.75,blend:.3}).emotion('worried',.45).emotion('worried',.8,{t:161.8});vic.look(far).look(()=>eyesOf(k),{t:161.95});breath(c,k,[160.9]);breath(c,ada,[161.3],.8)},
 camera:rig([{t:160.3,pos:[-2.35,1.30,5.7],target:[-3.55,1.40,1.2],fov:32},{t:162.25,pos:[-2.4,1.31,5.5],target:[-3.57,1.38,1.2],fov:31.5}],{hand:.12}),post:{shadow:[-3.5,1,1.3,3],aperture:.15}},
/* 12 the locked frame, one: three men, five dogs */
{id:'s04_12',ok:['MUTE'],beats:['s04b05'],t0:162.25,t1:163.75,...DUSK,
 async setup(c){const tm=await team(c,{t0:140,v:1.0,lead:-12.5});const cr=await actor(c,'crawford_parka'),m=await actor(c,'maurer'),g=await actor(c,'galle'),k=await actor(c,'knight_beard'),ada=await actor(c,'ada_island'),vic=await c.actor('vic');
  walkers(c,tm,cr,-1.7,0,140,1);walkers(c,tm,m,3.4,-1.5,140,1);walkers(c,tm,g,.6,1.2,140,1);cr.hat(true);m.hood(true);g.hood(true);guard(c,k,ada,vic);ada.look([7,.5,40]);vic.look([7,.5,40]);
  c.before(t=>c.set.setTracks(trail(c,1),1e9))},
 camera:rig([{t:0,...LOCK}],{hand:0}),post:{shadow:[-1,0,8,12]},text:[{kind:'label',text:"Knight's diary, January 28, 1923",t0:162.45,t1:166,x:.062,y:.12,size:46,color:'#2b2723',shadow:'rgba(255,255,255,.45)'}]},
/* 13 same frame, later: dots */
{id:'s04_13',ok:['MUTE'],beats:['s04b05'],t0:163.75,t1:165.078,...DUSK,xfade:.75,
 async setup(c){const tm=await team(c,{t0:140,v:1.0,lead:74});const cr=await actor(c,'crawford_parka'),m=await actor(c,'maurer'),g=await actor(c,'galle'),k=await actor(c,'knight_beard'),ada=await actor(c,'ada_island'),vic=await c.actor('vic');
  walkers(c,tm,cr,-3.2,0,140,1);walkers(c,tm,m,8.4,-1.6,140,1);walkers(c,tm,g,-1.0,2.6,140,1);guard(c,k,ada,vic);ada.look([7,.5,40]);vic.look([7,.5,40]);
  c.before(t=>c.set.setTracks(trail(c,1),1e9))},
 camera:rig([{t:0,...LOCK}],{hand:0}),post:{shadow:[-1,0,8,12]},text:[{kind:'label',text:"Knight's diary, January 28, 1923",t0:162,in:.1,t1:165.0,x:.062,y:.12,size:46,color:'#2b2723',shadow:'rgba(255,255,255,.45)'}]},
/* 14 same frame, next day: nothing */
{id:'s04_14',beats:['s04b06'],t0:165.078,t1:168.6,...GALE,relight:{fog:{c:[.60,.67,.77],s:[.66,.70,.77],d:.032,h:0,start:4,max:.985}},
 async setup(c){const L=trail(c,1);c.before(t=>c.set.setTracks(L.map((q,i)=>({...q,d:(q.d??1)*(1-sm(165.4+1.5*h1(i),166.6+1.6*h1(i),t))})),1e9))},
 camera:(()=>{const r=rig([{t:0,...LOCK}],{hand:0});return t=>({...r(t),fade:[.80,.84,.90,cl(.02+.10*n1(3,t*1.7)+.86*sm(165.9,168.4,t),0,.94)]})})(),post:{shadow:[-1,0,8,12]}},
/* 15 she holds the door open for three days */
{id:'s04_15',beats:['s04b06'],t0:168.6,t1:171.3,...SICK,catch:.7,face:{gain:.75,skin:[1.14,1,.78,.9]},relight:{...BLIZ,rimI:1.5,rimC:[.78,.87,1],rimD:[20,12]},
 async setup(c){const ada=await actor(c,'ada_island');c.set.setCoats([0,0,0,0]);/* a coat in the blizzard light looked like a ghost */const gust=t=>.5+.5*n1(4,t*1.4)+.35*bump(t,169.5,.15,.5)+.5*bump(t,170.55,.15,.6),z=2.44;
  ada.place(-.10,2.16,.78);const fl=c.add(new T.PointLight(0xffffff,1.5,3,1.4));fl.color.setRGB(.70,.82,1);fl.position.set(.55,1.25,2.95);c.before(t=>{c.set.setFlap(.64-.10*gust(t),.56-.07*gust(t+3));c.set.T_.flap.wind=.5+.4*gust(t)});const e=t=>.235+.03*gust(t);
  pinchEdge(ada,{side:'L',at:t=>[e(t)+.055,1.13,z],dir:[.75,.35,.45],n:[.35,.0,1]});pinchEdge(ada,{side:'R',at:t=>[e(t)+.05,.95,z],dir:[.90,.10,.35],n:[.1,.1,1]});ada.elbow('L',[.1,-.9,-.4]).elbow('R',[-.5,-.8,-.3]);
  ada.look([-1,.9,20]).look([2.2,1.0,22],{t:169.35,blend:.5}).look([-3.4,1.0,20],{t:170.35,blend:.5}).emotion('worried',.9).emotion('afraid',.5,{t:170.4,blend:.6});ada.face_('squint',[[168,.45],[169.4,.55],[169.8,.25],[170.55,.5],[171.2,.2]]);
  ada.key('sp',[[0,[.08,0,0]]]).key('hip',[[169.35,[0,0,0]],[169.55,[.02,0,-.05]],[170.1,[0,0,0]],[170.45,[0,0,0]],[170.65,[.02,0,-.06]],[171.3,[0,0,0]]])},
 camera:(()=>{const r=rig([{t:168.6,pos:[1.42,1.10,2.16],target:[.0,1.11,2.27],fov:31},{t:171.3,pos:[1.32,1.10,2.18],target:[.0,1.12,2.28],fov:29}],{hand:.2});return t=>({...r(t),fade:[.80,.84,.90,.88*(1-sm(168.6,169.15,t))]})})(),post:{shadow:[0,1,2,2]}},
/* 16 three names, three pegs */
{id:'s04_16',beats:['s04b06'],t0:171.3,t1:173.3,...SICK,step:24,relight:{rimI:2.6,rimC:[.62,.74,1],rimD:[18,34]},async setup(c){const l=c.add(new T.PointLight(0xffffff,.55,2.4,1.5));l.color.setRGB(1,.66,.38);c.before(t=>l.position.set(-1.45,1.62,curve([[171.3,.10],[173.4,.85]],t)))},
 camera:(()=>{const K=[[171.3,.40],[171.75,.46],[172.10,.50],[172.42,.83],[172.78,.86],[173.08,1.15],[173.4,1.17]],h=rig([{t:0,pos:[0,0,0],target:[1,0,0],fov:15}],{hand:0});return t=>{const z=curve(K.map(q=>[q[0],q[1],'ss']),t);return{pos:[-.45,1.36,z+.10],target:[-1.8,1.36,z],fov:19,focus:[-1.74,1.38,z],aperture:.25}}})(),post:{shadow:[-1.7,1.4,1,1.4],grade:{exposure:1.15}}},
/* 17 she lets it fall: canvas over her face, over the lens, dark */
{id:'s04_17',beats:['s04b06'],t0:173.3,t1:175.931,...GALE,catch:.8,face:{skin:[1.12,1,.80,.95]},relight:{rimI:.7,rimC:[.85,.92,1],rimD:[25,20],fog:{c:[.52,.60,.72],s:[.55,.60,.70],d:.05,h:0,start:1.2,max:.985},grade:{exposure:.74,contrast:1.14}},
 async setup(c){const ada=await actor(c,'ada_island');const X=-5.4,Zf=-.70,F=c.set.camp.main,go=175.0;ada.place(X+.03,Zf-.16,.05).hood(true);const bk=c.add(new T.Mesh(new T.PlaneGeometry(3.7,3),new T.MeshBasicMaterial({color:new T.Color(.060,.027,.010),fog:false})));bk.position.set(X,1.3,-2.0);bk.castShadow=false;const gl=c.add(new T.PointLight(0xffffff,.9,2.6,1.5));gl.color.setRGB(1,.52,.22);gl.position.set(X+.45,.75,-1.75);const g=t=>.5+.5*n1(4,t*1.4),f=t=>EASE.in(cl((t-go)/.24));
  c.before(t=>{F.flap.L=(.50-.06*g(t))*(1-f(t));F.flap.R=(.50-.06*g(t+3))*(1-f(t));F.flap.wind=.45+.4*g(t)});const e=t=>-.145+.02*g(t);
  for(const[S,y,d]of[['R',1.03,0],['L',.86,.05]])pinchEdge(ada,{side:S,at:t=>[X+e(t)-.056,y,Zf+.004],dir:S=='R'?[-.75,.30,.55]:[-.88,.10,.45],n:S=='R'?[-.30,.05,-1]:[-.10,.05,-1],w:[[0,1],[go-.02-d,1],[go+.12-d,0]]});ada.elbow('R',[-.55,-.8,-.2]).elbow('L',[.2,-.95,.1]);
  ada.key('hip',[[174.80,[0,0,0]],[175.07,[0,-.01,-.36]],[177,[0,-.01,-.36]]]);ada.look([-3.6,1.0,20]).look([-4.6,.3,6],{t:174.35,blend:.7}).emotion('worried',.7).emotion('sad',.75,{t:173.9,blend:.9});ada.lungs([[173.2,.8],[174.2,.8],[174.95,0],[176,.1]]).stare(173.3,174.4);ada.face_('squint',[[173,.25],[174.5,.1]])},
 camera:(()=>{const r=rig([{t:173.3,pos:[-5.02,1.10,1.5],target:[-5.39,1.14,-.8],fov:22},{t:175.0,pos:[-5.08,1.10,1.25],target:[-5.39,1.15,-.8],fov:20}],{hand:.35});return t=>({...r(t),fade:[.004,.005,.01,.98*sm(175.13,175.42,t)]})})(),post:{shadow:[-5.4,1,-.6,3]}},
];
// beach_camp and tent share one camp: after a tent shot its lantern lights and kettle steam stay switched on in the exterior. Put them out, so that a shot looks the same whatever was drawn before it.
for(const s of shots)if(s.set=='beach_camp'){const f=s.setup;s.setup=async c=>{const k=c.set.camp,m=k.main;for(const T_ of[k.main,k.second])for(const o of T_.g.children)if(o.isLight&&o!==T_.spot&&o!==T_.pt)c.hide(o);for(const o of k.g.children)if(o.isMesh&&o.material?.isShaderMaterial&&!k.smoke.includes(o))c.hide(o);return f(c)}}
