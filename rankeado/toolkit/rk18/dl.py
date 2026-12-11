import json, urllib.request, os, re, concurrent.futures as cf
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence)"}
ov=json.load(open("ov.json")); jobs=[]
skip=re.compile(r"map|smoking|nuptials|accident|catharina|lounge|shuttle|phones|dedos|diesel|subway|mover|cots|lai meiyun|pullman|chicago airport|chicago international airport - img|security|ad,|banana|ticket|chaos|hilton|guatemala|mural|exit|metro|bus",re.I)
for k,L in ov.items():
    n=0
    for i,r in enumerate(L):
        if skip.search(r["title"]): continue
        u=r["url"]
        if "upload.wikimedia.org/wikipedia/commons/" in u and "/thumb/" not in u and (r["w"] or 0)>1280:
            pre,rest=u.split("/wikipedia/commons/",1); nm=rest.split("/")[-1]; u=f"{pre}/wikipedia/commons/thumb/{rest}/1280px-{nm}"
        jobs.append((k,i,u)); n+=1
        if n>=6: break
def g(j):
    k,i,u=j; fn=f"cand/{k}_{i}.jpg"
    if os.path.exists(fn): return
    try:
        b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read(); open(fn+".x","wb").write(b)
        os.system(f"convert '{fn}.x'[0] -resize 1280x1280\\> {fn} && rm '{fn}.x'")
    except Exception as e: print("err",k,i,e,u[:80])
with cf.ThreadPoolExecutor(6) as ex: list(ex.map(g,jobs))
