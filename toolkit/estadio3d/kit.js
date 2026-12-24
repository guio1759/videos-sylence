// ESTADIO3D — padrão visual "Sylence 3D" (22/12/2026). Three.js + camada 2D. Cada vídeo só escreve a cena (veja shorts_src/qua23b_*/cena.js).
// ÁREA SEGURA: todo texto/escudo essencial dentro de SAFE. Nada de zoom na imagem pronta: só a câmera 3D se move.
import * as THREE from 'three';
import { TTFLoader } from 'three/examples/jsm/loaders/TTFLoader.js';
import { Font } from 'three/examples/jsm/loaders/FontLoader.js';
import { TextGeometry } from 'three/examples/jsm/geometries/TextGeometry.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
export { THREE };
export const W = 1080, H = 1920, SAFE = { x0: 100, x1: 980, y0: 210, y1: 1470, capY: 1395, capW: 800 };
export const COL = { verde: '#2BFF88', creme: '#F2EBDD', amarelo: '#FFD60A', vermelho: '#FF3B3B', noite: '#0A0E13' };
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, u) => a + (b - a) * u;
export const prog = (t, a, d) => cl((t - a) / d);
export const eo = u => 1 - Math.pow(1 - cl(u), 4), eio = u => { u = cl(u); return u < .5 ? 4 * u ** 3 : 1 - Math.pow(-2 * u + 2, 3) / 2; };
export const back = u => { u = cl(u); const c = 1.9; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2; };
const rnd = (s => () => { s = (s * 16807) % 2147483647; return s / 2147483647; })(77);
const img = u => new Promise((r, j) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => j(new Error(u)); i.src = u; });

export const out = document.createElement('canvas'); out.width = W; out.height = H; document.body.style.margin = 0; document.body.appendChild(out);
export const g = out.getContext('2d');
const gl = document.createElement('canvas');
export const R = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true });
R.setSize(W, H, false); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.28;
export const scene = new THREE.Scene(); scene.fog = new THREE.FogExp2(0x05080d, .0075);
export const cam = new THREE.PerspectiveCamera(55, W / H, .1, 400);
scene.environment = new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .75;

function glowTex() { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), k = x.createRadialGradient(64, 64, 0, 64, 64, 64);
  k.addColorStop(0, 'rgba(255,255,255,1)'); k.addColorStop(.18, 'rgba(255,255,255,.55)'); k.addColorStop(.5, 'rgba(255,255,255,.12)'); k.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = k; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); }
const GT = glowTex();
export function glow(col, s, op = 1) { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: GT, color: col, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: op, fog: false })); m.scale.set(s, s, 1); return m; }

// ---------- estádio ----------
export const mood = { a: new THREE.Color(), b: new THREE.Color(), beam: new THREE.Color(), sky: new THREE.Color(), power: 1 };
let crowdMat, beams = [], lamps = [], skyMat, pitchMat, key, rimA, rimB;
export function estadio() {
  skyMat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { c: { value: mood.sky } }, vertexShader: 'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: 'varying vec3 p;uniform vec3 c;void main(){float h=max(p.y,0.);gl_FragColor=vec4(mix(c*1.5,c*.25,smoothstep(0.,.95,h)),1.);}' });
  scene.add(new THREE.Mesh(new THREE.SphereGeometry(300, 24, 16), skyMat));
  const c = document.createElement('canvas'); c.width = 1024; c.height = 1536; const x = c.getContext('2d');
  for (let i = 0; i < 16; i++) { x.fillStyle = i % 2 ? '#0d3a18' : '#14491f'; x.fillRect(0, i * 96, 1024, 96); }
  for (let i = 0; i < 60000; i++) { x.fillStyle = `rgba(${rnd() > .5 ? '190,255,170' : '0,20,0'},${rnd() * .13})`; x.fillRect(rnd() * 1024, rnd() * 1536, 1.5, 4); }
  x.strokeStyle = 'rgba(255,255,255,.7)'; x.lineWidth = 5; x.strokeRect(40, 40, 944, 1456); x.beginPath(); x.moveTo(40, 768); x.lineTo(984, 768); x.stroke();
  x.beginPath(); x.arc(512, 768, 130, 0, 7); x.stroke(); for (const s of [0, 1]) { x.strokeRect(240, s ? 1256 : 40, 544, 240); x.strokeRect(382, s ? 1416 : 40, 260, 80); }
  const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 8;
  pitchMat = new THREE.MeshStandardMaterial({ map: T, roughness: .8, metalness: 0, transparent: true, opacity: .9, envMapIntensity: .12 });
  const P = new THREE.Mesh(new THREE.PlaneGeometry(72, 108), pitchMat); P.rotation.x = -Math.PI / 2; scene.add(P);
  const und = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshBasicMaterial({ color: 0x020403 })); und.rotation.x = -Math.PI / 2; und.position.y = -16; scene.add(und);
  // arquibancada: degraus + 26 mil torcedores
  const st = new THREE.MeshStandardMaterial({ color: 0x0b1017, roughness: .9, side: THREE.DoubleSide, envMapIntensity: .15 }), prof = [];
  for (let i = 0; i < 2; i++) prof.push(new THREE.Vector2(1 + i * .30, .8 + i * 15)); prof.push(new THREE.Vector2(1.31, 18.5), new THREE.Vector2(1.6, 33), new THREE.Vector2(1.66, 40), new THREE.Vector2(1.2, 43));
  const bowl = new THREE.Mesh(new THREE.LatheGeometry(prof, 80), st); bowl.scale.set(47, 1, 66); scene.add(bowl);
  const N = 26000, pos = new Float32Array(N * 3), r = new Float32Array(N), m = new Float32Array(N);
  for (let i = 0; i < N; i++) { const up = rnd() < .45, v = Math.floor(rnd() * 26) / 26, a = rnd() * Math.PI * 2, rr = up ? 1.31 + .285 * v : 1.0 + .3 * v, y = up ? 19 + 14.2 * v : 1.3 + 15 * v;
    pos.set([Math.cos(a) * rr * 46.6, y + .3, Math.sin(a) * rr * 65.4], i * 3); r[i] = rnd(); m[i] = rnd(); }
  const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.BufferAttribute(pos, 3)); G.setAttribute('r', new THREE.BufferAttribute(r, 1)); G.setAttribute('m', new THREE.BufferAttribute(m, 1));
  crowdMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { A: { value: mood.a }, B: { value: mood.b }, t: { value: 0 }, k: { value: 1 } },
    vertexShader: `attribute float r;attribute float m;uniform float t,k;uniform vec3 A,B;varying vec3 c;varying float f;void main(){vec3 p=position;p.y+=.35*abs(sin(t*6.+r*9.+p.x*.15));vec4 v=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*v;
      float fl=step(.9965,fract(r*37.+floor(t*9.+m*9.)*.137));f=fl;c=mix(mix(A,B,smoothstep(-6.,6.,p.x)),vec3(.95,.9,.82),step(.72,m)*.6)*(.28+.6*r)*k+fl*vec3(3.);gl_PointSize=(fl*7.+7.)*62./-v.z;}`,
    fragmentShader: 'varying vec3 c;varying float f;void main(){float d=length(gl_PointCoord-.5);if(d>.5)discard;gl_FragColor=vec4(c,mix(.95,1.-d*2.,f));}' });
  scene.add(new THREE.Points(G, crowdMat));
  // refletores com feixe de luz
  const bm = new THREE.CylinderGeometry(1.2, 13, 70, 20, 1, true); bm.translate(0, -35, 0);
  for (const [px, pz] of [[-44, -52], [44, -52], [-16, -84], [16, -84], [-58, 18], [58, 18]]) {
    const mt = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, fog: false, uniforms: { c: { value: mood.beam }, k: { value: 1 } },
      vertexShader: 'varying float y;varying vec3 n,e;void main(){y=uv.y;n=normalize(normalMatrix*normal);vec4 v=modelViewMatrix*vec4(position,1.);e=normalize(-v.xyz);gl_Position=projectionMatrix*v;}',
      fragmentShader: 'varying float y;varying vec3 n,e;uniform vec3 c;uniform float k;void main(){float f=pow(abs(dot(n,e)),2.2);gl_FragColor=vec4(c,f*(.15+.85*y*y)*.62*k);}' });
    const b = new THREE.Mesh(bm, mt); b.position.set(px, 47, pz); b.userData = { px, pz, m: mt }; beams.push(b); scene.add(b);
    for (let i = 0; i < 5; i++) { const s = glow(0xffffff, 7.5, .9); s.position.set(px + (i - 2) * 2.6 * (Math.abs(px) > 50 ? .1 : 1), 47, pz + (Math.abs(px) > 50 ? (i - 2) * 2.6 : 0)); s.userData.i = i; lamps.push(s); scene.add(s); }
  }
  key = new THREE.DirectionalLight(0xffffff, 2.4); key.position.set(6, 30, 26); scene.add(key);
  rimA = new THREE.PointLight(0xffffff, 900, 60, 1.8); rimA.position.set(-13, 9, -7); rimB = rimA.clone(); rimB.position.x = 13; scene.add(rimA, rimB); scene.add(new THREE.HemisphereLight(0xbfd8ff, 0x0c1c10, .4));
}
export function clima(a, b, beam, sky, power = 1) { mood.a.set(a); mood.b.set(b); mood.beam.set(beam); mood.sky.set(sky); mood.power = power; }
function updEstadio(t) { if (!crowdMat) return; const p = mood.power; crowdMat.uniforms.t.value = t; crowdMat.uniforms.k.value = .35 + .75 * p; key.intensity = 2.4 * p; rimA.color.copy(mood.a); rimB.color.copy(mood.b); rimA.intensity = rimB.intensity = 520 * (.35 + .65 * p);
  pitchMat.color.setScalar(.25 + .75 * p); beams.forEach((b, i) => { b.userData.m.uniforms.k.value = p; const u = b.userData; const tx = Math.sin(t * .55 + i * 1.7) * 14, tz = Math.cos(t * .45 + i) * 10; b.lookAt(tx, 0, tz); b.rotateX(-Math.PI / 2); });
  lamps.forEach(s => { s.material.opacity = .92 * p; s.material.color.copy(mood.beam).lerp(new THREE.Color(1, 1, 1), .6); }); }

// ---------- objetos ----------
const refl = o => { const G = new THREE.Group(), c = o.clone(true); G.add(o); const M = new THREE.Group(); M.add(c); M.scale.y = -1; G.add(M); G.userData = { o, c }; scene.add(G); return G; };   // objeto + reflexo no gramado
export function pose(G, { x = 0, y = 0, z = 0, ry = 0, rz = 0, rx = 0, s = 1, v = true } = {}) { G.visible = v && s > .001; for (const k of [G.userData.o, G.userData.c]) { k.position.set(x, y, z); k.rotation.set(rx, ry, rz); k.scale.setScalar(Math.max(.001, s)); } }
export async function escudo(url, h = 9, rim = 0xd9dde4) { // escudo real com espessura de metal
  const im = await img(url), k = 900 / im.height, w0 = Math.round(im.width * k), pad = 40, c = document.createElement('canvas'); c.width = w0 + pad * 2; c.height = 900 + pad * 2; const x = c.getContext('2d');
  const f = document.createElement('canvas'); f.width = c.width; f.height = c.height; f.getContext('2d').drawImage(im, pad, pad, w0, 900);
  for (let a = 0; a < 48; a++) x.drawImage(f, Math.cos(a / 48 * 6.283) * 17, Math.sin(a / 48 * 6.283) * 17); x.globalCompositeOperation = 'source-in'; x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height);
  const sil = new THREE.CanvasTexture(c), ft = new THREE.CanvasTexture(f); ft.colorSpace = THREE.SRGBColorSpace; ft.anisotropy = 8;
  const hh = h * c.height / 900, geo = new THREE.PlaneGeometry(hh * c.width / c.height, hh), O = new THREE.Group();
  const mr = new THREE.MeshStandardMaterial({ color: rim, metalness: 1, roughness: .26, alphaMap: sil, alphaTest: .5, side: THREE.DoubleSide, envMapIntensity: 1.5 });
  const md = mr.clone(); md.color.multiplyScalar(.45);
  for (let i = 0; i < 16; i++) { const p = new THREE.Mesh(geo, i > 12 ? mr : md); p.position.z = -i * -.055 - .85; O.add(p); }
  const sm = new THREE.ShaderMaterial({ transparent: true, uniforms: { m: { value: ft }, t: { value: 0 }, k: { value: 1 } }, vertexShader: 'varying vec2 u;varying vec3 n,e;void main(){u=uv;n=normalize(normalMatrix*normal);vec4 v=modelViewMatrix*vec4(position,1.);e=normalize(-v.xyz);gl_Position=projectionMatrix*v;}',
    fragmentShader: `varying vec2 u;varying vec3 n,e;uniform sampler2D m;uniform float t,k;void main(){vec4 c=texture2D(m,u);if(c.a<.35)discard;float s=u.x*.8+u.y*.6-fract(t*.42)*3.+.6;float g=exp(-s*s*90.)*.55+exp(-pow(s+.14,2.)*900.)*.35;
      gl_FragColor=vec4((c.rgb*(.62+.42*u.y)+g*(c.rgb*.5+.5))*k,c.a);
      #include <colorspace_fragment>
      }` });
  const fr = new THREE.Mesh(geo, sm); fr.position.z = .05; O.add(fr); const G = refl(O); G.userData.sm = sm; return G; }
let FT; export async function fontes() { const j = await new TTFLoader().loadAsync('fonts/Anton-Regular.ttf'); FT = new Font(j);
  for (const [n, f] of [['Anton', 'Anton-Regular.ttf'], ['Inter', 'Inter-Black.otf']]) { const ff = new FontFace(n, `url(fonts/${f})`); await ff.load(); document.fonts.add(ff); } }
export const metal = (c, r = .22) => new THREE.MeshStandardMaterial({ color: c, metalness: 1, roughness: r, envMapIntensity: 1.6 });
export const OURO = metal(0xffc23a, .2), PRATA = metal(0xe8edf5, .18), VERM = new THREE.MeshStandardMaterial({ color: 0xff1f2d, metalness: .35, roughness: .3, emissive: 0x7a0008 });
export function texto3d(s, size, mat) { const G = new TextGeometry(s, { font: FT, size, depth: size * .22, curveSegments: 8, bevelEnabled: true, bevelSize: size * .022, bevelThickness: size * .03, bevelSegments: 3 }); G.computeBoundingBox(); const b = G.boundingBox; G.translate(-(b.max.x + b.min.x) / 2, -b.min.y, -(b.max.z + b.min.z) / 2);
  const O = new THREE.Group(); O.add(new THREE.Mesh(G, mat)); return refl(O); }
export function taca(mat, h = 5) { // taça genérica (desenho próprio, não imita troféu oficial)
  const P = [[0, 0], [1.05, 0], [1.05, .5], [.8, .62], [.34, .85], [.2, 1.25], [.26, 1.6], [.2, 1.8], [.55, 2.15], [1.05, 2.8], [1.28, 3.6], [1.36, 4.3], [1.42, 4.36], [1.3, 4.38], [1.12, 3.6], [.7, 2.7], [0, 2.4]].map(p => new THREE.Vector2(...p)), O = new THREE.Group();
  O.add(new THREE.Mesh(new THREE.LatheGeometry(P, 48), Object.assign(mat.clone(), { side: THREE.DoubleSide }))); const bs = new THREE.Mesh(new THREE.CylinderGeometry(1.12, 1.2, .5, 48), new THREE.MeshStandardMaterial({ color: 0x101418, roughness: .3, metalness: .4 })); bs.position.y = .22; O.add(bs);
  for (const s of [-1, 1]) { const q = new THREE.Mesh(new THREE.TorusGeometry(.72, .11, 12, 32, Math.PI * 1.15), mat); q.position.set(s * 1.3, 3.35, 0); q.rotation.z = s > 0 ? -Math.PI * .6 : Math.PI * .45; O.add(q); }
  const w = new THREE.Group(); O.scale.setScalar(h / 4.4); w.add(O); return refl(w); }

// ---------- partículas ----------
export function particulas(n, tipo) { const m = tipo === 'papel' ? new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }) : new THREE.MeshBasicMaterial({ color: 0xbfd4ff, transparent: true, opacity: .34 }), I = new THREE.InstancedMesh(tipo === 'papel' ? new THREE.PlaneGeometry(.26, .16) : new THREE.BoxGeometry(.018, 1.5, .018), m, n);
  I.frustumCulled = false; const S = Array.from({ length: n }, () => [rnd(), rnd(), rnd(), rnd()]), o = new THREE.Object3D(); scene.add(I); I.visible = false;
  return { I, cores(cs) { S.forEach((s, i) => I.setColorAt(i, new THREE.Color(cs[i % cs.length]))); I.instanceColor.needsUpdate = true; },
    upd(t, on, cx = 0, t0 = -9) { I.visible = on; if (!on) return; S.forEach((s, i) => { if (tipo === 'papel') { const y = 17 - ((t - t0) * (2.2 + 2 * s[3]) + s[1] * 26) % 26 + 4 ; o.position.set(cx + (s[0] - .5) * 26 + Math.sin(t * 2 + i) * .8, y, (s[2] - .5) * 24 + 2); o.rotation.set(t * 5 * s[1] + i, t * 4 * s[2], i); }
        else { o.position.set(cx + (s[0] - .5) * 34, 22 - (t * 34 + s[1] * 24) % 24, (s[2] - .5) * 40 + 4); o.rotation.set(0, 0, .06); } o.updateMatrix(); I.setMatrixAt(i, o.matrix); }); I.instanceMatrix.needsUpdate = true; } }; }
const FUM = Array.from({ length: 22 }, () => { const s = glow(0xffffff, 9, .1); s.material.blending = THREE.NormalBlending; s.userData = { a: rnd(), b: rnd(), c: rnd() }; scene.add(s); return s; });
export function fumaca(t, colA, colB, op = .16) { FUM.forEach((s, i) => { const u = s.userData, l = (u.a + t * .05 * (1 + u.b)) % 1; s.position.set((i % 2 ? 1 : -1) * (3 + 9 * u.b) + Math.sin(t + i) * 1, .6 + l * 6, -3 - u.c * 9); const k = 7 + 9 * l; s.scale.set(k * 1.5, k, 1); s.material.color.set(i % 2 ? colB : colA); s.material.opacity = op * Math.sin(l * Math.PI) * 2; }); }
const PO = Array.from({ length: 26 }, () => { const s = glow(0xd8e6d0, 1, 0); s.material.blending = THREE.NormalBlending; s.userData = { a: rnd() * 6.283, b: rnd() }; scene.add(s); return s; });
export function poeira(t, hits) { const h = hits.filter(q => t >= q[0] && t < q[0] + .9).pop(); PO.forEach(s => { if (!h) { s.visible = false; return; } s.visible = true; const u = (t - h[0]) / .9, r = (1 + 6 * s.userData.b) * eo(u); s.position.set(h[1] + Math.cos(s.userData.a) * r, .35 + 1.2 * u * s.userData.b, h[2] + Math.sin(s.userData.a) * r * .6); const k = 1.2 + 3.4 * u; s.scale.set(k, k * .8, 1); s.material.opacity = .42 * (1 - u); }); }
export const tremor = (t, hits, amp = .55) => { let x = 0, y = 0; for (const q of hits) { const d = t - q[0]; if (d >= 0 && d < .5) { const k = amp * (q[3] ?? 1) * Math.pow(1 - d / .5, 2); x += Math.sin(d * 78) * k; y += Math.cos(d * 91) * k; } } return [x, y]; };
export const queda = (t, t0, y1 = 0, alt = 16) => t < t0 - .2 ? null : t < t0 ? lerp(alt, y1, ((t - t0 + .2) / .2) ** 2) : y1 + .5 * Math.exp(-(t - t0) * 9) * Math.abs(Math.sin((t - t0) * 17));

// ---------- 2D ----------
export function tx(s, x, y, size, { col = '#fff', al = 'center', font = 'Anton', max = SAFE.x1 - SAFE.x0, a = 1, st = 0, glow: gw, seco } = {}) { g.save(); g.font = `${size}px ${font}`; const w = g.measureText(s).width; if (w > max) { size *= max / w; g.font = `${size}px ${font}`; }
  g.textAlign = al; g.textBaseline = 'middle'; g.globalAlpha = a; g.shadowColor = gw || 'rgba(0,0,0,.75)'; g.shadowBlur = gw ? 44 : 26; g.shadowOffsetY = gw ? 0 : 8; if (seco) g.shadowColor = 'transparent'; if (st) { g.lineJoin = 'round'; g.lineWidth = st; g.strokeStyle = 'rgba(4,6,9,.95)'; g.strokeText(s, x, y); g.shadowBlur = 0; g.shadowOffsetY = 0; } g.fillStyle = col; g.fillText(s, x, y); g.restore(); return Math.min(w, max); }
export function sobe(s, x, y, size, t, t0, o = {}) { // título que sobe de trás de uma linha (máscara)
  if (t < t0) return; const u = eo((t - t0) / .34); g.save(); g.beginPath(); g.rect(0, y - size * .92, W, size * 1.62); g.clip(); tx(s, x, y + size * 1.6 * (1 - u), size, o); g.restore(); }
export function legenda(caps, t, y = SAFE.capY, size = 84) { const c = caps.find(q => t >= q[0][1] - .04 && t < q.end); if (!c) return; let s = size; g.font = `${s}px Anton`; const sp = s * .27, ws = () => c.map(w => g.measureText(w[0]).width), tot = a => a.reduce((p, q) => p + q, 0) + sp * (c.length - 1); let a = ws(); if (tot(a) > SAFE.capW) { s *= SAFE.capW / tot(a); g.font = `${s}px Anton`; a = ws(); }
  let x = W / 2 - tot(a) / 2; const cur = c.reduce((p, w, i) => t >= w[1] - .03 ? i : p, 0); c.forEach((w, i) => { if (t >= w[1] - .06) { const u = eo((t - w[1] + .06) / .16); tx(w[0], x + a[i] / 2, y + 26 * (1 - u), s * (i === cur ? 1.06 : 1), { col: i === cur ? COL.verde : '#fff', st: 15, a: u, max: 900 }); } x += a[i] + sp; }); }
export function barras(n, at, u, cor, nome) { const w = (SAFE.x1 - SAFE.x0 - 24 * (n - 1)) / n; for (let i = 0; i < n; i++) { const x = SAFE.x0 + i * (w + 24); g.fillStyle = 'rgba(255,255,255,.22)'; g.beginPath(); g.roundRect(x, 216, w, 9, 5); g.fill(); const k = i < at ? 1 : i === at ? cl(u) : 0; if (k > .01) { g.fillStyle = i === at ? cor : '#fff'; g.beginPath(); g.roundRect(x, 216, w * k, 9, 5); g.fill(); } } if (nome) tx(nome, SAFE.x0, 270, 48, { al: 'left', col: cor, font: 'Inter' }); }
const bl = document.createElement('canvas'); bl.width = W / 5; bl.height = H / 5; const bx = bl.getContext('2d');
const gr = document.createElement('canvas'); gr.width = 540; gr.height = 960; { const x = gr.getContext('2d'), d = x.createImageData(540, 960); for (let i = 0; i < d.data.length; i += 4) { d.data[i] = d.data[i + 1] = d.data[i + 2] = rnd() * 255; d.data[i + 3] = 7; } x.putImageData(d, 0, 0); }
export function filma(t, { bloom = .5, vig = .5 } = {}) { updEstadio(t); R.render(scene, cam); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.drawImage(gl, 0, 0);
  bx.filter = 'brightness(.72) contrast(2.6) blur(8px)'; bx.drawImage(gl, 0, 0, bl.width, bl.height); g.globalCompositeOperation = 'screen'; g.globalAlpha = bloom; g.drawImage(bl, 0, 0, W, H); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1;
  const v = g.createRadialGradient(W / 2, H * .46, H * .22, W / 2, H * .46, H * .66); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${vig})`); g.fillStyle = v; g.fillRect(0, 0, W, H);
  const tp = g.createLinearGradient(0, 0, 0, 620); tp.addColorStop(0, 'rgba(0,0,0,.62)'); tp.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = tp; g.fillRect(0, 0, W, 620); const f = Math.floor(t * 30); g.drawImage(gr, -(f * 97 % 60), -(f * 53 % 60), W + 120, H + 120); }
export function flash(t, ts, col = '255,255,255', a = .75, d = .14) { for (const q of ts) if (t >= q && t < q + d) { g.fillStyle = `rgba(${col},${a * (1 - (t - q) / d)})`; g.fillRect(0, 0, W, H); } }
export const guia = () => { g.strokeStyle = '#f0f'; g.lineWidth = 3; g.strokeRect(SAFE.x0, SAFE.y0, SAFE.x1 - SAFE.x0, SAFE.y1 - SAFE.y0); };

export const proj = (x, y, z) => { cam.updateMatrixWorld(); const v = new THREE.Vector3(x, y, z).project(cam); return [(v.x + 1) * W / 2, (1 - v.y) * H / 2]; };

// ---------- placa 3D (cartão/foto) ----------  desenha(ctx, w, h) pinta a frente; cor da borda e brilho mudam em userData
export function placa(w, h, desenha, borda = 0xd9dde4) { const k = 110, c = document.createElement('canvas'); c.width = w * k; c.height = h * k; desenha(c.getContext('2d'), c.width, c.height); const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 8;
  const O = new THREE.Group(), mb = new THREE.MeshStandardMaterial({ color: borda, metalness: 1, roughness: .25, envMapIntensity: 1.5 }), mf = new THREE.MeshBasicMaterial({ map: T, toneMapped: false });
  O.add(new THREE.Mesh(new THREE.BoxGeometry(w + .3, h + .3, .5), mb)); const f = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mf); f.position.z = .27; O.add(f); const G = refl(O); G.userData.mb = mb; G.userData.mf = mf; return G; }
export const imagem = img;
export function cobre(x, im, w, h, fx = .5, fy = .4, fs = 1) { let cw = im.width * fs, ch = cw * h / w; if (ch > im.height) { ch = im.height; cw = ch * w / h; } const x0 = cl(fx * im.width - cw / 2, 0, im.width - cw), y0 = cl(fy * im.height - ch / 2, 0, im.height - ch); x.imageSmoothingQuality = 'high'; x.drawImage(im, x0, y0, cw, ch, 0, 0, w, h); }
export function silhueta(x, cx, y, h, col) { x.fillStyle = col; x.beginPath(); x.ellipse(cx, y + h * .27, h * .2, h * .26, 0, 0, 7); x.fill(); x.beginPath(); x.moveTo(cx - h * .52, y + h); x.quadraticCurveTo(cx - h * .5, y + h * .6, cx - h * .1, y + h * .56); x.lineTo(cx + h * .1, y + h * .56); x.quadraticCurveTo(cx + h * .5, y + h * .6, cx + h * .52, y + h); x.fill(); }
export function carimbo(s, x, y, size, t, t0, col = COL.verde, rot = -.07) { if (t < t0) return; const u = eo((t - t0) / .16), k = 2.2 - 1.2 * u; g.save(); g.translate(x, y); g.rotate(rot); g.scale(k, k); g.globalAlpha = u; g.font = `${size}px Anton`; const w = Math.min(780, g.measureText(s).width) + size * .6, h = size * 1.4; g.fillStyle = 'rgba(5,9,12,.78)'; g.strokeStyle = col; g.lineWidth = size * .09; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 16); g.fill(); g.stroke(); g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, 0, size * .06, 780); g.restore(); }
export function faixa(s, x, y, size, t, t0, col = COL.amarelo, fg = COL.noite) { if (t < t0) return; const u = eo((t - t0) / .25); g.save(); g.font = `${size}px Anton`; const w = Math.min(820, g.measureText(s).width) + 50, h = size * 1.5; g.beginPath(); g.rect(x - w / 2, y - h / 2, w * u, h); g.clip(); g.fillStyle = col; g.fillRect(x - w / 2, y - h / 2, w, h); g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, x, y + size * .05, 820); g.restore(); }
export function relogio(x, y, r, u) { const n = 3 - Math.floor(cl(u, 0, .999) * 3), l = (cl(u, 0, .999) * 3) % 1, k = 1 + .18 * Math.max(0, 1 - l * 4), c = [COL.vermelho, '#ffb020', COL.verde][n - 1]; g.save(); g.translate(x, y); g.scale(k, k); g.fillStyle = COL.noite; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill(); g.lineWidth = r * .16; g.strokeStyle = 'rgba(255,255,255,.2)'; g.stroke(); g.strokeStyle = c; g.beginPath(); g.arc(0, 0, r, -Math.PI / 2, -Math.PI / 2 + 6.283 * (1 - u)); g.stroke(); g.restore(); tx(String(n), x, y + 4, r * 1.25 * k, { col: '#fff' }); }
// ---------- roteiro: tempos por palavra ----------  D = dados.json do prep.py
export const roteiro = D => { const N = s => s.toLowerCase().normalize('NFKD').replace(/[^a-z0-9]/g, ''); D.caps.forEach((c, i) => c.end = Math.min(D.caps[i + 1] ? D.caps[i + 1][0][1] - .03 : 999, c[c.length - 1][1] + .8));
  return { S: D.segs, caps: D.caps, em: (i, w, k = 0) => { const h = D.words.filter(q => q[2] === i && N(q[0]).startsWith(N(w))); if (!h[k]) throw new Error('palavra ' + i + ' ' + w); return h[k][1]; }, qual: t => { let r = 0; D.segs.forEach((s, i) => { if (t >= s[0] - .06) r = i; }); return r; } }; };
export function etiqueta(s, x, y, size, t, t0, col = COL.creme, fg = COL.noite, max = 420) { if (t < t0) return; const u = back((t - t0) / .22); g.save(); g.font = `${size}px Anton`; const w = Math.min(max, g.measureText(s).width) + size * .8, h = size * 1.45; g.translate(x, y); g.scale(u, u); g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 22; g.fillStyle = col; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 14); g.fill(); g.shadowColor = 'transparent'; g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, 0, size * .05, max); g.restore(); }
// rosto(ctx, img, w, h, cx, cy, R): enquadra o ROSTO (centro cx,cy; altura R, em fração da foto) sem cortar cabeça; sobra dos lados = a própria foto desfocada
export function rosto(x, im, w, h, cx, cy, R) { x.save(); x.beginPath(); x.rect(0, 0, w, h); x.clip(); x.filter = 'blur(26px) brightness(.55)'; const z = Math.max(w / im.width, h / im.height) * 1.2; x.drawImage(im, w / 2 - im.width * z * cx, h / 2 - im.height * z * cy, im.width * z, im.height * z); x.filter = 'none';
  const ch = im.height * R, k = h / ch, y0 = cl(cy * im.height - ch / 2, 0, im.height - ch), need = w / k; let cw = Math.min(need, im.width), x0 = cl(cx * im.width - cw / 2, 0, im.width - cw); const dw = cw * k, dx = cl(w / 2 - (cx * im.width - x0) * k, 0, w - dw);
  const t = document.createElement('canvas'); t.width = Math.round(dw); t.height = Math.round(h); const q = t.getContext('2d'); q.imageSmoothingQuality = 'high'; q.drawImage(im, x0, y0, cw, ch, 0, 0, t.width, t.height);
  if (dw < w - 4) { q.globalCompositeOperation = 'destination-in'; const e = q.createLinearGradient(0, 0, t.width, 0), f = Math.min(.12, 40 / t.width); e.addColorStop(0, dx > 2 ? 'rgba(0,0,0,0)' : '#000'); e.addColorStop(f, '#000'); e.addColorStop(1 - f, '#000'); e.addColorStop(1, dx + dw < w - 2 ? 'rgba(0,0,0,0)' : '#000'); q.fillStyle = e; q.fillRect(0, 0, t.width, t.height); } x.drawImage(t, dx, 0); x.restore(); }
// recorte(url_png_sem_fundo, altura): jogador recortado (rembg) em pé no estádio, com contorno claro e a base sumindo na fumaça
export async function recorte(url, h = 10, cont = '#ffffff', px = 9) { const im = await img(url), k = Math.min(1, 1300 / im.height), w = Math.round(im.width * k), hh = Math.round(im.height * k), p = 24, c = document.createElement('canvas'); c.width = w + p * 2; c.height = hh + p; const x = c.getContext('2d'), s = document.createElement('canvas'); s.width = w; s.height = hh; const y = s.getContext('2d'); y.drawImage(im, 0, 0, w, hh); y.globalCompositeOperation = 'source-in'; y.fillStyle = cont; y.fillRect(0, 0, w, hh);
  for (let a = 0; a < 36; a++) x.drawImage(s, p + Math.cos(a / 36 * 6.283) * px, p + Math.sin(a / 36 * 6.283) * px); x.drawImage(im, p, p, w, hh); x.globalCompositeOperation = 'destination-in'; const g2 = x.createLinearGradient(0, c.height * .86, 0, c.height); g2.addColorStop(0, '#000'); g2.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g2; x.fillRect(0, 0, c.width, c.height);
  const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 8; const m = new THREE.Mesh(new THREE.PlaneGeometry(h * c.width / c.height, h), new THREE.MeshBasicMaterial({ map: T, transparent: true, toneMapped: false, depthWrite: false })); m.position.y = h / 2; m.renderOrder = 5; const O = new THREE.Group(), i = new THREE.Group(); i.add(m); O.add(i); const G = refl(O); G.userData.mf = m.material; return G; }
// ---------- jogada recriada em 3D (estilo animação do VAR), escala real em metros ----------
const CINZA = new THREE.MeshStandardMaterial({ color: 0x868d97, metalness: .35, roughness: .38, envMapIntensity: .6 });
export function boneco(camisa, calcao = '#f4f6f8', meia = camisa, listras = null) { let cm; if (listras) { const c = document.createElement('canvas'); c.width = 8; c.height = 128; const x = c.getContext('2d'); for (let i = 0; i < 8; i++) { x.fillStyle = i % 2 ? listras : camisa; x.fillRect(0, i * 16, 8, 16); } const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; cm = new THREE.MeshStandardMaterial({ map: T, roughness: .55, envMapIntensity: .35 }); } else cm = new THREE.MeshStandardMaterial({ color: camisa, roughness: .55, envMapIntensity: .35 });
  const ca = new THREE.MeshStandardMaterial({ color: new THREE.Color(calcao).multiplyScalar(.62), roughness: .6, envMapIntensity: .35 }), me = new THREE.MeshStandardMaterial({ color: meia, roughness: .6, envMapIntensity: .35 }), pt = new THREE.MeshStandardMaterial({ color: 0x15181d, roughness: .4 });
  const cap = (r, l, m) => { const q = new THREE.Mesh(new THREE.CapsuleGeometry(r, l, 6, 14), m); q.position.y = -l / 2; return q; }, junta = (y, x = 0) => { const q = new THREE.Group(); q.position.set(x, y, 0); return q; };
  const R = new THREE.Group(), q = junta(.93); R.add(q); const quad = new THREE.Mesh(new THREE.SphereGeometry(.17, 18, 14), ca); quad.scale.set(1.08, .8, .85); q.add(quad); const tr = new THREE.Group(); q.add(tr); const to = new THREE.Mesh(new THREE.CapsuleGeometry(.165, .3, 8, 20), cm); to.position.y = .3; to.scale.set(1.2, 1, .78); tr.add(to);
  const pe = new THREE.Mesh(new THREE.CylinderGeometry(.052, .06, .12, 12), CINZA); pe.position.y = .63; tr.add(pe); const hd = new THREE.Mesh(new THREE.SphereGeometry(.112, 22, 18), CINZA); hd.position.y = .77; hd.scale.set(.9, 1.15, 1); tr.add(hd); const B = [], P = [];
  for (const s of [-1, 1]) { const o = junta(.5, s * .225); tr.add(o); o.add(cap(.058, .2, cm)); const e = junta(-.27); o.add(e); e.add(cap(.04, .2, CINZA)); B.push([o, e, s]); const c = junta(-.04, s * .095); q.add(c); c.add(cap(.088, .32, CINZA)); const sh = cap(.108, .14, ca); c.add(sh); const j = junta(-.42); c.add(j); j.add(cap(.058, .32, me)); const f = new THREE.Mesh(new THREE.CapsuleGeometry(.045, .15, 4, 10), pt); f.rotation.x = Math.PI / 2; f.position.set(0, -.41, .06); j.add(f); P.push([c, j, s]); }
  scene.add(R); R.visible = false; R.userData = { q, tr, B, P }; return R; }
// d: direção que ele olha (rad; 0 = +z), run 0..1, ph fase da corrida, tomba 0..1 (escorrega), chuta -1..1, abre 0..1 (goleiro abre braços)
export function posa(R, { x = 0, z = 0, d = 0, run = 0, ph = 0, tomba = 0, chuta = null, abre = 0, y = 0, v = true } = {}) { R.visible = v; const { q, tr, B, P } = R.userData; R.position.set(x, y, z); R.rotation.set(0, d, 0); q.position.y = .93 + .035 * run * Math.abs(Math.cos(ph)) - .62 * tomba; q.rotation.set(-1.05 * tomba, 0, .25 * tomba); tr.rotation.set(.1 + .24 * run + .5 * tomba, .18 * run * Math.sin(ph), 0);
  P.forEach(([c, j, s], i) => { const f = ph + (i ? Math.PI : 0); c.rotation.set(-.95 * run * Math.sin(f) - tomba * (i ? 1.0 : .2), 0, s * (.04 + .35 * abre)); j.rotation.x = run * (.35 + 1.15 * Math.max(0, Math.cos(f))) + tomba * (i ? .1 : 1.3) + .12; if (chuta !== null && i) { c.rotation.x = lerp(1.0, -1.25, chuta); j.rotation.x = lerp(1.5, .05, chuta); } });
  B.forEach(([o, e, s], i) => { const f = ph + (i ? 0 : Math.PI); o.rotation.set(-.85 * run * Math.sin(f) + .5 * tomba, 0, s * (.16 + 1.25 * abre + .9 * tomba)); e.rotation.x = -(.35 + 1.05 * run) * (1 - abre) - .2; }); }
export function bola3d() { const c = document.createElement('canvas'); c.width = 256; c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, 256, 128); x.fillStyle = '#1b222b'; for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) { x.beginPath(); x.arc(26 + i * 51 + (j % 2) * 25, 22 + j * 42, 11, 0, 7); x.fill(); } const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.SphereGeometry(.125, 24, 18), new THREE.MeshStandardMaterial({ map: T, roughness: .35 })); m.visible = false; scene.add(m); return m; }
export function gol3d(z = -51.2) { const G = new THREE.Group(), w = 7.32, h = 2.44, m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .3, emissive: 0x555555 }), bar = (a, b, r = .06) => { const v = new THREE.Vector3().subVectors(b, a), q = new THREE.Mesh(new THREE.CylinderGeometry(r, r, v.length(), 12), m); q.position.copy(a).addScaledVector(v, .5); q.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), v.clone().normalize()); G.add(q); }, V = (x, y, k) => new THREE.Vector3(x, y, k);
  bar(V(-w / 2, 0, 0), V(-w / 2, h, 0)); bar(V(w / 2, 0, 0), V(w / 2, h, 0)); bar(V(-w / 2, h, 0), V(w / 2, h, 0)); const p = [], D = -2, S = .24; const ln = (a, b) => p.push(...a, ...b); for (let x = -w / 2; x <= w / 2 + .01; x += S) { ln([x, 0, D], [x, h * .85, D]); ln([x, h * .85, D], [x, h, 0]); } for (let y = 0; y <= h * .85; y += S) { ln([-w / 2, y, D], [w / 2, y, D]); for (const s of [-1, 1]) ln([s * w / 2, y, D], [s * w / 2, y, 0]); } for (let k = 0; k >= D; k -= S) for (const s of [-1, 1]) ln([s * w / 2, 0, k], [s * w / 2, h, k]);
  const g3 = new THREE.BufferGeometry(); g3.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); G.add(new THREE.LineSegments(g3, new THREE.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: .42 }))); G.position.z = z; G.visible = false; scene.add(G); return G; }
export function sombra() { const m = new THREE.Mesh(new THREE.CircleGeometry(.42, 24), new THREE.MeshBasicMaterial({ color: 0, transparent: true, opacity: .38, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.y = .02; m.visible = false; scene.add(m); return m; }
