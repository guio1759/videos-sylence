import sys,os; sys.path.insert(0,'/home/claude/videos-sylence/shorts_src/ter29_mundo5_casa')
from cf import gen
from concurrent.futures import ThreadPoolExecutor
N=" Cinematic 3D render, premium movie lighting, realistic materials, rich detail, vertical 9:16, camera exactly frontal and perfectly symmetrical one-point perspective, large clean empty wall in the center and upper area, empty floor. No people, no text, no letters, no numbers, no logos, no crests."
P={'sala5':"Room of a skyscraper decorated like a tiny countryside town main square at golden sunset: little church, small colorful houses at the sides, yellow and black accents, warm orange light, ipe tree with yellow flowers.",
'sala4':"Room of a skyscraper that looks like a lion's den mixed with a football locker room, red and black walls, dramatic red spotlights, claw marks on the side walls, smoke on the floor.",
'sala3':"Room of a skyscraper completely frozen, nordic ice hall with aurora borealis on the ceiling, icicles, snow on the floor, wooden viking shields without symbols on the side walls, cold blue light.",
'sala2':"Elegant living room of a skyscraper with green walls and green velvet furniture pushed to the sides, party leftovers: confetti in red and black all over the floor, green neon light, moody.",
'sala1':"Glorious golden rooftop throne hall at the top of a skyscraper at night, open sky with golden fireworks, four empty illuminated marble pedestals in a row in the lower middle, green and gold light beams, polished floor.",
'lobby':"Luxurious dark art deco lobby of a skyscraper with one big closed golden elevator double door in the center, green marble walls, warm golden lamps on both sides, polished black floor with reflections.",
'cidade':"Night skyline of a huge modern city seen from high above, deep blue night, fireworks far away on the horizon, clouds below, bokeh city lights, very clean dark sky in the center."}
def f(k):
    for sd in (3,8,15):
        if gen(P[k]+N,f'/home/claude/videos-sylence/shorts_src/qui31_torre_2026/fotos/{k}.jpg',model="@cf/black-forest-labs/flux-2-dev",seed=sd): return k
with ThreadPoolExecutor(3) as e: print(list(e.map(f,sys.argv[1:] or list(P))))
