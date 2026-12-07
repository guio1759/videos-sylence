import json,sys,time,urllib.request,urllib.parse,re,html,os
from csearch import api, UA
L={"cg":"Colepaugh Gimpel.jpg","gimpel":"Erich Gimpel.jpg",
"uboat":"U-175 breaks the surface 1943-04-17 1.jpg","snorkel":"U3008-Hohentwiel.jpg","map":"Map depicting the location where the SS Cornwallis was sunk.png",
"ship":"SS Canadian Transporter.jpg","fleet":"Canadian Government Merchant Marine ships in Vancouver.jpg",
"tanker":"Allied tanker torpedoed.jpg","bay":"Frenchman Bay - Acadia National Park - Maine - 7254815822.jpg","bay2":"Frenchman Bay - Acadia National Park - Maine - 7254816128.jpg",
"hancock":"Sunset from Hancock Point.JPG","winter":"Winter storm kenan midcoast maine.jpg","snowroad":"Snowy night (32917691315).jpg",
"bangor":"Bangor and aroostook rr.jpg","gct":"The New York Grand Central Terminal.jpg","tsq":"Times Square during the wartime dimout at night8d22787v.jpg",
"tsq2":"TIMES SQUARE - NARA - 554298.jpg",
"stork":"Stork-Club-Cub-Room-November-1944.jpg","nyc":"New York Skyline from New Jersey (NBY 1944).jpg","hoover":"J. Edgar Hoover, Dir. of F.B.I., in his office, April 1940 LCCN2016877385.jpg",
"fortjay":"Fort Jay, Governors Island, NYC.jpg","clark":"Tom C. Clark.jpg","truman":"Harry S Truman, bw half-length photo portrait, facing front, 1945-crop.jpg",
"fdrfun":"Franklin Roosevelt funeral procession 1945.jpg","leav":"United States Penitentiary - Leavenworth, Kansas- West Street Looking South - DPLA - 90c1f30e6aa1155d80b5c597dd78cda3.jpeg",
"sp":"Sao Paulo skyline from Ibirapuera Park.jpg","niantic":"Greetings from Niantic, Connecticut - Large Letter Postcard (7850211120).jpg","colt":"Colt Model 1903 Pocket Hammerless pistol.jpg",
"ruth":"Babe Ruth Bows Out (cropped).jpg","mdr":"Mount Desert light-station, looking N. LCCN2005688368.jpg",
"courthouse":"Thurgood Marshall United States Courthouse, New York.jpg"}
cred={}
if os.path.exists("img/creditos.json"): cred=json.load(open("img/creditos.json"))
for k,f in L.items():
    if k in cred: continue
    d=api({"action":"query","titles":"File:"+f,"prop":"imageinfo","iiprop":"url|extmetadata|size"})
    p=list(d.get("query",{}).get("pages",{}).values())
    if not p or "imageinfo" not in p[0]: print("FAIL meta",k); continue
    ii=p[0]["imageinfo"][0]; m=ii["extmetadata"]
    ow=ii.get("width",0); st=[w for w in (1920,1280,960,500,330,250) if w<ow]
    import hashlib
    n=f.replace(" ","_"); h=hashlib.md5(n.encode()).hexdigest(); q=urllib.parse.quote(n)
    u=(f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{st[0] if st[0]<1920 else 1280}px-{q}"+(".png" if n.lower().endswith((".svg",)) else "")) if st else ii["url"]
    lic=m.get("LicenseShortName",{}).get("value","?"); au=html.unescape(re.sub("<.*?>","",m.get("Artist",{}).get("value","?"))).strip()
    au=re.sub(r"\s+"," ",au)[:45]
    ext=".png" if u.lower().endswith(".png") else ".jpg"
    for t in range(5):
        try: data=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=60).read(); break
        except Exception as e: print("retry",k,e); time.sleep(15*(t+1)); data=None
    if not data: print("FAIL dl",k); continue
    open(f"img/{k}{ext}","wb").write(data)
    cred[k]={"file":f,"license":lic,"author":au,"credit":f"{au} / Wikimedia Commons, {lic}" if lic!="Public domain" else f"{au} / Wikimedia Commons (public domain)"}
    print(k,"|",au,"|",lic); json.dump(cred,open("img/creditos.json","w"),indent=1,ensure_ascii=False); time.sleep(2)
