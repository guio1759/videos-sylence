import json,urllib.request,urllib.parse,sys,time
for q in sys.argv[1:]:
    u="https://api.openverse.org/v1/images/?"+urllib.parse.urlencode({"q":q,"page_size":12})
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"RankeadoBR/1.0"}),timeout=60))
        print("##",q,r.get("result_count"))
        for x in r["results"]: print(x["id"],x.get("width"),x.get("height"),x["source"],x["license"],"|",x["title"][:70],"|",x.get("creator"),"|",x["foreign_landing_url"])
    except Exception as e: print("##",q,"ERR",e)
    time.sleep(3)
