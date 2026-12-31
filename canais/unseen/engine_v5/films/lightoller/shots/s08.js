// Scene 8, under the grey wall. Camera on the port side: bow LEFT, destroyer behind. Suspense by counting: 25, 50, 75 in chalk, then the weight in his shoes.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,makeLine}from'./core.js';
import{on,off_,W,bcam,crowd,seat,flame,smoke,teeth,coil,chalk,makePipe}from'./kit_sun.js';
const H={set:'yacht',state:'harbour'},FILL={set:'cabin',state:'filling'},FULL={set:'cabin',state:'full'};
const LT={rimI:1.9,rimC:[1,.84,.66],rimD:[62,14],grade:{contrast:1.12,sat:1.0}},FACE={gain:1.12,fill:.14,col:[1,.85,.68]};
const S4=['soldier2','soldier3','soldier4'],HATS=i=>i%5!=3;
const boat=(c,o={})=>c.before(t=>{const S=c.set;S.setRoll(o.roll?.(t)??0);S.setPitch(o.pitch?.(t)??0);S.setBob(o.bob??.8);S.setLine?.(o.line?.(t)??1);if(o.away){const a=o.away(t);S.setAway(a[0],a[1])}if(o.off){const a=o.off(t);S.setOffset(a[0],a[1])}if(o.heading)S.setHeading(o.heading(t));if(o.cut)S.cut(...o.cut);S.setWash?.(o.wash?.(t)??0)});
/* he stands on the after deck, Gerald at his elbow, the wall behind them */
const L0=[.15,0,-5.35,-.15],G0=[.52,0,-5.98,-.10],OFF=[-3.30,4.60,1.9];
/** the packed deck. from/to = which of deckPlaces are filled */
const deck=async(c,idx,o={})=>crowd(c,S4,idx.length,{hat:HATS,shadow:'light',...o},(m,i,h)=>{const p=c.set.deckPlaces[idx[i]];seat(c,m,[p.x,p.y,p.z,p.yaw],p.pose,{...p.opts,raise:p.pose=='lieDeck'?(o.raise?.(i,h)??.06+.16*h(4)):undefined,hands:p.pose=='sitDeck'?['knees','lap'][i%2]:['chest','chest','side'][i%3]});o.look?.(m,i,h)});
const R=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i);
export const shots=[
/* 01 "How many can you take?" */
{id:'s08_01',beats:['s08b01'],t0:300.924,t1:302.80,...H,relight:{...LT,rimI:2.1,rimD:[70,-12]},face:FACE,
 async setup(c){boat(c);const o=await off_(c,'wilde',[-3.34,3.05,1.9,PI/2-.25]);o.hat(true);c.speak(o,'s08b01',{accents:1.1,mouth:1.15});o.emotion('determined',.6);o.look([.15,1.6,-5.3],{t:290});o.key('sp',[[300.9,[.10,0,0]],[301.4,[.24,0,0]],[303,[.22,0,0]]]);
  o.grab('L',{at:[-3.02,4.02,1.62],f:[.4,-.5,-.6],n:[0,-1,0],curl:.7,w:[[0,1]]});o.grab('R',{at:[-3.02,4.02,2.22],f:[.5,-.5,.5],n:[0,-1,0],curl:.7,w:[[0,1]]});
  await crowd(c,S4,8,{hat:()=>true},(m,i,h)=>{m.group.position.y=0;c.set.group.add(m.group);const q=[2.62,3.25,-.9,3.9,4.55,-1.7,5.2,5.9][i];m.place(-3.42-.12*h(1),q,PI/2);m.lift=0;m.group.userData.y=3.05;m.setPose('stand');m.look([.2,1,-3+2*h(2)]);const u=m.update;m.update=t=>{const r=u(t);m.group.position.y+=3.05;return r}})},
 camera:rig([{t:300.9,pos:[-1.05,3.1,.35],target:[-3.25,4.48,2.02],fov:31},{t:302.9,pos:[-1.15,3.15,.45],target:[-3.25,4.52,2.0],fov:27}],{hand:.25}),post:{aperture:.15,shadow:[-3.3,4.2,1.6,2.6]}},
/* 02 "Oh... about a hundred." Gerald turns his head */
{id:'s08_02',beats:['s08b02'],t0:302.80,t1:305.50,...H,relight:LT,face:FACE,
 async setup(c){boat(c);const l=await on(c,'light40',L0),g=await on(c,'gerald',G0);teeth(l,.5);c.speak(l,'s08b02',{accents:.5,mouth:.85});l.pose('stand').emotion('neutral',1).emotion('thinking',.45,{t:302.9,blend:.2}).emotion('neutral',1,{t:304.0,blend:.3});l.look(OFF,{t:290});l.face_('gaze',[[303.1,[0,0]],[303.35,[.25,-.10]],[303.8,[.2,-.08]],[304.05,[0,0]]]);l.face_('smile',[[304.2,0],[304.7,.22]]);
  g.pose('stand').emotion('worried',.4).look(OFF,{t:290}).look(l,{t:304.42,blend:.38,blink:false}).emotion('surprised',.75,{t:304.55,blend:.3});g.stare(304.2,306)},
 camera:bcam([{t:302.8,pos:[1.62,1.56,-3.75],target:[-.10,1.60,-5.62],fov:27,focus:null},{t:305.5,pos:[1.45,1.56,-3.92],target:[-.12,1.60,-5.66],fov:25}],{hand:.15}),post:{aperture:.18,shadow:[0,1.2,-5.6,2]}},
/* 03 the secret, out of the corner of his mouth */
{id:'s08_03',beats:['s08b03'],t0:305.50,t1:308.0,...H,relight:LT,face:FACE,
 async setup(c){boat(c);const l=await on(c,'light40',[.10,0,-5.35,-2.2]),g=await on(c,'gerald',[-.38,0,-5.98,.35]);teeth(l,.5);c.speak(l,'s08b03',{accents:.55,mouth:.8});l.pose('stand').emotion('neutral',1).look(g,{t:300}).look(OFF,{t:307.25,blend:.35});l.key('sp',[[305.4,[0,0,0]],[305.9,[.16,0,.03]],[308,[.16,0,.03]]]);l.key('hd',[[305.4,[0,0,0]],[305.9,[.04,0,.10]],[308,[.04,0,.10]]]);
  g.pose('stand').emotion('surprised',.75).look(l,{t:300}).emotion('afraid',.6,{t:307.0,blend:.35});g.blinkAt(307.0)},
 camera:bcam([{t:305.4,pos:[1.55,1.60,-6.75],target:[-.14,1.60,-5.62],fov:23},{t:308,pos:[1.50,1.60,-6.70],target:[-.12,1.60,-5.60],fov:21}],{hand:.12}),post:{aperture:.2,shadow:[0,1.2,-5.6,2]}},
/* 04 "I didn't tell him that." */
{id:'s08_04',beats:['s08b03'],t0:308.0,t1:310.509,...H,relight:LT,face:FACE,
 async setup(c){boat(c);const l=await on(c,'light40',[.10,0,-5.35,-.35]),g=await on(c,'gerald',G0);teeth(l,.5);c.speak(l,'s08b03',{accents:.4,mouth:.75});l.pose('stand').emotion('neutral',1).look(OFF,{t:290}).look(g,{t:308.75,blend:.3}).look(OFF,{t:309.72,blend:.3});l.key('hd',[[308,[.02,0,.06]],[309.6,[.02,0,.06]],[310,[-.03,0,0]]]);l.face_('smile',[[309.3,0],[309.8,.30]]);l.face_('browUpL',[[309.6,0],[309.9,.35],[310.5,.25]]);
  g.pose('stand').emotion('afraid',.55).look(l,{t:300}).look(W(c,[0,.4,-3]),{t:309.85,blend:.3})},
 camera:bcam([{t:308,pos:[1.38,1.58,-4.0],target:[.06,1.62,-5.60],fov:23.5},{t:310.6,pos:[1.30,1.58,-4.08],target:[.06,1.62,-5.60],fov:22.5}],{hand:.12}),post:{aperture:.3,shadow:[0,1.2,-5.6,1.8]}},
/* 05 the cabin fills, man by man */
{id:'s08_05',beats:['s08b04'],t0:310.509,t1:314.95,...FILL,face:{gain:1.05,fill:.08},
 async setup(c){c.before(t=>{let r=0;for(let i=0;i<9;i++)r+=.5*kick(t,310.7+i*.42,3,5);c.set.setRoll(r);c.set.setBob(.8)});const S=c.set,A=S.anchors;const ro=await on(c,'roger',[.30,0,-3.92,.35]);
  const L=[0,1,2,5,6,4,7,10,14,11,15,18,8,9,12,16,13,17,19,20,21],at=i=>i<9?310.62+i*.235:i<12?312.86+(i-9)*.24:314.02+(i-12)*.10;
  await crowd(c,S4,L.length,{hat:HATS,sizes:.05},(m,i,h)=>{const p=S.places[L[i]],T0=at(i);seat(c,m,[p.x,p.y,p.z,p.yaw],p.pose,{...(p.seat?{seat:p.seat}:{}),raise:p.pose=='lieDeck'?.12:undefined,hands:p.pose=='sitDeck'?['knees','lap'][i%2]:p.pose=='lieDeck'?'chest':undefined});m.sw=0;const H_=m._rideH,u=m.update.bind(m);if(i%3)m.look(W(c,[.6,1.35,-3.9]),{t:0}).look(W(c,[.6,.7,p.z+(h(2)-.5)]),{t:T0+.9,blend:.4});m.update=t=>{const v=t>=T0;m.group.visible=true;H_.visible=v;H_.position.y=p.y+.16*(1-EASE.in(cl((t-T0)/.17)))-.022*bump(t,T0+.19,.05,.2);return v?u(t):0}});
  ro.pose('point',{target:W(c,[-.5,1.2,-1.6]),side:'L'}).pose('point',{t:312.4,blend:.35,target:W(c,[-.9,1.75,-1.8]),side:'L'}).pose('point',{t:313.6,blend:.35,target:W(c,[.3,.4,-1.8]),side:'L'}).emotion('determined',.7);ro.look(W(c,[-.4,1.2,-1.2]),{t:300}).look(W(c,[-1,1.5,-1.4]),{t:312.4,blend:.3}).look(W(c,[.3,.5,-1.5]),{t:313.6,blend:.3});
  chalk(c,'25',[-1.09,2.50,1.62],[0,PI/2,0],.52,313.7)},
 camera:bcam([{t:310.5,pos:[9.6,1.5,-.7],target:[0,1.22,-.7],fov:28},{t:315,pos:[8.4,1.5,-.55],target:[0,1.28,-.55],fov:28}],{hand:.06},0),step:24,post:{shadow:[0,1,-.5,5]}},
/* 06 in the bath */
{id:'s08_06',beats:['s08b04'],t0:314.95,t1:316.946,...FILL,face:{gain:1.08,fill:.12},
 async setup(c){c.before(t=>{c.set.setRoll(1.2*kick(t,315.84,2.5,4));c.set.setBob(.7)});const a=await on(c,'soldier3',[-.62,.17,1.10,PI]),b=await on(c,'soldier1',[-.62,.17,.26,0]);a.hat(true);b.hat(true);a.pose('sitDeck',{hands:'knees',bend:0}).emotion('neutral',1).emotion('surprised',.6,{t:315.8,blend:.1}).emotion('sad',.7,{t:316.25,blend:.3});b.pose('sitDeck',{hands:'lap',bend:0}).emotion('worried',.6);
  a.look(W(c,[1.2,1.0,.5]),{t:300}).look(b,{t:315.95,blend:.18});b.look(a,{t:300}).look(W(c,[1.6,1.1,.6]),{t:316.35,blend:.25});a.stare(316,317);const T0=315.62;b.mountY=t=>.17+.75*(1-EASE.in(cl((t-T0)/.22)))-.02*bump(t,T0+.25,.05,.2);b.switch(t=>{b.group.visible=t>=T0});
  await crowd(c,S4,2,{hat:()=>true},(m,i)=>seat(c,m,i?[.22,0,1.38,-PI/2-.4]:[-.95,0,-.95,PI/2],i?'sitDeck':'sit',i?{hands:'knees'}:{seat:.46}))},
 camera:bcam([{t:314.9,pos:[2.30,1.22,.80],target:[-.45,.82,.66],fov:32},{t:317,pos:[2.12,1.18,.78],target:[-.45,.84,.66],fov:31}],{hand:.12,shakes:[{t:315.84,a:.08}]},.6),post:{aperture:.12,shadow:[-.5,.6,.7,1.8]}},
/* 07 down the hatch */
{id:'s08_07',beats:['s08b05'],t0:316.946,t1:319.25,...H,relight:{...LT,rimI:1.5,rimD:[20,-30]},face:{...FACE,fill:.22},
 async setup(c){boat(c);const l=await on(c,'light40',[.02,0,-5.50,0]);teeth(l,.5);c.speak(l,'s08b05',{accents:.8,mouth:1.05});l.pose('crouch').emotion('neutral',1).emotion('worried',.35,{t:318.0,blend:.3});l.look(W(c,[.10,.3,-4.2]),{t:300});l.face_('browUpL',[[318.2,0],[318.6,.4],[319.2,.4]]);l.face_('browUpR',[[318.2,0],[318.6,.4],[319.2,.4]]);
  for(const[s,x]of[['L',.40],['R',-.36]])l.grab(s,{at:W(c,[x,.27,-4.92]),f:[0,-.35,.9],n:[0,-1,0],curl:.6,thumb:.4,w:[[0,1]]});
  await crowd(c,S4,3,{hat:()=>true},(m,i)=>{seat(c,m,[[-.62,0,-5.75,.3],[.68,0,-5.9,-.3],[.15,0,-6.5,0]][i],'stand');m.look(W(c,[0,.3,-4.5]))});
  {/* the tally slate, hung on the coaming */const s=c.add(new T.Group(),c.set.boat),fr=new T.MeshStandardMaterial({color:0x6b3a1c,roughness:.6}),bk=new T.MeshStandardMaterial({color:0x23282b,roughness:.85});const b=(w,h,d,x,y,z,m)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;s.add(o)};b(.27,.19,.012,0,0,0,bk);for(const k of[1,-1]){b(.31,.022,.02,0,k*.10,.002,fr);b(.022,.20,.02,k*.145,0,.002,fr)}s.scale.setScalar(.74);s.position.set(.375,.47,-4.80);s.rotation.set(-.10,-.18,-.06);chalk(c,'50',[0,0,.0085],[0,0,0],.15,317.3,s)}},
 camera:bcam([{t:316.9,pos:[.20,.10,-3.95],target:[.02,.95,-5.3],fov:38},{t:319.3,pos:[.18,.12,-4.0],target:[.02,.97,-5.3],fov:35}],{hand:.15}),post:{aperture:.15,shadow:[0,.8,-5.1,2]}},
/* 08 "Oh, plenty of room yet!" */
{id:'s08_08',beats:['s08b06'],t0:319.25,t1:321.85,...FULL,face:{gain:1.08,fill:.14,col:[1,.84,.62]},
 async setup(c){c.before(t=>{c.set.setBob(1.2)});const r=await on(c,'roger',[.14,0,-2.18,PI/2-.15]),a=await on(c,'soldier1',[.20,0,-2.60,PI/2-.75]),b=await on(c,'soldier4',[.20,0,-1.76,PI/2+.75]);a.hat(true);b.hat(true);for(const q of[r,a,b])q.pose('stand');c.speak(r,'s08b06',{accents:.9,mouth:1.1});r.emotion('happy',.75);r.look(W(c,[2.0,2.35,-3.6]),{t:300}).look(a,{t:321.05,blend:.25}).look(b,{t:321.5,blend:.25});r.sh_=0;r.key('sh',[[0,[.35,.35]]]);
  a.emotion('sad',.7);b.emotion('sad',.6);a.look(r,{t:319.9,blend:.3}).look(W(c,[2.6,1.5,-2.2]),{t:321.15,blend:.3});b.look(W(c,[2.6,1.35,-1.6]),{t:300}).look(r,{t:320.65,blend:.3});a.key('hd',[[0,[.02,0,.14]]]);b.key('hd',[[0,[.02,0,-.14]]]);
  await crowd(c,S4,4,{hat:()=>true,mood:['sad','worried']},(m,i)=>{seat(c,m,[[-.32,0,-3.1,PI/2],[-.30,0,-1.25,PI/2],[-.42,0,-2.45,PI/2],[-.40,0,-1.85,PI/2]][i],'stand')})},
 camera:bcam([{t:319.2,pos:[2.35,1.50,-2.28],target:[.1,1.50,-2.18],fov:27},{t:321.9,pos:[2.2,1.50,-2.28],target:[.1,1.51,-2.18],fov:25}],{hand:.12},.6),post:{aperture:.2,shadow:[0,1.3,-2.2,1.6]}},
/* 09 seventy five */
{id:'s08_09',beats:['s08b07'],t0:321.85,t1:324.05,...FULL,face:{gain:1.05,fill:.10},
 async setup(c){c.before(t=>c.set.setBob(1.2));const S=c.set;const P=[...S.places.slice(0,22),{x:.10,y:0,z:-.62,yaw:PI/2,pose:'stand'},{x:-.4,y:0,z:-.70,yaw:PI/2,pose:'stand'},{x:.05,y:0,z:-3.85,yaw:PI/2,pose:'stand'},{x:.35,y:0,z:.35,yaw:PI/2,pose:'stand'},{x:-.9,y:.17,z:.42,yaw:0,pose:'sitDeck',sk:1}].filter(p=>!p.sk);
  await crowd(c,S4,P.length,{hat:HATS,mood:['sad','worried']},(m,i,h)=>{const p=P[i];seat(c,m,[p.x,p.y,p.z,p.yaw],p.pose,{...(p.seat?{seat:p.seat}:{}),raise:p.pose=='lieDeck'?.12:undefined,hands:p.pose=='sitDeck'?['knees','lap'][i%2]:p.pose=='lieDeck'?'chest':undefined});m.look(W(c,[.3,1.9,-4.6]),{t:322.55+.35*h(3),blend:.3})});
  const s=await on(c,'soldier1',[.1,2.0,-5.35,.25]);s.hat(true);s.pose('crouch').pose('stand',{t:323.2,blend:.4});s.look(W(c,[.2,.6,-3.2]),{t:300}).look(W(c,[2.6,3.6,-5.0]),{t:323.35,blend:.25});
  for(const[q,z,t]of[['25',2.44,-1],['50',1.86,-1],['75',1.28,322.35]])chalk(c,q,[-1.09,2.50,z],[0,PI/2,0],.31,t<0?undefined:t,null,z)},
 camera:bcam([{t:321.8,pos:[9.0,1.7,-1.5],target:[0,1.52,-1.5],fov:30.5},{t:324.1,pos:[8.7,1.7,-1.5],target:[0,1.52,-1.5],fov:30.5}],{hand:.05},0),post:{shadow:[0,1,-1,5]}},
/* 10 the rest lie on deck */
{id:'s08_10',beats:['s08b07'],t0:324.05,t1:326.2,...H,relight:LT,
 async setup(c){boat(c);c.hide(c.set.D.rails);await deck(c,[...R(0,11),16,45,52]);const g=await on(c,'gerald',[.95,0,3.55,-1.2]);g.path([{t:323.2,x:.95,z:3.05,yaw:-1.35},{t:324.35,x:.40,z:3.05,yaw:-1.35},{t:325.3,x:-.12,z:3.05,yaw:-1.35},{t:326.3,x:-.62,z:3.05,yaw:-1.35}]);g.emotion('worried',.8);g.look(W(c,[-.2,0,4.0]),{t:300}).look(W(c,[-.9,.1,4.1]),{t:325.4,blend:.3});g.key('hL',[[0,[.55,.25,.1]]]);g.key('hR',[[0,[-.55,.25,.1]]])},
 camera:bcam([{t:324,pos:[1.05,1.22,6.75],target:[.05,.88,3.7],fov:38},{t:326.3,pos:[.75,1.15,6.6],target:[-.15,.88,3.7],fov:37}],{hand:.2}),post:{aperture:.12,shadow:[0,.5,4.5,4]}},
/* 11 "Lie down, and stay down." */
{id:'s08_11',beats:['s08b08'],t0:326.2,t1:328.85,...H,relight:LT,face:FACE,
 async setup(c){boat(c);await deck(c,[...R(23,33),34,35,51,50,17,18],{raise:(i,h)=>{const k=.45+.4*h(4),d=327.0+.7*h(2);return t=>mix(k,.05,sm(d,d+.6,t))},look:(m,i,h)=>m.look(W(c,[.1,2.0,-3.8]),{t:0}).look(null,{t:328.0+.4*h(3),blend:.3})});const l=await on(c,'light40',[.05,.5,-3.72,PI-.15]);c.speak(l,'s08b08',{accents:.9});l.pose('stand').emotion('determined',.85);l.look(W(c,[.6,.3,-6.6]),{t:300}).look(W(c,[-.7,.3,-6.4]),{t:327.75,blend:.3});l.grab('R',{at:t=>W(c,[.40,1.62-.22*sm(326.9,327.15,t)-.15*sm(328.15,328.35,t),-4.18])(t),f:[.1,.1,-1],n:[0,-1,0],curl:.12,w:[[326.2,.2],[326.65,1],[328.6,1],[329,.6]]})},
 camera:bcam([{t:326.1,pos:[1.40,.62,-7.55],target:[.0,1.22,-4.2],fov:38},{t:328.9,pos:[1.25,.62,-7.25],target:[.0,1.30,-4.2],fov:36}],{hand:.2}),post:{aperture:.12,shadow:[0,1,-5,3.6]}},
/* 12 "Nobody moves." */
{id:'s08_12',beats:['s08b08'],t0:328.85,t1:330.97,...H,relight:{...LT,rimI:1.7,rimD:[150,8]},face:FACE,
 async setup(c){boat(c);const l=await on(c,'light40',[.05,.5,-3.72,PI-.15]);c.speak(l,'s08b08',{accents:.35,mouth:.9});l.pose('stand').emotion('determined',1.0);l.look(W(c,[.6,1.35,-6.6]),{t:300}).look(W(c,[.98,1.62,-5.9]),{t:330.25,blend:.3});l.stare(329,330.2);l.lungs([[328.8,.3],[329.3,.8],[330.4,-.2],[331,0]])},
 camera:bcam([{t:328.8,pos:[1.0,1.72,-5.35],target:[.04,2.10,-3.72],fov:23},{t:331,pos:[.90,1.74,-5.20],target:[.04,2.12,-3.72],fov:20}],{hand:.08}),post:{aperture:.35,shadow:[0,1.8,-3.7,1.6]}},
/* 13 she takes longer to come back */
{id:'s08_13',beats:['s08b09'],t0:330.97,t1:333.55,...H,relight:LT,step:24,
 async setup(c){const roll=t=>-9*sm(331.7,332.5,t)*(1-sm(333.2,335.2,t));boat(c,{roll,bob:.5});await deck(c,[...R(12,38),43,44,...R(46,51)]);const s=await off_(c,'soldier1',[-2.66,1.2,-2.30,-PI/2]);s.hat(true);s.pose('climbDown',{speed:.45,rung:.283,dist:.36,t0:330.5});s.mountY=t=>1.62-.45*(t-330.5);s.place(-2.66,-2.30,-PI/2);const l=await on(c,'light40',[-.1,.5,-3.6,PI]);l.pose('stand').look(W(c,[-2.0,.8,-2.4]),{t:0})},
 camera:rig([{t:330.9,pos:[2.7,1.25,-14.6],target:[-.75,.75,-4],fov:34},{t:333.6,pos:[2.4,1.15,-14.0],target:[-.75,.75,-4],fov:34}],{hand:.12}),post:{shadow:[0,0,-4,7]}},
/* 14 his shoes feel it */
{id:'s08_14',beats:['s08b09'],t0:333.55,t1:335.55,...H,relight:LT,step:24,
 async setup(c){boat(c,{roll:t=>8.5*sm(333.2,334.1,t)*(1-.35*sm(334.9,335.8,t)),bob:.3});const l=await on(c,'light40',[1.28,0,-5.6,.55]);l.pose('stand');l.key('sp',[[333.5,[0,0,0]],[334.3,[0,0,-.12]],[335.5,[0,0,-.10]]]);const q=c.prop('tin_cup'),m=c.add(new T.Group(),c.set.boat),bx=new T.Box3().setFromObject(q),sz=bx.getSize(V()),rr=Math.min(sz.x,sz.z)/2,ax=sz.x>sz.z?bx.max.x-rr:0;q.removeFromParent();m.add(q);q.position.set(sz.x>sz.z?-(bx.max.x-rr):-(bx.min.x+bx.max.x)/2,-(bx.min.y+bx.max.y)/2,sz.z>sz.x?-(bx.max.z-rr):-(bx.min.z+bx.max.z)/2);c.before(t=>{const u=.42*sm(333.75,334.75,t);m.position.set(.72+u*.75,rr+.002,-4.95);m.rotation.set(PI/2,0,1.9-u*.75/rr,'ZXY')});await deck(c,[51,34,24,25])},
 camera:bcam([{t:333.5,pos:[1.36,.34,-3.55],target:[1.10,.12,-5.5],fov:25},{t:335.6,pos:[1.36,.30,-3.7],target:[1.10,.12,-5.5],fov:24}],{hand:.05},0),post:{aperture:.25,shadow:[1.2,.2,-5.4,1.4]}},
/* 15 he has felt that before */
{id:'s08_15',beats:['s08b09'],t0:335.55,t1:336.75,...H,relight:{...LT,rimI:1.6},face:FACE,step:24,
 async setup(c){boat(c,{roll:t=>5.5-1.5*sm(335.5,337,t),bob:.3});const l=await on(c,'light40',[1.28,0,-5.6,.35]);l.pose('stand').emotion('neutral',1).emotion('worried',.55,{t:335.7,blend:.4});l.look(W(c,[1.9,.3,-4.3]),{t:300}).look(W(c,[2.6,1.35,3]),{t:335.95,blend:.35,blink:false});l.stare(335.5,337);l.holdBreath(335.6,337)},
 camera:bcam([{t:335.5,pos:[2.35,1.58,-4.10],target:[1.26,1.62,-5.55],fov:24},{t:336.8,pos:[2.10,1.59,-4.42],target:[1.26,1.63,-5.55],fov:20}],{hand:.05},1),post:{aperture:.4,shadow:[1.3,1.3,-5.6,1.5]}},
/* 16 1912: the same weight, the same wait. One second */
{id:'s08_16',beats:['s08b09'],t0:336.75,t1:337.80,set:'nightsea',state:'starlight',relight:{grade:{exposure:1.5}},step:24,
 async setup(c){const S=c.set;c.before(t=>{S.setRoll(.13+.03*sm(336.7,337.8,t),0);S.draught(.45);S.swell(.5);S.crowd_=1});for(const[id,p,y]of[['light12','man01',0],['crew1','man02',0],['crew3','man04',0]]){const a=await c.actor(id);S.board(a,p);a.pose('balance',{lean:t=>-.25-.35*sm(336.8,337.7,t),hands:'down',crouch:.2});if(id=='light12')a.look(S.world?()=>S.world([1,1.2,8]):[1,1,8])}},
 camera:rig([{t:336.7,pos:[.9,.42,6.6],target:[-.05,.34,3.4],fov:26},{t:337.8,pos:[.85,.40,6.4],target:[-.05,.36,3.4],fov:25}],{hand:.1}),post:{shadow:[0,.5,3,3]}},
/* 17 back. He knows how many are enough */
{id:'s08_17',beats:['s08b09','s08b10'],t0:337.80,t1:339.45,...H,relight:{...LT,rimI:1.6},face:FACE,
 async setup(c){boat(c,{roll:t=>4*(1-sm(337.8,339.2,t)),bob:.3});const l=await on(c,'light40',[1.28,0,-5.6,.35]);l.pose('stand').emotion('worried',.55).emotion('determined',.9,{t:338.35,blend:.35});l.look(W(c,[2.6,1.35,3]),{t:300}).look(W(c,[-.6,.6,1.8]),{t:338.55,blend:.3});l.lungs([[337.8,0],[338.4,1],[339.2,-.2]]);l.stare(337.7,338.2)},
 camera:bcam([{t:337.8,pos:[2.10,1.59,-4.42],target:[1.26,1.63,-5.55],fov:20},{t:339.5,pos:[2.12,1.59,-4.38],target:[1.26,1.63,-5.55],fov:21}],{hand:.08},1),post:{aperture:.4,shadow:[1.3,1.3,-5.6,1.5]}},
/* 18 the rope */
{id:'s08_18',beats:['s08b10'],t0:339.45,t1:341.05,...H,relight:{...LT,rimI:2.2},face:FACE,
 async setup(c){const T0=339.95;boat(c,{line:t=>1-sm(T0,340.95,t)*1.0,bob:.5});const l=await on(c,'light40',[-1.42,0,1.28,-.15]);l.pose('kneel').emotion('determined',.8);l.look(W(c,[-1.73,.2,1.9]),{t:300}).look(()=>[-2.2,1.5,5.5],{t:340.3,blend:.3});const h=t=>{const u=sm(T0,T0+.3,t);return c.set.toWorld([-1.70-.10*u,.22+.16*u,1.80+.05*u])};l.grab('R',{at:h,f:[-.35,-.55,.75],n:[-.3,-.75,-.4],curl:t=>mix(.95,.05,sm(T0-.02,T0+.12,t)),thumb:t=>mix(.7,0,sm(T0-.02,T0+.12,t)),w:[[0,1]]})},
 camera:bcam([{t:339.4,pos:[-1.30,.98,3.75],target:[-1.66,.72,1.6],fov:37},{t:341.1,pos:[-1.24,1.0,3.9],target:[-1.85,.70,1.7],fov:39}],{hand:.2}),post:{aperture:.12,shadow:[-1.6,.4,1.9,2]}},
/* 19 out of the shadow */
{id:'s08_19',beats:['s08b10'],t0:341.05,t1:342.314,...H,step:24,relight:{sun:[42,26],sunI:6.4},
 async setup(c){const u=t=>(t-340.4);boat(c,{line:()=>0,away:t=>[.5*u(t)+1.2,1.4*u(t)*u(t)*.6],heading:t=>4*u(t),off:t=>[.25*u(t)*u(t),0],wash:t=>.5*sm(340.6,342.3,t),roll:t=>2*Math.sin((t-340)*1.4)});c.dim(t=>mix(.55,1.05,sm(341.2,342.1,t)));await deck(c,[0,1,2,3,4,6,8,...R(10,22),...R(39,45),52]);const r=await on(c,'roger',[0,0,1.83,0]),l=await on(c,'light40',[1.42,0,.75,.2]);r.pose('helm',{hub:1.06,r:.28,turn:()=>-c.set.wheelNow});l.pose('stand')},
 camera:rig([{t:341,pos:[3.6,2.5,13.2],target:[-.3,.9,0],fov:36},{t:342.4,pos:[4.0,2.5,13.0],target:[.2,.95,0],fov:36}],{hand:.2}),post:{shadow:[0,0,2,9]}},
];
