"""COLARES 2 (refeito 22/12/2026) — UMA linha só: o capitão Hollanda. Cada cena vem por causa da anterior.
1) O capitão Hollanda, que não acredita em disco voador, é mandado a Colares porque o prefeito pediu socorro: uma luz ataca o povo de noite.
2) Ele procura a explicação (ouve morador, médica, vigia a praia) e a cada passo sobra uma pergunta; então pede pra ver de perto, e a luz vem.
3) Quando finalmente tem o que contar, mandam parar; ele cala 20 anos, conta, morre; e o último registro mostra que a luz continuou depois dele.
Falas do capitão e do coronel = o que ele contou na entrevista de 1997."""
L = [
 ("a1","N","[whispers] Pará, novembro de mil novecentos e setenta e sete. Esse homem na praia é o capitão Hollanda, da Força Aérea Brasileira."),
 ("a2","N","[tense] Tem uma luz parada no céu, na frente dele. E ele acabou de pedir uma coisa que ninguém devia pedir: [pause] que ela chegasse mais perto."),
 ("a3","N","[terrified whisper] E a luz... veio."),
 ("b1","N","[calm] Pra você entender como ele foi parar nessa praia, a gente precisa voltar algumas semanas."),
 ("b2","N","[serious] Outubro. Belém. O capitão Hollanda é chamado na sala do coronel. E o coronel faz uma pergunta que ele não esperava."),
 ("b3","O","Capitão... o senhor acredita em disco voador?"),
 ("b4","N","[serious] Não era brincadeira. O prefeito de uma cidade pequena tinha pedido socorro. A cidade se chama Colares. É uma ilha de pescadores, a uns noventa quilômetros dali."),
 ("b5","N","[tense] O prefeito dizia que uma luz tava descendo do céu de noite, e machucando as pessoas. O povo já tinha dado um nome pra ela: chupa-chupa. [pause] A luz vampira."),
 ("b5b","N","[tense] Muita família já tava largando tudo, e indo embora da ilha. E quem ficava, não dormia mais."),
 ("b6","N","[calm] Hollanda não acreditou. Pra ele, aquilo tinha explicação. Podia ser avião, balão, estrela. E a missão dele era essa: ir até lá, achar a explicação, e acabar com o medo."),
 ("b7","C","Eu entrei nessa como advogado do diabo."),
 ("b8","N","[serious] A missão ganhou o nome de Operação Prato."),
 ("c1","N","[calm] Hollanda chega em Colares de barco, com a equipe dele. De dia, parece um lugar tranquilo. [pause] Mas aí anoitece."),
 ("c2","N","[tense] E ele vê que ninguém entra em casa pra dormir. O povo acende fogueira no meio da rua, e fica todo mundo junto, acordado, olhando pro céu."),
 ("c3","N","[serious] Então a primeira coisa que ele faz é ouvir os moradores. Do que é que eles têm tanto medo?"),
 ("c4","N","[mysterious] E de casa em casa, os moradores contam a mesma história. Presta atenção, porque é ela que explica tudo."),
 ("c5","N","[whispers] É madrugada. A luz vem do lado do mar, baixinha, sem fazer barulho. E para bem em cima de uma casa."),
 ("c6","N","[tense] Ela procura uma falha no telhado. Uma telha quebrada. E desce por ali."),
 ("c7","N","[terrified whisper] Lá dentro, tem uma mulher dormindo na rede. O raio sai do buraco da telha, e vem descendo, devagar... até encostar no peito dela."),
 ("c8","N","[scared whisper] Ela acorda. Tenta gritar, e a voz não sai. Tenta levantar, e o corpo não obedece."),
 ("c9","N","[uneasy] Aí a luz apaga, e vai embora. De manhã, a pessoa tem uma queimadura no peito, e mal consegue ficar em pé."),
 ("c9b","N","[whispers] Era por isso que o povo falava em luz vampira. Eles diziam que ela levava o sangue da pessoa. E é por isso que ninguém mais queria dormir sozinho."),
 ("d1","N","[calm] Hollanda anota tudo. Mas pensa: isso pode ser sonho. Pode ser medo. Se tem queimadura de verdade, alguém tem que ter visto."),
 ("d2","N","[serious] Por isso, a equipe vai atrás da única médica da cidade. Ela era recém-formada, e era ela que atendia essas pessoas."),
 ("d3","N","[uneasy] E a médica confirma. As queimaduras existiam. E em algumas, ela tinha visto dois furinhos, um do lado do outro."),
 ("d4","N","[whispers] E ela conta mais uma coisa. Que numa tarde de outubro, ela mesma olhou pro céu... e viu um cilindro de metal, balançando em cima da cidade. Sem barulho nenhum."),
 ("d5","N","[tense] Agora não era só o povo com medo. Era a médica também. E Hollanda decide que só tem um jeito de resolver: ver com os próprios olhos."),
 ("e1","N","[mysterious] A equipe monta as câmeras na praia, e passa a noite vigiando. Uma noite. Duas. Três."),
 ("e2","N","[calm] E no começo, parece que ele tava certo. Uma das fotos que mais impressionou todo mundo... era só o planeta Vênus."),
 ("e3","N","[tense] Só que na madrugada do dia vinte e três de outubro, acontece o que ele não queria. Aparecem luzes que param no ar, viram de repente, e somem. Por duas horas seguidas."),
 ("e3b","N","[serious] Hollanda manda anotar tudo. A hora, a direção, o jeito que ela se mexia. Os homens desenham cada luz, uma por uma."),
 ("e4","N","[whispers] Estrela não faz isso. [pause] E os homens dele começam a acreditar."),
 ("e5","N","[serious] Hollanda, não. Ele diz que luz longe não prova nada. Que só acredita se ela chegar perto."),
 ("f1","N","[mysterious] E é assim que a gente volta praquela noite de novembro. A praia se chama Baía do Sol. A luz é azul, forte que nem solda elétrica."),
 ("f2","N","[whispers] Os homens perguntam: e agora, capitão, como é que o senhor não acredita? E ele responde que queria ver mais de perto."),
 ("f3","N","[terrified whisper] A luz para. [pause] Faz a curva. [pause] E vem."),
 ("f4","N","[breathless] Ela dá uma volta inteira por cima deles, como se tivesse escutado. E vai embora."),
 ("f5","C","Eu pedi... e ali estava ela."),
 ("f5b","N","[slowly] Naquela noite, o homem que tinha explicação pra tudo... ficou sem nenhuma."),
 ("f6","N","[tense] E ainda não era o pior. Outra noite, na mesma praia, as câmeras já tavam guardadas. Aí um dos homens fala, bem baixinho: [pause] olha pra cima."),
 ("f7","N","[terrified whisper] Tinha um disco parado em cima deles. Escuro. Uns trinta metros de ponta a ponta. E tão baixo, que dava pra ouvir um zumbido."),
 ("f8","N","[tense] No meio dele, uma luz amarela começa a acender. Fica forte. Mais forte. E clareia a praia inteira."),
 ("f9","N","[breathless] Ninguém corre. Ninguém pega a câmera. Eles só conseguem olhar. [pause] E de repente... ela apaga. E o disco vai embora."),
 ("g1","N","[serious] O homem que foi até lá pra provar que não tinha nada, agora tinha visto. E ele volta pra Belém pra contar, com fotos, desenhos, e uma pilha de relatórios."),
 ("g2","N","[somber] Mas em dezembro, o comando manda encerrar a missão. Sem explicar pro povo o que era."),
 ("g3","C","A ordem era parar."),
 ("g3b","N","[somber] Os relatórios são guardados. E o povo de Colares, que tinha pedido socorro, fica sem resposta."),
 ("g4","N","[calm] Pra quem tava de fora, foi ilusão de ótica, estrela, e medo. E pode ter sido, em muitos casos. Mas Hollanda era militar. Mandaram ele parar, e ele parou. E ficou calado."),
 ("g5","N","[slowly] Por vinte anos. Só em noventa e sete, já aposentado, ele chamou dois pesquisadores, e contou essa história inteira."),
 ("g6","N","[somber] Poucos meses depois, ele morreu. Sem nunca descobrir o que era aquela luz."),
 ("h1","N","[mysterious] Os relatórios dele hoje tão no Arquivo Nacional. São cento e trinta registros. E tem um detalhe no último, que muda tudo."),
 ("h2","N","[whispers] A equipe foi embora de Colares em dezembro de setenta e sete. [pause] O último registro é de novembro de setenta e oito. Quase um ano depois."),
 ("h3","N","[terrified whisper] Ou seja: Hollanda foi embora. [pause] A luz, não."),
 ("r1","N","[calm] Esse caso é real. Tá nos papéis da Força Aérea, e na entrevista do capitão. O que era a luz, ninguém provou até hoje. [pause] E você? No lugar dele, pedia pra ela chegar perto? Comenta aí."),
]
if __name__ == "__main__":
    import re, json; T = lambda t: len(re.sub(r"\[[^\]]*\]", "", t).split()); print(sum(T(t) for *_, t in L), sum(len(t) for *_, t in L))
    g = [[]]; n = 0
    for k, s, t in L:
        if s != "N": continue
        if n + len(t) > 1150: g.append([]); n = 0
        g[-1].append((k, t)); n += len(t)
    g = g[:-2] + [g[-2] + g[-1]] if len(g) > 5 else g; json.dump([["N", q] for q in g], open("groups.json", "w"), ensure_ascii=False)
    for i, q in enumerate(g): print("\n==", i, "\n" + str(len(q)))
