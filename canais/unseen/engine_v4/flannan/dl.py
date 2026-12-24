import hashlib,urllib.parse,urllib.request,sys,time
UA="VideosSylence/1.0 (https://github.com/guio1759/videos-sylence)"
for a in sys.argv[1:]:
    k,f=a.split('=',1); n=f.replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest(); q=urllib.parse.quote(n)
    for w in (960,1280,500):
        u=f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}"
        try: d=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=40).read(); open(f"img/{k}.jpg","wb").write(d); print("ok",k,w,len(d)); break
        except Exception as e: print("x",k,w,e); time.sleep(5)
    time.sleep(3)
