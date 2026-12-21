import base64, json, os, sys, urllib.request, concurrent.futures as cf
acc=open(os.path.expanduser("~/.secrets/cf_account")).read().strip(); tok=open(os.path.expanduser("~/.secrets/cf_token")).read().strip()
ST=("graphic novel illustration, fine ink linework with rich painterly shading, muted colors, ominous horror mood, old Brazilian countryside house, empty scene, no people, no text, ")
P={
 "fachada":"an old two-window colonial house with faded blue door and clay tile roof at the end of a red dirt road, bare trees on both sides, hot bright afternoon, wide foreground of dirt road",
 "sala":"interior of an old living room, straight frontal view of a large EMPTY bare plaster back wall in the center, dark wooden plank floor filling the bottom half, a tall window with thin curtains on the far left, an old armchair in the far right corner, dim light",
 "corredor":"narrow long hallway of an old house, bare plaster wall with peeling wallpaper seen straight from the front, wainscot of dark wood in the lower part, dim light",
 "quarto":"interior of a small old bedroom seen from the bed, straight frontal view of a wide OPEN doorway in the center of the back wall leading to a pitch black corridor, wooden floor, small dresser on the left, dim night",
 "cozinha":"interior of an old farmhouse kitchen in the morning, straight frontal view, bright sunny window in the center of the back wall, blue painted cupboards, shelves with pots, plain wall, warm golden sunlight",
 "ceu":"huge dark storm clouds over a lonely old house on a hill with one lit window, violent night storm, deep blue and purple",
}
def gen(k,i):
    out=f"bg/{k}_{i}.jpg"
    if os.path.exists(out): return out
    body=json.dumps({"prompt":ST+P[k],"steps":8}).encode()
    req=urllib.request.Request(f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-1-schnell",data=body,headers={"Authorization":f"Bearer {tok}","Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(req,timeout=120)); open(out,"wb").write(base64.b64decode(d["result"]["image"])); return out
with cf.ThreadPoolExecutor(4) as ex:
    fs=[ex.submit(gen,k,i) for k in P for i in range(3)]
    for f in fs:
        try: print(f.result())
        except Exception as e: print("ERR",str(e)[:200])
