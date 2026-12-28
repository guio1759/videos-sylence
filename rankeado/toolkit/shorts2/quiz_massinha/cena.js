// Mundo de massinha (stop-motion) — three.js. window.draw(i) desenha o quadro i (15 fps) com acúmulo de amostras (sombra macia, desfoque de lente).
import * as THREE from "three";
import { Font } from "three/examples/jsm/loaders/FontLoader.js";
import { ImprovedNoise } from "three/examples/jsm/math/ImprovedNoise.js";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
const { sin, cos, PI, abs, min, max, floor, sqrt, pow, hypot } = Math;
const D = window.DADOS, I = D.ini, V = D.vd, W = 1080, H = 1920, AFPS = 15;
const cl = (x, a = 0, b = 1) => max(a, min(b, x)), io = x => (x = cl(x), x * x * (3 - 2 * x)), ez = x => (x = cl(x), 1 - pow(1 - x, 3)), bk = (x, k = 1.9) => (x = cl(x), 1 + (k + 1) * pow(x - 1, 3) + k * pow(x - 1, 2)), lp = (a, b, p) => a + (b - a) * p;
const pr = (t, a, d) => cl((t - a) / d);
const rnd = s => { const x = sin(s * 127.1 + 311.7) * 43758.5453; return x - floor(x); };
const perlin = new ImprovedNoise(), nz = (x, y, z) => perlin.noise(x + 31.7, y + 7.3, z + 19.1);
const wt = (k, w) => I[k] + (D.words[k].find(a => a[0].toLowerCase().startsWith(w)) || [0, 0])[1];   // instante em que a palavra é dita
// ---------- renderizador ----------
const R = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.setPixelRatio(1); document.body.appendChild(R.domElement);
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFShadowMap; R.toneMapping = THREE.NoToneMapping; R.outputColorSpace = THREE.LinearSRGBColorSpace; R.autoClear = false;
const S = new THREE.Scene(), HUD = new THREE.Scene(), cam = new THREE.PerspectiveCamera(34, W / H, .1, 80), hc = new THREE.PerspectiveCamera(2 * Math.atan(960 / 3000) * 180 / PI, W / H, 100, 6000); hc.position.z = 3000;
const pm = new THREE.PMREMGenerator(R), env = pm.fromScene(new RoomEnvironment(), .04).texture; S.environment = env; S.environmentIntensity = .2; HUD.environment = env; HUD.environmentIntensity = .35;
const key = new THREE.DirectionalLight("#fff0d8", 2.7), dome = new THREE.DirectionalLight("#dfe8ff", 1.0);
for (const l of [key, dome]) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); const c = l.shadow.camera; c.left = -6; c.right = 6; c.top = 8; c.bottom = -4; c.near = 1; c.far = 40; l.shadow.bias = -.0012; l.shadow.normalBias = .03; S.add(l, l.target); }
const rim = new THREE.DirectionalLight("#ffd0e8", .5); rim.position.set(5, 5, -4); S.add(rim, new THREE.HemisphereLight("#fff", "#c98f6a", .2));
const hk = new THREE.DirectionalLight("#fff4e0", 2.4); hk.position.set(-600, 1200, 1500); HUD.add(hk, new THREE.HemisphereLight("#fff", "#b07a8a", 1.1));
// ---------- textura de dedo na massinha ----------
function digital() {
  const n = 512, c = document.createElement("canvas"); c.width = c.height = n; const g = c.getContext("2d"), im = g.createImageData(n, n), ps = [...Array(9)].map((_, i) => [rnd(i) * n, rnd(i + 50) * n, 38 + 40 * rnd(i + 90), rnd(i + 130) * 6]);
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const a = x / n * 2 * PI, b = y / n * 2 * PI; let h = 128 + 46 * nz(cos(a) * 1.6 + 5, sin(a) * 1.6 + b * .0, cos(b) * 1.6 + sin(b)) + 26 * nz(cos(a) * 5, sin(a) * 5 + cos(b) * 5, sin(b) * 5) + 12 * nz(x * .21, y * .21, 3);
    for (const [px, py, r, k] of ps) { let dx = abs(x - px), dy = abs(y - py); dx = min(dx, n - dx); dy = min(dy, n - dy); const d = hypot(dx, dy * .8); if (d < r) { const f = 1 - pow(d / r, 3); h += f * (15 * sin(d * .95 + k + 2.5 * nz(x * .03, y * .03, k)) - 16); } }
    const j = (y * n + x) * 4; im.data[j] = im.data[j + 1] = im.data[j + 2] = h; im.data[j + 3] = 255;
  }
  g.putImageData(im, 0, 0); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; return t;
}
const DIG = digital(); const texs = {}; const dig = r => texs[r] || (texs[r] = (() => { const t = DIG.clone(); t.repeat.set(r, r); t.needsUpdate = true; return t; })());
const mat = (col, o = {}) => { const c = new THREE.Color(col); const K = o.cc ? THREE.MeshPhysicalMaterial : THREE.MeshStandardMaterial; return new K({ color: c, roughness: o.r ?? .58, bumpMap: dig(o.rep ?? 1.5), bumpScale: o.b ?? 2.2, vertexColors: !!o.vc, emissive: o.vc ? "#000" : c, emissiveIntensity: o.vc ? 0 : .06, ...(o.cc ? { clearcoat: o.cc, clearcoatRoughness: .3 } : {}), side: o.side ?? THREE.FrontSide }); };
const mm = {}; const M = (col, o) => { const k = col + JSON.stringify(o || {}); return mm[k] || (mm[k] = mat(col, o)); };
const mesh = (g, m, x = 0, y = 0, z = 0) => { const a = new THREE.Mesh(g, typeof m == "string" ? M(m) : m); a.position.set(x, y, z); a.castShadow = a.receiveShadow = true; return a; };
function amassa(g, k = .03, f = 1.6, s = 0) { const p = g.attributes.position, n = g.attributes.normal; if (!n) g.computeVertexNormals(); for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); p.setXYZ(i, x + k * nz(x * f + s, y * f, z * f), y + k * nz(x * f, y * f + 9 + s, z * f), z + k * nz(x * f, y * f, z * f + 17 + s)); } g.computeVertexNormals(); return g; }
const sph = (r, k = .04, s = 0) => amassa(new THREE.SphereGeometry(r, 28, 20), k * r, 1.8 / r, s);
const box = (w, h, d, r = .08, k = .03, s = 0) => amassa(new RoundedBoxGeometry(w, h, d, 5, r), k, 1.3, s);
const lathe = (ps, n = 48) => new THREE.LatheGeometry(new THREE.SplineCurve(ps.map(p => new THREE.Vector2(...p))).getPoints(40), n);
const tubo = (ps, r, n = 20) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(ps.map(p => new THREE.Vector3(...p))), n, r, 10);
const G = (...a) => { const g = new THREE.Group(); a.forEach(x => g.add(x)); return g; };
// ---------- letras de massinha ----------
const FONT = new Font(D.fonte);
const lg = {}; function letra(ch, prof = .26) { const k = ch + prof; if (!lg[k]) { const sh = FONT.generateShapes(ch, 1); const g = new THREE.ExtrudeGeometry(sh, { depth: prof, bevelEnabled: true, bevelThickness: .055, bevelSize: .035, bevelSegments: 4, curveSegments: 8 }); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); p.setXYZ(i, x + .022 * nz(x * 4, y * 4, ch.charCodeAt(0)), y + .022 * nz(x * 4 + 9, y * 4, ch.charCodeAt(0)), z); } g.attributes.uv && (() => { const u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, p.getX(i) * .8, p.getY(i) * .8); })(); lg[k] = g; } return lg[k]; }
const larg = ch => (FONT.data.glyphs[ch] || FONT.data.glyphs["?"]).ha / FONT.data.resolution;
class Texto { // palavra com letras separadas, cada uma pula
  constructor(s, col, lado, pai, prof) { this.g = new THREE.Group(); this.ls = []; let x = 0; const w = [...s].reduce((a, c) => a + (c == " " ? .3 : larg(c) + .035), 0); this.w = w; for (const c of s) { const L = c == " " ? .3 : larg(c) + .035; if (c != " ") { const h = new THREE.Group(), m = new THREE.Mesh(letra(c, prof), [M(col, { r: .5, rep: 1, b: 2 }), M(lado, { r: .6 })]); m.position.set(-L / 2, -.36, 0); m.castShadow = m.receiveShadow = true; h.add(m); h.position.x = x + L / 2 - w / 2; h.userData.x = h.position.x; this.g.add(h); this.ls.push(h); } x += L; } pai.add(this.g); this.g.visible = false; }
  set(x, y, z, sz, t, ts, sai = 0, amp = 1) { const v = t >= 0 && sai < 1; this.g.visible = v; if (!v) return; this.g.position.set(x, y, z); this.g.scale.setScalar(sz * (1 - io(sai))); this.ls.forEach((h, i) => { const a = bk((t - i * .028) / .3, 2.4); h.scale.setScalar(max(.001, a)); h.rotation.set((1 - a) * -1.2 + .05 * sin(ts * 5 + i), .16 * sin(ts * 2.2 + i * .5) * amp, (rnd(i * 3 + 1) - .5) * .12 + .035 * sin(floor(ts * 7.5) * 2.4 + i * 1.7)); h.position.y = .05 * sin(ts * 6 + i * .8) * amp + (1 - a) * .5; }); }
}
const cab = (s, mw, mx) => { const w = [...s].reduce((a, c) => a + (c == " " ? .3 : larg(c) + .035), 0); return min(mx, mw / w); };
// ---------- formas (mesma malha: uma vira a outra) ----------
const NU = 112, NV = 88, NP = NU * (NV + 1);
const perfil = ps => { const c = new THREE.CatmullRomCurve3(ps.map(p => new THREE.Vector3(p[0], p[1], 0)), false, "centripetal").getSpacedPoints(NV); return v => c[v]; };
const casca = f => { const a = new Float32Array(NP * 3); for (let j = 0; j <= NV; j++) for (let i = 0; i < NU; i++) { const u = i / NU * 2 * PI, p = f(-sin(u), -cos(u), j, u); a.set(p, (j * NU + i) * 3); } return a; };
const deLathe = (ps, mod) => { const P = perfil(ps); return casca((s, c, j, u) => { const q = P(j), r = max(0, q.x); let x = r * s, y = q.y, z = r * c; return mod ? mod(x, y, z, u, r) : [x, y, z]; }); };
const deEsfera = f => casca((s, c, j, u) => { const th = j / NV * PI, x = sin(th) * s, y = cos(th), z = sin(th) * c; return f(x, y, z, u, th); });
const se = (x, e) => Math.sign(x) * pow(abs(x), e);
const churroP = [[0, 2.62], [.2, 2.6], [.36, 2.5], [.42, 2.2], [.42, 1.4], [.42, .5], [.4, .15], [.25, .02], [0, 0]];
const F = {
  bola: deEsfera((x, y, z) => { const n = .05 * nz(x * 1.4, y * 1.4, z * 1.4); return [x * (1.02 + n), max(.0, .94 + y * (.97 + n)), z * (1.02 + n)]; }),
  cubo: deEsfera((x, y, z) => { const m = max(abs(x), abs(y), abs(z)), k = .82 / pow(pow(abs(x), 7) + pow(abs(y), 7) + pow(abs(z), 7), 1 / 7); return [x * k, .84 + y * k, z * k]; }),
  estrela: deEsfera((x, y, z) => { const a = Math.atan2(x, y), k = 1.02 + .32 * cos(5 * a), r = hypot(x, y); return [x * k, 1.12 + y * k, z * .5 * (1 + .2 * (1 - r))]; }),
  pera: deLathe([[0, 2.5], [.35, 2.42], [.5, 2.1], [.45, 1.7], [.75, 1.2], [.95, .7], [.8, .15], [.4, 0], [0, 0]]),
  coxinha: deLathe([[0, 2.86], [.1, 2.78], [.2, 2.5], [.38, 2.1], [.72, 1.6], [1.0, 1.1], [1.1, .7], [.95, .25], [.6, .03], [0, 0]], (x, y, z) => { const n = .05 * nz(x * 1.5, y * 1.5, z * 1.5) + .035 * nz(x * 9, y * 9, z * 9) + .02 * nz(x * 21, y * 21, z * 21), k = 1 + n; const t = max(0, y - 1.5); return [x * k + .1 * t * t, y, z * k]; }),
  pudim: deLathe([[0, .1], [.25, .11], [.36, .2], [.4, .6], [.46, 1.0], [.62, 1.16], [.8, 1.16], [.98, 1.02], [1.12, .6], [1.24, .15], [1.2, .02], [.8, 0], [0, 0]], (x, y, z, u, r) => { const k = 1 + .035 * cos(14 * u) * cl((r - .6) * 3) + .012 * nz(x * 3, y * 3, z * 3); return [x * k, y * 1.12, z * k]; }),
  acaraje: deEsfera((x, y, z) => { const n = .05 * nz(x * 2, y * 2, z * 2) + .035 * nz(x * 7, y * 7, z * 7); let X = x * (1.32 + n), Y = .84 + y * (.86 + n), Z = z * (1.02 + n); const c = Math.exp(-pow((z - .36) / .27, 2)) * cl(y * 1.6) * cl((1.18 - abs(X)) * 3); Y -= .62 * c; Z += (z > .36 ? .1 : -.12) * cl(y * 2) * Math.exp(-pow((abs(z - .36) - .3) / .25, 2)); return [X, max(0, Y), Z]; }),
  brigadeiro: deEsfera((x, y, z) => { const n = .03 * nz(x * 2, y * 2, z * 2); return [x * (.98 + n), max(0, .98 + y * (.96 + n)), z * (.98 + n)]; }),
  churro: deLathe(churroP, (x, y, z, u, r) => { const k = 1 + .2 * cos(8 * u) * cl(r * 4); return [x * k + .1 * sin(y * 1.1), y, z * k]; }),
  paoqueijo: deEsfera((x, y, z) => { const n = .1 * nz(x * 1.7, y * 1.7, z * 1.7) - .035 * pow(max(0, 1 - abs(nz(x * 1.9 + 4, y * 1.9, z * 1.9)) * 2.2), 5) + .02 * nz(x * 9, y * 9, z * 9); return [x * (1.12 + n), max(0, .82 + y * (.9 + n)), z * (1.08 + n)]; }),
  tapioca: deEsfera((x, y, z) => { const a = Math.atan2(y, x), r = hypot(x, y), yy = y > 0 ? y : y * .12; const n = .05 * nz(x * 3, y * 3, z * 3) + .02 * nz(x * 12, y * 12, z * 12); return [x * (1.32 + n), .16 + yy * (1.28 + n), z * (.42 + n * .5) * (y > .55 && abs(z) < .3 ? 1 : 1)]; }),
  bolacha: deEsfera((x, y, z) => { const a = Math.atan2(y, x), r = min(1, hypot(x, y) * 1.12), k = 1.2 * (1 + .035 * cos(22 * a) * cl((r - .8) * 6)); const q = hypot(x, y) || 1; let Z = Math.sign(z) * .3 * pow(cl(1 - pow(r, 9)), .5); const banda = r > .985 ? 1 : 0; return [x / q * r * k, 1.24 + y / q * r * k, r >= .999 ? .3 * z / .45 : Z]; }),
};
const cc = (a, b, p) => new THREE.Color(a).lerp(new THREE.Color(b), cl(p));
const COR = {
  coxinha: (x, y, z) => cc("#E79A32", "#A9541A", .35 + 1.1 * nz(x * 3, y * 3, z * 3) + .9 * nz(x * 15, y * 15, z * 15) + (y < .3 ? .4 : 0)),
  pudim: (x, y, z) => { const r = hypot(x, z), l = y > 1.02 + .16 * sin(Math.atan2(x, z) * 5) + .2 * nz(x * 3, 0, z * 3) - (r > 1 ? 0 : .1) || (r < .5); return l ? cc("#8A3A0C", "#A9500F", .5 + nz(x * 3, y * 3, z * 3)) : cc("#F6C45A", "#EFAF3C", .5 + nz(x * 2, y * 2, z * 2)); },
  acaraje: (x, y, z) => { const v = Math.exp(-pow((z - .38) / .22, 2)) * cl(y * 2 - .5); return cc("#D9791F", "#A34A10", .4 + 1.2 * nz(x * 4, y * 4, z * 4)).lerp(new THREE.Color("#F2C98A"), v * (abs(x) < 1.1 ? 1 : 0)); },
  brigadeiro: (x, y, z) => cc("#5A2E18", "#43200F", .5 + nz(x * 3, y * 3, z * 3)),
  churro: (x, y, z) => { const a = cos(8 * Math.atan2(-(x - .1 * sin(y * 1.1)), -z)); return y > 2.5 ? cc("#8F4A16", "#A65A1C", .5) : cc("#C97A2C", "#EDB264", .5 + .5 * a + .5 * nz(x * 9, y * 9, z * 9)); },
  paoqueijo: (x, y, z) => cc("#F6D27A", "#DE9A3A", .1 + 1.2 * nz(x * 3.2, y * 3.2, z * 3.2) + cl(y - 1.1) * .6),
  tapioca: (x, y, z) => cc("#FFFDF6", "#EFE3CC", .3 + 1.2 * nz(x * 7, y * 7, z * 7) + cl(.3 - y) * 1.5),
  bolacha: (x, y, z) => abs(z) < .1 && hypot(x, y - 1.24) > 1 ? new THREE.Color("#FF6FA5") : cc("#EDB95E", "#D3913A", .35 + nz(x * 4, y * 4, z * 4) + cl(hypot(x, y - 1.24) - 1) * 2),
};
const AZUL = "#2F6BFF"; const CORES = {}; for (const k in F) { const a = new Float32Array(NP * 3), f = COR[k], az = new THREE.Color(AZUL); for (let i = 0; i < NP; i++) { const c = f ? f(F[k][i * 3], F[k][i * 3 + 1], F[k][i * 3 + 2]) : az; a.set([c.r, c.g, c.b], i * 3); } CORES[k] = a; }
const ALT = {}; for (const k in F) { let m = 0; for (let i = 0; i < NP; i++) m = max(m, F[k][i * 3 + 1]); ALT[k] = m; }
const IDX = []; for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) { const a = j * NU + i, b = j * NU + (i + 1) % NU; IDX.push(a, a + NU, b, b, a + NU, b + NU); }
const UV = new Float32Array(NP * 2); for (let j = 0; j <= NV; j++) for (let i = 0; i < NU; i++) UV.set([abs(i / NU - .5) * 4, j / NV * 2.2], (j * NU + i) * 2);
function malha() { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(NP * 3), 3)); g.setAttribute("color", new THREE.BufferAttribute(new Float32Array(NP * 3), 3)); g.setAttribute("uv", new THREE.BufferAttribute(UV.slice(), 2)); g.setIndex(IDX); return g; }
const MC = mat("#fff", { vc: 1, r: .52, rep: 1.3, b: 2.6 });
// extras de cada comida
function camarao(s = 1) { const g = new THREE.Group(); const ps = []; for (let i = 0; i <= 10; i++) { const a = -.4 + i / 10 * 4.0; ps.push([cos(a) * .3, sin(a) * .3, 0]); } for (let i = 0; i <= 10; i++) { const r = .15 - .008 * i; g.add(mesh(sph(r, .05, i), i % 2 ? "#FF8A4A" : "#FFA063", ...ps[i])); } const q = ps[10]; for (const a of [-1, 0, 1]) { const m = mesh(sph(.09, .1, a), "#F2602A", q[0] + .1 * a + .02, q[1] - .1, .06 * a); m.scale.set(.6, 1.5, .5); g.add(m); } g.add(mesh(sph(.035), M("#221", { r: .2 }), ps[0][0] + .06, ps[0][1] + .02, .13), mesh(tubo([[ps[0][0], ps[0][1] - .05, .05], [ps[0][0] + .3, ps[0][1] + .05, .12], [ps[0][0] + .5, ps[0][1] + .35, .1]], .018), "#F2602A"), mesh(tubo([[ps[0][0], ps[0][1] - .05, -.05], [ps[0][0] + .35, ps[0][1] - .1, -.02], [ps[0][0] + .55, ps[0][1] + .1, 0]], .018), "#F2602A")); g.scale.setScalar(s); return g; }
const graos = (n, col, f, geo) => { const m = new THREE.InstancedMesh(geo, mat("#fff", { r: .45, b: .6 }), n), o = new THREE.Object3D(), C = new THREE.Color(); for (let i = 0; i < n; i++) { f(o, i); o.updateMatrix(); m.setMatrixAt(i, o.matrix); m.setColorAt(i, C.set(col[i % col.length]).multiplyScalar(.9 + .2 * rnd(i))); } m.castShadow = m.receiveShadow = true; return m; };
const EX = {
  pudim: () => G((() => { const m = mesh(amassa(lathe([[0, .09], [.8, .09], [1.5, .08], [1.62, .03], [1.6, 0]]), .06, 1.5), M("#9A4408", { r: .18, cc: .8, b: .6, side: 2 })); m.scale.set(1.03, 1, .98); return m; })(), mesh(lathe([[0, -.02], [1.7, -.02], [1.98, .1], [2.05, .14], [2.0, .05], [1.6, -.07], [0, -.08]], 64), M("#38C6D9", { r: .3, side: 2 }))),
  acaraje: () => { const g = new THREE.Group(); [[-.66, 1.16, .36, .3], [0, 1.24, .4, -.15], [.66, 1.16, .36, .35]].forEach(([x, y, z, r], i) => { const c = camarao(1.15); c.position.set(x, y + .06, z + .08); c.rotation.set(-.35, .2 * (i - 1), r); g.add(c); }); g.add(graos(26, ["#3FA34D", "#6CC24A", "#E8382E"], (o, i) => { o.position.set((rnd(i) - .5) * 2, 1.0 + .26 * rnd(i + 9), .4 + (rnd(i + 30) - .5) * .5); o.rotation.set(rnd(i) * 6, rnd(i + 2) * 6, 0); o.scale.setScalar(.8 + .6 * rnd(i + 4)); }, new RoundedBoxGeometry(.11, .11, .11, 2, .03))); return g; },
  brigadeiro: () => { const g = graos(420, ["#7A3514", "#8C4418", "#5A240C", "#451A08"], (o, i) => { const y = 1 - 2 * (i + .5) / 420, r = sqrt(1 - y * y), a = i * 2.39996; const n = new THREE.Vector3(r * cos(a), y, r * sin(a)); o.position.set(n.x * 1.0, .98 + n.y * .98, n.z * 1.0); if (o.position.y < .25) o.position.y = .25; o.lookAt(o.position.clone().add(n)); o.rotateZ(rnd(i) * 6.28); o.scale.setScalar(.85 + .3 * rnd(i + 5)); }, amassa(new THREE.CapsuleGeometry(.042, .17, 6, 12), .01, 9)); const ps = []; const f = new THREE.CylinderGeometry(1.12, .74, .62, 120, 6, true), p = f.attributes.position; for (let i = 0; i < p.count; i++) { const a = Math.atan2(p.getX(i), p.getZ(i)), k = 1 + .05 * cos(30 * a); p.setXYZ(i, p.getX(i) * k, p.getY(i), p.getZ(i) * k); } f.computeVertexNormals(); return G(g, mesh(f, M("#FFC629", { side: THREE.DoubleSide, r: .7 }), 0, .32, 0)); },
  churro: () => G(graos(130, ["#fff", "#FFF3DC"], (o, i) => { const y = .15 + 2.3 * rnd(i), a = rnd(i + 200) * 6.28, r = .44 * (1 + .2 * cos(8 * a)); o.position.set(-sin(a) * r + .1 * sin(y * 1.1), y, -cos(a) * r); o.rotation.set(rnd(i) * 6, rnd(i + 1) * 6, 0); }, new THREE.BoxGeometry(.035, .035, .035)), (() => { const m = mesh(sph(.27, .06), M("#8F4A16", { r: .2, cc: .7 }), .03, 2.6, 0); m.scale.y = .6; return m; })(), (() => { const m = mesh(tubo([[.2, 2.55, .15], [.33, 2.3, .34], [.36, 1.95, .38]], .085), M("#8F4A16", { r: .2, cc: .7 })); return m; })()),
  tapioca: () => { const ps = []; for (let i = 0; i <= 16; i++) { const a = PI * (.06 + .88 * i / 16); ps.push([cos(a) * 1.3, .2 + sin(a) * 1.27, .0]); } const g = G(mesh(tubo(ps, .1, 40), M("#FFC94A", { r: .4 }))); [.3, .55, .8].forEach((k, i) => { const a = PI * k; const m = mesh(sph(.11, .1, i), M("#FFD766", { r: .4 }), cos(a) * 1.38, .2 + sin(a) * 1.32, .08); m.scale.y = 1.4; g.add(m); }); return g; },
  bolacha: () => { const g = new THREE.Group(); for (let i = 0; i < 16; i++) { const a = i / 16 * 2 * PI; const m = mesh(sph(.05, .1, i), "#A9672A", cos(a) * .98, 1.24 + sin(a) * .98, .27); m.scale.z = .5; g.add(m); } return g; },
};
const ROSTO = { bola: [1.12, 1], cubo: [1.0, 1], estrela: [1.2, .85], pera: [.95, .9], coxinha: [.98, 1], pudim: [.62, .85], acaraje: [.72, .88], brigadeiro: [1.12, .95], churro: [1.5, .62], paoqueijo: [.92, .95], tapioca: [.78, .85], bolacha: [1.28, 1.0] };
function comida(k, mini) { const g = malha(); g.attributes.position.array.set(F[k]); g.attributes.color.array.set(CORES[k]); g.computeVertexNormals(); const o = G(mesh(g, MC)); if (EX[k]) o.add(EX[k]()); return o; }
// ---------- personagem ----------
const PRETO = M("#1B1230", { r: .25, b: .5 }), BRANCO = M("#FFFFFF", { r: .35, b: .8 }), LINGUA = M("#FF5C7A", { r: .4 });
class Massinha {
  constructor(pai) {
    this.r = new THREE.Group(); pai.add(this.r); this.g = malha(); this.m = mesh(this.g, MC); this.m.frustumCulled = false; this.r.add(this.m); this.ex = {}; this.cor = mat(AZUL, { r: .52 });
    const fc = this.f = new THREE.Group(); this.r.add(fc); this.olhos = [-1, 1].map(s => { const o = G(mesh(sph(.235, .03, s), BRANCO)); o.children[0].scale.set(.92, 1.08, .5); const p = G(mesh(sph(.125, .02), PRETO), mesh(sph(.04, 0), M("#fff", { r: .2, b: 0 }), -.045, .05, .1)); p.children[0].scale.z = .5; o.add(p); o.userData.p = p; const a = mesh(tubo([[-.17, -.03, .08], [0, .1, .11], [.17, -.03, .08]], .042, 14), PRETO); o.add(a); o.userData.a = a; const b = mesh(new THREE.CapsuleGeometry(.045, .2, 5, 10), PRETO, 0, .36, .06); b.rotation.z = PI / 2; o.add(b); o.userData.b = b; fc.add(o); return o; });
    this.boca = G(mesh(sph(.2, .02), PRETO), mesh(sph(.13, .02), LINGUA, 0, -.07, .05)); this.boca.children[0].scale.z = .3; this.boca.children[1].scale.z = .35; this.riso = mesh(tubo([[-.17, .05, .02], [0, -.07, .05], [.17, .05, .02]], .036, 14), PRETO); fc.add(this.boca, this.riso);
    this.bochecha = [-1, 1].map(s => { const m = mesh(sph(.12, .05, s), M("#FF7D9C", { r: .6 })); m.scale.set(1.1, .7, .25); fc.add(m); return m; });
    this.br = [-1, 1].map(() => { const t = mesh(new THREE.BufferGeometry(), this.cor), h = mesh(sph(.17, .06), this.cor); this.r.add(t, h); return [t, h]; });
    this.pes = [-1, 1].map(s => { const m = mesh(sph(.24, .05, s), this.cor); m.scale.set(.95, .6, 1.25); this.r.add(m); return m; });
  }
  z(x, y) { const p = this.g.attributes.position.array; let b = -9; for (let i = 0; i < NP; i++) { const q = i * 3; if (p[q + 2] > b && abs(p[q] - x) < .09 && abs(p[q + 1] - y) < .07) b = p[q + 2]; } return b < -8 ? 0 : b; }
  set(o, ts) { // o: a,b,p formas; cor 0..1 (azul→comida); x,y,z,s; sq; ry,rz; humor; olha; boca; bracos; face; pernas
    const A = F[o.a], B = F[o.b || o.a], p = io(o.p ?? 1), CA = CORES[o.a], CB = CORES[o.b || o.a], P = this.g.attributes.position.array, C = this.g.attributes.color.array, az = new THREE.Color(AZUL), tw = sin(PI * p) * (o.tw ?? 1.1), pf = o.b ? p : 1, bo = floor(ts * 7.5) * 3.1, hh = lp(ALT[o.a], ALT[o.b || o.a], p), cor = o.cor ?? 0, wob = o.wob || 0;
    for (let i = 0; i < NP; i++) { const q = i * 3; let x = lp(A[q], B[q], p), y = lp(A[q + 1], B[q + 1], p), z = lp(A[q + 2], B[q + 2], p); const n = .014 * nz(x * 2.2 + bo, y * 2.2, z * 2.2); x *= 1 + n; z *= 1 + n; if (wob) { x += wob * y * y * .5; } if (tw) { const a = tw * (y - .8), c = cos(a), s = sin(a), xx = x * c - z * s; z = x * s + z * c; x = xx; } P[q] = x; P[q + 1] = y; P[q + 2] = z; const k = cor >= 1 ? 1 : cor <= 0 ? 0 : cl((cor * 1.5 - (1 - y / hh)) * 4 + .6 * nz(x * 3, y * 3, z * 3)); for (let e = 0; e < 3; e++) C[q + e] = lp(e == 0 ? az.r : e == 1 ? az.g : az.b, lp(CA[q + e], CB[q + e], p), k); }
    this.g.attributes.position.needsUpdate = this.g.attributes.color.needsUpdate = true; this.g.computeVertexNormals(); const N = this.g.attributes.normal; // junta os polos
    const s = o.s ?? 1, sq = (o.sq ?? 1) * (1 + .018 * sin(ts * 5.3)); this.r.position.set(o.x || 0, o.y || 0, o.z || 0); this.r.scale.set(s / sqrt(sq), s * sq, s / sqrt(sq)); this.r.rotation.set(o.rx || 0, o.ry || 0, (o.rz || 0) + .02 * sin(ts * 2.65)); this.r.visible = o.vis ?? true;
    const nome = p > .5 ? (o.b || o.a) : o.a; for (const k in this.ex) this.ex[k].visible = false; const e = o.ex ?? 0; if (EX[nome] && e > .01) { if (!this.ex[nome]) { this.ex[nome] = EX[nome](); this.r.add(this.ex[nome]); } const X = this.ex[nome]; X.visible = true; X.scale.setScalar(bk(e, 1.5)); }
    const mid = q => { const c = new THREE.Color(); c.setRGB(C[q * 3], C[q * 3 + 1], C[q * 3 + 2]); return c; }; this.cor.color.copy(mid(floor(NV * .55) * NU + floor(NU / 4))); this.cor.emissive.copy(this.cor.color);
    // rosto colado na superfície
    const ra = ROSTO[o.a], rb = ROSTO[o.b || o.a], fy = lp(ra[0], rb[0], p), fs = lp(ra[1], rb[1], p) * (o.face ?? 1); this.f.visible = fs > .02; const hm = o.humor || "feliz", lk = o.olha || [0, 0], bl = ((ts * .37 + (o.fase || 0)) % 1) > .95 && hm != "festa", ab = o.boca || 0;
    this.f.position.set(0, 0, nome == "brigadeiro" && e > .3 ? .1 : 0);
    this.olhos.forEach((q, i) => { const sg = i ? 1 : -1, ex = sg * .29 * fs, ey = fy + .16 * fs, ez_ = this.z(ex, ey); q.position.set(ex, ey, ez_ - .02 * fs); q.scale.setScalar(max(.001, fs)); q.rotation.y = sg * .22; const u = q.userData, fe = hm == "festa" || bl; q.children[0].visible = u.p.visible = !fe; u.a.visible = fe; u.a.rotation.z = bl ? PI : 0; u.a.scale.y = bl ? .35 : 1; const es = hm == "medo" ? 1.18 : 1; q.children[0].scale.set(.92 * es, 1.08 * es, .5); u.p.position.set(cl(lk[0], -1, 1) * .09, cl(lk[1], -1, 1) * .11, .085); u.p.scale.setScalar(hm == "medo" ? .7 : 1); u.b.position.y = .36 + (hm == "medo" ? .07 : hm == "pensa" ? (i ? .1 : -.02) : hm == "festa" ? .04 : 0); u.b.rotation.z = PI / 2 + (hm == "medo" ? sg * -.35 : hm == "pensa" ? .15 : sg * -.12); });
    const by = fy - .22 * fs, bz = this.z(0, by); this.boca.visible = ab > .12 || hm == "medo" || (hm == "festa"); this.riso.visible = !this.boca.visible; this.boca.position.set(0, by - .03, bz); const ao = max(ab, hm == "festa" ? .7 : 0, hm == "medo" ? .35 : 0); this.boca.scale.set(fs * (1.05 - .25 * ao + (hm == "festa" ? .35 : 0)), fs * (.35 + .95 * ao), fs); this.riso.position.set(0, by, bz); this.riso.scale.setScalar(max(.001, fs)); this.bochecha.forEach((m, i) => { const sg = i ? 1 : -1, x = sg * .52 * fs, y = fy - .1 * fs; m.position.set(x, y, this.z(x, y) - .01); m.scale.set(1.1 * fs, .7 * fs, .25 * fs); m.rotation.y = sg * .5; m.visible = (o.boch ?? 1) > 0 && fs > .5; });
    // braços e pés
    const po = o.bracos || "solto", lw = this.larg(fy - .25), b0 = o.membros ?? 1; const wv = sin(ts * 11) * .16; const T = { solto: [[.42, -.62, .25], [.42, -.62, .25]], alto: [[.55, .85 + wv, .2], [.55, .85 - wv, .2]], tchau: [[.42, -.62, .25], [.6, .8 + wv, .3]], pensa: [[.42, -.62, .25], [-.25, .0, .75]], abre: [[.75, .15 + wv, .4], [.75, .15 - wv, .4]], tapa: [[-.2, .5, .7], [-.2, .5, .7]], cintura: [[.12, -.42, .4], [.12, -.42, .4]] }[po];
    this.br.forEach(([t, h], i) => { const sg = i ? 1 : -1, y0 = fy - .3 * (fs ? 1 : 1), sx = lw * .9, g = T[i], ex = sx + g[0], ey = y0 + g[1], ez2 = g[2]; t.geometry.dispose(); t.geometry = tubo([[sg * sx, y0, .05], [sg * (lerp3(sx, ex) + .22), (y0 + ey) / 2 + (g[1] < 0 ? .08 : -.14), ez2 * .6], [sg * ex, ey, ez2]], .1 * b0 + .001, 12); h.position.set(sg * ex, ey, ez2); h.scale.setScalar(max(.001, b0)); t.visible = h.visible = b0 > .05; });
    this.pes.forEach((m, i) => { const sg = i ? 1 : -1; m.position.set(sg * .36, .1, max(.35, this.z(sg * .36, .3) * .9)); m.visible = b0 > .05; m.scale.set(.95 * b0, .6 * b0, 1.25 * b0); });
  }
  larg(y) { const p = this.g.attributes.position.array; let b = 0; for (let i = 0; i < NP; i++) if (abs(p[i * 3 + 1] - y) < .08) b = max(b, p[i * 3]); return b; }
}
const lerp3 = (a, b) => (a + b) / 2;
export { THREE, S, HUD, cam, hc, R, key, dome, mesh, M, mat, sph, box, lathe, tubo, G, Texto, cab, comida, Massinha, camarao, graos, amassa, F, D, I, V, W, H, AFPS, cl, io, ez, bk, lp, pr, rnd, nz, wt, AZUL };
