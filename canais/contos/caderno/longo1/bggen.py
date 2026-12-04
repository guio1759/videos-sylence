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
 "quarto_noite":"a simple bedroom at night, single bed with a crumpled blanket on the right, wooden nightstand with a small digital alarm clock, closed wooden door in the center back wall, small window with moonlight on the left, wooden floor, deep blue night shadows",
 "cozinha_dia":"an old farmhouse kitchen in the morning, wood-burning stove, old cabinets, wooden table with chairs, window with sunlight, coffee pot, rosary hanging on the wall, warm daylight",
 "cozinha_noite":"an old farmhouse kitchen at night, wood-burning stove, wooden table, a single candle on the table, window with darkness outside, dark shadows, faint amber light",
 "sala_espelho":"old farmhouse living room, a tall mirror on the wall covered by a white cloth, old sofa, framed saint pictures, rosary on the wall, dim lamp light, dusty",
 "corredor":"a long narrow dark hallway inside an old farmhouse at night, doors on both sides, at the far end a doorway to a kitchen with faint light, wooden floor, very dark and eerie",
 "porta_quarto":"close view of a closed old wooden bedroom door from inside a dark room at night, a thin strip of warm light under the door, eerie",
 "banheiro_porta":"a closed old bathroom door seen from inside a small tiled bathroom, light coming under the door, old sink, dim lamp",
 "quintal":"the front yard of an old simple farmhouse in rural Minas Gerais, red tiled roof, a small wooden dog house, clothesline with clothes, mango tree, dirt ground, overcast cloudy sky",
 "estrada":"a dirt road in rural Minas Gerais leading to an old farmhouse in the distance, rolling hills, overcast rainy day, puddles, fence posts",
 "zefa":"interior of a small humble house of an old Brazilian folk healer, altar with saint statues and lit candles, bundles of dried herbs hanging, rosaries, wooden window closed, warm candlelight and deep shadows",
 "quarto_mae":"a bedroom of an adult woman at night, double bed with floral sheets, wardrobe, old framed photos on the dresser, dark, faint moonlight from window",
 "tempestade":"exterior of an old farmhouse at night during a violent thunderstorm, heavy rain, lightning in the sky, dark trees bending in the wind",
}
with cf.ThreadPoolExecutor(4) as ex:
    fs={ex.submit(gen,p,f"bg/{k}.jpg"):k for k,p in P.items() if not os.path.exists(f"bg/{k}.jpg")}
    for f in cf.as_completed(fs):
        try: print(f.result())
        except Exception as e: print("ERR",fs[f],e)
