import json, os, urllib.request, urllib.parse, time
K=open(os.path.expanduser("~/.secrets/pixabay_key")).read().strip(); H={"User-Agent":"Mozilla/5.0"}
Q={"mobi":"fiat mobi","hatch":"small hatchback car","kwid":"renault kwid","cg":"honda motorcycle street","iphone":"iphone pro max","ferrari":"ferrari 296","ferrari2":"ferrari","melao":"cantaloupe melon","melao2":"japanese melon","atum":"tuna market","atum2":"bluefin tuna","atum3":"fish market tokyo","nelore":"nelore","zebu":"zebu cattle brahman white","jatinho":"business jet","phenom":"embraer","falcon":"falcon 9 spacex","burj":"burj khalifa","a380":"airbus a380","porta":"aircraft carrier us navy","petro":"offshore oil platform","birkin":"hermes bag","bolsa":"luxury leather handbag","everest":"mount everest","balsa":"ferry port brazil santos","placa":"dubai luxury car","cafe":"coffee cherries","pao":"french bread roll","pao2":"pao frances","botijao":"gas cylinder","taca":"world cup trophy","cinema":"cinema audience","vitoria":"vitoria espirito santo","ipanema":"leblon ipanema","onibus":"bus sao paulo","metro":"metro sao paulo","bebe":"newborn hand","mamute":"mammoth","estadio":"soccer stadium crowd","jogador":"soccer player dribble","reais":"brazilian money real","moeda":"brazil coin real","tunel":"underwater tunnel","mansao":"mansion rio","favela":"brazil people street","iss":"international space station"}
R={}
for k,q in Q.items():
    h=json.loads(urllib.request.urlopen(urllib.request.Request(f"https://pixabay.com/api/?key={K}&q={urllib.parse.quote(q)}&per_page=10&safesearch=true&image_type=photo&orientation=horizontal",headers=H),timeout=60).read())["hits"]
    R[k]=[{x:y[x] for x in ("id","user","tags","largeImageURL","imageWidth","pageURL")} for y in h][:8]
    for n,x in enumerate(h[:8]):
        try: open(f"cand/F_{k}_{n}.jpg","wb").write(urllib.request.urlopen(urllib.request.Request(x["webformatURL"].replace("_640","_340"),headers=H),timeout=30).read())
        except Exception as e: print(k,n,e)
    print(k,len(h),end=" ",flush=True); time.sleep(.5)
json.dump(R,open("foto.json","w"),ensure_ascii=False,indent=1)
