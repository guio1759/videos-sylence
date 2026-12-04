# PAUTA — o que o usuário decidiu para os próximos vídeos

Regra (decisão do usuário em 03/12/2026): o usuário decide os vídeos no chat central
(https://claude.ai/code/session_016hpmpa3go4C3BTUMYT9EH2) e eles são anotados aqui.
**Toda tarefa de produção lê este arquivo ANTES de escolher o tema.**
- Se houver um item PENDENTE para o canal e a data/horário que a tarefa vai produzir, siga-o (tema, ângulo, título, o que for pedido). O resto continua seguindo o manual do canal.
- Se não houver item, a tarefa escolhe o tema sozinha, como sempre.
- Depois de produzir, troque o status do item para FEITO (com a data) e faça commit junto com o vídeo.
- Itens de datas que já passaram sem produção: marque PERDIDO e avise na mensagem final.

Formato: `- [PENDENTE] <canal> · <data hora> · <tipo> — <o que foi decidido>`

## Itens
- [PENDENTE] Contos Sombrosos · seg 07/12/2026 21:00 · LONGO — "O Caderno da Vó · Página 1: Se o Chinelo da Sua Mãe Amanhecer Virado… NÃO DEIXE ELA ENTRAR" está sendo PRODUZIDO NO CHAT com o usuário (vozes prontas em canais/contos/caderno/longo1, artes dos personagens feitas pelo usuário; protagonista = menino de óculos). A tarefa automática do Contos NÃO deve criar outro longo nem shorts de outra história para essa semana; se rodar antes do vídeo ficar pronto, só avise o usuário.
- [FEITO 04/12/2026 — rascunho no Metricool, aguardando "aprovado"] Sylence FC · dom 06/12/2026 12:00 · LONGO (YouTube) — "Como foi o Brasileirão 2026", pedido do usuário em 03/12:
  - Fio condutor = a TABELA ANIMADA passando rodada a rodada (1ª → 38ª): posições subindo/descendo com escudos reais, contador "RODADA X/38" e data, zona do G-4/G-7, Z-4 em vermelho; pausar a tabela nos momentos que mudaram o campeonato.
  - Contar a temporada inteira bem detalhada: a corrida do título (Flamengo campeão antecipado), o Palmeiras (que priorizou a Libertadores e foi tetra), e principalmente a TRAJETÓRIA DOS REBAIXADOS: Botafogo (campeão da América 2024, caiu na última rodada com 4x0 do Santos, 4ª queda), Internacional (caiu com gol do Cruzeiro aos 47 do 2º tempo, 3x2, 2ª queda, 10 anos depois de 2016), Remo e Chapecoense (já rebaixados antes da última rodada); e quem escapou no fim (Grêmio 1x0 Mirassol, Corinthians com 9 vitórias seguidas, Mirassol).
  - MUITAS curiosidades com número (artilheiro, maior goleada, sequências, viradas, recordes, quem liderou mais rodadas, a rodada mais louca), cada uma ligada a um momento da tabela.
  - Retenção: cold open com o momento mais dramático (o gol aos 47 que derrubou o Inter / o Botafogo caindo) e a promessa "como um campeão da América caiu"; capítulos por fase do campeonato (1º turno, meio, reta final, última rodada), cada um terminando num re-gancho; visual mudando a cada 3–5 s com a tabela sempre voltando como âncora.
  - PESQUISA AMPLA (pedido do usuário 03/12): pesquisar TUDO o que mexeu no Brasileirão 2026 e usar o que render no vídeo, sempre ligado ao momento da tabela em que aconteceu: contratações que mudaram times (e reforços que flopparam), técnicos demitidos/trocados (quando, depois de qual resultado, o que mudou depois), punições (perda de mando, multas, suspensões, STJD, perda de pontos se houver), times que largaram o Brasileirão por foco em outras competições (Libertadores, Copa do Brasil, Sul-Americana) e o preço disso, deslizes e vexames (erros bizarros, goleadas sofridas, polêmicas de arbitragem/VAR, brigas, declarações), lesões que derrubaram campanhas. Cada fato com data e fonte, conferido em 2 fontes; nada de boato.
  - Dados: reconstruir a tabela rodada a rodada pelos resultados reais (toolkit/common/futdata.py com FOOTBALL_KEY, competição BSA, temporada 2026; conferir com valorfinal.com.br / CBF), nada inventado; todo número conferido em 2 fontes.
- [FEITO 04/12/2026 — rascunho no Metricool] Rankeado BR · sáb 05/12/2026 15:00 · LONGO QUIZ — tema 1 do banco: "Qual é o MAIOR?" no formato quiz "jogue com um amigo" (ver canais/rankeado/MANUAL.md, seção LONGOS).
- [PENDENTE] Rankeado BR · dom 06/12/2026 18:00 · LONGO — formato 1 "100 ENTRAM, SÓ 1 SAI": "100 animais entram numa arena… só 1 sai" (ver canais/rankeado/MANUAL.md, seção DOMINGO).
- [PENDENTE] Rankeado BR · dom 13/12/2026 18:00 · LONGO — formato 2 "COPA DO MUNDO DE ___": tema diferente de animais (sugestão: fast-foods ou países).
- [PENDENTE] Rankeado BR · dom 20/12/2026 18:00 · LONGO — formato 3 "DO R$ 1 AO R$ 1 TRILHÃO: o que dá pra comprar com cada valor".
