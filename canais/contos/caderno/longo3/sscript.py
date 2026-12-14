"""Shorts da Página 3: cada short tem NARRAÇÃO PRÓPRIA (história fechada em 40–60 s), com as cenas do longo.
Batidas: ("v", cena_do_longo, texto novo do narrador) | ("L", fala_do_longo) = reaproveita áudio+imagem do longo | ("E", texto) = fala sobre a cartela final."""
END = "[whispers] Comenta aí. A página completa tá no canal."
SH = {
 1: dict(title="Se a Sua Mãe Te Chamar Pra Subir no Telhado às 3 da Manhã… NÃO SUBA", rule=("REGRA DA VÓ:", "PEDRA NO TELHADO", "DE MADRUGADA: NÃO SOBE"), end="QUAL DELAS É A SUA MÃE?", beats=[
   ("v", "c3", "[whispers] Três da manhã. Toc. [pause] Toc. Tem alguém jogando pedra no seu telhado."),
   ("L", "c3"),
   ("v", "g2", "[tense] É a voz da sua mãe. E alguém encostou uma escada bem embaixo da sua janela."),
   ("L", "g4"),
   ("v", "g5", "[tense] Agora são duas. Uma em cima do telhado. Outra na porta da cozinha, com a lanterna. Qual delas é a sua mãe?"),
   ("L", "GAME2"),
   ("v", "g6", "[intense] A pinta! A sua mãe tem uma pinta no rosto. [shouting] A do telhado não tem!"),
   ("L", "JUMP"), ("E", END)]),
 2: dict(title="Se a Sua Vó Mandar Jogar o Dente no Telhado… NUNCA VAI BUSCAR", rule=("REGRA DA VÓ:", "DENTE DE LEITE", "SE JOGA NO TELHADO"), end="VOCÊ IA BUSCAR O DENTE?", beats=[
   ("v", "a5", "[amused] O seu último dente de leite caiu. Direto no prato do cuscuz."),
   ("v", "a7", "[softly] E a vizinha cantou o versinho que toda vó sabe: mourão, mourão, leva esse dente podre e me dá um são."),
   ("v", "b1", "[softly] Então você jogou o dente bem alto. Por cima das telhas."),
   ("v", "b2", "[whispers] Ele rolou e parou lá em cima. E perto da mangueira... alguém riu."),
   ("L", "b3"),
   ("v", "b7", "[slowly] De manhã, na sua janela: uma pedrinha. Osso de galinha. [pause] E o seu dente. Devolvido."),
   ("v", "f8", "[tense] E a benzedeira avisou: se você subir no telhado pra buscar o dente... ele fica com o seu lugar."),
   ("E", END)]),
 3: dict(title="Se o Celular da Sua Vó Que Morreu Mandar Foto às 3 da Manhã… NÃO ABRA", rule=("O CELULAR DA VÓ", "QUE MORREU", "SUMIU DA GAVETA"), end="VOCÊ OUVIRIA O ÁUDIO?", beats=[
   ("v", "d1", "[tense] Três da manhã. O seu celular apita. Grupo da família."),
   ("v", "d2", "[terrified whisper] É o número da sua vó. Que morreu. E o celular dela tinha sumido da gaveta."),
   ("v", "d3", "[scared] É uma foto sua, no quintal. Tirada lá de cima da mangueira."),
   ("v", "d4", "[whispers] Aí chega um áudio."),
   ("L", "d5"), ("L", "d6"),
   ("v", "d8", "[fast, scared] Você liga pra sua mãe. Ela atende por vídeo. Do hospital. A vinte e oito quilômetros dali."),
   ("v", "b5", "[whispers] E aí as pedras começam. Toc. Toc. Em cima do seu quarto."),
   ("E", END)]),
 4: dict(title="Se a Sua Mãe Bater na Sua Janela de Madrugada… OLHA SE ELA PISCA", rule=("SE A SUA MÃE BATER", "NA JANELA DE MADRUGADA:", "OLHA OS OLHOS"), end="VOCÊ ABRIRIA A JANELA?", beats=[
   ("v", "d9", "[whispers] Três da manhã. Batem na sua janela. De leve."),
   ("L", "d10"),
   ("v", "d8", "[tense] Só que a sua mãe tá na videochamada com você. No plantão do hospital."),
   ("v", "d11", "[tense] Uma no celular. Outra na janela. Qual delas é a sua mãe?"),
   ("L", "GAME1"),
   ("v", "e1", "[intense] Olha os olhos. A do celular pisca. [pause] A da janela não pisca. Nunca."),
   ("v", "e2", "[whispers] E aí ela riu. Com a boca da sua mãe. Mas a risada era de criança."),
   ("L", "e3"), ("E", END)]),
 5: dict(title="Se Aparecerem Dois de Você no Corredor às 3 da Manhã… OLHA O DENTE", rule=("SE APARECEREM", "DOIS DE VOCÊ:", "OLHA O DENTE"), end="QUAL DOS DOIS É VOCÊ?", beats=[
   ("v", "g12", "[tense] Três da manhã. A sua mãe acende a lanterna no corredor... e tem dois de você. Mesmo óculos. Mesmo moletom."),
   ("L", "g11"),
   ("L", "GAME3"),
   ("v", "g13", "[intense] O dente! Você perdeu o canino ontem. [shouting] O da esquerda tá com a boca cheia!"),
   ("L", "g15"),
   ("v", "g16", "[slowly] A cópia foi encolhendo... e virou um menininho sujo de terra. Chorando."),
   ("L", "g17"), ("E", END)]),
 6: dict(title="Se o Seu Dente de Leite Nascer de Novo… VOCÊ NUNCA MAIS CRESCE", rule=("ROMÃOZINHO:", "O MENINO QUE", "NUNCA CRESCE"), end="SUA VÓ FALAVA DELE?", beats=[
   ("v", "f2", "[mysterious] O Romãozinho é um menino que nunca cresce. Lenda do Centro-Oeste."),
   ("v", "f3", "[slow] A mãe mandou ele levar o almoço do pai. Ele comeu o frango todo... e levou só os ossos."),
   ("v", "f4", "[whispers] E mentiu. Disse que quem comeu foi a mãe."),
   ("v", "f6", "[grave] A mãe amaldiçoou o filho: você nunca vai crescer. Nunca vai morrer."),
   ("v", "h4", "[mysterious] Agora ele pega o dente que as crianças jogam no telhado. E uma semana depois de você encontrar ele... você sorri pro espelho."),
   ("v", "h5", "[whispers] O buraco do dente sumiu. Nasceu outro. Um dente de leite."),
   ("v", "h6", "[terrified whisper] E desde aquela noite... você não cresceu nem um centímetro."),
   ("E", END)]),
}
