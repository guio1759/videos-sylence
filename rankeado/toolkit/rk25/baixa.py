import json,urllib.request,urllib.parse,re,sys,os,time
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"}
F={"tr":"File:Praia Atlântica - Tróia - Portugal (52493159341).jpg","tr2":"File:Tróia beach.JPG","nz":"File:Ninety Mile Beach looking south.jpg",
"gs":"File:Myrtle Beach, 8 a.m..jpg","cu":"File:Curonian Spit NP 05-2017 img17 aerial view at Epha Dune.jpg","cu2":"File:Lithuania, Curonian Spit.jpg",
"pi":"File:Padre Island National Seashore, beach, Kleberg Co, TX; 1 Nov 2022.jpg","cx":"File:Cox's Bazaar in daylight Sep2019.jpg","cx2":"File:Cox's Bazar Beach Panorama.jpg",
"vi":"File:South-west along 90 Mile Beach, Seaspray, Vic, jjron, 31.03.2016.jpg","vi2":"File:90 mile beach.jpg","em":"File:Eighty Mile Beach, Western Australia.jpg","em2":"File:80 mile beach, looking northeast.jpg",
"ca":"File:Praia do Cassino.JPG","ca2":"File:Cassino - Aug11357.JPG","ca3":"File:Churrasco na Praia do cassino - panoramio.jpg","al":"File:Navio Altair, encalhado na Praia do Cassino.jpg","al2":"File:Navio Altair em fev. 2016.jpg",
"co":"File:Praia de Copacabana - Rio de Janeiro, Brasil.jpg","co2":"File:Calçadão de Copacabana.JPG","nzs":"File:90mile beach nz landsatimage.jpg"}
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
