# MANUAL — THE UNSEEN STORY (histórias reais em INGLÊS)

Metricool: marca 8152680 (aparece como "Sylencefc", mas é o The Unseen Story). YouTube UCP_dANDXI_ek8xeZr64cyaA, Instagram, TikTok.
Grade (03/12/2026): longos ter e sex 20:00 (só YouTube); shorts 13:00 e 21:00 cortados do longo (ver CANAIS.md).
Tudo vai como RASCUNHO no Metricool (`"draft": true`) até o "aprovado" do usuário.

## Temas já usados (não repetir)
- D.B. Cooper (longo + 5 shorts, nov/2026)
- Tsutomu Yamaguchi, sobreviveu às duas bombas (longo + 7 shorts, nov/2026)
- **Sudário de Turim + o teste de DNA de 2026** (longo sex 04/12/2026 + 3 shorts seg 07/12 13:00 e 21:00, ter 08/12 13:00)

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

## STATUS
- 03/12/2026: usuário APROVOU o longo do Sudário (sex 04/12 20:00) e os 3 shorts. Decisão dele: "vamos ver se esse vídeo vai dar bom; se flopar de novo, vamos buscar novas ideias" → antes do próximo longo, olhar views/retenção do Sudário (Metricool/Windsor) e, se flopou, propor formatos/temas novos ao usuário em vez de repetir o estilo.

## O QUE FICOU DE FORA / A MELHORAR
- Ver métricas do Sudário (retenção do cold open, CTR da thumb "DNA TEST") antes do próximo longo.
