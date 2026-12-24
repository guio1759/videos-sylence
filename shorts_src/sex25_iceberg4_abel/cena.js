// SEX 25/12 12:30 — ICEBERG #4: ABEL FERREIRA. Iceberg 2D como âncora (aparece no início e antes do nível 5), câmera e céu escurecendo a cada nível.
// Fontes no scripts.py (Wikipedia, Record 2015, O Povo/Band 08/2025, A Bola/A Crítica 12/2026).
import { THREE, g, W, H, COL, cam, cl, lerp, prog, eo, back, estadio, clima, escudo, texto3d, OURO, PRATA, VERM, fontes, pose, particulas, fumaca, poeira, tremor, queda, tx, sobe, legenda, filma, flash, guia, proj, placa, imagem, cobre, silhueta, roteiro, etiqueta, faixa, carimbo, recorte, barras } from 'kit';
import D from './caps.json'; const { S, caps, em, qual } = roteiro(D), FIM = D.total, PA = '#12d46a';
const T = { n13: em(0, '13'), fora0: em(0, 'fora'), ice: em(1, 'iceberg'), fundo: em(1, 'fundo'), desce: em(1, 'desce'),
  n2020: em(2, '2020'), tres: em(2, 'tres'), breno: em(2, 'breno'), m99: em(2, '99'), a48: em(3, '48'), d22: em(3, '22'), pen: em(3, 'penafiel'),
  lat: em(4, 'lateral'), j296: em(4, '296'), g7: em(4, '7'), spo: em(4, 'sporting'), g2: em(4, 'gols', 1), base: em(5, 'base'), brig: em(5, 'brigado'), braga: em(5, 'braga'),
  ult: em(6, 'ultimo'), esq: em(6, 'esquecer'), d6: em(7, '6'), cor: em(7, 'corinthians'), casa: em(7, 'casa'), fora: em(7, 'fora'),
  fla: em(8, 'flamengo'), lima: em(8, 'lima'), nen: em(8, 'nenhum'), leila: em(9, 'leila'), pau: em(9, 'paulista'), lib: em(9, 'libertadores'), cdb: em(9, 'copa'), t13: em(9, '13'), ning: em(9, 'ninguem'),
  sim: em(10, 'sim'), nao: em(10, 'nao') };
const HITS = [[T.n13, 2.6, 3, 1], [T.fora0, 0, 3, 1.2], [T.m99, 2.6, 3, .8], [T.a48, -2.6, 3, .8], [T.g7, 2.8, 3, .8], [T.brig, 0, 3, .7], [T.cor, 2.6, 3, 1.2], [T.fora, 0, 3, 1.3], [T.fla, 2.6, 3, 1], [T.t13, 2.6, 3, 1.3]];
// cores dos níveis: do gelo claro ao fundo escuro
const LV = [['#8fe3ff', '#d8f6ff', '#051a26'], ['#4fb6f0', '#cdeeff', '#04131f'], ['#2a7fd0', '#bcd8ff', '#030c18'], ['#1f4fa0', '#9fb8ff', '#020812'], ['#ff3b3b', '#ffd0d0', '#140205']];
const NIV = ['NÍVEL 1', 'NÍVEL 2', 'NÍVEL 3', 'NÍVEL 4', 'NÍVEL 5'];
let E, J, N, F, papel, chuva;
(async () => { await fontes(); estadio();
  E = { pal: await escudo('logos/PAL.png', 8.6, 0xe4e9ee), scp: await escudo('logos/SCP.png', 8.2, 0xd9dde4), bra: await escudo('logos/BRA.png', 8.2, 0xd9dde4), cor: await escudo('logos/COR.png', 8.6, 0xd9dde4), fla: await escudo('logos/FLA.png', 8.6, 0xd9dde4), san: await escudo('logos/SAN.png', 3.2, 0xd9dde4), pal2: await escudo('logos/PAL.png', 3.2, 0xe4e9ee) };
  J = { abel: await recorte('fotos/abel_cut.png', 11.5), abel2: await recorte('fotos/abel2_cut.png', 10.5) };
  N = {}; for (const [k, s, m] of [[13, 6.2, OURO], [99, 5.4, OURO], [48, 5.6, OURO], [296, 4.4, PRATA], [7, 6, VERM], [2025, 4.2, VERM], ['13b', 6.6, OURO]]) N[k] = texto3d(k === 99 ? "99'" : String(k).replace('b', ''), s, m);
  const im = { taca: await imagem('fotos/libta2.jpg') };
  F = { taca: placa(5.4, 7.2, (x, w, h) => cobre(x, im.taca, w, h, .5, .45, .85), 0xe0b070),
    lock: placa(6.2, 7.6, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#3a0a10'); gr.addColorStop(1, '#05070a'); x.fillStyle = gr; x.fillRect(0, 0, w, h);
      silhueta(x, w / 2, h * .12, h * .7, 'rgba(0,0,0,.85)'); x.fillStyle = COL.vermelho; x.font = `${h * .3}px Anton`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('?', w / 2, h * .38);
      x.fillStyle = 'rgba(5,8,10,.85)'; x.fillRect(0, h * .8, w, h * .2); x.fillStyle = '#fff'; x.font = `${h * .085}px Anton`; x.fillText('NÍVEL 5', w / 2, h * .9); }, 0xff6060) };
  papel = particulas(380, 'papel'); papel.cores([PA, '#fff', '#ffd54a']); chuva = particulas(520); chuva.cores(['#ff6a6a', '#ff9a9a']); window.ready = true; })();
const all = () => [...Object.values(E), ...Object.values(J), ...Object.values(N), ...Object.values(F)].forEach(o => pose(o, { v: false })), bob = t => .1 * Math.sin(t * 2.1);
const look = (t, p, q) => { const [sx, sy] = tremor(t, HITS, .4); cam.fov = 55; cam.updateProjectionMatrix(); cam.position.set(p[0] + sx, p[1] + sy * .6, p[2]); cam.lookAt(q[0] + sx * .4, q[1] + sy * .4, q[2]); };
const cai = (o, t, t0, x, z, s, y1, ry = 0) => { const y = queda(t, t0, y1, 16 + y1); if (y !== null) pose(o, { x, y, z, s, ry: ry + .08 * Math.sin(t * 2) }); };
const gira = (o, t, t0, x, y, s, z = 0) => { const e = eo(prog(t, t0 - .05, .4)); pose(o, { x, y: y + bob(t), z, s: s * (.7 + .3 * e), ry: .14 * Math.sin(t * .8) + 1.3 * (1 - e) }); };
const esc = (o, t, t0, x, y, s, z = 0) => { gira(o, t, t0, x, y, s, z); o.userData.sm.uniforms.t.value = t; o.userData.sm.uniforms.k.value = 1; };
// câmera "descendo": quanto mais fundo o nível, mais baixa e mais de cima pra baixo
const arco = (t, a, u, d, lv = 0, y = 6) => { const e = eo(prog(t, a, .4)); look(t, [2 - 3.6 * u + 3 * (1 - e), 3.8 + 2.4 * lv * (1 - .5 * e) - 1.2 * u, d + 3 * (1 - e) - 1.4 * u], [0, y - .25 * lv, 0]); };
const cred = s => tx(s, 540, 1530, 22, { font: 'Inter', a: .8, max: 860 });
// iceberg 2D (âncora): ponta acima da linha d'água e 5 faixas cada vez mais escuras
function iceberg(t, a, hl, pulsa) { const y0 = 640, bh = 92, e = eo(prog(t, a, .5)); g.save(); g.globalAlpha = e; g.translate(0, (1 - e) * 60);
  g.fillStyle = 'rgba(10,40,70,.55)'; g.fillRect(100, y0, 880, bh * 5 + 30); // água
  g.fillStyle = '#f4fbff'; g.beginPath(); g.moveTo(400, y0); g.lineTo(470, y0 - 120); g.lineTo(520, y0 - 175); g.lineTo(565, y0 - 130); g.lineTo(600, y0 - 150); g.lineTo(680, y0); g.closePath(); g.fill();
  tx('O QUE TODO MUNDO SABE', 820, y0 - 40, 30, { col: '#e8f6ff', seco: 1 });
  const cor = ['#bfeeff', '#7fcdf2', '#3f8fd0', '#1f4f96', '#3a0c14'];
  for (let k = 0; k < 5; k++) { const ya = y0 + k * bh, yb = ya + bh, wa = 150 + k * 40, wb = 150 + (k + 1) * 40, on = k === hl; g.fillStyle = cor[k]; g.beginPath(); g.moveTo(540 - wa, ya + 2); g.lineTo(540 + wa, ya + 2); g.lineTo(540 + wb, yb); g.lineTo(540 - wb, yb); g.closePath(); g.fill();
    if (on) { g.lineWidth = 7; g.strokeStyle = k === 4 ? (pulsa ? `rgba(255,59,59,${.6 + .4 * Math.sin(t * 9)})` : COL.vermelho) : COL.amarelo; g.stroke(); }
    tx(k === 4 ? 'NÍVEL 5 • ???' : NIV[k], 540, ya + bh / 2 + 4, 44, { col: k < 2 ? COL.noite : k === 4 ? COL.vermelho : '#fff', seco: 1 }); }
  g.fillStyle = 'rgba(255,255,255,.75)'; for (let i = 0; i < 9; i++) { g.beginPath(); g.arc(120 + i * 105 + 20 * Math.sin(t * 2 + i), y0, 4, 0, 7); g.fill(); } // espuma na linha d'água
  if (hl >= 0) { const y = y0 + hl * bh + bh / 2, x = 540 - (150 + (hl + .5) * 40) - 60 + 10 * Math.sin(t * 6); g.fillStyle = hl === 4 ? COL.vermelho : COL.amarelo; g.beginPath(); g.moveTo(x + 40, y); g.lineTo(x, y - 26); g.lineTo(x, y + 26); g.closePath(); g.fill(); }
  g.restore(); }
window.renderAt = (t, dbg) => {
  all(); const i = qual(t), [a] = S[i], prox = S[i + 1] ? S[i + 1][0] - .06 : FIM, u = (t - a) / (prox - a); let fc = [PA, '#d6ffe6', .2], pp = false, rain = false, hud = () => {}, cap = -1;
  if (i === 0) { // gancho: Abel + 13 dourado; no "Fora, Abel" o estádio vira vermelho e carimba
    const fz = t > T.fora0 - .05; clima(fz ? COL.vermelho : PA, fz ? '#801010' : PA, fz ? '#ffd0d0' : '#bfffd9', fz ? '#2a0306' : '#04301a', 1); fc = fz ? [COL.vermelho, '#400', .26] : fc;
    pose(J.abel, { x: -2.3, y: 0, s: 1.02 + .04 * u }); pose(N[13], { x: 2.7, y: 3.8 + bob(t), z: 3, s: .78, ry: -.25 + .15 * Math.sin(t) });
    look(t, [lerp(3.4, 1.4, eo(t / 1.2)), lerp(5.2, 4.4, eo(t / 1.2)), lerp(13, 25, eo(t / 1.3)) - 1.2 * u], [lerp(2.4, .6, eo(t / 1.2)), 6, 0]);
    hud = () => { etiqueta('ICEBERG #4 • ABEL FERREIRA', 540, 250, 50, t, -1, COL.verde, COL.noite, 820); sobe('13 TAÇAS', 540, 380, 170, t, -.6, { col: COL.amarelo }); etiqueta('PELO PALMEIRAS', 540, 520, 58, t, -1, '#fff', COL.noite);
      carimbo('"FORA, ABEL!"', 540, 1190, 120, t, T.fora0, COL.vermelho, -.06); }; }
  else if (i === 1) { // o iceberg inteiro; a seta desce pelas faixas
    clima('#8fe3ff', '#2a7fd0', '#d8f6ff', '#03101c', .7); fc = ['#8fe3ff', '#bfefff', .14]; look(t, [Math.sin(u * 2) * 2, 6 - 2 * u, 31], [0, 7 - 2 * u, 0]);
    hud = () => { sobe('ICEBERG DO ABEL', 540, 330, 120, t, a + .05, { col: '#bfefff' }); iceberg(t, a + .2, t > T.fundo ? Math.min(4, Math.floor((t - T.fundo) / .45)) : -1);
      if (t > T.fundo) etiqueta('QUANTO MAIS FUNDO, MENOS GENTE SABE', 540, 1190, 52, t, T.fundo, COL.amarelo, COL.noite, 840); }; }
  else if (i === 2) { cap = 0; const [ca, cb, sk] = LV[0]; clima(ca, PA, cb, sk, 1); fc = [ca, cb, .16]; gira(F.taca, t, a, -2.6, 5.6, .9); cai(N[99], t, T.m99, 2.6, 3, .72, 4.4, -.14); arco(t, a, u, 25.5, 0);
    hud = () => { sobe(t < T.tres ? 'CHEGOU EM OUT/2020' : 'LIBERTADORES 2020', 540, 380, t < T.tres ? 110 : 120, t, t < T.tres ? a + .2 : T.tres - .1, { col: '#bfefff' });
      if (t < T.tres) etiqueta('QUASE DESCONHECIDO', 540, 500, 50, t, T.n2020 + .3, '#fff', COL.noite);
      else { etiqueta('3 MESES DEPOIS • JAN/2021, MARACANÃ', 540, 500, 44, t, T.tres, '#fff', COL.noite, 820); }
      if (t > T.breno - .1) { const e = back(prog(t, T.breno - .1, .3)); g.save(); g.globalAlpha = cl(e); g.fillStyle = 'rgba(8,14,20,.9)'; g.beginPath(); g.roundRect(170, 1130, 740, 110, 20); g.fill(); g.restore();
        tx('SANTOS  0 x 1  PALMEIRAS', 540, 1188, 58, { a: cl(e), seco: 1 }); }
      if (t > T.m99) etiqueta('GOL DO BRENO LOPES', 540, 1300, 56, t, T.m99 + .05, COL.amarelo, COL.noite, 700); cred('Taça da Libertadores • Foto: Alexandre M. B. Berwanger, CC0 (Wikimedia Commons)'); }; }
  else if (i === 3) { cap = 1; const [ca, cb, sk] = LV[1]; clima(ca, PA, cb, sk, .95); fc = [ca, cb, .16]; const e = eo(prog(t, a - .04, .35)); pose(J.abel, { x: 2.4 + 10 * (1 - e), y: 0, s: .98 }); cai(N[48], t, T.a48, -2.6, 3, .72, 4.4, .14); arco(t, a, u, 25.5, 1);
    hud = () => { sobe('FEZ 48 ANOS', 540, 380, 150, t, a + .25, { col: '#bfefff' }); etiqueta('22 DE DEZEMBRO DE 1978', 540, 1190, 62, t, T.d22, COL.amarelo, COL.noite, 800); etiqueta('PENAFIEL • NORTE DE PORTUGAL', 540, 1300, 54, t, T.pen, '#fff', COL.noite, 800); cred('Abel Ferreira em 2022 • Foto: SOCCER DIGITAL, CC BY-SA 4.0 (Wikimedia Commons)'); }; }
  else if (i === 4) { cap = 2; const [ca, cb, sk] = LV[2]; clima(ca, '#0a8a4a', cb, sk, .9); fc = [ca, '#0a8a4a', .18]; esc(E.scp, t, a, -2.7, 5.6, .78, -1);
    if (t < T.g7 - .2) cai(N[296], t, T.j296, 2.6, 3, .62, 4.4, -.14); else cai(N[7], t, T.g7, 2.7, 3, .74, 4.4, -.14); arco(t, a, u, 26, 2);
    hud = () => { sobe('LATERAL-DIREITO', 540, 380, 130, t, T.lat - .2, { col: '#bcd8ff' }); 
      etiqueta('296 JOGOS, SÓ 7 GOLS', 540, 1190, 62, t, T.g7, COL.amarelo, COL.noite, 800); etiqueta('SPORTING: 2 GOLS EM 5 TEMPORADAS', 540, 1300, 52, t, T.g2, '#fff', COL.noite, 820); }; }
  else if (i === 5) { cap = 3; const [ca, cb, sk] = LV[3]; clima(ca, '#0a5a3a', cb, sk, .85); fc = [ca, '#08304a', .2]; const br = t > T.braga - .1;
    if (!br) esc(E.scp, t, a, 0, 6, .8, -1); else esc(E.bra, t, T.braga - .1, 0, 6, .8, -1); arco(t, a, u, 26, 3);
    hud = () => { sobe(br ? 'RECOMEÇO NO BRAGA B' : 'TÉCNICO NO SPORTING B', 540, 380, 104, t, br ? T.braga - .1 : a + .2, { col: '#9fb8ff' });
      carimbo('SAIU BRIGADO COM A DIRETORIA', 540, 1190, 64, t, T.brig, COL.vermelho, -.05); }; }
  else if (i === 6) { // re-gancho: volta o iceberg, o nível 5 pisca vermelho
    clima('#5a0a12', '#1a0306', '#ffb0b0', '#070103', .55); fc = ['#5a0a12', '#200', .24]; look(t, [Math.sin(u * 2) * 1.5, 3.4 - 1.2 * u, 30], [0, 5, 0]);
    hud = () => { sobe('O NÍVEL MAIS FUNDO', 540, 380, 120, t, a + .1, { col: COL.vermelho }); iceberg(t, a - .3, 4, true); etiqueta('O QUE O PALMEIRENSE QUER ESQUECER', 540, 1190, 54, t, T.esq - .3, COL.vermelho, '#fff', 840); }; }
  else if (i === 7) { cap = 4; const [ca, cb, sk] = LV[4]; clima(ca, '#300', cb, sk, 1); fc = [ca, '#300', .26]; rain = true; pose(J.abel2, { x: -2.6, y: 0, z: 1, s: 1 }); if (t > T.cor - .25) cai(E.cor, t, T.cor, 2.8, -1, .72, 5.6, -.2), E.cor.userData.sm.uniforms.t.value = t, E.cor.userData.sm.uniforms.k.value = 1; arco(t, a, u, 26, 4, 6.5);
    hud = () => { sobe('6 DE AGOSTO DE 2025', 540, 380, 110, t, a + .3, { col: COL.vermelho }); etiqueta('COPA DO BRASIL • ALLIANZ PARQUE', 540, 500, 46, t, T.cor - .1, '#fff', COL.noite, 820);
      if (t > T.casa - .15) { const e = back(prog(t, T.casa - .15, .3)); g.save(); g.globalAlpha = cl(e); g.fillStyle = 'rgba(8,14,20,.9)'; g.beginPath(); g.roundRect(150, 1130, 780, 110, 20); g.fill(); g.restore(); tx('PALMEIRAS  0 x 2  CORINTHIANS', 540, 1188, 56, { a: cl(e), seco: 1 }); }
      carimbo('"FORA, ABEL!"', 540, 1295, 88, t, T.fora, COL.vermelho, -.06); cred('Abel Ferreira em 2024 • Foto: NullReason, CC BY-SA 4.0 (Wikimedia Commons)'); }; }
  else if (i === 8) { cap = 4; const [ca, cb, sk] = LV[4]; clima('#b01020', '#300', cb, sk, .9); fc = ['#b01020', '#300', .24]; rain = true; pose(J.abel2, { x: -2.6, y: 0, z: 1, s: 1 }); if (t > T.fla - .25) cai(E.fla, t, T.fla, 2.8, -1, .72, 5.6, -.2), E.fla.userData.sm.uniforms.t.value = t, E.fla.userData.sm.uniforms.k.value = 1; arco(t, a, u, 26, 4, 6.5);
    hud = () => { sobe('FINAL DA LIBERTADORES', 540, 380, 110, t, a + .1, { col: COL.vermelho }); etiqueta('LIMA • NOVEMBRO DE 2025', 540, 500, 46, t, T.lima, '#fff', COL.noite, 700);
      if (t > T.fla) { const e = back(prog(t, T.fla, .3)); g.save(); g.globalAlpha = cl(e); g.fillStyle = 'rgba(8,14,20,.9)'; g.beginPath(); g.roundRect(150, 1130, 780, 110, 20); g.fill(); g.restore(); tx('FLAMENGO  1 x 0  PALMEIRAS', 540, 1188, 56, { a: cl(e), seco: 1 }); }
      carimbo('2025: ZERO TÍTULOS', 540, 1295, 80, t, T.nen, COL.vermelho, -.05); }; }
  else if (i === 9) { // a virada: a luz volta, papel picado, 13 dourado
    const ok = t > T.pau - .1; clima(ok ? COL.amarelo : '#4a5a6a', PA, '#fff3c4', ok ? '#13300a' : '#0a0f14', ok ? 1 : .6); fc = ok ? [PA, '#ffd54a', .2] : ['#4a5a6a', '#223', .18]; pp = ok;
    pose(J.abel, { x: -2.4, y: 0, s: 1 }); if (t > T.t13 - .2) cai(N['13b'], t, T.t13, 2.6, 3, .74, 4.4, -.14); else if (t < T.pau - .2) esc(E.pal, t, a + .1, 2.8, 6, .62, -2); arco(t, a, u, 26, 0);
    hud = () => { sobe(t < T.t13 ? 'A LEILA RENOVOU' : '13 TAÇAS', 540, 330, t < T.t13 ? 130 : 170, t, t < T.t13 ? a + .1 : T.t13 - .05, { col: t < T.t13 ? '#fff' : COL.amarelo });
      if (t < T.t13) [['PAULISTA 2026', T.pau], ['LIBERTADORES 2026 (TETRA)', T.lib], ['COPA DO BRASIL 2026', T.cdb]].forEach(([s, t0], k) => etiqueta(s, 540, 1075 + 105 * k, 56, t, t0, k === 1 ? COL.amarelo : COL.verde, COL.noite, 820));
      else carimbo('RECORDE NO PALMEIRAS', 540, 1190, 90, t, T.ning, COL.verde, -.05); }; }
  else { clima(PA, COL.amarelo, '#fff3d6', '#0d1f16', 1); pose(J.abel, { x: -2.4, y: 0, z: -1, s: 1.04 }); esc(E.pal, t, a, 3, 5.4, .6, -2); arco(t, a, u, 26, 0);
    hud = () => { sobe('A LEILA ACERTOU', 540, 290, 110, t, a + .2); sobe('EM SEGURAR O ABEL?', 540, 410, 100, t, a + .35, { col: COL.amarelo }); etiqueta('A) SIM', 300, 1240, 84, t, T.sim - .1, COL.verde, COL.noite, 370); etiqueta('B) NÃO', 780, 1240, 84, t, T.nao, COL.vermelho, '#fff', 370);
      ['Fotos (Wikimedia Commons): Abel Ferreira: SOCCER DIGITAL e NullReason, CC BY-SA 4.0 • Taça: A. M. B. Berwanger, CC0', 'Música: Ouroboros e Lasting Hope, Kevin MacLeod (incompetech.com) CC BY 4.0'].forEach((s, k) => tx(s, 540, 1560 + 32 * k, 20, { font: 'Inter', a: .75, max: 860 })); }; }
  fumaca(t, ...fc); poeira(t, HITS); papel.upd(t, pp, 0, 0); chuva.upd(t, rain, 0); filma(t);
  flash(t, S.slice(1).map(q => q[0] - .06).concat([T.tres - .1, T.braga - .1, 1.2]), '255,255,255', .25, .1); flash(t, [T.fora0, T.fora, T.t13, T.pau - .1], '255,240,200', .55);
  hud(); if (cap >= 0) { barras(5, cap, u, [LV[0][0], LV[1][0], '#7fb0ff', '#9fb8ff', COL.vermelho][cap]); tx(NIV[cap], 100, 272, 44, { al: 'left', col: cap === 4 ? COL.vermelho : '#fff', seco: 1 }); }
  legenda(caps, t, (i === 1 || i === 6) ? 1430 : undefined); if (dbg) guia(); };
