import time,urllib.request,json,os,subprocess
UA="VideosSylence/1.0 (https://github.com/guio1759/videos-sylence)"


F={"rocha":("e/e3/Marcos-Rocha-Palmeiras-Sao-Paulo-ago24.jpg","a/a4/Marcos-Rocha-Palmeiras-Juventude-jun24.jpg","CC BY-SA 4.0","NullReason"),
"ze":(None,"5/50/Z%C3%A9_Roberto_BARCELONA-PALMEIRAS_%2835588061722%29_%28cropped%29.jpg","CC BY-SA 2.0","Agencia de Noticias ANDES"),
"melo":(None,"3/33/Felipe-melo-palmeiras-out2019.png","CC BY-SA 4.0","Sepguilherme"),
"barrios":(None,"2/2a/BARCELONA-GREMIO_%28Lucas_Barrios%29.jpg","CC BY-SA 2.0","Agencia de Noticias ANDES")}
cred={}
cred=json.load(open("img/creditos.json"))
for k,(_,p,lic,au) in F.items():
    if k in ("rocha","ze"): continue
    name=p.split("/")[-1]
    u="https://commons.wikimedia.org/wiki/Special:Redirect/file/"+name+("?width=330" if k=="melo" else "?width=500")
    for t in range(5):
        try:
            data=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=60).read()
            open(f"img/{k}.jpg" if not name.endswith(".png") else f"img/{k}.png","wb").write(data); print("ok",k,len(data),flush=True); break
        except Exception as e: print("retry",k,e,flush=True); time.sleep(60)
    cred[k]=["File:"+urllib.request.unquote(name),lic,au]
    json.dump(cred,open("img/creditos.json","w"),ensure_ascii=False,indent=1)
    time.sleep(60)
