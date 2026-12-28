import * as T from 'three';import{loadRaw}from'./char.js';
const q=new URLSearchParams(location.search);const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});document.body.appendChild(R.domElement);R.toneMapping=T.ACESFilmicToneMapping;
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
window.go=async(f,w,h,cam,tg,fov,infl={},wire=0)=>{R.setSize(w,h);const S=new T.Scene();S.background=new T.Color(0x3a4048);const g=await loadRaw(f+'?'+Math.random());S.add(g.scene);
 g.scene.traverse(o=>{if(o.isMesh){if(wire)o.material.wireframe=true;for(const k in infl)if(o.morphTargetDictionary&&k in o.morphTargetDictionary)o.morphTargetInfluences[o.morphTargetDictionary[k]]=infl[k]}});
 S.add(new T.HemisphereLight(0xaebcd0,0x5a4636,1.3));const k=new T.DirectionalLight(0xffe6c8,3.2);k.position.set(1.5,2.6,2.2);k.castShadow=true;k.shadow.mapSize.set(2048,2048);Object.assign(k.shadow.camera,{left:-1.2,right:1.2,top:1.2,bottom:-1.2,near:.1,far:8});k.shadow.bias=-.0004;k.shadow.normalBias=.004;S.add(k);const r=new T.DirectionalLight(0x9cc4ff,1.5);r.position.set(-2,2,-2.5);S.add(r);
 const c=new T.PerspectiveCamera(fov,w/h,.02,50);c.position.set(...cam);c.lookAt(...tg);R.render(S,c);return R.domElement.toDataURL('image/png')};
