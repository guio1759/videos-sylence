// Scene 11. Quay on the starboard side (x<0); the camera stays on the water side, bow to the LEFT here: they have arrived, the run to the right is over.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,POSES,F,GOLD,on,roger,crowd,groundCrowd}from'./kit_d.js';
import{hullMen}from'./kit_a.js';import{makeWhistle}from'../chars/props_l.js';
const QY={set:'yacht',state:'quay'},T0=427.22,T1=481.042,Q=.62,QX=-2.75;
const eye=a=>()=>eyesOf(a);
const L=[];const S_=(n,b,a,z,o)=>L.push({id:'s11_'+n,beats:b.map(x=>'s11b'+x),t0:a==T0?a:F(a),t1:z==T1?z:F(z),...QY,...o,relight:o.set&&o.set!='yacht'?o.relight:QUAYL(o.light)});
const QUAYL=(o={})=>GOLD({rimI:1.1,rimD:[120,16],...o});
const onQuay=async(c,id,x,z,yaw,o={})=>{const a=await c.actor(id,o.key||id);a.gr=null;a.place(x,z,yaw);a.mountY=Q;a.hat(o.hat!==false);return a};
/** a man comes up out of the hatch: t0 head appears .. t1 stands on deck. n = lane */
const climbOut=(c,m,t0,d=1.5,o={})=>{const S=c.set,u=t=>cl((t-t0)/d),y=t=>-1.45+1.45*EASE.s(cl(u(t)*1.12))-.0,z0=o.z??-4.50;m.path([{t:t0-9,x:o.x??0,z:z0,yaw:PI},{t:t0+d*.62,x:o.x??0,z:z0,yaw:PI},{t:t0+d*1.25,x:(o.x??0)+(o.dx??-.15),z:-5.55,yaw:PI+(o.dy??0)}]);if(m.holder)m.mountY=y;else c.before(t=>{m._rideH.position.y=y(t)})};
const HATCH={pos:[1.75,1.85,-7.9],target:[-1.35,1.16,-3.7],fov:38};
/** the same locked picture three times: only the number of men changes */
const hatchCut=(n,t0,t1,who,crowdN,seed,b,o={})=>S_(n,b,t0,t1,{cast:['petty',who[0]],light:{rimI:1.5,rimD:[165,14]},step:24,
 async setup(c){const S=c.set;const p=await onQuay(c,'petty',-3.35,-3.6,PI*.72);p.look(()=>S.toWorld([0,.9,-4.6])).emotion(...(o.emo||['neutral',1]));p.key('hd',[[t0+.15,[0,0,0]],[t0+.35,[.14,0,0]],[t0+.6,[0,0,0]]]);o.petty?.(p,c);
  for(const[i,id]of who.entries()){const a=await on(c,id,[0,-4.5,PI],{path:1});climbOut(c,a,t0-.75+i*1.0,1.5,{x:i%2?.12:-.10,dx:i?-.5:-.25,dy:-.5});a.look(()=>S.toWorld([-1,1.2,-9])).look(()=>S.toWorld([-3.2,2.0,-4.4]),{t:t0+.35+i*.6,blend:.3}).emotion(i?'happy':'relieved',1);a.pose('balance',{lean:0,hands:'free',crouch:.5,wob:.3})}
  await groundCrowd(c,crowdN,Q,(m,i)=>{const r=Math.floor(i/4),x=-4.7-(i%4)*.95-.4*m.h(1),z=-2.7+r*.98+.5*m.h(2);if(i<2){m.path([{t:t0-1,x:-3.6-.5*i,z:-4.7-.6*i,yaw:-PI/2},{t:t1+1,x:-6.2-.5*i,z:-5.0-.6*i,yaw:-PI/2}])}else{m.place(x,z,-PI/2+2.6*(m.h(4)-.3))}m.setPose(m.h(5)<.3?'hatInHands':'idle')},{seed})},
 camera:()=>HATCH});

/* 01 the quay, evening; they come off and come off */
S_('01',['01'],T0,430.60,{step:24,cast:['petty'],light:{rimI:.8},
 async setup(c){const S=c.set;const p=await onQuay(c,'petty',-3.35,1.75,PI*.60);p.look(()=>S.toWorld([-1.6,1.7,.9])).emotion('neutral',1);p.pose('reach',{side:'L',target:()=>[-2.72,1.55,.95],t:428.6,blend:.5}).pose('idle',{t:430,blend:.5});
  await groundCrowd(c,14,Q,(m,i)=>{if(i<9){const s=427.0-1.15*(8-i)+1.2;m.path([{t:s,x:-3.1,z:.9,yaw:-PI/2},{t:s+9,x:-10.6,z:-.8-3*m.h(1),yaw:-PI/2}])}else m.place(-7.5-2.5*m.h(2),3.4-1.3*(i-9),PI/2+.8*(m.h(3)-.5));m.look(()=>[-9,2,-2])},{seed:6});
  const k=await crowd(c,{n:34,from:12,seed:3,mood:['relieved','neutral']});k.members.forEach((m,i)=>{if(i<9){m.path([{t:426-1.15*i*.0,x:-1.42,z:.6-.62*i,yaw:0},{t:432,x:-1.42,z:2.2-.62*i,yaw:0}]);m.setPose('idle');m._rideH.position.y=0}else if(m.h(1)<.6){m.setPose('idle');m.place(m.pl.x*.95,m.pl.z,-.6+m.h(2))}});
  const l=await on(c,'light40',[.55,-.5,-.7,.5]);l.look(eye(p))},
 camera:rig([{t:427.2,pos:[7.2,3.5,-9.6],target:[-1.9,1.15,.9],fov:39},{t:430.6,pos:[6.6,3.2,-9.0],target:[-1.9,1.15,.7],fov:38}],{hand:.08})});

/* 02-04 ten, fifty, a hundred: one locked frame */
hatchCut('02',430.60,431.60,['soldier1'],5,6,['01']);
hatchCut('03',431.60,432.62,['soldier2'],20,7,['01'],{emo:['surprised',.45]});
hatchCut('04',432.62,433.75,['soldier4','soldier3'],44,9,['01'],{emo:['surprised',.95],dz:-1.0});

/* 05 the petty officer: he looks at the hatch, at the length of the boat, at the hatch */
S_('05',['01'],433.75,435.90,{cast:['petty'],light:{rimI:1.6,rimD:[95,14]},face:{fill:.2},step:24,
 async setup(c){const S=c.set;const p=await onQuay(c,'petty',-3.35,-3.6,PI*.62);p.look(()=>S.toWorld([0,.5,-4.6]),{blink:false}).look(()=>S.toWorld([.4,.9,7]),{t:434.35,blend:.35}).look(()=>S.toWorld([.4,.9,-8.5]),{t:434.95,blend:.35}).look(()=>S.toWorld([0,.5,-4.6]),{t:435.5,blend:.25});p.emotion('surprised',.6).emotion('surprised',1.2,{t:435.4,blend:.4});p.face_('browUpL',[[434.2,0],[434.6,.4],[436,.4]]);
  await groundCrowd(c,9,Q,(m,i)=>{if(i<3){m.path([{t:432.6+.95*i,x:-2.95,z:-4.95,yaw:-PI/2},{t:436.6+.95*i,x:-6.6,z:-5.5,yaw:-PI/2}])}else m.place(-6.5-1.6*m.h(1),-4.4+1.0*(i-3),PI/2+2*(m.h(2)-.5))},{seed:11})},
 camera:rig([{t:433.7,pos:[-1.30,1.98,-4.55],target:[-3.30,2.22,-3.60],fov:26},{t:435.9,pos:[-1.42,2.0,-4.45],target:[-3.30,2.24,-3.60],fov:23}],{hand:.12})});

/* 06 God's truth, mate! */
S_('06',['02'],435.90,438.62,{cast:['petty'],light:{rimI:1.6,rimD:[95,14]},face:{fill:.2},
 async setup(c){const S=c.set;const p=await onQuay(c,'petty',-3.35,-3.6,PI*.58);const l=await on(c,'light40',[-.55,-3.05,-PI/2,.0],{});p.look(()=>S.toWorld([0,.6,-4.6]),{blink:false}).look(eye(l),{t:436.25,blend:.18,blink:false}).look(()=>S.toWorld([.2,.3,-4.4]),{t:437.45,blend:.2,blink:false}).look(eye(l),{t:437.95,blend:.2});p.emotion('surprised',1.2).emotion('happy',.8,{t:436.6,blend:.4}).emotion('surprised',1.0,{t:437.4,blend:.3});c.speak(p,'s11b02',{accents:1.5,mouth:1.25});
  p.pose('shrug',{t:437.45,blend:.3}).pose('idle',{t:438.35,blend:.35});p.key('hd',[[436.3,[0,0,0]],[436.55,[-.12,0,.05]],[437.2,[0,0,0]]]);
  await groundCrowd(c,7,Q,(m,i)=>{m.place(-6.4-1.8*m.h(1),-5.6+1.0*i,-PI/2+2*(m.h(2)-.5))},{seed:11})},
 camera:rig([{t:435.9,pos:[-1.42,2.02,-4.62],target:[-3.24,2.20,-3.62],fov:28},{t:438.6,pos:[-1.50,2.02,-4.55],target:[-3.24,2.20,-3.62],fov:27}],{hand:.25})});

/* 07 the answer is one eyebrow */
S_('07',['02'],438.62,F(439.635),{cast:['light40'],light:{rimI:1.3,rimD:[-120,14]},face:{fill:.15},
 async setup(c){const S=c.set;const l=await on(c,'light40',[.10,-3.0,-PI/2-.3,.5]);l.look(()=>S.toWorld([-3.35,2.3,-3.6]),{blink:false}).look(()=>S.toWorld([.05,.2,-4.6]),{t:438.75,blend:.2}).look(()=>S.toWorld([-3.35,2.3,-3.6]),{t:439.2,blend:.2});l.emotion('neutral',.6).emotion('happy',.75,{t:439.1,blend:.35});l.face_('browUpL',[[438.95,0],[439.2,.8],[440,.7]]);l.key('sh',[[438.8,[0,0]],[439.05,[.13,.13]],[439.5,[.05,.05]]])},
 camera:rig([{t:438.6,pos:[-1.72,2.18,-4.35],target:[.06,2.10,-3.02],fov:25},{t:439.6,pos:[-1.64,2.18,-4.28],target:[.06,2.10,-3.02],fov:24}],{hand:.12})});

/* 08 brought home: a soldier looks back, and salutes the small boat */
S_('08',['03'],F(439.635),442.70,{cast:['soldier1'],light:{rimI:1.3,rimD:[80,14]},step:24,
 async setup(c){const S=c.set;const s=await onQuay(c,'soldier1',-5.2,-1.6,-PI/2);s.path([{t:436,x:-4.4,z:-2.2,yaw:-PI/2},{t:440.35,x:-4.9,z:-1.9,yaw:-1.2},{t:441.05,x:-4.9,z:-1.9,yaw:PI/2+.1}]);s.look(()=>[-9,2,-1]).look(()=>S.toWorld([.3,1.9,-3]),{t:440.35,blend:.4});s.pose('salute',{t:441.2,blend:.35});s.emotion('neutral',.6).emotion('relieved',1.0,{t:441.0,blend:.4});s.lungs([[441,0],[441.5,1],[442.6,.2]]);
  const l=await on(c,'light40',[.12,-3.1,-PI/2,.5]);l.look(eye(s));l.setPose('idle');
  await groundCrowd(c,16,Q,(m,i)=>{const r=m.h(1);m.path([{t:438,x:-6.6-.8*(i%4)-r,z:-6+1.0*i*.8,yaw:-PI/2},{t:444,x:-10.6-.8*(i%4)-r,z:-5+1.0*i*.8,yaw:-PI/2}])},{seed:15})},
 camera:rig([{t:439.6,pos:[1.45,2.30,-4.25],target:[-4.3,1.85,-2.05],fov:27},{t:442.7,pos:[1.20,2.28,-3.95],target:[-4.7,1.92,-1.98],fov:20}],{hand:.12})});

/* 09 he is already coiling the rope to go again */
S_('09',['03'],442.70,444.60,{cast:['light40','petty'],light:{rimI:1.3,rimD:[165,14]},
 async setup(c){const S=c.set;const p=await onQuay(c,'petty',-3.35,-3.6,PI*.62),l=await on(c,'light40',[-.95,-5.55,-PI/2+.55]);const rp=c.add(new T.Group());for(let k=0;k<4;k++){const m=new T.Mesh(new T.TorusGeometry(.15-.008*k,.011,7,34),new T.MeshStandardMaterial({color:0xa58a56,roughness:.95}));m.scale.y=1.35;m.position.set(0,-.16+.006*k,.022*k);m.rotation.y=.07*(k-1.5);m.castShadow=true;rp.add(m)}
  l.grab('L',{at:()=>S.toWorld([-1.12,1.16,-5.28]),f:[-.7,-.1,.5],n:[.2,-1,.1],curl:.8,w:[[0,1]]});l.grab('R',{at:t=>{const a=(t-442.7)*5.2,k=1-sm(443.75,443.95,t);return S.toWorld([-1.32+.05*Math.cos(a)*k,1.00+.17*Math.sin(a)*k,-5.55+.16*Math.cos(a)*k])},f:[.3,.0,.9],n:[.2,-.9,0],curl:.85,w:[[0,1]]});
  c.after(t=>{const q=l.sock.L.getWorldPosition(V());rp.position.copy(q);rp.rotation.set(0,.5,.06*Math.sin(t*5.2)*(t<443.9))});
  l.look(()=>S.toWorld([-1.2,1.0,-5.4])).look(eye(p),{t:443.0,blend:.25}).look(()=>S.toWorld([-1.2,1.0,-5.4]),{t:443.5,blend:.25}).look(eye(p),{t:444.05,blend:.25});l.emotion('determined',.5).emotion('happy',.3,{t:443.0});p.look(eye(l)).emotion('worried',.9);p.key('hd',[[443.7,[0,0,0]],[443.9,[0,.22,0]],[444.12,[0,-.22,0]],[444.34,[0,.16,0]],[444.6,[0,0,0]]])},
 camera:rig([{t:442.7,pos:[1.15,1.75,-3.15],target:[-1.95,1.45,-4.75],fov:39},{t:444.6,pos:[1.05,1.75,-3.15],target:[-1.95,1.47,-4.75],fov:37}],{hand:.15})});

/* 10 too slow. The look of a man whose boat has been insulted */
S_('10',['03'],444.60,F(446.65),{cast:['light40'],light:{rimI:1.4,rimD:[-140,14]},face:{fill:.15},step:24,
 async setup(c){const S=c.set;const l=await on(c,'light40',[-.95,-5.55,-PI/2+.2]);l.look(()=>S.toWorld([-3.35,2.25,-3.6]),{blink:false}).look(()=>S.toWorld([.4,.6,3]),{t:445.35,blend:.35,blink:false}).look(()=>S.toWorld([-3.35,2.25,-3.6]),{t:445.95,blend:.18,blink:false});l.emotion('determined',.4).emotion('surprised',.5,{t:444.9,blend:.3}).emotion('angry',.5,{t:445.9,blend:.2});l.face_('browUpL',[[445.8,0],[446.05,.7],[447,.7]]);l.face_('MM',[[445.9,0],[446.1,.4],[447,.4]]);l.stare(444.6,446.7);l.lungs([[444.7,0],[445.5,1],[446.4,.6]])},
 camera:rig([{t:444.6,pos:[-2.62,1.70,-4.95],target:[-.98,1.60,-5.54],fov:25},{t:446.6,pos:[-2.50,1.70,-5.0],target:[-.98,1.60,-5.54],fov:23}],{hand:.12})});

/* 11 the quiet hatch */
const alone=async c=>{const S=c.set,l=await on(c,'light40',[.72,-4.28,PI-.75]);l.pose('sit',{seat:.50});const w=makeWhistle();w.scale.setScalar(1.25);l.hold('Rc',w);
 l.grab('R',{at:()=>S.toWorld([1.0,.93,-4.50]),f:[-.62,.22,-.35],n:[-.25,.75,.35],curl:.45,index:.35,thumb:.45,w:[[0,1]]});l.grab('L',{at:()=>S.toWorld([.95,.69,-4.66]),f:[.68,-.35,-.6],n:[0,-1,0],curl:.30,w:[[0,1]]});l.key('sp',[[0,[.10,0,0]]]);return l};
S_('11',['04'],F(446.65),450.10,{cast:['light40'],light:{rimI:1.0,rimD:[140,14]},step:24,
 async setup(c){const S=c.set;const l=await alone(c);l.look(()=>S.toWorld([1.05,.8,-4.75])).look(()=>S.toWorld([-.6,.3,-7]),{t:448.2,blend:.6}).look(()=>S.toWorld([1.05,.8,-4.75]),{t:449.6,blend:.6});l.emotion('neutral',.6).emotion('sad',.4,{t:448,blend:1})},
 camera:rig([{t:446.6,pos:[4.2,1.25,-9.3],target:[-.35,.95,-3.9],fov:37},{t:450.1,pos:[3.7,1.18,-8.7],target:[-.25,.92,-3.95],fov:36}],{hand:.05})});

/* 12 an old whistle in his hands; he says nothing */
S_('12',['04'],450.10,453.06,{cast:['light40'],light:{rimI:1.3,rimD:[140,10]},face:{fill:.12},step:24,
 async setup(c){const S=c.set;const l=await alone(c);l.look(()=>S.toWorld([1.05,.8,-4.75])).look(()=>S.toWorld([3.2,1.35,-12]),{t:451.65,blend:.6});l.emotion('sad',.45).emotion('thinking',.4,{t:451.8,blend:.6});l.stare(451.9,453.1);l.lungs([[450.1,.2],[451.2,.9],[452.6,0]]);l.key('hd',[[0,[-.12,0,0]]])},
 camera:rig([{t:450.1,pos:[1.86,1.04,-6.0],target:[.84,1.12,-4.42],fov:30},{t:453,pos:[1.80,1.06,-5.85],target:[.82,1.18,-4.40],fov:27}],{hand:.06})});

/* 13-14 the same man, the same place in the picture, twenty eight years apart */
const MAN={pos:[-.92,1.62,1.75],target:[.20,1.42,-1.1],fov:38};const add3=(a,b)=>a.map((x,i)=>x+b[i]);
const SPOT=[-.62,0,-4.95];
S_('13',['05'],453.06,456.10,{state:'ramsgate',cast:['light40'],light:{rimI:1.4,rimD:[-30,14]},face:{fill:.15},step:24,
 async setup(c){const S=c.set;c.before(t=>{S.setRoll(3.5*Math.sin((t-453)*1.35));S.setBob(.4);S.setShore(300);S.setWash(.6)});const l=await on(c,'light40',[SPOT[0],SPOT[2],.0]);l.pose('balance',{lean:t=>.12*Math.sin((t-453)*1.35),hands:'down',crouch:.1,wob:.2});l.look(()=>S.toWorld([-1.8,1.5,3]),{blink:false}).emotion('thinking',.6).emotion('determined',.5,{t:454.5,blend:.8});l.stare(454.6,457.4);
  const P_=[];for(let r=0;r<4;r++)for(let i=0;i<5;i++)P_.push({x:-1.25+i*.62+.12*(h1(r*7+i)-.5),y:0,z:-5.85-r*.72+.15*(h1(r*3+i*5)-.5),yaw:.3*(h1(i+r*9)-.5),pose:'sitDeck',opts:{}});P_.push({x:.55,y:0,z:-5.25,yaw:-.3,pose:'sitDeck',opts:{}});const k=await crowd(c,{places:P_,n:P_.length,seed:4,mood:['worried','neutral','sad']});k.members.forEach(m=>{m.setPose('sitDeck',{bend:.15*m.h(2)});m.look(()=>S.toWorld([.5*m.pl.x,1.2,4]))})},
 camera:(t,c)=>{const u=sm(453,460,t);return c.set.cam({pos:add3(SPOT,[MAN.pos[0]+.06*u,MAN.pos[1],MAN.pos[2]-.22*u]),target:add3(SPOT,MAN.target),fov:MAN.fov},.6)}});
S_('14',['05'],456.10,F(459.946),{set:'nightsea',state:'starlight',xfade:1.3,cast:['light12'],relight:{rimI:1.6,rimC:[.62,.76,1.0],rimD:[-30,16],grade:{exposure:1.75,contrast:1.04}},catch:.7,step:24,
 async setup(c){const S=c.set;const ro=t=>.061*Math.sin((t-453)*1.35);c.before(t=>{S.setRoll(ro(t));S.draught(.45);S.swell(.5)});const ln=t=>.75*Math.sin((t-453.15)*1.35);const l=await c.actor('light12');l.lifebelt(true);S.board(l,'officer_fwd');l.pose('balance',{lean:t=>(.12+.40*sm(457.3,458.2,t))*Math.sin((t-453)*1.35),hands:'down',crouch:.1,wob:.2});l.look(()=>S.world([-1.2,1.55,9])).look(()=>S.world([-.6,1.5,1.5]),{t:457.0,blend:.5,blink:false}).look(()=>S.world([-1.2,1.55,9]),{t:458.7,blend:.5});l.emotion('determined',.7);l.face_('jaw',[[457.9,0],[458.1,.2],[458.35,.04],[458.55,.2],[458.8,0]]);
  await hullMen(c,['crew2','crew3','crew4'],Array.from({length:18},(_,i)=>i+3),{lean:ln})},
 camera:(t,c)=>{const u=sm(453,460,t),o=[0,.02,3.72],w=p=>c.set.world(add3(o,p));return{pos:w([MAN.pos[0]+.06*u,MAN.pos[1],MAN.pos[2]-.22*u]),target:w(MAN.target),fov:MAN.fov}}});

/* 15-16 the real ones */
const DK={set:'desk',state:'photos1940',cast:[],step:24};
const CRED={kind:'label',raw:true,text:'Photo: Stavros1 / Wikimedia Commons, CC BY 3.0',size:42,color:'#fbf6ea',shadow:'rgba(0,0,0,.9)',font:'Crimson Text',weight:'600',track:.02,align:'right',x:.965,y:.955,back:.9};
S_('15',['06'],F(459.946),464.95,{...DK,async setup(c){c.before(t=>c.set.prints([0,cl((t-459.80)/.75)]))},camera:rig([{t:459.9,pos:[-.205,1.235,.095],target:[-.205,.765,.016],fov:33},{t:464.9,pos:[-.205,1.195,.085],target:[-.205,.765,.015],fov:32}],{hand:.03}),
 text:[{kind:'label',text:'Charles Lightoller',t0:460.9,t1:464.4,x:.062,y:.90}]});
S_('16',['06'],464.95,F(469.749),{...DK,async setup(c){c.before(t=>c.set.prints([cl((t-465.02)/.75),1]))},camera:rig([{t:464.9,pos:[.0,1.30,.115],target:[.0,.765,.012],fov:36},{t:466.6,pos:[.01,1.29,.11],target:[.01,.765,.012],fov:35},{t:469.8,pos:[.115,1.22,.09],target:[.115,.765,.010],fov:30.5}],{hand:.03}),
 text:[{...CRED,t0:465.7,t1:469.9,in:.4,out:.1}]});

/* 17 would you have stayed down? */
S_('17',['07'],F(469.749),476.35,{state:'ramsgate',cast:['soldier1'],light:{rimI:1.3,rimD:[-60,30]},face:{fill:.15},step:24,catch:.55,
 async setup(c){const S=c.set;c.before(t=>{S.setBob(.7);S.setShore(75)});const s=await on(c,'soldier1',[-.02,-7.35,.06]);const up=t=>.06+.05*sm(472.4,473,t)+.78*EASE.s(cl((t-474.75)/1.9));s.setPose('lieDeck',{raise:up,knees:.7});const cam=()=>S.toWorld([-.06,1.50,-7.45]);
  s.look(()=>S.toWorld([-.4,4,-7.2])).look(cam,{t:470.55,blend:.35}).look(()=>S.toWorld([1.2,1.5,-2]),{t:472.35,blend:.35}).look(cam,{t:473.75,blend:.35,blink:false});s.emotion('neutral',.8).emotion('relieved',.6,{t:472.45,blend:.4}).emotion('thinking',.4,{t:473.9,blend:.5}).emotion('relieved',.8,{t:475,blend:.6});s.key('hd',[[474.75,[0,0,0]],[476.3,[-.28,0,0]]]);s.stare(473.9,476.4);s.lungs([[469.7,.2],[472.4,.2],[472.9,1],[474,.1],[475,.1],[475.6,1]]);
  const k=await crowd(c,{idx:[23,24,25,26,27,28],seed:8,mood:['neutral','sad']});const X=[[-.62,-7.42],[.58,-7.30],[-1.2,-7.3],[1.15,-7.45]];k.members.forEach((m,i)=>{if(i<4){m.place(X[i][0],X[i][1],.05*(i-2));m.setPose('lieDeck',{raise:.02});m.look(()=>S.toWorld([X[i][0],6,-7.8]))}})},
 camera:(t,c)=>c.set.cam({pos:[-.10,mix(1.62,1.50,EASE.s(cl((t-469.7)/5.5))),-7.45],target:[-.03,.17+.08*sm(475,476.4,t),-7.98+.06*sm(475,476.4,t)],fov:mix(31,27,sm(469.7,474.5,t))},.4)});

/* 18 end card */
const LN=(text,y,size=46,o={})=>({kind:'label',raw:true,back:0,align:'center',x:.5,y,size,font:'Crimson Text',weight:'600',track:.012,color:'#f3ead8',shadow:'rgba(0,0,0,0)',text,t0:476.35,t1:482,in:.45,out:0,...o});
S_('18',['07'],476.35,T1,{set:'desk',state:'photos1940',cast:[],black:true,step:12,async setup(c){},camera:()=>({pos:[0,1.4,.1],target:[0,.76,0],fov:30,fade:[.0035,.0045,.007,1]}),
 text:[LN("Based on Charles Lightoller’s testimony (1912),",.26,66),LN("memoir (1935) and talks (1942, 1950).",.335,66),LN("Dialogue adapted, some moments dramatised. AI voices.",.445,56,{color:'#cfc6b4'}),
  LN("Music: Kevin MacLeod (incompetech.com), CC BY 4.0",.63,52),LN("Deep Haze, Nerves, Carpe Diem, Moorland, Eternal Hope",.70,52,{color:'#cfc6b4'})]});
export const shots=L;
