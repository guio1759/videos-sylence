// PEÇAS — criaturas e cenários 3D montados com milhares de pecinhas (InstancedMesh). Tudo determinístico: renderAt(t) em qualquer ordem.
import * as T from 'three';
export const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);
export const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), ss = (a, b, x) => { const u = cl((x - a) / (b - a)); return u * u * (3 - 2 * u); }, mix = (a, b, u) => a + (b - a) * u, fr = x => x - Math.floor(x);
export const kf = (t, k) => { if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t <= k[i][0]) return mix(k[i - 1][1], k[i][1], ss(k[i - 1][0], k[i][0], t)); return k[k.length - 1][1]; };
export const U = { t: { value: 0 }, monta: { value: 1 }, vento: { value: 1 }, brasa: { value: 0 }, mundo: { value: 1 }, letra: { value: 1 }, some: { value: 1 }, um: { value: 1 }, onda: { value: new T.Vector4(0, 0, -9, 0) } };
// ---- lasca de pelo: folha grossa com quina (facetada)
export function lasca() {
  const p = [[-.5, 0, -.12], [.5, 0, -.12], [.62, .45, 0], [.30, .85, .02], [0, 1, 0], [-.30, .85, .02], [-.62, .45, 0]], f = [], z = .16, c = [0, .42, z], b = [0, .42, -z * .6];
  for (let i = 0; i < 7; i++) { const a = p[i], d = p[(i + 1) % 7]; f.push(...a, ...d, ...c, ...d, ...a, ...b); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(f, 3)); g.computeVertexNormals(); return g;
}
export const caixa = (b = .06) => { const g = new T.BoxGeometry(1, 1, 1); return g; };
export function chama() { const g = new T.OctahedronGeometry(1, 0); g.scale(.42, 1, .42); g.computeVertexNormals(); return g; }
// material com: montagem (peças voando até o lugar), pelo balançando, brilho por peça
export function matPecas(o = {}) {
  const m = o.metal ? new T.MeshStandardMaterial({ roughness: o.rough ?? .5, metalness: o.metal, flatShading: true, side: T.DoubleSide }) : new T.MeshLambertMaterial({ flatShading: true, side: T.DoubleSide });
  const inj = (s, dep) => {
    s.uniforms.uT = U.t; s.uniforms.uM = o.mundo ? U.mundo : o.letra ? U.letra : o.mula ? U.monta : U.um; s.uniforms.uS = o.mula ? U.some : U.um; s.uniforms.uO = U.onda; s.uniforms.uW = U.vento; s.uniforms.uBr = U.brasa;
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
attribute vec4 aR; attribute float aG; uniform float uT, uM, uW; uniform vec4 uO; uniform float uS; varying float vG;
vec3 rotv(vec3 v, vec3 k, float a){ return v*cos(a)+cross(k,v)*sin(a)+k*dot(k,v)*(1.-cos(a)); }`)
      .replace('#include <begin_vertex>', `vec3 transformed = vec3(position); vG = aG;
float wv = ${(o.balanca ?? 0).toFixed(3)} * uW * position.y; transformed.z += wv*(sin(uT*9.+aR.w*40.)+.5*sin(uT*17.+aR.x*60.)); transformed.x += wv*.5*sin(uT*11.+aR.y*50.);
float q = clamp((uM*1.6 - aR.w*.6), 0., 1.); q = q*q*(3.-2.*q); transformed *= mix(.35, 1., q)*uS;`)
      .replace('#include <project_vertex>', `vec4 mvPosition = vec4(transformed, 1.0);
#ifdef USE_INSTANCING
 mvPosition = instanceMatrix * mvPosition;
#endif
if (q < 1.) { vec3 c = (instanceMatrix*vec4(0.,0.,0.,1.)).xyz; vec3 l = mvPosition.xyz - c; l = rotv(l, normalize(aR.xyz-.5), (1.-q)*9.); float e = 1.-q; vec3 off = (aR.xyz-.5)*vec3(5.,4.,5.)*e*(1.+e); off += vec3(sin(uT*3.+aR.w*20.), 0., cos(uT*3.+aR.w*20.))*e*1.2; mvPosition.xyz = c + l + off; }
${o.chao ? `{ vec2 ic = (instanceMatrix*vec4(0.,0.,0.,1.)).xz; float d = distance(ic, uO.xy), k = exp(-pow((d-uO.z)/.55, 2.))*uO.w*(.55+.9*aR.w); vec3 c3 = (instanceMatrix*vec4(0.,0.,0.,1.)).xyz; vec3 l3 = mvPosition.xyz - c3; l3 = rotv(l3, normalize(aR.xyz-.5), k*1.6); mvPosition.xyz = c3 + l3 + vec3(0., k*.75, 0.); }` : ''}
mvPosition = modelViewMatrix * mvPosition; gl_Position = projectionMatrix * mvPosition;`);
    if (!dep) { s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vG; uniform float uBr;').replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
 totalEmissiveRadiance += vec3(1.0,.26,.03)*vG*(.95+uBr*.6) + vec3(1.,.7,.25)*max(0.,vG-.6)*2.2;`); }
  };
  m.onBeforeCompile = s => inj(s, false); m.customProgramCacheKey = () => 'p' + (o.balanca ?? 0) + !!o.chao;
  const d = new T.MeshDepthMaterial({ depthPacking: T.RGBADepthPacking, side: T.DoubleSide }); d.onBeforeCompile = s => inj(s, true); d.customProgramCacheKey = () => 'd' + (o.balanca ?? 0) + !!o.chao; m.userData.dep = d; return m;
}
// lista de peças -> malha
export class Lote {
  constructor(geo, mat) { this.g = geo; this.m = mat; this.it = []; }
  add(pos, quat, sc, cor, brilho = 0, r = Math.random) { this.it.push([pos, quat, sc, cor, brilho, [r(), r(), r(), r()]]); }
  malha(sombra = true) {
    const n = this.it.length, g = this.g.clone(), M = new T.InstancedMesh(g, this.m, n), a = new Float32Array(n * 4), b = new Float32Array(n), mt = new T.Matrix4(); this.it.forEach(([p, q, s, c, k, r], i) => { mt.compose(p, q, s); M.setMatrixAt(i, mt); M.setColorAt(i, c); a.set(r, i * 4); b[i] = k; });
    g.setAttribute('aR', new T.InstancedBufferAttribute(a, 4)); g.setAttribute('aG', new T.InstancedBufferAttribute(b, 1)); M.castShadow = M.receiveShadow = sombra; if (this.m.userData.dep) M.customDepthMaterial = this.m.userData.dep; M.frustumCulled = false; return M;
  }
}
const _x = V(), _y = V(), _z = V(), _m = new T.Matrix4();
export function quatYZ(y, z) { _y.copy(y).normalize(); _x.crossVectors(_y, z).normalize(); _z.crossVectors(_x, _y); _m.makeBasis(_x, _y, _z); return new T.Quaternion().setFromRotationMatrix(_m); }
/** cobre um segmento (eixo +y de 0 a L) com lascas. prof(u) -> [raio x, raio z, desloc x, desloc z]; o: {n, comp, larg, lev, fluxo(p,n)->dir, cor(u,ang,r)->Color, brilho, lote} */
export function pelo(L, prof, o) {
  const r = rng(o.seed ?? 1), n = o.n, ga = Math.PI * (3 - Math.sqrt(5)); let W = [], tot = 0; for (let i = 0; i <= 60; i++) { const [a, b] = prof(i / 60); tot += (a + b); W.push(tot); }
  for (let i = 0; i < n; i++) {
    const w = (i + .5 + (r() - .5) * .6) / n * tot; let k = W.findIndex(x => x >= w); const u = cl((k + r()) / 61), an = i * ga + (r() - .5) * .25, [a, b, ox = 0, oz = 0] = prof(u), c = Math.cos(an), s = Math.sin(an), p = V(ox + a * c, u * L, oz + b * s), nn = V(c / a, 0, s / b).normalize(), e = .02, [a2, b2] = prof(cl(u + e)), sl = ((a2 + b2) - (a + b)) / 2 / (e * L); nn.y = -sl; nn.normalize();
    const f = o.fluxo ? o.fluxo(p, nn, u) : V(0, 1, 0); f.addScaledVector(nn, -f.dot(nn)).normalize(); const lev = (o.lev ?? .4) * (.7 + .7 * r()), y = f.clone().multiplyScalar(Math.cos(lev)).addScaledVector(nn, Math.sin(lev)).applyAxisAngle(nn, (r() - .5) * .5), cp = (typeof o.comp === 'function' ? o.comp(u, an) : o.comp) * (.75 + .5 * r()), lg = (o.larg ?? .5) * cp * (.8 + .4 * r());
    p.addScaledVector(nn, -.012); const b_ = o.brilho ? o.brilho(u, an, r) : 0; o.lote.add(p, quatYZ(y, nn), V(lg, cp, lg * .9), o.cor(u, an, r), b_, r);
  }
}
/** miolo sólido (tubo) do segmento */
export function miolo(L, prof, mat, k = .93, nu = 18, na = 16) {
  const P = [], I = []; for (let i = 0; i <= nu; i++) { const u = i / nu, [a, b, ox = 0, oz = 0] = prof(u); for (let j = 0; j < na; j++) { const t = j / na * Math.PI * 2; P.push(ox + a * k * Math.cos(t), u * L, oz + b * k * Math.sin(t)); } }
  for (let i = 0; i < nu; i++) for (let j = 0; j < na; j++) { const a = i * na + j, b = i * na + (j + 1) % na; I.push(a, a + na, b, b, a + na, b + na); }
  const c0 = P.length / 3; const e0 = prof(0), e1 = prof(1); P.push(e0[2] || 0, 0, e0[3] || 0, e1[2] || 0, L, e1[3] || 0); for (let j = 0; j < na; j++) { I.push(c0, j, (j + 1) % na, c0 + 1, nu * na + (j + 1) % na, nu * na + j); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); const m = new T.Mesh(g, mat); m.castShadow = true; m.receiveShadow = true; return m;
}
/** orienta um grupo: origem em A, eixo +y para B, +z o mais perto de 'fr' */
export function mira(g, A, B, fr) { g.position.copy(A); g.quaternion.copy(quatYZ(V().subVectors(B, A), fr)); }
/** cinemática inversa de 2 ossos: devolve a junta do meio, dobrando na direção 'polo' */
export function ik(A, B, l1, l2, polo) { const d = V().subVectors(B, A); let D = d.length(); const mx = (l1 + l2) * .9995; if (D > mx) { d.multiplyScalar(mx / D); D = mx; } D = Math.max(D, Math.abs(l1 - l2) + .01); d.normalize(); const a = (l1 * l1 + D * D - l2 * l2) / (2 * l1 * D), h = l1 * Math.sqrt(Math.max(0, 1 - a * a)), p = polo.clone().addScaledVector(d, -polo.dot(d)).normalize(); return A.clone().addScaledVector(d, l1 * a).addScaledVector(p, h); }
