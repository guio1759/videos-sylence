# MANUAL — THE UNSEEN STORY (histórias reais em INGLÊS)

Metricool: marca 8152680 (aparece como "Sylencefc", mas é o The Unseen Story). YouTube UCP_dANDXI_ek8xeZr64cyaA, Instagram, TikTok.
Grade (03/12/2026): longos ter e sex 20:00 (só YouTube); shorts 13:00 e 21:00 cortados do longo (ver CANAIS.md).
Tudo vai como RASCUNHO no Metricool (`"draft": true`) até o "aprovado" do usuário.

## Temas já usados (não repetir)
- D.B. Cooper (longo + 5 shorts, nov/2026)
- Tsutomu Yamaguchi, sobreviveu às duas bombas (longo + 7 shorts, nov/2026)
- **Sudário de Turim + o teste de DNA de 2026** (longo sex 04/12/2026 + 3 shorts seg 07/12 13:00 e 21:00, ter 08/12 13:00)
- **Lady Be Good** (bombardeiro no Saara, piloto v3, longo sex 11/12 + 8 shorts)
- **Explosão de Halifax, 1917** (Mont-Blanc × Imo, Vince Coleman, árvore de Natal de Boston) — longo ter 15/12/2026 20:00 + 6 shorts ter 21:00 → sex 18/12 13:00
- **Violet Jessop, "Miss Unsinkable"** (Olympic × Hawke 1911, Titanic 1912, Britannic 1916, telefonema "I was that baby") — longo sex 18/12/2026 20:00 + 8 shorts sex 21:00 → ter 22/12 13:00
- **Operation Magpie / espiões nazistas em Maine (U-1230, Colepaugh e Gimpel, 1944) + naufrágio do SS Cornwallis achado em 2026** (longo ter 08/12/2026 20:00 + 6 shorts ter 21:00 → sex 11/12 13:00). Gancho atual: Nomad Exploration Team achou o Cornwallis (11/07/2026, anunciado out–nov/2026).

## DECISÃO DO USUÁRIO (03/12/2026, durante a produção do longo de 04/12)
"Os outros vídeos longos floparam, vamos fazer um diferenciado e foda, muito mais chamativo" + "vamos pegar algum assunto atual".
- **Tema SEMPRE com gancho ATUAL**: notícia/descoberta das últimas semanas (estudo publicado, caso resolvido, naufrágio achado) que reabre uma história real antiga. O longo conta a história inteira, mas o cold open e o título partem da novidade.
- O estilo antigo (cartelas pretas paradas, título branco + subtítulo vermelho espaçado, referência TheUnseenStory_Yamaguchi.mp4) ficou para trás. Novo padrão = "case file" abaixo.

## ESTILO "CASE FILE" (v2, 04/12/2026) — código em canais/unseen/engine/
- Paleta fixa: preto/carvão, osso (238,228,208), vermelho sangue (214,32,40), âmbar nos números. Fontes Anton (títulos), Bebas (rótulos espaçados), Inter Black (legenda), DejaVu Mono (telas "de laboratório"/documentos).
- Granulação de filme em tudo, barras pretas finas em cima/embaixo (16:9), glitch de 0,1 s em toda troca de cena, tremida em carimbos/ganchos.
- Legenda queimada em blocos de até 3 palavras, palavra falada com caixa VERMELHA atrás (inclusive no longo).
- Cenas (engine.py): `photo` (Ken Burns; foto vertical vira cartão com fundo desfocado), `neg` (positivo → flash → negativo), `fire` (foto em tom de fogo + brasas subindo; arg2 = texto em faixa vermelha), `burn`, `dark` (sala escura com placa revelando), `grid` (cards de foto pipocando), `stamp` (carimbo vermelho sobre foto), `bigtext` (número gigante contando), `title`, `chapter` (faixa vermelha atravessando + "CHAPTER 0N"), `year` (régua do tempo deslizando até o ano, com marcos da história = motivo recorrente), `meter` (medidor FORGERY↔REAL / ou outro par, que oscila a cada capítulo = callback que segura retenção), `quote` (papel datilografado), `hook` (re-gancho de fim de capítulo: linha branca + linha vermelha batendo), `num`, `list`, `dates`, `dna` (tela de sequenciamento ACGT + hélice; aceita título "LINHA|CAIXA VERMELHA"), `end` (pergunta + inscreva-se + créditos), `cta` (shorts).
- Estrutura do longo: cold open 30–40 s com os achados mais chocantes + medidor → título → 6 capítulos de 1–1,5 min, cada um fechando com `hook` → final com o medidor no meio e pergunta "Real or forgery?" nos comentários. Visual troca a cada 3–5 s (1 cena por frase).
- Shorts: mesmo motor em 1080x1920 (W=1080 H=1920), roteiro PRÓPRIO (não recorte), 35–45 s, 1ª frase = achado mais chocante com texto grande no frame 0, CTA final "FULL STORY ON THE CHANNEL".

## VOZ
- **Google Chirp 3 HD `en-US-Chirp3-HD-Algenib`** (grave/rouca, combina com mistério). Longo speakingRate 1.0; shorts 1.05. Uma chamada por frase (voz.py), silêncios aparados (build.py), pausas: 0,32 s entre frases, 0,9 s depois de capítulo, 0,7 s depois de gancho.
- Tempos das palavras: estimados por sílabas dentro de cada frase (sem whisper; suficiente para legenda em blocos).

## TRILHA (Kevin MacLeod, CC BY 4.0 — crédito só na tela final/CTA, NUNCA no texto do post)
- Uma faixa por capítulo, com fade e ducking (mix.py). Usadas no Sudário: Darkest Child (cold open), Echoes of Time v2, Dark Fog, Ghost Story, Lightless Dawn, Unseen Horrors, Clean Soul. Shorts: Darkest Child / Ghost Story / Dark Fog.
- Efeitos (assets/sfx) alinhados pelo pico (sfx_encaixe): whoosh em toda troca, whoosh_boom em capítulo/gancho, tambor_impacto em carimbo/número/gancho, glitch_1 em DNA/negativo, pop_1 em itens, riser antes do gancho, digitando no documento, camera_click na sala escura.

## FOTOS
- Só Wikimedia Commons (domínio público, CC0, CC BY, CC BY-SA), crédito pequeno na tela (img/creditos.json). Evitar GFDL-only.
- A API do Commons/Openverse dá 429 no proxy: baixar direto de upload.wikimedia.org pelo caminho md5 (cget.py) e pegar autor/licença na página en.wikipedia.org/wiki/File:… (dl.py). Lista de arquivos: ler os links /wiki/File: dos artigos da Wikipédia em inglês.

## ESPIÕES EM MAINE (execução seg 07/12/2026) — decisões
- Motor generalizado: engine.py agora lê `CFG` do roteiro (title_bg, meter_bg, quote_bg, cta_bg, rótulos do medidor, marcos da régua `years`, tela final `end` com 3 palavras + créditos). Roteiros antigos sem CFG precisam ganhar um (o `end` é obrigatório).
- Cenas novas: `date:MM-DD-AAAA|linha` (calendário de mesa virando a folha — ótimo p/ histórias dia a dia), `dossier:foto|NOME|linhas|!CARIMBO` (ficha do FBI com foto presa; no 9:16 o texto vai embaixo da foto e o carimbo em cima dela), `snow:TEXTO|SUB` (noite, neve, pegadas aparecendo), `sonar:TEXTO|SUB` (sonar de varredura com "CONTACT"), `zoom:foto|fx|fy` (zoom até um ponto do mapa), `grid` aceita `chave=RÓTULO`, `stamp:dark|TXT` (carimbo em fundo vermelho), `bigtext` conta $ e números com vírgula.
- Frame 0: o 1º segmento é renderizado já adiantado (texto do gancho visível no frame 0, inclusive quote/bigtext/dossier).
- Medidor desta história: "WILL THEY GET AWAY?" THEY ESCAPE ↔ CAUGHT (0.5 → 0.2 → 0.75 → 1.0). Final: "TRAITOR OR HERO?".
- Trilha (uma por capítulo): Darkest Child (cold open), Spy Glass, Interloper, Dark Fog, Night on the Docks – Sax (capítulo da festa em NY), Crypto, Lightless Dawn. Shorts: Darkest Child / Interloper / Spy Glass / Crypto / Lightless Dawn / Night on the Docks. Baixadas direto de incompetech.com/music/royalty-free/mp3-royaltyfree/<Nome>.mp3 (funciona pelo proxy).
- Fotos: a API do Commons funciona com User-Agent SEM "python-urllib" (csearch.py busca + licença; dl2.py baixa). Download só por miniatura em largura padrão (250/330/500/960/1280) no caminho /thumb/ do upload.wikimedia.org — tamanho fora do padrão ou original dá 429 "robot policy". Cuidado: "TIMES SQUARE - NARA - 554298" é dos anos 70 (Documerica), não usar como 1944.
- Render: 2 núcleos → longo 8:33 leva ~20 min (8 partes, 2 em paralelo). Arquivo final do longo re-encodado em 2 passes a 1300k para ficar < 95 MB (limite do GitHub 100 MB).
- Métricas do Sudário: o relatório semanal roda seg 08:47 — esta execução (madrugada de seg) ainda não tinha números para comparar; formato mantido.

## STATUS
- 03/12/2026: usuário APROVOU o longo do Sudário (sex 04/12 20:00) e os 3 shorts. Decisão dele: "vamos ver se esse vídeo vai dar bom; se flopar de novo, vamos buscar novas ideias" → antes do próximo longo, olhar views/retenção do Sudário (Metricool/Windsor) e, se flopou, propor formatos/temas novos ao usuário em vez de repetir o estilo.

- 07/12/2026 (madrugada): Espiões em Maine APROVADOS pelo usuário em 07/12 e AGENDADOS no Metricool (ids novos 457864901 longo, 457864919…457865024 shorts; ids antigos abaixo): longo ter 08/12 20:00 (id 457233872, 8:33) + shorts 457234165 (ter 21h pegadas), 457234205 (qua 13h naufrágio), 457234239 (qua 21h o americano), 457234280 (qui 13h banca de jornal), 457234319 (qui 21h execução), 457234339 (sex 13h diamantes).

## O QUE FICOU DE FORA / A MELHORAR
- Ver métricas do Sudário (retenção do cold open, CTR da thumb "DNA TEST") antes do próximo longo.

## O que funciona (relatório semanal — atualizado 14/12/2026, dados 07–13/12 vs 30/11–06/12)
**Semana 07–13/12 (14 shorts + longos Maine 08/12 e Lady Be Good 11/12 — os 2 longos foram publicados, mas o Metricool ainda não trouxe números deles):**
- YouTube shorts média 271 views (9 com dados, vs ~90) — 3x; inscritos 4→7. TikTok parado: 1.698 (média 121 vs 120), 0 comentários, +1 seguidor. Instagram 2.103, mas 1.065 vieram do D.B. Cooper reciclado com 2,9 s médios (89% pulam) — sem ele, média 80.
- TOP: (1) "Divers Found the Ship a Nazi Spy Sub Sank" (09/12 13h) 709 somando redes, YT 512; (2) "The 1898 Photo That Shocked the World" (08/12 21h) 683, YT 432 com 38 s médios (277 min, melhor retenção pela 2ª semana); (3) "The American Who Came Back as a Nazi Spy" (09/12 21h) 595. **Descoberta recente ("divers just found") e foto real impressionante > fato explicado.**
- PIOR: "A Nazi Spy Caught Because of a Newspaper" (10/12 13h) 195 — IG 15, YT 68 (6 s médios): o título entrega a resposta.
- Comentários = 0 em todas as redes de novo, mesmo nos shorts do Lady Be Good que já tinham pergunta. Pergunta precisa ser de lado/escolha curta e aparecer TAMBÉM na tela final ("Stay or walk? 👇").
- Shorts do Lady Be Good (12–13/12): TikTok 118–125, IG 19–136; YT ainda sem dados.
- **Mudar esta semana:** (a) nenhum título/gancho que entregue a resposta (proibido "caught because of X"); preferir "just found", data/hora exata, foto real; (b) pergunta de escolha também na tela final; (c) não republicar short antigo no IG (D.B. Cooper: 2,9 s médios).

- Semana: 10 shorts. TikTok 1.174 views (média 117; semana anterior 1 short, 62), Instagram 1.074 (média 107), YouTube shorts 457 (5 até 04/12). Longo Hiroshima (02/12) 4 views no YT (média 176 s assistidos); Sudário (04/12) ainda sem dados. Seguidores: YT 1→4, IG ~6, TikTok sem dado.
- TOP: (1) "August 6, 1945. 8:15 AM" (03/12 21h) 441 somando redes — YT 162 com 18 s médios e 51 min (melhor), IG 12,7 s médios; (2) "He forgot one small thing" (03/12 13h) 374, YT 175; (3) "She thought it was his phone number" (D.B. Cooper, 30/11 21h) 339, IG 218 (melhor IG). **Gancho com hora/data exata ou mistério sem revelar a virada > título que entrega o fato.**
- PIOR: "He survived Hiroshima… then took a train home to Nagasaki" (02/12 13h): IG 18 views (2,5 s médios), YT 32 — o gancho entrega a virada inteira. Também o longo do dia (4 views): canal com 4 inscritos ainda não tem quem veja longo; os shorts são a porta.
- Shorts sem pergunta na legenda tiveram 0 comentários em todas as redes. Fechar toda legenda com pergunta de lado ("Luckiest or unluckiest? 👇").

## PILOTO v3 (09/12/2026, pedido do usuário: "tá muito ruim ainda e flopando"; foco nos LONGOS para monetizar, shorts = porta de entrada)
- Diagnóstico (Metricool 25/11–09/12): longos com 2–4 views; shorts 25–414 views. O melhor ("The 1898 Photo…", 414 views, 39 s médios em 38 s) = foto real impressionante + revelação. Os fracos explicavam em vez de mostrar e ficavam parados 4–6 s.
- Outliers do nicho (vidIQ/OutlierKit/Glock, nov–dez/2026): canais novos de desastres/histórias reais com 385k–476k views médias; FORGOTTEN HISTORY: longos de 20–46 min (100k–403k) com títulos de afirmação concreta ("The Bomb So Complex Even the FBI Couldn't Stop It") + 4–8 shorts por tema; Afterpast: shorts de 80 s com título "He was the most famous X… Then police opened…" (1–5 mi). Tema NÃO precisa de notícia atual: história forte e pouco contada > gancho de notícia.
- Piloto: "They Found a WWII Bomber in the Sahara. The Crew Was Gone." (Lady Be Good, 9:16 min, 101 frases ~1.500 palavras, 6 capítulos, Algenib 1.0). Motor canais/unseen/engine_v3: cena `route:N` (mapa ilustrativo recorrente, 6 estágios), `hook0` no CFG (texto do gancho no frame 0), `dossier_head`, modo `night`/`gray` em `photo:chave|modo`, `list` com fonte que cabe na coluna. Cena `num` é do Sudário (não usar).
- Fotos: TODAS do próprio caso (USAF, domínio público) ou do deserto real; nenhuma foto genérica cortada (regra do CANAIS.md). Commons: baixar com dlx.py (UA próprio, miniaturas padrão, 1 por vez — 429 passa sozinho com espera).
- Thumb: foto real do avião no deserto em tom de areia + círculo vermelho + "NO ONE / ON BOARD" + polaroid com os 9 rostos reais da tripulação (engine_v3/thumb_lbg.py).
- Status: APROVADO pelo usuário em 10/12 e AGENDADO (longo sex 11/12 20:00 id 461935823 uuid -627847238166691714; short sex 21:00 id 461935830 uuid 8060918767550483670). O estilo v3 (canais/unseen/engine_v3) é o PADRÃO do canal daqui pra frente.

## EXECUÇÃO QUI 10/12/2026 (tarefa automática) — só os shorts do Lady Be Good
- Longo de sex 11/12 já existia (piloto v3, rascunho) e a PAUTA mandava não fazer outro → feitos só os 7 shorts que faltavam, cortados do Lady Be Good, todos RASCUNHO no Metricool aguardando "aprovado" (junto com o piloto):
  sáb 12/12 13:00 "The Right Answer That Killed Nine Men" (rumo 330°, id 461874431) · sáb 21:00 "His Last 8 Days, Written in a Diary" (461874752) · dom 13/12 13:00 "April 5, 1943. 2:00 AM." (461874769) · dom 21:00 "He Walked 100+ Miles Across the Sahara" (Shelley, 461874790) · seg 14/12 13:00 "His Canteen Still Had Water" (Woravka, 461874810) · seg 21:00 "One Man Is Still Out There" (Vernon Moore, 461874835) · ter 15/12 13:00 "The Cursed Bomber?" (461874866).
- Roteiros: canais/unseen/roteiros/2026-12-11_ladybegood_short2…8.py (importam CFG de lbg.py = roteiro do longo copiado com esse nome). 34–49 s, Algenib 1.05, 1 faixa por short (Apprehension, Sad Trio, Penumbra, Despair and Triumph, Private Reflection, Long Note Three, Comfortable Mystery).
- Regras aprendidas na revisão: (1) com `hook0`, a 1ª cena do short TEM que ser `photo`/`zoom` — quote/bigtext/dossier/list embaixo do gancho ficam sobrepostos; (2) `list` no 9:16 agora é 1 coluna (antes 2 colunas estouravam a largura); (3) não pôr carimbo de outro avião sobre foto do Lady Be Good — use `stamp:dark|…`; (4) gancho não pode exagerar o fato ("canteen still full" virou "still had water").
- Fotos: img/ não fica no repo; baixar de novo com dlx.py a partir de roteiros/2026-12-11_ladybegood_creditos_fotos.json e depois SOBRESCREVER img/creditos.json com esse arquivo (o dlx grava autor "Unknown author" duplicado). "sea" e "b24s" dão 429 por muito tempo — os shorts não usam.
- Push: clone com --filter=blob:limit=2m + sparse-checkout sem *.mp4/*.wav (o clone cheio estoura o tempo); `git add --sparse` para os mp4 novos. Shorts recodificados a ~5,5 Mbps (25–35 MB).
- 10/12/2026: usuário respondeu "aprovado" → os 7 shorts agendados (draft false; ids novos 461935901, 461935908, 461935919, 461935929, 461935943, 461935947, 461935958). O piloto Lady Be Good (longo sex 20:00 id 461935823 + short sex 21:00 id 461935830) também já consta agendado → estilo v3 aprovado como padrão do canal.

## EXECUÇÃO SEG 14/12/2026 (tarefa automática) — Explosão de Halifax (longo ter 15/12 + 6 shorts)
- Tema: Halifax Explosion (06/12/1917). Escolhido por: história real forte e pouco contada fora do Canadá, virada dupla (a multidão parou pra assistir → janelas cegaram centenas; termina na árvore de Natal que a Nova Escócia manda pra Boston todo ano desde 1971 = gancho de DEZEMBRO), muitas fotos de domínio público (Nova Scotia Archives, LAC, LOC, NARA) e 6 momentos distintos para shorts.
- Longo: "They Watched a Ship Burn. Nobody Knew What Was Inside." 8:25, 90 frases (~1.420 palavras), 6 capítulos, Algenib 1.0. Thumb: nuvem real da explosão em laranja + "THEY WATCHED / A BOMB" + polaroid do Mont-Blanc com seta (engine_v3/thumb_halifax.py).
- Shorts (roteiro próprio, 35–41 s, Algenib 1.05, 1 faixa cada): ter 21h "They All Went to the Window" · qua 13h "His Last Message: Good-bye Boys" (Coleman) · qua 21h "Half a Ton of Iron Flew Over a City" (âncora) · qui 13h "December 6, 1917. 8:46 AM." · qui 21h "2,000 Dead. No One Was Punished." · sex 13h "Why Canada Sends Boston a Christmas Tree".
- Motor (engine_v3) ganhou: `clock:H:MM:SS|TEXTO` (relógio âmbar que corre do relógio anterior + barra/contagem até CFG clock_zero = motivo recorrente no lugar do medidor em histórias minuto a minuto), `shock:foto|TXT|SUB` (clarão + anel de onda de choque + tremida, som assets/sfx/explosao.wav sintetizado), CFG `music` (lista de faixas por capítulo lida pelo mix.py com SCR), CFG `hook0_y` (altura do gancho no 9:16 — usar quando o rosto fica embaixo do texto), `quote` encolhe a fonte para caber, dossier no 9:16 com foto menor (texto não fica sob a legenda), crédito "Unknown authorUnknown author" corrigido na leitura.
- dlx.py: miniatura de 1280 px dá 429 em arquivo nunca pedido; agora tenta 960 → 1280 → 500 → 330 (960 quase sempre está em cache). Mesmo assim ~1 foto/min: baixar SÓ as fotos usadas no roteiro (lista fneed), começando pelas do cold open.
- Regra reforçada na revisão: foto de DEPOIS da explosão (ruínas com neve) não pode ilustrar frase de ANTES (multidão olhando, navio chegando). Antes = harbor1900 / waterfront / mapa; depois = ruínas.
- Fatos conferidos: Canadian Encyclopedia, Maritime Museum of the Atlantic, Parks Canada, USNI Naval History (fev/2024), WGBH, Yankee Magazine. Onde divergem, número conservador (mortos ~2.000; âncora "mais de 2 milhas"; carga "mais de 2.500 t"; cegos "centenas").
- Cuidado com `pgrep -f` dentro de `bash -c` (casa com a própria linha de comando e trava a fila de render).
- Status 14/12 02:25: 7 RASCUNHOS no Metricool aguardando "aprovado" — longo ter 15/12 20:00 id 467116779 (uuid 6719459512282202222, thumb anexada); shorts 467117122 (ter 21h, uuid 5901159173620057433), 467117142 (qua 13h, uuid -2429032323389829206), 467117161 (qua 21h, uuid 8287408382682550254), 467117180 (qui 13h, uuid -4372269279388024725), 467117196 (qui 21h, uuid -8614198046491590511), 467117218 (sex 13h, uuid 4958228279853401007).
- 14/12/2026: usuário respondeu "aprovado" → os 7 AGENDADOS (draft false), conferido com getScheduledPosts. Ids novos: longo 467118107; shorts 467118122 (ter 21h), 467118137 (qua 13h), 467118147 (qua 21h), 467118154 (qui 13h), 467118163 (qui 21h), 467118168 (sex 13h). uuids iguais aos de cima.

## EXECUÇÃO QUI 17/12/2026 (tarefa automática) — Violet Jessop (longo sex 18/12 + 8 shorts)
- Tema: Violet Jessop, a comissária/enfermeira que estava nos 3 navios-irmãos (Olympic batido pelo HMS Hawke em 20/09/1911; Titanic, bote 16 com um bebê no colo; Britannic afundado por mina em 21/11/1916, hélices puxando os botes). Escolhido por: história real com virada tripla, rosto real (foto de uniforme VAD no Commons), muitas fotos PD dos 3 navios e 8 momentos distintos para shorts; fecha com mistério sem resposta (o telefonema "I was that baby"; o único bebê registrado no bote 16 morreu em 1931).
- Longo: "She Survived the Titanic. 4 Years Later, It Happened Again" 8:33, 94 frases (~1.410 palavras), 6 capítulos, Algenib 1.0. Medidor CURSED ↔ LUCKY ("LUCKY OR CURSED?"), régua de anos 1911/1912/1916. Thumb: Violet real em cartão com círculo vermelho + Titanic (pintura de Stöwer) azul gelado + "IT HAPPENED / AGAIN" + polaroids Titanic 1912 → Britannic 1916 (engine_v3/thumb_vj.py).
- Roteiros: canais/unseen/roteiros/vj.py (longo; o nome curto é o módulo importado) e vjs1…vjs8.py (shorts, importam CFG de vj). Fotos: roteiros/2026-12-18_violet_fotos_commons.json + _creditos_fotos.json (baixar com dlx.py e sobrescrever img/creditos.json).
- Shorts (35–43 s, Algenib 1.05, 1 faixa cada): sex 21h "She Survived the Titanic… Then This" (Moorland) · sáb 13h "An Officer Handed Her a Baby" (Healing) · sáb 21h "She Went Back for Her Toothbrush" (Dark Walk) · dom 13h "November 21, 1916. 8:12 AM." (Some Amount of Evil) · dom 21h "Same Captain. 7 Months Earlier." (Nowhere Land) · seg 13h "Too Pretty for the Job" (Clean Soul) · seg 21h "The Phone Rang: 'I Was That Baby'" (Ossuary 5 - Rest) · ter 13h "3 Ships. 3 Disasters." (Dreams Become Real).
- Motor: `grid` com 3 itens no 16:9 agora em 3 colunas; régua `year` só escreve o rótulo do marco mais recente (evita rótulos sobrepostos quando os anos são próximos). Créditos do dlx limpos ("AnonymousUnknown author" → "Unknown author").
- Regras aprendidas: hook0 no 9:16 cabe até ~17 caracteres na 1ª linha ("AN OFFICER HANDED HER" estourou); foto pequena (Kea, 330 px) não serve para `zoom` — trocada pela capa do NYT de 1916. Clone sparse sem *.wav quebra o mix: incluir `/assets/sfx/*` no sparse-checkout.
- Fatos conferidos: Wikipedia (Violet Jessop, HMHS Britannic, RMS Olympic), Mental Floss, Today I Found Out, memórias "Titanic Survivor" (1997). Britannic: ~55 min, 30 mortos de 1.066; Titanic > 1.500 mortos.
- Status 17/12 02:05: 9 RASCUNHOS no Metricool aguardando "aprovado" — longo sex 18/12 20:00 id 472275643 (uuid 3111154061102367092, thumb anexada e confirmada); shorts 472276000 (sex 21h, uuid -7504346745517814273), 472276025 (sáb 13h, uuid -2497360362106304908), 472276045 (sáb 21h, uuid 8200695049908014833), 472276070 (dom 13h, uuid -2226764012425623687), 472276094 (dom 21h, uuid -5151562901596779707), 472276118 (seg 13h, uuid 6293319493375118459), 472276147 (seg 21h, uuid -7976625758561940878), 472276169 (ter 22/12 13h, uuid -4432217997526414376).
- 17/12/2026: usuário respondeu "aprovado" → os 9 AGENDADOS (draft false), conferido com getScheduledPosts (thumb do longo mantida). Ids novos: longo 472280785; shorts 472280794 (sex 21h), 472280802 (sáb 13h), 472280808 (sáb 21h), 472280814 (dom 13h), 472280824 (dom 21h), 472280830 (seg 13h), 472280841 (seg 21h), 472280852 (ter 13h). uuids iguais aos de cima.
