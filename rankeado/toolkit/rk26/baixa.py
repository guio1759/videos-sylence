import json,urllib.request,urllib.parse,re,sys,os,time
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"}
F={"ea":"File:El Alto, Bo.jpg","ea2":"File:Feria 16 de Julio vista desde el teleférico azul (Av. Panorámica) 1.jpg",
"po":"File:Vista de la Villa Imperial de Potosí.jpg","po2":"File:Cerro Rico Potosí,Bolivia - panoramio (cropped).jpg",
"sh":"File:Shigatse Dzong.jpg","sh2":"File:Tashilhunpo Monastery, Shigatse.jpg",
"ju":"File:Juliaca plazapi.JPG","ju2":"File:Iglesia Sta Catalina.jpg",
"pu":"File:Puno cityscape.jpg","pu2":"File:Amanecer en el lago Titicaca, Puno, Perú, 2015-08-01, DD 02.JPG",
"or":"File:Santuario de Nuestra Señora del Socavón, Oruro.jpg","or2":"File:Carnaval de Oruro dia I (60).JPG",
"lh":"File:Lhasa - Potála - panoramio.jpg","lh2":"File:Lhasa Potala.jpg",
"lp":"File:Vista del centro de La Paz.jpg","tel":"File:Teleferico de La Paz.jpg",
"cu":"File:Catedral, Plaza de Armas, Cusco, Perú, 2015-07-31, DD 78.JPG","cu2":"File:Vista Calle Suecia.jpg",
"sg":"File:香格里拉天际线 - 航拍 - 2025-05-07 02.jpg","sg2":"File:松赞林寺 - 全景 - 2025-05-07 09 (cropped).jpg",
"lr":"File:La Rinconada Peru.jpg","lr2":"File:Rinconadapuno.JPG","pn":"File:Pico da Neblina (FAB).jpg","pn2":"File:Pico da Neblina.jpg"}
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
