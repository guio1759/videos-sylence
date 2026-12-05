# Roteiro do "100 ANIMAIS ENTRAM, SÓ 1 SAI" 3D (semente 153 do sim.py)
# (tipo, params, fala). Tipos: abre, escolha, entrada, titulo, pancadaria, duelo, rapidos, trio, placar20, campeao, fim
S = [
 ("abre", {}, "Cem animais entram nesta arena. Só um sai vivo. O rei da selva cai antes do que você imagina... e esse bichinho aqui vai te deixar de boca aberta."),
 ("escolha", {}, "Antes de começar, escolhe o seu. São vinte opções. Pausa o vídeo, escolhe um, e guarda o nome. No final, me conta até onde ele chegou."),
 ("entrada", {}, "Os cem entram. Leão, elefante, gorila, crocodilo... e até uma barata. Quem decide cada briga são os dados reais: peso, força e velocidade. Mas aqui dentro, sempre tem zebra."),

 # ---------- RODADA 1 ----------
 ("titulo", {"r": 1}, "Rodada um: pancadaria geral. Todo mundo contra todo mundo. Metade sai daqui."),
 ("pancadaria", {"r": 1, "parte": 0}, "E começa o caos! Cem animais brigando ao mesmo tempo."),
 ("duelo", {"r": 1, "a": "leao", "b": "urso_polar"}, "Primeiro duelo de gigantes: leão contra urso-polar. O urso tem quase três vezes o peso. Pelos números, o leão tem quarenta por cento de chance... e ele vai pra cima!"),
 ("duelo", {"r": 1, "a": "macaco", "b": "sucuri"}, "Macaco contra sucuri. A cobra tem setenta por cento de chance de esmagar ele. Mas o macaco é rápido... escapou do abraço e saiu por cima! Primeira zebra!"),
 ("duelo", {"r": 1, "a": "barata", "b": "leopardo"}, "E olha isso: barata contra leopardo. Vinte e cinco por cento de chance. O leopardo tenta pegar, erra, tenta de novo... e a barata sobrevive. Ninguém pega essa barata."),
 ("rapidos", {"r": 1, "ks": [["elefante", "rato"], ["tigre", "hiena"], ["guepardo", "humano"], ["onca", "zebra"]]},
  "Elefante passa pelo rato, mesmo com medo. O tigre derruba a hiena. O guepardo deixa o ser humano pra trás. E a onça vence a zebra no detalhe."),
 ("pancadaria", {"r": 1, "parte": 1}, "E a pancadaria continua. Capivara, girafa, gorila, hipopótamo... quem é grande vai abrindo caminho."),
 ("placar20", {"r": 1}, "Fim da rodada um. Cinquenta sobreviventes. Dos vinte que você podia escolher, dezesseis ainda estão vivos. A capivara, o urso-polar, a hiena e a sucuri já eram. O seu ainda tá aí?"),

 # ---------- RODADA 2 ----------
 ("titulo", {"r": 2}, "Rodada dois: duelos. Cinquenta animais, vinte e cinco lutas. Agora é um contra um."),
 ("duelo", {"r": 2, "a": "guepardo", "b": "panda"}, "Guepardo, o mais rápido da terra, contra o panda. Cinquenta e dois por cento pro guepardo. Ele dá a volta, ataca... mas o panda pesa o dobro e não sai do lugar. O guepardo tá fora!"),
 ("duelo", {"r": 2, "a": "bufalo", "b": "hipopotamo"}, "Búfalo contra hipopótamo. O hipopótamo tem mais de uma tonelada e meia e sessenta e cinco por cento de chance. O búfalo baixa a cabeça... e acerta em cheio! O hipopótamo está fora!"),
 ("duelo", {"r": 2, "a": "barata", "b": "escorpiao"}, "E a barata de novo! Agora contra um escorpião, com veneno e tudo. Ela corre em círculos, o escorpião se enrola na própria cauda... e passa a barata!"),
 ("rapidos", {"r": 2, "ks": [["texugo", "avestruz"], ["urso_pardo", "girafa"], ["gorila", "camelo"], ["leao", "veado"]]},
  "O texugo-do-mel, o mais corajoso do mundo, toma um chute da avestruz e cai. O urso-pardo derruba a girafa. O gorila vence o camelo. E o leão passa fácil pelo veado."),
 ("placar20", {"r": 2}, "Vinte e cinco sobreviventes. Dos vinte, sobraram doze. Caíram o guepardo, o hipopótamo, a girafa e o texugo. E a barata... continua viva."),

 # ---------- RODADA 3 ----------
 ("titulo", {"r": 3}, "Rodada três. Vinte e cinco animais. Onze duelos e um trio, onde só um sai."),
 ("duelo", {"r": 3, "a": "leao", "b": "puma"}, "E aqui cai o rei. Leão contra puma. Setenta e quatro por cento pro leão. Ele ruge, avança... e o puma pula no pescoço. O rei da selva está eliminado!"),
 ("duelo", {"r": 3, "a": "macaco", "b": "alce"}, "O macaco chegou longe, mas o alce tem seiscentos quilos e uma galhada enorme. Fim da linha pro macaco."),
 ("duelo", {"r": 3, "a": "barata", "b": "touro"}, "Barata contra touro. Novecentos quilos contra um grama. O touro bufa, pisa, pisa de novo... e não acerta! O touro tropeça e a barata segue viva! Isso não é possível!"),
 ("trio", {"r": 3, "ks": ["avestruz", "tigre", "panda"]}, "O trio: avestruz, tigre e panda. O panda derruba a avestruz... mas o tigre estava esperando. Sai o tigre!"),
 ("rapidos", {"r": 3, "ks": [["bufalo", "lobo"], ["crocodilo", "lontra"], ["elefante", "elefante_marinho"], ["onca", "lhama"]]},
  "O búfalo atropela o lobo. O crocodilo engole a ariranha. Elefante contra elefante-marinho: dá elefante. E a onça vence a lhama."),
 ("placar20", {"r": 3}, "Doze sobreviventes. Dos vinte, nove vivos. E entre eles... uma barata."),

 # ---------- RODADA 4 ----------
 ("titulo", {"r": 4}, "Rodada quatro. Doze animais. Só seis passam. Agora só sobrou gente grande... e a barata."),
 ("duelo", {"r": 4, "a": "tigre", "b": "rinoceronte"}, "Tigre contra rinoceronte. Duas toneladas e trezentos quilos. Só dezenove por cento de chance pro tigre. O rinoceronte vem com o chifre... o tigre desvia, sobe nas costas... e derruba o rinoceronte! Que zebra!"),
 ("duelo", {"r": 4, "a": "urso_pardo", "b": "crocodilo"}, "Urso-pardo contra crocodilo, a mordida mais forte do planeta. Setenta por cento pro crocodilo. Mas o urso dá o abraço e não solta... o crocodilo está fora!"),
 ("duelo", {"r": 4, "a": "barata", "b": "alce"}, "E ela de novo. A barata contra o alce. O alce abaixa a galhada... e a barata entra por baixo, sobe pela perna, e o alce sai correndo! A barata está no top seis!"),
 ("rapidos", {"r": 4, "ks": [["bufalo", "gorila"], ["puma", "onca"], ["elefante", "rinoceronte_n"]]},
  "O búfalo vence o gorila. O puma, que derrubou o leão, derruba a onça também. E o elefante passa pelo rinoceronte-negro."),
 ("placar20", {"r": 4}, "Top seis: tigre, búfalo, urso-pardo, elefante, puma... e a barata. Dos vinte, cinco ainda vivos."),

 # ---------- RODADA 5 ----------
 ("titulo", {"r": 5}, "Rodada cinco. Seis animais. Três lutas. Só três chegam na final."),
 ("duelo", {"r": 5, "a": "barata", "b": "urso_pardo"}, "Urso-pardo contra a barata. A barata tem vinte e cinco por cento, como sempre. Ela corre, se esconde... mas o urso bate a pata no chão. A lenda caiu. Obrigado, barata. Top seis de cem."),
 ("duelo", {"r": 5, "a": "elefante", "b": "bufalo"}, "Elefante contra búfalo. Seis toneladas contra setecentos quilos. Oitenta e três por cento pro elefante. O búfalo corre... baixa os chifres... e acerta a perna do elefante! O elefante cai! Que zebra!"),
 ("duelo", {"r": 5, "a": "tigre", "b": "puma"}, "Tigre contra puma, o carrasco do leão. Felino contra felino. O tigre é três vezes maior... e vinga o leão. Tigre na final!"),
 ("placar20", {"r": 5}, "A final: tigre, búfalo e urso-pardo. Três dos vinte. Se você escolheu um desses, segura o coração."),

 # ---------- FINAL ----------
 ("titulo", {"r": 6}, "A final. Três animais. Todos contra todos. Só um sai."),
 ("trio", {"r": 6, "ks": ["tigre", "bufalo", "urso_pardo"], "final": True},
  "O urso se levanta nas duas patas. O búfalo raspa o chão. O tigre circula... O urso vai no tigre, e o tigre desvia! Urso-pardo eliminado! Agora é tigre contra búfalo. O búfalo vem com tudo... o tigre pula... e acaba!"),
 ("campeao", {"k": "tigre"}, "Cem animais entraram. Só um saiu. O campeão é o tigre!"),
 ("fim", {}, "E agora me conta: qual você escolheu, e em que rodada ele caiu? Se foi a barata, você tava certo desde o começo. Comenta aqui embaixo."),
]
