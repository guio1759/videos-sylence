from dados import Q, FASES
# cenas: (tipo, payload, fala, rate)
S = []
S.append(("intro", 0, "Baleia, Rússia, Burj Khalifa... você acha que sabe qual é o maior? Então prova! São trinta e três perguntas, e a última fase foi feita pra derrubar até quem se acha gênio.", 1.15))
S.append(("regras", 0, "Chama um amigo. Cada um anota a resposta antes do tempo acabar. Acertou, ganha um ponto. Quem fizer mais pontos, ganha. Valendo!", 1.15))
GAN = {1: "Fase um: fácil. Se errar aqui, nem conta pro seu amigo.",
       2: "Fase dois: médio. Aqui começa a separar quem chuta de quem sabe.",
       3: "Fase três: só gênio acerta. Tem pegadinha em quase todas. Confere o placar antes de continuar!",
       4: "Rodada bônus! Cada acerto agora vale dois pontos. Dá pra virar o jogo!"}
MEIO = {1: "Metade da fase um. Se tá empatado até aqui, é agora que alguém escorrega.",
        2: "Se você ainda não errou nenhuma, a próxima é com você.",
        3: "Faltam cinco da fase três. Quem tá perdendo ainda pode virar."}
fase = 0; nf = 0
for i, q in enumerate(Q):
    if q[0] != fase:
        fase = q[0]; nf = 0; S.append(("fase", fase, GAN[fase], 1.12))
    nf += 1
    if nf == 6 and fase in MEIO: S.append(("meio", i, MEIO[fase], 1.15))
    S.append(("perg", i, q[4], 1.15))
    S.append(("rev", i, q[5], 1.15))
S.append(("fim", 0, "Fim de jogo! Soma os pontos: o máximo era trinta e seis. Quantos você fez? Comenta o placar, tipo: eu vinte e oito, meu amigo vinte. E se inscreve, que todo sábado tem quiz novo no Rankeado BR!", 1.12))
