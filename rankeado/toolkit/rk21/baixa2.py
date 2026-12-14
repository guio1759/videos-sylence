import json, urllib.request, urllib.parse, time, os, re, sys
sys.path.insert(0,'.'); from itens import IT
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence; contato via github) python-urllib"}
def get(u,t=6):
    for i in range(t):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e:
            print("err",e,u[:90],flush=True); time.sleep(60 if '429' in str(e) else 5)
    return None
meta=json.load(open("fotos/meta.json")) if os.path.exists("fotos/meta.json") else {}
todo={k:v for k,v in IT.items() if not (k in meta and os.path.exists(f"fotos/{k}.jpg"))}
# 1) pageimages em lote
wp={k:s for k,(l,s) in todo.items() if not s.startswith("File:")}
fn={k:s for k,(l,s) in todo.items() if s.startswith("File:")}
ks=list(wp)
for i in range(0,len(ks),45):
    part=ks[i:i+45]
    d=json.loads(get("https://en.wikipedia.org/w/api.php?action=query&format=json&prop=pageimages&piprop=name&redirects=1&pilimit=50&titles="+urllib.parse.quote("|".join(wp[k] for k in part))))
    q=d["query"]; norm={x["from"]:x["to"] for x in q.get("normalized",[])}; red={x["from"]:x["to"] for x in q.get("redirects",[])}
    bytitle={p["title"]:p.get("pageimage") for p in q["pages"].values()}
    for k in part:
        t=wp[k]; t=norm.get(t,t); t=red.get(t,t)
        if bytitle.get(t): fn[k]="File:"+bytitle[t]
        else: print("SEM IMG",k,flush=True)
    time.sleep(2)
# 2) imageinfo em lote
ks=list(fn); info={}
for i in range(0,len(ks),45):
    part=ks[i:i+45]
    d=json.loads(get("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=960&titles="+urllib.parse.quote("|".join(fn[k] for k in part))))
    q=d["query"]; norm={x["from"]:x["to"] for x in q.get("normalized",[])}
    byt={p["title"]:p for p in q["pages"].values()}
    for k in part:
        p=byt.get(norm.get(fn[k],fn[k]))
        if p and "imageinfo" in p: info[k]=p["imageinfo"][0]
        else: print("NAO COMMONS",k,fn[k],flush=True)
    time.sleep(3)
# 3) downloads
for k,ii in info.items():
    em=ii["extmetadata"]
    art=re.sub("<[^>]+>","",em.get("Artist",{}).get("value","")).strip()
    lic=em.get("LicenseShortName",{}).get("value","")
    u=(ii.get("thumburl") or ii["url"]).split("?")[0]
    if "/thumb/" not in u:
        ow=ii.get("width",0); sw=max([x for x in (250,330,500,960,1280) if x<ow] or [250])
        pre,rest=u.split("/wikipedia/commons/",1); nm=rest.split("/")[-1]
        u=f"{pre}/wikipedia/commons/thumb/{rest}/{sw}px-{nm}"
    print("url",u[-80:],ii.get("width"),flush=True)
    b=get(u)
    if not b: continue
    open(f"fotos/{k}.img","wb").write(b)
    os.system(f"convert 'fotos/{k}.img'[0] -background white -flatten fotos/{k}.jpg && rm fotos/{k}.img")
    meta[k]={"file":fn[k],"artist":art[:80],"license":lic,"url":ii["descriptionurl"]}
    print("ok",k,fn[k][:60],lic,flush=True); json.dump(meta,open("fotos/meta.json","w"),ensure_ascii=False,indent=1); time.sleep(4)
print("FIM")
