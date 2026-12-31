// Scene 4, the upturned hull. The heart of the film.
// GEOGRAPHY: bow = +z = towards the lens in every order shot. The men's RIGHT = starboard = -x = SCREEN LEFT when we see their faces.
// ROLL and LEAN below are the one clock of the scene: hull, water at the plank edge, thirty bodies. All shots read them.
import{T,V,rig,LENS,orb,off,curve,EASE,bump,sm,mix,cl,h1,n1,PI,eyesOf,plume}from'./core.js';
import{makeCrowd}from'../chars/crowd.js';import{makeWhistle}from'../chars/props_l.js';
import{handOnShoulder}from'../chars/char.js';
const NIGHT={set:'nightsea',state:'starlight'},DAWN={set:'nightsea',state:'dawn'};
/* ---- light: cool rim from behind (the state's key) plus a soft face light from the camera side ---- */
const FACE=(az=20,I=2.0,el=16,c=[.80,.88,1])=>({rimI:I,rimC:c,rimD:[az,el]});
const SKIN={fill:.045,col:[1,.90,.80],skin:[1.10,1,.86,.35]};
/* ---- the clock ---- */
/** hull angle, radians, + = port side down = screen right from the front */
const ROLL=t=>curve([[138.6,0],[140.4,-.045],[142.2,.05],[144.2,-.02],[146.6,.0],[147.85,.20,'ss'],[148.9,.235,'s'],[149.55,.235,'l'],[150.95,0,'s'],[152.45,-.045],[153.45,0],[153.75,0],[154.85,-.20,'ss'],[155.9,-.235,'s'],[156.55,-.235,'l'],[157.85,0,'s'],[158.6,.02],[160.2,.10],[161.6,0],[163.2,-.10],[164.6,0],[166.4,.03],[168.4,0],[170.2,.075],[171.5,.01]],t);
/** the men, -1 left .. +1 to their own right. First they are carried along with the hull, then the order turns them against it */
const LEAN=t=>curve([[138.6,0],[140.4,.25],[142.2,-.3],[144.2,0],[146.6,0],[147.9,-.10],[149.28,-.10],[149.85,1.15,'s'],[150.1,1.10],[152.35,1.05],[153.15,0,'a'],[153.75,0],[154.9,.10],[156.28,.10],[156.85,-1.15,'s'],[157.1,-1.10],[158.1,-.95],[158.75,0],[159.2,0],[160.25,-.2],[161.0,.85,'s'],[161.9,.5],[162.4,0],[163.2,.2],[164.1,-.85,'s'],[165,-.3],[165.6,0],[169.9,0],[170.3,-.12],[170.95,.8,'s'],[171.6,.7]],t);
/* ---- people ---- */
const CROWD={};let CN=0;
const MO=['worried','afraid','determined','worried','sad'];
/** n men on the hull as a crowd. The members are kept and wiped between shots, so that no picture depends on what was drawn before.
 spots(i) -> {x,z,yaw,pose,o,look,hide}; positions are metres of the hull */
async function men(c,n,spots,o={}){const key=n+(o.dawn?'d':'')+(o.ids||''),S=c.set;const k=CROWD[key]??=await makeCrowd(o.ids||['crew3','crew4','crew2','crew1'],n,{base:'../chars/out/',seed:5,mood:i=>MO[i%5],moodAmt:.85,hat:i=>i%7==3,lifebelt:i=>i%5!=1&&i%5!=4,tint:.14,sizes:.035,eyes:o.dawn?.28:.10,shadow:'light'});
 S.crowd_=1;for(const m of k.members)wet(m.group);const L=[];k.each((m,i,h)=>{m.tr.pose.length=1;m.tr.look.length=1;m.tr.emo.length=1;m.vis.length=0;m.shp=m.ct=m.el=m.fg=undefined;m._as=null;const p=spots(i,h);m.group.visible=!!p;if(!p)return;S.board(m,[p.x,S.deckY(p.x,p.z)+(p.y||0),p.z,p.yaw||0]);if(p.path)m.path(p.path);c.added.push(m.group.parent);
  for(const[q,a]of p.poses||[[p.pose||'balance',p.o||{}]])m.pose(q,a);for(const[at,a]of p.looks||[])m.look(at,a);L.push(m)});
 c.after(t=>{for(const m of L)m.update(t)});return L}
const ROWS=14,DZ=.49,Z0=2.86;
/** place q of the line: pairs from the bow aft. odd q = starboard (their right) */
const spot=q=>{const r=q>>1,z=Z0-r*DZ+(h1(q*2.3)-.5)*.04,s=q%2?-1:1;return{x:s*Math.min(.40,.62*Math.pow(Math.max(1-Math.pow(Math.abs(z)/4.2,3.2),0),.55)*1.225*.86)+(h1(q*1.7)-.5)*.05,z,r}};
const lag=(q,k=.013)=>t=>t>171.47?.10*n1(q,t*.4):LEAN(t-k*(q>>1)-.09*h1(q*3.3))*(.88+.24*h1(q*5.9));
/** the ordered line, all facing the bow. free: these places keep their arms free (nobody in front) */
const line=(from=0,o={})=>(i,h)=>{const q=i+from,p=spot(q);if(o.gap?.includes(q)||q>27)return null;return{...p,yaw:(h(1)-.5)*.10,o:{lean:o.lean?(t=>o.lean(t,q)):lag(q),hands:o.free?.includes(q)||q<2?'free':'front',dist:DZ,crouch:.15+.4*h(2),wob:.6},looks:o.looks?.(q,h)||[[t=>{const w=c_(p,q);return w}]]}};
const c_=(p,q)=>[p.x*2+(h1(q)-.5)*3,1.35+.5*h1(q+4),12];
/** before the order: everybody for himself. Low, turned every way, holding on to one another */
const huddle=(from=0,o={})=>(i,h)=>{const q=i+from,p=spot(q);if(q>27)return null;const low=h(6)<.62;const y=(h(1)-.5)*2.3;const poses=low?[['crouch',{}]]:[['balance',{lean:t=>.5*n1(q,t*.35)+LEAN(t),hands:h(3)>.5?'front':'down',dist:.45,crouch:.8,wob:1}]];
  if(o.up){const u=o.up+.55*h(7)+.02*q;poses.push(['balance',{lean:lag(q),hands:q<2?'free':'front',dist:DZ,crouch:.3,wob:.7,t:u,blend:.9}])}
  return{...p,yaw:y,path:o.up?[{t:0,x:p.x,z:p.z,yaw:y},{t:o.turn+.3*h(8),x:p.x,z:p.z,yaw:y},{t:o.turn+.75+.3*h(8),x:p.x,z:p.z,yaw:(h(1)-.5)*.1}]:null,poses,looks:[[()=>[p.x+3*Math.sin(y),low?.6:1.5,p.z+3*Math.cos(y)],{}],...(o.see?[[o.see.at,{t:o.see.t+.5*h(5),blend:.4}]]:[]),...(o.up?[[c_(p,q),{t:o.turn+.2,blend:.4}]]:[])]}};
const on=(c,a,x,z,yaw=0,y=0)=>{c.set.board(a,[x,c.set.deckY(x,z)+y,z,yaw]);return a};
let LOW=0;/** the lifeboat is loaded: 20 cm deeper than the set draws it (this bundle only) */
const low=S=>{if(LOW)return;LOW=1;const f=S.apply.bind(S);S.apply=(t,s)=>{f(t,s);for(const R of[S.rescueBoat,S.farBoat]){R.position.y-=.20;R.updateMatrixWorld(true)}}};
const ride=(c,o={})=>{low(c.set);c.before(()=>{for(const k in c.actors)wet(c.actors[k].group)});c.set.crowd_=1;c.before(t=>{const S=c.set;if(o.cr!=null)S.crowd_=o.cr;S.setRoll(o.roll?o.roll(t):ROLL(t),.012*Math.sin(t*.7));S.draught(o.dr?typeof o.dr=='function'?o.dr(t):o.dr:.38);S.swell(o.sw?o.sw(t):.10);S.rescue(o.res?o.res(t):0)})};
/** breath in the cold: small, never over the face */
const breath=(c,a,T_,k=1)=>{const p=c.add(plume(12,{size:.05,grow:.30,rise:.10,life:1.3,wind:[.10,0,.10],spread:.035,a:.30,seed:a.seed||3}));c.after(t=>{const f=V(0,0,1).applyQuaternion(a.B.head.getWorldQuaternion(new T.Quaternion()));p.position.copy(a.at('mouth')).addScaledVector(f,.05).y-=.03;const q_=V(...c.shot.camera(t,c).pos).sub(p.position).normalize().dot(f);let v=0;for(const q of T_)v=Math.max(v,bump(t,q+.22,.22,.8));p.set(t,[.55,.66,.95],.05*k*v*(1-.85*sm(.2,.85,q_)))})};
/** everybody has been in the sea: dark shining hair, heavy damp cloth. Applied to actors (from ride) and crowd (at creation) */
const wet=g=>g.traverse(m=>{const M=m.isMesh&&m.material;if(!M||!M.color||M.userData.wet)return;if(m.name=='hair'){M.userData.wet=1;M.roughness=.34;M.color.multiplyScalar(.72)}else if(m.name=='cloth'){M.userData.wet=1;M.roughness=.62;M.color.multiplyScalar(.80)}});
const LT=async(c,u=0)=>{const a=await c.actor('light12');a.lifebelt(true);return a};
const LX=0,LZ=3.36;// his place: first man of the line
const whistle=()=>{const w=makeWhistle();w.scale.setScalar(1.6);w.traverse(m=>{if(m.isMesh&&m.material.metalness>.5){m.material.color.setRGB(1,.74,.30);m.material.roughness=.2;m.material.emissive.setRGB(.30,.17,.04)}});return w};
const t0_=c=>c.t0>171;
const lead=(c,l,o={})=>{on(c,l,LX,LZ,0).pose('balance',{lean:t=>t>171.47?.08*n1(2,t*.5):LEAN(t+.10),hands:t0_(c)?'down':'free',crouch:.30,wob:.35});return l};

/** behind the men, above their heads, looking at the bow */
const BACK=(a,b,x)=>[{t:a,pos:[x,2.42,-2.75],target:[-x*.22,1.20,2.3],fov:35},{t:b,pos:[x*.95,2.40,-2.6],target:[-x*.22,1.20,2.3],fov:34.5}];
export const shots=[
/* 01 a raft of men in the middle of the stars: above and below are the same */
{id:'s04_01',beats:['s04b01'],t0:112.8,t1:117.36,...NIGHT,step:24,
 async setup(c){ride(c,{sw:()=>.05});await men(c,28,huddle());const l=await LT(c);on(c,l,-.1,-.4,.4).pose('balance',{crouch:.5,hands:'down'})},
 camera:t=>{const u=(t-112.8)/4.56,a=.35+.16*u,h=mix(20,12.5,EASE.s(u));return{pos:[Math.sin(a)*mix(5,7,u),h,-Math.cos(a)*mix(7.5,8.6,u)],target:[.25,0,.4],fov:33,roll:.10-.05*u}},relight:FACE(200,2.2,60),post:{shadow:[0,.6,0,6]}},
/* 02 how close the water is: it comes in between the planks and over the soles */
{id:'s04_02',beats:['s04b01'],t0:117.36,t1:122.27,...NIGHT,relight:FACE(35,2.6,24),step:24,
 async setup(c){ride(c,{dr:t=>mix(.30,.97,sm(118.6,121.9,t)),sw:()=>.12,roll:t=>.028*Math.sin((t-117)*1.5)});await men(c,10,(i,h)=>{const p=spot(i);return{...p,yaw:(h(1)-.5)*.9,o:{lean:t=>.35*n1(i,t*.5),hands:'down',crouch:.4,wob:1}}})},
 camera:rig([{t:117.36,pos:[1.95,.46,4.75],target:[.12,.20,2.3],fov:27},{t:122.27,pos:[1.75,.38,4.45],target:[.12,.17,2.3],fov:25}],{hand:.10}),post:{shadow:[0,.4,2.2,2.2],aperture:.2,focus:[.3,.1,2.8]}},
/* 03 nobody in charge: three men, three directions */
{id:'s04_03',beats:['s04b02'],t0:122.27,t1:124.25,...NIGHT,relight:FACE(35,2.3),face:SKIN,
 async setup(c){ride(c);await men(c,14,(i,h)=>{if(i<4)return null;return huddle()(i,h)});
  const a=await c.actor('crew1'),b=await c.actor('crew4'),d=await c.actor('crew3');b.lifebelt(true);
  on(c,a,.36,2.75,.5).pose('balance',{hands:'down',crouch:.6,wob:1}).emotion('afraid',.8).look([6,1.2,8]).look([-3,1.5,6],{t:123.2,blend:.3});
  on(c,b,-.34,2.80,-.4).pose('balance',{hands:'down',crouch:.9,wob:1}).emotion('afraid',.9).look([-5,1.0,6]).look([2,.2,5],{t:123.0,blend:.3});
  on(c,d,.02,2.25,0).pose('balance',{hands:'free',crouch:.2,wob:1}).emotion('worried',.9).look([1,3,9]).look([-4,1.4,3],{t:123.5,blend:.3});a.shiver?.(.6);b.shiver?.(.8)},
 camera:rig([{t:122.27,pos:[.75,1.42,5.35],target:[.0,1.42,2.5],fov:25},{t:124.25,pos:[.60,1.42,5.2],target:[.0,1.42,2.5],fov:24}],{hand:.22}),post:{shadow:[0,1.2,2.5,1.8],aperture:.18,focus:[0,1.5,2.7]}},
/* 04 a voice they know: heads turn, he comes forward between the shoulders */
{id:'s04_04',beats:['s04b02'],t0:124.25,t1:126.69,...NIGHT,relight:FACE(28,2.3),face:SKIN,
 async setup(c){ride(c);const l=await LT(c),a=await c.actor('crew1'),b=await c.actor('crew4');b.lifebelt(true);
  await men(c,14,(i,h)=>i<4?null:{...huddle(0,{see:{at:()=>eyesOf(l),t:124.5}})(i,h)});
  on(c,l,0,1.35,0).path([{t:120,x:-.02,z:1.45,yaw:0},{t:124.2,x:-.02,z:1.45,yaw:0},{t:126.5,x:0,z:2.95,yaw:0}],{stride:.7}).pose('balance',{hands:'down',crouch:.25,wob:.5}).emotion('determined',.7).look([0,1.5,9]);
  l.contact('R',{ref:'palm',shape:'drape',lean:false,at:()=>{const p=b.at('chin');return[p.x+.10,p.y-.16,p.z-.12]},f:[-.35,-.2,.9],n:[0,-1,0],w:[[125.1,0],[125.45,1],[126.0,1],[126.3,0]]});
  on(c,a,.50,2.62,.55).pose('balance',{hands:'down',crouch:.5,wob:.8}).emotion('worried',.9).look([5,1.3,8]).look(()=>eyesOf(l),{t:124.75,blend:.3}).emotion('surprised',.35,{t:124.95,blend:.3});
  on(c,b,-.50,2.66,-.5).pose('balance',{hands:'down',crouch:.7,wob:.8}).emotion('afraid',.8).look([-5,1.0,8]).look(()=>eyesOf(l),{t:125.1,blend:.3}).emotion('worried',.6,{t:125.3,blend:.4})},
 camera:rig([{t:124.25,pos:[.25,1.52,5.6],target:[0,1.44,2.2],fov:26},{t:126.69,pos:[.18,1.54,5.5],target:[0,1.50,2.6],fov:24}],{hand:.16}),post:{shadow:[0,1.2,2.4,1.9],aperture:.18},vertical:null},
/* 05 the stoker gives him the command. He says it to the others, not to him */
{id:'s04_05',beats:['s04b03'],t0:126.69,t1:130.19,...NIGHT,relight:FACE(52,2.4,14),face:SKIN,catch:.9,
 async setup(c){ride(c);const l=await LT(c),a=await c.actor('crew1');await men(c,12,(i,h)=>i<4?null:huddle(0,{see:{at:()=>eyesOf(a),t:127.2}})(i,h));
  on(c,a,.42,2.45,.75).pose('balance',{hands:'down',crouch:.35,wob:.6}).emotion('worried',.6).emotion('determined',.8,{t:128.4,blend:.4}).look(()=>eyesOf(l)).look([1.6,1.5,-1.0],{t:127.1,blend:.3}).look([3.5,1.45,5.5],{t:128.0,blend:.35}).look(()=>eyesOf(l),{t:129.2,blend:.3});c.speak(a,'s04b03',{accents:1,mouth:1.05});a.shiver?.(.7);
  a.face_('jaw',[[126.7,.0],[126.8,.07],[126.87,0],[126.95,.07],[127.02,0],[127.1,.06],[127.18,0]]);breath(c,a,[127.35,128.3,129.3]);
  on(c,l,-.45,3.0,-.15).pose('balance',{hands:'down',crouch:.2,wob:.3}).emotion('thinking',.7).look([-2,1.4,8]).look(()=>eyesOf(a),{t:128.9,blend:.35})},
 camera:rig([{t:126.69,pos:[2.35,1.50,4.25],target:[.32,1.52,2.52],fov:19},{t:130.19,pos:[2.20,1.50,4.15],target:[.30,1.52,2.54],fov:17.5}],{hand:.16}),post:{shadow:[.3,1.4,2.5,1.4],aperture:.3,focus:[.45,1.55,2.6]}},
/* 06 the first thing he does is count */
{id:'s04_06',beats:['s04b04'],t0:130.19,t1:133.93,...NIGHT,relight:FACE(150,2.4,14),face:SKIN,catch:.9,
 async setup(c){ride(c);const l=await LT(c);on(c,l,0,3.30,PI).pose('balance',{hands:'down',crouch:.15,wob:.3}).emotion('determined',.65).look([.6,1.5,1.0]).look([-.5,1.5,.2],{t:131.1,blend:.25,blink:false}).look([.4,1.5,-1.5],{t:131.9,blend:.25,blink:false}).look([-.2,1.6,-3.4],{t:132.8,blend:.3});c.speak(l,'s04b04',{accents:.8});l.face_('browUpL',[[132.9,0],[133.3,.4],[134.5,.4]]);breath(c,l,[131.0,132.2,133.3],.9);
  await men(c,4,(i,h)=>i>1?null:{x:i?-.52:.55,z:2.12,yaw:.1,o:{hands:'down',crouch:i?.5:.3,wob:.7}})},
 camera:rig([{t:130.19,pos:[.62,1.56,1.10],target:[.04,1.56,3.28],fov:21},{t:133.93,pos:[.52,1.57,1.25],target:[.04,1.57,3.28],fov:20}],{hand:.14}),post:{shadow:[0,1.4,3.2,1.5],aperture:.3,focus:[0,1.6,3.25]}},
/* 07 thirty. A hand goes up at the back */
{id:'s04_07',beats:['s04b05'],t0:133.93,t1:136,...NIGHT,relight:FACE(12,2.4,18),face:SKIN,
 async setup(c){ride(c);const l=await LT(c),b=await c.actor('crew2');await men(c,28,(i,h)=>[2,3,4,5].includes(i)?null:huddle(0,{see:{at:()=>eyesOf(l),t:130}})(i,h));
  on(c,l,-.42,3.45,PI-.15).pose('balance',{hands:'down',crouch:.1,wob:.3}).look(()=>eyesOf(b));
  on(c,b,.16,1.75,0).pose('balance',{hands:'down',crouch:.0,wob:.4}).emotion('worried',.7).look([.5,1.4,-2]).look(()=>eyesOf(l),{t:134.1,blend:.25});c.speak(b,'s04b05',{accents:1});breath(c,b,[134.7]);
  b.grab('R',{at:()=>c.set.world([-.22,1.86,2.0]),f:[0,1,.1],n:[0,0,1],curl:.12,w:[[134.1,0],[134.5,1],[135.5,1],[135.9,0]]})},
 camera:rig([{t:133.93,pos:[.42,1.72,5.0],target:[.10,1.44,1.4],fov:29},{t:136,pos:[.38,1.72,4.85],target:[.10,1.45,1.4],fov:28}],{hand:.16}),post:{shadow:[0,1.2,1.6,2.6],aperture:.12,focus:[.16,1.6,1.8]}},
/* 08 he feels it in his feet before he sees it */
{id:'s04_08',beats:['s04b06'],t0:136,t1:138.62,...NIGHT,relight:FACE(48,2.5,12),face:SKIN,catch:1,
 async setup(c){ride(c,{roll:t=>.03*sm(136.2,137.2,t)*Math.sin((t-136.2)*2.2)});const l=await LT(c);on(c,l,0,3.30,.35).pose('balance',{hands:'down',crouch:.2,wob:.3}).emotion('thinking',.6).emotion('worried',.75,{t:137.55,blend:.35}).look([-1.2,1.5,.6]).look([.3,.1,4.4],{t:136.45,blend:.3}).look([9,.6,5.6],{t:137.35,blend:.35,blink:false});l.stare(137.4,138.7);l.holdBreath(136.5,138.6);l.face_('squint',[[137.5,0],[137.9,.35],[139,.35]]);
  await men(c,8,(i,h)=>i<2?null:huddle()(i,h))},
 camera:rig([{t:136,pos:[1.55,1.50,5.05],target:[.02,1.53,3.32],fov:21},{t:138.62,pos:[1.42,1.52,4.92],target:[.02,1.55,3.32],fov:19}],{hand:.12}),post:{shadow:[0,1.4,3.2,1.5],aperture:.3,focus:[.05,1.6,3.35]}},
/* 09 the stars in the water bend: a long black back is coming from the side */
{id:'s04_09',beats:['s04b06'],t0:138.62,t1:142.36,...NIGHT,relight:{...FACE(-62,3.0,14),grade:{exposure:1.6}},step:24,
 async setup(c){ride(c,{sw:t=>1.9*sm(138.2,141.4,t),roll:()=>0,cr:0});const l=await LT(c);on(c,l,0,3.30,1.35).pose('balance',{hands:'free',crouch:.35,wob:.5}).look([9,.4,5]);await men(c,28,huddle(0,{see:{at:[9,.6,3],t:139.6}}))},
 camera:rig([{t:138.62,pos:[-7.6,1.35,5.4],target:[1.6,.72,.2],fov:36},{t:142.36,pos:[-6.9,1.20,5.0],target:[1.4,.82,.2],fov:35}],{hand:.14}),post:{shadow:[0,.8,0,5]}},
/* 10 "Stand up. Two by two." Backs rise in front of the lens; he stays the only face */
{id:'s04_10',beats:['s04b07'],t0:142.36,t1:145.55,...NIGHT,relight:FACE(165,2.5,16),face:SKIN,catch:.9,
 async setup(c){ride(c);const l=await LT(c);on(c,l,0,3.36,PI).pose('balance',{lean:t=>LEAN(t),hands:'down',crouch:.2,wob:.4}).emotion('determined',1).look([.3,1.0,1.4]).look([-.3,1.3,.6],{t:143.9,blend:.3}).look([.3,1.5,.2],{t:144.8,blend:.3});c.speak(l,'s04b07',{accents:1.2,mouth:1.1});breath(c,l,[143.0,144.5]);
  for(const S of['L','R'])l.grab(S,{at:t=>c.set.world([S=='L'?-.38:.38,mix(1.02,1.34,sm(142.75,143.4,t))+.05*bump(t,144.35,.15,.3),2.98]),f:[S=='L'?-.25:.25,.55,-.8],n:[0,.85,.5],curl:.15,w:[[142.5,0],[142.9,1],[143.9,1],[144.3,S=='L'?0:1],[145.0,0]]});
  await men(c,10,(i,h)=>{const p=spot(i+1);return{x:(i%2?-.50:.50)+(h(1)-.5)*.06,z:2.2-(i>>1)*.5,yaw:(h(1)-.5)*.3,poses:[['crouch',{}],['balance',{lean:lag(i),hands:i<2?'down':'front',dist:.5,crouch:.25,wob:.7,t:143.10+.28*(i>>1)+.35*h(3),blend:.85}]],looks:[[()=>eyesOf(l)]]}})},
 camera:rig([{t:142.36,pos:[.16,1.60,-.35],target:[.0,1.46,3.3],fov:27},{t:145.55,pos:[.10,1.66,.05],target:[0,1.52,3.3],fov:25}],{hand:.18}),post:{shadow:[0,1.2,2.4,2.2],aperture:.2,focus:[0,1.6,3.3]}},
/* 11 "Face the bow." The crowd becomes a line: heads turn, hands land on shoulders. He stays opposite them. At the end the sea begins to lift */
{id:'s04_11',beats:['s04b07'],t0:145.55,t1:147.38,...NIGHT,relight:FACE(14,4.0,20),face:SKIN,
 async setup(c){ride(c);const l=await LT(c),a=await c.actor('crew1'),b=await c.actor('crew4');b.lifebelt(true);on(c,l,LX,LZ+.12,PI).pose('balance',{lean:t=>-LEAN(t),hands:'down',crouch:.3,wob:.35}).look([.2,1.5,-1]);
  const S=spot;on(c,a,S(0).x+.03,S(0).z,1.1).path([{t:0,x:S(0).x+.03,z:S(0).z,yaw:1.1},{t:145.85,x:S(0).x+.03,z:S(0).z,yaw:1.1},{t:146.45,x:S(0).x+.03,z:S(0).z,yaw:0}]).pose('balance',{lean:lag(0),hands:'down',crouch:.3}).emotion('worried',.8).look([4,1.4,5]).look([.6,1.5,12],{t:145.8,blend:.3});
  on(c,b,S(1).x-.03,S(1).z,-1.2).path([{t:0,x:S(1).x-.03,z:S(1).z,yaw:-1.2},{t:146.0,x:S(1).x-.03,z:S(1).z,yaw:-1.2},{t:146.65,x:S(1).x-.03,z:S(1).z,yaw:0}]).pose('balance',{lean:lag(1),hands:'down',crouch:.4}).emotion('afraid',.8).look([-4,1.4,5]).look([-.6,1.5,12],{t:145.95,blend:.3});
  await men(c,28,(i,h)=>{if(i<2)return null;const p=spot(i),y=(h(1)-.5)*2.4,u=145.75+.35*h(8)+.012*i;return{...p,yaw:y,path:[{t:0,x:p.x,z:p.z,yaw:y},{t:u,x:p.x,z:p.z,yaw:y},{t:u+.55,x:p.x,z:p.z,yaw:0}],poses:[['balance',{lean:lag(i),hands:'down',crouch:.3,wob:.7}],['balance',{lean:lag(i),hands:'front',dist:DZ,crouch:.3,wob:.6,t:u+.35,blend:.45}]],looks:[[[p.x+3*Math.sin(y),1.5,p.z+3*Math.cos(y)]],[c_(p,i),{t:u,blend:.35}]]}})},
 camera:rig([{t:145.55,pos:[2.7,2.15,7.0],target:[.12,1.08,2.1],fov:27},{t:147.38,pos:[2.55,2.1,6.9],target:[.12,1.06,2.1],fov:26}],{hand:.14}),post:{shadow:[0,1,1.6,3.4]}},
/* 12 THE ORDER, seen from behind the men: their right is the right of the picture. The hull is already down on the left; he says "right", he shows it, and all the backs go right */
{id:'s04_12',beats:['s04b08'],t0:147.38,t1:151.56,...NIGHT,relight:{...FACE(172,2.7,18),grade:{exposure:1.5}},face:SKIN,
 async setup(c){ride(c,{dr:.45});await order(c,'s04b08',149.05)},
 camera:rig(BACK(147.38,151.56,1.35),{hand:.05}),post:{shadow:[0,1,1.4,3.0]}},
/* 13 "Stand upright": his face between their shoulders, before she falls over to the other side */
{id:'s04_13',beats:['s04b09'],t0:151.56,t1:153.95,...NIGHT,relight:FACE(152,2.5,12),face:SKIN,catch:1,
 async setup(c){ride(c,{dr:.45});await facing(c);const l=c.actors.light12;c.speak(l,'s04b09',{accents:1.1,mouth:1.1});l.look([.4,1.4,0]).look([-.3,1.5,-1],{t:152.0,blend:.3}).emotion('determined',1).emotion('worried',.5,{t:153.2,blend:.4});l.stare(151.6,153.2);breath(c,l,[152.0,153.3])},
 camera:rig([{t:151.56,pos:[.55,1.60,.95],target:[.03,1.50,3.4],fov:25},{t:153.95,pos:[.48,1.60,1.10],target:[.03,1.52,3.4],fov:24}],{hand:.12}),post:{shadow:[0,1.4,3.2,1.6],aperture:.2,focus:[0,1.6,3.4]}},
/* 14 the other way: the same picture, mirrored: she goes down on the right, the backs go left */
{id:'s04_14',beats:['s04b10'],t0:153.95,t1:157.62,...NIGHT,relight:{...FACE(-172,2.7,18),grade:{exposure:1.5}},face:SKIN,
 async setup(c){ride(c,{dr:.45});await order(c,'s04b10',156.10)},
 camera:rig(BACK(153.95,157.62,-1.35),{hand:.05}),post:{shadow:[0,1,1.4,3.0]}},
/* 15 it works. He lets the breath go */
{id:'s04_15',beats:['s04b10'],t0:157.62,t1:158.95,...NIGHT,relight:FACE(-150,2.6,12),face:SKIN,catch:1,
 async setup(c){ride(c,{dr:.45});await facing(c);const l=c.actors.light12;l.look([-.3,.9,1]).look([-.35,1.5,-.6],{t:157.85,blend:.3}).emotion('worried',.6).emotion('relieved',.8,{t:157.85,blend:.45});l.lungs([[157,.9],[157.6,1],[158.45,0,'out'],[159,.1]]);l.face_('OO',[[157.6,0],[157.75,.35],[158.2,.25],[158.6,0]]);breath(c,l,[157.65,158.05],1.5)},
 camera:rig([{t:157.62,pos:[-.48,1.60,1.55],target:[.02,1.55,3.42],fov:23},{t:158.95,pos:[-.46,1.60,1.62],target:[.02,1.55,3.42],fov:22.5}],{hand:.12}),post:{shadow:[0,1.4,3.2,1.5],aperture:.26,focus:[0,1.6,3.42]}},
/* 16 the line from behind the last pair: one animal with thirty backs */
{id:'s04_16',beats:['s04b11'],t0:158.95,t1:161.55,...NIGHT,relight:FACE(-70,2.2,16),face:SKIN,
 async setup(c){ride(c,{dr:.5});await formation(c)},
 camera:rig([{t:158.95,pos:[-3.9,1.55,5.6],target:[0,1.28,1.55],fov:25},{t:161.55,pos:[-4.2,1.50,4.7],target:[0,1.26,1.25],fov:25}],{hand:.12}),post:{shadow:[0,1,1.2,3],aperture:.12,focus:[0,1.4,2.4]}},
/* 17 in the dark, for hours */
{id:'s04_17',beats:['s04b11'],t0:161.55,t1:164.81,...NIGHT,relight:{...FACE(-40,2.6,14),grade:{exposure:1.5}},step:24,
 async setup(c){ride(c,{dr:.5,cr:0});await formation(c)},
 camera:t=>{const u=(t-161.55)/3.26,a=(-38+17*u)*PI/180,d=12.8;return{pos:[Math.sin(a)*d,1.75+.35*u,Math.cos(a)*d],target:[0,2.15,0],fov:38}},post:{shadow:[0,1,0,5]}},
/* 18 a place in the line is empty. The man behind it still holds his hands where the shoulders were */
{id:'s04_18',beats:['s04b12'],t0:164.81,t1:167.95,...NIGHT,relight:FACE(62,2.1,14),face:SKIN,
 async setup(c){ride(c,{dr:.62});await gapLine(c)},
 camera:rig([{t:164.81,pos:[3.55,1.42,3.05],target:[.28,1.20,1.42],fov:28},{t:167.95,pos:[3.30,1.42,2.95],target:[.28,1.20,1.42],fov:27}],{hand:.08}),post:{shadow:[.2,1,1.4,2.4],aperture:.2,focus:[.4,1.4,1.4]}},
/* 19 he steps into it and takes the next shoulder; the line closes; they lean */
{id:'s04_19',beats:['s04b12'],t0:167.95,t1:171.47,...NIGHT,relight:FACE(48,2.3,14),face:SKIN,catch:.9,
 async setup(c){ride(c,{dr:.62});await gapLine(c)},
 camera:rig([{t:167.95,pos:[2.75,1.50,3.65],target:[.34,1.36,1.62],fov:24},{t:171.47,pos:[2.55,1.50,3.75],target:[.32,1.38,1.75],fov:23}],{hand:.12}),post:{shadow:[.2,1.1,1.6,2.0],aperture:.2,focus:[.4,1.5,1.7]}},
/* 20 dawn finds his face */
{id:'s04_20',beats:['s04b13'],t0:171.47,t1:173.62,...DAWN,relight:FACE(28,1.7,18,[1,.86,.84]),catch:1,
 async setup(c){ride(c,{dr:.8,roll:t=>.02*Math.sin(t)});const l=await LT(c,1);await men(c,10,(i,h)=>i<2?null:line(0)(i,h),{dawn:1});lead(c,l).emotion('sad',.45).emotion('thinking',.7,{t:172.6,blend:.4}).look([-6,1.3,8]).look([-2.2,1.9,9],{t:172.45,blend:.4}).look([.1,1.0,4.6],{t:173.15,blend:.3});l.eyes(.45).eyes(.05,{t:171.9,blend:.6});l.face_('browUpL',[[172.9,0],[173.2,.45],[174,.4]]);l.shiver?.(.5);breath(c,l,[171.7,172.9],1)},
 camera:rig([{t:171.47,pos:[.55,1.58,5.15],target:[-.02,1.42,3.36],fov:22},{t:173.62,pos:[.48,1.58,5.05],target:[-.02,1.44,3.36],fov:21}],{hand:.12}),post:{shadow:[0,1.4,3.2,1.5],aperture:.25,focus:[0,1.6,3.42]}},
/* 21 stiff fingers, a brass whistle */
{id:'s04_21',beats:['s04b13'],t0:173.62,t1:175.26,...DAWN,relight:FACE(24,1.8,20,[1,.86,.84]),
 async setup(c){ride(c,{dr:.8,roll:t=>.02*Math.sin(t)});const l=await LT(c,1);await men(c,10,(i,h)=>i<2?null:line(0)(i,h),{dawn:1});lead(c,l).emotion('determined',.5);l.pose('whistle',{on:'balance',t:0,up:t=>.12+.5*EASE.s(cl((t-174.45)/.65))+.03*n1(3,t*9)});l.hold('Rc',whistle());l.contact('R',{ref:'palm',lean:false,at:()=>c.set.world([-.235,.93,LZ+.05]),f:[.15,-.95,.15],n:[.95,.1,-.2],w:[[173.72,1],[174.12,0]]});l.key('oR',[[173.6,[0,0,.05]],[174.2,[0,0,.07]],[175.0,[0,0,.05]]]);l.look([-.15,.95,4.35]).look([-6,1.3,9],{t:174.95,blend:.4});l.key('hd',[[0,[-.10,0,0]]])},
 camera:rig([{t:173.62,pos:[-.62,1.38,4.75],target:[-.05,1.12,3.5],fov:29},{t:175.26,pos:[-.58,1.42,4.70],target:[-.05,1.37,3.5],fov:25}],{hand:.12}),post:{shadow:[0,1.4,3.4,1.2],aperture:.3,focus:[-.06,1.42,3.6]}},
/* 22 three calls */
{id:'s04_22',beats:['s04b14'],t0:175.26,t1:177.5,...DAWN,relight:FACE(50,1.6,18,[1,.86,.84]),catch:1,
 async setup(c){ride(c,{dr:.8,roll:t=>.02*Math.sin(t)});const l=await LT(c,1);await men(c,14,(i,h)=>i%2&&i<6?null:line(0)(i,h),{dawn:1});const B=t=>Math.max(...[[175.61,.7],[176.46,.75],[177.36,1]].map(([q,d])=>sm(q-.05,q+.05,t)*(1-sm(q+d-.12,q+d,t))));lead(c,l);l.pose('whistle',{on:'balance',up:t=>mix(.7,1,sm(175.2,175.5,t)),blow:B});l.hold('Rc',whistle());l.look([-14,1.2,30]).emotion('determined',.9);l.lungs([[175.2,.5],[175.55,1],[176.2,.4],[176.42,1],[177.1,.4],[177.32,1],[178,.2]]);c.after(()=>{});l.face_('OO',[[175.3,0],[175.55,.4],[178,.4]]);l.face_('squint',[[175.5,0],[175.7,.4],[178,.4]]);breath(c,l,[175.7,176.6,177.4],1.4)},
 camera:rig([{t:175.26,pos:[1.35,1.56,5.0],target:[-.10,1.47,3.50],fov:18},{t:177.5,pos:[1.25,1.56,4.95],target:[-.10,1.48,3.50],fov:17}],{hand:.12}),post:{shadow:[0,1.4,3.2,1.5],aperture:.25,focus:[0,1.6,3.45]}},
/* 23 far away somebody turns the bow */
{id:'s04_23',beats:['s04b14'],t0:177.5,t1:179.46,...DAWN,relight:FACE(150,1.2,24,[1,.86,.84]),
 async setup(c){ride(c,{dr:.8,roll:t=>.02*Math.sin(t),res:t=>mix(.10,.37,EASE.s((t-177.3)/2.4))});const l=await LT(c,1);await men(c,12,(i,h)=>i<2?null:line(0)(i,h),{dawn:1});await rowers(c);lead(c,l).look(t=>arr(c.set.rescueBoat.position));l.pose('whistle',{on:'balance',up:t=>1-sm(178.3,178.9,t),blow:0});l.hold('Rc',whistle())},
 camera:t=>{const c_=[-1.35,1.86,.9];return{pos:[c_[0]+.06*(t-177.5),c_[1],c_[2]],target:[7.0,1.0,22],fov:30,focus:[0,1.6,3.4],aperture:0}},post:{shadow:[0,1.2,2.4,2.6]}},
/* 24 the voice is almost gone */
{id:'s04_24',beats:['s04b15'],t0:179.46,t1:181.78,...DAWN,relight:FACE(42,1.7,16,[1,.86,.84]),catch:1,
 async setup(c){ride(c,{dr:.8,roll:t=>.02*Math.sin(t)});const l=await LT(c,1),a=await c.actor('crew1');await men(c,12,(i,h)=>i<1?null:line(0)(i,h),{dawn:1});on(c,a,.44,2.9,.25).pose('balance',{hands:'down',crouch:.4}).emotion('sad',.4).emotion('relieved',.8,{t:180.4,blend:.5}).look([5,1.2,20]);lead(c,l).emotion('determined',1).emotion('relieved',.4,{t:181.4,blend:.3}).look([5,1.3,22]);c.speak(l,'s04b15',{accents:1.4,mouth:1.35});l.lungs([[179.4,.6],[179.8,1],[181.2,0]]);breath(c,l,[179.95,180.7,181.1],1.4);
  l.grab('R',{at:()=>{const p=l.at('mouth');return[p.x-.12,p.y-.01,p.z+.07]},f:[.05,.75,.55],n:[.95,.1,-.1],curl:.18,w:[[179.2,0],[179.6,1],[181.3,1],[181.8,0]]})},
 camera:rig([{t:179.46,pos:[1.75,1.50,5.75],target:[.14,1.50,3.25],fov:21},{t:181.78,pos:[1.70,1.50,5.65],target:[.14,1.50,3.25],fov:20.5}],{hand:.18}),post:{shadow:[0,1.4,3.2,1.7],aperture:.2,focus:[0,1.6,3.42]}},
/* 25 the hull is empty except for him; he makes sure; a hand is held out, he takes it */
{id:'s04_25',beats:['s04b16'],t0:181.78,t1:185.05,...DAWN,relight:FACE(-150,1.4,22,[1,.86,.84]),catch:1,
 async setup(c){ride(c,{dr:.72,roll:t=>.02*Math.sin(t),res:()=>1});const l=await LT(c,1),m=await c.actor('crew1');await aboard(c,l);on(c,l,.10,2.0,PI);l.path([{t:0,x:.10,z:2.0,yaw:PI},{t:181.6,x:.10,z:2.0,yaw:PI},{t:182.9,x:.42,z:1.0,yaw:PI-.5},{t:183.75,x:.42,z:1.0,yaw:PI-.5},{t:184.35,x:.70,z:.90,yaw:PI/2,step:1}],{stride:.7}).pose('balance',{hands:'down',crouch:.2,wob:.4}).emotion('sad',.5).look([0,.2,-2.5]).look([.1,.1,2.8],{t:183.1,blend:.35}).look(()=>eyesOf(m),{t:183.8,blend:.3}).emotion('relieved',.4,{t:184.0,blend:.4});
  c.set.board(m,[.83,.30,-.62,PI/2,'rescue']);m.pose('idle').emotion('worried',.6).emotion('relieved',.6,{t:183.9,blend:.4}).look(()=>eyesOf(l));const H=[1.32,1.02,.80];
  m.contact('R',{ref:'palm',shape:'open',lean:true,at:()=>H,f:[-.95,.15,.05],n:[0,.35,.93],w:[[183.2,0],[183.7,1]]});l.contact('R',{ref:'palm',shape:'wrap',lean:true,at:()=>[H[0]+.0,H[1]+.0,H[2]+.035],f:[.95,.1,-.05],n:[0,-.25,-.95],w:[[183.95,0],[184.4,1]]});l.key('sp',[[184.4,[0,0,0]],[185.1,[.16,0,0]]])},
 camera:rig([{t:181.78,pos:[-2.6,1.85,-3.1],target:[.55,.98,1.0],fov:34},{t:185.05,pos:[-2.15,1.72,-2.4],target:[.75,1.0,.95],fov:29}],{hand:.10}),post:{shadow:[.6,.8,.9,3.4]}},
/* 26 cut on the step: he is aboard. He looks back at her, empty, rising by a hand's breadth */
{id:'s04_26',beats:['s04b16'],t0:185.05,t1:186.44,...DAWN,relight:FACE(-70,1.7,18,[1,.86,.84]),catch:1,fade:{out:.40},
 async setup(c){const ST=185.0;ride(c,{dr:t=>mix(.72,.10,sm(ST,ST+.8,t)),roll:t=>.02*Math.sin(t)+.06*bump(t,ST-.05,.3,.7),res:()=>1});const l=await LT(c,1),m=await c.actor('crew1');await aboard(c,l);c.set.board(l,[.62,.30,-.75,PI/2,'rescue']);l.pose('balance',{hands:'down',crouch:.25,wob:.3}).key('hip',[[185,[0,-.05,0]],[185.5,[0,0,0]]]).emotion('relieved',.4).emotion('sad',.6,{t:185.6,blend:.4}).look([1.0,.6,.9]).look([-.2,.0,.6],{t:185.15,blend:.3});c.set.board(m,[.70,.30,.05,PI/2+.4,'rescue']);m.pose('idle').emotion('worried',.5).look(()=>eyesOf(l))},
 camera:rig([{t:185.05,pos:[-2.5,1.75,2.1],target:[1.25,.58,.62],fov:33},{t:186.44,pos:[-2.65,1.8,2.15],target:[1.2,.52,.62],fov:33}],{hand:.08}),post:{shadow:[1.4,.8,.6,3]}},
];
const arr=v=>[v.x,v.y,v.z];
/** he stands at the bow, opposite them, and leans the way they do (his left is their right) */
const captain=(c,l)=>on(c,l,LX,LZ+.12,PI).pose('balance',{lean:t=>-LEAN(t+.06),hands:'down',crouch:.22,wob:.3});
/** one lean order from behind. The word is spoken at tw: his arm shows the side */
async function order(c,beat,tw){const l=await LT(c),R=beat=='s04b08',sd=R?-1:1;captain(c,l).emotion('determined',1.1).look([.2,1.4,-1]);c.speak(l,beat,{accents:1.1,mouth:1.25});l.lungs([[tw-1.5,.3],[tw-1.15,1],[tw+.3,.2]]);
 l.grab(R?'L':'R',{at:t=>c.set.world([sd*(.35+.42*sm(tw-.45,tw,t)),mix(1.05,1.42,sm(tw-.45,tw,t)),LZ-.05]),f:[sd,.12,-.12],n:[0,-1,0],curl:.12,w:[[tw-.75,0],[tw-.3,1],[tw+1.3,1],[tw+1.8,0]]});
 await men(c,28,(i,h)=>spot(i).z<-1.3?null:line(0)(i,h));return l}
/** his face from inside the line, two men in front of the lens */
async function facing(c){const l=await LT(c);captain(c,l);await men(c,4,(i,h)=>i>1?null:{x:i?-.88:1.02,z:2.25,yaw:0,o:{lean:lag(i),hands:'down',crouch:.3,wob:.6}});return l}
/** the whole formation facing the lens: Lightoller first, two real faces behind him, the crowd behind them */
async function formation(c,n=28){const l=await LT(c),a=await c.actor('crew1'),b=await c.actor('crew4');b.lifebelt(true);captain(c,l);const p=spot(0),q=spot(1);
 on(c,a,p.x+.06,p.z,0).pose('balance',{lean:lag(0),hands:'free',crouch:.3,wob:.6}).emotion('worried',.9).look([1.2,1.3,12]);on(c,b,q.x-.06,q.z,0).pose('balance',{lean:lag(1),hands:'free',crouch:.4,wob:.6}).emotion('afraid',.8).look([-1.2,1.3,12]);a.shiver?.(.4);b.shiver?.(.5);
 await men(c,n,(i,h)=>i<2?null:line(0)(i,h));return l}
/** the line with the empty place q=4 (third row, port side: the side of the lens). He = the young one behind it, crew4 */
async function gapLine(c){const a=await c.actor('crew1'),b=await c.actor('crew4');b.lifebelt(true);const P=q=>spot(q),X=.42;
 on(c,a,X,P(2).z,0).pose('balance',{lean:lag(2),hands:'front',dist:DZ,crouch:.3,wob:.5}).emotion('sad',.6).look([.8,1.2,12]).look([.9,.9,1.6],{t:165.7,blend:.4}).look([.8,1.3,12],{t:167.3,blend:.5});
 const z6=P(6).z,z4=P(4).z;b.lay&&0;on(c,b,X,z6,0).path([{t:0,x:X,z:z6,yaw:0},{t:168.05,x:X,z:z6,yaw:0},{t:168.85,x:X,z:z4,yaw:0,step:1}]);
 b.pose('balance',{lean:t=>LEAN(t-.1),hands:'front',dist:DZ,crouch:.3,wob:.5}).pose('balance',{lean:t=>LEAN(t-.1),hands:'down',crouch:.3,wob:.5,t:165.9,blend:1.1}).pose('balance',{lean:t=>LEAN(t-.1),hands:'front',dist:DZ,crouch:.3,wob:.5,t:168.7,blend:.6});
 b.emotion('sad',.9).emotion('determined',.6,{t:168.2,blend:.6}).look([.55,.25,1.9]).look([.6,1.35,2.6],{t:167.6,blend:.4}).look([.9,1.35,12],{t:169.6,blend:.5});b.shiver?.(.5);breath(c,b,[166.0,167.9,169.4]);
 await men(c,16,(i,h)=>{if([2,4,5,6].includes(i))return null;const p=line(0)(i,h);if(i==7){const nz=spot(5).z;p.path=[{t:0,x:p.x,z:p.z,yaw:0},{t:168.7,x:p.x,z:p.z,yaw:0},{t:169.5,x:p.x,z:nz,yaw:0,step:1}];p.poses=[['balance',{...p.o,hands:'down'}],['balance',{...p.o,t:169.2,blend:.6}]]}
  if(i==8||i==10||i==12){const nz=spot(i-2).z,u=169.2+.35*((i-8)/2);p.x=X-.01;p.path=[{t:0,x:p.x,z:p.z,yaw:0},{t:u,x:p.x,z:p.z,yaw:0},{t:u+.7,x:p.x,z:nz,yaw:0,step:1}]}return p})}
/** the lifeboat's own people: four at the oars, one at the tiller, some passengers; two pairs of oars */
async function rowers(c){const S=c.set,R=S.rescueBoat,w=2.4,st=t=>Math.sin(w*t),P=[[.45,-1.75],[-.45,-1.75],[.45,.6],[-.45,.6],[0,-3.25],[.4,-2.9],[-.4,1.75],[.35,1.75],[-.3,2.9]];
 const k=await makeCrowd(['crew3','crew2','crew4'],P.length,{base:'../chars/out/',seed:21,mood:'worried',moodAmt:.5,hat:i=>i%3==1||i==4,lifebelt:i=>i>4,tint:.14,shadow:'light'});
 k.each((m,i)=>{S.board(m,[P[i][0],.42,P[i][1],i<4?PI:0,'rescue']);c.added.push(m.group.parent);m.setPose('sit',{seat:.44})});c.after(t=>k.update(t));
 const M=new T.MeshStandardMaterial({color:0xc9ad7c,roughness:.6});for(let i=0;i<4;i++){const sd=i%2?-1:1,z=P[i][1]-.45,g=c.add(new T.Group(),R),a=new T.Mesh(new T.CylinderGeometry(.028,.028,4.0,8).rotateZ(PI/2),M),b=new T.Mesh(new T.BoxGeometry(.75,.02,.16),M);a.position.x=sd*1.0;b.position.x=sd*2.95;g.add(a,b);g.position.set(sd*1.22,1.20,z);c.before(t=>{g.rotation.set(0,sd*.42*st(t),-sd*(.25-.13*Math.max(0,Math.cos(w*t))),'YXZ')})}}
/** dawn: the men are in the lifeboat already, wrapped in each other */
async function aboard(c,l){const S=c.set;const k=await men(c,10,(i,h)=>({x:0,z:0}),{dawn:1});k.forEach((m,i)=>{const R=S.rescueBoat;S.board(m,[(i%2?-.42:.42),.86-.44,[-3.1,-2.8,-2.3,-2.0,-1.5,1.0,1.0,1.7,2.0,2.8][i],i%2?1.2:-1.2,'rescue']);m.setPose('sit',{seat:.44});m.look(()=>eyesOf(l))})}
