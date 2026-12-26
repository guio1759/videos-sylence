import json, os, re, urllib.request, urllib.parse
from roteiro import S
H={"User-Agent":"Mozilla/5.0"}; K=open(os.path.expanduser("~/.secrets/pixabay_key")).read().strip()
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=200).read()
NASA={"sls":"SLS_MAF_20260401_ArtemisIILaunch_08","sls1":"SLS_MAF_20260401_ArtemisIILaunch_01","sls2":"KSC-04012026-Artemis II_Launch-1","lua":"art002e021278","lua2":"art002e015231","webb":"by-the-dozen-nasas-james-webb-space-telescope-mirrors_23607727573_o","webb2":"GSFC_20171208_Archive_e000495","iss":"iss066e080432","iss2":"iss072e316172","iss3":"iss072e316115","f9":"NHQ202409270001","f9b":"NHQ202409270002","campo":"webb_first_deep_field"}
vk=json.load(open("pix.json")); fk=json.load(open("foto.json")); cred=json.load(open("cred.json")) if os.path.exists("cred.json") else {}
cenas=[x[1] for s in S for x in s[2]]+["n:"+k for k in NASA]+["f:reais_7","v:cidade_4","f:moeda_0","f:nelore_6","f:burj_6"]
for c in dict.fromkeys(cenas):
    t,k=c.split(":"); 
    if t=="v":
        a,n=k.rsplit("_",1); x=vk[a][int(n)]; o=f"vid/{k}.mp4"
        if not os.path.exists(o): open(o,"wb").write(g(x["url"]))
        cred[c]=dict(user=x["user"],id=x["id"],tags=x["tags"],dur=x["dur"],w=x["w"],h=x["h"])
    elif t=="f":
        a,n=k.rsplit("_",1); x=fk[a][int(n)]; o=f"fotos/{k}.jpg"
        if not os.path.exists(o): open(o,"wb").write(g(x["largeImageURL"]))
        cred[c]=dict(user=x["user"],id=x["id"],tags=x["tags"])
    elif t=="n" and k in NASA:
        o=f"fotos/{k}.jpg"; i=NASA[k]
        if not os.path.exists(o):
            L=[y["href"] for y in json.loads(g("https://images-api.nasa.gov/asset/"+urllib.parse.quote(i)))["collection"]["items"]]; L=[y for y in L if re.search("jpe?g$",y,re.I)]
            u=next((y for y in L if "~large" in y),None) or next((y for y in L if "~orig" in y),L[0]); open(o,"wb").write(g(urllib.parse.quote(u.replace("http://","https://"),safe=":/~%")))
        cred[c]=dict(user="NASA",id=i)
json.dump(cred,open("cred.json","w"),ensure_ascii=False,indent=0)
for c,v in cred.items(): print(c,v.get("tags","")[:70],v.get("dur",""),v.get("w",""),v.get("h",""))
