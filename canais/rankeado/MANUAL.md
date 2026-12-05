# RANKEADO BR — manual do canal (criado em 03/12/2026)

Canal de rankings e comparações em pt-BR. Marca Metricool 8387550 (Instagram rankeadobra, TikTok rankeadobr, YouTube UCHcC8D2Qr2h2HAOzuDQJdHg). Grade: 1 short por dia às 18:00 + longos sáb 15:00 e dom 18:00 (CANAIS.md).

## Padrão aprovado pelo usuário
- Top 10, do 10º ao 1º, nº 1 surpreendente; 45–65 s; 9:16 nativo.
- Fotos REAIS dos itens (Wikimedia Commons/Flickr CC com crédito na descrição do YouTube; Pixabay sem crédito obrigatório, mas citar "Fotos: Pixabay" na tela). Foto errada/genérica NÃO entra: se a foto não for do item, use gráfico.
- Legenda palavra por palavra (rkcommon.Words), som de passagem entre itens (rkmix), voz Google Chirp 3 HD Sadaltager (~1,1 + atempo).
- Estilo visual DIFERENTE e criativo por tema (o de carros em formato de LEILÃO foi o favorito do usuário). Estilos já usados: escala/tamanho (prédios, planetas), velocímetro (rápidas), leilão (carros), passaporte (países), ingresso (estádios), menu (comidas), metrô (cidades), animais, régua/rio serpenteando (rios), ampulheta + comparação com o Brasil (desertos), altímetro de expedição + zona da morte (montanhas).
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
- Ordem: semana 1 = formato 1, semana 2 = formato 2, semana 3 = formato 3, depois repete com tema novo. Nunca o mesmo tema dois domingos seguidos. Registrar aqui o formato/tema usado.

### Longos já feitos
- sáb 05/12/2026 15:00 · QUIZ tema 1 "Qual é o MAIOR?" — 33 perguntas (10 fácil, 10 médio, 10 só gênio + 3 bônus valendo dobro = 36 pontos), 9:39, rankeado/longos/2026-12-05_quiz_qual_e_o_maior.mp4. Código: rankeado/toolkit/longo_quiz1 (modelo pros próximos quizzes: troque dados.py/itens.py/roteiro.py; voz.py → durs.py → render.py all → mix.py).
  - Fotos: baixa2.py pega a foto principal do artigo da Wikipedia em inglês (pageimages) + licença/autor do Commons EM LOTE (1 chamada para 45 itens) e miniatura de 960 px (tamanho padrão do Commons): assim quase não dá 429. Bandeiras pelo nome fixo "File:Flag of X.svg". Conferir com folha de contato (DXB veio logo, trocado por foto).
  - Estrutura que funcionou: pergunta lida com as alternativas (~4 s) + timer 5 s com tique + revelação (alternativas erradas em cinza com X, valores reais embaixo de cada uma) que vira foto grande + "VOCÊ SABIA?" aos ~2,5 s; placar JOGADOR 1 × JOGADOR 2 e barra de progresso das 33 perguntas sempre no topo; cartela de fase + "ATENÇÃO" no meio de cada fase como re-gancho.
  - Trilha: Monkeys Spinning Monkeys (fases 1–2) → Run Amok (fase 3 e bônus). Repo: arquivo >100 MB não sobe no GitHub — reencodar com -crf 23 -maxrate 1.2M (~72 MB para 10 min).
  - Dado descartado por ser controverso: "Plutão é maior que a Rússia" (fontes divergem) — não usar.
