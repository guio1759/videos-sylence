// GELO — cenário "iceberg congelante" (24/12/2026, pedido do usuário). Sem estádio: oceano ártico, iceberg 3D facetado, mergulho contínuo.
// Superfície em y=0; o iceberg vai de +19 a -96. A câmera desce de verdade: basta mudar cam.y. Usa filma() do kit (que pula o estádio se ele não foi criado).
import { THREE, scene, cam, g, W, H, glow, cl, lerp, prog, eo, tx, SAFE } from 'kit';
const NOISE = `float h3(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
vec3 agua(float y){float d=clamp(-y/92.,0.,1.);vec3 a=vec3(.16,.66,.86),b=vec3(.02,.30,.62),c=vec3(.008,.085,.25),e=vec3(.002,.012,.045);return d<.33?mix(a,b,d/.33):d<.72?mix(b,c,(d-.33)/.39):mix(c,e,(d-.72)/.28);}`;
const U = { t: { value: 0 }, alerta: { value: 0 }, sol: { value: 0 }, cy: { value: 0 } };
let mar, berg, bolhas, neve, luz, rim, pecas = [];
const rnd = (s => () => { s = (s * 16807) % 2147483647; return s / 2147483647; })(4242);
const perfil = y => y > 0 ? 11.5 * Math.pow(1 - y / 19, .72) : y > -30 ? lerp(13, 19, -y / 30) : lerp(19, 1.5, Math.pow((-y - 30) / 66, 1.35)); // largo no meio, afina no fundo
export function gelo() {
  const V = 'varying vec3 w;varying vec3 e;void main(){vec4 q=modelMatrix*vec4(position,1.);w=q.xyz;vec4 v=viewMatrix*q;e=v.xyz;gl_Position=projectionMatrix*v;}';
  // fundo: céu com aurora acima, água com raios de luz abaixo
  const bg = new THREE.Mesh(new THREE.PlaneGeometry(900, 700), new THREE.ShaderMaterial({ depthWrite: false, fog: false, uniforms: U, vertexShader: V, fragmentShader: `varying vec3 w;varying vec3 e;uniform float t,alerta,sol;${NOISE}
    void main(){vec3 c;if(w.y>0.){float h=w.y/110.;c=mix(mix(vec3(.16,.52,.72),vec3(1.,.70,.34),sol),mix(vec3(.008,.03,.085),vec3(.10,.30,.52),sol),smoothstep(0.,.75,h));
      float x=w.x*.022;float r=h*3.2+.55*sin(x*2.+t*.35)+.3*sin(x*5.-t*.5);float a=exp(-pow(r-1.5,2.)*5.)*(.5+.5*vn(vec3(x*14.,h*2.,t*.5)));c+=a*mix(vec3(.05,.95,.62),vec3(.25,.45,1.),clamp(h*1.7,0.,1.))*(1.-sol)*.75;
      c+=step(.9988,h3(floor(vec3(w.xy*2.6,1.))))*(1.-sol)*smoothstep(.15,.5,h)*.8;}
    else{c=agua(w.y);float k=exp(w.y*.022);float s=w.x*.05+w.y*.018;float r=pow(vn(vec3(s*2.2,t*.22,1.)),2.)+.6*pow(vn(vec3(s*6.,t*.35,5.)),3.);c+=vec3(.35,.8,.95)*r*k*.75;c=mix(c,c*vec3(1.4,.35,.5)+vec3(.13,.0,.012),alerta*.75);}
    gl_FragColor=vec4(c,1.);}` })); bg.position.z = -75; bg.renderOrder = -10; scene.add(bg);
  // iceberg: malha facetada com ruído
  const R = 74, S = 46, P = [], ix = [], lat = [0, 0, 0]; for (let j = 0; j <= R; j++) { const y = 19 - 115 * j / R; for (let i = 0; i < S; i++) { const a = i / S * 6.2832, n = .80 + .22 * Math.sin(a * 3 + y * .11) * Math.sin(y * .19 + 1) + .13 * Math.sin(a * 7 - y * .3) + (rnd() - .5) * .2, r = Math.max(.05, perfil(y) * n);
    P.push(Math.cos(a) * r * 1.08 + (j && j < R ? (rnd() - .5) * .7 : 0) + 1.8 * Math.sin(y * .06), y + (rnd() - .5) * 1.1, Math.sin(a) * r * .8); } }
  for (let j = 0; j < R; j++) for (let i = 0; i < S; i++) { const a = j * S + i, b = j * S + (i + 1) % S, c = a + S, d = b + S; ix.push(a, b, c, b, d, c); }
  const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); G.setIndex(ix);
  berg = new THREE.Mesh(G, new THREE.ShaderMaterial({ uniforms: U, side: THREE.DoubleSide, fog: false, vertexShader: V, fragmentShader: `varying vec3 w;varying vec3 e;uniform float t,alerta,sol;${NOISE}
    void main(){vec3 n=normalize(cross(dFdx(w),dFdy(w)));vec3 v=normalize(cameraPosition-w);if(dot(n,v)<0.)n=-n;float d=clamp(-w.y/92.,0.,1.);
      float dif=max(dot(n,normalize(vec3(-.45,.85,.6))),0.),fr=pow(1.-max(dot(n,v),0.),2.6);float veio=vn(w*vec3(.55,.16,.55));float fina=vn(w*2.6);float rach=smoothstep(.035,.0,abs(vn(w*.42)-.5))*.55;
      vec3 c;if(w.y>0.){c=mix(vec3(.30,.60,.80),vec3(.95,.99,1.),dif*.85+.2);c=mix(c,vec3(.45,.85,1.),fr*.6+rach*.5);c=mix(c,c*vec3(1.12,.95,.78)+vec3(.10,.045,0.),sol);}
      else{vec3 ag=agua(w.y);vec3 cl=mix(vec3(.50,.93,1.),vec3(.07,.30,.60),smoothstep(0.,.95,d));c=cl*(.22+.95*dif)*(.72+.5*veio);c+=cl*fr*.85;c+=vec3(.6,.95,1.)*rach*(1.-.6*d);
        float ca=pow(1.-abs(sin(w.x*.55+t*.9+vn(vec3(w.xz*.3,t*.3))*5.)*cos(w.z*.6-t*.7+w.y*.22)),7.);c+=vec3(.55,.95,1.)*ca*exp(w.y*.05)*.8;c+=step(.985,fina)*.25*(1.-d);
        float fo=1.-exp(-min(length(e),46.)*.0068);c=mix(c,ag,clamp(fo,0.,.8));c=mix(c,c*vec3(1.5,.32,.42)+vec3(.09,0.,.01)*(.3+fr),alerta*.8);}
      c+=smoothstep(.55,.0,abs(w.y+.25*sin(w.x*.7+t*1.6)))*vec3(.55,.75,.8);gl_FragColor=vec4(c,1.);}` })); berg.position.set(0, 0, -20); scene.add(berg);
  // superfície do mar
  mar = new THREE.Mesh(new THREE.PlaneGeometry(420, 130, 90, 40), new THREE.ShaderMaterial({ transparent: true, side: THREE.DoubleSide, depthWrite: false, fog: false, uniforms: U, vertexShader: 'uniform float t;varying vec3 w;void main(){vec3 p=position;p.z+=.32*sin(p.x*.35+t*1.5)+.22*sin(p.y*.6-t*1.2)+.12*sin(p.x*1.3+p.y+t*2.);vec4 q=modelMatrix*vec4(p,1.);w=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',
    fragmentShader: 'varying vec3 w;uniform float t,sol;void main(){vec3 n=normalize(cross(dFdx(w),dFdy(w)));vec3 v=normalize(cameraPosition-w);float f=pow(1.-abs(dot(n,v)),3.);float s=pow(max(dot(reflect(-v,n),normalize(vec3(-.2,.5,-1.))),0.),26.);vec3 c=mix(vec3(.02,.30,.46),mix(vec3(.45,.86,.95),vec3(1.,.74,.42),sol),f)+s*mix(vec3(.7,1.,.95),vec3(1.,.85,.5),sol);gl_FragColor=vec4(c,.62+.3*f);}' })); mar.rotation.x = -Math.PI / 2; mar.position.z = -8; mar.renderOrder = 3; scene.add(mar);
  const pt = (n, tam, cor, op) => { const G = new THREE.BufferGeometry(), a = new Float32Array(n * 3), s = Array.from({ length: n }, () => [rnd(), rnd(), rnd(), rnd()]); G.setAttribute('position', new THREE.BufferAttribute(a, 3)); const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); if (tam > .3) { x.strokeStyle = '#fff'; x.lineWidth = 5; x.beginPath(); x.arc(32, 32, 25, 0, 7); x.stroke(); x.fillStyle = 'rgba(255,255,255,.22)'; x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.arc(23, 22, 6, 0, 7); x.fill(); } else { const k = x.createRadialGradient(32, 32, 0, 32, 32, 32); k.addColorStop(0, '#fff'); k.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = k; x.fillRect(0, 0, 64, 64); }
    const m = new THREE.Points(G, new THREE.PointsMaterial({ size: tam, map: new THREE.CanvasTexture(c), color: cor, transparent: true, opacity: op, depthWrite: false, fog: false })); m.frustumCulled = false; m.renderOrder = 4; scene.add(m); return { m, a, s, G }; };
  bolhas = pt(150, .42, 0xc8f6ff, .75); neve = pt(420, .26, 0xe8faff, .8);
  luz = new THREE.DirectionalLight(0xe4f8ff, 2.6); luz.position.set(-10, 26, 24); rim = new THREE.PointLight(0x4fd8ff, 700, 70, 1.7); scene.add(luz, luz.target, rim, new THREE.HemisphereLight(0xc8f2ff, 0x0a3560, 1.1));
}
// chamar em todo quadro, depois de posicionar a câmera. turbo = velocidade das bolhas (mergulho/subida)
export function updGelo(t, { alerta = 0, sol = 0, turbo = 0 } = {}) { const y = cam.position.y; U.t.value = t; U.alerta.value = alerta; U.sol.value = sol; const lg = cl((cam.position.z - 40) / 190), k = 1 + .95 * lg; berg.scale.set(k, 1, 1 + .3 * lg); mar.visible = lg < .02;
  luz.position.set(-10, y + 26, 24); luz.target.position.set(0, y, 0); luz.intensity = 2.6 - 1.1 * cl(-y / 95); rim.position.set(9, y + 5, -3); rim.color.set(alerta > .4 ? 0xff3348 : sol > .4 ? 0xffb040 : 0x4fd8ff);
  bolhas.s.forEach((s, i) => { const l = ((s[1] + t * (.05 + .07 * s[3])) % 1) * 36 - 18, py = y + l; bolhas.a.set([(s[0] - .5) * 24 + .5 * Math.sin(t * 2 + i), py > -.4 ? 999 : py, -7 + s[2] * 22], i * 3); }); bolhas.G.attributes.position.needsUpdate = true; bolhas.m.material.size = .42 + .5 * turbo;
  neve.s.forEach((s, i) => { const l = 18 - ((s[1] + t * (.04 + .05 * s[3])) % 1) * 36, py = y + l; neve.a.set([(s[0] - .5) * 30 + 1.4 * Math.sin(t * .7 + i), py, -8 + s[2] * 26], i * 3); }); neve.G.attributes.position.needsUpdate = true; neve.m.material.opacity = y > 0 ? .85 : .32; }
export const GELO = new THREE.MeshPhysicalMaterial({ color: 0x1c9af0, metalness: .55, roughness: .16, emissive: 0x032a5c, clearcoat: 1, clearcoatRoughness: .08, envMapIntensity: 1.9 });
export const semReflexo = o => { o.userData.c.visible = false; return o; };
// título de gelo: degradê branco→ciano, contorno azul e "neve" acumulada em cima
export function titulo(s, y, size, t, t0, { cor, max = 860 } = {}) { if (t < t0) return; const u = eo((t - t0) / .4); g.save(); g.font = `${size}px Anton`; const w = g.measureText(s).width; if (w > max) { size *= max / w; g.font = `${size}px Anton`; } g.globalAlpha = u; g.translate(540, y); g.scale(1.25 - .25 * u, 1.25 - .25 * u); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
  g.shadowColor = cor ? 'rgba(120,0,10,.9)' : 'rgba(40,200,255,.75)'; g.shadowBlur = 36; g.lineWidth = size * .13; g.strokeStyle = cor ? '#2a0208' : '#04263f'; g.strokeText(s, 0, 0); g.shadowBlur = 0; const k = g.createLinearGradient(0, -size * .5, 0, size * .5); (cor || ['#ffffff', '#d8f7ff', '#6fd6ff']).forEach((c, i, a) => k.addColorStop(i / (a.length - 1), c)); g.fillStyle = k; g.fillText(s, 0, 0);
  if (!cor) { g.globalCompositeOperation = 'source-over'; g.strokeStyle = 'rgba(255,255,255,.9)'; g.lineWidth = 2; g.strokeText(s, 0, 0); } g.restore(); }
// painel de vidro congelado (2D)
export function vidro(x, y, w, h, a = 1, verm = 0) { g.save(); g.globalAlpha = a; const k = g.createLinearGradient(x, y, x + w, y + h); k.addColorStop(0, verm ? 'rgba(90,6,18,.90)' : 'rgba(10,78,122,.86)'); k.addColorStop(1, verm ? 'rgba(28,2,8,.92)' : 'rgba(3,30,58,.90)'); g.fillStyle = k; g.beginPath(); g.roundRect(x, y, w, h, 22); g.fill(); g.strokeStyle = verm ? 'rgba(255,120,130,.8)' : 'rgba(190,243,255,.85)'; g.lineWidth = 3; g.stroke(); g.clip();
  g.strokeStyle = verm ? 'rgba(255,150,150,.25)' : 'rgba(225,250,255,.38)'; g.lineWidth = 2; for (const [cx, cy, d] of [[x, y, 1], [x + w, y + h, -1]]) for (let i = 0; i < 7; i++) { const an = i / 6 * 1.57, L = 40 + 45 * ((i * 37) % 10) / 10; g.beginPath(); g.moveTo(cx, cy); const ex = cx + d * Math.cos(an) * L, ey = cy + d * Math.sin(an) * L; g.lineTo(ex, ey); g.moveTo(cx + (ex - cx) * .6, cy + (ey - cy) * .6); g.lineTo(cx + (ex - cx) * .6 + d * 14, cy + (ey - cy) * .6 + d * 3); g.stroke(); } g.restore(); }
// régua de profundidade à esquerda: mini-iceberg + metros
export function regua(y, nivel, verm) { const x = 132, a = 560, b = 1080; g.save(); g.lineCap = 'round'; g.lineWidth = 6; g.strokeStyle = 'rgba(200,245,255,.35)'; g.beginPath(); g.moveTo(x, a); g.lineTo(x, b); g.stroke(); const u = cl(-y / 86), py = a + (b - a) * u; g.strokeStyle = verm ? '#ff3b3b' : '#8fe9ff'; g.beginPath(); g.moveTo(x, a); g.lineTo(x, py); g.stroke();
  for (let i = 0; i < 5; i++) { const q = a + (b - a) * [.163, .349, .535, .721, .977][i]; g.fillStyle = i <= nivel ? (i === 4 ? '#ff3b3b' : '#fff') : 'rgba(6,40,66,.95)'; g.strokeStyle = '#bff3ff'; g.lineWidth = 3; g.beginPath(); g.arc(x, q, i === nivel ? 17 : 11, 0, 7); g.fill(); g.stroke(); } g.restore();
  tx(`${Math.max(0, Math.round(-y * 10))} m`, x - 30, py < 620 ? 520 : 520, 40, { al: 'left', col: verm ? '#ff7a7a' : '#d8f7ff' }); }
