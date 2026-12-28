// Replaces the blade furs inside the two tents by shell furs (coverlets, bed pelts, floor pelts). Runs once at load, names and parents stay.
import{T,cl,mix}from'./lib.js';import{furMesh,weld,sampler,coverSkin,FurMesh}from'./fur.js';
const light=(skin,src)=>{const p=skin.attributes.position,N=p.count,L=[0,1,2].map(()=>new Float32Array(N*3));const f=sampler(src,['_lm0','_lm1','_lm2']);for(let i=0;i<N;i++){const q=f(p.getX(i),p.getY(i),p.getZ(i),5);if(q)q.forEach((v,k)=>v&&L[k].set(v,i*3))}const s=new Float32Array(N*3);L.forEach((a,k)=>{if(src.attributes['_lm'+k])skin.setAttribute('_lm'+k,new T.BufferAttribute(a,3))})};
const COVER={main:[{cx:1.32,cz:.32,w:.98,l:1.25,h:.45},{body:.24}],second:[{cx:.86,cz:.0,w:.90,l:1.18,h:.38},{body:.17}]};
export function swapFurs(tent){const id=tent.id,L=tent.parts;
 for(const[k,b]of[['coverlet',COVER[id][1].body],['coverletFlat',.05]]){const g=L[k];if(!g)continue;const old=g.children.filter(o=>o.isMesh),hide=old.find(o=>o.name!='fleece');const skin=coverSkin({...COVER[id][0],body:b,seed:id=='main'?3:8});light(skin,hide.geometry);const U=skin.userData.uv;
  const m=furMesh(skin,{layers:12,uv:i=>[U[i*2],U[i*2+1]],comb:i=>[-.10,0,.75]},{lm:1,len:.030,cell:.0019,root:[.075,.048,.032],tip:[.46,.325,.215],pale:.22});for(const o of old)g.remove(o);
  // the hide itself: closes the rim and throws the shadow
  const under=new T.Mesh(skin,new T.MeshStandardMaterial({color:0x4a3524,roughness:.95,side:T.DoubleSide}));under.name='weave';under.castShadow=under.receiveShadow=true;under.material.shadowSide=T.DoubleSide;g.add(under,m)}
 for(const k of['floor','bunk']){const g=L[k];const bl=g.children.find(o=>o.name=='fleece');const hides=g.children.filter(o=>o.isMesh&&/^leather\|6b5444/.test(o.userData.m||''));if(!bl||!hides.length)continue;const cs=sampler(bl.geometry,['color'],.05);for(const h of hides){const skin=weld(h.geometry),p=skin.attributes.position,C=[];for(let i=0;i<p.count;i++){const q=cs(p.getX(i),p.getY(i),p.getZ(i),3);C.push(q?q[0]:[.5,.4,.3])}/* blades carry root..tip shading: average a little */const avg=i=>{const c=C[i],m=(c[0]+c[1]+c[2])/3||.4;const cl_=m>.42?[.86,.79,.68]:[.60,.45,.33];return cl_};
   const m=furMesh(skin,{layers:8,col:i=>avg(i),comb:i=>[.25,0,.45]},{lm:1,len:.028,cell:.0020,root:[.24,.185,.14],tip:[.98,.90,.80],pale:.10});g.add(m)}g.remove(bl)}
}
