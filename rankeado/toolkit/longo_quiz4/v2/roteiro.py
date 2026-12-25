from dados import P, NQ, MAXP
S = []  # (tipo, dado, fala, ritmo)
S.append(("gancho", 0, "Só uma dessas três frases é verdade.", 1.14))
S.append(("gancho", 1, "O Maracanã é o maior estádio do mundo.", 1.14))
S.append(("gancho", 2, "Da Lua, dá pra ver a Muralha da China.", 1.14))
S.append(("gancho", 3, "E um jogo de futebol já terminou cento e quarenta e nove a zero. Qual delas? Você vai descobrir jogando.", 1.14))
S.append(("ola", 0, "Eu sou o Lorota. E quando a frase é mentira... olha o que acontece com o meu nariz!", 1.12))
S.append(("regras", 0, "Chama alguém pra jogar com você. São trinta frases: verdade, ou lorota? Acertou, um ponto. No bônus, vale dois. Quem perder, lava a louça. Bora!", 1.16))
FASE = {1: "Primeira fase: aquecimento.",
        2: "Segunda fase! Agora esquentou. Fala o placar em voz alta: quem tá na frente?",
        3: "Fase três: só gênio. E cuidado comigo, porque eu também sei mentir.",
        4: "Chegou o bônus! Cada acerto vale dois pontos. Quem tá perdendo ainda pode virar!"}
MEIO = {"girafa": "Rodada relâmpago! Três frases, três segundos cada. Não pensa, responde!",
        "polo": "Pausa! Metade do jogo. Lembra das três frases do começo? Uma já caiu. Faltam duas."}
f = 0
for i, p in enumerate(P):
    if p["fase"] != f: f = p["fase"]; S.append(("fase", f, FASE[f], 1.13))
    if p["k"] in MEIO: S.append(("meio", p["k"], MEIO[p["k"]], 1.15))
    if p["pre"]: S.append(("dica", i, p["pre"], 1.08))
    S.append(("q", i, ("Última frase! " if i == NQ - 1 else "") + p["fala"], 1.13)); S.append(("r", i, p["falar"], 1.15))
S.append(("fim", 0, "Acabou! Eram trinta e três pontos. Quantos você fez? Escreve o placar aqui embaixo, e conta qual lorota te pegou. Sábado que vem tem mais. Tchau, e cuidado com as lorotas!", 1.13))
if __name__ == "__main__":
    for i, s in enumerate(S): print(i, s[0], s[1], "|", s[2])
    print(sum(len(s[2]) for s in S))
