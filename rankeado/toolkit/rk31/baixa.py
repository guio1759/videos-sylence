import re,json,urllib.request,urllib.parse,time,html,sys
UA={"User-Agent":"Mozilla/5.0 (RankeadoBR educational)","Referer":"https://pt.wikipedia.org/"}
res=json.load(open('cand/arts.json'))
PICK={"tumucumaque":"Oyapock_maripa_falls_tree.jpg","jau":"Rio_Espelho.jpg","jau2":"Floresta_Alagada_-_Parque_Nacional_do_Jaú.jpg","jau3":"Jau_National_Park.jpg","neblina":"Pico_da_Neblina.jpg","juruena":"PNJu0585.JPG","amazonia":"Parque-nacional-da-amazonia-7.jpg","jamanxim":"Parque_Nacional_Jamanxim.jpg","divisor":"Serra_do_Divisor_01.jpg","iguacu":"CataratasdeIguazu.JPG","mapinguari":"Amazônia_e_o_Rio_Madeira.JPG","campos":"Flooded_Forest.jpg"}
meta=json.load(open('fotos/meta.json')) if len(sys.argv)>1 else {}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
for k,f in PICK.items():
    src=None
    for kk,v in res.items():
        for i in v["imgs"]:
            if i[0]==f: src=i[1]
    if not src: print(k,"nosrc"); continue
    m=re.search(r'//[^/]+/wikipedia/commons/thumb/(./../)([^/]+)/',src)
    ok=False
    for w in (1280,960,500):
        if m: u=f"https://thumb.wikimedia.org/wikipedia/commons/thumb/{m.group(1)}{m.group(2)}/{w}px-{m.group(2)}"
        else: u="https:"+src
        try:
            b=get(u); open(f"cand/{k}.jpg","wb").write(b); print(k,w,len(b)); ok=True; break
        except Exception as e: print(k,w,e); time.sleep(3)
    # credito
    try:
        h=get("https://pt.wikipedia.org/wiki/Ficheiro:"+urllib.parse.quote(f)).decode()
        def fld(key):
            mm=re.search(r'id="'+key+r'"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>',h,re.S)
            return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',mm.group(1)))).strip() if mm else ""
        lic=re.search(r'class="licensetpl_short"[^>]*>([^<]*)',h)
        meta[k]={"file":f,"artist":fld("fileinfotpl_aut")[:120],"license":lic.group(1) if lic else "?","src":"Commons","page":"https://commons.wikimedia.org/wiki/File:"+f.replace(' ','_')}
        print("  ",meta[k]["artist"][:60],"|",meta[k]["license"])
    except Exception as e: print("cred err",e)
    time.sleep(2)
json.dump(meta,open('fotos/meta.json','w'),ensure_ascii=False,indent=1)
