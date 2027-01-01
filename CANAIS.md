# CENTRAL DOS CANAIS — leia isto antes de produzir para QUALQUER canal

Decisão do usuário (03/12/2026): organizar tudo num chat central, onde ele fala de todos os canais e decide tudo.
- **Chat central**: https://claude.ai/code/session_016hpmpa3go4C3BTUMYT9EH2 — é lá que o usuário aprova rascunhos ("aprovado") e muda regras.
- **PAUTA (03/12/2026)**: antes de escolher qualquer tema, leia PAUTA.md. Item pendente para o canal/data = siga; sem item = escolha sozinho. Depois marque FEITO.
- **Regra de ouro**: toda decisão nova do usuário vai para ESTE arquivo (grade/regras gerais) ou para o manual do canal (canais/<canal>/MANUAL.md). As tarefas automáticas leem os dois antes de produzir.
- **Aprovação**: toda tarefa cria os posts no Metricool como RASCUNHO (`"draft": true`). Só publica depois do "aprovado" do usuário (no chat central ou na própria sessão da tarefa) com `updateScheduledPost` `"draft": false`, mantendo o resto.
- **Nunca**: vidIQ para nada; Facebook; crédito de música na legenda; auto top-up do Speko; chaves secretas no repo (o repo é PÚBLICO).
- **Voz padrão**: Google Chirp 3 HD (grátis). Speko/ElevenLabs só onde o manual do canal mandar (Sylence: sábado e Modo Carreira; **Contos Sombrosos: SEMPRE ElevenLabs v3 com emoção desde 03/12** — o usuário odiou o Google lá).

## GRADE SEMANAL (America/Sao_Paulo) — decidida em 03/12/2026

| Canal | Marca Metricool | Shorts | Longos (só YouTube) |
|---|---|---|---|
| Sylence FC (futebol pt-BR) | 8387173 | 2/dia 12:30 e 19:30, **independentes dos longos** (quadros da seção 0.3 do PLAYBOOK; NESSE MUNDO ter 19:30, qui 19:30 e sáb 12:30, seção 29) | qua 19:00 e dom 12:00 |
| The Unseen Story (histórias reais, INGLÊS) | 8152680 | 2/dia 13:00 e 21:00, **cortados do longo** | ter 20:00 e sex 20:00 |
| Contos Sombrosos (terror/folclore pt-BR) | 8387429 | 2/dia 12:00 e 19:00, **cortados do longo** | seg 17:00 e qui 17:00 (era 21:00; mudou em 31/12/2026 por falha de cota do YouTube à noite) |
| Rankeado BR (rankings pt-BR) | 8387550 (+ Buffer) | 1/dia 18:00, alternando TOP 10 e QUIZ no formato animado novo; robô Lorota só em alguns (decisão 25/12) | sáb 15:00 e dom 18:00 |
| Empire Math (negócios + economia, INGLÊS; canal criado em 03/12) | 8551352 (SÓ YouTube) | 2/dia 14:00 e 19:00 no YouTube, cortados do longo (qua → 6, sáb → 8) | qua e sáb 11:00 (mudado em 01/01/2027 com ok do usuário: envios depois das 19:30 falham pela cota do YouTube) |

Extras do Sylence que continuam: série Lusa seg/qua/sex 18:00; TikTok Shop 20:30 em dias alternados (o usuário posta pelo app).

**Shorts cortados do longo (Unseen e Contos)**: cada longo rende os shorts dos slots seguintes até o próximo longo.
- Unseen: longo de ter → 6 shorts (ter 21:00, qua 13:00/21:00, qui 13:00/21:00, sex 13:00); longo de sex → 8 shorts (sex 21:00 … ter 13:00).
- Contos: longo de seg → 6 shorts (ter 12:00 … qui 19:00); longo de qui → 8 shorts (sex 12:00 … seg 19:00). **Desde 04/12 os shorts do Contos NÃO são mais capítulos (Parte 1, 2…): cada um é uma história COMPLETA de 40–60 s. Desde 15/12 acabou a série "O Caderno da Vó": cada longo é uma história nova e fechada, seg = crença brasileira com terror, qui = lenda/folclore/caso real (canais/contos/MANUAL.md).**
- Short cortado NÃO é recorte bruto do 16:9: é refeito em 9:16 nativo, com gancho próprio no 1º segundo e CTA "história completa no canal".

- **Referências de animação (usuário, 25/12/2026)**: canais/REFERENCIAS_ANIMACAO.md reúne vídeos que ele achou legais, para INSPIRAR ritmo, luz e enquadramento (opcional; nunca copiar personagem ou história). Ler antes de criar animação do Contos ou do NESSE MUNDO.

- **Editar título de vídeo já publicado (usuário liberou "pra sempre" em 25/12/2026)**: quando ELE pedir a troca, pode usar a chave do YouTube que está no prompt da tarefa "Comentários dos canais" (API oficial, videos.update). Mudar só o que ele pediu, mandar de volta descrição/tags/categoria iguais e reler para conferir. Não vale para trocar por conta própria, nem para apagar ou ocultar vídeo. A tarefa automática de comentários continua sem mexer em vídeos. Chave nunca no repo.

## EQUIPE DE AGENTES NOS LONGOS — TODOS OS CANAIS (pedido do usuário em 26/12/2026: "vários agentes produzindo os vídeos e não me entregarem vídeos ruins")
Vale para TODA tarefa de vídeo longo (Sylence, Unseen, Contos, Rankeado, Empire) e manda sobre o "faça tudo sozinho" dos prompts. Esta é a autorização do usuário para usar vários agentes (ferramenta Agent). A sessão principal é o DIRETOR: não produz tudo sozinha, distribui, olha os resultados e manda refazer.
1. **Pesquisa e roteiro** (1 agente): assuntos, vídeos e títulos em alta → 3 candidatos com nota → roteiro. História com desejo, obstáculo, virada e final que responde a pergunta; fatos em 2+ fontes; faz 2 passadas de autocrítica como espectador chato.
2. **Personagens/arte** (1 agente) e **3. Cenários** (1 agente), em paralelo: tudo novo para a história, na linguagem visual do canal. Mostram folha de contato e refazem até ficar bom. (Canal sem personagem: este agente cuida de gráficos, mapas, campo, objetos.)
4. **Voz e som** (1 agente): narração e falas com a emoção da cena, respiros e pausas; trilha só onde ajuda, no mínimo 15 dB abaixo da voz; efeito com motivo e no quadro certo da ação.
5. **Montagem/animação** (1 ou mais, por cena): imagem mostra exatamente o que a frase diz; atuação, enquadramento e ritmo.
6. **Conferência independente** (1 agente que NÃO produziu nada, recebe só o vídeo pronto, o roteiro e as regras): assiste em folhas de contato densas + som medido + transcrição; confere sentido, fatos, texto cortado, erro visual, volume, ritmo, título/thumb e potencial de crescimento. Dá nota 0–10 em história, visual, som, retenção, título/thumb e lista de defeitos com o tempo exato.
**Trava:** qualquer nota abaixo de 8 ou defeito grave = volta para o agente responsável e passa por nova conferência (até 3 voltas). Se ainda assim não chegar a 8, NÃO entrega fingindo que está bom: avisa o usuário o que ficou fraco. As notas da conferência vão na mensagem final.
Cuidados: 2 núcleos por máquina = no máximo 2 processos pesados ao mesmo tempo; contrato técnico curto por escrito antes de abrir os agentes; nada de serviço pago além do que o manual do canal já autoriza; começar pelo que demora (render). Se o limite de uso apertar, corte agentes nesta ordem: junte 2+3, depois 4+5; a conferência independente NUNCA sai.
Personagens 3D: o sistema novo (Blender por código + three.js, com rosto, emoção e boca sincronizada) nasce no Unseen em canais/unseen/engine_v5 e pode ser usado pelos outros canais.

## REGRAS DE FOTO E THUMB (pedido do usuário 09/12/2026 — vale para TODOS os canais, inclusive Sylence)
- **NUNCA MAIS VÍDEO LONGO SEM THUMB (bronca do usuário 16/12/2026: "não faça mais isso", depois do longo do Botafogo sair sem capa).** Vale para TODOS os canais. No createScheduledPost/updateScheduledPost de qualquer longo do YouTube, passar `"videoThumbnailUrl"` com a URL raw do GitHub do _thumb.jpg (1280x720, < 2 MB). Depois, conferir no getScheduledPosts que a capa ficou salva. Sem thumb confirmada, o rascunho NÃO está pronto e não pode ir para "aprovado".
- **Fotos: "muita foto cortada e sem sentido" — acabou.** Toda foto tem que ilustrar EXATAMENTE a frase em que aparece (falou "o avião" → o avião; falou "o fundador" → o rosto dele). Nada de foto aleatória de fundo em rodízio.
- **NUNCA FOTO COM FUNDO DESFOCADO (usuário 24/12/2026: "nunca coloque a foto com o fundo desfocado") — vale para TODOS os canais, longos, shorts e thumbs, e substitui a regra antiga do "cartão com fundo desfocado".** Foto com formato parecido com a tela (ex.: 4:3 num 16:9) = tela cheia, nítida, recorte que preserva o sujeito. Foto com formato muito diferente (vertical num 16:9, horizontal num 9:16) = foto INTEIRA impressa/colada (borda branca, fita, sombra, leve inclinação) sobre um fundo DESENHADO (papel, mesa, cor sólida), nunca a própria foto borrada atrás, nem fundo translúcido/"transparente" genérico (reforçado pelo usuário em 24/12: "só não faça com uma foto e o fundo desfocado transparente genérico"). Nada de foto borrada atrás de número/texto. Nunca recortar cabeça, rosto ou o objeto principal; zoom só com o foco dentro do quadro do começo ao fim. (Empire Math: toolkit/empire_v2/engine.py kb já faz isso.)
- Revisar cada foto no preview (frame do meio da cena) antes do render: se o sujeito estiver cortado ou a foto não tiver relação direta com a frase, troca.
- **Thumbs e títulos (prioridade)**: rosto real com emoção (Commons/foto do usuário) ou o objeto real do vídeo em destaque, fundo saturado e contrastado, 2–4 palavras GIGANTES (no máximo 5), 1 elemento de curiosidade (círculo/seta vermelha no detalhe, "?" ). Título ≤ 60 caracteres com fato concreto + mistério ("They Found a WWII Bomber in the Sahara. The Crew Was Gone."). Base: estudos vidIQ jul/2026 (rosto em 75–80% dos outliers) e TubeAnalytics 2026 (3–5 palavras, fundo saturado). Pilotos em canais/unseen/engine_v3/thumb_lbg.py e toolkit/empire_v2/thumb_costco.py.

- **EXCEÇÃO, SHORTS DO RANKEADO (usuário, 28/12/2026):** ele quer efeitos e música viral bem audíveis; usar toolkit/common/som_rankeado.py em vez do SOM LIMPO abaixo. Os longos do Rankeado continuam no SOM LIMPO.
- **SOM LIMPO (bronca do usuário 21/12/2026 — vale para TODOS os canais, longos e shorts, e MANDA sobre qualquer regra antiga de "efeito em cada evento/corte")**: no longo dos países a música ficou "horrível" e os sons de gol "repetitivos, muito altos, poluindo o vídeo" (medido: 48 gritos de torcida de 8 s, efeito tocando em 71% do tempo, pico 3x o da voz). Daqui pra frente:
  1. **Trilha SUAVE que combina com a cena** em vídeo narrado: climas lofi_chill, suave_alegre, jazz_bossa, calmo_emocional (acervo salvo em assets/musicas; `python3 toolkit/common/musicas.py sugerir <clima> <n>`). Mistério/terror/notícia tensa seguem com o clima deles, mas também baixinho. Nada de rock/eletrônica/épico por baixo de narração. Trocar de faixa só na virada de capítulo, com transição de 1,5–2 s.
  2. **Efeitos SEMPRE pelo toolkit/common/diretor_som.py** (volume, repetição e quantidade limitados sozinhos). Nunca somar efeito direto com ganho na mão. Torcida/gol/explosão: no máximo 3 por longo e 1 por short, nos pontos altos (`clima=True`); gol comum = toque discreto.
  3. Antes de entregar, rodar `D.relatorio()` e ouvir 3 trechos: se o efeito chama mais atenção que a voz, tira. Silêncio de efeito NÃO é defeito.
- **TRILHAS (pedido do usuário 10/12/2026: "pegue mais musiquinhas, essa de mistério você tá usando muito")**: acervo ampliado para 120 faixas do Kevin MacLeod separadas por clima em toolkit/common/musicas.py (setup.sh baixa tudo). Antes de escolher: `python3 toolkit/common/musicas.py sugerir <clima> <n>` (mistério, emoção, espião/noir, curioso/negócios, leve, épico, hype/esporte, tensão) — só sugere faixa fora das últimas 40 linhas do musicas_usadas.txt (TODOS os canais), das menos usadas para as mais usadas. Uma faixa diferente por capítulo; anotar `AAAA-MM-DD HH:MM [Canal] Faixa (tema)` no musicas_usadas.txt. Darkest Child, Lightless Dawn, Ghost Story, Dark Fog, Interloper e Hitman estão de molho.
- **NÚMEROS NA TELA (pedido do usuário 10/12/2026: "muito feio como mostra os números, parece slide e IA")**: nada de número centralizado em fundo escuro com linhazinha. Padrão novo (toolkit/empire_v2/gfx3.py): papel com textura, número gigante alinhado à esquerda com marca-texto amarelo passando, sublinhado e círculo feitos "à mão" em vermelho, anotação manuscrita (Caveat) com seta ("our math", fonte), preços como ETIQUETAS de prateleira físicas com sombra, linha do tempo como régua com etiquetas penduradas, cadeia de causa como POST-ITS com setas à mão, nota de 1 dólar cortada para frações. Sobre foto: texto branco grande à esquerda com degradê. Vale para Empire Math e para qualquer canal que mostre números.

## TAREFAS AUTOMÁTICAS (nomes no app)
| Tarefa | Quando roda | O que faz |
|---|---|---|
| Sylence FC | todo dia 06:43 | 2 shorts de amanhã (+ hoje se faltar) |
| Sylence longos (sex → dom = "E SE…? O FILME"; seg → qua = história/em alta; PLAYBOOK seção 26) | seg e sex 16:23 (mudado em 03/12 para não bater com o relatório de seg 10:17) | longo de qua / dom |
| Unseen Story longos | seg e qui 01:13 | longo de ter / sex + shorts cortados |
| Contos Sombrosos longos | dom e qua 22:07 | longo de seg (crença brasileira com terror) / qui (lenda, folclore ou caso real), sempre história nova e fechada (decisão 15/12) + shorts completos de 40–60 s |
| Rankeado longos | qui e sex 23:29 | longo de sáb / dom |
| Empire Math longos | ter e qui 19:13 | longo de qua / sáb + shorts do YouTube cortados dele |
| Comentários dos canais | todo dia 20:47 | lê comentários do YouTube dos 5 canais sem resposta (API própria, toolkit/common/yt_comments.py; credenciais só no prompt da tarefa), sugere respostas e publica após o "aprovado". TikTok/Instagram: manual pela Caixa de entrada do Metricool. vidIQ não é mais usado. |
| Rankeado shorts | todo dia 21:53 | short do Rankeado de amanhã 18:00 (antes era feito à mão em lote; automatizado em 03/12) |
| Central dos canais | todo dia 15:37 | confere a agenda dos 4 canais, rascunhos esperando aprovação e tarefas que falharam; só notifica se precisar do usuário |
| Relatório semanal dos 4 canais | seg 08:47 | números da semana de cada canal; grava o que funciona em cada manual |

## MANUAIS POR CANAL
- Empire Math: canais/empire/MANUAL.md (formatos A ascensão e queda / B como o dinheiro funciona, alternados; foto de perfil e banner em canais/empire/marca/).
- Sylence FC: PLAYBOOK.md (raiz deste branch).
- The Unseen Story: canais/unseen/MANUAL.md — referências: unseen/TheUnseenStory_Yamaguchi.mp4 (longo 16:9, ~8 min, cartelas cinematográficas pretas, título branco condensado + subtítulo vermelho espaçado) e unseen/v_y_short*.mp4 (shorts 9:16, ~37 s). Já publicados: D.B. Cooper e Tsutomu Yamaguchi (não repetir).
- Contos Sombrosos: canais/contos/MANUAL.md — referências no branch `contos-sombrosos`, pasta cs/: séries O Gato Preto, Me Dá a Minha Perna, A Pata do Macaco, Loira do Banheiro, Pisadeira, Matinta Perera (não repetir), O Chamado/"O Áudio das 3:17" (não repetir). **Padrão novo desde 03/12 (pedido do usuário): lenda ligada a algo real do dia a dia (celular, golpe, app…), interface de celular na tela, vozes de personagens, ilustrações FLUX — detalhes no manual.** Estilo: ilustração 2D chapada escura, título em 2 linhas (branco + faixa vermelha), legenda vermelha, aviso "história fictícia baseada no folclore · narração IA"; capítulos 9:16 de ~110 s e LONGO 16:9 de ~8 min com thumb.
- Rankeado BR: canais/rankeado/MANUAL.md — código em rankeado/toolkit (render_leilao.py, render_velocimetro.py, render_passaporte.py…), vídeos em rankeado/videos. Padrão aprovado: fotos reais dos itens, legenda palavra por palavra, som de passagem entre itens, estilo diferente por tema (o de carros em formato de leilão foi o favorito). Calendário: planilha "Calendário Rankeado BR" (https://claude.ai/artifact/2nuZxnXTinTYFqUxPs5N9x).
- Se o MANUAL.md do canal não existir, a tarefa cria na 1ª execução a partir das referências acima e anota ali tudo o que decidir (voz, trilha, fontes, o que funcionou).

## LIMITE DE USO
Em 30/11–02/12 quatro execuções falharam por limite de uso da conta. Por isso as tarefas pesadas ficam espalhadas pelo dia e pela madrugada. Se uma tarefa falhar, a "Central dos canais" avisa e o vídeo pode ser feito no chat central.
