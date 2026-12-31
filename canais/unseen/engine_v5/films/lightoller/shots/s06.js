// Scene 6: tea on deck (the flat hand is the fighter, the mug is the boat), the empty chair, the telephone.
// The hand flies AFT -> FORWARD (+z): camera on the starboard side, so it dives left to right in profile, nose lift and dodge unmistakable. Pays off in s09.
import{T,V,rig,LENS,curve,EASE,bump,sm,mix,cl,h1,n1,PI,eyesOf,plume}from'./core.js';
import{makeHandset}from'../chars/props_l.js';
const EVE={set:'yacht',state:'evening'},GREY={set:'yacht',state:'grey'},HALL={set:'home',state:'telephone'};
const arr=v=>[v.x,v.y,v.z];
const WARM=(az,I=1.1,el=16,g={})=>({sunC:[1,.74,.48],sunI:4.6,rimI:I,rimC:[1,.88,.76],rimD:[az,el],grade:{exposure:.95,...g}});
const FC={fill:.03};
/* ---- the lesson: one clock for hand and mug (boat coordinates) ---- */
const M0=[-.03,-6.54],TOP=.716;// where the mug stands on the table
/** mug: sideways dodge x(t) */
const MX=t=>curve([[235.36,0],[235.68,.21,'out'],[237.95,.21],[238.45,-.13,'s'],[240.96,-.13],[241.12,-.17,'out']],t);
/** ... and towards the father, z(t) */
const MZ=t=>curve([[235.36,0],[235.68,.13,'out']],t);
/** palm of the plane */
const PL=t=>curve([[225.9,[-.16,.98,-6.93]],[226.7,[-.27,1.17,-6.90]],[227.6,[-.27,1.19,-6.86]],[228.7,[-.18,1.00,-6.68],'s'],[229.35,[-.27,1.17,-6.90]],[230.3,[-.27,1.20,-6.92]],[231.62,[-.09,.96,-6.74],'s'],[232.05,[-.06,.935,-6.70],'l'],[232.45,[-.05,.955,-6.67]],[235.30,[-.05,.965,-6.66]],[235.95,[-.03,.93,-6.26],'in'],[236.6,[-.03,1.14,-6.10],'out'],[237.4,[-.10,1.08,-6.75]],[238.9,[-.10,1.10,-6.78]],[240.05,[-.10,1.0,-6.72]],[240.70,[-.125,.90,-6.65]],[240.96,[-.13,.80,-6.50],'in'],[241.7,[-.12,.88,-6.66]]],t);
/** nose: - down, + up */
const NO=t=>curve([[226.5,.05],[227.6,.1],[228.2,-.45],[228.8,-.15],[229.4,.05],[230.1,-.05],[230.6,-.60],[231.75,-.52],[232.08,-.45],[232.36,.62,'a'],[235.2,.60],[235.6,.10],[236.0,.05],[236.6,.45],[237.4,0],[239.3,0],[240.1,-.25],[240.94,-.70],[241.4,-.1]],t);
const BK=t=>curve([[227,0],[227.7,-.25],[228.6,.1],[229.4,0],[239.3,0],[239.8,.55],[240.6,.1],[241,0]],t);
const mug=(c)=>{const S=c.set,B=c.touch(S.props.mugB),A=c.touch(S.props.mugA);B.rotation.y=PI/2;return{A,B}};
/** both at the table. o.plane: his right hand flies */
async function tea(c,o={}){const S=c.set,l=await c.actor('light40'),b=await c.actor('brian'),{A,B}=mug(c),P=c.shot.id;S.ride(l);S.ride(b);
 const y0=B.userData.y0;c.before(t=>{S.setBob(.5);B.position.set(M0[0]+MX(t),y0,M0[1]+MZ(t)-.04)});
 b.place(0,-7.12,0).pose('sit',{seat:.44});l.place(0,-5.86,PI).pose('sit',{seat:.44});b.emotion('happy',.6);l.emotion('thinking',.5);
 if(o.plane!==false)b.pose('planeHand',{on:'sit',seat:.44,side:'R',target:t=>S.toWorld(PL(t)),dir:()=>arr(V(0,0,1).applyQuaternion(S.boat.getWorldQuaternion(new T.Quaternion()))),nose:NO,bank:BK});
 // Brian's left hand: on his knee, then it is the helmsman of the mug
 b.contact('L',{ref:'palm',shape:'mug',lean:true,at:t=>S.toWorld([M0[0]+MX(t)+.090,TOP+.045,M0[1]+MZ(t)-.05]),f:[-.55,-.05,.83],n:[-.95,0,-.2],w:[[234.35,0],[234.95,1],[235.75,1],[236.2,0]]});
 // father: his own mug in his right hand on the table; later he takes the lesson mug himself
 const G=[.20,-6.10];A.position.x=G[0];A.position.z=G[1]-.0;A.rotation.y=-PI/2;l.contact('R',{ref:'palm',shape:'mug',lean:false,at:()=>S.toWorld([G[0]+.012,TOP+.045,G[1]+.02]),f:[-.65,-.05,-.75],n:[-.75,0,.65]});
 l.contact('R',{ref:'palm',shape:'mug',lean:true,at:t=>S.toWorld([M0[0]+MX(t)+.088,TOP+.05,M0[1]+MZ(t)]),f:[-.55,-.05,-.83],n:[-.95,0,.2],w:[[237.1,0],[237.75,1],[238.7,1],[239.3,0]]});l.key('sp',[[237.05,[0,0,0]],[237.75,[.08,0,0]],[238.65,[.08,0,0]],[239.25,[0,0,0]]]).key('hd',[[237.05,[0,0,0]],[237.75,[-.22,0,0]],[238.65,[-.22,0,0]],[239.25,[0,0,0]]]);
 return{l,b,A,B,S}}
const plane=c=>t=>c.set.toWorld(PL(t));
const side=(t,p,q,f,fo)=>({pos:p,target:q,fov:f,focus:fo});
/* ---- the hall ---- */
let IMG;const portrait=async c=>{IMG??=await new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=j;i.src='brian_print.jpg'});c.set.setPortrait(IMG)};
/** handset of the set: on its cradle, in his hand between a and b, on the cradle again */
const Q_=new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(V(0,1,0),V(0,0,-1),V(-1,0,0)));
const PICK=255.62,HANG=266.88,REST=[-.036,.936,-.80];
function phone(c,l){const S=c.set,h=c.touch(S.handset),ph=S.phone;c.before(t=>{const held=t>=PICK&&t<HANG;if(held){if(h.parent!==l.sock.R)l.sock.R.add(h);h.position.set(0,0,-.012);h.quaternion.copy(Q_)}else if(h.parent!==ph)ph.add(h);S.ringing((t>251.85&&t<252.35)||(t>252.45&&t<252.95)||(t>255.0&&t<PICK)?1:0)});
 l.pose('phone',{up:t=>EASE.s(cl((t-PICK)/.75))*(1-EASE.s(cl((t-HANG+.72)/.62)))});
 l.contact('R',{ref:'palm',shape:'wrap',lean:true,at:()=>[REST[0],REST[1]+.012,REST[2]],f:[-.55,-.35,-.75],n:[0,-1,-.1],w:[[PICK-.75,0],[PICK-.12,1],[PICK,1],[PICK+.4,0],[HANG-.5,0],[HANG-.08,1],[HANG+.15,1],[HANG+.65,0]]});}
async function hall(c){await portrait(c);{const m=c.add(new T.Mesh(new T.PlaneGeometry(1.6,3).rotateY(PI/2),new T.MeshStandardMaterial({color:0x9c8f6c,roughness:1})));m.position.set(-2.44,1.4,4.05)}const l=await c.actor('light40');l.place(-.02,-.20,c.shot.yaw||PI-.12);phone(c,l);l.elbow('R',t=>arr(V(-.25,-.95,-.30).applyAxisAngle(V(0,1,0),c.shot.yaw||PI-.12)),{w:[[255.9,0],[256.4,1],[266.2,1],[266.5,0]]});return l}
const HL=(az,I=1.9,el=14)=>({rimI:I,rimC:[1,.92,.82],rimD:[az,el]});
export const shots=[
/* 01 a good evening: father, son, two mugs */
{id:'s06_01',beats:['s06b01'],t0:222.19,t1:224.75,...EVE,relight:WARM(-110,1.2),face:FC,
 async setup(c){const{l,b,S}=await tea(c,{plane:false});b.look(()=>eyesOf(l)).look(()=>S.toWorld([0,.8,-6.4]),{t:224.0,blend:.3});l.look(()=>eyesOf(b)).emotion('happy',.6);b.laugh?.(.35);b.laugh?.(0,{t:223.6,blend:.4});b.contact('R',{ref:'palm',shape:'mug',lean:false,at:()=>S.toWorld([M0[0]-.010,TOP+.045,M0[1]-.08]),f:[.5,-.05,.86],n:[.95,0,-.2]})},
 camera:t=>{const u=(t-222.19)/2.56;return{pos:[-4.0+.35*u,1.35,-8.35+.15*u],target:[.05,.98,-6.42],fov:28}},post:{shadow:[0,.8,-6.4,2.6]}},
/* 02 the lesson begins: a flat hand becomes a fighter. The father drinks his tea and watches */
{id:'s06_02',beats:['s06b01'],t0:224.75,t1:229.59,...EVE,relight:WARM(-105,1.25),face:FC,
 async setup(c){const{l,b,S}=await tea(c);b.look(()=>S.toWorld([0,.75,-6.4])).look(t=>S.toWorld(PL(t)),{t:226.1,blend:.3}).look(()=>eyesOf(l),{t:228.9,blend:.3});l.look(()=>eyesOf(b)).look(t=>S.toWorld(PL(t-.12)),{t:226.6,blend:.35}).look(()=>eyesOf(b),{t:229.1,blend:.3}).emotion('happy',.5).emotion('thinking',.7,{t:226.8,blend:.4}).emotion('happy',.6,{t:228.6,blend:.4});b.emotion('determined',.4,{t:226.3,blend:.4}).emotion('happy',.6,{t:228.9,blend:.3})},
 camera:t=>{const u=EASE.s((t-224.75)/4.84);return{pos:[-2.75+.15*u,1.22,-6.85+.1*u],target:[.0,1.08,-6.47],fov:31-2*u,focus:[0,1.1,-6.5]}},post:{shadow:[0,.9,-6.4,1.7],aperture:.15}},
/* 03 "He can't hit you until..." the boy is serious about this */
{id:'s06_03',beats:['s06b02'],t0:229.59,t1:231.1,...EVE,relight:WARM(10,1.4),face:FC,catch:1,
 async setup(c){const{l,b,S}=await tea(c);l.group.visible=false;c.set.props.mugA.visible=false;b.look(()=>eyesOf(l)).look(()=>S.toWorld([M0[0],.8,M0[1]]),{t:230.55,blend:.3}).emotion('determined',.5);c.speak(b,'s06b02',{accents:.8});b.stare(229.5,230.5)},
 camera:t=>({pos:[.42,1.24,-5.62],target:[-.09,1.16,-7.05],fov:27-(t-229.59)*.6,focus:[0,1.25,-7.1]}),post:{shadow:[0,1.1,-6.9,1.2],aperture:.22}},
/* 04 profile: it dives at the mug with the nose DOWN; the nose comes UP: now he can shoot */
{id:'s06_04',beats:['s06b02'],t0:231.1,t1:234.45,...EVE,relight:{...WARM(-95,1.4),sun:[48,17]},face:FC,
 async setup(c){const{l,b,S}=await tea(c);b.look(t=>S.toWorld(PL(t))).look(()=>eyesOf(l),{t:233.4,blend:.3}).emotion('determined',.5);l.look(t=>S.toWorld(PL(t))).emotion('thinking',.6);c.speak(b,'s06b02',{accents:.5})},
 camera:t=>{const u=EASE.s(cl((t-231.1)/3.3));return{pos:[-1.66,1.05,-6.62+.02*u],target:[0,.985,-6.66],fov:30-3.5*u,focus:[-.04,.93,-6.50]}},post:{shadow:[0,.9,-6.5,.9],aperture:.10}},
/* 05 his father's side of the table: it comes at us; at "turn" the mug slips aside and the plane shoots through the empty place */
{id:'s06_05',beats:['s06b02'],t0:234.45,t1:236.55,...EVE,relight:WARM(-25,1.3),face:FC,
 async setup(c){const{l,b,S}=await tea(c);l.group.visible=false;c.set.props.mugA.visible=false;b.look(()=>S.toWorld([M0[0],.78,M0[1]])).look(()=>eyesOf(l),{t:235.85,blend:.25,blink:false}).emotion('determined',.6).emotion('happy',.8,{t:235.75,blend:.3});b.stare(235.8,236.6);c.speak(b,'s06b02',{accents:1})},
 camera:t=>{const k=bump(t,236.0,.12,.35);return{pos:[-.30,1.42+.012*k,-5.42],target:[.02,.99+.01*k,-6.66],fov:39,focus:[0,.95,-6.55]}},post:{shadow:[0,.9,-6.6,1.1],aperture:.10}},
/* 06 "And if I turn too soon?" and he tries it, of course */
{id:'s06_06',beats:['s06b03'],t0:236.55,t1:239.25,...EVE,relight:WARM(-150,1.3),face:FC,catch:1,
 async setup(c){const{l,b,S}=await tea(c);l.look(()=>eyesOf(b)).look(()=>S.toWorld([M0[0]+.03,.78,M0[1]]),{t:237.55,blend:.3}).look(()=>eyesOf(b),{t:238.35,blend:.3}).emotion('thinking',.6).emotion('happy',.7,{t:238.2,blend:.4});l.face_('browUpL',[[236.8,0],[237.1,.45],[238.6,.6],[239.6,.5]]);c.speak(l,'s06b03',{accents:.9});b.look(()=>eyesOf(l))},
 camera:t=>({pos:[-1.42,1.16,-7.02],target:[-.02,1.06,-6.02],fov:31-(t-236.55)*.7,focus:[0,1.25,-5.72]}),post:{shadow:[0,1,-5.9,1.3],aperture:.2}},
/* 07 "Then he follows you, Dad." The plane banks after the mug and taps it on the rim */
{id:'s06_07',beats:['s06b04'],t0:239.25,t1:241.66,...EVE,relight:{...WARM(-100,1.4),sun:[48,17]},face:FC,catch:1,
 async setup(c){const{l,b,S}=await tea(c);b.look(()=>S.toWorld([-.12,.78,-6.42])).look(()=>eyesOf(l),{t:240.35,blend:.25}).emotion('determined',.4).emotion('happy',1.15,{t:240.75,blend:.3});c.speak(b,'s06b04',{accents:.9});l.look(t=>S.toWorld(PL(t))).look(()=>eyesOf(b),{t:241.0,blend:.25}).emotion('happy',.4).emotion('happy',.95,{t:241.05,blend:.3});b.key('hd',[[240.9,[0,0,0]],[241.2,[-.04,0,.12]],[242.2,[-.04,0,.12]]])},
 camera:t=>({pos:[-1.78,1.20,-6.02],target:[-.02,1.04,-6.72],fov:31-(t-239.25)*.8,focus:[-.05,1.1,-6.8]}),post:{shadow:[0,1,-6.6,1.4],aperture:.14}},
/* 08 the same frame. The light has gone, and one of them */
{id:'s06_08',beats:['s06b05'],t0:241.66,t1:245.35,...GREY,xfade:.7,relight:{rimI:.8,rimD:[-110,20],grade:{exposure:1.0,contrast:1.12,sat:.72}},step:24,
 async setup(c){await alone(c)},
 camera:t=>{const u=(t-241.66)/3.69;return{pos:[-3.65+.10*u,1.35,-8.2],target:[.05,.98,-6.42],fov:28}},post:{shadow:[0,.8,-6.4,2.6]}},
/* 09 his face. Nothing moves in it */
{id:'s06_09',beats:['s06b05'],t0:245.35,t1:249.05,...GREY,relight:{rimI:1.25,rimD:[-150,16],rimC:[.92,.95,1],grade:{exposure:1.0,contrast:1.10,sat:.78}},catch:.8,
 async setup(c){const{l}=await alone(c);l.stare(246,249.2)},
 camera:t=>({pos:[-1.05+.03*(t-245.35),1.20,-7.15+.03*(t-245.35)],target:[-.01,1.19,-5.78],fov:23-(t-245.35)*.5,focus:[0,1.25,-5.72]}),post:{shadow:[0,1,-5.8,1.2],aperture:.3}},
/* 10 the second mug goes back to where it was */
{id:'s06_10',beats:['s06b05'],t0:249.05,t1:251.77,...GREY,relight:{sun:[40,32],rimI:.9,rimD:[-100,24],grade:{exposure:1.0,contrast:1.12,sat:.74}},step:24,
 async setup(c){await alone(c)},
 camera:t=>({pos:[-1.15,1.13,-5.92],target:[.0,.80,-6.68],fov:31-(t-249.05)*.7,focus:[-.03,.76,-6.40]}),post:{shadow:[0,.8,-6.5,1.2],aperture:.22}},
/* 11 the bell, and who is standing next to it */
{id:'s06_11',beats:['s06b06'],t0:251.77,t1:254.05,...HALL,relight:HL(20,.8,24),
 async setup(c){await portrait(c);c.before(t=>c.set.ringing((t>251.77&&t<252.3)||(t>252.37&&t<252.9)?1:0))},
 camera:rig([{t:251.77,pos:[.12,1.02,.06],target:[.17,.875,-.80],fov:27},{t:254.05,pos:[.22,1.00,-.06],target:[.24,.875,-.80],fov:25}],{hand:.08}),post:{shadow:[.1,.85,-.8,.8],aperture:.06,focus:[.1,.9,-.78]}},
/* 12 he lets it ring once more, then he takes it */
{id:'s06_12',beats:['s06b06'],t0:254.05,t1:257.05,...HALL,relight:HL(85,2.4),face:{fill:.06},
 async setup(c){const l=await hall(c);l.look([.36,.88,-.83]).look([-.04,.9,-.80],{t:254.95,blend:.3}).look([.5,1.3,-2],{t:256.2,blend:.4}).emotion('sad',.4).emotion('thinking',.6,{t:255.9,blend:.4});l.path([{t:252.6,x:.25,z:.75,yaw:PI-.1},{t:254.75,x:-.02,z:-.20,yaw:PI-.12}],{stride:.8})},
 camera:rig([{t:254.05,pos:[1.75,1.30,-.35],target:[.05,1.22,-.42],fov:34},{t:257.05,pos:[1.62,1.36,-.42],target:[.0,1.30,-.40],fov:31}],{hand:.12}),post:{shadow:[0,1.1,-.4,1.8],aperture:.12,focus:[0,1.3,-.4]}},
/* 13 an army on the beaches */
{id:'s06_13',beats:['s06b06'],t0:257.05,t1:259.15,...HALL,relight:HL(105,1.4),face:{fill:.03},catch:.9,
 async setup(c){const l=await hall(c);l.look([.7,1.45,-2]).look([.3,1.2,-1.6],{t:258.2,blend:.4}).emotion('thinking',.7).emotion('worried',.8,{t:257.6,blend:.5});l.stare(257.1,258.0);l.lungs([[257.9,0],[258.5,.8],[259.3,.2]])},
 camera:rig([{t:257.05,pos:[1.12,1.60,-1.0],target:[-.02,1.58,-.28],fov:22},{t:259.15,pos:[1.05,1.60,-1.0],target:[-.02,1.59,-.28],fov:21}],{hand:.10}),post:{shadow:[0,1.5,-.3,1.4],aperture:.28,focus:[.02,1.62,-.32]}},
/* 14 the Navy wants the boat, with its own men: the eyes stop */
{id:'s06_14',beats:['s06b06'],t0:259.15,t1:262.33,...HALL,yaw:2.45,relight:HL(125,1.6),face:{fill:.035},catch:.95,
 async setup(c){const l=await hall(c);l.look([1.3,1.35,-1.5]).look([.45,1.12,-.83],{t:260.3,blend:.4}).look([1.9,1.60,-1.9],{t:261.45,blend:.3}).emotion('worried',.5).emotion('sad',.4,{t:260.4,blend:.4}).emotion('determined',1.0,{t:261.5,blend:.4});l.face_('browUpL',[[259.4,0],[259.7,.45],[260.5,.1],[262,0]]);l.stare(261.6,262.4);l.lungs([[261.4,0],[262.1,.8],[262.8,.3]])},
 camera:rig([{t:259.15,pos:[.98,1.56,-.98],target:[-.02,1.54,-.26],fov:27},{t:262.33,pos:[.94,1.57,-.98],target:[-.02,1.56,-.26],fov:25.5}],{hand:.10}),post:{shadow:[0,1.5,-.3,1.5],aperture:.24,focus:[0,1.62,-.32]}},
/* 15 flat, final */
{id:'s06_15',beats:['s06b07'],t0:262.33,t1:266.25,...HALL,yaw:2.05,relight:HL(115,1.6,12),face:{fill:.04},catch:1,
 async setup(c){const l=await hall(c);l.look([2.2,1.62,-1.15]).look([.42,.95,-.80],{t:264.55,blend:.35}).look([2.2,1.62,-1.15],{t:265.2,blend:.25}).emotion('determined',1.0).emotion('determined',.7,{t:264.6,blend:.4});c.speak(l,'s06b07',{accents:.7,mouth:.82});l.stare(262.4,264.3)},
 camera:rig([{t:262.33,pos:[1.28,1.58,-.92],target:[-.01,1.585,-.26],fov:22},{t:266.25,pos:[1.20,1.58,-.90],target:[-.01,1.59,-.26],fov:20.5}],{hand:.08}),post:{shadow:[0,1.5,-.3,1.4],aperture:.30,focus:[0,1.63,-.34]}},
/* 16 he hangs up; his eyes stay */
{id:'s06_16',beats:['s06b07'],t0:266.25,t1:267.2,...HALL,relight:HL(95,1.8,14),face:{fill:.05},
 async setup(c){const l=await hall(c);l.look([-.04,.92,-.8]).look([.39,.88,-.83],{t:266.85,blend:.25}).emotion('determined',.6).emotion('sad',.5,{t:266.9,blend:.4})},
 camera:rig([{t:266.25,pos:[1.62,1.28,-.72],target:[.06,1.24,-.46],fov:37},{t:267.2,pos:[1.58,1.28,-.72],target:[.06,1.24,-.46],fov:36}],{hand:.08}),post:{shadow:[.1,1.1,-.5,1.5],aperture:.08,focus:[.0,1.4,-.4]}},
/* 17 the other one of the two */
{id:'s06_17',beats:['s06b07'],t0:267.2,t1:267.87,...HALL,relight:HL(-10,.8,20),step:24,
 async setup(c){await hall(c)},
 camera:t=>({pos:[.275+.006*(t-267),.96,-.43-.02*(t-267)],target:[.388,.878,-.83],fov:27}),post:{shadow:[.3,.85,-.8,.7],aperture:.10,focus:[.39,.88,-.83]}},
];
/** September 1939: one man, two stools. He holds the boy's mug; at 250.05 it stands where it stood in the lesson */
const DOWN=250.08;
async function alone(c){const S=c.set,l=await c.actor('light40'),{A,B}=mug(c),y0=B.userData.y0;S.ride(l);l.place(0,-5.86,PI).pose('sit',{seat:.44}).emotion('sad',.55);
 const mx=M0[0]-.17,mz=M0[1]+.13-.04,H=t=>curve([[0,[-.02,.13,.30]],[248.9,[-.02,.13,.30]],[249.75,[0,.09,.02]],[DOWN,[0,0,0],'s']],t);
 c.before(t=>{S.setBob(.4);const h=H(t);B.position.set(mx+h[0],y0+h[1],mz+h[2])});B.rotation.y=PI/2;A.position.x=.20;A.position.z=-6.10;A.rotation.y=-PI/2;
 const P=t=>{const h=H(Math.min(t,DOWN)),u=EASE.s(cl((t-250.75)/.9));return S.toWorld([mx+h[0]-.008-.05*u,TOP+.045+h[1]+.015*u,M0[1]+.13+h[2]+.12*u])};
 l.contact('L',{ref:'palm',shape:'mug',lean:true,at:P,f:[.55,-.05,-.83],n:[.95,0,.2]});l.contact('R',{ref:'palm',shape:'drape',lean:false,at:()=>S.toWorld([.12,.735,-6.08]),f:[-.55,-.05,-.8],n:[0,-1,0]});
 l.look(()=>S.toWorld([0,.86,-6.2])).look(()=>S.toWorld([0,1.16,-7.25]),{t:245.3,blend:.9}).look(()=>S.toWorld([mx,.76,M0[1]+.1]),{t:248.7,blend:.5});l.key('sp',[[0,[.10,0,0]],[249.0,[.10,0,0]],[249.8,[.12,0,0]],[250.9,[.12,0,0]],[251.8,[.2,0,0]]]).key('hd',[[0,[-.12,0,0]],[245.3,[-.12,0,0]],[246.2,[-.26,0,0]],[248.6,[-.26,0,0]],[249.4,[-.1,0,0]]]);l.lungs([[247.8,0],[248.4,.6],[249.4,0]]);return{l,S}}
