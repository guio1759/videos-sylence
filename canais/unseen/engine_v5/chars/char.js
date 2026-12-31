// Character runtime. Everything is a pure function of time: call c.update(t) in any order, from any process.
import * as T from 'three';import{GLTFLoader}from'three/examples/jsm/loaders/GLTFLoader.js';import{makeMaterial,LOOK,furDepth}from'./materials.js';export{LOOK};import{POSES2,pairHug,SHAPE_OF,climbY}from'./poses.js';import*as CT from'./contacts.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),Q=()=>new T.Quaternion(),PI=Math.PI,D2=PI/180;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a||1e-9));return x*x*(3-2*x)},mix=(a,b,u)=>a+(b-a)*u,sin=Math.sin,cos=Math.cos;
const h1=n=>{const s=sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)},n1=(s,t)=>{const i=Math.floor(t),f=t-i,u=f*f*(3-2*f);return(mix(h1(i+s*57.3),h1(i+1+s*57.3),u)-.5)*2};
// pose easing: small anticipation, fast middle, slight overshoot, settle
const act=(u,k=1)=>{if(u<=0)return 0;if(u>=1)return 1;const e=u*u*u*(u*(6*u-15)+10);return e-.055*k*sin(PI*cl(u/.30))*(1-sm(.12,.30,u))+.045*k*sin(PI*cl((u-.62)/.38))*sm(.6,.7,u)};
const eul=(x,y,z)=>Q().setFromEuler(new T.Euler(x,y,z,'YXZ'));
const basis=(a,n)=>{const x=a.clone().normalize(),z=n.clone().addScaledVector(x,-n.dot(x)).normalize(),y=z.clone().cross(x);return Q().setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z))};
const arc=(a,n,a2,n2)=>basis(a2,n2).multiply(basis(a,n).invert());
/* ---------------- pose library ----------------
 hand target hL/hR = [out, up, fwd] from the shoulder in arm lengths (chest space); eL/eR elbow swivel (+ = elbow out);
 wL/wR wrist [flex, twist, side] rad; cL/cR finger curl 0..1; iL/iR index curl override; hip=[x,y,z] metres of a 1.7 m figure; sp = spine bend [fwd,twist,side]; hd = head offset; sh = shoulder raise L,R ; st=[width,fwdL,fwdR,yawL,yawR] stance */
const P0={hL:[.13,-.965,.09],hR:[.13,-.965,.09],eL:.25,eR:.25,wL:[0,0,0],wR:[0,0,0],cL:.30,cR:.30,sL:.12,sR:.12,iL:-1,iR:-1,tL:.30,tR:.30,hip:[0,-.008,0],hipR:[0,0,0],sp:[.02,0,0],hd:[0,0,0],sh:[0,0],shf:[0,0],st:[.105,.0,.0,.16,-.16],kn:.12,br:1,sway:1,locked:0,lg:0,rl:0,ft:[.075,-.80,.02,-.075,-.80,.02],fp:[.35,.35],kn2:[.25,0,1],fo:[0,0,0,0],kpy:0,kpw:0};
export const POSES={
 idle:(t,c)=>{const s=sin(t*.55+c.seed),w=sm(-.5,.5,s)*2-1;return{hip:[w*.022,-.010-.004*Math.abs(w),0],hipR:[0,w*.03,w*.028],sp:[.02,-w*.03,-w*.040],hd:[0,0,w*.02],hL:[.135+.01*w,-.962,.10+.02*n1(c.seed,t*.3)],hR:[.135-.01*w,-.962,.08+.02*n1(c.seed+3,t*.3)],cL:.23,cR:.27,sL:.02,sR:.04,tL:.42,tR:.46,wL:[-.10,.10,0],wR:[-.08,.08,0],st:[.105,.03,-.02,.2,-.24]}},
 alert:()=>({sp:[-.04,0,0],hd:[-.02,0,0],sh:[.10,.10],hL:[.17,-.94,.16],hR:[.17,-.94,.16],cL:.2,cR:.2,hip:[0,-.014,0]}),
 slump:(t,c)=>({sp:[.34,0,.03],hd:[.24,0,.03],sh:[-.05,-.07],shf:[.22,.22],hip:[0,-.03,-.035],hL:[.08,-.95,.22],hR:[.08,-.95,.24],cL:.42,cR:.42,st:[.09,0,.02,.1,-.1],kn:.2}),
 recoil:(t,c,o)=>({sp:[-.22,.20,.05],hd:[-.06,-.14,-.05],sh:[.30,.26],hip:[0,-.055,-.10],hipR:[-.03,.15,0],hL:[.30,-.28,.50],hR:[.22,-.10,.55],eL:.5,eR:.6,wL:[-.75,0,0],wR:[-.95,0,0],cL:.12,cR:.08,sL:1,sR:1,st:[.13,.10,-.20,.15,-.5],kn:.2}),
 point:(t,c,o)=>{const d=c.toShoulder(o.target||[0,1.4,3],o.side||'R',.93),L=o.side=='L';return{[L?'hL':'hR']:d,[L?'eL':'eR']:.35,[L?'cL':'cR']:.95,[L?'iL':'iR']:.02,[L?'tL':'tR']:.7,[L?'wL':'wR']:[.0,-.3,0],sp:[.05,(L?-1:1)*.16+cl(c.bear(o.target||[0,1.4,3]),-.8,.8)*.22,(L?.03:-.03)],sh:L?[.10,-.02]:[-.02,.10],shf:L?[.2,0]:[0,.2],hip:[(L?1:-1)*.02,-.012,.02],hL:L?d:[.20,-.93,.02],hR:L?[.20,-.93,.02]:d}},
 reach:(t,c,o)=>{const L=o.side=='L',d=c.toShoulder(o.target||[.2,1.1,.6],o.side||'R',.97);return{hL:L?d:[.17,-.94,.0],hR:L?[.17,-.94,.0]:d,[L?'eL':'eR']:.45,[L?'cL':'cR']:o.grip??.25,sp:[.16,(L?-1:1)*.14,0],shf:L?[.3,0]:[0,.3],hd:[.06,0,0],hip:[0,-.02,.03]}},
 carry:(t,c)=>({hL:[-.02,-.50,.58],hR:[-.02,-.50,.58],eL:.30,eR:.30,wL:[-.15,.9,0],wR:[-.15,.9,0],cL:.42,cR:.42,sp:[-.10,0,0],hd:[.08,0,0],sh:[.03,.03],hip:[0,-.02,-.02],kn:.2}),
 hold:(t,c,o)=>{const L=o.side=='L',h=o.at||[.0,-.42,.56];return{hL:L?h:[.14,-.96,.08],hR:L?[.14,-.96,.08]:h,[L?'eL':'eR']:.3,[L?'cL':'cR']:.78,[L?'tL':'tR']:.6,[L?'wL':'wR']:o.wrist||[-.1,.2,0]}},
 lantern:(t,c,o)=>({hR:[.32,.12,.70],eR:.25,cR:.95,tR:.8,wR:[-.2,.5,0],sh:[0,.12],shf:[0,.15],hL:[.17,-.94,.02],sp:[-.03,.10,-.03],hd:[.02,0,.02],hip:[0,-.012,0]}),
 crossed:(t,c)=>({hL:[-.40,-.44,.36],hR:[-.44,-.37,.41],eL:.62,eR:.62,wL:[.30,.2,.1],wR:[.35,.2,.1],cL:.40,cR:.45,sp:[-.05,0,.02],hd:[.03,0,0],sh:[.05,.05],shf:[.26,.26],hip:[.022,-.012,0],hipR:[0,0,.03],st:[.12,.05,-.02,.22,-.28]}),
 hips:()=>({hL:[.16,-.50,.02],hR:[.16,-.50,.02],eL:1.25,eR:1.25,wL:[-.6,.9,0],wR:[-.6,.9,0],cL:.35,cR:.35,sp:[-.05,0,0],shf:[-.1,-.1]}),
 chin:(t,c)=>({hR:[-.26,.0,.44],eR:.10,wR:[-.35,.55,0],cR:.80,iR:.45,hL:[-.30,-.46,.36],eL:.3,cL:.4,shf:[.2,.2],sp:[.07,.03,.02],hd:[.07,.05,.05]}),
 plead:()=>({hL:[.10,-.38,.55],hR:[.10,-.36,.58],eL:.2,eR:.2,wL:[-.2,1.4,0],wR:[-.2,1.4,0],cL:.15,cR:.15,sp:[.12,0,0],sh:[.07,.07],hd:[-.02,0,.05],hip:[0,-.02,.02]}),
 sit:(t,c,o)=>({hip:[0,(o.seat??.46)*1-c.hipRest+.085,-.02],abs:1,sp:[.07,0,0],hd:[.02,0,0],hL:[.05,-.60,.50],hR:[.05,-.60,.50],eL:.35,eR:.35,cL:.3,cR:.3,wL:[.1,-.2,0],wR:[.1,-.2,0],st:[.12,.40,.40,.12,-.12],kn:.14,sway:.3,locked:1}),
 write:(t,c,o)=>{const l=(t*.35+c.seed)%1,ln=l<.88?l/.88:1-(l-.88)/.12,s=l<.88?1:0,tb=(o.table??.76);const y=(tb-c.shY(o.seat??.46)+.035)/c.arm;return{hip:[0,(o.seat??.46)-c.hipRest+.085,-.02],abs:1,sp:[.27,-.06,.03],hd:[.20,.06,.06],hR:[-.16+.20*(1-ln)-.0,y+s*.004*sin(t*31),.60+.010*sin(t*23)*s],hL:[.02,y,.58],eR:.55,eL:.6,wR:[-.05+.06*sin(t*23)*s,-.35,.05*sin(t*17)*s],wL:[-.1,-.3,0],cR:.62,iR:.45,tR:.7,cL:.14,shf:[.2,.2],st:[.13,.38,.34,.12,-.12],kn:.14,sway:.2,locked:1}},
 kneel:()=>({hip:[0,-.42,-.02],sp:[.10,0,0],st:[.10,.28,-.30,.05,-.05],hL:[.05,-.72,.42],hR:[.17,-.90,.1]}),
};
Object.assign(POSES,POSES2);export{pairHug,climbY};export*from'./contacts.js';
/* ---------------- emotions: face morph weights + body tint ---------------- */
export const EMO={// weight 1 = small and true, 1.5 = broad
 neutral:{m:{}},
 worried:{m:{browSad:.58,browDown:.12,frown:.13,MM:.10,squint:.12},hd:[.02,0,.04],sh:.05,sp:.02,br:1.2},
 sad:{m:{browSad:.66,frown:.30,lid:.17,squint:.16,MM:.08},hd:[.13,0,.05],sh:-.04,sp:.10,gaze:[0,.12],br:.8},
 afraid:{m:{wide:.80,browUpL:.52,browUpR:.42,browSad:.46,stretch:.16},hd:[-.05,0,-.03],sh:.18,sp:-.05,br:2.1,tremor:.8},
 angry:{m:{browDown:.68,squint:.46,sneer:.26,MM:.30,frown:.16},hd:[.08,0,0],sh:.06,sp:.04,gaze:[0,-.07],br:1.4},
 determined:{m:{browDown:.44,squint:.26,MM:.28,frown:.05},hd:[.02,0,0],sh:0,sp:-.05,br:1.1},
 relieved:{m:{browUpL:.14,browUpR:.20,browSad:.24,smile:.32,lid:.12,squint:.14},hd:[-.04,0,.06],sh:-.08,sp:.03,br:.85},
 thinking:{m:{browUpL:.52,browDown:.16,squint:.14,MM:.22,frown:.08},hd:[-.03,.05,.08],sh:0,sp:.02,gaze:[.28,-.22],br:.9},
 happy:{m:{smile:.50,squint:.32,browUpL:.16,browUpR:.12},hd:[-.03,0,.05],sh:.02,sp:-.04,br:1.1},
 surprised:{m:{wide:.66,browUpL:.75,browUpR:.66,AA:.20},hd:[-.06,0,0],sh:.08,sp:-.05,br:1.35}};
const VIS={A:'AA',AA:'AA',AH:'AA',AO:'OO',E:'EE',EE:'EE',EH:'EE',I:'EE',IH:'EE',O:'OO',OO:'OO',U:'OO',W:'OO',UW:'OO',M:'MM',MM:'MM',B:'MM',P:'MM',F:'FV',V:'FV',FV:'FV',L:'L',T:'L',D:'L',N:'L',TH:'L',S:'EE',Z:'EE',SH:'OO',CH:'OO',R:'OO',K:'EE',G:'EE',X:'',sil:'',_:''};
/* hand shapes, radians. f: index,middle,ring,pinky = [knuckle, middle joint, end joint, spread]; th = [joint1, joint2, joint3, across the palm] ; ref: where the thing is held */
export const SHAPES={
 open:{f:[[.05,.10,.06,.5],[.04,.10,.06,0],[.06,.12,.06,.4],[.10,.14,.08,.7]],th:[.0,.05,.05,-.1]},
 flat:{f:[[.02,.03,.02,.10],[.02,.03,.02,0],[.02,.03,.02,.10],[.03,.04,.03,.15]],th:[.05,.05,.05,.25]},
 rest:{f:[[.22,.38,.18,.12],[.28,.42,.20,0],[.32,.44,.20,.08],[.36,.44,.20,.12]],th:[.18,.20,.15,.25]},
 drape:{f:[[.42,.30,.16,.10],[.46,.32,.16,0],[.48,.34,.18,.06],[.50,.36,.20,.10]],th:[.12,.18,.12,.10]},
 wrap:{f:[[.70,.72,.36,.06],[.76,.76,.38,0],[.80,.78,.38,.04],[.84,.78,.40,.08]],th:[.34,.34,.30,.30]},
 fist:{f:[[1.25,1.50,.85,0],[1.30,1.52,.88,0],[1.32,1.52,.88,0],[1.34,1.50,.88,0]],th:[.50,.62,.62,.62],lock:1},
 pinch:{f:[[.62,.78,.30,.05],[.80,.86,.40,0],[.88,.92,.42,.02],[.94,.92,.42,.05]],th:[.30,.24,.20,.42],ref:'pinch'},
 pencil:{f:[[.62,.74,.18,.02],[.80,.98,.42,0],[1.02,1.18,.55,0],[1.12,1.20,.55,0]],th:[.36,.34,.42,.36],ref:'pinch'},
 needle:{f:[[.66,.86,.34,.05],[.62,.70,.30,0],[.55,.58,.26,.06],[.48,.50,.24,.14]],th:[.34,.28,.26,.42],ref:'pinch'},
 crease:{f:[[.70,.95,.45,0],[.78,1.0,.50,0],[.84,1.0,.50,0],[.88,1.0,.50,0]],th:[.02,.10,-.10,-.05],ref:'thumb'},
 poke:{f:[[.10,.08,.05,0],[1.20,1.45,.80,0],[1.28,1.48,.82,0],[1.30,1.46,.82,0]],th:[.42,.55,.50,.60],ref:'index'},
 mug:{f:[[.95,1.02,.50,0],[1.00,1.06,.52,0],[1.04,1.06,.52,0],[1.02,1.0,.50,0]],th:[.10,.22,.30,.10]},
 bowl:{f:[[.42,.42,.22,.20],[.44,.44,.22,0],[.46,.46,.24,.14],[.48,.48,.26,.24]],th:[.10,.10,.10,-.05]},
 book:{gap:.012,f:[[.40,.36,.12,.10],[.34,.32,.08,0],[.32,.30,.08,.06],[.32,.30,.08,.10]],th:[.12,.16,.12,.20],ref:'pinch'},
 handle:{f:[[.95,1.30,.45,0],[1.05,1.35,.60,0],[1.12,1.35,.70,0],[1.16,1.30,.70,0]],th:[.30,.30,.30,.30],ref:'pinch'},
 press:{f:[[.10,.16,.10,.10],[.12,.18,.10,0],[.14,.18,.10,.08],[.16,.20,.12,.14]],th:[.02,.05,.05,-.05]},
 edge:{f:[[.86,.62,.24,.04],[.90,.64,.24,0],[.94,.66,.26,.02],[.98,.66,.26,.05]],th:[.24,.14,.10,.46],ref:'pinch'}};
/* r = radius of the held thing in metres, wall = its origin lies on the surface that touches the palm */
export const GRIP={rifle:{r:.021,i:.42},tool:{r:.015},cup:{r:.040,wall:1,turn:1.9,t:.42},needle:{r:.004,c:.60,i:.50,t:.86,s:0},pencil:{r:.004,c:.62,i:.48,t:.80,s:0},book:{r:.016,c:.34,i:.30,t:.62,s:.08},flap:{r:.006,c:.74,i:.66,t:.90,s:0}};
export const H={V,Q,cl,sm,mix,h1,n1,act,eul,arc,basis,prep};
const val_=(v,t)=>typeof v=='function'?v(t):v,ar_=v=>v&&v.isVector3?[v.x,v.y,v.z]:v,c_=(c,v,t)=>c.dir2r(ar_(val_(v,t)));
const cache={};
export async function loadChar(id,o={}){const url=(o.base??'out/')+id+'.glb'+(o.bust?'?'+Math.random():'');if(!cache[url])cache[url]=fetch(url).then(r=>r.arrayBuffer());
 const g=await new GLTFLoader().parseAsync((await cache[url]).slice(0),'');return new Char(id,g,o)}
export async function loadRaw(url){const g=await new GLTFLoader().loadAsync(url);prep(g);return g}
function prep(g){g.scene.traverse(o=>{if(o.isMesh){o.material=makeMaterial(o.material);if(['cloth','hair','hoodUp','hoodDown','fur','hat'].includes(o.name))furDepth(o);o.castShadow=o.receiveShadow=true;o.frustumCulled=false;if(o.name=='eyes'||o.name=='mouth')o.castShadow=false;if(['hat','hoodUp','mittens','lifebelt','webbing'].includes(o.name))o.visible=false}})}
export class Char{
 constructor(id,g,o){prep(g);this.id=id;this.group=g.scene;this.seed=o.seed??([...id].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7)%97+97)%97;this.scale=o.scale??1;g.scene.scale.setScalar(this.scale);
  const m=this.meta=g.scene.userData.kind!==undefined?g.scene.userData:g.asset.extras;this.B={};this.J={};this.M=[];
  g.scene.updateMatrixWorld(true);g.scene.traverse(b=>{if(b.isBone||b.name=='Root'||(!b.isMesh&&b.parent&&this.B[b.parent.name])){this.B[b.name]=b}if(b.morphTargetInfluences)this.M.push(b);if(b.isMesh)this[b.name+'Mesh']=b});
  for(const k in this.B){this.J[k]=V().setFromMatrixPosition(this.B[k].matrixWorld).divideScalar(this.scale)}
  const J=this.J;this.sole=.013;this.hipRest=J.pelvis.y;this.k=m.height/1.7;this.armL=0;this.rest={};
  for(const s of['l','r']){const a=J['upperarm_'+s],b=J['lowerarm_'+s],c=J['hand_'+s];const u=b.clone().sub(a),f=c.clone().sub(b),pn=J['index_01_'+s].clone().sub(c).cross(J['pinky_01_'+s].clone().sub(c)).normalize().multiplyScalar(s=='l'?-1:1);
   const h=J['thigh_'+s],k=J['calf_'+s],n=J['foot_'+s],tu=k.clone().sub(h),tf=n.clone().sub(k),bl=J['ball_'+s];this.rest[s]={u,f,lu:u.length(),lf:f.length(),nn:u.clone().cross(f).normalize(),palm:pn,tu,tf,ltu:tu.length(),ltf:tf.length(),tn:tu.clone().cross(V(0,0,1)).normalize(),toe:bl.clone().sub(n),yaw:Math.atan2(bl.x-n.x,bl.z-n.z)};
   for(const F of['index','middle','ring','pinky','thumb'])for(let i=1;i<4;i++){const j=J[`${F}_0${i}_${s}`],nx=i<3?J[`${F}_0${i+1}_${s}`]:null,d=nx?nx.clone().sub(j):j.clone().sub(J[`${F}_0${i-1}_${s}`]);const p=F=='thumb'?pn.clone().multiplyScalar(.55).add(J['pinky_01_'+s].clone().sub(J['index_01_'+s]).normalize().multiplyScalar(.8)):pn;this.rest[s][F+i]=d.clone().cross(p).normalize()}
   {const md=J['middle_02_'+s].clone().sub(J['middle_01_'+s]).normalize(),pj=v=>v.clone().addScaledVector(pn,-v.dot(pn)).normalize(),m0=pj(md);for(const F of['index','ring','pinky']){const d=pj(J[`${F}_02_${s}`].clone().sub(J[`${F}_01_${s}`]));this.rest[s][F+'S']=[d.clone().cross(m0).normalize(),Math.acos(cl(d.dot(m0),-1,1))]}const td=J['thumb_02_'+s].clone().sub(J['thumb_01_'+s]).normalize();this.rest[s].thumbS=td.clone().cross(md).normalize()}}
  this.arm=this.rest.l.lu+this.rest.l.lf;this.hW=this.J.thigh_l.x;this.legK=(this.rest.l.ltu+this.rest.l.ltf)/this.k/.86;
  this.sock={};for(const s of['l','r']){const q=new T.Object3D(),f=J['middle_01_'+s].clone().sub(J['hand_'+s]);q.position.copy(f).multiplyScalar(.98).addScaledVector(this.rest[s].palm,.030*this.k);const y=J['index_01_'+s].clone().sub(J['pinky_01_'+s]).normalize(),z=this.rest[s].palm.clone().addScaledVector(y,-this.rest[s].palm.dot(y)).normalize(),x=y.clone().cross(z);q.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z));this.B['hand_'+s].add(q);this.sock[s=='l'?'L':'R']=q;const pi=new T.Object3D(),tb=V(...m.tips['index_03_'+s]);pi.position.copy(tb).multiplyScalar(.75).addScaledVector(this.rest[s].palm,.007*this.k);pi.quaternion.copy(q.quaternion);this.B['index_03_'+s].add(pi);this.sock[s=='l'?'Lp':'Rp']=pi}{const q=new T.Object3D();q.position.copy(this.face('eyes'));this.B.head.add(q);this.sock.face=q}{const q=new T.Object3D(),L=this.J.eyeL,R=this.J.eyeR,e=L.x-R.x;q.position.copy(this.face('mouth')).add(V(0,-.06*e,.02*e));this.B.head.add(q);this.sock.mouth=q}for(const s of['l','r']){const q=new T.Object3D();this.B['hand_'+s].add(q);this.sock[s=='l'?'Lc':'Rc']=q}
  this.tr={pose:[{t:-1e9,name:'idle',o:{},blend:1}],emo:[{t:-1e9,name:'neutral',w:0,blend:1}],look:[{t:-1e9,at:null,blend:1}]};this.vis=[];this.path([{t:0,x:0,z:0,yaw:0}]);this.W={}}
 /* ---- directing API (declare once, any order) ---- */
 _k(n,k){this.tr[n].push(k);this.tr[n].sort((a,b)=>a.t-b.t);return this}
 pose(name,o={}){const A=SHAPE_OF[name]?.(o)||{};for(const S of['L','R']){if(A[S]){this.shape(S,A[S],{t:o.t,blend:(o.blend??.7)*.8});this.shp[S].forEach(k=>{if(k.t==(o.t??-1e8))k.auto=1});(this._as??={})[S]=1}else if(this._as?.[S])this.shape(S,null,{t:o.t,blend:(o.blend??.7)*.6})}return this._k('pose',{t:o.t??-1e8,name,o,blend:o.blend??.7})}
 emotion(name,w=1,o={}){return this._k('emo',{t:o.t??-1e8,name,w,blend:o.blend??.45})}
 setEmotion(name,w=1){this.tr.emo=[this.tr.emo[0]];return this.emotion(name,w)}
 setPose(name,o={}){this.tr.pose=[this.tr.pose[0]];for(const S in this._as||{})this.shp[S]=[];this._as=null;return this.pose(name,o)}
 look(at,o={}){return this._k('look',{t:o.t??-1e8,at,blend:o.blend??.5,w:o.w??1})}
 speak(list,o={}){const t0=o.t0??o.t??0;this.vis.push(...list.map(v=>({t:v.t+t0,v:VIS[v.viseme]??v.viseme,w:v.weight??1})));this.vis.sort((a,b)=>a.t-b.t);return this}
 hat(on=true){if(this.hatMesh)this.hatMesh.visible=on;this.hatOn=on;return this}
 /* bennett_small: the toe that shows through the hole in the slipper; false = torn off slipper stays closed and dark */
 toe(on=true){if(this.toeMesh)this.toeMesh.visible=on;return this}
 hood(on=true){for(const[n,v]of[['hoodUpMesh',on],['hoodDownMesh',!on],['braidsMesh',!on]])if(this[n])this[n].visible=v;this.hooded=on&&!!this.hoodUpMesh;return this}
 /* cork lifebelt (light12, crew*) and web belt with pouches (soldier*): plain switches */
 lifebelt(on=true){if(this.lifebeltMesh)this.lifebeltMesh.visible=on;return this}
 webbing(on=true){if(this.webbingMesh)this.webbingMesh.visible=on;return this}
 mittens(on=true){if(this.mittensMesh)this.mittensMesh.visible=on;this.mittOn=on;return this}
 /* tight grips (optional). grip('R','cup'|'rifle'|'tool'|'needle'|'pencil'|'book'|'flap'|{r}|null,{t,blend}): fingers close until they touch an object of that size.
    hold(side,obj,{grip:'cup'}) also seats the object against the palm. Keyed like pose(); null opens the hand again */
 grip(side,what,o={}){(this.gr??={L:[],R:[]})[side].push({t:o.t??-1e8,blend:o.blend??.25,g:what?this._grip(side,what):null});this.gr[side].sort((a,b)=>a.t-b.t);return this}
 /* ===== contacts (all optional, all functions of t) =====
  shape(side,name|{f,th}|null,{t,blend})           finger shape from SHAPES, keyed; wins over curl/index/thumb and grip
  contact(side,{ref,at,f,n,w,shape})               puts a PART of the hand on a world point: ref 'palm' (default), 'pinch' (between thumb and index tip), 'index', 'thumb', 'middle' (finger tips), 'heel', 'back'
                                                   f = where the fingers point, n = where the palm looks (world directions); w = [[t,0..1],...]
  fingers(side,{index:pt,middle:pt,thumb:pt,...},{w})  bends single fingers until their tip reaches a world point (function of t allowed) */
 shape(side,name,o={}){(this.shp??={L:[],R:[]})[side].push({t:o.t??-1e8,blend:o.blend??.25,g:name?this._solve(side,name):null});this.shp[side].sort((a,b)=>a.t-b.t);return this}
 contact(side,g){if(g.shape)this.shape(side,g.shape,{t:g.w?.[0]?.[0]??-1e8,blend:g.blend});const sh=typeof g.shape=='string'?SHAPES[g.shape]:g.shape;(this.ct??={L:[],R:[]})[side].push({ref:sh?.ref||'palm',w:[[-1e8,1]],...g});return this}
 /* elbow(side,dir|null,{w}): world direction the elbow points to ([x,y,z] or function of t), e.g. [0,-1,0] keeps it down; w=[[t,0..1],...] */
 elbow(side,dir,o={}){(this.el??={L:[],R:[]})[side].push({dir,w:o.w||[[-1e8,1]]});return this}
 fingers(side,pts,o={}){(this.fg??={L:[],R:[]})[side].push({pts,w:o.w||[[-1e8,1]]});return this}
 /* pinch shapes: the thumb is solved per character so that its pad really meets the pad of the index finger */
 _solve(S,name){const A=typeof name=='string'?SHAPES[name]:name;if(A.ref!='pinch'&&!A.lock)return A;const s=S=='L'?'l':'r',key=S+(typeof name=='string'?name:JSON.stringify(A));if((this._sv??={})[key])return this._sv[key];const R=this.rest[s],k=this.k,gap=(A.gap??.0)*k,ti=this._tip(s,0,A.f[0]),b0=this._tip(s,4,[.1,.1,.1,.3]),tg=ti.clone().addScaledVector(R.palm,.007*k+gap).addScaledVector(b0.sub(ti).normalize(),.006*k);if(A.lock)tg.copy(this._tip(s,0,A.f[0],2)).lerp(this._tip(s,0,A.f[0],3),1.0).lerp(this._tip(s,1,A.f[1],3),.45).addScaledVector(R.palm,.013*k).addScaledVector(this._tip(s,0,A.f[0],2).normalize(),.008*k);return this._sv[key]={...A,th:this._reach(s,4,tg)}}
 _kw(K,t){if(t<=K[0][0])return K[0][1];for(let i=0;i<K.length-1;i++)if(t<K[i+1][0])return mix(K[i][1],K[i+1][1],sm(K[i][0],K[i+1][0],t));return K[K.length-1][1]}
 _shapeAt(S,t){let w=0,A=null;for(const k of this.shp?.[S]||[]){if(k.t>t)break;const e=k.t<-1e7?1:sm(0,1,(t-k.t)/k.blend);if(!k.g){w*=1-e;continue}if(!A||w<=.001){A={f:k.g.f.map(x=>x.slice()),th:k.g.th.slice()};w=w*(1-e)+e}else{A.f=A.f.map((x,i)=>x.map((v,j)=>mix(v,k.g.f[i][j],e)));A.th=A.th.map((v,j)=>mix(v,k.g.th[j],e));w=Math.max(w,mix(w,1,e))}}return A&&w>.001?{...A,w}:null}
 /* finger joints for given angles in the rest frame of the hand: returns the tip of finger n (0 index .. 3 pinky, 4 thumb) relative to the wrist */
 _tip(s,n,a,M=4){const J=this.J,R=this.rest[s],F=['index','middle','ring','pinky','thumb'][n],h=J['hand_'+s];let q=Q();if(n==4)q.multiply(Q().setFromAxisAngle(R.thumbS,a[3]));else if(R[F+'S'])q.multiply(Q().setFromAxisAngle(R[F+'S'][0],R[F+'S'][1]*(1-a[3])));const p=J[F+'_01_'+s].clone().sub(h);for(let m=1;m<M;m++){q=q.clone().multiply(Q().setFromAxisAngle(R[F+m],a[m-1]));const e=m<3?J[`${F}_0${m+1}_${s}`].clone().sub(J[`${F}_0${m}_${s}`]):V(...this.meta.tips[`${F}_03_${s}`]);p.add(e.applyQuaternion(q))}return p}
 _refp(S,g,t){const s=S=='L'?'l':'r',J=this.J,R=this.rest[s],k=this.k,A=this._shapeAt(S,t)||{f:SHAPES.rest.f,th:SHAPES.rest.th},pd=.0045*k;const f=J['middle_01_'+s].clone().sub(J['hand_'+s]);switch(g.ref){
  case'pinch':{const q=this._tip(s,0,A.f[0]).add(this._tip(s,4,A.th)).multiplyScalar(.5);if(g.len)q.addScaledVector(this._pax(s,q),-g.len);return q}case'index':return this._tip(s,0,A.f[0]);case'middle':return this._tip(s,1,A.f[1]).addScaledVector(R.palm,pd);case'thumb':return this._tip(s,4,A.th);
  case'heel':return f.multiplyScalar(.15).addScaledVector(R.palm,.014*k);case'back':return f.multiplyScalar(.75).addScaledVector(R.palm,-.012*k);default:return f.multiplyScalar(.80).addScaledVector(R.palm,.013*k)}}
 /* axis of a thin thing held in the pinch: from the finger tips back over the web beside the index knuckle */
 _pax(s,q){const J=this.J,h=J['hand_'+s];return J['index_01_'+s].clone().sub(h).multiplyScalar(.93).addScaledVector(this.rest[s].palm,-.016*this.k).addScaledVector(J['index_01_'+s].clone().sub(J['pinky_01_'+s]).normalize(),.010*this.k).sub(q).normalize()}
 _ctp(S,g,t){const s=S=='L'?'l':'r',P=this.w2r(ar_(val_(g.at,t))),o=this._refp(S,g,t);if(!g.f)return P.sub(o.applyQuaternion(this._D['hand_'+s]||Q()));const m0=this.J['middle_01_'+s].clone().sub(this.J['hand_'+s]),q=basis(c_(this,g.f,t),c_(this,g.n,t)).multiply(basis(m0,this.rest[s].palm).invert());return P.sub(o.applyQuaternion(q))}
 _fshape(S,t,D,X){let A=this._shapeAt(S,t);const G=(this.fg?.[S]||[]).filter(g=>this._kw(g.w,t)>0);if(!G.length)return A;const s=S=='L'?'l':'r';if(!A)A={f:SHAPES.rest.f.map(x=>x.slice()),th:SHAPES.rest.th.slice(),w:0};const w0=A.w;A={f:A.f.map(x=>x.slice()),th:A.th.slice(),w:1};
  const qi=D['hand_'+s].clone().invert();for(const g of G){const w=this._kw(g.w,t);for(const n in g.pts){const i=['index','middle','ring','pinky','thumb'].indexOf(n),tg=this.w2r(ar_(val_(g.pts[n],t))).sub(X['hand_'+s]).applyQuaternion(qi),B=this._reach(s,i,tg),C=i==4?A.th:A.f[i];for(let j=0;j<4;j++)C[j]=mix(C[j],B[j],w)}}return A}
 /* smallest distance of a finger tip to a point over natural curls: deterministic search */
 _reach(s,i,tg){const cv=i==4?(c,b)=>[.05+c*.55,.02+c*.75,c*.75,b]:(c,b)=>[c*1.45*b[0],c*1.45*b[1],c*.80*b[1],b[2]],B=i==4?[-.25,-.05,.15,.35,.55,.75]:[];if(i!=4)for(const k of[.35,.7,1,1.35])for(const z of(i==1?[0]:[-.6,0,.6]))B.push([k,2-k,z]);let best=null,bd=9;for(const b of B)for(let c=0;c<=1;c+=.125){const a=cv(c,b),d=this._tip(s,i,a).distanceTo(tg);if(d<bd){bd=d;best=[c,b]}}
  let[c,b]=best,h=.0625;b=Array.isArray(b)?b.slice():b;for(let n=0;n<7;n++,h*=.55){const T_=(c2,b2)=>{const c3=cl(c2),d=this._tip(s,i,cv(c3,b2)).distanceTo(tg);if(d<bd){bd=d;c=c3;b=b2}};T_(c+h,b);T_(c-h,b);if(i==4){T_(c,b+h*2);T_(c,b-h*2)}else for(let j=0;j<3;j++)for(const q of[1,-1]){if(j==2&&i==1)continue;const e=b.slice();e[j]+=q*h*(j==2?4:2);if(j<2){e[j]=cl(e[j],.15,1.8)}else e[j]=cl(e[j],-1.2,1.2);T_(c,e)}}return cv(c,b)}
 _grip(side,w){const s=side=='L'?'l':'r',G=typeof w=='string'?(GRIP[w]||GRIP.tool):w,c=G.c??this.gripCurl(side,G.r);return{c,i:G.i??c,t:G.t??cl(.62-(G.r-.02)*6,.25,.8),s:G.s??.04}}
 gripCurl(side,r){const s=side=='L'?'l':'r',J=this.J,R=this.rest[s],k=this.k,key=side+r;if((this._gc??={})[key]!=null)return this._gc[key];const h=J['hand_'+s],f=J['middle_01_'+s].clone().sub(h),ax=J['index_01_'+s].clone().sub(J['pinky_01_'+s]).normalize(),C=h.clone().addScaledVector(f,.98).addScaledVector(R.palm,.011*k+r),tip=V(...this.meta.tips['middle_03_'+s]);const dist=p=>{const v=p.clone().sub(C);return v.addScaledVector(ax,-v.dot(ax)).length()};let best=.95,bd=9;
  for(let c=.05;c<=.96;c+=.03){let q=Q(),p=J['middle_01_'+s].clone(),hit=false;for(let m=1;m<4;m++){q=q.clone().multiply(Q().setFromAxisAngle(R['middle'+m],c*[1.25,1.55,1.05][m-1]*(m==1?1:.55+.45*c)));const e=m<3?J[`middle_0${m+1}_${s}`].clone().sub(J[`middle_0${m}_${s}`]):tip.clone();e.applyQuaternion(q);if(m==3&&dist(p.clone().add(e))<r+.0065*k)hit=true;p.add(e)}if(hit){best=c;break}const d=dist(p);if(d<bd){bd=d;best=c}}return this._gc[key]=best}
 _grips(p,t){if(!this.gr)return;for(const S of['L','R'])for(const g of this.gr[S]){if(g.t>t)break;const e=g.t<-1e7?1:sm(0,1,(t-g.t)/g.blend);if(!g.g){g.b=0}const base=[p['c'+S],p['i'+S]<0?p['c'+S]:p['i'+S],p['t'+S],p['s'+S]];if(!p['_g'+S])p['_g'+S]=base;const to=g.g?[g.g.c,g.g.i,g.g.t,g.g.s]:p['_g'+S];['c','i','t','s'].forEach((n,j)=>p[n+S]=mix(base[j],to[j],e))}}
 hold(side,obj,o={}){const s=this.sock[side];s.add(obj);if(o.grip){const G=typeof o.grip=='string'?(GRIP[o.grip]||GRIP.tool):o.grip;if(!o.pos)o={...o,...(()=>{const z=(.011-.030)*this.k+(G.wall?0:G.r??.01),a=G.turn||0;return{pos:[-G.r*sin(a),0,z+G.r*(1-cos(a))],rot:o.rot||[0,a,0]}})()};this.grip(side,o.grip,o)}obj.position.set(...(o.pos||[0,0,0]));obj.rotation.set(...(o.rot||[0,0,0]));return this}
 place(x,z,yaw=0){return this.path([{t:0,x,z,yaw}])}
 /* root path: [{t,x,z,yaw?}], o.gait 'walk'|'run'. Feet are planted at world positions scheduled from travelled distance. */
 path(K,o={}){const k=this.k,run=o.gait=='run',N=[],dt=1/60,t0=K[0].t,t1=K[K.length-1].t,n=Math.max(1,Math.ceil((t1-t0)/dt)),S=[];const yk=[];
  const seg=t=>{let i=0;while(i<K.length-2&&t>=K[i+1].t)i++;return i};const still=i=>K[i+1].step||Math.hypot(K[i+1].x-K[i].x,K[i+1].z-K[i].z)<.03;
  for(let j=0;j<=n;j++){const t=t0+j*dt;let x=K[0].x,z=K[0].z;if(K.length>1){const i=seg(t),a=K[i],b=K[i+1],T_=b.t-a.t,u=cl((t-a.t)/T_);if(still(i)){x=mix(a.x,b.x,u);z=mix(a.z,b.z,u)}else{const p=K[i-1]&&!still(i-1)?K[i-1]:null,q=K[i+2]&&!still(i+1)?K[i+2]:null,ea=p?0:Math.min(.45,.55/T_),eb=q?0:Math.min(.45,.6/T_);
     const v=1/(1-(ea+eb)/2);let s;if(u<ea)s=v*(u*u/(2*ea)-0);else if(u>1-eb){const w=1-u;s=1-v*w*w/(2*eb)}else s=v*(u-ea/2);const D=Math.hypot(b.x-a.x,b.z-a.z);
     const tg=(m,l,r)=>[l&&r?(r.x-l.x)/(r.t-l.t)*T_:(b.x-a.x),l&&r?(r.z-l.z)/(r.t-l.t)*T_:(b.z-a.z)],m0=p?tg(a,p,b):[b.x-a.x,b.z-a.z],m1=q?tg(b,a,q):[b.x-a.x,b.z-a.z],s2=s*s,s3=s2*s,h0=2*s3-3*s2+1,h_=s3-2*s2+s,h2=-2*s3+3*s2,h3=s3-s2;x=h0*a.x+h_*m0[0]+h2*b.x+h3*m1[0];z=h0*a.z+h_*m0[1]+h2*b.z+h3*m1[1]}}
   S.push({t,x,z,d:0,v:0,a:0,yaw:0})}
  for(let j=1;j<=n;j++)S[j].d=S[j-1].d+Math.hypot(S[j].x-S[j-1].x,S[j].z-S[j-1].z);for(let j=0;j<=n;j++){const a=S[Math.max(0,j-3)],b=S[Math.min(n,j+3)];S[j].v=(b.d-a.d)/(b.t-a.t||1)}
  for(let j=0;j<=n;j++){const a=S[Math.max(0,j-6)],b=S[Math.min(n,j+6)];S[j].a=(b.v-a.v)/(b.t-a.t||1)}
  // heading: path tangent while moving, explicit yaw keys when standing
  let y=K[0].yaw??(()=>{const j=S.findIndex(s=>s.d>.02);return j>0?Math.atan2(S[j].x-S[0].x,S[j].z-S[0].z):0})(),raw=[];for(let j=0;j<=n;j++){const a=S[Math.max(0,j-4)],b=S[Math.min(n,j+4)];if(b.d-a.d>.02&&!still(K.length>1?seg(S[j].t):0)){let q=Math.atan2(b.x-a.x,b.z-a.z);while(q-y>PI)q-=2*PI;while(q-y<-PI)q+=2*PI;y=q}else{const i=K.length>1?seg(S[j].t):0,kb=K[i+1],ka=K[i];if(kb&&kb.yaw!==undefined&&still(i)){let q=kb.yaw;while(q-y>PI)q-=2*PI;while(q-y<-PI)q+=2*PI;raw.y0??=y;raw.i==i||(raw.i=i,raw.y0=y);y=mix(raw.y0,q,sm(ka.t,kb.t,S[j].t))}}raw[j]=y}
  for(let j=0;j<=n;j++){let s=0,c=0;for(let i=-9;i<=9;i++){s+=raw[cl(j+i,0,n)];c++}S[j].yaw=s/c}
  this.S=S;this.t0=t0;this.t1=t1;this.run=run;
  // foot events, one list per foot
  const A=this.at0=(t)=>S[cl(Math.round((t-t0)/dt),0,n)],lat=this.hW*.92*this.scale;const mk=(s,side,f=0)=>({x:s.x+cos(s.yaw)*lat*side+sin(s.yaw)*f,z:s.z-sin(s.yaw)*lat*side+cos(s.yaw)*f,yaw:s.yaw});
  const E={l:[],r:[]},cur={l:mk(S[0],1),r:mk(S[0],-1)};this.init={l:cur.l,r:cur.r};this.gaits=[];
  const Tat=(d,j0,j1)=>{let a=j0,b=j1;while(b-a>1){const m=a+b>>1;S[m].d<d?a=m:b=m}return S[b].t};
  for(let i=0;i<K.length-1;){const ja=Math.round((K[i].t-t0)/dt);if(still(i)){const jb=Math.round((K[i+1].t-t0)/dt),dy=S[jb].yaw-S[ja].yaw;if(Math.abs(dy)>.2||Math.hypot(S[jb].x-S[ja].x,S[jb].z-S[ja].z)>.01){const f=dy>0?['l','r']:['r','l'],a=K[i].t,b=K[i+1].t,m=(a+b)/2;for(const[q,e0,e1]of[[f[0],a+.08*(b-a),m],[f[1],m,b-.02]]){const to=mk(S[jb],q=='l'?1:-1);E[q].push({t0:e0,t1:e1,from:cur[q],to,h:.045*k});cur[q]=to}}i++;continue}
   let e=i;while(e<K.length-1&&!still(e))e++;const jb=Math.round((K[e].t-t0)/dt),d0=S[ja].d,D=S[jb].d-d0,Ls0=(run?1.02:.60)*k*(o.stride??1),Ns=Math.max(1,Math.round(D/Ls0)),Ls=D/Ns,du=run?.36:.60,b=K[e].t;this.gaits.push({a:K[i].t,b,d0,Ls,run,Ns});
   const at=d=>S[cl(ja+0,0,n)]&&S[(()=>{let a=ja,c=jb;while(c-a>1){const m=a+c>>1;S[m].d-d0<d?a=m:c=m}return c})()];let last={l:0,r:0};
   for(let q=1;q<=Ns+1;q++){const f=q%2?'r':'l',dd=Math.min(q,Ns)*Ls,prev=last[f];if(dd<=prev+1e-6)continue;let a=Tat(d0+(prev==0&&q==1?.02:prev+du*Ls),ja,jb),c=Tat(d0+dd-du*Ls,ja,jb);if(q>=Ns){c=q==Ns?Math.min(b+.02,Tat(d0+D-.02*Ls,ja,jb)):b+.20;a=Math.min(a,c-.26)}if(c-a<.16)c=a+.16;const s=at(dd),to=mk(q>=Ns?S[jb]:s,f=='l'?1:-1);to.mid=q<Ns;E[f].push({t0:a,t1:c,from:cur[f],to,h:(run?.17:.075)*k,step:1,run,toeoff:q>1});cur[f]=to;last[f]=dd}
   i=e}
  this.E=E;return this}
 _root(t){const S=this.S,u=cl((t-this.t0)*60,0,S.length-1),i=Math.min(S.length-1,Math.floor(u)),f=u-i,a=S[i],b=S[Math.min(S.length-1,i+1)],m=k=>mix(a[k],b[k],f);return{x:m('x'),z:m('z'),yaw:m('yaw'),v:m('v'),a:m('a'),d:m('d')}}
 _foot(s,t){const E=this.E[s];let e=null,nx=null;for(const q of E){if(q.t0<=t)e=q;else{nx=q;break}}const p=e?e.to:this.init[s],S1=q=>q.mid?0:1;const pos={x:p.x,z:p.z,yaw:p.yaw,y:0,pitch:0,toe:0,swing:0,sf:S1(p)};
  if(e&&t<e.t1){const u=(t-e.t0)/(e.t1-e.t0),q=u*u*(3-2*u)*.75+u*.25;pos.x=mix(e.from.x,e.to.x,q);pos.z=mix(e.from.z,e.to.z,q);pos.yaw=mix(e.from.yaw,e.to.yaw,q);pos.sf=mix(S1(e.from),S1(e.to),q);pos.y=e.h*sin(PI*Math.pow(u,.8))*(1-.25*u);if(e.step){const k=e.run?1.5:1;pos.pitch=(e.toeoff===false?.25:.62)*k*(1-sm(0,.55,u))-.36*sm(.55,.95,u);pos.toe=.35*(1-sm(0,.35,u))}pos.swing=sin(PI*u)}
  else{if(e&&e.step&&!((!nx)&&0)){const w=(t-e.t1)/.10;if(w<1)pos.pitch=-.36*(1-cl(w))**1.5}if(nx&&nx.step&&nx.toeoff){const w=(t-(nx.t0-.17))/.17;if(w>0){pos.pitch=.62*(nx.run?1.5:1)*w*w;pos.toe=pos.pitch*.8}}else if(nx&&nx.step){const w=(t-(nx.t0-.12))/.12;if(w>0)pos.pitch=.25*w*w}}
  return pos}
 // ---- helpers usable inside poses ----
 _chest0(){return this._r}
 bear(w){const r=this._r,a=Math.atan2(w[0]-r.x,w[2]-r.z)-r.yaw;return Math.atan2(sin(a),cos(a))}
 toShoulder(w,side,max){const r=this._r,s=side=='L'?'l':'r',j=this.J['upperarm_'+s],c=cos(r.yaw),n=sin(r.yaw),dx=w[0]-r.x,dz=w[2]-r.z,x=(c*dx-n*dz)/this.scale-j.x,z=(n*dx+c*dz)/this.scale-j.z,y=w[1]/this.scale-j.y-this.sole,L=Math.hypot(x,y,z)/this.arm,q=Math.min(1,max/L)/this.arm;return[(side=='L'?1:-1)*x*q,y*q,z*q]}
 shY(seat){return seat+.085+(this.J.upperarm_l.y-this.hipRest)*.965}
 _track(n,t,delay=0,speed=1){const K=this.tr[n],o=[];for(const k of K){if(k.t>t)break;const u=k.t<-1e7?1:(t-k.t-delay*k.blend)/(k.blend*speed);o.push([k,u])}return o}
 _pose(t){// fold keys; body regions lag each other for overlap
  const G={hip:[0,1],hipR:[0,1],st:[0,.9],kn:[0,1],abs:[0,1],sp:[.06,1.05],sh:[.10,1],shf:[.10,1],hd:[.16,1.15],hL:[.10,1.0],hR:[.07,1.0],eL:[.10,1.1],eR:[.07,1.1],wL:[.24,1.15],wR:[.20,1.15],cL:[.26,1.1],cR:[.22,1.1],iL:[.26,1],iR:[.22,1],lg:[0,.9],rl:[0,1],ft:[0,1],fp:[0,1],kn2:[0,1],fo:[0,1],kpy:[0,1],kpw:[0,.6],tL:[.26,1],tR:[.22,1],sL:[.2,1],sR:[.2,1],sway:[0,1],br:[0,1],locked:[0,1]};
  const out={};const E=[];for(const k of this.tr.pose){if(k.t>t)break;const f=POSES[k.name]||POSES.idle,o_={...k.o,t0:k.t};let v=f(t,this,o_);if(k.o.on&&k.o.on!='stand'){v={...v};delete v.hip;delete v.st;delete v.kn;delete v.hipR;v={...POSES[k.o.on](t,this,o_),...v}}E.push([k,v])}
  const late={L:[],R:[],rf:[]};for(const[k,p]of E){const e=(d,g)=>k.t<-1e7?1:act((t-k.t-d*k.blend)/k.blend,.6);for(const S of['L','R'])late[S].push({e:e(S=='L'?.10:.06),w:p['p'+S]?1:0,p:p['p'+S],f:p['f'+S],n:p['n'+S],wo:p['f'+S]?1:0});late.rf.push({e:e(.05),w:p.rf?1:0,f:p.rf})}
  let lift=[0,0];for(const g in G){if(g=='st')continue;let v=null;for(const[k,p]of E){let q=p[g]??P0[g]??0;if(g[0]=='i'&&g.length==2&&q<0)q=p['c'+g[1]]??P0['c'+g[1]];const u=k.t<-1e7?1:(t-k.t-G[g][0]*k.blend)/(k.blend*G[g][1]),e=g=='abs'?sm(0,1,u):act(u,g=='hip'?.8:1);v=v===null?q:Array.isArray(q)?q.map((x,i)=>mix(v[i],x,e)):mix(v,q,e);}out[g]=v}
  // stance: feet re-plant one after the other, the one travelling further first
  let A=null;for(const[k,p]of E){const q=p.st??P0.st,B=[[q[0],q[1],q[3]],[q[0],q[2],q[4]]];if(!A||k.t<-1e7){A=B;continue}const u=(t-k.t)/Math.max(.45,k.blend*.95),d=B.map((b,i)=>Math.hypot(b[0]-A[i][0],b[1]-A[i][1],(b[2]-A[i][2])*.15)),f=d[0]>d[1]?0:1;A=B.map((b,i)=>{const w=i==f?cl(u/.55):cl((u-.42)/.58),e=sm(0,1,w);if(w>0&&w<1&&d[i]>.012)lift[i]=Math.max(lift[i],sin(PI*w)*cl(d[i]*8,.25,1.3));return b.map((x,j)=>mix(A[i][j],x,e))})}
  out.st=A;out.lift=lift;out.late=late;this._grips(out,t);for(const S of['L','R'])for(const g of this.ct?.[S]||[]){const w=this._kw(g.w,t);if(w>0)out.late[S].push({e:w,w:1,p:(X,D,c)=>c._ctp(S,g,t),wo:g.f?1:0,f:()=>c_(this,g.f,t),n:()=>c_(this,g.n,t)})}return out}
 _emo(t){const o={m:{},hd:[0,0,0],sh:0,sp:0,gaze:[0,0],br:1,tremor:0};const f=(dl)=>{const r={};for(const[k,u]of this._track('emo',t,dl)){const e=act(u,.5),d=EMO[k.name];for(const q in r)r[q]*=1-e;for(const q in d.m)r[q]=(r[q]||0)+d.m[q]*k.w*e}return r};const a=f(0),b=f(.18);for(const q of Object.keys({...a,...b}))o.m[q]=/brow|wide|squint|lid/.test(q)?a[q]||0:b[q]||0;
  for(const[k,u]of this._track('emo',t)){const e=sm(0,1.3,u),d=EMO[k.name],w=k.w;o.hd=o.hd.map((x,i)=>mix(x,(d.hd?.[i]||0)*w,e));o.gaze=o.gaze.map((x,i)=>mix(x,(d.gaze?.[i]||0)*w,e));o.sh=mix(o.sh,(d.sh||0)*w,e);o.sp=mix(o.sp,(d.sp||0)*w,e);o.br=mix(o.br,1+((d.br||1)-1)*w,e);o.tremor=mix(o.tremor,(d.tremor||0)*w,e)}return o}
 _blink(t){const s=this.seed;let b=0;const one=(q)=>{const u=t-q;return u<0||u>.30?0:u<.075?sm(0,.075,u):u<.11?1:1-sm(.11,.30,u)};const i=Math.floor(t/3.1);for(let k=i-1;k<=i;k++){const q=k*3.1+h1(k*1.7+s)*2.2;b=Math.max(b,one(q));if(h1(k*3.3+s)>.8)b=Math.max(b,one(q+.34))}for(const k of this.tr.look)if(k.t>-1e7&&(k.at||1)&&k.blinkOff!==1)b=Math.max(b,one(k.t+.02));return b}
 _speech(t){const L=this.vis,o={w:{},on:0};if(!L.length)return o;t+=.035;let i=-1;while(i<L.length-1&&L[i+1].t<=t)i++;const a=L[i],b=L[i+1];const add=(k,w)=>{if(k&&k.v&&w>0)o.w[k.v]=(o.w[k.v]||0)+w*k.w};if(a){const gap=b?b.t-a.t:.25,tr=Math.min(.085,gap*.75);let e=b?sm(b.t-tr,b.t,t):sm(a.t+.08,a.t+.30,t);if(b&&!b.v&&gap>.3)e=Math.max(e,sm(a.t+.12,a.t+.30,t));add(a,1-e);if(b)add(b,e)}else if(b)add(b,sm(b.t-.12,b.t,t));
  for(const k of L){const u=t-k.t;if(k.v&&u>-.35&&u<.35)o.on=Math.max(o.on,1-sm(.12,.35,Math.abs(u)))}return o}
 /* ---- evaluate ---- */
 update(t){const J=this.J,B=this.B,r=this._r=this._root(t),p=this._pose(t),em=this._emo(t),s0=this.seed,sp=this._speech(t),k=this.k,R_=this.rest;
  this.group.position.set(r.x,0,r.z);this.group.rotation.y=r.yaw;
  // gait
  let g=null;for(const q of this.gaits)if(t>=q.a-.05&&t<=q.b+.3)g=q;const vn=g?(g.run?3.2:1.25)*k:1,amp=g?cl(r.v/vn,0,1.25):0,ph=g?(r.d-g.d0)/g.Ls:0,run=g&&g.run?1:0,sw=sin(PI*ph),cw=cos(PI*ph);
  // breathing + weight shift
  const bf=.27*em.br,bp=sin(2*PI*bf*t+s0),bh=(bp+.25*sin(4*PI*bf*t+s0*2))*(.6+.4*em.br)*p.br;
  const hip=p.hip.slice(),L=p.locked;hip[0]*=1-amp;const bob=run?.045*cos(2*PI*ph+PI)*amp:.020*cos(2*PI*ph)*amp;
  let py=this.hipRest+this.sole+(p.abs>.01?hip[1]-this.sole*p.abs:hip[1]*k)+(bob-.018*amp-.05*run*amp)*k+.0015*bh;let px=hip[0]*k+cw*.024*amp*k*(run?.4:1),pz=hip[2]*k;
  const lean=cl(r.a*.055,-.16,.16)+(run?.16:.045)*amp;const tr=em.tremor*.006;
  const Dp=eul(p.hipR[0]+lean*.4,p.hipR[1]+sw*.13*amp,p.hipR[2]+cw*.045*amp);if(p.rl)Dp.multiply(eul(0,p.rl,0));const lg=cl(p.lg),B0=Q().slerp(Dp,lg),B0i=B0.clone().invert();this._B0=B0;const fx=this._fx(t);
  // look
  const hdP=V(0,J.head.y-this.hipRest+.10*k,.05).applyQuaternion(lg>.01?Q().slerp(Dp,lg):Q()).add(V(px*lg,py,pz*lg));const ang=k_=>{if(!k_.at)return[0,0,1.6];const a=typeof k_.at=='function'?k_.at(t):k_.at,dx=a[0]-r.x,dz=a[2]-r.z,c=cos(r.yaw),n=sin(r.yaw),x=(c*dx-n*dz)/this.scale-hdP.x,z=(n*dx+c*dz)/this.scale-hdP.z,y=a[1]/this.scale-hdP.y;if(lg>.01){const q=V(x,y,z).applyQuaternion(B0i),L_=q.length();return[Math.atan2(q.x,q.z)*k_.w,-Math.atan2(q.y,Math.hypot(q.x,q.z))*k_.w,L_]}return[Math.atan2(x,z)*k_.w,-Math.atan2(y,Math.hypot(x,z))*k_.w,Math.hypot(x,y,z)]};
  let eD=1.6,eY=0,eP=0,hY=0,hP=0,cY=0;for(const[q,u]of this._track('look',t)){const a=ang(q),T_=u*q.blend,f=q.t<-1e7;const e1=f?1:sm(0,.11,T_),e2=f?1:act((T_-.07)/(q.blend*1.0),.6),e3=f?1:sm(.12,.12+q.blend*1.5,T_);eY=mix(eY,a[0],e1);eD=1/mix(1/eD,1/Math.max(.2,a[2]),e1);eP=mix(eP,a[1],e1);hY=mix(hY,a[0],e2);hP=mix(hP,a[1],e2);cY=mix(cY,a[0],e3)}
  const spk=sp.on,nod=spk*(.035*n1(s0+11,t*2.3)+.02*n1(s0+12,t*5)),tw=spk*.05*n1(s0+13,t*1.3);
  hY=cl(hY,-1.25,1.25);if(lg>.01){hY=mix(hY,cl(hY,-.34,.34),lg);hP=mix(hP,cl(hP,-.25,.45),lg)}const chY=cl(cY,-1.2,1.2)*.26*(1-.5*L);
  const s1=[p.sp[0]+em.sp+lean*.7-.010*bh,p.sp[1]-sw*.22*amp+chY+tw*.3,p.sp[2]-cw*.04*amp];s1[0]+=fx.sp;s1[1]+=fx.jit*.4;s1[2]+=fx.jit*.3;
  if(this.ct&&lg<.5){let ex=0;for(const S of['L','R'])for(const g of this.ct[S]){const w=this._kw(g.w,t);if(w<=0||g.lean===false)continue;const s=S=='L'?'l':'r',q=this.w2r(ar_(val_(g.at,t))),o=J['upperarm_'+s].clone().sub(J.pelvis),b0=(s1[0]+p.hipR[0])*.8;const rc=this.arm*.97+(g.f?.066:.03)*k,ds=[];let b=0,ok=0,mn=9;for(let i=0;i<=26;i++){const l=o.clone().applyQuaternion(eul(b0+i*.05*.86,s1[1]*.6,0)).add(V(px,py,pz)).distanceTo(q);ds.push(l);mn=Math.min(mn,l);if(l<rc){b=i*.05;ok=1;break}}if(!ok){const i=ds.findIndex(l=>l<mn+.03);b=ds[0]-mn>.05?Math.min(i*.05,1.):0}ex=Math.max(ex,b*w)}if(ex>0){s1[0]+=ex;hP-=ex*.35}}
  const D={};D.pelvis=Dp;const part=f=>eul(s1[0]*f,s1[1]*f,s1[2]*f);D.spine_01=Dp.clone().multiply(part(.30));D.spine_02=D.spine_01.clone().multiply(part(.34));D.spine_03=D.spine_02.clone().multiply(part(.36));
  const tot=eul(s1[0]+p.hipR[0]*.6+lean*.3,s1[1]*.0,0);
  const comp=(run?.7:.6);const headW=eul(hP*.72+p.hd[0]+em.hd[0]+nod+s1[0]*(1-.0)*(L?.55:.45)+(1-comp)*lean+tr*n1(9,t*22),hY*.80+p.hd[1]+em.hd[1]*(1)+tw+.012*n1(s0,t*.5)+(p.sp[1]*.35),p.hd[2]+em.hd[2]+.02*n1(s0+1,t*.4)-hY*.06+fx.jit*.5);if(fx.hd)headW.multiply(eul(fx.hd,0,0));if(lg>.01)headW.premultiply(B0);
  const chestE=D.spine_03;D.neck_01=chestE.clone().slerp(headW,.50);D.head=headW;
  // positions down the spine
  const X={};X.pelvis=V(px,py,pz);const go=(c,q)=>{X[c]=X[q].clone().add(J[c].clone().sub(J[q]).applyQuaternion(D[q]))};
  go('spine_01','pelvis');go('spine_02','spine_01');go('spine_03','spine_02');go('neck_01','spine_03');go('head','neck_01');
  // legs
  const F={},off=(s,i)=>{const q=p.st[s=='l'?0:1],w=q[0]*k*.92-this.hW*.92,sd=s=='l'?1:-1;return[sd*w*i,q[1]*k*i,q[2]*i+sd*.05*(1-i)]};let drop=0;
  for(const s of['l','r']){const f=this._foot(s,t),R=R_[s],o=off(s,f.sf);const c_=cos(f.yaw),n_=sin(f.yaw),dx=f.x+(c_*o[0]+n_*o[1])*this.scale-r.x,dz=f.z+(-n_*o[0]+c_*o[1])*this.scale-r.z,c=cos(r.yaw),n=sin(r.yaw);let lx=(c*dx-n*dz)/this.scale,lz=(n*dx+c*dz)/this.scale,yw=f.yaw-r.yaw+o[2],y=f.y+p.lift[s=='l'?0:1]*.05*k;
   const Df=eul(f.pitch,yw-R.yaw,0),toe=R.toe.clone();toe.y=0;const base=V(lx,J['foot_'+s].y+this.sole+y,lz);// pivot on ball (heel up) or heel (toe up)
   if(f.pitch>0){const flat=eul(0,yw-R.yaw,0),b=R.toe.clone().applyQuaternion(flat).add(base);base.copy(b.sub(R.toe.clone().applyQuaternion(Df)))}else if(f.pitch<0){const flat=eul(0,yw-R.yaw,0),hl=V(0,-J['foot_'+s].y,-.045*k),b=hl.clone().applyQuaternion(flat).add(base);base.copy(b.sub(hl.applyQuaternion(Df)))}
   go('thigh_'+s,'pelvis');const h=X['thigh_'+s],Lm=(R.ltu+R.ltf)*.9985,dh=Math.hypot(base.x-h.x,base.z-h.z);const maxY=base.y+Math.sqrt(Math.max(.01,Lm*Lm-dh*dh));if(h.y>maxY&&lg<.5)drop=Math.max(drop,h.y-maxY);F[s]={base,yw,Df,toe:f.toe}}
  if(drop){for(const q in X)X[q].y-=drop}
  for(const s of['l','r']){const R=R_[s],h=X['thigh_'+s],q=F[s],sd=s=='l'?1:-1;if(lg>.01){const i=s=='l'?0:3,b=V(p.ft[i],p.ft[i+1],p.ft[i+2]).multiplyScalar(k).applyQuaternion(Dp).add(X.pelvis);q.base.lerp(b,lg);q.Df.slerp(Dp.clone().multiply(eul(p.fp[s=='l'?0:1],-R.yaw,0)),lg)}{const i=s=='l'?0:2;if(p.fo[i]||p.fo[i+1]){q.base.y+=p.fo[i]*k;q.Df.multiply(eul(p.fo[i+1],0,0))}}const v=q.base.clone().sub(h),d=Math.min(v.length(),(R.ltu+R.ltf)*.9995),dir=v.clone().normalize(),a=Math.acos(cl((R.ltu**2+d*d-R.ltf**2)/(2*R.ltu*d),-1,1)),pole=V(sin(q.yw*.7+sd*p.kn),0.0,cos(q.yw*.7+sd*p.kn));if(Math.abs(dir.y)<.75)pole.y=.8;if(p.kpw)pole.y=mix(pole.y,p.kpy,cl(p.kpw));if(lg>.01)pole.lerp(V(sd*p.kn2[0],p.kn2[1],p.kn2[2]).applyQuaternion(Dp),lg);const nr=dir.clone().cross(pole).normalize(),pe=nr.clone().cross(dir).normalize(),kn=h.clone().addScaledVector(dir,cos(a)*R.ltu).addScaledVector(pe,sin(a)*R.ltu),u=kn.clone().sub(h),f=q.base.clone().sub(kn);
   D['thigh_'+s]=arc(R.tu,R.tn,u,nr);D['calf_'+s]=arc(R.tf,R.tn,f,nr);D['foot_'+s]=q.Df;D['ball_'+s]=q.Df.clone().multiply(eul(-q.toe-Math.max(0,0),0,0));X['calf_'+s]=kn;X['foot_'+s]=q.base}
  // two-hand tool (rifle, axe, shovel...): resolved from the posed shoulders, then both hands go to it
  {let W=0,P=null,Dv=null,U=null;for(const q of p.late.rf){const n=W*(1-q.e)+q.w*q.e;if(q.w&&q.e>0){go('clavicle_r','spine_03');const z=q.f(this._shoulders(D,X,p,em),D,this),a=cl(q.w*q.e/Math.max(n,1e-6));P=P?P.lerp(z.p,a):z.p.clone();Dv=Dv?Dv.lerp(z.d,a).normalize():z.d.clone().normalize();U=z.u||V(0,1,0)}W=n}this._rf=P?{w:W,p:P,d:Dv,u:U}:{w:0};this._tool(D,X)}
  this._X=X;this._D=D;
  // arms
  for(const s of['l','r']){const S_=s=='l'?'L':'R',sd=s=='l'?1:-1,R=R_[s],i=s=='l'?0:1,af=(1-sm(.3,.9,Math.abs(this._busy(S_,p))))*(1-cl(p.late[S_].reduce((w,q)=>w*(1-q.e)+q.w*q.e,0)));const as=sd*sw*amp;
   const sh=(p.sh[i]+em.sh+.018*bh+.02*amp*(run?2:0)),sf=p.shf[i]+as*.10;D['clavicle_'+s]=D.spine_03.clone().multiply(eul(0,-sd*sf,sd*sh));go('clavicle_'+s,'spine_03');go('upperarm_'+s,'clavicle_'+s);
   let h=p['h'+S_].slice(),e=p['e'+S_];if(amp>0){const dl=-sin(PI*ph-.30)*sd*amp,w=af;if(run){h=[mix(h[0],.06,w*amp),mix(h[1],-.46-.12*dl,w*amp),mix(h[2],.26-dl*.27,w*amp)]}else{h[2]+=(-dl*.30+.05*amp)*w;h[1]+=(.035*Math.abs(dl)+(dl<0?-dl*.035:0))*w;h[0]+=.01*w}}
   const jx=tr*3+fx.jit*.05;const tg=V(sd*(h[0]+jx*n1(3+i,t*17)),h[1]+.004*bh+jx*n1(5+i,t*19),h[2]).multiplyScalar(this.arm).applyQuaternion(D.spine_03.clone().slerp(Q(),h[1]<-.8?.55:0)).add(X['upperarm_'+s]),a0=X['upperarm_'+s],lt=this._late(p.late[S_],X,D);if(lt.w>.001)tg.lerp(lt.p.add(V(jx*n1(3+i,t*17),jx*n1(5+i,t*19),0).multiplyScalar(this.arm)),cl(lt.w));
   {const u0=tg.clone().sub(a0),L0=u0.length()/this.arm,q=u0.normalize().applyQuaternion(D.spine_03.clone().invert()),up=.46*sm(-.05,.95,q.y)*sm(.25,.7,L0),fw=.34*sm(.80,1.02,L0)*sm(.2,.9,q.z)*cl(lt.w);if(up>.001||fw>.001){const o0=a0.clone();D['clavicle_'+s]=D.spine_03.clone().multiply(eul(0,-sd*(sf+fw),sd*(sh+up)));go('upperarm_'+s,'clavicle_'+s);a0.copy(X['upperarm_'+s]);tg.addScaledVector(a0.clone().sub(o0),1-cl(lt.w));X['upperarm_'+s]=a0}}
   const v=tg.clone().sub(a0),d=Math.min(v.length(),this.arm*.999),dir=v.clone().normalize();
   const a=Math.acos(cl((R.lu**2+d*d-R.lf**2)/(2*R.lu*d),-1,1));let pole=V(sd*sin(e),-cos(e)*.9,-.62).applyQuaternion(D.spine_03);pole.normalize();{let cw=0;for(const g of this.ct?.[S_]||[])if(g.f)cw=Math.max(cw,this._kw(g.w,t));if(cw>0&&lt.q){const m0=J['middle_01_'+s].clone().sub(J['hand_'+s]),hf=m0.clone().normalize().applyQuaternion(lt.q(m0,R.palm)),c2=a0.clone().addScaledVector(dir,d).addScaledVector(hf,-R.lf).sub(a0);c2.addScaledVector(dir,-c2.dot(dir));const sp=D.spine_03,uy=V(0,1,0).applyQuaternion(sp),ix=V(sd,0,0).applyQuaternion(sp);const L2=c2.length()/R.lf;if(L2>.02){c2.normalize();const a_=c2.dot(uy);if(a_>.25)c2.addScaledVector(uy,.25-a_);const b_=c2.dot(ix);if(b_<-.15)c2.addScaledVector(ix,-.15-b_);pole.lerp(c2,cw*.8*sm(.02,.35,L2))}}for(const g of this.el?.[S_]||[]){const w=this._kw(g.w,t);if(w>0&&g.dir)pole.lerp(c_(this,g.dir,t).normalize(),w)}}pole.addScaledVector(dir,-pole.dot(dir));if(pole.lengthSq()<1e-4)pole.set(0,0,-1);pole.normalize();const el=a0.clone().addScaledVector(dir,cos(a)*R.lu).addScaledVector(pole,sin(a)*R.lu),en=a0.clone().addScaledVector(dir,d),u=el.clone().sub(a0),f=en.clone().sub(el);let nn=u.clone().cross(f);if(nn.lengthSq()<1e-7)nn=pole.clone().cross(dir).negate();nn=dir.clone().cross(pole).negate();
   X['lowerarm_'+s]=el;X['hand_'+s]=en;D['upperarm_'+s]=arc(R.u,R.nn,u,nn);const w=p['w'+S_],fd=f.clone().normalize();let df=arc(R.f,R.nn,f,nn);D['lowerarm_'+s]=Q().setFromAxisAngle(fd,-sd*w[1]*.45).multiply(df);const hd=Q().setFromAxisAngle(fd,-sd*w[1]).multiply(df),pal=R.palm.clone().applyQuaternion(hd),ax=fd.clone().cross(pal).normalize();
   const lag=amp*(run?.1:.12)*-sin(PI*ph-1.0)*sd*af;D['hand_'+s]=Q().setFromAxisAngle(pal,sd*w[2]).multiply(Q().setFromAxisAngle(ax,w[0]+lag+.05)).multiply(hd);
   if(lt.wo>.001&&lt.q){const m0=J['middle_01_'+s].clone().sub(J['hand_'+s]),q=lt.q(m0,R.palm),h0=D['hand_'+s].clone();D['hand_'+s].slerp(q,cl(lt.wo));const rel=D['hand_'+s].clone().multiply(h0.invert()),tw_=2*Math.atan2(rel.x*fd.x+rel.y*fd.y+rel.z*fd.z,rel.w);D['lowerarm_'+s].premultiply(Q().setFromAxisAngle(fd,Math.atan2(sin(tw_),cos(tw_))*.42))}const cu=p['c'+S_],ix=p['i'+S_],th=p['t'+S_],FS=this._fshape(S_,t,D,X);['index','middle','ring','pinky'].forEach((n,j)=>{const c=j==0?ix:cl(cu*(1+.10*(j-1)));let q=D['hand_'+s];const fs=FS&&FS.f[j];if(R[n+'S'])q=q.clone().multiply(Q().setFromAxisAngle(R[n+'S'][0],R[n+'S'][1]*(1-mix(p['s'+S_],fs?fs[3]:0,FS?FS.w:0))));for(let m=1;m<4;m++){const am0=(c*[1.25,1.55,1.05][m-1]+.02*n1(s0+j,t*.6))*(m==1?1:.55+.45*c),am=fs?mix(am0,fs[m-1],FS.w):am0;q=q.clone().multiply(Q().setFromAxisAngle(R[n+m],am));D[`${n}_0${m}_${s}`]=q}});let q=D['hand_'+s].clone().multiply(Q().setFromAxisAngle(R.thumbS,mix(.56*(1-p['s'+S_]),FS?FS.th[3]:0,FS?FS.w:0)));for(let m=1;m<4;m++){q=q.clone().multiply(Q().setFromAxisAngle(R['thumb'+m],mix(th*[.45,.55,.6][m-1],FS?FS.th[m-1]:0,FS?FS.w:0)));D[`thumb_0${m}_${s}`]=q}}
  for(const S of['L','R']){const s=S=='L'?'l':'r',o=this.sock[S+'c'];if(!o.children.length)continue;const A=this._fshape(S,t,D,X)||{f:SHAPES.pinch.f,th:SHAPES.pinch.th},q=this._tip(s,0,A.f[0]).add(this._tip(s,4,A.th)).multiplyScalar(.5),y=this._pax(s,q),z=this.rest[s].palm.clone().addScaledVector(y,-this.rest[s].palm.dot(y)).normalize(),x=y.clone().cross(z);o.position.copy(q);o.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z))}
  // skirt / coat tails
  if(B.sk0a){const ip=D.pelvis.clone().invert(),Lb=J.sk0a.y-J.sk0b.y,lagX=-cl(r.a*.05,-.12,.12);const K=['l','r'].map(s=>{const a=X['calf_'+s].clone().sub(X['thigh_'+s]).applyQuaternion(ip),b=X['foot_'+s].clone().sub(X['calf_'+s]).applyQuaternion(ip),R=R_[s];return{ay:a.y/R.ltu,by:b.y/R.ltf,a:[a.x-R.tu.x*.6,a.z-R.tu.z],b:[b.x-R.tf.x,b.z-R.tf.z],lt:R.ltu,lf:R.ltf}});
   const SA=[],SB=[],SC=[];for(let i=0;i<8;i++){const f=i/8*2*PI,dx=sin(f),dz=cos(f);const zf=sm(.05,.55,Math.abs(dz)),sh_=(this.meta.hem??0)>this.hipRest*.80?(this.hemK??.80)*(1-lg)+.001:1;let hx=0,hz=0,gx=0,gz=0,uy=0,ug=0,lfm=0;for(let j=0;j<2;j++){const q=K[j],sd=j?-1:1,ax=q.a[0]/q.lt,az=q.a[1]/q.lt,lf=az>0?sm(.9,1.5,Math.acos(cl(-q.ay,-1,1)))*(dz>-.2?1:0):0,lfm_=(lfm=Math.max(lfm,lf)),w=mix(.60+.40*cl(dx*sd*1.8,-1,1),1,lf),bx=q.b[0]/q.lf,bz=q.b[1]/q.lf;if(ax*dx>0&&Math.abs(ax*dx*w)>Math.abs(hx))hx=ax*Math.abs(dx)*w;if((az*dz>0||lf>0)&&Math.abs(az*w)>Math.abs(hz)){hz=az*mix(zf,1,lf)*w;uy=(q.ay)*lf}if(bx*dx>0&&Math.abs(bx*dx*w)>Math.abs(gx))gx=bx*Math.abs(dx)*w;if(bz*dz>0&&Math.abs(bz*w)>Math.abs(gz))gz=bz*mix(zf,1,lf)*w}
     {const fz=Math.max(Math.abs(K[0].a[1])/K[0].lt*(dx>0?1:.3),Math.abs(K[1].a[1])/K[1].lt*(dx<0?1:.3));hx+=dx*fz*.20*(1-p.abs)}const wv=amp*.045*sin(2*PI*ph-1.1+f),ez=(1-p.abs)*(dz>-.4?.04:.015);hx=hx*1.1+dx*(ez+wv*.6);hz=hz*1.12+dz*(ez+wv*.6)+lagX*.8+.008*sin(t*.8);gx=gx*.8+dx*(wv*1.4+.01);gz=gz*(uy?1:.8)+dz*(wv*1.4+.01)+lagX*1.5;if(sh_<1){hx*=sh_;hz*=sh_;gx*=sh_;gz*=sh_;if(uy>0)uy=0}
     let af=1-lfm*mix(.24,.04,p.abs)*(1-Math.pow(cl(dz),1.3))*(1-lg);
     const tilt=(x,z,up,min)=>{let m=Math.hypot(x,z);if(m<1e-4&&!(min>0))return[[0,0],0];let g=up>-.35&&up!=0?Math.atan2(m,-up)+.20*p.abs*sm(.02,.34,up):Math.asin(cl(m,0,.99));if(min>g){const f_=sm(0,1,(min-g)/.4);x=mix(x/(m||1),dx,f_);z=mix(z/(m||1),dz,f_);m=Math.hypot(x,z)||1;g=min}return[[x/m*g*af,z/m*g*af],g*af]};
     const La=J.sk0a.y-J.sk0b.y,Lc=Math.max(.05,J.sk0b.y-(this.meta.hem??.1)),hp=X.pelvis.y-.015,sb=1-.62*(uy?sm(.05,.6,Math.abs(hz)):0)*(sh_==1?1:0)-.40*lg*(sh_==1?1:0),ga=sh_==1&&hp<La?Math.acos(cl(hp/La,.02,1)):0,[qa,aa]=tilt(hx,hz,uy,(1-lg)*ga*.78),hb=hp-La*cos(aa),gb=(1-lg)*(hb<Lc?Math.acos(cl(hb/Lc,.02,1))*.62:0);
     SA[i]=qa;af=1;SB[i]=tilt(gx,gz,0,gb)[0];SC[i]=sb}
   // neighbours pull on each other: no petals, no single peaks
   const sm8=A=>A.map((v,i)=>{const a=A[(i+7)%8],b=A[(i+1)%8],m=[(a[0]+b[0])/2,(a[1]+b[1])/2],lv=Math.hypot(...v),lm=Math.hypot(...m),w=lv>=lm?mix(.16,.03,p.abs):.55;return[mix(v[0],m[0],w),mix(v[1],m[1],w)]}),rq=v=>{const g=Math.hypot(...v);return g<1e-5?Q():Q().setFromAxisAngle(V(-v[1]/g,0,v[0]/g),Math.min(g,1.50+.75*p.abs))};const A2=sm8(SA),B2=sm8(sm8(SB));for(let i=0;i<8;i++){D[`sk${i}a`]=D.pelvis.clone().multiply(rq(A2[i]));D[`sk${i}b`]=D.pelvis.clone().multiply(rq(B2[i]));const o=B[`sk${i}b`];if(o)o.scale.set(SC[i],1,SC[i])}}
  if(B.brL0){const hv=(tt)=>{let y=0;for(const[q,u]of this._track('look',tt)){const f=q.t<-1e7;y=mix(y,ang(q)[0],f?1:act((u*q.blend-.07)/q.blend,.6))}return y},vy=cl((hv(t)-hv(t-.14))*.55,-.35,.35),up=eul(0,r.yaw*0,0),ch=D.spine_03;for(const S_ of['L','R'])for(let i=0;i<4;i++){const w=i/3,sg=S_=='L'?1:-1,sw_=amp*.10*w*sin(2*PI*ph-1.2-i*.5)+.012*w*sin(t*1.1+i+sg),hd_=[.55,.22,.05,0][i];D['br'+S_+i]=ch.clone().slerp(D.head,hd_).slerp(up,.35*w*(1-L)*(1-lg)).multiply(eul(sw_-cl(r.a*.05,-.1,.1)*w,0,-vy*w+amp*.03*w*sin(PI*ph)))}}
  // write bones
  for(const n in D){const b=B[n];if(!b)continue;const pn=b.parent.name,pq=D[pn];b.quaternion.copy(pq?pq.clone().invert().multiply(D[n]):D[n])}
  B.pelvis.position.copy(X.pelvis);
  // eyes: gaze direction in head space
  const sac=i=>{const T_=.9+h1(s0)*.4,q=t/T_,k0=Math.floor(q),f=q-k0,e=sm(0,.06,f);return mix(h1(k0*7.7+i*31+s0)-.5,h1((k0+1)*7.7+i*31+s0)-.5,0)*0+mix(h1((k0-1)*7.7+i*31+s0),h1(k0*7.7+i*31+s0),e)*2-1};
  const hq=D.head.clone().invert(),G=V(0,0,1).applyQuaternion(eul(eP,eY,0).premultiply(this._B0||Q())).applyQuaternion(hq);let gy=cl(Math.atan2(G.x,G.z)+em.gaze[0]+sac(1)*.018,-.60,.60),gp=cl(-Math.asin(cl(G.y,-1,1))+em.gaze[1]+sac(2)*.010,-.36,.46);{let lk=null;for(const q of this.tr.look)if(q.t<=t)lk=q.at;if(!lk)gp=mix(gp,em.gaze[1]+.03,Math.max(.9*lg,.6*L))}/* nothing to look at: bent or lying heads look straight ahead of the face */
  // both eyes converge on one point in space
  {const L=J.eyeL,R=J.eyeR,md=L.clone().add(R).multiplyScalar(.5),P=V(0,0,1).applyQuaternion(eul(gp,gy,0)).multiplyScalar(Math.max(.28,eD)).add(md);for(const[n,e]of[['eyeL',L],['eyeR',R]]){const d=P.clone().sub(e);B[n].quaternion.copy(eul(-Math.atan2(d.y,Math.hypot(d.x,d.z))+(this.gaze??this.meta.gaze??.06),Math.atan2(d.x,d.z)+(n=='eyeL'?1:-1)*(this.meta.gazeX??0),0))}}
  // face
  const m={},A=(n,w)=>{if(w)m[n]=(m[n]||0)+w};const mouthDamp=1-.55*spk;for(const n in em.m)if(n!='lid')A(n,em.m[n]*(/smile|frown|MM|AA|EE|stretch|sneer/.test(n)?(n=='AA'||n=='MM'||n=='EE'?1-spk:mouthDamp):1));for(const n in sp.w)A(n,sp.w[n]*({AA:.66,OO:.68,L:.85}[n]??1));
  A('browUpL',spk*.16*Math.max(0,n1(s0+21,t*1.4)));A('browUpR',spk*.16*Math.max(0,n1(s0+22,t*1.4)));A('browUpL',cl(-gp*.6,0,.3));A('browUpR',cl(-gp*.6,0,.3));
  if(fx.cough)A('AA',fx.cough*.8);if(fx.laugh){A('smile',fx.laugh);A('AA',fx.laugh*.30*(.6+.4*sin(t*29)));A('squint',fx.laugh*.5)}if(fx.cry){A('browSad',fx.cry*.26);A('frown',fx.cry*.14);A('squint',fx.cry*.10)}
  let bl=cl(this.lid??this.meta.lid??.10)+(em.m.lid||0)+cl(gp*.62,-.16,.30)-.10*(em.m.wide||0);const bk=this._blink(t);for(const s of['L','R']){const b=cl(Math.max(mix(bl,1,bk),fx.eyes));m['blink'+s]=b;m['mid'+s]=4*b*(1-b)}A('wide',cl(-gp*1.6-.1,0,.5));if(m.wide)m.wide*=1-bk;if(m.squint)m.squint*=1-bk;if(bk>.01){if(m.browSad)m.browSad*=1-.6*bk;if(m.browUpL)m.browUpL*=1-.6*bk;if(m.browUpR)m.browUpR*=1-.6*bk}if(this.hatOn)m.hat=1;if(this.wearV)m.wear=this.wearV;if(this.override)Object.assign(m,this.override);
  this._tears(t,fx,D,X);
  for(const M of this.M){const d=M.morphTargetDictionary,I=M.morphTargetInfluences;for(const n in d)I[d[n]]=cl(m[n]||0,0,1.5)}
  this.D=D;this.X=X;this.group.updateMatrixWorld(true);this._ut=t;if(this.capo)CT._cap(this,t);return this}
 /* fx tracks: shiver cry(wet eyes+tears) eyes(closure) laugh ; cough events */
 fx(name,level=1,o={}){(this.sc??={});(this.sc[name]??=[]).push({t:o.t??-1e8,v:level,blend:o.blend??.5});this.sc[name].sort((a,b)=>a.t-b.t);return this}
 /* 0..1 hardship: thinner cheeks + wind-burn (ada_*) */
 wear(v){this.wearV=v;const m=this.skinMesh?.material;if(m)(m.userData.wear??={value:0}).value=v;return this}
 shiver(l,o){return this.fx('shiver',l,o)}cry(l,o){return this.fx('cry',l,{blend:1.2,...o})}eyes(l,o){return this.fx('eyes',l,o)}laugh(l,o){return this.fx('laugh',l,o)}
 cough(t,power=1){(this.cg??=[]).push({t,power});return this}
 _sc(n,t){let v=0;for(const k of(this.sc?.[n]||[])){if(k.t>t)break;v=mix(v,k.v,k.t<-1e7?1:sm(0,1,(t-k.t)/k.blend))}return v}
 _fx(t){const s=this._sc('shiver',t),l=this._sc('laugh',t),c=this._sc('cry',t);let sp=0,hd=0,cg=0;for(const q of(this.cg||[]))for(let i=0;i<3;i++){const u=t-q.t-i*.34;if(u>-.18&&u<.5){const w=u<0?-.35*sin(PI*(u+.18)/.18):Math.exp(-u*9)*sm(0,.05,u);sp+=w*.20*q.power*(1-.2*i);hd+=w*.22*q.power;cg=Math.max(cg,w*q.power)}}
  if(l){sp+=l*(.05+.028*sin(t*27));hd+=l*(-.05+.03*sin(t*27+.8))}if(c){const q=(t*.42+this.seed*.13)%1,b=q<.18?sin(q/.18*PI)*(.5+.5*sin(t*38)):0;sp+=c*(.05-.035*b);hd+=c*(.07-.03*b)}
  return{sp,hd,jit:s*(.010*sin(t*61)+.008*sin(t*83+1))*(.6+.4*n1(this.seed,t*2)),cough:cg,laugh:l,cry:c,eyes:this._sc('eyes',t)}}
 _late(L,X,D){let w=0,p=V(),wo=0,q=null;for(const e of L){const n=w*(1-e.e)+e.w*e.e;if(e.w&&e.e>0){const z=typeof e.p=='function'?e.p(X,D,this):V(...e.p);p.lerp(z,cl(e.w*e.e/Math.max(n,1e-6)))}w=n;const m=wo*(1-e.e)+e.wo*e.e;if(e.wo&&e.e>0){const F=typeof e.f=='function'?e.f(X,D,this):V(...e.f),N=typeof e.n=='function'?e.n(X,D,this):V(...(e.n||[0,-1,0])),a=cl(e.wo*e.e/Math.max(m,1e-6)),o=q;q=(m0,pal)=>{const t1=basis(F,N).multiply(basis(m0,pal).invert());return o?o(m0,pal).slerp(t1,a):t1}}wo=m}return{w,p,wo,q}}
 _shoulders(D,X,p,em){const Y={...X};for(const s of['l','r']){const i=s=='l'?0:1,sd=i?-1:1,q=D.spine_03.clone().multiply(eul(0,-sd*p.shf[i],sd*(p.sh[i]+em.sh)));Y['clavicle_'+s]=X.spine_03.clone().add(this.J['clavicle_'+s].clone().sub(this.J.spine_03).applyQuaternion(D.spine_03));Y['upperarm_'+s]=Y['clavicle_'+s].clone().add(this.J['upperarm_'+s].clone().sub(this.J['clavicle_'+s]).applyQuaternion(q))}return Y}
 /* tool: object whose origin is at the rear grip, +z along the barrel/handle, +y up */
 tool(obj,o={}){this.tl={obj,fore:.27,butt:.30,...o};this.group.add(obj);return this}
 rifle(obj,o){return this.tool(obj,o)}
 _tool(D,X){const T_=this.tl;if(!T_)return;const r=this._rf;T_.obj.visible=T_.off?false:r.w>.02;if(r.w>.02){T_.obj.position.copy(r.p);const x=r.u.clone().cross(r.d).normalize(),y=r.d.clone().cross(x);T_.obj.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,r.d))}}
 w2r(w){const r=this._r,c=cos(r.yaw),n=sin(r.yaw),dx=w[0]-r.x,dz=w[2]-r.z;return V(c*dx-n*dz,w[1],n*dx+c*dz).divideScalar(this.scale)}
 dir2r(d){const r=this._r,c=cos(r.yaw),n=sin(r.yaw);return V(c*d[0]-n*d[2],d[1],n*d[0]+c*d[2])}
 /* face landmarks in head space */
 face(n){const L=this.J.eyeL,R=this.J.eyeR,e=L.x-R.x,m=L.clone().add(R).multiplyScalar(.5).sub(this.J.head);return m.add(V(...{eyes:[0,0,.45],mouth:[0,-1.05,.62],chin:[0,-1.62,.50],brow:[0,.45,.55],cheekL:[.62,-.62,.35],cheekR:[-.62,-.62,.35],earL:[1.35,-.35,-1.0],earR:[-1.35,-.35,-1.0]}[n]).multiplyScalar(e))}
 at(n){if(!this._D)this.update(this.t0);const v=this.face(n).applyQuaternion(this._D.head).add(this._X.head);return v.applyMatrix4(this.group.matrixWorld)}
 _tears(t,fx,D,X){if(!fx.cry&&!this.tm)return;if(!this.tm){const M=new T.MeshPhysicalMaterial({color:0xdfe9f2,roughness:.04,transparent:true,opacity:.20,clearcoat:1,clearcoatRoughness:.03,metalness:0,depthWrite:false}),g=new T.SphereGeometry(1,10,8);this.tm=[];for(let i=0;i<4;i++){const m=new T.Mesh(g,M);m.frustumCulled=false;this.B.head.add(m);this.tm.push(m)}}
  const e=this.J.eyeL.x-this.J.eyeR.x,pa=this.meta.tears;this.tm.forEach((m,i)=>{const sd=i%2?-1:1,path=pa&&pa[i%2];if(!path){m.visible=false;return}
   if(i>1){m.visible=fx.cry>.15;const p=V(...path[0]).sub(this.J.head),w=cl(fx.cry*1.2);p.y+=.100*e;p.x-=sd*.03*e;p.z+=.012*e;m.position.copy(p);m.rotation.z=-sd*.10;m.scale.set(.115*e*w,.0085*e,.012*e);return}
   const per=9+h1(this.seed*1.3)*2,ph=t/per+h1(this.seed*3.1)+i*.53,q=ph%1,on=fx.cry>(i?.72:.28);if(!on||q>.62){m.visible=false;return}m.visible=true;const u=cl(q<.16?q*.30:.048+(q-.16)*2.08),f=u*(path.length-1),a=Math.min(path.length-2,Math.floor(f)),b=f-a,p=V(...path[a]).lerp(V(...path[a+1]),b).sub(this.J.head);m.position.copy(p);const w=.026*e*cl(q*14)*(1-sm(.88,1,u));m.scale.set(w,w*(1.25+1.5*sm(.06,.3,u)),w*.55)});LOOK.wet&&0}
 _busy(S,p){const h=p['h'+S];return Math.hypot(h[1]+.96,h[2]-.08)*2.2}
}
