import re,html,urllib.request,urllib.parse,time,json,sys
T={"tumucumaque":"Parque Nacional Montanhas do Tumucumaque","jau":"Parque Nacional do Jaú","neblina":"Parque Nacional do Pico da Neblina","juruena":"Parque Nacional do Juruena","mapinguari":"Parque Nacional Mapinguari","amazonia":"Parque Nacional da Amazônia","campos":"Parque Nacional dos Campos Amazônicos","acari":"Parque Nacional do Acari","jamanxim":"Parque Nacional do Jamanxim","divisor":"Parque Nacional da Serra do Divisor","iguacu":"Parque Nacional do Iguaçu"}
UA={"User-Agent":"Mozilla/5.0 (RankeadoBR educational)"}
res={}
for k,n in T.items():
    u="https://pt.wikipedia.org/wiki/"+urllib.parse.quote(n.replace(' ','_'))
    try: h=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read().decode()
    except Exception as e: print(k,"ERR",e); continue
    imgs=[]
    for m in re.finditer(r'<img[^>]*>',h):
        tag=m.group(0)
        s=re.search(r'src="(//[^"]+)"',tag); w=re.search(r'width="(\d+)"',tag); hh=re.search(r'height="(\d+)"',tag)
        if not(s and w and hh): continue
        if int(w.group(1))<120 or 'svg' in s.group(1).lower(): continue
        f=re.search(r'/thumb/./../([^/]+)/',s.group(1)) or re.search(r'/commons/./../([^/?]+)',s.group(1))
        imgs.append((urllib.parse.unquote(f.group(1)) if f else "?",s.group(1),int(w.group(1)),int(hh.group(1))))
    am=re.search(r'([\d\.  ]+,?\d*)\s*(ha|hectares|km²|km2)',re.sub('<[^>]+>','',h))
    res[k]={"url":u,"imgs":imgs[:10]}
    print(k,len(imgs),[i[0] for i in imgs[:8]])
    time.sleep(1)
json.dump(res,open('cand/arts.json','w'),ensure_ascii=False,indent=0)
