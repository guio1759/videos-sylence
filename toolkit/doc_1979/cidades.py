"""cidades.json: 94 clubes de 1979 com UF e coordenadas (lon, lat) da cidade."""
import json
C={"Natal":(-35.21,-5.79),"Mossoró":(-37.34,-5.19),"Rio de Janeiro":(-43.2,-22.9),"Campos":(-41.32,-21.75),"Belo Horizonte":(-43.94,-19.92),"Poços de Caldas":(-46.56,-21.79),"Uberaba":(-47.93,-19.75),"Uberlândia":(-48.28,-18.92),"Nova Lima":(-43.85,-19.99),"Anápolis":(-48.95,-16.33),"Goiânia":(-49.25,-16.68),"Itumbiara":(-49.22,-18.42),"Arapiraca":(-36.66,-9.75),"Maceió":(-35.74,-9.65),"Curitiba":(-49.27,-25.43),"Maringá":(-51.94,-23.42),"Londrina":(-51.16,-23.3),"Ponta Grossa":(-50.16,-25.09),"Florianópolis":(-48.55,-27.6),"Chapecó":(-52.62,-27.1),"Criciúma":(-49.37,-28.68),"Joinville":(-48.85,-26.3),"Salvador":(-38.5,-12.97),"Feira de Santana":(-38.97,-12.27),"Itabuna":(-39.28,-14.79),"João Pessoa":(-34.86,-7.12),"Campina Grande":(-35.88,-7.23),"Pelotas":(-52.34,-31.77),"Caxias do Sul":(-51.18,-29.17),"Porto Alegre":(-51.22,-30.03),"Novo Hamburgo":(-51.13,-29.68),"Rio Grande":(-52.1,-32.03),"Brasília":(-47.9,-15.8),"Fortaleza":(-38.52,-3.73),"Caruaru":(-35.98,-8.28),"Recife":(-34.9,-8.05),"Cuiabá":(-56.1,-15.6),"Colatina":(-40.63,-19.54),"Vitória":(-40.31,-20.32),"Ribeirão Preto":(-47.81,-21.18),"Franca":(-47.4,-20.54),"Campinas":(-47.06,-22.9),"Limeira":(-47.4,-22.56),"São Paulo":(-46.63,-23.55),"Sorocaba":(-47.46,-23.5),"Jaú":(-48.56,-22.3),"Piracicaba":(-47.65,-22.73),"Campo Grande":(-54.62,-20.45),"Aracaju":(-37.07,-10.91),"Itabaiana":(-37.43,-10.68),"Manaus":(-60.02,-3.12),"São Luís":(-44.3,-2.53),"Belém":(-48.5,-1.46),"Teresina":(-42.8,-5.09)}
T="""RN:ABC/Natal,América-RN/Natal,Potiguar/Mossoró
RJ:America-RJ/Rio de Janeiro,Americano/Campos,Botafogo/Rio de Janeiro,Campo Grande-RJ/Rio de Janeiro,Flamengo/Rio de Janeiro,Fluminense/Rio de Janeiro,Goytacaz/Campos,Vasco/Rio de Janeiro
MG:América-MG/Belo Horizonte,Atlético-MG/Belo Horizonte,Caldense/Poços de Caldas,Cruzeiro/Belo Horizonte,Uberaba/Uberaba,Uberlândia/Uberlândia,Villa Nova-MG/Nova Lima
GO:Anapolina/Anápolis,Atlético-GO/Goiânia,Goiânia/Goiânia,Goiás/Goiânia,Itumbiara/Itumbiara,Vila Nova/Goiânia
AL:ASA/Arapiraca,CRB/Maceió,CSA/Maceió
PR:Atlético-PR/Curitiba,Colorado/Curitiba,Coritiba/Curitiba,Grêmio Maringá/Maringá,Londrina/Londrina,Operário-PR/Ponta Grossa
SC:Avaí/Florianópolis,Chapecoense/Chapecó,Criciúma/Criciúma,Figueirense/Florianópolis,Joinville/Joinville
BA:Bahia/Salvador,Fluminense de Feira/Feira de Santana,Itabuna/Itabuna,Leônico/Salvador,Vitória/Salvador
PB:Botafogo-PB/João Pessoa,Campinense/Campina Grande,Treze/Campina Grande
RS:Brasil de Pelotas/Pelotas,Caxias/Caxias do Sul,Grêmio/Porto Alegre,Internacional/Porto Alegre,Juventude/Caxias do Sul,Novo Hamburgo/Novo Hamburgo,São Paulo-RS/Rio Grande
DF:Brasília/Brasília,Gama/Brasília,Guará/Brasília
CE:Ceará/Fortaleza,Ferroviário/Fortaleza,Fortaleza/Fortaleza
PE:Central/Caruaru,Náutico/Recife,Santa Cruz/Recife,Sport/Recife
MT:Operário-VG/Cuiabá,Dom Bosco/Cuiabá,Mixto/Cuiabá
ES:Colatina/Colatina,Desportiva/Vitória,Rio Branco-ES/Vitória
SP:Comercial-SP/Ribeirão Preto,Francana/Franca,Guarani/Campinas,Inter de Limeira/Limeira,Palmeiras/São Paulo,São Bento/Sorocaba,XV de Jaú/Jaú,XV de Piracicaba/Piracicaba
MS:Comercial-MS/Campo Grande,Operário-MS/Campo Grande
SE:Confiança/Aracaju,Itabaiana/Itabaiana,Sergipe/Aracaju
AM:Fast Clube/Manaus,Nacional-AM/Manaus,Rio Negro/Manaus
MA:Maranhão/São Luís,Moto Club/São Luís,Sampaio Corrêa/São Luís
PA:Paysandu/Belém,Remo/Belém,Tuna Luso/Belém
PI:Piauí/Teresina,River/Teresina,Tiradentes/Teresina"""
E={"Botafogo":"BOT","Flamengo":"FLA","Fluminense":"FLU","Vasco":"VAS","Atlético-MG":"CAM","Cruzeiro":"CRU","Vila Nova":"VNO","Atlético-PR":"CAP","Coritiba":"CFC","Chapecoense":"CHA","Bahia":"BAH","Vitória":"VIT","Grêmio":"GRE","Internacional":"INT","Juventude":"JUD","Fortaleza":"FOR","Sport":"SPT","Guarani":"GUA","Palmeiras":"PAL","Remo":"REM"}
L=[]
for l in T.split("\n"):
    uf,r=l.split(":")
    for x in r.split(","):
        n,c=x.split("/");L.append(dict(n=n,uf=uf,ll=C[c],e=E.get(n)))
assert len(L)==94,len(L)
import collections
k=collections.Counter()
for x in L: q=tuple(x["ll"]);x["j"]=k[q];k[q]+=1
json.dump(L,open("clubes.json","w"),ensure_ascii=False);print(len(L),"clubes",len({x['uf'] for x in L}),"UFs")
