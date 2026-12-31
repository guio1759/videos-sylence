// Shared helpers of s07 and s08 (Sundowner outbound and under the wall). Boat coordinates everywhere: bow +z, port +x. Camera on the port side = bow and Dunkirk on the LEFT.
import{T,V,rig,sm,mix,cl,h1,n1,PI,curve}from'./core.js';
import{makePipe}from'../chars/props_l.js';import{makeCrowd}from'../chars/crowd.js';import{makeLine,plume}from'../sets/sets.js';
export{makePipe,makeCrowd,makeLine,plume};
/** an actor on the boat at [x,y,z,yaw] */
export const on=async(c,id,p,key)=>{const a=await c.actor(id,key);c.set.ride(a);a.place(p[0],p[2],p[3]);a.mountY=p[1]||0;if(/light40|gerald/.test(id))a.hat(true);return a};
/** the same for somebody who is not on the boat */
export const off_=async(c,id,p,key)=>{const a=await c.actor(id,key);a.place(p[0],p[2],p[3]);a.mountY=p[1]||0;return a};
/** boat point -> world, as a function of t for look/grab */
export const W=(c,p)=>t=>c.set.toWorld(typeof p=='function'?p(t):p);
/** camera in boat coordinates; lean = how much of the roll the picture shows */
export const bcam=(keys,o={},lean=.5)=>{const r=rig(keys,o);return(t,c)=>c.set.cam({...r(t),focusWorld:true},lean)};
/** light crowd with clean disposal at the end of the shot. put(member,i,h) places it */
export async function crowd(c,ids,n,o,put){const cr=await makeCrowd(ids,n,{base:'../chars/out/',mood:['worried','sad','determined'],eyes:.25,tint:.14,...o});const S=c.set;
 if(put)cr.each((m,i,h)=>put(m,i,h));else S.rideCrowd(cr);for(const m of cr.members)c.added.push(m._rideH||m.group);c.added.push({removeFromParent(){cr.dispose();for(const m of cr.members)m.group.traverse(q=>{if(q.isMesh&&!/hat/.test(q.name))q.geometry.dispose?.()})}});c.after(t=>cr.update(t));return cr}
export const seat=(c,m,p,pose,o={})=>{c.set.ride(m,p[1]||0);m.place(p[0],p[2],p[3]||0);m.setPose(pose,{h:0,...o});return m};
/** warm open flame on faces */
export const flame=(c,p,I,d=6,col=[1,.46,.14])=>{const l=c.add(new T.PointLight(0xffffff,I,d,1.5));l.color.setRGB(...col);l.position.set(...p);c.before(t=>{l.intensity=I*(.80+.16*Math.sin(t*17.3)+.12*Math.sin(t*29.1+1)+.10*n1(4,t*6))});return l};
/** thin pipe smoke; wind = direction in which it is torn away */
export const smoke=(c,obj,o={})=>{const p=c.add(plume(16,{size:.020,grow:.16,rise:.16,life:1.7,wind:o.wind||[.05,0,-.42],spread:.03,a:.34,seed:o.seed||5}));c.after(t=>{const q=obj.userData.bowlTop.getWorldPosition(V());p.position.copy(q);p.set(t,[.92,.92,.94],(typeof o.a=='function'?o.a(t):o.a??.16))});return p};
/** pipe between the teeth */
export const teeth=(a,lit=.8)=>{const p=makePipe();a.sock.mouth.add(p);p.userData.ember.material.emissiveIntensity=lit;return p};
/** a coil of rope that hangs over a hand: a few uneven loops */
export function coil(n=6,r=.13,col=0xb79c68){const g=new T.Group(),m=new T.MeshStandardMaterial({color:col,roughness:.95});for(let i=0;i<n;i++){const k=1+.22*(h1(i*3.1)-.4),o=new T.Mesh(new T.TorusGeometry(r*k,.0095,7,34),m);o.scale.set(.62,1.15,1);o.position.set((h1(i)-.5)*.02,-r*k*1.12,(i-n/2)*.017);o.rotation.set((h1(i+4)-.5)*.22,(h1(i+7)-.5)*.3,(h1(i+9)-.5)*.16);o.castShadow=o.receiveShadow=true;g.add(o)}return g}
export{T,V,PI};
/** chalk on wood: a tally number, written stroke by stroke between t0 and t0+.35. p = position of the middle, r = rotation, h = height of the digits (m) */
export function chalk(c,txt,p,r,h,t0=-1e9,par=null,seed=1){const cv=document.createElement('canvas');cv.width=512;cv.height=320;const g=cv.getContext('2d');g.font='215px SetHand';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#f6f1e4';g.strokeStyle='#f6f1e4';g.lineWidth=8;g.lineJoin='round';g.translate(256,205);g.rotate(-.04);g.strokeText(txt,0,0);g.fillText(txt,0,0);g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='destination-out';for(let i=0;i<2600;i++){g.globalAlpha=.25+.6*h1(i+seed);g.fillRect(512*h1(i*1.7+seed),320*h1(i*2.9+seed),1+5*h1(i*3.3),1+2.2*h1(i*4.1))}
 const x=new T.CanvasTexture(cv);x.colorSpace=T.SRGBColorSpace;x.anisotropy=4;const u={value:1},m=new T.MeshBasicMaterial({map:x,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,color:0xe6e0d2,opacity:.92});m.onBeforeCompile=s=>{s.uniforms.uK=u;s.fragmentShader='uniform float uK;\n'+s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\ndiffuseColor.a*=smoothstep(uK+.02,uK-.02,vMapUv.x+.10*(1.-vMapUv.y));')};const o=new T.Mesh(new T.PlaneGeometry(h*2.9,h*1.81),m);o.position.set(...p);o.rotation.set(...r,'YXZ');o.renderOrder=3;(par||c.set.boat).add(o);c.added.push(o);c.before(t=>{u.value=mix(-.05,1.2,cl((t-t0)/.38));o.visible=t>=t0});return o}
