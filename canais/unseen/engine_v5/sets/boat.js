// Actors on anything that moves (upturned hull, yacht, pinned grating). Works with plain characters (demo) and with the dressed actors of shots/core.js.
import{T}from'./lib.js';
const arr=v=>v?.isVector3?[v.x,v.y,v.z]:v,V=(a)=>new T.Vector3(...a);
/** board(actor, group, {x,y,z,yaw}): parents the actor to `group`. From then on place()/path()/mountY are in the LOCAL metres of the group (y = local floor height),
 *  while look / reach / grab / contact targets stay true WORLD points (converted here every frame). Call it once in setup(), before the other calls of the actor.
 *  The group must be moved in set.update(), which runs before the actors are posed. board(actor,null) puts him back in the scene. */
export function board(c,g,{x=0,y=0,z=0,yaw=0}={}){
 let h=c.holder;if(!h){if(c.group.userData.holder)h=c.group.parent;else{h=new T.Group();c.group.parent?.add(h);h.add(c.group);c.group.userData.holder=1}}
 if(!g){let r=h.parent;while(r?.parent)r=r.parent;r?.add(h);return c}
 g.add(h);h.position.set(0,y,0);if(c.holder)c.mountY=y;c.place(x,z,yaw);if(c._brd)return c;c._brd=1;
 const M=new T.Matrix4(),on=()=>{const p=h.parent;return p&&!p.isScene?p:null};
 const loc=w=>{const p=on();return p?V(arr(w)).applyMatrix4(M.copy(p.matrixWorld).invert()):w},dir=d=>{const p=on();return p?arr(V(arr(d)).transformDirection(M.copy(p.matrixWorld).invert())):d};
 const core=!!c.holder,ph=()=>core?0:h.position.y,lo=w=>{const q=arr(loc(w));return[q[0],q[1]-ph(),q[2]]};
 const lk=c.look.bind(c);c.look=(at,o={})=>lk(at==null?at:t=>lo(at.update?at.at('eyes'):typeof at=='function'?at(t):at),o);
 if(c.w2r){const w=c.w2r.bind(c);c.w2r=p=>w(lo(p));const d=c.dir2r.bind(c);c.dir2r=q=>d(dir(q));const s=c.toShoulder.bind(c);c.toShoulder=(p,...a)=>s(lo(p),...a)}
 return c}
/** collects boxes/any geometry per material and merges them into a few meshes */
import{mergeGeometries}from'three/examples/jsm/utils/BufferGeometryUtils.js';
const P_=new T.Vector3(),Q_=new T.Quaternion(),S_=new T.Vector3(1,1,1),E_=new T.Euler();
export const xf=(x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1)=>new T.Matrix4().compose(new T.Vector3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(rx,ry,rz,'YXZ')),new T.Vector3(s,s,s));
export function boxG(w,h,d,m=1,turn=0){const g=new T.BoxGeometry(w,h,d),n=g.attributes.normal,p=g.attributes.position,u=g.attributes.uv,o=(w*7.3+h*3.1+d)%1;for(let i=0;i<p.count;i++){const X=p.getX(i),Y=p.getY(i),Z=p.getZ(i),a=Math.abs(n.getX(i)),b=Math.abs(n.getY(i));let q=a>.5?[Z,Y]:b>.5?[X,Z]:[X,Y];if(turn)q=[q[1],q[0]];u.setXY(i,q[0]/m+o,q[1]/m+o*.7)}return g}
export class Bag{constructor(){this.m=new Map()}
 add(mat,geo,mx){const g=geo.clone();for(const k of Object.keys(g.attributes))if(!['position','normal','uv'].includes(k))g.deleteAttribute(k);if(!g.index){const n=g.attributes.position.count;g.setIndex([...Array(n).keys()])}if(mx)g.applyMatrix4(mx);(this.m.get(mat)||this.m.set(mat,[]).get(mat)).push(g);return this}
 box(mat,w,h,d,x,y,z,o={}){return this.add(mat,boxG(w,h,d,o.m||1,o.turn),xf(x,y,z,o.rx,o.ry,o.rz))}
 cyl(mat,r,l,x,y,z,o={}){return this.add(mat,new T.CylinderGeometry(o.r2??r,r,l,o.n||14,1,!!o.open),xf(x,y,z,o.rx,o.ry,o.rz))}
 tube(mat,pts,r,o={}){return this.add(mat,new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p)),!!o.closed,'catmullrom',o.k??.5),o.seg||24,r,o.n||7,!!o.closed))}
 flush(g,{cast=true,recv=true,name}={}){const L=[];for(const[mat,gs]of this.m){const o=new T.Mesh(gs.length>1?mergeGeometries(gs):gs[0],mat);o.castShadow=cast&&!mat.isMeshBasicMaterial;o.receiveShadow=recv;if(name)o.name=name;g.add(o);L.push(o)}this.m.clear();return L}}
