from plates import *
import plates
jobs1=[((ST+"Portrait, front view, chest up, Brazilian air force captain, 37 years old, 1977, short dark hair combed back, thick mustache, plain olive field shirt without insignia, neutral serious look, flat dark teal background, soft light, no lantern"+E,"ref/cap2.png"),dict(refs=["art/t3.png"],w=1024,h=1024,force=True)),
((ST+"Portrait, front view, chest up, young Brazilian woman doctor, brown skin, dark wavy hair always tied back in a low ponytail, white coat, neutral look, flat dark teal background, soft light"+E,"ref/dra2.png"),dict(refs=["art/t2.png"],w=1024,h=1024,force=True))]

C=["ref/cap2.png"]; D_=["ref/dra2.png"]
CAP="the same man as in image 1 (Brazilian air force captain, short dark hair, thick black mustache, plain olive field shirt)"; DRA="the same woman as in image 1 (young Brazilian doctor, brown skin, dark hair tied back in a ponytail, white coat)"
FL="Flat low Amazon coastline, no cliffs, no mountains. "
R={
"rede":(N+"Interior of a very dark humble wooden hut, side view, a Brazilian woman in a long cotton nightgown sleeps in a woven cotton hammock in the center, old clay roof tiles above with one tiny gap, only faint blue ambient moonlight, no light beam, no moon visible, clay water jug",[]),
"telhado":(N+"Low angle exterior view of a small humble wooden house with a clay tile roof and one amber window; a colossal black disc-shaped silhouette with a thin pale green glowing rim hovers silently in the sky just above the roof, starry sky, mist, coconut trees",[]),
"praialuz":(N+FL+"Three Brazilian fishermen with straw hats, shorts and bare feet seen from behind on a dark beach beside wooden canoes, looking at the black sea and a vast empty starry sky, moonlit",[]),
"cochicho":(N+"A frightened Brazilian family huddles around one oil lamp on a wooden table: an old grandmother with a shawl, a young mother, a bearded father, a teenage boy, a little girl, all different faces, lit from below by amber light, looking up toward the dark ceiling",[]),
"prima":(N+"A Brazilian peasant woman, 35 years old, brown skin, simple cotton dress, sits up terrified on a simple straw mattress in a small wooden room, looking at a wooden window with closed shutters, pale green light bursting through every crack of the shutters",[]),
"vermelho":("Night. A Brazilian fisherman in a worn t-shirt and shorts, barefoot, lies on his back on sandy ground, stiff and paralyzed, eyes wide open looking up, an old hunting shotgun fallen beside him, the whole scene flooded with intense deep red light from above, high angle view",[]),
"foguete":(N+V+"Wide view of the village from above, only two or three thin simple firework rockets climbing into the immense black sky leaving thin orange spark trails, no big colorful fireworks, frightened silhouettes of people looking up",[]),
"maozinha":(N+"Close-up: the tiny chubby smooth hand of a five year old girl rests on the wrinkled forearm of her elderly grandmother, white blanket, soft pale green light on the arm, dark bedroom, emotional",[]),
"posto":("Morning. "+DRA+" stands at the door of a tiny rural health post painted white and blue, facing a line of sick pale Brazilian villagers of different ages, men, women and a teenager, wrapped in blankets on wooden benches, wide shot",D_),
"furos":("Close-up of the side of a man's neck and shoulder, a faint pinkish sunburn mark on the skin with two very tiny dark dots side by side in its center, clean skin, no blood, soft clinic light, a doctor's gloved finger pointing at it",[]),
"dracena":(DRA+", seen from behind three quarter over her shoulder with her ponytail, looks up at a huge empty orange and violet dusk sky above clay tile rooftops of a humble village, tense mood",D_),
"sala":("1977 military office, wooden blinds with sunlight stripes, dust in the air. An older colonel with grey hair in a plain olive uniform sits behind a heavy desk on the left, looking up at "+CAP+", standing on the right in three quarter view, mustache clearly visible, tension",C),
"capdia":("Close-up portrait, front view, "+CAP+", skeptical half smile, one raised eyebrow, office with striped sunlight from wooden blinds, no lantern",C),
"pasta":("Top view of one closed blank old manila folder with a string, in the center of a dark wooden desk, amber lamp light, around it black and white photographs showing only blurry white lights in a black sky, a magnifying glass, a pencil",[]),
"baia":(N+FL+"Very wide shot of an immense empty beach at a calm black bay under a huge starry sky, four small dark silhouettes of men standing together near the water with one small amber lantern, lonely and ominous",[]),
"homens":(N+FL+"Two young Brazilian soldiers in plain olive shirts on a dark beach at night, amber lantern light on their faces, no moon, one leaning forward talking insistently, the other pointing at the black sky, medium close shot",[]),
"capceu":(N+"Close-up portrait, front view, "+CAP+", face tilted slightly up in awe and fear, mouth slightly open, intense electric blue light from above on his face, dark starry sky and sea behind, no lantern, no lightning",C),
"volta":(N+FL+"Low angle from the sand: "+CAP+" and three young soldiers in olive shirts stand close together looking up in awe, strong electric blue light from above on their faces and shoulders, huge empty black starry sky above them, the light source is not visible",C),
"ambar":(N+FL+CAP+" in the center and two young soldiers beside him stand frozen on a beach looking up with open mouths, flooded by very strong amber light from directly above, long hard shadows on the sand, front view, full body",C),
"velho":("1997. Close-up portrait, front view, the same man as in image 1 but twenty years older, almost sixty years old, grey hair, grey mustache, wrinkles, wearing a light blue civilian shirt, tired sad eyes, dark living room with bookshelf and one warm table lamp",C),
"registro":("Top view of an old open cardboard folder on a dark table, yellowed paper with pencil sketches of domed flying saucers seen from the side, a cylinder and cone shaped beams of light over small houses, amber lamp light, paper clip",[]),
"carta":(N+"Close-up of hands typing on an old black typewriter under an amber lamp, a report page, cigarette smoke, dark tent, crates and film reels around",[]),
"velho2":("1997. Night. Living room with bookshelf, medium wide shot: the same man as in image 1 but almost sixty years old, grey hair and grey mustache, light blue civilian shirt, sits in an armchair talking to two men with a tape recorder on the coffee table, one warm lamp, dark mood",C),
"luzmar":(N+FL+V+"View from the village street toward the black sea, one intense pale green ball of light floats low above the water in the distance, its reflection on the sea, houses dark and closed, no people, very ominous",[]),
}
VT={
"v_rede":(N+"Interior of a very dark humble wooden hut, a Brazilian woman in a long cotton nightgown sleeps in a woven hammock in the lower half, high old clay tile roof above with one tiny gap at the top, faint blue moonlight, no light beam",[]),
"v_disco":(N+FL+"Colossal dark metallic disc with faint amber light in the center fills the upper half of the frame, motionless right above four tiny soldiers standing on a beach at the bottom, terrifying scale, mist",[]),
"v_cap":(N+"Portrait, "+CAP+", chest up, looking up in awe, intense electric blue light from above on his face, big dark starry sky above him",C),
"v_dra":(DRA+", chest up, front view, frightened and focused, small rural clinic at night with one lamp",D_),
"v_esp":(N+"A Brazilian fisherman in a worn t-shirt aims an old hunting shotgun straight up at the immense black sky, low angle, full body, wooden house behind",[]),
"v_fog":(N+V+"A crowd of Brazilian villagers of all ages around a big bonfire in the street in the lower half, looking up in fear at an immense black sky in the upper half, sparks rising",[]),
"v_azul":(N+"A thin Brazilian man sits up terrified in a hammock inside a wooden hut, intense electric blue light streaming through every gap between wall boards and roof tiles, everything blue",[]),
"v_vila":(N+FL+V+"Empty silent village street in the lower half, no people, closed doors, immense black starry sky in the upper half, black sea at the horizon",[]),
"v_avo":(N+"Interior of a dark wooden hut, an elderly Brazilian grandmother and her little granddaughter in pajamas sleep side by side under a blanket in the lower half, high clay tile roof above with one tiny gap, faint blue moonlight",[]),
"v_herói":(N+V+"An enormous dark metallic disc with a ring of pale green light in the upper half, low above clay tile rooftops, one beam of pale green light falling on a roof, dark street with tiny frightened people",[]),
}
VT["v_heroi"]=VT.pop("v_herói")
if __name__=="__main__":
    j=[((ST+p+E,f"art/{k}.png"),dict(refs=r,force=True)) for k,(p,r) in R.items()]+[((ST+"Vertical composition. "+p+E,f"art/{k}.png"),dict(refs=r,w=768,h=1344)) for k,(p,r) in VT.items()]
    many(j,4)
