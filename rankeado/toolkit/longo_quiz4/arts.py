# raspa as imagens dos artigos da en.wikipedia (HTML responde quando a API dá 429)
import re,urllib.request,urllib.parse,time,json,sys,os
from itens import IT
UA={"User-Agent":"Mozilla/5.0 (RankeadoBR educational)"}
res=json.load(open('cand.json')) if os.path.exists('cand.json') else {}
for k,(lab,t) in IT.items():
    if k in res and res[k]: continue
    u="https://en.wikipedia.org/wiki/"+urllib.parse.quote(t.replace(' ','_'))
    for tent in range(3):
        try: h=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read().decode(); break
        except Exception as e: print(k,"ERR",e); h=""; time.sleep(20)
    out=[]
    for m in re.finditer(r'<img[^>]*>',h):
        tag=m.group(0); s=re.search(r'src="(//[^"]+)"',tag); w=re.search(r'width="(\d+)"',tag)
        if not(s and w) or int(w.group(1))<120 or '.svg' in s.group(1).lower(): continue
        f=re.search(r'/commons/thumb/./../([^/]+)/',s.group(1)) or re.search(r'/commons/./../([^/?]+)$',s.group(1))
        if f: out.append(urllib.parse.unquote(f.group(1)))
    res[k]=list(dict.fromkeys(out))[:10]; print(k,res[k][:5],flush=True); time.sleep(1.5)
json.dump(res,open('cand.json','w'),ensure_ascii=False,indent=0)
