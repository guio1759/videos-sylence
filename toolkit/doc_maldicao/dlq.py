# fila: queue.txt linhas "key|Arquivo.jpg|credito". baixa 1 por ~65 s via en.wikipedia Special:Redirect (500 px)
import json,os,subprocess,time,urllib.parse
D="/home/claude/long13/fotos"; os.makedirs(D,exist_ok=True)
CF=D+"/creditos.json"
while True:
    cr=json.load(open(CF)) if os.path.exists(CF) else {}
    todo=[l.strip().split("|") for l in open("/home/claude/long13/queue.txt") if l.strip() and not l.startswith("#")]
    todo=[t for t in todo if t[0]+".jpg" not in cr]
    if not todo:
        if os.path.exists("/home/claude/long13/queue.stop"): break
        time.sleep(20); continue
    key,fn,c=todo[0][:3]; w=todo[0][3] if len(todo[0])>3 else "500"
    u=f"https://en.wikipedia.org/wiki/Special:Redirect/file/{urllib.parse.quote(fn)}?width={w}"
    out=f"/home/claude/long13/tmp_dl.bin"; final=f"{D}/{key}.jpg"
    code=subprocess.run(["curl","-sL","-m","90","-A","SylenceVideos/1.0 (educational; contact via github guio1759)","-o",out,"-w","%{http_code}",u],capture_output=True,text=True).stdout
    typ=subprocess.run(["file","-b",out],capture_output=True,text=True).stdout if os.path.exists(out) else ""
    print(time.strftime("%H:%M:%S"),key,code,typ[:40],flush=True)
    if code=="200" and ("JPEG" in typ or "PNG" in typ or "image" in typ):
        os.replace(out,final); cr[key+".jpg"]={"file":final,"title":fn,"credit":c,"page":"https://commons.wikimedia.org/wiki/File:"+fn.replace(' ','_')}
        json.dump(cr,open(CF,"w"),ensure_ascii=False,indent=1)
    elif code=="404": 
        cr[key+".jpg"]={"missing":True,"title":fn}; json.dump(cr,open(CF,"w"),ensure_ascii=False,indent=1)
    time.sleep(65)
