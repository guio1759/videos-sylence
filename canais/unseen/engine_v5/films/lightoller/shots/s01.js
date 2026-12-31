// Scene 1: cold open under water, the promise, the title. See kit_a.js for the pinned man and the crowds.
import{T,V,rig,LENS,orb,off,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf}from'./core.js';
import{DEEP,HOME,SEA,DAY40,pinned,struggle,hullMen,deckMen,FD,FN,FU}from'./kit_a.js';
const E0=[0,1.47,-.58];// his eyes on the wire
const HEEL=t=>curve([[18.3,-1],[19.6,6],[21.0,13],[23.4,17]],t);// one roll through all four pictures of the match cut, degrees, + = port down
// his face then and now in exactly the same place of the picture; the frame tips half way with the boat
const FACES=(t,c)=>{const r=rig([{t:21,pos:[.62,-.02,1.28],target:[-.10,-.04,0],fov:27}],{hand:.15})(t),e=eyesOf(c.a);r.pos=r.pos.map((x,i)=>x+e[i]);r.target=r.target.map((x,i)=>x+e[i]);r.roll+=HEEL(t)*PI/180*.5;return r};
export const shots=[
/* 01 first frame: he is already fighting. Air bursts out of him on "underwater" */
{id:'s01_01',beats:['s01b01'],t0:0,t1:2.5,...DEEP,face:FU,cast:['light12'],
 async setup(c){const a=await pinned(c,{fear:1.1,push:t=>.35+.5*Math.max(bump(t,.45,.35,.5),bump(t,1.9,.4,.5)),air:t=>.8+.9*bump(t,1.6,.15,1.0),bend:t=>.45+.1*n1(2,t*2)});struggle(a,.9);a.stare(0,1.5);
  a.look([.42,1.80,.9],{t:-1}).look([-1.0,2.3,1.6],{t:1.05,blend:.2,blink:false}).look([.5,1.6,1.6],{t:1.95,blend:.2,blink:false});a.face_('stretch',[[0,.55],[1.2,.65],[1.45,.1],[2.1,.1],[2.4,.5]]).face_('frown',[[0,.35]]).face_('jaw',[[0,.16],[.5,.10],[1.3,.12],[1.5,.62],[2.05,.42],[2.4,.12]]).face_('browSad',[[0,.12]])},
 camera:rig([{t:0,pos:[.36,1.60,.24],target:[.0,1.47,-.60],fov:23,roll:.10},{t:1.3,pos:[.40,1.60,.30],target:[.0,1.46,-.60],fov:24,roll:.07,ease:'l'},{t:2.5,pos:[.50,1.58,.62],target:[.02,1.40,-.58],fov:28,roll:.05,ease:'ss'}],{hand:.5,seed:5}),post:{aperture:.3,shadow:[0,1.3,-.5,1.6]}},
/* 02 where he is: flat on the wire, everything rushes past him into the hole */
{id:'s01_02',beats:['s01b01','s01b02'],t0:2.5,t1:4.9,...DEEP,face:FU,cast:['light12'],
 text:[{kind:'label',text:'RMS Titanic, April 15, 1912',t0:2.6,t1:5.0,in:.3,out:.3}],
 async setup(c){const a=await pinned(c,{push:t=>.2+.8*bump(t,4.4,.5,.6),bend:.5});struggle(a,.8);c.hide(c.set.drift);a.look([1.4,1.0,2.4],{t:-1}).look([-1.6,2.8,1.0],{t:3.7,blend:.3})},
 camera:rig([{t:2.5,pos:[1.10,.80,2.05],target:[-.16,1.16,-.58],fov:38,roll:.08},{t:4.9,pos:[.90,.90,1.65],target:[-.12,1.22,-.58],fov:38,roll:.04,ease:'l'}],{hand:.35}),post:{shadow:[0,1,-.4,2.6]}},
/* 03 both arms. Nothing */
{id:'s01_03',beats:['s01b02'],t0:4.9,t1:7.068,...DEEP,face:FU,cast:['light12'],
 async setup(c){const a=await pinned(c,{fear:1.0,push:t=>curve([[4.6,.1],[5.35,1],[5.8,.95],[6.1,.05],[6.55,1],[7.2,.8]],t),bend:t=>curve([[4.6,.6],[5.35,.35],[6.1,.65],[6.55,.38]],t),fl:.8,air:t=>.4+.9*bump(t,6.0,.1,.7)});struggle(a,.5);c.hide(c.set.drift);a.emotion('angry',.5,{t:5.0,blend:.4}).emotion('afraid',1.1,{t:6.0,blend:.3});a.look([.9,.9,1.4],{t:4.0});a.face_('squint',[[4.8,0],[5.3,.5],[5.9,.4],[6.1,0],[6.5,.5]]).face_('stretch',[[4.8,0],[5.3,.5],[6.0,.1],[6.5,.6]])},
 camera:rig([{t:4.9,pos:[1.28,1.55,.55],target:[.18,1.30,-.52],fov:30,roll:-.08},{t:7.07,pos:[1.18,1.52,.50],target:[.16,1.30,-.52],fov:30,roll:-.04,ease:'l'}],{hand:.45,shakes:[{t:5.35,a:.25},{t:6.55,a:.3}]}),post:{aperture:.2,shadow:[0,1.2,-.5,1.8]}},
/* 04 one very small man on one sheet of wire */
{id:'s01_04',beats:['s01b03'],t0:7.068,t1:9.1,...DEEP,face:FU,cast:['light12'],
 async setup(c){const a=await pinned(c,{push:t=>.4+.5*bump(t,8.1,.4,.5),bend:.5,fl:.5});struggle(a,.8);for(const o of c.set.drift.children)if(o.geometry.type!='PlaneGeometry')c.touch(o).scale.setScalar(.001);a.look([0,5,2])},
 camera:rig([{t:7.0,pos:[1.9,2.9,4.6],target:[-.05,1.0,-.5],fov:36,roll:.05},{t:9.1,pos:[1.6,2.6,3.7],target:[-.05,1.05,-.5],fov:36,ease:'l'}],{hand:.15}),post:{shadow:[0,1,-.4,3.5]}},
/* 05 the eyes: from panic to one thought */
{id:'s01_05',beats:['s01b03'],t0:9.1,t1:12.163,...DEEP,face:FU,step:24,cast:['light12'],
 async setup(c){const a=await pinned(c,{fear:1.1,push:.2,air:t=>.25+.75*sm(9.6,10.2,t)*(1-sm(11.4,11.9,t)),bend:.5,fl:t=>.2+.4*bump(t,10.0,.2,.5)});struggle(a,.45,9,11);a.emotion('determined',.55,{t:10.9,blend:.6});a.stare(9.1,12.2);a.look([-1.0,2.2,1.4],{t:8}).look([.25,1.85,1.2],{t:10.6,blend:.35,blink:false})},
 camera:rig([{t:9.1,pos:[.24,1.72,.30],target:[0,1.48,-.60],fov:22,roll:.05},{t:12.2,pos:[.19,1.68,.16],target:[0,1.48,-.60],fov:19,roll:0,ease:'l'}],{hand:.25}),post:{aperture:.35,shadow:[0,1.3,-.5,1.5]}},
/* 06 hard cut: daylight, a war, a boat full of helmets */
{id:'s01_06',beats:['s01b04'],t0:12.163,t1:15.2,...HOME,step:24,relight:DAY40,
 async setup(c){const S=c.set;await deckMen(c);const a=await c.actor('light40');S.ride(a);a.hat(true);const w=S.anchors.door_port;a.place(w[0],w[2],0).look(t=>S.toWorld([.5,1,-6]));c.before(t=>S.setRoll(2.5*Math.sin(t*1.3)))},
 camera:rig([{t:12.1,pos:[4.6,6.6,-10.6],target:[0,.1,-2.2],fov:44},{t:15.2,pos:[4.0,4.6,-9.2],target:[.1,.3,-1.6],fov:42,ease:'l'}],{hand:.12}),post:{shadow:[0,0,-2,9]}},
/* 07 the same man, older, counting heads */
{id:'s01_07',beats:['s01b04'],t0:15.2,t1:18.378,...HOME,relight:DAY40,cast:['light40'],
 async setup(c){const S=c.set;await deckMen(c,{only:[...Array(30).keys()].map(i=>i+16)});const a=c.a=await c.actor('light40');S.ride(a);a.hat(true);a.place(1.45,.30,.5).look(t=>S.toWorld([.2,.4,-6]),{t:10}).look(t=>S.toWorld([2.4,1.5,12]),{t:17.0,blend:.4}).emotion('worried',.5).emotion('determined',.7,{t:17.1,blend:.5});c.before(t=>S.setRoll(2.5*Math.sin(t*1.3)))},
 camera:(t,c)=>c.set.cam(rig([{t:15.2,pos:[2.55,1.62,1.75],target:[1.30,1.52,.1],fov:30},{t:18.4,pos:[2.35,1.60,1.60],target:[1.32,1.53,.1],fov:30,ease:'l'}],{hand:.18})(t),.3),post:{aperture:.3,shadow:[1.4,1.2,0,2.2]}},
/* 08-11 match cut: the same heel through 1912, 1940, his face then, his face now */
{id:'s01_08',beats:['s01b05'],t0:18.378,t1:19.85,...SEA,face:FN,relight:{rimI:1.7},
 async setup(c){const S=c.set;await hullMen(c,['crew1','crew2','crew3','crew4'],[...Array(12).keys()].map(i=>i+1),{lean:t=>.75*sm(18.4,19.6,t)});c.before(t=>S.setRoll(HEEL(t)*PI/180))},
 camera:rig([{t:18.3,pos:[1.9,1.25,6.7],target:[0,1.0,2.6],fov:34}],{hand:.12}),post:{shadow:[0,.8,2.6,3]}},
{id:'s01_09',beats:['s01b05'],t0:19.85,t1:21.05,...HOME,relight:DAY40,
 async setup(c){const S=c.set;await deckMen(c,{only:[...Array(36).keys()],keep:p=>p.z<3,extra:[[.82,3.25,.5,.2],[-.80,3.3,-.4,.6],[0,3.35,.1,.3],[.42,3.95,-.5,.1],[-.42,4.0,.6,.4],[.80,4.45,.9,.7],[-.78,4.5,-.8,.2],[0,4.65,.2,.2],[.45,5.2,.4,.3],[-.42,5.25,-.5,.6],[.05,5.9,.1,.2]]});const a=await c.actor('light40');S.ride(a);a.hat(true);a.place(1.45,1.0,.3).look([4,.5,9]);c.before(t=>S.setRoll(HEEL(t)))},
 camera:rig([{t:18.3,pos:[3.9,1.1,14.6],target:[0,.72,3.8],fov:36}],{hand:.12}),post:{shadow:[0,.6,4,5]}},
{id:'s01_10',beats:['s01b05'],t0:21.05,t1:22.3,...SEA,face:FN,relight:{rimI:1.8},face:FN,relight:{rimI:1.7},cast:['light12'],
 async setup(c){const S=c.set,a=c.a=await c.actor('light12');a.lifebelt(true);S.board(a,'officer_fwd');a.pose('balance',{lean:t=>-.5*sm(20.8,22,t)}).emotion('afraid',.8);a.stare(20,24);a.look([3,.4,7],{t:20}).look([4.5,1.2,12],{t:21.6,blend:.3,blink:false});await hullMen(c,['crew3','crew4'],[1,2,3,4,5,6],{lean:t=>.6*sm(20.8,22,t)});c.before(t=>S.setRoll(HEEL(t)*PI/180))},
 camera:FACES,post:{aperture:.3,shadow:[0,1.4,3.4,1.8]}},
{id:'s01_11',beats:['s01b05'],t0:22.3,t1:23.45,...HOME,relight:{...DAY40,grade:{...DAY40.grade,bloom:.05}},cast:['light40'],face:{fill:.12,col:[1,.9,.8],eye:.16},
 async setup(c){const S=c.set,a=c.a=await c.actor('light40');S.ride(a);a.hat(true);a.place(1.45,1.0,0);a.emotion('worried',.9);a.stare(20,24);a.look([4.4,.6,4.5],{t:20}).look([6,1.2,10],{t:22.95,blend:.3,blink:false});await deckMen(c,{only:[...Array(34).keys()].map(i=>i+12)});c.before(t=>S.setRoll(HEEL(t)))},
 camera:FACES,post:{aperture:.3,shadow:[1.6,1.2,.9,2]}},
/* 12 title over the picture: they lean, and hold still */
{id:'s01_12',beats:['s01b05'],t0:23.45,t1:25.692,...SEA,face:FN,relight:{rimI:1.6},step:24,
 text:[{kind:'title',text:'THE MAN WHO KNEW',size:112,track:.10,y:.235,t0:23.6,t1:25.62,in:.3,out:.3},{kind:'title',text:'HOW TO STAND STILL',size:112,track:.10,y:.365,t0:23.6,t1:25.62,in:.3,out:.3}],
 async setup(c){const S=c.set,L=t=>curve([[23.2,.9],[25.1,.12]],t);const a=await c.actor('light12');a.lifebelt(true);S.board(a,'officer_fwd');a.pose('balance',{lean:t=>-L(t)*.2+.0,wob:.3});a.look([4,1.2,12]);a.emotion('determined',.7);await hullMen(c,['crew1','crew2','crew3','crew4'],[...Array(14).keys()].map(i=>i+1),{lean:L});c.before(t=>S.setRoll(curve([[23.2,14],[25.2,3]],t)*PI/180))},
 camera:rig([{t:23.4,pos:[4.1,.95,9.6],target:[-.1,2.05,1.4],fov:36},{t:25.7,pos:[3.7,.95,9.0],target:[-.1,2.0,1.4],fov:36,ease:'l'}],{hand:.08}),post:{shadow:[0,.8,1.8,4.5]}},
];
