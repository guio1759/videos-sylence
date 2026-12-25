import json,urllib.request,urllib.parse,time,os
UA={"User-Agent":"RankeadoBR/1.0 (educational; github guio1759)"}
Q={"crato":"Nossa Senhora de Fátima Crato","aparecida":"Nossa Senhora Aparecida estátua 50 metros","eloi":"Elói Mendes Cristo","colatina":"Colatina Cristo Redentor","protetor":"Cristo Protetor Encantado","freibruno":"Frei Bruno Joaçaba monumento"}
out=json.load(open('cand/cs.json')) if os.path.exists('cand/cs.json') else {}
for it in range(40):
    todo=[k for k in Q if k not in out]
    if not todo: break
    k=todo[0]
    u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","list":"search","srsearch":Q[k],"srnamespace":6,"srlimit":20,"format":"json"})
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60))
        out[k]=[x["title"] for x in r["query"]["search"]]; print(k,out[k],flush=True)
        json.dump(out,open('cand/cs.json','w'),ensure_ascii=False,indent=0); time.sleep(20)
    except Exception as e: print(time.strftime("%H:%M"),k,"ERR",e,flush=True); time.sleep(120)
