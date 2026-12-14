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
 "telhado":"exterior of an old whitewashed rural farmhouse at night seen from the dirt yard, close view of the plain white wall with a closed wooden window shutter on the left side, the straight edge of a red clay tile roof running horizontally across the upper third of the image, dark blue night sky with a full moon above the roof, empty",
 "quarto_telha":"inside a simple rural farmhouse bedroom at night, camera looking straight up at the ceiling from below, exposed red clay roof tiles laid in rows on wooden rafters and a thick central wooden beam, no ceiling lining, thin moonlight coming through gaps between tiles",
 "mangueira":"a huge old mango tree in a farmhouse dirt yard at night, dense dark green leaves and thick twisted trunk in the center, moonlight from behind, an old wooden fence, empty",
}
with cf.ThreadPoolExecutor(3) as ex:
    fs={ex.submit(gen,p,f"bg/{k}.jpg"):k for k,p in P.items() if not os.path.exists(f"bg/{k}.jpg")}
    for f in cf.as_completed(fs):
        try: print(f.result())
        except Exception as e: print("ERR",fs[f],e)
