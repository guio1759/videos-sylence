import json, subprocess, csv, math, io, time
def get(u, f):
    import os
    if not os.path.exists(f): subprocess.run(["curl","-g","-s","-m","180","--retry","3","-o",f,u],check=True)
    return open(f,encoding="utf-8").read()
B="https://servicodados.ibge.gov.br/api/v3/agregados/"
def serie(t,v,per,cl="",nome=""):
    d=json.loads(get(f"{B}{t}/periodos/{per}/variaveis/{v}?localidades=N6[all]{cl}",f"d/{nome}.json")); out={}
    for r in d[0]["resultados"]:
        cat="|".join(list(c["categoria"].values())[0] for c in r["classificacoes"])
        out[cat]={s["localidade"]["id"]:list(s["serie"].values())[0] for s in r["series"]}
    return out
num=lambda x: float(x) if x not in ("-","...","..","X",None) else None
pop=serie(4714,93,2022,nome="pop")[""]; area=serie(4714,6318,2022,nome="area")[""]; dens=serie(4714,614,2022,nome="dens")[""]
var=serie(4709,5936,2022,nome="var")[""]; idm=serie(9515,10613,2022,nome="idm")[""]; sex=serie(9515,8845,2022,nome="sex")[""]
pib=serie(5938,37,2023,nome="pib")[""]
ent=serie(9584,9611,2022,"&classificacao=3[59993]|14[200,72262,72246,72266,72278,72279,72280,72281,72282]","ent")
mun=list(csv.DictReader(io.StringIO(get("https://raw.githubusercontent.com/kelvins/municipios-brasileiros/main/csv/municipios.csv","d/mun.csv"))))
uf={11:"RO",12:"AC",13:"AM",14:"RR",15:"PA",16:"AP",17:"TO",21:"MA",22:"PI",23:"CE",24:"RN",25:"PB",26:"PE",27:"AL",28:"SE",29:"BA",31:"MG",32:"ES",33:"RJ",35:"SP",41:"PR",42:"SC",43:"RS",50:"MS",51:"MT",52:"GO",53:"DF"}
R={}
for m in mun:
    i=m["codigo_ibge"]
    if i not in pop: continue
    p=num(pop[i]); v=num(var[i]); E={k.split("|")[-1]:num(x.get(i)) for k,x in ent.items()}
    tot=E.get("Total") or 0; a=sum(E.get(k) or 0 for k in E if k.startswith("Arborização") and "Sem" not in k and "Não decl" not in k)
    R[i]=dict(nome=m["nome"],uf=uf[int(m["codigo_uf"])],cap=int(m["capital"]),pop=p,area=num(area[i]),dens=num(dens[i]),cres=100*v/(p-v) if v is not None else None,
      idm=num(idm[i]),sex=num(sex[i]),pibpc=1000*num(pib[i])/p,lat=float(m["latitude"]),lon=float(m["longitude"]),
      arv=100*a/tot if tot else None, arv5=100*(E.get("Arborização - 5 ou mais árvores") or 0)/tot if tot else None, bike=100*(E.get("Existência de via sinalizada para bicicleta - Existe") or 0)/tot if tot else None)
bs=[r for r in R.values() if r["nome"]=="Brasília"][0]
def hav(a,b):
    f1,f2=math.radians(a["lat"]),math.radians(b["lat"]); dl=math.radians(a["lon"]-b["lon"]); h=math.sin((f1-f2)/2)**2+math.cos(f1)*math.cos(f2)*math.sin(dl/2)**2; return 12742*math.asin(math.sqrt(h))
for r in R.values(): r["bsb"]=hav(r,bs)
by={}
for i,r in R.items(): by.setdefault(r["uf"],[]).append(i)
S=set()
for u,l in by.items():
    l.sort(key=lambda i:-R[i]["pop"]); c=[i for i in l if R[i]["cap"]]; S|=set(c); S|=set([i for i in l if not R[i]["cap"]][:2])
S-= {i for i in S if R[i]["uf"]=="DF" and not R[i]["cap"]}
for i in sorted(R,key=lambda i:-R[i]["pop"]):
    if len(S)>=100: break
    S.add(i)
json.dump({i:R[i] for i in S},open("d/cem.json","w"),ensure_ascii=False,indent=0)
for i in sorted(S,key=lambda i:(R[i]["uf"],-R[i]["pop"])):
    r=R[i]; print(f'{r["nome"][:22]:22}{r["uf"]} {r["pop"]:>10.0f} a{r["area"]:>9.0f} c{r["cres"]:6.1f} arv{r["arv"]:5.1f} bk{r["bike"]:5.1f} id{r["idm"]} sx{r["sex"]:.1f} pib{r["pibpc"]:>7.0f} bsb{r["bsb"]:5.0f}')
