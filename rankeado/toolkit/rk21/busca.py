import json,urllib.request,urllib.parse,sys
UA={"User-Agent":"RankeadoBR/1.0 (github guio1759/videos-sylence)"}
for q in sys.argv[1:]:
    u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","list":"search","srnamespace":6,"srlimit":12,"srsearch":q})
    d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read())
    print("==",q); [print("  ",r["title"]) for r in d["query"]["search"]]
