# CONTOS SOMBROSOS — manual do canal

Terror e folclore brasileiro em pt-BR. YouTube, TikTok e Instagram. Marca Metricool **8387429**.
Leia também CANAIS.md (grade, aprovação, regras gerais).

## Grade (decidida em 03/12/2026)
- Longos 16:9 (só YouTube): **seg e qui 21:00**.
- Shorts 9:16 (Instagram REEL + TikTok + YouTube short): **12:00 e 19:00 todo dia**, e são os CAPÍTULOS da história do longo.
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

## Duração
- Capítulos 9:16 de 55–75 s (antes ~110 s; com 8 shorts por longo ficou mais curto e com mais gancho).
- Longo 16:9 de ~8–9 min.

## Voz (Google Chirp 3 HD, grátis — toolkit/common/gvoz.py)
- Narrador: **pt-BR-Chirp3-HD-Algenib**, velocidade 0.97 (foi a voz mais parecida com a das séries antigas numa comparação espectral).
- Personagens (O Áudio das 3:17): avó = Gacrux 0.88–0.92; moça jovem = Leda 1.0; mãe = Aoede 0.95. Áudio de celular =
  highpass 320 / lowpass 3300 + compressor; ligação = 400–3000; "a coisa lá fora" = asetrate 0.93 + lowpass 1800 + aecho.
- Uma chamada de API por fala (cs/voices.py) — assim o tempo de cada fala é exato e a legenda sincroniza por proporção de letras.

## Trilha e som
- Kevin MacLeod (incompetech.com, baixa direto), uma faixa por capítulo, -10 dB com ducking sob a voz + drone grave sintetizado.
  Crédito SÓ na tela final, nunca no texto do post.
- Faixas usadas em O Áudio das 3:17: Ossuary 6 - Air, Unseen Horrors, Lightless Dawn, Oppressive Gloom, Dark Fog,
  Gathering Darkness, Penumbra, Anguish. Outras baixadas e livres: Static Motion, Spider Eyes, Ghost Story, Long Note Four.
- Efeitos: whoosh em todo corte (assets/sfx), whoosh_boom + tambor + glitch nos sustos, batida de porta / vibração de celular /
  queda de energia / coração sintetizados em numpy (cs/mix.py). Loudness -14 LUFS. Conferir com toolkit/common/sfx_ouvido.py.

## Lendas já usadas (NÃO repetir)
- O Gato Preto · Me Dá a Minha Perna · A Pata do Macaco · Loira do Banheiro · Pisadeira · Matinta Perera
- **O Chamado** ("não responda quem te chama pelo nome de madrugada") + golpe da voz clonada por IA — série "O ÁUDIO DAS 3:17",
  8 capítulos, longo de qui 03/12/2026 21:00, capítulos sex 04/12 12:00 → seg 07/12 19:00. Arquivos em contos/2026-12/.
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
