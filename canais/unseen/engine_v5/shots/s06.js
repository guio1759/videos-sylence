// Scene 6, nursing. Cruelty comes from screen right (his bunk), her work is screen left; the stove is the only light.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,plume,makeLine}from'./core.js';
import{palmOn,pinchEdge,cupHandle,bookHands,grabArm}from'../chars/char.js';
import{mug,diaryHand,furs,bedKnight,sand,openBag,openBook,loc,put,ride,page,braids,through}from'./kit_bed.js';
const TENT={set:'tent',state:'winter_sick',catch:.6},W=[1,.77,.56];
const fire=(c,g)=>c.before(()=>c.set.setFireGain(g));
const tired=(a,K)=>a.face_('lid',K);
// Ada on the floor in front of the stove door, where she writes
const SX=-.42,SZ=-.62,SY=2.85,S=loc(SX,SZ,SY);
const RIFLE=[1.765,1.235,1.25],KF=[1.32,.72,-.80];// the rifle on its nails, his sleeping face
const stoveSeat=(c,a)=>{a.place(SX,SZ,SY).pose('sitGround');braids(a).wear(.5);fire(c,.30)};
const DIARY=S(.005,.300,.255);
const PG=page(S,[.005,.312,.255],.42);
const lap=(c,a,lines,w)=>diaryHand(c,a,PG,lines,{ry:SY+PI,tilt:.42,w});
export const shots=[
/* 01 the routine, half asleep: sand stirred on the stove; the lids lose, win, lose */
{id:'s06_01',beats:['s06b01'],t0:231.897,t1:234.95,...TENT,relight:{sunI:.03,rimI:0.60,rimC:W,rimD:[95,42]},step:24,
 async setup(c){const a=await c.actor('ada_indoor'),v=await c.actor('vic'),pm=c.set.pm,L=loc(-.46,-1.0,2.72);fire(c,.40);braids(a).wear(.5);
  c.hide(pm.kettle,pm.ladle,pm.pan);const pan=c.prop('frying_pan');put(pan,[-.15,.425,-1.55],.9);const pg=new T.PlaneGeometry(.21,.21,56,56).rotateX(-PI/2),pp=pg.attributes.position;for(let i=0;i<pp.count;i++)pp.setY(i,Math.sqrt(Math.max(0,.105**2-pp.getX(i)**2-pp.getZ(i)**2))*.30*(1+.25*n1(3,pp.getX(i)*38+pp.getZ(i)*21))+.0022*n1(5,pp.getX(i)*160+pp.getZ(i)*190)-.004);for(let i=0;i<0;i++)pp.setY(i,pp.getY(i)*.30*(1+.25*n1(3,pp.getX(i)*38+pp.getZ(i)*21))+.002*n1(5,pp.getX(i)*160+pp.getZ(i)*190));pg.computeVertexNormals();const pile=c.add(new T.Mesh(pg,new T.MeshStandardMaterial({color:0xc9a270,roughness:1,emissive:0x2a1808})));pile.receiveShadow=true;put(pile,[-.15,.432,-1.55]);
  a.place(-.46,-1.0,2.72).pose('heels').emotion('sad',.35).look([-.10,.64,-1.75]);tired(a,[[231.9,.35],[232.6,.62],[232.75,.62],[232.95,.15],[233.6,.2],[234.5,.66],[234.8,.5]]);
  a.key('hd',[[231.8,[.04,0,0]],[232.7,[.16,0,.05]],[232.98,[-.03,0,0],'out'],[233.7,[0,0,0]],[234.6,[.14,0,.05]],[235.4,[.1,0,0]]]).key('sp',[[232,[.10,0,0]],[235,[.13,0,0]]]);
  const w=t=>t*2.6,HD=t=>[-.165+.040*Math.cos(w(t)),.470,-1.525+.034*Math.sin(w(t))];through(c,a,'R',c.prop('ladle'),HD,.148);
  a.grab('R',{at:t=>{const h=HD(t);return[h[0]-.10,h[1]+.145,h[2]+.10]},f:L.d(.15,-.35,.9),n:L.d(1,.1,-.1),curl:.72,thumb:.6,w:[[0,1]]}).grab('L',{at:L(.12,.30,.24),f:L.d(-.4,-.2,.9),n:[0,-1,0],curl:.35,w:[[0,1]]});
  v.place(-.98,-.72,1.9).pose('curl').eyes(1)},
 camera:rig([{t:231.9,pos:[.36,.98,-1.80],target:[-.30,.585,-1.28],fov:36.5,focus:[-.38,.7,-1.2]},{t:235,pos:[.48,.94,-1.56],target:[-.26,.585,-1.28],fov:35.5}],{hand:.08}),post:{aperture:.25,shadow:[-.3,.4,-1.2,1.6]}},
/* 02 through her fingers: she tests the heat, lets it run. Fire behind the grains */
{id:'s06_02',beats:['s06b01'],t0:234.95,t1:236.9,...TENT,relight:{lmG:2.6,sunI:.03,rimI:1.08,rimC:W,rimD:[35,16]},step:24,
 async setup(c){const a=await c.actor('ada_indoor');fire(c,.6);braids(a).wear(.5);const L=loc(-.52,-.86,1.35);
  a.place(-.52,-.86,1.35).pose('heels').emotion('sad',.3).key('sp',[[0,[.16,0,0]]]);tired(a,[[235,.25],[236.9,.45]]);const bag=openBag(c);put(bag,[-.12,.02,-.80]);c.before(t=>bag.level(.25+.45*sm(235,237,t)));
  a.look([-.13,.30,-.80]);
  a.grab('L',{at:[-.205,.225,-.80],f:[.75,.1,.55],n:[.75,-.2,-.5],curl:.35,thumb:.3,w:[[0,1]]}).grab('R',{at:t=>[-.165+.012*Math.sin(t*4),.455+.02*sm(236.2,236.9,t),-.80],f:[.85,-.42,.15],n:[.0,-.75,.55],curl:.55,index:.45,thumb:.55,w:[[0,1]]});
  const g=sand(c,{from:t=>[-.105+.012*Math.sin(t*4),.415,-.795],to:t=>[-.115,.12,-.80],on:t=>sm(234.7,234.9,t)*(1-.8*sm(236.5,236.9,t)),n:900,r:.0015,spread:.008,col:0xe2bd86});g.material.emissive=new T.Color(.30,.14,.05)},
 camera:rig([{t:234.95,pos:[.02,.52,.18],target:[-.25,.49,-.86],fov:35,focus:[-.12,.35,-.80]},{t:236.9,pos:[.16,.50,.14],target:[-.22,.48,-.86],fov:34}],{hand:.08}),post:{aperture:.3,shadow:[-.2,.4,-.9,1.4]}},
/* 03 under the furs, against his feet. The feet find the warmth before he wakes; she nearly sleeps on his blanket */
{id:'s06_03',beats:['s06b01'],t0:236.9,t1:239.697,...TENT,relight:{sunI:.03,rimI:1.09,rimC:W,rimD:[25,20]},step:24,
 async setup(c){const a=await c.actor('ada_indoor'),k=await c.actor('knight_weak');braids(a).wear(.5);bedKnight(c,k,{raise:.15});k.eyes(1).emotion('worried',.5).emotion('neutral',1,{t:238.9,blend:.8}).face_('browDown',[[236,.3],[238.8,.3],[239.5,0]]);
  k.key('ft',[[238.5,[0,0,0,0,0,0]],[239.2,[.03,.0,.03,-.09,.02,.05]]]).key('hd',[[238.8,[0,0,0]],[239.6,[.0,-.12,0]]]);
  const lump=t=>mix(.70,1.12,EASE.ss(cl((t-237.15)/1.35)));furs(c,k,{lumps:t=>[[lump(t),.70,.13,.61*sm(.72,.86,lump(t))]]});
  const L=loc(.44,.72,1.62);a.place(.44,.72,1.62).pose('kneelBoth').emotion('sad',.3).emotion('relieved',.35,{t:239.0,blend:.5}).look([1.05,.58,.70]).look([1.3,.7,-.8],{t:238.75,blend:.4});tired(a,[[237,.25],[238.6,.4],[239.2,.15]]);
  a.key('sp',[[236.9,[.05,0,0]],[238.4,[.34,0,0]],[239.2,[.16,0,0]]]);
  const bag=c.prop('sand_bag');c.before(t=>{put(bag,[lump(t)-.03,.50,.70],1.57,0,1.2);bag.visible=t<238.35});
  for(const[Sd,z,d]of[['L',.59,1],['R',.81,-1]])a.grab(Sd,{at:t=>[Math.min(lump(t)-.10,.96)-.05*sm(238.5,239,t),mix(.56,.655,sm(238.3,238.9,t)),z],f:[.95,-.1,.25*d],n:t=>[.1,-.8,mix(.7,.15,sm(238.3,238.9,t))*d],curl:t=>mix(.38,.12,sm(238.3,238.9,t)),w:[[0,1]]})},
 camera:rig([{t:236.9,pos:[1.62,1.0,1.92],target:[.92,.66,.35],fov:39,focus:[.6,.85,.7]},{t:239.7,pos:[1.78,.98,1.80],target:[1.0,.68,.25],fov:38,focus:[.6,.85,.7]}],{hand:.08}),post:{aperture:.15,shadow:[1,.4,0,2.2]}},
/* 04 "he can't get up": the attempt, the wall of pain, the fall back into the sacks */
{id:'s06_04',beats:['s06b02'],t0:239.697,t1:242.3,...TENT,relight:{lmG:2.5,lmTint:[.66,.86,1.30],sunI:.03,rimI:0.60,rimC:W,rimD:[-55,16]},
 async setup(c){const k=await c.actor('knight_weak');bedKnight(c,k,{rh:false,raise:[[0,.3],[240.25,.3],[240.45,.27],[241.15,.72,'out'],[241.5,.70],[241.82,.26,'in'],[242.05,.31]]});furs(c,k);
  k.emotion('sad',.5).emotion('determined',.8,{t:240.25,blend:.2}).emotion('afraid',.9,{t:241.2,blend:.2}).emotion('angry',.7,{t:241.95,blend:.35}).look([.5,.85,.5]).look([.35,1.12,.1],{t:241.9,blend:.3,blink:false});
  k.face_('squint',[[240.3,0],[241.1,.8],[241.6,.8],[241.95,.1]]).face_('AA',[[241.3,0],[241.55,.35],[241.85,.5],[242.2,.12]]).lungs([[239.7,.2],[240.3,.9],[241.5,1],[241.9,0,'in'],[242.3,.7]]);k.key('hd',[[241.6,[0,0,0]],[241.86,[-.22,0,.06],'in'],[242.2,[0,0,0]]]).shiver(.5,{t:240.6,blend:.3}).shiver(0,{t:241.9,blend:.3});
  k.grab('R',{at:t=>[.93,.545+.01*sm(240.3,240.6,t),-.50],f:[-.15,-.3,.95],n:[0,-1,0],curl:.35,w:[[0,1]]})},
 camera:rig([{t:239.7,pos:[.12,.88,.32],target:[1.18,.80,-.68],fov:32},{t:241.2,pos:[.12,.90,.32],target:[1.18,.95,-.62],fov:32},{t:241.85,pos:[.12,.90,.32],target:[1.18,.92,-.62],fov:32,ease:'in'},{t:242.3,pos:[.12,.90,.32],target:[1.18,.86,-.64],fov:32}],{hand:.18}),post:{aperture:.3,shadow:[1.1,.5,-.5,1.8]}},
/* 05 "takes it out on her": she brings him water; the back of his hand sends it away. One two-shot: his anger and where it lands */
{id:'s06_05',beats:['s06b02'],t0:242.3,t1:244.3,...TENT,relight:{sunI:.03,rimI:1.1,rimC:W,rimD:[-20,20]},
 async setup(c){const k=await c.actor('knight_weak'),a=await c.actor('ada_indoor');a.wear(.5);bedKnight(c,k,{raise:[[0,.30],[242.45,.34],[242.7,.46,'out'],[243.6,.40]]});furs(c,k);c.hide(c.set.pm.cup);fire(c,.7);
  a.place(.36,-.46,1.62).pose('stand').look(k).look([.78,.78,-.30],{t:243.15,blend:.35}).emotion('worried',.35).emotion('sad',.55,{t:243.0,blend:.5});a.stare(242.3,243.1).key('sp',[[242.55,[.12,0,0]],[242.80,[-.05,.10,0],'out'],[243.6,[.05,.02,0]]]).key('hd',[[242.6,[0,0,0]],[242.76,[-.08,.06,0],'out'],[243.6,[.04,0,0]]]).lungs([[242.3,.3],[242.72,.95,'out'],[243.5,.85],[244.3,.1]]);
  k.emotion('angry',.8).emotion('angry',1.4,{t:242.5,blend:.2}).look([.80,1.05,.1]).look([.72,1.18,.1],{t:242.55,blend:.2,blink:false});k.stare(242.3,243.9);
  k.face_('jaw',[[242.7,0],[242.85,.45],[243.0,.12],[243.16,.5],[243.32,.1],[243.5,.4],[243.75,.05]]).face_('EE',[[242.75,0],[243.0,.45],[243.3,.2],[243.55,.45],[243.8,0]]).key('hd',[[242.7,[0,0,0]],[242.85,[-.08,0,.04]],[243.05,[.03,0,0]],[243.2,[-.08,0,.03]],[243.7,[0,0,0]]]);
  const cup=c.prop('tin_cup_water'),C=t=>{const u=curve([[242.3,0],[242.60,.12],[242.74,1,'out'],[243.05,.80],[243.8,.9]],t);return[mix(.80,.62,u),mix(.95,.88,u),mix(-.50,-.40,u)]};mug(c,a,'L',cup,C,{out:[.80,0,.60],tip:t=>-.45*bump(t,242.72,.09,.35),axis:[-.60,0,.80]});
  palmOn(a,{side:'R',at:t=>{const p=C(t),u=sm(242.85,243.15,t);return[mix(.62,p[0]-.01,u),mix(.80,p[1]-.052,u),mix(-.22,p[2]+.012,u)]},f:[.85,.1,-.45],n:[.1,.95,-.2]});
  // his arm: up from the fur, across, back down spent
  const H=t=>curve([[242.3,[1.06,.70,-.34]],[242.46,[1.00,.92,-.42]],[242.64,[.86,.95,-.45],'in'],[242.80,[.74,.95,-.36],'out'],[243.15,[.86,.78,-.30]],[243.6,[1.02,.70,-.28]]],t);k.contact('R',{ref:'back',shape:'rest',at:H,f:t=>[mix(-.4,-.75,sm(242.4,242.6,t)*(1-sm(243,243.4,t))),mix(.05,.35,sm(242.4,242.6,t)*(1-sm(243,243.4,t))),.55],n:t=>{const u=sm(242.35,242.55,t)*(1-sm(242.95,243.4,t));return[mix(0,.75,u),mix(-1,-.1,u),mix(0,.55,u)]}})},
 camera:rig([{t:242.3,pos:[1.0,1.10,1.18],target:[.80,.94,-.50],fov:33,focus:()=>[.8,.95,-.5]},{t:244.3,pos:[.98,1.10,1.12],target:[.79,.94,-.50],fov:31}],{hand:.15,shakes:[{t:242.62,a:.3}]}),post:{aperture:.15,shadow:[.8,.6,-.6,1.6]}},
/* 06 the hand looks for something to say it with. The book. Cut on the release */
{id:'s06_06',beats:['s06b02'],t0:244.3,t1:245.90,...TENT,relight:{lmG:2.5,lmTint:[.66,.86,1.30],sunI:.03,rimI:.6,rimC:W,rimD:[-55,16]},
 async setup(c){const k=await c.actor('knight_weak'),b=c.prop('book');c.hide(c.set.pm.book,c.set.pm.diary,c.set.pm.pencil);
  bedKnight(c,k,{raise:[[0,.32],[244.9,.36],[245.45,.42],[245.80,.74,'in']]});furs(c,k);k.emotion('angry',1.4).look([-.5,1.0,.3]).look([.6,.45,-1.0],{t:244.38,blend:.22}).look([-.80,.85,.35],{t:244.92,blend:.25,blink:false});k.face_('sneer',[[244.8,0],[245.2,.4]]).stare(244.9,246);
  const H=t=>curve([[244.2,[.84,.60,-.70]],[244.72,[.74,.50,-.93]],[244.95,[.72,.54,-.93]],[245.46,[.80,1.13,-1.02],'ss'],[245.58,[.80,1.15,-1.05]],[245.80,[.70,1.16,-.36],'in'],[245.95,[.66,1.0,-.18],'out']],t);
  k.contact('R',{ref:'palm',shape:'wrap',at:H,f:t=>{const u=sm(244.95,245.40,t),v=sm(245.58,245.80,t);return[mix(-.35,-.25,u)-.4*v,mix(-.3,.95,u)-.6*v,mix(-.8,-.35,u)+1.1*v]},n:t=>{const v=sm(245.0,245.45,t);return[mix(-.2,-.55,v),mix(-1,.1,v),mix(.2,.80,v)]}});
  ride(c,k,'R',b,{t0:244.82,t1:245.80,pos:[0,.02,.018],rot:[0,0,1.57],before:o=>put(o,[.70,.415,-1.02],.5,0,PI/2),after:(o,t)=>{const u=(t-245.80)/.08;put(o,[mix(.66,.38,u),1.17,mix(-.33,-.22,u)],t*13,t*9)}})},
 camera:rig([{t:244.3,pos:[-.12,1.02,.10],target:[.98,.84,-.74],fov:35},{t:245.4,pos:[-.12,1.02,.10],target:[.94,.95,-.72],fov:36},{t:245.90,pos:[-.12,1.02,.10],target:[.86,.96,-.66],fov:36}],{hand:.25}),post:{aperture:.2,shadow:[1.1,.5,-.5,1.8]},text:[{kind:'label',text:'April 1923',t0:244.35,t1:245.90,out:.01}]},
/* 07 six pictures of flight, then the post. She does not duck. The needle stops, a blink, then only the eyes: post, floor. "For the second time" is the breath she lets go */
{id:'s06_07',beats:['s06b02'],t0:245.90,t1:248.875,...TENT,relight:{sunI:.03,rimI:1.25,rimC:W,rimD:[45,16]},
 async setup(c){const a=await c.actor('ada_indoor'),v=await c.actor('vic'),b=c.prop('book');a.wear(.5);c.hide(c.set.pm.book,c.set.pm.stool);const s=c.prop('stool');put(s,[-.50,.0,.36]);s.scale.setScalar(.72);
  a.place(-.50,.36,.72).pose('sew',{on:'sit',seat:.31}).emotion('sad',.3).emotion('worried',.3,{t:246.6,blend:.6}).emotion('sad',.5,{t:247.7,blend:.8});const L=loc(-.50,.36,.72);
  a.blinkAt(246.21);a.stare(245.8,246.10).stare(246.45,248.3);a.look(L(-.02,.55,.45)).look([-.86,1.0,.24],{t:246.42,blend:.22,blink:false}).look([-.28,.10,.98],{t:247.2,blend:.45,blink:false});a.key('hd',[[246.16,[0,0,0]],[246.24,[-.07,-.05,.03],'out'],[246.6,[-.02,0,0]],[248,[-.03,0,0]]]).lungs([[245.8,.3],[246.2,.95,'out'],[247.5,.9],[248.5,0]]);
  const hx=c.prop('fur_scrap',null);hx.scale.setScalar(.5);a.hold('L',hx,{pos:[0,.02,.02],rot:[1.2,0,0]});const nd=c.prop('needle',null);a.hold('Rc',nd);a.shape('R','needle');
  a.contact('R',{ref:'palm',shape:'needle',at:L(-.07,.62,.29),f:L.d(.55,-.10,.75),n:L.d(.55,-.75,-.25),w:[[246.12,0],[246.26,1],[250,1]]});// the needle stops in the air
  const A0=[.10,1.16,-.12],H=[-.835,1.03,.235],t1=246.18,t0=245.88;c.before(t=>{const u=(t-t0)/(t1-t0);if(u<1)put(b,A0.map((x,i)=>mix(x,H[i],u)+(i==1?.05*u*(1-u)*4:0)),t*13,t*9);else{const q=t-t1,y=1.03+.30*q-4.9*q*q;put(b,[-.835+.62*Math.min(q,.46),Math.max(.03,y),.235+1.45*Math.min(q,.46)],t1*13+Math.min(q,.46)*6,y>.03?t1*9+q*7:0)}});
  // the cat had the best seat: the crate beside the post
  v.path([{t:240,x:-1.22,z:.06,yaw:.7},{t:246.30,x:-1.22,z:.06,yaw:.7},{t:246.62,x:-1.02,z:.62,yaw:.35},{t:247.0,x:-.95,z:1.35},{t:247.5,x:-1.1,z:2.3}],{gait:'gallop'}).pose('sit').pose('startle',{t:246.19,blend:.05}).pose('stand',{t:246.38,blend:.08}).ears(1,{t:246.2,blend:.06}).look(a).look([-.8,1.0,.3],{t:246.2,blend:.06});c.before(t=>{const u=cl((t-246.36)/.26);v.lift=t<246.36?.355:.355*(1-u*u)+.10*Math.sin(u*PI)})},
 camera:rig([{t:245.9,pos:[.40,.62,1.88],target:[-.66,.62,.36],fov:36,focus:()=>[-.42,.86,.46]},{t:248.9,pos:[.32,.62,1.74],target:[-.60,.62,.38],fov:33}],{hand:.12,shakes:[{t:246.18,a:.5}]}),post:{aperture:.2,shadow:[-.6,.5,.4,1.6]}},
/* 08 she picks it up as she would pick up a dropped spool. One bent leaf; the palm irons it (250.30) */
{id:'s06_08',beats:['s06b03'],t0:248.875,t1:251.1,...TENT,relight:{sunI:.03,rimI:1.05,rimC:W,rimD:[40,26]},
 async setup(c){const a=await c.actor('ada_indoor');braids(a).wear(.5);const b=openBook(c),x=-.62,z=.34,y=.85,L=loc(x,z,y);
  const B=t=>{const u=EASE.ss(cl((t-249.05)/.80));const p=L(.0,.045,.42),q=L(.0,.40,.29);return p.map((v,i)=>mix(v,q[i],u))},TL_=t=>.16*sm(249.1,249.85,t);c.before(t=>{put(b,B(t),y+PI+.30*(1-sm(249.05,249.8,t)),TL_(t));b.bend(1-sm(250.28,250.80,t))});
  a.place(x,z,y).pose('heels').emotion('sad',.4).look(t=>{const p=B(t);return[p[0],p[1]+.10,p[2]]}).key('sp',[[248.8,[.34,0,0]],[249.05,[.34,0,0]],[249.85,[.08,0,0]]]).lungs([[248.9,0],[249.9,.7],[251.1,.1]]);
  const pg=t=>page(L,[0,B(t)[1],mix(.42,.29,EASE.ss(cl((t-249.05)/.80)))],TL_(t));
  bookHands(a,{at:B,width:.25,n:t=>pg(t).d(0,0,1),up:t=>pg(t).d(0,1,0),sides:['L'],low:.03,w:[[248.7,0],[249.0,1],[260,1]]});
  bookHands(a,{at:B,width:.25,n:t=>pg(t).d(0,0,1),up:t=>pg(t).d(0,1,0),sides:['R'],low:.03,w:[[248.7,0],[249.0,1],[249.95,1],[250.2,0]]});
  palmOn(a,{side:'R',shape:'flat',at:t=>{const q=sm(250.28,250.80,t);return pg(t)(mix(.028,.088,q),mix(-.060,-.038,q),.026+.05*(1-sm(250.08,250.28,t))+.05*sm(250.85,251.1,t))},f:t=>pg(t).d(-.25,.95,.05),n:t=>pg(t).d(0,0,-1),w:[[249.95,0],[250.22,1],[260,1]]})},
 camera:rig([{t:248.9,pos:[.16,.72,1.20],target:[-.38,.36,.56],fov:38,focus:[-.4,.3,.55]},{t:250.0,pos:[.14,.92,1.14],target:[-.42,.52,.50],fov:36,focus:()=>[-.41,.42,.55]},{t:251.1,pos:[.13,.92,1.12],target:[-.42,.53,.50],fov:34}],{hand:.08}),post:{aperture:.15,shadow:[-.5,.2,.4,1.2]}},
/* 09 the book goes back where he can reach it (251.79), the cup comes nearer (252.43). He looks at the wall; then at the book; then he has nowhere to look. Her diary starts over his face */
{id:'s06_09',beats:['s06b03','s06b04'],t0:251.1,t1:253.9,...TENT,relight:{lmG:2.3,lmTint:[.66,.86,1.30],sunI:.03,rimI:1.3,rimC:W,rimD:[28,22]},step:24,
 async setup(c){const k=await c.actor('knight_weak'),a=await c.actor('ada_indoor'),pm=c.set.pm;braids(a).wear(.5);bedKnight(c,k,{raise:.34});furs(c,k);fire(c,.6);c.hide(pm.book,pm.diary,pm.pencil,pm.cup2,pm.bible,pm.pan,...pm.tins);
  k.emotion('angry',.45).emotion('sad',.7,{t:251.95,blend:.8}).emotion('sad',1.05,{t:252.8,blend:.8});k.look([1.85,1.15,.4]).look([.80,.92,.2],{t:252.02,blend:.4,blink:false}).look([1.22,.70,.35],{t:252.92,blend:.55});k.lungs([[251.1,.6],[251.9,.5],[252.7,.9],[253.8,0]]).face_('MM',[[252.6,0],[253.1,.4]]).face_('lid',[[252.9,0],[253.4,.18]]);
  const L=loc(.27,-.70,1.95);a.place(.27,-.70,1.95).pose('kneelBoth').emotion('sad',.35).look([.70,.42,-.95]).look(k,{t:252.75,blend:.4});a.key('sp',[[251.1,[.16,0,0]],[251.75,[.26,0,0]],[252.5,[.22,0,0]],[253.2,[.02,0,0]]]).lungs([[252.5,.3],[253,.8],[253.9,.1]]);
  const b=c.prop('book'),B=t=>{const u=EASE.ss(cl((t-251.1)/.69));return[mix(.52,.70,u),mix(.60,.420,EASE.in(cl((t-251.1)/.69))),mix(-.72,-.86,u)]};c.before(t=>put(b,B(t),2.45,0,PI/2));
  a.contact('R',{ref:'palm',shape:'book',at:t=>{const p=B(t),w=sm(251.85,252.15,t);return[p[0]-.02-.10*w,p[1]+.032+.06*w,p[2]+.03+.05*w]},f:[.80,-.12,-.45],n:[.05,-1,0],w:[[0,1],[252.1,1],[252.7,0]]});
  const C0=[.50,.44,-1.06],K=t=>{const u=EASE.out(cl((t-252.40)/.45));return[mix(.50,.545,u),.44,mix(-1.06,-.90,u)]};c.hide(pm.cup);const cup=c.prop('tin_cup_water');mug(c,a,'L',cup,K,{out:[.55,0,-.83],w:[[251.75,0],[252.2,1],[252.9,1],[253.3,0]]})},
 camera:rig([{t:251.1,pos:[.60,1.06,.92],target:[.90,.69,-.90],fov:31,focus:()=>[.75,.55,-.86]},{t:252.5,pos:[.61,1.05,.88],target:[.92,.69,-.90],fov:30,focus:()=>[1.28,.86,-.8]},{t:253.9,pos:[.64,1.03,.76],target:[1.02,.80,-.88],fov:25,focus:()=>[1.28,.86,-.8]}],{hand:.05}),post:{aperture:.12,shadow:[.9,.5,-.8,1.6]}},
/* 10 "for a woman to take four men's place": what that is, in kilos. Wind, wood, one step at a time */
{id:'s06_10',beats:['s06b04'],t0:253.9,t1:257.3,set:'beach_camp',state:'winter_haul',step:24,face:{gain:.8,skin:[1.12,1,.80,.75]},relight:{rimI:.9,rimC:[1,.88,.76],rimD:[-70,16]},
 async setup(c){const a=await c.actor('ada_island');a.hood(true);a.mittens(true);a.wear(.5);const A=[3.0,6.72],B=[.55,5.72],y0=Math.atan2(B[0]-A[0],B[1]-A[1]);
  a.path([{t:252.6,x:A[0]+1.0,z:A[1]+.42,yaw:y0},{t:253.6,x:A[0],z:A[1]},{t:260.0,x:A[0]+(B[0]-A[0])*1.6,z:A[1]+(B[1]-A[1])*1.6}],{gait:'walk',stride:1.12}).pose('haulShoulder').emotion('determined',.9).emotion('afraid',.35,{t:255.6,blend:.5}).look([-4,.55,4.4]).look([-6,1.0,7.6],{t:255.5,blend:.5});
  const P=t=>((t-254.35)/.75)*2*PI;a.key('sp',[[0,[.16,0,0]]]);c.a=a;a.sw.push(()=>{});a.lay.push((t,p)=>{const q=Math.cos(P(t));p.sp=[p.sp[0]+.05*q,p.sp[1]+.04*Math.sin(P(t)/2),p.sp[2]];p.hd=[p.hd[0]-.03*q,p.hd[1],p.hd[2]+.03*Math.sin(P(t)/2)]});a.face_('squint',[[0,.5]]).face_('AA',[[254.2,0],[254.45,.22],[254.8,.02],[255.1,.24],[255.5,.02],[255.9,.25],[256.3,.02],[256.65,.25],[257,.05]]);
  const sl=c.prop('wood_sled'),ln=c.add(makeLine(.006,0x9c8a68,20)),l2=c.add(makeLine(.006,0x9c8a68,12));
  c.after(t=>{const r=a._root(t),r2=a._root(t-.35),ye=Math.atan2(r.x-r2.x,r.z-r2.z),f=[Math.sin(y0),Math.cos(y0)],j=.035*Math.cos(P(t)-.5);const x=r.x-f[0]*(1.75-j),z=r.z-f[1]*(1.75-j);put(sl,[x,c.ground(x,z)+.01,z],y0,.012*Math.sin(t*5),.012*Math.sin(t*3.3));const ring=V(0,.19,.71).applyMatrix4(sl.matrixWorld),h=a.sock.R.getWorldPosition(V()),s=V().setFromMatrixPosition(a.B.upperarm_r.matrixWorld);s.y+=.05;s.x-=f[0]*.06;s.z-=f[1]*.06;ln.set(ring,s,.05-.03*Math.cos(P(t)));l2.set(s,h,-.01)});
  const br=c.add(plume(16,{size:.05,grow:.35,rise:.10,life:.9,wind:[2.6,.0,.6],spread:.04,a:.4,seed:4}));c.after(t=>{const m=a.at('mouth');br.position.set(m.x-.04,m.y,m.z+.02);br.set(t,[1,1,1.02],.10+.12*Math.max(0,Math.sin(P(t)-.6)))});c.tracks([[a,'foot']],[])},
 camera:(()=>{const r=rig([{t:253.9,pos:[-1.35,.62,7.25],target:[1.55,.76,6.05],fov:31},{t:257.3,pos:[-1.95,.62,6.95],target:[.85,.78,5.80],fov:26}],{hand:.30});return(t,c)=>{const o=r(t),p=c.a._root(t-.15);const u=sm(254.5,257,t);o.target=[p.x+mix(.42,.20,u),mix(.76,.90,u),p.z+.12];return o}})(),post:{shadow:[1.2,.4,6,3.4],aperture:.1},text:[{kind:'label',text:'Ada’s diary, April 1923',t0:254.05,t1:257.2}]},
/* 11 four pegs, one coat, and the shadow of the person who does the work of all of them */
{id:'s06_11',beats:['s06b04'],t0:257.3,t1:258.75,...TENT,relight:{sunI:.03,rimI:.95,rimC:W,rimD:[80,24]},step:24,cast:[],
 async setup(c){const a=await c.actor('ada_indoor');a.place(SX,SZ,SY).pose('sitGround');fire(c,1.1)},
 camera:rig([{t:257.3,pos:[1.05,1.12,1.02],target:[-1.65,1.18,1.00],fov:31},{t:258.8,pos:[.95,1.12,1.02],target:[-1.65,1.18,1.00],fov:31}],{hand:.05}),post:{aperture:.05,shadow:[-1,.8,.6,2.4]}},
/* 12 "if she dies, she writes": the pencil stops on her sister. She goes into the bag for the only answer she has */
{id:'s06_12',beats:['s06b05'],t0:258.75,t1:261.0,...TENT,relight:{lmG:2.2,lmTint:[.85,.94,1.15],sunI:.03,rimI:.70,rimC:W,rimD:[70,18]},step:24,
 async setup(c){const a=await c.actor('ada_indoor');stoveSeat(c,a);fire(c,.36);a.look(PG(.03,.10,.02)).look(S(-.25,.10,.22),{t:260.42,blend:.35}).emotion('sad',.45);
  lap(c,a,[[258.4,259.35,-.01,.062],[259.55,260.02,-.024,.040]],[[0,1],[260.2,1],[260.5,0]]);
  const kit=c.prop('canvas_sack');kit.scale.setScalar(.36);put(kit,S(-.27,.02,.24),.5);c.after(t=>{const q=a.sock.Rc.children[0];if(q)q.visible=t<260.72});
  a.contact('R',{ref:'palm',shape:'rest',at:t=>curve([[260.2,PG(.09,-.07,.09)],[260.7,S(-.23,.34,.23)],[261.0,S(-.26,.235,.25)]],t),f:S.d(-.1,-.9,.45),n:S.d(-.9,.1,-.1),w:[[260.2,0],[260.5,1]]});a.key('sp',[[260.3,[0,0,0]],[260.9,[.08,-.10,0]]]).lungs([[258.8,.4],[260.0,.1],[260.3,.8],[261,.7]])},
 camera:rig([{t:258.75,pos:[.46,.62,-1.02],target:[-.33,.46,-.80],fov:31,focus:()=>[-.35,.5,-.83]},{t:261,pos:[.42,.60,-1.02],target:[-.33,.45,-.80],fov:29}],{hand:.06}),post:{aperture:.2,shadow:[-.4,.3,-.8,1.6]}},
/* 13 "...raise Bennett": his foot, two years old. Her hand covers it completely */
{id:'s06_13',beats:['s06b05'],t0:261.0,t1:262.95,...TENT,relight:{sunI:.03,rimI:.62,rimC:W,rimD:[175,58]},step:24,
 async setup(c){const a=await c.actor('ada_indoor');stoveSeat(c,a);a.emotion('sad',.6).look(PG(0,0,0));foot(c,a,260.85,261.72)},
 camera:rig([{t:261,pos:S(-.02,.80,.56),target:S(-.012,.31,.255),fov:26},{t:263,pos:S(-.02,.78,.52),target:S(-.010,.31,.25),fov:22}],{hand:.05}),post:{shadow:[-.4,.3,-.8,1.0]}},
/* 14 "I must stay alive": said to the fire. A log settles (265.66); the eyes go up and find something */
{id:'s06_14',beats:['s06b06'],t0:262.95,t1:266.0,...TENT,relight:{lmG:1.7,lmTint:[.62,.84,1.36],sunI:.03,rimI:.24,rimC:W,rimD:[150,16]},step:24,
 async setup(c){const a=await c.actor('ada_indoor');stoveSeat(c,a);fire(c,.30);c.speak(a,'s06b06',{accents:.7,mouth:.75});
  a.look([-.12,.30,-1.45]).look(RIFLE,{t:265.70,blend:.40,blink:false});a.stare(263.0,264.2).stare(264.6,267);a.emotion('sad',.45).emotion('worried',.4,{t:263.6,blend:.6}).emotion('determined',.55,{t:265.2,blend:.7});a.lungs([[262.9,.5],[263.75,.8],[265.1,0],[265.7,.35],[265.86,.85,'out'],[266.2,.8]]);a.key('hd',[[265.62,[0,0,0]],[265.72,[-.03,0,0],'out'],[266.1,[0,0,0]]])},
 camera:rig([{t:262.95,pos:[.10,.54,-1.50],target:[-.37,.60,-.77],fov:23,focus:()=>[-.35,.62,-.84]},{t:266,pos:[.07,.55,-1.46],target:[-.37,.61,-.78],fov:19}],{hand:.06}),post:{aperture:.35,shadow:[-.4,.4,-.8,1.2]}},
/* 15 "I will live": over the man asleep, to the thing he said she could not be trusted with */
{id:'s06_15',beats:['s06b06'],t0:266.0,t1:267.55,...TENT,relight:{lmG:2.1,lmTint:[.62,.84,1.36],sunI:.03,rimI:.55,rimC:W,rimD:[-60,20]},step:24,cast:[],
 async setup(c){const k=await c.actor('knight_weak');bedKnight(c,k,{raise:.14});furs(c,k,{z1:1.36});k.eyes(1).look([1.32,1.6,-.2]).lungs([[266,.1],[267,.7],[268,.1]],.8)},
 camera:rig([{t:266.0,pos:[-.02,.98,-.20],target:[1.34,.74,-.55],fov:31,focus:[1.4,.9,.0]},{t:266.25,pos:[-.02,.98,-.20],target:[1.34,.75,-.50],fov:31},{t:267.1,pos:[.06,1.02,.10],target:[1.72,1.12,.96],fov:31,ease:'s'},{t:267.6,pos:[.09,1.03,.16],target:[1.72,1.14,1.02],fov:29}],{hand:.10}),post:{aperture:.05,shadow:[1,.6,.2,2.2]}},
/* 16 "I will not let Bennett have stepmother": his foot against her chest, the other hand on the rifle */
{id:'s06_16',beats:['s06b06'],t0:267.55,t1:271.105,...TENT,relight:{sunI:.03,rimI:1.0,rimC:W,rimD:[-120,14]},step:24,
 async setup(c){const a=await c.actor('ada_indoor');braids(a).wear(.5);const x=1.45,z=1.46,y=3.0,L=loc(x,z,y);a.place(x,z,y).pose('stand').emotion('sad',.35).emotion('determined',.8,{t:268.5,blend:.6}).emotion('determined',1.05,{t:270.0,blend:.4});c.speak(a,'s06b06',{accents:.9,mouth:.75});
  a.look(L(.05,.60,.35)).look([1.80,1.20,.95],{t:268.72,blend:.45});a.stare(268.9,271.2).lungs([[267.5,.2],[267.7,.7],[269.2,.35],[270.0,.05],[270.35,.85],[271.1,.7]]);
  const f=c.prop('foot_outline');f.scale.set(.66,1,.66);const F=L(.02,.880,.135);c.before(()=>put(f,F,y,PI/2-.18,0));a.contact('L',{ref:'palm',shape:'flat',at:L(.05,.862,.150),f:L.d(-.85,.35,.05),n:L.d(-.05,-.05,-1)});
  palmOn(a,{side:'R',shape:'wrap',at:t=>{const u=EASE.ss(cl((t-269.95)/.62)),A=L(-.20,.62,.10),B=[1.735,1.268,1.21];return A.map((v,i)=>mix(v,B[i],u)+(i==1?.03*Math.sin(u*PI):0))},f:t=>{const u=sm(270,270.5,t);return[mix(.2,.80,u),mix(-.9,.1,u),mix(-.2,-.35,u)]},n:t=>{const u=sm(270,270.5,t);return[mix(.6,.15,u),mix(-.1,-1,u),mix(-.5,0,u)]}})},
 camera:rig([{t:267.55,pos:[.72,1.12,.42],target:[1.52,1.08,1.36],fov:35,focus:()=>[1.44,1.12,1.4]},{t:270,pos:[.75,1.13,.46],target:[1.53,1.10,1.35],fov:33},{t:271.1,pos:[.76,1.13,.47],target:[1.55,1.12,1.34],fov:32}],{hand:.06}),post:{aperture:.12,shadow:[1.4,.9,1.4,1.4]}},
];
/** the paper outline taken out, looked at, covered: t0 = it arrives, t1 = the hand starts to come down */
function foot(c,a,t0,t1){const Q=page(S,[-.005,.300,.265],.30),d=c.prop('ada_diary_open');put(d,S(-.005,.300,.265),SY+PI,.30,0);c.hide(c.set.pm.adaDiary);const f=c.prop('foot_outline');f.scale.set(.50,1,.50);const got=t=>EASE.out(cl((t-t0)/.55));
 c.before(t=>{const u=got(t),p=Q(.0+.11*(1-u),.0-.05*(1-u),.012+.06*(1-u));put(f,p,SY+PI+.06-.35*(1-u),.30+.15*(1-u),0)});const lay=t=>sm(t1,t1+.5,t);
 a.contact('R',{ref:'palm',shape:'flat',at:t=>{const u=got(t),v=lay(t),q=sm(t0+.55,t0+.85,t);const A=Q(mix(.19,.080,u),mix(-.09,-.045,u),mix(.075,.028,u)),B=Q(.075,-.060,.075),C=Q(.002,.022,.022);return A.map((x,i)=>mix(mix(x,B[i],q),C[i],v))},f:t=>Q.d(mix(-.45,-.04,lay(t)),.95,mix(-.05,.0,lay(t))),n:t=>Q.d(mix(-.25,0,lay(t)),0,-1)});
 bookHands(a,{at:Q(0,0,0),width:.185,n:Q.d(0,0,1),up:Q.d(0,1,0),sides:['L'],low:.03});return f}
