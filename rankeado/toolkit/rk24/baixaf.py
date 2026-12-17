import json,urllib.request,urllib.parse,re,sys,os,time
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"}
def get(u):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e: print("err",e); time.sleep(30)
k,f=sys.argv[1],sys.argv[2]
d=json.loads(get("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=960&titles="+urllib.parse.quote(f)))
ii=list(d["query"]["pages"].values())[0]["imageinfo"][0]; em=ii["extmetadata"]
b=get(ii.get("thumburl",ii["url"]).split("?")[0]); open(f"fotos/{k}.img","wb").write(b)
os.system(f"convert 'fotos/{k}.img'[0] -background white -flatten fotos/{k}.jpg && rm fotos/{k}.img")
m=json.load(open('fotos/meta.json')); m[k]={"file":f,"artist":re.sub("<[^>]+>","",em.get("Artist",{}).get("value",""))[:80].strip(),"license":em.get("LicenseShortName",{}).get("value",""),"url":ii["descriptionurl"]}
json.dump(m,open('fotos/meta.json','w'),ensure_ascii=False,indent=1); print(m[k])
