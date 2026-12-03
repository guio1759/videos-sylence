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

## Lendas já usadas (NÃO repetir)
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
