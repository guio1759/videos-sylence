import json,sys,time,urllib.request,urllib.parse
UA="VideosSylence/1.0 (https://github.com/guio1759/videos-sylence)"
def api(params):
    u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(params,format="json"))
    for k in range(6):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=40))
        except Exception as e: time.sleep(8*(k+1))
    return {}
def search(q,n=10):
    d=api({"action":"query","generator":"search","gsrnamespace":6,"gsrlimit":n,"gsrsearch":q,"prop":"imageinfo","iiprop":"url|size|extmetadata"})
    out=[]
    for p in (d.get("query",{}).get("pages",{}) or {}).values():
        ii=p.get("imageinfo",[{}])[0]; m=ii.get("extmetadata",{})
        lic=m.get("LicenseShortName",{}).get("value","?"); out.append((p["title"],ii.get("width"),ii.get("height"),lic))
    return out
if __name__=="__main__":
    for q in sys.argv[1:]:
        print("==",q)
        for r in search(q): print("  ",r)
        time.sleep(3)
