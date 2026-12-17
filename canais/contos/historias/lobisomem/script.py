"""CONTOS SOMBROSOS — LENDA (qui 17/12/2026): 'Se o Seu Tio Bater na Porta na Lua Cheia… NÃO ABRA'. Lenda: LOBISOMEM (sétimo filho homem).
História em 3 frases:
1) Você passa as férias no sítio do tio Zé e o vizinho, Seu Tonho, avisa: o seu tio é o sétimo filho homem, na sexta de lua cheia não abra a porta pra ninguém, nem pra ele.
2) Na sexta o tio sai com a espingarda; às 3 da manhã uma coisa imita a voz dele na porta, você não abre e, quando uma mão peluda entra pela janela, você corta a mão com o facão.
3) De manhã o tio volta com as mãos sem nenhum arranhão — e quem aparece no portão com a mão enfaixada é o Seu Tonho, que no começo contou que era o caçula de sete homens.
Falantes (todos Brian, diferenciados no vox.py): N narrador, T tio Zé, O Seu Tonho, L o bicho imitando o tio."""
VOICE = {k: "V4EwucLeOdud0GK978gm" for k in "NTOL"}
L = [
 # cold open
 ("c1", "N", "[whispers] Três da manhã. Lua cheia. [pause] Alguma coisa tá arranhando a porta da cozinha."),
 ("c2", "N", "[tense] Unha comprida, descendo devagar pela madeira. [pause] E aí... uma voz."),
 ("c3", "L", "[muffled, pleading] Abre, menino. Sou eu, o tio Zé. Abre essa porta."),
 ("c4", "N", "[scared whisper] É a voz do seu tio. Igualzinha. Mas no vão debaixo da porta, na luz da lua... você vê os pés dele."),
 ("c5", "N", "[terrified whisper] E não são pés. [pause] São patas."),
 ("c6", "N", "[slowly] Pra entender como você foi parar ali... a gente precisa voltar uma semana."),
 # ato 1 — o sétimo filho
 ("a1", "N", "[calm] Férias de dezembro. Seus pais te mandaram passar um mês no sítio do tio Zé, no interior de Minas. Sem sinal de celular. Só mato, galinha e céu estrelado."),
 ("a2", "N", "[warm] O tio Zé é grandão, de bigode, quieto. Acorda às quatro, tira leite e quase não fala."),
 ("a3", "T", "[gruff, kind] Aqui é tudo seu, menino. Só não anda no mato de noite."),
 ("a3b", "N", "[softly] De noite, na varanda, ele contou uma coisa. Só uma."),
 ("a3c", "T", "[low] Quando eu era menino, um bicho matou todas as galinhas do meu pai. Numa noite de lua cheia. Nunca acharam o bicho."),
 ("a4", "N", "[mysterious] No segundo dia, o vizinho apareceu na cerca. Seu Tonho. Magrinho, chapéu de palha, sorriso bom. Trouxe um queijo... e uma pergunta."),
 ("a5", "O", "[old man, friendly] Você é o sobrinho do Zé, né? [pause] Já te contaram o que falam do seu tio por aqui?"),
 ("a6", "N", "[whispers] O tio Zé é o sétimo filho homem. Sete meninos seguidos. Nenhuma menina no meio."),
 ("a7", "O", "[slowly, ominous] E o irmão mais velho não quis ser padrinho dele. Sabe o que acontece com o sétimo filho que o irmão mais velho não batizou? [pause] Vira lobisomem."),
 ("a8", "N", "[uneasy] Você riu. O Seu Tonho, não."),
 ("a9", "O", "[serious] Eu sei do que tô falando. Eu também sou o caçula de sete homens. Só que o meu irmão me batizou. [whispers] Eu tive sorte."),
 ("a10", "O", "[whispers, urgent] Sexta agora é lua cheia. Tranca tudo. E não abre a porta pra ninguém. [pause] Nem pro seu tio."),
 ("a11", "N", "[mysterious] E tem uma coisa que todo mundo no interior sabe. Se você machucar um lobisomem... no dia seguinte, a ferida aparece no corpo do homem."),
 ("b1", "N", "[tense] Naquela noite, os cachorros da região uivaram até de manhã."),
 ("b2", "N", "[scared] E quando o sol nasceu, o galinheiro do tio Zé tava destruído. Pena pra todo lado. E na terra molhada... pegadas. Enormes. Com unha."),
 ("b3", "T", "[nervous, gruff] Foi cachorro do mato. Não mexe nisso."),
 ("b4", "N", "[suspicious] Mas a camisa do tio Zé tava rasgada. E o braço dele, todo arranhado."),
 # ato 2 — a lua cheia
 ("d1", "N", "[tense] Daí pra frente, você começou a reparar no seu tio. Ele comia carne quase crua. E toda noite saía sozinho, com a lanterna, pro lado do canavial."),
 ("d2", "N", "[whispers] Uma noite, você foi atrás. Ele parou na beira da cana... e ficou olhando a lua. Muito tempo."),
 ("d3", "N", "[scared] Aí ele virou a cabeça. Devagar. Pro lugar onde você tava escondido."),
 ("d4", "T", "[low, flat] Vai pra casa, menino."),
 ("d5", "N", "[terrified whisper] E quando você olhou pro canavial... tinha dois olhos amarelos no escuro. Altos demais pra ser cachorro."),
 ("d6", "N", "[tense] Na quinta, no fim da tarde, o Seu Tonho apareceu de novo na cerca. Mas dessa vez ele não trouxe queijo."),
 ("d7", "O", "[low, sniffing] Seu tio tá estranho, né? [pause] Amanhã é lua cheia. Não esquece o que eu te falei."),
 ("d8", "N", "[uneasy] E antes de ir embora, ele cheirou o ar. Fundo. Igual cachorro."),
 ("e1", "N", "[tense] Sexta-feira. A lua nasceu grande, laranja, atrás da serra."),
 ("e2", "N", "[nervous] O tio Zé pegou a espingarda velha, encheu o bolso de cartucho... e trancou você dentro de casa. Por fora."),
 ("e3", "T", "[serious, urgent] Escuta bem. Eu só volto quando o galo cantar. Não abre essa porta pra ninguém. Nem se for eu."),
 ("e4", "N", "[whispers] Nem se for eu. [pause] A mesma coisa que o Seu Tonho disse."),
 ("e5", "N", "[tense] Meia-noite. Os cachorros pararam de latir. Todos ao mesmo tempo."),
 ("e6", "N", "[scared whisper] Uma da manhã. Um uivo, longe. [pause] Duas da manhã. Outro uivo. Perto. Muito perto."),
 ("e7", "N", "[terrified whisper] Três da manhã. Alguma coisa subiu na varanda. A madeira gemeu com o peso. E começou a arranhar a porta da cozinha."),
 ("e8", "L", "[muffled, pleading] Abre, menino. Sou eu, o tio Zé. Tô machucado. Abre."),
 ("e9", "N", "[tense] Era a voz dele. Mas o tio tinha dito: só volto quando o galo cantar. [pause] E o galo não tinha cantado."),
 ("e10", "N", "[terrified] Você não abriu. [pause] E a voz mudou."),
 ("e10b", "N", "[terrified whisper] Você chegou perto do buraco da fechadura. Devagar. [pause] E do outro lado... um olho amarelo olhou de volta."),
 ("e11", "L", "[growling, distorted] Abre... abre... ABRE!"),
 # ato 3 — a janela
 ("f1", "N", "[panicked] A porta tremeu inteira. Uma, duas, três pancadas. A tranca aguentou."),
 ("f2", "N", "[scared whisper] Aí os passos deram a volta na casa. Devagar. Pro lado do seu quarto."),
 ("f3", "N", "[terrified whisper] A janela do quarto tinha uma tábua solta. E por ela entrou uma mão. Peluda. Com unhas pretas, compridas. Tateando. Procurando você."),
 ("f4", "N", "[panicked, fast] Em cima da cômoda tava o facão de cana do tio. Você pegou, fechou os olhos... e desceu com tudo."),
 ("f5", "N", "[breathless] A mão sumiu. No parapeito, ficou um tufo de pelo cinza. E você passou o resto da noite agarrado no facão. Até o galo cantar."),
 # ato 3 — quem é
 ("g1", "N", "[tense] De manhã, a porta destrancou por fora. Era o tio Zé. Sujo de terra, a espingarda no ombro."),
 ("g2", "N", "[scared] Você gritou pra ele mostrar as mãos. [pause] Ele mostrou. As duas. Sem um arranhão."),
 ("g3", "T", "[tired, gentle] Passei a noite atrás do bicho, menino. Toda lua cheia eu passo. Eu sei que falam que sou eu. Deixa falar."),
 ("g4", "N", "[uneasy] O braço arranhado era da primeira noite. Ele tinha corrido atrás do bicho no galinheiro, de mão vazia. [pause] Então, se não era o tio... quem era?"),
 ("g5", "N", "[tense] Foi aí que alguém bateu palma no portão. Seu Tonho. Com um queijo na mão. [pause] E a outra mão... enfaixada."),
 ("g6", "O", "[friendly, too calm] Bom dia! Cortei no arame farpado. [pause] Passaram bem a noite?"),
 ("g7", "N", "[terrified whisper] Caçula de sete homens. [pause] E na barra da calça dele... um tufo de pelo cinza."),
 ("g8", "O", "[whispers, smiling] Ainda bem que você não abriu, né? [pause] A próxima lua cheia é daqui a vinte e nove dias."),
 ("g9", "N", "[slowly] O tio Zé te mandou de volta pra cidade no mesmo dia. [pause] E até hoje, em noite de lua cheia... você não abre a porta. Pra ninguém."),
 # final
 ("r1", "N", "[calm] A lenda é real. O lobisomem chegou com os portugueses, e no interior ainda se diz que o sétimo filho homem vira lobisomem se o irmão mais velho não for o padrinho. Na Argentina, a crença é tão forte que o presidente vira padrinho do sétimo filho. É lei desde mil novecentos e setenta e quatro."),
 ("h1", "N", "[whispers] E você? Abriria a porta pro seu tio? Comenta aí."),
]
if __name__ == "__main__":
    import re
    print(sum(len(t) for _, _, t in L), "chars;", sum(len(re.sub(r"\[[^\]]*\]", "", t).split()) for _, _, t in L), "palavras")
