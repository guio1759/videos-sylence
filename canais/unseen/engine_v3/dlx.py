import json,sys,time,urllib.request,urllib.parse,re,html,os
from csearch import api, UA
import importlib
L=json.load(open(sys.argv[1]))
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
    ws=[w for w in (960,1280,500,330) if w<ow] or [None]
    U=[(f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}"+(".png" if n.lower().endswith((".svg",)) else "")) if w else ii["url"] for w in ws]; u=U[0]
    lic=m.get("LicenseShortName",{}).get("value","?"); au=html.unescape(re.sub("<.*?>","",m.get("Artist",{}).get("value","?"))).strip()
    au=re.sub(r"\s+"," ",au)[:45]
    ext=".png" if u.lower().endswith(".png") else ".jpg"
    data=None
    for t in range(8):
        u=U[t%len(U)]
        try: data=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=60).read(); break
        except Exception as e: print("retry",k,u[-40:],e); time.sleep(4+6*t); data=None
    if not data: print("FAIL dl",k); continue
    open(f"img/{k}{ext}","wb").write(data)
    cred[k]={"file":f,"license":lic,"author":au,"credit":f"{au} / Wikimedia Commons, {lic}" if lic!="Public domain" else f"{au} / Wikimedia Commons (public domain)"}
    print(k,"|",au,"|",lic); json.dump(cred,open("img/creditos.json","w"),indent=1,ensure_ascii=False); time.sleep(2)
