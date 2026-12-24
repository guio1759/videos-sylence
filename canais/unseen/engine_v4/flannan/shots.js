/* ===== estados + planos ===== */
const vis=(o,v)=>{if(o)o.visible=v};
const WX={day:[0x5f86ab,0xdfe2e0,0xb8c4cc,55,200,1.15,2.8,0xfff0dc,.7,1],cold:[0x8496a6,0xe6e8e6,0xc4ccd2,45,190,1.25,1.7,0xf4f6ff,.55,1],storm:[0x2e3a44,0x7a8288,0x5e6a72,18,110,.95,.8,0xc8d4e0,1.5,1.05],night:[0x060a14,0x1e2c46,0x101a26,25,150,.55,.7,0x8aa4d8,.8,1.35],dusk:[0x3a4a62,0xc89a7a,0x7a7a80,30,150,.8,1.2,0xffc8a0,.9,1.05]};
function setSky(m,a,b){if(m.userData.k===a+'/'+b)return;m.userData.k=a+'/'+b;const c=[],p=m.geometry.attributes.position,A=new T.Color(a),B=new T.Color(b),q=new T.Color();for(let i=0;i<p.count;i++){q.copy(B).lerp(A,sm(-.02,.5,p.getY(i)/140));c.push(q.r,q.g,q.b)}m.geometry.setAttribute('color',new T.Float32BufferAttribute(c,3))}
let EXP=1;
function put(m,q){vis(m,true);m.userData.y0=q[4]??isleH(q[0],q[1]);m.position.set(q[0],m.userData.y0,q[1]);m.rotation.y=q[2]||0;if(q[3]!=null)walk(m,q[3],.12);else{m.userData.L.forEach(l=>l.rotation.x=0);m.userData.A.forEach((a,i)=>a.rotation.x=(q[5]||[0,0])[i]);m.userData.bd.rotation.x=0;m.userData.hd.rotation.x=q[6]||0;m.position.y=m.userData.y0}}
function isl(o={}){const I=ISL(),t=o.t||0,w=WX[o.w||'day'];setSky(I.sk,w[0],w[1]);I.s.fog.color.set(w[2]);I.s.fog.near=w[3];I.s.fog.far=w[4];I.hm.intensity=w[5];I.su.intensity=w[6];I.su.color.set(w[7]);EXP=w[9];
 const A=o.sea??w[8],p=I.sg.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,seaH(x,z,t,A*(.5+.5*sm(0,30,Math.hypot(x,z*1.25)-14))))}p.needsUpdate=true;I.sg.computeVertexNormals();
 I.foam.forEach((m,i)=>{const v=.5+.5*Math.sin(t*1.6+m.userData.a*7);m.scale.set(1.2+A*v*1.2,.25,1+A*v);m.material.opacity=.5+.4*v});
 const b=o.beam||0;I.cm.opacity=b*.16;I.beam.visible=b>0;I.beam.rotation.y=(o.ba??t*.9);I.lampM.emissiveIntensity=b*2.4;I.bl.intensity=b*60;I.winM.emissiveIntensity=o.win??(o.w=='night'&&b?1.2:0);
 vis(I.fp.userData.o,o.flag!==0);wave(I.fp,t,1.6);I.gate.rotation.y=-(o.gate||0)*1.4;I.door.rotation.y=-(o.door||0)*1.5;
 const bu=o.build??1;I.twr.scale.y=Math.max(.02,bu);I.twr.position.y=4*bu;vis(I.sc,bu<1);vis(I.tw.children[1],bu>=1);for(let i=1;i<I.tw.children.length;i++){const c=I.tw.children[i];if(c!==I.sc&&c!==I.beam&&c!==I.bl)c.visible=bu>=1}vis(I.hs,bu>=1);vis(I.fp,bu>=1);
 const sm_=o.smash||0;vis(I.bx,!sm_);vis(I.bxb,!!sm_);vis(I.rl,!o.bent);vis(I.rlb,!!o.bent);const rq=o.rock?[-14.6,3.7]:[-12.6,3.2];I.rk.position.set(rq[0],isleH(rq[0],rq[1])+.45,rq[1]);I.rk.rotation.set(o.rock?.6:0,o.rock?1.1:0,0);vis(I.scar,false);vis(I.turf,!!o.torn);
 const sw=o.surge;vis(I.sw,!!sw);if(sw){I.surge.position.set(...sw.p);I.surge.scale.set(...sw.s);vis(I.surge,sw.s[0]>.05);I.crest.position.set(...(sw.cp||[0,-50,0]));I.crest.scale.set(...(sw.cs||[1,1,1]));I.crest.rotation.set(0,0,Math.PI/2)}
 for(const k in I.men)vis(I.men[k],false);for(const k in(o.men||{}))put(I.men[k],o.men[k]);
 const sh=(m,q)=>{vis(m,!!q);if(q){m.position.set(q[0],(q[3]||0)+Math.sin(t*1.1+q[0])*.12*A,q[1]);m.rotation.set(Math.sin(t*.9)*.03*A,q[2],Math.sin(t*.7)*.05*A);if(m.userData.sm)smoke(m,t);if(m.userData.fl)wave(m.userData.fl,t,1.4);m.userData.wm.emissiveIntensity=o.w=='night'||o.w=='storm'?1.6:0}};sh(I.arch,o.arch);sh(I.hesp,o.hesp);vis(I.rb,!!o.rb);if(o.rb){I.rb.position.set(o.rb[0],.35+Math.sin(t*1.4)*.08*A,o.rb[1]);I.rb.rotation.y=o.rb[2]||0}
 const rk=o.rkt;vis(I.rkt,rk!=null&&rk>0&&rk<1.4);if(rk!=null){const q=cl(rk),P=(u)=>[mix(o.rp[0],o.rp[0]-14,u),o.rp[1]+u*24-u*u*6,o.rp[2]];I.fl1.position.set(...P(q));I.rl1.position.copy(I.fl1.position);I.rl1.intensity=rk<1.2?80*(1-sm(1,1.3,rk)):0;I.trail.forEach((m,i)=>{m.position.set(...P(Math.max(0,q-i*.018)));m.material.opacity=.6*(1-i/14)})}
 vis(I.rain,!!o.rain);if(o.rain){fall(I.rain,t,o.rain*6);I.rain.position.set(o.rp2?.[0]||0,0,o.rp2?.[1]||0)}
 if(!I.blk){I.blk=add(I.s,new T.BoxGeometry(.9,.6,.7),STONE());I.blkr=add(I.s,new T.CylinderGeometry(.012,.012,1,4),rope())}vis(I.blk,!!o.blk);vis(I.blkr,!!o.blk);if(o.blk){I.blk.position.set(...o.blk);const top=[-14.7,4.6,2.0];I.blkr.position.set(top[0],(top[1]+o.blk[1]+.3)/2,top[2]);I.blkr.scale.y=Math.max(.05,top[1]-o.blk[1]-.3);I.blk.position.x=top[0];I.blk.position.z=top[2]}
 return I}
function int(o={}){const N=INT(),t=o.t||0,k=o.k||0;const c=o.coats||[0,0,1];N.coats.forEach((m,i)=>{vis(m,!!c[i]);m.rotation.z=Math.sin(t*1.3+i)*.02*(o.drft||0)});vis(N.plates,!!o.meal);N.c1.rotation.set(o.fallen?-Math.PI/2:0,0,0);N.c1.position.set(-1.3,o.fallen?.3:0,o.fallen?2.0:1.45);
 const f=o.fire||0;N.fire.intensity=f*9*(.85+.15*h2(k,5));N.fg.material.emissiveIntensity=f*2;const st=o.storm??1;N.sky_.color.set(st?0x7a8a96:0xb8c8d4);N.wl.intensity=(o.wl??(st?55:75))*(o.flash?(1+3*Math.max(0,Math.sin(t*9)-.7)*(h2(Math.floor(t*3),2)>.6?1:0)):1);N.hm.intensity=(o.hm??.5)*1.8;N.dleaf.rotation.y=(o.door||0)*1.2;N.dl.intensity=(o.door||0)*14*(.8+.2*Math.sin(t*7));vis(N.mac,!!o.mac);if(o.mac)put(N.mac,o.mac);N.glass.emissiveIntensity=o.lit||0;N.ll.intensity=o.ll??6;EXP=o.exp||1.05;return N}
const SIDE=['note','poem','papers','report','widows','cal'];
function dk(main,o={}){const K=DK();for(const q in K.pr)vis(K.pr[q],false);const pose=[[-4.2,-2.2,.3],[4.3,1.8,-.25],[-3.8,2.5,-.2],[4.0,-2.4,.18],[0,-3.6,.08],[-.6,3.7,-.12]];(o.side||[]).forEach((q,i)=>{const p=K.pr[q],z=pose[i];vis(p,true);docDraw(p,0);p.position.set(z[0],.02+i*.012,z[1]);p.rotation.y=z[2]});if(main){const p=K.pr[main];vis(p,true);docDraw(p,o.u||0);p.position.set(0,.12,0);p.rotation.y=0}(o.extra||[]).forEach(e=>{const p=K.pr[e[0]];vis(p,true);docDraw(p,e[4]||0);p.position.set(e[1],e[5]??.1,e[2]);p.rotation.y=e[3]});K.cup.position.set(...(o.cup||[5.3,0,-2.6]));K.pen.position.set(...(o.pen||[3.2,.06,2.6]));K.pen.rotation.y=.4;K.cand.position.set(...(o.cand||[40,0,0]));K.cl.intensity=o.cand?10*(.9+.1*h2(o.k||0,1)):0;K.l.intensity=o.li||140;EXP=1;return K}
const doc=(key,z0=1,z1=.86,dx=0,dz=0,o={})=>(t,d,k)=>{const u=o.cross?sm(o.cross[0]*d,o.cross[1]*d,t):0;const K=dk(key,{side:(o.side??SIDE.filter(q=>q!=key)).slice(0,6),u,k,cand:o.cand}),g=K.pr[key].userData,ht=Math.max(g.h/.84,g.w/.84/1.778),D=(ht/2)/Math.tan(17*Math.PI/180);const v=t/d,q=mix(z0,z1,v),x=mix(o.x0||0,dx,v),z=mix(o.z0||0,dz,v);return{s:K.s,a:[[x,D*q,z+.5*q],[x,0,z],34],ap:.0006,mb:.006,vf:1.25}};
const C=(s,a,b,o={})=>({s,a,b:b||a,...o});
const DOOR=[1.97,12.6,2.82],GATE=[.65,12.2,5.2],WLAND=[-17,2.5,1.6],BOX=[-14.3,5.4,.4];
const SHOT={
 reveal:(t,d,k)=>{const I=isl({t,w:'cold'});return C(I.s,[[8,9,52],[2,15,-1],26],[[2.2,14.6,14.5],[1.2,12.6,3.8],30],{e:1})},
 room_clock:(t,d,k)=>{const N=int({t,k});return C(N.s,[[-.4,1.4,1.8],[-2,1.2,-2.4],44],[[-1.4,1.9,.9],[-4.3,2.35,-.4],34])},
 pegs:(t,d,k)=>{const N=int({t,k,coats:[0,0,1]});return C(N.s,[[.4,1.7,.9],[4.3,1.6,-.6],40],[[1.2,1.75,.3],[4.3,1.6,-.8],38])},
 peg_one:(t,d,k)=>{const N=int({t,k,coats:[0,0,1],door:.5,drft:1});return C(N.s,[[1.5,1.7,-.2],[4.25,1.5,-1.3],36],[[1.8,1.7,-.6],[4.25,1.45,-1.4],32])},
 sea_empty:(t,d,k)=>{const I=isl({t,w:'storm',sea:1.8,rain:1});return C(I.s,[[-36,2.2,12],[-16,3.5,1.6],30],[[-33,2.6,9],[-16,4,1.6],30])},
 logfake:doc('log',1.05,.92,0,0,{cross:[.35,.95]}),
 title:(t,d,k)=>{const I=isl({t,w:'storm',sea:1.6,rain:1});return C(I.s,[[-62,16,34],[0,10,0],34],[[-56,20,42],[0,11,0],34])},
 p_chart:doc('chart',1,.8,-.6,-.4),
 p_cell:doc('cell',1,.84),
 build:(t,d,k)=>{const u=mix(.25,1,sm(0,d,t)),I=isl({t,w:'day',build:Math.min(.98,u),flag:0,men:{sail:[5,-1,-.6,t*6],sail2:[-1,-5.5,.8,null,null,[-1.2,-1.2]]}});return C(I.s,[[20,21,24],[2,15,-2],32],[[16,20,26],[2,15.5,-2],32])},
 haul:(t,d,k)=>{const y=mix(.6,4.4,sm(.4,d-.6,t)),I=isl({t,w:'day',build:.6,flag:0,rb:[-18.8,2.4,.3],blk:[0,y,0],men:{sail:[-16.4,1.2,1.4,null,2.6,[-1.3,-1.3]],sail2:[-15.6,1.9,1.8,null,2.6,[-1.2,-.6]]}});return C(I.s,[[-24,5,9],[-16,3,1.8],32],[[-23,7,8],[-15.5,4,1.8],32])},
 landings:(t,d,k)=>{const I=isl({t,w:'day'});return C(I.s,[[-10,46,42],[0,5,0],36],[[26,42,30],[0,5,0],36])},
 lit:(t,d,k)=>{const I=isl({t,w:'night',beam:sm(d*.3,d*.45,t),win:1});return C(I.s,[[32,9,42],[2,17,-3],30],[[30,10,40],[2,18,-3],30])},
 rota:(t,d,k)=>{const x=mix(78,30,sm(0,d,t)),I=isl({t,w:'day',hesp:[x,-1.5,Math.PI]});return C(I.s,[[52,22,46],[24,3,-2],34],[[48,20,44],[22,3,-2],34])},
 three:(t,d,k)=>{const I=isl({t,w:'day',men:{ducat:[-.6,7.2,0],marshall:[1.1,7.5,-.1],mac:[2.8,7.2,-.2]}});return C(I.s,[[1.2,14.6,15],[1.1,12.8,6.5],30],[[1.2,14,12.5],[1.1,12.8,6.8],30])},
 ducat:(t,d,k)=>{const I=isl({t,w:'day',men:{ducat:[-.6,7.2,0],marshall:[1.1,7.5,-.1],mac:[2.8,7.2,-.2]}});return C(I.s,[[-.5,13.6,10.6],[-.6,13,7.2],28],[[-.7,13.5,9.8],[-.6,13.1,7.2],26])},
 marshall:(t,d,k)=>{const I=isl({t,w:'day',men:{ducat:[-.6,7.2,0],marshall:[1.1,7.5,-.1],mac:[2.8,7.2,-.2]}});return C(I.s,[[1.4,13.6,10.8],[1.1,13,7.5],28],[[1.0,13.5,10],[1.1,13.1,7.5],26])},
 macarthur:(t,d,k)=>{const I=isl({t,w:'day',men:{ducat:[-.6,7.2,0],marshall:[1.1,7.5,-.1],mac:[2.8,7.2,-.2]}});return C(I.s,[[3.4,13.6,10.6],[2.8,13,7.2],28],[[3.0,13.5,9.6],[2.8,13.1,7.2],25])},
 calendar:(t,d,k)=>{const K=dk('cal',{side:['note','papers'],cand:[2.2,0,-.8],k});docDraw(K.pr.cal,20);const g=K.pr.cal.userData;return{s:K.s,a:[[0,4.4,1.6],[0,0,0],34],b:[[0,3.6,1.3],[0,0,0],34],ap:.0008,mb:.007,vf:1.3}},
 archtor:(t,d,k)=>{const z=mix(-34,-8,t/d),I=isl({t,w:'night',sea:1.6,rain:.8,arch:[-44,z,-Math.PI/2],rp2:[-40,z]});return C(I.s,[[-52,5,z-9],[-25,4,z+12],36],[[-51.5,5.2,z-8],[-24,4.5,z+12],36])},
 nolight:(t,d,k)=>{const z=mix(-12,-4,t/d),I=isl({t,w:'night',sea:1.6,rain:.8,arch:[-44,z,-Math.PI/2],rp2:[-40,z],men:{sail:[-43.4,z+1.4,-1.2,null,2.2]}});return C(I.s,[[-44.2,4.6,z-1.5],[2.5,19,-3.4],20],[[-44,4.4,z-.5],[2.5,20,-3.4],16],{f:46})},
 report:doc('note',1.02,.88),
 hesp_wait:(t,d,k)=>{const I=isl({t,w:'storm',sea:2.2,rain:1.2,hesp:[60,40,.4],rp2:[60,40]});return C(I.s,[[72,5,52],[60,2.5,40],32],[[70,5.5,50],[60,2.8,40],32])},
 storm_days:(t,d,k)=>{const K=dk('cal',{side:['note','papers'],cand:[2.2,0,-.8],k});docDraw(K.pr.cal,Math.min(25,21+Math.floor(t/d*5.2)));return{s:K.s,a:[[0,3.7,1.3],[0,0,0],34],ap:.0008,mb:.007,vf:1.3}},
 hesp_arrive:(t,d,k)=>{const x=mix(64,30,sm(0,d*1.05,t)),I=isl({t,w:'cold',flag:0,hesp:[x,-1.5,Math.PI]});return C(I.s,[[42,10,28],[28,3,-1],36],[[41,10.2,27],[27,3.2,-1],36])},
 noflag:(t,d,k)=>{const I=isl({t,w:'cold',flag:0,hesp:[29,-1.5,Math.PI]});return{s:I.s,keys:[[0,[11,13.6,12.5],[7.5,15.3,6.2],30],[d*.38,[11,13.6,12.5],[7.5,15.3,6.2],30],[d*.7,[30,12,12],[16.6,1.8,-1],32],[d,[31,12.5,12.5],[16.6,2.2,-1],34]]}},
 rocket:(t,d,k)=>{const I=isl({t,w:'cold',flag:0,hesp:[29,-1.5,Math.PI],rkt:sm(d*.45,d*.95,t)*1.25,rp:[28,4,-1.5]});return C(I.s,[[46,8,15],[14,14,-1],32],[[45,8.4,14],[14,16,-1],32])},
 rock_silent:(t,d,k)=>{const I=isl({t,w:'cold',flag:0,hesp:[29,-1.5,Math.PI],sea:.4});return C(I.s,[[46,8,26],[2,12,-1],30],[[45,8.2,25],[2,12,-1],30])},
 moore_land:(t,d,k)=>{const u=sm(d*.3,d*.8,t),I=isl({t,w:'cold',flag:0,rb:[18.3,-1.2,Math.PI/2],men:{moore:[mix(17.8,16.6,u),-1,-Math.PI/2,u>0&&u<1?t*7:null,mix(1.1,1.5,u)],sail:[18.6,-1.5,-1.8,null,.75,[-1.4,-.4]]}});return C(I.s,[[27,4,-1.6],[16.6,2.2,-1],32],[[26,4.2,-1.4],[16.4,2.4,-1],30])},
 climb:(t,d,k)=>{const u=t/d,x=mix(15.2,10.4,u),I=isl({t,w:'cold',flag:0,men:{moore:[x,-1,-Math.PI/2,t*6.5]}});const y=isleH(x,-1);return C(I.s,[[x+4.5,y+3.4,-1.2],[x-1.5,y+1,-1],34],[[x+4.2,y+3.5,-1.2],[x-2,y+1.1,-1],34])},
 gate:(t,d,k)=>{const u=sm(0,d*.8,t),I=isl({t,w:'cold',flag:0,men:{moore:[.6,mix(8.6,6.6,u),Math.PI,u<1?t*6:null]}});return C(I.s,[[1.5,13.9,11.5],[.8,12.6,4.5],30],[[1.2,13.7,10.2],[.9,12.7,3.8],28])},
 room_cold:(t,d,k)=>{const N=int({t,k,storm:0,wl:40,hm:.35});return C(N.s,[[.2,1.4,1.6],[-3.7,.6,-2.2],40],[[-.4,1.6,1.4],[-4.3,2.2,-.4],36])},
 beds:(t,d,k)=>{const N=int({t,k,storm:0,wl:45});return C(N.s,[[-.2,1.5,.9],[-1.9,1,-2.5],40],[[-.7,1.4,.4],[-1.9,1,-2.5],38])},
 lamp:(t,d,k)=>{const N=int({t,k,lit:.15,ll:7});const a=mix(.9,.3,t/d);return C(N.s,[[40+Math.cos(a)*5.2,3.3,Math.sin(a)*5.2],[40,1.6,0],34],[[40+Math.cos(a-.25)*4.6,3.2,Math.sin(a-.25)*4.6],[40,1.7,0],32])},
 search:(t,d,k)=>{const I=isl({t,w:'cold',flag:0,men:{moore:[mix(-1,-6,t/d),3,2.2,t*6],sail:[mix(4,9,t/d),-6,-.9,t*6.3],sail2:[mix(-3,-8,t/d),-4,-2.4,t*5.8]}});return C(I.s,[[-12,24,26],[0,11,-1],34],[[-8,26,28],[0,11,-1],34])},
 search_wide:(t,d,k)=>{const I=isl({t,w:'cold',flag:0,men:{moore:[-8,2,2.2,t*6],sail:[10,-6,-.9,t*6.3],sail2:[-9,-5,-2.4,t*5.8]}});return C(I.s,[[4,66,30],[0,6,0],34],[[-6,70,22],[0,6,0],34])},
 pegs2:(t,d,k)=>{const N=int({t,k,coats:[0,0,1],door:.25});return C(N.s,[[1.4,1.8,.2],[4.3,1.7,-.95],40],[[2.0,1.75,-.4],[4.3,1.6,-1.2],34])},
 telegram:doc('telegram',1.02,.9),
 telegram2:doc('telegram',.62,.55,.2,.4,{x0:.1,z0:.2}),
 telegram3:doc('telegram',.5,.42,-.4,-.3,{x0:-.2,z0:-.4}),
 papers:doc('papers',1.05,.9,0,0,{side:['telegram','poem','note','report']}),
 poem:doc('poem',1,.9),
 room_myth:(t,d,k)=>{const N=int({t,k,meal:1,fallen:1,fire:.8,storm:0,wl:30});return C(N.s,[[1.6,1.9,3.2],[-.8,.9,.9],38],[[1.2,1.7,2.8],[-.9,.9,.9],36])},
 logbook:doc('log',1.05,.92),
 log1:doc('log',.55,.5,0,-.6,{z0:-.7}),
 log2:doc('log',.5,.46,0,.3,{z0:.2}),
 theories:(t,d,k)=>{const K=dk(null,{extra:['c1','c2','c3','c4'].map((c,i)=>{const t0=i*d*.2,v=sm(t0,t0+.35,t);return[c,mix(((i%2)-.5)*4.6+5,((i%2)-.5)*4.6,v),mix((Math.floor(i/2)-.5)*3.6+3,(Math.floor(i/2)-.5)*3.6,v),(h2(i,3)-.5)*.3+(1-v)*.8,0,t<t0?-9:mix(1.4,.03+i*.01,v)]})});return{s:K.s,a:[[0,9.4,3.2],[0,0,0],36],b:[[0,8.6,2.8],[0,0,0],36],ap:.0004,mb:.005,vf:1.4}},
 cross:(t,d,k)=>{const K=dk(null,{extra:['c1','c2','c3','c4'].map((c,i)=>[c,((i%2)-.5)*4.6,(Math.floor(i/2)-.5)*3.6,(h2(i,3)-.5)*.3,sm(d*(.1+i*.15),d*(.3+i*.15),t),.03+i*.01])});return{s:K.s,a:[[0,8.6,2.8],[0,0,0],36],ap:.0004,mb:.005,vf:1.4}},
 room_real:(t,d,k)=>{const N=int({t,k,meal:t<d*.35,fallen:t<d*.35,storm:0,wl:50});return C(N.s,[[1.2,1.7,2.8],[-.9,.9,.9],36])},
 slate:doc('slate',1,.88),
 westfar:(t,d,k)=>{const I=isl({t,w:'cold',flag:0});return C(I.s,[[-6,17,-4],[-12,8,1],40],[[-10,11,-3],[-16,3.5,1.6],38])},
 muirhead:(t,d,k)=>{const I=isl({t,w:'cold',flag:0,smash:1,bent:1,rock:1,men:{muir:[-16.2,1.6,.9,null,2.5,[0,0],-.2]}});return C(I.s,[[-21,5.6,7],[-15.5,3.6,1.3],32],[[-20.4,5.4,6.2],[-15.5,3.7,1.3],30])},
 westland:(t,d,k)=>{const I=isl({t,w:'day',sea:.5});return C(I.s,[[-26,12,9],[-14.6,4.6,1.2],30],[[-25,11.5,8.4],[-14.5,4.8,1.1],27])},
 box_smash:(t,d,k)=>{const I=isl({t,w:'cold',flag:0,smash:1,bent:1,rock:1});return C(I.s,[[-24,11,7.5],[-14.6,4.8,1.0],26],[[-23.4,10.8,7.1],[-14.5,4.9,1.0],24])},
 rails:(t,d,k)=>{const I=isl({t,w:'cold',flag:0,smash:1,bent:1,rock:1});return C(I.s,[[-22,11,7],[-13.2,5.2,.6],26],[[-21.5,10.8,6.6],[-13,5.3,.6],24])},
 stone:(t,d,k)=>{const I=isl({t,w:'cold',flag:0,smash:1,bent:1,rock:1});return C(I.s,[[-23,10,9],[-14.4,4.4,3.2],26],[[-22.4,9.8,8.6],[-14.5,4.4,3.4],24])},
 turf:(t,d,k)=>{const I=isl({t,w:'cold',flag:0,torn:1,men:{muir:[-9,-3.4,-2.2,null,null,[0,0],.15]}});return C(I.s,[[-4.6,15.4,-7.4],[-10.4,12,-1.4],32],[[-5.2,15,-6.8],[-10.6,12,-1.4],30])},
 report2:doc('report',.72,.62,0,.3,{z0:.1}),
 storm15:(t,d,k)=>{const I=isl({t,w:'storm',sea:1.9,rain:1.2,rp2:[-14,2]});return C(I.s,[[-48,12,22],[-6,8,0],32],[[-45,13,24],[-6,8.5,0],32])},
 fined:(t,d,k)=>{const u=t/d,I=isl({t,w:'storm',sea:1.7,rain:1.2,flag:0,gate:1,men:{oil:[mix(.4,-2.6,u),mix(5.4,7.4,u),-1.1,t*6],oil2:[mix(1.4,-1.6,u),mix(5.0,7.0,u),-1.1,t*6+1.5]}});return C(I.s,[[4.4,14.2,12],[-1,12.4,6],30],[[4,14,11.4],[-1.6,12.4,6.4],30])},
 go_down:(t,d,k)=>{const u=t/d,a=mix(-8.8,-12.6,u),I=isl({t,w:'storm',sea:1.8,rain:1.2,rp2:[-10,1],men:{oil:[a,1.4,-Math.PI/2,t*6],oil2:[a+1.3,1.8,-Math.PI/2,t*6+1.5]}});return C(I.s,[[a+6,isleH(a,1.6)+4.4,4.6],[a-1,isleH(a,1.6)+.6,1.6],32],[[a+5,isleH(a,1.6)+4,4.2],[a-2,isleH(a,1.6),1.6],32])},
 mac_stays:(t,d,k)=>{const N=int({t,k,coats:[0,0,1],mac:[-.2,1.6,Math.PI*.85,null,0,[-.3,-.6]],fire:.7,wl:40});return C(N.s,[[2.4,2.1,3.2],[-.4,1.1,.6],38],[[2.1,2,2.9],[-.4,1.2,.6],36])},
 window:(t,d,k)=>{const N=int({t,k,coats:[0,0,1],mac:[.6,-2.6,Math.PI,null,0,[-.2,-.2],.05],flash:1,wl:60});return C(N.s,[[1.6,1.75,-.2],[.6,1.75,-3.4],36],[[1.3,1.75,-.8],[.6,1.8,-3.4],32])},
 run:(t,d,k)=>{const u=t/d,P=u<.45?[mix(1.9,.6,u/.45),mix(3.2,5.6,u/.45)]:[mix(.6,-4.2,(u-.45)/.55),mix(5.6,7.2,(u-.45)/.55)],I=isl({t,w:'storm',sea:1.8,rain:1.3,flag:0,gate:1,door:1,men:{mac:[P[0],P[1],u<.45?.5:-1.2,t*9.5]}});return C(I.s,[[-5.4,13.8,11.6],[1,12.6,4],32],[[-6.2,13.6,11],[-2,12.6,6],30])},
 sets:(t,d,k)=>{const I=isl({t,w:'storm',sea:2.6,rain:1,rp2:[-35,4]});return C(I.s,[[-56,3.6,12],[-20,3,2],30],[[-52,3.8,10],[-18,3.5,2],30])},
 wave:(t,d,k)=>{const u=t/d,cx=mix(-70,-19,sm(0,.45,u)),sw=sm(.38,.75,u),I=isl({t,w:'storm',sea:2.4,rain:1.2,rp2:[-18,2],surge:{p:[-16.2,mix(-1,2.6,sw),1.6],s:[mix(.1,5.6,sw),mix(.1,4.4,sw),mix(.1,4.2,sw)],cp:[cx,mix(-.5,1.4,sm(0,.4,u)),1.6],cs:[mix(1.2,3.6,sm(0,.4,u)),7,1]},men:{oil:[-15.2,.6,-.3,null,isleH(-15.2,.6),[-1.2,-.9]],oil2:[-14.6,1.5,-.5,null,isleH(-14.6,1.5),[-.9,-1.2]],mac:[mix(-10.4,-11.6,u),1.6,-Math.PI/2,t*9.5]}});return C(I.s,[[-31,8.6,17],[-15,4.5,1.4],30],[[-29,9.4,15],[-15,5,1.4],30])},
 backwash:(t,d,k)=>{const u=t/d,sw=1-sm(0,.55,u),I=isl({t,w:'storm',sea:2,rain:1,rp2:[-18,2],smash:u>.3,bent:u>.3,rock:u>.3,surge:{p:[-17,mix(-1,2.4,sw),1.6],s:[mix(.1,5.4,sw),mix(.1,4.2,sw),mix(.1,4,sw)]}});return C(I.s,[[-29,9.4,15],[-15,5,1.4],30],[[-27.5,9.8,13.6],[-15,4.8,1.4],30])},
 agree:(t,d,k)=>{const I=isl({t,w:'dusk',sea:1,smash:1,bent:1,rock:1});return C(I.s,[[-42,15,-12],[-13,6,1],32],[[-40,15.4,-14],[-13,6.2,1],32])},
 pegs3:(t,d,k)=>{const N=int({t,k,coats:[0,0,1],storm:1,wl:45});return C(N.s,[[1.6,1.8,-.4],[4.3,1.7,-.95],42],[[2.4,1.8,-.8],[4.3,1.7,-1.1],38])},
 peg_close:(t,d,k)=>{const N=int({t,k,coats:[0,0,1],door:.6,drft:1.4});return C(N.s,[[1.5,1.8,-.6],[4.25,1.5,-1.5],32],[[1.8,1.75,-1.0],[4.25,1.45,-1.54],28])},
 sea_empty2:(t,d,k)=>{const I=isl({t,w:'dusk',sea:1.1});return C(I.s,[[-40,2.4,6],[-16,4,1.6],30],[[-38,2.6,5],[-16,4.2,1.6],30])},
 widows:doc('widows',1.02,.9),
 today:(t,d,k)=>{const I=isl({t,w:'night',beam:1,win:0,sea:.8});return C(I.s,[[-38,13,-34],[2,16,-3],32],[[-36,13.4,-32],[2,16.5,-3],32])},
 dbg:(t,d,k)=>{const I=isl({t,w:'day',sea:.3});return C(I.s,[[-14,30,1.7],[-14,4,1.6],40])},
 final:(t,d,k)=>{const N=int({t,k,coats:[0,0,1],storm:1,wl:55,hm:.3});return C(N.s,[[2.2,1.8,1.6],[.6,1.75,-3.4],38],[[1.2,1.78,-1.4],[.6,1.75,-3.4],34])},
};
function camset(a,b,u){cam.position.lerpVectors(V(a[0]),V(b[0]),u);cam.up.set(0,1,0);cam.lookAt(V(a[1]).lerp(V(b[1]),u));cam.fov=mix(a[2],b[2],u);cam.updateProjectionMatrix()}
function path(keys,t){let i=0;while(i<keys.length-2&&t>keys[i+1][0])i++;const a=keys[i],b=keys[i+1];camset(a.slice(1),b.slice(1),sm(a[0],b[0],t))}
function boil(k){dyn.forEach((g,i)=>{const u=g.userData;u.bd.rotation.z=(h2(k,i)-.5)*.022;u.hd.rotation.z=(h2(k,i+40)-.5)*.05;u.hd.rotation.y=(h2(Math.floor(k/9),i+9)-.5)*.25;const b=h2(Math.floor((k+i*7)/3),i+3)>.955;u.EY.forEach(e=>e.scale.y=b?.12:1)})}
window.ready=(async()=>{for(const[n,f]of[['Hand','Caveat-Bold.ttf'],['Seri','DejaVuSerif-Bold.ttf'],['Mono','DejaVuSansMono.ttf']]){const F=new FontFace(n,`url(${f})`);document.fonts.add(await F.load())}await Promise.all(KEYS.map(async k=>{const i=new Image();i.src='img/'+k+'.jpg';try{await i.decode();PIC[k]=i}catch(e){PIC[k]=PIC.isles||i}}))})();
window.draw=(name,t,d,k,q=.93)=>{boil(k);const r=SHOT[name](t,d,k);let a=r.a,b=r.b||r.a;if(r.keys)path(r.keys,t);else{const u=cl(t/d);camset(a,b,r.e?u*u*(3-2*u):mix(u,u*u*(3-2*u),.5))}if(VT){cam.fov=Math.min(82,cam.fov*(r.vf||1.75));cam.updateProjectionMatrix()}R.toneMappingExposure=EXP;const tg=r.keys?V(r.keys[r.keys.length-1][2]):V(a[1]).lerp(V(b[1]),cl(t/d));post(r.s,r.f||cam.position.distanceTo(tg),r.ap??.0005,r.mb??.006);return R.domElement.toDataURL('image/jpeg',q)};
