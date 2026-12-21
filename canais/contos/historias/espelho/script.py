"""CONTOS SOMBROSOS — CRENÇA (seg 21/12/2026): 'Se a Sua Vó Cobrir o Espelho na Tempestade… NÃO DESCUBRA'. Crendice: cobrir espelho quando troveja.
História em 3 frases:
1) Você passa as férias na casa da sua avó, que mantém um espelho enorme sempre coberto e avisa: quem encosta no espelho na hora do raio troca de lugar com o reflexo.
2) Você descobre que a avó está "ao contrário" (o olho cego mudou de lado) e, na tempestade, tira o lençol: a avó de verdade está presa lá dentro, e quem mora na casa é o reflexo.
3) Na hora do raio você empurra a falsa no vidro e a avó sai; só que a sua mão também tava no vidro, e de manhã quem está preso no espelho é você.
Falantes: N narrador (Brian) · V avó falsa (Buzunga) · A avó verdadeira (Buzunga) · K o seu reflexo (Aline) · Y você (Aline)."""
BR, BU, AL = "V4EwucLeOdud0GK978gm", "jZ1uFUCh5oVe0vvJzEif", "gPDzY9mO7rESvQGDzE5Y"
VOICE = dict(N=BR, V=BU, A=BU, K=AL, Y=AL)
L = [
 # ---- cold open
 ("c1", "N", "[whispers] Onze da noite. Tempestade. [pause] Tem uma mulher batendo no vidro... por dentro do espelho."),
 ("c2", "N", "[scared whisper] Ela grita, mas não sai som nenhum. [pause] E ela tem o rosto da sua avó."),
 ("c3", "N", "[terrified whisper] Só que a sua avó... tá parada atrás de você."),
 ("c4", "V", "[calm, sinister] Eu falei pra você não tirar o lençol."),
 ("c5", "N", "[slowly] Pra entender o que saiu daquele espelho... a gente precisa voltar três dias."),
 # ---- ato 1: o espelho coberto
 ("a1", "N", "[calm] Férias de dezembro. A sua mãe te deixou na casa da sua avó, no interior. Uma casa antiga, no fim de uma rua de terra. Fazia mais de um ano que você não ia lá."),
 ("a2", "V", "[flat, polite] Entra, meu bem. Tava te esperando."),
 ("a3", "N", "[uneasy] Dona Nair. Cabelo branco preso, xale nos ombros, e um olho cego, todo branco. [pause] Era a sua avó de sempre. Só que ela não te abraçou. E ela sempre abraçava."),
 ("a4", "N", "[mysterious] E no meio da sala tinha uma coisa coberta com um lençol. Mais alta que você. [pause] Um espelho."),
 ("a5", "V", "[serious] Espelho puxa raio. Quando troveja, a gente cobre."),
 ("a6", "N", "[curious] Isso toda avó fala. [pause] Mas não tava trovejando. Tava um sol de rachar. E o espelho continuava coberto."),
 ("a7", "N", "[tense] Você perguntou se podia tirar o lençol. [pause] Ela segurou o seu braço. A mão dela era gelada."),
 ("a8", "V", "[whispers, threatening] Quem encosta no espelho na hora do raio... troca de lugar com o reflexo."),
 ("a9", "N", "[nervous] Você riu. Achou que era história pra assustar criança. [pause] Ela não riu."),
 ("a10", "N", "[whispers] Naquela noite, você levantou pra beber água. A casa toda escura. E quando passou pela sala... ouviu."),
 ("a11", "N", "[terrified whisper] Três batidas. [pause] Vinham de trás do lençol. [pause] De dentro do espelho."),
 # ---- ato 2: o olho do lado errado
 ("b1", "N", "[tense] No dia seguinte, você contou pra ela. Ela tava na mesa, escrevendo a lista da feira, e nem levantou a cabeça."),
 ("b2", "V", "[dismissive, cold] É rato. Casa velha tem rato."),
 ("b3", "N", "[suspicious] Mas você reparou na mão dela. Ela escrevia com a esquerda. [pause] E a sua avó sempre foi destra."),
 ("b3b", "N", "[whispers] E tinha mais. De noite, quando a janela da cozinha virava espelho, ela passava de cabeça baixa. Rápido. Como se tivesse medo de ver alguém ali."),
 ("b4", "N", "[mysterious] No corredor tinha uma foto antiga. A sua avó, sorrindo, com o olho cego bem na luz. [pause] Você olhou uma vez. Olhou de novo. E sentiu um frio na barriga."),
 ("b5", "N", "[scared whisper] Na foto, o olho branco era o outro. [pause] Olho cego não muda de lado."),
 ("b6", "V", "[close, soft, creepy] Tá olhando o quê, meu bem?"),
 ("b7", "N", "[nervous, fast] Ela tava colada em você. Você não ouviu nenhum passo. [pause] Então você perguntou, tentando disfarçar: vó, desde quando esse espelho tá coberto?"),
 ("b8", "V", "[slowly, distant] Faz um ano. Numa noite de tempestade. Eu tava limpando o vidro... quando o raio caiu."),
 ("b9", "N", "[whispers] Limpando o vidro. Com a mão no espelho. Na hora do raio. [pause] Guarda isso."),
 ("b10", "N", "[tense] Três da manhã. Você acordou com a sensação de que tinha alguém no quarto."),
 ("b11", "N", "[terrified whisper] Ela tava na porta. No escuro. Parada. [pause] E pela primeira vez desde que você chegou... ela tava sorrindo."),
 ("b12", "V", "[whispers, delighted] Amanhã vai chover."),
 ("b13", "N", "[scared whisper] Você cobriu a cabeça e fingiu que tava dormindo. [pause] Ela ficou ali até amanhecer. Você sabe, porque não ouviu ela ir embora."),
 # ---- ato 3: a tempestade
 ("d1", "N", "[tense] E choveu. Às quatro da tarde o céu já tava preto. Ela trancou a porta da rua. E amarrou uma corda em volta do lençol."),
 ("d2", "V", "[stern] Hoje ninguém chega perto da sala."),
 ("d3", "N", "[whispers] Onze da noite. Um raio caiu perto, e a luz acabou. A casa inteira no escuro."),
 ("d4", "N", "[scared whisper] E lá na sala... começou de novo. [pause] Só que agora não era batida. Era soco."),
 ("d5", "N", "[tense] Você acendeu uma vela. E foi. Um passo. Outro passo. O chão rangendo debaixo do seu pé."),
 ("d6", "N", "[terrified whisper] O lençol tava se mexendo. Alguma coisa empurrava o pano... pelo lado de dentro. [pause] Uma mão. Outra mão. E um rosto."),
 ("d7", "N", "[breathless] Você soltou a corda. Segurou a ponta do lençol. [pause] E puxou."),
 ("d8", "N", "[relieved, whisper] No espelho... só tinha você. A vela na mão. A cara de medo. O número da sua camiseta, ao contrário, como em todo espelho. [pause] Você soltou o ar."),
 ("d9", "N", "[tense] E aí... veio o raio."),
 ("d10", "N", "[panicked] Uma velha, batendo no vidro com as duas mãos! O mesmo cabelo, o mesmo xale. E o olho branco... do lado certo. Igual à foto."),
 ("d11", "N", "[urgent whisper] Ela soprou no vidro. E escreveu com o dedo. As letras saíram ao contrário, mas dava pra ler. [pause] Me tira daqui."),
 ("d12", "N", "[slowly, realizing] E você entendeu. Um ano atrás. A mão no vidro. O raio. [pause] A sua avó trocou de lugar com o reflexo. Ela ficou presa. E o que saiu... tá morando na casa dela."),
 ("d13", "N", "[terrified whisper] E tá atrás de você."),
 ("d14", "V", "[calm, sinister] Eu falei pra você não tirar o lençol."),
 # ---- clímax
 ("e1", "V", "[low, menacing] Lá dentro é frio, meu bem. É escuro. Não tem som. [pause] Eu não volto pra lá."),
 ("e2", "N", "[tense, fast] Ela pegou o lençol do chão e foi cobrir o espelho. E do outro lado, a sua avó de verdade encostou as duas mãos no vidro. Esperando."),
 ("e2b", "N", "[whispers, emotional] A sua avó olhou pra você, por cima do ombro da outra. E fez que sim com a cabeça. Devagar."),
 ("e3", "N", "[whispers] Você lembrou da regra. Quem encosta no espelho, na hora do raio, troca de lugar. [pause] Então faltava só uma coisa. O raio."),
 ("e4", "N", "[tense] O céu clareou uma vez. Longe. [pause] Clareou de novo. Mais perto. [pause] O próximo... ia cair em cima da casa."),
 ("e5", "N", "[shouting] E você empurrou! Com toda a força! A coisa bateu de cara no vidro, e você segurou ela ali, com as duas mãos!"),
 ("e6", "V", "[screaming in rage] Não! Me solta! Me solta!"),
 # ---- ato 4: de manhã
 ("g1", "N", "[soft, calm] Quando você abriu os olhos, já era de manhã. Sol na janela. Cheiro de café. [pause] E alguém cantarolando na cozinha."),
 ("g2", "N", "[warm, emotional] Era a sua avó. A de verdade. O olho branco do lado certo. Sorrindo igual na foto. [pause] Tinha dado certo."),
 ("g3", "A", "[warm, loving] Meu bem! Vem tomar café, vem!"),
 ("g4", "N", "[calm] E você respondeu: já vou, vó. [pause] [uneasy] Mas ela não olhou pra você."),
 ("g5", "K", "[flat, sweet] Já vou, vó."),
 ("g6", "N", "[terrified whisper] A resposta veio da sala. Com a sua voz. [pause] E não foi você que falou."),
 ("g7", "N", "[scared] Uma pessoa passou, sentou na mesa e pegou o pão. O seu cabelo. A sua roupa. O seu rosto. [pause] E o número da camiseta... ao contrário."),
 ("g8", "N", "[panicked] Você correu pra cozinha. E bateu a mão numa coisa lisa. Gelada. [pause] [whispers] Vidro."),
 ("g9", "N", "[slowly, horrified] Porque na hora do raio, quando você segurou a coisa contra o espelho... as suas mãos também tavam encostadas nele."),
 ("g10", "N", "[terrified whisper] Você bateu. Você gritou. Não saiu som nenhum. [pause] A sua avó não ouviu. Mas o outro você... ouviu."),
 ("g11", "N", "[whispers] Veio andando até o espelho, bem devagar. Olhou dentro do seu olho. Pegou o lençol do chão. [pause] E sorriu."),
 ("g12", "K", "[whispers, sweet, creepy] Espelho puxa raio."),
 ("g13", "V", "[whispers in the dark, amused] Eu avisei, meu bem. [pause] Aqui dentro é frio."),
 # ---- final
 ("r1", "N", "[calm] A crendice é real. Até hoje, muita avó brasileira cobre os espelhos quando começa a trovejar, com medo de o espelho puxar raio. A ciência já disse que é mito: espelho não atrai raio nenhum. [pause] [whispers] Mas vai dizer isso pra sua avó."),
 ("h1", "N", "[whispers] E na sua casa? Alguém cobre o espelho quando troveja? Comenta aí."),
]
if __name__ == "__main__":
    import re
    print(sum(len(t) for _, _, t in L), "chars;", sum(len(re.sub(r"\[[^\]]*\]", "", t).split()) for _, _, t in L), "palavras")
