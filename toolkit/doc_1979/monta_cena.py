"""Gera cena.js: reaproveita peças do motor do filme (ese_filme/real_filme/cena.js) + cenas novas (cenas79.js)."""
import re,os
H=os.path.dirname(os.path.abspath(__file__));L=open(H+"/../ese_filme/real_filme/cena.js",encoding="utf-8").read().split("\n");ln=lambda n:L[n-1]
def sub(s,a,b,n=1):
    assert a in s,a[:60]; return s.replace(a,b) if n==0 else s.replace(a,b,n)
N=open(H+"/cenas79.js",encoding="utf-8").read().split("//@@")   # partes: topo, monta, cenas, fim
P=[ln(2).replace("sombra, scene","sombra, scene, silhueta"),N[0]]+[ln(i) for i in range(7,20)]+[ln(22),ln(28),ln(29)]
P.append(N[1].replace("/*L31-33*/","\n".join(ln(i) for i in (31,32,33))).replace("/*L37*/",ln(37)).replace("/*L51*/",ln(51).replace("0x12e07a, 1, .55","0x0fae62, 1, .22")).replace("/*L84*/",ln(84)))
P+=[ln(i) for i in (88,89,91,92,93,94,95,96,97,98,99,100)]
P+=[ln(188),ln(189),ln(190),ln(191),ln(192),ln(202),ln(212)]
la=[ln(i) for i in range(108,130)]
la[0]=re.sub(r"casa = p\.casa, home = .*?, away =","home = p.home, away =",la[0]); la[1]=sub(la[1],"['a18', 'c7', 'c12', 'e7'].includes(s.id)","!!p.chuva"); la[1]=sub(la[1],"home === 'RMA' ? CC[away] : '#f4f7f5'","'#f4f7f5'")
la[0]=sub(la[0],"dt = p.tipo","dt = p.longe ? .95 : p.tipo"); la[4]=sub(la[4],"const K0 = p.tipo","const K0 = p.longe ? [[7 * mir, -8], [3 * mir, -23.5]] : p.tipo")+" const FK = cl((TK - T0) / 2.5, 1, p.tipo === 'contra' ? 1.6 : 2.6); if (p.tipo === 'chute' || p.tipo === 'contra') { K0[0][0] = lerp(K0[1][0], K0[0][0], FK); K0[0][1] = lerp(K0[1][1], K0[0][1], FK); }"; la[19]=sub(la[19],"p.atk === 'RMA' || c < .9","c < 2.4")
la[21]="""  fx.hud = () => { placar(home, away, q[0], q[1], p.sub, t, s.a - .02, p.atk === 'PAL' ? V1 : '#ff5a66'); etiqueta('RECRIAÇÃO EM 3D', 1730, 1046, 26, t, s.ini, 'rgba(255,255,255,.78)', COL.noite, 400); if (after > 0 && after < 1.5) carimbo('GOL!', 960, 352, 128, t, TP, COL.amarelo, -.05); if (after > .35 && p.nome && !(p.fimnome && t > W_(s, p.fimnome))) carimbo2(p.nome, 960, 800, 84, t, TP + .35, p.atk === 'PAL' ? COL.verde : '#ff5a66', p.atk === 'PAL' ? COL.noite : '#fff'); }; }"""
P+=la
go="const goleada = "+re.sub(r"^\s*goleada\(t, s, p\) \{","(t, s, p) => {",ln(177))+"\n"+ln(178)
go=sub(go,"(p.n - 1)","(ts.length - 1)");go=sub(go,"p.seed % 3","0");
PEN="""const tzp = W_(s, p.wz), T1p = ts[0]; if (t < T1p - 1.15) { const k = tzp - .5, c = prog(t, k, .5), a = t - tzp, B = BL[0]; HITS = [[tzp, 0, 0, .6]]; fx.hit = [tzp]; BL.forEach((q, i) => { q.visible = i === 0; }); B.position.set(lerp(0, 2.7, c), a > 0 ? Math.max(.13, 1.1 * (1 - cl(a / .5) ** 2)) : lerp(.13, 1.1, c), lerp(-41.4, -52.4, c)); B.rotation.x = Math.min(t, tzp + .5) * 12 * (t > k ? 1 : 0); som(B.position.x, B.position.z, .35); const cor = eo(prog(t, k - 1.0, .95)), cel = a > .15 ? a - .15 : 0; const zx = lerp(-1.7, -.25, cor) - 3.0 * cel, zz = lerp(-36.6, -40.6, cor) + 2.2 * cel; posa(TB[0], { x: zx, z: zz, d: cel ? -.5 : Math.PI - .3, run: (t > k - 1 && t < k - .06) || cel ? .85 : .08, ph: t * 11, chuta: t > k - .3 && t < k + .35 ? eio(prog(t, k - .1, .18)) : null, abre: cel ? .95 : 0 }); som(zx, zz); [[-7, -34], [7.5, -33.5], [-10.5, -33], [12, -37]].forEach(([x, z], i) => { const m = i % 2 ? TB[i] : TA[i]; posa(m, { x, z, d: Math.PI, run: .08, ph: t * 6 + i, abre: i % 2 && cel ? .9 : 0 }); som(x, z); }); const gd = eio(prog(t, k + .02, .45)); posa(GK, { x: -1.7 * gd, z: -50.6, d: 0, abre: gd, tomba: -.55 * gd, y: .5 * Math.sin(gd * Math.PI) }); som(-1.7 * gd, -50.6); const u = prog(t, s.ini, T1p - 1.15 - s.ini); look(t, [lerp(5.2, 3.6, sm(u)), lerp(2.6, 2.1, u), lerp(-32.2, -34.2, sm(u))], [0, 1.5, -49], 50, .4); fx.hud = () => { placar('FLA', 'PAL', t < tzp ? 0 : 1, 1, p.sub, t, t < tzp ? s.a : tzp - 9); etiqueta('RECRIAÇÃO EM 3D', 1730, 1046, 26, t, s.ini, 'rgba(255,255,255,.78)', COL.noite, 400); if (t > tzp + .1) carimbo('ZICO, DE PÊNALTI', 960, 400, 110, t, tzp + .1, '#ff5a66', -.03); }; return; } """
j=go.index("let feitos = 0;");go=go[:j]+PEN+go[j:]
i=go.rindex("fx.hud = () =>")
go=sub(go[:i],"const k = String(feitos)","const k = String(feitos + 1)")+"""fx.hud = () => { const tz = W_(s, p.wz); if (t < tz) placar('FLA', 'PAL', 0, 1, p.sub, t, s.a); else placar('FLA', 'PAL', 1, 1 + feitos, p.sub, t, tz - 9); etiqueta('RECRIAÇÃO EM 3D', 1730, 1046, 26, t, s.ini, 'rgba(255,255,255,.78)', COL.noite, 400); if (t > tz && t < T1 - .5) carimbo('ZICO, DE PÊNALTI', 960, 470, 110, t, tz, '#ff5a66', -.03); if (feitos) carimbo2(p.nomes[feitos - 1], 960, 800, 84, t, ts[feitos - 1] + .1, COL.verde); }; };"""
P.append(go)
cap=ln(217);P+=[cap,N[2],N[3]]
open(H+"/cena.js","w",encoding="utf-8").write("\n".join(P));print("ok",sum(map(len,P)))
