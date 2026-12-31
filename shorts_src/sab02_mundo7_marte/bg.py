from cf import gen
from concurrent.futures import ThreadPoolExecutor
import sys
ST="Modern minimalist flat 2D cartoon background illustration, clean geometric shapes, no outlines, soft gradients and subtle grain shading, trendy elegant color palette, premium motion-graphics style, exactly the art style of the reference image. EMPTY scene: absolutely no people, no characters, no animals, no buildings unless described. No text, no letters, no logos. Full-bleed vertical, eye-level camera, wide clear empty floor area in the lower third for characters to stand. "
S={'marte':"Surface of planet Mars at dusty sunset: rust red sand dunes, smooth craters, far orange mesas on the horizon, salmon pink sky with thin haze and a small pale sun, empty flat red ground in the lower half.",
'martenoite':"Surface of planet Mars at night: dark crimson dunes and craters, deep violet and navy starry sky with two tiny moons, empty flat ground in the lower half.",
'lua':"Surface of the Moon: pale grey dust with round craters in the lower half, pitch dark navy starry space above, horizon line in the middle, nothing in the sky, no planet.",
'salajor':"Cozy simple living room of a bricklayer in Brazil at night seen from the front: warm mustard yellow wall, one small shelf with tools and hammers, wooden floor, a lamp, an old sofa on the right side, big blank empty wall area in the center upper half, empty floor in the lower third.",
'janela':"Interior of a simple room with mustard yellow wall, seen from the front: one huge square window in the center upper half showing only solid black space, light curtains open on both sides, plain wall below the window, wooden floor in the lower third."}
def f(k):
    for sd in (5,9,21):
        if gen(ST+S[k],f'i/{k}.jpg',model="@cf/black-forest-labs/flux-2-dev",seed=sd,refs=['t/A.jpg']): return k
with ThreadPoolExecutor(3) as e: print(list(e.map(f,sys.argv[1:] or list(S))))
