// Shared by s09, s10, s11 (Animator D): riding actors, crowds that are cleaned up, the fighter's flight, the dodge.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES}from'./core.js';
import{makeCrowd}from'../chars/crowd.js';import{halfBeam}from'../sets/ykit.js';
/** nobody hangs through the bulwark: furthest x at which a body of this kind still lies / stands inside the hull */
const beamIn=(a,b,m)=>Math.min(...[0,.25,.5,.75,1].map(u=>halfBeam(a+(b-a)*u)))-m;
export const standX=(x,z)=>{const l=Math.max(.05,beamIn(z-.35,z+.35,.62));return Math.max(-l,Math.min(l,x))};
const inside=p=>{if(p.y>.2)return p;const f=Math.cos(p.yaw||0),lie=p.pose=='lieDeck',l=lie?beamIn(p.z-.7,p.z+1.0*f,.24):beamIn(p.z-.3,p.z+.3,.30);if(Math.abs(p.x)<=l)return p;return Math.abs(p.x)-l>.16?null:{...p,x:Math.sign(p.x)*l}};
export const F=x=>Math.round(x*24)/24,D2=PI/180;
/** clear June day: warm sun from behind-starboard, cool shadow side, little haze */
export const DAY=(o={})=>({sunI:5.6,sunC:[1,.86,.62],ambI:1.12,skySat:1.0,haze:3,fog:{c:[.42,.50,.58],s:[.95,.80,.58],d:.0009,h:.005,start:22},rimI:1.1,rimC:[1,.90,.80],rimD:[-150,16],...o,grade:{exposure:1.0,shoulder:.6,contrast:1.12,sat:1.10,vignette:.24,...(o.grade||{})}});
export const GOLD=(o={})=>({rimI:1.2,rimC:[1,.84,.66],...o,grade:{exposure:1.0,contrast:1.12,sat:1.12,...(o.grade||{})}});
/** human on the boat: spot = [x,z,yaw,y] */
/** the panes are hazy in front of a face: take them out for the lens */
export const noglass=c=>{if(c._ng)return;c._ng=1;for(const n of['front','back','port','star'])c.set.D['wh_'+n]?.traverse(o=>{if(o.isMesh&&/glass/.test(o.name))c.hide(o)})};
export async function on(c,id,spot,o={}){if(c.set.id=='yacht')noglass(c);const a=await c.actor(id,o.key||id);a.gr=null;c.set.ride(a);if(!o.path)a.place(spot[0],spot[1],spot[2]||0);if(spot[3])a.mountY=spot[3];if(o.hat!==false)a.hat(true);return a}
export const WHL=[0,1.83,0];
/** Roger at the wheel; turn follows the real wheel */
export async function roger(c,o={}){const r=await on(c,'roger',WHL,{hat:false,...o});r.pose('helm',{hub:1.06,r:.28,turn:()=>-c.set.wheelNow});return r}
export const L_DOOR=[-1.43,.98,PI];
/** a crowd on deckPlaces. o.idx = list of places, or n + from; o.skip. Disposed with the shot */
export async function crowd(c,o={}){const S=c.set,sk=new Set(o.skip||[]),L0=o.places||S.deckPlaces.map(p=>inside(p)),I=(o.idx||Array.from({length:o.n??54},(_,i)=>i+(o.from||0))).filter(i=>!sk.has(i)&&L0[i]);
 const cr=await makeCrowd(o.ids||['soldier2','soldier3','soldier4'],I.length,{base:'../chars/out/',seed:o.seed??4,mood:o.mood||['worried','afraid','neutral'],moodAmt:o.amt??.9,hat:o.hat||(i=>h1(i*3.3+1)<.8),webbing:i=>h1(i*5.1)<.3,tint:.14,sizes:.04,eyes:.08,shadow:'light',...o.raw});
 const P=I.map(i=>L0[i]);S.rideCrowd(cr,P,0);cr.members.forEach((m,i)=>{m.pl=P[i];m.ix=I[i];m.h=k=>h1(I[i]*9.7+3.1+(k||0)*1.9)});
 c.added.push({removeFromParent(){for(const m of cr.members){m._rideH?.removeFromParent();m.group.traverse(q=>{if(q.isMesh&&!q.geometry._keep)q.geometry.dispose?.()})}cr.dispose()}});
 c.after(t=>cr.update(t));c.cr=cr;return cr}
/** the fighter: To = moment it is overhead (z=0), N = moment the nose comes up; x = where it crosses, k = slant */
export function flight(o){const{To,N}=o,v=o.v??50,ps=o.pass??6.5,a=o.dive??.30,x0=o.x??.8,k=o.k??-.10,lev=N+(o.late??.45),up=To+(o.climbAt??.5),sp=x=>Math.log(1+Math.exp(3*x))/3;
 const pos=t=>{const u=t-To;return[x0+k*v*Math.min(u,.6)*1+.6*Math.sin(t*.9)*sm(0,-3,u)+(o.away??0)*Math.max(0,u-.8)**2,ps+Math.tan(a)*v*sp(lev-t)+Math.tan(o.climb??.42)*v*sp(t-up),v*u]};
 const pitch=t=>mix(-a-(o.duck??.05),.045,EASE.a(cl((t-N)/.42)))+(o.climb??.42)*sm(up-.35,up+.7,t);
 return{pos,pitch,dir:t=>{const y=Math.atan(k);return[Math.sin(y)*Math.cos(pitch(t)),Math.sin(pitch(t)),Math.cos(pitch(t))*Math.cos(y)]},bank:t=>.05*Math.sin(t*2.1)+(o.bank??-.7)*sm(up+.1,up+1.5,t),fire:t=>o.guns?sm(o.guns,o.guns+.03,t)*(1-sm(o.guns+1.05,o.guns+1.1,t)):0}}
/** the boat's answer to the wheel. T = wheel over, k=+1 port / -1 starboard */
export const dodge=(t,T0,k,o={})=>{const u=t-T0,h=o.heel??21;return{roll:-k*h*sm(.05,.95,u)*(1-sm(o.hold??2.0,(o.hold??2.0)+1.3,u))-k*h*-.22*bump(u,(o.hold??2)+1.5,.5,.9),head:k*(o.head??36)*sm(.05,2.5,u),x:k*(o.shift??6)*sm(.10,2.1,u),wheel:k*2.9*sm(-.05,.60,u)*(1-sm(2.2,3.6,u))}};
export const put=(S,d,x=0)=>{S.setRoll(d.roll);S.setHeading(d.head);S.setOffset(d.x+x,0);S.setWheel(d.wheel)};
/** white rows of water, x at z=0, slope */
export const rows=(t0,dt,x=0,z0=-30,z1=28,k=0,o={})=>({t0,dt,from:[x+k*z0,z0],to:[x+k*z1,z1],rows:2,gap:.8,h:2.0,width:1.05,...o});
export{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES};
/** people on fixed ground (the quay): list of [x,z,yaw] or paths; y = height of the ground */
export async function groundCrowd(c,n,y,f,o={}){const cr=await makeCrowd(o.ids||['soldier2','soldier3','soldier4'],n,{base:'../chars/out/',seed:o.seed??6,mood:o.mood||['relieved','neutral','happy'],moodAmt:.9,hat:o.hat||(i=>h1(i*3.3+1)<.8),webbing:i=>h1(i*5.1)<.3,tint:.14,sizes:.04,shadow:'light'});const g=c.add(new T.Group());g.position.y=y;g.add(cr.group);cr.members.forEach((m,i)=>{m.h=k=>h1(i*9.7+3.1+(k||0)*1.9);const lk=m.look.bind(m);m.look=(at,q={})=>{const s=p=>{p=p?.update?eyesOf(p):Array.isArray(p)?p:[p.x,p.y,p.z];return[p[0],p[1]-y,p[2]]};return lk(at==null?at:t=>s(typeof at=='function'?at(t):at),q)};f(m,i)});c.added.push({removeFromParent(){for(const m of cr.members)m.group.traverse(q=>{if(q.isMesh)q.geometry.dispose?.()});cr.dispose()}});c.after(t=>cr.update(t));return cr}
