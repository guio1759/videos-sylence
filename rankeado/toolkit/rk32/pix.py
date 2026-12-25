import json,urllib.request,urllib.parse,sys,os
K=open(os.path.expanduser('~/.secrets/pixabay_key')).read().strip()
for q in sys.argv[1:]:
    u="https://pixabay.com/api/?"+urllib.parse.urlencode({"key":K,"q":q,"image_type":"photo","per_page":30,"lang":"pt"})
    r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60))
    print("##",q,r["totalHits"])
    for h in r["hits"][:20]: print(h["id"],h["imageWidth"],h["imageHeight"],"|",h["tags"],"|",h["pageURL"])
