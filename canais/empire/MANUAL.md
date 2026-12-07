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
- Trilhas usadas no nº 1: The Complex, Investigations, Darkling, Dark Times, Ossuary 6 - Air (Kevin MacLeod, baixadas de incompetech.com). Variar no próximo.
- Revisão: sfx_ouvido.py acusa poucos "cortes secos" porque as transições são suaves; aceitável. Loudness ~-14,8 LUFS; shorts com alimiter (pico ≤ -1 dB).

## Temas já usados
- 05/12/2026 (sáb) · A · **Spirit Airlines** — "The $3.8 Billion Decision That Killed Spirit Airlines" (8:47). Decisão central: aceitar a JetBlue (US$ 33,50/ação, US$ 3,8 bi) em vez da Frontier, contra o aviso do próprio CEO; juiz bloqueou (16/01/2024), 2 falências, fim em 02/05/2026. Thumb "$3.8B MISTAKE". 8 shorts (sáb 22:00 → qua 14:00).
- Próximo (qua 09/12) deve ser formato **B** (como o dinheiro funciona).

## O que funciona
- 07/12/2026: 1º longo (Spirit Airlines, 05/12) e 2 shorts publicados; a API do YouTube ainda não trouxe views (atraso de 2–3 dias). Inscritos 18→19. Comparar no relatório de 14/12.

