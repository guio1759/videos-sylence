# QUI 31/12 19:30 — NESSE MUNDO #6 "a segunda luz" (boneco v3). FICÇÃO: personagens e o Vagalume FC são inventados; clubes reais só pelo escudo.
# Regra física: cada torcedor é uma lâmpada no estádio do seu time; só apaga se trocar de time. Na virada, estádio sem luz some do mapa.
# Ganchos: (1) a regra + estádio escuro que acende lâmpada por lâmpada no frame 0 [escolhido: regra concreta em 1 frase, objeto físico]; (2) "Esse time só tem dois torcedores, e um deles ninguém conhece" (ótimo mistério, mas falta a regra); (3) "À meia-noite, esse estádio vai sumir do mapa" (urgência sem explicar o porquê).
# (frase, rate, pausa depois) — voz Google Sadaltager: Speko só no sábado (prompt da tarefa).
MUNDO = [
 ("Nesse mundo, cada torcedor é uma lâmpada acesa no estádio do seu time. E ela só apaga se ele trocar de time.", 1.05, .3),
 ("O Maracanã brilha tanto, que o vizinho dorme de óculos escuro.", 1.08, .2),
 ("Em Itaquera é dia vinte e quatro horas. Só a conta de luz que ninguém pagou ainda.", 1.08, .2),
 ("E no Palmeiras, depois da quarta Libertadores, faltou poste!", 1.1, .3),
 ("Só que tem uma segunda regra. Na virada do ano, à meia-noite, o estádio que não tiver nenhuma luz acesa... some do mapa.", 1.0, .45),
 ("A Lia tem nove anos, e torce pro Vagalume Futebol Clube. O time que o avô dela fundou.", 1.03, .25),
 ("O Vagalume nunca ganhou um campeonato. E a cidade foi trocando de time. As luzes foram apagando, uma por uma.", 1.0, .35),
 ("No dia trinta e um de dezembro, só sobravam duas. A da Lia... e uma outra, lá no alto, que ninguém sabia de quem era.", .98, .45),
 ("Na rua, todo mundo ria dela. E, faltando dez minutos pra meia-noite, a Lia cansou. Ela ia trocar de time.", 1.0, .3),
 ("Afinal, ainda ia sobrar uma luz. O Vagalume não ia sumir.", 1.0, .3),
 ("Mas antes, ela quis pedir desculpa pro outro torcedor.", .96, .4),
 ("Ela subiu a arquibancada vazia, degrau por degrau, até a última lâmpada.", .97, .35),
 ("Toda lâmpada tem o nome do dono. E naquela, tava escrito...", .94, .7),
 ("Vô Tonho.", .88, .9),
 ("O avô da Lia tinha morrido fazia dois anos.", .92, .6),
 ("E a luz dele continuava acesa.", .92, .6),
 ("Porque a lâmpada só apaga quando você troca de time. E morrer... não é trocar de time.", .92, .8),
 ("Deu meia-noite. E o estádio continuou lá, com duas luzes, uma do lado da outra.", .96, .5),
 ("Até que, no portão, acendeu a terceira.", .94, .5),
 ("Era a mãe da Lia.", .9, .3),
]
NOMES=[m[0] for m in MUNDO]
NUM=[("vinte e quatro horas","24 horas"),("trinta e um de","31 de")]
