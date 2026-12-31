import'./demo.js';import{bake}from'./people.js';window.bake=bake;
import{crowdOf}from'./people.js';import{loadChar}from'../chars/char.js';
/* 40 soldiers: three men in two poses each, frozen and instanced */
import{POSES}from'../chars/char.js';window.POSES=POSES;
window.pack=async(S,ids=['soldier1','sailor','noice'],places=null,opt={})=>{if(window._pk){window._pk.removeFromParent()}const G=window._pk=new window.T.Group(),L=places||S.deckPlaces,B={};for(const[i,id]of ids.entries()){const c=await loadChar(id,{base:'../chars/out/'});for(const p of new Set(L.map(q=>q.pose))){c.setPose(p,{raise:.35+.3*i,seat:.46,h:0});c.place(0,0,0);c.hat?.(!!c.hatMesh);c.update(3+i);B[p]??=[];B[p].push(bake(c))}}for(const p in B){const P=L.filter(q=>q.pose==p);B[p].forEach((b,i)=>{const Q=P.filter((_,k)=>k%B[p].length==i).map(q=>[q.x,q.y,q.z,q.yaw]);if(Q.length)G.add(crowdOf(b,Q))})}S.boat.add(G);return G};
/* riding test with the wrapper of shots/core.js: distance of palm to a world point while the boat heels */
import*as CORE from'../shots/core.js';
window.rideTest=async S=>{const c=CORE.dress_(await loadChar('roger',{base:'../chars/out/'}));st.scene.add(c.holder);S.ride(c,.5);c.place(.2,-1.0,.7);const W=[];c.grab('R',{at:t=>S.toWorld([-.02,1.45,-.62]),f:[0,0,1],n:[0,-1,0],w:[[0,1]]});const o=[];for(const deg of[0,15,-30]){S.setRoll(deg).setHeading(deg);for(let i=0;i<2;i++){S.update(2);c.update(2)}const p=new T.Vector3().setFromMatrixPosition(c.B.middle_01_r.matrixWorld),q=new T.Vector3(...S.toWorld([-.02,1.45,-.62]));c.look(S.toWorld([1,1.5,3]));c.update(2);const e=c.at('eyes');o.push([deg,+(p.distanceTo(q)).toFixed(3),S.toBoat(e).map(v=>+v.toFixed(3))])}S.setRoll(0).setHeading(0);c.holder.removeFromParent();return o};
import{makeCrowd}from'../chars/crowd.js';window.makeCrowd=makeCrowd;
