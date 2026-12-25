import json,urllib.request,urllib.parse,time,sys
UA={"User-Agent":"RankeadoBR/1.0 (educational; contact github guio1759)"}
Q={"crato":"Nossa Senhora de Fátima Crato estátua","aparecida":"estátua Nossa Senhora Aparecida aço inox","protetor":"Cristo Protetor Encantado","eloi":"Cristo Elói Mendes","colatina":"Cristo Rei Colatina","cristoluz":"Cristo Luz Balneário Camboriú","santarita":"Santa Rita de Cássia Santa Cruz statue"}
out={}
for k,q in Q.items():
    u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","list":"search","srsearch":q,"srnamespace":6,"srlimit":15,"format":"json"})
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60))
        out[k]=[x["title"] for x in r["query"]["search"]]; print(k,out[k])
    except Exception as e: print(k,"ERR",e)
    time.sleep(4)
json.dump(out,open('cand/cs.json','w'),ensure_ascii=False,indent=0)
