# Arena 3D — "100 ANIMAIS ENTRAM, SÓ 1 SAI" (Rankeado BR, dom 13/12/2026 18:00)
Decisões do usuário (05/12): 3D estilo game (low-poly), animais BRIGANDO; 100 na arena mas o espectador escolhe entre 20
(lista em especies.py, pick=True, com macaco e barata); lutas = dados reais dão as chances + simulação com zebra;
"o vídeo mais foda de todos os tempos". Estilo do protótipo aprovado ("ok").

## Estado (05/12)
- [x] three.js + Chromium headless (SwiftShader) funciona: captura.js renderiza 1080p a ~0,31 s/frame (12 min ≈ 2 h).
- [x] especies.py → especies.json: 100 animais (peso, vel, arma, molde, visual). 20 escolhíveis.
- [x] animais.js: moldes quad (pelagem por textura: listras/rosetas/manchas), reptil, primata, humano, ave, cobra (poseCobra), inseto, tartaruga, foca, canguru; build(e).
- [x] galeria.html (?m=pick = os 20 em 5×4 grandes; ?p=0/1 = 50 por página) — base da TELA DE ESCOLHA.
- [ ] sim.py: torneio com sementes; força = peso^0.5 × arma × (vel fator); P(A vence) = Fa^k/(Fa^k+Fb^k), k≈1.6; insetos/pequenos podem "passar despercebidos" na pancadaria (barata sobrevive mais que o esperado = piada recorrente).
       Escolher semente com boas viradas (favorito cai cedo, barata vai longe, final épica).
- [ ] Rodadas: R1 PANCADARIA GERAL 100→50 (todos na arena, brigas simultâneas, câmera voando, destaques dos 20);
       R2 50→25 duelos rápidos em montagem; R3 25→12; R4 12→6 (+ evento surpresa: repescagem/chuva/fogo?); R5 6→3; FINAL 3→1 (todos contra todos).
       HUD: SOBREVIVENTES N + "DOS 20: X VIVOS" + escada 100›50›25›12›6›3›1. NUNCA lista cortada na tela.
- [ ] cena de luta: golpes por molde (bote/mordida/patada/chifrada/coice/rabada/picada/abraço de urso), câmera lenta no golpe decisivo, flash, poeira, tremida, eliminado fica cinza e cai.
- [ ] roteiro + voz (Chirp 3 HD Sadaltager), trilha Kevin MacLeod, sfx (assets/sfx) + torcida, thumb, revisão de frames/som.

## V3 (decisão do usuário 05/12 à noite, depois de ver o vídeo 3D):
- NÃO é tudo 3D: fotos REAIS dos animais (Wikimedia Commons, com crédito) na abertura, tela de escolha dos 20, cards, placares e
  eliminações, com animação 2D caprichada (motion graphics). 3D SÓ nas LUTAS, com a foto real de cada lutador no canto.
- Formato: torneio 100→50→25→12→6→3→1 em DUELOS; cada duelo SORTEIA a prova:
  LUTA (3D; chance pela força: peso, arma, velocidade), CORRIDA (km/h real), FÔLEGO (tempo real sem respirar), FORÇA/cabo de guerra (peso/força real).
  Fora a LUTA, vence quem tem o dado real melhor (sem sorte). Mostrar o dado de cada um na tela.
- Barata (e outros bichinhos) passam com INTELIGÊNCIA e REALISMO: se esconder numa fresta / usar o tamanho na LUTA
  (regra da arena: o atacante tem 30 s pra derrubar o rival; se não achar, perde), fôlego de 40 min, etc. NUNCA "barata vence tigre na porrada".
- Rodada 1 pode ser pancadaria geral (barata foge pra uma fresta: reflexo de fuga real ~0,05 s).
- Lista cortada na tela é proibida: placares sempre com os 20 inteiros.
- [x] V3 FEITA (05/12): v3/ (dados.py, sim3.py semente 39260, roteiro3.py, voz3.py, plan3.py, v3.html, render3.py, mix3.py, thumb3.py, desc3.py). 10:20, campeão rinoceronte, barata top 12. Aguardando aprovação.
