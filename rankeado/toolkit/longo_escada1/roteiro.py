# DO R$ 1 AO R$ 1 TRILHÃO — cada estação = (id, valor em R$, [(fala, cena, opções)...])
# cena: v:<chave>_<n> vídeo Pixabay | f:<chave>_<n> foto Pixabay | n:<chave> foto NASA | d:<nome> desenho nosso
# opções: tag=(nome, preço) etiqueta | st=(texto,) adesivo | v=valor alvo do contador | gap=pausa depois da fala | nota=rodapé
S = [
("gancho", 1, [
 ("Um milhão de reais, em notas de cem, faz uma pilha de um metro.", "d:pilha1", dict(gap=.15)),
 ("Um bilhão faz uma pilha mais alta que o maior prédio do mundo.", "d:pilha2", dict(gap=.15)),
 ("E um trilhão?", "d:pilha3", dict(gap=.25)),
 ("Sai do planeta.", "d:pilha4", dict(gap=.5))]),
("promessa", 1, [
 ("Hoje a gente vai subir essa pilha inteira, de um real até um trilhão, vendo o que dá pra comprar em cada altura.", "d:rota", {}),
 ("No caminho tem um celular mais caro que uma moto,", "d:celmoto", {}),
 ("um peixe mais caro que quatro Ferraris,", "f:atum2_3", dict(st="MAIS QUE 4 FERRARIS")),
 ("e uma vaca mais cara que o peixe.", "f:nelore_1", dict(st="MAIS QUE O PEIXE", sy=900)),
 ("E lá em cima, já fora da Terra, tem um ponto em que o dinheiro do Brasil acaba. De verdade.", "v:aurora_4", dict(st="O DINHEIRO ACABA"))]),
("regra", 1, [
 ("Esse é o Cofrinho. Ele vai em cima da pilha.", "d:ola", {}),
 ("E você vai pensando: se a pilha fosse sua, em que valor você parava? Guarda a resposta. Valendo!", "d:ola2", dict(gap=.3))]),
("pao", 1, [
 ("Um real. Dá pra comprar um pãozinho francês.", "f:pao_7", dict(tag=("Pão francês", "R$ 1"))),
 ("Mas só um: em São Paulo, o quilo tá perto de vinte reais.", "f:pao_4", dict(nota="DIEESE, ago/2026")),
 ("Em mil novecentos e noventa e quatro, quando o real nasceu, essa mesma moeda comprava onze.", "d:paes", {})]),
("bus", 5.30, [
 ("Cinco reais e trinta: uma passagem de ônibus em São Paulo.", "f:onibus_0", dict(tag=("Ônibus em SP", "R$ 5,30"))),
 ("Sem o dinheiro que a prefeitura coloca, ela passaria de onze reais.", "v:cidade_1", dict(st="SEM SUBSÍDIO: R$ 11,78"))]),
("mega", 6, [
 ("Seis reais: um bilhete da Mega da Virada.", "d:bilhete", dict(tag=("Mega da Virada", "R$ 6"))),
 ("A chance de acertar as seis dezenas é de uma em cinquenta milhões.", "d:chance", {}),
 ("O Cofrinho não resistiu e comprou um. Guarda esse bilhete, que ele volta lá no alto.", "d:bilhete2", {})]),
("gas", 115, [
 ("Cento e quinze reais: o botijão de gás, na média do Brasil.", "d:botijao", dict(tag=("Botijão de gás", "R$ 115"), nota="ANP, dez/2026")),
 ("Em Boa Vista, passa de cento e quarenta.", "v:gas_5", dict(st="BOA VISTA: R$ 142")),
 ("E a nossa pilha? Por enquanto, uma nota só.", "d:umanota", {})]),
("salario", 1621, [
 ("Mil seiscentos e vinte e um reais: o salário mínimo.", "v:trabalho_3", dict(tag=("Salário mínimo", "R$ 1.621"))),
 ("Um mês inteiro de trabalho", "v:trabalho2_1", {}),
 ("vira uma pilha de um milímetro e meio.", "d:milimetro", dict(gap=.35))]),
("moto", 19000, [
 ("Dezenove mil: uma Honda CG zero, a moto mais vendida do Brasil.", "d:moto", dict(tag=("Honda CG 160", "≈ R$ 19 mil"), nota="Tabela FIPE, dez/2026")),
 ("Sobe só mais três mil.", "d:sobe", {}),
 ("Vinte e um mil, novecentos e noventa e nove: um iPhone.", "d:celular", dict(v=21999, tag=("iPhone 18 Pro Max 2 TB", "R$ 21.999"), nota="Apple Brasil")),
 ("É isso mesmo: um celular mais caro que uma moto.", "d:celmoto2", {}),
 ("A diferença é que a moto te leva pro trabalho. O celular te atrasa.", "v:celular_1", dict(gap=.3))]),
("carro", 69990, [
 ("Sessenta e nove mil, novecentos e noventa: o carro zero mais barato do Brasil.", "d:carro", dict(tag=("Carro 0 km mais barato", "R$ 69.990"), nota="Mobi e Kwid, dez/2026")),
 ("Dá empate entre o Mobi e o Kwid.", "d:empate", {}),
 ("Guardando um salário mínimo inteiro por mês, sem comer nem pagar aluguel, são mais de três anos e meio.", "d:calendario", {})]),
("cafe", 171000, [
 ("A partir daqui, as coisas começam a ficar estranhas.", "v:graos_5", {}),
 ("Cento e setenta mil reais: um quilo de café.", "f:cafe_3", dict(tag=("1 kg de café Geisha", "≈ R$ 171 mil"), nota="Leilão Best of Panama, 2025")),
 ("É um geisha do Panamá, vendido em leilão no ano passado.", "f:cafe_1", {}),
 ("Uma xícara só sairia por mais de dois mil reais.", "v:cafe_5", dict(st="1 XÍCARA: + DE R$ 2 MIL", gap=.25))]),
("melao", 207000, [
 ("Duzentos e sete mil: dois melões.", "f:melao_4", dict(tag=("2 melões Yubari", "≈ R$ 207 mil"), nota="Foto: outro melão")),
 ("Sim. Dois.", "d:doismeloes", dict(gap=.3)),
 ("Em maio deste ano, no Japão, o primeiro par da safra foi leiloado por esse preço.", "v:japao_0", dict(nota="Leilão de Sapporo, mai/2026")),
 ("São quase três carros zero. E acaba na sobremesa.", "d:trescarros", {})]),
("ape", 505000, [
 ("Quinhentos mil: um apartamento de cinquenta metros quadrados, no preço médio das cidades brasileiras.", "v:cidade_2", dict(tag=("Apê de 50 m²", "≈ R$ 505 mil"), nota="FipeZAP, nov/2026")),
 ("Em Vitória, a capital mais cara, o mesmo dinheiro compra trinta e um metros.", "f:vitoria_0", dict(st="VITÓRIA: 31 m²"))]),
("milhao", 1e6, [
 ("E chegamos no primeiro grande andar: um milhão de reais.", "d:milhao", dict(tag=("Primeiro milhão", "R$ 1.000.000"))),
 ("Dez mil notas de cem. Uns dez quilos. A pilha bate na sua cintura.", "d:cintura", {}),
 ("Guardando um salário mínimo por mês, você chega aqui em cinquenta e um anos.", "d:anos51", {}),
 ("Agora presta atenção nesta conta: um milhão de segundos são onze dias e meio.", "d:seg1", {}),
 ("Guarda esse número. Ele vai ficar assustador.", "d:seg1b", dict(gap=.3))]),
("ferrari", 4.4e6, [
 ("Quatro milhões e quatrocentos mil: uma Ferrari dois nove meia zero quilômetro.", "d:ferrari", dict(tag=("Ferrari 296 GTB", "R$ 4,4 milhões"), nota="Tabela FIPE")),
 ("A pilha já furou o teto da sua sala.", "d:teto", {})]),
("remedio", 7e6, [
 ("Sete milhões. E esse aqui não é luxo: é uma dose de remédio.", "v:hospital_6", dict(tag=("Zolgensma, 1 dose", "R$ 7 milhões"))),
 ("O Zolgensma trata bebês com AME, uma doença rara, e é aplicado uma vez só.", "v:bebe_6", {}),
 ("Desde o ano passado, o SUS oferece de graça pra quem se encaixa nos critérios.", "f:bebe_1", dict(st="NO SUS: DE GRAÇA"))]),
("atum", 18.2e6, [
 ("Dezoito milhões: um peixe.", "f:atum2_1", dict(tag=("1 atum-azul", "≈ R$ 18 milhões"), nota="Mercado de Toyosu, jan/2026")),
 ("Esse atum de duzentos e quarenta e três quilos foi leiloado em Tóquio, em janeiro.", "f:atum3_0", dict(st="243 KG", sy=900)),
 ("Quem comprou foi uma rede de sushi.", "v:sushi_5", {}),
 ("São quatro Ferraris. Em fatias.", "d:fatias", dict(gap=.3))]),
("vaca", 21e6, [
 ("Mas o peixe perde pra vaca.", "f:nelore_3", {}),
 ("Vinte e um milhões: a Viatina dezenove, uma nelore nascida em Goiás.", "f:nelore_1", dict(tag=("Viatina-19", "R$ 21 milhões"), nota="Foto: outra vaca nelore")),
 ("Tá no Guinness como a vaca mais cara do mundo.", "f:nelore_6", dict(st="RECORDE NO GUINNESS", sy=900)),
 ("O segredo é a genética: uma única coleta de óvulos dela já saiu por um milhão e meio.", "f:nelore_0", dict(st="1 COLETA: R$ 1,5 MILHÃO", sy=900))]),
("bolsa", 52e6, [
 ("Cinquenta e dois milhões: uma bolsa. Usada.", "d:bolsa", dict(tag=("A 1ª Birkin", "≈ R$ 52 milhões"), nota="Sotheby's Paris, jul/2025")),
 ("É a primeira Birkin da história, feita pra atriz Jane Birkin, e veio com as marcas de uso dela.", "d:bolsa2", {})]),
("jato", 76e6, [
 ("Agora joga comigo. O que custa mais: um jatinho ou uma placa de carro?", "d:quiz1", dict(gap=2.6, v=6e7)),
 ("O jatinho é o Phenom trezentos, da brasileira Embraer: até setenta e seis milhões.", "f:jatinho_4", dict(v=76e6, tx=760, tag=("Jato Phenom 300", "até R$ 76 milhões"))),
 ("É o jato leve mais vendido do mundo há catorze anos seguidos.", "v:nuvens_6", dict(st="14 ANOS EM 1º"))]),
("placa", 85e6, [
 ("E a placa? Oitenta e cinco.", "d:placa", dict(tag=("Placa P 7, em Dubai", "≈ R$ 85 milhões"), nota="Leilão de abr/2023")),
 ("Só a placa mesmo: o carro não vem junto.", "f:placa_1", {}),
 ("Pelo menos o dinheiro foi pra caridade.", "v:dubai_6", {})]),
("mansao", 220e6, [
 ("Duzentos e vinte milhões: a mansão mais cara do Brasil, no Leblon.", "f:ipanema_1", dict(tag=("Mansão no Leblon", "R$ 220 milhões"))),
 ("Seis suítes, dezoito banheiros.", "d:banheiros", {}),
 ("E sabe o que fizeram com ela este ano? Derrubaram.", "v:demol_0", dict(st="DEMOLIDA", gap=.2)),
 ("No lugar, vão subir dez casas.", "v:rio_5", {})]),
("copa", 284e6, [
 ("Duzentos e oitenta e quatro milhões: o prêmio da seleção campeã da Copa deste ano.", "f:taca_3", dict(tag=("Campeão da Copa 2026", "≈ R$ 284 milhões"))),
 ("Dava pra comprar aquela mansão, e ainda voltavam sessenta e quatro milhões de troco.", "f:estadio_2", {})]),
("foguete", 420e6, [
 ("Quatrocentos e vinte milhões: uma viagem de foguete.", "n:f9", dict(tag=("Lançar um Falcon 9", "≈ R$ 420 milhões"), nota="Foto: NASA/Falcon 9 na plataforma")),
 ("É o preço de tabela pra lançar um Falcon nove, da SpaceX.", "d:falcon", {}),
 ("E a nossa pilha, com quatrocentos e vinte metros, já deixou a Torre Eiffel pra trás.", "d:eiffel", {})]),
("empate", 828e6, [
 ("Oitocentos e vinte e oito milhões. Aqui a pilha empata com o Burj Khalifa, o prédio mais alto do mundo.", "d:burj", {}),
 ("Então dá pra comprar o prédio? Nem perto. Ele tá dez vezes mais pra cima.", "f:burj_0", dict(st="O PRÉDIO: 10x MAIS", sy=900))]),
("bilhao", 1e9, [
 ("Um bilhão de reais. A pilha tem um quilômetro.", "d:bilhao", dict(tag=("Primeiro bilhão", "R$ 1.000.000.000"))),
 ("E pesa dez toneladas. Dois elefantes.", "d:elefantes", {}),
 ("E lembra daquele bilhete de seis reais?", "d:bilhete3", {}),
 ("É esse o prêmio estimado da Mega da Virada. O maior da história das loterias no Brasil.", "d:premio", {}),
 ("O sorteio é dia primeiro, às onze da manhã. O Cofrinho tá confiante.", "d:confiante", {}),
 ("Agora, aquela conta. Um milhão de segundos são onze dias e meio. Um bilhão de segundos...", "d:seg2", dict(gap=.6)),
 ("são quase trinta e dois anos.", "d:seg2b", dict(gap=.35)),
 ("Essa é a distância entre um milionário e um bilionário.", "d:seg2c", dict(gap=.25))]),
("neymar", 1.35e9, [
 ("Um bilhão, trezentos e cinquenta milhões: um jogador de futebol.", "f:estadio_0", dict(tag=("Neymar no PSG, 2017", "≈ R$ 1,35 bilhão"))),
 ("Foram duzentos e vinte e dois milhões de euros pelo Neymar, em dois mil e dezessete.", "f:jogador_2", dict(nota="Imagem ilustrativa")),
 ("Já se passaram nove anos, e ninguém bateu essa marca.", "f:estadio_3", dict(st="RECORDE ATÉ HOJE"))]),
("aviao", 2.53e9, [
 ("De novo: o que custa mais? O maior avião de passageiros do mundo, ou um filme?", "d:quiz2", dict(gap=2.6, v=2e9)),
 ("O avião é o A trezentos e oitenta. No último preço de tabela, dois bilhões e meio.", "f:a380_0", dict(v=2.53e9, tag=("Airbus A380", "≈ R$ 2,5 bilhões"), nota="Tabela Airbus, 2018"))]),
("filme", 3.04e9, [
 ("E o filme custou três bilhões.", "f:cinema_0", dict(tag=("O filme mais caro já feito", "≈ R$ 3 bilhões"))),
 ("É O Despertar da Força, de Star Wars, o mais caro da história do cinema.", "d:claquete", {})]),
("tunel", 6.8e9, [
 ("Seis bilhões e oitocentos milhões: um túnel no fundo do mar.", "f:tunel_0", dict(tag=("Túnel Santos–Guarujá", "R$ 6,8 bilhões"), nota="Imagem ilustrativa")),
 ("É o que vai ligar Santos ao Guarujá, o primeiro túnel imerso do Brasil.", "d:tunel", {}),
 ("Uma travessia que hoje pode levar uma hora deve cair pra cinco minutos.", "v:tunel_1", dict(st="1 HORA → 5 MINUTOS"))]),
("burj", 8.5e9, [
 ("Oito bilhões e meio: agora sim. O Burj Khalifa inteirinho.", "v:burj_1", dict(tag=("Burj Khalifa", "≈ R$ 8,5 bilhões"))),
 ("E olha onde a pilha foi parar: oito quilômetros e meio. É quase o topo do Everest.", "d:everest", {}),
 ("Bota a máscara, Cofrinho.", "f:everest_1", dict(gap=.3))]),
("bolsaf", 14.8e9, [
 ("Catorze bilhões e oitocentos milhões. Passamos dos aviões.", "v:nuvens_3", {}),
 ("Foi o que o Bolsa Família pagou em dezembro, pra dezenove milhões de famílias.", "v:cidade_4", dict(tag=("Bolsa Família, 1 mês", "R$ 14,8 bilhões"), nota="Agência Gov, dez/2026"))]),
("metro", 19e9, [
 ("Dezenove bilhões: uma linha de metrô.", "v:metro_1", dict(tag=("Linha 6 do metrô de SP", "R$ 19 bilhões"))),
 ("A Linha seis, em São Paulo, que começou a funcionar este ano. São quinze quilômetros de túneis.", "f:metro_1", dict(nota="Foto: outra linha", st="15 KM DE TÚNEIS"))]),
("lua", 23.3e9, [
 ("Vinte e três bilhões: uma volta na Lua.", "n:sls", dict(tag=("Missão Artemis II", "≈ R$ 23 bilhões"), nota="Foto: NASA")),
 ("É a estimativa de custo da Artemis dois, que em abril levou quatro astronautas pra contornar a Lua e voltar.", "n:lua", dict(nota="Foto: NASA"))]),
("webb", 57e9, [
 ("Cinquenta e sete bilhões: um telescópio.", "d:webb", dict(tag=("Telescópio James Webb", "≈ R$ 57 bilhões"))),
 ("O James Webb, que enxerga algumas das primeiras galáxias do universo.", "n:campo", dict(nota="Foto: NASA, ESA, CSA, STScI"))]),
("porta", 75.5e9, [
 ("Setenta e cinco bilhões: o Gerald Ford, o navio de guerra mais caro já construído.", "f:porta_7", dict(tag=("Porta-aviões Gerald Ford", "≈ R$ 75 bilhões"), nota="Foto: outro porta-aviões")),
 ("É uma cidade flutuante, com pista de pouso no telhado.", "f:porta_1", {})]),
("karman", 100e9, [
 ("Cem bilhões de reais. Cem quilômetros de altura.", "d:karman", dict(tag=("Fronteira do espaço", "100 km"))),
 ("Nessa linha, por convenção, começa o espaço. A pilha de dinheiro acabou de sair da Terra.", "v:terra_1", dict(gap=.3))]),
("fim", 365e9, [
 ("E é aqui que acontece aquilo que eu te prometi.", "v:aurora_4", {}),
 ("Trezentos e sessenta e cinco bilhões de reais.", "d:tudo", dict(tag=("Todo o dinheiro vivo do Brasil", "R$ 365 bilhões"), nota="Banco Central, fev/2026")),
 ("Junta todas as notas e todas as moedas que existem no Brasil. Carteira, banco, caixa eletrônico, colchão, cofrinho.", "f:reais_1", {}),
 ("Deu isso. Acabou.", "d:acabou", dict(gap=.6)),
 ("Daqui pra cima, a nossa pilha não tem como existir. Não tem dinheiro de papel suficiente no país.", "d:holo", {}),
 ("O resto da subida é só número numa tela.", "v:digital_7", dict(gap=.25))]),
("estacao", 400e9, [
 ("Quatrocentos bilhões. A gente cruza com a Estação Espacial Internacional.", "n:iss", dict(nota="Foto: NASA", st="≈ 400 KM DE ALTURA")),
 ("Dá pra comprar? Ainda não.", "f:iss_2", {})]),
("petro", 590e9, [
 ("Antes vem a maior empresa da bolsa brasileira: a Petrobras inteira, por perto de seiscentos bilhões.", "v:petroleo_1", dict(tag=("Petrobras inteira", "≈ R$ 600 bilhões"), nota="Valor de mercado, dez/2026"))]),
("iss", 850e9, [
 ("Oitocentos e cinquenta bilhões: agora sim, a Estação Espacial.", "v:espaco_1", dict(tag=("Estação Espacial", "≈ R$ 850 bilhões"))),
 ("É o objeto mais caro que a humanidade já construiu, nas contas que chegam a cento e cinquenta bilhões de dólares.", "n:iss2", dict(nota="Foto: NASA", st="O OBJETO MAIS CARO DO MUNDO"))]),
("trilhao", 1e12, [
 ("Falta pouco. Novecentos...", "d:falta", dict(v=9.4e11, gap=.5)),
 ("Um trilhão de reais.", "d:trilhao", dict(v=1e12, gap=.9, tag=("Chegamos!", "R$ 1.000.000.000.000"))),
 ("Dez bilhões de notas. Mil quilômetros de altura. O peso da Torre Eiffel.", "d:trilhao2", {}),
 ("E a nossa conta? Um trilhão de segundos...", "d:seg3", dict(gap=.7)),
 ("são trinta e um mil e setecentos anos. Um trilhão de segundos atrás, ainda existiam mamutes.", "f:mamute_4", dict(st="31.700 ANOS", gap=.3)),
 ("Gastando um milhão por dia, todo santo dia, levaria mais de dois mil e setecentos anos pra acabar.", "d:gastar", {}),
 ("E dividindo com todo mundo do Brasil, dá quase quatro mil e setecentos reais pra cada um.", "d:dividir", dict(gap=.3))]),
("musk", 1e12, [
 ("Só que falta uma última altura.", "v:galaxia_1", {}),
 ("Na lista da Forbes de dezembro, o homem mais rico do mundo, Elon Musk, aparece com o equivalente a quase cinco trilhões de reais.", "d:cinco", dict(v=4.94e12, nota="Forbes, 1º/dez/2026: US$ 890 bilhões")),
 ("Uma pessoa. Cinco pilhas dessas.", "d:cinco2", dict(v=4.94e12, gap=.5))]),
("cta", 4.94e12, [
 ("Então me conta: em que valor você parava a pilha, e o que você comprava primeiro?", "d:cta", {}),
 ("Comenta aqui embaixo. Se curtiu a subida, se inscreve no Rankeado.", "d:cta2", {}),
 ("Agora o Cofrinho só precisa descobrir uma coisa: como é que desce.", "d:desce", dict(gap=8.5))]),
]
