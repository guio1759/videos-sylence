# busca candidatas no Commons: python3 busca_commons.py chave "termo de busca" [n]
import json, urllib.request, urllib.parse, sys, re, time
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"}
def get(u):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e: print("err",e,flush=True); time.sleep(60 if '429' in str(e) else 5)
k,q=sys.argv[1],sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 6
u=("https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=%d&gsrsearch=%s"
   "&prop=imageinfo&iiprop=url|extmetadata|size&iiurlwidth=960")%(n,urllib.parse.quote(q+" filetype:bitmap"))
d=json.loads(get(u)); out=[]
for p in sorted(d.get("query",{}).get("pages",{}).values(),key=lambda p:p.get("index",0)):
    ii=p["imageinfo"][0]; em=ii["extmetadata"]
    lic=em.get("LicenseShortName",{}).get("value",""); art=re.sub("<[^>]+>","",em.get("Artist",{}).get("value","")).strip()
    out.append(dict(file=p["title"],thumb=ii.get("thumburl"),url=ii["descriptionurl"],license=lic,artist=art[:80]))
json.dump(out,open(f"{k}.json","w"),ensure_ascii=False,indent=1)
for i,o in enumerate(out):
    b=get(o["thumb"]); open(f"{k}_{i}.jpg","wb").write(b); print(i,o["file"],o["license"],flush=True); time.sleep(3)
