import re,html,urllib.request,urllib.parse,time,json,sys
T={"santarita":["Estátua de Santa Rita de Cássia","Santa Cruz (Rio Grande do Norte)"],
"crato":["Estátua de Nossa Senhora de Fátima (Crato)","Crato (Ceará)"],
"aparecida":["Estátua de Nossa Senhora Aparecida","Santuário Nacional de Nossa Senhora da Conceição Aparecida"],
"protetor":["Cristo Protetor","Encantado (Rio Grande do Sul)"],
"eloi":["Elói Mendes"],
"redentor":["Cristo Redentor"],
"freibruno":["Frei Bruno","Joaçaba"],
"colatina":["Colatina"],
"buda":["Mosteiro Zen Morro da Vargem","Ibiraçu"],
"cristoluz":["Cristo Luz","Balneário Camboriú"]}
UA={"User-Agent":"Mozilla/5.0 (RankeadoBR educational)"}
res={}
for k,ns in T.items():
  res[k]=[]
  for n in ns:
    u="https://pt.wikipedia.org/wiki/"+urllib.parse.quote(n.replace(' ','_'))
    try: h=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read().decode()
    except Exception as e: print(k,n,"ERR",e); continue
    for m in re.finditer(r'<img[^>]*>',h):
        tag=m.group(0)
        s=re.search(r'src="(//[^"]+)"',tag); w=re.search(r'width="(\d+)"',tag)
        if not(s and w) or int(w.group(1))<100 or 'svg' in s.group(1).lower(): continue
        f=re.search(r'/thumb/./../([^/]+)/',s.group(1)) or re.search(r'/commons/./../([^/?]+)',s.group(1))
        res[k].append((n,urllib.parse.unquote(f.group(1)) if f else "?",s.group(1)))
    time.sleep(1)
  print(k,[(a,b) for a,b,c in res[k][:12]])
json.dump(res,open('cand/arts.json','w'),ensure_ascii=False,indent=0)
