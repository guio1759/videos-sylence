import json,urllib.request,urllib.parse,time,sys
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"}
T=["El Alto","Potosí","Shigatse","Juliaca","Puno","Oruro","Lhasa","La Paz","Cusco","Shangri-La City","La Rinconada, Peru","Pico da Neblina","Mi Teleférico","Potala Palace","Cerro Rico","Tashilhunpo Monastery","Oruro Carnival"]
for i in range(10):
  try:
    u="https://en.wikipedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","prop":"pageimages|images","piprop":"name","imlimit":"max","redirects":1,"titles":"|".join(T)})
    d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()); break
  except Exception as e: print("err",e); time.sleep(60)
out={}
for p in d["query"]["pages"].values():
  out[p["title"]]={"pi":p.get("pageimage"),"imgs":[x["title"] for x in p.get("images",[]) if x["title"].lower().endswith((".jpg",".jpeg"))]}
json.dump(out,open("cands.json","w"),ensure_ascii=False,indent=1)
for k,v in out.items(): print(k,"|",v["pi"],"|",v["imgs"][:12])
