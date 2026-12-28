// Shared renderer. One geometry pass (MSAA) + depth-based full-screen passes: AO, light shafts/atmosphere are in the materials, DOF, bloom, grade. No grain.
import{T,G,cl,mix,globals}from'./lib.js';import{CT}from'./world.js';
const VS='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const DEP=`uniform sampler2D tD;uniform vec2 cz;uniform vec2 px;uniform vec2 pj;float lz(vec2 u){float d=texture2D(tD,u).x;return cz.x*cz.y/(cz.y-d*(cz.y-cz.x));}`;
const mat=(fs,u)=>new T.ShaderMaterial({vertexShader:VS,fragmentShader:fs,uniforms:u,depthTest:false,depthWrite:false,toneMapped:false});
export const GRADE0={exposure:1,contrast:1.06,sat:1.05,lift:[0,0,0],gamma:[1,1,1],gain:[1,1,1],shadowTint:[0,0,0],highTint:[0,0,0],bloom:.10,bloomT:1.1,vignette:.22,shoulder:0,ao:1,aoR:.45,warm:0};
export function createStage({w=1920,h=1080,canvas}={}){
 const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,canvas,powerPreference:'high-performance'});R.setPixelRatio(1);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.NoToneMapping;R.info.autoReset=false;
 const scene=new T.Scene(),cam=new T.PerspectiveCamera(30,w/h,.06,6000),fsq=new T.Mesh(new T.PlaneGeometry(2,2)),fs=new T.Scene(),oc=new T.OrthographicCamera(-1,1,1,-1,0,1);fsq.frustumCulled=false;fs.add(fsq);scene.fog=new T.Fog(0,1,2);
 let W=0,H=0,rt,rA,rB,rAO,rAO2,rC,rC2,mips=[],outRT;
 const hf=(a,b,o={})=>new T.WebGLRenderTarget(Math.max(2,a|0),Math.max(2,b|0),{type:T.HalfFloatType,depthBuffer:false,...o});
 function size(a,b){if(a==W&&b==H)return;for(const r of[rt,rA,rB,rAO,rAO2,rC,rC2,...mips])r?.dispose();W=a;H=b;R.setSize(W,H,false);cam.aspect=W/H;
  const dt=new T.DepthTexture(W,H,T.UnsignedIntType);rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4,depthTexture:dt,depthBuffer:true});rA=hf(W,H);rAO=hf(W/2,H/2,{type:T.UnsignedByteType});rAO2=hf(W/2,H/2,{type:T.UnsignedByteType});rC=hf(W/2,H/2);rC2=hf(W/2,H/2);mips=[4,8,16,32].map(k=>hf(W/k,H/k)).concat([8,4].map(k=>hf(W/k,H/k)))}
 const pass=(m,t)=>{fsq.material=m;R.setRenderTarget(t||null);R.render(fs,oc)};
 const U=()=>({tD:{value:null},cz:{value:new T.Vector2()},px:{value:new T.Vector2()},pj:{value:new T.Vector2()}});
 const mAO=mat(`varying vec2 v;${DEP}uniform float r;uniform float k;
 vec3 P(vec2 u){float z=lz(u);return vec3((u*2.-1.)*pj*z,-z);}
 void main(){vec3 p=P(v);float z=-p.z;if(z>140.){gl_FragColor=vec4(1.);return;}vec3 a=P(v+vec2(px.x,0.))-p,b=p-P(v-vec2(px.x,0.)),c=P(v+vec2(0.,px.y))-p,d=p-P(v-vec2(0.,px.y));vec3 n=normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(d.z)?c:d));
 vec2 g=floor(gl_FragCoord.xy);float ang=6.2831*fract(52.9829189*fract(dot(mod(g,4.),vec2(.0671,.0583)*3.7)));float R=r*(1.+z*.02),sr=min(R/(pj.y*z)*.5,.22);float s=0.,o=0.;
 for(int i=0;i<12;i++){float f=(float(i)+.5+.5*fract(ang*3.))/12.5,t=ang+float(i)*2.39996;vec2 u=v+vec2(cos(t)*pj.y/pj.x,sin(t))*sr*f;vec3 q=P(u)-p;float l=length(q);float w=1.-smoothstep(R*.55,R*1.35,l);o+=max(0.,dot(n,q)/(l+1e-4)-.10-.0008*z)*w;}
 o=1.-k*o/12.*2.3;float fade=smoothstep(140.,50.,z);gl_FragColor=vec4(vec3(mix(1.,clamp(o,0.,1.),fade)),1.);}`,{...U(),r:{value:.45},k:{value:1}});
 const mAB=mat(`varying vec2 v;${DEP}uniform sampler2D t;void main(){float z=lz(v),s=0.,w=0.;for(int i=-2;i<2;i++)for(int j=-2;j<2;j++){vec2 u=v+(vec2(float(i),float(j))+.5)*px;float k=exp(-abs(lz(u)-z)/(z*.03+.004)*1.);s+=texture2D(t,u).r*k;w+=k;}gl_FragColor=vec4(vec3(w>1e-3?s/w:texture2D(t,v).r),1.);}`,{...U(),t:{value:null}});
 const mCO=mat(`varying vec2 v;${DEP}uniform sampler2D t,a;uniform vec3 at;void main(){vec4 c=texture2D(t,v);
 vec2 ap=px*2.;float z=lz(v),s=0.,w=0.;for(int i=0;i<4;i++){vec2 o=vec2(float(i-(i/2)*2),float(i/2))-.5;vec2 u=v+o*ap;float k=exp(-abs(lz(u)-z)/(z*.02+.003))+1e-3;s+=texture2D(a,u).r*k;w+=k;}float o=s/w;
 float l=dot(c.rgb,vec3(.3,.6,.1));o=mix(o,1.,smoothstep(1.2,4.,l)*.8);c.rgb*=mix(at,vec3(1.),o);gl_FragColor=vec4(min(c.rgb,vec3(60.)),1.);}`,{...U(),t:{value:null},a:{value:null},at:{value:new T.Vector3(0,0,0)}});
 const COC=`uniform vec3 dof;float coc(float z){return clamp((1./dof.x-1./z)*dof.y,-1.,1.);}`;
 const mHalf=mat(`varying vec2 v;${DEP}uniform sampler2D t;${COC}void main(){vec3 s=vec3(0.);float w=0.,m=0.;for(int i=0;i<4;i++){vec2 u=v+(vec2(float(i-(i/2)*2),float(i/2))-.5)*px;vec3 c=texture2D(t,u).rgb;float k=1./(1.+max(c.r,max(c.g,c.b)));float o=coc(lz(u));s+=c*k;w+=k;m=abs(o)>abs(m)?o:m;}gl_FragColor=vec4(s/w,m);}`,{...U(),t:{value:null},dof:{value:new T.Vector3()}});
 const mBok=mat(`varying vec2 v;uniform sampler2D t;uniform vec2 px;uniform float mx;void main(){vec4 c=texture2D(t,v);vec3 s=c.rgb;float w=1.,m=abs(c.a)*.0,ca=abs(c.a);float ng=0.;
 for(int i=1;i<36;i++){float f=sqrt(float(i)/36.),a=float(i)*2.39996;vec2 u=v+vec2(cos(a),sin(a))*f*mx*px;vec4 q=texture2D(t,u);float qa=abs(q.a);float reach=q.a>c.a?min(qa,ca*2.):qa;if(q.a<0.)reach=qa;float k=smoothstep(f-.12,f+.06,reach);k*=1.+min(max(q.r,max(q.g,q.b)),6.)*.25*k;s+=q.rgb*k;w+=k;if(q.a<0.)ng=max(ng,k*qa);}
 gl_FragColor=vec4(s/w,max(ca,ng));}`,{t:{value:null},px:{value:new T.Vector2()},mx:{value:20}});
 const mBr=mat(`varying vec2 v;uniform sampler2D t;uniform vec2 px;uniform float th;void main(){vec3 s=vec3(0.);for(int i=0;i<4;i++){vec2 u=v+(vec2(float(i-(i/2)*2),float(i/2))-.5)*px*2.;vec3 c=min(texture2D(t,u).rgb,vec3(14.));float l=max(c.r,max(c.g,c.b));s+=c*(th<0.?1.:smoothstep(th*.75,th*1.8,l));}gl_FragColor=vec4(s*.25,1.);}`,{t:{value:null},px:{value:new T.Vector2()},th:{value:1}});
 const mUp=mat(`varying vec2 v;uniform sampler2D a,b;uniform vec2 px;uniform float k;void main(){vec3 s=vec3(0.);for(int i=-1;i<2;i++)for(int j=-1;j<2;j++){float w=(2.-abs(float(i)))*(2.-abs(float(j)))/16.;s+=texture2D(b,v+vec2(float(i),float(j))*px).rgb*w;}gl_FragColor=vec4(texture2D(a,v).rgb+s*k,1.);}`,{a:{value:null},b:{value:null},px:{value:new T.Vector2()},k:{value:1}});
 const mFin=mat(`varying vec2 v;${DEP}uniform sampler2D t,b,d;${COC}uniform float useD,sho,ex,bl,vg,ct,st,asp,mx;uniform vec3 lf,gm,gn,sT,hT;uniform vec4 fade;uniform vec4 bino;
 vec3 aces(vec3 c){const mat3 A=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777),B=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);c=A*(c/.6);c=(c*(c+.0245786)-.000090537)/(c*(.983729*c+.4329510)+.238081);return clamp(B*c,0.,1.);}
 void main(){vec3 c=texture2D(t,v).rgb;if(useD>.5){vec4 q=texture2D(d,v);float k=max(abs(coc(lz(v))),q.a)*mx;c=mix(c,q.rgb,smoothstep(.6,2.2,k));}
 c+=texture2D(b,v).rgb*bl;c*=ex;if(sho>0.){float m=max(c.r,max(c.g,c.b));if(m>sho)c*=(sho+(1.-exp(-(m-sho)/.42))*.42)/m;}vec2 p=(v-.5)*vec2(asp,1.);c*=1.-vg*smoothstep(.25,1.15,length(p)*1.05);
 c=aces(c);c=mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));
 float l=dot(c,vec3(.299,.587,.114));c=mix(vec3(l),c,st);c+=sT*(1.-smoothstep(0.,.55,l))+hT*smoothstep(.45,1.,l);c=(c-.5)*ct+.5;c=pow(max(c*gn+lf*(1.-c),0.),1./gm);if(bino.w>0.){vec2 q=(v-.5)*vec2(asp,1.)-bino.xy;q.x=abs(q.x)-bino.z*.42;float m=smoothstep(bino.z,bino.z-.012,length(vec2(max(q.x,-9.),q.y)));float e=smoothstep(bino.z*.72,bino.z,length(q));c*=mix(1.,m*(1.-.55*e),bino.w);}c=mix(c,fade.rgb,fade.a);
 float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5;gl_FragColor=vec4(c+n/255.,1.);}`,{...U(),t:{value:null},b:{value:null},d:{value:null},dof:{value:new T.Vector3()},useD:{value:0},sho:{value:0},ex:{value:1},bl:{value:.1},vg:{value:.2},ct:{value:1},st:{value:1},asp:{value:1.7},mx:{value:1},lf:{value:new T.Vector3()},gm:{value:new T.Vector3(1,1,1)},gn:{value:new T.Vector3(1,1,1)},sT:{value:new T.Vector3()},hT:{value:new T.Vector3()},fade:{value:new T.Vector4()},bino:{value:new T.Vector4(0,0,.42,0)}});
 /* contact shadows: the feet of whoever is in the picture (people: foot + ball, animals: paws), nearest to the camera first */
 const FT=new WeakMap(),PV=new T.Vector3(),PW_=new T.Vector3();function feet(){let k=0;const L=[];scene.traverseVisible(o=>{if(!o.isSkinnedMesh||!o.skeleton)return;const sk=o.skeleton;let b=FT.get(sk);if(!b){const f=n=>sk.bones.find(q=>q.name==n);const an=f('fctl')&&f('chest');b=sk.bones.filter(q=>/^(foot|ball)_[lr]$|^[fh]ct[lr]$/.test(q.name)).map(q=>[q,/^foot/.test(q.name)?.085:/^ball/.test(q.name)?.078:0,an?[f('pelvis'),f('chest')]:null]);FT.set(sk,b)}for(const e of b)if(!L.some(x=>x[0]==e[0]))L.push(e)});const A=[];for(const[b,r0,an]of L){let r=r0,dy=/^foot/.test(b.name)?.060:.012;if(an){r=.19*PV.setFromMatrixPosition(an[0].matrixWorld).distanceTo(PW_.setFromMatrixPosition(an[1].matrixWorld));dy=r*.25}PV.setFromMatrixPosition(b.matrixWorld);A.push([PV.x,PV.y-dy,PV.z,r,PV.distanceToSquared(cam.position)])}A.sort((a,b)=>a[4]-b[4]);for(const c of CT)c.set(0,-99,0,0);for(const a of A){if(k>=CT.length)break;CT[k++].set(a[0],a[1],a[2],a[3])}}
 let cur=null;
 /** swap the active set (adds its group, its sky-based ambient, fog, shadows) */
 function use(set){if(cur===set)return;if(cur){scene.remove(cur.group)}cur=set;scene.add(set.group);set.attach?.({scene,renderer:R,cam})}
 /** o: {pos,target,fov,roll, focus: metres|[x,y,z]|null, aperture (0 = off .. 1 strong), near, shadow:[x,y,z,r], grade:{overrides}, fade:[r,g,b,a], bino:{x,y,r} field-glasses mask} */
 function render(o={}){
  if(o.w&&o.h)size(o.w,o.h);const set=cur,g={...GRADE0,...(set?.env.grade||{}),...(o.grade||{})};
  if(o.pos){cam.position.set(...o.pos);cam.up.set(0,1,0);cam.lookAt(...o.target);if(o.roll)cam.rotateZ(o.roll)}cam.fov=o.fov||cam.fov;cam.near=o.near||.06;cam.updateProjectionMatrix();cam.updateMatrixWorld(true);
  const tgt=o.target||[0,1,0],dist=cam.position.distanceTo(new T.Vector3(...tgt));set?.fit?.(o.shadow||null,{tgt,dist,fov:cam.fov,asp:cam.aspect,cam});
  scene.updateMatrixWorld(true);feet();R.info.reset();R.shadowMap.needsUpdate=true;R.setRenderTarget(rt);R.clear();R.render(scene,cam);
  const cz=[cam.near,cam.far],py=Math.tan(cam.fov*Math.PI/360),pj=[py*cam.aspect,py];const dep=(m,W2,H2)=>{const u=m.uniforms;u.tD.value=rt.depthTexture;u.cz.value.set(...cz);u.px.value.set(1/W2,1/H2);u.pj.value.set(...pj)};
  let src=rt.texture;if(g.ao>0){dep(mAO,W/2,H/2);mAO.uniforms.r.value=o.aoR||g.aoR;mAO.uniforms.k.value=g.ao;pass(mAO,rAO);dep(mAB,W/2,H/2);mAB.uniforms.t.value=rAO.texture;pass(mAB,rAO2);dep(mCO,W,H);mCO.uniforms.t.value=src;mCO.uniforms.a.value=rAO2.texture;mCO.uniforms.at.value.set(...(g.aoTint||[.03,.03,.05]));pass(mCO,rA);src=rA.texture}
  const ap=o.aperture??0,fd=o.focus==null?dist:Array.isArray(o.focus)?new T.Vector3(...o.focus).applyMatrix4(cam.matrixWorldInverse).z*-1:o.focus,mx=22*(H/1080); // max blur radius in half-res pixels
  const f35=1/py;dep(mHalf,W,H);mHalf.uniforms.t.value=src;mHalf.uniforms.dof.value.set(Math.max(fd,.05),ap*.16*f35,0);pass(mHalf,rC);
  if(ap>0){mBok.uniforms.t.value=rC.texture;mBok.uniforms.px.value.set(2/W,2/H);mBok.uniforms.mx.value=mx;pass(mBok,rC2)}
  mBr.uniforms.t.value=rC.texture;mBr.uniforms.px.value.set(2/W,2/H);mBr.uniforms.th.value=g.bloomT/g.exposure;pass(mBr,mips[0]);for(let i=1;i<4;i++){mBr.uniforms.t.value=mips[i-1].texture;mBr.uniforms.px.value.set(1/mips[i-1].width,1/mips[i-1].height);mBr.uniforms.th.value=-1;pass(mBr,mips[i])}
  const up=(a,b,t,k)=>{mUp.uniforms.a.value=a.texture;mUp.uniforms.b.value=b.texture;mUp.uniforms.px.value.set(1/b.width,1/b.height);mUp.uniforms.k.value=k;pass(mUp,t)};up(mips[2],mips[3],rtmp(mips[2]),1);up(mips[1],rtmp(mips[2]),mips[4],.9);up(mips[0],mips[4],mips[5],.8);
  const u=mFin.uniforms;dep(mFin,W,H);u.t.value=src;u.b.value=mips[5].texture;u.d.value=rC2.texture;u.dof.value.copy(mHalf.uniforms.dof.value);u.useD.value=ap>0?1:0;u.mx.value=mx*2;u.ex.value=g.exposure;u.sho.value=g.shoulder||0;u.bl.value=g.bloom;u.vg.value=g.vignette;u.ct.value=g.contrast;u.st.value=g.sat;u.asp.value=cam.aspect;u.lf.value.set(...g.lift);u.gm.value.set(...g.gamma);u.gn.value.set(...g.gain);u.sT.value.set(...g.shadowTint);u.hT.value.set(...g.highTint);const fa=o.fade||[0,0,0,0],bi=o.bino;u.bino.value.set(bi?.x||0,bi?.y||0,bi?.r||.40,bi?1:0);u.fade.value.set(...fa);
  pass(mFin,null);return R.domElement}
 const rt_=new Map();function rtmp(m){let r=rt_.get(m);if(!r||r.width!=m.width||r.height!=m.height){r?.dispose();r=hf(m.width,m.height);rt_.set(m,r)}return r}
 size(w,h);
 return{renderer:R,scene,camera:cam,size,use,render,get set(){return cur},snap(o={}){render(o);return R.domElement.toDataURL(o.png?'image/png':'image/jpeg',o.q||.93)},finish(){const b=new Uint8Array(4);R.getContext().readPixels(0,0,1,1,R.getContext().RGBA,R.getContext().UNSIGNED_BYTE,b)}};
}
