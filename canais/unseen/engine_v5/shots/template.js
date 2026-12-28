// Copy to sNN.js. One shot per camera set-up; ids sNN_01, sNN_02 ... ; t0/t1 = film seconds, each t1 = the next t0.
import{T,V,rig,LENS,orb,off,lagged,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf,mixPose,POSES,plume,makeLine,walkTracks,pairHug}from'./core.js';
export const shots=[
/* 01 what this shot is for, in one sentence; what she wants; what changes */
{id:'s02_01',beats:['s02b01'],t0:50.264,t1:54.0,set:'nome_porch',state:'sept1921_dusk',
 async setup(c){const ada=await c.actor('ada_nome'),s=c.set.anchors.ada_step;
  ada.place(s[0],s[2],s[3]).pose('sew',{on:'sit',seat:.36}).emotion('neutral',1);if(s[1])ada.mountY=s[1];
  c.a=ada},
 camera:rig([{t:50.3,pos:[1.9,1.0,3.1],target:[.05,.8,-.2],fov:LENS.normal},{t:54,pos:[1.75,1.0,2.9],target:[.05,.8,-.2],fov:32}],{hand:.12}),post:{aperture:.25}},
];
