# RANKEADO BR — manual do canal (criado em 03/12/2026)

Canal de rankings e comparações em pt-BR. Marca Metricool 8387550 (Instagram rankeadobra, TikTok rankeadobr, YouTube UCHcC8D2Qr2h2HAOzuDQJdHg). Grade: 1 short por dia às 18:00 + longos sáb 15:00 e dom 18:00 (CANAIS.md).

## Padrão aprovado pelo usuário
- Top 10, do 10º ao 1º, nº 1 surpreendente; 45–65 s; 9:16 nativo.
- Fotos REAIS dos itens (Wikimedia Commons/Flickr CC com crédito na descrição do YouTube; Pixabay sem crédito obrigatório, mas citar "Fotos: Pixabay" na tela). Foto errada/genérica NÃO entra: se a foto não for do item, use gráfico.
- Legenda palavra por palavra (rkcommon.Words), som de passagem entre itens (rkmix), voz Google Chirp 3 HD Sadaltager (~1,1 + atempo).
- Estilo visual DIFERENTE e criativo por tema (o de carros em formato de LEILÃO foi o favorito do usuário). Estilos já usados: escala/tamanho (prédios, planetas), velocímetro (rápidas), leilão (carros), passaporte (países), ingresso (estádios), menu (comidas), metrô (cidades), animais, régua/rio serpenteando (rios), ampulheta + comparação com o Brasil (desertos), altímetro de expedição + zona da morte (montanhas).
- FOTO SEM CORTE (pedido do usuário 05/12/2026, vale para longos E shorts): antes de entregar, gerar uma folha de contato com cada foto NO RECORTE em que ela aparece no vídeo (quadrado da grade, card, faixa larga) e conferir que o bicho/item está inteiro (cabeça, asas, cauda). Se cortar, usar 'foto inteira + fundo desfocado da própria foto' (função photo() com o conjunto CONTAIN em rankeado/toolkit/longo_arena1/stats.py) ou ajustar o centro do recorte. Foi a águia de asa aberta cortada no quadrado que motivou a regra.
- CTA com pergunta de comentário (A ou B de preferência: rendeu mais).
- Post: um post Instagram REEL + TikTok (texto curto, CTA, hashtags) e outro post YouTube short (EDUCATION) com créditos das fotos na descrição. Nunca crédito de música no texto.

## Código
rankeado/toolkit: rkcommon.py (fontes em /home/claude/fonts: copie assets/fonts/Anton-Regular.ttf), rkmix.py (voz+trilha+efeitos, loudnorm), render_*.py (um por estilo), rk10/ (rios: voz.py, words.py com faster-whisper, render.py).
rk12/ (montanhas) é o modelo mais novo (fotos com baixa2.py do longo_quiz1: 1 lote, sem 429; voz.py já quantiza durs para frames). rk11/ (desertos): voz.py → words.py (pip install faster-whisper) → render.py stills/all → mix.py (antes do mix, quantizar durs.json para frames: round(d*30)/30, senão os efeitos de passagem saem 2–3 frames fora do corte no sfx_ouvido; swish_1 em cada corte resolve o "corte seco").
Fotos (04/12): toolkit/common/fotos_cc.py (Openverse→Commons) funcionou, só lento (~1 min por busca, alguns 429): rode em segundo plano e use Pixabay (precisa de User-Agent no urllib, senão 403) como reserva.
Atenção (03/12): Openverse/Commons/Wikipedia deram erro 429 na nuvem; o Pixabay (toolkit/common/fotos.py) funciona, mas traz muita foto errada: conferir cada foto pela URL/tags.

## Temas já usados (não repetir)
prédios, animais, carros, países, coisas mais rápidas, estádios, comidas mais caras, planetas, cidades mais populosas, rios mais longos (03/12), maiores desertos (short de 04/12: nº 1 Antártida, estilo AMPULHETA + barra "tamanho do Brasil", código rk11). montanhas mais altas (short de 05/12: nº 1 Everest + reviravolta Mauna Kea do pé ao topo, estilo ALTÍMETRO/EXPEDIÇÃO com faixa "zona da morte", barra de oxigênio e "em Picos da Neblina", código rk12, trilha Ascending the Vale).

## O que funciona
(o relatório semanal preenche)


## LONGOS (decisão do usuário 03/12/2026): dois formatos diferentes por semana
### SÁBADO 15:00 = QUIZ "jogue com um amigo" (~8 min)
- Abertura: "Chama um amigo, cada um anota a resposta, quem acertar mais ganha." Placar JOGADOR 1 × JOGADOR 2 na tela.
- Cada pergunta: 3–4 alternativas com FOTO real, timer de 5 s com tique, revelação com ding + 1 curiosidade curta.
- 3 fases de dificuldade crescente (Fácil / Médio / "Só gênio acerta"), ~10 perguntas cada (~30 no total) + RODADA BÔNUS valendo dobro no fim.
- CTA final: "Quantas você acertou? Comenta seu placar."
- Banco de temas (um por semana, nesta ordem, marcar quando usar): 1) ~~Qual é o MAIOR?~~ (USADO sáb 05/12) (rio, país, animal, prédio, estádio…) 2) Adivinhe o PAÍS em 3 dicas (bandeira, comida, monumento; pontos caem a cada dica) 3) Mais caro ou mais barato? 4) Verdade ou mentira: recordes do mundo 5) Qual veio PRIMEIRO? 6) Adivinhe o LOGO cortado 7) Quiz do BRASIL (estado pelo formato, capital, prato, cidade pela foto).
### DOMINGO 18:00 = formato GRANDE e chamativo, em RODÍZIO de 3 (decisão do usuário 03/12; NADA de top 10 esticado), 10–15 min
1. **"100 ENTRAM, SÓ 1 SAI" (battle royale)**: 100 itens numa arena; no início "pausa e escolhe o SEU agora"; cada rodada uma prova com DADO REAL (velocidade, força, peso, resistência…), metade eliminada por rodada (100→50→25→12→6→3→1), eliminados ficam cinza e caem com som de impacto; contador "SOBREVIVENTES: N" sempre na tela e "o seu ainda tá vivo?" a cada rodada; repescagem no meio (3 voltam) e prova final surpresa; CTA "qual você escolheu e em que rodada caiu?". Temas: animais, países, carros, comidas, cidades do Brasil, profissões.
2. **"COPA DO MUNDO DE ___" (mata-mata)**: 32 itens em grupos → oitavas → quartas → semi → final; cada confronto decidido por estatísticas reais, como jogo simulado com placar; gancho a cada fase ("o favorito pega o carrasco nas quartas"). Temas: países, fast-foods, carros, super-construções, animais.
3. **"DO R$ 1 AO R$ 1 TRILHÃO" (escalada contínua)**: contador que nunca para de subir, câmera andando sem corte, sem lista numerada; preços reais (fontes na descrição). Variações: do mais lento ao mais rápido do universo; do mais fundo ao mais alto.
- Ordem: semana 1 = formato 1 (FEITO 06/12: animais), semana 2 = formato 2, semana 3 = formato 3, depois repete com tema novo. Nunca o mesmo tema dois domingos seguidos. Registrar aqui o formato/tema usado.

### Longos já feitos
- sáb 05/12/2026 15:00 · QUIZ tema 1 "Qual é o MAIOR?" — 33 perguntas (10 fácil, 10 médio, 10 só gênio + 3 bônus valendo dobro = 36 pontos), 9:39, rankeado/longos/2026-12-05_quiz_qual_e_o_maior.mp4. Código: rankeado/toolkit/longo_quiz1 (modelo pros próximos quizzes: troque dados.py/itens.py/roteiro.py; voz.py → durs.py → render.py all → mix.py).
  - Fotos: baixa2.py pega a foto principal do artigo da Wikipedia em inglês (pageimages) + licença/autor do Commons EM LOTE (1 chamada para 45 itens) e miniatura de 960 px (tamanho padrão do Commons): assim quase não dá 429. Bandeiras pelo nome fixo "File:Flag of X.svg". Conferir com folha de contato (DXB veio logo, trocado por foto).
  - Estrutura que funcionou: pergunta lida com as alternativas (~4 s) + timer 5 s com tique + revelação (alternativas erradas em cinza com X, valores reais embaixo de cada uma) que vira foto grande + "VOCÊ SABIA?" aos ~2,5 s; placar JOGADOR 1 × JOGADOR 2 e barra de progresso das 33 perguntas sempre no topo; cartela de fase + "ATENÇÃO" no meio de cada fase como re-gancho.
  - Trilha: Monkeys Spinning Monkeys (fases 1–2) → Run Amok (fase 3 e bônus). Repo: arquivo >100 MB não sobe no GitHub — reencodar com -crf 23 -maxrate 1.2M (~72 MB para 10 min).
  - Dado descartado por ser controverso: "Plutão é maior que a Rússia" (fontes divergem) — não usar.
- dom 06/12/2026 18:00 · FORMATO 1 "100 ENTRAM, SÓ 1 SAI" — tema ANIMAIS — REPROVADO pelo usuário (05/12): "com fotos achei meio merda"; critério de mergulho ruim; ranking de 25/15 cortado na tela. Lição: formato battle royale pede AÇÃO (animais brigando, 3D), não cards de foto. Refazer em 3D para 13/12 (PAUTA). (não repetir animais nos próximos rodízios), 10:01, rankeado/longos/2026-12-06_100_animais_so_1_sai_v2.mp4 (v2: fotos largas/altas inteiras com fundo desfocado — conjunto CONTAIN em stats.py — pedido do usuário após a águia sair cortada; + _thumb.jpg, _creditos_fotos.txt). Código: rankeado/toolkit/longo_arena1 (modelo para os próximos "100 entram": troque dados.py/stats.py/roteiro.py; voz.py → tl.py (durações + linha do tempo de eliminações) → render.py part 0 2 & part 1 2 → concat → mix.py; ~25 min de render com 2 CPUs).
  - Provas: velocidade (100→50) → peso (50→25) → recorde de idade AnAge (25→12) → REPESCAGEM pela mordida mais forte entre os eliminados (crocodilo 3.700 psi, hipopótamo, onça) → tamanho (15→6) → mergulho (6→3) → FINAL SURPRESA "quem caça quem" (orcas filmadas caçando tubarão-branco 2022 e baleia-azul 2019) → campeã ORCA.
  - Viradas que renderam roteiro: o falcão (mais rápido) cai na prova 2; o elefante cai na 1ª; o ser humano (recorde do Bolt, 44,7 km/h) fica fora e "perde até pro gato"; quem foi pra repescagem tem que ter sido citado antes ("guarda esses dois nomes").
  - Visual: arena escura com holofotes, HUD fixo (prova · escada 100›50›25›12›6›3›1 · SOBREVIVENTES N), grade 10×10 com eliminados em cinza+X vermelho, painel "ELIMINADOS AGORA", cards com selo ELIMINADO/PASSOU/VOLTOU!, duelo "ÚLTIMA VAGA" em cada corte, ranking em barras com LINHA DE CORTE (provas 3 e 4), "O SEU AINDA TÁ VIVO?" ao fim de cada prova.
  - Dados: conferir o corte REAL de cada prova no código antes de escrever o roteiro (o 1º roteiro dizia "humano perde a vaga pro babuíno", mas o corte era o gato a 48 km/h). AnAge (genomics.senescence.info) responde do shell; a API da Wikipedia/Commons dá 429 em rajada (baixa2.py espera 60 s e segue). Foto de pessoa real (ex.: Usain Bolt) NÃO entra: usar ilustração.
  - Descrição: 99 créditos com link passam de 5.000 caracteres → arquivo de créditos no repo + link na descrição + destaques.
  - Trilhas: Volatile Reaction → Rising Game → Hitman → Five Armies.
- dom 13/12/2026 18:00 · FORMATO 1 refeito EM 3D "100 ANIMAIS ENTRAM, SÓ 1 SAI" (pedido do usuário após reprovar a versão de fotos): arena 3D low-poly (three.js + Chromium headless, rankeado/toolkit/arena3d, ver PLANO.md), 100 animais modelados por nós, escolha entre 20 (com macaco e barata, pedido do usuário), torneio simulado com chances pelos dados reais (sim.py, semente 153: campeão TIGRE; barata vai ao top 6 como piada recorrente; zebras: búfalo × elefante 17%, tigre × rinoceronte 19%, puma derruba o leão). 9:52. Render ≈ 1 h em 2 processos (PORT diferente em cada um!). Lições: câmera dos duelos deve enquadrar pelo MAIOR animal (barata × urso tampava); grade dos 20 grande e com nome = o que o usuário pediu; placar "DOS 20: X VIVOS" ao fim de cada rodada mostra os 20 inteiros.
