import json, urllib.request, urllib.parse, os, time, sys
KEY = open(os.path.expanduser("~/.secrets/pixabay_key")).read().strip()
QQ = {"BRA":"christ the redeemer rio","ARG":"obelisco buenos aires","URY":"palacio salvo montevideo","CHL":"moai easter island","COL":"cartagena old town",
"MEX":"chichen itza","USA":"statue of liberty","CAN":"moraine lake","PRT":"belem tower lisbon","ESP":"sagrada familia","FRA":"eiffel tower",
"ITA":"colosseum rome","DEU":"brandenburg gate","GBR":"big ben london","NLD":"kinderdijk windmills","BEL":"atomium","HRV":"dubrovnik",
"CHE":"matterhorn","NOR":"geirangerfjord","RUS":"saint basil cathedral moscow","TUR":"cappadocia balloons","EGY":"giza pyramids",
"MAR":"hassan ii mosque","NGA":"abuja nigeria","ZAF":"table mountain cape town","SAU":"alula saudi","IND":"taj mahal","CHN":"great wall of china",
"JPN":"mount fuji","KOR":"gyeongbokgung","AUS":"sydney opera house","JAM":"dunns river falls jamaica","NEB":"pico da neblina"}
meta = json.load(open("fotos/meta.json")) if os.path.exists("fotos/meta.json") else {}
for k, q in QQ.items():
    if len(sys.argv) > 1 and k not in sys.argv[1:]: continue
    u = "https://pixabay.com/api/?" + urllib.parse.urlencode({"key": KEY, "q": q, "image_type": "photo", "orientation": "horizontal", "per_page": 6, "safesearch": "true"})
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))
    hs = d.get("hits", [])
    os.makedirs(f"cand/{k}", exist_ok=True)
    for j, h in enumerate(hs[:4]):
        b = urllib.request.urlopen(urllib.request.Request(h["largeImageURL"], headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read()
        open(f"cand/{k}/{j}.jpg", "wb").write(b)
        meta.setdefault("_cand", {})[f"{k}/{j}"] = {"tags": h["tags"], "user": h["user"], "page": h["pageURL"]}
    print(k, len(hs), [h["tags"][:40] for h in hs[:4]], flush=True); time.sleep(1)
json.dump(meta, open("fotos/meta.json", "w"), ensure_ascii=False, indent=1)
