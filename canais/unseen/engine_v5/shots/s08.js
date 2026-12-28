// Scene 8. The goodbye. Very little moves. He is screen right, she is screen left, as in every scene by this bed.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,plume,makeLine}from'./core.js';
import{holdHands,palmOn}from'../chars/char.js';
import{noBars,mug,furs,bedKnight,loc,put,ride,page,braids,cupHand}from'./kit_bed.js';
const JUNE={set:'tent',state:'june_light',catch:.8},TWO={set:'tent',state:'second_tent_june',catch:.8};
// midnight sun through canvas: lower, warmer and quieter than the goose
const NIGHT={sun:[-52,7],sunI:3.4,sunC:[1,.62,.36],grade:{exposure:.74,contrast:1.10,sat:1.04,vignette:.34}};
const F=(az,I=.8,el=16)=>({...NIGHT,rimI:I,rimC:[1,.82,.64],rimD:[az,el]});
const KX=1.16,AX=.60,AZ=-.78,AY=1.12,A=loc(AX,AZ,AY);
const arr=v=>[v.x,v.y,v.z];
const bed=(c,k,raise,o={})=>{noBars(c);bedKnight(c,k,{x:KX,raise:Array.isArray(raise)?raise:[[0,raise],[1e6,raise]],...o});return furs(c,k)};
/** her left hand under the back of his head, the mug by its handle in her right; u(t) = mug at the lips */
const nurse=(c,a,k,cupAt,tip)=>{const cup=c.prop('tin_cup_water');c.hide(c.set.pm.cup,c.set.pm.cup2);const C=t=>{const m=k.at('mouth'),u=cupAt(t);return[mix(.80,m.x-.034,u),mix(.665,m.y-.030,u),mix(-.40,m.z+.044,u)]};
 mug(c,a,'R',cup,C,{out:[.66,0,-.75],tip:t=>cupAt(t)*tip(t),axis:[-.55,0,-.84]});a.elbow('R',[-.15,-1,.25]);return{cup,C}};
const headHand=(a,k,w)=>palmOn(a,{side:'L',shape:'bowl',at:()=>{const q=V().setFromMatrixPosition(k.B.head.matrixWorld);return[q.x-.085,q.y+.035,q.z-.030]},f:[.62,.30,-.72],n:[.62,.62,.45],w});
/** two hands on the fur between them; his is pale and slow, hers comes over it, closes, presses once and lets the thumb go on */
const HX=.99,HZ=-.10,HY=.722;
const joined=(c,a,k,{come=[-1e8,-1e8],go,sq=[]}={})=>{const G=go||(()=>1);k.contact('R',{ref:'palm',shape:'rest',at:t=>[HX-.075*G(t)+.075,HY+.022*(1-G(t))+.004*Math.sin(G(t)*PI),HZ],f:[-.62,-.10,.76],n:[0,-1,0]});k.elbow('R',[-.6,-.6,-.5]);
 holdHands(a,k,{a:'R',b:'R',along:.70,slant:.12,pat:.0,w:come[0]<0?[[-1e8,1]]:[[come[0],0],[come[1],1]]});if(sq.length)a.lay.push((t,p)=>{});a.sqz=sq};
const MORN={sun:[-24,24],rimI:.9,rimC:[1,.95,.90],rimD:[70,18],grade:{exposure:.88,sat:.92}};
export const shots=[
/* 00 two weeks later. The same mug, empty; the shell of an egg; the light has moved. It wasn't enough */
{id:'s08_00',beats:['s08b01'],t0:301.21,t1:303.45,...JUNE,relight:F(20,1.0,34),step:24,cast:[],
 async setup(c){const pm=c.set.pm;c.hide(pm.book,pm.pencil,pm.cup,pm.cup2,pm.diary);const a=await c.actor('ada_indoor');braids(a).wear(.75);const cup=c.prop('tin_cup_water'),A=c.prop('eggshellA'),B=c.prop('eggshellB');put(A,[.49,.424,-1.20],.6,2.9,.2);put(B,[.60,.434,-1.13],1.9,.35,.1);
  const C=t=>{const u=EASE.ss(cl((t-302.66)/.85));return[mix(.66,.44,u),mix(.442,.58,u)+.02*Math.sin(u*PI),mix(-1.10,-.86,u)]};a.place(.16,-.72,2.0).pose('kneelBoth').look(t=>C(t));mug(c,a,'R',cup,C,{out:[.60,0,-.80],w:[[301.75,0],[302.45,1]]});
  const dp=c.add(new T.Mesh(new T.SphereGeometry(.0032,10,8),new T.MeshStandardMaterial({color:0xcfe0ea,roughness:.05})));c.after(t=>{dp.visible=false})},
 camera:rig([{t:301.2,pos:[.98,.80,-.42],target:[.55,.47,-1.10],fov:29,focus:[.60,.44,-1.12]},{t:303.5,pos:[.96,.79,-.46],target:[.50,.50,-1.04],fov:28}],{hand:.05}),post:{aperture:.35,shadow:[.6,.5,-1.0,1.0]},text:[{kind:'label',text:'June 22, 1923',t0:301.6,t1:303.4,out:.3}]},
/* 01 She goes in under his neck like under a sleeping child, waits for his breath, lifts. One drop (306.06). Held */
{id:'s08_01',beats:['s08b01'],t0:303.45,t1:307.05,...JUNE,relight:F(28,1.0),step:24,
 async setup(c){const a=await c.actor('ada_indoor'),k=await c.actor('knight_dying');braids(a).wear(.75);
  bed(c,k,[[0,.18],[304.35,.18],[305.35,.36]]);k.eyes(.30).emotion('sad',.4).look([1.10,1.5,.3]).lungs([[303,0],[304.1,.7],[305.6,.1],[306.7,.4]]);k.face_('AA',[[305.55,0],[305.9,.20],[306.4,.16],[306.7,0]]).face_('MM',[[306.6,0],[306.8,.45],[307,.2]]).key('hd',[[306.55,[0,0,0]],[306.75,[.05,0,0]],[306.95,[0,0,0]]]);
  a.place(AX,AZ,AY).pose('kneelBoth').emotion('sad',.45).look(k).key('sp',[[303.2,[.10,0,0]],[304.0,[.20,.04,0]],[305.4,[.10,.02,0]]]).lungs([[303.4,.6],[304.2,.7],[305.5,0],[306.6,.5]]);tired(a);
  nurse(c,a,k,t=>EASE.ss(cl((t-305.0)/.72)),t=>.40*sm(305.80,306.1,t)*(1-sm(306.5,306.85,t)));headHand(a,k,[[303.45,0],[304.1,1]])},
 camera:rig([{t:303.4,pos:[.86,.98,.34],target:[.93,.82,-.80],fov:33,focus:()=>[1.05,.9,-.78]},{t:307.05,pos:[.86,.98,.18],target:[.94,.86,-.80],fov:29}],{hand:.05}),post:{aperture:.2,shadow:[.9,.6,-.7,1.6]}},
/* 03 what he wrote about her, by the bed, where she can read it */
{id:'s08_03',beats:['s08b01'],t0:307.05,t1:309.0,...JUNE,relight:F(20,1.1,40),cast:[],
 async setup(c){const pm=c.set.pm;c.hide(pm.diary,pm.book,pm.pencil,pm.cup,pm.cup2);const d=c.prop('diary_open'),g=c.prop('knight_page_feb10');put(d,[.58,.402,-1.10],-.35);g.scale.set(.66,1,.72);const s=loc(.58,-1.10,-.35);put(g,s(.056,.4165,.0),-.35);const p=c.prop('pencil');put(p,s(-.05,.421,.02),.5,PI/2)},
 camera:rig([{t:307,pos:[.44,.74,-.86],target:[.62,.41,-1.12],fov:24},{t:308.9,pos:[.47,.72,-.88],target:[.625,.41,-1.125],fov:20}],{hand:.04}),post:{shadow:[.6,.4,-1.1,.9]}},
/* 04 "the woman" hears him breathe in to speak. A tear, both hands busy */
{id:'s08_04',beats:['s08b01','s08b02'],t0:309.0,t1:311.0,...JUNE,relight:F(75,1.0),step:24,
 async setup(c){const a=await c.actor('ada_indoor'),k=await c.actor('knight_dying');braids(a).wear(.75);bed(c,k,.36);k.eyes(.3);c.a=a;a.place(AX,AZ,AY).pose('kneelBoth').emotion('sad',.55).look([1.0,.92,-.45]).look(k,{t:310.35,blend:.35,blink:false}).cry(.40,{t:307.4,blend:1.8}).stare(308.6,309.5).stare(310.2,311.2);a.face_('browUpL',[[310.35,0],[310.6,.25]]).face_('browUpR',[[310.35,0],[310.6,.25]]).lungs([[309,.1],[309.5,.75],[310.2,.3],[310.7,.7]]);nurse(c,a,k,t=>0,t=>0);headHand(a,k,[[0,1]])},
 camera:rig([{t:309,pos:[1.16,1.08,-.06],target:[.70,.88,-.70],fov:24,focus:()=>[.62,.94,-.68]},{t:311,pos:[1.14,1.07,-.09],target:[.70,.89,-.70],fov:22}],{hand:.05}),post:{aperture:.35,shadow:[.7,.8,-.7,1.1]}},
/* 05 from where she is: the eyes come back from very far, find her, and use her name */
{id:'s08_05',beats:['s08b02'],t0:311.0,t1:314.55,...JUNE,relight:F(-25,1.0),step:24,catch:1,catchAt:[.13,.06],
 async setup(c){const k=await c.actor('knight_dying'),a=await c.actor('ada_indoor');bed(c,k,.36);a.place(.42,-.66,1.2).pose('kneelBoth');k.eyes(.55).eyes(.22,{t:311.0,blend:.5}).emotion('neutral',.4).emotion('worried',.45,{t:311.7,blend:.7}).emotion('relieved',.35,{t:313.4,blend:.5});
  k.look([1.10,1.6,.2]).look([.80,1.22,-.10],{t:311.05,blend:.5,blink:false});k.stare(311.3,314.6);c.speak(k,'s08b02',{accents:.3,mouth:.42});k.lungs([[310.6,.1],[311.05,.55],[312.8,0],[313.45,.45],[314.5,0]]).face_('browUpR',[[313.4,0],[313.75,.25]]).face_('browUpL',[[313.4,0],[313.75,.25]]).key('hd',[[313.4,[0,0,0]],[313.9,[-.03,.04,0]]]);c.k=k},
 camera:(()=>{const r=rig([{t:311,pos:[.80,1.22,-.02],target:[1.2,.95,-.72],fov:19},{t:314.55,pos:[.81,1.21,-.05],target:[1.2,.95,-.72],fov:16.5}],{hand:.04});return(t,c)=>{const o=r(t),m=eyesOf(c.k);o.roll=(o.roll||0)+.26;o.target=[m[0]+.0,m[1]-.035,m[2]+.03];o.focus=m;o.aperture=.3;return o}})(),post:{shadow:[1.1,.7,-.7,1.0]}},
/* 06 her name. Nobody here has used it before. She tells the cup; then she makes herself look at him. Held */
{id:'s08_06',beats:['s08b02','s08b03'],t0:314.55,t1:320.2,...JUNE,relight:F(75,1.05),step:24,catch:1,
 async setup(c){const a=await c.actor('ada_indoor'),k=await c.actor('knight_dying');braids(a).wear(.75);bed(c,k,.36);c.a=a;a.place(AX,AZ,AY).pose('kneelBoth').emotion('sad',.50).emotion('sad',.75,{t:317.3,blend:.8});c.speak(a,'s08b03',{accents:.35,mouth:.8,brows:.5});
  a.look(k).look([.90,.76,-.40],{t:315.25,blend:.35}).look(k,{t:317.72,blend:.5,blink:false});a.cry(.40).cry(.9,{t:316.4,blend:1.4});a.stare(314.4,315.2).stare(317.6,319.4);a.blinkAt(319.6);
  a.face_('browUpL',[[314.5,.1],[314.85,.28],[315.4,.05]]).face_('browUpR',[[314.5,.1],[314.85,.28],[315.4,.05]]).face_('MM',[[317.0,0],[317.3,.45],[318.0,0]]).lungs([[314.4,.3],[314.8,.7],[315.2,.6],[315.75,.95],[316.9,.2],[317.5,.8],[318.15,.75],[319.2,0],[319.7,.35]]);a.key('hd',[[319.1,[0,0,0]],[319.8,[.05,0,.03]]]);
  nurse(c,a,k,t=>0,t=>0);headHand(a,k,[[0,1]])},
 camera:(()=>{const r=rig([{t:314.5,pos:[1.16,1.06,-.06],target:[.62,.86,-.72],fov:21},{t:320.2,pos:[1.10,1.03,-.10],target:[.62,.86,-.72],fov:18}],{hand:.04});return(t,c)=>{const o=r(t),m=eyesOf(c.a);o.target=[m[0]-.01,m[1]-.035,m[2]+.01];o.focus=m;o.aperture=.35;return o}})(),post:{shadow:[.7,.8,-.7,1.1]}},
/* 07 the last of his voice, used to be useful. On "some way" he looks at the light, not at her */
{id:'s08_07',beats:['s08b04'],t0:320.2,t1:324.1,...JUNE,relight:F(-15,1.0),step:24,
 async setup(c){const k=await c.actor('knight_dying'),a=await c.actor('ada_indoor');bed(c,k,.34);braids(a).wear(.75);a.place(.40,-.46,1.9).pose('kneelBoth').look(k).emotion('sad',.6);
  k.eyes(.10).emotion('neutral',.4).emotion('sad',.45,{t:322.3,blend:.6}).look([.82,1.12,.0]).look([1.05,1.25,1.4],{t:322.75,blend:.5,blink:false}).look([.82,1.10,.0],{t:323.5,blend:.45,blink:false});c.speak(k,'s08b04',{accents:.35,mouth:.75});k.lungs([[320,.1],[320.95,.75],[322.6,0],[323.05,.5],[324,0]]).key('hd',[[321.7,[0,0,0]],[321.95,[.04,0,0]],[322.3,[0,0,0]]]);a.lungs([[320,.5],[321.5,.1],[322.8,.7],[324,.2]])},
 camera:rig([{t:320.2,roll:0.18,pos:[.52,1.12,.42],target:[1.04,.88,-.70],fov:25,focus:()=>[1.12,.95,-.72]},{t:324.1,pos:[.55,1.12,.36],target:[1.05,.89,-.70],fov:22.5}],{hand:.05}),cast:['knight_dying'],post:{aperture:.3,shadow:[1.1,.7,-.7,1.4]}},
/* 08 an inch of fur. He goes as far as he can (325.8); she does the rest (326.45); she presses once (326.95), he answers with one finger. Both faces above their hands. Then the tent gets small around them */
{id:'s08_08',beats:['s08b04'],t0:324.1,t1:328.412,...JUNE,relight:F(20,1.15,22),step:24,ok:['EYES'],
 async setup(c){const k=await c.actor('knight_dying'),a=await c.actor('ada_indoor');bed(c,k,.34,{rh:false});braids(a).wear(.75);a.place(.60,-.46,1.35).pose('kneelBoth').look([HX-.05,HY,HZ]).look(k,{t:327.0,blend:.5,blink:false}).emotion('sad',.6).emotion('relieved',.35,{t:327.1,blend:.6}).cry(.35);
  k.eyes(.22).look([.80,.92,-.02]).look([.74,1.02,-.15],{t:327.0,blend:.5,blink:false});c.speak(k,'s08b04',{accents:.2,mouth:.9});k.eyes(.45,{t:327.5,blend:.7});a.lungs([[324,.2],[325.9,.8],[326.6,.2],[327.6,.6]]);
  const go=t=>.50*sm(324.5,325.10,t)+.50*sm(325.35,325.85,t);joined(c,a,k,{come:[325.95,326.45],go});
  // one squeeze: the hand rolls a little over his knuckles and sinks a few millimetres; his finger lifts against it
  a.key('cR',[[326.7,0],[326.95,.18],[327.35,.04]]);a.key('sp',[[325.9,[.10,0,0]],[326.45,[.22,.03,0]],[327.6,[.20,.03,0]]]);
  a.elbow('R',[-.35,-1,.25]);palmOn(a,{side:'L',at:[.80,.655,-.36],f:[.85,-.1,.3],shape:'rest'})},
 camera:rig([{t:324.1,pos:[.70,1.06,.86],target:[.91,.835,-.34],fov:32,focus:[HX-.05,HY,HZ]},{t:326.6,pos:[.72,1.04,.78],target:[.91,.845,-.34],fov:30.5,focus:[HX-.05,HY,HZ]},{t:327.15,pos:[.71,1.05,.82],target:[.91,.85,-.34],fov:31,focus:()=>[.95,.92,-.62]},{t:328.4,pos:[.10,1.18,1.62],target:[.72,.82,-.35],fov:40,ease:'s'}],{hand:.04}),post:{aperture:.15,shadow:[.7,.5,-.3,2.4]}},
/* 09 outside. She closes the door the way she closes a seam */
{id:'s08_09',beats:['s08b05'],t0:328.412,t1:331.0,set:'beach_camp',state:'june_morning',step:24,relight:MORN,
 async setup(c){const a=await c.actor('ada_island'),v=await c.actor('vic');knotting(c,a);
  v.path([{t:328.0,x:-4.05,z:.62},{t:330.55,x:-5.17,z:-.33,yaw:-2.2}],{gait:'walk'}).pose('sit',{t:330.75,blend:.5}).look(a)},
 camera:rig([{t:328.4,pos:[-2.45,.80,1.0],target:[-4.95,.70,-.42],fov:28},{t:331,pos:[-2.60,.80,.90],target:[-4.95,.70,-.42],fov:28}],{hand:0}),post:{aperture:.08,shadow:[-5.2,.6,-.4,2.6]}},
/* 09b "...he's gone." The second loop, the pull (332.04), and then there is nothing left to do with the hands */
{id:'s08_09b',beats:['s08b05'],t0:331.0,t1:333.445,set:'beach_camp',state:'june_morning',step:24,relight:MORN,
 async setup(c){const a=await c.actor('ada_island'),v=await c.actor('vic');knotting(c,a);v.place(-5.17,-.33,-2.2).pose('sit').look(a)},
 camera:rig([{t:331.0,pos:[-4.90,1.16,-.42],target:[-5.33,.87,-.64],fov:30,focus:[-5.36,.84,-.67]},{t:332.4,pos:[-4.90,1.16,-.42],target:[-5.33,.88,-.64],fov:29,focus:[-5.36,.84,-.67]},{t:333.2,pos:[-4.80,1.12,-.30],target:[-5.34,1.02,-.58],fov:36,focus:()=>[-5.34,1.05,-.5]}],{hand:.04}),post:{aperture:.25,shadow:[-5.3,.8,-.5,1.0]}},
/* 10 one finger, one key at a time */
{id:'s08_10',beats:['s08b06'],t0:333.445,t1:336.3,...TWO,relight:{rimI:.9,rimC:[1,.90,.76],rimD:[110,26]},step:24,ok:['EYES'],cast:['ada_indoor'],
 async setup(c){const a=await c.actor('ada_indoor');typing(c,a);a.emotion('sad',.3)},
 camera:rig([{t:333.4,pos:[-.80,.86,-.42],target:[-1.00,.55,-.02],fov:32},{t:336.3,pos:[-.80,.84,-.39],target:[-1.02,.56,-.02],fov:29}],{hand:.05}),post:{aperture:.15,shadow:[-.8,.5,0,1.0]},text:[{kind:'label',text:'Typed by Ada, June 23, 1923',t0:333.7,t1:336.3,out:.02}]},
/* 11 she stops, asks the calendar, and it tells her: today */
{id:'s08_11',beats:['s08b06'],t0:336.3,t1:339.05,...TWO,relight:{rimI:1.1,rimC:[1,.92,.80],rimD:[-48,12]},step:24,
 async setup(c){const a=await c.actor('ada_indoor');typing(c,a);c.speak(a,'s08b06',{accents:.4,mouth:.68});a.emotion('sad',.45).emotion('determined',.35,{t:337.9,blend:.6});a.look([-1.12,.66,-.02]).look([-.92,1.0,1.75],{t:337.12,blend:.4}).look([-1.12,.66,-.02],{t:338.12,blend:.4});a.lungs([[336.3,.2],[336.95,.7],[337.7,.1],[338.1,.6],[339,.1]])},
 camera:rig([{t:336.3,pos:[-1.34,.78,.52],target:[-.72,.70,-.02],fov:33,focus:()=>[-.72,.75,0]},{t:339,pos:[-1.32,.78,.49],target:[-.72,.71,-.02],fov:30}],{hand:.06}),post:{aperture:.35,shadow:[-.6,.6,0,1.2]}},
/* 12 the page stays in the machine, for whoever comes */
{id:'s08_12',beats:['s08b06'],t0:339.05,t1:340.671,...TWO,relight:{rimI:.9,rimC:[1,.90,.76],rimD:[110,30]},step:24,cast:[],
 async setup(c){const a=await c.actor('ada_indoor');typing(c,a)},
 camera:rig([{t:339,pos:[-.86,.83,-.10],target:[-1.10,.63,-.02],fov:42},{t:340.7,pos:[-.88,.83,-.09],target:[-1.12,.64,-.02],fov:38}],{hand:.04}),post:{shadow:[-.8,.5,0,1.0]}},
];
/** Ada at the closed flap, tying. Rope: two ends out of a loop on the canvas; first hitch done, second hitch closes at 332.04-332.19 */
function knotting(c,a){const x=-5.36,z=-.34,W=-.683,K=[x,.83,W];a.wear(.75);a.place(x,z,PI).pose('stand').emotion('sad',.45).look(K).look([x,.86,z-1],{t:332.55,blend:.4,blink:false});
 // hands: working the hitch, then apart along the canvas, then flat on it either side of the knot
 const p=t=>EASE.out(cl((t-331.90)/.28))*(1-sm(332.42,332.72,t)),q=t=>EASE.ss(cl((t-332.42)/.45)),w=t=>1-sm(331.7,331.9,t),ang=t=>t*4.4;
 const H=s=>t=>{const wo=w(t),cr=Math.cos(ang(t)+(s>0?0:2.4)),sn=Math.sin(ang(t)+(s>0?0:2.4));return[x+s*(.030+.012*cr*wo+.115*p(t)+.075*q(t)),K[1]+.010*sn*wo+.012*p(t)+.105*q(t),W+.040+.012*sn*wo-.026*q(t)]};
 for(const[S,s]of[['L',-1],['R',1]]){a.contact(S,{ref:'pinch',shape:'pinch',at:H(s),f:t=>[-s*mix(.62,.25,p(t)),.34,-.72],n:t=>[-s*.55,-.55,-.40],w:[[0,1],[332.42,1],[332.70,0]]});a.contact(S,{ref:'palm',shape:'flat',at:H(s),f:[-s*.12,.95,-.20],n:[0,0,-1],w:[[332.42,0],[332.70,1]]});a.elbow(S,[s*.75,-.8,.3])}
 a.key('sp',[[0,[.06,0,0]],[332.45,[.06,0,0]],[332.90,[.20,0,0],'in'],[333.4,[.22,0,0]]]).key('hd',[[0,[.02,0,0]],[332.45,[.02,0,0]],[332.90,[.14,0,0],'in']]).key('hip',[[332.4,[0,0,0]],[332.90,[0,0,.05]]]).eyes(1,{t:332.75,blend:.3}).lungs([[328.4,.2],[329.6,.6],[331,0],[331.85,.9],[332.4,.9],[333.4,0]]);a.face_('MM',[[331.7,0],[331.95,.5],[332.4,.2]]);
 // the rope
 const mt=new T.MeshStandardMaterial({color:0xa88e62,roughness:.95}),tube=r=>c.add(makeLine(r,0xa88e62,18)),lp=tube(.0042),e1=tube(.0042),e2=tube(.0042),t1=tube(.0042),t2=tube(.0042);
 for(const e of[-.028,.028]){const o=c.add(new T.Mesh(new T.TorusGeometry(.0085,.0026,10,24),new T.MeshStandardMaterial({color:0x6d5a3a,roughness:.5,metalness:.6})));o.position.set(K[0]+e,K[1]+.132,W+.003);o.castShadow=true}
 const kn=[0,1,2].map(i=>{const m=c.add(new T.Mesh(new T.TorusGeometry(.0092,.0047,10,26),mt));m.castShadow=true;return m});
 c.after(t=>{const tg=EASE.out(cl((t-331.95)/.22)),g=mix(1.75,1,tg),k=[K[0],K[1],W+.010];kn[0].position.set(k[0],k[1]+.004,k[2]);kn[0].rotation.set(.2,.5,.4);kn[0].scale.setScalar(1);kn[1].position.set(k[0]+.001,k[1]-.006,k[2]+.006*g);kn[1].rotation.set(-.3,-.6,1.2);kn[1].scale.setScalar(g);kn[2].position.set(k[0]-.001,k[1]-.012*g,k[2]+.008*g);kn[2].rotation.set(.4,.8*g,-.6);kn[2].scale.setScalar(g*.96);
  lp.set([k[0]-.028,k[1]+.13,W+.004],[k[0]-.004,k[1]+.006,k[2]],-.004);e1.set([k[0]+.028,k[1]+.13,W+.004],[k[0]+.004,k[1]+.006,k[2]],-.004);
  const u=q(t),hl=H(-1)(t),hr=H(1)(t),rl=[k[0]-.030,k[1]-.12,W+.014],rr=[k[0]+.034,k[1]-.135,W+.014],v=EASE.in(cl((t-332.42)/.12)),L=hl.map((q_,i)=>mix(q_,rl[i],v)),R=hr.map((q_,i)=>mix(q_,rr[i],v));t1.set([k[0]-.006,k[1]-.004,k[2]+.004],L,mix(.012,.0,tg)*(1-v)+.004*v);t2.set([k[0]+.006,k[1]-.004,k[2]+.004],R,mix(.012,.0,tg)*(1-v)+.004*v)})}
function tired(a){a.face_('lid',[[0,.12]])}
const lagE=(c,t)=>eyesOf(c.a)[1];
/** keys fall exactly on the clicks of cues.json */
const KEYS=[333.615,334.115,336.135,336.515,339.295,339.655,340.025];
function typing(c,a){braids(a).wear(.75);a.place(-.64,-.02,-PI/2).pose('heels');const tw=c.set.ps.typewriter,N=tw.userData.text.length;
 const n=t=>KEYS.filter(k=>t>=k+.03).length;c.before(t=>tw.userData.setTyped(t<338?26+n(t):t>340.32?N:N-4+n(t)-4));
 // fingertip on real keys (x -1.09 back row .. -1.01 front row), palm 9 cm behind it
 const key=i=>{const u=h1(i*2.9+1);return[-1.015-.07*u,.500+.040*u,-.02+(h1(i*1.7+3)-.5)*.17]};
 const tip=t=>{let i=KEYS.findIndex(k=>k+.10>t);if(i<0)i=KEYS.length;const T1=KEYS[i]??999,T0=KEYS[i-1]??0,A=key(i-1),B=key(Math.min(i,KEYS.length-1)),u=EASE.ss(cl((t-T0-.10)/Math.min(.32,Math.max(.12,T1-T0-.16)))),d=Math.max(...KEYS.map(k=>bump(t,k,.085,.12))),g=sm(340.25,340.65,t);return[mix(A[0],B[0],u)+.16*g,mix(A[1],B[1],u)+.034*(1-d)+.02*Math.sin(u*PI)*(u<1)-.06*g,mix(A[2],B[2],u)+.02*g]};
 a.grab('R',{at:t=>{const p=tip(t);return[p[0]+.070,p[1]+.054,p[2]+.004]},f:[-.84,-.50,-.04],n:[.50,-.85,.05],index:.06,curl:.82,thumb:.6,w:[[0,1]]});
 a.grab('L',{at:[-.86,.462,.13],f:[-.95,-.1,-.2],n:[0,-1,0],curl:.25,w:[[0,1]]}).look([-1.10,.62,-.02]).key('sp',[[0,[.16,0,0]]])}
