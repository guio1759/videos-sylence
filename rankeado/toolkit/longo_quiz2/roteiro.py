from dados import P, FASES, pts, MAXP
# cenas: (tipo, payload, fala, rate)
S = []
S.append(("intro", 0, "Pizza, pirâmide, uma bandeira... você consegue adivinhar o país com só três dicas? Quanto mais cedo você acertar, mais pontos você ganha. E a última fase tem país que quase ninguém acerta.", 1.15))
S.append(("regras", 0, "Chama um amigo e pega papel. Cada país tem três dicas: a comida, o cartão-postal e a bandeira. Acertou na primeira dica, três pontos. Na segunda, dois. Na terceira, um. Valendo!", 1.15))
GAN = {1: "Fase um: fácil. Se errar aqui, nem conta pro seu amigo.",
       2: "Fase dois: médio. Agora a comida já não entrega tão fácil.",
       3: "Fase três: só gênio acerta. Confere o placar antes, porque aqui tudo pode virar.",
       4: "Rodada bônus! Agora os pontos valem dobro: seis, quatro e dois. Dá pra virar o jogo!"}
MEIO = {1: "Metade da fase um. Quem tá na frente?",
        2: "Metade da fase dois. Se você acertou tudo na primeira dica até aqui, você é bom mesmo.",
        3: "Faltam dois da fase três. Esses dois são os mais difíceis até agora."}
N1 = {1: "um", 2: "dois", 3: "três", 4: "quatro", 5: "cinco", 6: "seis"}
fase = 0; nf = 0
for i, p in enumerate(P):
    if p[0] != fase:
        fase = p[0]; nf = 0; S.append(("fase", fase, GAN[fase], 1.12))
    nf += 1
    if nf == 3 and fase in MEIO: S.append(("meio", i, MEIO[fase], 1.15))
    num = "Último país!" if i == len(P) - 1 else f"País {i + 1}."
    S.append(("d1", i, f"{num} Dica um, valendo {N1[pts(fase,1)]}: a comida. {p[3][1]}", 1.15))
    S.append(("d2", i, f"Dica dois, valendo {N1[pts(fase,2)]}: o cartão-postal. {p[4][1]}", 1.15))
    S.append(("d3", i, f"Última dica, valendo {N1[pts(fase,3)]}: a bandeira. {p[5]}", 1.15))
    S.append(("rev", i, p[6], 1.15))
S.append(("fim", 0, "Fim de jogo! O máximo era quarenta e oito pontos. Quantos você fez? Comenta o placar, tipo: eu trinta, meu amigo vinte e dois. E qual país te pegou? Se inscreve, que todo sábado tem quiz novo no Rankeado BR!", 1.12))
