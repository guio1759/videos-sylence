// Scene 5: real photographs on the desk, the inquiry, the medals, the wreck in the mud that becomes Sundowner. Dry, brisk, then warm.
import{T,V,rig,LENS,curve,EASE,bump,sm,mix,cl,h1,n1,PI,eyesOf}from'./core.js';
import{makeCrowd}from'../chars/crowd.js';import{palmOn,handOnShoulder}from'../chars/char.js';
const DESK={set:'desk',state:'photos1912'},INQ={set:'home',state:'inquiry'},MUD={set:'yacht',state:'mud'},EVE={set:'yacht',state:'evening'};
const arr=v=>[v.x,v.y,v.z];
/** small printed credit in the free lower margin of a print, like a photographer's line */
function credit(c,print,l1,l2){const q=print.userData,w=2048,h=Math.round(w*(.0165/q.W)),k=document.createElement('canvas');k.width=w;k.height=h;const g=k.getContext('2d');g.fillStyle='#2b241c';g.textAlign='center';g.textBaseline='middle';const px=w/q.W;
 g.font=`${.0062*px}px Fell`;g.fillText(l1,w/2,h*.30);g.font=`${.0046*px}px Fell`;g.fillStyle='#5a4e40';g.fillText(l2,w/2,h*.74);const t=new T.CanvasTexture(k);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;
 const m=c.add(new T.Mesh(new T.PlaneGeometry(q.W,.0165).rotateX(-PI/2),new T.MeshStandardMaterial({map:t,transparent:true,roughness:.8,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-8,polygonOffsetUnits:-8})),print);m.position.set(q.credit[0],q.credit[1]+.0016,q.credit[2]-.0003);m.castShadow=false}
const CR={t:['R.M.S. Titanic, Southampton, 10 April 1912','Photo: F. G. O. Stuart. Public domain'],o:['The four surviving officers, May 1912','Lightoller: standing, centre. Public domain'],l:['Charles H. Lightoller, circa 1920s','Photographer unknown. Public domain']};
const prints=(c,which='tol')=>{const D=c.set.D;for(const k of which)credit(c,D[{t:'pTitanic',o:'pOfficers',l:'pLight'}[k]],...CR[k])};
/** the officers' print is laid in the middle for its own shot: x,z,yaw,height and a slide u(t) */
const lay=(c,o,p,u)=>{c.after(t=>{const e=1-Math.pow(1-cl(u(t)),3);o.visible=u(t)>0;o.position.set(mix(p[0]+p[4],p[0],e),p[3]+.018*Math.sin(e*PI),mix(p[1]+.28,p[1],e));o.rotation.y=mix(p[2]+(p[4]>0?-.5:.5),p[2],e)})};
const Y=.76;
/** witness and room */
async function witness(c){const l=await c.actor('light12_suit');l.mountY=.12;l.place(0,.02,0).pose('idle').emotion('determined',.35);
 palmOn(l,{side:'L',at:[.27,1.075,.43],f:[-.25,-.05,.95]});palmOn(l,{side:'R',at:[-.30,1.075,.43],f:[.25,-.05,.95]});return l}
async function court(c,L){const k=await makeCrowd(['petty','crew3','crew2'],L.length,{base:'../chars/out/',seed:11,mood:'thinking',moodAmt:.5,shadow:'light'});c.add(k.group);k.each((m,i)=>{const p=L[i];m.place(p[0],p[1],p[2]);m.setPose('sit',{seat:.48});m.look([0,1.6,0])});c.after(t=>k.update(t))}
/* boat things */
const S5={mudA:[2.72,-1.0,.55],mudB:[3.05,-.98,2.45]};
export const shots=[
/* 01 the ship slides into the lamp light, whole */
{id:'s05_01',beats:['s05b01'],t0:186.44,t1:189.92,...DESK,step:24,fade:{in:.3},
 async setup(c){prints(c,'t');c.before(t=>{c.set.prints([(t-186.45)/.75,0,0]);c.set.medals(0,0,0)})},
 camera:rig([{t:186.44,pos:[.085,Y+.500,.10],target:[.085,Y,-.030],fov:31},{t:189.92,pos:[.085,Y+.475,.085],target:[.085,Y,-.030],fov:30.5}],{hand:.05})},
/* 02 who is left: four officers, and he is the most senior */
{id:'s05_02',beats:['s05b01'],t0:189.92,t1:192.42,...DESK,step:24,
 async setup(c){prints(c,'to');c.before(()=>{c.set.prints([1,0,1]);c.set.medals(0,0,0)});lay(c,c.set.D.pOfficers,[.060,.012,.035,.0085,.8],t=>(t-189.94)/.6)},
 camera:rig([{t:189.92,pos:[.062,Y+.400,.095],target:[.062,Y,.012],fov:28},{t:192.42,pos:[.062,Y+.372,.085],target:[.062,Y,.012],fov:27.5}],{hand:.05})},
/* 03 the man who has to answer */
{id:'s05_03',beats:['s05b01'],t0:192.42,t1:194.45,...DESK,step:24,
 async setup(c){prints(c,'tol');c.before(t=>{c.set.prints([1,(t-192.40)/.55,1]);c.set.medals(0,0,0)});lay(c,c.set.D.pOfficers,[.060,.012,.035,.0085,.8],()=>1)},
 camera:rig([{t:192.42,pos:[-.118,Y+.470,.10],target:[-.118,Y,.018],fov:35},{t:194.45,pos:[-.128,Y+.455,.095],target:[-.128,Y,.018],fov:34}],{hand:.05})},
/* 04 one man under the drawing of his ship */
{id:'s05_04',beats:['s05b02'],t0:194.45,t1:196.55,...INQ,relight:{rimI:.9,rimD:[30,20]},step:24,
 async setup(c){const l=await witness(c);l.look([.2,1.5,4.5]);await court(c,[[-1.5,4.72,PI],[-.5,4.72,PI],[1.5,4.72,PI],[-3.85,1.2,PI/2],[3.75,1.1,-PI/2]])},
 camera:rig([{t:194.45,pos:[.55,1.72,6.6],target:[.0,1.82,-1.5],fov:36},{t:196.55,pos:[.45,1.68,5.9],target:[0,1.80,-1.5],fov:35}],{hand:.06}),post:{shadow:[0,1.4,1,5]}},
/* 05 he hears both halves of the question */
{id:'s05_05',beats:['s05b02'],t0:196.55,t1:199.75,...INQ,relight:{rimI:1.5,rimD:[48,16],rimC:[1,.86,.70]},catch:.9,
 async setup(c){const l=await witness(c);l.look([.3,1.45,4.5]).look([.35,1.2,2.6],{t:198.0,blend:.35}).look([.3,1.50,4.5],{t:199.2,blend:.3}).emotion('sad',.35).emotion('thinking',.7,{t:197.6,blend:.5}).emotion('determined',.6,{t:199.2,blend:.4});l.face_('gaze',[[196.8,[0,0]],[197.1,[.10,.02]],[197.7,[.10,.02]],[197.9,[0,0]]]).face_('MM',[[198.3,0],[198.6,.35],[199.3,.3],[199.6,0]]);l.lungs([[198.9,0],[199.6,.7],[200.2,.3]])},
 camera:rig([{t:196.55,pos:[1.10,1.68,1.95],target:[-.03,1.62,.05],fov:25},{t:199.75,pos:[1.0,1.69,1.82],target:[-.03,1.64,.05],fov:24}],{hand:.10}),post:{shadow:[0,1.6,.1,1.6],aperture:.28,focus:[0,1.72,.12]}},
/* 06 "The rule of human nature." */
{id:'s05_06',beats:['s05b03'],t0:199.75,t1:202.56,...INQ,relight:{rimI:1.5,rimD:[-28,14],rimC:[1,.86,.70]},catch:.95,
 async setup(c){const l=await witness(c);l.look([-.15,1.62,4.5]).emotion('determined',.6).emotion('sad',.4,{t:201.7,blend:.5});c.speak(l,'s05b03',{accents:.8});l.lungs([[199.6,.7],[200.2,.7],[201.6,0]]);l.stare(199.8,201.6);l.face_('browUpL',[[200.6,0],[200.85,.3],[201.7,.05],[203,0]])},
 camera:rig([{t:199.75,pos:[-.34,1.67,1.62],target:[.0,1.67,.05],fov:21},{t:202.56,pos:[-.31,1.68,1.50],target:[.0,1.68,.05],fov:19.5}],{hand:.10}),post:{shadow:[0,1.6,.1,1.5],aperture:.32,focus:[0,1.72,.12]}},
/* 07 the officer of the First World War, the whole print */
{id:'s05_07',beats:['s05b04'],t0:202.56,t1:204.96,...DESK,step:24,
 async setup(c){prints(c,'tl');c.before(()=>{c.set.prints([1,1,0]);c.set.medals(0,0,0)})},
 camera:rig([{t:202.56,pos:[-.118,Y+.455,.10],target:[-.118,Y,.020],fov:35},{t:204.96,pos:[-.128,Y+.435,.095],target:[-.128,Y,.020],fov:34.5}],{hand:.05})},
/* 07b decorated twice */
{id:'s05_07b',beats:['s05b04'],t0:204.96,t1:206.4,...DESK,step:24,
 async setup(c){prints(c,'tl');c.before(t=>{c.set.prints([1,1,0]);c.set.medals((t-205.12)/.30,(t-205.70)/.30,0)})},
 camera:rig([{t:204.96,pos:[-.012,Y+.215,.345],target:[-.002,Y,.198],fov:31},{t:206.4,pos:[-.008,Y+.205,.340],target:[.000,Y,.198],fov:30}],{hand:.05})},
/* 08 and an envelope with no ship in it */
{id:'s05_08',beats:['s05b04'],t0:206.4,t1:209.28,...DESK,step:24,
 async setup(c){prints(c,'tl');c.before(t=>{c.set.prints([1,1,0]);c.set.medals(1,1,(t-206.65)/.45)})},
 camera:rig([{t:206.4,pos:[.105,Y+.265,.42],target:[.108,Y,.185],fov:38},{t:209.28,pos:[.125,Y+.245,.405],target:[.125,Y,.185],fov:37}],{hand:.05})},
/* 09 an old navy hull in the mud, and two people who should know better */
{id:'s05_09',beats:['s05b05'],t0:209.28,t1:211.55,...MUD,relight:{rimI:.9,rimD:[60,20],rimC:[1,.90,.78],grade:{exposure:1.06,contrast:1.12,sat:1.06}},
 async setup(c){const s=await c.actor('sylvia'),l=await c.actor('light40');s.mountY=-1;l.mountY=-1;
  s.path([{t:206,x:5.2,z:1.5},{t:211.5,x:2.95,z:.55}],{stride:.9});l.path([{t:206,x:5.6,z:4.3},{t:211.7,x:3.6,z:3.0}]).pose('idle').look([0,.6,.5]);s.look([1.5,.4,.6]).emotion('happy',.6);l.emotion('worried',.5)},
 camera:rig([{t:209.28,pos:[9.7,.70,8.3],target:[.4,.45,.6],fov:34},{t:211.55,pos:[9.5,.68,8.0],target:[.6,.42,.6],fov:33}],{hand:.10}),post:{shadow:[2,.4,1,6]}},
/* 10 she knocks. It answers. "This one" */
{id:'s05_10',beats:['s05b05'],t0:211.55,t1:214.45,...MUD,relight:{rimI:1.4,rimD:[55,16],rimC:[1,.90,.78],grade:{exposure:1.06,contrast:1.10,sat:1.06}},face:{fill:.05},
 async setup(c){const s=await c.actor('sylvia');s.mountY=-1;s.place(2.47,.50,-PI/2+.70);const K=[212.05,212.32];
  s.pose('idle').look([1.75,.25,1.0]).look([3.7,.80,2.6],{t:213.0,blend:.35}).emotion('thinking',.6).emotion('happy',1.0,{t:213.15,blend:.4});
  const W=wallX(c);const hit=t=>Math.max(...K.map(k=>bump(t,k,.09,.12)));s.contact('R',{ref:'back',shape:'fist',lean:true,at:t=>[W+.13-.115*hit(t),.05+.03*(1-hit(t)),.92],f:[-.25,.95,.1],n:[.97,.2,.1],w:[[211.2,0],[211.6,1],[213.3,1],[213.8,0]]});
  s.key('hd',[[212.35,[0,0,0]],[212.6,[.02,0,.14]],[212.95,[.02,0,.14]],[213.2,[0,0,0]],[213.55,[.10,0,0]],[213.9,[-.02,0,0]],[215,[0,0,0]]])},
 camera:rig([{t:211.55,pos:[3.95,.62,2.75],target:[2.35,.42,.72],fov:26},{t:214.45,pos:[3.85,.62,2.65],target:[2.42,.45,.70],fov:25}],{hand:.12}),post:{shadow:[2.4,.3,.6,1.8],aperture:.2,focus:[2.62,.45,.5]}},
/* 11 forty pounds. He looks at the wreck; he looks at her; he has already lost */
{id:'s05_11',beats:['s05b05'],t0:214.45,t1:217.16,...MUD,relight:{rimI:1.4,rimD:[70,16],rimC:[1,.90,.78],grade:{exposure:1.06,contrast:1.10,sat:1.06}},face:{fill:.05},catch:1,
 async setup(c){const l=await c.actor('light40'),s=await c.actor('sylvia');l.mountY=-1;s.mountY=-1;s.place(1.9,-1.6,.31);s.look(()=>eyesOf(l)).emotion('happy',.8);l.place(3.35,2.15,-2.05).pose('idle').look([.4,.9,2.8]).look([.6,.0,-1.5],{t:215.15,blend:.4}).look(()=>eyesOf(s),{t:216.0,blend:.3}).emotion('worried',.7).emotion('thinking',.6,{t:215.2,blend:.3}).emotion('happy',.55,{t:216.25,blend:.4});l.face_('browUpL',[[214.9,0],[215.1,.6],[215.8,.4],[216.3,0]]);l.lungs([[215.4,0],[215.95,.9],[216.5,0]])},
 camera:rig([{t:214.45,pos:[2.12,.74,.24],target:[3.30,.62,2.05],fov:22},{t:217.16,pos:[2.15,.74,.30],target:[3.30,.65,2.05],fov:20}],{hand:.12}),post:{shadow:[3,.4,1.9,1.8],aperture:.2,focus:[3.3,.7,2.1]}},
/* 12 the same frame: paint, water, evening sun */
{id:'s05_12',beats:['s05b06'],t0:217.16,t1:219.55,...EVE,xfade:.9,relight:{sunC:[1,.76,.52],sunI:5.4,rimI:1.2,grade:{exposure:1.0}},
 async setup(c){await couple(c)},
 camera:t=>({pos:[9.5,.68,8.0],target:[.6,.42+.55*EASE.ss(cl((t-217.3)/2.2)),.6],fov:mix(33,35,EASE.ss(cl((t-217.3)/2.2)))}),post:{shadow:[0,.8,0,10]}},
/* 13 "a tramp": she says it with love. He takes it as a rank */
{id:'s05_13',beats:['s05b06'],t0:219.55,t1:222.19,...EVE,relight:{sunC:[1,.74,.48],sunI:4.6,rimI:1.1,rimD:[120,16],rimC:[1,.88,.76],grade:{exposure:.95}},face:{fill:.03},catch:1,
 async setup(c){const[l,s]=await couple(c);s.look(()=>eyesOf(l)).look([6,1.2,-1],{t:221.35,blend:.4}).emotion('happy',1.0);s.laugh?.(.0);s.laugh?.(.5,{t:220.7,blend:.3});l.look([6,1.0,-1]).look(()=>eyesOf(s),{t:220.55,blend:.35}).emotion('happy',.45).emotion('happy',.95,{t:220.9,blend:.4});l.face_('browUpL',[[220.6,0],[220.85,.5],[221.5,.1],[222.3,0]])},
 camera:t=>{const u=(t-219.55)/2.64;return{pos:[3.15-.12*u,1.62,-3.55],target:[.98,1.50,-1.0],fov:26-u,focus:[1.15,1.55,-1.0],aperture:.2}},post:{shadow:[1,1.3,-1,1.8]}},
];
/** where the skin of the wreck is at the height of her fist (measured by ray) */
function wallX(){return 1.94}
async function couple(c){const S=c.set,l=await c.actor('light40'),s=await c.actor('sylvia');S.ride(l);S.ride(s);l.place(1.12,-.84,PI/2+.15).pose('idle');s.place(1.18,-1.28,PI/2+.05).pose('idle').emotion('happy',.8);l.emotion('happy',.5);
 for(const[a,sd,z]of[[s,'L',-1.16],[s,'R',-1.42]])a.contact(sd,{ref:'palm',shape:'drape',lean:false,at:()=>S.toWorld([1.60,.80,z]),f:()=>[.9,-.1,0],n:[0,-1,0]});handOnShoulder(l,s,{side:'R',on:'near'});return[l,s]}
