import sys; sys.path.insert(0,'/home/claude/ft')
from cf import gen
from concurrent.futures import ThreadPoolExecutor
N=" Epic cinematic digital art, dramatic rim light, volumetric atmosphere, very detailed, premium movie poster look. No people, no faces, no text, no letters, no numbers, no logos, no club crests."
P={'bgF':("Vertical view inside an empty football stadium in a world of FIRE: burning pitch, glowing lava cracks on the grass, embers, burning seats in the stands, smoky red and orange sky, evenly lit by fire.",768,1344),
'bgG':("Vertical view inside an empty football stadium in a world of ICE: frozen pitch covered with snow and blue ice, icicles hanging from the stands, cold blue night sky with aurora, snow falling, center area darker and clean.",768,1344),
'a1':("A gigantic hand made of burning lava and flames slapping a classic black and white soccer ball into a goal net, sparks flying, dark background.",832,832),
'b1':("A single silver second-place medal with a blue ribbon frozen inside a block of clear ice standing on a snowy football pitch, cold blue light.",832,832),
'a2':("Two shiny golden football trophies side by side on a cracked rock sinking into an erupting lake of lava, flames, dramatic, generic original trophy cups with handles.",832,832),
'b2':("An empty glass trophy cabinet with bare shelves completely covered with frost, ice and icicles in a dark frozen room, cold blue light.",832,832),
'a3':("A golden generic football trophy cup with handles rising from a volcano of fire and golden sparks at night, glorious, phoenix-like wings of flame behind it.",832,832),
'b3':("A long shelf in an ice cave with a row of many small identical silver and golden trophy cups frozen and covered with frost, cold blue light, melancholic.",832,832)}
def f(k):
    p,w,h=P[k]
    for sd in (3,8):
        if gen(p+N,f'/home/claude/ft/g_{k}.jpg',w,h,model="@cf/black-forest-labs/flux-2-dev",seed=sd): return k
with ThreadPoolExecutor(3) as e: print(list(e.map(f,sys.argv[1:] or list(P))))
