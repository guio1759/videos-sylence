import json,os,sys,urllib.parse,urllib.request,time
def get(u):
    for a in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60).read()
        except Exception as e: print("retry",e); time.sleep(20)
    raise SystemExit("fail")
k=open(os.path.expanduser("~/.secrets/pixabay_key")).read().strip()
Q={"recife":"Recife","salvador":"Salvador Bahia","vitoria":"Vitória Espírito Santo","saopaulo":"São Paulo city","rio":"Rio de Janeiro","joaopessoa":"João Pessoa","natal":"Natal Rio Grande do Norte","saoluis":"São Luís Maranhão","belem":"Belém Pará","manaus":"Manaus","palmas":"Palmas Tocantins"}
meta={}
for q0,q in Q.items():
    if len(sys.argv)>1 and q0 not in sys.argv[1:]: continue
    d=json.loads(get(f"https://pixabay.com/api/?key={k}&q={urllib.parse.quote(q)}&image_type=photo&safesearch=true&per_page=10"))
    for i,h in enumerate(d.get("hits",[])[:10]):
        o=f"cand/{q0}_{i}.jpg"; open(o,"wb").write(get(h["webformatURL"])); time.sleep(1.5)
        meta[f"{q0}_{i}"]={"page":h["pageURL"],"large":h["largeImageURL"],"tags":h["tags"],"w":h["imageWidth"],"h":h["imageHeight"]}
    print(q0,len(d.get("hits",[])))
old=json.load(open("cand/pix.json")) if os.path.exists("cand/pix.json") else {}
old.update(meta); json.dump(old,open("cand/pix.json","w"),indent=0)
