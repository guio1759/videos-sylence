// Quadrupeds. Same spirit as char.js: declare path/look/pose/fx once, then update(t) in any order.
import * as T from 'three';import{GLTFLoader}from'three/examples/jsm/loaders/GLTFLoader.js';import{Char,H}from'./char.js';
const{V,Q,cl,sm,mix,h1,n1,act,eul,arc,prep}=H,PI=Math.PI,sin=Math.sin,cos=Math.cos;
const FILE={vic:['vic',1],kitten:['vic',.62],bear:['bear',1],cub:['bear',.80],dog:['dog',1],fox:['fox',1]};
/* params (lengths in units of hip height `sc`):
 hy hip height factor; hp/hr/hyw pelvis pitch(+ = front down)/roll/yaw; sp,ch spine/chest pitch; sy,cy lateral bend; nk neck pitch; hd [pitch,yaw,roll] absolute head; jaw;
 ear [back 0..1, spread]; tl [base pitch, curl per joint, side per joint, swish amp, swish speed]; F/H = [x,y,z] paw offsets, Fl.. per leg; dgF,dgH legs dangle; lid */
const P0={hy:1,hp:0,hr:0,hyw:0,sp:0,ch:0,sy:0,cy:0,nk:0,ny:0,hd:[0,0,0],jaw:0,ear:[0,0],tl:[-.10,.02,0,.10,1.1],fl:[0,0,0],fr:[0,0,0],hl:[0,0,0],hr_:[0,0,0],pF:0,pH:0,dgF:0,dgH:0,lid:.08,z:0,x:0,br:1};
const cat=(c)=>c.id=='vic';
export const APOSES={
 stand:(t,c)=>({hd:[.04,0,0]}),
 alert:(t,c)=>({hd:[-.05,0,0],nk:-.25,ear:[-.1,0],tl:cat(c)?[.9,-.15,0,.05,1]:[0,0,0,.05,1],lid:.02}),
 sit:(t,c)=>({hy:.44,hp:-.80,sp:.10,ch:.16,nk:.25,hd:[.02,0,0],hl:[.06,0,.30],hr_:[-.06,0,.30],fl:[-.02,0,-.30],fr:[.02,0,-.30],pH:0,tl:[.72,-.04,.30,.06,.9]}),
 lie:(t,c)=>({hy:.40,hp:.02,sp:.02,ch:.0,nk:-.25,hd:[.06,0,0],hl:[.12,0,.30],hr_:[-.12,0,.30],fl:[0,0,.34],fr:[0,0,.34],pF:.0,tl:[.0,0,.22,.05,.8]}),
 flat:(t,c)=>({hy:.38,hp:.10,sp:.05,ch:.05,nk:.10,hd:[.10,0,0],ear:[1,.4],hl:[.10,0,.32],hr_:[-.10,0,.32],fl:[.02,0,.24],fr:[-.02,0,.24],tl:[-.05,.02,.30,.02,1],lid:-.05,br:2.2}),
 curl:(t,c)=>({hy:.37,hr:.18,hyw:-.45,sy:.62,cy:.66,ny:.75,sp:.04,ch:.10,nk:.42,hd:[.62,1.75,.35],ear:[.15,0],hl:[-.02,0,.42],hr_:[-.30,0,.42],fl:[.34,0,-.42],fr:[.30,0,-.38],tl:[.02,0,-.72,.02,.4],lid:1,br:.7}),
 startle:(t,c)=>({hy:1.10,hp:-.42,sp:.46,ch:.42,nk:-.35,hd:[.02,0,0],ear:[1,.5],hl:[0,0,.30],hr_:[0,0,.30],fl:[0,0,-.18],fr:[0,0,-.18],tl:[1.15,.10,0,.03,9],jaw:.45,lid:-.1,br:2.5}),
 crouch:(t,c)=>({hy:.62,hp:.06,sp:-.04,ch:.0,nk:.05,hd:[.08,0,0],hl:[.03,0,.18],hr_:[-.03,0,.10],fl:[0,0,.12],fr:[0,0,.02],ear:[-.1,0],tl:[-.25,.10,0,.20,3.2],lid:.02}),
 groom:(t,c)=>{const l=sin(t*7.5),on=sm(-.4,.1,sin(t*.9+c.seed));return{...APOSES.sit(t,c),hd:[.52+.13*l*on,.32,.18],nk:.52,ny:.12,fr:[.20,.62+.05*l*on,-.16],jaw:.12+.10*Math.max(0,l)*on,lid:.62}},
 lookUp:(t,c)=>({...APOSES.sit(t,c),hd:[-.55,0,.06],nk:-.05}),
 sniff:(t,c)=>({nk:.55,hd:[.62+.03*sin(t*9),.10*sin(t*1.3),0],sp:.06,ch:.12,jaw:.0,ear:[-.05,0],fl:[0,0,.06]}),
 sniffAir:(t,c)=>({nk:-.30,hd:[-.30+.05*sin(t*6.5),.16*sin(t*.8),.03],jaw:.03,ch:-.05}),
 rear:(t,c)=>({hy:1.12,hp:-1.22,sp:-.05,ch:.05,nk:.62,hd:[.08,0,0],dgF:1,fl:[-.05,.42,.36],fr:[.05,.36,.40],hl:[.05,0,.14],hr_:[-.05,0,.05],tl:[-.4,0,0,0,1]}),
 drag:(t,c)=>({hy:.90,hp:.10,nk:.72,hd:[.74,0,.10*sin(t*3)],jaw:.18,sp:.03}),
 headIn:(t,c)=>({hy:.80,hp:.30,sp:.12,ch:.22,nk:.95,hd:[.95,0,.05*sin(t*4)],fl:[0,0,.05],ear:[.35,.2],tl:[.7,-.1,0,.22,2.2]}),
 pet:(t,c)=>({...APOSES.sit(t,c),hd:[-.12+.06*sin(t*2.2),.10*sin(t*1.1),.20*sin(t*1.1)],lid:.80,ear:[.12,0]}),
 rub:(t,c)=>({hd:[.10,.35*sin(t*1.4),.38*sin(t*1.4)],hr:.10*sin(t*1.4),tl:[1.35,-.12,0,.12,1.4],lid:.45}),
 held:(t,c)=>({hy:1,hp:-.55,sp:.18,ch:.18,sy:.10,nk:-.10,hd:[.02,.12,0],dgF:1,dgH:1,fl:[.02,.18,.16],fr:[-.02,.18,.16],hl:[0,.22,.28],hr_:[0,.22,.28],tl:[-.95,.12,0,.10,.9],lid:.25}),
 harness:(t,c)=>({hd:[.10,0,0],nk:.18,ch:.05,tl:[-.1,.02,0,.12,3]}),
 sleep:(t,c)=>APOSES.curl(t,c)};
const GA={walk:{S:1.55,du:.64,o:{hl:0,fl:.23,hr_:.5,fr:.73},h:.16,b:.018},trot:{S:2.3,du:.46,o:{hl:0,fr:.02,hr_:.5,fl:.52},h:.26,b:.05},gallop:{S:4.0,du:.30,o:{hl:0,hr_:.11,fl:.44,fr:.56},h:.40,b:.10}};
const cache={};
export async function loadAnimal(id,o={}){const[f,s]=FILE[id]||[id,1],url=(o.base??'out/')+f+'.glb'+(o.bust?'?'+Math.random():'');cache[url]??=fetch(url).then(r=>r.arrayBuffer());const g=await new GLTFLoader().parseAsync((await cache[url]).slice(0),'');return new Animal(f,g,{...o,scale:(o.scale??1)*s,name:id})}
export class Animal{
 constructor(id,g,o){prep(g);this.id=id;this.group=g.scene;this.seed=o.seed??[...(o.name||id)].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7)%97;this.scale=o.scale;this.meta=g.scene.userData.sc?g.scene.userData:g.asset.extras;this.sc=this.meta.sc;this.k=this.sc;this.hW=.2;g.scene.scale.setScalar(this.scale);g.scene.updateMatrixWorld(true);
  this.B={};this.J={};g.scene.traverse(b=>{if(b.isMesh)this[b.name+'Mesh']=b;else if(b!==g.scene&&(b.isBone||(b.parent&&(this.B[b.parent.name]||b.name=='root'))))this.B[b.name]=b});for(const n in this.B)this.J[n]=V().setFromMatrixPosition(this.B[n].matrixWorld).divideScalar(this.scale);
  this.R={};for(const[s,sd]of[['l',1],['r',-1]])for(const f of['f','h']){const J=this.J,a=J[f+'a'+s],b=J[f+'b'+s],c=J[f+'c'+s],p=J[f+'ct'+s],u=b.clone().sub(a),w=c.clone().sub(b),ax=V(1,0,0);this.R[f+s]={u,w,lu:u.length(),lw:w.length(),n:ax,cp:c.clone().sub(p),p}}
  this.sock={};for(const[n,b,p]of[['mouth','jaw',V(0,-.0,.30*this.sc)],['back','chest',V(0,.30*this.sc,0)]]){const q=new T.Object3D();q.position.copy(p);this.B[b].add(q);this.sock[n]=q}
  this.tr={pose:[{t:-1e9,name:o.pose||'stand',o:{},blend:1}],look:[{t:-1e9,at:null,blend:1}]};this.f=[];this.place(0,0,0)}
 pose(name,o={}){this.tr.pose.push({t:o.t??-1e8,name,o,blend:o.blend??.6});this.tr.pose.sort((a,b)=>a.t-b.t);return this}
 setPose(n,o={}){this.tr.pose=[this.tr.pose[0]];return this.pose(n,o)}
 look(at,o={}){this.tr.look.push({t:o.t??-1e8,at,blend:o.blend??.4,w:o.w??1});this.tr.look.sort((a,b)=>a.t-b.t);return this}
 /* fx: ears {t,back,yaw}, eyes(closure), jaw, tail(speed factor) as eased tracks */
 fx(n,v,o={}){this.f.push({n,v,t:o.t??-1e8,blend:o.blend??.25});this.f.sort((a,b)=>a.t-b.t);return this}
 ears(v,o){return this.fx('ears',v,o)}earYaw(v,o){return this.fx('earYaw',v,o)}eyes(v,o){return this.fx('eyes',v,o)}jaw(v,o){return this.fx('jaw',v,o)}
 _f(n,t,d=0){let v=d;for(const k of this.f)if(k.n==n&&k.t<=t)v=mix(v,k.v,k.t<-1e7?1:sm(0,1,(t-k.t)/k.blend));return v}
 place(x,z,yaw=0){return this.path([{t:0,x,z,yaw}])}
 path(K,o={}){Char.prototype.path.call(this,K,{...o,gait:'walk'});this.ga=GA[o.gait||'walk'];this.St=this.ga.S*this.sc*this.scale*(o.stride??1);this.back=o.back?PI:0;this.D=this.S[this.S.length-1].d;return this}
 _root(t){const r=Char.prototype._root.call(this,t);r.yaw+=this.back;return r}
 _at(d,t){const S=this.S;if(d<=0)return{...S[0],yaw:S[0].yaw+this.back};if(d>=this.D){const e=S[S.length-1];return{x:e.x,z:e.z,yaw:e.yaw+this.back}}let a=0,b=S.length-1;while(b-a>1){const m=a+b>>1;S[m].d<d?a=m:b=m}const f=(d-S[a].d)/(S[b].d-S[a].d||1);return{x:mix(S[a].x,S[b].x,f),z:mix(S[a].z,S[b].z,f),yaw:mix(S[a].yaw,S[b].yaw,f)+this.back}}
 at(b,p=[0,0,0]){return V(...p).multiplyScalar(this.sc).applyMatrix4(this.B[b].matrixWorld)}
 update(t){const J=this.J,B=this.B,sc=this.sc,r=this._r=this._root(t),D={},X={};this.group.position.set(r.x,this.lift??0,r.z);this.group.rotation.y=r.yaw;
  // pose fold with overlap between body parts
  const lag={hy:0,hp:0,sp:.05,ch:.08,nk:.12,hd:[.14],ear:[.0],tl:[.2],lid:.0},E=[];for(const k of this.tr.pose){if(k.t>t)break;E.push([k,{...P0,...(APOSES[k.name]||APOSES.stand)(t,this,{...k.o,t0:k.t})}])}
  const p={};let mv=0;for(const g in P0){let v=null;for(const[k,q]of E){const l=lag[g],d=(Array.isArray(l)?l[0]:l||.04)*k.blend,u=k.t<-1e7?1:(t-k.t-d)/k.blend,e=/^[fh][lr]/.test(g)?sm(0,1,u):act(u,.8);if(g=='fl'&&u>0&&u<1)mv=Math.max(mv,sin(PI*u));v=v===null?q[g]:Array.isArray(v)?v.map((x,i)=>mix(x,q[g][i],e)):mix(v,q[g],e)}p[g]=v}
  const S=this.St,vn=this.ga==GA.gallop?2.6:this.ga==GA.trot?1.4:.7,amp=cl(r.v/(vn*S)*1.0,0,1),mvg=this.D>.02?sm(0,.35,amp):0,ph=r.d/S,G=this.ga,gal=G==GA.gallop?1:0,w2=2*PI;
  const br=sin(t*w2*.33*p.br+this.seed)*.5+.5;
  const bounce=(gal?.085*sin(w2*ph+.6):G.b*cos(2*w2*ph))*mvg,pit=gal?.20*sin(w2*ph+2.2)*mvg:.02*sin(2*w2*ph)*mvg,sway=(1-gal)*.035*sin(w2*ph)*mvg;
  D.pelvis=eul(p.hp+pit,p.hyw+sway*1.4,p.hr+sway);D.spine=D.pelvis.clone().multiply(eul(p.sp-(gal?.34*sin(w2*ph+2.6)*mvg:0),p.sy-sway*1.6,-sway*.7));D.chest=D.spine.clone().multiply(eul(p.ch-(gal?.16*sin(w2*ph+3.0)*mvg:0)-.012*br,p.cy-sway*1.6,-sway*.6));
  X.pelvis=V(p.x*sc,(J.pelvis.y)*p.hy+bounce*sc-.03*mvg*sc,J.pelvis.z+p.z*sc);const go=(c,q)=>X[c]=X[q].clone().add(J[c].clone().sub(J[q]).applyQuaternion(D[q]));go('spine','pelvis');go('chest','spine');go('neck','chest');
  // look: eyes first, head after
  const ang=k=>{if(!k.at)return[0,0,0];const a=typeof k.at=='function'?k.at(t):k.at,dx=a[0]-r.x,dz=a[2]-r.z,c=cos(r.yaw),n=sin(r.yaw),h=X.neck,x=(c*dx-n*dz)/this.scale-h.x,z=(n*dx+c*dz)/this.scale-h.z-.3*sc,y=a[1]/this.scale-h.y-.2*sc;return[cl(Math.atan2(x,z),-1.9,1.9)*k.w,-Math.atan2(y,Math.hypot(x,z))*k.w,k.w]};
  let ly=0,lp=0,lw=0,ey=0,ep=0;for(const k of this.tr.look){if(k.t>t)break;const a=ang(k),f=k.t<-1e7,e=f?1:act((t-k.t-.06)/k.blend,.5),q=f?1:sm(0,.09,t-k.t);ly=mix(ly,a[0],e);lp=mix(lp,a[1],e);lw=mix(lw,a[2],e);ey=mix(ey,a[0],q);ep=mix(ep,a[1],q)}
  const nod=G==GA.walk?.05*sin(2*w2*ph+.8)*mvg:0,hY=mix(p.hd[1],ly*.9,lw)+.03*n1(this.seed,t*.4)*(1-p.lid*.9),hP=mix(p.hd[0],p.hd[0]*.35+lp*.85,lw)+nod+.02*n1(this.seed+1,t*.5)*(1-p.lid*.9);
  D.neck=D.chest.clone().multiply(eul(p.nk,p.ny,0)).slerp(eul(hP,hY,p.hd[2]),.30+.15*lw);D.head=eul(hP,hY,p.hd[2]+.03*n1(this.seed+2,t*.35)*(1-p.lid*.9));go('head','neck');
  const jw=Math.max(p.jaw,this._f('jaw',t));D.jaw=D.head.clone().multiply(eul(jw*.75,0,0));
  // ears: independent flicks
  const eb=mix(p.ear[0],1,this._f('ears',t)),eYw=this._f('earYaw',t);for(const[s,sd]of[['l',1],['r',-1]]){const q=t*.31+this.seed*.7+sd*.23,i=Math.floor(q),u=(q-i)*3.2,fl=h1(i+sd*9+this.seed)>.5&&u<.5?sin(u/.5*PI)*sin(u*40)*.25:0;D['ear'+s]=D.head.clone().multiply(eul(-eb*1.0,sd*(.0+eb*.55)+eYw*.9+fl,-sd*(p.ear[1]*.6+eb*.35)))}
  // tail
  let q=D.pelvis;for(let i=0;i<this.meta.nT;i++){const sw=p.tl[3]*sin(t*p.tl[4]*2.2-i*.62+this.seed)*(i==0?.7:1)+.10*mvg*sin(w2*ph-i*.5);q=q.clone().multiply(eul(i==0?p.tl[0]-p.hp*.75*(p.dgH?0:1):p.tl[1]+(gal?.06*sin(w2*ph-i*.7)*mvg:0),p.tl[2]*(i==0?.6:1)+sw,0));D['t'+i]=q}
  // legs
  const rest=(n,f)=>{const R=this.R[n];return R.p};for(const[n,key,f,s]of[['fl','fl','f','l'],['fr','fr','f','r'],['hl','hl','h','l'],['hr','hr_','h','r']]){const R=this.R[n],par=f=='f'?'chest':'pelvis',jn=f+'a'+s;go(jn,par);const o=p[key],a0=X[jn];
   let tg=R.p.clone().add(V(o[0],o[1],o[2]).multiplyScalar(sc)),pt=f=='f'?p.pF:p.pH,lift=0;
   if(this.D>.02){const off=G.o[key],P=ph+off,k0=Math.floor(P),fr=P-k0,dp=k=>cl((k-off+G.du/2)*S,0,this.D),u=cl((fr-G.du)/(1-G.du)),e=u*u*(3-2*u),d=mix(dp(k0),dp(k0+1),fr<G.du?0:e),A=this._at(d,t),lx=(R.p.x+o[0]*sc)*(1-.22*gal*mvg),lz=R.p.z+o[2]*sc,c=cos(A.yaw),m=sin(A.yaw),wx=A.x+(c*lx+m*lz)*this.scale-r.x,wz=A.z+(-m*lx+c*lz)*this.scale-r.z,cr=cos(r.yaw),sr=sin(r.yaw),g=V((cr*wx-sr*wz)/this.scale,tg.y,(sr*wx+cr*wz)/this.scale);lift=fr>G.du?sin(PI*u)*G.h*sc*sm(0,.25,amp):0;const w=sm(this.S[0].t,this.S[0].t+.05,t)*(1-sm(this.t1-.25,this.t1+.18,t));tg.lerp(g,w);tg.y+=lift*w+(1-w)*0;if(fr>G.du)pt+=(f=='f'?.95:.75)*sin(PI*Math.pow(u,.7))*w*(1+.4*gal);else pt+=(f=='h'?.35:.12)*sm(.7,1,fr/G.du)*w}
   if(mv>.01&&Math.hypot(o[0],o[2])>.01)tg.y+=.05*sc*mv*((n=='fl'||n=='hr')?1:.6);
   const dg=f=='f'?p.dgF:p.dgH;if(dg>0){const h=a0.clone().add(R.p.clone().sub(J[jn]).multiplyScalar(.96).add(V(o[0],o[1],o[2]).multiplyScalar(sc)).applyQuaternion(Q().slerp(D[par],.35)));h.y+=.02*sc*sin(t*1.3+(s=='l'?1:0));tg.lerp(h,dg);pt+=.55*dg}
   const qc=eul(pt,(this.D>.02?0:0),0),c0=tg.clone().add(R.cp.clone().applyQuaternion(qc)),v=c0.clone().sub(a0),Lm=(R.lu+R.lw)*.998,d=Math.min(v.length(),Lm),dir=v.normalize(),A=Math.acos(cl((R.lu**2+d*d-R.lw**2)/(2*R.lu*d),-1,1)),pole=(f=='f'?V((s=='l'?.12:-.12),0,-1):V((s=='l'?.22:-.22),.15,1)).applyQuaternion(Q().slerp(D[par],.5)),nr=dir.clone().cross(pole).normalize(),pe=nr.clone().cross(dir).normalize(),kn=a0.clone().addScaledVector(dir,cos(A)*R.lu).addScaledVector(pe,sin(A)*R.lu),en=a0.clone().addScaledVector(dir,d);
   const r0=R.u.clone().cross(f=='f'?V(0,0,-1):V(0,0,1)).normalize(),r1=R.w.clone().cross(f=='f'?V(0,0,-1):V(0,0,1)).normalize(),n0=r0;D[jn]=arc(R.u,n0,kn.clone().sub(a0),nr);D[f+'b'+s]=arc(R.w,n0,en.clone().sub(kn),nr);D[f+'c'+s]=qc}
  // eyes and lids
  const G2=V(0,0,1).applyQuaternion(eul(ep,ey,0)).applyQuaternion(D.head.clone().invert()),gy=lw>.01?cl(Math.atan2(G2.x,G2.z),-.45,.45)*lw:.05*n1(this.seed+5,t*.7),gp=lw>.01?cl(-Math.asin(cl(G2.y,-1,1)),-.3,.35)*lw:0;
  const i=Math.floor(t/3.7),bk=(()=>{let b=0;for(let k=i-1;k<=i;k++){const u=t-(k*3.7+h1(k*2.3+this.seed)*2.6);if(u>0&&u<.30)b=Math.max(b,u<.09?u/.09:1-(u-.09)/.21)}return b})(),cl_=Math.max(mix(cl(p.lid+.0+gp*.4,0,1),1,bk),this._f('eyes',t));
  for(const s of['l','r']){D['eye'+s]=D.head.clone().multiply(eul(gp,gy,0));D['lid'+s]=D.head.clone().multiply(eul(-1.0+Math.min(cl_,1)*1.62,0,0))}
  for(const n in D){const b=B[n];if(!b)continue;const pq=D[b.parent.name];b.quaternion.copy(pq?pq.clone().invert().multiply(D[n]):D[n])}B.pelvis.position.copy(X.pelvis);
  this.X=X;this.D_=D;this.group.updateMatrixWorld(true);return this}
}
