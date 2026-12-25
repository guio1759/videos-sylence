import re,html,urllib.request,urllib.parse,time,json,sys
UA={"User-Agent":"Mozilla/5.0 (RankeadoBR educational)"}
res=json.load(open('cand/arts.json'))
for arg in sys.argv[1:]:
    k,host,n=arg.split("|")
    u=f"https://{host}.wikipedia.org/wiki/"+urllib.parse.quote(n.replace(' ','_'))
    try: h=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read().decode()
    except Exception as e: print(k,n,"ERR",e); time.sleep(2); continue
    L=[]
    for m in re.finditer(r'<img[^>]*>',h):
        tag=m.group(0)
        s=re.search(r'src="(//[^"]+)"',tag); w=re.search(r'width="(\d+)"',tag)
        if not(s and w) or int(w.group(1))<100 or 'svg' in s.group(1).lower(): continue
        f=re.search(r'/thumb/./../([^/]+)/',s.group(1)) or re.search(r'/commons/./../([^/?]+)',s.group(1))
        L.append((n,urllib.parse.unquote(f.group(1)) if f else "?",s.group(1)))
    res.setdefault(k,[]).extend(L)
    print(k,n,[b for a,b,c in L[:10]])
    time.sleep(2)
json.dump(res,open('cand/arts.json','w'),ensure_ascii=False,indent=0)
