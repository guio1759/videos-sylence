// Cheap people for groups. One GLB per id is parsed once; every member is a real Char (pose, look, place, path, hat ... all work) with its own skeleton,
// but shares geometry and textures and has no face morphs: the expression is baked at creation, blinks swap a second baked face.
import * as T from 'three';import{GLTFLoader}from'three/examples/jsm/loaders/GLTFLoader.js';import*as SK from'three/examples/jsm/utils/SkeletonUtils.js';
import{Char,EMO,H}from'./char.js';
const h1=H.h1,cache={};
const load=(id,base)=>cache[base+id]??=fetch(base+id+'.glb').then(r=>{if(!r.ok)throw Error('crowd: no '+id+'.glb');return r.arrayBuffer()}).then(b=>new GLTFLoader().parseAsync(b,''));
/* positions/normals of a mesh with morph weights applied; every other attribute is shared */
function bake(mesh,w){const g=mesh.geometry,o=new T.BufferGeometry(),D=mesh.morphTargetDictionary||{};for(const k in g.attributes)o.setAttribute(k,g.attributes[k]);o.setIndex(g.index);o.boundingSphere=g.boundingSphere;o.boundingBox=g.boundingBox;
 for(const[a,rel]of[['position',g.morphAttributes.position],['normal',g.morphAttributes.normal]]){if(!rel||!g.attributes[a])continue;const s=g.attributes[a],n=new Float32Array(s.count*3);for(let i=0;i<s.count;i++){n[i*3]=s.getX(i);n[i*3+1]=s.getY(i);n[i*3+2]=s.getZ(i)}let any=false;for(const m in w){const j=D[m];if(j===undefined||!w[m])continue;any=true;const q=rel[j];for(let i=0;i<s.count;i++){n[i*3]+=q.getX(i)*w[m];n[i*3+1]+=q.getY(i)*w[m];n[i*3+2]+=q.getZ(i)*w[m]}}if(any)o.setAttribute(a,new T.BufferAttribute(n,3))}
 return o}
const face=(mood,amt,lid)=>{const w={};const m=EMO[mood]?.m||{};for(const k in m)if(k!='lid')w[k]=m[k]*amt;const l=Math.min(1,lid+(m.lid||0)*amt);for(const s of'LR'){w['blink'+s]=l;w['mid'+s]=4*l*(1-l)}return w};
/* ids: list of character ids, used in turn (or o.pick(i) -> id); n people.
   o.base 'out/', o.seed, o.mood 'worried' | [list] | (i)=>name, o.moodAmt .9, o.hat true | false | (i)=>bool, o.lifebelt, o.webbing (same forms),
   o.tint .10 cloth brightness/hue variation, o.sizes .035 height variation, o.shadow 'light' (body, cloth, hat) | 'full' | false, o.eyes 0..1 resting closure (tired .25)
   returns {group, members:[Char], update(t), each(fn), two(o), dispose()} */
export async function makeCrowd(ids,n,o={}){const base=o.base??'out/',sd=o.seed??1,G=new T.Group(),M=[],val=(v,i,d)=>v===undefined?d:typeof v=='function'?v(i):Array.isArray(v)?v[Math.floor(h1(sd+i*3.7)*v.length)%v.length]:v;
 const raw={};for(let i=0;i<n;i++){const id=o.pick?o.pick(i):ids[i%ids.length];raw[id]??=await load(id,base)}
 for(let i=0;i<n;i++){const id=o.pick?o.pick(i):ids[i%ids.length],g=raw[id],sc=SK.clone(g.scene);const mt=g.scene.userData.kind!==undefined?g.scene.userData:g.asset.extras,mood=val(o.mood,i,'worried'),hat=!!val(o.hat,i,false);
  const lid=Math.max(mt.lid??0,.0)+(o.eyes??.10)*(.6+.8*h1(sd+i*1.3)),wO=face(mood,(o.moodAmt??.9)*(.7+.5*h1(sd+i*5.1)),lid),wC={...wO,blinkL:1,blinkR:1,midL:0,midR:0};if(hat)wO.hat=wC.hat=1;const geo={};
  sc.traverse(m=>{if(!m.isMesh||!m.geometry.morphAttributes.position)return;const nm=m.name;geo[nm]=[bake(m,wO),nm=='mouth'?null:bake(m,wC)];m.geometry=geo[nm][0];m.morphTargetInfluences=undefined;m.morphTargetDictionary=undefined});
  const c=new Char(id,{scene:sc,asset:{extras:mt}},{seed:Math.floor(h1(sd+i*7.7)*97),scale:1+(h1(sd+i*2.9)-.5)*2*(o.sizes??.035)});c.crowd=1;c.idx=i;
  const k=o.tint??.10,b=1+(h1(sd+i*4.3)-.5)*2*k*1.6,r=(h1(sd+i*6.1)-.5)*k;if(c.clothMesh)c.clothMesh.material.color.setRGB(b*(1+r),b,b*(1-r));
  if(c.mouthMesh)c.mouthMesh.visible=false;const sh=o.shadow??'light';sc.traverse(m=>{if(m.isMesh)m.castShadow=sh==='full'?m.castShadow:sh==='light'?/^(skin|cloth|hat|lifebelt)$/.test(m.name):false});
  c.hat(hat);if(val(o.lifebelt,i,false))c.lifebelt(true);if(val(o.webbing,i,false))c.webbing(true);
  const up=c.update.bind(c);c.update=t=>{const shut=c._blink(t)>.5||c._sc('eyes',t)>.6;for(const nm in geo){const q=geo[nm];if(q[1]){const m=c[nm+'Mesh'];if(m)m.geometry=q[shut?1:0]}}return up(t)};
  G.add(c.group);M.push(c)}
 return{group:G,members:M,
  update(t){for(const c of M)if(c.group.visible)c.update(t);return this},
  each(f){M.forEach((c,i)=>f(c,i,k=>h1(sd*3.1+i*9.7+(k??0)*1.9)));return this},
  /* two abreast, all facing +z of `yaw`: the men on the upturned hull. x,z = centre of the front pair, dx, dz spacing, lean number or function(t) (+1 = their right); every man answers a little later than the one in front.
     hands 'front' on the shoulders of the man ahead; the front pair keeps its arms free. gap: index list of empty places */
  two(p={}){const dx=p.dx??.56,dz=p.dz??.54,yaw=p.yaw??0,c_=Math.cos(yaw),s_=Math.sin(yaw),L=p.lean??0,lag=p.lag??.05,gap=new Set(p.gap||[]);let i=0;for(let q=0;i<M.length;q++){if(gap.has(q))continue;const c=M[i++],row=Math.floor(q/2),sd=q%2?-1:1,lx=sd*dx/2+(h1(sd+q*1.7)-.5)*.05,lz=-row*dz+(h1(q*2.3)-.5)*.05;c.place((p.x??0)+c_*lx+s_*lz,(p.z??0)-s_*lx+c_*lz,yaw);c.spot=q;const f=t=>(typeof L=='function'?L(t-lag*row-.10*h1(q*3.3)):L)*(.88+.24*h1(q*5.9));c.setPose('balance',{lean:f,hands:row&&!gap.has(q-2)?'front':'free',dist:dz,crouch:.2+.4*h1(q*7.1),wob:p.wob??.6})}return this},
  dispose(){for(const c of M)c.group.traverse(m=>{if(m.isMesh){m.material.dispose()}})}}}
