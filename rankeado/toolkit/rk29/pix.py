import json,os,sys,urllib.parse,urllib.request
k=open(os.path.expanduser("~/.secrets/pixabay_key")).read().strip()
Q={"algodao":"cotton plant boll","celulose":"paper pulp","tabaco":"tobacco leaves","carne":"nelore cattle","cafe":"coffee cherries","frango":"chicken farm","acucar":"sugar cane harvest","soja":"soybean field","laranja":"orange juice","niobio":"niobium","carnauba":"carnauba","cera":"wax car polish"}
meta={}
for q0,q in Q.items():
    if len(sys.argv)>1 and q0 not in sys.argv[1:]: continue
    d=json.loads(urllib.request.urlopen(urllib.request.Request(f"https://pixabay.com/api/?key={k}&q={urllib.parse.quote(q)}&image_type=photo&safesearch=true&per_page=8",headers={"User-Agent":"Mozilla/5.0"}),timeout=60).read())
    for i,h in enumerate(d.get("hits",[])[:8]):
        o=f"cand/{q0}_{i}.jpg"; open(o,"wb").write(urllib.request.urlopen(urllib.request.Request(h["webformatURL"],headers={"User-Agent":"Mozilla/5.0"}),timeout=60).read())
        meta[f"{q0}_{i}"]={"page":h["pageURL"],"large":h["largeImageURL"],"tags":h["tags"],"w":h["imageWidth"],"h":h["imageHeight"]}
    print(q0,len(d.get("hits",[])))
json.dump(meta,open("cand/pix.json","w"),indent=0)
