import sys
from cf import gen
from concurrent.futures import ThreadPoolExecutor
ST="Modern minimalist flat 2D cartoon background illustration, clean geometric shapes, no outlines, soft gradients and subtle grain shading, trendy elegant color palette, premium motion-graphics style, exactly the art style of the reference image. EMPTY scene: absolutely no people, no characters, no animals. No text, no letters, no logos. Full-bleed vertical, eye-level camera, wide clear empty floor area in the lower third for characters to stand. "
S={
'sala':"Cozy Brazilian living room by day: sofa, plant, window, rug, picture frames, warm terracotta and teal colors.",
'noite':"Small cozy bedroom in the countryside at 4 in the morning: dark blue night in the window with moon and stars, bed with quilt, lamp, wooden floor, bluish light.",
'natal':"Living room at Christmas night: big decorated Christmas tree in the center back, garland lights, gifts, dark red and green elegant colors, warm glow.",
'parto':"Hospital room by night: hospital bed with white sheets seen from the front in the lower middle, soft lamp, window with city night, teal and warm colors, blank wall in the upper half.",
'escola':"Sunny colorful Brazilian school courtyard with a big tree and school building in the back.",
'banho':"Bathroom with tiled light blue wall, a shower head at the upper center, glass, round window with night sky, wet floor.",
'portao':"Outside of a football stadium at dusk: big concrete facade with a wide dark entrance gate in the center, floodlights above, banners in plain colors, wide sidewalk.",
'terra':"Dirt football pitch on a hillside in a Brazilian favela at sunset, colorful little houses stacked on the hill in the back, orange and pink sky, empty reddish dirt ground, no goal.",
'estadio':"Small humble regional football stadium in Brazil at night: green grass pitch filling the lower half with a white line, behind it a low small concrete stand with rows of empty seats, two floodlight poles, dark blue sky, trees behind.",
'vestiario':"Simple football locker room: row of lockers with plain light blue shirts hanging, wooden bench, tiled floor, fluorescent light.",
'hosp':"Hospital room at dawn: large window with golden sunrise, bed with white sheets at the right side, armchair, flowers, warm peach and gold light.",
'bercario':"Hospital nursery at night, soft warm lamp, baby cribs in the back, stars mobile hanging, teal and warm yellow colors.",
}
def f(k):
    for sd in (3,8,15):
        if gen(ST+S[k],f'i/{k}.jpg',model="@cf/black-forest-labs/flux-2-dev",seed=sd,refs=['t/A.jpg']): return k
with ThreadPoolExecutor(3) as e: print(list(e.map(f,sys.argv[1:] or list(S))))
