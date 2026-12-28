// Scene 11, afterwards. Paper against a person; then a book against the paper. The answer is three pairs of hands (the same hands).
// The papers come from screen right and stop at her; what is given to her (letter, Bible) comes from the same side, slowly.
import{T,V,rig,LENS,orb,off,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,makeLine,plume}from'./core.js';
import{newspaper,blank,fatherLetter}from'../sets/docs.js';
import{palmOn,pinchEdge,thumbRun,setTrap,needleAt}from'../chars/char.js';
import{loc}from'./s02.js';
const DESK={set:'desk',state:'papers1924'};
const TOP=.76,CZ=.60;                                             // table top; her chair
const FL={rimI:.75,rimC:[1,.95,.88],rimD:[205,20]};
const P_=(px,pz,h=0)=>[px,TOP+h,pz];
/* Ada at the desk: seated, forearms on the edge of the table */
const lift3=c=>c.before(()=>{c.set.D.news[3].position.y=.039});// sheet 3 poked through sheet 4
const atDesk=(a)=>{a.place(0,CZ,PI).pose('sit',{seat:.44}).key('sp',[[0,[.06,0,0]]]);a.mountY=.06;return a};
const rest=(a,S,x,z,o={})=>a.grab(S,{at:t=>[x,TOP+.062+(o.dy||0),z],f:[S=='L'?.35:-.35,-.05,-.9],n:[0,-1,-.05],curl:.16,thumb:.3,w:[[0,1]],...o});
const tex=(cv)=>{const t=new T.CanvasTexture(cv);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
/* the newspaper folded along its middle: u 0 flat .. 1 the lower half lies on the upper one */
const NW=.42,NH=.58;let NP=null;
function foldPaper(c,x,z,yaw,y,U){NP??=[tex(newspaper(1)),tex(newspaper(3))];const g=c.add(new T.Group());g.position.set(x,TOP+y,z);g.rotation.y=yaw;
 const half=(up,map,back)=>{const q=new T.PlaneGeometry(NW,NH/2,1,10).rotateX(-PI/2).translate(0,0,up?-NH/4:NH/4),uv=q.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,back?1-uv.getX(i):uv.getX(i),(up?.5:0)+.5*uv.getY(i));const m=new T.Mesh(q,new T.MeshStandardMaterial({map,roughness:.95,side:back?T.BackSide:T.FrontSide}));m.castShadow=m.receiveShadow=true;return m};
 g.add(half(1,NP[0]));const lo=new T.Group(),A=half(0,NP[0]),B=half(0,NP[1],1);lo.add(A,B);g.add(lo);const P0=A.geometry.attributes.position.array.slice();
 c.before(t=>{const u=U(t);for(const m of[A,B]){const p=m.geometry.attributes.position;for(let i=0;i<p.count;i++){const d=P0[i*3+2]/(NH/2),a=-(u*PI)*(.55+.45*Math.min(1,.25+d*1.2))-0,rr=d*NH/2,L=u>.985?-PI:a*mix(1.18,1,u);p.setXYZ(i,P0[i*3],-Math.sin(L)*rr+.0025*(m==B?-1:1)*0+.004*u,Math.cos(L)*rr)}p.needsUpdate=true;m.geometry.computeVertexNormals()}});return g}
/* J.I. Knight's letter: his genuine sentence, as printed in 1925 (docs.js) */
let LT=null;const letter=()=>LT??=tex(fatherLetter());
/* Noice's withdrawal, 18 April 1925: only the heading and the name can be read, we do not invent its words */
let RT=null;const statement=()=>{if(RT)return RT;const cv=blank(),g=cv.getContext('2d'),w=cv.width;g.fillStyle='rgba(30,26,30,.92)';g.textAlign='center';g.font='64px SetType';g.fillText('STATEMENT',w/2,150);g.font='40px SetType';g.fillText('April 18, 1925',w/2,215);g.save();g.filter='blur(1.6px)';g.fillStyle='rgba(36,30,40,.62)';for(let l=0;l<11;l++){let x=96;const X=l==10?430:w-96;let k=0;while(x<X-30){const W=16+h1(l*13+k)*84;g.fillRect(x,300+l*46,Math.min(W,X-x),15);x+=W+15;k++}}g.restore();g.fillStyle='rgba(34,32,60,.95)';g.font='92px SetHand';g.textAlign='right';g.fillText('Harold Noice',w-110,935);g.fillStyle='rgba(90,64,30,.13)';g.fillRect(0,cv.height/2-2,w,5);return RT=tex(cv)};
const LW=.200,LH=.2575,LX=.02,LZ=.10,LY=.078;// where the letter comes to rest, on the folded paper
const onLetter=(px,py,h=0)=>[LX+(px/800-.5)*LW,TOP+LY+h,LZ+(py/1030-.5)*LH];
function addLetter(c,U=()=>1){const m=c.add(new T.Mesh(new T.PlaneGeometry(LW,LH,1,12).rotateX(-PI/2),new T.MeshStandardMaterial({map:letter(),roughness:.92,side:T.DoubleSide})));m.castShadow=m.receiveShadow=true;const p=m.geometry.attributes.position;for(let i=0;i<p.count;i++){const q=(p.getZ(i)/LH+.5)*3;p.setY(i,.0035*Math.abs(Math.sin(q*PI))*(.6+.4*Math.sin(q*2)))}m.geometry.computeVertexNormals();
 c.before(t=>{const u=U(t);m.position.set(mix(LX+.62,LX,u),TOP+LY+.05*Math.sin(PI*u),mix(LZ-.16,LZ,u));m.rotation.set(0,mix(-.5,0,u),.10*Math.sin(PI*u),'YXZ')});return m}
const FX=.0,FZ=.07;// the folded newspaper
const sheetAt=(c,map,w,h,F)=>{const m=c.add(new T.Mesh(new T.PlaneGeometry(w,h,1,10).rotateX(-PI/2),new T.MeshStandardMaterial({map,roughness:.92,side:T.DoubleSide})));m.castShadow=m.receiveShadow=true;const p=m.geometry.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,.0022*Math.abs(Math.sin((p.getZ(i)/h+.5)*PI*2)));m.geometry.computeVertexNormals();c.before(t=>F(t,m));return m};
/* the Bible on the letter: where it lies when it has landed */
const BB=[.045,TOP+LY+.028,.015],bibleAt=(b,p,ry=-.10,rz=0)=>{b.position.set(p[0]-.045,p[1]-TOP,p[2]);b.rotation.set(0,ry,PI/2+rz,'YXZ')};
/* Ada's two hands flat on a page: fingers forward, a little apart */
const flat=(a,L,R,h,o={})=>{palmOn(a,{side:'L',at:t=>[L[0],TOP+h,L[1]],f:[-.28,-.05,-.94],...o});palmOn(a,{side:'R',at:t=>[R[0],TOP+h,R[1]],f:[.28,-.05,-.94],...o});a.elbow('L',[-.8,-.5,.3]);a.elbow('R',[.8,-.5,.3]);return a};
export const shots=[
/* 01 a face for the name, then the papers land round it: his word, in print */
{id:'s11_01',beats:['s11b01'],t0:435.546,t1:438.7,...DESK,ok:['OUT','EYES'],cast:[],step:24,
 async setup(c){c.hide(c.set.D.bible);c.before(t=>c.set.slide([0,0,0,0]));const D=c.set.D.news;
  const card=c.prop('noice_card');card.scale.setScalar(1.55);c.before(t=>{const u=EASE.out(cl((t-435.28)/.55));card.position.set(mix(-.75,-.155,u),TOP+.036,mix(-.20,-.055,u));card.rotation.y=mix(.7,.07,u);
   const put=(o,t0,x,y,z,a)=>{const e=EASE.out(cl((t-t0)/.55));o.visible=t>t0;o.position.set(mix(x+1.1,x,e),y+.02*Math.sin(e*PI),mix(z-.22,z,e));o.rotation.y=mix(a-.6,a,e)};put(D[1],436.72,.245,.004,.02,-.10);put(D[0],437.92,.115,.046,.045,.085)})},
 camera:rig([{t:435.5,pos:[-.10,1.50,.05],target:[-.10,.76,-.045],fov:34},{t:436.75,pos:[-.08,1.52,.05],target:[-.08,.76,-.045],fov:34},{t:438.7,pos:[.03,1.60,.06],target:[.03,.76,-.045],fov:35}],{hand:.05}),post:{shadow:[0,.78,0,1.0]},
 text:[{kind:'label',text:'Harold Noice, rescue leader',t0:435.95,t1:438.4,in:.35,out:.3,x:.062,y:.915}]},
/* 02 she reads it. One sharp breath in, and nothing else */
{id:'s11_02',beats:['s11b01'],t0:438.7,t1:440.9,...DESK,relight:FL,catch:.85,
 async setup(c){c.hide(c.set.D.bible);const a=await c.actor('ada_nome');atDesk(a);c.before(()=>{c.set.slide([1,1,1,1]);c.set.D.news[3].position.y=.039});
  const rd=t=>{const q=((t-438.6)*1.05)%1,l=Math.floor((t-438.6)*1.05);return[mix(.11,-.09,q<.8?q/.8:1-(q-.8)/.2),.81,-.10+.028*l]};a.look(rd).look([-1.2,1.18,-1.2],{t:440.55,blend:.35}).emotion('neutral',1).emotion('worried',.75,{t:438.95,blend:.5}).emotion('angry',.62,{t:440.25,blend:.35});
  a.lungs([[438.7,.3],[440.1,0],[440.55,1,'out'],[441,.9]],1.1);a.face_('squint',[[440.1,0],[440.5,.3],[441.2,.2]]).face_('sneer',[[440.35,0],[440.5,.28],[440.85,0]]).stare(440.1,441);a.key('hd',[[0,[-.05,0,0]],[440.3,[-.05,0,0]],[440.55,[-.10,0,0],'out'],[441,[-.08,0,0]]]);
  flat(a,[-.115,.20],[.15,.215],.058)},
 camera:rig([{t:438.7,pos:[.42,1.07,-.56],target:[.0,1.03,.40],fov:33,focus:[0,1.2,.5],aperture:.25},{t:440.9,pos:[.38,1.08,-.48],target:[.0,1.05,.41],fov:31.5}],{hand:.09}),post:{shadow:[0,1,.4,1.3]}},
/* 03 fairness: he withdrew it. A single signed sheet slides over the headline and covers it */
{id:'s11_03',beats:['s11b01'],t0:440.9,t1:442.64,...DESK,ok:['OUT','EYES'],cast:[],step:24,
 async setup(c){c.hide(c.set.D.bible);c.before(t=>c.set.slide([0,1,1,1]));const D=c.set.D.news;c.before(()=>{D[0].visible=false;D[1].visible=true;D[1].position.set(.0,.046,.05);D[1].rotation.y=.06;D[2].visible=false});
  sheetAt(c,statement(),.27,.348,(t,m)=>{const u=EASE.out(cl((t-441.0)/.62));m.position.set(mix(.80,.02,u),TOP+.082+.02*Math.sin(PI*u),mix(-.22,-.055,u));m.rotation.y=mix(-.65,-.05,u)})},
 camera:rig([{t:440.9,pos:[.02,1.52,.05],target:[.02,.76,-.045],fov:33},{t:442.64,pos:[.02,1.43,.04],target:[.02,.76,-.05],fov:32}],{hand:.05}),post:{shadow:[0,.78,0,.9]},
 text:[{kind:'label',text:'1925',t0:441.3,t1:442.62,in:.25,out:.02,x:.062,y:.915}]},
/* 04 "I did all I know how to do." To nobody */
{id:'s11_04',beats:['s11b02'],t0:442.64,t1:445.5,...DESK,relight:FL,catch:.9,
 async setup(c){c.hide(c.set.D.bible);const a=await c.actor('ada_nome');atDesk(a);c.before(()=>{c.set.slide([1,1,1,1]);c.set.D.news[3].position.y=.039});
  a.look([-1.2,1.20,-1.2]).look([-.30,1.04,-.6],{t:444.1,blend:.4}).look([-.65,1.18,-1.1],{t:444.72,blend:.3}).emotion('angry',.35).emotion('sad',.6,{t:443.0,blend:.8}).emotion('determined',.4,{t:445.0,blend:.5});c.speak(a,'s11b02',{accents:.6,mouth:.62});
  a.lungs([[442.6,.4],[443.05,.8],[444.3,0],[444.75,.7],[445.6,.1]]);a.stare(442.7,444).key('hd',[[0,[-.05,0,0]],[443.8,[-.05,0,0]],[444.0,[-.02,.03,0]],[444.3,[-.05,-.03,0]],[444.6,[-.05,0,0]]]);flat(a,[-.115,.20],[.15,.215],.058)},
 camera:rig([{t:442.6,pos:[.26,1.14,-.32],target:[.0,1.15,.46],fov:26,focus:[0,1.2,.5],aperture:.4},{t:445.5,pos:[.22,1.14,-.24],target:[.0,1.15,.46],fov:24.5}],{hand:.09}),post:{shadow:[0,1.1,.4,1.0]}},
/* 05 the paper in half, exactly, and the crease pressed with the thumb: her trade. Hands and face in one frame */
{id:'s11_05',beats:['s11b02'],t0:445.5,t1:447.05,...DESK,relight:FL,catch:.85,
 async setup(c){c.hide(c.set.D.bible,c.set.D.news[0]);const a=await c.actor('ada_nome');atDesk(a);a.key('sp',[[0,[.06,0,0]]]);lift3(c);foldPaper(c,FX,FZ,0,.058,U4);
  const E=(t,s)=>{const L=U4(t)*PI*mix(1.18,1,U4(t));return[FX+s*.165,TOP+.060+Math.sin(L)*NH/2*.97,FZ+Math.cos(L)*NH/2*.97]},rel=[[445.0,1],[445.76,1],[445.96,0]];
  // resting contacts underneath everything: between two contacts a hand may never fall back through the table
  palmOn(a,{side:'L',at:[FX-.155,TOP+.085,FZ-.03],f:[.25,-.06,-.95]});palmOn(a,{side:'R',at:[FX+.06,TOP+.095,FZ+.03],f:[-.25,-.06,-.95]});
  for(const[S,s]of[['L',-1],['R',1]])pinchEdge(a,{side:S,at:t=>E(t,s),dir:t=>{const u=U4(t);return[-s*.35,mix(-.10,-.45,u),-.9]},n:t=>[-s*.3,mix(.55,-.9,sm(.45,.8,U4(t))),-.25],w:rel});
  thumbRun(a,{side:'R',a:[FX-.10,TOP+.068,FZ-.012],b:[FX+.185,TOP+.068,FZ-.012],t0:446.30,t1:446.92,w:[[445.86,0],[446.22,1]]});palmOn(a,{side:'L',at:[FX-.155,TOP+.066,FZ-.05],f:[.25,-.06,-.95],w:[[445.86,0],[446.18,1]]});a.elbow('R',[.85,-.4,.3]);a.elbow('L',[-.85,-.4,.3]);
  a.look(t=>[0,.82,FZ+.1-.1*sm(445.6,446,t)]).look(t=>[mix(-.1,.16,sm(446.3,446.9,t)),.82,FZ],{t:446.15,blend:.25,blink:false}).emotion('determined',.6).lungs([[445.5,.2],[446.9,0]]);a.stare(445.5,447.1)},
 camera:rig([{t:445.5,pos:[-.40,1.36,-.62],target:[.01,.95,.22],fov:37,focus:[0,.9,.15],aperture:.12},{t:447.05,pos:[-.36,1.33,-.56],target:[.01,.94,.20],fov:35.5}],{hand:.09}),post:{shadow:[0,.9,.2,1.1]}},
/* 06 the father's letter. Her finger under the words, as he says them */
{id:'s11_06',beats:['s11b03'],t0:447.05,t1:451.65,...DESK,ok:['OUT','EYES'],step:24,
 async setup(c){c.hide(c.set.D.bible,c.set.D.news[0]);const a=await c.actor('ada_nome');atDesk(a);foldPaper(c,FX,FZ,0,.058,()=>1);lift3(c);addLetter(c,t=>EASE.out(cl((t-447.0)/.65)));a.look(onLetter(400,500));
  const F=t=>onLetter(...curve([[449.3,[110,538]],[449.80,[110,538]],[450.04,[260,538]],[450.62,[600,538]],[450.72,[640,538]],[450.86,[180,632],'s'],[451.02,[250,632]],[451.5,[420,632]]],t),.002);
  palmOn(a,{side:'L',at:t=>{const u=sm(447.45,447.85,t),q=onLetter(20,930,.018);return[mix(-.22,q[0]-.035,u),mix(TOP+.12,q[1],u),mix(.36,q[2]+.01,u)]},f:[.42,-.05,-.9],w:[[0,1]]});a.elbow('L',[-.9,-.3,.3]);
  a.contact('R',{ref:'index',shape:'poke',at:t=>{const u=sm(448.7,449.25,t),q=F(t);return[mix(.26,q[0],u),mix(TOP+.14,q[1],u),mix(.33,q[2]+.004,u)]},f:[-.42,-.38,-.82],n:[-.35,-.85,.30],w:[[0,1]]});a.elbow('R',[.95,-.2,.2])},
 camera:rig([{t:447.05,pos:[.05,1.42,.21],target:[.03,.82,.08],fov:32},{t:448.6,pos:[.03,1.34,.18],target:[.025,.82,.10],fov:29},{t:451.65,pos:[.01,1.25,.15],target:[.015,.82,.10],fov:26.5}],{hand:.05}),post:{shadow:[0,.8,.1,.8]}},
/* 07 it reaches her. Then somebody is standing there with a book she knows */
{id:'s11_07',beats:['s11b03'],t0:451.65,t1:454.3,...DESK,relight:FL,catch:.95,
 async setup(c){c.hide(c.set.D.bible,c.set.D.news[0]);const a=await c.actor('ada_nome');atDesk(a);foldPaper(c,FX,FZ,0,.058,()=>1);lift3(c);addLetter(c);
  a.look(onLetter(430,600)).look([.62,1.36,-.50],{t:452.45,blend:.4}).look([.46,1.02,-.34],{t:453.35,blend:.35}).emotion('worried',.5).emotion('relieved',.5,{t:451.7,blend:.4}).emotion('surprised',.32,{t:452.5,blend:.3}).emotion('sad',.5,{t:453.45,blend:.5});
  a.face_('smile',[[451.7,.12],[452.2,.30],[453.3,.18],[454.3,.26]]).lungs([[451.6,.8],[452.2,0],[453.4,.2],[453.9,1],[454.4,.9]]);a.stare(452.6,454.4).cry(.3,{t:453.5});a.key('hd',[[0,[-.09,0,0]],[452.3,[-.08,0,-.05]],[453.0,[0,0,-.03]],[454.3,[0,0,-.08]]]);flat(a,[-.12,.20],[.15,.215],.075)},
 camera:rig([{t:451.6,pos:[.30,1.09,-.32],target:[.0,1.11,.45],fov:28,focus:[0,1.2,.5],aperture:.38},{t:454.3,pos:[.27,1.09,-.27],target:[.0,1.12,.45],fov:26.5}],{hand:.09}),post:{shadow:[0,1.1,.4,1.1]}},
/* 08 the Bible: an older hand brings it, lays it down, stays a moment; hers comes to rest beside it */
{id:'s11_08',beats:['s11b03','s11b04'],t0:454.3,t1:457.15,...DESK,ok:['OUT','EYES'],cast:[],step:24,
 async setup(c){c.hide(c.set.D.news[0]);const a=await c.actor('ada_nome'),m=await c.actor('mary');atDesk(a);foldPaper(c,FX,FZ,0,.058,()=>1);lift3(c);addLetter(c);a.look(BB);
  const b=c.touch(c.set.D.bible),B=t=>{const u=EASE.s(cl((t-453.55)/1.85));return[mix(.50,BB[0],u),BB[1]+curve([[454.0,.17],[455.45,.055],[455.86,.012],[456.08,0,'in'],[460,0]],t),mix(-.36,BB[2],u)]},TL_=t=>curve([[454.0,.06],[455.5,.10],[455.86,.13],[456.08,0,'in'],[460,0]],t),RY=t=>mix(-.55,-.10,EASE.s(cl((t-453.55)/1.85)));c.before(t=>bibleAt(b,B(t),RY(t),TL_(t)));
  // the edge towards her hand: thumb on the cover, fingers under it, out of the way as it lands
  const edge=t=>{const p=B(t),y=RY(t),k=sm(455.88,456.06,t);return[p[0]+.045,p[1]+.004+.02*k,p[2]+.016-.085*k]};
  m.place(.44,-.80,-.42);m.mountY=-.04;m.key('sp',[[0,[.20,0,0]]]).key('hd',[[0,[-.35,0,0]]]);palmOn(m,{side:'R',at:t=>[BB[0]+.060,BB[1]+.065,BB[2]+.010],f:[-.25,-.08,.95]});m.contact('R',{ref:'pinch',shape:'book',at:edge,f:[-.30,-.05,.95],n:[0,1,.05],w:[[0,1],[455.88,1],[456.04,0]],blend:.2});m.look(BB);
  palmOn(m,{side:'R',at:t=>{const u=sm(456.75,457.5,t);return[BB[0]+.050+.10*u,BB[1]+.036+.05*u,BB[2]+.022-.13*u]},f:[-.25,-.08,.95],w:[[455.86,0],[456.04,1]]});m.elbow('R',[.4,.2,-.9]);
  palmOn(a,{side:'L',at:t=>{const u=EASE.s(cl((t-456.12)/.52));return[mix(-.17,BB[0]-.050,u),mix(TOP+.13,BB[1]+.036,u),mix(.36,BB[2]+.092,u)]},f:[.30,-.06,-.94],w:[[0,1]]});a.elbow('L',[-.9,-.2,.3]);a.grab('R',{at:[.40,TOP-.12,.58],w:[[0,1]]})},
 camera:rig([{t:454.3,pos:[-.50,1.30,.10],target:[.10,.84,.01],fov:32,focus:[.06,.86,0],aperture:.12},{t:455.9,pos:[-.46,1.28,.14],target:[.05,.83,.045],fov:29},{t:457.15,pos:[-.43,1.25,.16],target:[.045,.83,.06],fov:27}],{hand:.06}),post:{shadow:[.05,.8,0,.9]}},
/* 09 the question. For the first time she looks at us */
{id:'s11_09',beats:['s11b04'],t0:457.15,t1:460.0,...DESK,relight:FL,catch:1,step:24,
 async setup(c){c.hide(c.set.D.news[0]);const a=await c.actor('ada_nome');atDesk(a);foldPaper(c,FX,FZ,0,.058,()=>1);lift3(c);addLetter(c);bibleAt(c.touch(c.set.D.bible),BB);
  a.look(BB).look([-.8,1.32,-1.0],{t:457.55,blend:.5}).look([.10,1.20,-.62],{t:458.55,blend:.45}).emotion('sad',.25).emotion('neutral',1,{t:457.7,blend:.6}).emotion('determined',.25,{t:458.6,blend:.5}).face_('smile',[[458.8,0],[459.5,.20],[460,.22]]);a.stare(458.8,460.2).lungs([[457.2,.2],[457.9,.8],[459.0,.1],[459.8,.5]]);
  const Y=BB[1]+.038;palmOn(a,{side:'L',at:[BB[0]-.052,Y,BB[2]+.055],f:[.42,-.06,-.9]});palmOn(a,{side:'R',at:[BB[0]+.050,Y+.004,BB[2]+.070],f:[-.42,-.06,-.9]});a.elbow('L',[-.9,-.3,.3]);a.elbow('R',[.9,-.3,.3])},
 camera:rig([{t:457.15,pos:[.16,1.17,-.70],target:[.0,.985,.44],fov:34,focus:[0,1.2,.5],aperture:.28},{t:460,pos:[.11,1.18,-.56],target:[.0,1.0,.45],fov:32.5}],{hand:.07}),post:{shadow:[0,1.1,.4,1.3]}},
/* 10 the trap: she looked, and set it again. One hand on each spring, the jaws open, then the small click of the catch */
{id:'s11_10',beats:['s11b04'],t0:460.0,t1:463.2,set:'snowfield',state:'morning',relight:{rimI:.7,rimC:[1,.86,.80],rimD:[60,24]},ok:['OUT','EYES'],
 async setup(c){const a=await c.actor('ada_island');a.wear(.4);a.place(0,.40,PI).pose('idle',{on:'heels'}).key('sp',[[0,[.40,0,0]]]);a.look([0,0,0]);
  const op=t=>curve([[461.55,.05],[462.45,.88],[462.80,.92],[462.93,1,'in'],[470,1]],t),y=.014;c.before(t=>{c.set.setTrap(true,op(t));const A=c.set.D.trap3;c.touch(A).position.y=y;A.rotation.set(0,0,0);A.position.x=0;A.position.z=.04;const B=c.touch(c.set.D.bait);B.position.set(0,y+.033,.04)});
  // first the look: a finger clears the pan; then both palms go down on the springs
  setTrap(a,{at:[0,.02,.04],half:.15,down:t=>curve([[461.4,0],[461.7,.45],[462.4,1],[462.95,1],[463.15,.3]],t),w:[[460.95,0],[461.35,1]]});
  a.contact('R',{ref:'index',shape:'poke',at:t=>{const q=curve([[460,0],[460.35,1],[460.62,.1],[460.95,1]],t);return[mix(-.045,.055,q),.062+.014*Math.sin(PI*q),mix(.075,.02,q)]},f:[-.35,-.55,-.75],n:[-.2,-.8,.5],w:[[0,1],[460.95,1],[461.3,0]]});palmOn(a,{side:'L',at:[-.16,.022,.13],f:[.2,-.12,-.95],w:[[0,1],[460.95,1],[461.3,0]]})},
 camera:rig([{t:460,pos:[.34,.52,-.52],target:[.0,.05,.06],fov:33,aperture:.15,focus:[0,.03,.04]},{t:463.2,pos:[.29,.47,-.47],target:[.0,.045,.06],fov:31}],{hand:.10}),post:{shadow:[0,0,.1,1.1]}},
/* 11 the rifle: it shakes, and then it does not */
{id:'s11_11',beats:['s11b04'],t0:463.2,t1:465.6,set:'beach_camp',state:'may_midnight_sun',relight:{rimI:.9,rimC:[1,.86,.70],rimD:[40,18]},ok:['OUT','EYES'],
 async setup(c){const a=await c.actor('ada_island');a.wear(.5);const AX_=-1.5,Z=2.9,y=c.ground(AX_+.5,Z),mk=()=>{const o=c.prop('drift1');o.scale.set(.27,.21,.21);return o},A=mk(),B=mk();for(const[o,x,rz]of[[A,.50,.98],[B,.52,PI-.98]]){o.position.set(AX_+x,y+.36,Z);o.rotation.set(0,PI/2,rz,'YXZ')}
  const r=c.rifle(a),m=c.prop('mitten_hide',r);m.position.set(0,-.035,-.315);m.rotation.set(1.35,0,0);m.scale.set(.9,.9,1);
  const S=t=>1-sm(464.45,465.08,t),dn=t=>curve([[463.2,.10],[464.7,.075],[465.09,0,'in'],[466,0]],t);a.place(AX_,Z,PI/2).pose('aim',{on:'kneelBoth',target:t=>[1.5,.41+dn(t)*3+S(t)*.30*Math.sin(t*8.5),Z+S(t)*.24*Math.sin(t*6.7+1)],shake:.2}).emotion('determined',1).look([1.5,.45,Z]);a.lungs([[463.2,.9],[463.8,.4],[464.3,1],[465.0,.05]]).holdBreath(465.0,466).stare(463,466)},
 camera:rig([{t:463.2,pos:[-.52,.98,4.0],target:[-1.08,.76,2.88],fov:26,aperture:.25,focus:[-1.15,.85,2.9]},{t:465.6,pos:[-.56,.96,3.88],target:[-1.10,.77,2.88],fov:24}],{hand:.10}),post:{shadow:[-1.1,.5,2.9,1.5]}},
/* 12 the blue bead: somebody was waiting */
{id:'s11_12',beats:['s11b04'],t0:465.6,t1:468.005,set:'tent',state:'second_tent_august',relight:{rimI:.7,rimC:[1,.90,.76],rimD:[30,30]},ok:['OUT','EYES'],
 async setup(c){const a=await c.actor('ada_island'),Y=.35,L=loc(-.30,.35,Y);a.place(-.30,.35,Y).pose('idle',{on:'sitGround'}).key('sp',[[0,[.14,0,0]]]);a.look(L(0,.40,.30));c.hide(c.set.ps.slipperL,c.set.ps.slipperR,c.set.ps.foot);
  const s=c.prop('slipper_wip'),fl=c.prop('slipperL');s.visible=false;fl.scale.setScalar(1.25);const SP=t=>L(.03,.415+.003*Math.sin(t*2),.265);c.before(t=>{fl.position.set(...SP(t));fl.rotation.set(-.30,Y-1.15,.10,'YXZ');fl.updateMatrixWorld(true)});
  const J=()=>V(0,-.010,.060).applyMatrix4(fl.matrixWorld),bd=c.prop('bead_blue'),nd=c.prop('needle'),th=c.add(makeLine(.0008,0xf4ead2,18));const bs=new T.Box3().setFromObject(bd).getSize(V()).x;bd.scale.multiplyScalar(.0085/bs);
  // the bead rides down the thread to its place, then the thread is pulled home
  const go=t=>sm(466.15,466.95,t),pull=t=>sm(467.22,467.75,t),HP=t=>{const p=J(),u=pull(t),h=[mix(-.080,-.115,u),mix(.062,.092,u),mix(.035,.035,u)],q=L(h[0],0,h[2]),z=L(0,0,0);return[p.x+q[0]-z[0],p.y+h[1],p.z+q[2]-z[2]]};
  a.grab('L',{at:t=>{const p=SP(t),d=L(.062,0,.0),z=L(0,0,0);return[p[0]+d[0]-z[0],p[1]-.045,p[2]+d[2]-z[2]]},f:[-.35,.10,.85],n:[-.65,.65,-.2],curl:.40,thumb:.4,w:[[0,1]]});
  a.contact('R',{shape:'needle',ref:'pinch',at:HP,f:[.62,-.42,.55],n:[.35,-.75,-.40]});a.elbow('R',[-.7,-.6,.1]);a.hold('Rc',nd);
  c.after(t=>{const q=V().setFromMatrixPosition(a.sock.Rc.matrixWorld),g=J();th.set(g,q,mix(.018,.002,pull(t)));const u=go(t);bd.position.copy(q).lerp(g,.12+.88*u);bd.position.y+=-.016*Math.sin(PI*(.12+.88*u))*(1-pull(t))+.002})},
 camera:rig([{t:465.6,pos:[.16,.78,1.00],target:[-.235,.425,.60],fov:22,aperture:.3,focus:[-.24,.43,.62]},{t:468.0,pos:[.13,.75,.96],target:[-.235,.430,.61],fov:19}],{hand:.08}),post:{shadow:[-.2,.4,.6,1.0]}},
];
const U4=t=>curve([[445.3,.14],[445.52,.18],[445.90,1,'s'],[450,1]],t);
/* tight grips are not cleared by resetActor(): do it here for every human of this file */
for(const s of shots){const f=s.setup;s.setup=c=>{const S=c.set;if(S.id=='snowfield'&&!S._nt){S._nt=1;const d=S.setTracks;S.setTracks=(l,n)=>d(l||[],n)}/* Ctx.dispose() calls setTracks(null) */const g=c.actor.bind(c);c.actor=async(...a)=>{const x=await g(...a);x.gr=null;return x};return f(c)}}
