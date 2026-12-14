import time,urllib.request,urllib.parse,json,re,sys,os
UA="VideosSylence/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"
D=sys.argv[1]; items=json.loads(sys.argv[2])  # [[key, article]]
def get(u):
    for t in range(8):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=60).read()
        except Exception as e: print("retry",u[:90],e,flush=True); time.sleep(75)
cp=D+"/creditos.json"; cred=json.load(open(cp)) if os.path.exists(cp) else {}
for k,art in items:
    if k in cred: continue
    r=json.loads(get("https://en.wikipedia.org/w/api.php?action=query&prop=pageimages&piprop=name&redirects=1&format=json&titles="+urllib.parse.quote(art)))
    p=list(r["query"]["pages"].values())[0]; name=p.get("pageimage")
    if not name: print("sem imagem",k,flush=True); continue
    time.sleep(5)
    r=json.loads(get("https://en.wikipedia.org/w/api.php?action=query&prop=imageinfo&iiprop=extmetadata|size&format=json&titles="+urllib.parse.quote("File:"+name)))
    p=list(r["query"]["pages"].values())[0]; ii=p["imageinfo"][0]; m=ii["extmetadata"]
    lic=m.get("LicenseShortName",{}).get("value",""); art_=re.sub("<[^>]+>","",m.get("Artist",{}).get("value","")).strip()
    print(k,name,lic,art_,ii.get("width"),ii.get("height"),p.get("imagerepository"),flush=True)
    if "fair" in lic.lower() or p.get("imagerepository")=="local": print("NAO LIVRE",k,flush=True); continue
    time.sleep(60)
    w=500 if ii.get("width",0)>=500 else 330
    data=get("https://en.wikipedia.org/wiki/Special:Redirect/file/"+urllib.parse.quote(name)+f"?width={w}")
    open(f"{D}/{k}.jpg","wb").write(data); print("ok",k,len(data),flush=True)
    cred[k]=["File:"+name,lic,art_]; json.dump(cred,open(cp,"w"),ensure_ascii=False,indent=1)
    time.sleep(60)
print("FIM",flush=True)
