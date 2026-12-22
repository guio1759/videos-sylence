import * as T from 'three';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';import {GTAOPass} from 'three/examples/jsm/postprocessing/GTAOPass.js';import {BokehPass} from 'three/examples/jsm/postprocessing/BokehPass.js';import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';
import {mergeVertices} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
const W=+(new URLSearchParams(location.search).get('w')||1920),H=W*9/16;
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);document.body.appendChild(R.domElement);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;
let sd=1;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},rr=(a,b)=>a+(b-a)*rnd();
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,u)=>a+(b-a)*u;
const h2=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s)};
const ns=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j,a=u*u*(3-2*u),b=v*v*(3-2*v);return mix(mix(h2(i,j),h2(i+1,j),a),mix(h2(i,j+1),h2(i+1,j+1),a),b)};
const fbm=(x,y)=>ns(x,y)*.5+ns(x*2.1,y*2.1)*.27+ns(x*4.3,y*4.3)*.15+ns(x*9,y*9)*.08;
function tex(kind,rep=4){const n=512,c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d'),d=g.createImageData(n,n);
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){let v;
  if(kind=='cloth')v=140+50*Math.sin(x*.8)*.5+50*Math.sin(y*.8)*.5+(h2(x,y)-.5)*70;
  else if(kind=='wicker')v=90+(((x>>4)+(y>>4))&1?90:30)+30*Math.sin((((x>>4)+(y>>4))&1?x:y)*.8);
  else if(kind=='wood')v=130+60*(fbm(x/90,y/6)-.5)*2+(h2(x,y)-.5)*20;
  else v=120+130*(fbm(x/28,y/28)-.5)+(h2(x,y)-.5)*50;
  const k=(y*n+x)*4;d.data[k]=d.data[k+1]=d.data[k+2]=cl(v,0,255);d.data[k+3]=255}
 g.putImageData(d,0,0);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rep,rep);return t}
const TX={cloth:tex('cloth',3),clothB:tex('cloth',16),wicker:tex('wicker',2),wood:tex('wood',1),snow:tex('snow',26),clay:tex('clay',2)};
const M=(c,k='clay',o={})=>new T.MeshStandardMaterial({color:c,roughness:.93,bumpMap:TX[k],bumpScale:o.b??1.6,...(o.p||{})});
const dyn=[];// peças que "fervem" (stop-motion)
function add(p,g,m,x=0,y=0,z=0,rx=0,ry=0,rz=0,s){const o=new T.Mesh(g,m);o.position.set(x,y,z);o.rotation.set(rx,ry,rz);if(s)o.scale.set(...s);o.castShadow=o.receiveShadow=true;p.add(o);return o}
function rough(g,a,f=2){g=mergeVertices(g);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),n=fbm(x*f+y*1.7+9,z*f-y*1.3+5)-.5,l=Math.hypot(x,y,z)||1;p.setXYZ(i,x+x/l*n*a,y+y/l*n*a,z+z/l*n*a)}g.computeVertexNormals();return g}
function rod(p,a,b,r,m){const A=new T.Vector3(...a),B=new T.Vector3(...b),d=B.clone().sub(A),o=add(p,new T.CylinderGeometry(r,r,d.length(),7),m);o.position.copy(A).addScaledVector(d,.5);o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize());return o}
// boneco artesanal ~1.75 m
function man(coat,cap,o={}){const g=new T.Group(),mc=M(coat,'cloth'),md=M(0x2a2522,'cloth'),sk=M(0xd9a582),L=[];
 for(const s of[-1,1]){const h=new T.Group();h.position.set(s*.13,.82,0);add(h,rough(new T.CylinderGeometry(.125,.1,.72,10,3),.05),md,0,-.36,0);add(h,rough(new T.SphereGeometry(.14,12,8),.04),M(0x17130f),0,-.73,.07,0,0,0,[.85,.6,1.45]);g.add(h);L.push(h)}
 const bd=new T.Group();bd.position.y=.8;g.add(bd);
 const pr=[[.0,-.12],[.3,-.12],[.31,.0],[.27,.22],[.29,.45],[.25,.6],[.13,.7],[0,.71]].map(q=>new T.Vector2(...q));add(bd,rough(new T.LatheGeometry(pr,20),.07,5),mc,0,0,0,0,0,0,[1,1,.78]);
 add(bd,new T.TorusGeometry(.275,.026,8,24),M(0x3a2417),0,.16,0,Math.PI/2,0,0,[1,.8,1]);add(bd,rough(new T.TorusGeometry(.15,.07,14,44),.045,7),M(o.scarf||0x8a2a22,'cloth'),0,.68,0,Math.PI/2);
 const A=[];for(const s of[-1,1]){const h=new T.Group();h.position.set(s*.3,.57,0);h.rotation.z=s*.16;add(h,rough(new T.CapsuleGeometry(.085,.42,4,10),.04),mc,0,-.25,0);add(h,rough(new T.SphereGeometry(.095,10,8),.03),M(0x4a3626),0,-.55,0);bd.add(h);A.push(h)}
 const hd=new T.Group();hd.position.y=.86;bd.add(hd);add(hd,rough(new T.SphereGeometry(.175,20,16),.03,4),sk,0,.02,0,0,0,0,[.92,1.08,.98]);add(hd,new T.SphereGeometry(.036,8,8),sk,0,.0,.18);
 for(const s of[-1,1])add(hd,new T.SphereGeometry(.024,12,10),new T.MeshStandardMaterial({color:0x0c0908,roughness:.18}),s*.066,.03,.158);
 for(const s of[-1,1]){add(hd,rough(new T.CapsuleGeometry(.021,.075,5,10),.02),M(o.hair||0x4b2f1a,'cloth'),s*.05,-.052,.166,0,s*.35,Math.PI/2+s*.28);add(hd,new T.CapsuleGeometry(.011,.05,4,8),M(o.hair||0x4b2f1a),s*.066,.074,.158,0,0,Math.PI/2+s*.12)}add(hd,new T.CapsuleGeometry(.007,.035,3,6),M(0x7a3a30),0,-.092,.158,0,0,Math.PI/2);for(const s of[-1,1])add(hd,new T.SphereGeometry(.04,10,8),sk,s*.165,-.005,0,0,0,0,[.5,1,.8]);
 add(hd,rough(new T.SphereGeometry(.198,30,16,0,6.2832,0,1.5),.035,6),M(cap,'cloth'),0,.085,-.01,-.12);add(hd,rough(new T.TorusGeometry(.176,.042,14,60),.09,16),M(o.fur||0x6b4c33,'cloth',{b:4}),0,.115,-.01,Math.PI/2-.12);
 g.userData={L,A,bd,hd};dyn.push(g);return g}
function walk(g,ph,l=.35){const{L,A,bd,hd}=g.userData,s=Math.sin(ph);L[0].rotation.x=s*.55;L[1].rotation.x=-s*.55;A[0].rotation.x=-s*.45-.15;A[1].rotation.x=s*.45-.15;bd.rotation.x=l;hd.rotation.x=-l*.7;g.position.y=(g.userData.y0||0)+Math.abs(Math.cos(ph))*.05-.04}
function ground(w,d,seg,am,f=.25,seed=0){const g=new T.PlaneGeometry(w,d,seg,Math.round(seg*d/w));g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,am(x,z))}g.computeVertexNormals();return g}
function chunk(r,m,seed){sd=seed;const g=mergeVertices(new T.IcosahedronGeometry(r,1).deleteAttribute('normal').deleteAttribute('uv'));const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setXYZ(i,p.getX(i)*rr(.7,1.25),p.getY(i)*rr(.6,1.1),p.getZ(i)*rr(.7,1.25));const f=g.toNonIndexed();f.computeVertexNormals();return new T.Mesh(f,m)}
const SNOW=()=>M(0xe9eef4,'snow',{b:2.2});const ICE=new T.MeshStandardMaterial({color:0x9cc4dc,roughness:.45,bumpMap:TX.snow,bumpScale:1});
function sky(s,top,bot){const g=new T.SphereGeometry(140,24,16),c=[],p=g.attributes.position,a=new T.Color(top),b=new T.Color(bot),k=new T.Color();for(let i=0;i<p.count;i++){k.copy(b).lerp(a,sm(-.02,.5,p.getY(i)/140));c.push(k.r,k.g,k.b)}g.setAttribute('color',new T.Float32BufferAttribute(c,3));const m=new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,side:T.BackSide,fog:false}));s.add(m);return m}
function sun(s,c,i,x,y,z,e=16){const l=new T.DirectionalLight(c,i);l.position.set(x,y,z);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-e,right:e,top:e,bottom:-e,near:1,far:90});l.shadow.bias=-.0006;l.shadow.normalBias=.03;l.shadow.radius=5;s.add(l,l.target);return l}
function flakes(s,n,box){const g=new T.BufferGeometry(),p=[];sd=77;for(let i=0;i<n;i++)p.push(rr(-1,1)*box[0],rnd()*box[1],rr(-1,1)*box[2]);g.setAttribute('position',new T.Float32BufferAttribute(p,3));const c=document.createElement('canvas');c.width=c.height=32;const q=c.getContext('2d'),gr=q.createRadialGradient(16,16,2,16,16,15);gr.addColorStop(0,'#fff');gr.addColorStop(1,'#fff0');q.fillStyle=gr;q.fillRect(0,0,32,32);const o=new T.Points(g,new T.PointsMaterial({size:.085,map:new T.CanvasTexture(c),transparent:true,depthWrite:false,opacity:.9}));o.userData={b:p.slice(),box};s.add(o);return o}
function fall(o,t,v=.9){const p=o.geometry.attributes.position,b=o.userData.b,H=o.userData.box[1];for(let i=0;i<p.count;i++){let y=((b[i*3+1]-t*v*(.6+h2(i,1)*.8))%H+H)%H;p.setXYZ(i,b[i*3]+Math.sin(t*.9+i)*.25+t*.0,y,b[i*3+2])}p.needsUpdate=true}
function boat(){const g=new T.Group(),n=16,v=[],ix=[];for(let i=0;i<=n;i++){const u=i/n*2-1,w=.62*(1-Math.abs(u)**2.6);for(let j=0;j<=10;j++){const a=Math.PI*(j/10);v.push(u*1.85,-Math.sin(a)*.5*(1-Math.abs(u)**3*.5)+Math.abs(u)**3*.22,Math.cos(a)*w)}}for(let i=0;i<n;i++)for(let j=0;j<10;j++){const a=i*11+j;ix.push(a,a+11,a+1,a+1,a+11,a+12)}const q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute(v,3));q.setIndex(ix);const uv=[];for(let i=0;i<v.length/3;i++)uv.push(v[i*3],v[i*3+1]*2);q.setAttribute('uv',new T.Float32BufferAttribute(uv,2));q.computeVertexNormals();const m=M(0x74614a,'cloth');m.side=T.DoubleSide;add(g,q,m);
 for(const x of[-.8,0,.8])add(g,new T.BoxGeometry(.16,.05,1.02),M(0x8a5a34,'wood'),x,-.08,0);return g}
function sledge(){const g=new T.Group(),w=M(0x9b6a3c,'wood');for(const s of[-1,1]){rod(g,[-1.2,.06,s*.32],[1.1,.06,s*.32],.04,w);rod(g,[1.1,.06,s*.32],[1.5,.34,s*.32],.04,w);for(const x of[-.9,0,.9])rod(g,[x,.06,s*.32],[x,.32,s*.32],.03,w)}for(let x=-1.1;x<1.2;x+=.28)add(g,new T.BoxGeometry(.13,.04,.76),w,x,.33,0);return g}

/* ---------- CENA A: dentro da foto ---------- */
const A=(()=>{const s=new T.Scene();s.fog=new T.Fog(0xcfdbe6,30,115);sky(s,0x5f86ab,0xf3dcc4);s.add(new T.HemisphereLight(0xbfd6f2,0xdfe6ee,1.15));sun(s,0xffd9ad,3.1,-17,11,13,24);
 const hf=(x,z)=>(fbm(x*.23+3,z*.23)-.5)*.55+(Math.abs(z)>24?sm(24,60,Math.abs(z))*fbm(x*.09,z*.09)*3:0)+(Math.abs(x)>16?sm(16,50,Math.abs(x))*fbm(x*.1,z*.1+4)*3:0);
 add(s,ground(150,150,220,hf),SNOW());sd=5;for(let i=0;i<70;i++){const a=rr(0,6.28),r=rr(24,60),m=chunk(rr(.5,2.1),i%3?SNOW():ICE,i*97+11);m.position.set(Math.cos(a)*r,.2,Math.sin(a)*r-4);m.castShadow=m.receiveShadow=true;s.add(m)}
 for(let i=0;i<40;i++){const m=chunk(rr(.08,.3),i%4?SNOW():ICE,i*31+7);sd=i*777+5;m.position.set(rr(-13,13),.02,rr(-9,15));m.castShadow=m.receiveShadow=true;if(Math.abs(m.position.x)>1.4||m.position.z<12)s.add(m)}
 // balão murcho
 const g=new T.SphereGeometry(1,90,60),p=g.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i),a=Math.atan2(z,x);const fold=1+.018*Math.sin(a*22+y*3)*(1.2-y*.5)+.035*(fbm(x*3+4,y*3+z*2)-.5);let Y=y*4.75+4.1;if(Y<.05)Y=.05+Y*.02;const lean=sm(3,9,Y)*-.6;p.setXYZ(i,x*5.35*fold+lean,Y*(1+.03*Math.sin(a*3)),z*4.6*fold)}g.computeVertexNormals();add(s,g,M(0x4d463d,'clothB',{b:3.5}),5.45,0,-6.2);
 // costuras do balão
 // pano caído
 const cv=new T.PlaneGeometry(1,1,70,40),q=cv.attributes.position;for(let i=0;i<q.count;i++){const u=q.getX(i)+.5,v=q.getY(i)+.5,tp=mix(1.0,4.3,u**1.5)+Math.sin(u*9)*.16+(fbm(u*7,3)-.5)*.7,fo=Math.sin(u*34+v*3)*.16*(1.1-v*.5)+(fbm(u*6,v*4)-.5)*.5;q.setXYZ(i,mix(-2.1,2.6,u)+(1-v)*(u-.6)*.9,v*tp-Math.sin(v*3.14)*.15+.03,fo+(1-v)*.9-u*.7)}cv.computeVertexNormals();const cm=M(0x9a8d74,'clothB',{b:4});cm.side=T.DoubleSide;add(s,cv,cm,.1,0,-4.5,0,.12,0);
 // cordame
 const rp=M(0x5b4630);sd=9;for(let i=0;i<34;i++){const u=i/33,a=[mix(-4,-3.6,u),rr(.5,1.7),rr(-1.6,.4)],b=[mix(-1.2,2.4,u),mix(.7,3.3,u)*rr(.6,1),-3.7-rr(0,.7)];let P=a;for(let k=1;k<=6;k++){const w=k/6,N=[mix(a[0],b[0],w),mix(a[1],b[1],w)-Math.sin(w*3.14)*1.5*(.6+u*.4),mix(a[2],b[2],w)];N[1]=Math.max(.06,N[1]);rod(s,P,N,.014,rp);P=N}}
 for(const[y,z]of[[1.55,.3],[1.2,.6],[.7,.8],[.95,-.2]])rod(s,[-6,y,-.5],[-40,.1,z*9],.035,rp);
 // cesto tombado
 const b=new T.Group();add(b,rough(new T.CylinderGeometry(1.12,.95,1.75,28,6,true),.07),Object.assign(M(0x7d5a36,'wicker',{b:5}),{side:T.DoubleSide}));add(b,new T.CircleGeometry(.95,28),M(0x4a331e,'wicker'),0,-.87,0,Math.PI/2);for(const y of[.87,.3,-.4])add(b,new T.TorusGeometry(y>.8?1.13:y>0?1.09:1.02,.06,8,30),M(0x54381f,'wood'),0,y,0,Math.PI/2);b.position.set(-5.1,1.0,-.6);b.rotation.set(.15,.35,-1.25);s.add(b);const ring=add(s,new T.TorusGeometry(.95,.06,8,30),M(0x7a5531,'wood'),-3.75,.95,-.8,.2,1.1,.3);
 // caixas
 for(const[x,z,w]of[[3.95,.6,.42],[4.55,.75,.5]]){add(s,rough(new T.BoxGeometry(w,.55,.42,4,4,4),.03),M(0x5d4932,'wood'),x,.3,z);add(s,new T.SphereGeometry(.12,8,8),M(0x3a332b),x+.03,.65,z)}
 const m1=man(0x453d38,0x2b2622,{scarf:0x3f5a6b});m1.position.set(-3.7,.1,-2.5);m1.rotation.y=.9;m1.userData.A[0].rotation.x=-.5;s.add(m1);
 const m2=man(0x2f3340,0x22242c,{scarf:0x7a6a3a});m2.position.set(1.78,.02,0);m2.rotation.y=-.5;m2.userData.L[0].rotation.x=.22;m2.userData.L[1].rotation.x=-.2;s.add(m2);
 // o fotógrafo
 const P=new T.Group(),wd=M(0xa06c3a,'wood'),dk=M(0x2a1c12,'wood'),br=new T.MeshStandardMaterial({color:0xc79a4b,metalness:.75,roughness:.35});const gy=hf(0,17.6);for(const a of[.5,2.6,4.7])rod(P,[Math.cos(a)*.13,1.0,Math.sin(a)*.13],[Math.cos(a)*.52,0,Math.sin(a)*.52],.024,wd);add(P,new T.BoxGeometry(.4,.35,.34),wd,0,1.2,.08);const bl=new T.Group();for(let i=0;i<7;i++)add(bl,new T.BoxGeometry(.33-(i%2)*.04-i*.008,.3-(i%2)*.04-i*.008,.045),dk,0,0,-i*.04);bl.position.set(0,1.2,-.13);P.add(bl);add(P,new T.CylinderGeometry(.085,.085,.14,20),br,0,1.2,-.44,Math.PI/2);add(P,new T.BoxGeometry(.43,.03,.37),br,0,1.385,.08);
 P.position.set(0,gy,17.6);s.add(P);const n=man(0x8b6b46,0xb58a55,{scarf:0xb02a22,hair:0x35220f,fur:0xe0c9a2});n.position.set(.06,gy,18.35);n.rotation.y=Math.PI;n.userData.bd.rotation.x=.24;n.userData.hd.rotation.x=-.1;n.userData.A[0].rotation.x=-1.25;n.userData.A[1].rotation.x=-1.25;s.add(n);
 sd=3;for(let i=0;i<13;i++)add(s,new T.SphereGeometry(.13,8,6),M(0x9db4c8),(i%2?.14:-.14)+i*.05,hf(0,19+i*.5)+.0,19+i*.52,0,0,0,[.8,.12,1.5]);
 const f=flakes(s,500,[14,7,20]);return{s,P,n,f,m1,m2,gy}})();

/* ---------- CENA B: a esteira de gelo ---------- */
const B=(()=>{const s=new T.Scene();s.fog=new T.Fog(0x8fb0c6,18,62);sky(s,0x3f6b8f,0xf0c9a0);s.add(new T.HemisphereLight(0xaecbe8,0x4b6f86,1.0));sun(s,0xffcf98,3.3,-14,12,9,17);
 const sea=new T.MeshStandardMaterial({color:0x0f3a50,roughness:.22,metalness:.15,bumpMap:TX.snow,bumpScale:5});add(s,ground(140,140,60,(x,z)=>(fbm(x*.4,z*.4)-.5)*.12),sea,0,-.62,0);
 const slab=new T.Group();s.add(slab);sd=44;const sh=new T.Shape(),pts=[];for(let i=0;i<34;i++){const a=i/34*6.283,r=1+rr(-.09,.09);pts.push([Math.cos(a)*11.5*r,Math.sin(a)*3.7*r])}pts.forEach((q,i)=>i?sh.lineTo(...q):sh.moveTo(...q));sh.closePath();const eg=new T.ExtrudeGeometry(sh,{depth:.75,bevelEnabled:true,bevelSize:.14,bevelThickness:.12,bevelSegments:2,steps:1});eg.rotateX(Math.PI/2);const top=M(0xeef3f8,'snow',{b:2});top.bumpMap=tex('snow',.35);add(slab,eg,[top,ICE],0,-.12,0);
 for(let i=0;i<26;i++){const m=chunk(rr(.15,.5),i%3?SNOW():ICE,i*53+3);sd=i*991+13;const a=h2(i,21)*6.283;m.position.set(Math.cos(a)*mix(8.6,10.9,h2(i,22)),.08,Math.sin(a)*mix(2.5,3.4,h2(i,23)));m.castShadow=m.receiveShadow=true;slab.add(m)}
 for(let i=0;i<34;i++){sd=i*613+17;const x=rr(-30,30),z=i%2?rr(-24,-6):rr(5.6,9),m=new T.Mesh(new T.CylinderGeometry(rr(.8,2.6),rr(.8,2.6)*1.02,.4,9),SNOW());m.scale.z=rr(.5,.9);m.position.set(x,-.42,z);m.castShadow=m.receiveShadow=true;m.userData.x=x;s.add(m)}
 // bandeira fixa (ponto de partida)
 const fl=new T.Group();rod(fl,[0,-2,0],[0,3.6,0],.05,M(0x9b6a3c,'wood'));const fg=new T.PlaneGeometry(1.5,.85,14,8);const fm=M(0xb4201f,'cloth');fm.side=T.DoubleSide;const fc=add(fl,fg,fm,.78,3.1,0);fl.position.set(-1.2,0,-4.75);s.add(fl);
 // terra ao longe, a comida
 for(let i=0;i<7;i++){const m=chunk(mix(3.4,6,h2(i,3)),i%2?SNOW():M(0x59606b),i*71+9);m.position.set(20+i*3.4,-1.5,-20-h2(i,8)*5);s.add(m)}
 const tm=new T.Group();slab.add(tm);const b=boat();b.position.y=.85;const sl=sledge();sl.add(b);sl.position.x=-3.1;tm.add(sl);const C=[[0x453d38,0x2b2622,0x3f5a6b],[0x2f3340,0x22242c,0x7a6a3a],[0x8b6b46,0xb58a55,0xb02a22]].map((c,i)=>{const m=man(c[0],c[1],{scarf:c[2],fur:i==2?0xe0c9a2:0x6b4c33});m.rotation.y=Math.PI/2;m.position.set([.4,1.7,-5.45][i],0,[.35,-.3,0][i]);tm.add(m);return m});const rp=M(0x5b4630);rod(tm,[-1.7,.4,.1],[.4,1.25,.3],.018,rp);rod(tm,[-1.7,.4,-.1],[1.7,1.25,-.3],.018,rp);C[2].userData.A.forEach(a=>a.rotation.x=-1.2);
 const st=[];for(let i=0;i<60;i++){const k=i%3,m=add(slab,new T.SphereGeometry(.12,8,6),M(0x93adc4),-9+i*.27,.015,[.35,-.3,0][k]+(i%2?.14:-.14),0,0,0,[1.5,.1,.8]);st.push(m)}
 const f=flakes(s,500,[14,7,9]);return{s,slab,tm,C,fc,fg,st,f}})();

/* ---------- CENA C: a ilha, 33 anos ---------- */
const C=(()=>{const s=new T.Scene();s.fog=new T.Fog(0x0b1420,9,38);const sk=sky(s,0x05080f,0x1c2f45);const hm=new T.HemisphereLight(0x86a8d6,0x2b3850,1.5);s.add(hm);const mo=sun(s,0xa9c6f5,2.6,-8,11,4,10);
 const hf=(x,z)=>(fbm(x*.5,z*.5)-.5)*.35+sm(3,16,-z)*fbm(x*.15+2,z*.15)*5;add(s,ground(70,60,150,hf),M(0x4a4b50,'clay',{b:4}));
 for(let i=0;i<120;i++){const m=chunk(mix(.07,.42,h2(i,2)**2),M([0x5a5a60,0x6b6158,0x43474f][i%3]),i*37+5);m.position.set((h2(i,4)-.5)*15,.02,(h2(i,6)-.5)*11-1);if(Math.hypot(m.position.x-.1,m.position.z-2.4)<.7)continue;m.castShadow=m.receiveShadow=true;s.add(m)}
 // tenda
 const tn=new T.Group(),cm=Object.assign(M(0xb09a72,'cloth',{b:3,p:{emissive:0xff7a2a,emissiveIntensity:.0}}),{side:T.DoubleSide});for(const d of[-1,1]){const g=new T.PlaneGeometry(3,2.35,22,16),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=(p.getY(i)+1.175)/2.35;p.setXYZ(i,x,y*1.85-Math.sin(y*3.14)*.13+(fbm(x*2,y*3+d)-.5)*.12,d*(1-y)*1.25)}g.computeVertexNormals();add(tn,g,cm)}rod(tn,[-1.5,0,0],[-1.5,2,0],.04,M(0x7b542f,'wood'));rod(tn,[1.5,0,0],[1.5,2,0],.04,M(0x7b542f,'wood'));tn.position.set(-2.5,.05,-1.9);tn.rotation.y=-1.02;s.add(tn);const lamp=new T.PointLight(0xffa24d,7,7,1.6);lamp.position.set(-2.5,.75,-1.9);s.add(lamp);
 const b=boat();b.position.set(2.7,.42,-1.3);b.rotation.set(.32,-.45,.08);s.add(b);
 // lata com o filme
 const bx=new T.Group(),tin=new T.MeshStandardMaterial({color:0x8f897a,metalness:.35,roughness:.42,bumpMap:TX.clay,bumpScale:.7});for(const[x,z,w,d]of[[0,.21,.62,.02],[0,-.21,.62,.02],[-.3,0,.02,.44],[.3,0,.02,.44]])add(bx,new T.BoxGeometry(w,.3,d),tin,x,.15,z);add(bx,new T.BoxGeometry(.6,.02,.42),M(0x120d08),0,.05,0);for(const y of[.05,.26])for(const z of[.223,-.223])add(bx,new T.BoxGeometry(.63,.016,.012),tin,0,y,z);const lid=new T.Group();lid.position.set(0,.31,-.22);add(lid,new T.BoxGeometry(.66,.045,.48),tin,0,.0,.22);bx.add(lid);const fr=new T.Group();for(const x of[-.15,.02,.18]){add(fr,new T.CylinderGeometry(.055,.055,.32,16),M(0x1d1815),x,.2,0,Math.PI/2);add(fr,new T.CylinderGeometry(.07,.07,.02,16),new T.MeshStandardMaterial({color:0xc79a4b,metalness:.7,roughness:.35}),x,.2,.165,Math.PI/2)}bx.add(fr);bx.position.set(.1,.05,2.4);bx.rotation.y=-.35;s.add(bx);
 // neve que sobe
 const sn=add(s,ground(70,60,150,(x,z)=>hf(x,z)*.55+(fbm(x*.8+7,z*.8)-.5)*.22),SNOW(),0,-1,0);
 const lan=new T.PointLight(0xffb060,0,9,1.5);lan.castShadow=true;lan.shadow.mapSize.set(1024,1024);lan.shadow.bias=-.004;s.add(lan);const f=flakes(s,1100,[8,6,8]);return{s,cm,lamp,lid,bx,sn,lan,f,mo,hm,sk}})();

/* ---------- CENA D: revelação ---------- */
const D=(()=>{const s=new T.Scene();s.background=new T.Color(0x070102);s.add(new T.HemisphereLight(0xff3a2a,0x200202,.35));const l=new T.SpotLight(0xff4030,60,14,.75,.7,1.4);l.position.set(-1.6,4.6,1.4);l.castShadow=true;l.shadow.mapSize.set(2048,2048);l.shadow.bias=-.001;s.add(l);
 add(s,new T.PlaneGeometry(20,20),M(0x5a3a26,'wood',{b:3}),0,0,0,-Math.PI/2);const e=M(0x7b1f1c);for(const[x,z,w,d]of[[0,-1.32,4.2,.12],[0,1.32,4.2,.12],[-2.1,0,.12,2.76],[2.1,0,.12,2.76]])add(s,new T.BoxGeometry(w,.34,d),e,x,.17,z);add(s,new T.BoxGeometry(4.2,.03,2.7),M(0x3a0d0c),0,.02,0);
 const c=document.createElement('canvas');c.width=960;c.height=644;const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;const g=new T.PlaneGeometry(3.3,2.21,40,28);const ph=new T.Mesh(g,new T.MeshStandardMaterial({map:tx,roughness:.5}));ph.rotation.x=-Math.PI/2;ph.position.y=.13;ph.receiveShadow=true;s.add(ph);
 const wt=new T.Mesh(new T.PlaneGeometry(4.1,2.6,60,40),new T.MeshStandardMaterial({color:0x300404,transparent:true,opacity:.28,roughness:.08,metalness:.4}));wt.rotation.x=-Math.PI/2;wt.position.y=.2;s.add(wt);
 // pinças
 const tg=new T.Group(),br=new T.MeshStandardMaterial({color:0xb98c4a,metalness:.7,roughness:.4});rod(tg,[0,0,0],[1.5,1.1,.9],.03,br);rod(tg,[.05,.0,.08],[1.5,1.1,.9],.03,br);tg.position.set(1.55,.15,.95);s.add(tg);return{s,c,tx,g,wt,tg,l}})();
const im=new Image();im.src='crash2.jpg';window.ready=im.decode().then(()=>{});
function develop(u){const c=D.c.getContext('2d');c.globalCompositeOperation='source-over';c.fillStyle='#e9dcc8';c.fillRect(0,0,960,644);c.globalAlpha=cl(u);c.globalCompositeOperation='multiply';c.drawImage(im,0,0,960,644);c.globalAlpha=1;D.tx.needsUpdate=true}
const cam=new T.PerspectiveCamera(30,16/9,.05,300);
const V=(a)=>new T.Vector3(...a);
function path(keys,t){let i=0;while(i<keys.length-2&&t>keys[i+1][0])i++;const a=keys[i],b=keys[i+1],u=sm(a[0],b[0],t);cam.position.lerpVectors(V(a[1]),V(b[1]),u);cam.up.set(0,1,0);cam.lookAt(V(a[2]).lerp(V(b[2]),u));cam.fov=mix(a[3],b[3],u);cam.updateProjectionMatrix()}
function boil(k){dyn.forEach((g,i)=>{g.userData.bd.rotation.z=(h2(k,i)-.5)*.022;g.userData.hd.rotation.z=(h2(k,i+40)-.5)*.05;g.userData.hd.rotation.y=(h2(Math.floor(k/9),i+9)-.5)*.25})}
const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4}),cp=new EffectComposer(R,rt),rp0=new RenderPass(A.s,cam),ao=new GTAOPass(A.s,cam,W,H),bk=new BokehPass(A.s,cam,{focus:17,aperture:.0004,maxblur:.006}),op=new OutputPass();ao.updateGtaoMaterial({radius:.55,distanceExponent:1.4,thickness:1.2,scale:1.15,samples:12});ao.updatePdMaterial({lumaPhi:10,depthPhi:2,normalPhi:3,radius:5,rings:2,samples:10});cp.addPass(rp0);cp.addPass(ao);cp.addPass(bk);cp.addPass(op);cam.near=.3;cam.far=170;
function post(S,f,ap,mb){rp0.scene=ao.scene=bk.scene=S;bk.uniforms.focus.value=f;bk.uniforms.aperture.value=ap;bk.uniforms.maxblur.value=mb;bk.uniforms.nearClip.value=cam.near;bk.uniforms.farClip.value=cam.far;cp.render()}
window.draw=(sc,t,k,q=.92)=>{let S;boil(k);R.toneMappingExposure=1;
 if(sc=='A'){const e=1.32+A.gy,e0=[0,e,17.2];S=A.s;A.P.visible=A.n.visible=t>1.4;path([[0,e0,[0,e+1.62,0],30],[1.0,e0,[0,e+1.62,0],30],[3.7,[4.4,2.3,20.2],[-.4,1.7,8],34],[6.4,[2.3,2.05,22.0],[-.5,1.75,10],33],[9.0,[-2.35,1.95,20.7],[.35,1.45,16.6],32],[12.2,[-1.75,1.72,16.4],[.12,1.5,18.3],31],[16.5,[-1.2,1.62,16.1],[.1,1.52,18.3],28]],t);fall(A.f,t+5,.5);const c=sm(11.6,12.3,t);A.n.userData.A[1].rotation.x=-1.25-.25*Math.sin(cl((t-11.3)/.7)*3.14)}
 if(sc=='B'){S=B.s;const ph=t*3.7,x=-2+t*.62;B.tm.position.x=x;B.slab.position.x=3.6-t*.98;B.slab.position.y=Math.sin(t*.8)*.04;B.slab.rotation.z=Math.sin(t*.55)*.006;B.C.forEach((m,i)=>walk(m,ph+i*1.9,i==2?.42:.38));B.C[2].userData.A.forEach(a=>a.rotation.x=-1.25);B.st.forEach((m,i)=>m.visible=m.position.x<x+[.2,1.5,-5.7][i%3]);const p=B.fg.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,Math.sin(p.getX(i)*4-t*7)*.09*(p.getX(i)+.75));p.needsUpdate=true;B.fg.computeVertexNormals();fall(B.f,t,.9);
  path([[0,[5.2,1.25,6.2],[1.2,1.0,0],33],[4.2,[3.2,2.0,9.6],[.2,.9,0],33],[8.2,[-.5,4.6,15.5],[-.6,.2,-.6],33],[14,[-1.4,5.6,16.5],[-1.4,.1,-.8],33]],t)}
 if(sc=='C'){S=C.s;const y=sm(5,16.5,t),w=sm(17.6,19.2,t);C.lamp.intensity=7*(1-sm(5.2,8.2,t))*(.85+.15*h2(k,3));C.cm.emissiveIntensity=.34*(1-sm(5.2,8.2,t))*(.9+.1*h2(k,3));C.sn.position.y=mix(-.42,.4,y)-w*.32;const day=.5+.5*Math.sin(t*5.2),fl=sm(11.4,12.4,t)*(1-sm(16.2,17,t));C.mo.intensity=mix(2.6,.7+day*2.6,fl);C.hm.intensity=mix(1.5,.8+day*1.1,fl);C.mo.position.x=mix(-8,-10+20*((t*.83)%1),fl);C.lan.intensity=w*16*(.92+.08*h2(k,5));C.lan.position.set(mix(4,1.0,w),1.25,mix(5,3.5,w));C.lid.rotation.x=-1.95*sm(19.4,20.6,t);C.bx.position.y=.05+w*.12;fall(C.f,t*(1+fl*2.2),1.0);
  path([[0,[1.2,2.5,8.6],[-.5,.9,-1],33],[6,[.7,1.7,6.9],[-.2,.65,-.2],33],[11,[.35,1.0,4.9],[.1,.25,2.2],33],[17,[.25,.95,4.7],[.1,.22,2.3],33],[22,[.2,1.3,3.95],[.1,.24,2.4],32]],t)}
 if(sc=='D'){S=D.s;develop(sm(.2,3.4,t));const p=D.wt.geometry.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,Math.sin(p.getX(i)*3+t*2.2)*.014+Math.sin(p.getY(i)*5-t*2.8)*.012);D.wt.geometry.computeVertexNormals();p.needsUpdate=true;D.tg.rotation.y=Math.sin(t*1.4)*.05;path([[0,[.5,4.6,2.9],[.1,0,.1],33],[6,[0,3.6,.35],[0,0,0],33]],t)}
 const F={A:[mix(17,cam.position.distanceTo(V([.05,1.5,18.3])),sm(5.4,8.2,t)),mix(.00005,.0011,sm(5.4,9,t)),.0075],B:[cam.position.distanceTo(V([-1,1,0])),.00035,.006],C:[mix(8.5,cam.position.distanceTo(V([.1,.3,2.4])),sm(5,10,t)),mix(.0005,.0014,sm(5,11,t)),.008],D:[cam.position.y,.0008,.004]}[sc];post(S,...F);return R.domElement.toDataURL('image/jpeg',q)};
