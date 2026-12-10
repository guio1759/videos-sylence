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
 "janela":"inside a dark rural bedroom at night, close view of a closed old wooden window with four glass panes in the center of the wall, outside through the glass a dark misty pasture under moonlight, wooden wall, deep blue night shadows",
 "pasto":"a foggy cow pasture at night in rural Minas Gerais, barbed wire fence, a lonely dead tree, thick white mist close to the ground, old farmhouse with one lit window far away, moonlight, eerie",
 "hospital":"an empty hospital corridor at night in a small Brazilian town, pale green walls, fluorescent ceiling lights, a nurse station counter, wheelchair, cold light",
}
with cf.ThreadPoolExecutor(4) as ex:
    fs={ex.submit(gen,p,f"bg/{k}.jpg"):k for k,p in P.items() if not os.path.exists(f"bg/{k}.jpg")}
    for f in cf.as_completed(fs):
        try: print(f.result())
        except Exception as e: print("ERR",fs[f],e)
