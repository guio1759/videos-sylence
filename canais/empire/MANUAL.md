# EMPIRE MATH — manual do canal (criado em 03/12/2026)

Canal em INGLÊS sobre "pra onde vai o dinheiro", sem rosto. Decisão do usuário (03/12): misturar dois nichos que pagam bem:
- **A) Ascensão e queda (business case study)**: empresa CONHECIDA, 9–12 min. Ex.: "How Nokia Lost a $150B Empire", "The One Decision That Killed Toys R Us".
- **B) Como o dinheiro funciona (economia do dia a dia)**: 8–10 min. Ex.: "Why Your Groceries Cost 40% More", "How Airlines Actually Make Money", "Where Your Netflix Money Goes".
- Alternar A e B toda semana (1 de cada). Nunca dois iguais seguidos.

## Grade (CANAIS.md)
Longos qua e sáb 21:00 (America/Sao_Paulo; 19:00 em Nova York). Shorts 14:00 e 22:00 todo dia, CORTADOS do longo: longo de qua → 6 shorts (qua 22:00 … sáb 14:00); longo de sáb → 8 shorts (sáb 22:00 … qua 14:00).

## Roteiro (padrão dos líderes do nicho: ColdFusion, MagnatesMedia, How Money Works, Modern MBA)
- 1.400–1.800 palavras para 10–11 min. Frases curtas, tom de conversa inteligente.
- **A) seis batidas**: cold open 0:00–0:45 com o RESULTADO primeiro ("This company was worth $150 billion. Six years later, almost nothing."), sem logo/intro/"subscribe" → setup (por que dava certo) → A DECISÃO (a única escolha que o vídeo inteiro explica) → o desmoronamento em cadeia de causa e efeito (nunca lista de fatos) → o que sobrou, com números concretos (dinheiro, pessoas, marca) → UMA lição transferível.
- **B)** cold open com o número que dói no bolso → o mecanismo passo a passo (quem ganha cada centavo) → o "vilão" escondido → o que o espectador pode entender/observar (SEM conselho financeiro).
- Re-gancho a cada 2–3 min ("But that's not the part that killed them.").
- Fontes PRIMÁRIAS: relatórios anuais/10-K, comunicados, dados oficiais (BLS, Fed, IATA etc.), reportagens da época. Todo número conferido em 2 fontes; listar fontes na descrição.

## Regras que protegem a monetização (política de "inauthentic content" do YouTube, jul/2026)
- Nada de "template" igual em todo vídeo: variar abertura, paleta por empresa, tipo de gráfico e estrutura entre A e B.
- Análise original em todo vídeo (a decisão central, o cálculo próprio, a comparação que ninguém fez).
- NUNCA persona de IA dando conselho financeiro/jurídico; nada de "invista em X", "compre Y". É explicação, não recomendação.
- NUNCA trechos de TV/notícia (claim). Visual = gráficos animados (PIL/gfx), linhas do tempo, mapas, logos em uso jornalístico, fotos livres (Wikimedia Commons/Pixabay) com crédito na tela.

## Visual e som
- 16:9 nos longos; visual muda a cada 3–5 s; gráficos animados são a marca do canal (barras crescendo, contador de dinheiro, ação despencando, mapa).
- Paleta base: preto/grafite + dourado + uma cor da empresa do episódio.
- Thumb: 2–3 palavras gigantes + logo/objeto + seta/gráfico caindo; título no padrão "how X lost Y" / "why X costs Y".
- Voz: Google Chirp 3 HD em inglês (grátis), DIFERENTE da do Unseen Story; registrar aqui a voz escolhida na 1ª produção e manter.
- Trilha Kevin MacLeod calma/tensa (crédito só na tela final). Efeitos nos gráficos (toolkit/common/sfx_encaixe.py) e checagem com sfx_ouvido.py.
- Motor: toolkit/doc_final (doc.py, scenes.py, roteiro.py, thumb.py) do Sylence.

## Shorts (cortados do longo)
9:16 nativo (nunca 16:9 com faixa), 30–50 s, o número mais chocante ou a virada do longo, gancho próprio no 1º segundo, CTA "full breakdown on the channel". Legendas em inglês.

## Publicação
Metricool, marca "Empire Math" = blogId 8551352 (YouTube UCDooD1RO3JxW3mqsWwpQ4NA). SÓ YOUTUBE (decisão do usuário 03/12: nada de TikTok/Instagram neste canal). Rascunho ("draft": true) e só publica com o "aprovado" do usuário. Longo: só YouTube (type "video", public, EDUCATION, madeForKids false). Shorts: só YouTube (type "short"). Idioma do vídeo e áudio: inglês. Sem Facebook, sem crédito de música no texto.
Canal do YouTube: o usuário reaproveitou um canal antigo dele (vídeos antigos devem ficar privados).

## Motor próprio do canal (criado em 03/12/2026 na 1ª produção) — toolkit/empire/
O doc_final do Sylence é todo de futebol; o Empire Math usa um motor enxuto próprio (copiar para /home/claude/em e rodar de lá; caminhos internos apontam para /home/claude/em e /home/claude/vs = clone do repo):
- `roteiro.py` (CAPS: capítulos com trilha e lista de (cena, frase)) — exemplo: canais/empire/roteiros/2026-12-05_spirit_longo.py.
- `voz.py` → Google Chirp 3 HD **en-US-Chirp3-HD-Orus**, speakingRate 0.95 no longo e 1.04 nos shorts, uma chamada por frase, silêncios aparados (pausa 0,36 s). VOZ FIXA DO CANAL (diferente do Algenib do Unseen).
- `engine.py` = cenas em PIL que funcionam em 16:9 e 9:16 (setsize): big (palavra gigante), count (contador de dinheiro), vs (dois cartões), tl (linha do tempo), receipt (recibo de tarifas), chain (cadeia de causa e efeito), bars (gráfico de lucro/prejuízo), stock (ação despencando), fleet (grade de ícones), plane (foto noturna/cinza ou avião desenhado mudando de cor), photo (Ken Burns), quote (citação datilografada), chap (capítulo), end (tela final com crédito da trilha). Fundo grafite com grade, dourado da marca + cor da empresa; cenas big/count podem ter foto desfocada no fundo. Fontes Bebas + Inter (sem glifos ↑ ✓ …: escrever por extenso).
- `render.py timeline|video A B|audio` (2 processos em paralelo, ~8 min p/ 9 min de vídeo) e mux com ffmpeg; `shorts.py voz|render s1..s8` (legenda 3 palavras por bloco, palavra atual amarela, sem atravessar frases; número do gancho já cheio no 1º frame); `thumb.py`.
- Fotos: toolkit/common/fotos_cc.py (Openverse/Wikimedia) com crédito na tela; descrição lista as páginas.
- Trilhas usadas no nº 2 (gift cards): Hidden Agenda, Lightless Dawn, Spy Glass, Cool Vibes (Cipher não baixou do incompetech). Próximo: variar de novo.
- Trilhas usadas no nº 1: The Complex, Investigations, Darkling, Dark Times, Ossuary 6 - Air (Kevin MacLeod, baixadas de incompetech.com). Variar no próximo.
- Revisão: sfx_ouvido.py acusa poucos "cortes secos" porque as transições são suaves; aceitável. Loudness ~-14,8 LUFS; shorts com alimiter (pico ≤ -1 dB).

## Motor — atualização 09/12/2026 (ep. 2)
- engine.py ganhou cenas GENÉRICAS (use no lugar das que têm dados da Spirit embutidos): gcard (cartão-presente com saldo contando e carimbo opcional), people (grade 10x10 de pessoas com %), bars2 (barras com dados e unidade "$#M"), receipt2 (recibo com itens/valores e rodapé), ledger (dois cartões "WE OWE YOU"/"REVENUE" com moeda passando = contabilidade), dollar (barra de 1 dólar dividida em centavos). Cor do episódio: EMER (verde).
- O roteiro.py agora define CHNAME, BGPH, MUSIC, PHOTOS, END_Q e NEG (render.py lê de lá); shorts_rot.py define HEADER, TRACKS e TNAME. bars/receipt/stock/fleet antigos continuam presos à Spirit.
- Clone: o branch é grande; usar `git clone --depth 1 --filter=blob:limit=5m --no-checkout` + `git sparse-checkout set --no-cone '/*' '!*.mp4'` (o clone completo estourou 2 min) e `git add --sparse` para os mp4 novos. Os .wav de assets/sfx são necessários.
- Shorts: o gancho com contador começa em t+2,0 s para o número já estar cheio no 1º frame; em 9:16 o texto de apoio do ledger e o % do people ficam acima da legenda (corrigido).
- Duração: 1.470 palavras deram 8:00 com Orus 0,95. Para 9–10 min, mirar ~1.700 palavras.

## Temas já usados
- 05/12/2026 (sáb) · A · **Spirit Airlines** — "The $3.8 Billion Decision That Killed Spirit Airlines" (8:47). Decisão central: aceitar a JetBlue (US$ 33,50/ação, US$ 3,8 bi) em vez da Frontier, contra o aviso do próprio CEO; juiz bloqueou (16/01/2024), 2 falências, fim em 02/05/2026. Thumb "$3.8B MISTAKE". 8 shorts (sáb 22:00 → qua 14:00).
- 09/12/2026 (qua) · B · **Gift cards / breakage** — "Starbucks Makes $200 Million a Year From Coffee Nobody Drinks" (8:00). Três jeitos de a loja ganhar com um vale-presente: float (Starbucks: US$ 15,2 bi carregados no FY2025, US$ 1,75 bi parados em 28/09/2025), breakage (US$ 222,4 mi no FY2025 = ~1,5 centavo por dólar carregado, ~US$ 609 mil/dia — cálculo nosso) e upsell (First Data 2018: US$ 59 acima do valor). Bankrate 2024: 43% com cartão não usado, média US$ 244; estimativa própria US$ 11–27 bi parados. CARD Act 2009 (5 anos; taxa só após 1 ano). Thumb "$222M FOR NOTHING". 6 shorts (qua 22:00 → sáb 14:00). APROVADO pelo usuário em 08/12 e agendado (draft false): longo 460087727 (uuid 797947951460536197); shorts 460087738, 460087751, 460087760, 460087767, 460087783, 460087789. Fontes: Starbucks 10-K FY2025, Bankrate/YouGov 2024 e 2020, NRF, Fed (Reg. E 2010), First Data/PYMNTS.
- Próximo (sáb 12/12) deve ser formato **A** (ascensão e queda).
- 16/12/2026 (qua) · B · **Companhias aéreas x cartões de crédito** — "Why Airlines Make More From Credit Cards Than Flying" (8:04, 1.512 palavras, Orus 0,95). Mecanismo: o swipe (taxa média ~1,6% = Nilson 2024: US$ 187,2 bi / US$ 11,9 tri, cálculo nosso) → o banco compra milhas da aérea com dinheiro → a milha vira assento vazio + receita (Delta: US$ 4,2 bi de award travel em 2025). Números: Amex pagou US$ 8,2 bi à Delta em 2025 (+11%) vs lucro operacional ajustado US$ 5,8 bi (1,4x; ~14% da receita ajustada); ~US$ 22,5 mi/dia e ~US$ 41 por cliente (cálculo nosso); 2018 US$ 3,4 bi; gasto nos cartões ~1% do PIB (Bastian); United 2019: MileagePlus US$ 5,3 bi, 71% de venda a parceiros, EBITDA US$ 1,8 bi; 2020: United US$ 5 bi (programa ~US$ 22 bi) e Delta US$ 9 bi garantidos pelas milhas; American 2025: US$ 6,2 bi de parceiros vs lucro líquido US$ 111 mi; IdeaWorks: retorno das milhas caiu ~metade desde 2019; United desde 02/04/2026: 3 vs 6+ milhas/US$. Vilão: taxa de cartão embutida no preço para todos. Thumb "$8.2B / NOT FROM FLYING" (avião real recortado + cartão dourado + seta). Títulos considerados: "Amex Paid Delta $8.2 Billion. Flying Made Less.", "Your Credit Card Is Secretly Paying for Airlines", "How Airlines Became Banks With Wings", "Delta's Most Profitable Product Isn't a Flight". APROVADO pelo usuário em 16/12 e AGENDADO (draft false; novos ids 471515086, 471515107, 471515125, 471515145, 471515164, 471515185, 471515208 — uuids abaixo não mudam). Ids antigos: longo 470307639 (uuid -3818417316411585963); shorts s1 qua 22:00 470308035 (-8271971997569498829), s2 qui 14:00 470308075 (-6616517992841851490), s3 qui 22:00 470308123 (-1134324138693278868), s4 sex 14:00 470308141 (-1566553710544468378), s5 sex 22:00 470308171 (-5751431321776600808), s6 sáb 14:00 470308197 (-8660788443495579088). Shorts 31–36 s, -15 LUFS, todos no ângulo "como ganham dinheiro" com número no título. Trilhas: Bass Walker, Opportunity Walks, Pamgaea, Cut and Run, Vibing Over Venus, Easy Lemon (longo); Hep Cats, Local Forecast - Elevator, Wallpaper, Carefree, Life of Riley, Breaktime (shorts). Roteiros em canais/empire/roteiros/2026-12-16_airlines_*.
- Próximo longo (sáb 19/12): formato **A** (ascensão e queda).
- 19/12/2026 (sáb) · A · **The Children's Place** — "How The Children's Place Went From $2 Billion to $31 Million" (9:04, 1.607 palavras, Orus). Tema em alta: Chapter 11 em 08/11/2026 e fechamento de TODAS as ~500 lojas (EUA/Canadá). Decisão central (análise nossa): no FY2022 (vendas -10,8%, prejuízo de US$ 1,1 mi, caixa de US$ 16,7 mi no fim do ano, US$ 287 mi no revolver) gastou US$ 92,9 mi recomprando ações (10-K) = ~5,5x o caixa; ~US$ 870 mi recomprados de 2009 a mar/2018. Vilão externo: Cat & Jack da Target (~US$ 2 bi no 1º ano; ~US$ 3 bi em 2026). Cadeia: liquidez ~US$ 45 mi (fev/2024) → Mithaq 54% em 3 pregões + empréstimo US$ 78,6 mi sem juros → Elfers sai (mai/2024) → vendas US$ 1,386 bi (FY24) e 1,209 bi (FY25) → 19 lojas abertas no Q2 2026 (-18,9%) → dívidas US$ 881,3 mi x ativos 742,3 mi → reservas de US$ 60 mi dos bancos → Chapter 11. Fim: lance inicial da Mithaq US$ 31 mi só pelas marcas (incl. Gymboree, comprada por US$ 76 mi em 2019; Bain pagou US$ 1,8 bi em 2010); ação US$ 149 → US$ 0,31; vale-presente até 12/12. Cuidado jurídico: "wrong buyer"/falta de experiência = alegação dos credores, citada como tal; leilão ainda pendente (descrição avisa). Thumb: "$2B" riscado → "$31M" + foto real da loja com placa "75% OFF" circulada + "EVERY STORE CLOSING". Títulos considerados: "The $93 Million Mistake That Killed The Children's Place", "Why Every Children's Place Store Is Closing", "The Children's Place Bought Its Own Stock. Then It Collapsed.", "From $149 to 31 Cents: The Fall of The Children's Place". Trilhas: Covert Affair, Sneaky Adventure, Hard Boiled, Nerves, Lost Frontier, Lasting Hope (longo); Mining by Moonlight, Five Card Shuffle, Investigations, Wholesome, Clenched Teeth, Spy Glass, Dreamer, Heavy Interlude (shorts). APROVADO pelo usuário em 17/12 e AGENDADO (draft false; novos ids: longo 473691874, shorts s1–s8 473691484, 473691498, 473691510, 473691523, 473691532, 473691548, 473691558, 473691567 — uuids abaixo não mudam). Ids antigos dos rascunhos: longo 473679100 (uuid 1584095435312025544, thumb confirmada); shorts s1 sáb 19 22:00 473679649 (5336105237132167822), s2 dom 20 14:00 473679672 (3738045610561388840), s3 dom 20 22:00 473679696 (7875380144266691673), s4 seg 21 14:00 473679715 (6694688873799566410), s5 seg 21 22:00 473679736 (-8062453302615127568), s6 ter 22 14:00 473679766 (-3106470961825953312), s7 ter 22 22:00 473679787 (-4971788419434330832), s8 qua 23 14:00 473679813 (-1434730850562783800). Shorts 30–39 s, ~-14,9 LUFS. Roteiros em canais/empire/roteiros/2026-12-19_childrensplace_*.
- Próximo longo (qua 23/12): formato **B** (como o dinheiro funciona) — ideias B na lista abaixo.
- Ideias B ainda não usadas: "Where your Netflix money goes", "Why your grocery bill went up", "How BNPL (Klarna/Affirm) makes money".

## O que funciona
- 14/12/2026 (dados 07–13/12; YouTube só até 10/12): 399 views na semana (vs 93), inscritos 19→21. Longo Spirit (05/12) 119 views, 43 s médios; longo Starbucks (09/12, piloto v2) só 12 views, mas **3:06 médios (4x o Spirit)** — o v2 segura quem entra, falta descoberta (título/thumb). Longo Costco (12/12) sem dados ainda.
- Shorts: melhor "How Spirit Made Money Selling the Cheapest Seats" 180 views (explica o modelo de negócio); "Spirit Said Yes to $33.50" 77. Shorts de notícia/queda ("Asked for $500 Million", "Lost 47% in One Day", "What's Left of Spirit") 0–2 views. **Short que ensina "como a empresa ganha dinheiro" > short de manchete.**
- A partir da semana que vem, comparar o Costco (formato B) com o Starbucks.
- **Mudar esta semana:** shorts cortados do longo sempre no ângulo "como ganham/perdem dinheiro" com número no título; nada de short-manchete.

- 07/12/2026: 1º longo (Spirit Airlines, 05/12) e 2 shorts publicados; a API do YouTube ainda não trouxe views (atraso de 2–3 dias). Inscritos 18→19. Comparar no relatório de 14/12.


## PILOTO v2 (09/12/2026, pedido do usuário: "tá muito ruim ainda e flopando"; foco nos LONGOS)
- Diagnóstico: Spirit 78 views (45 s médios em 8:47); shorts 2–179 views com 6–11 s médios. Visual de "slide": número parado 6 s sobre foto BORRADA, muito espaço vazio, quase nunca a coisa real na tela; foto de fundo em rodízio aleatório.
- Mudanças (toolkit/empire_v2): fundo das cenas big/count = foto NÍTIDA escurecida e escolhida pela frase (SCENE_BG no roteiro; sem foto que combine = fundo liso); foto com outro formato aparece INTEIRA num cartão (sem corte); `HOOK0` = texto do gancho no frame 0 (longo e short); `bars2` com casa decimal.
- Tema: empresa que TODO MUNDO conhece + 1 decisão/mecanismo surpreendente (Costco: o cachorro-quente de US$ 1,50 desde 1984 → as taxas de sócio = ~2/3 do lucro). Título "Why Costco Will Never Raise the Price of This Hot Dog"; thumb fundo vermelho saturado + rosto real do fundador (Commons, domínio público) + foto real do produto + "$1.50 / FOREVER?".
- Status: APROVADO pelo usuário em 10/12 e AGENDADO (longo sáb 12/12 21:00 id 461935840 uuid -606613654392519526; short sáb 22:00 id 461935844 uuid -1098560624209213795). O motor toolkit/empire_v2 (números v3 em papel: gfx3.py) é o PADRÃO do canal: use-o no lugar de toolkit/doc_final. Os outros 7 shorts do Costco (dom 13/12 → qua 16/12) foram feitos pela tarefa de qui 10/12 (ver abaixo).

## NÚMEROS v3 (10/12/2026 — usuário: "muito feio como mostra os números, parece slide e IA")
- toolkit/empire_v2/gfx3.py substitui as cenas big, count, vs, tl, chain, bars2 e dollar: papel com textura, número gigante alinhado à esquerda com marca-texto amarelo, sublinhado/círculo "à mão" em vermelho, anotação manuscrita (Caveat) com seta, preços como etiquetas de prateleira com sombra, linha do tempo como régua com etiquetas penduradas, causa-e-efeito em post-its com setas à mão, frações como nota de 1 dólar cortada. Sobre foto: texto branco grande à esquerda com degradê. No short, os números também vão no papel (foto só na citação).
- `vs` usa `pick`: 1 = esquerda vence, 2 = direita vence, 0 = os dois (lado perdedor fica apagado; se o vencedor é "NO/NEVER", o outro leva um X à mão).
- A textura do papel pesa no arquivo: longo de 8 min a CRF 20 passa de 100 MB → re-encode 2 passes a 1450k (98 MB). Para > 8 min, 1300k.
- Rascunhos atualizados no Metricool com as versões v3 (arquivos *_v3.mp4).

## Shorts Costco s2–s8 (tarefa de qui 10/12/2026) — APROVADOS e agendados em 10/12 (draft false; novos ids 463164115, 463164123, 463164134, 463164145, 463164156, 463164164, 463164171; uuids abaixo não mudam)
- s2 dom 13 14:00 "Costco Loses Millions on This $4.99 Chicken. On Purpose." (id 463162341, uuid -8891931748492229120) · s3 dom 13 22:00 "Costco Keeps Just 3 Cents of Every Dollar You Spend" (463162382, -3171160443792504191) · s4 seg 14 14:00 "81 Million People Pay Costco Just to Walk In" (463162408, 4837924673292750168) · s5 seg 14 22:00 "Costco vs Sam's Club: The Great Hot Dog Price War" (463162432, 6130159149155959745) · s6 ter 15 14:00 "Even Losing $1 per Hot Dog, Costco Would Still Win" (463162456, -9101736851559134427) · s7 ter 15 22:00 "Costco Raised One Price in 2024. Members Barely Blinked." (463162473, 7904561833660272120) · s8 qua 16 14:00 "Costco Sells More Hot Dogs Than Every MLB Ballpark" (463162499, 5861779606662628712). 31–35 s cada, -15 LUFS.
- Roteiro em canais/empire/roteiros/2026-12-12_costco_shorts.py. shorts.py agora aceita `HOOKS = {sid: (linha1, linha2)}` por short; só usar gancho sobreposto quando a 1ª cena é FOTO (sobre count/vs/big ele cobre o rótulo — nesses o próprio número cheio no 1º frame é o gancho).
- Trilhas (uma por short): Thinking Music, Fretless, Daily Beetle, Bossa Antigua, Funky Chunk, Groove Grove, Off to Osaka.
- Fotos: o repo não guarda as fotos (só créditos + página no JSON de créditos). O Commons deu muito 429 (downloads travaram 10 min): baixar só as fotos necessárias, uma por vez, com pausas; sprev2.py faz a prévia de vários shorts.
- Próximo longo (qua 16/12): formato **B** (Costco foi A+B, Spirit A, gift cards B → alternar; ideias B na lista acima).

## Notas de produção (16/12/2026, ep. airlines)
- Motor usado: toolkit/empire_v2 (não o doc_final). Copiar para /home/claude/em, `ln -s /home/claude/videos-sylence /home/claude/vs`, fotos em /home/claude/em/fotos + creditos.json.
- gfx3 `chain` no 9:16: post-its agora vão de 0,17H a 0,66H (tamanho 0,40W) para não cobrir a legenda (antes o 4º post-it ficava em cima dela).
- Fotos: Wikimedia barra download de ORIGINAL ("robot policy") — sempre miniatura 1280 via fotos_cc._thumb; foto com largura < 1280 não tem miniatura 1280 (usar outra). Pixabay API dá 403 neste ambiente. Conferir moeda/idioma na foto (a do terminal mostrava £ e foi trocada).
- Render com 2 CPUs: vídeo do longo ~5 min (2 processos), 2 passes a 1400k ~8 min (8:04 → 98 MB), cada short ~2 min.
- thumb_airline.py: recorte de avião por cor do céu (sem rembg) funciona bem para foto com céu azul limpo.

## Notas de produção (17/12/2026, ep. Children's Place)
- Wikimedia: Openverse e a API do Commons/enwiki deram 429 a sessão inteira (a API da enwiki funcionou 1x para listar as imagens de um artigo: action=query&prop=images). O que FUNCIONA: baixar a miniatura direto de upload.wikimedia.org pelo md5 do nome (toolkit/empire_v2/fotos_upl.py) e tirar autor/licença do HTML da página do arquivo (fotos_cred.py; curl na página /wiki/File: responde 200).
- Clone com `--filter=blob:none` + sparse sem *.wav quebra o áudio: incluir '/assets/sfx/*.wav' no sparse-checkout antes do setup.sh (o setup também procura musicas.py em /home/claude/videos-sylence: rodar `python3 toolkit/common/musicas.py baixar todas` do clone e linkar /home/claude/musica/*.mp3 em /home/claude/em/music).
- Glifo "→" não existe na Bebas do hook0: escrever "TO". Longo de 9:04 a 1300k deu 101 MB → 1150k (2 passes) = 87 MB.
- Short com 5 frases curtas + END fica em ~28 s: escrever 6–7 frases (ou frases mais longas) para passar de 30 s.
