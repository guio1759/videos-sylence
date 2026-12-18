# SÁB 19/12 12:30 — NESSE MUNDO #3 "a voz do gol". Ficção: personagens e clube inventados (Farol FC).
# Regra: todo gol do seu time vem com a voz, dentro da cabeça, de quem te ensinou a torcer. Callback: colher de pau + panela.
MUNDO = [
 "Nesse mundo... todo gol do seu time vem com uma voz dentro da sua cabeça. A voz de quem te ensinou a torcer.",
 "O Marcão ouve a ex-namorada gritando gol. Até hoje.",
 "Tem gente que ouve o narrador da TV, porque aprendeu a torcer sozinho.",
 "E todo mundo conhece a regra: quando essa pessoa vai embora pra sempre, a voz some.",
 "O Theo, de onze anos, ouve a vó Cida. Setenta e nove anos, avental de florzinha.",
 "Foi ela que ensinou. Na cozinha, batendo uma colher de pau na panela a cada gol do Farol.",
 "Então todo gol, na cabeça do Theo, é igual: GOL, MEU NETO! E a panela, tum, tum, tum.",
 "Esse ano, a vó ficou fraquinha. Não sai mais de casa. Nem aguenta ver um jogo inteiro.",
 "E o Farol chegou na final. O Theo ganhou um ingresso e prometeu: vó, eu trago esse título pra senhora.",
 "Final. Zero a zero. Noventa e três minutos.",
 "Escanteio. Cabeçada. GOL do Farol!",
 "E dentro da cabeça do Theo... silêncio.",
 "Nenhum grito. Nenhuma panela. Nada.",
 "O estádio inteiro pulando, e o Theo parado, chorando. Ele conhecia a regra.",
 "Até que, duas fileiras atrás, alguém bateu uma colher de pau numa panela.",
 "GOL, MEU NETO! De verdade. Fora da cabeça dele.",
 "A vó Cida tinha ido escondida, com a mãe do Theo, pra ver a final de perto.",
 "Porque, nesse mundo, a voz só toca na sua cabeça quando a pessoa não está do seu lado.",
 "Naquele gol, o Theo não ouviu nada por dentro. Pela primeira vez, ela estava ali.",
]
CHUNKS = [
 (0, 4, "[mysterious] Nesse mundo... todo gol do seu time vem com uma voz dentro da sua cabeça. A voz de quem te ensinou a torcer. [laughs] O Marcão ouve a ex-namorada gritando gol. Até hoje. Tem gente que ouve o narrador da TV, porque aprendeu a torcer sozinho. [serious] E todo mundo conhece a regra: quando essa pessoa vai embora pra sempre, a voz some."),
 (4, 8, "[warmly] O Theo, de onze anos, ouve a vó Cida. Setenta e nove anos, avental de florzinha. Foi ela que ensinou. Na cozinha, batendo uma colher de pau na panela a cada gol do Farol. [excited] Então todo gol, na cabeça do Theo, é igual: GOL, MEU NETO! E a panela, tum, tum, tum. [sad] Esse ano, a vó ficou fraquinha. Não sai mais de casa. Nem aguenta ver um jogo inteiro."),
 (8, 11, "[hopeful] E o Farol chegou na final. O Theo ganhou um ingresso e prometeu: vó, eu trago esse título pra senhora. [tense] Final. Zero a zero. Noventa e três minutos. [excited] Escanteio. Cabeçada. [shouting] GOL do Farol!"),
 (11, 14, "[whispers] E dentro da cabeça do Theo... silêncio. Nenhum grito. Nenhuma panela. Nada. [sad] O estádio inteiro pulando, e o Theo parado, chorando. Ele conhecia a regra. [mysterious] Até que, duas fileiras atrás, alguém bateu uma colher de pau numa panela."),
 (15, 19, "[shouting] GOL, MEU NETO! [emotional] De verdade. Fora da cabeça dele. A vó Cida tinha ido escondida, com a mãe do Theo, pra ver a final de perto. Porque, nesse mundo, a voz só toca na sua cabeça quando a pessoa não está do seu lado. [softly] Naquele gol, o Theo não ouviu nada por dentro. Pela primeira vez, ela estava ali."),
]
