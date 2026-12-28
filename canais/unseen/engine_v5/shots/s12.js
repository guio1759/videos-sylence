// Scene 12. The same porch, the same frame, the same step, two years later. She keeps a promise; nobody says a word.
// Harbour = screen left (where she comes from), home = screen right. He is one step up, she kneels on the ground, exactly as in s02_17/18.
import{T,V,rig,LENS,orb,off,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,makeLine,plume,pairHug}from'./core.js';
import{loc,feet}from'./s02.js';
import{handOnBack,handOnShoulder,palmOn}from'../chars/char.js';
const DAY={set:'nome_porch',state:'sept1923_morning'},CARD={set:'beach_camp',state:'june_morning'};
const MASTER={pos:[3.35,1.35,5.1],target:[-1.15,.95,-1.6],fov:40};
const DF={rimI:.9,rimC:[1,.90,.78],rimD:[50,18]};
const BX=.0,BZ=.13;                                               // where he sits: the edge of the porch, in the middle, where she used to sit
const SL=[[.235,.625,.35],[.350,.605,.62]];                           // the slippers on the first step
const AX=.0,AZ=1.40;                                              // where she kneels
const sit=(b)=>{b.place(BX,BZ,.0).pose('sit',{seat:.36});feet(b,.02,.08);b.mountY=.18;return b};
const swing=(b,A)=>b.lay.push((t,p)=>{const a=A(t);p.st=p.st.map((q,i)=>[q[0],q[1]+a*.13*Math.sin(t*4.2+(i?PI:0)),q[2]]);p.lift=[a*(.9+.9*Math.sin(t*4.2)),a*(.9+.9*Math.sin(t*4.2+PI))]});
const vicIn=(v,a,x,z,yaw)=>{const L=loc(x,z,yaw),p=L(.0,0,.235);v.lift=.60;v.place(p[0],p[2],yaw-1.35).pose('held')};
/* the reunion: one performance, four cameras. He stands on the first step, she kneels on the ground. HUG = contact. Heads pass to opposite sides: hers to +x (the lens), his to -x */
const X0=-.06,Z0_=.62,HZ=1.22,HUG=479.72,UP=.175;
function meet(c,a,b,v){a.wear(.35);const s=c.slip=[c.prop('slipperL'),c.prop('slipperR')];
 const d=.285*a.k,sx=.090*a.k,hs=b.J.neck_01.y,hb=a.J.neck_01.y-a.hipRest+a.rest.l.ltu*.98+.035*a.k,x1=-sx,z1=HZ-d;
 b.path([{t:470,x:X0,z:Z0_,yaw:0},{t:478.98,x:X0,z:Z0_,yaw:0},{t:479.30,x:x1-.035,z:Z0_+.15,yaw:0},{t:479.68,x:x1,z:z1,yaw:0},{t:490,x:x1,z:z1,yaw:0}]);
 a.path([{t:470,x:0,z:AZ-.10,yaw:PI},{t:479.25,x:0,z:AZ-.10,yaw:PI},{t:479.66,x:0,z:HZ,yaw:PI,step:1},{t:490,x:0,z:HZ,yaw:PI}]).pose('kneelBoth',{t:474.55,blend:.85}).pose('hug',{t:479.22,blend:.62,on:'kneelBoth',dist:d,sx,sk:b.k,h:hs-.24*b.k,hd:[-.03,.10,.20]});
 // she comes up off her heels into him: the two heads end level (her knees are under the fur)
 a.mountY=t=>UP*EASE.s(cl((t-479.62)/.46))+.004*Math.sin(t*1.9)*sm(479.7,480.4,t);
 b.mountY=t=>.18*(1-EASE.in(cl((t-479.10)/.26)));b.pose('hugged',{t:479.30,blend:.50,dist:d,sx,h:hb-.01*a.k+.14,hd:[-.04,.30,.16]});
 handOnBack(a,b,{side:'L',u:.86,x:-.02*b.k,w:[[479.32,0],[479.78,1]]});handOnBack(a,b,{side:'R',u:t=>.42+.10*sm(480.9,481.8,t),x:.02*b.k,w:[[479.40,0],[479.86,1]]});
 // her hands: Vic goes down with the left; the right goes into the coat, out with the pair, down on the step
 const P=t=>curve([[475.75,[.07,.66,1.10]],[476.10,[.025,.735,1.115],'s'],[476.38,[.025,.735,1.115]],[476.78,[.17,.60,.86],'s'],[477.30,[.292,.330,.650],'s'],[477.52,[.292,.330,.650]],[478.0,[.115,.475,1.10]]],t);
 const iv=t=>sm(476.35,476.75,t);
 a.contact('R',{ref:'palm',shape:'wrap',at:P,f:t=>{const u=iv(t);return[mix(-.80,-.12,u),mix(.15,-.62,u),mix(-.10,-.78,u)]},n:t=>{const u=iv(t);return[mix(-.1,-.62,u),mix(0,-.45,u),mix(1,.10,u)]},w:[[475.45,0],[475.85,1],[478.9,1],[479.2,0]]});a.shape('R','open',{t:477.30,blend:.2}).shape('R','rest',{t:477.8,blend:.3});a.elbow('R',[.75,-.4,.5],{w:[[475.4,0],[475.8,1],[477.5,1],[478,0]]});
 a.contact('L',{ref:'palm',shape:'drape',at:t=>[-.055,.70+.004*Math.sin(t*2.2),1.115],f:[.86,.22,-.10],n:[.1,0,1],w:[[475.35,0],[475.75,1],[476.42,1],[476.80,0]]});a.elbow('L',[-.6,-.7,.3],{w:[[475.3,0],[475.7,1],[476.42,1],[476.8,0]]});
 c.after(t=>{const h=a.sock.R.getWorldPosition(V());s.forEach((o,i)=>{const u=iv(t),k=sm(477.10,477.30,t),q=[SL[i][0],.236,SL[i][1]];o.visible=t>476.36;o.position.set(mix(h.x+(i?.036:-.036),q[0],k),mix(h.y-.062,q[1],k),mix(h.z-.01,q[2],k));o.rotation.set(mix(mix(-.9,-.25,u),0,k),mix(.6,SL[i][2],u),0,'YXZ')})});
 if(v){v.path([{t:475.2,x:.12,z:1.62,yaw:.6},{t:476.1,x:.18,z:1.80,yaw:.6},{t:476.95,x:.18,z:1.80,yaw:2.6}]).pose('sit',{t:476.3,blend:.5}).look([.25,.4,.7],{t:476.8,blend:.3});c.before(t=>{v.lift=.22*(1-EASE.in(cl((t-475.2)/.24)))})}
 a.look([.05,.66,1.0]).look(()=>[X0,1.32,.72],{t:475.9,blend:.3}).look([.29,.28,.62],{t:476.5,blend:.3}).look(()=>[X0,1.30,.72],{t:477.35,blend:.4}).look([.10,1.02,.2],{t:479.55,blend:.45,blink:false}).emotion('sad',.4).face_('smile',[[475.3,.25],[476.6,.10],[477.6,.34],[479.0,.44],[479.6,.20],[480.6,.10],[481.9,.34]]).emotion('relieved',.9,{t:478.95,blend:.3}).emotion('sad',.55,{t:479.75,blend:.5}).emotion('relieved',.95,{t:481.1,blend:.8}).cry(1,{t:479.3,blend:.5});
 a.key('sp',[[476.34,[0,0,0]],[476.98,[.50,-.16,0]],[477.40,[.50,-.16,0]],[477.85,[0,0,0]]]).key('hip',[[476.34,[0,0,0]],[476.98,[0,-.05,.06]],[477.40,[0,-.05,.06]],[477.85,[0,0,0]]]);
 // eyes: open over his shoulder, not believing it; then they close and the breath goes out
 a.eyes(0).eyes(.25,{t:479.75,blend:.3}).eyes(1,{t:480.42,blend:.55}).stare(479.4,480.4);a.face_('browSad',[[479.6,0],[480.3,.25],[481.6,.05]]);
 a.lungs([[478.2,.1],[479.0,.95],[479.5,.95],[480.1,1],[481.25,0],[482.0,.5],[482.7,.2]],1.2);
 b.look(a).look([.30,.24,.62],{t:477.25,blend:.35}).look(()=>[0,.98,1.30],{t:478.25,blend:.35}).look([-.35,1.0,3],{t:479.30,blend:.4}).emotion('worried',.5).emotion('surprised',.3,{t:477.4,blend:.3}).emotion('sad',.75,{t:478.25,blend:.45}).emotion('relieved',.8,{t:479.8,blend:.6});b.stare(477.6,478.2).stare(478.4,479.3).eyes(0).eyes(1,{t:479.8,blend:.35}).cry(.4,{t:478.5});
 b.lungs([[477.2,.2],[477.8,.8],[478.25,.6],[478.85,1],[479.5,.9],[480.8,0]]);b.key('sp',[[478.65,[0,0,0]],[478.88,[-.04,0,0]],[479.18,[.16,0,0]],[479.55,[0,0,0]]]);b.face_('stretch',[[478.3,0],[478.8,.22],[479.4,.1]])}
/* the pose of the 1923 photograph, whole figures: her on the left, her arm round him, both looking into the lens */
const PH={x:.02,y:.745,z:4.35,f:23};
function photo(c,a,b){a.wear(.35);b.hat(true);a.place(-.13,1.25,.08);b.place(.155,1.335,-.08);const L_=[PH.x,1.02,PH.z];
 a.look([.16,1.05,1.6]).look(L_,{t:485.75,blend:.5}).emotion('happy',.45).emotion('neutral',1,{t:486.4,blend:.7}).face_('smile',[[485,.12],[486.8,.14]]).stare(486.5,489);
 b.look(()=>[-.13,1.25,1.4]).look(L_,{t:486.05,blend:.45}).emotion('happy',.7).emotion('neutral',1,{t:486.7,blend:.6}).face_('smile',[[486.2,.0],[487.1,.18]]).stare(486.7,489);
 handOnShoulder(a,b,{side:'L',on:'far'});b.key('sp',[[0,[0,0,.05]],[486.2,[0,0,.05]],[486.9,[0,0,.10]]]).key('hd',[[485,[0,0,0]],[486.9,[0,0,.12]]]);a.key('hd',[[485,[0,0,-.05]],[486.6,[0,0,-.03]]]);a.holdBreath(486.8,490);b.holdBreath(486.8,490)}
const sepia=u=>({exposure:mix(1,1.02,u),sat:mix(1.12,.10,u),contrast:mix(1.07,1.0,u),highTint:[mix(.012,.060,u),mix(.005,.028,u),mix(-.010,-.045,u)],shadowTint:[mix(-.004,.035,u),mix(-.001,.015,u),mix(.014,-.020,u)]});
/* end card: the question, very large; one block of small print, on screen for nine seconds. Everything left of x .55 */
function CREDITS(){const F={raw:true,kind:'label',align:'left',x:.150,font:'Crimson Text',weight:600,track:.004,shadow:'rgba(6,8,14,.85)',color:'#fbf6ea'},
 o=[{kind:'title',text:'YES or NO?',align:'left',x:.146,y:.245,size:150,track:.03,t0:498.85,t1:504.45,in:.35,out:.4}];
 ['Dialogue adapted from diaries and statements;','some moments are dramatised. AI voices.','Music: Kevin MacLeod (incompetech.com), CC BY 4.0, edited:','Long Note Three, Sad Trio, Evening, Anguish, Healing,','Quirky Dog, Comfortable Mystery 4, Heartbreaking'].forEach((s,i)=>o.push({...F,text:s,y:.330+i*.044,size:37,t0:495.15,t1:504.45,in:.5,out:.4,back:0}));return o}
export const shots=[
/* 01 the same frame as 1921. This time the sun is on it */
{id:'s12_01',beats:['s12b01'],t0:468.005,t1:471.35,...DAY,step:24,
 async setup(c){const b=await c.actor('bennett_taller');sit(b);swing(b,t=>1-sm(470.25,470.5,t));b.look([.6,.25,1.6]).look([-2.4,1.1,2.4],{t:470.35,blend:.4});b.key('sp',[[0,[.04,0,0]],[470.3,[.04,0,0]],[470.8,[-.04,0,0]],[472,[-.04,0,0]]])},
 camera:rig([{t:468.0,...MASTER},{t:471.35,pos:[3.10,1.30,4.70],target:[-1.0,.95,-1.52],fov:39}],{hand:.03}),post:{shadow:[0,1,0,5]},
 text:[{kind:'label',text:'Nome, 1923',t0:468.35,t1:471.1,in:.45,out:.4,x:.062,y:.915}]},
/* 02 he knows before he believes it */
{id:'s12_02',beats:['s12b01'],t0:471.35,t1:473.5,...DAY,relight:DF,catch:.9,
 async setup(c){const b=await c.actor('bennett_taller');sit(b);b.pose('idle',{t:472.45,blend:.8});b.look([-2.4,1.15,2.4]).look(t=>[mix(-1.6,-.1,sm(471.4,473.1,t)),1.18,mix(2.5,1.9,sm(471.4,473.1,t))],{t:471.45,blend:.4,blink:false}).emotion('neutral',1).emotion('surprised',.55,{t:471.75,blend:.35}).emotion('worried',.55,{t:472.6,blend:.5});b.stare(471.5,473.6);b.lungs([[471.6,0],[472.0,1],[473.5,.9]]);
  b.key('sp',[[472.25,[0,0,0]],[472.6,[.26,0,0]],[473.15,[0,0,0]]]);for(const S of['L','R'])palmOn(b,{side:S,at:t=>[(S=='L'?1:-1)*.075,.655,.31],shape:'drape',f:[S=='L'?-.2:.2,-.25,.95],w:[[0,1],[472.3,1],[472.6,0]]})},
 camera:rig([{t:471.3,pos:[1.05,1.02,1.95],target:[.02,.98,.18],fov:25,focus:[0,1.05,.25],aperture:.35},{t:472.4,pos:[1.02,1.02,1.90],target:[.02,.99,.18],fov:25,focus:[0,1.05,.25]},{t:473.5,pos:[1.0,1.08,1.85],target:[.02,1.12,.24],fov:27,focus:[0,1.25,.3]}],{hand:.12}),post:{shadow:[0,.8,.2,1.6]}},
/* 03 she stops where she knelt. She has crossed an ocean of ice and cannot do the last metre. Then her knees go, and the cat is put down */
{id:'s12_03',beats:['s12b02'],t0:473.5,t1:475.3,...DAY,relight:{...DF,rimD:[140,18],rimI:1.2},catch:.9,
 async setup(c){const a=await c.actor('ada_island'),v=await c.actor('vic');a.wear(.35);a.place(0,AZ+.05,PI).pose('holdPet').pose('kneelBoth',{t:474.75,blend:.8});vicIn(v,a,0,AZ+.05,PI);v.look([-.1,1.3,.3]).look([.9,.3,1.0],{t:474.85,blend:.25}).ears(0);c.before(t=>{const u=EASE.in(cl((t-474.80)/.50));v.lift=.60-.52*u});
  a.look([-.06,1.36,.5]).emotion('worried',.4).emotion('sad',.4,{t:473.95,blend:.7});a.face_('smile',[[474.2,0],[474.7,.32]]).stare(473.5,475.7).cry(.4,{t:474.2});a.lungs([[473.4,.3],[473.95,1],[474.5,.9],[474.9,.2]]);a.key('hd',[[0,[-.09,0,0]],[474.1,[-.09,0,0]],[474.8,[-.07,0,-.07]]])},
 camera:rig([{t:473.5,pos:[.66,1.16,.10],target:[.05,1.07,1.46],fov:29,focus:[0,1.2,1.35],aperture:.35},{t:474.7,pos:[.62,1.16,.16],target:[.05,1.08,1.46],fov:28},{t:475.3,pos:[.60,1.08,.20],target:[.05,.93,1.46],fov:28.5,focus:[0,1.0,1.35]}],{hand:.10}),post:{shadow:[0,.9,1.4,1.6]}},
/* 04 the goodbye frame. Her hands go to her chest, into the coat; the slippers go on the step */
{id:'s12_04',beats:['s12b02'],t0:475.3,t1:477.75,...DAY,relight:DF,catch:.9,
 async setup(c){const a=await c.actor('ada_island'),b=await c.actor('bennett_taller'),v=await c.actor('vic');meet(c,a,b,v)},
 camera:rig([{t:475.3,pos:[1.80,.90,1.10],target:[-.0,.73,.90],fov:41,aperture:.15,focus:[0,1,.95]},{t:477.75,pos:[1.72,.88,1.02],target:[.02,.68,.88],fov:40}],{hand:.10}),post:{shadow:[0,.6,1,1.9]}},
/* 05 the slippers. Her. The slippers do not matter */
{id:'s12_05',beats:['s12b02'],t0:477.75,t1:479.12,...DAY,relight:DF,catch:1,
 async setup(c){const a=await c.actor('ada_island'),b=await c.actor('bennett_taller');meet(c,a,b)},
 camera:rig([{t:477.75,pos:[.62,.98,1.72],target:[-.05,1.17,.62],fov:24,focus:[-.06,1.25,.72],aperture:.4},{t:479.12,pos:[.56,.98,1.62],target:[-.05,1.17,.62],fov:22.5}],{hand:.10}),post:{shadow:[0,.9,.8,1.4]}},
/* 06 past them, into her arms */
{id:'s12_06',beats:['s12b02'],t0:479.12,t1:480.15,...DAY,relight:DF,catch:.9,
 async setup(c){const a=await c.actor('ada_island'),b=await c.actor('bennett_taller'),v=await c.actor('vic');meet(c,a,b,v)},
 camera:rig([{t:479.1,pos:[1.66,1.0,.98],target:[-.02,.86,.98],fov:34,aperture:.18,focus:[0,1,1.1]},{t:480.15,pos:[1.56,1.0,.96],target:[-.0,.87,1.04],fov:32}],{hand:.10}),post:{shadow:[0,.6,1,1.8]}},
/* 07 held. Two years go out of her in one breath */
{id:'s12_07',beats:['s12b02','s12b03'],t0:480.15,t1:482.75,...DAY,relight:{...DF,rimD:[165,16],rimI:.9},catch:.9,step:24,
 async setup(c){const a=await c.actor('ada_island'),b=await c.actor('bennett_taller');meet(c,a,b)},
 camera:rig([{t:480.15,pos:[.50,1.13,.32],target:[.0,.985,1.14],fov:26.5,aperture:.32,focus:[.04,1.06,1.10]},{t:482.75,pos:[.45,1.12,.42],target:[.005,.985,1.14],fov:25}],{hand:.07}),post:{shadow:[0,.9,1.1,1.3]}},
/* 08 nobody wrote it down. Vic tries */
{id:'s12_08',beats:['s12b03'],t0:482.75,t1:484.884,...DAY,relight:{...DF,rimD:[120,24]},catch:.9,ok:['EYES','OUT'],cast:['vic'],
 async setup(c){const a=await c.actor('ada_island'),b=await c.actor('bennett_taller'),v=await c.actor('vic');meet(c,a,b);const s=SL[0];
  v.lift=.182;v.path([{t:481.8,x:-.30,z:.62,yaw:1.57},{t:482.95,x:-.09,z:.62,yaw:1.57},{t:483.05,x:-.09,z:.62,yaw:1.57},{t:483.50,x:.035,z:.62,yaw:1.57}]).pose('sniff').pose('headIn',{t:483.10,blend:.45}).ears(.1).ears(.8,{t:483.25,blend:.2}).look([s[0],.24,s[1]]).look(null,{t:483.0,blend:.35});v.earYaw(.3,{t:482.8,blend:.1}).earYaw(0,{t:483.0,blend:.15});
  const o=c.slip[0];c.before(t=>{const k=sm(483.40,483.62,t);o.rotation.z=.10*k+.05*k*Math.sin(t*9);o.position.x=SL[0][0]+.012*k})},
 camera:rig([{t:482.7,pos:[1.02,.46,.65],target:[.12,.335,.80],fov:39,aperture:.35,focus:[.26,.24,.62]},{t:484.88,pos:[.94,.43,.64],target:[.13,.305,.78],fov:36}],{hand:.08}),post:{shadow:[.2,.4,.8,1.8]}},
/* 09 a photographer says: hold still. The flash */
{id:'s12_09',beats:['s12b04'],t0:484.884,t1:488.55,...DAY,relight:{...DF,sun:[22,17],rimD:[-20,20],rimI:.9},catch:.8,step:12,
 async setup(c){const a=await c.actor('ada_island'),b=await c.actor('bennett_taller');photo(c,a,b)},
 camera:t=>({pos:[PH.x,.98,PH.z],target:[PH.x,PH.y,1.28],fov:PH.f,focus:[0,1.1,1.28],aperture:.22,grade:sepia(sm(486.9,488.1,t))}),post:{shadow:[0,.8,1.2,1.7]},
 fade:{out:.14,color:[1,.985,.95]},black:true/* white frames are wanted */},
/* 10 the real one, whole, sharp, untouched */
{id:'s12_10',beats:['s12b04'],t0:488.55,t1:494.483,set:'desk',state:'photo_print',step:12,cast:[],ok:['OUT','FLAT'],
 async setup(c){},black:true,
 camera:t=>{const v=EASE.s(cl((t-488.5)/6)),x=.066;return{pos:[x,.764+mix(.470,.445,v),.035],target:[x,.764,-.0005],fov:32,aperture:0,/* never 100 % white: ffmpeg cannot probe a stream whose first jpeg is empty */fade:[1,.985,.95,.93*(1-sm(488.55,489.30,t))]}},
 text:[{kind:'label',text:'Ada and Bennett',t0:489.7,t1:494.3,in:.6,out:.35,x:.66,y:.60,back:.6},{kind:'label',text:'Blackjack, 1923',t0:489.7,t1:494.3,in:.6,out:.35,x:.66,y:.668,back:.6}]},
/* 11 the question, and the thanks. The right side stays empty for the end screen */
{id:'s12_11',beats:['s12b05'],t0:494.483,t1:504.5,...CARD,step:12,cast:[],ok:['OUT','FLAT'],xfade:.7,
 relight:{rimI:1.3,rimC:[1,.80,.60],rimD:[205,16],sun:[-62,6],sunC:[1,.62,.36],sunI:3.4,ambI:.75,skyGain:.36,hor:[1.0,.72,.56],grade:{exposure:.80,contrast:1.08,sat:1.0,vignette:.36,bloom:.14,shadowTint:[-.008,0,.020]}},
 async setup(c){c.before(()=>{c.set.camp.flagUp=.02});c.hide(c.set.D.flag);const X=1.62,Z=2.25,y=c.ground(X,Z),k=c.prop('crate_plank');k.position.set(X,y,Z);k.rotation.y=.25;const cup=c.prop('tin_cup_water');cup.position.set(X+.14,y+.345+.038,Z-.06);cup.rotation.y=2.6;const sb=c.prop('sand_bag');sb.scale.setScalar(1.35);sb.position.set(X-.10,y+.345+.094,Z);sb.rotation.y=2.8},
 camera:rig([{t:494.4,pos:[.60,1.0,-1.6],target:[.62,1.34,10],fov:37},{t:504.5,pos:[.60,1.0,-1.35],target:[.60,1.36,10],fov:36.5}],{hand:.03}),post:{shadow:[1.8,.5,2,3.5],grade:{ao:0}},
 fade:{out:.5},text:CREDITS()},
];

/* tight grips are not cleared by resetActor(): do it here for every human of this file */
for(const s of shots){const f=s.setup;s.setup=c=>{const g=c.actor.bind(c);c.actor=async(...a)=>{const x=await g(...a);x.gr=null;return x};return f(c)}}
