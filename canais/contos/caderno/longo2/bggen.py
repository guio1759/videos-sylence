import base64, json, os, sys, urllib.request, concurrent.futures as cf
acc=open(os.path.expanduser("~/.secrets/cf_account")).read().strip(); tok=open(os.path.expanduser("~/.secrets/cf_token")).read().strip()
STYLE=("detailed graphic novel illustration, fine ink linework with painterly shading, warm muted brown and amber palette, "
       "cinematic moody lighting, rural Brazilian old farmhouse in Minas Gerais, empty scene with no people, no animals, no text, wide 16:9 composition. ")
def gen(prompt,out,steps=8):
    url=f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-1-schnell"
    body=json.dumps({"prompt":STYLE+prompt,"steps":steps}).encode()
    req=urllib.request.Request(url,data=body,headers={"Authorization":f"Bearer {tok}","Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(req,timeout=120)); open(out,"wb").write(base64.b64decode(d["result"]["image"])); return out
P={
 "porta_aberta":"view from inside a dark bedroom at night looking at a wide open doorway in the exact center of the image, tall dark rectangular doorway opening onto a pitch black hallway, plain wooden walls on both sides, wooden floor, symmetrical composition, empty",
 "parede":"a plain old whitewashed plaster wall in a rural farmhouse hallway at night, a bare light bulb hanging from the ceiling at the top center lighting the wall with a warm cone of light, wooden baseboard and floor at the bottom, empty and simple, front view",
 "corredor2":"a long straight narrow farmhouse hallway at night seen from one end, symmetrical one point perspective, a single bare light bulb hanging from the ceiling far at the other end making a pool of warm light on the wooden floor, plain dark wooden walls, empty",
 "cozinha_porta":"an old farmhouse kitchen at night, a wooden back door in the center of the back wall standing half open to the dark yard, moonlight coming through the gap, wood stove on the side, empty",
}
with cf.ThreadPoolExecutor(4) as ex:
    fs={ex.submit(gen,p,f"bg/{k}.jpg"):k for k,p in P.items() if not os.path.exists(f"bg/{k}.jpg")}
    for f in cf.as_completed(fs):
        try: print(f.result())
        except Exception as e: print("ERR",fs[f],e)
