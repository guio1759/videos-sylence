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

// Quadrúpede genérico (felinos, cães, cavalos, ursos, bois, elefantes...)
// p: {len, h, leg, body, neck, head, snout, ear, tail, c1, c2, c3, mane, horn, tusk, trunk, spots, stripes}
export function quadruped(p) {
  const g = new THREE.Group(); const rig = { legs: [], tail: [], head: null, jaw: null, body: null };
  const c1 = mat(p.c1), c2 = mat(p.c2 || p.c1), c3 = mat(p.c3 || '#222');
  const L = p.len, B = p.body, H = p.leg;
  const body = new THREE.Group(); body.position.y = H + B * 0.5; g.add(body); rig.body = body;
  body.add(mesh(ICO, c1, [0, 0, 0], [0, 0, 0], [L * 0.55, B * 0.55, B * 0.5]));
  body.add(mesh(ICO, c2, [0, -B * 0.18, 0], [0, 0, 0], [L * 0.45, B * 0.38, B * 0.42]));
  if (p.hump) body.add(mesh(ICO, c1, [0, B * 0.45, 0], [0, 0, 0], [L * 0.2, B * 0.35, B * 0.3]));
  // manchas / listras
  if (p.spots) for (let i = 0; i < p.spots; i++) {
    const a = i * 2.399, x = (((i * 37) % 100) / 100 - 0.5) * L * 0.9, y = Math.sin(a) * B * 0.25 + B * 0.1;
    const s = mesh(ICO0, c3, [x, y, (i % 2 ? 1 : -1) * B * 0.46], [0, 0, 0], [B * 0.09, B * 0.09, B * 0.05]); body.add(s);
  }
  if (p.stripes) for (let i = 0; i < p.stripes; i++) {
    const x = (i / (p.stripes - 1) - 0.5) * L * 0.85;
    body.add(mesh(BOX, c3, [x, B * 0.12, 0], [0, 0, 0.25], [L * 0.035, B * 0.75, B * 1.02]));
  }
  // pernas (pivô no ombro)
  const lx = L * 0.36, lz = B * 0.3;
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
    const piv = new THREE.Group(); piv.position.set(sx * lx, H + B * 0.25, sz * lz); g.add(piv);
    const th = (p.legW || B * 0.17);
    piv.add(mesh(ICO, c1, [0, -H * 0.12, 0], [0, 0, 0], [th * 1.6, H * 0.38, th * 1.4]));
    piv.add(mesh(CYL, c1, [0, -H * 0.5, 0], [0, 0, 0], [th, H * 0.9, th]));
    piv.add(mesh(ICO0, c3, [0.03, -H * 0.95, 0], [0, 0, 0], [th * 1.05, th * 0.5, th * 1.05]));
    rig.legs.push({ piv, ph: (sx > 0) === (sz > 0) ? 0 : Math.PI });
  }
  // pescoço + cabeça
  const neck = new THREE.Group(); neck.position.set(L * 0.48, H + B * 0.65, 0); g.add(neck);
  const nl = p.neck || B * 0.5;
  neck.add(mesh(CYL, c1, [nl * 0.25, nl * 0.4, 0], [0, 0, -0.55 - (p.neckUp || 0)], [B * 0.24, nl, B * 0.24]));
  const head = new THREE.Group(); head.position.set(nl * 0.55, nl * 0.85, 0); neck.add(head); rig.head = head;
  const hs = p.head;
  head.add(mesh(ICO, c1, [0, 0, 0], [0, 0, 0], [hs * 0.6, hs * 0.5, hs * 0.48]));
  const sn = p.snout || hs * 0.5;
  head.add(mesh(BOX, c2, [hs * 0.45 + sn * 0.3, -hs * 0.12, 0], [0, 0, 0], [sn, hs * 0.42, hs * 0.5]));
  head.add(mesh(ICO0, mat('#111'), [hs * 0.45 + sn * 0.78, -hs * 0.02, 0], [0, 0, 0], [hs * 0.08, hs * 0.08, hs * 0.12]));
  const jaw = new THREE.Group(); jaw.position.set(hs * 0.3, -hs * 0.3, 0); head.add(jaw); rig.jaw = jaw;
  jaw.add(mesh(BOX, c2, [sn * 0.45, 0, 0], [0, 0, 0], [sn * 0.9, hs * 0.14, hs * 0.42]));
  for (const z of [-1, 1]) {
    head.add(mesh(ICO0, mat('#fff'), [hs * 0.3, hs * 0.15, z * hs * 0.3], [0, 0, 0], [hs * 0.1, hs * 0.1, hs * 0.06]));
    head.add(mesh(ICO0, mat('#000'), [hs * 0.37, hs * 0.15, z * hs * 0.33], [0, 0, 0], [hs * 0.05, hs * 0.06, hs * 0.04]));
    if (p.ear) head.add(mesh(CONE, c1, [-hs * 0.1, hs * 0.45, z * hs * 0.3], [z * 0.3, 0, 0], [p.ear * 0.5, p.ear, p.ear * 0.3]));
    if (p.horn) head.add(mesh(CONE, mat('#eee8d5'), [hs * 0.05, hs * 0.5, z * hs * 0.32], [z * -0.5, 0, -0.3], [hs * 0.08, p.horn, hs * 0.08]));
    if (p.tusk) head.add(mesh(CONE, mat('#fffbe8'), [hs * 0.6, -hs * 0.45, z * hs * 0.25], [0, 0, -2.2], [hs * 0.07, p.tusk, hs * 0.07]));
    if (p.fang) jaw.add(mesh(CONE, mat('#fff'), [sn * 0.8, hs * 0.14, z * hs * 0.15], [0, 0, 0], [hs * 0.04, hs * 0.14, hs * 0.04]));
  }
  if (p.rhinoHorn) head.add(mesh(CONE, mat('#bfb6a0'), [hs * 0.45 + sn * 0.6, hs * 0.25, 0], [0, 0, -0.35], [hs * 0.14, p.rhinoHorn, hs * 0.14]));
  if (p.trunk) {
    let prev = head;
    for (let i = 0; i < 5; i++) { const s = new THREE.Group(); s.position.set(i ? p.trunk / 5 : hs * 0.55, i ? 0 : -hs * 0.1, 0); s.rotation.z = -0.35; prev.add(s);
      s.add(mesh(CYL, c1, [p.trunk / 10, 0, 0], [0, 0, Math.PI / 2], [hs * 0.16 * (1 - i * 0.12), p.trunk / 5, hs * 0.16 * (1 - i * 0.12)])); prev = s; rig.tail.push({ s, k: 0.5, trunk: true }); }
  }
  if (p.mane) head.add(mesh(ICO, mat(p.mane), [-hs * 0.15, 0, 0], [0, 0, 0], [hs * 0.55, hs * 0.8, hs * 0.8]));
  if (p.bigEars) for (const z of [-1, 1]) head.add(mesh(ICO0, c1, [-hs * 0.1, 0, z * hs * 0.6], [0, 0, 0], [hs * 0.35, hs * 0.6, hs * 0.08]));
  // cauda
  let prev = new THREE.Group(); prev.position.set(-L * 0.5, H + B * 0.6, 0); g.add(prev);
  const n = 5, tl = (p.tail || L * 0.5) / n;
  for (let i = 0; i < n; i++) {
    const s = new THREE.Group(); s.position.x = i ? -tl : 0; s.rotation.z = i ? -0.18 : 0.6; prev.add(s);
    s.add(mesh(CYL, i === n - 1 && p.tuft ? mat(p.tuft) : c1, [-tl / 2, 0, 0], [0, 0, Math.PI / 2], [B * 0.07 * (1.2 - i * 0.12), tl, B * 0.07 * (1.2 - i * 0.12)]));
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

export const ESP = {
  leao: () => quadruped({ len: 2.0, h: 1, leg: 0.8, body: 0.95, legW: 0.2, head: 0.55, snout: 0.28, ear: 0.12, tail: 1.0, c1: '#c9973f', c2: '#e0b96a', mane: '#6b3f17', tuft: '#4a2a0f', neck: 0.4, fang: true }),
  crocodilo: () => reptile({ len: 2.6, leg: 0.28, body: 0.55, head: 0.5, snout: 0.75, tail: 2.2, c1: '#5c6b3a', c2: '#a8a67a', c3: '#3a4524' }),
};
