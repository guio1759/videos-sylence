// Scene 10. Fog. The sea, the ship and the news are screen left / towards us; her tent and two years are screen right / behind her.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,plume,makeLine}from'./core.js';
import{palmOn,capOff,showHeight,grabArm}from'../chars/char.js';
import{loc,put,braids,inPalm}from'./kit_bed.js';
const FOG={set:'beach_camp',state:'fog_dawn'},IN={set:'tent',state:'second_tent_dawn',catch:.8};
const arr=v=>[v.x,v.y,v.z];
const RC=[1,.95,.90],FL=(az,I=1.0,el=16)=>({rimI:I,rimC:RC,rimD:[az,el]});
// supper: fog outside, fire inside
const EVE={lmG:.62,lmTint:[.98,.98,1.02],spotI:4,ptI:1.0,fire:.6,grade:{exposure:1.10,contrast:1.08,sat:1.0}};
// positions on the beach
const A0=[1.50,9.45,.15],M0=[1.85,10.75,3.0],N0=[3.05,11.35,3.45],S0=[.72,10.35,2.35];
const EY=.98;// her eye height above her feet
const stand=(c,a,p,y=0)=>{a.place(p[0],p[1],p[2]);c.onGround(a);return a};
const men=async(c,{m=1,n=1,s=1,cap=true}={})=>{const o={};if(m){o.m=await c.actor('master');stand(c,o.m,M0);o.m.hat(cap)}if(n){o.n=await c.actor('noice');stand(c,o.n,N0);o.n.hat(true).look([A0[0],1,A0[1]])}if(s){o.s=await c.actor('sailor');stand(c,o.s,S0);o.s.hat(true).look([A0[0],1,A0[1]])}return o};
const ada=async(c,p=A0)=>{const a=await c.actor('ada_island');stand(c,a,p);braids(a).wear(.85);return a};
/** capOff for somebody who stands on a slope: contacts.js answers in the character's own space, core.js expects the world */
const capOffG=(m,o)=>{const k=m.contact;m.contact=(S,g)=>{const f=g.at;return k.call(m,S,{...g,at:t=>{const p=f(t),y=m._root(t).yaw,h=sm(o.t0+.22,o.t0+.45,t)*(1-sm(o.t0+.76,o.t0+.93,t)),q=.115*h*(o.side=='R'?-1:1);/* and a little wider, so that the cap passes beside the face */return[p[0]+Math.cos(y)*q,p[1]+(m._my||0)-.10*bump(t,o.t0+.70,.22,.20),p[2]-Math.sin(y)*q]}})};capOff(m,o);m.contact=k};
/** the master's cap when it is off his head */
const capProp=c=>{const g=new T.Group(),m=new T.MeshStandardMaterial({color:0x23262c,roughness:.95}),d=new T.MeshStandardMaterial({color:0x111215,roughness:.45});const A=(q,mt,x,y,z,rx=0)=>{const o=new T.Mesh(q,mt);o.position.set(x,y,z);o.rotation.x=rx;o.castShadow=o.receiveShadow=true;g.add(o)};A(new T.LatheGeometry([[0,.052],[.07,.050],[.108,.036],[.112,.022],[.094,.006],[.092,-.03],[.086,-.03]].map(p=>new T.Vector2(...p)),36),new T.MeshStandardMaterial({color:0x23262c,roughness:.95,side:T.DoubleSide}),0,0,0);A(new T.CylinderGeometry(.095,.095,.006,28,1,false,-.95,1.9),d,0,-.028,.035,.25);return c.add(g)};
export const shots=[
/* 01 "Fog." The island has been put away in cotton. Somebody still fetches wood for supper; somebody follows her home */
{id:'s10_01',beats:['s10b01'],t0:387.024,t1:390.3,...FOG,relight:{...FL(60,.7),fog:{c:[.40,.445,.50],s:[.66,.62,.56],d:.055,h:.02,start:3,max:.985},grade:{exposure:.96}},step:24,
 async setup(c){const a=await c.actor('ada_island'),v=await c.actor('vic'),D=c.set.D;a.wear(.85);c.hide(D.ship,D.boat);a.path([{t:386.2,x:7.3,z:1.5},{t:390.2,x:4.85,z:-1.35}],{gait:'walk'}).pose('carry').emotion('neutral',.4).look([4.6,1.0,-2.6]);v.path([{t:386.2,x:8.5,z:2.0},{t:390.6,x:5.5,z:-.7}],{gait:'trot'});
  const w=[c.prop('firewood'),c.prop('firewood'),c.prop('firewood')];c.after(t=>{const L=arr(a.sock.L.getWorldPosition(V())),R=arr(a.sock.R.getWorldPosition(V())),r=a._root(t);const m=L.map((x,i)=>(x+R[i])/2);w.forEach((o,i)=>{o.scale.set(.75,.75,.75);put(o,[m[0]+(i==1?.02:-.02)*1,m[1]+.05+.055*(i==2)+.01*i,m[2]+(i-1)*.05*(i<2)],r.yaw+.05*i)})});
  c.before(()=>{const T2=c.set.tents.second;T2.flap.L=.35;T2.flap.R=.15})},
 camera:rig([{t:387,pos:[1.5,.98,1.7],target:[5.9,1.0,-.9],fov:36},{t:390.3,pos:[1.75,.98,1.45],target:[5.2,.98,-1.7],fov:35}],{hand:.06}),post:{shadow:[6,.5,0,5],grade:{ao:0}},text:[{kind:'label',text:'August 19, 1923',t0:387.4,t1:390.1}]},
/* 02 the spoon stops first. Then two heads turn at the same time */
{id:'s10_02',beats:['s10b01'],t0:390.3,t1:393.547,...IN,relight:{...EVE,...FL(25,.8)},step:24,
 async setup(c){const a=await c.actor('ada_indoor'),v=await c.actor('vic');supper(c,a,t=>1-sm(392.80,392.95,t));a.emotion('neutral',.5).look([-.62,.45,-1.2]).look([1.4,1.0,2.6],{t:393.02,blend:.22,blink:false}).emotion('surprised',.55,{t:393.0,blend:.2});a.stare(392.7,393.6).holdBreath(392.9,394);
  v.lift=.41;v.place(.16,-1.33,.35).pose('sit').look(t=>[-.45,.7,-1.0]).look([1.4,1.0,2.6],{t:392.99,blend:.18}).ears(0).earYaw(.0).earYaw(.6,{t:392.82,blend:.08}).earYaw(.1,{t:393.1,blend:.2})},
 camera:rig([{t:390.3,pos:[.42,.98,.95],target:[-.44,.80,-1.0],fov:38},{t:393.5,pos:[.38,.98,.86],target:[-.44,.81,-1.0],fov:37}],{hand:.05}),post:{aperture:.15,shadow:[-.5,.6,-.9,2]}},
/* 03 "A duck." She asks the cat, decides, nods, stirs. The spoon does not believe her */
{id:'s10_03',beats:['s10b02'],t0:393.547,t1:397.726,...IN,relight:{...EVE,...FL(25,.85)},step:24,
 async setup(c){const a=await c.actor('ada_indoor');const ph=t=>t<396.95?0:2.6*(t-396.95)-1.45*(t-396.95)**2*.9;supper(c,a,t=>sm(396.9,397.05,t),t=>Math.max(0,t<397.8?ph(t):0));braids(a,6);
  a.emotion('worried',.45).emotion('thinking',.5,{t:394.6,blend:.5}).emotion('determined',.4,{t:395.6,blend:.3}).emotion('worried',.35,{t:397.1,blend:.5});c.speak(a,'s10b02',{accents:.4,mouth:.75});
  a.look([1.4,1.0,2.6]).look([.16,.72,-1.2],{t:393.85,blend:.35}).look([.5,.60,-.3],{t:394.75,blend:.4,blink:false}).look([.16,.72,-1.2],{t:395.55,blend:.3}).look([-.62,.52,-1.15],{t:396.62,blend:.4});
  a.face_('gaze',[[397.2,[0,0]],[397.4,[.32,-.05]],[397.7,[.36,-.05]]]);a.key('hd',[[396.35,[0,0,0]],[396.5,[.09,0,0]],[396.66,[-.02,0,0]],[396.8,[.05,0,0]],[396.95,[0,0,0]]]).lungs([[393.5,.8],[394.9,.75],[395.3,.2],[395.7,.7],[396.6,.1],[397.7,.4]])},
 camera:rig([{t:393.5,pos:[-.02,1.06,-.10],target:[-.84,1.06,-.86],fov:27,focus:()=>[-.86,1.05,-.8]},{t:397.7,pos:[-.06,1.06,-.14],target:[-.84,1.06,-.86],fov:24}],{hand:.05}),post:{aperture:.35,shadow:[-.8,.7,-.8,1.4]}},
/* 04 she goes to bed with it. Eyes open in the dark; the cat is asleep; then the eyes give up */
{id:'s10_04',beats:['s10b03'],t0:397.726,t1:400.35,...IN,relight:{lmG:.13,lmTint:[.62,.82,1.25],spotI:2.2,ptI:.35,sunI:.05,...FL(75,.35),rimC:[.62,.78,1.1],grade:{exposure:.92,sat:.9}},step:24,face:{eye:.03},
 async setup(c){const a=await c.actor('ada_island'),v=await c.actor('vic');sleep(c,a,v);a.eyes(.45).eyes(1,{t:397.95,blend:.45}).look([1.7,.55,-.9]).lungs([[397.7,.2],[398.6,.7],[399.8,0],[400.4,.3]],.7);a.emotion('worried',.35).emotion('neutral',.6,{t:399.4,blend:.6})},
 camera:rig(SLEEPCAM(397.7,400.4),{hand:.04}),post:{aperture:.3,shadow:[1,.6,-1,1.4]}},
/* 05 the calendar she made: nineteen crossed out. The light changes on it: six in the morning */
{id:'s10_05',beats:['s10b03'],t0:400.35,t1:401.75,...IN,relight:{...FL(170,.35,30),rimC:[.8,.9,1.1]},step:24,cast:[],
 async setup(c){c.set.ps.calendar.userData.setDays(80);c.dim(t=>mix(.22,1.0,sm(400.4,401.7,t)))},
 camera:rig([{t:400.3,pos:[-.55,1.03,1.10],target:[-.86,1.01,1.80],fov:26},{t:401.8,pos:[-.58,1.03,1.16],target:[-.85,1.00,1.80],fov:22}],{hand:.04}),post:{shadow:[-.9,1,1.8,1]}},
/* 06 again. Eyes, breath, gone. The cat keeps the warm place */
{id:'s10_06',beats:['s10b03'],t0:401.75,t1:403.45,...IN,relight:{lmG:.62,...FL(80,.7),rimC:[.88,.95,1.08]},
 async setup(c){const a=await c.actor('ada_island'),v=await c.actor('vic');sleep(c,a,v);a.eyes(1).eyes(0,{t:402.76,blend:.07}).stare(402.7,404).emotion('neutral',.4).emotion('surprised',1.0,{t:402.78,blend:.12});a.face_('gaze',[[402.78,[0,0]],[402.92,[-.45,-.1]]]);a.lungs([[401.7,.1],[402.6,.35],[402.82,1,'out'],[404,1]]).holdBreath(402.8,404);
  a.pose('sitGround',{h:.46,t:403.0,blend:.45});a.key('ft',[[402.95,[0,0,0,0,0,0]]]);v.eyes(1).eyes(0,{t:402.86,blend:.1}).pose('crouch',{t:403.0,blend:.2}).ears(.5,{t:402.9,blend:.1}).look([.9,1.2,.2],{t:403.05,blend:.2})},
 camera:rig([{t:401.75,pos:[2.62,.86,-1.20],target:[1.0,.61,-1.28],fov:14.5,focus:()=>[1.09,.6,-1.33],roll:-.06},{t:402.9,pos:[2.60,.86,-1.20],target:[1.0,.61,-1.28],fov:14},{t:403.35,pos:[2.66,.96,-1.10],target:[1.0,.82,-1.05],fov:22,ease:'out'}],{hand:.3}),post:{aperture:.3,shadow:[1,.6,-1,1.6]}},
/* 07 up the ladder, breath in clouds, her eyes already past us, out to sea. The ship is ours to find with her */
{id:'s10_07',beats:['s10b03','s10b04'],t0:403.45,t1:404.5,...FOG,relight:FL(170,1.3),
 async setup(c){c.hide(c.set.D.ship,c.set.D.boat);const a=await c.actor('ada_island');a.wear(.85);const y=t=>mix(1.30,2.02,cl((t-403.4)/1.05)+.03*Math.sin(t*19));a.place(4.9,-7.02,PI);a.mountY=y;a.pose('haulUp',{speed:1.7}).emotion('surprised',.6).look([4.9,4.4,-9.2]).look([2.4,3.3,-3.0],{t:403.95,blend:.3,blink:false}).key('sp',[[0,[.10,0,0]]]);a.key('hip',[[403.4,[.05,0,0]],[403.75,[-.05,0,0]],[404.1,[.05,0,0]],[404.5,[-.04,0,0]]]);const g=c.prop('field_glasses',null);a.sock.R.add(g);g.position.set(.03,-.05,.03);g.rotation.set(.4,0,1.2)},
 camera:rig([{t:403.4,pos:[4.62,3.42,-8.62],target:[4.9,2.78,-7.0],fov:42},{t:404.5,pos:[4.60,3.46,-8.66],target:[4.9,3.16,-7.05],fov:40,ease:'l'}],{hand:.6}),post:{aperture:.15,shadow:[4.9,3,-7.5,2.6]}},
/* 08 grey, grey, grey, and then a mast. A hull. Little people */
{id:'s10_08',beats:['s10b04'],t0:404.5,t1:407.05,...FOG,relight:{...FL(170,.6),fog:{c:[.40,.455,.50],s:[.66,.635,.58],d:.011,h:.012,start:3,max:.985}},cast:[],step:24,pose:24,
 async setup(c){const o=await men(c,{cap:true});o.m.path([{t:403,x:2.3,z:12.0},{t:408,x:1.85,z:10.75}],{gait:'walk'});o.s.pose('carry').look([4.9,3,-8])},
 camera:(()=>{const P=[4.9,3.86,-8.35],sh=(t)=>.25+1.0*sm(405.35,406.3,t),B=[[404.5,[-34,7.5,38]],[405.05,[-24,8.5,45]],[405.45,[-15.5,8.2,47]],[405.75,[-14.4,7.2,47]],[406.15,[-12.8,1.2,47]],[406.45,[-12.4,.9,47]],[406.8,[1.2,.3,11.5]],[407.1,[1.5,.4,11.5]]];
  return t=>{const g=curve(B,t),s=sh(t),D=Math.hypot(g[0]-P[0],g[2]-P[2]);const n=(i,f)=>n1(i,t*f);return{pos:P,target:[g[0]+D*.012*s*(n(1,3.1)+.6*n(2,8.5)),g[1]+D*.010*s*(n(3,3.4)+.7*n(4,9.2)),g[2]],fov:mix(11,8.5,sm(406.5,406.8,t)),bino:{x:.010*s*n(5,2.2),y:.012*s*n(6,2.6),r:.41},grade:{exposure:.86,contrast:1.28}}}})(),post:{shadow:[1.8,0,11.5,4],grade:{ao:0}}},
/* 09 she checks with her own eyes. It is still there */
{id:'s10_09',beats:['s10b04'],t0:407.05,t1:408.2,...FOG,relight:FL(15,1.1),
 async setup(c){const a=await c.actor('ada_island');braids(a).wear(.85);a.place(4.9,-8.15,-.28);a.mountY=2.77;const g=c.prop('field_glasses',null);a.sock.face.add(g);a.pose('glasses').emotion('surprised',.7);a.look([-13,3,47]).stare(406,407.62).blinkAt(407.72).stare(407.85,409);
  const dn=t=>EASE.a(cl((t-407.12)/.38));c.after(t=>{g.position.set(0,-.34*dn(t),.10*dn(t));g.rotation.x=.9*dn(t)});for(const S of['L','R']){const s=S=='L'?1:-1,L=loc(4.9,-8.15,-.28);a.grab(S,{at:t=>{const p=L(s*.10,2.77+.66-.0*t,.24+.012*n1(s+3,t*9));return p},f:L.d(-s*.55,.45,.6),n:L.d(-s*.75,0,-.35),curl:.5,w:[[407.1,0],[407.45,1]]})}for(const[S,q]of[['L',1],['R',-1]]){const D=loc(0,0,-.28);a.contact(S,{ref:'palm',shape:'mug',at:t=>{const e=eyesOf(a),d=D.d(q*.088,-.012-.34*dn(t),.085+.10*dn(t));return[e[0]+d[0],e[1]+d[1],e[2]+d[2]]},f:D.d(-q*.25,.80,.45),n:D.d(-q,0,-.10)});a.elbow(S,D.d(q*.6,-1,0))}a.face_('AA',[[407.4,0],[407.6,.22]]).lungs([[407,.9],[407.5,.8],[408.1,.95]])},
 camera:rig([{t:407,pos:[4.22,3.78,-6.55],target:[4.86,3.84,-8.15],fov:22,focus:()=>[4.85,3.78,-8.1]},{t:408.2,pos:[4.24,3.78,-6.62],target:[4.86,3.84,-8.15],fov:20}],{hand:.2}),post:{aperture:.3,shadow:[4.9,3.4,-8.1,1.6]}},
/* 10 she runs */
{id:'s10_10',beats:['s10b04'],t0:408.2,t1:410.2,...FOG,relight:FL(95,.9),
 async setup(c){const a=await c.actor('ada_island'),o=await men(c);braids(a).wear(.85);a.path([{t:407.6,x:4.6,z:-.2},{t:409.80,x:2.86,z:7.3},{t:409.99,x:2.80,z:7.62},{t:410.5,x:2.80,z:7.64}],{gait:'run'});c.onGround(a);a.emotion('afraid',.5).look([2,.9,12]);for(const S of['L','R']){const g=S=='L'?1:-1;a.grab(S,{at:t=>{const r=a._root(t),L=loc(r.x,r.z,r.yaw),q=Math.sin((r.d??t*3.6)*4.6)*g*(1-sm(409.75,410,t));return L(g*.17,a._my+.70+.07*q,.06+.20*q)},f:t=>loc(0,0,a._root(t).yaw).d(-g*.25,.35,.9),n:t=>loc(0,0,a._root(t).yaw).d(-g,0,.1),curl:.72,thumb:.6,w:[[0,1],[409.95,1],[410.3,0]]})}a.key('sp',[[409.75,[0,0,0]],[410.02,[-.16,0,0],'out'],[410.4,[.02,0,0]]]);c.pa=a},
 camera:(()=>{const f=t=>{const u=cl((t-407.6)/2.2);return[mix(4.6,2.86,u),mix(-.2,7.3,u)]};return rig([{t:408.2,pos:t=>{const p=lagged(q=>{const r=f(q);return[r[0],0,r[1]]},.25)(t);return[p[0]+4.4,1.0,p[2]+1.9]},target:t=>{const r=f(t);return[r[0],1.12,r[1]+.20]},fov:13.5},{t:410.2,pos:t=>{const p=lagged(q=>{const r=f(q);return[r[0],0,r[1]]},.25)(t);return[p[0]+4.1,1.0,p[2]+2.0]},target:t=>{const r=f(t);return[r[0],1.08,r[1]+.18]},fov:13}],{hand:.5})})(),post:{shadow:[2,0,5,7]}},
/* 11 ten yards. Two years, two braids: one breath to become presentable */
{id:'s10_11',beats:['s10b04'],t0:410.2,t1:412.443,...FOG,relight:FL(20,1.0),
 async setup(c){const a=await ada(c,[2.80,7.64,-.12]);const m=await c.actor('master');stand(c,m,[2.05,10.6,2.9]);m.hat(true).look(a);a.stare(410,411.2);a.emotion('afraid',.4).emotion('worried',.35,{t:410.9,blend:.5}).emotion('determined',.35,{t:411.9,blend:.4});a.look([2.05,1.1,10.6]).look([2.78,.4,8.2],{t:411.35,blend:.25}).look([2.05,1.1,10.6],{t:411.95,blend:.3});a.lungs([[410.2,1],[410.45,.2],[410.7,1],[410.95,.3],[411.2,.9],[411.5,.3],[411.9,1],[412.4,.55]]);
  // both hands run down the braids once, from below the ears to the red ends; then flat down the front of the coat (411.78)
  const G=c.ground(2.80,7.64),L=loc(2.80,7.64,-.12),e=s=>t=>{const m=a.at('chin'),u=EASE.s(cl((t-410.72)/.62)),v=sm(411.36,411.62,t),pl=sm(411.62,411.92,t);const T0=[m.x,m.y-.015,m.z-.01],f=L.d(0,0,1),l=L.d(1,0,0);const A=[0,1,2].map(i=>mix(T0[i],[m.x,G+.755,m.z][i],u)+l[i]*s*mix(.088,.080,u)+f[i]*mix(.030,.085,u)),B=L(s*.075,G+mix(.62,.44,pl),.150);return A.map((x,i)=>mix(x,B[i],v))};
  for(const[S,s]of[['L',1],['R',-1]]){a.contact(S,{ref:'palm',shape:'wrap',at:e(s),f:t=>L.d(-s*.80,.40,.25),n:t=>L.d(-s*.25,.05,-1),w:[[410.35,0],[410.70,1],[411.36,1],[411.55,0]]});a.contact(S,{ref:'palm',shape:'flat',at:e(s),f:L.d(-s*.25,-.85,.35),n:L.d(0,-.1,-1),lean:false,w:[[411.36,0],[411.55,1],[411.98,1],[412.35,0]]});a.elbow(S,L.d(s*.8,-.8,-.1),{w:[[410.35,0],[410.7,1],[412,1],[412.35,0]]})}},
 camera:rig([{t:410.2,pos:[2.28,.98,10.0],target:[2.76,.84,7.7],fov:28,focus:()=>[2.8,1.0,7.7]},{t:412.4,pos:[2.30,.98,9.9],target:[2.76,.86,7.7],fov:26}],{hand:.12}),post:{aperture:.3,shadow:[2.7,.5,7.8,2.2]}},
/* 12 polite, exact, as if apologising for the shortage */
{id:'s10_12',beats:['s10b05'],t0:412.443,t1:415.05,...FOG,relight:FL(25,1.0),step:24,
 async setup(c){const a=await ada(c),o=await men(c,{n:0,s:0});o.m.look(a);a.look(o.m).emotion('worried',.45);c.speak(a,'s10b05',{accents:.5,mouth:.72});a.lungs([[412.4,.3],[413.1,.9],[414.3,.1],[414.9,.5]]);o.m.lungs([[412.4,.2],[414.2,.5],[415,.1]]);a.key('hd',[[413.5,[0,0,0]],[413.68,[0,.07,0]],[413.88,[0,-.07,0]],[414.1,[0,0,0]]])},
 camera:rig([{t:412.4,pos:[2.72,1.10,11.45],target:[1.62,.90,9.55],fov:27,focus:()=>[1.52,.95,9.5]},{t:415.1,pos:[2.70,1.10,11.38],target:[1.62,.90,9.55],fov:25.5}],{hand:.08}),post:{aperture:.35,shadow:[1.6,.5,10,2.2]}},
/* 13 */
{id:'s10_13',beats:['s10b05'],t0:415.05,t1:416.85,...FOG,relight:FL(20,1.0),step:24,
 async setup(c){const a=await ada(c);a.look([M0[0],1.15,M0[1]]).look([1.2,.2,10.2],{t:416.72,blend:.3}).emotion('worried',.4).emotion('sad',.4,{t:416.1,blend:.5});c.speak(a,'s10b05',{accents:.5,mouth:.55});a.stare(415,416.6).lungs([[415,.6],[416.5,.05],[417,.4]]);c.a=a},
 camera:rig([{t:415,pos:[1.98,.97,10.75],target:[1.52,.95,9.5],fov:19,focus:()=>[1.52,.97,9.55]},{t:417,pos:[1.96,.97,10.68],target:[1.52,.95,9.5],fov:17.5}],{hand:.06}),post:{aperture:.45,shadow:[1.5,.6,9.6,1.2]}},
/* 14 the cap comes off. That is the answer to a sentence she has not understood yet */
{id:'s10_14',beats:['s10b05','s10b06'],t0:416.85,t1:418.6,...FOG,relight:FL(150,1.0),step:24,
 async setup(c){const a=await ada(c),o=await men(c,{s:0});const m=o.m;m.look(a).emotion('neutral',.5).emotion('sad',.6,{t:417.35,blend:.5});o.n.emotion('worried',.5).look(a).look([2.6,.2,10.6],{t:417.6,blend:.4});capOffG(m,{side:'R',t0:417.19,t1:418.10,reach:.34});m.key('hd',[[417.5,[0,0,0]],[418.1,[.12,0,0]]]);m.lungs([[416.9,.6],[418.4,0]]);a.look(m)},
 camera:rig([{t:416.85,pos:[.42,1.06,8.80],target:[1.98,.92,10.85],fov:29,focus:()=>[1.85,1.08,10.75]},{t:418.6,pos:[.46,1.06,8.86],target:[1.97,.93,10.85],fov:27.5}],{hand:.06}),post:{aperture:.2,shadow:[2,.5,10.6,2.4]},text:[{kind:'label',text:'The ship’s master',t0:417.0,t1:418.6,out:.02,x:.94,align:'right'}]},
/* 15 she looks past him. There are three places in the boat */
{id:'s10_15',beats:['s10b06'],t0:418.6,t1:421.4,...FOG,relight:FL(15,1.0),step:24,
 async setup(c){const a=await ada(c,[1.62,9.62,.30]);const m=await c.actor('master');stand(c,m,[1.02,10.95,2.7]);m.look(a).emotion('sad',.6);capOffG(m,{side:'R',t0:417.19,t1:418.10,reach:.34});const B=[[2.35,.1,12.4],[2.6,.05,13.4],[2.9,.05,14.4]];
  a.look(m).look(B[0],{t:418.82,blend:.3}).look(B[1],{t:419.62,blend:.25,blink:false}).look(B[2],{t:420.2,blend:.25,blink:false}).look(m,{t:420.92,blend:.35});a.emotion('worried',.4).emotion('happy',.18,{t:418.75,blend:.3}).emotion('worried',.6,{t:419.9,blend:.5});a.key('sp',[[418.7,[0,0,0]],[419.2,[.10,.05,.13]],[420.7,[.10,.05,.13]],[421.2,[0,0,0]]]);
  a.face_('AA',[[418.72,0],[418.85,.25],[418.98,.05],[419.12,.22],[419.3,.03],[419.5,0],[420.1,0],[420.25,.2],[420.4,.05],[420.55,.18],[420.7,0]]).face_('OO',[[418.95,0],[419.05,.3],[419.2,0]]);a.lungs([[418.6,.7],[419.5,.8],[420.8,.8],[421.4,.6]])},
 camera:rig([{t:418.6,pos:[3.15,.50,13.1],target:[1.50,.885,9.8],fov:18.5,focus:()=>[1.62,.95,9.7]},{t:421.4,pos:[3.08,.52,12.95],target:[1.52,.895,9.8],fov:17.5}],{hand:.08}),post:{aperture:.35,shadow:[1.8,.3,11,3]}},
/* 16 no */
{id:'s10_16',beats:['s10b06'],t0:421.4,t1:422.95,...FOG,relight:FL(165,1.0),step:24,
 async setup(c){const a=await ada(c),o=await men(c,{s:0,n:0});const m=o.m;m.look(a).emotion('sad',.7);capOffG(m,{side:'R',t0:417.19,t1:418.10,reach:.34});m.key('hd',[[421.5,[.02,0,0]],[421.85,[.06,.20,0]],[422.3,[.08,-.20,0]],[422.72,[.12,.08,0]],[423,[.14,0,0]]]);m.lungs([[421.4,.6],[422.8,0]]).look([1.6,.3,10],{t:422.7,blend:.3});a.look(m)},
 camera:rig([{t:421.4,pos:[1.18,.96,9.05],target:[1.86,1.0,10.75],fov:22,focus:()=>[1.85,1.08,10.7]},{t:423,pos:[1.19,.96,9.1],target:[1.86,1.0,10.75],fov:21}],{hand:.06}),post:{aperture:.35,shadow:[1.8,.7,10.6,1.6]}},
/* 17 all this time. Hope goes out of a face from the inside: brow first, then the mouth, the eyes last */
{id:'s10_17',beats:['s10b06'],t0:422.95,t1:425.0,...FOG,relight:FL(20,1.0),step:24,
 async setup(c){const a=await ada(c);a.look([M0[0],1.15,M0[1]]).look([-14,.6,40],{t:424.05,blend:.55});a.emotion('worried',.45).emotion('sad',.75,{t:423.3,blend:1.0});a.stare(422.9,424.0).lungs([[422.9,.75],[423.8,.7],[424.6,.0]]).face_('MM',[[423.4,0],[424.0,.35]]);c.a=a},
 camera:rig([{t:422.95,pos:[1.96,.97,10.68],target:[1.52,.95,9.5],fov:19,focus:()=>[1.52,.97,9.55]},{t:425,pos:[1.93,.97,10.58],target:[1.50,.95,9.5],fov:16}],{hand:.05}),post:{aperture:.45,shadow:[1.5,.6,9.6,1.2]}},
/* 18 the ice where the sledge went. Nobody on it, all this time */
{id:'s10_18',beats:['s10b06','s10b07'],t0:425.0,t1:426.12,...FOG,relight:{...FL(20,1.0),fog:{c:[.42,.46,.51],s:[.66,.635,.58],d:.022,h:.014,start:3,max:.97}},step:24,cast:[],
 async setup(c){c.hide(c.set.D.ship);const a=await ada(c);a.look([-14,.6,40])},
 camera:rig([{t:425,pos:[2.35,1.30,7.55],target:[-9,.6,34],fov:27,focus:30},{t:426.1,pos:[2.33,1.30,7.62],target:[-9,.6,34],fov:26}],{hand:.05}),post:{aperture:.1,shadow:[0,0,12,6]}},
/* 19 there is one more name. She takes hold of a sleeve before she says it, so that nobody can leave; then only her face. Held to the end of the breath */
{id:'s10_19',beats:['s10b07'],t0:426.12,t1:431.143,...FOG,relight:FL(35,1.0),step:24,
 async setup(c){const s=await sleeve(c);c.a=s.a;c.speak(s.a,'s10b07',{accents:.6,mouth:.85});s.a.stare(427.8,431.2)},
 camera:(()=>{const r=rig([{t:426.1,pos:[2.02,1.02,10.66],target:[1.14,.60,9.98],fov:27},{t:426.62,pos:[2.02,1.02,10.66],target:[1.14,.62,9.98],fov:27},{t:427.35,pos:[1.72,1.0,10.38],target:[1.28,.93,9.64],fov:27,ease:'s'},{t:431.1,pos:[1.63,.99,10.27],target:[1.28,.93,9.64],fov:22}],{hand:.06});return(t,c)=>{const o=r(t),e=eyesOf(c.a),u=sm(426.65,427.3,t);o.target=o.target.map((v,i)=>mix(v,[e[0]+.045,e[1]-.045,e[2]][i],u));o.focus=[1.12,.68,10.0].map((v,i)=>mix(v,e[i],u));o.aperture=.3;return o}})(),post:{shadow:[1.2,.5,9.8,1.5]}},
/* 21 "He's fine": this tall. One flat hand in the air, two people looking at a boy who is not there */
{id:'s10_21',beats:['s10b08'],t0:431.143,t1:433.2,...FOG,relight:FL(80,1.1),step:24,
 async setup(c){const s=await sleeve(c),v=await c.actor('vic');c.a=s.a;v.path([{t:428.5,x:2.3,z:9.0},{t:431.4,x:1.62,z:9.38,yaw:-1.0}],{gait:'walk'}).pose('sit',{t:431.6,blend:.4}).look(s.s);v.lift=0;c.before(t=>{const r=v._root(t);v.lift=c.ground(r.x,r.z)});s.a.stare(431,433)},
 camera:rig([{t:431.1,pos:[2.95,.98,10.30],target:[1.06,.84,10.04],fov:35,focus:()=>[1.1,1,10.0]},{t:433.2,pos:[2.85,.98,10.28],target:[1.06,.85,10.04],fov:33}],{hand:.06}),post:{aperture:.1,shadow:[1.1,.5,10,2]}},
/* 22 she looks at that height in the air. Hold. Do not cut away */
{id:'s10_22',beats:['s10b08'],t0:433.2,t1:435.546,...FOG,relight:FL(35,1.05),step:24,
 async setup(c){const s=await sleeve(c);c.a=s.a},
 camera:(()=>{const r=rig([{t:433.2,pos:[1.68,.82,10.32],target:[1.28,.93,9.62],fov:29},{t:435.6,pos:[1.62,.85,10.25],target:[1.28,.93,9.62],fov:24}],{hand:.05});return(t,c)=>{const o=r(t),e=eyesOf(c.a);o.target=[e[0]+.035,e[1]-.055,e[2]];o.focus=e;o.aperture=.3;return o}})(),post:{shadow:[1.2,.5,9.8,1.5]}},
];
/** Ada holds the young sailor's left sleeve (from 426.3 on). He shows with his free hand how tall Bennett is: flat palm, 431.9 -> 433.2, both look at it */
const SA=[1.30,9.60,-.30],SS=[1.02,10.30,2.55];
async function sleeve(c){const a=await ada(c,SA),s=await c.actor('sailor');stand(c,s,SS);s.hat(true);const gy=c.ground(SA[0],SA[1]),gs=c.ground(SS[0],SS[1]),q=loc(...SS),H=q(-.30,gs+1.20,.28);c.H=H;const FA=[...q(.02,gs+1.42,.12)];
 a.emotion('worried',.55).emotion('afraid',.45,{t:428.0,blend:.5}).look(q(.24,gs+.72,.22)).look(FA,{t:426.42,blend:.32,blink:false}).look([H[0],H[1]+.12,H[2]],{t:432.10,blend:.32,blink:false});a.holdBreath(429.95,432.6).lungs([[426,.8],[426.3,.9],[427.4,.2],[427.8,.8],[429.9,.25],[430.3,.9],[432.55,.9],[433.3,.1],[433.75,.7],[434.0,.35],[434.3,.8],[435.5,.1]]);
 a.emotion('surprised',.30,{t:432.35,blend:.3}).emotion('relieved',.9,{t:433.25,blend:.6}).emotion('sad',.45,{t:434.35,blend:.6}).emotion('relieved',1.0,{t:434.95,blend:.5}).cry(.15,{t:432.0,blend:.8}).cry(1,{t:433.1,blend:1.0});a.face_('smile',[[433.4,0],[434.1,.30],[435.5,.42]]).look(FA,{t:434.55,blend:.4});a.key('hd',[[433.0,[0,0,0]],[433.6,[.05,0,.05]],[434.1,[.0,0,0]],[434.5,[.05,0,-.04]],[435.5,[0,0,0]]]);
 // his left arm stays where she caught it: forearm forward, relaxed hand
 s.contact('L',{ref:'palm',shape:'rest',at:q(.20,gs+.80,.33),f:q.d(-.12,-.25,.95),n:q.d(-.85,-.45,0)}).elbow('L',q.d(.55,-1,-.4));
 grabArm(a,s,{side:'R',on:'L',u:.66,w:[[425.9,0],[426.36,1],[436,1]]});a.elbow('R',loc(...SA).d(-.5,-1,-.1),{w:[[425.9,0],[426.3,1]]});
 s.emotion('surprised',.3).emotion('happy',.9,{t:431.30,blend:.35}).look(a).look(H,{t:431.72,blend:.28,blink:false}).look(a,{t:432.85,blend:.3});
 const h=t=>gs+1.20+.030*bump(t,432.02,.12,.18);s.contact('R',{ref:'palm',shape:'flat',lean:false,at:t=>{const u=EASE.ss(cl((t-431.38)/.46)),A=q(-.26,gs+.62,.10);return A.map((v,i)=>mix(v,[H[0],h(t),H[2]][i],u)+(i==1?.05*Math.sin(u*PI):0))},f:t=>q.d(mix(-.05,.30,sm(431.4,431.8,t)),mix(-.7,0,sm(431.4,431.8,t)),.95),n:t=>{const u=sm(431.4,431.75,t);return q.d(mix(.9,0,u),-mix(.3,1,u),0)}}).elbow('R',q.d(-.75,-.7,-.3));
 s.face_('AA',[[431.55,0],[431.7,.25],[431.85,.05],[432.0,.28],[432.2,.02]]);return{a,s}}
/** supper on the stove of the second tent: her at the left of it, ladle in the pot */
function supper(c,a,on,ph=t=>t*2.6){braids(a).wear(.85);const ps=c.set.ps;c.hide(ps.kettle,ps.pot);const pot=c.prop('pot');put(pot,[-.64,.427,-1.02],.4);const x=-1.0,z=-.78,y=2.15,L=loc(x,z,y);a.place(x,z,y).pose('stand');a.key('sp',[[0,[.16,0,0]]]);const ld=c.prop('ladle');
 const P=t=>ph(t<392.9||t>393.547?t:392.9),HD=t=>{const q=P(t),k=(1-on(t))*(t<393.6);return[-.62+.036*Math.cos(q),.485+.10*sm(0,1,k),-1.00+.030*Math.sin(q)]};put(pot,[-.62,.427,-1.00],.4);
 a.grab('R',{at:t=>{const h=HD(t);return[h[0]-.085,h[1]+.155,h[2]+.075]},f:L.d(.20,-.40,.85),n:L.d(1,.15,-.1),curl:.72,thumb:.6,w:[[0,1]]});
 c.after(t=>{const h=V(...HD(t)),g=a.sock.R.getWorldPosition(V()),d=g.sub(h).normalize();ld.position.copy(h).addScaledVector(d,.148);ld.quaternion.setFromUnitVectors(V(0,1,0),d)});a.grab('L',{at:L(.16,.62,.20),f:L.d(-.5,-.3,.8),n:L.d(-.6,-.1,-.7),curl:.4,w:[[0,1]]})}
/** Ada and the cat in the bunk of the second tent, lens at pillow height */
function sleep(c,a,v){braids(a).wear(.85);c.cutaway();c.set.setCoats([0]);const q=c.touch(c.set.T_.parts.coverlet);q.position.y+=.13;q.position.z-=.05;a.place(.80,-.72,0).pose('lieSide',{h:.40,side:'L'}).key('ft',[[0,[0,-.26,-.17,0,-.24,-.22]]]);v.lift=.50;v.place(1.13,-.80,.55).pose('curl').eyes(1)}
function SLEEPCAM(a,b){return[{t:a,pos:[2.72,.88,-1.16],target:[1.0,.62,-1.22],fov:17.5,focus:()=>[1.09,.58,-1.33],roll:-.06},{t:b,pos:[2.62,.86,-1.20],target:[1.0,.61,-1.26],fov:15.5}]}
