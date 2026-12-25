import re,json,urllib.request,urllib.parse,time,html,sys,os,hashlib
UA={"User-Agent":"Mozilla/5.0 (RankeadoBR educational)","Referer":"https://pt.wikipedia.org/"}
PICK=json.loads(sys.argv[1])
meta=json.load(open('fotos/meta.json')) if os.path.exists('fotos/meta.json') else {}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
for k,f in PICK.items():
    f=f.replace(' ','_'); md=hashlib.md5(f.encode()).hexdigest(); p=f"{md[0]}/{md[:2]}/{urllib.parse.quote(f)}"
    ok=False
    for w in (1280,960,500):
        for host in ("thumb.wikimedia.org","upload.wikimedia.org"):
            u=f"https://{host}/wikipedia/commons/thumb/{p}/{w}px-{urllib.parse.quote(f)}"
            try:
                b=get(u); open(f"fotos/{k}.jpg","wb").write(b); print(k,w,host,len(b)); ok=True; break
            except Exception as e: print(k,w,host,e); time.sleep(2)
        if ok: break
    try:
        h=get("https://pt.wikipedia.org/wiki/Ficheiro:"+urllib.parse.quote(f)).decode()
        def fld(key):
            mm=re.search(r'id="'+key+r'"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>',h,re.S)
            return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',mm.group(1)))).strip() if mm else ""
        lic=re.search(r'class="licensetpl_short"[^>]*>([^<]*)',h)
        meta[k]={"file":f,"artist":fld("fileinfotpl_aut")[:120],"license":lic.group(1) if lic else "?","page":"https://commons.wikimedia.org/wiki/File:"+f}
        print("  ",meta[k]["artist"][:70],"|",meta[k]["license"])
    except Exception as e: print("cred err",k,e)
    time.sleep(2)
json.dump(meta,open('fotos/meta.json','w'),ensure_ascii=False,indent=1)
