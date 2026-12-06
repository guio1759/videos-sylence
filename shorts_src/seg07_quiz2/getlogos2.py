import time,urllib.request,urllib.parse,sys
UA="VideosSylence/1.0 (https://github.com/guio1759/videos-sylence)"
C={"RMA":["Real_Madrid_CF.svg"],"BAY":["FC_Bayern_München_logo_(2024).svg","FC_Bayern_München_logo_(2017).svg"],
"JUV":["Juventus_FC_-_logo_black_(Italy,_2020).svg","Juventus_FC_2017_icon_(black).svg"],
"GAL":["Galatasaray_Sports_Club_Logo.svg","Galatasaray_Sports_Club_Logo.png"],
"BVB":["Borussia_Dortmund_logo.svg"],"CCO":["Colo-Colo.svg","Escudo_de_Colo-Colo.svg","Colo_Colo_logo.svg"],
"GZE":["Guangzhou_FC_logo.svg","Guangzhou_Evergrande_Taobao_logo.svg","Guangzhou_Evergrande_FC_logo.svg"]}
for k,names in C.items():
    for n in names:
        u="https://en.wikipedia.org/wiki/Special:Redirect/file/"+urllib.parse.quote(n)+"?width=330"
        ok=False
        for t in range(4):
            try:
                r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=60)
                ct=r.headers.get("Content-Type",""); data=r.read()
                if ct.startswith("image"): open(f"logos_raw/{k}.png","wb").write(data); print("ok",k,n,len(data),flush=True); ok=True
                else: print("noimg",k,n,ct,flush=True)
                break
            except urllib.error.HTTPError as e:
                print("err",k,n,e.code,flush=True)
                if e.code==404: break
                time.sleep(45)
        time.sleep(35)
        if ok: break
