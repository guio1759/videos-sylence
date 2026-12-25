from dados import P, FASES, MAXP, NQ
# cenas: (tipo, payload, fala, rate)
S = []
S.append(("intro", "mara", "O Maracanã é o maior estádio do mundo?", 1.12))
S.append(("intro", "muralha", "Dá pra ver a Muralha da China lá da Lua?", 1.12))
S.append(("intro", "ilu_placar", "E um jogo de futebol que terminou cento e quarenta e nove a zero... existiu mesmo?", 1.12))
S.append(("titulo", 0, "Trinta afirmações sobre recordes do mundo. Algumas são verdade. Outras são mentira. E no final, só gênio acerta.", 1.12))
S.append(("regras", 0, "Chama um amigo e pega papel. Eu leio a afirmação, e vocês têm cinco segundos pra anotar: verdade ou mentira. Acertou, um ponto. Na rodada bônus, vale dois. Todos os dados são reais, e as fontes estão na descrição. Valendo!", 1.15))
GAN = {1: "Fase um: fácil. Se errar aqui, seu amigo vai te zoar.",
       2: "Fase dois: médio. Agora começa a ficar difícil.",
       3: "Fase três: só gênio acerta. Aqui até professor erra.",
       4: "Rodada bônus! Cada acerto agora vale dois pontos. Dá pra virar o jogo!"}
MEIO = {5: "Metade da fase um. Quem tá na frente? Cuidado: a próxima parece fácil, mas muita gente erra.",
        14: "Metade da fase dois. Fala o placar pro seu amigo. Agora vem um recorde de frio.",
        23: "Lembra da Rússia, o maior país do mundo? Ela voltou. E dessa vez é pegadinha... ou não."}
fase = 0
for i, p in enumerate(P):
    if p[0] != fase:
        fase = p[0]; S.append(("fase", fase, GAN[fase], 1.12))
    if i in MEIO: S.append(("meio", i, MEIO[i], 1.15))
    num = "Última afirmação!" if i == NQ - 1 else f"Afirmação {i + 1}."
    S.append(("q", i, f"{num} {p[4]} Verdade ou mentira?", 1.15))
    S.append(("r", i, p[8], 1.15))
S.append(("fim", 0, "Fim de jogo! O máximo era trinta e três pontos. Quantos você fez? Comenta o placar, tipo: eu vinte e oito, meu amigo vinte. E qual dessas te enganou? Se inscreve, que todo sábado tem quiz novo no Rankeado BR!", 1.12))
if __name__ == "__main__":
    for s in S: print(s[0], s[1], "|", s[2])
    print(len(S), MAXP, NQ, sum(len(s[2]) for s in S), "chars")
