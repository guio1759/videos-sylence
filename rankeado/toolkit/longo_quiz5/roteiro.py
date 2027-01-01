from dados import P, NQ, MAXP
S = []  # (tipo, dado, fala, ritmo)
S.append(("gancho", 0, "Quem veio primeiro: o ovo, ou a galinha? A ciência tem uma resposta.", 1.12))
S.append(("gancho", 1, "Mas e o tubarão, ou a árvore?", 1.14))
S.append(("gancho", 2, "O fax, ou o telefone?", 1.14))
S.append(("gancho", 3, "O Santos, ou a batida do Titanic? Essa foi no mesmo dia!", 1.14))
S.append(("ola", 0, "Eu sou o Ovo. Essa aí é a Galinha. A gente briga por isso há séculos... e hoje essa briga acaba.", 1.10))
S.append(("regras", 0, "Chama alguém pra jogar. Um é time Ovo, o outro é time Galinha. São vinte e nove duelos, e você só diz qual veio primeiro. Acertou, um ponto. No bônus, dois. Quem perder, paga o lanche. Menos omelete, por favor.", 1.14))
FASE = {1: "Primeira fase: aquecimento. Valendo!",
        2: "Segunda fase! Agora esquentou. Fala o placar em voz alta: quem tá na frente?",
        3: "Fase três: só gênio. Quanto tá o placar? Daqui pra frente, desconfia da resposta óbvia.",
        4: "Bônus! Cada acerto vale dois pontos. Dá pra virar o jogo! Começando por uma diferente."}
MEIO = {13: "Duelo relâmpago! Três perguntas, três segundos cada. Não pensa, responde!",
        23: "Atenção! Nos próximos três duelos, as duas coisas aconteceram no mesmo ano.",
        27: "Lembra do navio? Catorze de abril de mil novecentos e doze. Agora, é no mesmo dia.",
        28: "Chegou a hora, Galinha."}
f = 0
for i, p in enumerate(P):
    if p["fase"] != f: f = p["fase"]; S.append(("fase", f, FASE[f], 1.13))
    if i in MEIO: S.append(("meio", i, MEIO[i], 1.12))
    S.append(("q", i, p["fala"], 1.10)); S.append(("r", i, p["resp"], 1.15))
S.append(("treta", 0, "Tá, eu prometi que a briga acabava. Mas e o primeiro ovo de galinha? Aí, nem os cientistas encerraram a discussão!", 1.10))
S.append(("fim", 0, "Eram trinta e dois pontos. Quantos você fez? Comenta o placar, e se você é time Ovo ou time Galinha. Sábado que vem tem mais jogo. Tchau!", 1.12))
if __name__ == "__main__":
    for i, s in enumerate(S): print(i, s[0], s[1], "|", s[2])
    print(sum(len(s[2]) for s in S))
