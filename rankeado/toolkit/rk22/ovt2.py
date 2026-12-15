import json,urllib.request,urllib.parse,os,time,sys,hashlib
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence)"}
Q={"a06":"São Félix do Xingu","a01":"Altamira Pará","a07":"Atalaia do Norte","a08":"Almeirim Pará","a09":"Jutaí","a10":"Lábrea","a03":"São Gabriel da Cachoeira","a05":"Tapauá"}
meta=json.load(open("cand/ovt.json"))
def dl(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
for k,q in Q.items():
    u="https://api.openverse.org/v1/images/?"+urllib.parse.urlencode({"q":q,"page_size":10,"license_type":"commercial,modification"})
    d=None
    for a in range(10):
        try: d=json.loads(dl(u)); break
        except Exception as e: print("busca err",k,e,flush=True); time.sleep(65)
    if not d: continue
    for i,r in enumerate(d["results"][:7]):
        fn=f"cand/{k}_t{i}.jpg"; b=None
        try: b=dl(f"https://api.openverse.org/v1/images/{r['id']}/thumb/?full_size=true&compressed=false")
        except Exception as e:
            ou=r.get("url","")
            if "upload.wikimedia.org" in ou and "/thumb/" not in ou:
                nm=ou.split("/")[-1]; pre=ou.rsplit("/",1)[0].replace("/commons/","/commons/thumb/")
                for cand in (f"{pre}/{nm}/960px-{nm}", ou):
                    try: b=dl(cand); break
                    except Exception as e2: print("wm err",e2,cand[-60:],flush=True); time.sleep(3)
        if b:
            open(fn,"wb").write(b); os.system(f"convert '{fn}'[0] -resize 1600x1600\\> '{fn}'")
            meta[fn]={"title":r["title"],"creator":r.get("creator"),"license":r["license"],"lv":r.get("license_version"),"src":r["source"],"fl":r.get("foreign_landing_url"),"w":r.get("width")}
            print("ok",fn,r["title"][:50],r["source"],flush=True)
        time.sleep(1)
    json.dump(meta,open("cand/ovt.json","w"),ensure_ascii=False,indent=1); time.sleep(62)
print("FIM")
