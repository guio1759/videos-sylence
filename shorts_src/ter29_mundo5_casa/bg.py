import sys
from cf import gen
from concurrent.futures import ThreadPoolExecutor
ST="Modern minimalist flat 2D cartoon background illustration, clean geometric shapes, no outlines, soft gradients and subtle grain shading, trendy elegant color palette, premium motion-graphics style, exactly the art style of the reference image. EMPTY scene: absolutely no people, no characters, no animals. No text, no letters, no logos. Full-bleed vertical, eye-level camera, wide clear empty floor area in the lower third for characters to stand. "
S={
'rua':"Quiet residential street of a small Brazilian coastal town in the morning: small colorful houses and coconut trees in a far row on the horizon, turquoise sky with soft clouds, light plain asphalt street filling the lower half, open scene.",
'esquina':"Small neighbourhood street in Brazil at golden sunrise, and right at the corner in the center background a small humble football stadium: low concrete outer wall painted plain red and black, four floodlight towers, warm orange and pink sky, empty wide street in the lower half leading to the stadium.",
'praia':"Brazilian beach at sunny morning: turquoise sea with small waves, golden sand filling the lower half, coconut trees on the sides, blue sky.",
'pampa':"Green rolling pampa grassland of Uruguay at cold foggy dawn, lonely wooden fence, pale blue and mint colors, one ombu tree far away, empty grass in the lower half.",
'savana':"African savanna at orange sunset: huge sun low on the horizon, acacia trees silhouettes, golden dry grass, empty ground in the lower half, warm orange and purple palette.",
'ilha':"Middle of the Pacific ocean at night: endless calm dark blue sea in the lower half, starry sky with a big moon, horizon line in the middle, no land at all, no boats.",
'quarto':"Humble cozy bedroom of an old man in Brazil at early dawn: simple wooden bed with blanket seen from the front in the lower middle, window with soft blue light, wooden wall, small bedside table, teal and warm colors, blank wall in the upper half.",
'porta':"Interior of a simple dark living room, facing a closed wooden front door in the center, a little warm light around the door, wooden floor, blank walls, deep teal and brown colors.",
'arquib':"Close view of the empty concrete steps of a small humble football stadium stand, seen from the front, at sunny late afternoon, plain red and black painted rail at the back, warm sky above, trees behind.",
'casaint':"Small simple living room at night seen from the front: a window with starry sky, an old armchair, a small table with an old radio, warm lamp light, wooden floor, brick red and teal palette, empty floor in the lower third.",
'aptofilha':"Modern small apartment living room at sunset: sofa, window with city skyline, plant, peach and lilac palette, empty floor in the lower third.",
'quartocasal':"Cozy bedroom at night seen exactly from the front, perfectly symmetrical: big double bed centered in the lower middle with white sheets and two pillows, plain purple wall, two lamps, one on each side.",
}
def f(k):
    for sd in (5,9,21):
        if gen(ST+S[k],f'i/{k}.jpg',model="@cf/black-forest-labs/flux-2-dev",seed=sd,refs=['t/A.jpg']): return k
with ThreadPoolExecutor(3) as e: print(list(e.map(f,sys.argv[1:] or list(S))))
