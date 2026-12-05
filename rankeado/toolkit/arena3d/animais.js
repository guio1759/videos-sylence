// Animais low-poly procedurais (estilo game) — cada espécie a partir de um "molde" + parâmetros.
import * as THREE from './node_modules/three/build/three.module.js';

const M = {};
export function mat(color, opts = {}) {
  const key = color + JSON.stringify(opts);
  if (!M[key]) M[key] = new THREE.MeshStandardMaterial({ color, flatShading: true, roughness: 0.85, metalness: 0.0, ...opts });
  return M[key].clone();
}
function mesh(geo, m, pos = [0, 0, 0], rot = [0, 0, 0], scl = [1, 1, 1]) {
  const o = new THREE.Mesh(geo, m); o.position.set(...pos); o.rotation.set(...rot); o.scale.set(...scl);
  o.castShadow = true; o.receiveShadow = true; return o;
}
const ICO = new THREE.IcosahedronGeometry(1, 1);
const ICO0 = new THREE.IcosahedronGeometry(1, 0);
const BOX = new THREE.BoxGeometry(1, 1, 1);
const CYL = new THREE.CylinderGeometry(1, 0.8, 1, 6);
const CONE = new THREE.ConeGeometry(1, 1, 5);

// textura de pelagem (listras/manchas/rosetas) pintada em canvas — vai na UV da esfera
const TEX = {};
function pelagem(p) {
  const key = JSON.stringify([p.c1, p.c2, p.c3, p.spots, p.stripes, p.rosetas]);
  if (TEX[key]) return TEX[key];
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 256; const x = cv.getContext('2d');
  x.fillStyle = p.c1; x.fillRect(0, 0, 512, 256);
  const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(0.62, 'rgba(0,0,0,0)'); g.addColorStop(0.78, p.c2); g.addColorStop(1, p.c2);
  x.fillStyle = g; x.fillRect(0, 0, 512, 256);
  let s = 11; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  x.fillStyle = p.c3 || '#222'; x.strokeStyle = p.c3 || '#222';
  if (p.stripes) for (let i = 0; i < p.stripes * 2; i++) { const u = (i + 0.5) / (p.stripes * 2) * 512; x.lineWidth = 7 + r() * 6; x.beginPath(); x.moveTo(u, 20); x.bezierCurveTo(u + 18, 70, u - 18, 120, u + 8, 175); x.stroke(); }
  if (p.spots) for (let i = 0; i < p.spots * 4; i++) { const u = r() * 512, v = 25 + r() * 160, rr = 4 + r() * 6;
    if (p.rosetas) { x.lineWidth = 3; x.beginPath(); x.arc(u, v, rr + 3, 0, 6.28); x.stroke(); } else { x.beginPath(); x.ellipse(u, v, rr * (p.manchaGrande ? 2.2 : 1), rr * (p.manchaGrande ? 1.6 : 1), r() * 3, 0, 6.28); x.fill(); } }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; TEX[key] = t; return t;
}
const SPH = new THREE.SphereGeometry(1, 14, 10);
function furMat(p) { return (p.spots || p.stripes) ? new THREE.MeshStandardMaterial({ map: pelagem(p), flatShading: true, roughness: 0.9 }) : mat(p.c1); }
function taper(rTop, rBot, h) { return new THREE.CylinderGeometry(rTop, rBot, h, 7); }

// Quadrúpede (felinos, cães, cavalos, ursos, bois, elefantes...) — corpo em 2 partes, pernas afinando, focinho da cor do bicho
export function quadruped(p) {
  const g = new THREE.Group(); const rig = { legs: [], tail: [], head: null, jaw: null, body: null };
  const c1 = mat(p.c1), c2 = mat(p.c2 || p.c1), c3 = mat(p.c3 || '#222'), fur = furMat(p);
  const L = p.len, B = p.body, H = p.leg;
  const body = new THREE.Group(); body.position.y = H + B * 0.45; g.add(body); rig.body = body;
  // peito (mais alto) + quadril
  body.add(mesh(SPH, fur, [L * 0.18, B * 0.04, 0], [0, 0, 0.08], [L * 0.36, B * 0.5, B * 0.44]));
  body.add(mesh(SPH, fur, [-L * 0.2, 0, 0], [0, 0, -0.05], [L * 0.34, B * 0.44, B * 0.4]));
  body.add(mesh(SPH, c2, [0, -B * 0.2, 0], [0, 0, 0], [L * 0.38, B * 0.26, B * 0.34]));
  if (p.hump) body.add(mesh(SPH, c1, [L * 0.12, B * 0.36, 0], [0, 0, 0], [L * 0.2, B * 0.3, B * 0.3]));
  // pernas: coxa afinando + canela + pata
  const lx = L * 0.33, lz = B * 0.27;
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
    const piv = new THREE.Group(); piv.position.set(sx * lx, H + B * 0.25, sz * lz); g.add(piv);
    const th = (p.legW || B * 0.17), lc = p.legc ? mat(p.legc) : (p.spots ? fur : c1);
    piv.add(mesh(taper(th * 1.35, th * 0.9, H * 0.55), lc, [0, -H * 0.2, 0]));
    piv.add(mesh(taper(th * 0.9, th * 0.75, H * 0.55), lc, [0, -H * 0.68, 0]));
    piv.add(mesh(SPH, p.casco ? mat('#2a2522') : c3, [th * 0.25, -H * 0.97, 0], [0, 0, 0], [th * 1.1, th * 0.45, th * 0.95]));
    if (p.legStripes) for (let j = 0; j < 3; j++) piv.add(mesh(BOX, c2, [0, -H * (0.45 + j * 0.15), 0], [0, 0, 0], [th * 2.1, H * 0.05, th * 2.1]));
    rig.legs.push({ piv, ph: (sx > 0) === (sz > 0) ? 0 : Math.PI });
  }
  // pescoço + cabeça
  const neck = new THREE.Group(); neck.position.set(L * 0.42, H + B * 0.55, 0); g.add(neck);
  const nl = p.neck || B * 0.5, nu = (p.neckUp || 0);
  neck.add(mesh(taper(B * 0.2, B * 0.3, nl * 1.15), p.spots ? fur : c1, [nl * 0.25, nl * 0.4, 0], [0, 0, -0.55 - nu]));
  const head = new THREE.Group(); head.position.set(nl * 0.55 - nu * nl * 0.3, nl * 0.85, 0); neck.add(head); rig.head = head;
  const hs = p.head, sn = p.snout || hs * 0.5;
  head.add(mesh(SPH, c1, [0, 0, 0], [0, 0, 0], [hs * 0.55, hs * 0.48, hs * 0.46]));
  head.add(mesh(SPH, p.muzzle ? mat(p.muzzle) : c1, [hs * 0.38 + sn * 0.35, -hs * 0.12, 0], [0, 0, 0], [sn * 0.62 + hs * 0.12, hs * 0.26, hs * 0.3]));
  head.add(mesh(SPH, mat('#1a1414'), [hs * 0.42 + sn * 0.92, -hs * 0.04, 0], [0, 0, 0], [hs * 0.08, hs * 0.07, hs * 0.12]));
  const jaw = new THREE.Group(); jaw.position.set(hs * 0.3, -hs * 0.27, 0); head.add(jaw); rig.jaw = jaw;
  jaw.add(mesh(SPH, p.muzzle ? mat(p.muzzle) : c2, [sn * 0.45, 0, 0], [0, 0, 0], [sn * 0.55 + hs * 0.05, hs * 0.1, hs * 0.24]));
  for (const z of [-1, 1]) {
    head.add(mesh(SPH, mat('#f6efe0'), [hs * 0.36, hs * 0.14, z * hs * 0.27], [0, 0, 0], [hs * 0.1, hs * 0.1, hs * 0.07]));
    head.add(mesh(SPH, mat('#0d0a08'), [hs * 0.42, hs * 0.14, z * hs * 0.31], [0, 0, 0], [hs * 0.055, hs * 0.065, hs * 0.04]));
    if (p.ear) head.add(mesh(CONE, c1, [-hs * 0.12, hs * 0.42, z * hs * 0.3], [z * 0.25, 0, 0], [p.ear * 0.5, p.ear, p.ear * 0.25]));
    if (p.horn) head.add(mesh(CONE, mat('#efe6cf'), [hs * 0.0, hs * 0.48, z * hs * 0.34], [z * -0.6, 0, -0.25], [hs * 0.08, p.horn, hs * 0.08]));
    if (p.tusk) head.add(mesh(CONE, mat('#fffbe8'), [hs * 0.55, -hs * 0.42, z * hs * 0.24], [0, 0, -2.3], [hs * 0.07, p.tusk, hs * 0.07]));
    if (p.fang) jaw.add(mesh(CONE, mat('#fff'), [sn * 0.75, hs * 0.13, z * hs * 0.14], [0, 0, 0], [hs * 0.035, hs * 0.13, hs * 0.035]));
  }
  if (p.rhinoHorn) { head.add(mesh(CONE, mat('#bfb6a0'), [hs * 0.42 + sn * 0.62, hs * 0.18, 0], [0, 0, -0.35], [hs * 0.15, p.rhinoHorn, hs * 0.15]));
    head.add(mesh(CONE, mat('#bfb6a0'), [hs * 0.3 + sn * 0.3, hs * 0.25, 0], [0, 0, -0.2], [hs * 0.1, p.rhinoHorn * 0.45, hs * 0.1])); }
  if (p.trunk) { let prev = head;
    for (let i = 0; i < 6; i++) { const s = new THREE.Group(); s.position.set(i ? p.trunk / 6 : hs * 0.5, i ? 0 : -hs * 0.05, 0); s.rotation.z = i ? -0.28 : -0.9; prev.add(s);
      s.add(mesh(taper(hs * 0.17 * (1 - i * 0.11), hs * 0.15 * (1 - i * 0.11), p.trunk / 6 + 0.02), c1, [p.trunk / 12, 0, 0], [0, 0, Math.PI / 2])); prev = s; rig.tail.push({ s, k: 0.4, trunk: true }); } }
  if (p.mane) { head.add(mesh(SPH, mat(p.mane), [-hs * 0.18, -hs * 0.05, 0], [0, 0, 0], [hs * 0.5, hs * 0.75, hs * 0.72]));
    neck.add(mesh(SPH, mat(p.mane), [nl * 0.2, nl * 0.35, 0], [0, 0, -0.5], [B * 0.32, nl * 0.75, B * 0.38])); }
  if (p.bigEars) for (const z of [-1, 1]) head.add(mesh(SPH, c1, [-hs * 0.12, -hs * 0.02, z * hs * 0.55], [z * 0.15, 0, 0], [hs * 0.38, hs * 0.55, hs * 0.06]));
  if (p.back) body.add(mesh(SPH, mat(p.back), [0, B * 0.27, 0], [0, 0, 0], [L * 0.46, B * 0.22, B * 0.32]));
  if (p.panda) { for (const z of [-1, 1]) head.add(mesh(SPH, mat('#1a1a1a'), [hs * 0.33, hs * 0.12, z * hs * 0.27], [0, 0, 0], [hs * 0.15, hs * 0.12, hs * 0.08]));
    body.add(mesh(SPH, mat('#1a1a1a'), [L * 0.28, B * 0.08, 0], [0, 0, 0], [L * 0.14, B * 0.46, B * 0.47])); }
  if (p['lã']) for (let i = 0; i < 16; i++) body.add(mesh(ICO0, mat('#f6f2e6'), [((i * 37) % 100 / 100 - 0.5) * L * 0.8, B * (0.12 + (i % 3) * 0.1), (i % 2 ? 1 : -1) * B * 0.22], [0, 0, 0], [B * 0.28, B * 0.28, B * 0.28]));
  if (p.carneiro) for (const z of [-1, 1]) head.add(mesh(new THREE.TorusGeometry(hs * 0.26, hs * 0.09, 5, 8, 5), mat('#c8b48a'), [-hs * 0.05, hs * 0.15, z * hs * 0.42]));
  if (p.espinhos) for (let i = 0; i < 46; i++) { const a = i * 2.399; body.add(mesh(CONE, mat(i % 3 ? '#e8e0d0' : '#2a2420'), [((i * 37) % 100 / 100 - 0.5) * L * 0.85, B * 0.25 + Math.abs(Math.sin(a)) * B * 0.1, Math.cos(a) * B * 0.28], [Math.cos(a) * 0.6, 0, -0.4], [B * 0.035, B * 0.7, B * 0.035])); }
  if (p.castor) g.add(mesh(BOX, mat('#3a2a20'), [-L * 0.72, H + B * 0.2, 0], [0, 0, -0.2], [L * 0.45, B * 0.06, B * 0.4]));
  if (p.ornitorrinco) head.add(mesh(BOX, mat('#3a3a3a'), [hs * 0.65, -hs * 0.1, 0], [0, 0, 0], [hs * 0.9, hs * 0.12, hs * 0.55]));
  // cauda
  let prev = new THREE.Group(); prev.position.set(-L * 0.48, H + B * 0.58, 0); g.add(prev);
  const n = 6, tl = (p.tail || L * 0.5) / n;
  for (let i = 0; i < n; i++) {
    const s = new THREE.Group(); s.position.x = i ? -tl : 0; s.rotation.z = i ? -0.12 : 0.75; prev.add(s);
    const rr = B * 0.06 * (1.1 - i * 0.1);
    s.add(mesh(taper(rr, rr * 0.9, tl + 0.01), i === n - 1 && p.tuft ? mat(p.tuft) : (p.stripes && i % 2 ? c3 : c1), [-tl / 2, 0, 0], [0, 0, Math.PI / 2]));
    if (i === n - 1 && p.tuft) s.add(mesh(SPH, mat(p.tuft), [-tl, 0, 0], [0, 0, 0], [rr * 2.2, rr * 2.2, rr * 2.2]));
    rig.tail.push({ s, k: 0.25 }); prev = s;
  }
  g.userData.rig = rig; g.userData.kind = 'quad'; g.userData.p = p;
  return g;
}

// Réptil comprido (crocodilo, jacaré, komodo)
export function reptile(p) {
  const g = new THREE.Group(); const rig = { legs: [], tail: [], head: null, jaw: null, body: null };
  const c1 = mat(p.c1), c2 = mat(p.c2 || p.c1), c3 = mat(p.c3 || '#2a3a1a');
  const L = p.len, B = p.body, H = p.leg;
  const body = new THREE.Group(); body.position.y = H + B * 0.35; g.add(body); rig.body = body;
  body.add(mesh(ICO, c1, [0, 0, 0], [0, 0, 0], [L * 0.32, B * 0.38, B * 0.55]));
  body.add(mesh(ICO, c2, [0, -B * 0.15, 0], [0, 0, 0], [L * 0.28, B * 0.25, B * 0.48]));
  for (let i = 0; i < 9; i++) body.add(mesh(CONE, c3, [(i / 8 - 0.5) * L * 0.55, B * 0.36, 0], [0, 0, 0], [B * 0.08, B * 0.14, B * 0.08]));
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
    const piv = new THREE.Group(); piv.position.set(sx * L * 0.2, H + B * 0.3, sz * B * 0.42); g.add(piv);
    piv.add(mesh(CYL, c1, [0, -(H + B * 0.15) * 0.5, sz * 0.12], [sz * 0.35, 0, 0], [B * 0.16, H + B * 0.3, B * 0.16]));
    piv.add(mesh(ICO0, c3, [0.06, -(H + B * 0.25), sz * 0.22], [0, 0, 0], [B * 0.18, B * 0.07, B * 0.16]));
    rig.legs.push({ piv, ph: (sx > 0) === (sz > 0) ? 0 : Math.PI, splay: true });
  }
  const head = new THREE.Group(); head.position.set(L * 0.33, H + B * 0.4, 0); g.add(head); rig.head = head;
  const hs = p.head, sn = p.snout;
  head.add(mesh(ICO, c1, [0, 0, 0], [0, 0, 0], [hs * 0.5, hs * 0.3, hs * 0.42]));
  head.add(mesh(BOX, c1, [hs * 0.3 + sn * 0.5, -hs * 0.02, 0], [0, 0, 0], [sn, hs * 0.22, hs * 0.42]));
  for (const z of [-1, 1]) {
    head.add(mesh(ICO0, mat('#e8d24a'), [hs * 0.1, hs * 0.22, z * hs * 0.2], [0, 0, 0], [hs * 0.08, hs * 0.08, hs * 0.08]));
    for (let i = 0; i < 6; i++) head.add(mesh(CONE, mat('#fff'), [hs * 0.35 + sn * (i / 6), -hs * 0.14, z * hs * 0.19], [Math.PI, 0, 0], [hs * 0.03, hs * 0.08, hs * 0.03]));
  }
  const jaw = new THREE.Group(); jaw.position.set(hs * 0.2, -hs * 0.14, 0); head.add(jaw); rig.jaw = jaw;
  jaw.add(mesh(BOX, c2, [sn * 0.55, -hs * 0.05, 0], [0, 0, 0], [sn * 1.05, hs * 0.12, hs * 0.4]));
  for (const z of [-1, 1]) for (let i = 0; i < 6; i++) jaw.add(mesh(CONE, mat('#fff'), [hs * 0.25 + sn * (i / 6), 0.0, z * hs * 0.17], [0, 0, 0], [hs * 0.03, hs * 0.08, hs * 0.03]));
  let prev = new THREE.Group(); prev.position.set(-L * 0.3, H + B * 0.35, 0); g.add(prev);
  const n = 7, tl = (p.tail || L * 0.6) / n;
  for (let i = 0; i < n; i++) {
    const s = new THREE.Group(); s.position.x = i ? -tl : 0; prev.add(s);
    s.add(mesh(ICO, c1, [-tl / 2, 0, 0], [0, 0, 0], [tl * 0.6, B * 0.3 * (1 - i / n * 0.8), B * 0.32 * (1 - i / n * 0.8)]));
    s.add(mesh(CONE, c3, [-tl / 2, B * 0.25 * (1 - i / n * 0.8), 0], [0, 0, 0], [B * 0.06, B * 0.12, B * 0.06]));
    rig.tail.push({ s, k: 0.35, side: true }); prev = s;
  }
  g.userData.rig = rig; g.userData.kind = 'rep'; g.userData.p = p;
  return g;
}


// ---------- primata (bípede/semi: gorila, macaco, orangotango, babuíno, preguiça, suricato, coala, lêmure) ----------
export function primata(p) {
  const g = new THREE.Group(); const rig = { legs: [], arms: [], tail: [], head: null, jaw: null, body: null };
  const h = p.h, c1 = mat(p.c1), c2 = mat(p.c2 || p.c1), cf = mat(p.face || p.c2);
  const body = new THREE.Group(); body.position.y = h * 0.42; g.add(body); rig.body = body;
  const lean = p.quadru ? 0.9 : (p.suricato ? 0 : 0.35);
  body.rotation.z = -lean;
  body.add(mesh(ICO, c1, [0, h * 0.18, 0], [0, 0, 0], [h * 0.2, h * 0.28, h * 0.22]));
  body.add(mesh(ICO, c2, [h * 0.08, h * 0.12, 0], [0, 0, 0], [h * 0.14, h * 0.2, h * 0.17]));
  if (p.silver) body.add(mesh(ICO, mat('#9a9aa2'), [-h * 0.05, h * 0.2, 0], [0, 0, 0], [h * 0.17, h * 0.15, h * 0.2]));
  const head = new THREE.Group(); head.position.set(h * 0.05, h * 0.5, 0); body.add(head); head.rotation.z = lean; rig.head = head;
  const hs = h * 0.13;
  head.add(mesh(ICO, c1, [0, 0, 0], [0, 0, 0], [hs, hs, hs]));
  head.add(mesh(ICO, cf, [hs * 0.55, -hs * 0.15, 0], [0, 0, 0], [hs * 0.55, hs * 0.65, hs * 0.75]));
  if (p.mandril) head.add(mesh(BOX, mat('#d83a3a'), [hs * 0.95, -hs * 0.1, 0], [0, 0, 0], [hs * 0.3, hs * 0.5, hs * 0.2]));
  for (const z of [-1, 1]) {
    head.add(mesh(ICO0, mat('#fff'), [hs * 0.85, hs * 0.12, z * hs * 0.32], [0, 0, 0], [hs * 0.14, hs * 0.14, hs * 0.1]));
    head.add(mesh(ICO0, mat('#000'), [hs * 0.95, hs * 0.12, z * hs * 0.33], [0, 0, 0], [hs * 0.07, hs * 0.08, hs * 0.06]));
    head.add(mesh(ICO0, p.coala ? mat('#d8d6d0') : c1, [0, hs * (p.coala ? 0.6 : 0.2), z * hs * (p.coala ? 0.9 : 1.0)], [0, 0, 0], [hs * (p.coala ? 0.45 : 0.25), hs * (p.coala ? 0.45 : 0.3), hs * 0.12]));
  }
  if (p.coala) head.add(mesh(ICO0, mat('#2a2a2a'), [hs * 1.05, -hs * 0.05, 0], [0, 0, 0], [hs * 0.22, hs * 0.3, hs * 0.2]));
  const jaw = new THREE.Group(); jaw.position.set(hs * 0.7, -hs * 0.45, 0); head.add(jaw); rig.jaw = jaw;
  jaw.add(mesh(BOX, cf, [hs * 0.15, 0, 0], [0, 0, 0], [hs * 0.45, hs * 0.18, hs * 0.6]));
  const armL = (p.quadru || p.lento) ? h * 0.5 : h * 0.55;
  for (const z of [-1, 1]) {
    const sh = new THREE.Group(); sh.position.set(h * 0.05, h * 0.38, z * h * 0.2); body.add(sh);
    sh.add(mesh(CYL, c1, [0, -armL * 0.5, 0], [0, 0, 0], [h * 0.06, armL, h * 0.06]));
    sh.add(mesh(ICO0, cf, [0, -armL, 0], [0, 0, 0], [h * 0.07, h * 0.05, h * 0.07]));
    sh.rotation.z = lean * 0.8; rig.arms.push({ piv: sh, ph: z > 0 ? 0 : Math.PI });
    const hip = new THREE.Group(); hip.position.set(0, h * 0.42, z * h * 0.11); g.add(hip);
    hip.add(mesh(CYL, c1, [0, -h * 0.2, 0], [0, 0, 0], [h * 0.07, h * 0.42, h * 0.07]));
    hip.add(mesh(ICO0, cf, [h * 0.05, -h * 0.42, 0], [0, 0, 0], [h * 0.09, h * 0.035, h * 0.06]));
    rig.legs.push({ piv: hip, ph: z > 0 ? Math.PI : 0 });
  }
  if (p.cauda_listrada || p.quadru || p.suricato) { let prev = new THREE.Group(); prev.position.set(-h * 0.15, h * 0.42, 0); g.add(prev);
    for (let i = 0; i < 6; i++) { const s = new THREE.Group(); s.position.x = i ? -h * 0.09 : 0; s.rotation.z = i ? 0.12 : 0.4; prev.add(s);
      s.add(mesh(CYL, p.cauda_listrada && i % 2 ? mat('#1a1a1a') : c1, [-h * 0.045, 0, 0], [0, 0, Math.PI / 2], [h * 0.035, h * 0.09, h * 0.035])); rig.tail.push({ s, k: 0.3 }); prev = s; } }
  g.userData.rig = rig; g.userData.kind = 'pri'; g.userData.p = p; return g;
}
export function humano(p) { const g = primata({ h: p.h, c1: p.c1, c2: p.c1, face: p.c2 }); g.userData.rig.body.rotation.z = 0; g.userData.rig.head.rotation.z = 0;
  g.userData.rig.head.add(mesh(ICO, mat('#3a2418'), [-0.02, 0.12, 0], [0, 0, 0], [0.22, 0.12, 0.24])); return g; }

// ---------- ave ----------
export function ave(p) {
  const g = new THREE.Group(); const rig = { legs: [], arms: [], tail: [], head: null, jaw: null, body: null };
  const h = p.h, c1 = mat(p.c1), c2 = mat(p.c2), cb = mat(p.bico);
  const legH = p.pinguim ? h * 0.12 : h * 0.42;
  const body = new THREE.Group(); body.position.y = legH + h * 0.18; g.add(body); rig.body = body;
  if (p.pinguim) { body.add(mesh(ICO, c1, [0, h * 0.2, 0], [0, 0, 0], [h * 0.25, h * 0.42, h * 0.25])); body.add(mesh(ICO, c2, [h * 0.08, h * 0.15, 0], [0, 0, 0], [h * 0.19, h * 0.34, h * 0.21])); }
  else body.add(mesh(ICO, c1, [0, 0, 0], [0, 0, 0], [h * 0.3, h * 0.2, h * 0.2]));
  if (p.coruja) body.add(mesh(ICO, c2, [h * 0.08, 0, 0], [0, 0, 0], [h * 0.22, h * 0.22, h * 0.18]));
  const neck = new THREE.Group(); neck.position.set(h * 0.2, h * (p.pinguim ? 0.55 : 0.08), 0); body.add(neck);
  const nl = h * p.pesc; neck.add(mesh(CYL, p.cabeca ? mat(p.cabeca) : (p.avestruzPesc || c1), [0, nl / 2, 0], [0, 0, -0.15], [h * 0.045, nl, h * 0.045]));
  const head = new THREE.Group(); head.position.set(nl * 0.1, nl, 0); neck.add(head); rig.head = head;
  const hs = h * (p.coruja ? 0.17 : 0.09);
  head.add(mesh(ICO, p.cabeca ? mat(p.cabeca) : (p.coruja ? c1 : c1), [0, 0, 0], [0, 0, 0], [hs, hs, hs]));
  head.add(mesh(CONE, cb, [hs * 1.2, -hs * 0.1, 0], [0, 0, -Math.PI / 2], [hs * 0.35, hs * (p.aguia ? 1 : 1.2), hs * 0.35]));
  const jaw = new THREE.Group(); jaw.position.set(hs * 0.8, -hs * 0.25, 0); head.add(jaw); rig.jaw = jaw;
  jaw.add(mesh(CONE, cb, [hs * 0.3, 0, 0], [0, 0, -Math.PI / 2], [hs * 0.2, hs * 0.7, hs * 0.2]));
  for (const z of [-1, 1]) {
    head.add(mesh(ICO0, mat(p.coruja ? '#f2c23a' : '#fff'), [hs * 0.55, hs * 0.25, z * hs * 0.5], [0, 0, 0], [hs * (p.coruja ? 0.35 : 0.2), hs * (p.coruja ? 0.35 : 0.2), hs * 0.12]));
    head.add(mesh(ICO0, mat('#000'), [hs * 0.65, hs * 0.25, z * hs * 0.55], [0, 0, 0], [hs * 0.1, hs * 0.12, hs * 0.08]));
    const w = new THREE.Group(); w.position.set(0, h * 0.05, z * h * 0.18); body.add(w);
    w.add(mesh(BOX, c1, [-h * p.asa * 0.25, 0, z * h * p.asa * 0.25], [0, 0, 0], [h * p.asa * 0.6, h * 0.03, h * p.asa * 0.5]));
    w.rotation.x = z * 0.15; rig.arms.push({ piv: w, ph: 0, asa: z });
    const lg = new THREE.Group(); lg.position.set(0, legH, z * h * 0.07); g.add(lg);
    lg.add(mesh(CYL, mat(p.pinguim ? '#f2a23a' : '#d8a878'), [0, -legH / 2, 0], [0, 0, 0], [h * 0.025, legH, h * 0.025]));
    lg.add(mesh(BOX, mat(p.pinguim ? '#f2a23a' : '#c89868'), [h * 0.05, -legH, 0], [0, 0, 0], [h * 0.14, h * 0.02, h * 0.08]));
    rig.legs.push({ piv: lg, ph: z > 0 ? 0 : Math.PI });
  }
  if (p.crista) head.add(mesh(BOX, mat(p.bico === '#2a6ad8' ? '#3a2a6a' : '#e0302a'), [0, hs * 0.9, 0], [0, 0, 0], [hs * 0.8, hs * 0.6, hs * 0.15]));
  if (p.cauda) { const t = mesh(CONE, mat(p.cauda), [-h * 0.35, h * 0.08, 0], [0, 0, Math.PI / 2 + 0.3], [h * 0.15, h * 0.3, h * 0.2]); body.add(t); }
  g.userData.rig = rig; g.userData.kind = 'ave'; g.userData.p = p; return g;
}

// ---------- cobra ----------
export function cobra(p) {
  const g = new THREE.Group(); const rig = { legs: [], tail: [], head: null, jaw: null, body: null, seg: [] };
  const n = 22, L = p.len, r = p.r, c1 = mat(p.c1), c2 = mat(p.c2), c3 = mat(p.c3 || p.c1);
  for (let i = 0; i < n; i++) { const s = mesh(ICO, i % 3 === 0 && p.c3 ? c3 : c1, [0, r, 0], [0, 0, 0], [L / n * 0.8, r * (1 - Math.pow(i / n, 3) * 0.7), r * (1 - Math.pow(i / n, 3) * 0.7)]); g.add(s); rig.seg.push(s); }
  const head = new THREE.Group(); g.add(head); rig.head = head;
  head.add(mesh(ICO, c1, [r * 0.6, 0, 0], [0, 0, 0], [r * 2.0, r * 0.9, r * 1.3]));
  if (p.capelo) head.add(mesh(ICO0, c2, [-r * 0.6, r * 0.5, 0], [0, 0, 0], [r * 0.7, r * 2.2, r * 2.4]));
  for (const z of [-1, 1]) { head.add(mesh(ICO0, mat('#e8d020'), [r * 1.3, r * 0.45, z * r * 0.6], [0, 0, 0], [r * 0.3, r * 0.3, r * 0.2])); head.add(mesh(ICO0, mat('#000'), [r * 1.45, r * 0.45, z * r * 0.66], [0, 0, 0], [r * 0.12, r * 0.2, r * 0.08])); }
  const jaw = new THREE.Group(); jaw.position.set(r * 0.5, -r * 0.4, 0); head.add(jaw); rig.jaw = jaw;
  jaw.add(mesh(BOX, c2, [r * 0.9, 0, 0], [0, 0, 0], [r * 1.8, r * 0.3, r * 1.1]));
  for (const z of [-1, 1]) head.add(mesh(CONE, mat('#fff'), [r * 1.9, -r * 0.5, z * r * 0.4], [Math.PI, 0, 0], [r * 0.12, r * 0.45, r * 0.12]));
  g.userData.rig = rig; g.userData.kind = 'cobra'; g.userData.p = p; g.userData.L = L;
  poseCobra(g, 0, 0); return g;
}
// pose da cobra: corpo em S (ondulando com t), cabeça erguida (ataque = 0..1 levanta e dá o bote)
export function poseCobra(g, t, bote = 0) {
  const r = g.userData.rig, L = g.userData.L, n = r.seg.length, dl = L / n * 0.75, rr = g.userData.p.r;
  let x = 0, z = 0, a = 0; const pts = [];
  for (let i = 0; i < n; i++) { a = Math.sin(t * 3 - i * 0.55) * 0.55 * (1 - bote * 0.6); x -= Math.cos(a) * dl; z += Math.sin(a) * dl; pts.push([x, z]); }
  const ox = -pts[0][0] * 0.0;
  for (let i = 0; i < n; i++) { const s = r.seg[i]; s.position.set(pts[i][0] + dl, rr * (i < 4 ? 1 + (4 - i) * 0.9 * (0.4 + bote) : 1), pts[i][1]); }
  r.head.position.set(dl * 1.2 + bote * L * 0.18, rr * (1 + 4.2 * (0.4 + bote)), 0); r.head.rotation.z = -0.25 + bote * 0.2;
  if (r.jaw) r.jaw.rotation.z = -bote * 0.9;
}

// ---------- inseto / aracnídeo (barata, escorpião, tarântula, formiga, besouro) ----------
export function inseto(p) {
  const g = new THREE.Group(); const rig = { legs: [], tail: [], head: null, jaw: null, body: null };
  const L = p.len, c1 = mat(p.c1), c2 = mat(p.c2);
  const body = new THREE.Group(); body.position.y = L * 0.22; g.add(body); rig.body = body;
  if (p.formiga) { body.add(mesh(ICO, c1, [-L * 0.3, L * 0.03, 0], [0, 0, 0], [L * 0.25, L * 0.17, L * 0.17])); body.add(mesh(ICO, c1, [0, 0, 0], [0, 0, 0], [L * 0.14, L * 0.1, L * 0.1])); }
  else if (p.aranha) { body.add(mesh(ICO, c1, [-L * 0.2, L * 0.05, 0], [0, 0, 0], [L * 0.3, L * 0.22, L * 0.26])); body.add(mesh(ICO, c2, [L * 0.12, 0, 0], [0, 0, 0], [L * 0.18, L * 0.12, L * 0.17])); }
  else { body.add(mesh(ICO, c1, [0, 0, 0], [0, 0, 0], [L * 0.45, L * 0.1, L * 0.27])); body.add(mesh(ICO, c2, [L * 0.05, L * 0.04, 0], [0, 0, 0], [L * 0.38, L * 0.08, L * 0.24])); }
  if (p.besouro) body.add(mesh(CONE, c1, [L * 0.45, L * 0.15, 0], [0, 0, -0.6], [L * 0.05, L * 0.35, L * 0.05]));
  const head = new THREE.Group(); head.position.set(L * (p.aranha ? 0.28 : 0.42), 0, 0); body.add(head); rig.head = head;
  head.add(mesh(ICO, c1, [0, 0, 0], [0, 0, 0], [L * 0.1, L * 0.08, L * 0.1]));
  for (const z of [-1, 1]) head.add(mesh(ICO0, mat('#111'), [L * 0.06, L * 0.04, z * L * 0.06], [0, 0, 0], [L * 0.03, L * 0.03, L * 0.03]));
  const jaw = new THREE.Group(); jaw.position.set(L * 0.1, -L * 0.03, 0); head.add(jaw); rig.jaw = jaw;
  for (const z of [-1, 1]) jaw.add(mesh(CONE, mat('#2a1a10'), [L * 0.04, 0, z * L * 0.03], [0, 0, -Math.PI / 2], [L * 0.015, L * 0.08, L * 0.015]));
  if (p.antena) for (const z of [-1, 1]) { const an = new THREE.Group(); an.position.set(L * 0.05, L * 0.05, z * L * 0.04); head.add(an); an.rotation.set(z * 0.5, 0, -0.9);
    an.add(mesh(CYL, c1, [0, L * 0.4, 0], [0, 0, 0], [L * 0.006, L * 0.8, L * 0.006])); rig.tail.push({ s: an, k: 0.2, antena: true }); }
  const nl = p.aranha ? 4 : 3;
  for (let i = 0; i < nl; i++) for (const z of [-1, 1]) {
    const piv = new THREE.Group(); piv.position.set(L * (0.2 - i * 0.18) + (p.aranha ? 0.05 : 0), 0, z * L * 0.14); body.add(piv);
    piv.add(mesh(CYL, c1, [0, 0, z * L * 0.18], [z * 1.1, 0, 0], [L * 0.02, L * (p.aranha ? 0.5 : 0.4), L * 0.02]));
    piv.add(mesh(CYL, c1, [0, -L * 0.12, z * L * 0.38], [z * -0.4, 0, 0], [L * 0.016, L * 0.32, L * 0.016]));
    rig.legs.push({ piv, ph: (i + (z > 0 ? 1 : 0)) % 2 ? Math.PI : 0, bug: z });
  }
  if (p.escorpiao) { let prev = new THREE.Group(); prev.position.set(-L * 0.4, 0, 0); body.add(prev);
    for (let i = 0; i < 6; i++) { const s = new THREE.Group(); s.position.x = i ? -L * 0.12 : 0; s.rotation.z = i ? -0.5 : -0.3; prev.add(s);
      s.add(mesh(ICO, i === 5 ? mat('#c84a1a') : c1, [-L * 0.06, 0, 0], [0, 0, 0], [L * 0.07, L * 0.05, L * 0.05])); rig.tail.push({ s, k: 0.2, escorpiao: true }); prev = s; }
    for (const z of [-1, 1]) { const pz = new THREE.Group(); pz.position.set(L * 0.5, 0, z * L * 0.12); body.add(pz);
      pz.add(mesh(ICO0, c2, [L * 0.15, 0, z * L * 0.05], [0, 0, 0], [L * 0.12, L * 0.05, L * 0.07])); rig.legs.push({ piv: pz, ph: 0, pinca: z }); } }
  g.userData.rig = rig; g.userData.kind = 'inseto'; g.userData.p = p; return g;
}

// ---------- tartaruga / tatu ----------
export function tartaruga(p) {
  const g = new THREE.Group(); const rig = { legs: [], tail: [], head: null, jaw: null, body: null };
  const L = p.len, c1 = mat(p.c1), c2 = mat(p.c2);
  const body = new THREE.Group(); body.position.y = L * 0.18; g.add(body); rig.body = body;
  body.add(mesh(ICO, c1, [0, L * 0.12, 0], [0, 0, 0], [L * 0.5, L * (p.tatu ? 0.3 : 0.35), L * 0.42]));
  if (p.tatu) for (let i = 0; i < 6; i++) body.add(mesh(BOX, c2, [(i / 5 - 0.5) * L * 0.6, L * 0.25, 0], [0, 0, 0], [L * 0.04, L * 0.35, L * 0.85]));
  else for (let i = 0; i < 7; i++) body.add(mesh(ICO0, p.jabuti ? c2 : mat('#3a3a2a'), [Math.cos(i) * L * 0.25 * (i ? 1 : 0), L * 0.4, Math.sin(i) * L * 0.2 * (i ? 1 : 0)], [0, 0, 0], [L * 0.12, L * 0.06, L * 0.12]));
  const head = new THREE.Group(); head.position.set(L * 0.52, L * 0.05, 0); body.add(head); rig.head = head;
  head.add(mesh(ICO, c2, [L * 0.08, 0, 0], [0, 0, 0], [L * 0.14, L * 0.1, L * 0.1]));
  if (p.tatu) head.add(mesh(CONE, c2, [L * 0.25, -L * 0.02, 0], [0, 0, -Math.PI / 2], [L * 0.05, L * 0.22, L * 0.05]));
  for (const z of [-1, 1]) head.add(mesh(ICO0, mat('#000'), [L * 0.16, L * 0.04, z * L * 0.07], [0, 0, 0], [L * 0.025, L * 0.025, L * 0.02]));
  const jaw = new THREE.Group(); jaw.position.set(L * 0.12, -L * 0.04, 0); head.add(jaw); rig.jaw = jaw;
  jaw.add(mesh(BOX, c2, [L * 0.04, 0, 0], [0, 0, 0], [L * 0.1, L * 0.03, L * 0.12]));
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) { const piv = new THREE.Group(); piv.position.set(sx * L * 0.3, L * 0.05, sz * L * 0.3); g.add(piv);
    piv.add(mesh(CYL, c2, [0, -L * 0.06, 0], [0, 0, 0], [L * 0.08, L * 0.2, L * 0.08])); rig.legs.push({ piv, ph: (sx > 0) === (sz > 0) ? 0 : Math.PI }); }
  g.userData.rig = rig; g.userData.kind = 'tart'; g.userData.p = p; return g;
}

// ---------- foca / morsa / leão-marinho ----------
export function foca(p) {
  const g = new THREE.Group(); const rig = { legs: [], tail: [], head: null, jaw: null, body: null };
  const L = p.len, c1 = mat(p.c1), c2 = mat(p.c2);
  const body = new THREE.Group(); body.position.y = L * 0.14; g.add(body); rig.body = body;
  body.add(mesh(ICO, c1, [0, L * 0.06, 0], [0, 0, 0.25], [L * 0.45, L * 0.17, L * 0.2]));
  body.add(mesh(ICO, c1, [-L * 0.38, -L * 0.04, 0], [0, 0, 0], [L * 0.2, L * 0.08, L * 0.12]));
  const head = new THREE.Group(); head.position.set(L * 0.38, L * 0.22, 0); body.add(head); rig.head = head;
  head.add(mesh(ICO, c1, [0, 0, 0], [0, 0, 0], [L * 0.1, L * 0.09, L * 0.1]));
  head.add(mesh(ICO, c2, [L * 0.08, -L * 0.02, 0], [0, 0, 0], [L * 0.06, L * 0.05, L * 0.08]));
  if (p.nariz) head.add(mesh(ICO, c1, [L * 0.1, L * 0.02, 0], [0, 0, 0], [L * 0.07, L * 0.06, L * 0.06]));
  for (const z of [-1, 1]) { head.add(mesh(ICO0, mat('#000'), [L * 0.07, L * 0.04, z * L * 0.06], [0, 0, 0], [L * 0.02, L * 0.02, L * 0.015]));
    if (p.tusk) head.add(mesh(CONE, mat('#fffbe8'), [L * 0.09, -L * 0.04 - p.tusk / 2, z * L * 0.03], [Math.PI, 0, 0], [L * 0.012, p.tusk, L * 0.012]));
    const fl = new THREE.Group(); fl.position.set(L * 0.2, -L * 0.06, z * L * 0.14); body.add(fl);
    fl.add(mesh(BOX, c1, [0, -L * 0.03, z * L * 0.06], [z * 0.4, 0, 0], [L * 0.12, L * 0.02, L * 0.15])); rig.legs.push({ piv: fl, ph: z > 0 ? 0 : Math.PI }); }
  const jaw = new THREE.Group(); jaw.position.set(L * 0.06, -L * 0.05, 0); head.add(jaw); rig.jaw = jaw;
  jaw.add(mesh(BOX, c2, [L * 0.04, 0, 0], [0, 0, 0], [L * 0.07, L * 0.02, L * 0.06]));
  g.userData.rig = rig; g.userData.kind = 'foca'; g.userData.p = p; return g;
}

// ---------- canguru ----------
export function canguru(p) {
  const g = primata({ h: p.h, c1: p.c1, c2: p.c2, face: p.c2 }); const r = g.userData.rig; r.body.rotation.z = -0.25;
  r.head.add(mesh(BOX, mat(p.c1), [0.16, -0.02, 0], [0, 0, 0], [0.18, 0.12, 0.14]));
  for (const z of [-1, 1]) r.head.add(mesh(CONE, mat(p.c1), [-0.02, 0.2, z * 0.08], [0, 0, 0], [0.05, 0.2, 0.03]));
  let prev = new THREE.Group(); prev.position.set(-0.2, p.h * 0.32, 0); g.add(prev);
  for (let i = 0; i < 5; i++) { const s = new THREE.Group(); s.position.x = i ? -0.17 : 0; s.rotation.z = i ? 0.1 : 0.5; prev.add(s);
    s.add(mesh(CYL, mat(p.c1), [-0.085, 0, 0], [0, 0, Math.PI / 2], [0.09 * (1 - i * 0.15), 0.17, 0.09 * (1 - i * 0.15)])); r.tail.push({ s, k: 0.15 }); prev = s; }
  g.userData.kind = 'cang'; return g;
}

const MOLDE = { quad: quadruped, reptil: reptile, primata, humano, ave, cobra, inseto, tartaruga, foca, canguru };
export function build(e) { const g = MOLDE[e.m](e.v); g.userData.e = e; return g; }

export const ESP = {
  leao: () => quadruped({ len: 2.0, h: 1, leg: 0.8, body: 0.95, legW: 0.2, head: 0.55, snout: 0.28, ear: 0.12, tail: 1.0, c1: '#c9973f', c2: '#e0b96a', mane: '#6b3f17', tuft: '#4a2a0f', neck: 0.4, fang: true }),
  crocodilo: () => reptile({ len: 2.6, leg: 0.28, body: 0.55, head: 0.5, snout: 0.75, tail: 2.2, c1: '#5c6b3a', c2: '#a8a67a', c3: '#3a4524' }),
};
