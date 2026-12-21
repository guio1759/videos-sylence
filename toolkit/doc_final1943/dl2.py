import json,os,subprocess,time,urllib.parse,re,html
D="/home/claude/f43/fotos"; CF=D+"/creditos.json"; UA="SylenceVideos/1.0 (educational; https://github.com/guio1759/videos-sylence)"
Q=[l.strip().split("|") for l in open("queue.txt") if l.strip()]
def get(u,out): return subprocess.run(["curl","-sL","-m","90","-A",UA,"-o",out,"-w","%{http_code}",u],capture_output=True,text=True).stdout
def clean(s): s=re.sub(r"<[^>]+>","",html.unescape(s or "")); return re.sub(r"\s+"," ",s).strip()
for key,fn in Q:
    cr=json.load(open(CF))
    if key in cr and os.path.exists(f"{D}/{key}.jpg"): continue
    ok=False
    for w in (960,500,330):
        c=get(f"https://en.wikipedia.org/wiki/Special:Redirect/file/{urllib.parse.quote(fn)}?width={w}","/tmp/dl.bin")
        typ=subprocess.run(["file","-b","/tmp/dl.bin"],capture_output=True,text=True).stdout
        print(key,w,c,typ[:25],flush=True)
        if c=="200" and ("JPEG" in typ or "PNG" in typ): subprocess.run(["convert","/tmp/dl.bin","-quality","92",f"{D}/{key}_img.jpg"]); ok=True; break
        time.sleep(8)
    if not ok: continue
    cred=None
    for k in range(3):
        api="https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=extmetadata&titles="+urllib.parse.quote("File:"+fn)
        if get(api,"/tmp/meta.json")=="200":
            pg=list(json.load(open("/tmp/meta.json"))["query"]["pages"].values())[0]; md=pg["imageinfo"][0]["extmetadata"]
            cred=f"Foto: {clean(md.get('Artist',{}).get('value',''))[:40]} / Wikimedia Commons, {clean(md.get('LicenseShortName',{}).get('value',''))}"; break
        time.sleep(20)
    print(key,cred,flush=True)
    if cred:
        os.replace(f"{D}/{key}_img.jpg",f"{D}/{key}.jpg"); cr=json.load(open(CF)); cr[key]={"file":fn,"credit":cred,"page":"https://commons.wikimedia.org/wiki/File:"+fn}; json.dump(cr,open(CF,"w"),ensure_ascii=False,indent=1)
    time.sleep(5)
