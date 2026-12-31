// Scene 3: under, up, and the last of the ship.
import{T,V,rig,LENS,orb,off,curve,EASE,bump,kick,sm,mix,cl,h1,n1,PI,eyesOf}from'./core.js';
import{DEEP,BLAST,SINK,DARK,pinned,struggle,hullMen,carry,wisp,tread,FN,FU}from'./kit_a.js';
const HIT=89.75;// the wall of bubbles is on his body
const BL=t=>t<HIT?.22*Math.pow(cl((t-(HIT-1.3))/1.3),1.5):.22+(t-HIT)/4.5;
const FALL=t=>curve([[96.0,.05],[96.95,.22],[98.5,.90,'l'],[98.95,.97,'l']],t),WAVE=t=>cl((t-98.38)/8,0,.99);
/** soft light seen deep in the shaft */
const glowSprite=(c,g,y)=>{const m=new T.Mesh(new T.PlaneGeometry(9,9),new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{g:{value:0}},vertexShader:'varying vec2 q;void main(){q=uv*2.-1.;vec4 p=modelViewMatrix*vec4(0.,0.,0.,1.);p.xy+=position.xy;gl_Position=projectionMatrix*p;}',fragmentShader:'varying vec2 q;uniform float g;void main(){float r=length(q);float a=pow(max(0.,1.-r),2.4);gl_FragColor=vec4(vec3(.35,.95,1.15)*a*g*1.6,1.);}'}));m.frustumCulled=false;m.renderOrder=9;c.add(m);c.before(t=>{m.position.set(0,y(t),-1.8);m.material.uniforms.g.value=g(t)});return m};
const swim=async(c,o={})=>{const a=await c.actor('light12');a.lifebelt(true);return a};
const SK={rimI:1.5,rimC:[.62,.76,1],rimD:[40,14]},DK={rimI:1.6,rimC:[.62,.76,1],rimD:[24,14],shipK:[.26,.42,.75]};
import{board}from'../sets/sets.js';import{burst,NU}from'../sets/night.js';
export const shots=[
/* 01 cold */
{id:'s03_01',beats:['s03b01'],t0:60.328,t1:62.9,...DEEP,face:FU,cast:['light12'],
 async setup(c){const S=c.set,a=await swim(c);carry(c,a,t=>{const e=Math.exp(-(t-60.2)*1.5);return{p:[.1,2.7+1.0*e+.2*sm(61.3,63,t),2.9],r:[1.7*e,.45,.35*e+.08*Math.sin(t*1.3)]}});a.pose('swimUp',{period:2.2,power:.6});a.emotion('afraid',1.1);a.look([.8,4.5,6]);const w=c.add(S.wisps([.020,.011,.007],30,.10),a.B.head);c.after(t=>{w.userData.set(t,[.2,1,-.3],1);const m=a.at('mouth');S.mouth([m.x,m.y,m.z],1)});c.before(t=>{S.dive(t-59.50,[0,3.5,3.4]);S.flow(.15)})},
 camera:rig([{t:60.3,pos:[1.1,3.0,5.5],target:[.05,3.35,2.8],fov:38},{t:62.9,pos:[.95,3.15,4.4],target:[.1,3.35,2.85],fov:32,ease:'l'}],{hand:.4}),post:{shadow:[0,3,2.7,2]}},
/* 02 a thousand knives */
{id:'s03_02',beats:['s03b01'],t0:62.9,t1:66.298,...DEEP,face:FU,cast:['light12'],
 async setup(c){const S=c.set,a=await swim(c);carry(c,a,t=>({p:[0,2.72+.03*Math.sin(t*1.7),2.7],r:[0,.35,.05*Math.sin(t*1.3)]}));a.pose('alert');for(const s of['L','R']){const q=s=='L'?1:-1;a.grab(s,{at:t=>{const p=a.at('chin'),k=sm(64.35,64.6,t)*(1-.35*sm(65.6,66.3,t)),w=.03*Math.sin(t*2.3+q);return[p.x+mix(q*.42,q*.10,k),p.y+mix(-.34+w,-.17,k),p.z+mix(.20,.10,k)]},f:t=>[-q*.35,.8,.3],n:[-q*.6,0,-.7],curl:t=>.2+.5*sm(64.35,64.6,t),w:[[60,1]]})}a.emotion('afraid',.9).emotion('sad',1.0,{t:64.5,blend:.2}).emotion('afraid',1.1,{t:65.5,blend:.4});a.eyes(0,{t:62}).eyes(.85,{t:64.45,blend:.15}).eyes(0,{t:65.35,blend:.25});a.face_('squint',[[64.4,0],[64.6,.9],[65.3,.8],[65.6,.1]]).face_('stretch',[[64.4,.1],[64.6,.8],[65.4,.6],[65.8,.2]]);a.key('sh',[[64.4,[0,0]],[64.6,[.3,.3],'out'],[65.6,[.1,.1]],[66.4,[.1,.1]]]);a.look([.9,3.6,5],{t:62}).look([-.8,2.2,1],{t:65.5,blend:.3});const w=c.add(S.wisps([.020,.011,.007],30,.10),a.B.head);c.after(t=>{w.userData.set(t,[.3,1,-.4],1);const m=a.at('mouth');S.mouth([m.x,m.y,m.z],.3+.8*bump(t,64.6,.1,.8))});c.before(t=>{S.flow(.15+.5*sm(65.3,66.3,t))})},
 camera:rig([{t:62.9,pos:[.72,3.18,3.85],target:[.03,3.28,2.75],fov:27},{t:66.3,pos:[.60,3.18,3.72],target:[.03,3.28,2.75],fov:24,ease:'l'}],{hand:.25,shakes:[{t:64.5,a:.3}]}),post:{aperture:.3,shadow:[0,3.2,2.7,1.6]}},
/* 03 the ship breathes in: he is a leaf */
{id:'s03_03',beats:['s03b02'],t0:66.298,t1:70.6,...DEEP,face:FU,cast:['light12'],
 async setup(c){const S=c.set,a=await swim(c),u=t=>EASE.in(cl((t-66.6)/5.2));a.pose('swimUp',{period:.95,power:1});a.emotion('afraid',1.1);a.look([1,3,7],{t:65}).look([0,.8,-2],{t:67.6,blend:.3}).look([1,3.4,7],{t:69,blend:.3});c.g=carry(c,a,t=>{const v=u(t);return{p:[.9-.7*v,2.75-1.25*v,3.5-2.3*v],r:[-.9*sm(67.5,69.4,t),.4+.9*sm(66.8,68.6,t)-1.7*sm(68.8,70.4,t),.55*sm(67,68.3,t)-1.0*sm(68.4,70.2,t)]}});c.after(t=>{const m=a.at('mouth');S.mouth([m.x,m.y,m.z],1)});c.before(t=>{S.flow(1);S.bend(.1);S.lights(1,.5)})},
 camera:(t,c)=>{const p=c.g.position;return rig([{t:66.3,pos:[2.1,2.6,7.0],target:[p.x+.05,p.y+.25,p.z],fov:36},{t:70.6,pos:[1.8,2.2,4.9],target:[p.x,p.y+.15,p.z],fov:40,ease:'l'}],{hand:.45})(t)},post:{shadow:[.3,1.6,1,4]}},
/* 04 slam */
{id:'s03_04',beats:['s03b02'],t0:70.6,t1:72.458,...DEEP,face:FU,pose:24,step:24,cast:['light12'],
 async setup(c){c.hide(c.set.drift);const S=c.set,H=72.11,a=await swim(c),v=t=>EASE.in(cl((t-70.3)/(H-70.3)));c.g=carry(c,a,t=>{const k=v(t);const n=[0,.5,.866],d=.135+1.9*(1-k);return{p:[.5*(1-k),.823+n[1]*d+.5*(1-k)*.4,-.475+n[2]*d],r:[-.5236-.7*(1-k)*Math.sin(k*3),-1.5*(1-k),.7*(1-k)]}});a.pose('swimUp',{t:60,period:.95,power:1}).pose('pinned',{t:H-.12,blend:.14,push:0});a.emotion('afraid',1.1);a.key('sp',[[H-.02,[.15,0,0]],[H+.06,[-.25,0,0],'out'],[H+.4,[0,0,0]]]);a.key('hd',[[H,[.25,0,0]],[H+.12,[-.45,0,0],'out'],[H+.5,[0,0,0]]]);a.look([.8,2.4,3]);wisp(c,a,[.2,.3,-1],t=>.6+1.2*bump(t,H+.1,.08,.3));c.before(t=>{S.flow(1);S.bend(t<H?.1:.40+.5*Math.exp(-(t-H)*6)*Math.cos((t-H)*22));S.lights(1,t>H?.9:.3)})},
 camera:(t,c)=>{const p=c.g.position;return rig([{t:70.6,pos:[1.5,2.2,4.3],target:[p.x,p.y+.3,p.z-.1],fov:42},{t:72.1,pos:[1.15,1.6,1.55],target:[p.x,p.y+.45,p.z-.2],fov:36},{t:72.5,pos:[1.12,1.6,1.5],target:[p.x,p.y+.45,p.z-.2],fov:36}],{hand:.4,shakes:[{t:72.11,a:1.1}]})(t)},post:{shadow:[0,1.2,0,2.6]}},
/* 05 from inside the shaft: a man on a sheet of wire, and under him nothing */
{id:'s03_05',beats:['s03b03'],t0:72.458,t1:75.85,...DEEP,face:FU,step:24,cast:['light12'],
 async setup(c){const a=await pinned(c,{push:t=>.3+.4*bump(t,74,.4,.6),bend:.7,air:.6});struggle(a,.8);a.look([0,3,3])},
 camera:rig([{t:72.4,pos:[.35,-2.0,-1.9],target:[0,1.1,-.45],fov:44,roll:.03},{t:75.9,pos:[.25,-5.8,-1.95],target:[0,1.1,-.45],fov:38,roll:-.05,ease:'s'}],{hand:.12}),post:{shadow:[0,1,-.4,2.8]}},
/* 06 the wire gives a little more */
{id:'s03_06',beats:['s03b03'],t0:75.85,t1:78.323,...DEEP,face:{fill:.2,col:[.95,.95,.95],eye:.16},cast:['light12'],
 async setup(c){const a=await pinned(c,{fear:1.1,push:t=>.5*(1-sm(76.5,77.6,t)),bend:t=>curve([[75.8,.45],[77.0,.55],[77.75,1.15,'in'],[78.4,1.1]],t),fl:.5,air:.5});a.key('hd',[[76,[0,0,0]],[76.8,[.25,.35,0]],[78.4,[.25,.35,0]]]);a.look([.9,1.2,1.0],{t:75}).look([.9,.7,.1],{t:76.7,blend:.3,blink:false});a.stare(76,78.4)},
 camera:rig([{t:75.8,pos:[1.25,1.05,.45],target:[.16,1.22,-.55],fov:32,roll:.10},{t:78.4,pos:[1.12,1.08,.36],target:[.14,1.22,-.58],fov:32,roll:.05,ease:'l'}],{hand:.3,shakes:[{t:77.7,a:.5}]}),post:{aperture:.2,shadow:[0,1.2,-.5,1.8]}},
/* 07 his own words, years later. The struggle goes out of him */
{id:'s03_07',beats:['s03b04'],t0:78.323,t1:81.1,...DEEP,face:FU,step:24,cast:['light12'],
 async setup(c){const a=await pinned(c,{fear:.9,push:0,bend:.8,air:t=>.5*(1-sm(79.5,80.8,t)),lights:t=>1-.45*sm(79,81,t),fl:.4});struggle(a,.25,78,80);a.emotion('sad',.9,{t:79.3,blend:1.0});a.look([.6,2.4,1.6],{t:77}).look([.2,3.6,3],{t:80.0,blend:.6});a.stare(78.4,80.2);a.eyes(0,{t:78}).eyes(.42,{t:80.3,blend:.8})},
 camera:rig([{t:78.3,pos:[.34,1.70,.36],target:[0,1.44,-.62],fov:24,roll:.03},{t:81.1,pos:[.28,1.67,.22],target:[0,1.44,-.62],fov:22,roll:-.03,ease:'l'}],{hand:.12}),post:{aperture:.35,shadow:[0,1.3,-.5,1.5]}},
/* 08 the hand lets go */
{id:'s03_08',beats:['s03b04'],t0:81.1,t1:84.1,...DEEP,face:FU,step:24,cast:['light12'],
 async setup(c){const a=await pinned(c,{fear:.4,push:0,slack:t=>sm(81.7,83.6,t),bend:.8,air:.1,lights:.55,fl:.3});a.emotion('sad',.6);a.eyes(.5,{t:80}).eyes(.8,{t:83,blend:.8});a.look([-.2,3,3]);c.hide(c.set.rays[0][0])},
 camera:rig([{t:81.0,pos:[-.72,1.45,.72],target:[-.17,1.24,-.42],fov:36,roll:-.05},{t:84.1,pos:[-.66,1.48,.80],target:[-.15,1.26,-.36],fov:36,ease:'l'}],{hand:.1}),post:{aperture:.25,shadow:[0,1.1,-.4,1.8]}},
/* 09 something deep in the ship */
{id:'s03_09',beats:['s03b05'],t0:84.1,t1:87.0,...BLAST,face:FU,step:24,
 async setup(c){const a=await pinned(c,{fear:.4,slack:1,bend:t=>.8-.1*sm(86,87,t),air:.1,lights:.45,fl:.3,glow:t=>.9*Math.pow(sm(84.8,87.6,t),1.5),blast:t=>.09*sm(84.6,87.2,t)});a.eyes(.8);a.look([0,3,3]);glowSprite(c,t=>Math.pow(sm(84.6,87.2,t),1.4),t=>-11+4*sm(84.6,87.2,t))},
 camera:rig([{t:84.0,pos:[1.0,1.55,.95],target:[-.05,-1.5,-1.4],fov:46},{t:87.0,pos:[.85,1.35,.75],target:[-.05,-1.5,-1.4],fov:44,ease:'l'}],{hand:.12}),post:{shadow:[0,1,-.4,2.6]}},
/* 10 light on his face from below: the eyes open */
{id:'s03_10',beats:['s03b05','s03b06'],t0:87.0,t1:HIT-.12,...BLAST,face:FU,cast:['light12'],
 async setup(c){const a=await pinned(c,{fear:.3,slack:t=>1-sm(88.6,89.2,t),bend:t=>.7-.6*sm(88.2,89.6,t),flow:t=>1-sm(88.0,88.8,t),air:t=>.1+.6*sm(88.4,88.8,t),lights:.5,glow:t=>.55+.45*sm(87,89.5,t),blast:BL});a.eyes(.8,{t:80}).eyes(0,{t:87.9,blend:.35});a.emotion('surprised',.8,{t:88.0,blend:.4}).emotion('afraid',1.1,{t:88.9,blend:.3});a.look([-.1,2.6,3],{t:80}).look([.35,.2,-1.0],{t:88.2,blend:.35});a.stare(88,90)},
 camera:rig([{t:87,pos:[.62,1.30,.55],target:[0,1.42,-.62],fov:27},{t:89.7,pos:[.52,1.30,.40],target:[0,1.42,-.62],fov:26,ease:'l'}],{hand:.2,shakes:[{t:88.6,a:.25},{t:88.95,a:.4},{t:89.25,a:.6},{t:89.45,a:.8}]}),post:{aperture:.3,shadow:[0,1.3,-.5,1.6]}},
/* 11 the wall of bubbles */
{id:'s03_11',beats:['s03b06'],t0:HIT-.12,t1:91.0,...BLAST,face:FU,pose:24,step:24,
 async setup(c){const a=await swim(c),S=c.set,u=t=>cl((t-HIT)/1.4);c.g=carry(c,a,t=>{const v=u(t),e=1-Math.pow(1-v,1.8);return{p:[.45*e,.89+2.5*Math.pow(v,1.25),-.36+3.0*e],r:[-.5236+1.0*bump(t,HIT+.45,.4,.8),1.1*e,.8*bump(t,HIT+.5,.35,.6)]}});a.pose('pinned',{push:0}).pose('swimUp',{t:HIT,blend:.2,period:1.1,power:1.3});a.emotion('afraid',1.1);a.look([1,5,4]);c.before(t=>{S.blast(BL(t));S.flow(0);S.bend(.1-.6*bump(t,HIT+.1,.1,.4));S.lights(.6,.6)})},
 camera:(t,c)=>{const p=c.g.position,k=sm(89.7,90.2,t);return rig([{t:89.6,pos:[1.7,1.0,3.3],target:[0,1.25,-.4],fov:42},{t:90.0,pos:[1.75,1.0,3.6],target:[p.x,p.y+.3,p.z],fov:42},{t:91.0,pos:[2.1,1.5,6.2],target:[p.x,p.y+.2,p.z],fov:42}],{hand:.5,shakes:[{t:HIT,a:1.6},{t:HIT+.18,a:.9},{t:HIT+.4,a:.6}]})(t)},post:{shadow:[0,1.5,.6,3.4]}},
/* 12 up through the dark */
{id:'s03_12',beats:['s03b06'],t0:91.0,t1:92.42,...BLAST,face:{fill:.34,col:[.85,.97,1],eye:.2},step:24,cast:['light12'],
 async setup(c){const a=await swim(c),S=c.set,y=t=>5.2+3.4*(t-91);carry(c,a,t=>({p:[.2,y(t)-.7,2.0],r:[-.12+.1*Math.sin(t*5),.35,.12*Math.sin(t*4)]}));a.pose('swimUp',{period:1.0,power:1.0});/* arms never above the shoulders: the straps of the belt hold */for(const s of['L','R']){const q=s=='L'?1:-1,u=t=>.5-.5*Math.cos((t-91)/.72*2*PI);a.grab(s,{at:t=>{const p=a.at('chin'),k=u(t);return[p.x+q*mix(.52,.30,k),p.y+mix(-.20,-.62,k),p.z+mix(.22,.10,k)]},f:t=>[q*mix(.8,.2,u(t)),mix(.25,-.9,u(t)),.3],n:[0,-.8,-.4],curl:.12,w:[[80,1]]})}a.emotion('afraid',1.1);a.look(t=>[.55,y(t)+3.2,3.0]);wisp(c,a,[0,-1,-.2],1);c.before(t=>{S.blast(.42+(t-91)/8);S.flow(0)})},
 camera:rig([{t:91,pos:[.75,6.1,3.75],target:[.2,5.20,2.1],fov:38,roll:.12},{t:92.4,pos:[.65,10.75,3.45],target:[.2,9.95,2.1],fov:36,roll:-.05,ease:'l'}],{hand:.45}),post:{shadow:[.2,7,2,5]},fade:{out:.12,color:[.55,.72,.80]}},
/* 13 air */
{id:'s03_13',beats:['s03b07'],t0:92.42,t1:94.75,...SINK,face:FN,relight:SK,cast:['light12'],
 async setup(c){const S=c.set,a=await swim(c);a.place(2.5,2.15,.5);tread(a,2.5,2.15,.5);a.mountY=t=>-1.36-.55*Math.exp(-(t-92.40)*7)+.03*Math.sin(t*3);a.emotion('surprised',1.2).emotion('afraid',1.0,{t:93.6,blend:.4});a.look([3.5,3.5,6],{t:92}).look([1.0,.2,1.0],{t:93.9,blend:.3});a.face_('jaw',[[92.4,.7],[93.1,.8],[93.5,.2],[93.8,.55],[94.3,.2],[94.7,.4]]);a.key('hd',[[92.4,[-.35,0,0]],[93.2,[-.25,0,0]],[93.8,[0,0,0]]]);a.lungs([[92.4,0],[92.9,1],[93.4,.2],[93.9,.9],[94.4,.2],[94.8,.8]],.7);c.before(t=>{S.surface(t-92.42,2.3,1.9);S.sink(.24);S.men(0)})},
 camera:rig([{t:92.4,pos:[3.15,.40,3.35],target:[2.5,.27,2.2],fov:30},{t:94.8,pos:[3.05,.38,3.2],target:[2.5,.24,2.2],fov:28,ease:'l'}],{hand:.4}),post:{aperture:.2,shadow:[2.5,.2,2.1,1.6]}},
/* 14 the boat he pushed off the roof */
{id:'s03_14',beats:['s03b07'],t0:94.75,t1:96.953,...SINK,face:FN,relight:SK,cast:['light12'],
 async setup(c){const S=c.set,a=await swim(c),H=96.58;{const g=new T.Group();c.add(g);const X=t=>curve([[94.6,2.1],[96.5,1.5]],t);c.X=X;c.before(t=>{g.position.set(X(t),0,1.3);g.updateMatrixWorld(true)});board(a,g,{x:0,y:0,z:0,yaw:-PI/2});tread(a,X,1.3,-PI/2,{wt:{R:[[95.9,1],[96.2,0]],L:[[90,1]]}})}a.mountY=t=>-1.33+.03*Math.sin(t*3)+.12*bump(t,H,.35,.6);a.emotion('afraid',.8).emotion('relieved',.6,{t:95.6,blend:.4});a.look(t=>S.world([.5,.2,1.3]));a.grab('R',{at:t=>{const p=S.world([1.02,S.deckY(1.02,1.42)+.035,1.42]);return[p[0]+.02,p[1]+.30*(1-sm(H-.14,H,t)),p[2]]},f:[-1,-.12,0],n:[0,-1,0],curl:.12,w:[[95.9,0],[96.35,1]]});a.face_('jaw',[[94.7,.4],[95.2,.1],[95.7,.45],[96.3,.1],[96.8,.4]]);await hullMen(c,['crew3','crew4'],[17,18,21,22],{pose:m=>m.setPose('kneelBoth',{})});c.before(t=>{S.sink(.27)})},
 camera:rig([{t:94.7,pos:[.25,.55,2.75],target:[1.5,.22,1.35],fov:32},{t:97,pos:[.30,.52,2.55],target:[1.38,.20,1.35],fov:32,ease:'l'}],{hand:.3,shakes:[{t:96.58,a:.25}]}),post:{aperture:.15,shadow:[1,.2,1.4,2]}},
/* 15 forty tons of funnel */
{id:'s03_15',beats:['s03b08'],t0:96.953,t1:98.95,...SINK,face:FN,relight:SK,step:24,
 async setup(c){const S=c.set,a=await swim(c);a.place(1.3,2.6,PI);a.mountY=-1.30;a.pose('swimUp',{period:1.7,power:.3});a.look([2,9,-14]);await hullMen(c,['crew3','crew4','crew1'],[5,9,10,13,14,17,18],{pose:(m,n)=>{m.setPose(n%2?'crouch':'kneelBoth',{});m.look([2,9,-14])}});/* white water along the whole length of the fallen funnel: it covers it before the cut */const wb=[[.35,0],[.62,.05],[.95,.0]].map(([u,d],i)=>[c.add(burst(170,{size:[.35,1.5],v:[3,13],up:1.1,cone:.95,g:9.8,drag:.7,life:2.2,delay:.18,col:[.20,.27,.36],a:.5,from:[3.2,.3,2.4],soft:.4,seed:31+i})),u,d]);c.after(t=>{const b=V(0,0,0).applyMatrix4(S.fun.matrixWorld),e=V(0,19,0).applyMatrix4(S.fun.matrixWorld);for(const[w,u,d]of wb){w.position.set(mix(b.x,e.x,u),.0,mix(b.z,e.z,u));w.set(t-98.44-d)}});c.before(t=>{S.sink(.30);S.funnel(FALL(t));S.wave(WAVE(t))})},
 camera:rig([{t:96.9,pos:[-2.0,.85,8.8],target:[-1.5,8.2,-18],fov:58},{t:98.5,pos:[-1.9,.8,8.6],target:[2.5,4.6,-12],fov:56,ease:'s'},{t:99,pos:[-1.9,.8,8.6],target:[2.8,4.4,-12],fov:56}],{hand:.3,shakes:[{t:98.5,a:1.6},{t:98.7,a:.8}]}),post:{shadow:[0,1,1,8]}},
/* 16 by inches */
{id:'s03_16',beats:['s03b08'],t0:98.95,t1:100.2,...SINK,face:FN,relight:SK,cast:['light12'],
 async setup(c){const S=c.set,a=await swim(c);a.place(1.5,1.3,2.4);tread(a,1.5,1.3,2.4,{only:'L'});a.mountY=t=>-1.30+.05*Math.sin(t*4);a.emotion('afraid',1.1);a.look([3,6,-9],{t:97}).look([5,.8,-6],{t:99.0,blend:.12});a.key('hd',[[98.9,[0,0,0]],[99.1,[.2,.2,0],'out'],[100,[0,0,0]]]);a.eyes(0,{t:98}).eyes(1,{t:99.03,blend:.08}).eyes(0,{t:99.35,blend:.2});a.face_('jaw',[[98.6,.6],[99.0,.3],[99.6,.6]]);a.stare(99.5,100.3);await hullMen(c,['crew3','crew4'],[5,9,10,14],{pose:(m,n)=>{m.setPose(n%2?'crouch':'kneelBoth',{});m.look([5,1,-6])}});c.before(t=>{S.sink(.30);S.funnel(1);S.surface(t-98.93,1.3,.75);S.wave(WAVE(t)*.35)})},
 camera:rig([{t:98.6,pos:[2.55,.42,.35],target:[1.52,.28,1.25],fov:30},{t:100.2,pos:[2.5,.45,.3],target:[1.52,.32,1.25],fov:30,ease:'l'}],{hand:.7,shakes:[{t:98.62,a:1.3},{t:98.9,a:.6}]}),post:{shadow:[1.4,.2,1.3,1.8]}},
/* 17 the wave throws the hull clear */
{id:'s03_17',beats:['s03b08'],t0:100.2,t1:104.105,...SINK,face:FN,relight:{...SK,sunI:.35},step:24,
 async setup(c){const S=c.set;const a=await swim(c);S.board(a,'man08');a.pose('kneelBoth');a.emotion('afraid',1.1);await hullMen(c,['crew3','crew4','crew1','crew2'],[5,6,9,10,13,14,17,18],{lean:t=>.5*Math.sin(t*2.2),pose:(m,n)=>{m.setPose(n%3?'kneelBoth':'crouch',{});m.look([4,3,-8])}});c.before(t=>{S.sink(.32+.05*sm(100,104,t));S.funnel(1);S.wave(WAVE(t));S.lights(1)})},
 camera:(t,c)=>{const h=c.set.world([0,.7,.5]);return rig([{t:100.2,pos:[5.2,1.5,10.5],target:[h[0]+.6,h[1]*.7+.9,h[2]-.8],fov:42},{t:104.1,pos:[3.6,1.4,16.5],target:[h[0]+.4,h[1]*.7+.9,h[2]-.6],fov:40,ease:'l'}],{hand:.45})(t)},post:{shadow:[0,1,3,7]}},
/* 18 the lights go out */
{id:'s03_18',beats:['s03b09'],t0:104.105,t1:106.4,...SINK,face:FN,relight:SK,step:24,
 async setup(c){const S=c.set;c.after(t=>{NU.uSo.value=1-.6*sm(105,106.2,t)});c.before(t=>{S.sink(.60+.06*(t-104.1)/2.3);S.funnel(0);S.men(16);S.lights(cl(curve([[104.3,1],[105.0,.95],[105.12,.25],[105.25,.8],[105.5,.0,'l']],t),0,1))})},
 camera:rig([{t:104.1,pos:[-32,2.2,46],target:[40,19,-60],fov:36}],{hand:.06}),post:{}},
/* 19 the stern against the stars; it takes the stars with it */
{id:'s03_19',beats:['s03b09'],t0:106.4,t1:110.105,...DARK,face:FN,relight:{...DK,st:[1.15,.72,.022,1]},step:24,
 async setup(c){const S=c.set;await hullMen(c,['crew1','crew2','crew3','crew4'],[...Array(12).keys()].map(i=>i+5),{lean:0,yaw:PI});const a=await swim(c);S.board(a,'man04',{yaw:PI});a.pose('balance',{lean:0});a.look([24,26,-150]);c.after(t=>{NU.uSo.value=.42*(1-sm(107,108.7,t))});c.before(t=>{S.sink(.80+.2*Math.pow(cl((t-106.6)/3.2),1.7))})},
 camera:rig([{t:106.4,pos:[-2.2,1.75,9.4],target:[24,20,-150],fov:40},{t:110.1,pos:[-2.2,1.65,9.2],target:[24,14,-150],fov:40,ease:'s'}],{hand:.06}),post:{shadow:[0,1,1,6]}},
/* 20 "She's gone." */
{id:'s03_20',beats:['s03b10'],t0:110.105,t1:112.797,...DARK,face:FN,relight:DK,cast:['crew1'],
 async setup(c){const S=c.set,m=await c.actor('crew1'),a=await swim(c);S.board(m,'man01',{yaw:PI});m.pose('balance',{lean:0,wob:.3});m.look([17,3,-150],{t:109});m.look([17,-2,-150],{t:111.7,blend:.5});m.emotion('sad',.8);c.speak(m,'s03b10',{accents:.3,mouth:.6});m.stare(110,111.6);m.lungs([[110.1,.2],[110.6,.7],[111.4,0]]);S.board(a,'man04',{yaw:PI});a.pose('balance',{lean:0,wob:.3});a.look([17,2,-150]);a.emotion('sad',.6);c.before(t=>S.sink(1))},
 camera:rig([{t:110,pos:[.98,1.62,2.15],target:[.52,1.53,3.35],fov:25},{t:112.8,pos:[.92,1.62,2.25],target:[.50,1.54,3.35],fov:23,ease:'l'}],{hand:.12}),post:{aperture:.3,shadow:[.2,1.4,3.2,1.8]}},
];
