import json,urllib.request,urllib.parse,re,sys,os,time
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"}
F={"je":"File:Jeddah Waterfront, Western Saudi Arabia (2026).jpg","je2":"File:Jeddah Seafront.jpg",'dv': 'File:Badwater Desolation.jpg', 'dv2': 'File:Death Valley Mesquite Flats Sand Dunes 2013.jpg', 'fc': 'File:Furnace Creek Ranch Entrance 2.JPG', 'bw': "File:Badwater Basin from Dante's View Overlook.JPG", 'ke': 'File:Tn-kebili2.jpg', 'ke2': 'File:Kebili-village.JPG', 'ke3': 'File:Entrée Oasis-Kebili.JPG', 'ah': 'File:PoleSefid.jpg', 'ah2': 'File:Ahvaz Karoon Bridge.jpg', 'tz': 'File:Tirat Tzvi.JPG', 'tz2': 'File:טירת צבי - מראה-JNF029093.jpeg', 'ba': 'File:Basra-Shatt-Al-Arab.jpg', 'ba2': 'File:Basrah corniche.JPG', 'ba3': 'File:Basra city.jpg', 'kw': 'File:Q8desert.jpg', 'tu': 'File:Sunset in mountains, Turbat, Balochistan.jpg', 'tu2': 'File:Meerani Dam Turbat Balochistan.jpg', 'fm': 'File:Turpan-flaming-mountains-d02.jpg', 'fm2': 'File:Flaming Mountain - route to Bezeklik Thousband Buddha Caves.jpg', 'ua': 'File:Liwa Desert Road in Abu Dhabi.jpg', 'ua2': 'File:Liwa Desert.JPG', 'mx': 'File:Mexicali, Baja California (21813151776).jpg', 'mx2': 'File:Plazacalafia.jpg', 'mx3': 'File:Catedral de Mexicali (Nuestra Señora de Guadalupe) Mexicali,Estado de Baja California Norte,México (6105030202).jpg', 'ar': 'File:Aracuai.jpg', 'sa': 'File:Chott Djerid 003.jpg'}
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
