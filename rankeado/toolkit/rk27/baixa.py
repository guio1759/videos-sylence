import json,urllib.request,urllib.parse,re,sys,os,time
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"}
F={"mw":"File:Mawsynram, Meghalaya.jpg","ch":"File:Cherrapunji.jpg","nk":"File:Nohkalikai Falls.JPG",
"tu":"File:Llegando la noche en Tutunendo 28052019.jpg","cr":"File:Cropp River, Westland, New Zealand.jpg",
"de":"File:Debundscha-Pflanzung DKG 1905.jpg","bb":"File:Big-Bog-Haleakala.jpg","wa":"File:Waialeale.jpg","wa2":"File:Wall of Tears - Wai'ale'ale.jpg",
"ku":"File:Puu Kukui.jpg","em":"File:峨眉山风景区 Mount Emei Scenic Area 07.jpg","em2":"File:Elephant statues in the fog on the steps of the temple atop Mount Emei.jpg",
"rb":"File:Living root bridges, Nongriat village, Meghalaya2.jpg","ma":"File:Manaus amazonas.jpg"}
def get(u):
    for i in range(8):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e: print("err",e,u[:90]); time.sleep(45)
want=[k for k in (sys.argv[1:] or F) if not os.path.exists(f"fotos/{k}.jpg")]
inv={v.replace("_"," "):k for k,v in F.items()}
d=json.loads(get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","prop":"imageinfo","iiprop":"url|extmetadata|size","iiurlwidth":960,"titles":"|".join(F[k] for k in want)})))
norm={n["to"]:n["from"] for n in d["query"].get("normalized",[])}
mp="fotos/meta.json"; m=json.load(open(mp)) if os.path.exists(mp) else {}
for p in d["query"]["pages"].values():
    t=norm.get(p["title"],p["title"]); k=inv.get(t.replace("_"," "))
    if "imageinfo" not in p: print("SEM",t); continue
    ii=p["imageinfo"][0]; em=ii["extmetadata"]
    url=ii.get("thumburl",ii["url"]).split("?")[0]
    b=get(url); time.sleep(3)
    if not b: continue
    open(f"fotos/{k}.img","wb").write(b)
    os.system(f"convert 'fotos/{k}.img'[0] -background white -flatten fotos/{k}.jpg && rm fotos/{k}.img")
    m[k]={"file":t,"artist":re.sub("<[^>]+>","",em.get("Artist",{}).get("value",""))[:80].strip(),"license":em.get("LicenseShortName",{}).get("value",""),"url":ii["descriptionurl"],"w":ii["width"],"h":ii["height"]}
    print(k,m[k])
    json.dump(m,open(mp,'w'),ensure_ascii=False,indent=1)
