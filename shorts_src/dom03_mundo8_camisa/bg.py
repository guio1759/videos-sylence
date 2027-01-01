from cf import gen
from concurrent.futures import ThreadPoolExecutor
import sys
ST="Premium modern flat 2D animated-film background illustration, clean geometric shapes, no outlines, rich cinematic lighting with soft gradients, volumetric light, subtle grain shading, elegant color palette, same art style as the reference image. EMPTY scene: absolutely no people, no characters, no animals. No text, no letters, no logos, no signs. Full-bleed vertical, straight-on eye-level camera, wide clear empty floor area in the lower third for characters to stand. "
S={'sala':"Humble cozy Brazilian living room in the morning seen straight-on: pale cream and sage wall, old armchair with crochet blanket on the left, small wooden side table with radio on the right, window on the far left with warm sunlight rays, warm wooden floor, big empty plain wall area in the center.",
'salanoite':"Humble cozy Brazilian living room at night seen straight-on: deep teal wall in shadow, old armchair with crochet blanket on the left lit by one warm orange floor lamp, small wooden side table with radio on the right, dark wooden floor, big empty plain wall area in the center, moody cinematic contrast.",
'salabriga':"Humble Brazilian living room at late sunset seen straight-on: deep burgundy and dark orange walls, long dramatic diagonal shadows, a window on the far left letting in low orange evening sunlight rays, old armchair with crochet blanket on the left, small wooden side table with radio on the right, wooden floor, completely bare plain wall in the center, tense cinematic mood. No fire, no flames, no frames, no panels on the wall.",
'fora':"Small humble Brazilian house facade at night straight-on in heavy rain: deep blue plaster wall, wet reflective sidewalk in the lower third, one warm glowing porch lamp at upper center, big empty plain wall area in the center, potted plants on both sides, moody blue and orange light.",
'padaria':"Sunny Brazilian neighborhood bakery interior straight-on: warm yellow tiles, glass counter full of bread rolls and cakes in the middle distance, wooden shelves with baskets of bread, morning light, clean checkered floor in the lower third.",
'rua':"Cheerful sunny Brazilian suburban street straight-on: colorful small houses in the distance, trees, blue sky with soft clouds, electric posts, wide clean empty asphalt and sidewalk in the lower half.",
'caixa':"Bank branch interior straight-on: big teller counter with glass windows in the middle distance, teal and white colors, queue ropes, shiny floor in the lower third, cold light.",
'londres':"Foggy London street at dusk straight-on: brick row houses, one classic red telephone box on the far left, street lamps with glowing halos, big clock tower silhouette far away, wet cobblestones in the lower half, light drizzle.",
'apto':"Small modern apartment living room at evening straight-on: big window in the center upper area with purple city skyline and lights, simple grey sofa on the right, plants, dark blue wall, floor in the lower third.",
'quarto':"Cozy bedroom at night straight-on: deep navy blue wall, window with moon and stars on the upper right, bedside lamp glowing warm on the left, empty plain wall in the center, wooden floor."}
def f(k):
    for sd in (7,11,23):
        if gen(ST+S[k],f'i/{k}.jpg',model="@cf/black-forest-labs/flux-2-dev",seed=sd,refs=['ref.jpg']): return k
    return 'FALHOU '+k
with ThreadPoolExecutor(3) as e: print(list(e.map(f,sys.argv[1:] or list(S))))
