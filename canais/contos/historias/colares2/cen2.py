from cen1 import *; from fichas import BG
X=" The place is completely EMPTY, no people."
C2={
"sala_vazia":"Daytime 1977. Brazilian Air Force office seen straight on: big dark wooden desk in the center right with a leather chair behind it, black rotary telephone, one paper letter on the desk, wooden venetian blinds with slanted golden sunlight, green walls, wooden file cabinet, wide clear wooden floor in the foreground."+X,
"porto":"Morning light, light mist. River beach arrival at a small 1977 Amazon fishing village: wide flat sand path crossing the lower half of the picture, one wooden motor canoe on the left at the water, humble wooden houses with clay tile roofs and a small white church behind, palms."+X,
"rua_fogo":"Night. 1977 Amazon village dirt street, wide flat red dirt ground in the lower half, humble wooden houses with clay tile roofs on both sides, one big bonfire burning in the center background, warm amber light on the walls, black starry sky."+X,
"varanda":"Late afternoon 1977. Wooden veranda of a humble Amazon house on stilts seen from the front, long wooden bench against the plank wall, hammock hooks, wide wooden floor in the foreground, river and palms at the right side."+X,
"posto_dentro":"Night 1977. Interior of a tiny humble Amazon health post: white and blue peeling walls, a metal examination bed, wooden desk with a lamp, glass medicine cabinet, open window with dark sky, wide clear tiled floor in the foreground, a cold hanging bulb."+X,
"praia2":"Night. Seen from the water edge looking inland along a wide empty Amazon beach: big flat sand in the lower half, a wooden camera tripod with an old film camera on the right, two closed wooden equipment crates and a glowing kerosene lantern on the sand at the left, palm trees and dark forest behind, huge starry sky, no moon."+X,
"disco2":"Night. Low angle looking up at a colossal dark metallic disc-shaped craft hovering silently over a wide empty dark beach, it fills the whole upper half of the picture, riveted plates, dark round opening in the center of the belly, no light and no beam, thin mist around its rim, flat sand and calm black water in the lower part, stars at the edges."+X,
"casa97":"Night 1997. Cozy modest Brazilian living room: brown armchair at the left, sofa at the right, coffee table with a small cassette tape recorder, bookshelf, warm table lamp, window with rain-dark night, wide floor in the foreground."+X,
}
S="Different character, same art style as the reference image: "
F2={
"sol_34":(S+"a young Brazilian soldier in his early twenties, slim, short brown hair, clean shaven, plain olive shirt with rolled sleeves, olive trousers, black boots, three quarter front view turned slightly to the right, standing in A pose, both arms straight and clearly away from the body, open hands, legs apart with a clear gap."+BG,"ref/cap_34.png"),
"dra_34":(S+"a young Brazilian woman doctor, dark wavy hair tied back, brown skin, white medical coat over blue blouse, dark trousers, black shoes, three quarter front view turned slightly to the right, standing in A pose, both arms straight and clearly away from the body, open hands, legs apart with a clear gap."+BG,"ref/cap_34.png"),
"mulher_dorme":(S+"a Brazilian woman with long black hair in a long white cotton nightgown, lying down on her back seen from the side, head at the left on nothing, feet at the right, body gently curved like lying in a hammock, arms resting on the belly, eyes closed. No hammock."+BG.replace("from head to boots","from head to feet"),"ref/cap_34.png"),
"velho_34":(S+"a thin old Brazilian fisherman with white beard, straw hat, open beige shirt, short brown trousers, barefoot, three quarter front view turned slightly to the left, standing in A pose, both arms straight and clearly away from the body, open hands, legs apart with a clear gap."+BG,"ref/cap_34.png"),
}
import sys
if __name__=="__main__":
    many([((ST+p+E,f"art/{k}.png"),{}) for k,p in C2.items()]+[((p,f"ref/{k}.png",1344 if k=="mulher_dorme" else 1024,1024 if k=="mulher_dorme" else 1344),dict(refs=[r])) for k,(p,r) in F2.items()],3)
