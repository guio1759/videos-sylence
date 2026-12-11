import json, urllib.request, urllib.parse, sys, time
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence)"}
Q={"a01":"Hartsfield-Jackson Atlanta airport","a02":"Dubai International Airport","a03":"Haneda Airport","a04":"Dallas Fort Worth International Airport",
"a05":"Shanghai Pudong airport","a06":"O'Hare International Airport","a07":"Heathrow Airport","a08":"Istanbul Airport","a09":"Guangzhou Baiyun airport",
"a10":"Denver International Airport","g00":"Guarulhos airport"}
out={}
for k,q in Q.items():
    u="https://api.openverse.org/v1/images/?"+urllib.parse.urlencode({"q":q,"page_size":12,"license_type":"commercial,modification"})
    for i in range(4):
        try: d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()); break
        except Exception as e: print("err",k,e,flush=True); time.sleep(30); d={"results":[]}
    out[k]=[{"title":r["title"],"url":r["url"],"creator":r.get("creator"),"license":r["license"],"lv":r.get("license_version"),"src":r["source"],"w":r.get("width"),"h":r.get("height"),"fl":r.get("foreign_landing_url")} for r in d["results"]]
    print(k,len(out[k]),flush=True)
    for r in out[k][:12]: print("   ",r["src"],r["w"],r["h"],r["title"][:70],flush=True)
    json.dump(out,open("ov.json","w"),indent=1); time.sleep(3)
