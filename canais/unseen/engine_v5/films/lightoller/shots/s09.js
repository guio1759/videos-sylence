// Scene 9, the climax. The boat always runs left -> right (camera on the starboard side); astern = danger = LEFT. The fighter comes from the left.
// Lightoller stands outside the starboard wheelhouse door looking aft, Roger is at the wheel inside, looking forward and over his right shoulder.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,POSES,F,DAY,on,roger,L_DOOR,crowd,flight,dodge,put,rows}from'./kit_d.js';
const HM={set:'yacht',state:'channel_home'},T0=342.314,T1=392.258;
/* ---- the three passes ---- */
const A1=flight({To:363.15,N:360.15,guns:362.46,x:.6,k:-.06,dive:.30,pass:6.4,bank:-.8}),TURN1=361.10;
const A2=flight({To:372.47,N:369.45,guns:371.50,x:.4,k:.07,dive:.30,pass:6.6,bank:.8}),TURN2=370.95;
const fly=(c,f)=>c.set.setPlane(f);
const post_=[-1.165,1.40,.47];// after post of the starboard door
/** Lightoller on the side deck, right hand on the door post, left hand free */
const skipper=async(c,o={})=>{const l=await on(c,'light40',o.at||L_DOOR,o),S=c.set;if(o.post!==false)l.grab('R',{at:()=>S.toWorld(post_),f:()=>[.05,.96,-.22],n:()=>[1,0,.12],curl:.12,thumb:.25,w:[[0,1]]});return l};
const eye=a=>()=>eyesOf(a);
const calm=(c,k=.6)=>c.set.setBob(k);
/** drops thrown up by the bullets, falling on the deck */
const rain=(c,t0,o={})=>{const n=o.n??150,g=new T.SphereGeometry(.0055,5,4),m=c.add(new T.InstancedMesh(g,new T.MeshStandardMaterial({color:0xe8f2f6,roughness:.15,emissive:0x8fa6b0,emissiveIntensity:.35,transparent:true,opacity:.5}),n)),M=new T.Matrix4(),q=new T.Quaternion();m.frustumCulled=false;m.castShadow=false;c.after(t=>{for(let i=0;i<n;i++){const u=t-t0-1.1*h1(i*3.1),x=(o.x??0)+(h1(i)-.5)*(o.w??3.4),z=(o.z??-4)+(h1(i*1.7)-.5)*(o.d??7),y=3.4-1.2*u-4.9*u*u;const p=c.set.toWorld([x,0,z]);const s=u<0||y<0?0:1;M.compose(V(p[0]+.3*u,p[1]+Math.max(0,y),p[2]),q,V(s*(.7+h1(i*5)),s*(3+3*u),s*(.7+h1(i*5))));m.setMatrixAt(i,M)}m.instanceMatrix.needsUpdate=true})};
const shots_=[];const S_=(n,b,a,z,o)=>shots_.push({id:'s09_'+n,beats:b.map(x=>'s09b'+x),t0:a==T0?a:F(a),t1:z==T1?z:F(z),...HM,relight:o.state?undefined:DAY(o.light),...o});

/* 01 the warning: a soldier on his back sees it first */
S_('01',['01'],T0,344.10,{light:{rimD:[-120,20],rimI:1.3},cast:['soldier1'],
 async setup(c){const S=c.set;calm(c);const s=await on(c,'soldier1',[-.76,-6.02,PI-.10]);s.pose('lieDeck',{raise:t=>.14+.30*sm(342.5,342.9,t),knees:.8});s.grab('R',{at:t=>{const u=EASE.out(cl((t-342.45)/.4)),j=.03*bump(t,343.12,.08,.2)+.03*bump(t,343.8,.08,.2);return S.toWorld([mix(-.62,-.40,u),mix(.55,1.10+j,u),mix(-5.95,-5.92-j,u)])},f:[.10,.80,-.62],n:[-.75,-.2,-.4],curl:.75,index:.02,thumb:.5,w:[[342.35,0],[342.6,1]]});
  s.look(()=>S.toWorld([-1,16,-40]),{blink:false}).look(()=>S.toWorld([-2.0,1.5,-7.2]),{t:343.5,blend:.2});s.emotion('surprised',.7).emotion('afraid',1.0,{t:342.7,blend:.2});c.speak(s,'s09b01',{accents:1.1,mouth:1.2});s.stare(342.3,343.3);
  await crowd(c,{idx:[25,26,27,28,30,31,32,33,35,38,17,20],seed:8,mood:['afraid','worried']}).then(k=>k.members.forEach(m=>{m.look(()=>S.toWorld([-1.5,14,-40]),{t:342.75+.7*m.h(2),blend:.25});if(m.pl.pose=='lieDeck'&&!m.pl.opts.side)m.pose('lieDeck',{raise:.4,t:342.9+.6*m.h(3),blend:.3})}));c.s=s},
 camera:rig([{t:342.3,pos:[-1.42,1.02,-6.75],target:[-.60,.74,-5.55],fov:38},{t:344.1,pos:[-1.36,1.0,-6.65],target:[-.62,.74,-5.52],fov:34}],{hand:.45})});

/* 02 the dot in the sun grows wings */
S_('02',['01','02'],344.10,346.20,{step:24,light:{rimI:.6,grade:{exposure:.86}},cast:[],
 async setup(c){const S=c.set;calm(c);fly(c,{pos:t=>{const u=(t-344.1)/2.1,d=mix(300,48,cl(u)**.8);return[-.38*d,.30*d+3,-.92*d]},dir:t=>[.35,-.30,.88],bank:t=>.25*Math.sin((t-344)*1.6)});const k=await crowd(c,{idx:[24,25,26,27,28,29,30,31,32,33,34,35,36],seed:3});k.members.forEach(m=>{m.look(t=>S.planePos(t));m.pose('sitDeck',{hands:'knees',bend:0})})},
 camera:(t,c)=>{const u=sm(344.1,346.2,t),p=c.set.planePos(t),d=Math.hypot(...p);return{pos:[.6,1.25,-2.6],target:[p[0]/d*20+mix(-.6,.4,u),p[1]/d*20-mix(1.6,.6,u),p[2]/d*20],fov:mix(26,21,u)}}});

/* 03 geography: she runs to the right, he comes down on her from the left */
S_('03',['02'],346.20,348.20,{step:24,light:{rimI:.6},cast:[],
 async setup(c){const S=c.set;S.setWash(1.1);fly(c,{pos:t=>{const u=t-346.2;return[2+.2*u,24-6*u,-46+15*u]},dir:()=>[.02,-.40,.92],bank:t=>.12*Math.sin(t*1.7)});await crowd(c,{n:46,seed:2,hat:()=>true})},
 camera:rig([{t:346.2,pos:[-30,3.2,2],target:[6,7.6,-8.0],fov:43},{t:348.2,pos:[-29,3.0,0],target:[6,6.6,-7.0],fov:42}],{hand:.10})});

/* 04 no gun, no speed: Gerald looks at his empty hands, then up */
S_('04',['02'],348.20,F(349.71),{cast:['gerald'],light:{rimD:[-140,14],rimI:1.4},
 async setup(c){const S=c.set;calm(c);const g=await on(c,'gerald',[-1.42,-2.0,PI]);g.pose('sitDeck',{hands:'knees',bend:.05}).look(()=>S.toWorld([0,14,-40]),{blink:false}).emotion('afraid',1.15);g.stare(348,349.8);const k=await crowd(c,{idx:[17,18,21,22,14,44,19],seed:5,mood:['afraid']});k.members.forEach(m=>{m.setPose(m.pl.pose,{...m.pl.opts,hands:'helmet'});m.pose(m.pl.pose,{...m.pl.opts,hands:'helmet',bend:.9,t:348.4+m.h(1)*.9,blend:.25})});c.g=g},
 camera:rig([{t:348.2,pos:[-1.74,1.02,-3.45],target:[-1.36,.80,-2.0],fov:32},{t:349.7,pos:[-1.74,1.0,-3.3],target:[-1.38,.80,-2.0],fov:30}],{hand:.4})});

/* 05 Dad? white hands on the wheel */
S_('05',['03'],F(349.71),F(350.995),{cast:['roger'],light:{rimD:[-55,12],rimI:1.8},face:{fill:.45},
 async setup(c){const S=c.set;calm(c);fly(c,A1);const r=await roger(c),l=await skipper(c);l.look(t=>S.planePos(t)).emotion('determined',.6);
  c.before(t=>S.setWheel(.16*sm(349.8,350.0,t)-.16*sm(350.05,350.3,t)+.02*Math.sin(t*23)));
  r.look(()=>S.toWorld([-1.2,3.2,-8]),{blink:false}).look(eye(l),{t:350.02,blend:.2});r.emotion('afraid',.9);r.face_('squint',[[349,.2],[351,.2]]);c.speak(r,'s09b03',{accents:1,mouth:1.15});r.lungs([[349.7,.2],[350.1,1],[350.7,.3]]);r.key('sp',[[349.6,[0,-.18,0]],[351,[.02,-.24,0]]]);c.r=r},
 camera:(t,c)=>c.set.cam({pos:[-1.62,1.50,mix(3.05,2.98,sm(349.7,351,t))],target:[-.10,1.47,1.72],fov:27,focus:[-.02,1.6,1.8],aperture:.25},.7)});

/* 06 Wait. The nose, nothing else */
S_('06',['04'],F(350.995),F(353.27),{cast:['light40'],light:{rimI:1.0},step:24,
 async setup(c){const S=c.set;calm(c);fly(c,A1);const l=await skipper(c),r=await roger(c);r.look(eye(l),{blink:false}).emotion('afraid',.8);r.key('sp',[[0,[0,-.24,0]]]);l.look(t=>S.planePos(t),{blink:false}).emotion('determined',.75);l.stare(350.9,353.3);c.speak(l,'s09b04',{accents:.7});l.face_('squint',[[351.9,.15],[352.5,.5]]);
  l.pose('planeHand',{side:'L',target:()=>S.toWorld([-1.62,1.12,.52]),dir:[0,-.1,-1],t:352.2,blend:.5})},
 camera:(t,c)=>c.set.cam({pos:[-1.93,1.56,mix(-.32,-.10,EASE.s(cl((t-351)/2.3)))],target:[-1.28,1.555,.98],fov:27,focus:[-1.43,1.62,.90],aperture:.3},.7)});

/* 07 his own hand has gone flat without asking him */
S_('07',['05'],F(353.27),354.92,{cast:['light40'],light:{rimI:1.0},
 async setup(c){const S=c.set;calm(c);fly(c,A1);const l=await skipper(c);l.look(t=>S.planePos(t),{blink:false}).emotion('determined',.65).emotion('thinking',.6,{t:353.6,blend:.5});l.stare(353.2,354.3);
  l.setPose('planeHand',{side:'L',target:t=>S.toWorld([-1.68,1.20+.02*Math.sin(t*2),.40]),dir:[0,-.30,-1],nose:0});l.look(()=>S.toWorld([-1.68,1.2,.35]),{t:354.05,blend:.35,blink:false})},
 camera:(t,c)=>c.set.cam({pos:[-2.50,1.44,mix(-.42,-.36,sm(353.2,355,t))],target:[-1.50,1.36,.66],fov:32,focus:[-1.55,1.45,.7],aperture:.2},.7)});

/* 08 memory, one and a half seconds: Brian's hand at the tea table; the nose comes up */
/* same table, hand curve and lens side as s06_04 (Animator B), moved in time so that the nose comes up on the word "up" */
const PL6=t=>curve([[230.3,[-.27,1.20,-6.92]],[231.62,[-.09,.96,-6.74],'s'],[232.05,[-.06,.935,-6.70],'l'],[232.45,[-.05,.955,-6.67]],[235.30,[-.05,.965,-6.66]]],t+232.21-355.91),NO6=t=>curve([[230.6,-.60],[231.75,-.52],[232.08,-.45],[232.36,.62,'a'],[235.2,.60]],t+232.21-355.91);
S_('08',['05'],354.92,356.42,{set:'yacht',state:'evening',cast:['brian'],face:{fill:.03},fade:{in:.12,out:.12,color:[1,.86,.62]},step:24,
 async setup(c){const S=c.set,b=await on(c,'brian',[0,-7.12,0],{hat:false}),l=await on(c,'light40',[0,-5.74,PI],{hat:false});c.relight({sunC:[1,.74,.48],sunI:4.6,rimI:1.4,rimC:[1,.88,.76],rimD:[-95,16],sun:[48,17],grade:{exposure:1.0,sat:1.16,vignette:.42,bloom:.22}});const B=c.touch(S.props.mugB),A=c.touch(S.props.mugA);B.rotation.y=PI/2;c.before(()=>{S.setBob(.5);B.position.set(-.03,B.userData.y0,-6.58)});A.position.x=.20;A.position.z=-6.10;A.rotation.y=-PI/2;
  b.pose('sit',{seat:.44});b.pose('planeHand',{on:'sit',seat:.44,side:'R',target:t=>S.toWorld(PL6(t)),dir:()=>{const v=V(0,0,1).applyQuaternion(S.boat.getWorldQuaternion(new T.Quaternion()));return[v.x,v.y,v.z]},nose:NO6});b.look(t=>S.toWorld(PL6(t))).emotion('determined',.5);l.pose('sit',{seat:.44});l.look(t=>S.toWorld(PL6(t))).emotion('thinking',.6)},
 camera:t=>({pos:[-1.66,1.05,-6.62],target:[0,1.0,-6.68],fov:mix(26,23,sm(354.9,356.4,t)),focus:[-.04,.93,-6.50]}),post:{shadow:[0,.9,-6.5,.9],aperture:.12}});

/* 09 stand by: father, son and the window */
S_('09',['06'],356.42,358.20,{cast:['light40','roger'],light:{rimD:[10,14],rimI:1.7},step:24,
 async setup(c){const S=c.set;calm(c);c.cutting=1;c.before(()=>S.cut('front'));fly(c,{...A1,pos:t=>{const u=(t-356.4);const d=152-26*u;return[-.3+.305*d,1.45+.088*d,3.6-d]},dir:()=>[-.24,-.34,.9]});const r=await roger(c),l=await on(c,'light40',[-.72,1.45,PI-.35]);
  r.look(()=>S.toWorld([2,2.0,12])).look(eye(l),{t:356.9,blend:.2}).look(()=>S.toWorld([.4,1.6,12]),{t:357.75,blend:.25});r.emotion('afraid',.95);r.lungs([[356.4,.4],[357.3,1],[358.2,.6]]);c.before(t=>S.setWheel(.03*Math.sin(t*19)));
  l.look(t=>S.planePos(t),{blink:false}).emotion('determined',.8);c.speak(l,'s09b06',{accents:.4})},
 camera:(t,c)=>c.set.cam({pos:[-.30,1.45,mix(3.75,3.45,sm(356.4,358.2,t))],target:[-.18,1.50,.6],fov:34,focus:[0,1.6,1.8],aperture:.12},.7)});

/* 10 his eyes */
S_('10',['06'],358.20,359.45,{cast:['light40'],light:{rimI:1.05},step:24,
 async setup(c){const S=c.set;calm(c,.4);fly(c,A1);const l=await skipper(c);l.look(t=>S.planePos(t),{blink:false}).emotion('determined',.45);l.face_('squint',[[358,.35],[359.4,.55]]);l.stare(358,360);c.speak(l,'s09b06',{accents:.3,mouth:.7})},
 camera:(t,c)=>c.set.cam({pos:[-1.78,1.585,mix(.17,.25,sm(358.2,359.45,t))],target:[-1.42,1.585,.93],fov:21,focus:[-1.43,1.62,.87],aperture:.3},.7)});

/* 11 the plane: nose down, nose down, nose down ... up */
S_('11',['06'],359.45,360.66,{cast:[],step:24,pose:24,light:{rimI:.5},
 async setup(c){calm(c,.3);const f=flight({To:363.3,N:360.12,dive:.42,pass:9,x:0,k:0,v:46,duck:.16});fly(c,f);c.f=f},
 camera:(t,c)=>{const p=c.f.pos(t),k=.35*n1(3,t*2.1),q=.3*n1(5,t*2.6);return{pos:[-1.2,1.9,-1],target:[p[0]+k,p[1]+q-.3,p[2]],fov:mix(5.2,5.6,sm(359.4,360.7,t))}}});

/* 12 Hard a-port! */
S_('12',['07'],360.66,F(361.44),{cast:['light40'],light:{rimI:1.1},
 async setup(c){const S=c.set;calm(c);fly(c,A1);c.before(t=>put(S,dodge(t,TURN1,1)));const l=await skipper(c,{post:true}),r=await roger(c);l.look(t=>S.planePos(t),{blink:false}).look(eye(r),{t:361.28,blend:.14,blink:false});l.emotion('determined',.6);l.face_('browDown',[[360.6,0],[360.75,.4],[361.6,.4]]);l.stare(360,362);c.speak(l,'s09b07',{accents:1.4,mouth:.72});l.face_('OO',[[360.70,0],[360.85,.22],[361.05,.10],[361.25,.30],[361.5,0]]);l.face_('jaw',[[360.70,0],[360.85,.16],[361.0,.05],[361.25,.18],[361.5,0]]);l.key('sp',[[360.6,[0,0,0]],[360.8,[.10,0,0]],[361.25,[.08,0,0]],[361.5,[.10,.3,0]]]);
  r.look([0,2,30])},
 camera:rigB(c=>[{pos:[-1.95,1.55,-.12],target:[-1.36,1.56,.98],fov:28}],{hand:.5,seed:4,sh:[{t:360.8,a:.12}]})});

/* 13 the wheel spins */
S_('13',['07','08'],F(361.44),362.08,{cast:['roger'],light:{rimD:[-20,14],rimI:1.9},face:{fill:.45},step:24,pose:24,
 async setup(c){const S=c.set;calm(c);c.before(t=>{const d=dodge(t,TURN1+.22,1,{heel:24});put(S,{...d,wheel:7*EASE.s(cl((t-361.30)/1.1))})});const r=await roger(c);r.look(()=>S.toWorld([3,1.6,14]),{blink:false}).emotion('determined',1.2).emotion('afraid',.5,{t:361.8});r.face_('sneer',[[361,.4],[362,.5]]);r.key('sp',[[361.3,[0,0,0]],[361.7,[.12,-.12,.16]],[362.3,[.10,-.1,.2]]]);r.key('hip',[[361.3,[0,0,0]],[361.8,[.05,-.05,0]]])},
 camera:rigB(c=>[{pos:[-.95,1.45,3.45],target:[-.02,1.33,1.9],fov:38}],{hand:.55,seed:9,lean:.35,cut:['front']})});

/* 14 where she was: two white rows run up from astern and find only water */
S_('14',['08'],362.08,362.95,{cast:[],step:24,pose:24,light:{rimI:.6},
 async setup(c){const S=c.set;S.setWash(1.4);fly(c,A1);S.bullets([rows(362.50,.72,-.2,-17,30,0,{h:2.6,gap:.72,width:1.2})]);c.before(t=>put(S,dodge(t+.55,TURN1,1,{shift:7.4,heel:25})));await crowd(c,{n:46,seed:2,hat:()=>true})},
 camera:rig([{t:362.08,pos:[-15.5,12.6,-36],target:[1.6,1.5,-3.0],fov:27},{t:362.95,pos:[-15.0,12.0,-34.5],target:[1.8,1.8,-1.5],fov:27}],{hand:.18})});

/* 15 the plane thunders over the wheelhouse */
S_('15',['08'],362.95,364.05,{cast:[],step:24,pose:24,light:{rimI:1.5,rimD:[-25,14]},
 async setup(c){const S=c.set;S.setWash(1.5);const f=flight({To:362.90,N:360,guns:362.30,x:1.0,k:.02,pass:4.6,v:22,climbAt:.45});fly(c,f);S.bullets([rows(362.70,.55,-3.4,-14,8,0,{h:1.5,gap:.9})]);c.before(t=>put(S,dodge(t+.1,TURN1+.35,1,{shift:3.2,heel:26,head:20})));await crowd(c,{n:46,seed:2,hat:()=>true})},
 camera:rig([{t:362.95,pos:[-6.6,.15,14.5],target:[1.3,2.7,-1],fov:54},{t:364.05,pos:[-6.8,.25,15],target:[1.4,3.0,-1],fov:54}],{hand:.3,shakes:[{t:363.1,a:.9,d:4}]})});

/* 16 the water it threw up comes down on them; still here */
S_('16',['08'],364.05,F(366.573),{cast:['soldier1'],light:{rimD:[-120,20],rimI:1.2},
 async setup(c){const S=c.set;S.setBob(1.2);S.setWash(1.4);c.before(t=>put(S,dodge(t,TURN1+.9,1,{shift:3,heel:22,head:24})));fly(c,flight({To:363.6,N:360,x:3,k:.05,pass:7,climbAt:.3,bank:-.9}));rain(c,363.85,{z:-5.5,d:5,n:220});const s=await on(c,'soldier1',[-.76,-6.02,PI-.10]);
  s.setPose('lieDeck',{raise:.05,knees:.9,hands:'helmet'});s.pose('lieDeck',{raise:t=>.05+.45*sm(365.4,365.9,t),knees:.8,t:365.35,blend:.35});s.look(()=>S.toWorld([-.4,2.5,-5.8]),{blink:false}).look(()=>S.toWorld([1.5,14,-3.5]),{t:365.5,blend:.25});s.emotion('afraid',1.1).emotion('surprised',.8,{t:365.55,blend:.3});s.eyes(1).eyes(0,{t:365.2,blend:.2});s.lungs([[364.7,.2],[365.6,1],[366.4,.1]]);
  const k=await crowd(c,{idx:[25,26,27,28,30,31,32,33,35,38,17,20],seed:8,mood:['afraid','worried']});k.members.forEach(m=>{const p=m.pl.pose;m.setPose(p,{...m.pl.opts,hands:'helmet',raise:0});if(m.h(4)<.6&&!m.pl.opts.side)m.pose(p,{...m.pl.opts,raise:.4,hands:p=='sitDeck'?'knees':'chest',t:365.6+.8*m.h(3),blend:.35});m.look(()=>S.toWorld([3,14,40]),{t:365.6+.5*m.h(6)})})},
 camera:rigB(c=>[{t:364.6,pos:[-1.66,1.10,-6.75],target:[-.34,.40,-5.45],fov:36},{t:366.6,pos:[-1.55,1.02,-6.6],target:[-.32,.50,-5.45],fov:33}],{hand:.55,lean:.75,shakes:[{t:364.65,a:.4}]})});

/* 17 it misses: the plane shrinks up and round */
S_('17',['09'],F(366.573),368.10,{cast:[],step:24,light:{rimI:.7},
 async setup(c){const S=c.set;S.setHeading(8);fly(c,{pos:t=>{const u=t-366.5;const a=-.1+.62*u;return[-2-46*Math.sin(a),15+4.5*u,24+46*Math.cos(a)-14*0]},dir:t=>{const a=-.1+.62*(t-366.5);return[-Math.cos(a),.1,-Math.sin(a)]},bank:-1.0});const k=await crowd(c,{idx:[1,2,3,4,5,6,7,8,9,10,11,36,37,38,39,40],seed:6,mood:['worried','afraid','surprised']});k.members.forEach(m=>{m.setPose('sitDeck',{hands:m.h(2)<.5?'helmet':'knees',bend:0});m.look(t=>S.planePos(t),{blink:false})})},
 camera:(t,c)=>c.set.cam({pos:[.9,1.15,3.05],target:[mix(-.1,-1.9,sm(366.5,368.1,t)),3.1,12],fov:46},.5)});

/* 18 and comes around again: his eyes bring it back to astern */
S_('18',['09'],368.10,369.40,{cast:['light40'],light:{rimI:1.05},step:24,
 async setup(c){const S=c.set;calm(c);const W=t=>{const a=mix(1.15,2.95,EASE.s(cl((t-368.1)/1.1)));return S.toWorld([-60*Math.sin(a),17-4*sm(368.8,369.4,t),60*Math.cos(a)])};fly(c,{pos:t=>W(t),dir:t=>[-.4,-.1,-.9],bank:-.9});const l=await skipper(c,{post:true});l.look(t=>W(t),{blink:false}).emotion('determined',.8);l.stare(368,369.6);l.key('sp',[[368,[0,.45,0]],[369.2,[0,0,0]]])},
 camera:(t,c)=>c.set.cam({pos:[-2.35,1.52,.18],target:[-1.40,1.54,.98],fov:27,focus:[-1.45,1.62,.9],aperture:.25},.7)});

/* 19 nose down ... up */
S_('19',['09','10'],369.40,369.95,{cast:[],step:24,pose:24,light:{rimI:.5},
 async setup(c){calm(c,.3);const f=flight({To:372.6,N:369.55,dive:.42,pass:9,x:0,k:0,v:46,duck:.16});fly(c,f);c.f=f},
 camera:(t,c)=>{const p=c.f.pos(t);return{pos:[-1.2,1.9,-1],target:[p[0]+.4*n1(3,t*2.1),p[1]-.2,p[2]],fov:4.7}}});

/* 20 this time both of them know */
S_('20',['10'],369.95,371.35,{cast:['light40','roger'],light:{rimI:1.2},
 async setup(c){const S=c.set;calm(c);fly(c,A2);c.before(t=>{const d=dodge(t,370.90,-1);put(S,{...d,wheel:-6*EASE.s(cl((t-370.62)/1.2))})});const r=await roger(c),l=await skipper(c);l.look(t=>S.planePos(t),{blink:false}).look(eye(r),{t:370.0,blend:.15});l.emotion('determined',1);c.speak(l,'s09b10',{accents:1.3,mouth:1.3});
  r.look(eye(l),{blink:false}).look(()=>S.toWorld([-3,1.6,14]),{t:370.5,blend:.15});r.emotion('determined',1);r.key('sp',[[0,[0,-.24,0]],[370.4,[0,-.24,0]],[370.8,[.12,.10,-.14]]])},
 camera:rigB(c=>[{pos:[-1.98,1.55,-.30],target:[-.98,1.50,1.15],fov:34}],{hand:.45,seed:6,lean:.5})});

/* 21 the other way: she comes at us, the rows run up the far side */
S_('21',['10'],371.35,373.05,{cast:[],step:24,pose:24,light:{rimI:.7},
 async setup(c){const S=c.set;S.setWash(1.5);fly(c,A2);S.bullets([rows(371.62,1.05,2.6,-34,30,0,{h:2.6,gap:.72,width:1.2})]);c.before(t=>put(S,dodge(t+.55,TURN2,-1,{shift:4.6,heel:25}),1.5));await crowd(c,{n:46,seed:2,hat:()=>true})},
 camera:rig([{t:371.35,pos:[-15,2.6,17],target:[1.2,2.4,-3],fov:40},{t:373.05,pos:[-15.5,2.4,17.5],target:[.5,3.0,-1],fov:42}],{hand:.22,shakes:[{t:372.45,a:.7,d:4}]})});

/* 22 Gerald, drenched, alive */
S_('22',['10'],373.05,F(374.422),{cast:['gerald'],light:{rimD:[-140,16],rimI:1.3},
 async setup(c){const S=c.set;S.setBob(1.1);c.before(t=>put(S,dodge(t,TURN2+1.1,-1,{shift:0,heel:20,head:10})));rain(c,372.7,{x:-1.2,z:-2.2,w:2.4,d:3.2,n:170});const g=await on(c,'gerald',[-1.42,-2.0,PI]);g.setPose('sitDeck',{hands:'helmet',bend:.75});g.pose('sitDeck',{hands:'knees',bend:.05,t:373.35,blend:.3});g.look(null).look(()=>S.toWorld([-1.5,3,-4]),{t:373.4,blend:.2,blink:false}).look(()=>S.toWorld([-1,8,20]),{t:373.9,blend:.2,blink:false});g.eyes(1).eyes(0,{t:373.4,blend:.15});g.emotion('afraid',1.2).emotion('surprised',.9,{t:373.6,blend:.3});g.face_('jaw',[[373.4,0],[373.7,.35],[374.4,.25]]);
  const k=await crowd(c,{idx:[17,18,21,22,14,44,19],seed:5,mood:['afraid']});k.members.forEach(m=>m.setPose(m.pl.pose,{...m.pl.opts,hands:'helmet',bend:.7}))},
 camera:rigB(c=>[{t:373,pos:[-1.74,1.0,-3.45],target:[-1.36,.76,-2.0],fov:32},{t:374.4,pos:[-1.74,.98,-3.3],target:[-1.36,.80,-2.0],fov:29}],{hand:.5,lean:.6})});

/* 23-25 three times: nose, wheel, white water */
S_('23',['11'],F(374.422),374.92,{cast:[],step:24,pose:24,light:{rimI:.5},async setup(c){calm(c,.3);const f=flight({To:377.2,N:374.5,dive:.42,pass:9,x:0,k:0,v:46,duck:.16,guns:374.72});fly(c,f);c.f=f},camera:(t,c)=>{const p=c.f.pos(t);return{pos:[-1.2,1.9,-1],target:[p[0]+.4*n1(8,t*2.1),p[1]-.2,p[2]],fov:4.9}}});
S_('24',['11'],374.92,375.34,{cast:[],step:24,pose:24,light:{rimD:[-60,18],rimI:1.5},ok:['SHORT'],async setup(c){const S=c.set;c.before(t=>{put(S,{...dodge(t+.5,374.9,1),wheel:9*(t-374.8)})});const r=await roger(c);r.look(()=>S.toWorld([3,1.6,14])).emotion('determined',1)},camera:rigB(c=>[{pos:[-.85,1.50,3.0],target:[0,1.14,2.2],fov:31}],{hand:.5,lean:.4,cut:['front']})});
S_('25',['11'],375.34,376.22,{cast:[],step:24,pose:24,light:{rimI:.6},async setup(c){const S=c.set;S.setWash(1.5);S.bullets([rows(375.36,.7,-1.6,-26,26,0,{h:2.6,gap:.72,width:1.2})]);c.before(t=>put(S,dodge(t+.9,375.0,1,{shift:6.4,heel:24})));await crowd(c,{n:46,seed:2,hat:()=>true})},camera:rig([{t:375.3,pos:[-3.5,21,-13],target:[1.8,0,1.5],fov:44},{t:376.22,pos:[-3.2,20,-12],target:[2.2,0,2],fov:44}],{hand:.2})});

/* 26 the pilot gives up */
S_('26',['11'],376.22,377.55,{cast:[],step:24,light:{rimI:.8},
 async setup(c){const S=c.set;fly(c,{pos:t=>{const u=t-376.2;return[-8-7*u,13+7*u,42+44*u]},dir:()=>[-.16,.15,1],bank:t=>-.5+.3*Math.sin((t-376)*1.4)});const k=await crowd(c,{idx:[1,2,3,4,5,6,7,8,9,10,11,36,37,38,39,40],seed:6,mood:['worried','relieved']});k.members.forEach(m=>{m.setPose('sitDeck',{hands:'knees',bend:0});m.look(t=>S.planePos(t),{blink:false})})},
 camera:(t,c)=>c.set.cam({pos:[1.0,1.25,3.05],target:[-1.7,3.0,12],fov:41},.6)});

/* 27 nobody cheers; somebody laughs, half crying */
S_('27',['11'],377.55,F(378.70),{cast:['soldier1'],light:{rimD:[-120,20],rimI:1.35},
 async setup(c){const S=c.set;calm(c);const s=await on(c,'soldier1',[-.76,-6.02,PI-.10]);s.setPose('lieDeck',{raise:.62,knees:.8});s.look(()=>S.toWorld([.5,14,-3.5]),{blink:false}).look(()=>S.toWorld([-1.6,.8,-7.6]),{t:378.0,blend:.3});s.emotion('sad',.5).emotion('happy',1.15,{t:377.7,blend:.3});s.face_('browSad',[[377.5,.5],[379,.6]]);s.laugh?.(1,{t:377.6});s.cry(.35);const k=await crowd(c,{idx:[25,26,27,28,30,31,32,33,35,38,17,20],seed:8,mood:['relieved','worried']});k.members.forEach(m=>{if(!m.pl.opts.side&&m.pl.pose=='lieDeck')m.setPose('lieDeck',{raise:.3});m.look(()=>S.toWorld([0,6,20]))})},
 camera:rigB(c=>[{t:377.5,pos:[-1.52,.98,-6.55],target:[-.34,.62,-5.5],fov:28},{t:378.7,pos:[-1.48,.97,-6.5],target:[-.34,.62,-5.5],fov:27}],{hand:.2,lean:.8})});

/* 28 without losing a man */
S_('28',['12'],F(378.70),381.70,{cast:[],step:24,light:{rimI:.9,rimC:[1,.86,.70]},
 async setup(c){const S=c.set;S.setWash(.9);const k=await crowd(c,{n:46,seed:2});k.members.forEach(m=>{if(m.h(5)<.45&&!m.pl.opts.side)m.pose('sitDeck',{t:379+2*m.h(6),blend:.8});m.look(()=>S.toWorld([m.pl.x*3,1,m.pl.z+(m.h(7)<.5?3:-3)]),{t:379+m.h(8)})});const l=await skipper(c);l.look(()=>S.toWorld([0,.3,-6]));l.emotion('relieved',.5);await roger(c)},
 camera:rig([{t:378.7,pos:[-8.6,3.6,-9.8],target:[0,.75,-1.4],fov:36},{t:381.7,pos:[-8.0,3.0,-7.4],target:[0,.95,-.6],fov:34}],{hand:.08})});

/* 29 thanks to what Brian had taught him: the empty place */
S_('29',['12'],381.70,F(384.452),{cast:['light40'],light:{rimI:1.05},step:24,
 async setup(c){const S=c.set;calm(c);const l=await skipper(c);l.look(()=>S.toWorld([-1,2.2,-30])).look(()=>S.toWorld([-1.75,1.18,.35]),{t:382.6,blend:.5});l.emotion('relieved',.5).emotion('sad',.55,{t:382.9,blend:.6});l.pose('planeHand',{side:'L',target:()=>S.toWorld([-1.70,1.24,.40]),dir:[0,.12,-1],t:382.0,blend:.6});l.lungs([[381.7,.3],[382.5,.9],[383.6,.1],[384.4,.3]]);l.key('hd',[[382.4,[0,0,0]],[383,[-.16,0,0]],[385,[-.16,0,0]]])},
 camera:(t,c)=>c.set.cam({pos:[mix(-2.28,-2.20,sm(381.7,384.4,t)),1.50,mix(-.45,-.30,sm(381.7,384.4,t))],target:[-1.48,1.44,.75],fov:30,focus:[-1.45,1.62,.9],aperture:.25},.7)});

/* 30 one son was at the wheel */
S_('30',['13'],F(384.452),387.40,{cast:['roger','light40'],light:{rimD:[20,14],rimI:1.7},face:{fill:.35},step:24,
 async setup(c){const S=c.set;calm(c);c.before(t=>{S.cut('front');S.setWheel(.10*Math.sin(t*.9))});const r=await roger(c),l=await on(c,'light40',[-.80,1.30,.40]);r.look(()=>S.toWorld([0,1.7,30])).look(eye(l),{t:385.9,blend:.35}).look(()=>S.toWorld([0,1.7,30]),{t:387.0,blend:.4});r.emotion('worried',.4).emotion('relieved',.9,{t:386.0,blend:.4});r.lungs([[384.5,.8],[385.6,.1]]);l.look(eye(r)).emotion('relieved',.6)},
 camera:(t,c)=>c.set.cam({pos:[mix(.42,.30,sm(384.4,387.4,t)),1.52,3.50],target:[-.36,1.50,1.45],fov:32,focus:[0,1.6,1.85],aperture:.2},.7)});

/* 31 the other had told him when to turn: the hand comes in, flares and lands */
S_('31',['13'],387.40,T1,{cast:['light40'],step:24,light:{rimD:[-20,10],rimI:1.7},face:{fill:.45},
 async setup(c){const S=c.set;calm(c,.7);const l=await on(c,'light40',[-.05,-.22,.0,.78]);const H=t=>{const u=EASE.s(cl((t-388.1)/1.93));return S.toWorld([mix(-.55,-.28,u),mix(2.62,2.135,EASE.out(u))+.03*bump(t,389.75,.3,.25),mix(.02,.33,u)])};
  l.setPose('idle');l.pose('planeHand',{side:'R',target:H,dir:t=>[.18,mix(-.35,0,sm(389.2,389.9,t)),1],nose:t=>.30*bump(t,389.72,.35,.3),t:387.7,blend:.5});l.look(()=>S.toWorld([0,2.2,12])).look(t=>H(t),{t:388.0,blend:.4,blink:false}).look(()=>S.toWorld([-1.5,2.75,12]),{t:390.75,blend:.6});l.emotion('sad',.35).emotion('relieved',.45,{t:390.2,blend:.8});l.stare(388.6,390.4);l.key('hd',[[388,[0,0,0]],[388.5,[-.17,0,0]],[391,[-.17,0,0]],[391.5,[0,0,0]]]);l.lungs([[389.9,.7],[391.3,0]]);
  const k=await crowd(c,{idx:[17,18,19,20,21,24,25,26,27,28,29],seed:2});const r=await roger(c);r.look(()=>S.toWorld([0,1.7,30]))},
 camera:(t,c)=>c.set.cam({pos:[mix(-.98,-.86,EASE.s(cl((t-387.4)/4.6))),2.50,mix(1.42,1.22,EASE.s(cl((t-387.4)/4.6)))],target:[-.17,2.33,.06],fov:34,focus:[-.12,2.40,.05],aperture:.18},.6)});

function c_(t){return CUR}let CUR=null;
/** handheld rig bolted to the boat: keys in boat coordinates */
function rigB(K,o={}){let R=null;return(t,c)=>{R??=(()=>{const k=K(c);return rig(k,{...o,shakes:o.shakes||o.sh})})();if(o.cut)c.set.cut(...o.cut);return c.set.cam(R(t),o.lean??.7)}}
export const shots=shots_;
