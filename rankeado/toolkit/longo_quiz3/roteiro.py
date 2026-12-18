from dados import P, FASES, pts, MAXP, NQ, caro
# cenas: (tipo, payload, fala, rate)
S = []
S.append(("intro", 0, "Uma torrada. Um iPhone. Um dinossauro. E uma banana colada na parede com fita. Tudo isso foi vendido de verdade, por preços absurdos. Você consegue dizer o que é mais caro? São vinte e nove rodadas, e no final, só gênio acerta.", 1.15))
S.append(("regras", 0, "Chama um amigo e pega papel. Eu mostro uma coisa com o preço, e você diz se a próxima é mais cara ou mais barata. Acertou, um ponto. Na rodada bônus, vale dois. Todos os preços são reais, de leilões famosos, em dólar. Valendo!", 1.15))
GAN = {1: "Fase um: fácil. Se errar aqui, seu amigo vai te zoar.",
       2: "Fase dois: médio. Agora a diferença de preço fica bem menor.",
       3: "Fase três: só gênio acerta. Aqui tem coisa separada por menos de um milhão de dólares.",
       4: "Rodada bônus! Agora cada acerto vale dois pontos. Dá pra virar o jogo!"}
MEIO = {1: (6, "Metade da fase um. Quantas você acertou até aqui? Fala pro seu amigo."),
        2: (14, "Metade da fase dois. Quem tá na frente? Agora vem um documento de mais de setecentos anos."),
        3: (26, "Faltam três da fase três. E agora vem a banana.")}
S.append(("start", 0, f"A gente começa pelo topo: {P[0][3]}, o quadro mais caro da história. {P[0][7]}.", 1.15))
fase = 0
for i in range(1, len(P)):
    p = P[i]
    if p[0] != fase:
        fase = p[0]; S.append(("fase", fase, GAN[fase], 1.12))
    if fase in MEIO and MEIO[fase][0] == i: S.append(("meio", i, MEIO[fase][1], 1.15))
    num = "Última rodada!" if i == len(P) - 1 else f"Rodada {i}."
    S.append(("q", i, f"{num} {p[3]}. Mais caro ou mais barato que {P[i-1][4]}?", 1.15))
    S.append(("r", i, f"{'Mais caro' if caro(i) else 'Mais barato'}! {p[7][0].upper() + p[7][1:]}. {p[10]}", 1.15))
S.append(("fim", 0, f"Fim de jogo! O máximo era trinta e dois pontos. Quantos você fez? Comenta o placar, tipo: eu vinte e cinco, meu amigo dezoito. E qual preço mais te chocou? Se inscreve, que todo sábado tem quiz novo no Rankeado BR!", 1.12))
if __name__ == "__main__":
    for s in S: print(s[0], s[1], "|", s[2])
    print(len(S), MAXP, NQ)
