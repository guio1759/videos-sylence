// Scene 3, the island. She is alone among four men; the flagpole. The tying is never shown: only the page before it and the figure after it.
// Screen direction: the sea (the way home) is screen left, the camp and the men are screen right.
import{T,V,rig,LENS,orb,off,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,makeLine,plume}from'./core.js';
import{pencilOn}from'../chars/char.js';
import{knightDiary}from'../sets/docs.js';
import{sewing,loc,rate,bag}from'./s02.js';
const SEP={set:'beach_camp',state:'autumn1921'},NOV={set:'beach_camp',state:'autumn1921_snow'};
const AF={rimI:1.2,rimC:[1,.90,.80]};
const WIND={fall:{v:[7.5,-1.4,1.2],size:.012,str:.030,n:5200,a:.9,box:[14,6,14]},veil:[.55,.35,[1.1,1.1,1.15]],wind:2.2,fog:{c:[.42,.48,.58],s:[.50,.54,.60],d:.020,h:.01,start:3,max:.95},snow:.95,sea:'broken',grade:{exposure:.98,contrast:1.12,sat:.86,shadowTint:[-.010,.0,.022]}};
const SHIP=[52,1.2,108];
const ground=(c,a)=>c.onGround(a);
/* the four men at a distance: the same men, busy in a different way */
const case_=bag;
const carryBox=(c,a,s=.8,name='crate_plank')=>{const o=c.prop(name);o.scale.setScalar(s);c.after(()=>{const L=new T.Vector3().setFromMatrixPosition(a.sock.L.matrixWorld),R=new T.Vector3().setFromMatrixPosition(a.sock.R.matrixWorld);o.position.copy(L).add(R).multiplyScalar(.5);o.rotation.y=a._r.yaw});return o};
/* the suitcase stands on edge; she sits on it */
const SX=-.6,SZ=6.0,SY=.15;
const seated=(c,a,yaw=SY)=>{a.place(SX,SZ,yaw).pose('sit',{seat:.43});a.lay.push((t,p)=>{p.st=p.st.map((q,i)=>[q[0],q[1]-(i?.14:.06),q[2]])});const s=c.prop('suitcase');c.seat=s;s.scale.setScalar(.78);s.position.set(SX,.468,SZ-.03);s.rotation.set(0,yaw,0);return s};
/* Ada at the heap of torn boots: she sits on a crate, the heap in front of her */
const BX=-1.0,BZ=2.85;
const atBoots=(c,a,{ph})=>{a.place(BX,BZ,.12).pose('sit',{seat:.33});const s=c.prop('crate_plank');s.scale.setScalar(.82);const b=new T.Box3().setFromObject(s);s.position.set(BX,.33-b.max.y,BZ-.03);s.rotation.y=.1;const h=c.prop('boot_heap');h.position.set(-1.05,-.02,3.72);h.rotation.y=.5;h.scale.setScalar(1.15);const h2=c.prop('boot_heap');h2.position.set(-1.45,-.03,3.55);h2.rotation.y=2.4;
 return sewing(c,a,loc(BX,BZ,.12),{ph,y:.64,f:.29})};
const stamp=(a,p)=>a.lay.push((t,q)=>{const u=(t*1.7+p)%2,k=Math.sin(PI*(u%1));q.lift=u<1?[.9*k,0]:[0,.9*k];q.hip=[q.hip[0]+(u<1?-1:1)*.025*k,q.hip[1]-.01,q.hip[2]]});
/* pole */
const PX=2.5,PZ=2.4,TX=2.5,TZ=2.70;
/* Ada standing against the pole, a rope round her waist. We never see it put there. off = the moment it goes slack */
function tied(c,a,{off=1e9}={}){a.place(TX,TZ,-.05).pose('alert').look([.6,1.25,14]).emotion('determined',.5);a.mountY=.20;
 c.rope=waistRope(c,t=>curve([[off,0],[off+.62,1,'in'],[1e9+9,1]],t))}
/* one and the same rope in every shot: tied round her and the pole, or lying where it fell. It is never hidden */
function waistRope(c,u){const r=c.prop('rope_waist');r.position.set(TX,0,TZ-.115);c.before(t=>r.userData.set(u(t),{rx:.178,rz:.285,y:1.04,hem:.30,ground:.225,side:-1}));return r}
/* Knight on his bunk with the diary; the words are uncovered as he speaks them */
const KX=.98,KZ=-.28,BKL=[KX-.36,.845,KZ];
const LINE=(()=>{let C=null;return()=>{if(C)return C;const TXT='The seamstress refused to patch a pair of boots today. So I tied her to the flagpole until she promised to repair them.'.split(' '),g=document.createElement('canvas').getContext('2d');g.font='76px SetHand';let cx=150,cy=290;const o=[];for(const w of TXT){const W=g.measureText(w+' ').width;if(cx+W>1050){cx=150;cy+=76*1.18*60*2/76/1.18*.79}o.push({x:cx,y:cy,w:W});cx+=W}return C=o}})();
const WT=t=>[116.18,116.42,116.77,117.72,117.87,118.15,118.24,118.47,118.63,118.93,119.80].reduce((k,a,i,A)=>t>=a?i+cl((t-a)/((A[i+1]??a+1)-a)):k,0);
const penAt=t=>{const L=LINE(),k=WT(t),i=Math.min(L.length-1,Math.floor(k)),f=k-i;return[L[i].x+L[i].w*f*.92,L[i].y,i,f]};
/* page pixel -> world. The book lies on his knees, tilted towards him; he faces -x, so the top of the page points to -x */
const TILT=.30,toW=(px,py,h=0)=>{const x=.0525-.0504+.1008*px/1130,z=-.080+.160*py/1580;const p=V(x*1.35,.013*1.35+h,z*1.35).applyEuler(new T.Euler(TILT,PI/2,0,'YXZ'));return[BKL[0]+p.x,BKL[1]+p.y,BKL[2]+p.z]};
function atDiary(c,K,close=0){K.place(KX,KZ,-PI/2).pose('writeLap',{on:'sit',seat:.45}).key('sp',[[0,[-.06,0,0]]]);const b=c.prop('diary_open');b.scale.setScalar(1.35);b.position.set(...BKL);b.rotation.set(TILT,PI/2,0,'YXZ');
 let page=null;b.traverse(m=>{if(m.isMesh&&m.name=='')page=m});const full=knightDiary('nov23'),cv=document.createElement('canvas');cv.width=full.width;cv.height=full.height;const g=cv.getContext('2d'),tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=8;tx.flipY=page.material.map.flipY;page.material=page.material.clone();page.material.map=tx;c.page=page;let sig='';
 c.before(t=>{const[x,y,i,f]=penAt(t),k=x.toFixed(0)+y;if(k==sig)return;sig=k;g.drawImage(full,0,0);const H=95,top=y-72;const clean=(x0,y0,w,h)=>{for(let q=0;q<h;q+=60){const hh=Math.min(60,h-q);g.drawImage(full,x0,1020+((y0+q)%60),w,hh,x0,y0+q,w,hh)}};clean(x,top,1080-x,H+4);clean(130,top+H,950,900-(top+H));tx.needsUpdate=true});
 // tripod grip, the lead on the last letter; for the lick the same hand goes to the mouth
 const pn=c.prop('pencil',null);K.hold('Rc',pn,{pos:[0,.0325,0]});const wr=t=>{const[x,y,i,f]=penAt(t),w=f>0&&f<1?1:0;return toW(x+4*w*Math.sin(t*26),y-14+13*w*Math.sin(t*19+1),.0015+.006*(1-w))};
 pencilOn(K,{at:wr,u:[0,0,-1],n:[.295,.955,0],w:close?undefined:[[0,1],[115.68,1],[115.95,0],[116.12,0],[116.45,1]]});
 if(!close)K.contact('R',{ref:'pinch',shape:'pencil',at:()=>{const p=K.at('mouth');return[p.x-.058,p.y-.020,p.z-.026]},f:[.42,.80,.30],n:[.80,-.30,.35],w:[[115.68,0],[115.95,1],[116.12,1],[116.45,0]]});
 K.grab('L',{at:()=>{if(close)return[KX-.05,.62,KZ+.30];const p=toW(-1350,1050,-.070);return[p[0],p[1],p[2]]},f:[-.75,.1,-.35],n:[.1,.9,-.2],curl:.25,thumb:.5,w:[[0,1]]})}
export const shots=[
/* 01 "very large": crane down from the scale of the island to the size of her */
{id:'s03_01',beats:['s03b01'],t0:93.35,t1:96.25,...SEP,ok:['MUTE'],step:24,
 async setup(c){const a=await c.actor('ada_island'),K=await c.actor('knight_strong'),M=await c.actor('maurer'),G_=await c.actor('galle'),A=await c.actor('crawford_stubble');c.set.camp.flagUp=0;c.hide(c.set.D.flag);for(const x of[a,K,M,G_,A])ground(c,x);
  a.place(.2,10.2,PI).pose('suitcase').look([-1,3.5,-30]);case_(c,a);a.lungs([[93.8,0],[95.2,1],[96.4,.7]]);
  K.path([{t:92,x:4.2,z:8.4},{t:98,x:-.2,z:3.0}]).pose('carry');carryBox(c,K);M.path([{t:91,x:-3.4,z:7.0},{t:94.6,x:-5.4,z:2.4}],{gait:'run'}).pose('wave',{side:'R',big:1});G_.path([{t:92,x:-1.8,z:7.6},{t:95.2,x:-4.4,z:2.2}],{gait:'run'});A.place(1.6,3.6,2.6).pose('wave',{side:'L',big:1})},
 camera:rig([{t:93.35,pos:[1.7,6.4,18.6],target:[-.9,4.6,-6],fov:46},{t:96.25,pos:[1.05,1.45,13.4],target:[-.35,2.15,2],fov:42}],{hand:.04}),post:{shadow:[0,0,8,8],grade:{ao:0}},cast:['ada_island'],
 text:[{kind:'label',text:'Wrangel Island, September 16, 1921',t0:93.75,t1:96.2,in:.45,out:.3,x:.062,y:.905,size:50}]},
/* 02 "I thought at first...": the ship is already small */
{id:'s03_02',beats:['s03b01'],t0:96.25,t1:97.58,...SEP,ok:['MUTE'],relight:{...AF,rimD:[150,18]},catch:.9,
 async setup(c){const a=await c.actor('ada_island');ground(c,a);a.path([{t:95,x:.2,z:10.2,yaw:PI-.25},{t:96.7,x:.2,z:10.2,yaw:PI-.25},{t:97.35,x:.2,z:10.2,yaw:PI-.62},{t:100,x:.2,z:10.2,yaw:PI-.62}]).pose('suitcase');case_(c,a);
  a.look([-1,1.6,-8]).look(SHIP,{t:96.45,blend:.5,w:.62}).look([-3,1.3,2.0],{t:98.45,blend:.35}).emotion('worried',.6).emotion('sad',.6,{t:97.0,blend:.6}).emotion('worried',.4,{t:98.8,blend:.3});a.lungs([[96.6,0],[97.3,1],[98.2,.1],[98.7,.1],[99,.6]]);a.key('hip',[[97.4,[0,0,0]],[97.9,[.03,0,-.03]],[98.7,[.03,0,-.03]],[99.1,[0,0,0]]])},
 camera:rig([{t:96.25,pos:[-.95,1.02,8.95],target:[.50,.76,10.9],fov:26,focus:[.2,1.02,10.2],aperture:.12},{t:99.35,pos:[-.85,1.02,9.0],target:[.48,.78,10.9],fov:24}],{hand:.13}),post:{shadow:[.2,.4,10,2]}},
/* 02b "...that I would turn back": the thought on her face. Then somebody laughs behind her */
{id:'s03_02b',beats:['s03b01'],t0:97.58,t1:99.35,...SEP,ok:['MUTE'],relight:{...AF,rimD:[60,16],rimI:.7},catch:.95,
 async setup(c){const a=await c.actor('ada_island'),K=await c.actor('knight_strong'),M=await c.actor('maurer');for(const x of[a,K,M])ground(c,x);a.place(.2,10.2,.45).pose('suitcase');case_(c,a);
  a.look(SHIP).look([-4,1.35,8.6],{t:98.62,blend:.32}).emotion('sad',.55).emotion('worried',.35,{t:98.75,blend:.3});a.face_('gaze',[[97.8,[0,0]],[97.95,[0,.16]],[98.4,[0,.16]],[98.55,[0,0]]]).face_('smile',[[98.9,0],[99.3,.18]]);a.lungs([[97.5,.9],[98.2,0],[98.6,.1],[99.0,.7]]);
  K.path([{t:97,x:-2.6,z:3.6},{t:100,x:-5.2,z:2.2}],{gait:'run'}).pose('wave',{side:'L',big:1}).laugh(1);M.path([{t:97,x:-6.0,z:2.8},{t:100,x:-3.4,z:3.9}],{gait:'run'}).pose('wave',{side:'R',big:1}).laugh(1)},
 camera:rig([{t:97.58,pos:[1.18,.86,11.65],target:[.12,.88,10.2],fov:27,focus:[.2,1.02,10.28],aperture:.35},{t:99.35,pos:[1.10,.86,11.52],target:[.10,.89,10.2],fov:25.5}],{hand:.13}),post:{shadow:[.1,.5,10,2]},cast:['ada_island']},
/* 03 "the boys": four grown men with a flag and nobody to stop them. She sighs, puts the case down and gets on with it */
{id:'s03_03',beats:['s03b01'],t0:99.35,t1:102.705,...SEP,ok:['MUTE'],relight:{...AF,rimD:[60,18],rimI:.8},catch:.9,
 async setup(c){const a=await c.actor('ada_island'),K=await c.actor('knight_strong'),M=await c.actor('maurer'),G_=await c.actor('galle'),A=await c.actor('crawford_stubble');c.set.camp.flagUp=0;c.hide(c.set.D.flag);for(const x of[K,M,G_,A])ground(c,x);
  a.place(SX,SZ,.75).pose('suitcase').pose('sit',{seat:.43,t:100.45,blend:.85}).look([-3,1.3,1.5]).look([SX+.4,.75,SZ+.4],{t:101.85,blend:.4}).emotion('worried',.4).emotion('relieved',.55,{t:101.15,blend:.4});
  a.lungs([[99.4,.2],[99.9,1],[100.55,0]]);a.key('hd',[[99.8,[0,0,0]],[100.2,[-.03,.06,0]],[100.45,[.02,-.07,0]],[100.7,[0,.05,0]],[100.95,[0,0,0]]]).key('sp',[[100.4,[0,0,0]],[100.8,[.18,0,0]],[101.4,[0,0,0]]]);
  const s=c.prop('suitcase'),L=loc(SX,SZ,.75);s.scale.setScalar(.78);c.before(t=>{const u=sm(99.75,100.4,t),h=.05*Math.sin(PI*u),p=L(-.26*(1-u),.468+.05*(1-u)+h,-.03+.03*(1-u));s.position.set(...p);s.rotation.set(0,.75+(1-u)*PI/2,0)});a.grab('R',{at:t=>{const p=s.position;return[p.x,p.y,p.z]},f:[.1,-.95,.1],n:[.9,0,-.4],curl:.85,w:[[0,1],[100.42,1],[100.75,0]]});a.lay.push((t,p)=>{const u=sm(100.6,101.1,t);p.st=p.st.map((q,i)=>[q[0],q[1]-(i?.14:.06)*u,q[2]])});
  K.place(-3.9,1.6,.6).pose('hips').laugh(1).look([-2.4,1.2,1.4]).look([-6,1.3,3.4],{t:101.1,blend:.4}).emotion('happy',1);K.key('hip',[[99,[0,0,0]],[100.3,[.05,-.01,0]],[101.6,[-.05,-.01,0]],[103,[0,0,0]]]);A.path([{t:98,x:-.4,z:.6},{t:101.2,x:-2.7,z:1.5}],{gait:'run'}).pose('raiseR',{t:99.0,blend:.5}).pose('hips',{t:101.3,blend:.7}).laugh(.8).emotion('happy',1).look([-3.9,1.7,1.6]);
  M.path([{t:98,x:-7.6,z:3.4},{t:104,x:-4.9,z:3.0}]).pose('carry').look([-4,1.4,1.8]).emotion('happy',.6);carryBox(c,M,.8);G_.path([{t:98,x:-8.4,z:.8},{t:101.4,x:-6.3,z:2.0},{t:104,x:-6.3,z:2.0}],{gait:'run'}).pose('idle').pose('wave',{side:'R',big:1,t:99.6,blend:.5}).pose('coverMouth',{t:101.5,blend:.6}).laugh(1).look([-3,1.4,1.8]).emotion('happy',1);
  // hands to the lap, a needle out of nowhere, the thread through the eye
  const H=(sd)=>t=>{const u=sm(101.55,102.0,t),v=sm(102.15,102.5,t);return L(sd*mix(.075,mix(.035,.055*(sd<0?1+.9*v:1),u),u),mix(.665,.80,u)+(sd<0?.02*v:0),mix(.20,.275,u))};
  a.grab('L',{at:H(1),f:[-.35,.15,.85],n:[-.35,-.75,.2],curl:t=>mix(.25,.62,sm(101.5,101.9,t)),index:t=>mix(.25,.42,sm(101.5,101.9,t)),thumb:.7,w:[[100.9,0],[101.35,1]]});a.grab('R',{at:H(-1),f:[.75,.15,.45],n:[.1,-.8,-.35],curl:t=>mix(.25,.66,sm(101.5,101.9,t)),index:t=>mix(.25,.44,sm(101.5,101.9,t)),thumb:.75,w:[[100.9,0],[101.35,1]]});
  const nd=c.prop('needle'),th=c.add(makeLine(.0011,0xf4ead2,14));c.after(t=>{const l=V().setFromMatrixPosition(a.sock.Lp.matrixWorld),q=V().setFromMatrixPosition(a.sock.Rp.matrixWorld);nd.visible=th.visible=t>101.55;nd.position.copy(l);nd.rotation.set(.2,0,.5);const e=l.clone().add(V(.012,.03,0));th.set(q,t>102.15?e:q.clone().add(V(.03,.01,0)),.012)})},
 camera:rig([{t:99.35,pos:[1.35,1.05,7.35],target:[-1.10,.92,5.0],fov:33,focus:[SX,1.05,SZ],aperture:.15},{t:102.7,pos:[1.15,.98,7.25],target:[-1.12,.80,5.0],fov:31}],{hand:.12}),post:{shadow:[-1.5,.4,5,4.5]},cast:['ada_island']},
/* 04 for Britain */
{id:'s03_04',beats:['s03b02'],t0:102.705,t1:105.25,...SEP,relight:{...AF,rimD:[40,15],rimI:.8},step:24,
 async setup(c){const K=await c.actor('knight_strong'),M=await c.actor('maurer'),G_=await c.actor('galle'),A=await c.actor('crawford_stubble');c.touch(c.set.D.flag);const F=t=>curve([[102.5,.07],[105.4,.74,'l']],t);c.before(t=>{c.set.camp.flagUp=F(t)});c.after(()=>{});
  A.place(2.98,2.95,-2.55).pose('haulUp',{speed:1.15}).look([2.6,9,2.4]).emotion('happy',.9);K.place(2.15,3.15,2.55).pose('haulUp',{speed:1.15}).look([2.6,9,2.4]).emotion('happy',.6);M.place(1.05,3.3,.95).pose('salute').look([2.6,8,2.4]).emotion('happy',.8).laugh(.4);G_.place(.35,2.9,1.0).pose('idle').pose('salute',{t:103.1,blend:.4,side:'R'}).look([2.6,8,2.4]).emotion('happy',1)},
 camera:rig([{t:102.7,pos:[4.6,.75,7.0],target:[1.95,1.75,2.6],fov:36},{t:103.3,pos:[4.6,.75,7.0],target:[1.98,2.0,2.6],fov:36},{t:105.25,pos:[4.5,.72,6.8],target:[2.5,7.6,2.4],fov:38,ease:'s'}],{hand:.10}),post:{shadow:[2,0,3,4]}},
/* 05 they salute the flag; she watches the ship */
{id:'s03_05',beats:['s03b02'],t0:105.25,t1:107.497,...SEP,relight:{...AF,rimD:[20,16],rimI:1.0},catch:.9,
 async setup(c){const a=await c.actor('ada_island'),K=await c.actor('knight_strong'),M=await c.actor('maurer'),A=await c.actor('crawford_stubble'),k=await c.actor('kitten');c.before(()=>{c.set.camp.flagUp=.97});
  seated(c,a,.35);sewing(c,a,loc(SX,SZ,.35),{ph:rate(105.0,.9,[106.35,200]),y:.62,f:.26});a._yw=.35;k.place(SX-.62,SZ+.42,1.1).pose('sit').look([SX+.1,.7,SZ+.35]);a.look([SX+.3,.7,SZ+.4]).look(SHIP,{t:105.95,blend:.45}).emotion('neutral',1).emotion('worried',.7,{t:106.2,blend:.6});a.stare(106.2,107.6);a.lungs([[106.3,0],[106.9,.8],[107.4,.2]]);
  for(const x of[K,M,A])ground(c,x);K.place(2.0,3.3,2.5).pose('salute').look([2.5,9,2.4]);A.place(2.95,3.1,-2.5).pose('salute').look([2.5,9,2.4]);M.place(3.75,2.6,-1.6).pose('salute').look([2.5,9,2.4])},
 camera:rig([{t:105.25,pos:[-1.75,.98,8.05],target:[.10,1.08,5.0],fov:33,focus:[2.2,1.5,3.1],aperture:.3},{t:105.7,pos:[-1.72,.97,8.0],target:[.05,1.06,5.0],fov:33,focus:[2.2,1.5,3.1]},{t:106.2,pos:[-1.68,.97,7.95],target:[-.10,.99,5.4],fov:32,focus:[SX,1.02,SZ+.1]},{t:107.5,pos:[-1.60,.97,7.80],target:[-.20,.98,5.6],fov:29,focus:[SX,1.02,SZ+.1]}],{hand:.12}),post:{shadow:[0,.5,5,3.5]},cast:['ada_island']},
/* 06 the job: a mountain of boots, one needle, four cold men */
{id:'s03_06',beats:['s03b03'],t0:107.497,t1:110.45,...NOV,relight:{...AF,rimD:[30,16],rimC:[.95,.97,1],rimI:.8},catch:.9,
 async setup(c){const a=await c.actor('ada_island'),K=await c.actor('knight_strong'),M=await c.actor('maurer'),G_=await c.actor('galle'),A=await c.actor('crawford_stubble');atBoots(c,a,{ph:rate(107.2,1.35)});
  a.look([BX+.1,.7,BZ+.45]).emotion('determined',.4);
  K.place(.92,.30,.05).pose('crossed').emotion('worried',.5);M.place(-2.95,.25,.35).pose('coverMouth',{two:1}).look([-2.7,1.2,3]);A.place(.15,-.35,-.2).pose('crossed').shiver(1);G_.path([{t:106.5,x:-3.95,z:-.4},{t:108.1,x:-3.95,z:-.4,yaw:.2},{t:112,x:-3.95,z:-.4,yaw:.25}]).pose('crossed').shiver(1);for(const[x,p]of[[K,.0],[M,1.3],[A,.6],[G_,2.1]])stamp(x,p)},
 camera:rig([{t:107.5,pos:[-.10,.62,6.05],target:[-1.05,.86,2.2],fov:32,focus:[BX,1.0,BZ],aperture:.12},{t:110.45,pos:[-.22,.62,5.75],target:[-1.05,.86,2.2],fov:31}],{hand:.10}),post:{shadow:[-1.2,.4,1.6,5.5]},cast:['ada_island']},
/* 07 homesick (eyes to the sea, the needle slows) > polar bears (something behind the wind) */
{id:'s03_07',beats:['s03b03'],t0:110.45,t1:113.35,...NOV,relight:{...AF,rimD:[25,18],rimC:[.95,.97,1],rimI:1.0},catch:.9,
 async setup(c){const a=await c.actor('ada_island');atBoots(c,a,{ph:t=>curve([[110,103.4],[110.9,104.36,'out'],[120,104.40]],t)});
  a.look([BX+.1,.7,BZ+.45]).look([-14,1.3,20],{t:110.95,blend:.5}).look([14,1.2,-2.5],{t:112.02,blend:.22,blink:false}).look([9,1.2,-5],{t:112.75,blend:.3,blink:false});a.stare(112,113.4);a.emotion('neutral',1).emotion('sad',.7,{t:111.0,blend:.5}).emotion('afraid',.95,{t:112.04,blend:.25});
  a.lungs([[111.0,0],[111.6,.7],[111.95,0],[112.15,1,'out'],[113.4,.95]]);a.holdBreath(112.1,114);a.key('sp',[[112.0,[0,0,0]],[112.3,[-.05,-.12,0]],[114,[-.05,-.16,0]]])},
 camera:rig([{t:110.45,pos:[-.42,1.0,4.55],target:[-1.0,.98,3.0],fov:25,focus:[BX,1.03,BZ+.1],aperture:.4},{t:113.35,pos:[-.46,1.0,4.30],target:[-1.0,.99,3.0],fov:23}],{hand:.16}),post:{shadow:[-1,.6,2.9,1.8]}},
/* 08 "can't work at all": the needle in the air. A shadow, then one more pair */
{id:'s03_08',beats:['s03b03'],t0:113.35,t1:115.531,...NOV,relight:{...AF,rimD:[25,18],rimC:[.95,.97,1],rimI:.9},catch:.9,
 async setup(c){const a=await c.actor('ada_island'),K=await c.actor('knight_strong');atBoots(c,a,{ph:t=>104.40});
  a.look([9,1.2,-5]).look([BX+.05,.45,BZ+.75],{t:113.6,blend:.5}).look([-2.05,1.75,4.35],{t:115.08,blend:.35}).emotion('afraid',.5).emotion('sad',.8,{t:113.6,blend:.6}).emotion('worried',.8,{t:115.1,blend:.3});a.lungs([[113.4,.9],[114.0,0]]);a.key('sh',[[114.92,[0,0]],[115.0,[.35,.35],'out'],[115.4,[.10,.10]]]).key('hd',[[114.92,[0,0,0]],[115.0,[-.10,0,0],'out'],[115.3,[0,0,0]]]);a.eyes(0).eyes(1,{t:114.94,blend:.06}).eyes(0,{t:115.06,blend:.14});
  K.path([{t:112.9,x:-3.9,z:4.5},{t:114.35,x:-1.80,z:3.62,yaw:1.55},{t:116,x:-1.80,z:3.62}]).pose('idle').look([BX,.4,3.7]);ground(c,K);
  const D=t=>cl((t-114.66)/.30),B=[c.prop('boot'),c.prop('boot')],hx=t=>mix(-1.55,-1.36,sm(114.2,114.6,t)),hy=t=>.98+.08*sm(114.3,114.55,t);K.grab('R',{at:t=>[hx(t),hy(t),3.66],f:[.75,-.55,0],n:[-.3,-.7,.4],curl:t=>t<114.66?.8:.15,w:[[113.6,0],[114.1,1],[115.05,1],[115.5,0]]});
  c.after(t=>{const h=V().setFromMatrixPosition(K.sock.R.matrixWorld);B.forEach((b,i)=>{const T0=.96+i*.035,q=D(t-i*.035),k=q*q,bn=q>=1?.03*Math.exp(-(t-114-T0)*9)*Math.abs(Math.sin((t-114-T0)*17)):0,x0=q>0?hx(114.6)+.02:h.x+.02,y0=q>0?hy(114.6)-.05:h.y-.05,z0=q>0?3.66:h.z;b.position.set(mix(x0,-1.12+(i-.5)*.26,k),mix(y0,.24+i*.03,k)+bn,mix(z0+(i-.5)*.10,3.74+i*.06,k));b.rotation.set(mix(.2,1.35-i*.4,k),mix(.5,1.6+i*1.9,k),mix(.1,.5-i,k))})});c.dim(t=>1-.35*sm(113.7,114.4,t))},
 camera:rig([{t:113.35,pos:[-.25,.60,5.15],target:[-1.18,.62,2.9],fov:35,focus:[BX,1.0,BZ+.1],aperture:.22},{t:114.9,pos:[-.28,.60,5.05],target:[-1.18,.62,2.9],fov:34,focus:[BX,1.0,BZ+.1]},{t:115.5,pos:[-.28,.60,5.05],target:[-1.18,.64,2.9],fov:33.5}],{hand:.12,shakes:[{t:114.88,a:.35}]}),post:{shadow:[-1.3,.6,3.4,3]},cast:['ada_island']},
/* 09 a warm lamp, a dry throat, a man writing down the weather */
{id:'s03_09',beats:['s03b04'],t0:115.531,t1:117.65,ok:['MUTE'],set:'tent',state:'first_winter',relight:{rimI:.55,rimC:[1,.72,.42],rimD:[-75,16]},catch:.8,
 async setup(c){const K=await c.actor('knight_strong'),k=await c.actor('kitten');k.place(0,30,0);/* a second actor makes core.js solve in three passes, so K.at() is this frame's */atDiary(c,K);K.look([KX-.30,.86,KZ]).look([KX-2.2,1.9,KZ+.5],{t:115.62,blend:.3}).look([KX-.30,.86,KZ],{t:116.55,blend:.35}).emotion('neutral',1).emotion('thinking',.55,{t:115.65,blend:.3}).emotion('neutral',1,{t:116.6,blend:.4});
  K.stare(115.75,116.5).face_('OO',[[115.75,0],[115.95,.35],[116.2,.35],[116.4,0]]).face_('jaw',[[115.8,0],[116.0,.12],[116.25,0]]);K.key('hd',[[0,[-.24,0,0]]])},
 camera:rig([{t:115.5,pos:[-.52,1.26,.62],target:[KX-.12,1.20,KZ+.02],fov:31,focus:[KX-.1,1.4,KZ],aperture:.3},{t:117.65,pos:[-.42,1.26,.54],target:[KX-.13,1.18,KZ+.02],fov:29}],{hand:.10}),post:{shadow:[.7,.8,-.2,1.8]},
 text:[{kind:'label',text:'Lorne Knight\u2019s diary, November 23, 1921',t0:115.75,t1:119.7,in:.35,out:.01,x:.062,y:.905,size:46}]},
/* 10 the page. The words arrive as he says them; nothing in the hand changes */
{id:'s03_10',beats:['s03b04'],t0:117.65,t1:119.75,set:'tent',state:'first_winter',ok:['OUT','EYES','MUTE'],relight:{rimI:.35,rimC:[1,.72,.42],rimD:[-75,30]},
 async setup(c){const K=await c.actor('knight_strong');atDiary(c,K,1);K.place(KX+.20,KZ,-PI/2).key('sp',[[0,[-.42,0,0]]]);K.look([KX-.3,.86,KZ]);},
 camera:rig([{t:117.65,pos:[KX-.12,1.26,KZ-.03],target:[KX-.385,.86,KZ-.06],fov:26},{t:119.75,pos:[KX-.13,1.23,KZ-.035],target:[KX-.385,.86,KZ-.065],fov:24.5}],{hand:.08}),post:{shadow:[KX-.3,.8,KZ,.8]},
 text:[{kind:'label',text:'Lorne Knight\u2019s diary, November 23, 1921',t0:115.75,t1:119.7,in:.35,out:.3,x:.062,y:.905,size:46}]},
/* 11 hard cut. How small it looks from here */
{id:'s03_11',beats:['s03b04'],t0:119.75,t1:122.4,...NOV,relight:WIND,step:24,
 async setup(c){tied(c,await c.actor('ada_island'))},
 camera:rig([{t:119.75,pos:[-1.6,1.25,15.8],target:[1.4,2.35,2.4],fov:31},{t:122.4,pos:[-1.45,1.22,15.0],target:[1.4,2.25,2.4],fov:30}],{hand:.10}),post:{shadow:[2,0,3,5]},cast:['ada_island']},
/* 12 she is not struggling. She looks at the sea */
{id:'s03_12',beats:['s03b04'],t0:122.4,t1:124.635,...NOV,relight:{...WIND,rimI:.9,rimC:[.95,.97,1],rimD:[-25,14]},catch:.9,
 async setup(c){const a=await c.actor('ada_island');tied(c,a);a.emotion('sad',.45).emotion('determined',.55,{t:123.0,blend:.6}).stare(122.6,124.7);a.lungs([[122.4,.2],[123.2,1],[123.62,.9],[123.8,.3],[124.6,.5]]);a.key('sp',[[123.55,[0,0,0]],[123.75,[-.05,0,.03],'out'],[124.3,[0,0,0]]]).key('hd',[[122.4,[0,0,0]],[123.1,[-.06,0,0]],[124.7,[-.07,0,0]]])},
 camera:rig([{t:122.4,pos:[1.25,1.14,5.05],target:[2.42,1.12,2.7],fov:25,focus:[2.5,1.4,2.75],aperture:.22},{t:124.6,pos:[1.32,1.14,4.85],target:[2.42,1.14,2.7],fov:23.5}],{hand:.20}),post:{shadow:[2.4,.6,2.7,2]}},
/* 13 "That's Lorne Knight". He unties a knot; there happens to be a person in it */
{id:'s03_13',beats:['s03b05'],t0:124.635,t1:127.95,...NOV,relight:{...AF,rimD:[-20,16],rimC:[.95,.97,1],rimI:.9},catch:.9,
 async setup(c){const a=await c.actor('ada_island'),K=await c.actor('knight_strong');tied(c,a,{off:126.95});K.place(2.02,1.92,.42).key('sp',[[0,[.14,0,0]],[126.7,[.14,0,0]],[127.1,[-.02,-.10,0]]]);
  K.look([2.42,1.0,2.42]).look([-3,1.9,6],{t:127.2,blend:.5}).emotion('neutral',1).face_('OO',[[124.7,.0],[125.0,.45],[127.9,.45]]);
  const j=t=>.018*Math.sin(t*7.5)*(1-sm(126.6,126.9,t));for(const[S,s]of[['L',1],['R',-1]])K.grab(S,{at:t=>[2.40+s*.065+j(t+s),1.0+.6*j(t*1.3+s*2)+.03*sm(126.7,126.95,t),2.27-.12*sm(126.75,127.05,t)],f:[.35,.10,.9],n:[-s*.8,-.4,.2],curl:.62,index:.5,thumb:.7,w:[[0,1],[127.05,1],[127.5,0]]});
  a.look([.6,1.25,14]).look([2.2,.9,3.6],{t:125.2,blend:.5}).look([.6,1.25,14],{t:126.6,blend:.5}).emotion('determined',.5).emotion('sad',.4,{t:125.3,blend:.6}).emotion('determined',.6,{t:126.6,blend:.5});a.lungs([[126.85,.7],[127.15,0],[127.8,.6]]);a.key('sp',[[126.9,[0,0,0]],[127.05,[.09,0,0],'out'],[127.6,[.02,0,0]]])},
 camera:rig([{t:124.6,pos:[1.30,1.30,4.75],target:[2.18,1.40,2.35],fov:30,focus:[2.1,1.8,2.1],aperture:.15},{t:127.95,pos:[1.36,1.30,4.72],target:[2.18,1.45,2.35],fov:31}],{hand:.12}),post:{shadow:[2.3,.6,2.5,2.6]},
 text:[{kind:'label',text:'Lorne Knight, 28',t0:125.3,t1:127.8,in:.35,out:.35,x:.062,y:.905,size:54,color:'#2b2723',shadow:'rgba(255,255,255,.55)'}]},
/* 14 he walks away whistling. Held on her: the wrists, one look after him, and then the boots, because somebody has to */
{id:'s03_14',beats:['s03b05'],t0:127.95,t1:132.228,...NOV,relight:{...AF,rimD:[35,16],rimC:[.95,.97,1],rimI:1.0},catch:.9,
 async setup(c){const a=await c.actor('ada_island'),K=await c.actor('knight_strong');const L=loc(TX,TZ,-.1);a.place(TX,TZ,-.1);a.mountY=t=>.20-.12*sm(131.05,131.6,t);
  K.path([{t:127.0,x:1.75,z:2.05,yaw:-1.2},{t:127.35,x:1.75,z:2.05,yaw:-1.7},{t:133,x:-5.0,z:.2}]).look([-7,1.6,0]);
  a.pose('idle').pose('crouch',{t:131.0,blend:.9}).look([.6,1.25,14]).look([TX-.05,.8,TZ+.5],{t:128.5,blend:.5}).look([-1.2,1.6,1.6],{t:129.55,blend:.55}).look([TX-.18,.20,TZ+.62],{t:130.75,blend:.4}).emotion('sad',.4).emotion('determined',.45,{t:129.6,blend:.5}).emotion('worried',.4,{t:130.9,blend:.4});
  const rub=t=>.035*Math.sin((t-128.2)*5.5);a.lungs([[128,.6],[128.4,0],[130.1,0],[130.5,.9],[131.0,0]]);
  a.grab('L',{at:t=>{const p=L(.030,.955,.235),q=[TX-.13,.43,TZ+.47],u=sm(131.15,131.75,t);return p.map((x,i)=>mix(x,q[i],u))},f:t=>t>131.2?[-.4,-.75,.5]:[-.80,.25,.5],n:t=>t>131.2?[-.6,0,-.5]:[-.2,.75,-.6],curl:.42,thumb:.4,w:[[127.9,1],[130.6,1],[131.0,.35],[131.3,1]]});
  a.grab('R',{at:t=>{const p=L(-.005+rub(t),1.005,.232+.2*Math.abs(rub(t))),q=[TX-.30,.43,TZ+.45],u=sm(131.10,131.7,t);return p.map((x,i)=>mix(x,q[i],u))},f:t=>t>131.2?[.35,-.8,.45]:[.72,-.30,.55],n:t=>t>131.2?[.6,0,-.5]:[.15,-.85,-.35],curl:.50,thumb:.5,w:[[127.9,1],[130.5,1],[130.9,.35],[131.2,1]]});
  const bs=[0,1].map(i=>{const b=c.prop('boot');b.rotation.set(0,.6+i*.8,0);return b});c.after(t=>bs.forEach((b,i)=>{const h=V().setFromMatrixPosition(a.sock[i?'L':'R'].matrixWorld),u=sm(131.62,131.80,t);b.position.set(mix(TX-.30+i*.17,h.x,u),mix(.33,h.y-.015,u),mix(TZ+.42,h.z+.045,u));b.rotation.z=(i?-.12:.15)*u}));
  waistRope(c,()=>1)},
 camera:rig([{t:127.95,pos:[3.25,1.10,4.95],target:[2.0,1.20,2.65],fov:35,focus:[2.5,1.3,2.75],aperture:.2},{t:130.9,pos:[3.18,1.08,4.80],target:[2.10,1.10,2.65],fov:30,focus:[2.5,1.3,2.75]},{t:132.2,pos:[3.18,.98,4.80],target:[2.28,.62,2.95],fov:33,focus:[2.4,.9,2.95]}],{hand:.12}),post:{shadow:[2,.5,2.8,2.8]},cast:['ada_island']},
];
/* tight grips are not cleared by resetActor(): do it here for every human of this file */
for(const s of shots){const f=s.setup;s.setup=c=>{const g=c.actor.bind(c);c.actor=async(...a)=>{const x=await g(...a);x.gr=null;return x};return f(c)}}
