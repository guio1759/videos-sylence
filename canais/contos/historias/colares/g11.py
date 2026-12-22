from regen import *
p="Head and shoulders portrait facing the camera of the same Brazilian air force captain of the reference image, late thirties, dark hair, moustache, olive shirt, serious determined face, mouth closed, in a 1970s military office: dark green wall, wooden venetian blinds with slanted sunlight, a wooden filing cabinet, a black rotary telephone and an old typewriter on the desk behind. Year 1977, absolutely no computers, no screens, no microwave"
many([((ST+p+E,f"art/cd{i}.png"),dict(refs=["ref/cap2.png"],force=True)) for i in (1,2,3)],3)
