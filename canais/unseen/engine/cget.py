import hashlib,sys,urllib.request,urllib.parse,time,os
UA="VideosSylence/1.0 (https://github.com/guio1759/videos-sylence) python-urllib"
def url(name,w=None):
    n=name.replace(" ","_"); h=hashlib.md5(n.encode()).hexdigest(); q=urllib.parse.quote(n)
    if w: return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}"+(".jpg" if n.lower().endswith((".tif",".tiff",".pdf")) else "")
    return f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"
def get(name,out,w=1280):
    for u in ([url(name,w)] if w else [])+[url(name)]:
        for k in range(3):
            try:
                d=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=60).read(); open(out,"wb").write(d); return u
            except urllib.error.HTTPError as e:
                if e.code==429: time.sleep(10*(k+1)); continue
                print(e.code,u); break
    return None
if __name__=="__main__":
    print(get(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 1280))
