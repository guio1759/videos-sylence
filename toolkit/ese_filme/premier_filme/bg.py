from cf import gen
from concurrent.futures import ThreadPoolExecutor
import sys,os
ST="Premium modern flat 2D animated-film background illustration, clean geometric shapes, no outlines, rich cinematic lighting with soft gradients, volumetric light, subtle grain shading, elegant saturated color palette, same art style as the reference image. EMPTY scene: absolutely no people, no characters, no animals, no vehicles. No text, no letters, no logos, no signs. Full-bleed horizontal widescreen, straight-on eye-level camera, sharp focus everywhere. "
S={
'neve_campo':'Inside an English football stadium at night in heavy snowfall seen from pitch level: green pitch covered with patches of snow in the lower half, steep close stands with rows of empty seats, strong white floodlights, big snowflakes, deep blue sky.',
'tunel':'Inside of a football stadium players tunnel, straight-on one point perspective, dark emerald walls, bright light and a green pitch at the end of the tunnel, light rays on the floor, cinematic contrast.',
'hull':'English port town by the cold North Sea at grey dawn: harbour with cranes and moored boats on the left, a modern round white football stadium in the middle distance, brick terraced houses on the right, overcast teal sky with light rain clouds, seagull-free, wide wet quay pavement in the lower quarter.',
'cov':'English medieval city at golden afternoon: three tall stone cathedral spires against a warm sky, half-timbered Tudor houses on both sides, a modern football stadium glowing far behind, wide cobblestone square in the lower quarter.',
'estrada':'English countryside road: two-lane asphalt road crossing horizontally in the lower quarter, green rolling hills with dry stone walls and hedges, small stone village with a church tower far away, cloudy bright sky with sun rays.',
'neve':'Snowy English countryside road at blue night: two-lane road crossing horizontally in the lower quarter covered with snow, white hills, small village with warm lit windows far away, big soft moon, deep blue and warm orange palette.',
'pub':'Cozy traditional English pub interior at night: dark wood bar counter with shelves of bottles in the middle distance, brass lamps with warm light, two big blank dark television screens mounted high on the wall left and right of the center, green leather stools, wooden floor in the lower quarter.',
'painel':'View from inside a bus driver cabin looking forward: wide dashboard filling the lower half with a steering wheel on the far right side, big clean windshield showing a rainy English road at dusk with soft lights, one large empty navigation screen holder area in the center of the dashboard.',
'garagem':'Bus depot interior at night: big corrugated metal hall, one hanging lamp casting a warm cone of light, tools on the wall, rain outside the open door with blue light, smooth concrete floor in the lower quarter.',
'praia':'Sunny Brazilian beach at summer noon: turquoise sea, white sand in the lower quarter, two palm trees, colorful beach umbrella and two empty beach chairs, hill far away, vivid blue sky.',
'campo_noite':'Inside an English football stadium at night seen from pitch level: bright green striped pitch in the lower half, steep close stands with dark blurred rows of empty seats in both sides and behind, strong white floodlights with beams, light rain mist, deep navy sky.',
'campo_dia':'Inside an English football stadium on a cloudy afternoon seen from pitch level: bright green striped pitch in the lower half, steep close stands with rows of empty seats, low roof, soft grey-blue sky with a sun gap, slight drizzle.',
'campo_por':'Inside an English football stadium at golden sunset in spring seen from pitch level: bright green striped pitch in the lower half, steep close stands with rows of empty seats, warm orange and pink sky, long shadows, light beams.',
'noite':'Abstract panoramic view of an English city skyline at night with a glowing football stadium far away low on the horizon, deep navy to emerald sky with soft clouds and stars, lots of empty sky, calm wide dark reflective ground in the lower third.',
'sala':'Small empty living room of a modest English brick house at night: old sofa on the right, a television switched on glowing blue on the left on a wooden stand, rainy window in the center, warm lamp, wooden floor in the lower quarter.',
}
def f(k):
    for sd in (7,11,23):
        if gen(ST+S[k],f'{k}.jpg',w=1344,h=768,model="@cf/black-forest-labs/flux-2-dev",seed=sd,refs=['ref.jpg']): return k
    return 'FALHOU '+k
with ThreadPoolExecutor(3) as e: print(list(e.map(f,sys.argv[1:] or [k for k in S if not os.path.exists(k+'.jpg')])))
