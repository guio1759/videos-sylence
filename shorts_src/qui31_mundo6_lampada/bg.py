import sys
from cf import gen
from concurrent.futures import ThreadPoolExecutor
ST="Modern minimalist flat 2D cartoon background illustration, clean geometric shapes, no outlines, soft gradients and subtle grain shading, trendy elegant color palette, premium motion-graphics style, exactly the art style of the reference image. EMPTY scene: absolutely no people, no characters, no animals. No text, no letters, no logos. Full-bleed vertical, eye-level camera, wide clear empty floor area in the lower third for characters to stand. "
S={
'quarto':"Small bedroom at night seen exactly from the front: single bed centered in the lower middle with white sheets and one pillow, a very big window above the bed with extremely bright golden light flooding in, purple walls, strong light beams.",
'ruanoite':"Wide avenue of a big Brazilian city at night: rows of colorful apartment buildings on the sides, deep indigo and violet sky, wide clear asphalt in the lower half, empty sky in the center.",
'vila':"Small Brazilian countryside town on New Year's Eve night seen from a hill: tiny simple houses in a row far on the horizon line, deep navy blue and teal sky with many stars and a thin moon, dark green empty grass field in the lower half, large empty sky.",
'ruafesta':"Cozy small town street at night on New Year's Eve: small colorful houses on both sides, strings of small warm paper lanterns between houses, deep blue sky with stars, wide empty stone street in the lower half.",
'arquib':"Dark empty concrete steps of a small old football stadium stand at night, seen from the front, wide horizontal steps filling all the lower two thirds going up, deep navy blue and teal colors, starry sky at the top, moonlight.",
'topo':"Top row of an old small concrete football stadium stand at night, a plain old wall of dark teal concrete in the center background, starry navy sky above, floor step in the lower third, moonlight, quiet mood.",
'portao':"Old open iron gate entrance of a small football stadium at night seen from inside, two simple concrete pillars painted plain dark green, a dark blue starry sky and tiny town houses behind, empty ground in the lower half.",
}
def f(k):
    for sd in (5,9,21):
        if gen(ST+S[k],f'i/{k}.jpg',model="@cf/black-forest-labs/flux-2-dev",seed=sd,refs=['t/A.jpg']): return k
with ThreadPoolExecutor(3) as e: print(list(e.map(f,sys.argv[1:] or list(S))))
