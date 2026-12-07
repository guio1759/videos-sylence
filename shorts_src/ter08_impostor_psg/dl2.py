import time,urllib.request,urllib.parse,json,re
UA="VideosSylence/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"
def get(u):
    for t in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=60).read()
        except Exception as e: print("retry",u[:80],e,flush=True); time.sleep(70)
cred=json.load(open("img/creditos.json"))
time.sleep(70)
for k,name in (("vampeta","Vampeta.jpg"),("rivaldo","Rivaldo.jpg")):
    u="https://en.wikipedia.org/w/api.php?action=query&titles="+urllib.parse.quote("File:"+name)+"&prop=imageinfo&iiprop=extmetadata|size&format=json"
    r=json.loads(get(u)); p=list(r["query"]["pages"].values())[0]; ii=p["imageinfo"][0]; m=ii["extmetadata"]
    lic=m.get("LicenseShortName",{}).get("value",""); art=re.sub("<[^>]+>","",m.get("Artist",{}).get("value","")).strip()
    print(k,lic,art,ii.get("width"),ii.get("height"),flush=True)
    time.sleep(70)
    data=get("https://en.wikipedia.org/wiki/Special:Redirect/file/"+urllib.parse.quote(name)+"?width=500")
    open(f"img/{k}.jpg","wb").write(data); print("ok",k,len(data),flush=True)
    cred[k]=["File:"+name,lic,art]; json.dump(cred,open("img/creditos.json","w"),ensure_ascii=False,indent=1)
    time.sleep(70)
print("FIM",flush=True)
