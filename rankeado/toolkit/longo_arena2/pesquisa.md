# Pesquisa: 100 cidades do Brasil (fatos conferidos em 01/01/2027)
Regra: só URLs realmente abertas. "1 fonte" = não fechou a segunda; narrar com atribuição. Páginas lidas por WebFetch vieram resumidas por um modelo, não literais.
API = https://servicodados.ibge.gov.br

## 1. Fortaleza x Salvador: CONFIRMADO (com ressalva)
- Censo 2022: Fortaleza 2.428.708; Salvador 2.417.678 (diferença de 11.030). Fortaleza é a 4ª, Salvador a 5ª (antes 3ª). Brasília também passou Salvador.
- A imprensa de junho/2023 usa a primeira divulgação (2.428.678 e 2.418.005). Usar os números da API.
- Estimativa IBGE 2025: 2.578.483 x 2.564.204; a ordem continua.
- Frase: "No Censo de 2022, Fortaleza passou Salvador por cerca de onze mil pessoas e virou a maior cidade do Nordeste, a quarta do Brasil."
- URLs: API/api/v3/agregados/4709 (e 4714, 6579); https://diariodonordeste.verdesmares.com.br/ceara/fortaleza-ultrapassa-salvador-e-se-torna-a-cidade-mais-populosa-do-ne-e-4-do-brasil-diz-censo-1.3386144

## 2. Quem cresceu e quem encolheu (2010-2022): CONFIRMADO
- Salvador -9,6%; São Gonçalo -10,3%; S. J. de Ribamar +51,0%; Boa Vista +45,4%; São Paulo +1,8%; Rio -1,7%; BH -2,5%; Recife -3,2%; Porto Alegre -5,4%; Belém -6,5%; Natal -6,5%. Fortaleza também encolheu: -1,3%.
- São José de Ribamar: percentual só pela API (1 fonte, oficial).
- Frase: "Entre 2010 e 2022, Salvador perdeu quase dez por cento dos moradores, enquanto Boa Vista cresceu mais de quarenta e cinco por cento."
- URLs: API/api/v3/agregados/4709; https://www.cnnbrasil.com.br/nacional/censo-2022-boa-vista-e-florianopolis-tem-aumento-populacional-superior-a-20-em-12-anos/ ; https://www.maisgoias.com.br/brasil/salvador-rio-e-outras-sete-capitais-perdem-moradores-entre-2010-e-2022/

## 3. Bicicleta: CORRIGIR (a ordem depende da medida)
- Brasil: 1,9% dos MORADORES em via sinalizada. OK.
- MORADORES (número que o IBGE divulga): Florianópolis 12,1% > Joinville 11,8%. Acima das duas, entre municípios com mais de 100 mil hab., Balneário Camboriú 14,0% (fora das nossas 100).
- DOMICÍLIOS, todos (campo `bike` do cem.json): Joinville 13,5% > Florianópolis 12,9%.
- A NSC, medindo as vias, dá Joinville 11,2% e Florianópolis 7,1%.
- NÃO misturar 1,9% (moradores) com 13,5% (domicílios). Pelo mesmo critério do cem.json, o Brasil dá 2,2% (1.687.538 / 76.604.366).
- NÃO dizer "a campeã do Brasil": há municípios pequenos acima de 30% (Abdon Batista-SC).
- Apelido "Cidade das Bicicletas": CONFIRMADO em 1 fonte aberta; vem dos operários que pedalavam para as fábricas nos anos 50 e 60.
- Frase: "Só um vírgula nove por cento dos brasileiros moram em rua com sinalização para bicicleta. Em Joinville, a Cidade das Bicicletas, e em Florianópolis, passa de onze por cento."
- URLs: https://agenciadenoticias.ibge.gov.br/agencia-noticias/2012-agencia-de-noticias/noticias/43166-censo-2022-dois-em-cada-tres-bras ; API/api/v3/agregados/6750 e 9584; https://www.nsctotal.com.br/?p=7484010 ; https://www.nsctotal.com.br/noticias/das-flores-as-bicicletas-como-os-titulos-transformaram-joinville

## 4. Tarauacá: CONFIRMADO, com ajustes
- 43.467 hab; 20.169 km²; idade mediana 22 (dados do IBGE já no cem.json).
- Abacaxi: até 15 kg; média de cerca de 4 kg. As duas páginas do Portal Amazônia e a Cidades do Meu Brasil repetem os 15 kg; a ficha da Embrapa aberta NÃO traz peso. Dizer "pode chegar a".
- Ano: 1913 é a INSTALAÇÃO (24/04/1913). IBGE: vila por decreto de 01/01/1907; outras páginas: município por decreto federal de 23/10/1912. Dizer "instalado em 1913", não "fundado em 1913".
- Distância: cerca de 380 km em linha reta; "cerca de 400 km" em duas páginas, sem dizer se é por estrada.
- Área: 92% de Sergipe (21.938 km²), logo "quase do tamanho de", nunca "maior". Cabem 13 cidades de São Paulo (20.169 / 1.521 = 13,3).
- Não é a mais jovem das 100: Alto Alegre (RR) tem mediana 20. NÃO dizer "a mais jovem".
- Frase: "Tarauacá, no Acre, tem quarenta e três mil moradores e quase o tamanho de Sergipe. Lá, um abacaxi pode chegar a quinze quilos."
- URLs: API/api/v1/biblioteca?codmun=120060 ; API/api/v3/agregados/4714 ; https://portalamazonia.com/cidades/terra-do-abacaxi-gigante-produz-frutos-de-ate-15-kg-conheca/ ; https://portalamazonia.com/amazonia-az/tarauaca ; https://www.cidadesdomeubrasil.com.br/ac/tarauaca ; https://agazetadoacre.com/2025/04/noticias/geral/tarauaca-faz-112-anos-e-mantem-viva-a-memoria-de-comerciante-turco-que-virou-padroeiro-dos-estudantes ; https://www.infoteca.cnptia.embrapa.br/infoteca/handle/doc/1117167?mode=full

## 5. Petrolina: CONFIRMADO, com ajustes
- 386.791 hab; 4.562 km². Em frente a Juazeiro (BA), na margem oposta do São Francisco (IBGE).
- Anos: vila em 1862, extinta em 1864, vila de novo em 18/05/1870 (instalada em 24/10/1870); CIDADE em 03/07/1895. Os dois anos valem, para coisas diferentes.
- Altitude: 376 m não achado em fonte aberta. Cadastro de Localidades 2010 do IBGE: 386 m. Dizer "menos de 400 metros".
- Exportação: o VALE DO SÃO FRANCISCO (Petrolina + Juazeiro e vizinhas) responde por ~90% da manga e ~98% da uva exportadas (Abrafrutas, via Canal Rural; 1 fonte). NÃO dizer que é Petrolina sozinha. Para a cidade: "um dos maiores exportadores de manga".
- Uva: duas safras por ano (Embrapa, via Canal Rural) ou até 2,5 (Correio). Vinhos têm Indicação de Procedência desde 2022.
- Bodódromo: CONFIRMADO, polo gastronômico de carne de bode.
- Frase: "Do Vale do São Francisco, onde fica Petrolina, saem cerca de nove em cada dez mangas que o Brasil exporta, e a uva dá duas safras por ano."
- URLs: API/api/v1/biblioteca?codmun=261110 ; https://www.canalrural.com.br/alem-do-agro/2026/09/23/em-pleno-sertao-pernambucano-a-cidade-as-margens-do-sao-francisco-lidera-o-vale-de-onde-saem-98-das-uvas-e-90-das-mangas-exportadas-pelo-brasil/ ; https://www.correiobraziliense.com.br/cbradar/a-california-do-sertao-prospera-no-nordeste-com-duas-safras-por-ano-e-exportacao-de-frutas-para-a-europa/

## 6. Altitudes: CONFIRMADO para capitais; demais, arredondar
| Cidade | Pedido | IBGE Anuário 2024 | IBGE Localidades 2010 | Falar |
|---|---|---|---|---|
| Brasília | 1.172 | 1.171,8 | 1.115 | mais de 1.100 m |
| Curitiba | 935 | 934,6 | 911 | mais de 900 m |
| São Paulo | 760 | 760,2 | 784 | mais de 750 m |
| Manaus | 92 | 92,9 | 34 | menos de 100 m |
| Três Lagoas | 319 | - | 330 | pouco mais de 300 m |
| Dourados | 430 | - | 444 | mais de 400 m |
| Tarauacá | 168-190 | - | 172 | cerca de 170 m |
| Petrolina | 376 | - | 386 | menos de 400 m |
| V. da Conquista | - | - | 929 (imprensa: 923) | mais de 900 m |
- As duas bases do IBGE medem pontos diferentes. Na tela, usar uma base só por comparação.
- Frase: "Brasília está a mais de mil e cem metros de altitude; Manaus, a menos de cem."
- URLs: https://anuario.ibge.gov.br/images/aeb/2024/s1/2_pdf/s1t1102.pdf ; https://geoftp.ibge.gov.br/organizacao_do_territorio/estrutura_territorial/localidades/cadastro_de_localidades_selecionadas_2010/Shapefile_SHP/BR_Localidades_2010_v1.dbf ; https://www.cidade-brasil.com.br/municipio-tres-lagoas.html (319 m)

## 7. Anos: CONFIRMADO, menos 1783 (1 fonte: histórico oficial do IBGE)
- São Paulo 25/01/1554 (fundação); Macapá 04/02/1758 (vila); Manaus 1669 (forte, data convencionada); Dourados 20/12/1935 (município); Curitiba 29/03/1693 (vila).
- Vitória da Conquista: 1840 (vila) CONFIRMADO; 1783 NÃO USAR (não aparece no histórico do IBGE, que já cita cerca de 60 casas em 1780).
- São marcos de tipos diferentes: dizer "data oficial" ou "marco", não "fundada" para todas.
- Frase: "São Paulo nasceu em 1554; Dourados só virou município em 1935."
- URLs: API/api/v1/biblioteca?codmun= 355030, 160030, 130260, 293330, 500370, 410690

## 8. PIB per capita 2023: CONFIRMADO (1 fonte: IBGE, valor publicado; Brasília também na imprensa)
São Paulo R$ 93.156 (93 mil); Petrolina 27.347 (27 mil); Curitiba 67.691 (68 mil); Fortaleza 35.797 (36 mil); Brasília 129.790 (130 mil); Boa Vista 44.099 (44 mil); Macapá 41.701 (42 mil). Extras: Três Lagoas 111.703; Tarauacá 21.443.
- O `pibpc` do cem.json bate com o publicado. Não é salário nem renda.
- Frase: "Dividindo o PIB pelos moradores, Brasília dá cerca de cento e trinta mil reais por pessoa; Petrolina, vinte e sete mil."
- URLs: API/api/v1/pesquisas/38/periodos/2023/indicadores/47001/resultados/{cod} ; https://www.correiodamanha.com.br/colunistas/brasilianas/2025/12/242967-brasilianas-brasilia-mantem-maior-pib-per-capita-entre-as-capitais.html

## 9. Curiosidades
- Macapá, CONFIRMADO com cautela (1 fonte; a página não prova a exatidão): "Em Macapá, o estádio Zerão é famoso por ter a linha do meio-campo na Linha do Equador." NÃO dizer "exatamente" nem "único no mundo". https://portalamazonia.com/amapa/estadio-zerao-unico-linha-equador/
- Três Lagoas, CORRIGIR: o título oficial é Capital NACIONAL da Celulose (Lei 14.142/2021). "Três Lagoas é, por lei, a Capital Nacional da Celulose." https://www12.senado.leg.br/noticias/materias/2021/04/20/sancionada-lei-que-da-o-titulo-de-capital-nacional-da-celulose-a-tres-lagoas-ms
- Vitória da Conquista, CONFIRMADO (frio em 2 fontes, café em 1): "A mais de novecentos metros de altitude, é chamada de Suíça Baiana e já registrou seis graus; a região também é de café." https://www.canalrural.com.br/alem-do-agro/2026/08/13/a-923-metros-de-altitude-a-suica-baiana-supera-salvador-em-qualidade-de-vida-e-guarda-um-cacto-que-nao-existe-em-nenhum-outro-lugar/ ; https://oantagonista.com.br/ladooa/turismo/no-interior-da-bahia-essa-cidade-a-923-metros-de-altitude-ja-registrou-6c-superou-salvador-em-qualidade-de-vida-e-produz-o-melhor-cafe-arabica-do-estado/
- Dourados, CONFIRMADO: "Em Dourados, noventa e sete por cento dos moradores vivem em rua com árvore." API 6750 ; https://www.correiobraziliense.com.br/cbradar/a-cidade-de-mato-grosso-do-sul-onde-971-dos-moradores-vivem-em-ruas-arborizadas-e-a-historia-comecou-com-uma-colonia-agricola/ . "Maior reserva indígena": NÃO USAR (não aberta).
- Boa Vista, CONFIRMADO: "Foi planejada nos anos 1940 em forma de leque, e é a única capital toda no Hemisfério Norte." (hemisfério: 1 fonte). Inspiração em Paris: NÃO USAR, é mito. https://www.folhabv.com.br/cotidiano/arquiteto-desfaz-mito-de-que-capital-foi-planejada-com-inspiracao-em-paris/23139 ; https://www.ruacep.com.br/guias/localidades/boa-vista-capital-planejada-leque/
- Manaus, CONFIRMADO (1 fonte): "A cúpula do Teatro Amazonas tem cerca de trinta e seis mil peças vindas da França." Também "maior cidade da Região Norte" (2.063.689 hab, API). https://portalamazonia.com/cultura/curiosidades-cupula-teatro-am/
- Curitiba, CONFIRMADO (IBGE): "Curitiba virou vila em 29 de março de 1693."
- Fortaleza, CONFIRMADO: "A maior cidade do Nordeste" (item 1).
- Brasília, CORRIGIR: o IBGE dá início em abril de 1956 e inauguração em 21/04/1960, ou seja, cerca de quatro anos. "Menos de 4 anos" não fechou nas fontes abertas. "Brasília saiu do papel em cerca de quatro anos." API/api/v1/biblioteca?codmun=530010 ; https://www.todamateria.com.br/a-construcao-de-brasilia/
- Joinville: "É conhecida como Cidade das Bicicletas" (item 3).
- Campo Grande, CONFIRMADO: "É a capital com mais gente morando em rua com árvore: noventa e um por cento." (item 10)
- São José de Ribamar, CONFIRMADO (1 fonte): "Leva o nome do padroeiro do Maranhão e recebe grandes romarias em setembro." https://oimparcial.com.br/noticias/2025/08/festejo-de-sao-jose-de-ribamar-2025-celebra-o-padroeiro-do-maranhao-com-fe-tradicao-e-grandes-romarias/

## 10. Arborização: CONFIRMADO
| Cidade | Moradores (tab. 6750) | Domicílios (cem.json) |
|---|---|---|
| Campo Grande | 91,4% | 91,2% |
| Petrolina | 74,4% | 73,0% |
| São Paulo | 66,2% | 68,2% |
| Dourados | 97,1% | 96,6% |
| Brasil | 66,0% | 66,3% |
- É "pelo menos uma árvore no trecho de rua", não área verde. Campo Grande é a 1ª das CAPITAIS, não do Brasil (Maringá: 98,6%, a maior entre as de mais de 100 mil hab.).
- São Paulo fica acima da média nacional em domicílios e quase empata em moradores: não narrar "acima da média".
- Frase: "Em Campo Grande, noventa e um por cento dos moradores vivem em rua com árvore, a maior marca entre as capitais. Em Petrolina são cerca de setenta e quatro; em São Paulo, sessenta e seis."
- URLs: API/api/v3/agregados/6750 e 9584 ; agenciadenoticias.ibge.gov.br (link no item 3) ; https://www.metropoles.com/colunas/claudia-meireles/cidade-brasileira-e-considerada-uma-das-mais-arborizadas-do-mundo

## Chamadas e falhas
48 chamadas web (18 buscas + 30 aberturas), fora a API/FTP do IBGE: passou um pouco do teto de ~45. Não abriram: geografos.com.br (Três Lagoas e Dourados) e megacurioso.com.br (Zerão).

## Fotos
Em fotos/, com creditos.json e folha.jpg. Sem foto (nada do lugar no Pixabay): boa_vista, macapa, tres_lagoas, vitoria_da_conquista, dourados, tarauaca.
Do lugar só segundo a página/tags, sem cartão-postal reconhecível: palmas, joinville, petrolina, belem.
