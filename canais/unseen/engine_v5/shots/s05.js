// Scene 5, the trap. Inside: she is LEFT / by the door, he is RIGHT / in the bed. Outside: she works facing right (+x), home is left.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,plume,makeLine,walkTracks}from'./core.js';
import{pencilOn,palmOn,grabArm,setTrap,bowl2,gripPole}from'../chars/char.js';
const SICK={set:'tent',state:'winter_sick'},DAWN={set:'tent',state:'winter_dawn'},SNOW={set:'snowfield',state:'winter_dusk'};
const actor=async(c,id,key)=>{const a=await c.actor(id,key);a.gr=null;return a};
const breath=(c,a,T_,k=1,wind=[.14,0,.05])=>{const p=c.add(plume(12,{size:.045,grow:.30,rise:.10,life:1.2,wind,spread:.035,a:.30,seed:a.seed||3}));c.after(t=>{p.position.copy(a.at('mouth'));const f_=V(0,0,1).applyQuaternion(a.B.head.getWorldQuaternion(new T.Quaternion())),k_=1-.82*sm(.25,.80,V(...c.shot.camera(t,c).pos).sub(p.position).normalize().dot(f_));p.position.addScaledVector(f_,.05).y-=.04;/* breath never veils a face that looks into the lens */let v=0;for(const q of T_)v=Math.max(v,bump(t,q+.22,.22,.75));p.set(t,[.80,.84,.98],.055*k*k_*v)})};
/** inside the closed winter tent the canvas mask swallows the rim light, so faces get a small lamp of their own: no shadow, falls off within two metres */
const lamp=(c,p,I=.6,col=[1,.60,.33])=>{const l=c.add(new T.PointLight(0xffffff,I,3.2,1.6));l.color.setRGB(...col);l.position.set(...p);return l};
/** soft unshadowed face light, warm from the stove side */
const WARM=(az=-20,I=.8,el=14)=>({rimI:I,rimC:[1,.72,.46],rimD:[az,el]});
/* ---- the bed ---- */
const BED=[1.32,-.32,0],H=.45;
const inBed=(k,o={})=>k.place(...BED).pose(o.pose||'lieBack',{h:H,raise:.75,...o}).key('hd',[[0,[o.nod??.42,0,0]]]);
/** two flour sacks behind his back: nobody lies at 40 degrees on air */
const pillow=(c,up=0)=>{for(const[dx,y,z,rx,ry,rz,a,b,d]of[[-.24,.45,-.98,-.25,.1,-1.45,1,1.5,1],[-.27,.63,-1.12,-.2,-.12,-1.5,.95,1.5,.95]]){const o=c.prop('canvas_sack');o.position.set(BED[0]+dx,y+up,z);o.rotation.set(rx,ry,rz,'YXZ');o.scale.set(a,b,d)}};
/** a point on the front of his chest, dx to his left, dy up from the breastbone (metres) */
const chest=(k,dx=0,dy=0,th=.118)=>()=>{const q=k.B.spine_03.getWorldQuaternion(new T.Quaternion()),p=V().setFromMatrixPosition(k.B.spine_03.matrixWorld).add(V(dx,dy,th*k.k).applyQuaternion(q));return[p.x,p.y,p.z]};
/* ---- the field ---- */
const COLD=(az=30,I=1.0)=>({rimI:I,rimC:[.80,.86,1],rimD:[az,16]});
/** a snow knife in the fist, blade forward-down */
const knife=(c,a)=>{const k=c.prop('snow_knife');a.shape('R','wrap');c.after(t=>{const p=a.sock.R.getWorldPosition(V()),y=a._root(t).yaw;k.position.copy(p);k.position.x-=.03*Math.cos(y);k.position.z+=.03*Math.sin(y);k.rotation.set(PI-.95,y+.25,0,'YXZ')});return k};
/** her mittens, pulled off and dropped beside her knee: she needs her fingers now */
const gloves=(c,x,z)=>{for(const[dx,dz,a,b]of[[0,0,.6,.1],[.13,.05,1.5,-.15]]){const m=c.prop('mitten');m.position.set(x+dx,.045,z+dz);m.rotation.set(-PI/2+b,a,0,'YXZ')}};
const crumbs=(c,p,times,n=26,col=0xd3e0f2,drop=0)=>{const g=new T.IcosahedronGeometry(drop?.011:.0052,drop?0:2);if(!drop){const P=g.attributes.position,Q=g.attributes.normal;for(let i=0;i<P.count;i++){const v=V().fromBufferAttribute(P,i),d=v.clone().normalize(),k=1+.26*n1(5,d.x*2.3+d.y*1.7)+.22*n1(9,d.z*2.9-d.y*1.3);P.setXYZ(i,v.x*k,v.y*k,v.z*k);Q.setXYZ(i,d.x,d.y,d.z)}}const m=new T.MeshStandardMaterial({color:col,roughness:1}),I=c.add(new T.InstancedMesh(g,m,n*times.length)),M=new T.Matrix4(),q=new T.Quaternion();I.frustumCulled=false;c.after(t=>{let j=0;times.forEach((s,w)=>{for(let i=0;i<n;i++,j++){const u=t-s-.12*h1(i+w*31),vx=(h1(i*3+w)-.5)*1.5,vz=(h1(i*5+w)-.5)*1.2-.3,vy=.7+1.1*h1(i*7+w),y=Math.max(.004-(drop?p[1]:0),.02+vy*u*(drop?.2:1)-4.9*u*u),e=Math.min(u,(vy+Math.sqrt(vy*vy+.4))/9.8);const s_=u<0?0:.6+1.3*h1(i*11+w);M.compose(V(p[0]+vx*e*.6,p[1]+y,p[2]+vz*e*.6),q.setFromEuler(new T.Euler(6*h1(i*1.3),6*h1(i*2.9),0)),V(s_,s_*(.45+.5*h1(i*4.7)),s_*(.6+.6*h1(i*8.3))));I.setMatrixAt(j,M)}});I.instanceMatrix.needsUpdate=true})};

POSES.sawHold=(t,c,o)=>POSES.saw(o.at??0,c,o);// the saw, frozen at one moment of its stroke
/** the bed furs, pulled up over a man of his size */
const furs=(c,up=()=>1)=>{const q=c.touch(c.set.T_.parts.coverlet),y=q.position.y,z=q.position.z;c.before(t=>{const u=up(t);q.position.y=y+.10*u;q.position.z=z-.26*u})};
/** drops of sweat are the shine of a fever: wet eyes, flushed look is in the character */
const LOOKA=a=>()=>eyesOf(a);
/* ---- his diary: the page is written while he says it ---- */
const TXT='The woman cannot be trusted with my rifle. She is easily excited, and knows nothing about a gun.';
function notebook(c,C,N=V(0,.72,-.69)){const g=c.add(new T.Group()),pg=c.prop('knight_page_feb10',g),bk=new T.Mesh(new T.BoxGeometry(.168,.016,.228),new T.MeshStandardMaterial({color:0x1d1310,roughness:.7}));bk.position.y=-.009;bk.castShadow=bk.receiveShadow=true;g.add(bk);if(c.shot.id=='s05_09'){const fu=c.prop('fur_cover',g);fu.position.set(0,-.052,.05)}
 const y=N.clone().normalize(),x=V(-1,0,0),z=x.clone().cross(y).normalize(),M=new T.Matrix4().makeBasis(x,y,z);g.quaternion.setFromRotationMatrix(M);g.position.set(...C);g.updateMatrixWorld(true);
 let tex=null;pg.traverse(o=>{if(o.isMesh)tex=o.material.userData.u?.tPg?.value||tex});const cv=tex.image;if(!cv._full){const q=document.createElement('canvas');q.width=cv.width;q.height=cv.height;q.getContext('2d').drawImage(cv,0,0);cv._full=q}
 const G2=cv.getContext('2d'),F=cv._full,m=document.createElement('canvas').getContext('2d');m.font='78px SetHand';const W=[];let cx=150,ln=0;for(const w of TXT.split(' ')){const d=m.measureText(w+' ').width;if(cx+d>150+890){cx=150;ln++}W.push([ln,cx,cx+m.measureText(w).width]);cx+=d}
 const off=(x_,l)=>{const u=(x_-150)/890;return .55*u*u*78*2*(1+l*.25)},yl=l=>300+l*78*1.54;const T_=[...c.beat('s05b04').speech.words];
 /** pen position (canvas pixels) and how much is written at t */
 const pen=t=>{let i=0;while(i<T_.length-1&&t>=T_[i+1].t0)i++;const a=T_[i].t0,b=Math.max(a+.12,Math.min(T_[i+1]?.t0??T_[i].t1,T_[i].t1+.05)),w=W[Math.min(i,W.length-1)],u=t<T_[0].t0?0:cl((t-a)/(b-a));return{l:w[0],x:mix(w[1],w[2],u),i,u}};
 let sig='';c.before(t=>{const p=pen(t),k=p.l+'|'+Math.round(p.x);if(k==sig)return;sig=k;G2.drawImage(F,0,0);G2.drawImage(F,0,960,cv.width,600,0,240,cv.width,600);G2.drawImage(F,0,960,cv.width,240,0,840,cv.width,240);for(let l=0;l<=p.l;l++){const x1=l<p.l?cv.width:p.x+6;G2.save();G2.beginPath();G2.moveTo(120,yl(l)-74);for(let q=0;q<=12;q++){const X=120+(x1-120)*q/12;G2.lineTo(X,yl(l)-74+off(Math.max(150,X),l))}for(let q=12;q>=0;q--){const X=120+(x1-120)*q/12;G2.lineTo(X,yl(l)+44+off(Math.max(150,X),l))}G2.closePath();G2.clip();G2.drawImage(F,0,0);G2.restore()}tex.needsUpdate=true});
 /** world point of the pencil tip */
 const tip=t=>{const p=pen(t),px=p.x,py=yl(p.l)+off(p.x,p.l)-12+10*Math.sin(t*27)*(p.u<1);return V((px/cv.width-.5)*.15,.003+.004*(p.u>=1),(py/cv.height-.5)*.21).applyMatrix4(g.matrixWorld)};return{g,tip,n:y}}
const writing=(c,k,C)=>{const nb=notebook(c,C),pc=c.prop('pencil');const f=V(.42,.02,.90).normalize();
 pencilOn(k,{at:t=>arr3(nb.tip(t)),u:[-1,0,0],n:arr3(nb.n),len:.040});k.elbow('R',[-.55,-.95,.15]);k.contact('L',{shape:'drape',ref:'middle',lean:false,at:()=>arr3(V(-.050,.007,.058).applyMatrix4(nb.g.matrixWorld)),f:()=>arr3(V(.35,-.25,-.9).applyQuaternion(nb.g.quaternion)),n:arr3(nb.n.clone().negate())});k.elbow('L',[.9,-.4,.1]);
 k.sock.Rc.add(pc);pc.position.set(0,.027,0);pc.rotation.set(0,0,0);return nb};
const arr3=v=>[v.x,v.y,v.z],PL=.0;
/* ---- the trap ---- */
const RING=.33,FOXPTS=[[4.4,-5.2],[2.2,-2.6],[1.0,-1.05],[.40,-.52],[.0,-.36],[-.33,-.12],[-.30,.20],[.02,.34],[.31,.17],[.30,-.10],[.12,-.03],[-.02,.02],[-.30,.16],[-.62,.44],[-1.5,1.0],[-3.4,2.3],[-7,4.4]];
const foxTracks=()=>walkTracks(FOXPTS,{step:.135,w:.024,kind:'paw',s:1.15,seed:4,d:1});
const adaTracks=()=>walkTracks([[-3.4,1.0],[-1.6,1.02],[-.45,.86]],{step:.40,w:.085,seed:2,d:.8});
/** buried: only the end of the chain and the peg say that something is under the snow */
const buried=(c,extra=[])=>{const S=c.set;c.before(()=>S.setTrap(false));c.set.setTracks([...foxTracks(),...adaTracks(),...extra],1e9);const ch=c.prop('trap');ch.position.set(0,-.150,0);ch.rotation.set(0,.25,.20,'YXZ')};
const NB=[1.32,.888,-.367],K3=[-.06,.84],K4=[-.03,.62],/* where she kneels */STOOL=[.84,.88],stool=c=>{const o=c.touch(c.set.pm.stool);o.position.set(STOOL[0],.02,STOOL[1]);c.hide(c.set.pm.boots)};
export const shots=[
/* 01 an ordinary evening: the big man saws and talks to the cat; then the stroke stops halfway */
{id:'s05_01',beats:['s05b01'],t0:175.931,t1:178.5,...SICK,relight:WARM(200,.7),
 async setup(c){const k=await actor(c,'knight_indoor_beard'),ada=await actor(c,'ada_indoor'),vic=await c.actor('vic');k.wear(0.1);stool(c);const h=c.prop('sawhorse'),l=c.prop('saw_log');h.position.set(-.80,0,1.28);l.position.set(-.70,.66,1.28);
  const sw=c.prop('saw',null);k.tool(sw);k.place(-.16,1.86,PI);const TG=[-.10,.78,1.36];k.pose('saw',{target:TG,speed:7}).pose('sawHold',{target:TG,at:.25,t:177.98,blend:.22});
  k.look([-.1,.75,1.2]).look(()=>eyesOf(vic),{t:176.35,blend:.3}).look([-.12,.95,1.1],{t:177.75,blend:.3,blink:false}).emotion('happy',.7).emotion('thinking',.8,{t:178.0,blend:.3});k.face_('jaw',[[176.4,0],[176.55,.30],[176.7,.05],[176.85,.32],[177.0,.08],[177.15,.25],[177.3,0]]).face_('browUpL',[[176.5,0],[176.8,.4],[177.4,0]]);k.key('hd',[[177.1,[0,0,0]],[177.25,[-.10,0,.06]],[177.5,[0,0,0]]]);
  const x=l.position.x;c.before(t=>{l.rotation.z=.004*Math.sin(t*14)*(t<178)});
  ada.place(-.80,.44,2.45).pose('sew',{on:'sitGround'}).look([-.55,.3,.1]).look(()=>eyesOf(k),{t:178.12,blend:.3});ada.emotion('neutral',1);
  vic.lift=.35;vic.place(...STOOL,-.75).pose('sit').look([-.1,.8,1.3]).ears(0).earYaw(.6,{t:178.1,blend:.1});
  crumbs(c,[-.10,.62,1.30],[175.9,176.2,176.55,176.9,177.3,177.6],10,0xc9a26a,.35)},
 camera:rig([{t:175.9,pos:[.42,1.02,-.72],target:[-.28,.98,1.35],fov:47},{t:178.5,pos:[.36,1.04,-.58],target:[-.27,1.06,1.35],fov:46}],{hand:.10}),post:{shadow:[0,1,.6,3.2]},
 text:[{kind:'label',text:'Ten days later',t0:176.2,t1:177.35,x:.062,y:.12},{kind:'label',text:'Lorne Knight',t0:177.40,t1:178.5,out:0,in:.35,x:.062,y:.12}]},
/* 02 the hand does not answer: he looks at it as if it belonged to somebody else */
{id:'s05_02',beats:['s05b01'],t0:178.5,t1:179.9,...SICK,relight:WARM(195,.9),catch:.7,
 async setup(c){lamp(c,[.35,1.5,.6],0.35);const k=await actor(c,'knight_indoor_beard');k.wear(0.3);k.place(-.16,1.86,PI);const h=c.prop('sawhorse'),l=c.prop('saw_log');h.position.set(-.80,0,1.28);l.position.set(-.70,.66,1.28);const DROP=179.12;
  const op=t=>sm(178.92,179.14,t),up=t=>sm(179.18,179.60,t),H=t=>{const u=EASE.s(cl((t-178.3)/.5));return[-.22+.003*Math.sin(t*31),mix(1.20,1.40,u)+.05*up(t)+.003*Math.sin(t*37),mix(1.40,1.46,u)+.04*up(t)]};
  k.grab('R',{at:H,f:t=>[.25,mix(-.05,.45,up(t)),-1],n:t=>[mix(.95,.25,up(t)),mix(.05,.85,up(t)),.2],curl:t=>mix(.80,.22,op(t)),thumb:t=>mix(.6,.2,op(t)),w:[[0,1]]});
  // the saw hangs from a fist that slowly stops being one
  const sw=c.prop('saw');c.before(t=>{const p=H(Math.min(t,DROP)),u=Math.max(0,t-DROP),q=op(Math.min(t,DROP));sw.position.set(p[0]+.012,p[1]-.012-.03*q-4.9*u*u,p[2]+.0);sw.rotation.set(.30+.55*q+3.2*u,PI-.12,.5*u,'YXZ')});
  k.look(t=>{const p=H(t);return[p[0]+.05,p[1]+.04,p[2]]}).emotion('thinking',.9).emotion('worried',.95,{t:178.95,blend:.3}).emotion('afraid',.6,{t:179.45,blend:.3});k.eyes(0).eyes(.55,{t:179.55,blend:.3});k.stare(178.5,179.5);
  k.key('sp',[[179.4,[0,0,0]],[179.95,[.10,0,.10]]]).key('hd',[[179.45,[0,0,0]],[179.95,[-.20,0,.16]]]).key('hip',[[179.4,[0,0,0]],[179.95,[-.07,-.05,0],'in']]);k.lungs([[178.5,.3],[178.9,.9],[179.5,.9],[179.9,.1]])},
 camera:rig([{t:178.5,pos:[.10,1.36,.26],target:[-.17,1.57,1.80],fov:37},{t:179.9,pos:[.06,1.38,.40],target:[-.17,1.58,1.80],fov:35}],{hand:.22}),post:{shadow:[-.1,1.3,1.6,1.8],aperture:.22},text:[{kind:'label',text:'Lorne Knight',t0:178.4,in:0,t1:179.9,out:.3,x:.062,y:.12}]},
/* 03 the fall. Knees go first (180.12), the hand catches the log and drags along it, then the whole weight tips sideways, the head last.
   She gets her shoulder under his arm and is pushed down by him; he is twice her size and it shows */
{id:'s05_03',beats:['s05b01'],t0:179.9,t1:181.931,...SICK,relight:WARM(195,1.4),catch:.7,ok:['EYES','FEET'],
 async setup(c){lamp(c,[.5,.95,.45],.55);const k=await actor(c,'knight_indoor_beard'),ada=await actor(c,'ada_indoor'),vic=await c.actor('vic');stool(c);k.wear(.4);const h=c.prop('sawhorse'),l=c.prop('saw_log');h.position.set(-1.14,0,1.30);l.position.set(-1.12,.66,1.30);c.before(t=>{l.rotation.z=.012*bump(t,180.18,.05,.3)});
  const sw=c.prop('saw');c.before(t=>{const u=cl((t-179.40)/.22);sw.position.set(-.20,mix(.30,.045,u*u)+.03*bump(t,179.64,.03,.10),1.50);sw.rotation.set(mix(.9,0,u)+.12*bump(t,179.64,.03,.12),1.0,mix(.6,1.45,u),'YXZ')});
  const F=t=>EASE.in(cl((t-180.14)/.40));// the tipping over
  k.path([{t:170,x:-.10,z:1.80,yaw:PI-.10},{t:180.05,x:-.10,z:1.80,yaw:PI-.10},{t:180.6,x:.06,z:1.76,yaw:PI-.02,step:1}]);
  k.pose('slump').pose('idle',{on:'kneelBoth',t:179.78,blend:.36}).pose('idle',{on:'heels',t:180.34,blend:.40});
  k.key('sp',[[179.7,[.04,0,.05]],[180.02,[-.10,0,-.03]],[180.20,[.22,0,.04],'in'],[180.54,[.30,.05,.36],'in'],[180.70,[.24,.05,.36]],[181.15,[.32,.04,.40]],[182,[.30,.04,.39]]]).key('hd',[[179.9,[-.20,0,.12]],[180.10,[-.26,0,.05]],[180.28,[.34,0,.0],'in'],[180.66,[.26,0,.30],'in'],[180.9,[.16,0,.16]],[182,[.20,0,.18]]]).key('hip',[[180.14,[0,0,0]],[180.54,[.10,0,.03],'in'],[182,[.09,0,.03]]]);
  // his left hand: finds the log, holds for a moment, is dragged off its end
  k.contact('L',{ref:'palm',shape:'wrap',lean:false,at:t=>{const g=sm(180.36,180.60,t),d=sm(180.58,180.86,t);return[mix(mix(-.50,-.40,g),-.33,d),mix(.785,.32,d*d),mix(1.32,1.46,d)]},f:t=>[.1,-.35-.6*sm(180.55,180.8,t),-.9],n:t=>[mix(0,.8,sm(180.55,180.8,t)),-1,0],w:[[179.92,0],[180.10,1]]});k.elbow('L',[-.9,.1,.4],{w:[[180,1],[180.5,1],[180.8,0]]});
  k.eyes(.55).eyes(1,{t:180.0,blend:.18}).eyes(.45,{t:181.30,blend:.45}).emotion('sad',.8);k.face_('jaw',[[180.4,0],[180.6,.18],[181.2,.08]]);
  // Ada: two steps in, down on one knee beside him, shoulder first
  ada.path([{t:170,x:.55,z:.95,yaw:-.25},{t:179.72,x:.55,z:.95,yaw:-.25},{t:180.14,x:.50,z:1.52,yaw:-.55},{t:180.52,x:.56,z:1.62,yaw:-1.05,step:1}]).pose('reach',{target:[.05,1.2,1.75],t:179.75,blend:.25}).pose('idle',{on:'kneelBoth',t:180.26,blend:.34});
  ada.key('sp',[[180.2,[0,0,0]],[180.56,[-.10,0,0],'in'],[180.74,[.20,0,0]],[181.15,[.04,0,0]],[182,[.10,0,0]]]).key('hip',[[180.4,[0,0,0]],[180.62,[0,-.05,-.03],'in'],[181.0,[0,0,0]]]);
  // his right arm over her shoulders, her left hand holds it at the wrist; her right hand flat on his ribs, in sight
  const W=()=>{const p=ada.at('chin');return[p.x+.13,p.y-.16,p.z-.10]};
  k.grab('R',{at:W,f:[.35,-.90,-.25],n:[-.75,-.15,.6],curl:.35,w:[[180.18,0],[180.50,1]]});ada.contact('L',{ref:'palm',shape:'open',lean:false,at:chest(k,-.06,-.16,-.13),f:[-.8,.3,.2],n:[0,0,-1],w:[[180.20,0],[180.50,1]]});
  ada.contact('R',{ref:'palm',shape:'open',lean:false,at:chest(k,-.05,-.10,.125),f:[-.75,.35,-.35],n:[-.35,.0,.94],w:[[180.12,0],[180.42,1]]});
  ada.emotion('afraid',1.1).emotion('determined',1.0,{t:180.75,blend:.4}).look(()=>eyesOf(k)).look([.1,.9,.2],{t:180.62,blend:.2}).look(()=>eyesOf(k),{t:181.10,blend:.3});ada.face_('squint',[[180.4,0],[180.6,.5],[181,.15]]).face_('stretch',[[180.4,0],[180.6,.45],[180.95,.1],[182,0]]).lungs([[179.9,1],[180.5,1],[180.75,.1,'out'],[181.2,.9],[181.7,.2]]);
  vic.lift=.35;vic.place(...STOOL,-.75).pose('sit').pose('startle',{t:180.08,blend:.1}).pose('crouch',{t:180.9,blend:.4}).look([0,1.6,1.8]).look([.1,.7,1.7],{t:180.3,blend:.2})},
 camera:rig([{t:179.9,pos:[.02,1.02,-.62],target:[.05,1.18,1.60],fov:44},{t:180.08,pos:[.02,1.0,-.62],target:[.05,1.14,1.60],fov:44},{t:180.66,pos:[.02,.80,-.55],target:[.10,1.00,1.60],fov:38,ease:'s'},{t:181.93,pos:[.04,.78,-.30],target:[.14,1.06,1.60],fov:31}],{hand:.18,shakes:[{t:180.12,a:.7},{t:180.52,a:.4}]}),post:{shadow:[0,1,1.4,2.8]}},
/* 04 "You stay in bed." He tries; one small hand is enough */
{id:'s05_04',beats:['s05b02'],t0:181.931,t1:184.45,...SICK,relight:WARM(-8,2.4),
 async setup(c){lamp(c,[.75,1.25,.45],0.75);const k=await actor(c,'knight_indoor_beard'),ada=await actor(c,'ada_indoor');k.wear(0.5);pillow(c);furs(c,t=>mix(.35,1,sm(181.8,182.25,t)));
  inBed(k,{nod:.20,raise:.40}).pose('lieBack',{h:H,raise:.95,t:182.22,blend:.45}).pose('lieBack',{h:H,raise:.42,t:182.80,blend:.75});k.look([1.0,1.2,1.4]).look(()=>eyesOf(ada),{t:182.95,blend:.3}).look([1.20,.88,-.55],{t:184.0,blend:.3}).emotion('angry',.45).emotion('worried',.8,{t:182.9,blend:.4});k.key('hd',[[182.1,[0,0,0]],[182.5,[.18,0,0]],[183.2,[0,0,0]]]);k.lungs([[182,.2],[182.4,1],[183.1,0],[183.7,.6],[184.4,0]]);
  k.grab('L',{at:t=>[1.66,.56+.05*bump(t,182.5,.2,.4),-.50],f:[.1,-.1,1],n:[0,-1,0],curl:.25,w:[[0,1]]});
  ada.place(.77,-.44,1.45);ada.key('sp',[[0,[.42,0,0]],[182.2,[.40,0,0]],[182.75,[.30,0,0]],[183.3,[.34,0,0]],[185,[.32,0,0]]]);const CH=t=>[1.17,mix(mix(.86,.825,sm(182.4,182.6,t)),.775,sm(182.85,183.4,t))+.035*bump(t,182.72,.18,.3),-.545];
  ada.contact('R',{ref:'palm',shape:'drape',lean:false,at:chest(k,-.045,.03,.172),f:[.72,.10,-.68],n:t=>{const q=k.B.spine_03.getWorldQuaternion(new T.Quaternion());return arr3(V(0,0,-1).applyQuaternion(q))},w:[[182.14,0],[182.50,1]]});ada.grab('L',{at:t=>[mix(1.0,1.02,sm(182.2,182.6,t)),.70,mix(-.62,-.70,sm(182.2,182.6,t))],f:[.95,-.2,0],n:[0,-1,0],curl:t=>mix(.7,.35,sm(182.3,182.6,t)),w:[[0,1]]});
  ada.look([1.1,.75,-.4]).look(()=>eyesOf(k),{t:182.25,blend:.25}).look([1.18,.86,-.5],{t:184.12,blend:.3}).emotion('determined',.9).emotion('worried',.35,{t:184.1,blend:.4});c.speak(ada,'s05b02',{accents:1})},
 camera:rig([{t:181.93,pos:[.98,1.02,.86],target:[1.06,.93,-.52],fov:31,aperture:.25},{t:182.75,pos:[.98,1.05,.86],target:[1.02,.97,-.55],fov:32},{t:183.6,pos:[.96,1.10,.96],target:[.98,1.02,-.62],fov:33},{t:184.45,pos:[.96,1.10,.94],target:[.98,1.02,-.62],fov:32}],{hand:.14}),post:{shadow:[1,.8,-.5,2],focus:[1.1,.95,-.6]}},
/* 05 "I can chop the wood." They both notice whose hand is holding whom */
{id:'s05_05',beats:['s05b02'],t0:184.45,t1:186.224,...SICK,relight:WARM(72,2.6,10),catch:.8,
 async setup(c){lamp(c,[1.55,1.25,-.15],1.0);const k=await actor(c,'knight_indoor_beard'),ada=await actor(c,'ada_indoor');k.wear(0.5);pillow(c);furs(c);inBed(k,{raise:.42});ada.place(.77,-.44,1.45).key('sp',[[0,[.32,0,0]],[184.9,[.26,0,0]],[186.2,[.24,0,0]]]);
  ada.contact('R',{ref:'palm',shape:'drape',lean:false,at:chest(k,-.045,.03,.172),f:[.72,.10,-.68],n:()=>arr3(V(0,0,-1).applyQuaternion(k.B.spine_03.getWorldQuaternion(new T.Quaternion())))});ada.grab('L',{at:[1.02,.70,-.70],f:[.95,-.2,0],n:[0,-1,0],curl:.35,w:[[0,1]]});
  ada.look([1.18,.86,-.5]).look(()=>eyesOf(k),{t:184.5,blend:.22}).look([1.17,.84,-.5],{t:185.60,blend:.28,blink:false}).emotion('determined',.8).emotion('surprised',.35,{t:185.7,blend:.25}).emotion('worried',.4,{t:186.0,blend:.3});c.speak(ada,'s05b02',{accents:1});ada.lungs([[184.4,.9],[185.4,.1],[185.8,.7],[186.3,.6]]);
  k.look(()=>eyesOf(ada)).look([1.17,.84,-.5],{t:185.5,blend:.25});k.emotion('worried',.6)},
 camera:rig([{t:184.4,pos:[1.66,1.00,-.40],target:[.72,1.075,-.50],fov:36,focus:t=>[.75,1.14,-.45]},{t:186.2,pos:[1.62,1.00,-.40],target:[.74,1.065,-.50],fov:34}],{hand:.14}),post:{shadow:[1,.8,-.5,2],aperture:.3}},
/* 06 fever, and nothing in the pot: she files, back turned, and thinks louder than she files */
{id:'s05_06',beats:['s05b03'],t0:186.224,t1:189.5,...SICK,relight:WARM(-140,.8,16),
 async setup(c){lamp(c,[-1.0,.9,-.9],0.12);const k=await actor(c,'knight_indoor_beard'),ada=await actor(c,'ada_indoor');k.wear(0.7);pillow(c);furs(c);inBed(k,{raise:.40});k.eyes(.45).eyes(.2,{t:188.3}).emotion('sad',.6).shiver(.5);k.look([.6,1.5,.6]).look(()=>eyesOf(ada),{t:188.5,blend:.5}).cough(187.45,.8);k.key('hd',[[0,[0,0,.12]]]);
  ada.place(-.36,.02,-2.30).pose('idle',{on:'sitGround'});const sw=c.prop('saw');sw.position.set(-.30,.335,-.36);sw.rotation.set(.04,-1.05,.55,'YXZ');sw.updateMatrixWorld(true);const pt=u=>V(-.004,.055,.12+.42*u).applyMatrix4(sw.matrixWorld);
  const go=t=>t<188.35,st=t=>{const q=Math.min(t,188.35)*2.1;return .5-.5*Math.cos(q*PI*2)},ad=t=>{const p=pt(.35+.20*st(t));const l=.10*sm(188.35,188.7,t);return[p.x+.0,p.y+.045-l*.4+l*.3,p.z+.02]};
  const F=c.prop('file',null);ada.hold('R',F,{pos:[0,0,.012],rot:[-1.45,0,0]});ada.grab('R',{at:ad,f:[-.55,-.35,-.75],n:[.35,-.85,.2],curl:.78,thumb:.6,w:[[0,1]]}).grab('L',{at:()=>{const p=pt(.02);return[p.x,p.y-.02,p.z]},f:[.2,-.4,-.9],n:[-.2,-.9,.3],curl:.55,w:[[0,1]]});
  ada.look([-.55,.32,-.45]).look([-.95,.70,-1.5],{t:188.45,blend:.35}).emotion('determined',.45).emotion('worried',.7,{t:188.45,blend:.4});ada.key('sp',[[0,[.16,0,0]],[188.4,[.16,0,0]],[188.9,[.04,0,0]]]).lungs([[188.4,0],[188.95,.9],[189.6,.4]])},
 camera:rig([{t:186.2,pos:[-1.22,.66,-.92],target:[.16,.66,-.17],fov:46,focus:t=>[-.45,.62,-.15]},{t:189.5,pos:[-1.16,.66,-.88],target:[.10,.66,-.15],fov:42}],{hand:.12}),post:{shadow:[0,.8,-.4,2.6],aperture:.18}},
/* 07 one rifle: the lens goes from the rifle to the man, the man goes from the rifle to the woman, and reaches for his diary */
{id:'s05_07',ok:['JUMP','HAND'],beats:['s05b03'],t0:189.5,t1:192.746,...SICK,relight:WARM(-20,1.6),step:24,
 async setup(c){lamp(c,[.9,1.3,.5],0.8);const k=await actor(c,'knight_indoor_beard'),ada=await actor(c,'ada_indoor');k.wear(0.7);pillow(c);furs(c);inBed(k,{nod:.22,raise:.66});
  k.look([1.5,1.15,.8]).look(()=>eyesOf(ada),{t:191.15,blend:.4}).look([1.30,.80,-.32],{t:191.95,blend:.35}).emotion('worried',.55).emotion('thinking',.7,{t:190.9}).emotion('determined',.6,{t:191.7,blend:.4});k.face_('squint',[[190.9,0],[191.3,.45],[192.2,.2]]);
  const d=c.prop('diary');c.hide(c.set.pm.diary);const D0=V(.86,.50,-1.02),D1=V(1.22,.80,-.34),e=t=>EASE.s(cl((t-191.72)/.75));c.before(t=>{const u=e(t);d.position.lerpVectors(D0,D1,u);d.position.y+=.10*Math.sin(PI*u);d.rotation.set(mix(PI/2,.75,u),.3*(1-u),0,'YXZ')});
  k.grab('R',{at:t=>{const v=sm(191.25,191.68,t);const p=d.position;return[mix(1.02,p.x+.04,v),mix(.62,p.y+.035,v),mix(-.35,p.z+.01,v)]},f:[-.35,-.15,-.55],n:[.1,-.9,-.2],curl:t=>mix(.2,.62,sm(191.6,191.75,t)),w:[[190.9,0],[191.2,1]]});
  ada.place(-.36,.02,-2.30).pose('idle',{on:'sitGround'});const sw=c.prop('saw');sw.position.set(-.30,.335,-.36);sw.rotation.set(.04,-1.05,.55,'YXZ');ada.look([-.55,.32,-.45]).key('sp',[[0,[.16,0,0]]]);const F=c.prop('file',null);ada.hold('R',F,{pos:[0,0,.012],rot:[-1.45,0,0]});ada.grab('R',{at:t=>[-.52+.05*Math.sin(t*13),.42,-.24-.05*Math.sin(t*13)],f:[-.55,-.35,-.75],n:[.35,-.85,.2],curl:.78,thumb:.6,w:[[0,1]]}).grab('L',{at:[-.36,.36,-.33],f:[.2,-.4,-.9],n:[-.2,-.9,.3],curl:.55,w:[[0,1]]})},
 camera:rig([{t:189.5,pos:[1.16,1.24,1.98],target:[1.60,1.16,.72],fov:34,focus:1.12,aperture:.5},{t:190.45,pos:[1.16,1.24,1.98],target:[1.57,1.15,.72],fov:33.5,focus:1.12},{t:191.05,pos:[1.14,1.22,1.96],target:[.98,1.02,-.3],fov:36,focus:2.95},{t:192.75,pos:[1.10,1.18,1.78],target:[.96,.97,-.5],fov:31,focus:2.75}],{hand:.08}),post:{shadow:[.8,.9,0,3]}},
/* 08 weak, but sure of himself: he mutters it as he writes */
{id:'s05_08',beats:['s05b04'],t0:192.746,t1:196.8,...SICK,relight:WARM(-30,2.2,14),catch:.7,
 async setup(c){lamp(c,[.75,1.25,.25],0.6);const k=await actor(c,'knight_weak');pillow(c);furs(c);inBed(k,{pose:'lieKnees',raise:.62});writing(c,k,[1.33,.80,-.27]);k.look([1.32,.98,-.05]).look([.35,1.25,1.5],{t:194.35,blend:.35}).look([1.32,.98,-.05],{t:195.3,blend:.35}).emotion('determined',.65).emotion('thinking',.6,{t:194.3}).emotion('determined',.8,{t:195.4});c.speak(k,'s05b04',{accents:.5,mouth:.6});k.face_('squint',[[194.3,0],[194.6,.35],[195.4,.05]]).lungs([[192.7,.6],[193.1,.8],[195.1,.1],[195.4,.7],[196.8,.2]])},
 camera:rig([{t:192.7,pos:[.78,1.24,.50],target:[1.29,.985,-.66],fov:28},{t:196.8,pos:[.80,1.24,.42],target:[1.29,.99,-.68],fov:26}],{hand:.10}),post:{shadow:[1.3,.8,-.5,1.8],aperture:.25},
 text:[{kind:'label',text:"Knight's diary, February 10, 1923",t0:193.2,t1:196.4,x:.062,y:.90,size:46}]},
/* 09 the sentence itself, sliding down the page with his strength */
{id:'s05_09',ok:['OUT','MUTE'],beats:['s05b04'],t0:196.8,t1:198.75,...SICK,relight:WARM(175,3.4,45),
 async setup(c){lamp(c,[1.05,1.35,-.55],0.45,[1,.72,.48]);const k=await actor(c,'knight_weak');furs(c);inBed(k,{pose:'lieKnees',raise:.62});writing(c,k,NB)},
 camera:rig([{t:196.8,pos:[1.32,1.275,-.50],target:[1.312,.89,-.335],fov:31},{t:198.75,pos:[1.316,1.26,-.50],target:[1.308,.885,-.342],fov:28}],{hand:.10}),post:{shadow:[1.3,.8,-.4,1],aperture:0}},
/* 10 behind his back the easily excited woman ties her hood and takes the only weapon she is allowed */
{id:'s05_10',ok:['MUTE'],cast:['ada_island'],beats:['s05b04'],t0:198.75,t1:200.938,...SICK,relight:WARM(160,1.8,16),
 async setup(c){lamp(c,[-.3,1.35,.9],0.7);const k=await actor(c,'knight_weak'),ada=await actor(c,'ada_island');pillow(c);furs(c);inBed(k,{pose:'lieKnees',raise:.62});writing(c,k,[1.33,.80,-.27]);k.look([1.32,.86,-.36]);
  ada.place(-1.16,1.92,-1.35);ada.pose('smoothHair').pose('idle',{t:199.25,blend:.35}).key('hd',[[198.7,[.15,0,0]],[199.3,[.02,0,0]]]);
  c.hide(c.set.pm.knife,c.set.pm.stool);c.touch(c.set.T_.parts.coat4).position.z-=.62;const kn=c.prop('snow_knife');const K0=V(-1.735,1.13,2.05),G=t=>{const u=sm(200.17,200.55,t);return V(mix(-1.70,-1.28,u),mix(1.13,.92,u)+.05*Math.sin(PI*u),mix(2.05,1.66,u))};kn.position.set(K0.x,K0.y,K0.z);kn.rotation.set(PI,PI/2,0,'YXZ');c.after(t=>{if(t<200.17)return;const p=ada.sock.R.getWorldPosition(V()),u=sm(200.17,200.5,t);kn.position.copy(p);kn.rotation.set(mix(PI,PI-.55,u),mix(PI/2,.6,u),0,'YXZ')});ada.shape('R','wrap',{t:200.05,blend:.15});
  ada.grab('R',{at:t=>{const p=G(Math.max(t,200.15));return[p.x+.02,p.y+.0,p.z-.01]},f:[-.75,.1,.6],n:[-.5,0,-.7],curl:t=>mix(.2,.85,sm(200.08,200.17,t)),thumb:.6,w:[[199.6,0],[200.05,1]]});
  ada.look([-1.7,1.13,2.05],{t:199.35,blend:.3}).look(()=>eyesOf(k),{t:200.35,blend:.35}).emotion('neutral',1).emotion('determined',.7,{t:200.3,blend:.3})},
 camera:rig([{t:198.75,pos:[1.40,1.30,-1.98],target:[-.05,1.06,1.1],fov:34,focus:1.05,aperture:.55},{t:199.1,pos:[1.38,1.30,-1.94],target:[-.08,1.06,1.1],fov:33.5,focus:1.05},{t:199.5,pos:[1.36,1.30,-1.92],target:[-.30,1.04,1.1],fov:29,focus:4.5},{t:200.94,pos:[1.32,1.29,-1.84],target:[-.50,1.02,1.2],fov:21,focus:4.4}],{hand:.10}),post:{shadow:[0,1,.6,3.2]}},
/* 11 station one: out, alone, with a knife made for snow */
{id:'s05_11',beats:['s05b05'],t0:200.938,t1:204.3,...SNOW,relight:COLD(10,1.1),
 async setup(c){const ada=await actor(c,'ada_island');ada.hood(true);ada.mittens(true);const kn=knife(c,ada);ada.path([{t:200.5,x:-12.4,z:-1.22,yaw:PI/2},{t:202.75,x:-10.20,z:-1.34,yaw:PI/2}],{stride:.9}).pose('dig',{on:'heels',t:202.8,blend:.55});ada.look([-9.5,.4,-1.4]).look([-9.6,0,-1.4],{t:202.9});
  c.set.setTracks([...c.set.trackList.ada.filter(q=>q.x<-12.4)],0);c.tracks([[ada,'foot']],[]);c.set.D.trap1.visible;c.touch(c.set.D.trap1).position.y=-.03;crumbs(c,[-9.68,0,-1.36],[203.5,203.9]);breath(c,ada,[201.2,202.3,203.4])},
 camera:rig([{t:200.9,pos:[-10.3,.95,3.6],target:[-10.45,.70,-1.4],fov:31},{t:204.3,pos:[-10.0,.90,3.3],target:[-9.95,.58,-1.4],fov:29}],{hand:.10}),post:{shadow:[-10,0,-1.3,3.5]}},
/* 12 station two: closer, darker. Nothing; and is anything behind her? */
{id:'s05_12',beats:['s05b05'],t0:204.3,t1:206.1,...SNOW,relight:{...COLD(10,.9),sunI:1.2,skyGain:.38,grade:{exposure:1.05}},
 async setup(c){const ada=await actor(c,'ada_island');ada.hood(true);ada.mittens(true);const kn=knife(c,ada);ada.place(-5.28,-2.12,PI/2).pose('dig',{on:'heels'}).pose('idle',{on:'heels',t:204.95,blend:.3});c.touch(c.set.D.trap2).position.y=-.03;crumbs(c,[-4.78,0,-2.16],[204.25,204.65]);
  ada.look([-4.7,0,-2.2]).look([-8,1.1,-9],{t:204.98,blend:.32}).look([-9,1.1,4],{t:205.5,blend:.35}).key('sp',[[204.9,[0,0,0]],[205.2,[-.1,.45,0]],[205.6,[-.1,.55,0]],[205.95,[-.06,-.35,0]],[206.2,[-.06,-.4,0]]]).emotion('worried',.8).emotion('afraid',.5,{t:205.1});ada.lungs([[204.9,.2],[205.15,1],[206.2,.9]]);breath(c,ada,[204.5,205.4])},
 camera:rig([{t:204.3,pos:[-4.9,.80,1.35],target:[-5.05,.55,-2.15],fov:30},{t:206.1,pos:[-4.9,.80,1.25],target:[-5.05,.56,-2.15],fov:29}],{hand:.12}),post:{shadow:[-5,0,-2.1,2.6]}},
/* 13 station three: her face now. She lifts it out of the hole: jaws, chain, nothing */
{id:'s05_13',beats:['s05b05'],t0:206.1,t1:207.93,...SNOW,relight:{...COLD(33,2.6),sunI:.9,skyGain:.32,grade:{exposure:1.05}},catch:.7,
 async setup(c){const ada=await actor(c,'ada_island');ada.hood(true);ada.mittens(true);ada.place(-5.28,-2.12,PI/2-.25).pose('idle',{on:'heels'});c.hide(c.set.D.trap2);const tr=c.prop('trap');tr.userData.setOpen(1);const Y=t=>curve([[206.1,.10],[206.65,.30,'s'],[207.35,.29],[207.75,.10,'in'],[208,.09]],t);
  c.before(t=>{const y=Y(t);tr.position.set(-4.93+.01*Math.sin(t*5),y,-2.02);tr.rotation.set(.25,.5+.12*Math.sin(t*3.1),-.55*sm(206.1,206.6,t)+.4*sm(207.4,207.8,t),'YXZ')});
  ada.grab('R',{at:t=>[-5.03,Y(t)+.02,-1.99],f:[.9,-.1,-.25],n:[-.1,-.6,-.8],curl:.8,thumb:.6,w:[[0,1],[207.72,1],[208.1,.6]]}).grab('L',{at:t=>[-5.0,Y(t)+.0,-2.17],f:[.95,-.1,.15],n:[0,-.8,.6],curl:.7,w:[[0,1],[207.72,1],[208.1,.6]]});
  ada.look([-4.85,.3,-2.05]).emotion('worried',.5).emotion('sad',.75,{t:206.85,blend:.5}).look([-4.6,.05,-1.8],{t:207.45,blend:.4});ada.lungs([[206.1,.7],[206.9,.9],[207.6,0]]).key('hd',[[207.3,[0,0,0]],[207.7,[.12,0,.04]],[208,[.12,0,.04]]]);breath(c,ada,[206.2,207.2],1.3);crumbs(c,[-4.9,.12,-2.05],[206.2,206.5],16)},
 camera:rig([{t:206.1,pos:[-4.12,.52,-.62],target:[-5.05,.53,-2.05],fov:32},{t:207.93,pos:[-4.2,.52,-.70],target:[-5.08,.55,-2.05],fov:29}],{hand:.12}),post:{shadow:[-5,0,-2.1,1.6],aperture:.2}},
/* 14 enough for today: she stands with her back to the trap, the breath goes out, she is about to leave. Then something stays in the corner of her eye.
   Eyes, head (tilted, as over a seam), shoulders; nothing below the coat moves */
{id:'s05_14',beats:['s05b06'],t0:207.93,t1:211.35,...SNOW,relight:COLD(-155,1.1),catch:.8,
 async setup(c){buried(c);const ada=await actor(c,'ada_island');knife(c,ada);ada.mittens(true);ada.place(.20,.86,1.30);
  ada.look([6,.9,1.4]).look([.10,.0,.0],{t:209.42,blend:.45}).look([-.38,.0,.10],{t:210.25,blend:.5}).look([.05,0,0],{t:210.9,blend:.35}).emotion('sad',.5).emotion('thinking',.9,{t:209.6,blend:.4}).emotion('surprised',.3,{t:210.6,blend:.4});
  ada.key('sp',[[207.9,[.05,-.10,0]],[208.6,[.10,-.16,0]],[209.35,[.08,-.16,0]],[210.0,[.10,.45,0]],[210.6,[.14,.62,0]],[211.3,[.34,.72,0]]]).key('hd',[[209.75,[0,0,0]],[210.15,[.02,0,.20],'a'],[211.4,[.02,0,.16]]]).key('hip',[[207.9,[.02,0,0]],[208.7,[-.015,-.01,0]],[209.8,[.0,0,0]],[210.9,[0,0,0]],[211.4,[0,-.07,-.03]]]);
  ada.lungs([[207.9,.9],[208.7,.0],[209.45,.1],[209.8,.8],[211.3,.5]]).key('sh',[[207.9,[.05,.05]],[208.7,[-.06,-.06]],[209.8,[.02,.02]],[211.3,[0,0]]]);breath(c,ada,[208.2,210.1,211.0],.8)},
 camera:rig([{t:207.9,pos:[-1.15,.50,-1.75],target:[.10,.54,.62],fov:37,focus:t=>[.2,.9,.8],aperture:.08},{t:211.35,pos:[-.92,.54,-1.55],target:[.10,.54,.60],fov:34}],{hand:.12}),post:{shadow:[.1,0,.6,2.6]}},
/* 15 the finger reads it like a pattern: round... */
{id:'s05_15',beats:['s05b06'],t0:211.35,t1:214.3,...SNOW,relight:COLD(-165,1.5),step:24,
 async setup(c){buried(c);gloves(c,.30,.70);const ada=await actor(c,'ada_island');ada.place(-.03,.66,PI).pose('idle',{on:'heels'}).key('sp',[[0,[.20,-.05,0]],[211.4,[.20,-.05,0]],[213.2,[.18,.10,0]],[215,[.20,.05,0]]]);
  // along the near half of the ring, right to left as she sees it, then up to the middle
  const A=t=>curve([[211.2,-.35],[211.75,-.25],[213.15,PI+.3,'s'],[214.6,PI+.35]],t),R=t=>mix(.33,.06,sm(213.35,214.0,t));
  ada.contact('R',{ref:'index',shape:'poke',at:t=>{const a=A(t),r=R(t);return[Math.cos(a)*r,.010+.012*(1-sm(211.3,211.6,t)),Math.sin(a)*r]},f:[-.05,-.62,-.78],n:[.05,-.78,.62]});ada.grab('L',{at:[.20,.14,.56],f:[-.1,-.2,-.95],n:[0,-1,.1],curl:.2,w:[[0,1]]});
  ada.look(t=>{const a=A(t),r=R(t);return[Math.cos(a)*r,0,Math.sin(a)*r]});ada.emotion('thinking',.8);breath(c,ada,[212.2,213.7])},
 camera:rig([{t:211.35,pos:[-.50,.80,-1.62],target:[.02,.25,.26],fov:37},{t:214.3,pos:[-.40,.76,-1.48],target:[.02,.25,.24],fov:34}],{hand:.10}),post:{shadow:[0,0,.2,1.8]}},
/* 16 the fox was here: she sees it walk */
{id:'s05_16',beats:['s05b06'],t0:214.3,t1:216.25,...SNOW,relight:COLD(-150,1.6),catch:.8,
 async setup(c){buried(c);gloves(c,.30,.70);const ada=await actor(c,'ada_island');ada.place(...K3,PI).pose('idle',{on:'heels'}).key('sp',[[0,[.50,0,0]],[214.4,[.50,0,0]],[215.5,[.20,0,0]],[217,[.18,0,0]]]);ada.grab('R',{at:t=>[.03,.13+.06*sm(214.6,215.4,t),.26+.05*sm(214.6,215.4,t)],f:[-.08,-.78,-.62],n:[.1,-.62,.78],curl:.82,index:.05,thumb:.6,w:[[0,1]]});
  ada.look([.03,0,.05]).look([.9,.05,-1.0],{t:214.55,blend:.35}).look([.0,.0,-.02],{t:215.15,blend:.55,blink:false}).look([-.9,.0,.6],{t:215.85,blend:.4,blink:false}).emotion('thinking',.8).emotion('surprised',.55,{t:215.25,blend:.4});ada.key('hd',[[214.4,[0,0,-.14]],[215.3,[0,0,.08]],[216.3,[0,0,.05]]]).lungs([[214.3,.1],[214.9,.8],[215.8,.75],[216.3,.4]]);breath(c,ada,[214.4,215.9])},
 camera:rig([{t:214.3,pos:[-.66,.44,-.66],target:[-.05,.60,.62],fov:27},{t:216.25,pos:[-.58,.45,-.54],target:[-.05,.62,.62],fov:22}],{hand:.12}),post:{shadow:[0,.4,.5,1.6],aperture:.25}},
/* 17 what happened: the fox above, the trap below, a hand of hard snow between them */
{id:'s05_17',beats:['s05b06'],t0:216.25,t1:218.305,...SNOW,relight:{...COLD(5,1.4),fall:{v:[.6,-.5,.2],size:.007,str:.004,n:1400,a:.7}},step:24,pose:24,ok:['OUT'],
 async setup(c){const f=await c.actor('fox');const S=c.set;c.before(()=>S.setTrap(false));f.path([{t:215.0,x:1.45,z:0,yaw:-PI/2},{t:219.4,x:-1.35,z:0,yaw:-PI/2}],{gait:'walk'});f.pose('sniff').pose('stand',{t:216.95,blend:.35}).look([-3,.35,.2],{t:217.35,blend:.4}).earYaw(.4,{t:216.9}).earYaw(-.3,{t:217.7});c.tracks([[f,'paw']],[]);for(const o of c.set.D.stakes)c.hide(o);c.hide(c.set.D.sack);
  // the cut face of the snow: wind crust, packed layers, and a pocket with the trap in it
  const cv=document.createElement('canvas');cv.width=2048;cv.height=640;const g=cv.getContext('2d'),G_=g.createLinearGradient(0,0,0,640);G_.addColorStop(0,'#c9dcf4');G_.addColorStop(.045,'#b3cdee');G_.addColorStop(.06,'#7fa3d2');G_.addColorStop(.34,'#5d84b8');G_.addColorStop(1,'#22406d');g.fillStyle=G_;g.fillRect(0,0,2048,640);
  for(let i=0;i<13;i++){const y=30+i*i*3.4+i*9;g.beginPath();g.moveTo(0,y);for(let x=0;x<=2048;x+=32)g.lineTo(x,y+7*n1(i+3,x*.004)+3*n1(i+9,x*.02));g.strokeStyle=`rgba(${i%2?'225,238,255':'30,58,104'},${.16-.006*i})`;g.lineWidth=2+3*h1(i);g.stroke()}
  for(let i=0;i<5200;i++){const x=2048*h1(i*1.7),y=640*h1(i*2.3+4),r=.6+2.2*h1(i*3.1)**2;g.fillStyle=`rgba(${h1(i)>.5?'235,244,255':'24,48,92'},${.05+.16*h1(i*5.7)})`;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
  const sh=g.createRadialGradient(1024,170,10,1024,170,250);sh.addColorStop(0,'rgba(12,26,58,.62)');sh.addColorStop(.6,'rgba(12,26,58,.32)');sh.addColorStop(1,'rgba(12,26,58,0)');g.save();g.translate(1024,170);g.scale(1,.34);g.translate(-1024,-170);g.fillStyle=sh;g.fillRect(700,-200,650,740);g.restore();
  const tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;const w=c.add(new T.Mesh(new T.PlaneGeometry(2.4,.75),new T.MeshBasicMaterial({map:tx,fog:false})));w.position.set(0,-.375-.004,.24);w.castShadow=false;
  const tr=c.prop('trap');tr.userData.setOpen(1);tr.position.set(.02,-.145,.30);tr.rotation.y=PI+.02;const b=c.prop('bait');b.position.set(.02,-.095,.30);const l=c.add(new T.PointLight(0xbfd6ff,1.1,1.4,1.4));l.position.set(-.25,.02,.75);
  c.before(t=>{const j=.004*bump(t,217.16,.05,.35);tr.position.y=-.145-j;b.position.y=-.095-j})},
 camera:rig([{t:216.25,pos:[-.02,.085,2.55],target:[-.02,.105,0],fov:16.5,near:2.18},{t:218.3,pos:[-.02,.085,2.55],target:[-.02,.085,0],fov:14.8}],{hand:0}),post:{shadow:[0,.1,0,1.6],grade:{ao:0}}},
/* 18 two knocks of the knuckles: hard as a board. She sits back the way she would from a seam that came out wrong */
{id:'s05_18',beats:['s05b07'],t0:218.305,t1:220.38,...SNOW,relight:COLD(-150,1.6),catch:.85,
 async setup(c){buried(c);gloves(c,.32,.52);const ada=await actor(c,'ada_island');ada.place(...K4,PI).pose('idle',{on:'heels'});const kn=t=>bump(t,218.46,.09,.10)+bump(t,218.75,.09,.10);
  ada.contact('R',{ref:'middle',shape:'fist',at:t=>[-.03,.075-.068*kn(t),.10],f:[.05,-.50,-.86],n:[0,-.86,.50],w:[[0,1],[218.95,1],[219.45,0]]});ada.elbow('R',[-.8,.3,.3],{w:[[218.9,1],[219.4,0]]});
  ada.key('sp',[[0,[.20,0,0]],[218.9,[.20,0,0]],[219.55,[-.04,0,0],'a'],[222,[-.02,0,0]]]);
  ada.look([-.03,0,.08]).look([-.9,.30,-1.0],{t:219.05,blend:.45}).look([.0,.0,-.05],{t:219.95,blend:.35}).emotion('surprised',.45).emotion('thinking',.7,{t:218.9,blend:.3}).emotion('angry',.30,{t:219.7,blend:.25});c.speak(ada,'s05b07',{accents:1,mouth:.75});
  ada.key('hd',[[219.55,[0,0,0]],[219.75,[-.03,.10,0]],[219.95,[0,-.08,0]],[220.15,[0,0,0]]]).lungs([[218.3,.4],[219.0,.0],[219.6,.9],[220.9,.1]]);breath(c,ada,[219.0])},
 camera:rig([{t:218.3,pos:[-.72,.40,-.92],target:[-.05,.34,.30],fov:39},{t:218.90,pos:[-.72,.40,-.92],target:[-.05,.35,.31],fov:39},{t:219.55,pos:[-.62,.54,-.86],target:[-.04,.655,.46],fov:26},{t:220.38,pos:[-.60,.54,-.80],target:[-.04,.66,.46],fov:25}],{hand:.12}),post:{shadow:[0,.4,.4,1.6],aperture:.16}},
/* 19 "...too much." One top shot, everything done by the hands: two sweeps clear the snow, the trap comes out of the hole and goes down ON TOP of it,
   both springs pressed, released (click 222.10), and the bait put straight like a collar */
{id:'s05_19',ok:['OUT','MUTE'],beats:['s05b07'],t0:220.38,t1:222.6,...SNOW,relight:COLD(-170,.9),step:24,pose:24,
 async setup(c){const ada=await actor(c,'ada_island');ada.place(...K4,PI).pose('idle',{on:'heels'}).key('sp',[[0,[.22,0,0]]]);const S=c.set;gloves(c,.34,.46);c.set.setTracks([...foxTracks(),...adaTracks(),{kind:'dig',x:.0,z:.02,yaw:.3,s:1.15,d:.7}],1e9);
  // the lid of hard snow over the trap: carried away by the two sweeps
  const lid=c.add(new T.Mesh((()=>{const g=new T.SphereGeometry(1,64,24),n=g.attributes.position.count,a=new Float32Array(n*4);for(let i=0;i<n;i++)a.set([0,0,.5,1],i*4);const p=g.attributes.position;for(let i=0;i<n;i++){const q=1+.035*n1(3,p.getX(i)*2.2+9)+.03*n1(8,p.getZ(i)*2.4+5);p.setXYZ(i,p.getX(i)*q,p.getY(i),p.getZ(i)*q)}g.setAttribute('color',new T.BufferAttribute(a,4));return g})(),S.near.material));lid.receiveShadow=true;const sw=t=>.55*sm(220.52,220.78,t)+.45*sm(220.86,221.10,t);c.before(t=>{const u=sw(t);lid.visible=u<.98;lid.position.set(.02+.05*u,-.012-.045*u,.02-.03*u);lid.scale.set(.36*(1-.35*u),.044,.25*(1-.35*u))});
  const P0=V(0,0,.02),y=t=>curve([[220.3,-.085],[220.60,-.085],[220.92,-.004],[221.10,-.004],[221.28,.085],[221.47,.006,'in'],[230,.006]],t),open=t=>curve([[221.62,0],[221.98,.92,'s'],[222.10,.92],[222.12,1,'h']],t);
  c.before(t=>{S.setTrap(true,open(t));const a=c.touch(S.D.trap3),b=c.touch(S.D.bait);a.position.set(P0.x,y(t),P0.z);a.rotation.set(.10*bump(t,221.28,.15,.15),.10,0);b.visible=t>221.0;b.position.set(P0.x+.004,y(t)+.040,P0.z);b.rotation.y=1.1-.75*sm(222.24,222.46,t)});
  // sweeps: both hands together, palms down on the crust, out to the sides
  const Q=(sd,t)=>{const a=sm(220.44,220.52,t),q=sm(220.52,220.78,t),bk=sm(220.78,220.86,t),q2=sm(220.86,221.10,t),x=q<1&&bk==0?mix(.03,.25,q):mix(mix(.25,.02,bk),.23,q2),h=.055+.05*Math.sin(PI*bk)+.05*(1-a);return[sd*x,h-.03*Math.max(q*(1-bk),q2),mix(.05,-.03,q2)]};
  for(const[S_,sd]of[['L',-1],['R',1]])ada.contact(S_,{ref:'palm',shape:'flat',at:t=>Q(sd,t),f:[sd*-.25,-.18,-.95],n:[sd*.35,-.93,0],w:[[0,1],[221.06,1],[221.16,0]]});
  // one hand on each spring from the lift to the click
  setTrap(ada,{at:t=>[P0.x,y(t),P0.z],dir:[1,0,-.10],half:.165,down:t=>sm(221.55,221.95,t)*(1-sm(222.11,222.22,t)),w:[[221.04,0],[221.14,1],[222.18,1],[222.30,0]]});
  ada.contact('R',{ref:'pinch',shape:'pinch',at:t=>[P0.x+.012+.006*Math.sin((t-222.26)*16),y(t)+.060,P0.z+.012],f:[-.30,-.72,-.62],n:[-.45,-.55,.55],w:[[222.17,0],[222.29,1]]});ada.contact('L',{ref:'palm',shape:'rest',at:[-.17,.055,.13],f:[.25,-.3,-.92],n:[0,-1,0],w:[[222.19,0],[222.33,1]]});
  ada.look([0,0,0]);crumbs(c,[-.10,.02,-.02],[220.56,220.90],34);crumbs(c,[.12,.02,-.02],[220.58,220.92],34);crumbs(c,[0,.0,0],[221.47],14)},
 camera:rig([{t:220.38,pos:[.03,1.02,-.40],target:[.03,.02,.035],fov:36},{t:222.6,pos:[.03,.90,-.36],target:[.02,.02,.035],fov:32}],{hand:.08}),post:{shadow:[0,0,.1,1.1]}},
/* 20 morning: the cat knows first */
{id:'s05_20',beats:['s05b08'],t0:222.6,t1:224.3,...DAWN,relight:{rimI:1.0,rimC:[1,.76,.66],rimD:[20,10]},
 async setup(c){const ada=await actor(c,'ada_island'),vic=await c.actor('vic');ada.place(0,2.50,.10).pose('holdPet');vic.lift=.60;vic.place(.045,2.76,-1.25).pose('held');c.before(t=>c.set.setFlap(.88,.95));vic.look([1,.7,20]).look([-6,.4,60],{t:223.0,blend:.25}).ears(0).earYaw(.7,{t:222.95,blend:.1}).earYaw(0,{t:223.4});ada.look([.2,.75,2.9]).look([2.5,1.0,40],{t:223.25,blend:.35}).look([-5,.9,60],{t:223.75,blend:.35}).emotion('sad',.2).emotion('thinking',.6,{t:223.6});ada.face_('squint',[[223.7,0],[224,.5],[224.4,.5]]);ada.lungs([[222.6,.1],[223.4,.8],[224.4,.7]]).stare(223.85,224.4);breath(c,ada,[222.8,223.9],.6);vic.pose('held')},
 camera:rig([{t:222.6,pos:[-.62,1.06,4.75],target:[.03,1.02,2.5],fov:27},{t:224.3,pos:[-.55,1.07,4.45],target:[.03,1.05,2.5],fov:25}],{hand:.14}),post:{shadow:[0,1,2.5,2.4],aperture:.25}},
/* 21 white on white: the trap has closed, something small and white lies beside it. It does not move; only the wind does */
{id:'s05_21',beats:['s05b08'],t0:224.3,t1:225.85,...SNOW,state:'morning',ok:['OUT'],
 async setup(c){const f=await c.actor('fox');const S=c.set;c.before(()=>S.setCaught());c.hide(S.D.sack);const a=S.anchors.fox_caught;f.place(a[0],a[2],a[3]).pose('sleep').eyes(1);S.setTracks([...foxTracks()],1e9)},
 camera:rig([{t:224.3,pos:[-6.2,1.55,18.5],target:[.30,.30,0],fov:7.2},{t:225.85,pos:[-6.2,1.55,18.5],target:[.28,.22,0],fov:4.7}],{hand:.10}),post:{shadow:[0,0,0,4],grade:{contrast:1.14}}},
/* 22 her whole face opens; she tells the cat */
{id:'s05_22',beats:['s05b08'],t0:225.85,t1:227.95,...DAWN,relight:{rimI:1.1,rimC:[1,.76,.66],rimD:[20,10]},catch:1,
 async setup(c){const ada=await actor(c,'ada_island'),vic=await c.actor('vic');ada.place(0,2.50,.10).pose('holdPet');vic.lift=.60;vic.place(.045,2.76,-1.25).pose('held');c.before(t=>c.set.setFlap(.88,.95));vic.look([-6,.4,60]).look(()=>eyesOf(ada),{t:226.9,blend:.3}).jaw(0).jaw(.35,{t:227.02,blend:.08}).jaw(0,{t:227.35});ada.look([-5,.9,60]).look(()=>eyesOf(vic),{t:227.05,blend:.35,blink:false}).look([-5,.9,60],{t:227.5,blend:.3,blink:false}).stare(225.8,226.7);
  ada.emotion('thinking',.6).emotion('surprised',.7,{t:225.95,blend:.3}).emotion('happy',1.45,{t:226.25,blend:.7});ada.face_('smile',[[226.2,0],[226.7,.28],[228,.2]]).face_('jaw',[[225.95,0],[226.2,.22],[226.6,.06],[228,.06]]);ada.lungs([[225.8,.2],[226.35,1],[227.2,.4],[227.9,.6]]).key('sh',[[226.2,[0,0]],[226.5,[.12,.12]],[227.2,[.02,.02]]]);ada.key('sp',[[226,[0,0,0]],[226.5,[-.05,0,0]],[227.3,[.03,0,.02]]]);breath(c,ada,[226.55,227.6],.55)},
 camera:rig([{t:225.85,pos:[-.42,1.12,3.95],target:[.0,1.12,2.55],fov:24},{t:227.95,pos:[-.38,1.12,3.80],target:[.01,1.11,2.55],fov:23}],{hand:.14}),post:{shadow:[0,1,2.5,2],aperture:.35}},
/* 23 her share, and the cat's */
{id:'s05_23',beats:['s05b08'],t0:227.95,t1:229.3,...SICK,relight:WARM(45,2.8,14),
 async setup(c){lamp(c,[.45,.8,.35],0.32);const ada=await actor(c,'ada_indoor'),vic=await c.actor('vic');ada.place(-.62,-.42,1.15).pose('idle',{on:'sitGround'});const bw=c.prop('bowl');bw.position.set(-.33,.40,-.30);bw.scale.setScalar(.9);
  ada.grab('L',{at:[-.37,.375,-.355],f:[.7,-.05,.5],n:[-.1,.95,.2],curl:.3,w:[[0,1]]}).grab('R',{at:t=>{const u=curve([[227.8,1],[228.35,1],[228.8,0],[229.3,0]],t),m=ada.at('mouth');return[mix(-.19,m.x+.075,u),mix(.34,m.y-.06,u),mix(-.52,m.z-.045,u)]},f:t=>[mix(.9,-.4,sm(228.8,228.35,t)),.2,.1],n:[-.2,-.5,.4],curl:.62,thumb:.6,w:[[0,1]]});
  const sc=c.prop('fur_scrap');sc.visible=false;const bit=c.add(new T.Mesh(new T.IcosahedronGeometry(.013,1),new T.MeshStandardMaterial({color:0x5b3320,roughness:.8})));c.after(t=>{const p=ada.sock.Rp.getWorldPosition(V());bit.position.copy(p);bit.visible=t>228.5||t<228.15});
  ada.look([-.3,.4,-.3]).look(()=>eyesOf(vic),{t:228.45,blend:.3}).emotion('relieved',.8).emotion('happy',.7,{t:228.5});ada.face_('jaw',[[227.9,.05],[228.1,.25],[228.25,.05],[228.4,.18],[228.55,.04],[228.7,.15],[228.9,0]]);
  vic.place(.06,-.62,-1.1).pose('sit').look(()=>{const p=ada.sock.Rp.getWorldPosition(V());return[p.x,p.y,p.z]}).jaw(0).jaw(.4,{t:228.95,blend:.1}).jaw(.1,{t:229.1,blend:.1})},
 camera:rig([{t:227.95,pos:[.62,.62,.62],target:[-.38,.52,-.42],fov:27},{t:229.3,pos:[.58,.60,.56],target:[-.34,.50,-.44],fov:25}],{hand:.12}),post:{shadow:[-.3,.4,-.4,1.8],aperture:.2}},
/* 24 the rest for him: the nose says no, the mouth says yes, the hands take the bowl */
{id:'s05_24',beats:['s05b08'],t0:229.3,t1:231.897,...SICK,relight:WARM(0,2.6),catch:.8,
 async setup(c){lamp(c,[.75,1.3,.3],0.75);const k=await actor(c,'knight_weak'),ada=await actor(c,'ada_indoor');pillow(c);furs(c);inBed(k,{nod:.24,raise:.62});ada.place(.76,-.66,1.30).key('sp',[[0,[.26,0,0]],[230.9,[.24,0,0]],[231.3,[.08,0,0]]]);const bw=c.prop('bowl');
  const m0=[1.24,.965,-.60],B_=t=>{const u=curve([[229.2,.0],[229.55,1],[229.9,.75],[230.35,1.18],[230.72,1.05],[231.0,1.32,'a'],[232,1.28]],t),k_=sm(230.78,231.0,t);return[mix(.98,m0[0],Math.min(u,1))+.05*k_,mix(.86,m0[1],Math.min(u,1))+.055*Math.max(0,u-1)/.3*.9,mix(-.50,m0[2],Math.min(u,1))-.05*Math.max(0,u-1)/.3]};
  c.before(t=>{const p=B_(t);bw.position.set(...p);bw.rotation.set(-.55*sm(230.2,230.4,t)*(1-sm(230.6,230.75,t))-.75*sm(230.95,231.1,t),0,0);bw.updateMatrixWorld(true)});const pm=c.add(plume(12,{size:.03,grow:.12,rise:.22,life:1.3,wind:[.02,0,.02],spread:.04,a:.2,seed:4}));c.after(t=>{pm.position.set(...B_(t));pm.set(t,[.9,.7,.5],.07)});
  // hers from her side, his from his: for a moment four hands hold it, then hers let go
  ada.contact('R',{ref:'palm',shape:'bowl',lean:false,at:t=>{const p=B_(t);return[p[0]-.052,p[1]-.030,p[2]+.045]},f:[.85,.05,-.10],n:[.62,.75,-.25],w:[[0,1],[230.98,1],[231.35,0]]});ada.contact('L',{ref:'palm',shape:'bowl',lean:false,at:t=>{const p=B_(t);return[p[0]-.058,p[1]-.026,p[2]-.035]},f:[.85,.05,.20],n:[.62,.75,.25],w:[[0,1],[230.92,1],[231.30,0]]});
  for(const[S,s]of[['L',1],['R',-1]]){k.contact(S,{ref:'palm',shape:'bowl',lean:false,at:t=>{const p=B_(t);return[p[0]+s*.060,p[1]-.022,p[2]-.012]},f:[-s*.30,.35,.85],n:[-s*.82,.55,-.05],w:[[230.42,0],[230.82,1]]});k.elbow(S,[s*.85,-.55,.1],{w:[[230.3,0],[230.8,1]]})}
  k.look([1.24,1.0,-.62]).look(()=>eyesOf(ada),{t:229.95,blend:.25}).look([1.24,1.0,-.6],{t:230.25,blend:.2}).emotion('worried',.6).emotion('worried',.2,{t:229.75}).emotion('surprised',.6,{t:230.55,blend:.25}).emotion('relieved',.8,{t:231.1});k.face_('sneer',[[229.6,0],[229.85,.75],[230.2,.5],[230.5,0]]).face_('squint',[[229.6,0],[229.85,.5],[230.4,.1]]);k.key('hd',[[229.55,[0,0,0]],[229.85,[-.12,.12,0]],[230.3,[0,0,0]],[230.95,[.04,0,0]],[231.15,[-.10,0,0]]]);
  ada.look([1.24,1.0,-.62]).look(()=>eyesOf(k),{t:229.6,blend:.25}).emotion('determined',.5).emotion('happy',.75,{t:231.0,blend:.45});ada.lungs([[229.3,.4],[230.8,.8],[231.6,0]])},
 camera:rig([{t:229.3,pos:[.92,1.08,1.05],target:[.98,1.035,-.68],fov:30},{t:231.9,pos:[.94,1.08,.90],target:[.97,1.05,-.68],fov:28}],{hand:.12}),post:{shadow:[1,.8,-.5,2],aperture:.2}},
];
// core.js clears the tracks with setTracks(null) when a shot closes; the snowfield set does not accept null. Smallest fix, local to this scene.
for(const s of shots)if(s.set=='snowfield'){const f=s.setup;s.setup=async c=>{const S=c.set;if(!S._nullTracks){S._nullTracks=1;const d=S.setTracks;S.setTracks=(l,n)=>d(l||[],n)}return f(c)}}
