import json,urllib.request,urllib.parse,os,time,sys
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence)"}
Q={"s05":"Ushiku Daibutsu","s07":"Mother of All Asia","s09":"Sendai Daikannon","s10":"Ashibetsu Kannon"}
meta={}
for k,q in Q.items():
    u="https://api.openverse.org/v1/images/?"+urllib.parse.urlencode({"q":q,"page_size":10,"license_type":"commercial,modification"})
    d=None
    for a in range(8):
        try: d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()); break
        except Exception as e: print("busca err",k,e,flush=True); time.sleep(65)
    if not d: continue
    for i,r in enumerate(d["results"][:8]):
        fn=f"cand/{k}_t{i}.jpg"
        try:
            b=urllib.request.urlopen(urllib.request.Request(f"https://api.openverse.org/v1/images/{r['id']}/thumb/?full_size=true&compressed=false",headers=UA),timeout=60).read()
            open(fn,"wb").write(b); os.system(f"convert {fn}[0] {fn}")
            meta[fn]={"title":r["title"],"creator":r.get("creator"),"license":r["license"],"lv":r.get("license_version"),"src":r["source"],"fl":r.get("foreign_landing_url"),"w":r.get("width")}
            print("ok",fn,r["title"][:50],r["source"],flush=True)
        except Exception as e: print("err",fn,e,flush=True)
        time.sleep(1)
    json.dump(meta,open("cand/ovt.json","w"),ensure_ascii=False,indent=1); time.sleep(62)
