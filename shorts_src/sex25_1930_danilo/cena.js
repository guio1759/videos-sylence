// SEX 25/12 19:30 — POLÊMICA no mundo DOSSIÊ (sexta 19:30): mesa de investigação com fichas, contratos, recorte de jornal, carimbos e marcador vermelho.
// Câmera passeia pela MESA (mundo); textos do HUD e legenda ficam fixos na área segura (sem zoom no quadro pronto).
import { g, W, H, COL, cl, lerp, prog, eo, eio, back, fontes, tx, sobe, legenda, flash, guia, roteiro, etiqueta, faixa } from 'kit';
import D from './caps.json'; const { S, caps, em, qual } = roteiro(D), FIM = D.total;
const VERDE = '#0f8a48', TINTA_V = '#c8102e', TINTA_G = '#0b7a3e', PAPEL = '#f3ead6', INK = '#1d1a16';
const T = { v110: em(0, '110'), ag: em(0, 'agora'), o129: em(0, '129'), cria: em(1, 'cria'), abel: em(1, 'abel'), bi: em(1, 'bicampeao'), lib: em(1, 'libertadores'),
  jan: em(2, 'janeiro'), not: em(2, 'nottingham'), e20: em(2, '20'), r110: em(2, '110'), bra: em(3, 'brasil'), bot3: em(3, 'botafogo'), e22: em(3, '22'),
  caiu: em(4, 'caiu'), serie: em(4, 'serie'), saida: em(4, 'saida'), e15: em(5, '15'), rom: em(5, 'romulo'), r129: em(5, '129'),
  e25: em(6, '25'), r154: em(6, '154'), nao: em(6, 'nao'), fila: em(7, 'fila'), san: em(7, 'santos'), tur: em(7, 'turquia'), rus: em(7, 'russia'),
  g15: em(8, '15'), j53: em(8, '53'), sel: em(8, 'selecao'), vale: em(9, 'vale'), cria9: em(9, 'cria'), sim: em(9, 'sim'), naoC: em(9, 'nao') };
const IM = {}; const load = (k, u) => new Promise(r => { const i = new Image(); i.onload = () => { IM[k] = i; r(); }; i.onerror = () => r(); i.src = u; });
let WOOD;
const rnd = (s => () => { s = (s * 16807) % 2147483647; return s / 2147483647; })(91);
(async () => { await fontes();
  for (const [n, f] of [['Mono', 'DejaVuSansMono-Bold.ttf'], ['Caveat', 'Caveat-Bold.ttf']]) { const ff = new FontFace(n, `url(fonts/${f})`); await ff.load(); document.fonts.add(ff); }
  await Promise.all([load('dan', 'fotos/danilo.jpg'), ...['PAL', 'NFO', 'BOT', 'SAN'].map(k => load(k, `logos/${k}.png`))]);
  // madeira escura com veios
  WOOD = document.createElement('canvas'); WOOD.width = 1400; WOOD.height = 1400; const x = WOOD.getContext('2d'); x.fillStyle = '#3a2416'; x.fillRect(0, 0, 1400, 1400);
  for (let i = 0; i < 900; i++) { const y = rnd() * 1400, a = .03 + rnd() * .07; x.strokeStyle = rnd() > .5 ? `rgba(20,10,4,${a})` : `rgba(120,78,44,${a})`; x.lineWidth = 1 + rnd() * 5; x.beginPath(); x.moveTo(0, y); for (let k = 0; k <= 14; k++) x.lineTo(k * 100, y + Math.sin(k * .7 + y) * 9 + (rnd() - .5) * 6); x.stroke(); }
  for (let i = 0; i < 7; i++) { const cx = rnd() * 1400, cy = rnd() * 1400; for (let r = 4; r < 40; r += 5) { x.strokeStyle = 'rgba(25,12,5,.12)'; x.lineWidth = 2; x.beginPath(); x.ellipse(cx, cy, r * 2.6, r, 0, 0, 7); x.stroke(); } }
  window.ready = true; })();

// ---------- câmera sobre a mesa ----------
// posição do centro da câmera (mundo) e zoom por segmento; transição suave de .55 s no começo de cada segmento
const CAMS = [[540, 860, 1.0], [-560, 730, .85], [540, -510, .85], [1650, -510, .85], [1650, 770, .85], [540, 2200, .85], [560, 2260, .78], [-560, 2090, .85], [540, 860, 1.06], [540, 820, .42]];
function camAt(t) { const i = qual(t), a = S[i][0], u = eio(prog(t, a - .1, .55)), p = CAMS[Math.max(0, i - 1)], q = CAMS[i]; const k = i === 0 ? 1 : u;
  let z = lerp(i === 0 ? q[2] : p[2], q[2], k); if (i === 0) z = 1.18 - .18 * eo(t / 1.2); if (i === 9) z = lerp(1.06, .42, eio(prog(t, a - .1, 1.2)));
  const dz = 1 + .025 * Math.sin(t * .8), dr = .012 * Math.sin(t * .55); // deriva lenta
  return { x: lerp(p[0], q[0], k) + 10 * Math.sin(t * .6), y: lerp(p[1], q[1], k) + 8 * Math.cos(t * .5), z: z * dz, r: dr + (i > 0 && u < 1 ? .04 * Math.sin(u * Math.PI) : 0) }; }
let SH = [0, 0]; const HITS = [];
const shakeAt = t => { let x = 0, y = 0; for (const h of HITS) { const d = t - h; if (d >= 0 && d < .35) { const k = 14 * (1 - d / .35) ** 2; x += Math.sin(d * 80) * k; y += Math.cos(d * 95) * k; } } return [x, y]; };

// ---------- peças ----------
function sombra(f) { g.save(); g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 30; g.shadowOffsetX = 10; g.shadowOffsetY = 16; f(); g.restore(); }
function papel(w, h, cor = PAPEL) { sombra(() => { g.fillStyle = cor; g.fillRect(-w / 2, -h / 2, w, h); }); const gr = g.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); gr.addColorStop(0, 'rgba(255,255,255,.25)'); gr.addColorStop(1, 'rgba(120,90,40,.12)'); g.fillStyle = gr; g.fillRect(-w / 2, -h / 2, w, h); }
function fita(x, y, r = .3, w = 140) { g.save(); g.translate(x, y); g.rotate(r); g.fillStyle = 'rgba(235,225,190,.78)'; g.fillRect(-w / 2, -22, w, 44); g.restore(); }
function clipe(x, y) { g.save(); g.translate(x, y); g.strokeStyle = '#b8bec6'; g.lineWidth = 7; g.beginPath(); g.roundRect(-16, -50, 32, 100, 16); g.stroke(); g.beginPath(); g.roundRect(-8, -36, 16, 70, 8); g.stroke(); g.restore(); }
function txt(s, x, y, size, { col = INK, font = 'Mono', al = 'left', max = 2000, a = 1 } = {}) { g.save(); g.globalAlpha *= a; g.font = `${size}px ${font}`; g.fillStyle = col; g.textAlign = al; g.textBaseline = 'middle'; let w = g.measureText(s).width; if (w > max) { g.font = `${size * max / w}px ${font}`; w = max; } g.fillText(s, x, y); g.restore(); return w; }
const digita = (s, t, t0, cps = 38) => t < t0 ? '' : s.slice(0, Math.floor((t - t0) * cps) + 1);
// entrada de uma peça: cai na mesa com leve giro (escala 1.25 -> 1)
function peca(t, t0, x, y, r, f) { if (t < t0) return; const u = prog(t, t0, .28), k = 1 + .25 * (1 - eo(u)); g.save(); g.translate(x, y - 40 * (1 - eo(u))); g.rotate(r + .12 * (1 - eo(u))); g.scale(k, k); g.globalAlpha = cl(u * 3); f(); g.restore(); }
function foto(w, h, cx = .5, cy = .38, cinza = 0) { const im = IM.dan; if (!im) return; sombra(() => { g.fillStyle = '#fbfaf6'; g.fillRect(-w / 2 - 22, -h / 2 - 22, w + 44, h + 110); });
  g.save(); g.beginPath(); g.rect(-w / 2, -h / 2, w, h); g.clip(); const z = Math.max(w / im.width, h / im.height); g.filter = cinza ? `grayscale(${cinza}) contrast(1.1)` : 'contrast(1.05) saturate(1.08)';
  const iw = im.width * z, ih = im.height * z; g.drawImage(im, cl(-iw * cx, -iw + w / 2, -w / 2), cl(-ih * cy, -ih + h / 2, -h / 2), iw, ih); g.filter = 'none'; g.restore(); }
function escudo(k, x, y, h, a = 1, cinza = 0) { const im = IM[k]; if (!im) return; g.save(); g.globalAlpha *= a; if (cinza) g.filter = 'grayscale(1)'; const w = im.width * h / im.height; g.shadowColor = 'rgba(0,0,0,.35)'; g.shadowBlur = 10; g.drawImage(im, x - w / 2, y - h / 2, w, h); g.restore(); }
function carimbo(s, x, y, size, t, t0, col = TINTA_V, r = -.12, wmax = 700) { if (t < t0) return; const u = prog(t, t0, .14), k = 1.9 - .9 * eo(u); g.save(); g.translate(x, y); g.rotate(r); g.scale(k, k); g.globalAlpha *= cl(u * 1.6) * .9;
  g.font = `${size}px Anton`; const w = Math.min(wmax, g.measureText(s).width) + size * .55, h = size * 1.35; g.strokeStyle = col; g.lineWidth = size * .08; g.strokeRect(-w / 2, -h / 2, w, h); g.lineWidth = size * .03; g.strokeRect(-w / 2 + size * .12, -h / 2 + size * .12, w - size * .24, h - size * .24);
  g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, 0, size * .05, wmax); g.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 60; i++) { const a = (i * 97.3) % 1, b = (i * 61.7) % 1; g.fillRect(-w / 2 + a * w, -h / 2 + b * h, 3 + (i % 4), 2 + (i % 3)); } g.restore(); }
function circulo(x, y, rx, ry, t, t0, col = TINTA_V, d = .45) { if (t < t0) return; const u = eo(prog(t, t0, d)); g.save(); g.strokeStyle = col; g.lineWidth = 9; g.lineCap = 'round'; g.globalAlpha *= .9; g.beginPath(); const n = 60; for (let i = 0; i <= n * u * 1.08; i++) { const a = -2.2 + i / n * 6.6, j = 1 + .05 * Math.sin(i * 1.7); g.lineTo(x + Math.cos(a) * rx * j, y + Math.sin(a) * ry * j); } g.stroke(); g.restore(); }
function marca(x, y, w, h, t, t0, col = 'rgba(255,214,10,.55)') { if (t < t0) return; const u = eo(prog(t, t0, .3)); g.fillStyle = col; g.fillRect(x, y - h / 2, w * u, h); }
function seta(x0, y0, x1, y1, t, t0, col = TINTA_V, lw = 10) { if (t < t0) return; const u = eo(prog(t, t0, .35)), x = lerp(x0, x1, u), y = lerp(y0, y1, u); g.save(); g.strokeStyle = col; g.lineWidth = lw; g.lineCap = 'round'; g.beginPath(); g.moveTo(x0, y0); g.quadraticCurveTo((x0 + x1) / 2, Math.min(y0, y1) - 60, x, y); g.stroke();
  if (u > .95) { const a = Math.atan2(y1 - (Math.min(y0, y1) - 60), x1 - (x0 + x1) / 2); g.beginPath(); g.moveTo(x1, y1); g.lineTo(x1 - 34 * Math.cos(a - .5), y1 - 34 * Math.sin(a - .5)); g.moveTo(x1, y1); g.lineTo(x1 - 34 * Math.cos(a + .5), y1 - 34 * Math.sin(a + .5)); g.stroke(); } g.restore(); }
function postit(s1, s2, t, t0, x, y, r, cor = '#ffe14d') { peca(t, t0, x, y, r, () => { sombra(() => { g.fillStyle = cor; g.fillRect(-170, -150, 340, 300); }); txt(s1, 0, -30, 150, { font: 'Anton', al: 'center', col: INK, max: 300 }); txt(s2, 0, 95, 64, { font: 'Caveat', al: 'center', col: INK, max: 300 }); }); }
function etq(s1, s2, t, t0, x, y, r, cor) { peca(t, t0, x, y, r, () => { sombra(() => { g.fillStyle = '#e9d9b4'; g.beginPath(); g.moveTo(-200, -110); g.lineTo(170, -110); g.lineTo(220, 0); g.lineTo(170, 110); g.lineTo(-200, 110); g.closePath(); g.fill(); });
  g.fillStyle = '#3a2416'; g.beginPath(); g.arc(160, 0, 14, 0, 7); g.fill(); txt(s1, -20, -52, 42, { font: 'Anton', al: 'center', col: '#5b4a2e' }); txt(s2, -20, 30, 84, { font: 'Anton', al: 'center', col: cor, max: 320 }); }); }
function bandeira(tipo, x, y, w) { const h = w * .66; g.save(); g.translate(x, y); if (tipo === 'TUR') { g.fillStyle = '#e30a17'; g.fillRect(-w / 2, -h / 2, w, h); g.fillStyle = '#fff'; g.beginPath(); g.arc(-w * .12, 0, h * .25, 0, 7); g.fill(); g.fillStyle = '#e30a17'; g.beginPath(); g.arc(-w * .07, 0, h * .2, 0, 7); g.fill(); g.fillStyle = '#fff'; estrela(w * .1, 0, h * .12); }
  else { const c = ['#fff', '#0039a6', '#d52b1e']; c.forEach((k, i) => { g.fillStyle = k; g.fillRect(-w / 2, -h / 2 + i * h / 3, w, h / 3 + 1); }); } g.strokeStyle = 'rgba(0,0,0,.25)'; g.lineWidth = 2; g.strokeRect(-w / 2, -h / 2, w, h); g.restore(); }
function estrela(x, y, r) { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, k = i % 2 ? r * .42 : r; g.lineTo(x + Math.cos(a) * k, y + Math.sin(a) * k); } g.closePath(); g.fill(); }
const odo = (v, t, t0, d = .8) => Math.round(v * eo(prog(t, t0, d)));

// ---------- mundo (mesa inteira; cada peça entra na hora da palavra e fica) ----------
function mesa(t) {
  // 0 — foto central + 2 etiquetas de preço
  peca(t, -1, 540, 880, -.05, () => { foto(520, 540, .5, .36); txt('DANILO • PALMEIRAS 2022', 0, 315, 44, { font: 'Caveat', al: 'center', col: '#333' }); fita(-210, -300, -.5); fita(210, -300, .5); });
  etq('VENDEU POR', 'R$ 110 MI', t, T.v110 - .1, 300, 1210, -.08, TINTA_V); etq('QUER DE VOLTA', 'R$ 129 MI', t, T.o129 - .1, 790, 1210, .07, TINTA_G);
  if (t > T.o129) { seta(400, 1080, 700, 1090, t, T.o129 + .15, TINTA_V); txt('?!', 545, 1110, 110, { font: 'Caveat', al: 'center', col: TINTA_V, a: cl((t - T.o129 - .4) * 4) }); }
  // 1 — ficha da base
  peca(t, S[1][0] - .25, -560, 820, .03, () => { papel(820, 980); clipe(-300, -470); escudo('PAL', 300, -370, 150);
    txt('FICHA DO JOGADOR', -360, -420, 58, { font: 'Anton', col: VERDE }); txt('DANILO DOS SANTOS DE OLIVEIRA', -360, -340, 30, { max: 560 });
    g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(-360, -300, 720, 3);
    const L = [['ORIGEM:', 'BASE DO PALMEIRAS', T.cria - .2], ['APELIDO:', 'CRIA DA ACADEMIA', T.cria + .1], ['TÉCNICO:', 'ABEL FERREIRA', T.abel - .15], ['STATUS:', 'TITULAR', T.abel + .2], ['TÍTULOS:', 'LIBERTADORES 2020', T.lib - .2], ['', 'LIBERTADORES 2021', T.lib + .15]];
    L.forEach(([a, b, t0], k) => { txt(a, -360, -220 + k * 78, 34, { col: '#6b5a3e' }); txt(digita(b, t, t0), -120, -220 + k * 78, 38); });
    marca(-130, -220 + 4 * 78, 470, 50, t, T.lib + .1); marca(-130, -220 + 5 * 78, 470, 50, t, T.lib + .35); });
  carimbo('BICAMPEÃO', -560, 1180, 96, t, T.bi, TINTA_G, -.1);
  // 2 — contrato de venda pro Forest
  peca(t, S[2][0] - .25, 540, -420, -.025, () => { papel(860, 1000); txt('CONTRATO DE TRANSFERÊNCIA', 0, -410, 50, { font: 'Anton', al: 'center', col: INK, max: 760 }); g.fillStyle = 'rgba(0,0,0,.3)'; g.fillRect(-380, -360, 760, 3);
    txt('DATA:', -380, -300, 34, { col: '#6b5a3e' }); txt(digita('13/01/2023', t, T.jan - .1), -230, -300, 40);
    escudo('PAL', -230, -140, 170); seta(-120, -140, 110, -140, t, T.not - .3, INK, 8); escudo('NFO', 230, -140, 170, cl((t - T.not + .3) * 4));
    txt('PALMEIRAS', -230, -20, 30, { al: 'center' }); txt('NOTTINGHAM FOREST', 230, -20, 30, { al: 'center', max: 360, a: cl((t - T.not + .2) * 4) }); txt('INGLATERRA', 230, 22, 26, { al: 'center', col: '#6b5a3e', a: cl((t - T.not) * 4) });
    txt('VALOR:', -380, 110, 34, { col: '#6b5a3e' }); txt(t > T.e20 - .1 ? `€ ${odo(20, t, T.e20 - .1, .5)} MILHÕES` : '', -230, 110, 62, { font: 'Anton' });
    if (t > T.r110 - .15) { marca(-250, 250, 560, 78, t, T.r110 - .15); txt(`≈ R$ ${odo(110, t, T.r110 - .15, .6)} MILHÕES`, -230, 250, 58, { font: 'Anton', col: TINTA_V }); }
    txt(t > T.r110 + .5 ? 'na época' : '', 200, 345, 60, { font: 'Caveat', col: TINTA_V }); });
  circulo(390, -170, 270, 72, t, T.r110 + .1);
  carimbo('VENDIDO', 800, -760, 84, t, T.not + .25, TINTA_V, .14);
  // 3 — Forest -> Botafogo
  peca(t, S[3][0] - .25, 1650, -420, .03, () => { papel(820, 900, '#efe6cf'); txt('TRANSFERÊNCIA • JULHO/2025', 0, -370, 46, { font: 'Anton', al: 'center', max: 720 }); g.fillStyle = 'rgba(0,0,0,.3)'; g.fillRect(-360, -325, 720, 3);
    escudo('NFO', -220, -160, 170); seta(-110, -160, 110, -160, t, T.bra - .2, INK, 8); escudo('BOT', 220, -160, 170, cl((t - T.bot3 + .3) * 4));
    txt('VOLTOU PRO BRASIL', 0, 0, 44, { font: 'Anton', al: 'center', col: VERDE, a: cl((t - T.bra + .2) * 4) });
    txt('PAGO PELO BOTAFOGO:', -360, 130, 32, { col: '#6b5a3e', a: cl((t - T.bot3) * 4) }); if (t > T.e22 - .15) { marca(-370, 240, 560, 78, t, T.e22 - .15); txt(`≈ € ${odo(22, t, T.e22 - .15, .5)} MILHÕES`, -350, 240, 62, { font: 'Anton' }); }
    txt('contrato até 2029', 120, 360, 54, { font: 'Caveat', col: '#444', a: cl((t - T.e22 - .4) * 3) }); });
  // 4 — recorte de jornal: rebaixado
  peca(t, S[4][0] - .2, 1650, 860, -.04, () => { papel(840, 820, '#e7e1d3'); for (let i = 0; i < 9; i++) { g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(-380, 180 + i * 24, i % 3 === 2 ? 380 : 760, 9); }
    txt('ESPORTES', -380, -350, 30, { font: 'Inter', col: '#555' }); txt('BOTAFOGO', 0, -250, 120, { font: 'Anton', al: 'center' }); txt('NA SÉRIE B', 0, -110, 120, { font: 'Anton', al: 'center', col: TINTA_V, a: cl((t - T.serie + .2) * 4) });
    escudo('BOT', 0, 60, 170, 1, 1); });
  carimbo('REBAIXADO', 1650, 900, 110, t, T.caiu + .05, TINTA_V, -.16);
  if (t > T.saida - .3) { txt('Danilo quer sair →', 1500, 1250, 70, { font: 'Caveat', col: '#ffe9a8', a: cl((t - T.saida + .3) * 4) }); }
  // 5 — proposta do Palmeiras
  peca(t, S[5][0] - .25, 540, 2290, .02, () => { papel(860, 960); escudo('PAL', 300, -360, 140); txt('PROPOSTA DO', -380, -410, 44, { font: 'Anton', col: '#6b5a3e' }); txt('PALMEIRAS', -380, -340, 78, { font: 'Anton', col: VERDE });
    txt(digita('€ 15 MILHÕES', t, T.e15 - .1, 30), -380, -190, 56, { font: 'Anton' }); txt(t > T.e15 ? 'em dinheiro' : '', 90, -190, 54, { font: 'Caveat', col: '#555' });
    txt(digita('+ RÔMULO', t, T.rom - .1, 30), -380, -80, 56, { font: 'Anton' }); txt(t > T.rom + .1 ? 'avaliado em € 6 mi' : '', 30, -80, 52, { font: 'Caveat', col: '#555', max: 380 });
    if (t > T.r129 - .5) { g.fillStyle = INK; g.fillRect(-380, 10, 760 * eo(prog(t, T.r129 - .5, .3)), 6); }
    if (t > T.r129 - .15) { marca(-390, 140, 700, 100, t, T.r129 - .15); txt(`≈ R$ ${odo(129, t, T.r129 - .15, .7)} MI`, -370, 140, 96, { font: 'Anton', col: TINTA_G }); } });
  // 6 — o Botafogo pede mais (folha por cima, à direita) + régua da diferença
  peca(t, S[6][0] - .1, 760, 2630, .09, () => { papel(560, 520, '#fff7e0'); escudo('BOT', 190, -170, 120); txt('O BOTAFOGO', -230, -190, 40, { font: 'Anton', col: '#6b5a3e' }); txt('PEDE', -230, -130, 64, { font: 'Anton' });
    txt(t > T.e25 - .1 ? `€ ${odo(25, t, T.e25 - .1, .4)} MI` : '', -230, -10, 84, { font: 'Anton' }); if (t > T.r154 - .15) { marca(-250, 120, 500, 92, t, T.r154 - .15, 'rgba(255,80,80,.45)'); txt(`≈ R$ ${odo(154, t, T.r154 - .15, .6)} MI`, -230, 120, 80, { font: 'Anton', col: TINTA_V }); } });
  if (t > T.r154 + .3) { const u = eo(prog(t, T.r154 + .3, .5)); g.save(); g.translate(250, 2750); g.scale(.9, .9); g.fillStyle = TINTA_G; g.fillRect(-60, -300 * 129 / 154 * u, 90, 300 * 129 / 154 * u); g.fillStyle = TINTA_V; g.fillRect(50, -300 * u, 90, 300 * u); txt('129', -15, 40, 48, { font: 'Anton', al: 'center', col: '#fff' }); txt('154', 95, 40, 48, { font: 'Anton', al: 'center', col: '#fff' }); g.restore();
    txt("faltam R$ 25 mi", 250, 2825, 80, { font: 'Caveat', col: '#ffe9a8', a: cl((t - T.r154 - .7) * 4), al: 'center' }); }
  carimbo('NÃO SOBE', 470, 2030, 92, t, T.nao, TINTA_V, -.1);
  // 7 — fila de interessados (cartões presos com barbante)
  peca(t, S[7][0] - .2, -560, 1950, -.02, () => { papel(700, 150, '#fbfaf6'); txt('NA FILA', 0, 0, 90, { font: 'Anton', al: 'center', col: TINTA_V }); });
  const card = (t0, x, y, r, f, nome) => peca(t, t0, x, y, r, () => { sombra(() => { g.fillStyle = '#fbfaf6'; g.fillRect(-170, -170, 340, 360); }); f(); txt(nome, 0, 140, 46, { font: 'Anton', al: 'center', max: 300 }); g.fillStyle = TINTA_V; g.beginPath(); g.arc(0, -150, 16, 0, 7); g.fill(); });
  card(T.san - .15, -810, 2310, -.06, () => escudo('SAN', 0, -10, 220), 'SANTOS'); card(T.tur - .15, -560, 2390, .04, () => bandeira('TUR', 0, -10, 280), 'TURQUIA'); card(T.rus - .15, -310, 2310, .07, () => bandeira('RUS', 0, -10, 280), 'RÚSSIA');
  // 8 — números de 2026 em post-its em volta da foto
  postit(`${odo(15, t, T.g15 - .1, .5)}`, 'gols em 2026', t, T.g15 - .1, 200, 1130, -.12); postit(`${odo(53, t, T.j53 - .1, .5)}`, 'jogos', t, T.j53 - .1, 880, 1150, .1, '#9be7a6');
}

window.renderAt = (t, dbg) => {
  if (!WOOD) return; const c = camAt(t), [sx, sy] = shakeAt(t); const i = qual(t);
  g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = 'none';
  g.save(); g.translate(540 + sx, 860 + sy); g.rotate(c.r); g.scale(c.z, c.z); g.translate(-c.x, -c.y);
  const pat = g.createPattern(WOOD, 'repeat'); g.fillStyle = pat; g.fillRect(-2400, -2400, 6600, 7400);
  mesa(t); g.restore();
  // luz de luminária + vinheta
  const L = g.createRadialGradient(W * .5, H * .42, 80, W * .5, H * .45, H * .72); L.addColorStop(0, 'rgba(255,220,160,.10)'); L.addColorStop(.55, 'rgba(0,0,0,0)'); L.addColorStop(1, 'rgba(0,0,0,.62)'); g.fillStyle = L; g.fillRect(0, 0, W, H);
  if (i === 4) { g.fillStyle = 'rgba(120,0,0,.16)'; g.fillRect(0, 0, W, H); }
  const tp = g.createLinearGradient(0, 0, 0, 560); tp.addColorStop(0, 'rgba(0,0,0,.75)'); tp.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = tp; g.fillRect(0, 0, W, 560);
  const bt = g.createLinearGradient(0, 1250, 0, H); bt.addColorStop(0, 'rgba(0,0,0,0)'); bt.addColorStop(1, 'rgba(0,0,0,.7)'); g.fillStyle = bt; g.fillRect(0, 1250, W, H - 1250);
  // HUD: chip do dossiê + títulos por bloco
  etiqueta('DOSSIÊ • DANILO', 300, 250, 40, t, -1, COL.amarelo, COL.noite, 420); tx(`${String(Math.min(i + 1, 10)).padStart(2, '0')} / 10`, 900, 250, 40, { font: 'Inter', col: '#fff', a: .85 });
  const H1 = (s, t0, o = {}) => sobe(s, 540, 360, 104, t, t0, o), H2 = (s, t0, o = {}) => sobe(s, 540, 470, 84, t, t0, o);
  if (i === 0) { H1('VENDEU POR R$ 110 MI', -1, { col: '#fff' }); if (t > T.ag - .2) H2('E QUER DE VOLTA POR 129?', T.ag - .2, { col: COL.amarelo }); }
  else if (i === 1) { H1('CRIA DA ACADEMIA', S[1][0]); H2('2X LIBERTADORES', T.bi, { col: COL.verde }); }
  else if (i === 2) { H1('JANEIRO DE 2023', S[2][0]); H2('VENDIDO PRA INGLATERRA', T.not, { col: COL.amarelo }); }
  else if (i === 3) { H1('2025: VOLTA AO BRASIL', S[3][0]); }
  else if (i === 4) { H1('O BOTAFOGO CAIU', S[4][0], { col: '#ff6b6b' }); H2('E ELE QUER SAIR', T.saida - .2); }
  else if (i === 5) { H1('A PROPOSTA', S[5][0]); H2('€ 15 MI + RÔMULO', T.e15, { col: COL.verde }); }
  else if (i === 6) { H1('O BOTAFOGO QUER', S[6][0]); H2('R$ 154 MI', T.r154 - .1, { col: '#ff6b6b' }); }
  else if (i === 7) { H1('TEM FILA', S[7][0], { col: COL.amarelo }); }
  else if (i === 8) { H1('DANILO EM 2026', S[8][0]); H2('BOTAFOGO + SELEÇÃO', T.sel - .2, { col: COL.amarelo }); }
  else { H1('VALE R$ 154 MI', S[9][0] + .1, { col: '#fff' }); H2('PRA TRAZER O CRIA?', T.cria9 - .2, { col: COL.amarelo });
    const bt2 = (s, x, col, t0) => { if (t < t0) return; const u = back(prog(t, t0, .25)); g.save(); g.translate(x, 900); g.rotate(x < 540 ? -.06 : .06); g.scale(u, u); g.fillStyle = col; g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 30; g.beginPath(); g.roundRect(-190, -110, 380, 220, 30); g.fill(); g.restore(); if (u > .9) tx(s, x, 905, 150, { col: '#fff', seco: 1 }); };
    bt2('SIM', 310, '#12a454', T.sim - .15); bt2('NÃO', 770, '#d7263d', T.naoC - .15); if (t > T.sim - .4) etiqueta('COMENTA AQUI 👇', 540, 1110, 54, t, T.sim - .4, '#fff', COL.noite, 600); }
  // créditos pequenos
  if (i === 0 || i === 1 || i === 8) tx('Foto: SOCCER DIGITAL / Wikimedia Commons (domínio público)', 540, 1545, 22, { font: 'Inter', a: .75, max: 860 });
  if (t > FIM - 2.6) tx('Spy Glass, Kevin MacLeod (incompetech.com) CC BY 4.0', 540, 1580, 20, { font: 'Inter', a: .75, max: 860 });
  flash(t, S.slice(1).map(q => q[0] - .08), '255,250,235', .18, .1); flash(t, [T.v110 - .1, T.caiu + .05, T.nao], '255,235,220', .4, .12);
  legenda(caps, t); if (dbg) guia(); };
HITS.push(T.v110 - .1 + .1, T.o129, T.caiu + .1, T.nao + .1, T.bi + .1, T.not + .3);
