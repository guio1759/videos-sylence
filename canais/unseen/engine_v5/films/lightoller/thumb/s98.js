import{T,V,rig,LENS,eyesOf,PI,cl,sm}from'./core.js';
import{DAY,on,L_DOOR}from'./kit_d.js';
export const shots=[
{id:'s98_A',beats:['s03b08'],t0:98,t1:100,set:'nightsea',state:'sinking',cast:['light12'],catch:1,
 relight:{rimI:1.5,rimC:[1,.72,.42],rimD:[70,16],sunI:.6,grade:{exposure:1.25,contrast:1.12,sat:1.15}},face:{fill:.30},
 async setup(c){const S=c.set,a=await c.actor('light12');a.lifebelt(true);{const Z=window.TH.Z;if(Z){a.place(Z[0],Z[1],Z[2]);a.mountY=0}else S.board(a,'officer_fwd')}a.pose('idle');a.emotion('afraid',.8);a.face_('browSad',[[97,.5]]);a.face_('jaw',[[97,.30]]);a.face_('wide',[[97,.35]]);a.face_('gaze',[[97,[window.TH.g??.45,.06]]]);a.stare(97,101);c.a=a;c.before(t=>{S.sink(window.TH.sk??.42);S.lights(1)});c.key=1},
 camera:(t,c)=>{const e=eyesOf(c.a);const s=[-14,5,-40];return{pos:[e[0]+window.TH.dx,e[1]+window.TH.dy,e[2]+window.TH.dz],target:[e[0]+window.TH.tx,e[1]+window.TH.ty,e[2]],fov:window.TH.fov,focus:e,aperture:.18}},post:{shadow:[0,1,3,3]}},
{id:'s98_B',beats:['s09b06'],t0:358,t1:360,set:'yacht',state:'channel_home',cast:['light40'],catch:1,
 relight:DAY({rimI:1.5,rimC:[1,.55,.28],rimD:[-110,14]}),face:{fill:.45},
 async setup(c){const S=c.set;const l=await on(c,'light40',L_DOOR,{});l.hat(true);l.pose('idle');l.emotion('worried',.8);l.face_('browSad',[[350,.6]]);l.face_('frown',[[350,.45]]);l.face_('jaw',[[350,.03]]);l.face_('wide',[[350,.45]]);l.face_('gaze',[[350,[window.TH.g??-.45,.05]]]);l.stare(350,365);c.a=l;if(window.TH.pl){const q=window.TH.pl;S.setPlane({pos:t=>S.toWorld([q[0],q[1],q[2]]),dir:t=>[q[3],q[4],q[5]],bank:t=>q[6],fire:t=>1});if(q[7])S.planeScale=q[7]}c.hide(S.boat.getObjectByName('house')||new T.Object3D())},
 camera:(t,c)=>{const e=eyesOf(c.a);return{pos:[e[0]+window.TH.dx,e[1]+window.TH.dy,e[2]+window.TH.dz],target:[e[0]+window.TH.tx,e[1]+window.TH.ty,e[2]],fov:window.TH.fov,focus:e,aperture:.2}}}];
