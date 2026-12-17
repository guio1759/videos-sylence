import base64, json, os, sys, urllib.request, concurrent.futures as cf
acc=open(os.path.expanduser("~/.secrets/cf_account")).read().strip(); tok=open(os.path.expanduser("~/.secrets/cf_token")).read().strip()
STYLE=("dark graphic novel illustration, heavy ink shadows, painterly, cold deep blue night palette with sickly orange moonlight accents, "
       "eerie horror atmosphere, rural Brazilian old farm in Minas Gerais, empty scene with no people, no animals, no text, wide 16:9 composition. ")
DAY=("graphic novel illustration, fine ink linework with painterly shading, warm late afternoon light, slightly desaturated, ominous mood, rural Brazilian old farm in Minas Gerais, empty scene with no people, no animals, no text, wide 16:9 composition. ")
def gen(prompt,out,steps=8,day=False):
    url=f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-1-schnell"
    body=json.dumps({"prompt":(DAY if day else STYLE)+prompt,"steps":steps}).encode()
    req=urllib.request.Request(url,data=body,headers={"Authorization":f"Bearer {tok}","Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(req,timeout=120)); open(out,"wb").write(base64.b64decode(d["result"]["image"])); return out
P={
 "casa_noite":("an old whitewashed farmhouse with a red clay tile roof and a wooden porch at night, huge full moon above, dark trees around, dirt yard in the foreground",0),
 "casa_dia":("an old whitewashed farmhouse with a red clay tile roof and a wooden porch, a small wooden chicken coop to the side, dirt yard, green hills behind, afternoon",1),
 "cozinha":("inside a rustic farmhouse kitchen at night, a heavy closed wooden door in the center of the back wall with a thin gap of pale moonlight under it, an old wood-burning stove on the left, a wooden table, an oil lamp, deep shadows",0),
 "cerca":("an old wooden fence of a farm in the foreground center, green pasture and a dirt path behind it, hills, late afternoon",1),
 "galinheiro":("a destroyed small wooden chicken coop in a muddy farm yard at dawn, broken planks, scattered white feathers everywhere on the ground, grey cold morning light",1),
 "canavial":("the dark edge of a tall sugarcane field at night under a full moon, a narrow dirt path going into the cane, deep black shadows between the stalks, mist",0),
 "quarto":("a simple rural farmhouse bedroom at night, a small wooden window with old wooden shutters on the right wall with moonlight leaking through cracks, an old wooden dresser below the window, a narrow bed on the left, bare plaster walls",0),
 "portao":("an old wooden farm gate between two posts at the end of a dirt road, morning mist, barbed wire fence on both sides, pale sky",1),
 "serra":("a huge orange full moon rising behind dark mountain ridges, a lonely farmhouse with one lit window far in the valley, black silhouettes of trees",0),
 "janela_fora":("close view of a wooden window with closed old shutters on a whitewashed farmhouse wall at night, one shutter plank is loose, moonlight, dark",0),
}
with cf.ThreadPoolExecutor(4) as ex:
    fs={ex.submit(gen,p,f"bg/{k}.jpg",8,d):k for k,(p,d) in P.items() if not os.path.exists(f"bg/{k}.jpg")}
    for f in cf.as_completed(fs):
        try: print(f.result())
        except Exception as e: print("ERR",fs[f],e)
