"""Fotos do Commons quando a API dá 429 (17/12/2026): baixa a miniatura 1280 direto de upload.wikimedia.org (caminho pelo md5 do nome).
Uso (de /home/claude/em): python3 fotos_upl.py "chave=Nome do arquivo.jpg" ... ; depois fotos_cred.py com os mesmos args para crédito (lê a página HTML do arquivo)."""
import hashlib, sys, subprocess, urllib.parse, time
for arg in sys.argv[1:]:
    key, name = arg.split("=",1); name=name.replace(" ","_"); h=hashlib.md5(name.encode()).hexdigest()
    q=urllib.parse.quote(name)
    ext = ".jpg"
    url=f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/1280px-{q}"
    if name.lower().endswith(".tif"): url += ".jpg"
    r=subprocess.run(["curl","-s","-o",f"fotos/{key}.jpg","-w","%{http_code}","-A","EmpireMathBot/1.0 (https://github.com/guio1759/videos-sylence)",url],capture_output=True,text=True)
    print(key, r.stdout, url); time.sleep(1.5)
