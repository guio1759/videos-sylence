# CONTOS SOMBROSOS — manual do canal

Terror e folclore brasileiro em pt-BR. YouTube, TikTok e Instagram. Marca Metricool **8387429**.
Leia também CANAIS.md (grade, aprovação, regras gerais).

## 🧱 PADRÃO VISUAL NOVO: FILME 3D EM PEÇAS (pedido do usuário 26/12/2026) — VALE PARA TODO LONGO E SHORT DAQUI EM DIANTE, acima dos motores antigos (pintura, esqueleto 2D, vetorial)
Usuário, ao mandar um vídeo de criaturas 3D feitas de milhares de peças (@moldr.dev): "faz uns negócio foda assim nos próximos vídeos, vamo usar toda capacidade pra fazer algo genial". E: "bastante coisa acontecendo mas nada perdido, clímax, plot twist, bonecos com história e bem trabalhados, sons legais, cenários lindos que encaixem com os personagens, NUNCA taque os personagens aleatoriamente no cenário, fluidez, início muito forte", "não quero coisa feia nem bugada, já tô vendo os personagens atravessando a cadeira".
- **Modelo: canais/contos/historias/mula/** (A MULA SEM CABEÇA). src/ = three.js: `pecas.js` (peças instanciadas, pelo, montagem/explosão em peças), `motor.js` (luz, brilho, cor de cinema, tela em pé), `gente.js` (boneco com esqueleto, rosto que atua, boca sincronizada, mãos com dedos, andar/correr, IK), `elenco.js`, `casas.js` (cozinha, quarto, igreja, encruzilhada), `vila.js` (rua colonial), `mula.js` (criatura + fogo), `filme.js` (as ~150 tomadas, uma função por tomada, tempo vindo de tempo.json).
- **Fluxo**: roteiro.py (falas) → voz no Speko → alinha.py (whisper) → tempo.py (narração, tempos, boca) → filme.js → `node folha.js pasta 0 999` (3 quadros por tomada + DETECTOR DE COLISÃO) → corrigir → rend.sh (1080p, 24 q/s, 2 processos, ~2h30 para 8:40) → mix.py (casco no instante em que a pata toca o chão) → fim.sh. Setup: `npm i three esbuild`; copiar src/ para uma pasta com pub/index.html, tempo.json e titulo.ttf (Anton).
- **Nova história = novos personagens, criatura e lugar**: trocar elenco.js/criatura/cenários; reaproveitar pecas, motor, gente.
- **Checagem obrigatória antes do render final**: (1) detector sem avisos; (2) olhar a folha inteira e procurar rosto escondido, câmera dentro de alguém, mão que não encosta, objeto flutuando, rosto escuro, fogo/luz estourando o rosto; (3) tiras quadro a quadro das ações difíceis; (4) nenhuma tomada com mais de ~6 s sem corte ou ação nova; (5) sentar: quadril acima do assento, saia cobrindo a coxa, coxa fora da mesa.
- **Tela em pé (shorts)**: abrir com W=1080 H=1920; `enquadra()` gira e abre a câmera sozinha para caber quem está em cena; `window.FOCO` para objeto.
- SwiftShader: SEM antisserrilhado por hardware (deixa 2,4x mais lento), material Lambert, 4 luzes pontuais fixas.

## 🔁 LONGO E SHORTS SEMPRE NA MESMA VERSÃO (falha nossa, cobrada pelo usuário em 25/12/2026)
Em 22/12 ele aprovou o esqueleto "inclusive nos shorts", mas só o longo foi trocado: os 8 shorts da luz vampira ficaram na v1 (imagem entortada), já agendados, e o short 1 foi ao ar assim.
- Mudou o visual, o som ou o roteiro do longo? Os shorts daquela história são refeitos ANTES de dar a tarefa por pronta. Se não der tempo, avisar na hora.
- Ao conferir a agenda, não basta existir post: abrir 3 quadros da mídia de cada um e ver se está no padrão atual (esqueleto, 9:16 nativo, sons novos).
- **Shorts 2 a 8 da luz vampira REFEITOS em 25/12** (contos/2026-12/Luz_vampira_v3_shortN.mp4, mesmos uuids e horários).
- **COMO FAZER SHORT COM ESQUELETO (modelo: canais/contos/historias/luz_shorts/shorts_esqueleto.py, usar junto com colares2/)**: mesma câmera do motor em 1080x1920 (janela de ~415 x 740 unidades de um cenário 1344x768). Bonecos com 400 a 540 de altura (o longo usa 350). Trio: x 505/650/795. Um ator: h 520 a 540. Paciente/interlocutor do lado para onde o outro OLHA. Cotovelo de frente: negativo = mão na frente do corpo; nunca os dois braços a -90 (vira um X); mão na cintura = (24,-81). Boca com bigode: abrir no máximo .25. Legenda y=1440; nada importante abaixo de y=1400.
- Peças novas prontas: homem de camisa verde (hom, hom_f, hom_c), moradora (mul_f, só gestos leves: a manga deforma se dobrar muito), avó deitada dormindo/acordada, neta com braço que mexe, espingarda presa nas duas mãos (`atira`), `prop()` para prender objeto na mão, cenários `quintal` e `quarto` vazios. Fichas em luz_shorts/art_jpg.
- **Voz sem gastar saldo**: para refazer visual ou som de um short pronto, separar a narração com `python3 -m demucs --two-stems vocals` (30 s por short) e silenciar as pausas (palavras_da_voz.py). Ficou limpa e custou zero.
- Memória (8 GB): no máximo 2 renders ao mesmo tempo e NENHUM prep.py/bank.py junto. rend.sh faz 4 pedaços, 2 por vez, ~4 min por short.

## 🎯 TESTE DA IDENTIFICAÇÃO (decisão do usuário 25/12/2026) — PRIMEIRO PASSO DE TODO VÍDEO, antes de roteiro, voz e arte
Usuário, sobre o longo da luz vampira: "ngm sabe oq é Colares, então dificilmente vão clicar no vídeo, pq não tem uma identificação com o público (…) pros próximos não cometermos mais esse erro".
1. **Tema**: a pessoa comum precisa reconhecer NA HORA pelo menos uma coisa: crendice que a família dela falava, lenda que aprendeu na escola, caso que todo brasileiro já ouviu falar, ou uma situação da casa dela (cama, porta, espelho, janela, banheiro, vó, mãe, rua de noite). Se precisa explicar o que é antes de dar medo, o tema NÃO serve.
2. **Título e thumb**: PROIBIDO nome que o público não conhece (cidade pequena, operação, militar, sigla, pesquisador, apelido regional). O nome entra só DENTRO do vídeo e na descrição. O título fala do medo e da situação, de preferência com "você/sua".
   - Errado: "NÃO DURMA em Colares: a LUZ VAMPIRA Que a FAB Investigou". Certo: "A Luz Que Atacava Quem DORMIA (Caso REAL no Brasil)".
3. **Caso real (quinta)**: só (a) caso famoso no Brasil inteiro (ET de Varginha, Chupa-cabra, Edifício Joelma…) ou (b) caso pouco conhecido cujo medo é universal e cabe em 1 frase SEM nome próprio. Se não passar, trocar por lenda conhecida.
4. **Lenda (quinta)**: as que todo mundo conhece primeiro. Criatura regional só com título de situação ("Se Alguém Assobiar…"), sem depender do nome dela.
5. **Prova obrigatória**: antes de produzir, escrever 5 títulos e responder para cada um: "alguém de 15 anos em qualquer estado, sem contexto, entende em 2 segundos e sente que podia ser com ele?" Só segue com SIM claro; se nenhum passar, trocar o TEMA, não só o título. Registrar aqui no manual o título escolhido e o porquê, e pôr na mensagem final ao usuário a linha "Identificação: …".
6. **Números (views dos longos até 25/12, Metricool; os mais novos ainda crescem)**: cama virada pra porta 623 · Pisadeira/dormir de barriga pra cima 475 · Loira do Banheiro 422 · tio na lua cheia 352 · chinelo virado 285 · telhado 220 · Matinta 163 · espelho 85 (3 dias) · O Chamado 44. Quem lidera é lenda ou hábito que todo mundo conhece. Identificação é condição para o clique, não garantia: gancho e thumb continuam contando.

## 🔊 SOM DE TERROR (pedido do usuário 25/12/2026) — OBRIGATÓRIO em todo longo e short do Contos
Usuário: "vc só tem um de susto que é uma pessoa gritando, vc colocou isso até quando a luz chegou, nada a ver".
- **O som é da COISA que aparece, não um susto genérico.** Luz = som de luz/OVNI; porta = porta; bicho = bicho; aproximação = crescendo; aparição = batida/susto sem voz. Grito, risada e choro SÓ quando tem alguém em cena fazendo aquilo naquele instante. Se a frase diz "não conseguiu gritar", grito é proibido (erro do short 1 da luz vampira; corrigido no `_v2`).
- **Biblioteca nova: assets/sfx_terror (125 sons)** + catalogo.json (tipo, uso, pico, crédito) + `toolkit/common/som_terror.py` (ler o cabeçalho). `python3 toolkit/common/som_terror.py luz_ovni` lista um tipo. Tipos: susto, batida, sobe, luz_ovni, fantasma, criatura, voz_humana, risada, objeto, coracao, clima, passagem, aviso.
- **Usar a classe `Terror`** no mix.py novo no lugar de `("grito", …)` e `("stinger_3", …)` repetidos: ela põe o PICO do som no quadro do corte, recusa voz/risada/criatura sem `quem=`, recusa susto repetido e limita grito e susto grande. NÃO copiar a lista de efeitos do colares2/mix.py (tem 3 gritos sem ninguém gritando).
- Variar: nunca o mesmo susto duas vezes no vídeo e não abrir dois vídeos seguidos com o mesmo som. Anotar aqui os sustos usados em cada história. Silêncio de 0,5 a 1 s antes do susto assusta mais que volume.
- `assets/sfx/sussurros.wav` soa como fungada/ronco, não sussurro: não usar como sussurro. Continua valendo o SOM LIMPO do CANAIS.md (voz sempre na frente).
- Clone parcial: incluir `/assets/sfx_terror/` no sparse-checkout. 12 sons vieram de dois vídeos do usuário (@doriangrowth e @anomal1ng, grátis, confirmado pelo usuário em 25/12: pode usar à vontade); os outros são CC0 do OpenGameArt ou montagem nossa.

## 🦴 PEDIDO DO USUÁRIO 22/12/2026 (depois de ver Colares) — VALE PARA TODOS OS PRÓXIMOS VÍDEOS, acima de tudo abaixo
Gostou muito do visual ("ficou muito bom, de verdade"): manter a arte pintada, a luz e os rostos vivos do motor PINTURA VIVA. Melhorar 3 coisas:

1. **PERSONAGEM COM ESQUELETO** ("atualmente vc só fica modificando as imagens pra fazer a animação; queria que vc pegasse o esqueleto dos personagens").
   - Personagem NÃO pode mais ser parte da pintura do fundo só entortada (move/sway/breathe). Fundo pintado VAZIO + personagem em camada separada com ossos: cabeça, pescoço, tronco, quadril, braço, antebraço, mão, coxa, canela, pé.
   - Caminho (TESTADO e funcionando em 22/12, ver COLARES v2): ficha de cada personagem no FLUX (corpo inteiro, braços afastados do corpo, fundo liso; frente, 3/4, lado e costas, sempre com a mesma referência) → recorte (ISNet) → juntas por modelo de pose em ONNX, conferidas no olho → malha com pesos por osso (dobra suave no cotovelo e no joelho) → animação por osso com curvas e IK nos pés. Referência de método: Animated Drawings (Meta). Conferir a licença antes de usar código ou captura de movimento.
   - Ações reais, com começo, meio e fim: andar, correr, virar, sentar, levantar da rede, apontar, levar a mão ao rosto, recuar, cair, segurar objeto. Pé preso no chão (sem patinar), peso, antecipação e parada suave. Sombra no chão e luz da cena no personagem.
   - Em toda cena com gente, pelo menos uma ação de corpo que mostre o que a frase diz. Plano parado só em close de rosto (LivePortrait continua).
   - Antes de produzir: fazer um teste de 5 a 10 s de um personagem andando e apontando, olhar quadro a quadro e só então fazer o resto.
2. **CENÁRIO MUITO FODA E COM LÓGICA FÍSICA**. Erro em Colares: o raio passava por FORA da casa/na frente das telhas para chegar dentro ("meio ruim e burro").
   - Causa: a pintura misturava o lado de fora do telhado com o interior e o facho era desenhado por cima de tudo.
   - Regra: decidir se a câmera está DENTRO ou FORA. Dentro: vê-se o teto por baixo, e a luz só existe do buraco para baixo. Fora: a luz bate no telhado e some lá dentro. Todo facho tem origem visível, máscara do que está na frente (telha, viga, parede, pessoa) e ponto onde bate. Mostrar primeiro de fora, depois cortar para dentro com a luz saindo do mesmo lugar.
   - Cenário em camadas (frente, meio, fundo, céu), planta do lugar definida antes (porta, janela, rede, buraco sempre no mesmo ponto em todas as cenas), plano geral de apresentação ao chegar em cada lugar.
3. **HISTÓRIA BEM EXPLICADA, UMA SÓ LINHA** ("parecia que vc jogava várias histórias do nada, sem um sentido").
   - Erro em Colares: uma fila de relatos soltos (mulher da rede, lavradora, homem da espingarda, casa azul, avó, médica) antes de o protagonista aparecer aos 3 min.
   - Regra: protagonista com nome nos primeiros 60 s depois da abertura, e a história toda acompanha ELE. Cada cena acontece POR CAUSA da anterior ("por isso…", "mas…"), nunca "e também…". Testar escrevendo a lista de cenas ligadas por "por isso/mas"; se só couber "e aí teve outro caso", cortar ou fazer o protagonista encontrar/ouvir aquele caso.
   - No máximo 2 casos secundários, sempre vistos pelo protagonista. Dizer claramente quem é, onde está, o que ele quer e o que pode perder. A cada mudança de lugar ou de tempo, uma frase situando. A abertura precisa ser explicada depois (quem era aquela pessoa).
   - Antes de gravar a voz: ler o roteiro como quem nunca ouviu falar do caso e responder quem, onde, quando, por quê e como terminou.
   - **Duração liberada**: pode passar de 12 min se for para explicar melhor. Não encher linguiça.

## 🚨 DECISÃO DO USUÁRIO 15/12/2026 — FIM DO "CADERNO DA VÓ" (vale ACIMA de tudo abaixo)
"Não estão passando das 500 views. Quero mais chamativo e foda. Caderno da Vó é sempre a mesma coisa, essa continuação é chata.
Cada vídeo tem que ser uma história ou conto diferente: 1 vez sobre crenças brasileiras e 1 sobre lenda, folclore ou caso real."
- **Acabou a série**: nada de "Página N", caderno, cartela de caderno, Vó Cida/Dona Zefa/Caramelo nem ganchos que continuam no próximo
  vídeo. Cada longo é UMA história fechada, com personagens e lugar próprios, e termina nele mesmo.
- **Rodízio dos 2 longos da semana**:
  - SEGUNDA = **CRENÇA BRASILEIRA COM TERROR**: uma crendice/superstição real que todo brasileiro conhece (espelho na tempestade,
    varrer a casa à noite, assobiar de madrugada, chinelo virado, apontar estrela, guarda-chuva aberto em casa, rede de defunto,
    coruja rasga-mortalha, gato preto na estrada, ouvir chamar o nome…) virando uma história de terror pesada. Título em ordem/aviso.
  - QUINTA = **LENDA / FOLCLORE / CASO REAL**: alterna entre lenda/criatura do folclore contada como história de terror e CASO REAL
    brasileiro de mistério (ET de Varginha, Operação Prato, Chupa-cabra de 1997, Edifício Joelma e os 13 corpos, Corpo-seco de
    Itaguaí, casa assombrada famosa…). Caso real = fatos verificados em 2 fontes, datas e lugares reais, sem inventar vítima; tom
    respeitoso com mortes reais; o "terror" vem do mistério e dos relatos, sem violência gráfica.
- **Mais chamativo**: cold open de 15–30 s com o momento mais assustador ANTES de qualquer contexto; susto/virada a cada ~60–90 s;
  jumpscare com som; final seco com virada. Título curto e forte (≤ 60 caracteres, CAIXA ALTA parcial). Thumb: rosto/criatura
  assustador GRANDE, olhos que brilham, 2–3 palavras gigantes, fundo saturado e contrastado (nada de cena clara e fofa).
- Pode continuar usando o que funcionou: vozes ElevenLabs v3 com emoção, celular na tela quando fizer sentido, jogo "qual é o
  verdadeiro?" quando couber na história (não é obrigatório), "a crendice/lenda é real" no fim com 1 fonte, pergunta nos comentários.
- Visual: animação (motor vetorial de canais/contos/caderno/longo3), mas com elenco NOVO a cada história (novos CFG em chars.py) e
  cenários novos; mais escuro e mais assustador que o Caderno (o terror tem que aparecer na thumb e nos primeiros 3 s).
- Shorts: continuam 40–60 s, completos, com narração própria e gancho no 1º segundo, tirados da história da semana.
- **CLAREZA (pedido do usuário 15/12): "histórias com sentido, que as pessoas consigam entender o que está acontecendo, sem colocar
  várias coisas uma em cima da outra".** Regras: 1 protagonista, 1 ameaça, 1 regra/mistério central por história; cada cena
  mostra exatamente o que a frase diz; nada de mecânicas paralelas (celular + jogo + benzedeira + foto + regra extra ao mesmo
  tempo); toda virada é preparada antes (o espectador entende por que aconteceu); antes de gravar, resumir a história em 3 frases
  (começo, meio, fim) — se não couber, simplificar. Na tela: um elemento de cada vez, sem texto em cima de texto ou de rosto.
- **SHORTS (pedido do usuário 15/12): começo, meio e fim "bonitinho"**: situação clara nos 3 primeiros segundos → o que acontece →
  final que FECHA aquela mini-história (resposta/virada ligada ao começo, nunca um final solto ou "nada a ver"). Tela cheia de
  verdade (cena ocupando a tela, sem faixas, sem tela preta, sem tela dividida apertada, sem cortar rosto), legenda sem cobrir
  rosto, nenhum quadro com erro (personagem cortado, texto sobreposto, cena que não bate com a fala). Conferir cada short na folha
  de contato e refazer o que tiver qualquer quadro ruim.
- Página 3 (Romãozinho) já está agendada até qui 17/12 e fica. A partir da quinta 17/12 21:00 vale este formato.

## Grade (decidida em 03/12/2026)
- Longos 16:9 (só YouTube): **seg e qui 17:00** (decisão do usuário em 31/12/2026; antes era 21:00, e o YouTube recusou o envio por cota em 28/12 e 31/12. Vale sobre o "21:00" do prompt da tarefa). Shorts seguem 12:00 e 19:00.
- Shorts 9:16 (Instagram REEL + TikTok + YouTube short): **12:00 e 19:00 todo dia**, feitos do longo, mas cada um COMPLETO (uma regra, desde 04/12; não mais capítulos).
  - Longo de seg → 6 capítulos (ter 12:00 … qui 19:00). Longo de qui → 8 capítulos (sex 12:00 … seg 19:00).
- Tudo entra no Metricool como rascunho (`"draft": true`) e só publica depois do "aprovado".

## Decisão do usuário em 03/12/2026 — NOVO PADRÃO
"Vídeo mais chamativo, com um assunto real que faça a pessoa clicar e ver até o final, relacionando o conto com coisas que
acontecem no dia a dia das pessoas ou que possam acontecer. Assustador e inovador."
Regra que sai disso, para TODA história nova:
1. **Gancho do cotidiano**: a lenda tem que encostar em algo real da vida das pessoas (celular, áudio de WhatsApp, golpe, entrega,
   câmera de segurança, Uber, grupo da família, notificação de madrugada…). Ex.: O Chamado + golpe da voz clonada por IA.
2. **Um fato real verificável** dentro da história (com selo amarelo "GOLPE REAL: …" ou similar) e, no fim, uma dica real útil
   (ex.: palavra-código da família). Isso dá motivo para compartilhar e comentar.
3. **Interface de celular na tela** (notificação, bolha de áudio com forma de onda de verdade, mensagem digitada, "gravando áudio…",
   tela de ligação, contador de não lidos) — é o que deixou o formato "inovador".
4. **Vozes de personagens** além do narrador: os áudios tocam de verdade com filtro de alto-falante de celular; a "voz de fora"
   tem filtro abafado + eco + glitch, e legenda em ciano com etiqueta ("LÁ FORA", "VOZ DA JÚLIA?").
5. Título/thumb em forma de ordem ou aviso: "NÃO RESPONDA ESSE ÁUDIO", com o elemento do cotidiano (a notificação) na thumb.


## ⚠️ PADRÃO NOVO 04/12/2026 — "REGRAS DA MADRUGADA" (vale acima das seções de estilo/estrutura abaixo)
O usuário achou O Áudio das 3:17 "ruim demais" e pediu pra copiar o que está dando certo. Pesquisa de 04/12 (busca do YouTube, últimos 30 dias, pt-BR):
- O formato que está explodindo é **regra + impostor da família**: "Se a sua MÃE/VÓ/PAI fizer X às 3 da manhã… NÃO FAÇA Y".
  Canais pequenos e novos com 100–480 mil views em dias: Regra Quebrada (5 mil inscritos; "Se Sua Mãe Disser SIM de Primeira… NÃO É ELA" 484 mil,
  "Se a Sua VÓ Disser NÃO… NÃO É ELA" 226 mil em 2 dias — os vídeos "E se…" do MESMO canal fizeram 8–15 mil), As Regras da Vó (2,3 mil inscritos;
  "NÃO LEVANTA se Sua Mãe Te Acordar às 3 da Manhã" 166 mil, "NÃO DIZ BOM DIA se o Galo da Vó Cantar às 3 da Manhã" 153 mil), Não Acenda a Luz
  (15 mil; "Se o seu pai passar direto pela rua de casa… NÃO DIGA NADA" 334 mil), Souzeira ("Regras da Madrugada — Série Completa" 43 min, 218 mil),
  Registro Noturno ("Minha vó tinha 4 regras no sítio, eu QUEBREI a primeira…" 199 mil), Madrugada Proibida ("O Bilhete da Vó Dizia: Nunca Responda
  na Segunda Vez" 352 mil). Também fortes: "POV: São 3 da manhã no Interior Brasileiro" (RuanCast, 737 mil) e compilados "relatos do interior
  pra dormir" 30–70 min (E Se For Real?, Jornal das 3:00: 25–146 mil).
- O que o nosso tinha de errado comparado a eles: título sem pessoa da família; ilustração escura e "fofa" (rosto de desenho Disney, não dá medo
  nem graça); tudo escuro e de baixo contraste; ritmo lento com Ken Burns; lenda explicada em vez de vivida; thumb escura.

**Regras do formato (toda história nova):**
1. **Título = regra + pessoa da família + horário + ordem em CAIXA ALTA**: "Se a Sua Vó Te Chamar Pra Rezar às 3 da Manhã… NÃO REZE JUNTO".
   Sempre "você/sua" (2ª pessoa). Detalhe brasileiro bem concreto: galo da vó, caminhão do gás, panela de pressão, churrasco, chinelo, caramelo,
   grupo da família, culto, novela, sítio.
2. **A NOSSA DIFERENÇA = o impostor é uma criatura do folclore** (Corpo-seco, Bradador, Saci, Cuca, Pisadeira, Mula, Lobisomem, Boitatá…) revelada
   no fim, com 1 fato real curto do folclore (não aula). Mantém a identidade "lendas do Brasil".
3. **Estrutura de 8–11 min**: frio no 1º frame (o "familiar" fazendo a coisa errada) → a regra aparece escrita (bilhete da vó/caderno/mensagem)
   → vida normal com HUMOR de família brasileira (mãe com chinelo, vó mandando comer) → 1ª quebra de padrão → regras 2, 3, 4 surgindo (cartela
   "REGRA Nº 2" com som) a cada 60–90 s → teste "qual dos dois é a sua mãe?" → virada final (quem era o impostor / você quebrou a regra sem saber)
   → última linha seca + pergunta nos comentários ("você abriria a porta?").
4. **Visual**: desenho 2D de cartum com contorno preto grosso e cores CHAPADAS e claras (casa iluminada, cozinha, quarto), rostos exagerados;
   o terror vem da DISTORÇÃO do familiar (sorriso largo demais, olhos vermelhos, alto demais) e do contraste claro→escuro. NADA de cena
   inteira escura. FLUX funciona nesse estilo (teste em canais/contos/teste_estilo_regras.jpg). Prefixo: "simple 2D cartoon illustration,
   thick clean black outlines, flat bold colors, webcomic style, expressive exaggerated faces, Brazilian lower middle class house, no text".
   Protagonista com descrição FIXA e bem simples (consistência). Versão normal e versão monstro do mesmo familiar.
5. **Thumb**: 2–3 palavras gigantes à esquerda ("NÃO / ABRA", branco + vermelho), à direita o familiar-monstro sorrindo de olho vermelho e o
   protagonista assustado (ou tela dividida "SUA MÃE | AQUILO"); fundo CLARO/saturado, alto contraste.
6. Voz: continua ElevenLabs v3 (Brian), mas falando com "você"; a voz do impostor = a da personagem com pitch levemente errado.
7. **LONGO = UMA HISTÓRIA COMPLETA de terror/suspense (decisão do usuário 04/12: "nada de várias historinhas no mesmo vídeo longo")**:
   10–15 min, 3 atos (normalidade → as coisas pioram por dias, investigação com o caderno/celular/vizinhos → clímax de madrugada →
   resolução + virada final), personagens fixos, 2–3 rodadas do jogo "qual é a sua mãe?" DENTRO da história. NUNCA compilado de relatos.
8. Shorts: APROVADO em 04/12 — ver "NOSSO FORMATO" abaixo (cada short = uma regra completa, sem "Parte N").
Ideias de títulos: "Se a Sua Vó Te Chamar Pra Rezar às 3 da Manhã… NÃO REZE JUNTO" (Corpo-seco) · "Se o Seu Pai Assobiar Chamando o Cachorro de
Madrugada… NÃO ASSOBIE DE VOLTA" (Saci) · "Se a Sua Mãe Cantar Nana Neném Pro Seu Irmão de 15 Anos… NÃO DEIXE ELA ENTRAR" (Cuca) ·
"Se o Seu Tio Chegar no Churrasco de Lua Cheia… NÃO DEIXE ELE COMER A CARNE CRUA" (Lobisomem) · "Se Alguém Gritar o Seu Nome da Estrada às
3 da Manhã… NÃO RESPONDA NEM DE DENTRO DE CASA" (Bradador).

### 🎬 ANIMAÇÃO (decisão do usuário 04/12: "animação horrorosa… faz um vídeo ANIMADO sem mudar os personagens, não fique só colocando fotos")
- PROIBIDO slideshow de imagens geradas (FLUX) para o Contos. Agora é ANIMAÇÃO 2D de bonecos vetoriais desenhados em código (pycairo):
  canais/contos/caderno/pagina1/pup.py (personagens fixos: VOCÊ, Dona Rose com pinta no rosto e versão monstro por parâmetro, Vó Cida,
  Caramelo, chinelo que vira) + anim.py (cenários desenhados: quarto vertical, cozinha dia/noite, porta, corredor, câmera com zoom/tremor,
  piscada, respiração, boca sincronizada com Rhubarb (lips.json), porta abrindo, chinelo virando sozinho, transformação em monstro).
  Os personagens são SEMPRE os mesmos (código), nunca regenerados. Novo personagem/cenário = nova função em pup.py/anim.py.
- Versão animada do piloto: contos/2026-12/Caderno_da_Vo_Pagina1_animado.mp4 (70 s, mesmo áudio).

## 🎨 FICHAS DE PERSONAGEM DO USUÁRIO (04/12)
O usuário gerou fichas (canais/contos/personagens_ref/: protagonista adulto de bigode e cabelo cacheado, Dona Rose normal/monstro com lenço
vermelho e avental, Vó Cida normal/monstro, Caramelo normal/possuído). Estilo graphic novel realista, muito melhor que o vetor.
Limite: as fichas vêm em 1536x1024 e cada parte fica pequena (olhos/bocas ~60 px, corpos ~120 px). Só as imagens soltas de 1024x1536
(corpo inteiro) e os bustos grandes servem direto. Pedido feito ao usuário: cada pose/expressão em arquivo separado, alta resolução,
fundo liso, sem texto. A Dona Rose dessas fichas NÃO tem pinta: pintar a pinta no rosto (lado direito de quem olha) ao recortar.
Protagonista ("você") = o MENINO DE ÓCULOS (moletom CHICAGO), decisão do usuário 04/12 (é ele). Usuário vai mandar cenários e expressões: ESPERAR antes de montar o visual.
Longo "O Caderno da Vó — Página 1": vozes prontas em longo1/ (canais/contos/caderno/longo1), timeline 7:39; visual aguardando as artes.

## LONGO PÁGINA 1 — PRONTO (04/12, aguardando opinião do usuário; NÃO agendado)
canais/contos/caderno/longo1: chars.py (elenco vetorial: rose/kid/zefa/vo, 17 expressões interpoláveis), film.py (64 falas + cartelas, 16:9, cenários do
usuário em bgu/ — ficam FORA do repo público; estão só na sessão/uploads), mix.py. 7:39, 132 MB (recodificar < 100 MB antes de subir no GitHub).
Zip de artes do usuário (04/12): só 01_corpos_originais (8 corpos 1024x1536) e 09_variacoes têm resolução; as "peças" são recortes de 40–180 px (inúteis).
Prévia com as artes dele (corpo inteiro recortado + piscada/boca pintadas + respiração) agradou visualmente; decisão de estilo pendente.

## ✅ NOSSO FORMATO (decisão do usuário 04/12: "pegar essas ideias e criar algo inovador, não fazer igual") — "O CADERNO DA VÓ"
O que pegamos dos outros: título-regra com família + 3 da manhã + ordem em CAIXA ALTA, cartum claro com o familiar distorcido, humor de família.
O que é NOSSO (ninguém faz junto):
1. **As regras são CRENDICES REAIS de vó brasileira** (chinelo virado, não assobiar à noite, não varrer a casa depois que escurece, não apontar
   pra estrela, cobrir o espelho na tempestade, não responder chamado da mata, não dormir de barriga cheia…). A história revela POR QUE a vó
   dizia aquilo: atrás de cada crendice existe uma criatura do folclore. No fim, 10 s de "a crendice é real" (origem verdadeira, 1 fonte).
   Gancho de comentário garantido: "minha vó falava isso!".
2. **Jogo no meio do terror — "QUAL É A SUA MÃE?"**: 2–3 vezes por história a tela congela com a mãe verdadeira e a impostora lado a lado,
   timer de 5 s (tique), e UM detalhe diferente (chinelo no pé trocado, aliança na mão errada, sombra que não acompanha, pinta que sumiu,
   o Caramelo rosnando pra uma só). Revela com som. CTA: "comenta quantas você acertou". (Mesma mecânica dos quizzes do Sylence.)
3. **Universo fixo**: sempre a mesma família e a mesma casa: VOCÊ (protagonista em 2ª pessoa), a mãe (Dona Rose, chinelo na mão), a Vó Cida
   (dona do caderno), o irmão caçula e o **Caramelo**, o vira-lata que late pra impostor (mecânica recorrente que vira bordão). Cada episódio é
   uma "PÁGINA" do caderno (Página 1, 2, 3…): cartela de abertura = página manuscrita da vó (fonte Caveat, papel amarelado, mancha de café).
   O público pede nos comentários a próxima crendice → a mais curtida vira a próxima página.
4. **Celular continua** (nossa marca do Áudio das 3:17): regras chegando como áudio da vó no "grupo da família", localização da mãe no app
   mostrando que ela está no trabalho enquanto "ela" chama da cozinha.
5. **Final duplo de vez em quando**: no clímax "VOCÊ ABRIRIA?" com 2 botões; mostra primeiro o final ruim e depois o certo.
- **SHORTS (APROVADO pelo usuário 04/12; acabou o "Parte 1…8")**: cada short é COMPLETO e independente, 40–60 s, 9:16 nativo, feito com o
  material do longo: 1º frame = o familiar fazendo a coisa errada + a regra escrita na tela → mini-história (cenas do longo refeitas em 9:16)
  → 1 rodada do jogo "QUAL É A SUA MÃE?" (timer 5 s) → virada seca no fim → "a página completa tá no canal". Cada um dos 6/8 shorts usa uma
  regra/momento DIFERENTE do episódio (ex.: regra 1, regra 2, o teste do Caramelo, o áudio da vó, o final duplo, "a crendice é real").
  Título do short também no formato regra: "Se a Sua Mãe Bater na Porta Com o Chinelo Virado… NÃO ABRA".
- Piloto sugerido: "PÁGINA 1 — Se o Chinelo da Sua Mãe Amanhecer Virado… NÃO DEIXE ELA ENTRAR" (crendice do chinelo virado + criatura revelada no fim).
- **PILOTO FEITO em 04/12** (short de 70 s, aguardando opinião do usuário): contos/2026-12/Caderno_da_Vo_Pagina1_piloto.mp4, código em
  canais/contos/caderno/pagina1/ (gen.py imagens FLUX cartum; vox.py vozes ElevenLabs Brian/Karine/Buzunga + whisper; render.py cenas, caderno,
  jogo A/B com pinta espelhada + chinelo virado no pé da impostora; mix.py sons + Ghost Story só nas janelas de tensão). Criatura = Cuca.
- Antes de renderizar o piloto: mandar ao usuário 3 frames (página do caderno, cena normal com humor, tela do jogo "qual é a sua mãe?").

## Estilo visual
- Antes (até Matinta Perera): ilustração 2D chapada desenhada em PIL (toolkit/mundo/art.py), bem simples.
- **Agora (desde O Áudio das 3:17)**: ilustrações 2D escuras estilo graphic novel geradas no Cloudflare Workers AI (FLUX schnell,
  toolkit/common/cfimg.py, `style=False`) com prefixo fixo de estilo — paleta azul-marinho/teal + luz âmbar, sombras pesadas,
  sem texto. Personagens descritos sempre com a MESMA frase (constante JU/VO em cs/gen.py do episódio). ~40 imagens por história
  (cota grátis ~170/dia). Conferir folha de contato e refazer as que vierem com faixa branca, texto ou roupa inadequada.
- Ken Burns lento, corte seco com whoosh, punch-zoom + glitch RGB nos sustos, tremor nas batidas, flicker de lamparina, vinheta.
  Sem grão (deixava o arquivo 50x maior).
- Título em 2 linhas: branco (Anton) + faixa vermelha. Legenda palavra por palavra: branca com a palavra falada em VERMELHO,
  contorno preto grosso; rótulo vermelho com o nome de quem fala. Cabeçalho "<SÉRIE> · CAP. N/8".
- Aviso fixo no rodapé: "história fictícia baseada no folclore · narração IA".
- Etiqueta de lugar/hora (barra vermelha + mono): "QUINTA · 03:17 / quarto da Júlia".
- Fim de capítulo: "CONTINUA…" + faixa vermelha "CAP. N · SIGA PRA VER" + "história completa no canal". Último capítulo: pergunta
  de comentário (sim/não) + crédito de música só na tela.
- Longo: mesmos capítulos refeitos em 1920x1080 (não 9:16 com faixas), cartela "CAPÍTULO N / NOME" (serifada) entre eles,
  cartela final com a dica real + INSCREVA-SE + crédito Kevin MacLeod.
- Thumb 1280x720: rosto assustador gerado (FLUX, mais realista) à direita, texto gigante à esquerda (branco + vermelho), elemento do
  cotidiano (notificação) embaixo.

## Duração (regra do usuário em 03/12/2026)
- **LONGO: NO MÍNIMO 8:00** (alvo 8:00–9:00). O Áudio das 3:17 saiu com 7:34 depois da voz mais rápida e o usuário pediu 8 min nos
  próximos. Como a voz ElevenLabs fala ~185 palavras/min, escrever ~1.500–1.650 palavras de fala no total (somando todos os
  capítulos) e conferir a duração com `render.build(...)` ANTES de renderizar; se faltar, acrescentar cena/capítulo (não esticar
  pausas nem desacelerar a voz).
- Capítulos 9:16 de 55–75 s (8 capítulos ≈ 8 shorts). Cada capítulo ~190–210 palavras.

## Voz — ElevenLabs v3 via Speko (decisão do usuário em 03/12/2026)
O usuário ODIOU a voz do Google Chirp ("lerda, sem emoção, horrível"). Desde 03/12 a narração é **ElevenLabs eleven_v3 pelo Speko**
(`mcp__Speko__audio_synthesize`, constraints.allowedProviders.tts = ["elevenlabs:eleven_v3"], intent pt-BR accuracy). Custo ≈ US$0,04 por 1.000
caracteres (história inteira ≈ US$0,40). NUNCA ativar auto top-up. Se o saldo acabar, avisar o usuário antes de cair para o Google.
- Narrador: **Brian** `V4EwucLeOdud0GK978gm` (pt-BR, expressivo, do sussurro ao grito).
- Avó/velha: **Buzunga** `jZ1uFUCh5oVe0vvJzEif`. Moça jovem: **Aline** `gPDzY9mO7rESvQGDzE5Y`. Mãe/adulta: **Karine** `JGtej6zmb7gr7TwbIdRU`.
- Escrever com tags de emoção em TODA frase: [whispers] [scared] [terrified whisper] [tense] [nervous, fast] [crying] [slowly] [pause]…
  Texto falado coloquial ("tava", "pra"), frases curtas. Alvo ~185 palavras/min.
- Uma chamada por capítulo para o narrador e uma por personagem (falas separadas por "[long pause]"); cortar por fala com faster-whisper
  (`pip install faster-whisper`, modelo small, passar numpy em vez de arquivo) — contos/2026-12/src/align.py. Conferir falas com poucas
  palavras alinhadas: o v3 às vezes engole o começo (aconteceu com a primeira fala da avó; refazer só ela).
- Depois: corta silêncio > 0,38 s, narrador atempo 1.07; áudio de celular = bandpass 300–3400 + compressor; "voz de fora" = pitch -6%,
  lowpass 2600, eco curto e **panorâmica pra um lado** (efeito fone).

## Trilha e som (v2, 03/12 — "música tensa só quando necessário, nada de música ruim/genérica")
- Base quase o tempo todo SEM música: grilos reais, vento, drone grave baixo (some no amanhecer/cidade).
- Música Kevin MacLeod (compositor real, não IA) só nas janelas de tensão: 2,5 s antes de susto/batida/voz do Chamado/apagão até 1 s
  depois, e no fim de cada capítulo; fade de ~2 s e ducking sob a voz. Crédito só na tela final.
- Efeitos reais CC0 (Openverse, contos/2026-12/sfx + CREDITOS.md): vibração de celular, batidas na porta, rangido, passos, respiração,
  coração, sussurro, galo, cachorros, relógio. Whoosh em todo corte, boom+tambor+glitch nos sustos, riser antes do "continua".
  O Openverse dá erro 429: baixar devagar (70 s entre buscas). Mix em contos/2026-12/src/mix2.py.

## Animação — PRÓXIMOS vídeos (pedido do usuário em 03/12)
"Nos próximos faça uma animação mais interessante e foda." O Áudio das 3:17 ficou com Ken Burns em ilustração parada; da próxima
história em diante, subir o nível: personagens/objetos em camadas com parallax (recortar o fundo das imagens FLUX e animar em 2,5D),
mais cortes por cena (2–3 imagens por fala longa), close-ups e zoom rápido nos sustos, partículas (poeira, chuva, névoa), luz piscando
de verdade (lamparina, tela do celular), tremor de câmera de mão, transições criativas (glitch, apagão, tela de celular virando a cena).
Testar 2–3 cenas e mandar prévia antes de renderizar tudo.

## O que funciona (relatório semanal — atualizado 28/12/2026, dados 21–27/12 vs 14–20/12)
**Semana 21–27/12 (14 shorts: 2 do Lobisomem, 6 do Espelho, 6 de Colares + longos 21 e 24/12) (YouTube completo só até ~24/12, atraso da API):**
- Instagram dobrou: média 877 (vs 412), 12.330 views na conta (vs 6.688), seguidores 74→97. YouTube shorts média 973 nos 8 até 24/12 (vs 817). TikTok média 322 (vs 307), 56→63. Inscritos YT 243→287 (+44).
- TOP, os 3 do ESPELHO: (1) "Se o Olho Cego da Sua Vó MUDAR DE LADO… NÃO É ELA" (23/12 12h) 3.461 somando redes, TikTok 813 (recorde recente), IG 1.436 com só 26% pulando, YT 1.212; (2) "Se a Sua Vó Não Te Ouvir de Manhã… PROCURA O VIDRO" (24/12 19h) 2.885; (3) "Se a Sua Vó Sorrir na Porta às 3 da Manhã… FINGE QUE DORME" (23/12 19h) 2.698.
- **Fórmula: pessoa da família + UM detalhe do corpo que dá para conferir (olho cego do lado errado, sorriso, mão enfaixada) + ordem curta.** O espectador compara a imagem e fica.
- **Crendice de casa ganhou do caso real: Espelho TikTok 437 e IG 932 de média; Colares TikTok 201 e IG 807.** Colares anda no IG quando a ação é de alguém ("O capitão pediu pra luz chegar perto" 1.282; "a cidade que parou de dormir" 1.190) e cai quando é só sensação ("ZUMBIDO", IG 254).
- PIOR: "Se Ouvir um ZUMBIDO em Cima de Você" (26/12 12h) 435: ameaça que não se vê no 1º quadro.
- Instagram por horário: 19h média 1.020 x 12h 735 (2ª semana seguida a favor das 19h).
- Longos: Espelho 185 views, 3:11 médios; Colares 62, 2:01 (título atual: "A Luz Que Atacava Quem DORMIA"); Lobisomem já soma 465, 2:48; Telhado 6:26 médios nesta semana (32 views).
- **Mudar esta semana:** (a) nos shorts da Mula e no de quinta, abrir pelo detalhe da MÃE/família (mãos queimadas) antes da criatura; (b) caso real só com uma pessoa fazendo uma escolha na 1ª frase; (c) o short mais forte do lote continua às 19h.

**Semana 14–20/12 (14 shorts: 2 da Página 2, 6 do Romãozinho, 6 do Lobisomem + longos 14/12 e 17/12) (YouTube com dados só até ~17–18/12, atraso da API; posts do fim de semana ainda crescendo). A decisão de 15/12 (fim do Caderno da Vó) vale acima do que está aqui:**
- YouTube shorts média 962 em 8 (vs 1.603, mas sem o viral do cuscuz, 9.950, a semana anterior dava 961: base ESTÁVEL). TikTok 3.033 (média 217 vs 312, −30%), Instagram 5.517 (média 394 vs 443). Seguidores: YT +43 (200→243; antes +64), IG +12, TikTok +8. Ainda é o canal que mais ganha inscritos.
- TOP: (1) "Jogar o Dente no Telhado… NUNCA VAI BUSCAR" (15/12 19h) 2.635 somando redes, IG 1.300, YT 1.232; (2) "Puxar Pelos Pés… JOGA SAL GROSSO" (14/12 12h) 2.121, YT 1.446; (3) "Sua Vó Que Morreu Mandar uma Foto" (14/12 19h) 1.885. Lobisomem: "Dois Olhos Amarelos no Canavial… CORRE" (19/12 19h) IG 1.256 e 100 curtidas, o melhor do formato novo (YT pendente). **Crendice que toda família conhece + ordem curta ("NUNCA", "JOGA", "CORRE") = o que passa de 1.000.**
- PIOR: "Sua Mãe Te Chamar Pra Subir no Telhado" (15/12 12h) 473, YT 89: 2ª semana seguida de "mãe falsa", provável cansaço da fórmula.
- Lobisomem x Romãozinho (6 shorts cada): TikTok 175 x 196, IG 440 x 353 de média. O formato novo ainda NÃO destravou o TikTok; avaliar o YT no próximo relatório.
- Instagram por horário: 19h média 610 x 12h média 178 (semana anterior 510 x 376). O short mais forte do lote vai às 19h.
- Longos: cama (10/12) chegou a 542 views, 3:11 médios; chinelo 270; telhado (14/12) 187, 3:39 médios; Lobisomem (17/12) 7 views em 1 dia, 4:55 médios (retenção boa, amostra mínima).
- **Mudar esta semana:** (a) short mais forte às 19h; (b) descansar "mãe falsa/duplicada" e "vó morta no celular"; (c) título = crendice doméstica + ordem de 1–2 palavras; (d) 1º frame com a criatura/olhos, como no canavial.

**Semana 07–13/12 (14 shorts, 10 do "Caderno da Vó" + 2 longos):**
- YouTube explodiu: views de vídeos da semana 20.165 (vs 7.865, +156%), inscritos 136→200 (+64, vs +33). TikTok 3.762 (média 269 vs 279) com +14 seguidores; Instagram 4.978 (média 356 vs 555) com +13.
- TOP: (1) "Sua Mãe NUNCA Fez Cuscuz… Então Quem É Essa?" (09/12 12:00) **YT 9.924 views / 3.494 min** + IG 894 + TikTok 379 = 11.197; (2) "Pés pra porta é posição de defunto" / virar a cama (12/12 19:00) 2.589 (IG 1.216, melhor IG); (3) "Se a Sua Mãe Virar a Sua Cama Pra Porta… NÃO DEITE" (11/12 12:00) 2.432 (YT 1.709). **Fórmula: "alguém da família faz algo normal que ela NUNCA faz" + regra da vó como saída.** Detalhe doméstico concreto (cuscuz, cama, chinelo) > sobrenatural explícito.
- PIOR: os 2 shorts de "teste" de 10/12 — "Olha o Espelho: TEM ALGO ERRADO" 710 somando redes (YT 129) e "QUAL É A SUA MÃE? 6 segundos" 780 (YT 107), contra mediana de ~1.150 no YT dos outros. Desafio/adivinhação sem história não segura: short sempre com mini-história completa.
- Longos subiram 20–30x: Página 1 (07/12) 248 views, 2:46 médios; Página 2 (10/12) 348 views, 3:14 médios (vs Chamado 12 views). O formato Caderno da Vó funciona também no longo.
- O Chamado Cap. 7–8 (07/12, formato antigo) 338–1.005: fim confirmado do formato capítulos.
- IG caiu (comentários 1 vs 31): legendas "Comenta 👇" genéricas; as de A/B com escolha concreta seguem melhores no TikTok (21–30 curtidas).
- **Mudar esta semana:** (a) 2–3 shorts da próxima Página na fórmula "sua mãe/vó NUNCA faz X… então quem é essa?" com detalhe doméstico no título; (b) cortar shorts de teste/adivinhação; (c) legenda sempre A/B concreta, nunca só "Comenta 👇".

- Semana: 12 shorts. TikTok 2.868 views (média 239 vs 332), Instagram 6.561 (média 547 vs 598), YouTube shorts 6.356 em 8 até 04/12 (vs 7.974 em 10). Inscritos YT 103→136 (+33, maior crescimento dos canais); IG +8, TikTok +6.
- TOP: Matinta Cap.1 "Nunca assobie de volta" (30/11 12h) 3.804 somando redes (TikTok 499, IG 2.039 com 26 s médios, YT 1.266 com 876 min); Cap.2 3.415 (IG 1.773); Cap.3 1.979. Folclore clássico + escolha A/B na legenda = 22–49 curtidas por TikTok.
- O padrão "lenda + celular" (O Chamado / Áudio das 3:17, 04–06/12) rendeu ~1/3: TikTok 95–154 (média 130 vs 442 nos caps 1–4 da Matinta), IG 44–199 (média 125 vs 1.228), YT 30–178. Legendas do Chamado não tinham pergunta → 0 comentários no TikTok nos 6. Amostra pequena, mas é queda forte.
- Fato REAL dentro da lenda segura atenção: Matinta Cap.5 "o pássaro é real" IG 734, YT 1.012 (394 min).
- O Cap.1 é sempre o mais visto e os seguintes caem (Chamado Cap.1 YT 178 → Cap.2 30) — reforça os shorts independentes do "Caderno da Vó" (desde 04/12). Cada short precisa de gancho de 1º segundo próprio.
- Longos: Chamado (03/12) 12 views, 251 s médios; Matinta (29/11) 121; Pisadeira (25/11) 322. Longo vive dos shorts: CTA "história completa no canal" em todo short.
- Toda legenda termina com pergunta A/B ("Você obedeceria a regra? A sim / B não 👇").

## Lendas já usadas (NÃO repetir)
- **Homem do Saco / Velho do Saco / Papa-Figo** (quinta 31/12/2026, LENDA). Próxima quinta (07/01) = CASO REAL.
- **Mula sem cabeça / padre sem cabeça** (segunda 28/12/2026, 1º filme 3D em peças). Próxima segunda (04/01) = CRENÇA; quinta 31/12 = LENDA/FOLCLORE (outra criatura).
- **Colares / Operação Prato / chupa-chupa** (quinta 24/12/2026, 1º CASO REAL do formato novo). Próxima quinta (31/12) = LENDA/FOLCLORE.
- **Espelho coberto na tempestade** (segunda 21/12/2026, 1ª CRENÇA do formato novo).
- **Lobisomem / sétimo filho homem** (quinta 17/12/2026, 1ª LENDA do formato novo). Próxima quinta (24/12) = CASO REAL.
- O Gato Preto · Me Dá a Minha Perna · A Pata do Macaco · Loira do Banheiro · Pisadeira · Matinta Perera
- **O Chamado** ("não responda quem te chama pelo nome de madrugada") + golpe da voz clonada por IA — série "O ÁUDIO DAS 3:17",
  8 capítulos, longo de qui 03/12/2026 21:00 (7:34), capítulos sex 04/12 12:00 → seg 07/12 19:00. APROVADO e agendado em 03/12 (versão v2, voz ElevenLabs). Arquivos em contos/2026-12/.
  Personagens: Júlia (19) e Vó Cida, sítio no interior de Minas; palavra-código "jabuticaba".

## Ideias na fila (mesmo padrão "lenda + cotidiano")
- Corpo-seco + câmera de segurança/porteiro eletrônico que filma alguém parado no portão toda noite.
- Mula sem cabeça / Bradador + motorista de aplicativo em estrada de madrugada (corrida que o app não mostra).
- Lobisomem (sétimo filho) + grupo da família no WhatsApp que recebe foto de lua cheia toda sexta.
- Saci + casa inteligente / Alexa que repete assobio.
- Boitatá + incêndio florestal real, filmado por drone.

## Código do episódio
Pipeline completo do O Áudio das 3:17 em contos/2026-12/src/ (story.py = roteiro e prompts; gen.py = imagens; voices.py = vozes;
render.py = vídeo 9:16/16:9 + interface de celular; mix.py = som; thumb.py). Para a próxima história, copie, troque story.py e rode
`./mk.sh short N` e `./mk.sh long`.

## Página 1 — status (04/12/2026)
- LONGO agendado no Metricool (marca 8387429): seg 07/12 21:00, YouTube, uuid 8890253670411227020.
- 6 shorts (motor `canais/contos/caderno/longo1/shorts.py`, recorte vertical do longo) em RASCUNHO, ter–qui 08–10/12 às 12:00 e 19:00
  (IG Reel + TikTok + YT Short). uuids: 1395291844262576652, 1697853176510172764, 8110675823745187975, 8074614468197958872,
  5300354682973998844, 3007714262491219772. Só passam a draft:false depois do "aprovado" do usuário.
- TikTok exige `tiktokData.title` no createScheduledPost.

## Ajustes pedidos pelo usuário (04/12/2026, noite)
- SHORTS: o usuário odiou título fixo/faixas pretas/etiquetas por cima. Padrão agora = TELA CHEIA (cena ampliada + fundo desfocado do próprio quadro),
  só a legenda palavra-a-palavra e a cartela final. Sem título fixo, sem etiqueta de falante, sem aviso queimado no vídeo. Arquivos `Caderno_P1_v2_short*.mp4`.
- CANTIGA: "Nana neném" tem que ser CANTADA na melodia (sol mi fá sol / sol lá sol fá mi ré), não falada. `sing.py` impõe notas e ritmo na voz
  com pyworld (WORLD); `patch.py` re-renderiza só o trecho no longo. Longo novo = `Caderno_da_Vo_Pagina1_LONGO_v2.mp4` (trocar no Metricool só após o ok do usuário).
- SEMPRE montar folha de contato densa (1 quadro a cada ~2 s) e olhar antes de enviar qualquer vídeo.
- APROVADO pelo usuário (04/12 noite): longo trocado pelo `LONGO_v2` (cantiga cantada) e os 6 shorts v2 agendados (draft:false), mesmos uuids.

## Página 2 — FEITA em 09/12/2026 (tarefa automática de quarta; rascunhos no Metricool aguardando "aprovado")
- Crendice: "Nunca durma com os pés virados pra porta — é assim que defunto sai de casa" ("posição do morto"). Criatura: **Corpo-seco** (Lázaro, antigo dono do sítio,
  batia na mãe, a terra cuspiu o corpo 3 vezes; puxa pelos pés quem dorme igual defunto; não tem sombra; não passa por cima de sal grosso). Não repetir.
- Comentários do YouTube não pediram crendice específica (só "a mãe sabe de alguma coisa" e "cachorro vê coisas" — usados: a mãe esconde que achou a vó com a cama virada).
- Novidades do universo: Dona Rose agora é técnica de enfermagem em plantão noturno na Santa Casa (roupa verde de hospital = chars "rose_h"; "rose_hn" = sem os
  brincos de ouro da vó = impostora); Vó Cida morreu "há um mês"; o celular dela manda áudio/foto preso sem sinal. Fio pra Página 3: a foto do seu quarto com a
  cama virada, enviada pelo celular da vó.
- Jogo: rodada 1 = brincos (selfie do plantão × janela); rodada 2 = sombra no chão (porta do quarto × fim do corredor).
- Motor: canais/contos/caderno/longo2 (base.py = helpers do longo1; film.py com quarto VISTO DE CIMA e cama girando, celular/WhatsApp, janela, Corpo-seco "seco" em
  chars.py, névoa; split.py corta as chamadas longas do Speko por fala com whisper; lips.py = Rhubarb; shorts2.py = shorts tela cheia com regra só no 1º segundo,
  split-screen do jogo com as duas metades inteiras; mix.py põe whoosh em todo corte detectado). Fontes da tela "a crendice é real": Toda Matéria (Corpo-seco) e
  Catraca Livre ("posição do morto").
- Voz: 10 chamadas ElevenLabs v3 (≈ 7,4 mil caracteres). Saldo Speko depois: ver painel (antes: US$ 3,52).
- Longo: "Se a Sua Mãe Virar a Sua Cama Pra Porta às 3 da Manhã… NÃO DEITE", 9:57, qui 10/12 21:00, uuid 96333762152124315. Arquivo contos/2026-12/Caderno_da_Vo_Pagina2_LONGO.mp4 + _thumb.jpg.
- Shorts (contos/2026-12/Caderno_P2_shortN.mp4), IG Reel + TikTok + YT Short, rascunho:
  1 sex 11/12 12:00 "Se a Sua Mãe Virar a Sua Cama Pra Porta às 3 da Manhã… NÃO DEITE" (3654162873764302229)
  2 sex 19:00 "Se a Sua Vó Que Já Morreu Mandar Áudio às 3 da Manhã… OUÇA ATÉ O FIM" (-3984488996483217013)
  3 sáb 12/12 12:00 "Se a Sua Mãe Bater na Sua Janela de Madrugada… OLHA OS BRINCOS" (-1622243291897248305)
  4 sáb 19:00 "Se o Caderno da Vó Mandar Virar a Sua Cama… VIRA" (7987324437685094891) — sem rodada do jogo
  5 dom 13/12 12:00 "Se a Sua Mãe Não Tiver Sombra… NÃO É ELA" (-833376506291599253)
  6 dom 19:00 "Se a Sua Mãe Te Mandar Dormir às 3 da Manhã… OLHA O CHÃO" (-2602403241613572642)
  7 seg 14/12 12:00 "Se Alguém Te Puxar Pelos Pés de Madrugada… JOGA SAL GROSSO" (-2218945010887865936) — sem rodada do jogo
  8 seg 19:00 "Se a Sua Vó Que Morreu Te Mandar uma Foto às 3 da Manhã… NÃO ABRA" (-5318267816693315670) — sem rodada do jogo
- **v2 (10/12, pedido do usuário: "personagem mal encaixado no cenário, cara cortada pela legenda, sujeira voando; explica por que ele entrou com o sal")**:
  REGRA NOVA DE ENCAIXE: nada de mãe de corpo inteiro vetorial em pé (corpo de retângulo fica feio e flutua). Usar BUSTO sempre: na porta = busto recortado na
  porta aberta com o corpo sumindo no escuro (cenário porta_aberta); no fim do corredor = busto pequeno com a base sumindo (corredor2); jogo da sombra = busto na
  frente de uma parede clara com lâmpada (cenário parede) e a sombra projetada na parede. Rótulos A/B no alto, nunca em cima do rosto. Mapas/rastros = PLANTA DA
  CASA vista de cima (pegadas), nunca manchas soltas por cima de cenário em perspectiva. Cenários novos em longo2/bg: porta_aberta, parede, corredor2, cozinha_porta.
  ROTEIRO: o Corpo-seco entrou pela PORTA DA COZINHA, que ficou sem sal (Dona Zefa: "sal em TODA porta e janela"; você salgou só a frente e a janela; a planta
  mostra as três portas; ele foge pela cozinha). Longo v2 = 10:06 (contos/2026-12/Caderno_da_Vo_Pagina2_LONGO_v2.mp4), shorts = Caderno_P2_v2_shortN.mp4,
  mesmos uuids no Metricool (mídia trocada, ainda rascunho).
- **SHORTS v3 (10/12, usuário: "os shorts tão sem nenhum sentido" → "faz bem mais bem feito, está aprovado")**: recorte do longo NÃO funciona como short
  (as falas citam coisas explicadas antes). REGRA NOVA: cada short tem NARRAÇÃO PRÓPRIA escrita pra ele (sscript.py: 5–8 frases que contam a história
  inteira em 40–60 s: situação → regra da vó → o que deu errado → jogo/virada → "comenta aí, a página completa tá no canal"), gravada no Brian; as IMAGENS
  vêm das cenas do longo (shorts3.py: cena esticada pra caber na frase, SPAN = trecho certo da cena, ambiente do longo sem voz em bed.wav, whoosh e punch-in
  em todo corte); falas de personagem/jogo/susto (L) reaproveitam o trecho do longo. Página 2: longo + 8 shorts v3 (Caderno_P2_v3_shortN.mp4) APROVADOS e
  agendados (draft false) em 10/12.

## Página 3 — FEITA em 13/12/2026 — APROVADA pelo usuário e AGENDADA (draft false) em 14/12
- Crendice: jogar o dente de leite no telhado com o versinho ("Mourão, mourão, leva esse dente podre e me dá um são"). Criatura: **Romãozinho** (pedido nos comentários do YouTube em 12/12: "faz do Romãozinho"). Não repetir.
  Lenda usada: menino que comeu o frango do almoço do pai, levou só os ossos e mentiu que a mãe comeu com outro homem; o pai voltou cego de raiva e a mãe "não viu o dia nascer" (sem violência mostrada); a mãe amaldiçoou: nunca crescer, nunca morrer, nunca descansar. Joga pedra nos telhados e ri.
  Regras do episódio (inventadas sobre a lenda): ele pega o dente que as crianças jogam no telhado; quem sobe pra buscar o dente perde o lugar pra ele; ele imita a voz da mãe dos outros; não pisca; não aguenta a verdade ("Romão, a sua mãe não fez nada").
- Fio da Página 2 resolvido: a foto do quarto com a cama virada era MENTIRA do Romãozinho, que roubou o celular da Vó Cida da gaveta (devolvido no telhado com 127 fotos de meninos jogando dente). Final: o seu dente de leite nasce de novo e você não cresce mais nem 1 cm (fio pra frente, se quiser).
- Jogo (3 rodadas): 1 = pisca × não pisca (videochamada do plantão × janela); 2 = pinta (telhado, impostora "rose_nm" sem a pinta × porta da cozinha com lanterna); 3 = "QUAL É O FILHO DELA?" — dois de você, o de verdade está BANGUELA ("kidg", sem o canino) e a cópia de boca cheia; Caramelo rosna pra cópia.
- Personagens novos em chars.py (longo3): "rose_nm" (Dona Rose sem a pinta), "kidg" (você banguela — usar em toda cena depois de perder o dente), "romao" (Romãozinho: menino escuro, camisa velha, sujo de terra, sem óculos). Novo parâmetro de boca: gap. Fundos novos (FLUX, só cenário): telhado (parede + beira do telhado, EAVE=382), quarto_telha (telhas vistas de dentro), mangueira.
- Motor: canais/contos/caderno/longo3 (film.py = film_head.py helpers da P2 + film_p3.py cenas novas: ceiling com poeira e "TOC", roof com busto atrás da beira do telhado e escada, mango, sill, plate, throw, heights, mirror, lantern_mom, romao_road, marmita, two_kids, vcall, gallery, morph cópia→Romãozinho). getaudio.py tira o áudio do resultado do Speko salvo em arquivo.
- Voz: 11 chamadas ElevenLabs v3 no longo (≈7,5 mil caracteres) + 3 dos shorts. Romãozinho e "você" = Aline com pitch +14% / +8%. Saldo Speko antes: US$ 2,15.
- Trilhas: Moorland, Comfortable Mystery 4, Dark Walk, Nerves, Night of Chaos, Ossuary 5 - Rest, Malicious, Ouroboros, Lasting Hope, Wholesome, Rites, Ice Flow. Fontes da tela "a crendice é real": "O arremesso dos dentes de leite" (estudo etnográfico, Portugal) e Portal São Francisco (Romãozinho).
- Longo: "Se a Sua Mãe Te Chamar Pra Subir no Telhado às 3 da Manhã… NÃO SUBA", 10:12, seg 14/12 21:00, uuid -5256798252622068769. Arquivo contos/2026-12/Caderno_da_Vo_Pagina3_LONGO.mp4 + _thumb.jpg.
- Shorts v3 (narração própria, contos/2026-12/Caderno_P3_shortN.mp4), IG Reel + TikTok + YT Short, rascunho:
  1 ter 15/12 12:00 "Se a Sua Mãe Te Chamar Pra Subir no Telhado às 3 da Manhã… NÃO SUBA" (8274010735831107662)
  2 ter 19:00 "Se a Sua Vó Mandar Jogar o Dente no Telhado… NUNCA VAI BUSCAR" (8145508432588587629) — sem rodada do jogo
  3 qua 16/12 12:00 "Se o Celular da Sua Vó Que Morreu Mandar Foto às 3 da Manhã… NÃO ABRA" (-8643510814296881047) — sem rodada do jogo
  4 qua 19:00 "Se a Sua Mãe Bater na Sua Janela de Madrugada… OLHA SE ELA PISCA" (-8838071205348818018)
  5 qui 17/12 12:00 "Se Aparecerem Dois de Você no Corredor às 3 da Manhã… OLHA O DENTE" (7682970807605609117)
  6 qui 19:00 "Se o Seu Dente de Leite Nascer de Novo… VOCÊ NUNCA MAIS CRESCE" (897184368097905183) — sem rodada do jogo
- Aprendizado: short que começa em tela preta (lanterna apagada) não serve — o 1º quadro tem que ser o familiar/cópia na tela (short 5 refeito começando nos dois de você).

## LOBISOMEM — FEITO em 16/12/2026 (tarefa de quarta; 1º longo do formato novo; tipo da semana: LENDA). Rascunhos no Metricool aguardando "aprovado"
- Próxima quinta (24/12) = **CASO REAL** (rodízio lenda ↔ caso real). Comentários do YouTube não tinham pedido (só "A").
- História em 3 frases: (1) você passa as férias no sítio do tio Zé (interior de Minas) e o vizinho Seu Tonho avisa: o tio é o sétimo filho homem, na sexta de lua cheia não abra pra ninguém, nem pro tio; (2) na sexta o tio sai com a espingarda, às 3h algo arranha a porta com a voz dele, você não abre e corta com o facão a mão peluda que entra pela janela; (3) de manhã o tio volta sem nenhum arranhão — quem aparece no portão com a mão enfaixada (e pelo cinza na calça) é o Seu Tonho, "caçula de sete homens". Regra preparada antes: "se ferir o lobisomem, a ferida aparece no homem".
- Elenco NOVO (canais/contos/historias/lobisomem/cast.py, por cima do chars.py): "voce" (menino 14, cacheado, camiseta verde), "tio"/"tio_suj" (bigode, chapéu de couro, barba por fazer, camisa xadrez), "tonho" (velho magro, bigode branco, chapéu de palha; olho amarelo com glint=1). Novidades no motor: bigode, chapéu (couro/palha), barba, olho amarelo; wolf.py = lobisomem vetorial (cabeça de frente com boca/rosnado, silhueta uivando, silhueta andando, braço peludo com garras, pegada, tufo de pelo, mãos humanas com arranhão/curativo). Fundos FLUX novos em historias/lobisomem/bg (casa dia/noite, cozinha com porta, cerca, galinheiro, canavial, quarto, portão, serra com lua laranja, janela). Cenas sem fala (slots) dão respiro de terror: TITLE, PRINTS, CANE, EYES, MOON, HOWL, SCRATCH, KEYHOLE, BANG, HAND, JUMP, DAWN, GATE, SMILE.
- Voz: tudo no Brian (narrador e personagens; tio = pitch 0,93; Tonho = 1,06 + vibrato; bicho na porta = abafado + eco; "ABRE!" = grave + crusher), 7 chamadas no longo (~6,9 mil caracteres) + 1 chamada pros shorts (~1,1 mil). **Saldo Speko depois: ~US$ 0,39 — NÃO dá pra próxima produção; o usuário precisa recarregar.** Shorts economizam reaproveitando falas do longo (beats "L") + narração nova só onde precisa ("v") + uma frase final comum.
- Som: uivo e rosnado sintetizados (mix_lobo.py), arranhado = ruído filtrado; trilhas Crypto, Deep Haze, Penumbra, Ether Vox, Long Note Three, Long Note Four, Private Reflection. Fonte da tela "a lenda é real": Câmara Cascudo + NPR (29/12/2014) / Smithsonian sobre a lei argentina de 1974 (presidente padrinho do 7º filho).
- Shorts (shorts_lobo.py): tela cheia de verdade = quadro 16:9 ampliado até 1920 de altura e recorte de 1080 no ponto de interesse (FX por cena); cenas com texto largo (sevens, "a lenda é real") são redesenhadas nativas em 9:16. Etiqueta de hora desligada nos shorts.
- Longo: "Se o Seu Tio Bater na Porta na Lua Cheia… NÃO ABRA", 8:08, qui 17/12 21:00, uuid 5405628859051429722 (contos/2026-12/Lobisomem_LONGO.mp4 + _thumb.jpg).
- Shorts (contos/2026-12/Lobisomem_shortN.mp4), IG Reel + TikTok + YT Short, rascunho:
  1 sex 18/12 12:00 "Se o Seu Tio Bater na Porta às 3 da Manhã… OLHA EMBAIXO DELA" (3855299711286726297)
  2 sex 19:00 "O Sétimo Filho Homem VIRA LOBISOMEM… Se Ninguém Fizer Isso" (3016599436894750152)
  3 sáb 19/12 12:00 "Se o Galinheiro Amanhecer Destruído na Lua Cheia… OLHA AS PEGADAS" (-991324665712262307)
  4 sáb 19:00 "Se Aparecerem Dois Olhos Amarelos no Canavial… CORRE" (180984419665987696)
  5 dom 20/12 12:00 "Se Alguém Te Olhar Pelo Buraco da Fechadura às 3 da Manhã… NÃO OLHA" (-5160866919709522654)
  6 dom 19:00 "Se uma Mão Peluda Entrar Pela Sua Janela… PEGA O FACÃO" (8513122938640418806)
  7 seg 21/12 12:00 "Se Você Ferir um Lobisomem… OLHA A MÃO DE TODO MUNDO" (1779958191108344817)
  8 seg 19:00 "Se o Seu Tio Disser 'Não Abre Nem Se For Eu'… OBEDECE" (2953262645474904915)

### v2 do Lobisomem (17/12, pedido do usuário: "personagens com corpo inteiro e bem encaixados no cenário; os caras voando aleatoriamente no cenário tá ridículo")
**REGRA NOVA PARA TODA HISTÓRIA: nada de busto solto. Personagem sempre de CORPO INTEIRO, com os pés no chão do cenário, sombra no chão e escala da perspectiva.**
- body.py (historias/lobisomem): fig(F_, nome, expressão, x_pé, y_pé, altura) = corpo inteiro vetorial (pernas/braços em tubo, roupa por personagem, sapato, cinto/suspensório,
  poses rest/gun/lamp/cheese/machete/palms, adereços espingarda/lampião/queijo/facão/curativo, caminhada), cabeça do chars.py; sombra no chão; tinta da luz da cena.
- PERSP por fundo = (y do horizonte/olho da câmera, s) com pixels-por-metro = s*(y_pé - y_horizonte); altura real (tio 1,80, Tonho 1,68, você 1,58). Medir em cada fundo novo
  com grade (porta = 2,1 m) antes de animar.
- film_lobo.py shot(): 'full'/'wide' = câmera mostra o corpo todo no lugar; 'med'/'close' = a pessoa vem pra PERTO da câmera (pés fora do quadro, cabeça na altura certa),
  nunca "zoom num boneco minúsculo"; fundo desfoca quando a câmera aproxima (profundidade). Shorts recortam no x da pessoa em foco (FOCUS_SX).
- Longo v2 = contos/2026-12/Lobisomem_LONGO_v2.mp4; shorts = Lobisomem_v2_shortN.mp4 (mesmos uuids no Metricool, mídia trocada, continuam rascunho).
- **v3 (17/12, usuário: "os personagens estão minúsculos agora")**: perspectiva realista deixava gente pequena nos planos gerais. REGRA: personagem sempre GRANDE —
  plano geral = todos em PRIMEIRO PLANO, corpo inteiro ocupando ~80% da altura do quadro, pés perto da borda de baixo (FGH=0,80 em shot()); conversa = plano médio/close
  com a pessoa perto da câmera. Silhueta pequena ao longe só em cena de clima (ex.: canavial), e mesmo assim com zoom. Arquivos _v3 (Lobisomem_LONGO_v3.mp4, Lobisomem_v3_shortN.mp4).
- **APROVADO pelo usuário em 17/12 e AGENDADO (draft false)**: longo v3 (qui 17/12 21:00) + 8 shorts v3, mesmos uuids.

## 🦴 MOTOR COM ESQUELETO — COLARES v2 (22/12/2026), feito a pedido do usuário ("refaz pra eu ver como ficaria"). APROVADO na v3 (22/12): este é o padrão dos próximos vídeos, inclusive dos shorts
- Código: canais/contos/historias/colares2 (copiar para o próximo vídeo). Usa os modelos e as pinturas do colares (pre/ é um link para historias/colares/pre: refazer com prep.py).
- **fichas.py/cen2.py/cen3.py**: ficha de corpo inteiro no FLUX (fundo cinza liso, braços e pernas afastados): frente 3/4, costas e perfil andando. A 1ª ficha vira referência das outras (mesma roupa e rosto). Cenários pintados VAZIOS.
- **juntas.py**: DWPose (dw-ll_ucoco_384.onnx, HuggingFace yzd-v/DWPose) acha ombro, cotovelo, pulso, quadril, joelho, tornozelo. Acertou as 10 fichas sem ajuste manual.
- **rig.py**: Sheet (separa membros em camadas, refaz o corpo atrás do braço), Lado (perfil: anda com o pé travado no chão, recua, agacha, aponta), Frente (frente/costas: gesticula, joga o peso, vira a cabeça). elenco.py monta cada boneco.
- **film.py**: anda(), recua(), F_(), L_(), gest() (fala com as mãos), kf() (poses-chave). Passos no som sincronizados. par=.35 em cena com ator, para o pé não escorregar.
- **Luz com lógica**: casa_fora e casa_dentro têm o MESMO buraco na telha; a luz para em cima, desce no buraco (fora), corta para dentro e o raio sai do buraco até o peito. Janela acende por fora quando a luz entra.
- Rosto dos bonecos com esqueleto é fixo (não pisca nem mexe a boca): close de fala continua com LivePortrait. Mãos sempre abertas: próximo passo é ter ficha de mão fechada/apontando.
- Memória: 2 renderizações em paralelo passam de 8 GB se o cache for grande (manter lru_cache 3 e 6 em pe.py).
- Roteiro: tudo segue o capitão Hollanda; abre na praia, volta algumas semanas, cada cena vem por causa da anterior. 8:09. Vozes US$ ~0,65. Saldo Speko ~US$ 2,5.
- Vídeo: contos/2026-12/Colares_v2_LONGO.mp4. A mídia, os capítulos e a descrição do longo no Metricool já foram trocados pela v3.

### v3 (22/12, pedido do usuário: "o braço fica muito bugado em vários momentos, arrume isso") — PADRÃO DO BRAÇO
- Causa: o braço era uma peça só que "derretia" ao dobrar, e os gestos passavam do limite do ombro.
- Agora são 2 peças (rig.py: antebraco() + braco2pecas()): MANGA da ficha do boneco + ANTEBRAÇO COM MÃO rígido, com a ponta redonda girando dentro da manga. NÃO voltar para a peça única.
- Mãos naturais (dedos fechados) vêm da ficha r_cor_34, usada como doadora para todos os de pele clara; a médica usa a própria (r_dra_34).
- lim(): ombro de frente vai de 5 a 84 graus, de perfil de -38 a 98; o que passar vira dobra do cotovelo. De frente, cotovelo NEGATIVO = antebraço na frente do corpo (mão na cintura, braços cruzados), positivo = abre para fora/cima.
- Antes de renderizar: folha com cada boneco em várias poses + 2 ou 3 quadros de TODA cena com ator, e olhar os braços em tamanho cheio.
- Arquivo: contos/2026-12/Colares_v3_LONGO.mp4 (substitui a v2). Se aprovado, é ESTE que entra no longo do Metricool.

## 🎨 MOTOR NOVO "PINTURA VIVA" (22/12/2026, pedido do usuário: "desenho BEM melhor, cenários muito mais bonitos, animação bem melhor, tudo muito melhor") — PADRÃO PARA OS PRÓXIMOS VÍDEOS
(vale ACIMA do motor vetorial/cairo dos vídeos anteriores)
- Código em canais/contos/historias/colares (copiar para historias/<slug>). Ordem: script.py/sscript.py → mkgroups.py → vozes (Speko, getaudio.py, split.py/ssplit.py) → vox.py (linha do tempo, slots) → lips.py → plates.py (arte) → prep.py → boxes.py + bank.py + bank4.py (rostos) → film.py (tomadas) → mix.py → `film.py part 0 2` e `part 1 2` em paralelo → enc.sh → shorts.py render N → thumb.py.
- **Arte**: gen.py = FLUX.2 klein 4B no Cloudflare (multipart; até 4 imagens de referência 512 px para manter o MESMO personagem entre cenas; ~110 neurons por imagem 1344x768 ou 768x1344; cota grátis 10.000/dia, zera 21:00 BRT = ~90 imagens). Prefixo de estilo ST e "sem texto" E em plates.py. Fazer ~70 pinturas 16:9 + ~12 verticais. Editar uma pintura = mandar ela de referência e pedir "same scene, but…" (ex.: avó de olho aberto; tirar terceiro braço).
- **Conferir cada pintura**: braço a mais, mesmo personagem com rosto diferente entre cenas, objeto fora de época (computador/micro-ondas em 1977), capacete errado, texto falso, lua confundida com a luz.
- **prep.py**: 2x com Real-ESRGAN anime + profundidade (Depth Anything V2) + máscara (ISNet). Modelos em /home/claude/models (baixar de novo a cada sessão: HuggingFace/GitHub funcionam; torch CPU pelo índice do PyTorch).
- **pe.py** (motor): câmera 3D por paralaxe de profundidade, deformações (balançar, respirar, girar, água, fogo), luz que ilumina a cena (ball, beam, light), poeira, brasas, neblina, vaga-lumes, estrelas; ~0,14 s por quadro 1080p. Coordenadas = as da pintura.
- **Rostos vivos**: LivePortrait em ONNX (MIT) num banco de poses por rosto (piscar, olhar, virar, 12 aberturas de boca). Nunca misturar duas bocas por transparência (duplica o queixo): trocar a região inteira. ~9 s por pose na CPU; 41 rostos levaram ~1h20.
- Granulado baixo (GRAO=1.3), senão o mp4 não cabe em 100 MB com boa qualidade; 2 passadas x264 a 1350k para ~8 min.
- mix.py/level(): nivela cada fala e abaixa a cama só onde ela disputa com a voz (mínimo 9 dB).
- Tempo total: ~4 h de máquina. Voz ~US$ 1.

## COLARES / OPERAÇÃO PRATO — FEITO em 22/12/2026 (longo de quinta 24/12; tipo da semana: CASO REAL). APROVADO pelo usuário em 22/12 e AGENDADO (draft false), mesmos uuids. O longo no ar é a v3 (Colares_v3_LONGO.mp4, esqueleto + braços corrigidos); os 8 shorts são os da v1
- História em 3 frases: (1) em 1977, em Colares (PA), o povo conta que uma luz desce de noite e ataca quem dorme, e o prefeito pede socorro à Força Aérea; (2) o capitão Hollanda vai para provar que não é nada, até a noite em que pede para ver de perto e a luz vem, dá a volta em cima deles e, outra noite, um disco para em cima da equipe; (3) vem a ordem de parar e tudo vai para o arquivo, mas o último registro é de quase um ano DEPOIS: a Força Aérea foi embora, a luz não.
- Fatos conferidos em 2+ fontes: 130 registros de 02/09/1977 a 28/11/1978 (Arquivo Nacional), informe do SNI de 29/11/1977, entrevista do cap. Hollanda (1997), O Liberal, Diário do Pará, Portal Amazônia. O lado cético está no vídeo (Vênus, ilusão de ótica, medo, 4 x 80 pacientes). Morte do capitão: só "poucos meses depois, ele morreu".
- Vozes: Brian (narrador), Israel b9WZGn6U6yGxqFJBqfPP (capitão), Joel 1CWqQZXgRzahz8DfQHYe (coronel).
- Longo: "NÃO DURMA em Colares: a LUZ VAMPIRA Que a FAB Investigou", 8:09, qui 24/12 21:00 (contos/2026-12/Colares_LONGO.mp4 + Colares_thumb.jpg), uuid -1711307521277082748. TÍTULO TROCADO em 25/12 a pedido do usuário (tinha 8 views em ~12 h): "A Luz Que Atacava Quem DORMIA (Caso REAL no Brasil)" (vídeo 22dkV-xDS8U)
- Shorts (contos/2026-12/Colares_shortN.mp4), IG Reel + TikTok + YT Short:
  1 sex 25/12 12:00 "Se uma Luz Entrar Pela Telha de Madrugada… NÃO FIQUE NA REDE" (-8050552520355591563) — trocado em 25/12 por Colares_short1_v2.mp4 (sem o grito), mesmo uuid
  2 sex 19:00 "Ele Pediu Pra Luz Chegar Perto… E ELA VEIO" (-8805457224561113756)
  3 sáb 26/12 12:00 "Se Ouvir um ZUMBIDO em Cima de Você… NÃO OLHE PRA CIMA" (-7301425105998361973)
  4 sáb 19:00 "A Médica Achou DOIS FURINHOS na Pele Deles" (5185881350719882237)
  5 dom 27/12 12:00 "Ele Apontou a Espingarda Pra Luz… E ELA RESPONDEU" (-4725399408521229415)
  6 dom 19:00 "A Cidade Que Parou de DORMIR por Causa de uma Luz" (-100085005258109246)
  7 seg 28/12 12:00 "A Neta Encostou na Avó… E A LUZ FUGIU" (-3643405202161514939)
  8 seg 19:00 "A Força Aérea Foi Embora… A LUZ NÃO" (-185950466804921439)
- Próxima segunda (28/12) = CRENÇA; próxima quinta (31/12) = **LENDA/FOLCLORE** (rodízio lenda ↔ caso real).
- A tarefa automática de quarta 23/12 vai achar tudo já agendado e deve terminar sem notificar.

## O ESPELHO — FEITO em 21/12/2026 (longo de segunda; tipo da semana: CRENÇA). APROVADO pelo usuário em 21/12 e AGENDADO (draft false), mesmos uuids
- Crendice: cobrir o espelho quando troveja ("espelho puxa raio"). Comentários do YouTube não tinham pedido (só "A").
- História em 3 frases: (1) nas férias, a avó (Dona Nair, um olho cego) mantém um espelho enorme sempre coberto e avisa: quem encosta no espelho na hora do raio troca de lugar com o reflexo; (2) você percebe que ela está "ao contrário" (o olho cego mudou de lado, escreve com a esquerda) e, na tempestade, tira o lençol: a avó de verdade está presa lá dentro; (3) na hora do raio você empurra a falsa no vidro e a avó sai, mas a sua mão também tava no espelho: de manhã quem está preso é você, e o reflexo cobre o vidro com o lençol.
- Motor NOVO (canais/contos/historias/espelho): eng.py = tudo em cairo, cenário quadrado 1920x1920 (FLUX 1024x1024) com câmera que serve 16:9 E 9:16 NATIVO (os shorts são redesenhados em 1080x1920, não são recorte); cast2.py = corpo inteiro com braços/mãos/costas, flip=True = reflexo; film.py = cenas + espelho, lençol com rosto e mãos por baixo, raio, chuva, vela; mix.py = chuva, trovão, batida no vidro e pano sintetizados; shorts.py (beats v/L/p; "anch" = palavra da narração nova -> instante da cena). ~0,2 s por quadro: longo em ~17 min com 2 processos.
- cfimg/FLUX: a API passou a recusar o campo "seed" (erro 400): não mandar.
- wt(): palavras de 1 ou 2 letras só com igualdade exata (senão "e" casa com "ela").
- O clone do repo travou: usar `git clone --depth 1 --filter=blob:none --no-checkout --sparse` + `git sparse-checkout set --no-cone` só com o necessário (toolkit/common, setup.sh, assets/sfx, assets/fonts, canais/contos, contos/2026-12/sfx) e `git add --sparse` nos mp4.
- Voz: Brian (narrador), Buzunga (avó falsa com pitch 0,95 e avó verdadeira 1,03), Aline (o reflexo). 13 chamadas = US$ 1,03 (longo + narração própria dos 6 shorts). Saldo Speko depois: ~US$ 4,25 (usuário recarregou US$ 5 em 21/12). Conferir o saldo ANTES de tudo: produção custa de US$ 0,70 a 1,05.
- Fontes da tela "a crendice é real": O Imparcial (jul/2026, mitos dos raios) e USC Folklore Archives (2007, relato de brasileira sobre a avó).
- Longo: "Se a Sua Vó Cobrir o Espelho na Tempestade… NÃO DESCUBRA", 8:40, seg 21/12 21:00, uuid -1772888926977244994 (contos/2026-12/Espelho_LONGO.mp4 + _thumb.jpg).
- Shorts (contos/2026-12/Espelho_shortN.mp4), IG Reel + TikTok + YT Short, rascunho:
  1 ter 22/12 12:00 "Se a Sua Vó Cobrir o Espelho na Tempestade… NÃO DESCUBRA" (1640763966993351074)
  2 ter 19:00 "Se Baterem 3 Vezes DENTRO do Espelho… NÃO BATA DE VOLTA" (-4907611780186091881)
  3 qua 23/12 12:00 "Se o Olho Cego da Sua Vó MUDAR DE LADO… NÃO É ELA" (7535051335988628808)
  4 qua 19:00 "Se a Sua Vó Sorrir na Porta às 3 da Manhã… FINGE QUE DORME" (-605473544755394707)
  5 qui 24/12 12:00 "NUNCA Encoste no Espelho na Hora do Raio" (-7369135618908992574)
  6 qui 19:00 "Se a Sua Vó Não Te Ouvir de Manhã… PROCURA O VIDRO" (-4468848403596621538)
- Próxima quinta (24/12) = CASO REAL.

## O HOMEM DO SACO — FEITO em 30–31/12/2026 (tarefa de quarta; longo de quinta 31/12 + 8 shorts; tipo da semana: LENDA). APROVADO pelo usuário em 31/12 e agendado
- História em 3 frases: (1) em 1998, a Bia (12) perde a paciência com o apito do irmão Téo (6) e grita na janela "Homem do Saco, pode vir buscar o meu irmão, eu tô dando!"; (2) ele vem, porque só leva quem foi DADO: o saco leva o Téo, ela segue o apito até a estação velha e descobre que o velho também deu o próprio irmão, e que quem dá, carrega o saco; (3) ela dá o saco pra ele mesmo, ele se engole e solta todo mundo, mas ela "deu" o saco: na noite seguinte acorda no meio da rua com a corda no pulso.
- Regra única: ele só leva quem foi dado. Consequência preparada pelo velho: "Quem dá, carrega". Objeto-guia: o apito vermelho ("se eu me perder, eu apito e você me acha").
- Identificação: "Homem do Saco" é ameaça que toda mãe brasileira já fez. Títulos testados: "Ela Deu o Irmão pro HOMEM DO SACO… E ELE VEIO" (escolhido: nome da lenda + família + situação) · "Nunca Diga que o HOMEM DO SACO Pode Levar Seu Irmão" · "O HOMEM DO SACO Só Leva Quem Você DEU" · "Sua Mãe Disse que o HOMEM DO SACO Ia Te Pegar?" · "Não Grite o Nome do HOMEM DO SACO na Janela". Thumb: "ELE OUVIU!".
- Fonte da tela final: Toda Matéria (Papa-Figo, citando Câmara Cascudo, Geografia dos Mitos Brasileiros). Não repetir: homem do saco, velho do saco, papa-figo.
- Código: canais/contos/historias/saco (partes em src/: cabeca, corpo1 a corpo5, enq → faz.sh monta filme.js). Peças novas reaproveitáveis: `saco.js` (pano vivo recalculado por quadro, mãos por dentro, boca com olhos, vira do avesso; Corda e Laco), `lugar.js` (rua de bairro dos anos 90 com casa de verdade por dentro, estação abandonada, céu verde), cabelos novos em gente.js (maria, curto), `perto()` = câmera em volta do rosto, `teoAp()` = apito na boca.
- Vozes: Brian (narrador), Aline (Bia; Téo com pitch +10%), Karine (mãe e vizinha), Igor com pitch −12% (o velho). Custo total US$ 0,82; saldo do Speko depois: US$ 19,36.
- Sustos usados: susto_2, susto_5, susto_3. Trilhas em musicas_usadas.txt. Som: loudnorm de uma passada achatava tudo (LRA 3,6); agora é ganho fixo + limitador.
- Aprendizados: (a) grade de janela não pode ter barra na altura do rosto (deixar o vão do meio livre); (b) coluna da estação em x=±2, z=1,55 tapava a cena: conferir o que fica entre a câmera e o ator; (c) para a tela em pé, `enquadra()` agora abre até 96° e alguns planos têm câmera própria com `VERT`.
- Longo: "Ela Deu o Irmão pro HOMEM DO SACO… E ELE VEIO", 8:14, NÃO saiu em qui 31/12 21:00 (cota do YouTube), reagendado com o ok do usuário e PUBLICADO sex 01/01 11:00 (youtube.com/watch?v=RksWmkgHq7k), uuid -2944459483566421512 (contos/2026-12/Saco_LONGO.mp4). Thumb usada = Saco_LONGO_thumb_v2.jpg, ENVIADA PELO USUÁRIO no lugar da nossa: saco aberto com olhos + velho estendendo a mão na direção da câmera + rosto da Bia apavorado GRANDE à direita, mãos no rosto, "ELE OUVIU!" em duas linhas (branco e amarelo) com contorno preto.
- Shorts (contos/2026-12/Saco_shortN.mp4), IG Reel + TikTok + YT Short, rascunho:
  1 sex 01/01 12:00 "Ela Deu o Irmão pro HOMEM DO SACO… E Ele Ouviu" (-4216392019780615869)
  2 sex 19:00 "Se o Cobertor Estiver RESPIRANDO… NÃO PUXE" (-1069951617744089291)
  3 sáb 02/01 12:00 "Ele Só Apitava Pra Irmã ACHAR ELE" (5094350069564788718)
  4 sáb 19:00 "O Segredo do HOMEM DO SACO: Ele DEU o Próprio Irmão" (-1027450302578277341)
  5 dom 03/01 12:00 "Se uma Corda For ATRÁS DO SEU PULSO… NÃO CORRA" (-2414233838000649774)
  6 dom 19:00 "Ela Se Livrou do Homem do Saco… E ACORDOU COM A CORDA" (7332024791848731256)
  7 seg 04/01 12:00 "Se o Apito Parar de Repente… NÃO OLHE PRA TRÁS" (-5385887925555019642)
  8 seg 19:00 "O HOMEM DO SACO Existe nos Livros… COM OUTRO NOME" (4536934110915806354)
- Conferência independente (3 voltas): história 8,5; visual 6,5 → 7,5 → 8; som 7 → 8; retenção 7,5 → 8; título/thumb 8. Shorts na 3ª volta: 8, 8, 7,5, 7, 8, 8, 7, 7,5. Os shorts 4 e 7 foram remontados DEPOIS da nota (4 ganhou a frase de como o irmão saiu do saco; 7 abre explicando e fecha com "Quem dá, carrega"), sem nova nota.
- Aprendizados da conferência: (d) o whisper pulou a palavra "Papa-Figo" e o corte automático tirou ela da narração: transcrever o som FINAL e comparar com o roteiro; (e) short com cena do meio do filme precisa de 1 frase de contexto no começo e de como a coisa se resolveu; todo short abre com 1 s da criatura; (f) dois personagens com a mesma peça de roupa marcante confundem (suspensório); (g) lembrança fora de ordem = cinza; (h) cena nova depois do filme pronto: filmar no fim do tempo.json (EXTRA), `inser.py` encaixa som e imagem, `cola.py` troca só os quadros refeitos.
- Próxima segunda (04/01) = CRENÇA; próxima quinta (07/01) = **CASO REAL** (rodízio lenda ↔ caso real).

## A MULA SEM CABEÇA — FEITO em 26/12/2026 no chat, a pedido do usuário (longo de segunda 28/12 + 6 shorts)
- Crendice: "quem namora padre vira mula"; esconder olhos, dentes e unhas porque ela vai no que brilha; arrancar o freio de ferro quebra o encanto. Virada real do folclore: em versões da lenda quem perde a cabeça é o padre (Wikipedia "Headless Mule", citando Câmara Cascudo, Dicionário do Folclore Brasileiro; Portal São Francisco: o choro/soluço de gente, quinta para sexta).
- História em 3 frases: (1) Davi, 12, é trancado no quarto pela mãe toda quinta e a vê acordar com as mãos queimadas, e acha que ela é a mula; (2) ele a segue, é cercado e descobre pela fita vermelha que a mula é a irmã Rosa, que o padre disse que "foi pra cidade grande"; (3) ele grita o nome dela, mãe e filho arrancam o freio e libertam a Rosa, mas a maldição "procura outro dono": o padre.
- Plantar e colher: fita da Rosa → fita na Bíblia do padre → fita no freio; "me chama pelo nome" → grito; "ela procura outro dono" → freio sobe a escada da igreja; "fecha a boca" abre e fecha o filme.
- Identificação: mula sem cabeça todo brasileiro conhece da escola. 5 títulos testados: "Ouviu CASCOS de Madrugada? FECHE A BOCA" (escolhido: ordem + situação) · "E Se a MULA SEM CABEÇA Fosse a Sua MÃE?" (virou short) · "A Mula Sem Cabeça CHOROU na Minha Janela" · "Toda Quinta Minha Mãe Sumia de Madrugada" · "NUNCA Tire o Freio da Mula Sem Cabeça".
- Vozes: Brian (narrador), Karine (mãe e Rosa), Aline (Davi), Igor `7BHDQqSJzFMoEVPlKFW8` (padre, novo, ótimo para vilão calmo). Custo total ~US$ 0,70. Saldo depois: ~US$ 0,70.
- Sustos usados: susto_4, susto_1, susto_3, susto_6. Música: ver musicas_usadas.txt. Relincho e galope reais (CC BY, crédito na tela final).
- **TÍTULO TROCADO em 28/12 (aprovado pelo usuário, mesmo uuid): "Toda Quinta a Mãe Dele Sumia… Era a MULA SEM CABEÇA?"** no lugar de "Ouviu CASCOS de Madrugada? FECHE A BOCA". Motivos: o título precisa ter o NOME da lenda, não repetir o texto da thumb e não ser quase igual a um short da mesma semana.
- **O LONGO NÃO SAIU em 28/12 21:00** (Metricool: "Quota exceeded… Video Uploads per day"; nos dias 28 e 29/12 todas as falhas, em 4 canais, foram entre 19:30 e 22:00, e nenhum envio até 19:00 falhou). Reagendado com o ok do usuário para qua 30/12 11:00, mesmo uuid. **Pedido do usuário em 29/12: isso não pode se repetir.** REGRA: ao agendar um longo aprovado, marcar com send_later uma conferência 20 min depois do horário; se der ERROR, avisar o usuário NA HORA e propor a manhã seguinte (o limite do YouTube zera por volta das 5:00). Mudar a grade dos longos para antes das 18:00 depende do usuário.
- **APROVADO pelo usuário em 27/12 e agendado (draft false, mesmos uuids)**, com a THUMB QUE ELE MANDOU (Mula_LONGO_thumb_v2.jpg). Referência de thumb daqui em diante: rosto apavorado GIGANTE na direita (metade da altura ou mais) olhando para a criatura, criatura em AÇÃO (correndo, poeira), fogo/contorno claro, texto de 2 a 3 palavras grande embaixo à esquerda. A nossa tinha rosto pequeno e mula parada. Longo "Ouviu CASCOS de Madrugada? FECHE A BOCA", 8:40, seg 28/12 21:00, uuid 1510636534700985356 (contos/2026-12/Mula_LONGO.mp4 + _thumb_v2.jpg). Shorts:
  1 ter 29/12 12:00 "Se Ouvir Cascos de Madrugada… FECHE A BOCA" (5693266700116708046) · 4 ter 19:00 "E Se a MULA SEM CABEÇA Fosse a Sua MÃE?" (3011077218126874862, arquivo _v2)
  2 qua 30/12 12:00 "Toda Quinta a Mãe Dele Escondia TUDO QUE BRILHA" (-199684250596652110) · 3 qua 19:00 "A Mula Sem Cabeça Parou na Janela… E CHOROU" (1553206003295470927)
  5 qui 31/12 12:00 "Só Tem UM JEITO de Parar a Mula Sem Cabeça" (3746462925220036651) · 6 qui 19:00 "O Padre Mentiu Pra Vila Inteira… E A MALDIÇÃO OUVIU" (5227393171050548319)
- Tempo real de máquina: longo ~2h50 de render + 30 min de compressão em 2 passadas (1330 kbps para caber em 100 MB); 6 shorts ~2h20. Começar a produção com pelo menos 8 h de folga.
