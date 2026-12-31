// Scene 10, the mirror of scene 4. Gold evening. The boat runs right (starboard camera); England is ahead = RIGHT. She goes over to PORT (away from / towards nothing: the horizon tells it).
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,POSES,F,GOLD,on,roger,L_DOOR,crowd,noglass,standX}from'./kit_d.js';
import{hullMen}from'./kit_a.js';
const RG={set:'yacht',state:'ramsgate'},T0=392.258,T1=427.22;
const eye=a=>()=>eyesOf(a),post_=[-1.12,1.42,.52];
const L=[];const S_=(n,b,a,z,o)=>L.push({id:'s10_'+n,beats:b.map(x=>'s10b'+x),t0:a==T0?a:F(a),t1:z==T1?z:F(z),...RG,...o,relight:o.set?o.relight:GOLD(o.light)});
function rigB(K,o={}){const R=rig(K,o);return(t,c)=>{if(o.cut)c.set.cut(...o.cut);return c.set.cam(R(t),o.lean??1)}}
/** her roll through the scene, degrees, + = port side down. One curve for all shots */
export const ROLL=t=>curve([[402.6,0],[403.9,6],[405.0,17,'in'],[406.2,21],[407.6,24],[409.4,29],[411.0,34],[415.0,34],[417.6,35],[419.5,36],[421.6,35],[423.2,34],[425.3,3,'ss'],[426.1,-5],[427.2,0]],t)+.7*Math.sin(t*2.1)*(t>404&&t<423?1:.4);
const sail=(c,o={})=>{const S=c.set;c.before(t=>{S.setRoll(ROLL(o.at??t)+(o.add||0));S.setHeave(-.012*Math.max(0,ROLL(o.at??t)-8)*(o.sink??1));S.setHeading((o.head||0));S.setBob(o.bob??.5);S.setShore((o.shore??62)-(t-392)*.35);S.setWash(o.wash??1)})};
/** soldiers who get up at their own moment t0+..: sit or lie -> crouch -> stand, waving */
const rising=(k,t0,sp,o={})=>k.members.forEach(m=>{const p=m.pl,ti=t0+sp*m.h(1);if(m.h(9)<(o.stay??0))return;const face=o.face??0;m.setPose(p.pose,{...p.opts});m.pose('sitDeck',{t:ti-.10,blend:.30});m.pose('idle',{t:ti+.22,blend:.42});if(m.h(2)<.6)m.pose(m.h(3)<.5?'wave':'raiseR',{t:ti+.75,blend:.3,side:m.h(4)<.5?'L':'R',big:1});m.path([{t:ti-1,x:p.x,z:p.z,yaw:p.yaw},{t:ti+.25,x:p.x,z:p.z,yaw:p.yaw},{t:ti+.75,x:p.y>.2?p.x*.97:standX(p.x,p.z),z:p.z,yaw:face+.5*(m.h(5)-.5)}])});
/** standing men thrown by the heel; lean against it. */
const standing=(k,o={})=>k.members.forEach(m=>{const p=m.pl;m.place(standX(p.x*.97,p.z),p.z,(o.face??0)+.9*(m.h(5)-.5));m.setPose('balance',{lean:t=>(o.lean??-.55)+.25*Math.sin(t*2.2+m.h(1)*6),hands:'free',crouch:.45+.4*m.h(2),wob:1})});
const shoreAt=(c,dy=9,x=4,z=70)=>()=>[x,dy,z];

/* 01 then, England */
S_('01',['01'],T0,395.00,{step:24,light:{rimI:.7},cast:[],
 async setup(c){const S=c.set;sail(c,{shore:60});const k=await crowd(c,{n:46,seed:2,mood:['sad','worried','neutral']});k.members.forEach(m=>{if(m.pl.pose=='sitDeck')m.look(shoreAt(c),{t:393+2*m.h(3)})})},
 camera:rig([{t:392.2,pos:[-5.2,3.1,-15.5],target:[1.6,3.1,10],fov:38},{t:395,pos:[-4.6,2.7,-14.0],target:[1.8,3.2,10],fov:37}],{hand:.08})});

/* 02 faces lift, one by one, helmets tip back into the gold */
S_('02',['01'],395.00,397.60,{light:{rimI:1.5,rimD:[-60,14]},face:{fill:.2},cast:['soldier1'],
 async setup(c){const S=c.set;sail(c);const s=await on(c,'soldier1',[-.62,-1.05,.12,.5]);s.setPose('sitDeck',{hands:'knees',bend:t=>.95-.95*EASE.s(cl((t-396.2)/.8))});s.look(null).look(shoreAt(c,8,-3),{t:396.35,blend:.3,blink:false});s.emotion('sad',.7).emotion('surprised',.55,{t:396.7,blend:.4});s.eyes(.85).eyes(0,{t:396.3,blend:.35});
  const k=await crowd(c,{idx:[17,18,14,44,45,12,47,49,50,19],ids:['soldier2','soldier3','soldier4'],seed:9,mood:['neutral','relieved','surprised'],amt:.7,hat:()=>true});k.members.forEach((m,i)=>{const p=m.pl;const x=i<2?[[.02,-1.55,0,.5],[.62,-1.0,-.1,.5]][i]:[p.x,p.z,p.yaw,p.y];if(i<2)m._rideH.position.y=x[3];m.place(x[0],x[1],x[2]);const ti=[395.4,395.95][i]??395.3+1.6*m.h(2);m.setPose('sitDeck',{bend:t=>.95*(1-sm(ti,ti+.7,t)),hands:'knees'});m.look(null).look(shoreAt(c,8,-3),{t:ti+.1,blend:.35})})},
 camera:rigB([{t:395,pos:[-.95,1.18,.32],target:[-.02,1.02,-1.40],fov:42},{t:397.6,pos:[-1.02,1.16,.28],target:[-.28,1.14,-1.30],fov:37}],{hand:.15,cut:['back','front','port','star','roof','inside'],lean:.8})});

/* 03 the very young one: his whole face opens; he is already getting up */
S_('03',['01'],397.60,400.04,{light:{rimI:1.5,rimD:[-50,12]},face:{fill:.2},cast:['soldier1'],step:24,
 async setup(c){const S=c.set;sail(c);const s=await on(c,'soldier1',[-.62,-1.05,.12,.5]);s.setPose('sitDeck',{hands:'knees',bend:0});s.pose('idle',{t:399.45,blend:.7});s.look(shoreAt(c,8,-3),{blink:false});s.emotion('surprised',.55).emotion('happy',1.3,{t:398.1,blend:.6});s.face_('browSad',[[398.2,0],[398.9,.45],[400.2,.3]]);s.face_('jaw',[[398.4,0],[398.9,.22],[400,.25]]);s.lungs([[397.8,.1],[398.4,1],[399.2,.2],[399.8,1]]);s.cry(.25,{t:398.6});s.stare(397.6,398.6);
  const k=await crowd(c,{idx:[14,44,45,12,47,19],seed:9,mood:['happy','relieved']});k.members.forEach(m=>m.look(shoreAt(c,8,-3)))},
 camera:(t,c)=>{const S=c.set;S.cut('back','front','port','star','roof','inside');const u=EASE.s(cl((t-399.38)/.75));return S.cam({pos:[-.98,1.18+.45*u,mix(.10,-.06,sm(397.6,399.5,t))],target:[-.60,1.18+.80*u,-.98],fov:29},.8)}});

/* 04 they stand up */
S_('04',['02'],400.04,402.10,{step:24,light:{rimI:1.0,rimD:[-60,16]},cast:[],
 async setup(c){const S=c.set;sail(c);const k=await crowd(c,{n:54,seed:2,mood:['happy','happy','relieved'],amt:1.2,skip:[14,16,44]});rising(k,400.25,1.25,{stay:.1});k.members.forEach(m=>m.look(shoreAt(c)))},
 camera:rig([{t:400,pos:[-6.4,2.2,-12.6],target:[.3,1.35,-2.5],fov:40},{t:402.1,pos:[-6.0,2.4,-11.6],target:[.4,1.55,-2.2],fov:40}],{hand:.15})});

/* 05 helmets in the air: joy, faces, everybody to the rail on the town side */
S_('05',['02'],402.10,403.85,{light:{rimI:1.8,rimD:[15,12]},face:{fill:.25},cast:['soldier1'],
 async setup(c){const S=c.set;sail(c);const s=await on(c,'soldier1',[.25,-5.85,.25],{hat:false});s.setPose('wave',{side:'R',big:1});s.look(shoreAt(c,9,10,60),{blink:false}).emotion('happy',1.5);s.face_('jaw',[[402,.3],[402.6,.55],[403.2,.25],[403.9,.5]]);
  const k=await crowd(c,{idx:[23,24,25,28,29,30,31,32,33,51,52,34,35],seed:12,mood:['happy'],amt:1.4});k.members.forEach((m,i)=>{const p=m.pl;const x=p.x+.25*(m.h(1)-.2);m.place(Math.min(1.45,x*.95+.12),p.z+(i==1||i==2?.25:0),.35+.5*(m.h(5)-.5));m.setPose(m.h(2)<.55?'wave':'raiseR',{side:m.h(3)<.5?'L':'R',big:1});m.look(shoreAt(c,9,10,60))})},
 camera:rigB([{t:402.1,pos:[1.15,1.55,-3.75],target:[.42,1.50,-6.0],fov:45},{t:403.85,pos:[1.05,1.50,-3.85],target:[.42,1.50,-6.0],fov:43}],{hand:.55,lean:.45})});

/* 06 two mugs start to walk on the coach roof */
S_('06',['03'],403.85,405.15,{step:24,light:{rimI:.7},cast:[],
 async setup(c){const S=c.set;sail(c);const cups=[0,1,2].map(i=>{const m=c.prop('tin_cup');S.ride(m);const b=new T.Box3().setFromObject(m);m.userData.y=-b.min.y;return m});
  c.before(t=>{cups.forEach((m,i)=>{const T_=404.05+[.0,.28,.12][i],u=Math.max(0,t-T_),x=[-.52,-.18,-.75][i]+1.9*u*u+.12*u,z=[-2.55,-2.95,-2.15][i]+.10*u,e=Math.max(0,x-1.06);m.visible=x<2.6;m.position.set(x,.50-e*1.1-(e>0?.0:0)+.06,z);m.rotation.set(0,i+u*2,-(e>0?1.4:.0)-.02*Math.sin(t*40)*(u>0),'YXZ')});});
  c.cups=cups;const k=await crowd(c,{idx:[17,18,12,45,47,13],seed:12,mood:['happy']});k.members.forEach((m,i)=>{m.place(m.pl.x,m.pl.z,i%2?.5:-.3);m.setPose('balance',{lean:t=>-.05*Math.max(0,ROLL(t)),crouch:.3})})},
 camera:rigB([{t:403.85,pos:[-1.12,.86,-3.55],target:[-.20,.50,-2.45],fov:36},{t:405.15,pos:[-1.05,.86,-3.55],target:[.45,.42,-2.45],fov:36}],{hand:.25,lean:.8})});

/* 07 his shoes feel it before he knows it */
S_('07',['03'],405.15,406.10,{light:{rimI:.9},cast:[],
 async setup(c){const S=c.set;sail(c);const l=await on(c,'light40',[-1.36,-.55,.1]);l.pose('balance',{lean:t=>.03*ROLL(t),hands:'down',crouch:t=>.1+.6*sm(405.3,405.9,t),wob:.3});c.l=l;const k=await crowd(c,{idx:[14,48,15],seed:5});k.members.forEach(m=>{m.place(-1.36,m.pl.z-.2,.4);m.setPose('balance',{lean:-.6,hands:'down'})})},
 camera:rigB([{t:405.1,pos:[-1.62,.20,.62],target:[-1.36,.16,-.62],fov:33},{t:406.1,pos:[-1.62,.20,.52],target:[-1.36,.18,-.62],fov:32}],{hand:.2,lean:.9})});

/* 08 the smile goes out: the same roll */
S_('08',['03'],406.10,407.45,{step:24,light:{rimI:1.5,rimD:[-60,12]},face:{fill:.2},cast:['light40'],
 async setup(c){const S=c.set;sail(c);const l=await on(c,'light40',[-1.42,.98,.15]);l.pose('balance',{lean:t=>.018*ROLL(t),hands:'down',crouch:.2,wob:.2});l.look(shoreAt(c,6,-4)).look(()=>S.toWorld([-1.4,.55,3.2]),{t:406.35,blend:.22,blink:false}).look(()=>S.toWorld([2.4,.9,1.4]),{t:407.0,blend:.22,blink:false});l.emotion('happy',.5).emotion('worried',.8,{t:406.35,blend:.3}).emotion('afraid',.8,{t:406.95,blend:.25});l.stare(406.1,407.5);l.lungs([[406.2,.1],[406.7,1],[407.5,1]]);const k=await crowd(c,{idx:[15,48,14,44],seed:5,mood:['happy']});k.members.forEach(m=>{m.place(-1.4,m.pl.z-.5,.4);m.setPose('wave',{side:'L'})})},
 camera:rigB([{t:406.1,pos:[-1.86,1.55,2.12],target:[-1.40,1.55,.95],fov:29},{t:407.45,pos:[-1.80,1.56,1.95],target:[-1.40,1.57,.95],fov:26}],{hand:.2,lean:.85})});

/* 09 a hundred and thirty people on one side of a small boat */
S_('09',['04'],407.45,409.40,{step:24,light:{rimI:1.1,rimD:[25,12]},cast:[],
 async setup(c){const S=c.set;sail(c,{sink:1.3,head:-6});const k=await crowd(c,{n:54,seed:2,mood:['surprised','afraid'],amt:1.2,skip:[14,16,44,15,48,36,37,38]});standing(k);k.members.forEach(m=>{m.place(standX(mix(m.pl.x,1.35,.35),m.pl.z),m.pl.z,.2+.8*(m.h(5)-.5))})},
 camera:rig([{t:407.4,pos:[8.8,.75,16.5],target:[.4,1.05,0],fov:37},{t:409.4,pos:[8.2,.55,15.2],target:[.5,.95,0],fov:36}],{hand:.3})});

/* 10 water comes along the low rail and over the deck */
S_('10',['04'],409.40,411.10,{step:24,light:{rimI:1.2,rimD:[170,14]},cast:['soldier1'],
 async setup(c){const S=c.set;sail(c,{sink:.8});const s=await on(c,'soldier1',[.42,-6.20,2.75],{hat:false});s.setPose('balance',{lean:t=>.5,crouch:1,wob:1});s.look(()=>S.toWorld([2.0,-.2,-7.4]),{blink:false}).look(()=>S.toWorld([.3,1.3,-8.2]),{t:410.3,blend:.2});s.emotion('afraid',1.4).face_('jaw',[[409.3,.2],[410,.4],[411,.3]]);const k=await crowd(c,{idx:[18,19,21,22,12,13,44,49,14,15,34],seed:2,mood:['afraid','surprised'],amt:1.2});standing(k,{face:0,lean:-.8});k.members.forEach(m=>{const q=m.pl;if(q.y<.2)m.place(Math.max(-1.1,Math.min(1.05,q.x)),q.z,.6*(m.h(5)-.5))});k.members.forEach(m=>m.look(()=>S.toWorld([2.4,-.3,m.pl.z])))},
 camera:rigB([{t:409.4,pos:[.05,1.35,-8.35],target:[.72,.80,-4.5],fov:46},{t:411.1,pos:[.10,1.30,-8.2],target:[.74,.76,-4.5],fov:45}],{hand:.45,lean:1})});

/* 11-12c 1912, from BEHIND the men as in s04 (their left = left of the picture): upright on "upright"; back to 1940, his face; then all the backs go left on "left" */
S_('11',['05'],411.10,412.55,{set:'nightsea',state:'starlight',step:24,cast:[],relight:{rimI:2.7,rimC:[.62,.76,1],rimD:[172,18],grade:{exposure:1.6,contrast:1.05}},catch:.6,
 async setup(c){const S=c.set,lean=t=>mix(.95,0,EASE.s(cl((t-411.55)/.60)));c.before(t=>{S.setRoll(mix(.20,.02,EASE.s(cl((t-411.5)/.9))));S.draught(.5);S.swell(.5)});const l=await c.actor('light12');S.board(l,'officer');l.pose('balance',{lean:t=>-lean(t+.06),hands:'down',crouch:.25,wob:.3});l.look(()=>S.world([.2,1.4,-1]),{blink:false}).emotion('determined',1.0);
  await hullMen(c,['crew2','crew3','crew4'],Array.from({length:18},(_,i)=>i+1),{lean:t=>lean(t+.12),lifebelt:i=>i%4==1})},
 camera:rig([{t:411.10,pos:[1.35,2.42,-2.75],target:[-0.297,1.20,2.3],fov:35},{t:412.55,pos:[1.282,2.40,-2.6],target:[-0.297,1.20,2.3],fov:34}],{hand:.05})});

S_('12',['05'],412.55,413.62,{step:24,light:{rimI:1.5,rimD:[-60,12]},face:{fill:.2},cast:['light40'],
 async setup(c){const S=c.set;sail(c);const l=await on(c,'light40',[-1.42,.98,.15]);l.pose('balance',{lean:.55,hands:'down',crouch:.3,wob:.3});l.grab('R',{at:()=>S.toWorld([-1.80,.86,1.35]),f:[0,0,1],n:[0,-1,0],curl:.8,w:[[0,1]]});const r=await roger(c);r.look(()=>S.toWorld([-1.2,1.5,.9]));l.look(()=>S.toWorld([-2.0,.9,6]),{blink:false}).look(eye(r),{t:413.42,blend:.16,blink:false});l.emotion('afraid',.7).emotion('determined',1.0,{t:413.0,blend:.4});l.stare(412.5,413.7);l.lungs([[412.5,1],[413.0,.6],[413.6,1]])},
 camera:rigB([{t:412.55,pos:[-1.84,1.56,2.02],target:[-1.40,1.56,.95],fov:27},{t:413.62,pos:[-1.78,1.56,1.85],target:[-1.38,1.57,.95],fov:24}],{hand:.2,lean:1})});

S_('12c',['05'],413.62,F(414.926),{set:'nightsea',state:'starlight',step:24,cast:[],relight:{rimI:2.7,rimC:[.62,.76,1],rimD:[172,18],grade:{exposure:1.6,contrast:1.05}},catch:.6,
 async setup(c){const S=c.set,lean=t=>.50-1.75*EASE.s(cl((t-414.08)/.42));c.before(t=>{S.setRoll(-.02-.15*sm(413.6,414.3,t)+.10*sm(414.4,414.95,t));S.draught(.5);S.swell(.5)});const l=await c.actor('light12');S.board(l,'officer');l.pose('balance',{lean:t=>-lean(t+.06),hands:'down',crouch:.25,wob:.3});l.look(()=>S.world([.2,1.4,-1]),{blink:false}).emotion('determined',1.0);l.grab('R',{at:t=>S.world([.35+.42*sm(413.85,414.25,t),mix(1.05,1.42,sm(413.85,414.25,t)),3.45]),f:[1,.12,-.12],n:[0,-1,0],curl:.12,w:[[413.6,0],[414.0,1]]});
  await hullMen(c,['crew2','crew3','crew4'],Array.from({length:18},(_,i)=>i+1),{lean,lifebelt:i=>i%4==1,pose:(m,n,r)=>m.setPose('balance',{lean:t=>lean(t-.07*r(3)),hands:n>2?'front':'free',dist:.49,crouch:.25+.3*r(7),wob:.5})})},
 camera:rig([{t:413.62,pos:[-1.35,2.42,-2.75],target:[0.297,1.20,2.3],fov:35},{t:F(414.926),pos:[-1.282,2.40,-2.6],target:[0.297,1.20,2.3],fov:34}],{hand:.05})});

/* 13 get DOWN */
S_('13',['06'],F(414.926),416.72,{light:{rimI:1.8,rimD:[-120,12]},face:{fill:.3},cast:['roger'],
 async setup(c){const S=c.set;sail(c);const r=await on(c,'roger',[-1.40,.90,PI],{hat:false});r.pose('balance',{lean:-.35,hands:'down',crouch:.3,wob:.4});r.grab('R',{at:()=>S.toWorld([-1.14,1.40,.52]),f:[.1,1,0],n:[0,0,1],curl:.6,w:[[0,1]]});r.look(()=>S.toWorld([-.4,.9,-5.5]),{blink:false});r.emotion('angry',.9).emotion('determined',1.2,{t:415.9});c.speak(r,'s10b06',{accents:1.6,mouth:1.45});r.face_('jaw',[[415.05,0],[415.35,.35],[415.7,.05],[416.3,.4],[416.7,.1]]);r.stare(414.9,416.8);r.key('sp',[[414.9,[-.05,0,0]],[415.35,[.22,0,0]],[415.9,[.05,0,0]],[416.35,[.24,0,0]],[417,[.15,0,0]]])},
 camera:rigB([{t:414.9,pos:[-1.86,1.44,-.72],target:[-1.40,1.50,.82],fov:34},{t:416.7,pos:[-1.84,1.42,-.52],target:[-1.40,1.50,.82],fov:32}],{hand:.55,lean:.8,shakes:[{t:415.34,a:.25},{t:416.31,a:.25}]})});

/* 14 they drop, all of them */
S_('14',['06','07'],416.72,419.35,{step:24,light:{rimI:.9},cast:[],
 async setup(c){const S=c.set;sail(c,{sink:1.4});const k=await crowd(c,{n:54,seed:2,mood:['afraid','surprised'],amt:1.2,hat:i=>h1(i*3.3+1)<.85});standing(k,{face:PI});k.members.forEach(m=>{const p=m.pl,ti=416.78+1.05*m.h(6);const x=p.y>.2?p.x*.97:standX(p.x,p.z);m.path([{t:416,x,z:p.z,yaw:p.yaw}]);m.pose('sitDeck',{hands:'helmet',t:ti,blend:.26});m.pose(p.pose,{...p.opts,hands:'helmet',bend:.9,raise:0,t:ti+.24,blend:.30})})},
 camera:rigB([{t:416.7,pos:[-.75,2.35,-9.9],target:[.15,.55,-2.2],fov:47},{t:419.35,pos:[-.75,1.85,-9.4],target:[.20,.40,-2.2],fov:45}],{hand:.4,lean:1,shakes:[{t:417.2,a:.3},{t:417.8,a:.25}]})});

/* 15 she hangs there: from outside, on her side, nothing moves */
S_('15',['07'],419.35,421.20,{step:24,light:{rimI:1.1,rimD:[25,12]},cast:[],
 async setup(c){const S=c.set;sail(c,{sink:1.4,head:-6,bob:.15,wash:.35});const k=await crowd(c,{n:54,skip:[11,12,13,33,36,37,38,44,45,46,50],seed:2,mood:['afraid'],amt:1.2});k.members.forEach(m=>m.setPose(m.pl.pose,{...m.pl.opts,hands:'helmet',bend:.9,raise:0}));await roger(c);const l=await on(c,'light40',[-1.42,.98,.15]);l.pose('balance',{lean:.7,hands:'down',crouch:.3,wob:.2})},
 camera:rig([{t:419.3,pos:[7.6,.35,15.0],target:[.5,.75,.4],fov:36},{t:421.2,pos:[7.3,.30,14.4],target:[.5,.75,.4],fov:35}],{hand:.05})});

/* 16 nobody breathes */
S_('16',['07'],421.20,F(423.018),{step:24,light:{rimI:.9,rimD:[-140,14]},cast:['gerald'],
 async setup(c){const S=c.set;sail(c,{sink:1.3,bob:.15,wash:.35});const g=await on(c,'gerald',[-.55,-6.02,PI+.10]);g.setPose('lieDeck',{raise:.10,knees:.7,hands:'chest'});g.look(()=>S.toWorld([1.95,.3,-6.4]),{blink:false}).look(()=>S.toWorld([-1.4,1.6,-7.4]),{t:422.2,blend:.25,blink:false});g.emotion('afraid',1.1);g.holdBreath(421,423.4);g.stare(421,423.1);const k=await crowd(c,{idx:[26,27,28,30,31,32,33,35,36,51,20],seed:8,mood:['afraid']});k.members.forEach((m,i)=>{if(m.pl.pose=='sitDeck')m.setPose('sitDeck',{hands:'helmet',bend:.8});else m.look(()=>S.toWorld([.3,3,-7]))})},
 camera:rigB([{t:421.2,pos:[-1.42,.74,-6.55],target:[-.25,.32,-5.45],fov:34},{t:423,pos:[-1.36,.74,-6.40],target:[-.32,.36,-5.40],fov:26}],{hand:.06,lean:1})});

/* 17 and slowly she comes back */
S_('17',['08'],F(423.018),425.45,{step:24,light:{rimI:.9,rimD:[-60,12]},cast:[],
 async setup(c){const S=c.set;sail(c,{sink:1.4});const k=await crowd(c,{n:54,seed:2,mood:['afraid','worried'],amt:1});k.members.forEach(m=>{const p=m.pl;m.setPose(p.pose,{...p.opts,hands:'helmet',bend:.9,raise:0});m.pose(p.pose,{...p.opts,bend:.2,raise:.2,t:424.4+1.2*m.h(3),blend:.7})})},
 camera:rigB([{t:423,pos:[-1.35,2.0,-10.6],target:[.10,1.15,0],fov:42},{t:425.45,pos:[-1.35,2.0,-10.6],target:[.10,1.25,0],fov:42}],{hand:.08,lean:1})});

/* 18 he breathes out exactly as in 1912 */
S_('18',['08'],425.45,T1,{step:24,light:{rimI:1.5,rimD:[-60,12]},face:{fill:.2},cast:['light40'],
 async setup(c){const S=c.set;sail(c);const l=await on(c,'light40',[-1.42,.98,.15]);l.pose('balance',{lean:t=>.02*ROLL(t),hands:'down',crouch:.15,wob:.15});l.look(()=>S.toWorld([-2.1,1.2,6]),{blink:false}).look(()=>S.toWorld([-1.5,1.75,8]),{t:426.55,blend:.4});l.emotion('determined',.7).emotion('relieved',.9,{t:425.75,blend:.6});l.lungs([[425.4,1.2],[425.65,1.25],[426.7,-.2],[427.2,0]]);l.face_('OO',[[425.6,0],[425.85,.4],[426.6,.25],[426.9,0]]);l.eyes(0).eyes(.9,{t:425.95,blend:.35}).eyes(0,{t:426.65,blend:.35});l.stare(425.4,425.9)},
 camera:rigB([{t:425.4,pos:[-1.80,1.56,1.95],target:[-1.40,1.56,.95],fov:26},{t:427.2,pos:[-1.80,1.56,2.02],target:[-1.40,1.55,.95],fov:27}],{hand:.12,lean:.9})});
export const shots=L;
