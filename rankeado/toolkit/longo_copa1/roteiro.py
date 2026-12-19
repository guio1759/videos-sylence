# Copa do Mundo dos PAÍSES — cenas: (tipo, ref, fala, rate)
# ref de jogo: ("G", grupo, índice) ou ("M", fase 0..3, índice). A fala de cada jogo cita os quesitos NA ORDEM do sorteio
# (render/mix casam a roleta e o gol com a palavra do quesito via words.json).
R = 1.12
S = [
("intro", None, "Trinta e dois países. Uma Copa do Mundo. Mas aqui ninguém chuta bola: cada jogo é decidido por números reais. "
 "O favorito disparado cai logo nas oitavas. A Argentina nem passa da fase de grupos. E a final… tem o Brasil. "
 "Pausa o vídeo e escolhe o seu campeão agora.", 1.12),
("regras", None, "As regras. Em cada jogo, a roleta sorteia três quesitos entre sete: população, tamanho, economia, riqueza por pessoa, "
 "expectativa de vida, ouros olímpicos e a montanha mais alta. Quem tem o número maior faz o gol. "
 "Se for mais de três vezes maior, é goleada: vale dois gols. E tem VAR: se der empate técnico, ou se as duas fontes discordarem, o quesito é anulado e a roleta gira de novo.", 1.14),
("sorteio", None, "O sorteio já foi feito: oito grupos de quatro, e só os dois primeiros de cada grupo seguem vivos. "
 "O Brasil caiu no grupo A, com Japão, Nigéria e Croácia. E a estreia é logo contra o Japão.", 1.12),
("jogo", ("G", "A", 0), "Brasil contra Japão. Primeiro quesito: ouros olímpicos. O Japão tem cento e oitenta e nove, o Brasil, quarenta. "
 "Mais de três vezes: goleada, dois a zero Japão. Segundo: riqueza por pessoa. Cada japonês produz quase trinta e seis mil dólares por ano, mais que o triplo do brasileiro. Quatro a zero! "
 "Último: tamanho. Aí não tem conversa: o Brasil é vinte e duas vezes maior que o Japão. Dois gols, mas não dá: Japão quatro, Brasil dois.", 1.12),
("grupo", "A", "O susto passou. O Brasil fez cinco na Nigéria e quatro na Croácia, e se classificou em segundo. "
 "O Japão ganhou os três jogos. E a Croácia, vice-campeã do mundo de verdade em 2018, aqui saiu com zero ponto.", 1.12),
("grupo", "B", "Grupo B: a bomba. A França atropelou a Argentina, quatro a um, com economia e riqueza por pessoa. "
 "A Argentina ainda empatou com a Coreia do Sul e ficou com quatro pontos, igual aos coreanos, mas perdeu no saldo. Argentina eliminada na fase de grupos!", 1.12),
("grupo", "C", "Grupo C: os Estados Unidos, favoritos disparados, ganharam tudo e fizeram seis a zero em dois jogos. "
 "A Holanda foi junto. E a Jamaica, terra do Usain Bolt, ficou sem nenhum ponto.", 1.12),
("grupo", "D", "Grupo D: a China fez nove pontos. O Canadá passou em segundo, e foi aqui que o VAR trabalhou pela primeira vez: "
 "contra Portugal, a expectativa de vida deu oitenta e dois anos para os dois. Quesito anulado. Portugal e Uruguai, fora.", 1.12),
("grupo", "E", "Grupo E: a Rússia, maior país do mundo, venceu os três. A Espanha ficou com a segunda vaga, e a Austrália, com dois empates, ficou pelo caminho.", 1.12),
("grupo", "F", "Grupo F: zebra do Chile! Com a montanha Ojos del Salado, de quase sete mil metros, e a expectativa de vida, arrancou um empate da Alemanha. "
 "Mas quem passou foram Alemanha e Índia, o país mais populoso do planeta.", 1.12),
("grupo", "G", "Grupo G: a Itália ganhou tudo, com doze gols de saldo. A Suíça, o país mais rico por pessoa da Copa, pegou a segunda vaga.", 1.12),
("grupo", "H", "Grupo H: o grupo da morte. Turquia, Noruega e Reino Unido terminaram com seis pontos cada. "
 "E no saldo de gols, o Reino Unido, com mais de trezentos ouros olímpicos, foi eliminado.", 1.12),
("chave", 0, "Dezesseis sobreviventes. E nas oitavas, o Brasil pega a França. Mas o jogo mais perigoso é outro: o favorito disparado contra o vizinho de cima. "
 "Se inscreve no canal, porque o mata-mata começa agora.", 1.12),
("fase", 0, "Oitavas de final. Perdeu, tá fora.", 1.1),
("jogo", ("M", 0, 0), "Japão contra Coreia do Sul. Ouros olímpicos: Japão. População: Japão, com mais que o dobro. "
 "E tamanho: o Japão é quase quatro vezes maior. Quatro a zero, sem dó.", 1.14),
("jogo", ("M", 0, 1), "E agora, o favorito. Estados Unidos contra Canadá. Tamanho: o Canadá é o segundo maior país do mundo, maior que os Estados Unidos. Gol do Canadá! "
 "Expectativa de vida: o canadense vive três anos a mais. Dois a zero! Montanha mais alta: o Denali, nos Estados Unidos, passa o Monte Logan. Dois a um… e acabou. "
 "O favorito disparado, que ganhava setenta e oito por cento das simulações, está fora!", 1.12),
("jogo", ("M", 0, 2), "Rússia contra Índia. Expectativa de vida: Rússia, por um ano. População: a Índia tem dez vezes mais gente, dois gols. "
 "E riqueza por pessoa: o russo produz seis vezes mais. Rússia três, Índia dois.", 1.14),
("jogo", ("M", 0, 3), "Itália contra Noruega. Tamanho: a Noruega sai na frente. Montanha: o Mont Blanc, de quatro mil e oitocentos metros, empata. "
 "E ouros olímpicos: a Itália tem duzentos e vinte e nove. Itália três a um.", 1.14),
("jogo", ("M", 0, 4), "Brasil contra França. Tamanho: o Brasil é treze vezes maior. Dois a zero! "
 "População: o Brasil tem o triplo de gente. Quatro a zero! A França desconta nos ouros olímpicos, mas é Brasil quatro, França dois. O Brasil tá nas quartas!", 1.12),
("jogo", ("M", 0, 5), "China contra Holanda. Riqueza por pessoa: cada holandês produz cinco vezes mais que um chinês. Dois a zero Holanda! "
 "Expectativa de vida: Holanda de novo. A China faz dois na economia, mas não basta. Outra gigante fora!", 1.12),
("jogo", ("M", 0, 6), "Alemanha contra Espanha. Riqueza por pessoa, população e ouros olímpicos: tudo alemão. Quatro a zero.", 1.14),
("jogo", ("M", 0, 7), "Turquia contra Suíça. Montanha: o Monte Ararat, de cinco mil cento e trinta e sete metros. População: nove vezes mais turcos. "
 "A Suíça faz dois na riqueza por pessoa, mas Turquia três a dois.", 1.14),
("chave", 1, "Oito nas quartas. Dois gigantes já caíram, Estados Unidos e China. E o Brasil… pega a Holanda.", 1.12),
("fase", 1, "Quartas de final.", 1.1),
("jogo", ("M", 1, 0), "Japão contra Canadá, o carrasco do favorito. População: Japão, com quase três vezes mais gente. Ouros olímpicos: Japão de novo. "
 "O Canadá desconta na riqueza por pessoa. Japão dois a um, e semifinal.", 1.13),
("jogo", ("M", 1, 1), "Rússia contra Itália. A roleta para em economia… e o VAR chama: os dois têm dois vírgula cinco seis trilhões de dólares. Empate técnico, anulado! "
 "Ouros olímpicos: Itália. Montanha: o Elbrus empata pra Rússia. E expectativa de vida: o italiano vive dez anos a mais. Itália dois a um!", 1.12),
("jogo", ("M", 1, 2), "Brasil contra Holanda. Ouros olímpicos: a Holanda sai na frente, um a zero. Silêncio. "
 "Mas aí vem tamanho: o Brasil é duzentas vezes maior. Dois a um! E população: quase doze vezes mais gente. Brasil quatro, Holanda um. Semifinal!", 1.12),
("jogo", ("M", 1, 3), "Alemanha contra Turquia. O VAR anula a população, quase igual. Riqueza por pessoa: Alemanha, dois gols. "
 "A Turquia desconta no tamanho, mas a expectativa de vida fecha: Alemanha três a um.", 1.13),
("chave", 2, "Quatro semifinalistas: Japão, Itália, Brasil e Alemanha. Lembra do sete a um? Pois é. É Brasil e Alemanha na semifinal.", 1.12),
("fase", 2, "Semifinais.", 1.1),
("jogo", ("M", 2, 0), "Japão contra Itália. O VAR anula a expectativa de vida: oitenta e quatro anos para os dois. Economia: Japão, um a zero. "
 "Montanha: o Mont Blanc passa o Monte Fuji, empate. E população: o Japão tem o dobro. Japão na final!", 1.12),
("jogo", ("M", 2, 1), "Agora, Brasil contra Alemanha. População: o Brasil tem duzentos e treze milhões, contra oitenta e três. Um a zero! "
 "Segundo quesito: montanha mais alta. Pico da Neblina, dois mil novecentos e noventa e cinco metros, contra a Zugspitze, dois mil novecentos e sessenta e dois. Por trinta e três metros… gol do Brasil! "
 "A Alemanha desconta na expectativa de vida, mas não dá tempo. Brasil dois, Alemanha um. Vingança!", 1.12),
("fase", 3, "A grande final. Japão contra Brasil. A revanche da estreia, quando o Japão fez quatro a dois.", 1.08),
("jogo", ("M", 3, 0), "Primeiro quesito… ouros olímpicos. Cento e oitenta e nove contra quarenta. Goleada japonesa: dois a zero. "
 "Segundo… tamanho. O Brasil é vinte e duas vezes maior. Dois gols! Dois a dois! Tudo empatado, e falta um quesito. "
 "A roleta gira… montanha mais alta. O mesmo Pico da Neblina que salvou o Brasil na semifinal, contra o Monte Fuji. Dois mil novecentos e noventa e cinco… contra três mil setecentos e setenta e seis. "
 "Gol do Japão. Japão três, Brasil dois.", 1.06),
("campeao", None, "O Japão é campeão da Copa do Mundo dos Países! Venceu o Brasil duas vezes, e não perdeu nenhum jogo. "
 "O Brasil é vice, e por causa de setecentos e oitenta e um metros de montanha.", 1.1),
("fim", None, "E você? Qual país escolheu no começo, e em que fase ele caiu? Comenta aqui embaixo. E se quiser a próxima Copa com outro tema, fala qual nos comentários.", 1.12),
]
