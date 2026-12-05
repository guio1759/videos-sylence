from dados import A
NOME = {a[0]: a[1] for a in A}
NOME["humano"] = "Ser humano"
VEL = {a[0]: a[3] for a in A}; PESO = {a[0]: a[4] for a in A}
VIDA = {"baleia_azul":110,"orca":90,"cavalo":57,"rinoceronte_n":57,"tubarao_branco":50,"avestruz":50,"rinoceronte":45,"urso_pardo":40,
 "girafa":39.5,"zebra":38,"urso_negro":34,"bisao":33.5,"bufalo":32.8,"lhama":28.9,"camelo":28.4,"leao":28,"onca":28,"tigre":26.3,
 "mako":25,"canguru":25,"alce":25,"gnu":24.3,"veado":23,"rena":21.8,"atum":15}
MORD = {"crocodilo":3700,"hipopotamo":1800,"onca":1500,"gorila":1300,"tigre":1050}
TAM = {"baleia_azul":30,"orca":9.8,"crocodilo":6.17,"tubarao_branco":6.1,"girafa":5.9,"hipopotamo":5.0,"rinoceronte":4.2,"bisao":3.8,
 "rinoceronte_n":3.75,"urso_pardo":2.8,"avestruz":2.8,"onca":2.7,"zebra":2.5,"cavalo":2.4,"urso_negro":2.0}
MERG = {"tubarao_branco":1128,"orca":1087,"baleia_azul":500,"crocodilo":20,"girafa":0,"hipopotamo":0}
VAL = {"1": VEL, "2": PESO, "3": VIDA, "R": MORD, "4": TAM, "5": MERG, "6": {}}
def br(x, nd=None):
    if nd is None: nd = 0 if float(x).is_integer() else (1 if abs(x*10-round(x*10))<1e-9 else 2)
    s = f"{x:,.{nd}f}"; return s.replace(",", "X").replace(".", ",").replace("X", ".")
VEL_TXT = {"cavalo_marinho": "1,5 m/h", "guepardo": "~100 km/h", "falcao": "389 km/h"}
def VALTXT(f, k):
    if f == "1":
        return VEL_TXT.get(k) or f"{br(VEL[k])} km/h"
    if f == "2":
        p = PESO[k]
        if p >= 1000: return f"{br(p/1000)} t"
        if p < 1: return f"{br(round(p*1000, 3))} g"
        return f"{br(p)} kg"
    if f == "3":
        v = VIDA.get(k, 0); pre = "~" if k in ("baleia_azul", "alce") else ""
        return f"{pre}{br(v)} anos"
    if f == "R":
        v = MORD.get(k, 0); pre = "~" if k in ("onca", "tigre", "gorila") else ""
        return f"{pre}{br(v)} psi"
    if f == "4":
        v = TAM.get(k, 0); pre = "" if k in ("baleia_azul", "orca", "crocodilo") else "~"
        return f"{pre}{br(v)} m"
    if f == "5":
        return {"baleia_azul": "centenas de m", "crocodilo": "raso", "girafa": "não nada", "hipopotamo": "não nada"}.get(k) or f"{br(MERG[k])} m"
    return ""
FASE_NOME = {"1": "PROVA 1 · VELOCIDADE", "2": "PROVA 2 · PESO", "3": "PROVA 3 · QUEM VIVE MAIS", "R": "REPESCAGEM",
             "4": "PROVA 4 · TAMANHO", "5": "PROVA 5 · MERGULHO", "6": "FINAL · QUEM CAÇA QUEM"}
FASE_COR = {"1": (255, 165, 40), "2": (90, 170, 255), "3": (190, 130, 255), "R": (255, 205, 60), "4": (60, 215, 140), "5": (40, 195, 235), "6": (255, 85, 85)}
FASE_IDX = {"": 0, "1": 1, "2": 2, "3": 3, "R": 3, "4": 4, "5": 5, "6": 6}
STAT_LAB = {"1": "VELOCIDADE MÁXIMA", "2": "PESO", "3": "RECORDE DE IDADE (AnAge)", "R": "FORÇA DA MORDIDA", "4": "TAMANHO MÁXIMO", "5": "MERGULHO MAIS FUNDO", "6": ""}
TIT_NOME = {1: "VELOCIDADE", 2: "PESO", 3: "QUEM VIVE MAIS", "R": "A MORDIDA MAIS FORTE VOLTA", 4: "TAMANHO", 5: "MERGULHO", 6: "QUEM CAÇA QUEM"}
TIT_REGRA = {1: "OS 50 MAIS LENTOS ESTÃO FORA", 2: "OS 25 MAIS LEVES SAEM", 3: "RECORDE DE IDADE DA ESPÉCIE · SÓ 12 FICAM", "R": "3 ELIMINADOS VOLTAM PRA ARENA",
             4: "MAIOR MEDIDA DO CORPO · SÓ 6 PASSAM", 5: "QUEM DESCE MAIS FUNDO · SÓ 3 FICAM", 6: "O QUE A CIÊNCIA JÁ REGISTROU NA NATUREZA"}
TAG = {"falcao": "O MAIS RÁPIDO DO PLANETA", "baleia_azul": "O MAIOR QUE JÁ EXISTIU", "guepardo": "O REI DA CORRIDA", "crocodilo": "A MORDIDA MAIS FORTE",
       "humano": "ATÉ UM SER HUMANO", "leao": "O REI DA SELVA"}
FATOS = {"tub": ["ÁFRICA DO SUL · 2022", "5 orcas filmadas caçando tubarões-brancos"],
         "bal": ["AUSTRÁLIA · MARÇO DE 2019", "orcas caçando em grupo derrubam uma baleia-azul"],
         "grupo": ["CAÇA EM GRUPO", "orca: ~6 toneladas", "baleia-azul: +100 toneladas", "estratégia em família"]}
CENTER = {}
# fotos largas/compridas que ficam cortadas no recorte quadrado da grade
CONTAIN = {"aguia", "atum", "mako", "jubarte", "cachalote", "tubarao_groen", "tubarao_baleia", "tubarao_branco", "beija_flor",
           "andorinhao", "barata", "crocodilo", "golfinho", "orca", "baleia_azul", "leao_marinho", "tartaruga_couro", "morsa",
           "peixe_boi", "boto", "sucuri", "komodo", "basilisco", "libelula", "mosquito", "mosca", "morcego", "falcao", "pombo",
           "rinoceronte", "rinoceronte_n", "hipopotamo", "elefante_af", "elefante_as", "tamandua", "texugo", "capivara", "lebre",
           "raposa", "puma", "onca", "leopardo", "tigre", "javali", "porco", "galinha", "cavalo", "lhama", "suricato", "ovelha", "girafa", "guepardo", "gato", "cavalo_marinho", "preguica"}
