// Shared look: global uniforms, atmosphere, sun mask, texture + material library. Import BEFORE any material compiles (post.js and sets.js do).
import * as T from 'three';
import{GLTFLoader}from'three/examples/jsm/loaders/GLTFLoader.js';
export{T};
export const PI=Math.PI,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a||1e-9));return x*x*(3-2*x)},mix=(a,b,u)=>a+(b-a)*u;
export const h1=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)},h2=(a,b)=>h1(a*1.37+b*57.31),n1=(s,t)=>{const i=Math.floor(t),f=t-i,u=f*f*(3-2*f);return mix(h1(i+s*57.3),h1(i+1+s*57.3),u)*2-1};
export const rng=s=>{let a=s*16807%2147483647||1;return()=>(a=a*16807%2147483647)/2147483647};
const v4=(x=0,y=0,z=0,w=0)=>({x,y,z,w});
// plain {x,y,z,w} objects survive UniformsUtils.clone by reference, so every material in the program shares them
export const G={uFogA:v4(.5,.55,.6,.002),uFogS:v4(.6,.55,.5,.02),uFogD:v4(0,.3,1,0),uFogM:v4(1,0,4,0),uTentA:v4(0,0,2,2.5),uTentB:v4(0,1,.4,0),uTentC:v4(.2,.18,.14,0),uW:v4(0,0,0,0),uSnow:v4(0,0,0,0),uWind:v4(1,0,.3,1),uCloud:v4(0,0,0,0)};
const GU={};for(const k in G)GU[k]={value:G[k]};
for(const n of['standard','physical','basic','lambert','phong','points','sprite','toon','matcap'])if(T.ShaderLib[n])for(const k in G)T.ShaderLib[n].uniforms[k]={value:G[k]};
export const globals=()=>{const o={};for(const k in G)o[k]={value:G[k]};return o};
export const GLSL_G=Object.keys(G).map(k=>`uniform vec4 ${k};`).join('\n');
const FOGF=`
vec3 atmoCol(vec3 d){float s=max(dot(d,uFogD.xyz),0.);return mix(uFogA.rgb,uFogS.rgb,clamp(s*s*.55+pow(s,8.)*.45,0.,1.));}
float atmoAmt(vec3 d,float L,float cy){L=max(L-uFogD.w,0.);float b=uFogS.w,y=d.y*b;float k=abs(y*L)<1e-3?L:(1.-exp(-y*L))/y;
 float a=uFogA.w*exp(-b*max(cy,0.))*k; if(uFogM.y>0.){float c=1.6,yy=d.y*c;float kk=abs(yy*L)<1e-3?L:(1.-exp(-clamp(yy*L,-30.,30.)))/yy;a+=uFogM.y*exp(-c*max(cy-uFogM.z,0.))*max(kk,0.);} return uFogM.x*(1.-exp(-max(a,0.)));}`;
export const ATMO=FOGF;const C=T.ShaderChunk;
C.common=C.common+`
float hN(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*(3.-2.*f);i=mod(i,289.);vec4 x=vec4(i.x,i.x+1.,i.x,i.x+1.),y=vec4(i.y,i.y,i.y+1.,i.y+1.);x=mod((x*34.+1.)*x,289.)+y;x=mod((x*34.+1.)*x,289.);x=fract(x*.02439024);return mix(mix(x.x,x.y,f.x),mix(x.z,x.w,f.x),f.y);}`;
C.fog_pars_vertex='#ifdef USE_FOG\nvarying vec3 vFogV;\n#endif';C.fog_vertex='#ifdef USE_FOG\nvFogV=mvPosition.xyz;\n#endif';
C.fog_pars_fragment=`#ifdef USE_FOG\nuniform vec3 fogColor;varying vec3 vFogV;\n#ifdef FOG_EXP2\nuniform float fogDensity;\n#else\nuniform float fogNear;uniform float fogFar;\n#endif\n#ifndef GSET\n#define GSET\n${GLSL_G}\n#endif\n${FOGF}\n#endif`;
C.fog_fragment=`#ifdef USE_FOG\n{vec3 fd=transpose(mat3(viewMatrix))*vFogV;float fl=length(fd);fd/=max(fl,1e-4);float fa=atmoAmt(fd,fl,cameraPosition.y);
#ifdef FOGADD
gl_FragColor.rgb*=1.-fa;
#else
gl_FragColor.rgb=mix(gl_FragColor.rgb,atmoCol(fd),fa);
#endif
}\n#endif`;
// key light mask: cloud shadows outdoors; inside a tent the sun only enters through the door opening (rest = soft light through canvas)
C.lights_pars_begin=C.lights_pars_begin+`\n#ifndef GSET\n#define GSET\n${GLSL_G}\n#endif
vec3 sunMask(vec3 vp,vec3 lv){vec3 w=cameraPosition+transpose(mat3(viewMatrix))*vp,L=transpose(mat3(viewMatrix))*lv;vec3 m=vec3(1.);
 if(uCloud.x>0.){vec2 q=w.xz*uCloud.y+uCloud.zw;float n=hN(q)*.6+hN(q*2.1+7.)*.3+hN(q*4.3)*.1;m*=1.-uCloud.x*smoothstep(.42,.62,n);}
#ifndef NOTENT
 if(uTentC.w>0.){vec2 p=abs(w.xz-uTentA.xy);
#ifdef CANVAS
 vec3 nn=normalize(vWN);if(dot(nn,w-vec3(uTentA.x,.9,uTentA.y))<0.)nn=-nn;if(dot(nn,L)<0.){
#else
 if(p.x<uTentA.z&&p.y<uTentA.w){
#endif
float dz=uTentA.y+uTentA.w;float t=(dz-w.z)/(abs(L.z)<1e-3?1e-3:L.z);vec3 h=w+L*t;float o=uTentB.w;
  float a=t>0.?smoothstep(uTentB.z*o+.05,uTentB.z*o-.05,abs(h.x-uTentB.x-uTentB.z*(1.-o)))*smoothstep(uTentB.y+.05,uTentB.y-.05,h.y)*step(.02,o):0.;m*=mix(uTentC.rgb,vec3(1.),a);}}
#endif
 return m;}`;
C.lights_fragment_begin=C.lights_fragment_begin.replace('getDirectionalLightInfo( directionalLight, directLight );','getDirectionalLightInfo( directionalLight, directLight );\n#if UNROLLED_LOOP_INDEX == 0\ndirectLight.color*=sunMask(geometryPosition,directLight.direction);\n#endif');
// ---------------- textures ----------------
export let BASE='';export const setBase=b=>{BASE=b};
const TC={},TL=new T.TextureLoader(),pend=[];export const ready=()=>Promise.all(pend.splice(0));
export function tex(n,{srgb=false,rep=true,aniso=8,flip=false}={}){const k=n+srgb+rep;if(TC[k])return TC[k];let r;pend.push(new Promise(a=>r=a));const t=TC[k]=new T.Texture();{let tr=0;const go=()=>{const im=new Image();im.onload=()=>{t.image=im;t.needsUpdate=true;r()};im.onerror=()=>{if(tr++<5)setTimeout(go,300*tr);else{console.log('missing tex '+n);r()}};im.src=BASE+'tex/'+n};go()}t.wrapS=t.wrapT=rep?T.RepeatWrapping:T.ClampToEdgeWrapping;t.anisotropy=Math.min(aniso,2);/* 8 -> 2: 12 % faster in software rendering, no visible difference */t.flipY=flip;if(srgb)t.colorSpace=T.SRGBColorSpace;return t}
const retry=async(f,n=5)=>{for(let i=0;;i++)try{return await f()}catch(e){if(i>=n)throw e;await new Promise(r=>setTimeout(r,300*(i+1)))}};
export const loadBin=f=>retry(()=>fetch(BASE+'out/'+f).then(r=>{if(!r.ok)throw new Error(f+' '+r.status);return r.arrayBuffer()}));
export const loadGLB=f=>retry(()=>new Promise((a,b)=>new GLTFLoader().load(BASE+'out/'+f,g=>a(g),undefined,b)));
// ---------------- materials ----------------
const PARS=`uniform sampler2D tN;uniform vec4 uM;uniform vec3 uTint;`;
const WRAP=w=>T.ShaderChunk.lights_physical_pars_fragment.replace('reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );',`float wNL=dot(geometryNormal,directLight.direction);${w}`);
export function patch(m,key,{u={},vp='',v='',fp='',f=[],defs={}}){m.defines={...(m.defines||{}),...defs};m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vW;varying vec3 vWN;\n'+vp).replace('#include <project_vertex>',v+`\n#include <project_vertex>\n{vec4 q=vec4(transformed,1.);mat3 nm=mat3(modelMatrix);
#ifdef USE_INSTANCING
q=instanceMatrix*q;nm=nm*mat3(instanceMatrix);
#endif
vW=(modelMatrix*q).xyz;vWN=normalize(nm*objectNormal);}`);s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vW;varying vec3 vWN;\n'+fp);for(const[a,b]of f){if(!s.fragmentShader.includes(a))console.log('patch miss',key,a);s.fragmentShader=s.fragmentShader.replace(a,b)}};m.customProgramCacheKey=()=>key;return m}
const NRM=`vec3 tnb(vec3 N,vec3 P,vec2 uv,vec2 xy,float k){vec3 dx=dFdx(P),dy=dFdy(P);vec2 a=dFdx(uv),b=dFdy(uv);vec3 X=cross(dy,N),Y=cross(N,dx);vec3 TT=X*a.x+Y*b.x,BB=X*a.y+Y*b.y;float iv=inversesqrt(max(max(dot(TT,TT),dot(BB,BB)),1e-20));return normalize(N+(TT*xy.x+BB*xy.y)*iv*k);}`;
const SNOWFN=`float hs(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}
float spark(vec3 w,vec3 V,float dist){float s=.012*max(1.,dist*.35);vec3 c=floor(w/s);float r=hs(c);if(r<.985)return 0.;vec3 n=normalize(vec3(hs(c+3.1),hs(c+7.7),hs(c+1.3))*2.-1.+vec3(0.,.8,0.));vec3 f=fract(w/s)-.5;return pow(max(dot(n,V),0.),24.)*smoothstep(.5,.1,length(f))*exp(-dist*.09);}`;
export const LMU={value:0};export const LMC={x:1,y:1,z:1,w:0};/*irradiance gain rgb*/export const CANV={tr:{x:1,y:.86,z:.62,w:0},sun:{x:0,y:1,z:0,w:0},br:{x:0,y:0,z:0,w:0},k:{x:1,y:0,z:0,w:0}};
// kind: tileable from tex/, m: metres per tile, tint, rough, metal, nk normal strength, snow = accepts snow caps
export const MATS=[];
export function lib(kind,o={}){const{m=1,tint=0xffffff,rough=null,metal=0,nk=1,snow=1,wrap=0,side=T.FrontSide,glow=0,lm=0,canvas=0,extra=null,key='',vc=true,uvk=1,sat=1}=o;
 const mt=new T.MeshStandardMaterial({color:0xffffff,roughness:1,metalness:metal,vertexColors:vc,side});mt.map=tex(kind+'_c.jpg',{srgb:true});if(uvk!=1){mt.map=mt.map.clone();mt.map.repeat.set(uvk,uvk)}
 const u={tN:{value:tex(kind+'_n.jpg')},uM:{value:new T.Vector4(nk,rough??-1,snow,sat)},uTint:{value:new T.Color(tint)}};mt.userData.u=u;MATS.push(mt);
 if(lm)u.uLm={value:LMC};if(canvas){u.tWv={value:tex('weave_n.jpg')};u.uTr={value:CANV.tr};u.uSpot={value:CANV.sun};u.uBr={value:CANV.br};u.uTr2={value:CANV.k}}
 return patch(mt,'lib'+(vc?1:0)+wrap+(lm?'L':'')+(canvas?'C':'')+key,{u,defs:canvas?{CANVAS:1}:{},fp:(canvas?'\n#define CLM *uTr2.x\n':'\n#define CLM\n')+PARS+NRM+SNOWFN+(lm?'varying vec3 vL;uniform vec4 uLm;':'')+(canvas?'uniform sampler2D tWv;uniform vec4 uTr,uSpot,uTr2;':'')+(extra?.fp||''),v:(lm?'vL=aL;':'')+(canvas?'{float br=sin(uBr.x*.9+transformed.z*1.7+transformed.y*1.3)*.6+sin(uBr.x*2.3+transformed.z*3.9+transformed.x*2.)*.4;transformed+=objectNormal*br*uBr.y*smoothstep(.05,.5,transformed.y);}':'')+(extra?.v||''),vp:(lm?'attribute vec3 aL;varying vec3 vL;':'')+(canvas?'uniform vec4 uBr;':'')+(extra?.vp||''),f:[
 ['#include <color_fragment>',`vec4 tx2=texture2D(tN,vMapUv);float aoV=1.;diffuseColor.rgb=mix(vec3(dot(diffuseColor.rgb,vec3(.3,.59,.11))),diffuseColor.rgb,uM.w)*uTint;
#ifdef USE_COLOR_ALPHA
diffuseColor.rgb*=vColor.rgb;aoV=vColor.a;diffuseColor.a=1.;
#endif
float sn=0.;if(uSnow.x*uM.z>0.){float nz=hN(vW.xz*2.3)*.5+hN(vW.xz*9.)*.3+hN(vW.xz*31.)*.2;sn=smoothstep(.0,.16,normalize(vWN).y+(nz-.5)*.55-mix(1.15,.30,uSnow.x*uM.z))*smoothstep(.25,.6,aoV+uSnow.x*.3);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.90,.95),sn);}
${canvas?'{vec2 wv=texture2D(tWv,vMapUv*36.).rg*2.-1.;tx2.rg+=wv*.35;diffuseColor.rgb*=1.-.10*abs(wv.x)-.05*abs(wv.y);}':''}${extra?.col||''}`],
 ['#include <roughnessmap_fragment>','float roughnessFactor=uM.y<0.?tx2.b:uM.y*mix(.75,1.15,tx2.b);roughnessFactor=mix(roughnessFactor,.8,sn);'],
 ['#include <normal_fragment_maps>','normal=tnb(normal,-vViewPosition,vMapUv,(tx2.rg*2.-1.)*vec2(1.,-1.),uM.x*(1.-.8*sn));'],
 ['#include <lights_physical_pars_fragment>',WRAP(wrap?`vec3 wK=vec3(${wrap});vec3 wI=clamp((vec3(wNL)+wK)/(1.+wK),0.,1.);reflectedLight.directDiffuse+=wI*wI*(1.+.35*wK)*directLight.color*BRDF_Lambert(material.diffuseColor);`:canvas?'reflectedLight.directDiffuse+=irradiance*BRDF_Lambert(material.diffuseColor)+smoothstep(-.05,.85,-mix(wNL,dot(normalize((viewMatrix*vec4(vWN,0.)).xyz)*sign(dot(normalize((viewMatrix*vec4(vWN,0.)).xyz),geometryNormal)),directLight.direction),.8))*directLight.color*uTr.rgb*uTr.w*BRDF_Lambert(sqrt(material.diffuseColor));':'reflectedLight.directDiffuse+=irradiance*BRDF_Lambert(material.diffuseColor);')],
 ['#include <opaque_fragment>',`reflectedLight.indirectDiffuse*=aoV;${lm?'reflectedLight.indirectDiffuse=reflectedLight.indirectDiffuse*uLm.w+vL*uLm.rgb*diffuseColor.rgb*mix(aoV,1.,.5) CLM;reflectedLight.indirectSpecular*=mix(1.,.25+dot(vL,vec3(.6)),.8);':''}${canvas?'{vec3 Vd=normalize(vW-cameraPosition);float sd=max(dot(Vd,uSpot.xyz),0.);reflectedLight.directDiffuse+=uTr.rgb*uSpot.w*(pow(sd,60.)*1.2+pow(sd,9.)*.35)*sqrt(diffuseColor.rgb)*.5;}':''}reflectedLight.indirectSpecular*=aoV*aoV;outgoingLight=reflectedLight.directDiffuse*mix(.55,1.,aoV)+reflectedLight.indirectDiffuse+reflectedLight.directSpecular*aoV+reflectedLight.indirectSpecular+totalEmissiveRadiance;${extra?.out||''}\n#include <opaque_fragment>`]]})}
export{NRM,SNOWFN,WRAP,PARS};
