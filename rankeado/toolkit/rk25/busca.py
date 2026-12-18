import json,urllib.request,urllib.parse,sys,time
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"}
Q={"tr":"Tróia peninsula beach","nv":"Playa Novillero Nayarit","nz":"Ninety Mile Beach New Zealand","gs":"Myrtle Beach Grand Strand aerial","cu":"Curonian Spit beach","pi":"Padre Island National Seashore beach","cx":"Cox's Bazar beach","vi":"Ninety Mile Beach Victoria Gippsland","em":"Eighty Mile Beach Western Australia","ca":"Praia do Cassino","al":"Navio Altair Cassino","co":"Copacabana beach aerial"}
for k in (sys.argv[1:] or Q):
    u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","list":"search","srnamespace":6,"srlimit":10,"srsearch":Q[k]})
    for i in range(4):
        try:
            d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read())
            if "query" in d: break
            print("resp",str(d)[:200]); time.sleep(40)
        except Exception as e: print("err",e); time.sleep(40)
    else: continue
    print(k, [x["title"] for x in d["query"]["search"]]); time.sleep(10)
