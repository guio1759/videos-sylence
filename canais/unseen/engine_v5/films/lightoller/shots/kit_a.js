// Shared by s01-s03 (Animator A): the pinned man, the men on the upturned hull, the packed yacht.
import{T,V,rig,curve,sm,mix,cl,h1,n1,PI,eyesOf,arr}from'./core.js';
import{makeCrowd}from'../chars/crowd.js';import{board}from'../sets/sets.js';
export const DEEP={set:'deep',state:'pinned'},BLAST={set:'deep',state:'blast'},HOME={set:'yacht',state:'channel_home'},SEA={set:'nightsea',state:'starlight'},SINK={set:'nightsea',state:'sinking'},DARK={set:'nightsea',state:'lights_out'},DECK={set:'boatdeck',state:'night'};
const BASE='../chars/out/',f_=(v,t)=>typeof v=='function'?v(t):v;
/** light12 in the lifebelt on the wire. o: push(t) 0..1, slack(t), air(t) gain of his bubbles, bend(t), flow(t), lights(t), fl flicker(t), glow(t), blast(t), hair */
export async function pinned(c,o={}){const S=c.set,a=await c.actor('light12');a.lifebelt(true);S.board(a,'pinned');a.pose('pinned',{push:t=>f_(o.push??0,t),slack:t=>f_(o.slack??0,t)}).emotion('afraid',o.fear??1.2);
 const w=c.add(S.wisps([.020,.011,.007],30,.10),a.B.head);w.position.set(0,.02,0);
 c.before(t=>{S.bend(f_(o.bend??.45,t));S.flow(f_(o.flow??1,t));S.lights(f_(o.lights??1,t),f_(o.fl??.25,t));if(o.glow)S.glow(o.glow(t));if(o.blast)S.blast(cl(o.blast(t),0,.999))});
 c.after(t=>{const m=a.at('mouth');S.mouth([m.x,m.y,m.z],f_(o.air??1,t));w.userData.set(t,[.25*n1(3,t*.8),.35,-1],1);w.visible=o.hair!==0});
 c.a=a;return a}
/** cramped struggle: small uneven twists of head and trunk, all functions of t */
export const struggle=(a,k=1,t0=0,t1=999)=>{a.lay.push((t,p)=>{const w=k*sm(t0-.01,t0+.25,t)*(1-sm(t1-.3,t1,t));p.hd=[p.hd[0]+w*(.10*n1(11,t*1.7)+.03*n1(12,t*5)),p.hd[1]+w*(.26*n1(13,t*1.25)+.05*n1(14,t*4.4)),p.hd[2]+w*.13*n1(15,t*1.5)];p.sp=[p.sp[0]+w*.05*n1(16,t*1.6),p.sp[1]+w*.12*n1(17,t*1.3),p.sp[2]+w*.07*n1(18,t*1.4)]});return a};
const CR=(c,k)=>{c.crowds=[...(c.crowds||[]),k];c.after(t=>k.update(t));return k};
/** men on the hull at anchors man(from+1).. ; o.lean(t), o.skip [anchor numbers], o.pose(member,i,h) to change somebody, o.look(i) local point */
export async function hullMen(c,ids,list,o={}){const S=c.set,k=await makeCrowd(ids,list.length,{base:BASE,seed:o.seed??5,mood:o.mood??['afraid','worried','determined'],moodAmt:o.amt??1,hat:o.hat??(i=>i%7==3),lifebelt:o.lifebelt??(i=>i%3==1),tint:.12,shadow:o.shadow??'light'});c.add(k.group,S.boat);S.crowd_=1;const has=new Set(list);
 k.members.forEach((m,i)=>{const n=list[i],r=q=>h1(n*9.7+q*1.9);S.board(m,'man'+String(n).padStart(2,'0'),o.yaw!=null?{yaw:o.yaw}:{});m.setPose('balance',{lean:t=>f_(o.lean??0,t-.05*(n>>1)-.1*r(3)),hands:has.has(n-2)?'front':'free',dist:.49,crouch:.25+.4*r(7),wob:o.wob??.7});if(o.look)m.look(o.look(n,r));o.pose?.(m,n,r);c.added.push(m.group.parent)/* board() took him out of k.group: remove him with the shot */});return CR(c,k)}
/** soldiers all over the 1940 deck. o.only: indices of deckPlaces */
export async function deckMen(c,o={}){const S=c.set,P=(o.only||[...Array(46).keys()]).map(i=>S.deckPlaces[i]).filter(p=>p&&(!o.keep||o.keep(p))).concat((o.extra||[]).map(([x,z,yaw,bend])=>({x,y:0,z,yaw,pose:'sitDeck',opts:{hands:bend>.5?'helmet':'knees',bend}}))),k=await makeCrowd(o.ids||['soldier2','soldier3','soldier4','soldier1'],P.length,{base:BASE,seed:o.seed??3,mood:o.mood??['worried','sad','neutral'],moodAmt:.8,hat:o.hat??(i=>i%4!=2),tint:.12,shadow:o.shadow??'light'});S.rideCrowd(k,P);for(const m of k.members)c.added.push(m.group.parent);o.pose&&k.members.forEach(o.pose);return CR(c,k)}
/** 1940 day: warm hard sun from one side, blue shadow side, less haze */
export const DAY40={sunI:6.0,sunC:[1,.84,.60],ambI:1.0,rimI:1.0,rimC:[.80,.90,1.05],fog:{c:[.40,.50,.60],s:[1.0,.82,.58],d:.0009,h:.006,start:25},grade:{exposure:.98,contrast:1.18,sat:1.14,shadowTint:[-.010,.0,.020],highTint:[.014,.005,-.010]}};

/** the boat deck: warm lamps, a cool face light from the sea side */
export const NIGHT12={rimI:1.15,rimC:[.62,.74,1],rimD:[60,16],sunI:3.0,ambI:1.25,grade:{exposure:1.34,contrast:1.10,sat:1.08}};
/** camera heights measured from the sloping boat deck under the subject */
export const lift=r=>(t,c)=>{const o=r(t),y=c.set.groundY(o.target[0],o.target[2]);o.pos=[o.pos[0],o.pos[1]+y,o.pos[2]];o.target=[o.target[0],o.target[1]+y,o.target[2]];return o};
/** hangs an actor on a carrier that flies freely through the water: f(t)->{p:[x,y,z],r:[pitch,yaw,roll]}, pivot at the hips; look targets stay world points */
export function carry(c,a,f){const g=c.add(new T.Group()),q=new T.Group();g.add(q);q.position.y=-.95;board(a,q,{x:0,y:0,z:0,yaw:0});g.rotation.order='YXZ';const go=t=>{const{p,r}=f(t);g.position.set(...p);g.rotation.set(r[0],r[1],r[2]);g.updateMatrixWorld(true)};c.before(go);return g}
export const wisp=(c,a,dir=[0,1,-.3],k=1)=>{const w=c.add(c.set.wisps([.020,.011,.007],30,.10),a.B.head);w.position.set(0,.02,0);c.after(t=>{w.userData.set(t,dir,1);const m=a.at('mouth');c.set.mouth([m.x,m.y,m.z],f_(k,t))});return w};
/** treading water: both palms scull just under the surface in front of him; root(t)=[x,z], yaw */
export const tread=(a,x,z,yaw,o={})=>{for(const s of['L','R']){const sd=s=='L'?1:-1;a.grab(s,{at:t=>{const q=t*(o.w??5.2)+(sd>0?0:1.9),r=.34+.10*Math.sin(q),X=sd*r,Z=.34+.08*Math.cos(q),yw=f_(yaw,t),cx=f_(x,t),cz=f_(z,t);return[cx+Math.cos(yw)*X+Math.sin(yw)*Z,-.05+.05*Math.sin(q+.8),cz-Math.sin(yw)*X+Math.cos(yw)*Z]},f:[Math.sin(f_(yaw,o.t??0))*.9,.1,Math.cos(f_(yaw,o.t??0))*.9],n:[0,-1,0],curl:.15,w:o.only&&o.only!=s?[[0,0]]:o.wt?.[s]||[[0,1]]})}return a};
export const FD={fill:.17,col:[1,.88,.74],eye:.16},FN={fill:.13,col:[.78,.86,1],eye:.16},FU={fill:.10,col:[.80,.95,1],eye:.16};
/** people already sitting in the lifeboat (boat space, benches at y .86): women in dark coats and two of the crew. rows = [[bench z, [x...], yaw], ...]. The benches left out are the empty ones he looks at */
export const ROWS=[[-.6,[-.88,-.28,.32,.92],PI],[.6,[-.92,-.32,.28,.88],PI],[1.75,[-.78,-.26,.27,.80],PI],[2.9,[-.42,.12],PI]];
const COAT=[[.40,.78,.95],[.62,.95,.62],[.34,.62,.66],[.80,1.0,.62],[.48,.52,.60],[.62,.62,.62],[.52,.95,.85]];
export async function boatload(c,o={}){const S=c.set,R=o.rows||ROWS,P=R.flatMap(([z,xs,yaw])=>xs.map(x=>[x,z,yaw])),crew=o.crew||[[0,3.55,PI],[.55,-3.55,0]],n=P.length+crew.length;
 const k=await makeCrowd(['mary'],n,{base:BASE,seed:o.seed??11,pick:i=>i>=P.length?(i%2?'crew3':'crew2'):i%3==1?'sylvia':'mary',mood:['worried','sad','afraid'],hat:i=>i%5!=0,tint:.2,sizes:.05,shadow:'light'});c.add(k.group,S.boat);
 k.members.forEach((m,i)=>{const q=i<P.length?P[i]:crew[i-P.length],r=j=>h1(i*7.3+j*2.1+3);S.board(m,[q[0]+.05*(r(1)-.5),.50,q[1]+.05*(r(2)-.5),q[2]+.35*(r(3)-.5),'boat']);m.setPose('sit',{seat:.40});if(o.look)m.look(o.look);if(i<P.length&&m.clothMesh){const C=COAT[Math.floor(r(4)*COAT.length)];const d=m.id=='sylvia'?.42:1;m.clothMesh.material.color.setRGB(C[0]*d,C[1]*d,C[2]*d);if(m.hatMesh){const H=COAT[Math.floor(r(5)*COAT.length)];m.hatMesh.material.color.setRGB(H[0]*.8,H[1]*.8,H[2]*.8)}}c.added.push(m.group.parent)});return CR(c,k)}
