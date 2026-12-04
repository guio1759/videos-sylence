import json,urllib.parse,urllib.request,sys,os
UA="VideosSylence/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"
db=json.load(open('/tmp/ovdb.json')) if os.path.exists('/tmp/ovdb.json') else {}
for q in sys.argv[1:]:
    api=f"https://api.openverse.org/v1/images/?q={urllib.parse.quote(q)}&license_type=commercial&source=wikimedia&page_size=12"
    try: res=json.loads(urllib.request.urlopen(urllib.request.Request(api,headers={"User-Agent":UA}),timeout=40).read())["results"]
    except Exception as e: print(q,'ERR',e); continue
    print("==",q)
    for r in res:
        db[r["id"][:8]]=r; print("  ",r["id"][:8],r["width"],r["height"],r["title"][:70],"|",(r.get("creator") or "")[:30])
json.dump(db,open('/tmp/ovdb.json','w'))
