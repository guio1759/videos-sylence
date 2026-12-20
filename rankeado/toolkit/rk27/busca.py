import json,urllib.request,urllib.parse,time,sys
UA={"User-Agent":"RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"}
for q in sys.argv[1:]:
  for i in range(5):
    try:
      u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","list":"search","srnamespace":6,"srlimit":15,"srsearch":q})
      d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()); break
    except Exception as e: print("err",e); time.sleep(30)
  print("==",q); [print("  ",x["title"]) for x in d.get("query",{}).get("search",[])]
  time.sleep(3)
