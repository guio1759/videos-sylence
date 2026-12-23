import json, time, urllib.request, urllib.parse, sys
UA={"User-Agent":"RankeadoBR-shorts/1.0 (educational video; contact via github guio1759)"}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
T=["Forte dos Reis Magos","Ponte Newton Navarro","Centro Histórico de São Luís","Palácio dos Leões","Palmas (Tocantins)","Natal (Rio Grande do Norte)","São Luís (Maranhão)"]
done=False
for att in range(40):
    try:
        u="https://pt.wikipedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","titles":"|".join(T),"prop":"pageimages|images","piprop":"original|name","imlimit":"max","format":"json","redirects":1})
        d=json.loads(get(u)); json.dump(d,open("wm/pi.json","w"),ensure_ascii=False,indent=0); print("pi ok",flush=True); done=True; break
    except Exception as e:
        print(att,"err",e,flush=True); time.sleep(150)
