from regen import *
CB="a Brazilian air force captain, 37 years old, short dark hair, thick black mustache, plain olive field shirt"
many([((ST+p+E,f"art/{k}.png"),dict(refs=r,force=True,**kw)) for k,p,r,kw in [
("vermelho","Night. High angle view. A Brazilian fisherman in a clean plain white t-shirt and shorts lies stiff on his back on sandy ground, eyes wide open looking up, unharmed, one old hunting shotgun lying beside him, everything flooded with deep red light from above",[],{}),
("posto","Morning. A tiny rural health post painted white and blue in Brazil. A young woman doctor with brown skin, ponytail and white coat stands at the door. On wooden benches wait a young fisherman, a pregnant woman, a teenage boy, a middle aged woman and an old man, all tired and pale, wide shot",[],{}),
("capceu",N+"Portrait of "+CB+", looking up in awe with mouth slightly open, electric blue light on his face, large dark starry sky and calm sea behind him",[],{}),
("telhado",N+"Low angle exterior view of a small humble wooden house with a clay tile roof and one amber window. A flying saucer seen from the side, wide flat dark metal ellipse with a thin pale green glowing rim, hovers silently very close above the roof, starry sky, mist, coconut trees",[],{}),
("v_disco",N+FL+"Vertical composition. A colossal round flying saucer, wide dark metal ellipse seen from below with a faint amber light in its center, hovers motionless in the upper half of the frame above four small soldiers standing on a beach at the bottom, terrifying scale, mist",[],dict(w=768,h=1344)),
("soldcam",N+"A young Brazilian soldier kneels on a dark beach with his hand frozen over a closed camera equipment box, looking up in terror, strong amber light from above on his face, hard shadows",[],{}),
("examina","Rural clinic, night, one lamp. "+DRA+" listens with a stethoscope to a pale trembling fisherman wrapped in a blanket, medium shot, worried",D_,{}),
("cao",N+V+"A thin stray dog stands in the middle of the empty street barking up at the black sky, closed wooden houses, pale moonlight, ominous",[],{}),
("panela",N+"Close-up of hands of villagers banging metal pots and pans with wooden spoons beside a big bonfire, orange light, sparks, frightened faces blurred behind",[],{}),
("gaveta","Dark military archive, a hand in an olive sleeve pushes closed a heavy metal filing drawer full of old folders, hard amber side light, dust",[],{}),
("canoa",N+"Over the shoulder shot, a Brazilian fisherman with a straw hat in a wooden canoe on black calm water looks at an empty immense dark starry sky, one small lantern, reflection on the water",[],{}),
("v_velho","1997. Vertical composition. Portrait, front view, the same man as in image 1 but almost sixty years old, grey hair, grey mustache, light blue civilian shirt, tired sad eyes, dark living room with one warm lamp",["ref/cap2.png"],dict(w=768,h=1344)),
]],4)
